"""Made-up emails sent through the program that counts. Each must come out as said, and a planted fault must be seen."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from extract import read,messages,tables
J,K,D1='jeffrey E. <jeevacation@gmail.com>','Kathy Ruemmler','Tuesday, March 12, 2019 10:32 PM'
one=lambda x:[(f[2],f[0].isoformat(' ','minutes')) for f in read([('A',x)])]; at='2019-03-12 22:32'
C=[('values behind the labels',f'From: {K}\nSent: {D1}\nTo: {J}\nSubject: Re:\nyes\n',[('from her',at)]),
('labels and values on alternate lines',f'From:\n{J}\nSent:\n{D1}\nTo:\n{K}\nSubject:\nRe:\nnumber?\n',[('to her',at)]),
('all labels first',f'From:\nSent:\nTo:\nSubject:\n{K}\n{D1}\nJeffrey E.\nRe:\nyes\n',[('from her',at)]),
('labels run together',f'From: {J}Sent: {D1}To: {K}Subject: Re:number?\n',[('to her',at)]),
('his name as J alone',f'From:\n{K}\nSent:\n{D1}\nTo:\nJ\nSubject:\nRe:\nYes\n',[('from her',at)]),
('the last letter of her name under a bar',f'From:\nKathy Ruemmle\nSent:\n{D1}\nTo:\nJeffrey E.\nSubject:\nRe:\nYes\n',[('from her',at)]),
('her on the Cc line',f'From:\n{J}\nSent:\n{D1}\nTo:\nSome Body\nCc:\n{K}\nSubject:\nplan\nok\n',[('to her',at)]),
('her name only in the subject',f'From: {J}\nSent: {D1}\nTo: Some Body\nSubject: Kathy Ruemmler\nplease call\n',[]),
('her name only in the text',f'From:\n{J}\nSent:\n{D1}\nTo:\nSome Body\nSubject:\ncall\nkathy ruemmler asks for you\n',[]),
('her name only in a quoted mail',f'From: {J}\nSent: {D1}\nTo: Some Body\nSubject: Fwd:\nsee\nOn Mar 12, 2019, at 9:00 PM, Kathy Ruemmler wrote:\nhello\n',[]),
('a third person to both',f'From: Some Body\nSent: {D1}\nTo: Jeffrey E.; {K}\nSubject: Re:\nhello\n',[]),
('no date',f'From: {K}\nTo: {J}\nSubject: Re:\nyes\n',[])]
bad=[n for n,x,w in C if one(x)!=w]
def m(*a): return len(messages(read([(str(i),f'From: {k}\nSent: {d}\nTo: {t}\nSubject: Re:\n{w}\n') for i,(k,t,d,w) in enumerate(a)])))
a=(K,J,'Tuesday, March 12, 2019 10:32 PM','such a small world indeed')
for n,g,w in(('a copy under another clock',m(a,(K,J,'Tuesday, March 12, 2019 6:32 PM',a[3])),1),('a copy one minute later',m(a,(K,J,'Tuesday, March 12, 2019 10:33 PM',a[3])),1),('other words one minute later',m(a,(K,J,'Tuesday, March 12, 2019 10:33 PM','landed, call me tomorrow please')),2),('an answer one minute later',m(a,(J,K,'Tuesday, March 12, 2019 10:33 PM','such a small world indeed')),2),('the same minute next day',m(a,(K,J,'Wednesday, March 13, 2019 10:32 PM',a[3])),2)):
    if g!=w: bad.append(f'{n}: {g}')
T=Path(__file__).resolve().parent.parent/'tables'; s=(T/'messages_with_epstein.tsv').read_text(encoding='utf-8')
x=read([('A',C[0][1])]); t=tables(messages(x))['messages_with_epstein.tsv'].split('\n')[1]
if t!='2019-03-12\tfrom her\tyes' or t not in s: bad.append('the row of a message')
print('controls: PASS' if not bad else 'controls: FAIL '+'; '.join(bad)); sys.exit(bool(bad))
