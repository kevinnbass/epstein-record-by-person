"""Draws CARD.png (one week of the jail's own lists) and TIMELINE.png (all decisions, 2005 to 2019) from tables/. python3 -IB build/draw_card.py [OUTFOLDER]"""
import csv, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
H = Path(__file__).resolve().parent
P = H.parent
W, L, R = 3000, 110, 2890
PAPER, INK, SEC, RULE, RUST, YELLOW, GRAY = '#faf9f5', '#141413', '#4a4843', '#cfc9bb', '#9a3e20', '#ffe27a', '#c4beb0'


def font(n, w, serif=False):
    f = ImageFont.truetype(str(H/'fonts'/('newsreader.woff2' if serif else 'inter.woff2')), n)
    f.set_variation_by_axes([w, 48] if serif else [24, w])
    return f


def table(n):
    return list(csv.DictReader(open(P/'tables'/n, encoding='utf-8'), delimiter='\t'))


def wrap(s, f, width):
    rows, row = [], ''
    for w in s.split():
        if row and f.getlength(row+' '+w) > width:
            rows.append(row)
            row = w
        else:
            row = (row+' '+w).strip()
    return rows+[row]


def head(g, parts, sub):
    """parts: title lines, each a list of (text, color)"""
    y = 60
    f = next(font(n, 650, True) for n in range(196, 139, -4) if all(sum(font(n, 650, True).getlength(t) for t, c in ln) <= R-L for ln in parts))
    for ln in parts:
        y += 204
        x = L
        for t, c in ln:
            g.text((x, y), t, font=f, fill=c, anchor='ls')
            x += f.getlength(t)
        assert x <= R, ln
    y += 34
    f = font(66, 520)
    for s in wrap(sub, f, R-L):
        y += 88
        g.text((L, y), s, font=f, fill=SEC, anchor='ls')
    return y


def foot(g, y, lines):
    f = font(48, 500)
    for s in lines:
        for q in wrap(s, f, R-L):
            y += 63
            g.text((L, y), q, font=f, fill=SEC, anchor='ls')
    return y+74


def hours(s):
    a, b = s.split(':')
    return int(a)+int(b)/60


def week():
    rows = table('the_week.tsv')
    im = Image.new('RGB', (W, 3700), PAPER)
    g = ImageDraw.Draw(im)
    y = head(g, [[("Jeffrey Epstein’s jail", INK)], [('let him out ', INK), ('up to 16 hours a day', RUST)]], "The hours on the jail’s own list, July 6 to 12, 2009. The other men on it mostly got 12.")
    x0, h = 600, 208
    X = lambda t: x0+(R-x0)*t/24
    y += 150
    f = font(74, 600)
    for t, s, a in ((7, 'out at 7 a.m.', 'ls'), (23, 'due back at 11 p.m.', 'rs')):
        g.text((X(t), y), s, font=f, fill=RUST, anchor=a)
    y += 34
    top = y
    for i, r in enumerate(rows):
        a, b = y+20, y+h-20
        g.text((L, y+h/2), r['weekday'], font=font(76, 600), fill=INK, anchor='lm')
        g.rectangle((X(0), a, X(24), b), fill=GRAY)
        g.rectangle((X(hours(r['list_time_out'])), a, X(hours(r['list_time_in'])), b), fill=RUST)
        if r['home_from']:
            u, v = X(hours(r['home_from'])), X(hours(r['home_until']))
            g.rectangle((u, a, v, b), fill=YELLOW)
            g.text(((u+v)/2, y+h/2), 'home', font=font(82, 650), fill=INK, anchor='mm')
        if i == 0:
            g.text((X(3.5), y+h/2), 'in jail', font=font(82, 650), fill=INK, anchor='mm')
            g.text((X(15), y+h/2), 'out', font=font(82, 650), fill='white', anchor='mm')
        y += h
    y += 40
    y = foot(g, y, ["7:00 and 23:00 are printed on the list. Some nights he was back earlier. Yellow: deputies wrote that they escorted him to his house at about noon and back at about 2:30 p.m.",
                    "Source: Palm Beach County Sheriff’s Office, work release lists and deputies’ reports, Epstein files, EFTA01308629."])
    return im.crop((0, 0, W, y))


