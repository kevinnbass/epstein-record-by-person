"""Every message from Kathryn Ruemmler to Jeffrey Epstein, or from him to her, in the public dataset.
  python3 build/extract.py --data epstein-data/data            writes tables/messages_with_epstein.tsv and tables/days_with_a_message.tsv
  python3 build/extract.py --data epstein-data/data --check    compares them with the tables of this page
A file counts when its top header prints one of the two as sender and the other as recipient. A name lower down never counts.
Copies count once: the same minute of the hour within 14 hours (clocks of other time zones), and, in the same direction, the same words within five minutes of the hour."""
import argparse,collections,datetime as D,re,sys
from difflib import SequenceMatcher as SM
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from read_head import parse,role,pdate
T=Path(__file__).resolve().parent.parent/'tables'; SERIES='2018-11-28'
LOOSE=r'(?i)r[\s\-]{0,2}[uo][\s\-]{0,2}[eo]{0,2}[\s\-]{0,2}(m|rn|nn|n)[\s\-]{0,2}(m|rn|n){0,2}[\s\-]{0,2}[li1|][\s\-]{0,2}[ea]?r'
NEAR=r"(?i)r\s?[uoe=]\s?[eoum=]|=u?em|kath"
def texts(data):
    "the text of every file that may print her name: read again from the page images where all pages are valid, else the first reading"
    import duckdb
    d,r=(str(Path(data)/x/'*.parquet').replace("'","''") for x in('documents','reread_documents')); c=duckdb.connect()
    return c.execute(f"""with t as (select d.file_key k,case when r.all_pages_valid and trim(coalesce(r.full_text,''))<>'' then r.full_text else d.full_text end x
      from read_parquet('{d}') d left join read_parquet('{r}') r using(file_key))
      select k,x from t where (regexp_matches(x,'{LOOSE}') or regexp_matches(x[1:2500],'(?i)kath(y|ryn|erine)|weingarten|\\bkr\\b|ruem|rummi')) and regexp_matches(x[1:9000],'{NEAR}') order by k""").fetchall()
END=re.compile(r'(?i)^\W*on\b.{5,80}(wrote|20\d\d)|wrote:|original message|forwarded message|please.?note|^\W*from:|^\W*>|conversation-id|sent from my|sent f=om|<\?xml|^_R\d|_R1_')
def words(p):
    "the first 80 letters of the message itself, without its header and what it quotes"
    o=[]
    for l in p['L'][:max(40,p['end']+5)][p['end']:]:
        if END.search(l): break
        o.append(l)
    return re.sub(r'[^a-z0-9]','',re.sub(r'=..?','',' '.join(o)).lower())[:80]
def read(rows):
    "one row a file that counts: moment, file, direction, words"
    out=[]
    for k,x in rows:
        p=parse(x or ''); r=p and role(p)
        if not r: continue
        day,tm=pdate(p['F'].get('date','').replace('\n',' '))
        if day and tm: out.append((D.datetime.fromisoformat(day+' '+tm),k,'from her' if r=='from' else 'to her',words(p)))
    return out
def messages(files):
    "copies once; returns (moment, direction, files)"
    by=collections.defaultdict(list); G=[]
    for f in files: by[f[0].minute].append(f)
    for v in by.values():
        v.sort(key=lambda f:f[:3]); cur=None
        for f in v:
            if cur is None or f[0]-cur[0][0]>D.timedelta(hours=14): cur=[f]; G.append(cur)
            else: cur.append(f)
    G.sort(key=lambda g:(g[0][0],g[0][1])); par=list(range(len(G)))
    def top(x):
        while par[x]!=x: x=par[x]
        return x
    inf=[(g[0][0],{f[2] for f in g},{f[3] for f in g}) for g in G]
    for a in range(len(G)):
        for c in range(a+1,len(G)):
            m=(inf[c][0]-inf[a][0]).total_seconds()/60
            if m>14*60: break
            off=min(m%60,60-m%60)
            if off>5 or off==0 or not inf[a][1]&inf[c][1]: continue
            r=max(SM(None,x,y).ratio() if x and y else float(x==y) for x in inf[a][2] for y in inf[c][2])
            if off<=1 and r>=.6 or r>=.8 and max(map(len,inf[a][2]))>=10: par[top(c)]=top(a)
    M=collections.defaultdict(list)
    for n,g in enumerate(G): M[top(n)]+=g
    out=[]
    for g in M.values():
        d={f[2] for f in g}; out.append((min(f[0] for f in g),d.pop() if len(d)==1 else 'one of each',sorted(f[1] for f in g)))
    return sorted(out,key=lambda x:(x[0],x[2][0]))
def tables(M):
    a='message_day\tdirection\tafter_november_28_2018\n'+''.join(f"{t.date()}\t{d}\t{'yes' if str(t.date())>SERIES else 'no'}\n" for t,d,_ in M)
    by=collections.defaultdict(collections.Counter)
    for t,d,_ in M: by[str(t.date())][d]+=1
    b='message_day\tmessages\tfrom_her\tto_her\tone_of_each\tmarch_1_to_april_9_2019\n'+''.join(f"{d}\t{sum(c.values())}\t{c['from her']}\t{c['to her']}\t{c['one of each']}\t{'yes' if '2019-03-01'<=d<='2019-04-09' else 'no'}\n" for d,c in sorted(by.items()))
    return {'messages_with_epstein.tsv':a,'days_with_a_message.tsv':b}
def main():
    a=argparse.ArgumentParser(); a.add_argument('--data',required=True); a.add_argument('--check',action='store_true'); a=a.parse_args()
    F=read(texts(a.data)); M=messages(F); bad=[]
    print(len(F),'files,',len(M),'different messages on',len({t.date() for t,_,_ in M}),'days')
    for n,s in tables(M).items():
        if a.check: bad+=[] if (T/n).read_text(encoding='utf-8')==s else [n]
        else: (T/n).write_text(s,encoding='utf-8')
    if a.check: print('extract: PASS' if not bad else 'extract: FAIL '+', '.join(bad)+' differs')
    sys.exit(bool(bad))
if __name__=='__main__': main()
