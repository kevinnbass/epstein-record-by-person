"""The numbers of this page, from the tables. Writes tables/summary.tsv, or compares it with --check. Also adds up the tables against each other."""
import csv,sys
from pathlib import Path
T=Path(__file__).resolve().parent.parent/'tables';L=lambda n:list(csv.DictReader(open(T/(n+'.tsv'),encoding='utf-8'),delimiter='\t',quoting=csv.QUOTE_NONE))
C={r['cut']:r for r in L('counts')};Y=L('by_year');D=L('by_day');W=L('without_the_busiest_days');G=L('gmail_address_by_month');H=L('third_count');S=L('by_dataset');I=lambda r,k:int(r[k]);e=[]
F=C['every file'];J=next(C[k] for k in C if k.startswith('copies joined: '));M=next(C[k] for k in C if k.startswith('all mail of one minute'));A=[r for k,r in C.items() if not k.startswith('only')]
def same(what,a,b):
    if a!=b:e.append(f'{what}: {a} is not {b}')
for r in C.values():same('three periods of '+r['cut'],I(r,'up_to_june_30_2008')+I(r,'july_1_2008_to_aug_10_2019')+I(r,'after_his_death'),I(r,'emails'))
for k,r in(('files',F),('copies_joined',J),('one_per_minute',M)):same('by_year '+k,sum(I(y,k) for y in Y),I(r,'emails'))
same('by_day files',sum(I(d,'files') for d in D),I(F,'emails'));same('by_day up to June 30, 2008',sum(I(d,'files') for d in D if d['date']<'2008-07-01'),I(F,'up_to_june_30_2008'));same('by_dataset files',sum(I(d,'files') for d in S),I(F,'emails'))
P=[float(r['after_june_30_2008_pct']) for r in A+H];Q=[float(w[k]) for w in W for k in('files_after_pct','copies_joined_after_pct','one_per_minute_after_pct')]
if not(99<=min(P) and max(P)<99.6 and min(Q)>=98.5):e.append('99 of 100')
b=[d for d in D if d['date']<'2008-07-01'];g=lambda m:next(x['files'] for x in G if x['month']==m);n=sum(I(d,'name_blacked_out') for d in S)
z=['what\tvalue',f"email files with a readable date, copies included\t{F['emails']}",f"of these up to June 30, 2008, and after\t{F['up_to_june_30_2008']} and {I(F,'emails')-I(F,'up_to_june_30_2008')}",f"after June 30, 2008, pct, lowest and highest of all ways of counting\t{min(P):.2f} to {max(P):.2f}",f"without the busiest days, lowest pct\t{min(Q):.2f}",f"files with the sender or recipient blacked out, copies included\t{n}",f"days with mail up to June 30, 2008, and after\t{len(b)} and {len(D)-len(b)}",f"the same by days, pct after\t{100*(len(D)-len(b))/len(D):.2f}",f"files on his Gmail address dated up to June 2008, in July 2008, in April 2009\t{sum(int(x['files']) for x in G if x['month']<'2008-07')}, {g('2008-07')}, {g('2009-04')}"]
t='\n'.join(z)+'\n'
if '--check' in sys.argv:
    if (T/'summary.tsv').read_text(encoding='utf-8')!=t:e.append('summary.tsv differs')
    print('count: PASS' if not e else 'count: FAIL '+'; '.join(e));sys.exit(bool(e))
if e:sys.exit('count: FAIL '+'; '.join(e))
(T/'summary.tsv').write_text(t,encoding='utf-8');print(t)
