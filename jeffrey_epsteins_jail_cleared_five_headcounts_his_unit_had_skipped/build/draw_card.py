"""Draws CARD.png and three previews from tables/five_counts.tsv and tables/the_sentences.tsv."""
import csv
import sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageChops, ImageDraw, ImageFont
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
        """words in lines no wider than width; the words of mark stand on yellow, ~ keeps two words together"""
        words, f, line, lines = [z.replace('~', ' ') for z in s.split()], font(size, w, serif), [], []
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
        lines, y0 = lines+[line], y
        for line in lines:
            on = [i for i in line if a <= i < b]
            if on:
                x1 = x+d.textlength(' '.join(words[line[0]:on[0]])+(' ' if on[0] > line[0] else ''), font=f)
                x2 = x+d.textlength(' '.join(words[line[0]:on[-1]+1]), font=f)
                d.rectangle((x1-8, y0-size*.82, x2+8, y0+size*.25), fill=MARK)
            y0 += size*lh
        for line in lines:
            d.text((x, y), ' '.join(words[i] for i in line), fill=c, font=f, anchor='ls')
            y += size*lh
        return y

    R = table('five_counts')
    need(len(R) == 5 and all(r["who counted the unit, the inspector general's finding"] == 'nobody' for r in R), 'the five counts')
    Q = {r['about']: r['exact words'] for r in table('the_sentences')}
    slip, books = "on the unit's slip", "unit on the jail's list"

    def rule(y, w=4, c=INK):
        d.line((L, y, RR, y), fill=c, width=w)

    t(L, 226, 'Jeffrey Epstein’s jail cleared five headcounts.', 224, 600, serif=True, width=RR-L)
    t(L, 436, 'His unit had skipped all five.', 212, 600, RUST, serif=True)
    para(L, 576, 'The last five before he was found hanged in August 2019. Two officers had to look at every prisoner in his unit and sign a slip. If it matched the jail’s list, the headcount was cleared.', 78, RR-L, 520, SEC, 1.25, serif=False)
    rule(722)
    t(L, 842, '1  The number on the slip got better. Nobody had counted.', 108, 780, width=RR-L)

    # five rows in time
    X = (L+90, 760, 1280, 1800)
    y = 926
    for x, s in zip(X[1:], ('Officers’ slip', 'Jail’s list', 'Who counted?')):
        t(x, y+36, s, 68, 680, SEC)
    t(X[0], y+36, 'Headcount', 68, 680, SEC)
    w = d.textlength('Who counted?', font=font(68, 680))
    t(X[3]+w+28, y+36, 'The inspector general’s finding', 68, 480, SEC, width=RR-X[3]-w-28)
    y += 70
    spine = L+24
    dots = []

    def event(y, when, what):
        dots.append((y+66, INK, 17))
        w = t(X[0], y+90, when, 72, 760, INK)
        t(X[0]+w+30, y+90, what, 72, 500, INK, width=RR-X[0]-w-32)
        return y+140

    both = ('Both signers told', 'investigators that they', 'did not count')
    who = (('The officer in charge says', 'that he filled in the slip', 'ahead of time'),
           ('Everyone was tired, says one', 'signer. The other says that', 'she counted; not believed'), both, both, both)
    name = {'4 p.m.': '4 p.m.', '10 p.m.': '10 p.m.', '12 a.m.': 'Midnight', '3 a.m.': '3 a.m.', '5 a.m.': '5 a.m.'}
    y = event(y, 'About 3:15 p.m.', 'Another man is moved out. The computer still has him in the unit.')
    for i, r in enumerate(R):
        if i == 2:
            y = event(y, 'About 12:35 a.m.', 'The move goes into the computer, nine hours late.')
        h = 280
        dots.append((y+h/2, RUST, 28))
        t(X[0], y+132, name[r['count due']], 122, 640, INK, serif=True)
        t(X[0], y+224, 'cleared '+r['cleared about'], 62, 560, SEC, width=X[1]-X[0]-20)
        for x, k, v in ((X[1], slip, 'the slip was'), (X[2], books, 'the list was')):
            ok = r[v] == 'right'
            d.rectangle((x, y+8, x+500, y+h-8), fill=GREEN if ok else RUST)
            t(x+26, y+200, r[k], 200, 640, PAPER, serif=True)
            for j, z in enumerate(('right',) if ok else ('one', 'too', 'many')):
                t(x+300, y+(164 if ok else 94+j*66), z, 64, 700, PAPER)
        d.rectangle((X[3], y+8, RR, y+h-8), fill='#e9e4d8')
        t(X[3]+30, y+180, 'Nobody', 136, 640, INK, serif=True)
        for j, s in enumerate(who[i]):
            t(X[3]+580, y+84+j*82, s, 76, 540, INK, width=RR-X[3]-600)
        y += h
    y = event(y, 'About 6:30 a.m.', 'Officers bring breakfast and find Epstein hanged in his cell.')
    d.line((spine, dots[0][0], spine, dots[-1][0]), fill=INK, width=6)
    for a, c, q in dots:
        d.ellipse((spine-q, a-q, spine+q, a+q), fill=c)
    y += 24
    rule(y)

    # two passages side by side: how the number changed, and the indictment, three lines of page 8
    mid, x2 = 1560, 1630
    t(L, y+110, '2  How the slips got to 72', 96, 780, width=mid-L-60)
    words = Q['How 73 became 72, one signer']
    para(L, y+226, 'One signer recalled that the other “'+words[:-1]+'.”', 90, mid-L-60, 520, INK, 1.2, mark='they changed the count slips.”')
    para(L, y+604, 'The other signer recalled no such talk.', 72, mid-L-70, 540, SEC, 1.25, serif=False)
    t(x2, y+110, '3  Prosecutors said it in 2019', 96, 780, width=RR-x2)
    c = Image.open(ROOT/'build/crops/indictment_page8.png').convert('L')
    z = (RR-x2)/c.width
    c = c.resize((RR-x2, round(c.height*z)), Image.Resampling.LANCZOS)
    yellow = Image.new('RGB', c.size, 'white')
    # the marked words: third line of the crop
    ImageDraw.Draw(yellow).rectangle((round(94*z), round(70*z), c.width, round(99*z)), fill=MARK)
    c = ImageChops.multiply(c.convert('RGB'), yellow)
    im.paste(c, (x2, int(y+160)))
    d.rectangle((x2, y+160, x2+c.width, y+160+c.height), outline=MUTE, width=3)
    para(x2, y+160+c.height+92, 'Two officers were charged. The case ended in 2022 without a conviction.', 72, RR-x2, 540, SEC, 1.25, serif=False)
    d.line((mid, y+40, mid, y+650), fill='#cfc8b8', width=4)
    y += 690
    rule(y)
    y = para(L, y+96, 'The man counted wrongly wasn’t Epstein. Epstein was correctly accounted for all five times, the inspector general says. The medical examiner ruled his death a suicide.', 80, RR-L, 640, INK, 1.24, serif=False)
    y = para(L, y+10, 'An officer in the control center later added to the 10 p.m. slip; 73 is what the unit wrote. During the midnight headcount, a lieutenant asked for a new count and a new slip. She never saw the slip; one signer thinks that it was sent.', 72, RR-L, 500, SEC, 1.25, serif=False)
    y = para(L, y+8, 'Sources: Justice Department inspector general, report 23-085, June 2023; the jail’s count sheets and slips; indictment, Nov. 19, 2019, page 8. Yellow added.', 58, RR-L, 480, SEC, 1.25, serif=False)
    return im.crop((0, 0, W, int(y+4)))


def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 430, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)
