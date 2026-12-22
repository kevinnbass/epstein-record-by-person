"""Plants copies of one email in other forms of time and looks whether the floor stays the same.  python3 build/controls.py   (needs duckdb)"""
import duckdb,os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from clock import clock
from count import floor
c=duckdb.connect();ok=True;U=('+0000','+00:00','UTC','GMT','Z')
def run(rows):
    c.sql("create or replace table p(dt date,hh int,mi int,se int,ap varchar,tz varchar,sk varchar,b30 varchar)");c.executemany("insert into p values(?,?,?,?,?,?,?,?)",[(*r,'a','a') for r in rows])
    return len(floor([{'minute_florida_summer_time':m,'of_these_in_universal_time':u} for m,u in c.sql(f"select tk,count(*) filter(where tz in {U}) from ({clock('p')}) group by 1").fetchall()]))
A=('2009-06-09',11,42,19,'','+0000')
for name,rows,want in(('one email',[A],1),('with a copy in another file, the same time',[A,A],1),('with a copy at 11:42 AM, the clock not shifted',[A,('2009-06-09',11,42,None,'A','')],1),('with a copy at 7:42 AM, four hours away, no zone',[A,('2009-06-09',7,42,None,'A','')],1),('with a copy at 6:42 AM, five hours away, no zone',[A,('2009-06-09',6,42,None,'A','')],1),('with a copy at 7:42 AM EDT',[A,('2009-06-09',7,42,None,'A','EDT')],1),('two emails in one minute count as one',[A,('2009-06-09',11,42,3,'','+0000')],1),('two emails five minutes apart',[A,('2009-06-09',11,47,19,'','+0000')],2),('a mail in another form alone is not counted',[('2009-06-09',7,42,None,'A','')],0)):
    r=run(rows);g=r==want;ok&=g;print('right' if g else 'WRONG',name,'|',r)
print('controls: PASS' if ok else 'controls: FAIL');sys.exit(not ok)