def when(d):
    """the day of a row as a year with a fraction; a row with only a month stands in its middle, one with only a year in July"""
    d = d.split(' ')[0]
    q = [int(v) for v in d.split('-')]
    return q[0]+((q[1]-1)/12 if len(q) > 1 else 0.5)+((q[2]-1)/372 if len(q) > 2 else 1/24 if len(q) > 1 else 0)


def timeline():
    rows = [r for r in table('all_the_decisions.tsv') if r['counted_as'] != 'NOT COUNTED']
    for r in rows:
        r['way'] = r['counted_as']
    n = {k: sum(r['way'] == k for r in rows) for k in ('HIS WAY', 'AGAINST', 'SPLIT', 'UNCLEAR')}
    S = "Palm Beach Sheriff's Office"
    s = [r for r in rows if r['office'] == S]
    assert len(s) == 3 and all(r['way'] == 'HIS WAY' for r in s), 'the title says that none of the decisions against him came from the sheriff'
    im = Image.new('RGB', (W, 3700), PAPER)
    g = ImageDraw.Draw(im)
    y = head(g, [[(f"None of {n['AGAINST']} decisions against", INK)], [('Jeffrey Epstein came from ', INK), ('the sheriff', RUST)]], f"{len(rows)} decisions about him by police, prosecutors, courts and jails, one square each")
    X = lambda t: L+(R-L)*(t-2005)/15
    b = 86
    bins = {}
    for r in rows:
        k = int((when(r['day'])-2005)*2)
        bins.setdefault((k, r['way'] if r['way'] in ('HIS WAY', 'AGAINST') else 'MID'), []).append(r)
    up = max(len(v) for (k, w), v in bins.items() if w == 'HIS WAY')
    dn = max(len(v) for (k, w), v in bins.items() if w == 'AGAINST')
    y += 150
    zero = y+up*b
    low = zero+90
    end = low+dn*b+20
    g.rectangle((X(2008.5), y-90, X(2009.5), end), fill=YELLOW)
    g.text((X(2009.5)+30, y-20), "in the sheriff's jail", font=font(80, 600), fill=INK, anchor='ls')
    g.text((X(2011.5)+110, zero-200), f"{n['HIS WAY']} went his way", font=font(124, 650, True), fill=RUST, anchor='ls')
    g.text((X(2011.5)+110, low+240), f"{n['AGAINST']} went against him", font=font(124, 650, True), fill=INK, anchor='ls')
    for (k, w), v in sorted(bins.items()):
        v.sort(key=lambda r: r['office'] != S)
        x = X(2005+k/2)+(X(2005.5)-X(2005)-b)/2
        for i, r in enumerate(v):
            if w == 'HIS WAY':
                g.rectangle((x+4, zero-(i+1)*b+4, x+b-4, zero-i*b-4), fill=RUST if r['office'] == S else '#d9a893')
            elif w == 'AGAINST':
                g.rectangle((x+4, low+i*b+4, x+b-4, low+(i+1)*b-4), fill=SEC)
            else:
                m, c = 15, x+b/2-(len(v)-1)*20+i*40
                g.ellipse((c-m, zero+45-m, c+m, zero+45+m), outline=SEC, width=6)
    y = end+90
    for t in range(2005, 2020, 2):
        g.text((X(t+0.5), y), str(t), font=font(74, 600), fill=SEC, anchor='ms')
    y = foot(g, y+50, [f"Dark red: the three by the sheriff who ran the jail. Circles: {n['SPLIT']} split, {n['UNCLEAR']} unclear. Counted where two readers agree. Why somebody decided so isn't judged.",
                       'Source: reports of the Justice Department and of New Mexico, court papers and the Epstein files, each with its page in the table.'])
    return im.crop((0, 0, W, y))


if __name__ == '__main__':
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else P
    for name, im in (('CARD', week()), ('TIMELINE', timeline())):
        im.save(out/f'{name}.png')
        for w in (390, 1000):
            im.resize((w, round(im.height*w/W)), Image.Resampling.LANCZOS).save(out/f'{name}_{w}.png')
        print(name, im.size)
