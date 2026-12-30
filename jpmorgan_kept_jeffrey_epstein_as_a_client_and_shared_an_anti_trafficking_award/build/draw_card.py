"""Draws CARD.png and three previews: eight dates on a band of time, the email, the settlements, what speaks against it."""
import csv
import sys
from datetime import date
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

    q = {r['key']: r['the words'] for r in table('the_sentences')}
    days = {r['day']: r for r in table('the_dates')}
    money = {r['settled with']: int(r['dollars']) for r in table('the_money')}
    need(len(days) == 8 and sum(money.values()) == 365000000, 'the dates or the money')

    def said(key, words):
        """words that stand on the card in quotation marks must stand in the table"""
        need(words in q[key], 'not in the table: '+words)
        return words

    t(L, 214, 'JPMorgan kept Jeffrey Epstein as a client', 214, 600, serif=True, width=RR-L)
    t(L, 414, 'and shared an anti-trafficking award', 214, 600, RUST, serif=True, width=RR-L)
    t(L, 534, 'From the bank’s emails, its file on Epstein and a government release, November 2010 to July 2013', 72, 520, SEC, width=RR-L)
    y = 604
    d.line((L, y-30, RR, y-30), fill=INK, width=4)

    # 1: the band of time, to scale, and one row for each date
    y += 72
    t(L, y, '1  What JPMorgan’s staff wrote. Epstein stayed until 2013.', 88, 780, width=RR-L)
    top, X0, X1, TX = int(y)+56, 330, 420, 760

    at = {'2010-11': date(2010, 11, 15), '2012-03': date(2012, 3, 13)}
    begin, finish, exit_day = date(2010, 11, 1), date(2013, 8, 31), date(2013, 7, 17)
    rows = [('2010-11', 'A draft JPMorgan report: its trafficking search led to recommendations to', None, '', ''),
            ('2010-12-21', 'A vice president in the anti-money-laundering department', '“… '+said('fear', 'yet we bank Epstein, a known child sleaze.')+'”', 'a known child sleaze.”',
             'The boss, the same day: “'+said('boss_answer', 'That is what I was thinking when I read this.')+'”'),
            ('2011-01-07', 'The same department has gone to the private bank,', '“'+said('request', 'requesting that we exit this relationship.')+'”', 'exit this relationship.”', ''),
            ('2011-01-27', 'The bank agrees to a closer watch. Jes Staley, a top executive, talks to Epstein', 'He “'+said('file_answer', 'replied there was no truth to the allegations')+'”.', '', ''),
            ('2011-07-19', 'The general counsel, JPMorgan’s top lawyer', '“'+said('honorable', 'He should not be a client.')+'”', '“He should not be a client.”', ''),
            ('2012-03', 'With a federal agency, for work against human smuggling and trafficking', 'JPMorgan shares an anti-trafficking award.', '', ''),
            ('2013-01-08', 'The boss who got the 2010 email, on the news that Staley is leaving', '“'+said('get_rid', 'Should we get rid of Epstein now?')+'”', 'get rid of Epstein now?”', ''),
            ('2013-07-17', 'With Staley gone, “'+said('exit', 'there was no one there to vouch')+'”. And “'+said('cash', 'large cash outflows')+'”', 'JPMorgan decides to drop him.', '', '')]
    need([r[0] for r in rows] == list(days), 'the rows')
    step, extra, col = 210, 76, {'search': GREEN, 'warning': RUST, 'kept': SEC, 'exit': INK}
    starts, z = [], top
    for k, r in enumerate(rows):
        starts.append(z)
        z += step+(extra if k == 0 or r[4] else 0)
    end = z-14
    where = lambda z: top+(end-top)*(z-begin).days/(finish-begin).days
    d.rectangle((X0, top, X1, where(exit_day)), fill=SAND)
    for z in range(int(where(exit_day))+14, int(end), 36):
        d.rectangle((X0, z, X1, min(z+18, end)), fill=SAND)
    for yr in (2011, 2012, 2013):
        z = where(date(yr, 1, 1))
        d.line((X0-26, z, X0, z), fill=INK, width=5)
        t(X0-44, z+22, str(yr), 64, 700, a='r')
    for (k, who, words, mark, more), y1 in zip(rows, starts):
        r = days[k]
        c = col[r['kind']]
        yy = y1+62
        z = where(at.get(k) or date.fromisoformat(k))
        d.line((X1-44, z, TX-58, yy-22), fill=c, width=5)
        d.ellipse((X1-56, z-12, X1-32, z+12), fill=c)
        d.ellipse((TX-72, yy-36, TX-44, yy-8), fill=c)
        n = t(TX, yy, r['as printed'], 68, 780, c)
        t(TX+n+32, yy, who, 62, 520, SEC, width=RR-TX-n-32)
        if words:
            need(d.textlength(words, font=font(104, 580, True)) <= RR-TX, 'too long: '+words)
            para(TX, yy+108, words, 104, RR-TX, 580, c if r['kind'] != 'kept' else INK, 1.1, mark=mark)
        if more:
            t(TX, yy+194, more, 62, 520, RUST, width=RR-TX)
    # the almost 200, one small square an account
    said('two_hundred', 'exit almost 200 accounts.')
    yy = top+62
    n = t(TX, yy+108, '“… exit almost 200 accounts.”', 104, 580, GREEN, serif=True)
    gx, pitch = int(TX+n+60), 26
    for i in range(200):
        x, z = gx+(i % 50)*pitch, yy+26+(i//50)*pitch
        need(x+18 <= RR, 'a square is outside')
        d.rectangle((x, z, x+18, z+18), fill=GREEN)
    t(TX, yy+194, 'Consumer and business accounts. Epstein’s were not among them, as far as the report shows.', 62, 640, INK, width=RR-TX)

    # 2: the page itself, three whole printed lines, one name under a bar
    y = end+24
    d.line((L, y, RR, y), fill=INK, width=4)
    y += 98
    t(L, y, '2  What the U.S. head of the private bank told compliance, Jan. 7, 2011', 84, 780, width=RR-L)
    said('no_one', 'made sure we knew that no one on today\'s call was in favor of having retained him as a client.')
    a = int(y)+40
    with Image.open(ROOT/'build/crops/senate_p31_email.png') as pic:
        pic = pic.convert('RGB')
        k = (RR-L-60)/pic.width
        h = round(18*k)
        d.rectangle((L, a, RR, a+3*h+2*26+36), fill='#ffffff', outline='#cfc8b8', width=3)
        z = a+18
        for i in range(3):
            piece = pic.crop((0, i*24, pic.width, i*24+18))
            if i == 2:
                right = piece.crop((166, 0, 704, 18))
                piece.paste(ImageChops.multiply(right, Image.new('RGB', right.size, MARK)), (166, 0))
            im.paste(piece.resize((RR-L-60, h), Image.Resampling.LANCZOS), (L+30, z))
            z += h
            if i < 2:
                for x in range(L+30, RR-30, 40):
                    d.line((x, z+13, x+20, z+13), fill='#a49d8d', width=4)
                z += 26
    a = z+88
    t(L, a, 'Three lines of the email. The rest is left out, a name is covered. The last line goes on: “client.”', 62, 520, SEC, width=RR-L)
    y = a+42
    d.line((L, y, RR, y), fill=INK, width=4)

    # 3: the settlements
    y0, x1, X2 = y+94, 1130, 1260
    t(L, y0, '3  Settled in 2023', 84, 780, width=x1-L)
    h, b0 = 210, y0+50
    for who, c, words in (('Epstein’s victims', RUST, 'with Epstein’s victims'), ('U.S. Virgin Islands', INK, 'with the U.S. Virgin Islands')):
        w1 = round((x1-L)*money[who]/290000000)
        d.rectangle((L, b0, L+w1, b0+h), fill=c)
        amount = f"${money[who]//10**6} million"
        if w1 > 800:
            t(L+34, b0+136, amount, 104, 700, PAPER)
        else:
            t(L+w1+34, b0+136, amount, 104, 700, c)
        t(L, b0+h+76, words, 64, 540, SEC)
        b0 += h+130
    t(L, b0+70, f'Together ${sum(money.values())//10**6} million', 84, 780, width=x1-L)
    a = b0+90

    # 4: against
    t(X2, y0, '4  What speaks against it', 84, 780, width=RR-X2)
    b = y0+104
    for s in ('No document we have says how many of the 200 were closed.',
              'The vice president went by newspapers, and then found “no smoking guns” in Epstein’s accounts, the bank says.',
              'JPMorgan says its compliance staff worried about the bank’s reputation, not about what he did with his accounts.',
              'The award was given for the agency’s efforts. The official who accepted it for JPMorgan recommended dropping Epstein.',
              'JPMorgan says it would never have kept him had it believed that he used the bank for his crimes. It did not admit liability to the victims, according to CNBC. No court ruled that it was liable.'):
        d.rectangle((X2, b-44, X2+26, b-18), fill=INK)
        b = para(X2+62, b, s, 66, RR-X2-62, 520, INK, 1.2, serif=False)+20
    y = max(a, b-62)+16
    d.line((L, y, RR, y), fill=INK, width=4)
    y = para(L, y+70, 'Sources: U.S. Virgin Islands v. JPMorgan Chase, 22-cv-10904, court exhibits; Immigration and Customs Enforcement, March 20, 2012; Senate Finance Committee Democratic staff, August 2026, with the picture of the email. The yellow is mine.', 54, RR-L, 480, MUTE, 1.2, serif=False)
    return im.crop((0, 0, W, int(y-20)))

def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 430, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)
