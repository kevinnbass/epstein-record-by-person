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
from printed_time import time_sql
for a,want in(('Sat, 13 Apr 2019 12:08:33 +0000\nyes\nOn Sat, Apr 13, 2019 at 7:47 AM wrote',('12:08:33','','+0000')),('Fri, 12 Apr 2019 09:47:23 +0000\nOn Apr 12, 2019 at 5:22 PM -0400',('09:47:23','','+0000')),('Friday, May 6, 2016 10:03 AM\nTo: x\nDate: Fri, 6 May 2016 09:58:01 -0400',('10:03','A','')),('Sun 8/19/2012 3:31:56 PM',('3:31:56','P','')),('June 9, 2009 7:42 AM EDT',('7:42','A','EDT'))):
    r=c.execute(f"select {time_sql('a')} from (select ? a)",[a]).fetchone();g=r==want;ok&=g;print('right' if g else 'WRONG','printed time:',a.split(chr(10))[0],'with a quoted line below' if chr(10) in a else '','|',r)
print('controls: PASS' if ok else 'controls: FAIL');sys.exit(not ok)
