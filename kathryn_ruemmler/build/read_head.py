"""Reads the top header of an email in the Epstein files: who sent it, who got it, the day and the time as printed.
The layouts differ: values behind the labels, labels and values on alternate lines, or all labels first and then all values.
parse(text) gives the fields. role(parsed) says where Kathryn Ruemmler stands when Jeffrey Epstein stands on another line."""
import re,collections,datetime as dt
from difflib import SequenceMatcher as SM
LAB={'from':'from','to':'to','cc':'cc','bcc':'bcc','sent':'date','date':'date','subject':'subject','attachments':'att','attachment':'att',
 'importance':'att','inline-images':'att','inline images':'att','reply-to':'att','sensitivity':'att','categories':'att','x-mailer':'att',
 'de':'from','para':'to','fecha':'date','asunto':'subject','da':'from','signed by':'att','flag':'att','follow up flag':'att','flag status':'att','sent by':'att','message-id':'att','conversation':'att','thread-topic':'att','thread-index':'att','mime-version':'att','content-type':'att','embedded':'att','received':'att','return-path':'att','references':'att','in-reply-to':'att'}
LRE=re.compile(r"^[\W_]*("+"|".join(sorted(LAB,key=len,reverse=True))+r")[*_ ]*[:;][*_]*\s*(.*)$",re.I)
LRE2=re.compile(r"^[\*#\s]*(from|to|cc|bcc|sent|date|subject|attachments|importance)[\*\s]*[.]?$",re.I) # bare label without colon
NOISE=re.compile(r"^(-+ ?page \d+.*|\**page \d+( of \d+)?\**|efta[_\w]*\d+|house_oversight.*|\[?image.*\]|[-_=*\s]+|\d{1,3}|confidential|jl|\|+)$",re.I)
BAR=re.compile(r"wrote:|wrote=|forwarded mess|original mess|begin forwarded|original app|^\s*>\s*\S",re.I)
MON={m:i+1 for i,m in enumerate('jan feb mar apr may jun jul aug sep oct nov dec'.split())}
MON.update(ene=1,abr=4,ago=8,dic=12)
def pdate(s):
    s0=s; s=re.sub(r'\s+',' ',s.replace('=','')).strip(); y=mo=d=None
    m=re.search(r"\b([A-Za-z]{3})[a-z]*\.? ?(\d{1,2})(?:st|nd|rd|th)?[,.]? ?(20\d\d|19\d\d)",s)
    if m and m[1].lower() in MON: mo,d,y=MON[m[1].lower()],int(m[2]),int(m[3])
    if not y:
        m=re.search(r"(\d{1,2})[ -]?(?:de )?([A-Za-z]{3})[a-z]*\.?,?[ -]?(?:de )?(20\d\d|19\d\d)",s)
        if m and m[2].lower() in MON: d,mo,y=int(m[1]),MON[m[2].lower()],int(m[3])
    if not y:
        m=re.search(r"(20\d\d)-(\d\d)-(\d\d)",s)
        if m: y,mo,d=map(int,m.groups())
    if not y:
        m=re.search(r"(\d{1,2})/(\d{1,2})/(20\d\d|\d\d)\b",s)
        if m:
            mo,d,y=map(int,m.groups()); y+=2000 if y<100 else 0
            if mo>12: mo,d=d,mo
    if not y: return None,None
    try: day=dt.date(y,mo,d).isoformat()
    except ValueError: return None,None
    r=s[m.end():]
    t=re.search(r"(\d{1,2}) ?[:.] ?(\d\d)(?: ?[:.] ?\d\d)?\s*([AaPp])?\.?\s?[Mm]?",r); tm=None
    if t:
        h,mi=int(t[1]),int(t[2])
        if t[3]: h=h%12+(12 if t[3].lower()=='p' else 0)
        if h<24 and mi<60: tm=f"{h:02d}:{mi:02d}"
    return day,tm
def looksdate(s):
    return len(s)<75 and pdate(s)[0] is not None and not BAR.search(s) and not re.match(r'\W*(re|fwd?|on)\b',s,re.I)
