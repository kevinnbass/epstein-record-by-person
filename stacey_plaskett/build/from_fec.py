"""Finds the donations of this page again in the Federal Election Commission's own bulk files.
Put indiv14.zip, indiv16.zip and indiv18.zip into one folder (addresses in the README, about 3.3 GB together), then:
python3 -IB build/from_fec.py --zips FOLDER"""
import csv,sys,zipfile
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
T=Path(__file__).resolve().parent.parent/'tables'
WHO={'EPSTEIN, JEFFREY':'Jeffrey Epstein','INDYKE, DARREN':'Darren Indyke','KAHN, RICHARD':'Richard Kahn','KLEIN, BELIA':'Bella Klein'}
def rows(z):
    """Donations by name to Virgin Islands for Plaskett: committee C00528182, kinds 15 and 15E. Three rows of 2018 take a donation back, so the sums are net."""
    out=[]
    with zipfile.ZipFile(z).open('itcont.txt') as f:
        for b in f:
            if b.startswith(b'C00528182|'):
                r=b.decode('latin-1').rstrip('\r\n').split('|')
                if r[5] in('15','15E'): out.append((r[2],r[7],f'{r[13][4:]}-{r[13][:2]}-{r[13][2:4]}',int(r[14])))
    return out
if __name__=='__main__':
    Z=Path(sys.argv[sys.argv.index('--zips')+1]); Y=('14','16','18')
    with ProcessPoolExecutor(3) as p: B=dict(zip(Y,p.map(rows,[str(Z/f'indiv{y}.zip') for y in Y])))
    L=lambda n:list(csv.DictReader(open(T/(n+'.tsv'),encoding='utf-8'),delimiter='\t',quoting=csv.QUOTE_NONE)); bad=[]; got={}; add=lambda t:(len(t),sum(r[3] for r in t))
    for r in [r for y in Y for r in B[y] if r[1] in WHO]: k=(WHO[r[1]],r[2]); got[k]=got.get(k,0)+r[3]
    want={(r['giver'],r['day']):int(r['usd']) for r in L('gifts') if r['giver'] in WHO.values()}
    if got!=want: bad.append(f'gifts.tsv, the files have {got}')
    A={r['period']:(int(r['donations_by_name']),int(r['usd'])) for r in L('all_donations')}
    has={'June 20 to August 2, 2014':add([r for r in B['14'] if '2014-06-20'<=r[2]<='2014-08-02']),**{'cycle of 20'+y:add(B[y]) for y in Y}}
    if has!=A: bad.append(f'all_donations.tsv, the files have {has}')
    late={r['line']:int(r['usd']) for r in L('late_report')}
    if add([r for r in B['14'] if r[0]=='12P'])[1]!=late['Itemized, from people and companies']: bad.append('late_report.tsv')
    print('from_fec: PASS' if not bad else 'from_fec: FAIL '+'; '.join(bad)); sys.exit(bool(bad))
