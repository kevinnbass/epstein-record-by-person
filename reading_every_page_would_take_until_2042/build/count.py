"""python3 -IB build/count.py --check   works out this page again from its tables."""
import csv,datetime as D
from pathlib import Path
P=Path(__file__).resolve().parents[1];rd=lambda n:list(csv.DictReader(open(P/'tables'/f'{n}.tsv',encoding='utf-8'),delimiter='\t'));S,M,W=map(rd,('by_data_set','by_month','the_reading_time'));R=(P/'README.md').read_text(encoding='utf-8');L=(P/'LIMITS.md').read_text(encoding='utf-8')
def ok(c,w):
    if not c:raise SystemExit('count: FAIL '+w)
one=lambda t,x,w:ok(t.count(x)==1,w);days=lambda p:-(-p//480);last=lambda p:D.date(2027,1,1)+D.timedelta(days=days(p)-1);y=lambda p:f'{days(p)/365.25:.1f}'
T=sum(int(s['pages']) for s in S);ok([s['data_set'] for s in S]==[str(i) for i in range(1,13)],'twelve sets');ok(all(s['pages']==s['pages_by_the_second_list'] for s in S),'both lists');ok(all(len(s[k])==64 for s in S for k in('sha256_of_the_first_list','sha256_of_the_second_list')),'hashes')
for s in S:p=int(s['pages']);one(R,f"\n| {s['data_set']} | {int(s['files']):,} | {p:,} | {y(p) if p>=17532 else 'under 0.1'} |\n",'set '+s['data_set'])
one(R,f'| Pages in the twelve data sets | {T:,} |\n','pages');one(R,'| Pages a day, one a minute for eight hours | 480 |\n','a day');ok(60*8==480,'eight hours');one(R,f'| Days of reading, no weekend and no holiday | {days(T):,} |\n','days');one(R,f'\n| Years | {y(T)} |\n','years');one(R,f'Together they have {T:,} pages.','pages in the text');one(R,f'Both give {T:,}.','both')
ok(last(T).year==2042 and last(T).month in(6,7,8),'summer');ok(R.startswith('# At a page a minute, eight hours a day, every single day, reading the Epstein files takes until the summer of 2042\n'),'title');one(L,f"the last pages come on {last(T).strftime('%B')} {last(T).day}, 2042, day {days(T):,}.",'last day');ok((last(T)-D.timedelta(days=1)).month==7,'July')
ok(len(W)==1 and W[0]=={'pages':str(T),'pages_a_day':'480','days':str(days(T)),'years':y(T),'first_day':'2027-01-01','still_reading_in':'summer of 2042'},'the reading time');one(R,'\nEven with every text read only once, it takes into the 2040s.\n','every text once');one(L,'still comes to more than nine years.','the harshest count')
left=T;ok(len(M)==192 and M[0]['month']=='2027-01' and M[-1]['month']=='2042-12','months')
for i,m in enumerate(M):
    f=D.date(2027+i//12,i%12+1,1);n=(D.date(f.year+f.month//12,f.month%12+1,1)-f).days;r=min(left,480*n);left-=r;ok((m['month'],int(m['days']),int(m['pages_read']),int(m['pages_left']))==(f.strftime('%Y-%m'),n,r,left),m['month']);ok(m['on_the_card']==('summer of 2042' if f.year==2042 and f.month in(6,7,8) else 'filled' if r==480*n else 'open'),'card '+m['month'])
ok(left==0,'nothing left');print(f'{T:,} pages, {days(T):,} days, {y(T)} years');print('count: PASS')