def isR(v):
    v=v.replace('=','').replace('\n',' ')
    if re.search(r"r\s?u\s?e\s?m\s?m\s?l|ruemm|reummler|rummler",v,re.I): return True
    for w in re.findall(r"[A-Za-z]+",v):
        l=w.lower()
        if 5<=len(l)<=16 and l[0]=='r' and not l.startswith(('remem','ruler')) and SM(None,l[:9],'ruemmler').ratio()>=.7: return True
    m=re.search(r"kath(?:y|ryn)\W+([A-Za-z]{4,10})",v,re.I)
    return bool(m and SM(None,m[1].lower(),'ruemmler').ratio()>=.6)
def isE(v):
    v=v.replace('=','').replace('\n',' ')
    v=re.sub(r"lesley[\w. ]*jee\S*",' ',v,flags=re.I)
    if re.search(r"[jil1]?e?e?e?v[ao]c[ao]t[il1]on|jeevac|jeeitunes|jeeproject",v,re.I): return True
    if re.search(r"\bj\w*vac\w*@",v,re.I): return True
    for w in re.findall(r"([\w.\-]{4,16})@",v):
        if SM(None,w.lower(),'jeevacation').ratio()>=.7: return True
    for it in re.split(r"[;,|]",v):
        n=re.sub(r"[<\[(].*",'',it); n=re.sub(r"[^A-Za-z. ]",' ',n).strip(); w=[x for x in re.split(r"[ .]+",n) if x]
        if not w: continue
        l=[x.lower() for x in w]
        J=[x for x in l if (x[0]=='j' or x[0] in 'il') and len(x)>4 and SM(None,x,'jeffrey').ratio()>=.7] or [x for x in l if x in('jeff','jeffery')]
        E=[x for x in l if SM(None,x,'epstein').ratio()>=.8]
        if E and (J or len(l)==1 or l[0] in('j','je')): return True
        if J and len([x for x in l if x not in J and x not in('e','cc','jeff')])==0: return True
        if len(l)==1 and l[0] in('j','jee','je','jl','jf'): return True
    return False
def split(t):
    t=glue(t.replace('\r',''))
    out=[]
    for x in t.split('\n'):
        x=x.strip().strip('*').strip()
        if x and not NOISE.match(x): out.append(x)
        if len(out)>=160: break
    return out
GL=re.compile(r"(?<![<\[:/])(From|Sent|To|Cc|CC|Bcc|Subject|Date|Importance|Attachments):")
def glue(t):
    "several labels run together on one line at the very top: put each on its own line"
    h=t[:900]; m0=re.match(r"[\W_]*(--- Page 1 ---)?[\W_]*(From|To|Sent|Date|Subject|Cc):",h)
    if not m0: return t
    seen=set(); out=''; pos=0; bol=True
    for m in GL.finditer(h):
        f=LAB[m[1].lower()]
        if f in seen and f!='att': break
        if BAR.search(h[pos:m.start()]): break
        seen.add(f)
        ls=h.rfind('\n',0,m.start())+1; before=h[ls:m.start()].strip(' *#')
        out+=h[pos:m.start()]+('\n' if before else ''); pos=m.start()
    return out+t[pos:]
def openend(s):
    return bool(re.search(r"[;,]$",s)) or s.count('<')>s.count('>') or s.count('[')>s.count(']') or s.count('(')>s.count(')') or s.count('"')%2==1
def cont(prev,ln):
    "is ln a continuation of address value prev (no label follows)"
    if BAR.search(ln): return False
    if re.match(r"^[<\[>\]]",ln) and len(ln)<120 : return True
    if re.match(r"^\S+@\S+$",ln): return True
    if re.search(r"[;,]$",prev): return len(ln)<200 and addrlike(ln)
    if prev.count('"')%2==1 or prev.count('[')>prev.count(']') or prev.count('(')>prev.count(')'): return addrlike(ln)
    if prev.count('<')>prev.count('>'): return '@' in ln or '>' in ln[:60] and addrlike(ln)
    return False
