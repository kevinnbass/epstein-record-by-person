"""The numbers of this page, from its tables. Writes tables/summary.tsv, or compares it with --check. Needs no other file and no network."""
import csv,sys,datetime as D
from pathlib import Path
T=Path(__file__).resolve().parent.parent/'tables'; L=lambda n:list(csv.DictReader(open(T/(n+'.tsv'),encoding='utf-8'),delimiter='\t',quoting=csv.QUOTE_NONE)); e=[]
G,R,F,V,A,Q,S=(L(n) for n in('gifts','late_report','fines','primary_2014','all_donations','quotations','sources')); day=D.date.fromisoformat
usd=lambda rows:sum(int(r['usd']) for r in rows); own=[g for g in G if g['giver']=='Jeffrey Epstein']; four=[g for g in G if g not in own]; y14=[g for g in G if g['for']=='the campaign of 2014']; line={r['line']:int(r['usd']) for r in R}; every={a['period']:int(a['usd']) for a in A}
if len(y14)!=4 or len({g['giver'] for g in four})!=4 or {g['giver'] for g in y14}!={g['giver'] for g in four} or {g['usd'] for g in y14}!={'2600'}: e.append('gifts.tsv, the four of 2014')
three=[g for g in y14 if g['source_id']=='S6']
if len(three)!=3 or any(line[g['giver']]!=int(g['usd']) for g in three) or line['The three together']!=usd(three): e.append('late_report.tsv, the three')
if line['Itemized, from people and companies']+line['Not itemized']+line['Party committees']+line['Other political committees']+line['The candidate']!=line['All contributions']: e.append('late_report.tsv, the sum')
ids={s['source_id'] for s in S}
if len({q['id'] for q in Q})!=len(Q) or ({r['source_id'] for t in(Q,G,F) for r in t}-ids): e.append('a source_id')
mail,primary=day('2014-06-19'),day('2014-08-02'); late=next(f for f in F if f['case']=='AF 2829'); last=max(day(g['day'][-10:]) for g in y14); p=sum(int(v['stacey_plaskett']) for v in V); m=sum(int(v['shawn_michael_malone']) for v in V); pc=lambda a,b:f'{100*a/b:.1f} percent'
by=lambda c:usd(g for g in G if g['for']=='the campaign of '+c)
out=[('what','value'),('from Jeffrey Epstein himself, in dollars',usd(own)),('from the four people he named, in dollars',usd(four)),('together, in dollars',usd(G)),('from the four without the fourth person, in dollars',usd(g for g in four if g['giver']!='the fourth person')),('the same together with Epstein, in dollars',usd(g for g in G if g['giver']!='the fourth person')),('from the four in 2014, in dollars',usd(y14)),('days from the email to the last of the four gifts of 2014, at most',(last-mail).days),('days from the thank-you email to the gifts of August 4, 2016',(day('2016-08-04')-day('2016-07-25')).days),
('days from the primary to the late report',(day(late['came'])-primary).days),('share of the late report that came from three of the four',pc(line['The three together'],line['All contributions'])),('share of the four in all donations by name, June 20 to August 2, 2014',pc(usd(y14),every['June 20 to August 2, 2014'])),
('share of Epstein and the four in all donations by name, cycle of 2014',pc(by('2014'),every['cycle of 2014'])),('the same, cycle of 2016',pc(by('2016'),every['cycle of 2016'])),('the same, cycle of 2018',pc(by('2018'),every['cycle of 2018'])),
*[('all donations by name, '+k+', in dollars',v) for k,v in every.items()],('fines, in dollars, for reports and notices of 2014',sum(int(f['fine_usd']) for f in F if f['case']!='AF 2737')),('votes for Stacey Plaskett in the primary',p),('votes for Shawn-Michael Malone',m),('difference',p-m)]
s='\n'.join('\t'.join(map(str,r)) for r in out)+'\n'; f=T/'summary.tsv'
if '--check' in sys.argv:
    if not f.exists() or f.read_text(encoding='utf-8')!=s: e.append('summary.tsv differs')
else: f.write_text(s,encoding='utf-8')
print('count: PASS' if not e else 'count: FAIL '+'; '.join(e)); sys.exit(bool(e))
