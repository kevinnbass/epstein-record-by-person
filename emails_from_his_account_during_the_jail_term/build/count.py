"""Counts tables/by_minute.tsv and writes tables/counts.tsv and tables/by_month.tsv, or compares them with --check.  python3 -IB build/count.py --check
THE FLOOR: only files that print universal time (+0000), all mail of one minute as one. These files share one clock, so two different minutes are two different emails. Files with any other form of time can be copies of them and are left out."""
import csv,sys
from pathlib import Path
P=Path(__file__).resolve().parent.parent/'tables'
def floor(rows):return sorted({r['minute_florida_summer_time'] for r in rows if int(r['of_these_in_universal_time'])>0})
def main():
    M=list(csv.DictReader(open(P/'by_minute.tsv',encoding='utf-8'),delimiter='\t'));K=floor(M);S=[(r['minute_florida_summer_time'],int(r['files'])) for r in M];e=[]
    o=['part_of_the_term\tfiles_copies_included\tfloor_of_different_emails\tdays_with_mail'];h={}
    for t,x,y in(('the whole term, July 1, 2008 to July 21, 2009','2008-07-01','2009-07-22'),('before work release, July 1 to October 9, 2008','2008-07-01','2008-10-10'),('on work release, up to the letter of November 24, 2008','2008-10-10','2008-11-25'),('on work release, after the letter','2008-11-25','2009-07-22')):
        h[t]=sum(x<=m<y for m in K);o.append(f"{t}\t{sum(n for m,n in S if x<=m<y)}\t{h[t]}\t{len({m[:10] for m,n in S if x<=m<y})}")
    q=['month\tfiles_copies_included\tfloor_of_different_emails']+[f"{g}\t{sum(n for m,n in S if m[:7]==g)}\t{sum(m[:7]==g for m in K)}" for g in sorted({m[:7] for m,n in S})]
    v=list(h.values())
    if v[0]!=len(K) or sum(v[1:])!=v[0]:e.append('the parts')
    if S[0][0]<'2008-07-01' or S[-1][0]>='2009-07-22':e.append('the term')
    if v[0]<=1500:e.append('more than 1,500')
    if v[3]/v[0]<.9:e.append('almost all after the letter')
    for f,l in(('counts',o),('by_month',q)):
        t='\n'.join(l)+'\n';p=P/(f+'.tsv')
        if '--check' in sys.argv:e+=[] if p.read_text(encoding='utf-8')==t else [f]
        else:p.write_text(t,encoding='utf-8');print(t)
    print('count: PASS' if not e else 'count: FAIL '+', '.join(e));return bool(e)
if __name__=='__main__':sys.exit(main())