def addrlike(ln):
    if re.search(r"[?!]|\.{2,}|--",ln): return False
    for it in re.split(r"[;,]",ln):
        n=re.sub(r"[<\[(][^>\])]*[>\])]?",'',it); n=re.sub(r"\S+@\S+",'',n).strip()
        if len(n.split())>5: return False
        if re.search(r"\b(is|was|are|will|can|you|your|asked|would|has|have|said|told|with|on|at|the|says|wants|please|think|call|called|coming|from|that|this|not)\b",n,re.I): return False
    return True
def unshift(L):
    "layout From: / v / DATE / Sent: / v / To: / v / Subject: (labels slipped one line down): put each label before its value"
    if len(L)>7 and re.match(r"from:$",L[0],re.I) and looksdate(L[2]) and re.match(r"(sent|date):$",L[3],re.I) and re.match(r"to:$",L[5],re.I):
        return [L[0],L[1],L[3],L[2],L[5],L[4]]+([L[7],L[6]] if re.match('subject:$',L[7],re.I) else L[6:8])+L[8:]
    return L
def parse(t):
    L=unshift(split(t)); F=collections.OrderedDict(); note=[]
    def lab(s,bare2=False):
        m=LRE.match(s)
        if m: return LAB[m[1].lower()],m[2].strip()
        if bare2:
            m=LRE2.match(s)
            if m: return LAB[m[1].lower()],''
    i=None
    for a,s in enumerate(L[:60]):
        x=lab(s)
        if x and x[0] in('from','to','date','subject','cc') and any((lab(q,True) or ('',))[0] in('from','to','date','subject') and (lab(q,True)[0]!=x[0]) for q in L[a+1:a+12]): i=a;break
        if x and x[0] in('from','to') and not s.startswith('>'): i=a;break
    if i is None: return None
    pre=L[:i]
    # items: sequence of labels and value lines
    pend=[]; last=None; n=i
    def add(f,v):
        F[f]=(F[f]+'\n'+v) if f in F and F[f] else v
    while n<len(L):
        s=L[n]; x=lab(s,True)
        if x and x[0]!='att' and (x[0] in F or x[0] in pend): # repeated label: a second header
            if len(pend)>1 and not x[1]:   # its bare labels stand between our labels and our values
                q=n
                while q<len(L) and lab(L[q],True) and not lab(L[q],True)[1]: q+=1
                if q<len(L) and not lab(L[q],True): del L[n:q]; note.append('twoblocks'); continue
            break
        if x and re.match(r'\W*>',s): break
        if x:
            f,v=x
            if v:
                if pend: note.append('empty:'+','.join(pend)); [F.setdefault(p,'') for p in pend]; pend=[]
                add(f,v); last=f; n+=1
                continue
            pend.append(f); n+=1; continue
        if BAR.search(s): break
        # value line; gather run of non-label lines up to next label of this header
        run=[]; k=n; nxt=None
        while k<len(L) and k-n<90:
            y=lab(L[k],True)
            if y: nxt=y[0]; break
            if BAR.search(L[k]): break
            run.append(L[k]); k+=1
        more = nxt is not None and nxt not in F and nxt not in pend and nxt!='att'
        if more and len(run)>6 and not all(addrlike(r) for r in run): more=False
        if nxt=='att' and len(run)<=4: more='att'
        if not pend:
            if more is True and last in('from','to','cc','bcc','subject','att','date') and (last in('subject','att','date') and len(run)<=4 or last in('from','to','cc','bcc') and (len(run)<=2 or all(addrlike(r) for r in run))):
                add(last,'\n'.join(run)); n=k; continue
            if last in('from','to','cc','bcc') and last in F and cont(F[last].split('\n')[-1] if F[last] else ',',s) :
                add(last,s); n+=1; continue
            if last in('subject','att') and more=='att': n=k; last='att'; continue
            break
        if len(pend)==1:
            f=pend[0]; pend=[]; prv=last; last=f
            if more and f=='date' and prv in('from','to','cc') and len(run)>1 and not looksdate(run[0]) and any(looksdate(q) for q in run[1:]):
                dj=next(q for q,z in enumerate(run) if looksdate(z)); add(prv,'\n'.join(run[:dj])); run=run[dj:]; note.append('split:'+prv)
            if more: add(f,'\n'.join(run)); n=k; continue
            if f in('from','to','cc','bcc') and (not addrlike(s) and '@' not in s): F.setdefault(f,''); note.append('nonaddr:'+f); break
            if f=='date' and not looksdate(s): F.setdefault(f,''); note.append('nodate'); break
            add(f,s); n+=1; continue
        if more is True and 'date' not in pend and len(run)<len(pend): # labels without value: the value belongs to the last label
            for p in pend[:-1]: F.setdefault(p,'')
            note.append('skip:'+','.join(pend[:-1])); last=pend[-1]; pend=[]; add(last,'\n'.join(run)); n=k; continue
        # block of labels, then values in the same order
        note.append('block:'+','.join(pend)); prev=last
        P=[p for p in pend]; pend=[]
        limit=run; used=0
        if 'date' in P:
            di=P.index('date'); dj=next((q for q,r in enumerate(limit[:60]) if looksdate(r)),None)
            if dj is None: note.append('nodate'); A,B,bv,av=[],P,[],limit
            else: A,B,bv,av=P[:di],P[di+1:],limit[:dj],limit[dj+1:]; F['date']=limit[dj]; used=dj+1
        else: A,B,bv,av=[],P,[],limit
        def assign(labels,vals,strict):
            u=0
            for q,f in enumerate(labels):
                if f=='date': F.setdefault(f,'');continue
                if u>=len(vals): F.setdefault(f,'');continue
                v=vals[u]
                if f in('from','to','cc','bcc'):
                    if strict and not addrlike(v) and '@' not in v: F.setdefault(f,''); note.append('nonaddr:'+f); continue
                    if strict and re.match(r'\W*(re|fwd?|fw)\s*:',v,re.I): F.setdefault(f,''); note.append('subj:'+f); continue
                    u+=1; g=[v]
                    while u<len(vals) and (cont(g[-1],vals[u]) or (not strict and len(vals)-u>len(labels)-q-1)): g.append(vals[u]); u+=1
                    F[f]='\n'.join(g)
                else: F[f]=v; u+=1
            return u
        if A:
            if bv: assign(A,bv,False)
            else: [F.setdefault(a,'') for a in A]; note.append('empty:'+','.join(A))
        elif bv and prev in('from','to','cc') and len(bv)<=3: add(prev,'\n'.join(bv)); note.append('split:'+prev)
        if 'to' in A and 'from' in A and len(bv)==1 and not B and av and isR(av[0]) and re.search(r"[<\[]",av[0]) and addrlike(av[0]):
            F['from']=bv[0]; F['to']=av[0]; note.append('to-after-date')  # To/From/Sent labels, values From, date, To
        used+=assign(B,av,True)
        n+=used
        last=B[-1] if B else 'date'
        if last in('subject','att') and 'from' in F and 'to' in F and not more: break
        if used==0: break
    return dict(pre=pre,F=dict(F),note=note,end=n,L=L)
def by_footer(p):
    "values printed out of order: his own footer under the first message shows that he is the sender"
    F=p['F']; b=next((n for n in p['note'] if n.startswith('block:to')),'')
    return 'from' in b and isR(F.get('from','')+';'+F.get('to','')) and isE(';'.join(F.get(x,'') for x in('from','to','cc'))) and bool(re.search(r'please note|property of',' '.join(p['L'][p['end']:p['end']+8])))
def role(p):
    "from, to, cc or bcc for her; None unless the header prints one of the two as sender and the other as recipient"
    F=p['F']
    if by_footer(p): return 'cc' if 'cc' in next(n for n in p['note'] if n.startswith('block:to')) else 'to'
    her=next((r for r in('from','to','cc','bcc') if isR(F.get(r,'')) and any(isE(F.get(e,'')) for e in('from','to','cc','bcc') if e!=r)),None)
    return her if her=='from' or her and isE(F.get('from','')) else None
