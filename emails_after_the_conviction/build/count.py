"""The numbers of this page, from the tables that extract.py makes. Writes tables/summary.tsv, or compares it with --check. Also adds up the tables against each other."""
import csv,sys
from pathlib import Path
T=Path(__file__).resolve().parent.parent/'tables';L=lambda n:list(csv.DictReader(open(T/(n+'.tsv'),encoding='utf-8'),delimiter='\t',quoting=csv.QUOTE_NONE))
C={r['cut']:r for r in L('counts')};Y=L('by_year');D=L('by_day');W=L('without_the_busiest_days');G=L('gmail_address_by_month')
F=C['every file'];O=C['once per message (day, minute, sender, subject)'];S=C['once per message, loosest (day, minute, subject)'];M=(F,O,S);I=lambda r,k:int(r[k]);e=[]
def same(what,a,b):
    if a!=b:e.append(f'{what}: {a} is not {b}')
for r in C.values():same('three periods of '+r['cut'],I(r,'before_2008_07_01')+I(r,'2008_07_01_to_2019_08_10')+I(r,'after_2019_08_10'),I(r,'messages'))
for k,r in(('files',F),('once_per_message',O),('once_per_message_loosest',S)):same('by_year '+k,sum(I(y,k) for y in Y),I(r,'messages'))
same('by_year blacked out',sum(I(y,'name_blacked_out_loosest') for y in Y),I(S,'name_gone'))
for k,r in(('files',F),('once_per_message',O)):
    same('by_day '+k,sum(I(d,k) for d in D),I(r,'messages'));same('by_day before '+k,sum(I(d,k) for d in D if d['date']<'2008-07-01'),I(r,'before_2008_07_01'))
A=[C[k] for k in C if k.startswith(('every','without','once'))]
for r in A:
    if not 99.0<=float(r['after_the_conviction_pct'])<99.6:e.append('99 of 100: '+r['cut'])
for w in W:
    if not(98.5<=float(w['files_after_pct'])<99.6 and 98.5<=float(w['once_after_pct'])<99.6):e.append('busiest days')
y12=next(y for y in Y if y['year']=='2012');b=[d for d in D if d['date']<'2008-07-01'];pct=lambda a,b:f'{100*a/b:.2f}'
z=['what\tvalue',f"dated mail, files\t{F['messages']}",f"dated mail, once per message\t{O['messages']}",f"dated mail, once per message, loosest\t{S['messages']}",f"dated after June 30, 2008, pct, lowest and highest of the cuts\t{min(float(r['after_the_conviction_pct']) for r in A):.2f} to {max(float(r['after_the_conviction_pct']) for r in A):.2f}",f"up to June 30, 2008, files and once per message\t{F['before_2008_07_01']} and {O['before_2008_07_01']}",f"sender or recipient blacked out, files\t{F['name_gone']}",f"sender or recipient blacked out, once per message\t{O['name_gone']}",f"sender or recipient blacked out, once per message, loosest\t{S['name_gone']}",f"its share of the mail whose page image was read again, pct\t{S['name_gone_pct_of_reread']}",f"dated in 2012, files, once per message, loosest\t{y12['files']}, {y12['once_per_message']}, {y12['once_per_message_loosest']}",f"days with mail up to June 30, 2008, and after\t{len(b)} and {len(D)-len(b)}",f"the same by days, pct after\t{pct(len(D)-len(b),len(D))}",f"files on his Gmail address dated up to June 2008, in July 2008, in April 2009\t{sum(int(g['files']) for g in G if g['month']<'2008-07')}, {next(g['files'] for g in G if g['month']=='2008-07')}, {next(g['files'] for g in G if g['month']=='2009-04')}"]
t='\n'.join(z)+'\n'
if '--check' in sys.argv:
    if (T/'summary.tsv').read_text(encoding='utf-8')!=t:e.append('summary.tsv differs')
    print('count: PASS' if not e else 'count: FAIL '+'; '.join(e));sys.exit(bool(e))
if e:sys.exit('count: FAIL '+'; '.join(e))
(T/'summary.tsv').write_text(t,encoding='utf-8');print(t)
