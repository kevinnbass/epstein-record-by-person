"""Plants copies of one email with the time written in other ways and looks whether the joining catches them, and near misses that it must keep apart.

    python3 build/controls.py"""
import duckdb,os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from clock import clock
from whole_hours import possible_copy
c=duckdb.connect()
def run(rows):
    c.sql("create or replace table p(dt date,hh int,mi int,se int,ap varchar,tz varchar,sk varchar,b30 varchar,hm varchar)");c.executemany("insert into p values(?,?,?,?,?,?,?,?,?)",rows)
    return c.sql(f"select count(distinct (tk,k)),count(distinct tk),count(distinct (dt,hm,sk)) from ({clock('p')})").fetchone()
A=('2008-07-01',19,0,31,'','+0000','lunch','seeyouatone','19:00:31');ok=True
for name,b,want in(
 ('19:00:31 +0000 and 7:01 PM, one email',('2008-07-01',7,1,None,'P','','lunch','seeyouatone','7:01'),(1,1)),
 ('19:00:31 +0000 and 7:00:31 PM, one email',('2008-07-01',7,0,31,'P','','lunch','seeyouatone','7:00:31'),(1,1)),
 ('19:00:31 +0000 and 3:01 PM EDT, one email',('2008-07-01',3,1,None,'P','EDT','lunch','seeyouatone','3:01'),(1,1)),
 ('no subject on either, same words, one email',None,(1,1)),
 ('another subject in the same minute, two emails, one minute',('2008-07-01',7,1,None,'P','','dinner','other','7:01'),(2,1)),
 ('five minutes later, two emails',('2008-07-01',7,6,None,'P','','lunch','seeyouatone','7:06'),(2,2)),
 ('the next day, two emails',('2008-07-02',7,1,None,'P','','lunch','seeyouatone','7:01'),(2,2))):
    a=A
    if b is None:a=(*A[:6],'',*A[7:]);b=('2008-07-01',7,1,None,'P','','','seeyouatone','7:01')
    r=run([a,b]);g=r[:2]==want;ok&=g;print('right' if g else 'WRONG',name,'| emails',r[0],'minutes',r[1],'| on the time as printed',r[2])
old=run([A,('2008-07-01',7,1,None,'P','','lunch','seeyouatone','7:01')])[2];ok&=old==2;print('right' if old==2 else 'WRONG','the first version, joined on the time as printed, takes the first pair for two emails')
h=lambda t:int(t[:2])*60+int(t[3:]);U={h('19:00')}
for name,t,want in(('a file with an unshifted clock, 19:00, can be the copy','19:00',True),('a file five hours away, 14:00, can be the copy','14:00',True),('a file four hours away with seconds rounded up, 15:01, can be the copy','15:01',True),('a file at 14:20 cannot','14:20',False),('a file fifteen hours away, 04:00, cannot','04:00',False)):
    g=possible_copy(h(t),U)==want;ok&=g;print('right' if g else 'WRONG','whole hours:',name)
print('controls: PASS' if ok else 'controls: FAIL');sys.exit(not ok)
