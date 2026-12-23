"""The numbers of this page, from its tables. Writes tables/summary.tsv and tables/by_year.tsv, or compares them with --check. Needs no other file and no network."""
import csv,sys,datetime as D
from pathlib import Path
T=Path(__file__).resolve().parent.parent/'tables'; L=lambda n:list(csv.DictReader(open(T/(n+'.tsv'),encoding='utf-8'),delimiter='\t',quoting=csv.QUOTE_NONE)); e=[]
M,R,Q,S=L('messages_with_epstein'),L('days_with_a_message'),L('quotations'),L('sources'); K=('from her','to her','one of each'); day=D.date.fromisoformat
if [r['message_day'] for r in M]!=sorted(r['message_day'] for r in M) or {r['direction'] for r in M}!=set(K): e.append('messages_with_epstein.tsv')
days=sorted({r['message_day'] for r in M})
if [r['message_day'] for r in R]!=days: e.append('the days of the two tables differ')
for r in R:
    of=[m['direction'] for m in M if m['message_day']==r['message_day']]
    if [int(r[x]) for x in('messages','from_her','to_her','one_of_each')]!=[len(of)]+[of.count(k) for k in K]: e.append('day '+r['message_day'])
if any((m['message_day']>'2018-11-28')!=(m['after_november_28_2018']=='yes') for m in M): e.append('after November 28, 2018')
run=[r['message_day'] for r in R if r['march_1_to_april_9_2019']=='yes']
if run!=[str(D.date(2019,3,1)+D.timedelta(i)) for i in range(40)]: e.append('March 1 to April 9, 2019')
if len({q['id'] for q in Q})!=len(Q) or {q['source_id'] for q in Q}-{s['source_id'] for s in S}: e.append('quotations.tsv or sources.tsv')
span=(day(days[-1])-day(days[0])).days+1; after=[m for m in M if m['after_november_28_2018']=='yes']; n=lambda k:sum(m['direction']==k for m in M)
out={'summary':[('what','value'),('different messages between the two, at least',len(M)),('of these from her to him',n('from her')),('of these from him to her',n('to her')),('two that cannot be told apart from copies, one in each direction, counted as one',n('one of each')),('different days with a message, at least',len(days)),('first day and last day',days[0]+' and '+days[-1]),('days from the first to the last',span),('share of these days with a message',f'{100*len(days)/span:.1f} percent'),('messages after November 28, 2018',len(after)),('days with these',len({m['message_day'] for m in after})),('days in a row, March 1 to April 9, 2019',len(run)),('messages on these',sum(m['message_day'] in run for m in M))],
'by_year':[('year','messages','days_with_a_message')]+[(y,sum(m['message_day'][:4]==str(y) for m in M),sum(d[:4]==str(y) for d in days)) for y in range(2014,2020)]}
for name,t in out.items():
    s='\n'.join('\t'.join(map(str,r)) for r in t)+'\n'; f=T/(name+'.tsv')
    if '--check' in sys.argv:
        if not f.exists() or f.read_text(encoding='utf-8')!=s: e.append(name+'.tsv differs')
    else: f.write_text(s,encoding='utf-8')
print('count: PASS' if not e else 'count: FAIL '+'; '.join(e)); sys.exit(bool(e))
