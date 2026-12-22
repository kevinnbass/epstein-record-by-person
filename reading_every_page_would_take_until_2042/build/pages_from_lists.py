"""python3 -IB build/pages_from_lists.py FOLDER   counts the pages of the twelve data sets from the two lists in the download of each, VOL000NN.OPT (one line a page) and VOL000NN.DAT (first and last page of a file)."""
import hashlib,re,sys
from pathlib import Path
F=Path(sys.argv[1]);print('data_set\tfiles\tpages\tpages_by_the_second_list\tsha256_of_the_first_list\tsha256_of_the_second_list')
for i in range(1,13):
    a,b=(sorted(F.rglob(f'*VOL{i:05d}.{x}'))[0].read_bytes() for x in('OPT','DAT'));R=[l.split(',') for l in a.decode('utf-8-sig','replace').splitlines() if l.count(',')>=3]
    t=b.decode('utf-16' if b[:2] in(b'\xff\xfe',b'\xfe\xff') else 'utf-8-sig','replace');P=[(int(x),int(y)) for x,y in re.findall(r'EFTA(\d{8})\D+?EFTA(\d{8})',t)]
    assert len({r[0] for r in R})==len(R) and sum(r[3]=='Y' for r in R)==len(P),i
    print(i,len(P),len(R),sum(y-x+1 for x,y in P),hashlib.sha256(a).hexdigest(),hashlib.sha256(b).hexdigest(),sep='\t')
