"""A count that shares no code with extract.py. It never joins two forms of time. Each form is counted alone, all mail of one minute as ONE. Then the minutes of the local forms are added that cannot be a copy of a mail in universal time (whole_hours.py).

    python3 build/third_count.py --data <folder that holds documents/ and reread_documents/> [--out tables]

Writes tables/third_count.tsv."""
import argparse,duckdb,os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from whole_hours import possible_copy
p=argparse.ArgumentParser();p.add_argument('--data',required=True);p.add_argument('--out',default=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','tables'));a=p.parse_args();B=a.data.rstrip('/')
c=duckdb.connect();c.sql("set memory_limit='6GB'");c.sql("set threads=4");c.sql("set preserve_insertion_order=false")
D1="([A-Z][a-z]{2})[a-z]*\\.?,? +(\\d{1,2}),? +((?:19|20)\\d\\d)";D2="(\\d{1,2}) +([A-Z][a-z]{2})[a-z]* +((?:19|20)\\d\\d)";x=lambda r,i:f"regexp_extract(d,'{r}',{i})"
c.sql(f"""create table g as with s as (select left(coalesce(r.full_text,d.full_text),1500) s from '{B}/documents/*.parquet' d left join (select file_key,full_text from '{B}/reread_documents/*.parquet' where all_pages_valid and length(full_text)>0) r using(file_key)),
y as (select regexp_extract(s,'(?im)^[ >*]*(?:sent|date)[ *]*:[ \\t]*([^\\n]{{6,120}})',1) d from s where regexp_matches(s,'(?im)^[ >*]*from[ *]*:')),
z as (select coalesce(try_strptime({x(D1,1)}||' '||{x(D1,2)}||' '||{x(D1,3)},'%b %d %Y'),try_strptime({x(D2,2)}||' '||{x(D2,1)}||' '||{x(D2,3)},'%b %d %Y'),try_strptime(regexp_extract(d,'(\\d{{1,2}}/\\d{{1,2}}/(?:19|20)\\d\\d)',1),'%m/%d/%Y')) dt,
try_cast(regexp_extract(d,'(\\d{{1,2}}):(\\d\\d)',1) as int) h,try_cast(regexp_extract(d,'(\\d{{1,2}}):(\\d\\d)',2) as int) mi,upper(regexp_extract(d,':\\d\\d(?::\\d\\d)? *([AaPp])\\.?[Mm]',1)) ap,
case when regexp_matches(d,'[+-]0000|GMT|UTC') then 'utc' when regexp_matches(d,'[+-]\\d{{4}}') then 'offset' when regexp_matches(d,'(?i):\\d\\d(:\\d\\d)? *[ap]\\.?m') then 'ampm' else 'other' end form from y)
select form,dt,epoch(dt)::bigint//60+(case when ap='P' then h%12+12 when ap='A' then h%12 else h end)*60+mi m from z where dt between '1990-01-01' and '2026-12-31' and mi is not null and h<=24""")
get=lambda w:{int(r[0]):r[1] for r in c.sql(f"select m,min(dt)<='2008-06-30' from g where {w} group by 1").fetchall()}
U,A,L=get("form='utc'"),get("form='ampm'"),get("form<>'utc'");o=['counted\tminutes_with_mail\tafter_june_30_2008_pct']
def row(n,k,v):o.append(f'{n}\t{k}\t{100-100*v/k:.2f}')
row('files in universal time alone',len(U),sum(U.values()));row('files with a.m. or p.m. alone',len(A),sum(A.values()))
F=[m for m in L if not possible_copy(m,U)];row('universal time, and what cannot be a copy of it at any whole hour up to 14',len(U)+len(F),sum(U.values())+sum(L[m] for m in F))
F=[m for m in L if not possible_copy(m,U,(0,4,5))];row('universal time, and what cannot be a copy of it with no shift or New York time',len(U)+len(F),sum(U.values())+sum(L[m] for m in F))
t='\n'.join(o)+'\n';open(os.path.join(a.out,'third_count.tsv'),'w').write(t);print(t)
