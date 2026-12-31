"""Draws CARD.png and three previews: two emails from a New York Times reporter to Jeffrey Epstein, cut out of the released pages, and the number of emails between them."""
import csv
import sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, L, RR = 3600, 105, 3495
PAPER, INK, SEC, RUST, HAIR = '#faf9f5', '#141413', '#4a4843', '#b23a14', '#a39b8b'


def table(n):
    with (ROOT/'tables'/(n+'.tsv')).open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))


@lru_cache(None)
def font(s, w=550, serif=False):
    f = ImageFont.truetype(str(ROOT/'build/fonts'/('newsreader.woff2' if serif else 'inter.woff2')), s)
    f.set_variation_by_axes([w, 48] if serif else [26, w])
    return f


def draw():
    im = Image.new('RGB', (W, 4300), PAPER)
    d = ImageDraw.Draw(im)
    n = sum(int(r['emails from the reporter to Jeffrey Epstein, at least']) for r in table('the_emails_by_year'))

    def t(x, y, s, size, w=550, c=INK, serif=False):
        while x+d.textlength(s, font=font(size, w, serif)) > RR+2:
            size -= 1
        if size < 44:
            raise ValueError('does not fit: '+s)
        d.text((x, y), s, fill=c, font=font(size, w, serif), anchor='ls')

    def cut(name, y):
        with Image.open(ROOT/'build/crops'/(name+'.png')) as c:
            c = c.convert('RGB')
        im.paste('white', (L, y, RR, y+c.height+36))
        im.paste(c, (L+14, y+18))
        d.rectangle((L, y, RR, y+c.height+36), outline=HAIR, width=5)
        return y+c.height+36

    t(L, 250, 'The New York Times has no right', 236, 620, serif=True)
    t(L, 492, 'to lecture anybody about Epstein', 236, 620, RUST, True)
    t(L, 640, 'Jeffrey Epstein had a friend on its staff.', 104, 640)

    t(L, 860, 'July 22, 2009, the day Epstein got out of jail', 86, 740)
    t(L, 962, 'A finance reporter of the Times to Epstein', 70, 520, SEC)
    y = cut('day_of_release', 1000)

    if n <= 350:
        raise ValueError('not more than 350 emails')
    t(L-8, y+330, 'More than 350 emails', 330, 620, RUST, True)
    t(L, y+450, 'from this one reporter to Epstein, July 22, 2009 to December 19, 2018', 86, 640)
    y += 450

    t(L, y+220, 'November 29, 2018, the day after the Miami Herald’s investigation of the case', 80, 740)
    t(L, y+322, 'The same reporter to Epstein, after the Times had benched the reporter from professional contact', 66, 520, SEC)
    y = cut('day_after_the_herald', y+360)

    y += 112
    for s in ('Gray bars are ours: the reporter’s name and an address. The benching: NPR, August 22, 2019. The reporter had told the',
              'editors about asking Epstein for $30,000 for a Harlem school. No paper here says that the Times knew of the later emails.',
              'On December 1, 2018 the reporter also told Epstein to own up to the past. Count: emails with the reporter as sender and',
              'Epstein as receiver in the header, copies removed. Justice Department files EFTA02440727 and EFTA02613482.'):
        t(L, y, s, 58, 480, SEC)
        y += 78
    return im.crop((0, 0, W, y+10))


def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 430, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)
        print(n, p.size)
