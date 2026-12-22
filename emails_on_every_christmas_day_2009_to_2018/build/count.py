"""python3 -IB build/count.py --check   holds the ten days against the table of the page on every day."""
import csv,hashlib,re
from pathlib import Path
P=Path(__file__).resolve().parents[1];A=P.parent/'emails_every_day_for_nine_years/tables';rd=lambda p:list(csv.DictReader(open(p,encoding='utf-8'),delimiter='\t'))
def ok(c,w):
    if not c:raise SystemExit('count: FAIL '+w)
T=rd(P/'tables/ten_christmas_days.tsv');S=rd(P/'sources.tsv');R=(P/'README.md').read_text(encoding='utf-8');L=(P/'LIMITS.md').read_text(encoding='utf-8')
ok([t['christmas_day'] for t in T]==[f'{y}-12-25' for y in range(2009,2019)],'ten Christmas Days');ok(all(v=='yes' for t in T for k,v in t.items() if k!='christmas_day'),'all ten')
ok((A/'by_day.tsv').is_file(),'the page on every day has to lie beside this one');ok([hashlib.sha256((A/n).read_bytes()).hexdigest() for n in('by_day.tsv','the_registry.tsv')]==[s['sha256'] for s in S],'the other page is another version')
D={r['date']:r for r in rd(A/'by_day.tsv')}
for t in T:
    r=D.get(t['christmas_day']);ok(r and all(int(r[k])>0 for k in('minutes_with_mail','minutes_with_mail_universal_time_alone','files_by_the_date_as_printed')),'no email on '+t['christmas_day']);ok(f"| December 25, {t['christmas_day'][:4]} | yes | yes |" in R,'row '+t['christmas_day'])
G=rd(A/'the_registry.tsv');ok(G[0]['date']=='2009-07-22' and 'he registered as a sexual offender' in G[0]['words'] and any('never failed to register' in g['words'] for g in G),'the registry')
ok(R.startswith("# Jeffrey Epstein's account sent emails on every single Christmas Day from 2009 to 2018\n") and R.count('| yes | yes |')==10 and 'on all ten of them' in R and 'July 22, 2009, for life' in L,'the words');print('ten Christmas Days');print('count: PASS')
