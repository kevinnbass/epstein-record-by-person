"""Rebuilds tables/by_day.tsv from the public dataset kabasshouse/epstein-data.

    python3 build/extract.py --data <folder that holds documents/ and reread_documents/> [--out tables]

Needs duckdb. How a mail is read:
 1. A document counts as mail when its first 1,600 characters have a "From:" line. Where the dataset has a text read again from the page image (all_pages_valid), that text is used.
 2. Its date is the first date within 420 characters after the first "Sent:" or "Date:" label, its time the first time behind that label (printed_time.py). An hour of 24 or more or a minute of 60 or more is a bad scan and counts as no time.
 3. It is from his account when his Gmail address stands on the From line. It is an answer to his account when the address stands on the To line and not on the From line, and the subject begins with Re:. A readable answer also has a sender with at least four letters, no bar on the From line, none of his own names and addresses, and no word of automatic mail.
 4. The day is the day in New York. Times go to universal time first (clock.py), then four hours back.
A day counts once, however many copies of its emails there are. So no copy can change a number here.
No name, sender, subject or document number is written to any table."""
import argparse,duckdb,os,sys,datetime as D
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from clock import clock
from printed_time import time_sql
def rows(c,DATA):
    """fills table m: one row a mail with his address on the From or To line"""
    LAB='from|to|cc|bcc|subject|sent|date|attachments|importance|inline-images|reply-to'
    V=lambda k:f"trim(coalesce(nullif(trim(regexp_extract(s,'(?im)^[ >*]*(?:{k})[ *]*:([^\\n]*)',1)),''),case when not regexp_matches(regexp_extract(s,'(?im)^[ >*]*(?:{k})[ *]*:[ \\t]*\\n+[ \\t]*([^\\n]+)',1),'(?i)^[ >*]*({LAB})[ *]*:') then regexp_extract(s,'(?im)^[ >*]*(?:{k})[ *]*:[ \\t]*\\n+[ \\t]*([^\\n]+)',1) end,''))"
    MO='(?:jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*';DT=f"(?i)(\\b\\d{{1,2}}(?:st|nd|rd|th)?[ -]+{MO}\\.?,?[ -]+(?:19|20)\\d\\d|\\b{MO}\\.?[ -]+\\d{{1,2}}(?:st|nd|rd|th)?,?[ -]+(?:19|20)\\d\\d|\\b\\d{{1,2}}/\\d{{1,2}}/(?:19|20)?\\d\\d\\b|\\b(?:19|20)\\d\\d-\\d\\d-\\d\\d)"
    c.sql(f"""create or replace temp table h as with x as (select d.file_key,coalesce(case when r.all_pages_valid then nullif(r.full_text,'') end,d.full_text) tx from '{DATA}/documents/*.parquet' d left join (select file_key,all_pages_valid,full_text from '{DATA}/reread_documents/*.parquet') r using(file_key)),
y as (select file_key,left(tx,1600) s from x where regexp_matches(left(tx,1600),'(?im)^[ >*]*from[ *]*:') and regexp_matches(left(tx,1600),'(?i)jeevacation')),
z as (select *,regexp_extract(s,'(?ims)^[ >*]*(?:sent|date)[ *]*:(.{{0,420}})',1) a from y)
select file_key,{V('from')} f,{V('to')} o,{V('subject')} su,lower(regexp_extract(a,'{DT}',1)) l,{time_sql('a')} from z""")
    N="'janfebmaraprmayjunjulaugsepoctnovdec'"
    c.sql(f"""create or replace temp table m0 as with z as (select *,case when l~'.*[a-z]{{3}}.*' then regexp_extract(l,'((?:19|20)\\d\\d)',1) when l like '%/%' then (case when length(regexp_extract(l,'(\\d+)$',1))=2 then '20'||regexp_extract(l,'(\\d+)$',1) else regexp_extract(l,'(\\d+)$',1) end) else left(l,4) end y,
case when l~'.*[a-z]{{3}}.*' then lpad(cast((position(regexp_extract(l,'(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)',1) in {N})+2)//3 as varchar),2,'0') when l like '%/%' then lpad(regexp_extract(l,'^(\\d+)',1),2,'0') else substr(l,6,2) end m,
case when l~'.*[a-z]{{3}}.*' then lpad(regexp_extract(l,'(?:^|[^\\d])(\\d{{1,2}})(?:st|nd|rd|th)?(?:[^\\d]|$)',1),2,'0') when l like '%/%' then lpad(regexp_extract(l,'/(\\d+)/',1),2,'0') else substr(l,9,2) end dd from h where l<>''),
w as (select file_key,f,o,su,tz,ap,try_cast(y||'-'||m||'-'||dd as date) dt,try_cast(split_part(hm,':',1) as int) hh0,try_cast(split_part(hm,':',2) as int) mi0,try_cast(nullif(split_part(hm,':',3),'') as int) se from z)
select *,case when hh0<24 and mi0<60 then hh0 end hh,case when hh0<24 and mi0<60 then mi0 end mi,'' sk,'' b30 from w where dt between '1990-01-01' and '2026-12-31'""")
    c.sql(f"""create or replace table m as select file_key,f,o,su,dt,ap,tz,regexp_matches(f,'(?i)jeevacation') his,(not regexp_matches(f,'(?i)jeevacation') and regexp_matches(o,'(?i)jeevacation') and regexp_matches(su,'(?i)^\\W*(re|aw)\\s*:')) ans,
try_strptime(tk,'%Y%m%d%H%M') ut,tz in('+0000','+00:00','UTC','GMT','Z') isu from ({clock('m0')})""")
OWN=r"(?i)epstein|jeffrey|jeevac|jeeproj|jeeit|^\W*j\W*$|^\W*je\b|^\W*j\.? ?e?\b.{0,3}$|zorro|littlestjames"
AUTO=r"(?i)no-?_?\.?reply|do-?not-?reply|calendar|newsletter|news@|alerts?@|notif|marketing|promo|offers?@|mailer|itinerary|customer|service|updates?@|digest|subscri|linkedin|facebook|twitter|amazon|ebay|paypal|flipboard|quora|bloomberg|american express|fedex|airlines?|netflix|apple|itunes|times|journal|economist|post|google|youtube|instagram|out of (the )?office|automatic|auto-?reply|undeliver|delivery"
READABLE=rf"length(regexp_replace(regexp_replace(f,'(?i)\[?redacted\]?|<[^>]*>','','g'),'[^A-Za-z]','','g'))>=4 and not regexp_matches(f,'(?i)redacted|█|■') and not regexp_matches(f,'\d:\d\d|(?i)^\W*(sent|to|subject|date)\b') and not regexp_matches(f,'{OWN}') and not regexp_matches(f||' '||su,'{AUTO}')"
COLS=['date','files','minutes_with_mail','minutes_with_mail_universal_time_alone','files_by_the_date_as_printed','files_with_an_answer_to_his_account','of_these_with_a_readable_sender']
def table(c,z=4,keep='true'):
    """one row a day from July 22, 2009 to the day before his arrest, July 6, 2019"""
    n=(D.date(2019,7,6)-D.date(2009,7,22)).days
    return c.sql(f"""with d as (select date '2009-07-22'+i::int d from range({n}) t(i)),
a as (select coalesce(cast(ut-interval {z} hour as date),dt) d,ut,isu,his,ans,ans and {READABLE} rd from m where {keep}),
x as (select d,count(*) filter(his) n,count(distinct ut) filter(his) k,count(distinct ut) filter(his and isu) u,count(*) filter(ans) r,count(*) filter(rd) s from a group by 1),p as (select dt d,count(*) q from m where his group by 1)
select strftime(d.d,'%Y-%m-%d'),coalesce(n,0),coalesce(k,0),coalesce(u,0),coalesce(q,0),coalesce(r,0),coalesce(s,0) from d left join x using(d) left join p using(d) order by 1""").fetchall()
def run(days):
    """the longest run of days in a row in a list of (date, has mail)"""
    best=n=0;a=b=st=''
    for d,h in days:
        n,st=(n+1,st if n else d) if h else (0,'')
        if n>best:best,a,b=n,st,d
    return best,a,b,sum(not h for d,h in days)
