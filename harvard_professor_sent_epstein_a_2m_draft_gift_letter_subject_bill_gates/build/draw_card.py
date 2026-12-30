"""Draws CARD.png and three previews: the mail called bill gates, the six drafts, the slip that draft and signed letter share, and the money that arrived."""
import csv
import sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, RR = 3600, 5200, 100, 3500
PAPER, INK, SEC, MUTE, RULE, RUST, GREEN, SAND, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#b23a14', '#2f6b4a', '#e9b79f', '#ffe27a'

def table(n):
    with (ROOT/'tables'/(n+'.tsv')).open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))


def need(ok, what):
    if not ok:
        raise ValueError(what)


@lru_cache(None)
def font(s, w=550, serif=False):
    f = ImageFont.truetype(str(ROOT/'build/fonts'/('newsreader.woff2' if serif else 'inter.woff2')), s)
    f.set_variation_by_axes([w, 48] if serif else [26, w])
    return f


def draw():
    im = Image.new('RGB', (W, H), PAPER)
    d = ImageDraw.Draw(im)

    def t(x, y, s, size=54, w=550, c=INK, a='l', serif=False, width=None):
        while width and d.textlength(s, font=font(size, w, serif)) > width:
            size -= 1
        need(size >= 40, 'too small: '+s)
        d.text((x, y), s, fill=c, font=font(size, w, serif), anchor=a+'s')
        return d.textlength(s, font=font(size, w, serif))

    def para(x, y, s, size, width, w=450, c=INK, lh=1.28, serif=True, mark=''):
        """words in lines no wider than width; the words of mark stand on yellow"""
        words, f, line, lines = s.split(), font(size, w, serif), [], []
        a = b = -1
        if mark:
            m = mark.split()
            hits = [i for i in range(len(words)) if words[i:i+len(m)] == m]
            need(len(hits) == 1, 'mark: '+mark)
            a, b = hits[0], hits[0]+len(m)
        for i, z in enumerate(words):
            if line and d.textlength(' '.join(words[line[0]:i+1]), font=f) > width:
                lines.append(line)
                line = []
            line.append(i)
        for line in lines+[line]:
            on = [i for i in line if a <= i < b]
            if on:
                x1 = x+d.textlength(' '.join(words[line[0]:on[0]])+(' ' if on[0] > line[0] else ''), font=f)
                x2 = x+d.textlength(' '.join(words[line[0]:on[-1]+1]), font=f)
                d.rectangle((x1-8, y-size*.86, x2+8, y+size*.28), fill=MARK)
            d.text((x, y), ' '.join(words[i] for i in line), fill=c, font=f, anchor='ls')
            y += size*lh
        return y

    S, X = table('the_sentences'), table('the_six_drafts')
    q = {r['key']: r['the words'] for r in S}

    def cut(n, x, y, edge=True):
        """a cut-out of the original page"""
        with Image.open(ROOT/'build/crops'/(n+'.png')) as c:
            c = c.convert('RGB')
        x, y = round(x), round(y)
        im.paste(c, (x, y))
        if edge:
            d.rectangle((x, y, x+c.width-1, y+c.height-1), outline='#8d877a', width=4)
        return x+c.width, y+c.height

    t(L, 218, 'Harvard professor sent Epstein a $2M', 212, 600, serif=True, width=RR-L)
    t(L, 432, 'draft gift letter. Subject: “bill gates”', 212, 600, RUST, serif=True, width=RR-L)
    y = para(L, 546, '“bill gates” was the subject line of the professor’s mail. The draft was one of at least six, all for donors to sign.', 68, RR-L, 520, SEC, 1.25, serif=False)
    d.line((L, y-34, RR, y-34), fill=INK, width=4)

    # 1: the mail
    y += 58
    t(L, y, '1  “this would be the perfect letter”, Professor Martin Nowak wrote above the draft', 82, 780, width=RR-L)
    need('2,000,000' in q['gift'] and q['perfect'] == 'this would be the perfect letter', 'the mail')
    x1, y1 = cut('mail', L, y+36)
    _, y2 = cut('perfect', L, y1+14)
    X2 = x1+90
    t(X2, y+200, '$2,000,000', 200, 620, RUST, serif=True, width=RR-X2)
    t(X2, y+296, 'for Nowak’s own program at Harvard.', 76, 600, INK, width=RR-X2)
    t(X2, y+390, 'The draft is unsigned.', 76, 600, INK, width=RR-X2)
    t(X2, y+498, 'No document I have shows', 84, 760, GREEN, width=RR-X2)
    t(X2, y+600, 'whether Gates ever saw it.', 84, 760, GREEN, width=RR-X2)
    y = y2+40

    # 2: the six drafts, one row each, with the line of the original page
    d.line((L, y, RR, y), fill=INK, width=4)
    t(L, y+98, '2  Six drafts. Every one already praises the professor', 82, 780, width=RR-L)
    t(RR, y+98, 'Leon Black: a founder of the firm Apollo', 62, 560, SEC, a='r', width=1330)
    y += 124
    need([r['number'] for r in X] == list('123456'), 'six drafts')
    XB, RH = 780, 198
    for r in X:
        hot = r['for whom'].startswith('subject line')
        if hot:
            d.rectangle((L-30, y+3, RR+30, y+RH-3), fill='#f6e3d8')
        c = RUST if hot else INK
        s = {'left open': 'no sum yet', 'XXX': '“$ XXX”'}.get(r['sum in the draft'], r['sum in the draft'])
        t(L, y+102, s, 108 if '$' in s else 100, 620, c, serif=True, width=640)
        t(L, y+176, r['on the card'], 62, 640, SEC)
        who = {'subject line: bill gates': 'subject: “bill gates”', 'Leon Black': 'for Leon Black', 'a donor, name typed in': 'for a donor', 'nobody named': 'nobody named'}[r['for whom']]
        t(XB, y+100, who, 82, 700, c, width=740)
        t(XB, y+176, 'sent to Epstein' if r['sent to'] == 'Epstein' else 'sent to Epstein’s staff', 62, 560, SEC, width=740)
        with Image.open(ROOT/'build/crops'/('d'+r['number']+'.png')) as c0:
            w0, h = c0.size
        cut('d'+r['number'], RR-w0, y+(RH-h)//2)
        y += RH
        if r['number'] != '6':
            d.line((L, y, RR, y), fill=RULE, width=3)
    y += 20

    # 3: the slip that the draft and the signed letter share
    d.line((L, y, RR, y), fill=INK, width=4)
    t(L, y+98, '3  A signed letter to Harvard repeats the professor’s missing apostrophe', 82, 780, width=RR-L)
    need('$500,000' in q['foundation'] and q['slip_draft'] == q['slip_signed'] and ' worlds leading ' in q['slip_draft'], 'the slip')
    t(L, y+190, 'July 2010: Nowak’s draft, sent to Epstein (its line break is closed here)', 66, 680, SEC)
    _, y1 = cut('slip_draft', L, y+214)
    t(L, y1+84, 'September 2010: the signed letter to Harvard, $500,000 from a foundation', 66, 680, SEC)
    _, y = cut('slip_signed', L, y1+108)
    y += 40

    # 4: the money
    d.line((L, y, RR, y), fill=INK, width=4)
    t(L, y+98, '4  In December 2014 $4 million from Leon Black arrived at Harvard', 82, 780, width=RR-L)
    x1, y1 = cut('arrived', L, y+130)
    need('$4M bank wire' in q['wire'] and q['arrived'].startswith('it has arrived!'), 'the wire')
    X2 = x1+80
    t(X2, y+200, 'Left: Nowak to Epstein, December 29, 2014', 76, 640, SEC, width=RR-X2)
    a = para(X2, y+338, '“'+q['split']+'”', 118, RR-X2, 560, INK, 1.14)
    t(X2, a-14, 'Epstein, December 15, 2014, spelled as in the mail', 76, 640, SEC, width=RR-X2)
    y = max(y1+36, a+24)
    d.line((L, y, RR, y), fill=INK, width=4)
    y += 8
    need('own money' in q['own_money'] and 'as there is none' in q['no_policy'], 'what speaks against it')
    for s, col, z in (('Drafts aren’t payments. Don’t add them up. Black signed a different, longer pledge. The checks were to go to Harvard. Two unnamed donors whom Epstein had introduced told Harvard that it was their own money and their own decision. Harvard’s top lawyer: no policy covered donors whom Epstein encouraged.', INK, 66),
                      ('Six are those I found. Sources: Epstein files, Justice Department; Harvard, letter on its 2020 report. Yellow and gray are mine.', MUTE, 48)):
        y = para(L, y+z*1.14, s, z, RR-L, 520 if col == INK else 470, col, lh=1.2, serif=False)-z*1.2+18
    return im.crop((0, 0, W, int(y+46)))

def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 430, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)
