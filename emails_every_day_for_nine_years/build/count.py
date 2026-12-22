"""The numbers of this page, from the tables. Writes tables/summary.tsv, by_year.tsv and holidays.tsv, or compares them with --check."""
import csv,sys,datetime as D
from pathlib import Path
T=Path(__file__).resolve().parent.parent/'tables';L=lambda n:list(csv.DictReader(open(T/(n+'.tsv'),encoding='utf-8'),delimiter='\t',quoting=csv.QUOTE_NONE));e=[]
R=L('by_day');O={r['a_day_counts_when']:r for r in L('other_rules')};K=[c for c in R[0] if c!='date'];d=[D.date.fromisoformat(r['date']) for r in R]
for r in R:
    for k in K:r[k]=int(r[k])
if d!=[D.date(2009,7,22)+D.timedelta(i) for i in range((D.date(2019,7,6)-D.date(2009,7,22)).days)]:e.append('the calendar has a hole')
def run(k):
    best=n=0;a=b=s=''
    for r in R:
        n,s=(n+1,s if n else r['date']) if r[k] else (0,'')
        if n>best:best,a,b=n,s,r['date']
    return str(best),a,b,str(sum(not r[k] for r in R))
for n,k in(('day in New York, every file','files'),('day in New York, files in universal time alone','minutes_with_mail_universal_time_alone'),('the date as printed, no clock','files_by_the_date_as_printed')):
    if tuple(O[n].values())[1:]!=run(k):e.append(f'other_rules, {n}: {run(k)}')
if {tuple(r.values())[1:4] for n,r in O.items() if 'at least' not in n}!={('3554','2009-07-22','2019-04-14')}:e.append('the run is not 3,554 days in every rule')
N=[r for r in R if '2009-07-22'<=r['date']<='2019-04-14'];B={r['date']:r for r in R}
for r in L('thin_days'):
    b=B[r['day']]
    if (int(r['files']),int(r['minutes_with_mail_all_forms']),int(r['minutes_in_universal_time']))!=(b['files'],b['minutes_with_mail'],b['minutes_with_mail_universal_time_alone']):e.append('thin day '+r['day'])
for r in N:
    if not r['of_these_with_a_readable_sender']<=r['files_with_an_answer_to_his_account']:e.append('answers '+r['date'])
med=lambda k:sorted(r[k] for r in N)[len(N)//2];has=lambda k:sum(r[k]>0 for r in N);E=[r['date'] for r in R if not r['files']]
ny=lambda y:max(D.date(y,11,x) for x in range(22,29) if D.date(y,11,x).weekday()==3)
H=[('Thanksgiving',ny(y)) for y in range(2009,2019)]+[('Christmas Day',D.date(y,12,25)) for y in range(2009,2019)]+[("New Year's Day",D.date(y,1,1)) for y in range(2010,2020)]
if not all(B[str(x)]['files'] for n,x in H):e.append('a holiday without mail')
out={'summary':[('what','value'),('days in a row with an email from his account',len(N)),('first and last of them',N[0]['date']+' and '+N[-1]['date']),('years, months and days that is','9 years, 8 months and 24 days'),('first day without',E[0]),('days without, from then to July 5, 2019, the day before his arrest',len(E)),('minutes with mail on the median day of the run, copies of one minute once',med('minutes_with_mail')),('days of the run with an answer to his account',has('files_with_an_answer_to_his_account')),('days of the run with an answer to his account from a sender who can be read, not himself, not automatic',has('of_these_with_a_readable_sender'))],
'by_year':[('year','days_in_the_table','days_with_mail_from_his_account','days_with_an_answer_to_his_account','of_these_with_a_readable_sender')]+[(y,len(q),*(sum(r[k]>0 for r in q) for k in('files','files_with_an_answer_to_his_account','of_these_with_a_readable_sender'))) for y in range(2009,2020) for q in[[r for r in R if r['date'][:4]==str(y)]]],
'holidays':[('day','date','minutes_with_mail_from_his_account')]+[(n,x,B[str(x)]['minutes_with_mail']) for n,x in H]}
if (D.date(2019,4,15)-D.date(2009,7,22)).days!=len(N):e.append('length of the run')
for n,t in out.items():
    s='\n'.join('\t'.join(map(str,r)) for r in t)+'\n';f=T/(n+'.tsv')
    if '--check' in sys.argv:
        if f.read_text(encoding='utf-8')!=s:e.append(n+'.tsv differs')
    else:f.write_text(s,encoding='utf-8')
    if n=='summary' and '--check' not in sys.argv:print(s)
print('count: PASS' if not e else 'count: FAIL '+'; '.join(e));sys.exit(bool(e))