def rules(c):
    """the same run, a day counted by other rules"""
    T=table(c);r=[('day in New York, every file',run([(x[0],x[1]) for x in T])),('day in New York, files in universal time alone',run([(x[0],x[3]) for x in T])),('the date as printed, no clock',run([(x[0],x[4]) for x in T]))]
    for n,z in(('day in universal time, every file',0),('day in Los Angeles, every file',7)):r.append((n,run([(x[0],x[1]) for x in table(c,z)])))
    r+=[(f'day in New York, files in universal time alone, at least {k} different minutes',run([(x[0],x[3]>=k) for x in T])) for k in(2,3)]
    return r
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--data',required=True);p.add_argument('--out',default=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','tables'));p.add_argument('--db',default=':memory:');a=p.parse_args()
    c=duckdb.connect(a.db);c.sql("set memory_limit='4GB'");c.sql("set threads=4");c.sql("set preserve_insertion_order=false")
    rows(c,a.data.rstrip('/'))
    with open(a.out+'/by_day.tsv','w') as o:o.write('\t'.join(COLS)+'\n'+''.join('\t'.join(map(str,r))+'\n' for r in table(c)))
    with open(a.out+'/other_rules.tsv','w') as o:o.write('a_day_counts_when\tlongest_run_days\tfrom\tto\tdays_without_mail_before_his_arrest\n'+''.join(n+'\t'+'\t'.join(map(str,r))+'\n' for n,r in rules(c)))
    print('mails with his address',c.sql('select count(*),count(*) filter(his),count(*) filter(ans) from m').fetchall()[0],'table written')
