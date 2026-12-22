"""Sends made-up emails through the whole of extract.py and looks whether each is counted as it should be. Then plants a day and takes one away.

    python3 build/controls.py        (needs duckdb)"""
import csv,datetime as D,duckdb,os,sys,tempfile
H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,H)
import extract as X
from printed_time import time_sql
ok=True
def say(g,*w):
    global ok;ok&=bool(g);print('right' if g else 'WRONG',*w)
ME='Jeffrey Epstein <jeevacation@gmail.com>'
def mail(f,t,d,s='x',b='yes'):return f'From: {f}\nTo: {t}\nSubject: {s}\nDate: {d}\n\n{b}'
P=[('a',mail(ME,'A Friend <a@b.c>','Mon, 01 Mar 2010 15:00:10 +0000'),'one email'),
('b','From: '+ME+'\nSent: Monday, March 1, 2010 3:00 PM\nTo: A Friend\nSubject: x\n\nyes','its copy, with the time written in another form'),
('c',mail(ME,'A Friend <a@b.c>','Wed, 03 Mar 2010 02:30:00 +0000'),'at 2:30 in universal time, the evening before in New York'),
('d',mail('A Friend <a@b.c>',ME,'Thu, 04 Mar 2010 15:00:00 +0000','Re: x'),'an answer to his account'),
('e',mail('[REDACTED] <[REDACTED]>',ME,'Fri, 05 Mar 2010 15:00:00 +0000','Re: x'),'an answer with the sender blacked out'),
('g',mail('Jeffrey E. <other@b.c>',ME,'Sat, 06 Mar 2010 15:00:00 +0000','Re: x'),'an answer from another address of his own'),
('h',mail('Shop News <newsletter@b.c>',ME,'Sun, 07 Mar 2010 15:00:00 +0000','Re: your order'),'automatic mail'),
('i',mail('A Friend <a@b.c>','B Friend <b@b.c>','Mon, 08 Mar 2010 15:00:00 +0000'),'mail between other people'),
('j','From: '+ME+'\nSent: Tue 3/9/2010 36:53 PM\nTo: A Friend\nSubject: x\n\nyes','a bad scan, hour 36: the date counts, the time does not'),
('k',mail(ME,'A Friend <a@b.c>','Wed, 10 Mar 2010 15:00:00 +0000',b='yes\n\nOn Tue, Mar 9, 2010 at 9:47 PM, A Friend wrote:\n> no'),'a quoted line below with another time')]
B=tempfile.mkdtemp(prefix='every_day_');c=duckdb.connect()
for n in('documents','reread_documents'):os.mkdir(f'{B}/{n}')
c.sql("create table p(file_key varchar,full_text varchar)");c.executemany('insert into p values(?,?)',[x[:2] for x in P])
c.sql(f"copy p to '{B}/documents/p.parquet'");c.sql(f"copy (select file_key,true all_pages_valid,'' full_text from p where false) to '{B}/reread_documents/p.parquet'")
X.rows(c,B);T={r[0]:r[1:] for r in X.table(c)}
for d,want,w in(('2010-03-01',(2,1,1,2,0,0),'an email and its copy: two files, one minute, one day'),('2010-03-02',(1,1,1,0,0,0),'mail at 2:30 in universal time belongs to the evening before in New York'),('2010-03-03',(0,0,0,1,0,0),'and to the next day by the date as printed'),('2010-03-04',(0,0,0,0,1,1),'an answer is no mail from his account'),('2010-03-05',(0,0,0,0,1,0),'a blacked-out sender is no readable one'),('2010-03-06',(0,0,0,0,1,0),'his own second address is no other person'),('2010-03-07',(0,0,0,0,1,0),'automatic mail is no person'),('2010-03-08',(0,0,0,0,0,0),'mail between others counts nowhere'),('2010-03-09',(1,0,0,1,0,0),'hour 36 is no time'),('2010-03-10',(1,1,1,1,0,0),'a quoted time below changes nothing')):say(T[d]==want,w,T[d])
for a,want in(('Mon, 01 Mar 2010 12:08:33 +0000\nyes\nOn Mon, Mar 1, 2010 at 7:47 AM wrote',('12:08:33','','+0000')),('Friday, March 5, 2010 10:03 AM\nTo: x\nDate: Fri, 5 Mar 2010 09:58:01 -0400',('10:03','A','')),('March 9, 2010 7:42 AM EDT',('7:42','A','EDT'))):say(c.execute(f"select {time_sql('a')} from (select ? a)",[a]).fetchall()[0]==want,'printed time:',a.split('\n')[0])
R=[(r['date'],int(r['files'])) for r in csv.DictReader(open(H+'/../tables/by_day.tsv'),delimiter='\t')];r0=X.run(R)
say(r0[:3]==(3554,'2009-07-22','2019-04-14'),'the run of the page',r0)
r=X.run([(d,h or d=='2019-04-15') for d,h in R]);say(r[0]==3568 and r[2]=='2019-04-28','one email planted on April 15, 2019 makes the run longer',r)
r=X.run([(d,h and d!='2014-05-05') for d,h in R]);say(r[0]<3554 and r[3]==11,'one day of 2014 taken away breaks it',r)
print('controls: PASS' if ok else 'controls: FAIL');sys.exit(not ok)
