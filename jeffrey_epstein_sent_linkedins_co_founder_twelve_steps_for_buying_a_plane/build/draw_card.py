"""Draws CARD.png and two previews: the whole email with its twelve steps, set in type."""
import csv, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, R = 3000, 3600, 110, 2890
paper, ink, sec, rust, yellow, gray = '#faf9f5', '#141413', '#4a4843', '#9a3e20', '#ffe27a', '#b5afa2'
MARK = ('I will hold your hand all along the way.', 'pilots should be local to you and married.',
        'take off your clothes. go to sleep in your own bed with your own sheets and pillows.')


def font(n, w, serif):
    f = ImageFont.truetype(ROOT/'build/fonts'/('newsreader.woff2' if serif else 'inter.woff2'), n)
    f.set_variation_by_axes([w, 48] if serif else [24, w])
    return f


def draw():
    im = Image.new('RGB', (W, H), paper)
    g = ImageDraw.Draw(im)

    def text(x, y, s, n, w, c=ink, serif=False):
        f = font(n, w, serif)
        assert g.textlength(s, font=f) <= R-x, 'too wide: '+s
        g.text((x, y), s, font=f, anchor='ls', fill=c)

    def para(x, y, s, n, gap, first=0):
        f = font(n, 500, True)
        s = s.replace('[a first name]', '▮').replace(' ).', '\u00a0).')
        spans = [(s.index(m), s.index(m)+len(m)) for m in MARK if m in s]
        cur, at, line, lines = first, 0, [], []
        for w in s.split(' '):
            i = s.index(w, at)
            at = i+len(w)
            z = 150 if w == '▮' else g.textlength(w, font=f)
            if line and x+cur+z > R-24:
                lines.append(line)
                line, cur = [], 0
            line.append((w, cur, z, any(a <= i < b for a, b in spans)))
            cur += z+g.textlength(' ', font=f)
        lines.append(line)
        for l in lines:
            for k, (w, xx, z, hot) in enumerate(l):
                if hot:
                    to = l[k+1][1] if k+1 < len(l) and l[k+1][3] else xx+z+6
                    g.rectangle((x+xx-6, y-n*.80, x+to, y+n*.27), fill=yellow)
            for w, xx, z, hot in l:
                if w == '▮':
                    g.rectangle((x+xx, y-n*.66, x+xx+z, y+n*.10), fill=gray)
                else:
                    g.text((x+xx, y), w, font=f, anchor='ls', fill=ink)
            y += gap
        return y
    text(L, 200, 'Jeffrey Epstein sent LinkedIn’s co-founder', 138, 680, serif=True)
    text(L, 352, 'twelve steps for buying a plane', 138, 680, serif=True)
    text(L, 452, 'To Reid Hoffman, August 4, 2015, seven years after Epstein’s conviction', 60, 560, sec)
    with (ROOT/'tables/the_twelve_steps.tsv').open(encoding='utf8') as f:
        steps = [r['words'] for r in csv.DictReader(f, delimiter='\t')]
    top = 520
    y = para(L+50, top+150, steps[0], 114, 150)+10
    for s in steps[1:]:
        y = para(L+50, y, s, 82, 98)+18
    end = y-50
    g.rectangle((L, top, R, end), outline=gray, width=4)
    text(L, end+92, 'The whole message, word for word, set in our type, a line for each step. The gray bar is ours, over a', 50, 480, sec)
    text(L, end+158, 'private person’s name. No email on our page says that Hoffman bought a plane.', 50, 480, sec)
    text(L, end+224, 'Source: Justice Department, Epstein files, EFTA00849488', 50, 480, sec)
    end = int(end+300)
    assert end <= H, 'too high '+str(end)
    return im.crop((0, 0, W, end))


def pictures():
    im = draw()
    yield 'CARD.png', im
    for w in (390, 1000):
        yield f'preview{w}.png', im.resize((w, round(im.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, i in pictures():
        i.save(ROOT/n)
        print(n, i.size)
