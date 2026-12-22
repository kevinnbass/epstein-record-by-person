"""Rebuilds every table of this entry from the public dataset kabasshouse/epstein-data.

    python3 build/extract.py --data <folder that holds documents/ and reread_documents/> [--out tables]

Needs duckdb. Reads about 1.4 million documents, keeps nothing of their text. How a mail is read:
 1. A document counts as mail when its first 1,600 characters have a "From:" line. Where the dataset has a text read again from the page image (all_pages_valid), that text is used.
 2. Its date is the first date within 420 characters after the first "Sent:" or "Date:" label.
 3. A name is blacked out when the From or To line has a redaction bar and no letter of a name beside it. An address or one initial that can be read counts as readable.
 4. Copies are joined two ways: same day, minute, sender and subject, or the loosest way, same day, minute and subject.
No name, sender, subject or document number is written to any table."""
import argparse,duckdb,os,tempfile
p=argparse.ArgumentParser();p.add_argument('--data',required=True);p.add_argument('--out',default=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','tables'));a=p.parse_args()
DATA=a.data.rstrip('/');OUT=a.out;TMP=tempfile.mkdtemp(prefix='epstein_mail_')
c=duckdb.connect();c.sql("set memory_limit='3GB'");c.sql("set threads=3");c.sql("set preserve_insertion_order=false")

# 1. header lines
LAB='from|to|cc|bcc|subject|sent|date|attachments|importance|inline-images|reply-to'
V=lambda k:f"trim(coalesce(nullif(trim(regexp_extract(s,'(?im)^[ >*]*(?:{k})[ *]*:([^\\n]*)',1)),''),case when not regexp_matches(regexp_extract(s,'(?im)^[ >*]*(?:{k})[ *]*:[ \\t]*\\n+[ \\t]*([^\\n]+)',1),'(?i)^[ >*]*({LAB})[ *]*:') then regexp_extract(s,'(?im)^[ >*]*(?:{k})[ *]*:[ \\t]*\\n+[ \\t]*([^\\n]+)',1) end,''))"
MO='(?:jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*';DT=f"(?i)(\\b\\d{{1,2}}(?:st|nd|rd|th)?[ -]+{MO}\\.?,?[ -]+(?:19|20)\\d\\d|\\b{MO}\\.?[ -]+\\d{{1,2}}(?:st|nd|rd|th)?,?[ -]+(?:19|20)\\d\\d|\\b\\d{{1,2}}/\\d{{1,2}}/(?:19|20)?\\d\\d\\b|\\b(?:19|20)\\d\\d-\\d\\d-\\d\\d)"
c.sql(f"""copy (with x as (select d.file_key,d.dataset,coalesce(case when r.all_pages_valid then nullif(r.full_text,'') end,d.full_text) tx,coalesce(r.all_pages_valid and nullif(r.full_text,'') is not null,false) rr from '{DATA}/documents/*.parquet' d left join (select file_key,all_pages_valid,full_text from '{DATA}/reread_documents/*.parquet') r using(file_key)),
y as (select file_key,dataset,rr,left(tx,1600) s,regexp_matches(tx,'(?i)unsubscribe|view (this|it) (e-?mail|message|newsletter)?.{{0,12}}(in|with) (your|a) (web )?browser|manage (your )?(e-?mail )?preferences|you (are receiving|received) this (e-?mail|message|newsletter) because|to stop receiving') bulk,regexp_matches(tx,'(?i)^\\s*BEGIN:VCALENDAR|(?im)^\\s*(invitation|updated invitation|canceled event|cancelled event|accepted|declined|tentative)\\s*:') cal from x where regexp_matches(left(tx,1600),'(?im)^[ >*]*from[ *]*:')),
z as (select *,regexp_extract(s,'(?ims)^[ >*]*(?:sent|date)[ *]*:(.{{0,420}})',1) a from y)
select file_key,dataset,rr,bulk,cal,{V('from')} f,{V('to')} o,{V('subject')} su,regexp_extract(a,'{DT}',1) d,regexp_extract(a,'(\\d{{1,2}}:\\d\\d(?::\\d\\d)?)',1) hm,regexp_matches(s,'(?i)@[a-z.]*(usdoj|justice|fbi|bop|dhs|ice|nypd|flsd|uscourts)[a-z.]*\\.?(gov|org)?|\\(USANYS\\)|\\(USAFLS\\)|\\(FBI\\)|\\(OIG\\)|\\(BOP\\)|\\(OPR\\)|\\(USMS\\)|\\((CRM|ODAG|OLA|OIP|PAO)\\)') gov,regexp_matches(s,'(?im)^[ >*]*from[ *]*:') hf,regexp_matches(s,'(?im)^[ >*]*to[ *]*:') ho from z) to '{TMP}/headers.parquet' (format parquet)""")

# 2. dates and flags
MO="'janfebmaraprmayjunjulaugsepoctnovdec'"
BAR="(?i)\\[?\\s*redacted\\s*\\]?|█+|■+|_{4,}"
let=lambda x:f"length(regexp_replace(regexp_replace(regexp_replace({x},'{BAR}','','g'),'<[^>]*>?|\\S*@\\S*|(?i)mailto','','g'),'[^A-Za-z]','','g'))"
AUTO="(?i)no-?_?\\.?reply|do-?not-?reply|calendar-notification|google calendar|newsletter|news@|alerts?@|notif|marketing|promo|offers?@|mailer|itinerary|customer ?service|updates?@|digest|subscri|@e\\.|@em\\.|@email\\.|@mail\\.|@news|linkedin|facebook|twitter|amazon|ebay|paypal|flipboard|quora|bloomberg|american express|fedex|dhl|eurostar|airlines?|netflix|apple store|itunes|new york times|nytimes|wall street journal|wsj|economist|financial times|washington post|google alerts|youtube|instagram|opentable|uber|expedia|groupon"
c.sql(f"""create table g0 as with q as (select *,lower(d) l from '{TMP}/headers.parquet' where d<>''),
z as (select *,case when l~'.*[a-z]{{3}}.*' then regexp_extract(l,'((?:19|20)\\d\\d)',1) when l like '%/%' then (case when length(regexp_extract(l,'(\\d+)$',1))=2 then '20'||regexp_extract(l,'(\\d+)$',1) else regexp_extract(l,'(\\d+)$',1) end) else left(l,4) end y,
case when l~'.*[a-z]{{3}}.*' then lpad(cast((position(regexp_extract(l,'(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)',1) in {MO})+2)//3 as varchar),2,'0') when l like '%/%' then lpad(regexp_extract(l,'^(\\d+)',1),2,'0') else substr(l,6,2) end m,
case when l~'.*[a-z]{{3}}.*' then lpad(regexp_extract(l,'(?:^|[^\\d])(\\d{{1,2}})(?:st|nd|rd|th)?(?:[^\\d]|$)',1),2,'0') when l like '%/%' then lpad(regexp_extract(l,'/(\\d+)/',1),2,'0') else substr(l,9,2) end dd from q),
w as (select *,try_cast(y||'-'||m||'-'||dd as date) dt from z)
select file_key,dataset,rr,bulk,cal,gov,f,o,ho,hm,dt,dt<'2008-07-01' pre,dt>='2008-07-01' and dt<='2019-08-10' mid,dt>'2019-08-10' late,regexp_replace(regexp_replace(lower(su),'^((re|fw|fwd|aw)\\s*:\\s*)+',''),'[^a-z0-9]','','g') sk,regexp_replace(regexp_replace(lower(f),'<.*','','g'),'[^a-z0-9]','','g') fk,
(f<>'' and regexp_matches(f,'{BAR}') and {let('f')}<2) fw,(ho and o<>'' and regexp_matches(o,'{BAR}') and {let('o')}<2) ow,f<>'' rf,(o<>'' or not ho) ro from w where dt between '1990-01-01' and '2026-12-31'""")
c.sql(f"""create table g as select *,(f<>'' and regexp_matches(f,'{BAR}') and {let('f')}=0) sf,(ho and o<>'' and regexp_matches(o,'{BAR}') and {let('o')}=0) so,(bulk or cal or regexp_matches(f,'{AUTO}')) auto_ from g0""")

# 3. counts.tsv
R=[]
def row(n,src):
    r=c.sql(f"select count(*),sum(pre::int),sum(mid::int),sum(late::int),sum((rr)::int),sum((rr and (sf or so))::int),sum((sf or so)::int),sum((rr and sf and so)::int) from {src}").fetchone();R.append((n,*r[:4],f'{100-100*r[1]/r[0]:.2f}',f'{100*r[2]/(r[1]+r[2]):.2f}',r[4],r[6],f'{100*r[5]/r[4]:.1f}' if r[4] else '',r[7]))
row('every file','g');row('without automated mail','(select * from g where not auto_)');row('without automated mail and officials','(select * from g where not auto_ and not gov)')
row('once per message (day, minute, sender, subject)','(select dt,hm,fk,sk,bool_or(pre) pre,bool_or(mid) mid,bool_or(late) late,bool_or(rr) rr,bool_and(sf) sf,bool_and(so) so from g group by 1,2,3,4)')
row('once per message, loosest (day, minute, subject)','(select dt,hm,sk,bool_or(pre) pre,bool_or(mid) mid,bool_or(late) late,bool_or(rr) rr,bool_and(sf) sf,bool_and(so) so from g group by 1,2,3)')
row('once per message, without automated mail and officials','(select dt,hm,fk,sk,bool_or(pre) pre,bool_or(mid) mid,bool_or(late) late,bool_or(rr) rr,bool_and(sf) sf,bool_and(so) so from g where not auto_ and not gov group by 1,2,3,4)')
row('only officials','(select * from g where gov)');row('only automated mail','(select * from g where auto_)');row('July 1, 2008 to Aug. 10, 2019','(select * from g where mid)')
h=['cut','messages','before_2008_07_01','2008_07_01_to_2019_08_10','after_2019_08_10','after_the_conviction_pct','of_those_up_to_his_death_pct','reread_from_the_image','name_gone','name_gone_pct_of_reread','both_gone']
open(OUT+'/counts.tsv','w').write('\t'.join(h)+'\n'+''.join('\t'.join(map(str,r))+'\n' for r in R));print('\t'.join(h));[print(*r,sep=' | ') for r in R]

# 4. by year, by day, without the busiest days, his Gmail address by month
def out(n,h,r):open(OUT+'/'+n+'.tsv','w').write('\t'.join(h)+'\n'+''.join('\t'.join('' if v is None else str(v) for v in x)+'\n' for x in r))
ONE='(select dt,hm,fk,sk,bool_or(pre) pre,bool_or(rr) rr,bool_and(sf) sf,bool_and(so) so from g group by 1,2,3,4)';LOOSE='(select dt,hm,sk,bool_or(pre) pre,bool_and(sf) sf,bool_and(so) so from g group by 1,2,3)'
out('by_year',['year','files','once_per_message','once_per_message_loosest','name_blacked_out_loosest'],c.sql(f"select * from (select year(dt) y,count(*) from g group by 1) join (select year(dt) y,count(*) from {ONE} group by 1) using(y) join (select year(dt) y,count(*),sum((sf or so)::int) from {LOOSE} group by 1) using(y) order by 1").fetchall())
out('by_day',['date','files','once_per_message'],c.sql(f"select * from (select dt,count(*) from g group by 1) join (select dt,count(*) from {ONE} group by 1) using(dt) order by 1").fetchall())
out('by_dataset',['dataset','files','files_before','name_blacked_out'],c.sql("select dataset,count(*),sum(pre::int),sum((sf or so)::int) from g group by 1 order by 2 desc,1").fetchall())
r=[]
for k in(0,100,500,1000):
    x=[k]
    for s in('g',ONE):x+=c.sql(f"with d as (select dt,count(*) n from {s} group by 1 order by 2 desc,1 limit {k}) select count(*),sum(pre::int),round(100-100.0*sum(pre::int)/count(*),2) from {s} where dt not in (select dt from d)").fetchone()
    r.append(x)
out('without_the_busiest_days',['busiest_days_left_out','files','files_before','files_after_pct','once_per_message','once_before','once_after_pct'],r)
J="regexp_matches(f||' '||o,'(?i)jeevacation')"
out('gmail_address_by_month',['month','files'],c.sql(f"select strftime(dt,'%Y-%m') m,count(*) from g where {J} and dt<'2010-01-01' group by 1 order by 1").fetchall())
n=c.sql(f"select count(*),sum((d<>'')::int) from '{TMP}/headers.parquet'").fetchone();g=c.sql('select count(*) from g').fetchone()[0];t=c.sql(f"select (select count(*) from '{DATA}/documents/*.parquet'),(select count(*) from '{DATA}/reread_documents/*.parquet' where all_pages_valid)").fetchone()
out('documents_read',['what','documents'],[('rows in the layer documents',t[0]),('rows in reread_documents with all pages valid',t[1]),('with a From line near the top',n[0]),('of these, with a readable date',g),('without a readable date',n[0]-n[1]),('with a date outside 1990 to 2026',n[1]-g)])
print('tables written to',OUT,'| working file left in',TMP)
