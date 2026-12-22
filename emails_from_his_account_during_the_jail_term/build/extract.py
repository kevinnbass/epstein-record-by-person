"""Rebuilds every table of this entry from the public dataset kabasshouse/epstein-data.

    python3 build/extract.py --data <folder that holds documents/ and reread_documents/> [--out tables]

Needs duckdb. A mail counts when its From line shows the address of Jeffrey Epstein's Gmail account and its time is from July 1, 2008 to July 21, 2009, Florida time. All times are put on one clock first (clock.py).
It writes one table, by_minute.tsv, every minute with mail and the number of files. build/count.py counts from there, from the files in universal time alone.
No recipient, subject or document number is written to any table."""
import argparse,duckdb,os,sys,tempfile
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from clock import clock
p=argparse.ArgumentParser();p.add_argument('--data',required=True);p.add_argument('--out',default=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','tables'));a=p.parse_args()
DATA=a.data.rstrip('/');OUT=a.out;TMP=tempfile.mkdtemp(prefix='epstein_mail_')
c=duckdb.connect();c.sql("set memory_limit='3GB'");c.sql("set threads=3");c.sql("set preserve_insertion_order=false")

# 1. header lines
LAB='from|to|cc|bcc|subject|sent|date|attachments|importance|inline-images|reply-to'
V=lambda k:f"trim(coalesce(nullif(trim(regexp_extract(s,'(?im)^[ >*]*(?:{k})[ *]*:([^\\n]*)',1)),''),case when not regexp_matches(regexp_extract(s,'(?im)^[ >*]*(?:{k})[ *]*:[ \\t]*\\n+[ \\t]*([^\\n]+)',1),'(?i)^[ >*]*({LAB})[ *]*:') then regexp_extract(s,'(?im)^[ >*]*(?:{k})[ *]*:[ \\t]*\\n+[ \\t]*([^\\n]+)',1) end,''))"
MO='(?:jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*';DT=f"(?i)(\\b\\d{{1,2}}(?:st|nd|rd|th)?[ -]+{MO}\\.?,?[ -]+(?:19|20)\\d\\d|\\b{MO}\\.?[ -]+\\d{{1,2}}(?:st|nd|rd|th)?,?[ -]+(?:19|20)\\d\\d|\\b\\d{{1,2}}/\\d{{1,2}}/(?:19|20)?\\d\\d\\b|\\b(?:19|20)\\d\\d-\\d\\d-\\d\\d)"
c.sql(f"""copy (with x as (select d.file_key,d.dataset,coalesce(case when r.all_pages_valid then nullif(r.full_text,'') end,d.full_text) tx,coalesce(r.all_pages_valid and nullif(r.full_text,'') is not null,false) rr from '{DATA}/documents/*.parquet' d left join (select file_key,all_pages_valid,full_text from '{DATA}/reread_documents/*.parquet') r using(file_key)),
y as (select file_key,dataset,rr,left(tx,1600) s,regexp_matches(tx,'(?i)unsubscribe|view (this|it) (e-?mail|message|newsletter)?.{{0,12}}(in|with) (your|a) (web )?browser|manage (your )?(e-?mail )?preferences|you (are receiving|received) this (e-?mail|message|newsletter) because|to stop receiving') bulk,regexp_replace(lower(regexp_replace(left(tx,2600),'(?is)^.*?subject[ *]*:[^\\n]*','')),'[^a-z0-9]','','g') bd,regexp_matches(tx,'(?i)^\\s*BEGIN:VCALENDAR|(?im)^\\s*(invitation|updated invitation|canceled event|cancelled event|accepted|declined|tentative)\\s*:') cal from x where regexp_matches(left(tx,1600),'(?im)^[ >*]*from[ *]*:')),
z as (select *,regexp_extract(s,'(?ims)^[ >*]*(?:sent|date)[ *]*:(.{{0,420}})',1) a from y)
select file_key,dataset,rr,bulk,cal,{V('from')} f,{V('to')} o,{V('subject')} su,regexp_extract(a,'{DT}',1) d,regexp_extract(a,'(\\d{{1,2}}:\\d\\d(?::\\d\\d)?)',1) hm,upper(regexp_extract(a,'\\d{{1,2}}:\\d\\d(?::\\d\\d)?\\s*([AaPp])\\.?[Mm]',1)) ap,regexp_extract(a,'\\d{{1,2}}:\\d\\d(?::\\d\\d)?\\s*(?:[AaPp]\\.?[Mm]\\.?)?\\s*\\(?(?:UTC|GMT)?\\s*([+-]\\d\\d:?\\d\\d|Z\\b|UTC|GMT|E[SD]T)',1) tz,left(bd,30) b30,regexp_matches(s,'(?i)@[a-z.]*(usdoj|justice|fbi|bop|dhs|ice|nypd|flsd|uscourts)[a-z.]*\\.?(gov|org)?|\\(USANYS\\)|\\(USAFLS\\)|\\(FBI\\)|\\(OIG\\)|\\(BOP\\)|\\(OPR\\)|\\(USMS\\)|\\((CRM|ODAG|OLA|OIP|PAO)\\)') gov,regexp_matches(s,'(?im)^[ >*]*from[ *]*:') hf,regexp_matches(s,'(?im)^[ >*]*to[ *]*:') ho from z) to '{TMP}/headers.parquet' (format parquet)""")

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
select file_key,dataset,rr,bulk,cal,gov,f,o,ho,hm,ap,tz,b30,dt,dt<'2008-07-01' pre,dt>='2008-07-01' and dt<='2019-08-10' mid,dt>'2019-08-10' late,regexp_replace(regexp_replace(lower(su),'^((re|fw|fwd|aw)\\s*:\\s*)+',''),'[^a-z0-9]','','g') sk,regexp_replace(regexp_replace(lower(f),'<.*','','g'),'[^a-z0-9]','','g') fk,
(f<>'' and regexp_matches(f,'{BAR}') and {let('f')}<2) fw,(ho and o<>'' and regexp_matches(o,'{BAR}') and {let('o')}<2) ow,f<>'' rf,(o<>'' or not ho) ro from w where dt between '1990-01-01' and '2026-12-31'""")
raw=lambda x:f"length(regexp_replace(regexp_replace({x},'{BAR}','','g'),'[^A-Za-z]','','g'))"
c.sql(f"""create table g1 as select *,(f<>'' and regexp_matches(f,'{BAR}') and {let('f')}=0) sf,(ho and o<>'' and regexp_matches(o,'{BAR}') and {let('o')}=0) so,(f<>'' and {raw('f')}>1) vf,(o<>'' and {raw('o')}>1) vo,(bulk or cal or regexp_matches(f,'{AUTO}')) auto_,
try_cast(split_part(hm,':',1) as int) hh,try_cast(split_part(hm,':',2) as int) mi,try_cast(nullif(split_part(hm,':',3),'') as int) se from g0""")
# one clock and the joining key, the same rule that build/controls.py tests
c.sql(f"create table g as {clock('g1')}")

# 3. mail from his account during the jail term
c.sql("""create table j as select *,cast(strptime(tk,'%Y%m%d%H%M')-interval 4 hour as date) fday from g where length(tk)=12 and regexp_matches(f,'(?i)jeevacation')""")
T="fday between '2008-07-01' and '2009-07-21'"
r=c.sql(f"select strftime(strptime(tk,'%Y%m%d%H%M')-interval 4 hour,'%Y-%m-%d %H:%M') m,count(*),count(*) filter(where tz in('+0000','+00:00','UTC','GMT','Z')) from j where {T} group by 1 order by 1").fetchall()
open(OUT+'/by_minute.tsv','w').write('minute_florida_summer_time\tfiles\tof_these_in_universal_time\n'+''.join(f'{a}\t{b}\t{u}\n' for a,b,u in r));print(len(r),'minutes',sum(x[1] for x in r),'files')
print('tables written to',OUT,'| working file left in',TMP)
