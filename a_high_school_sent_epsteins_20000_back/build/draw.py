#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png (Python 3 and Pillow). The pictures in build/art are two crops of one page of the Epstein files,
EFTA01108704, levelled by 3.2 degrees; the bank numbers are covered. The governor's message (EFTA01616715) is set in type, word for word."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, GIVEN, EXEMPT
from PIL import Image, ImageChops, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#c9c4b6'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3750), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a)
        assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= 3750, ('runs out', txt, b); return b
    def head(s, kick, title):
        s.t(L, 85, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 185, R, 188], fill=LINE); y = 225; z = 232
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.02)
        return y + 50
    def crop(s, name, x, y, w, marks=()):
        """a crop of the page, w wide; marks = boxes in the pixels of the crop, laid over as a marker pen would"""
        p = Image.open(f'{ROOT}/build/art/{name}.png').convert('RGB'); k = w / p.width; h = round(p.height * k); p = p.resize((w, h), Image.LANCZOS)
        m = Image.new('RGB', p.size, 'white'); d = ImageDraw.Draw(m)
        for a in marks: d.rectangle([v * k for v in a], fill='#ffe27a')
        s.i.paste(ImageChops.multiply(p, m), (x, y)); return y + h
    def foot(s, y, src):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 30
        for l in src: s.t(L, y, l, 70, MUTE); y += 84
        s.i = s.i.crop((0, 0, W, y + 30))
    def save(s, n): assert s.i.height <= 1.25 * W, s.i.height; s.i.save(f'{ROOT}/{n}', optimize=True); print(n, s.i.size)
def card1():
    c = Card(); y = c.head('U.S. Virgin Islands, 2016', ["A public high school sent", "Epstein's $20,000 back.", 'Then the governor texted.'])
    def box(h): c.d.rectangle([L, y, R, y + h], fill='white', outline=GREY, width=4)
    c.t(L, y, "March 4: the school's check to Epstein's company", 92, ACCT, 700); y += 130
    box(1068); e = c.crop('check_top', L + 30, y + 25, R - L - 60, [(676, 124, 850, 172)]); c.d.rectangle([L + 30, e + 18, R - 30, e + 21], fill=LINE); c.crop('check_memo', L + 30, e + 40, R - L - 60, [(38, 7, 256, 54)]); y += 1068 + 60
    c.t(L, y, "April 13: the governor's text to Epstein", 92, ACCT, 700); y += 130; z = 122; f = font('i', z, 500)
    c.d.rounded_rectangle([L, y, R, y + 740], 60, fill='#ebe8df'); y += 52
    for l in (["You're most welcomed. Will advise."], ['Comm of ed will contact your offices'], ['for ', '*annual donation.'], ['*Make payable Dept. Of Education.']):
        x = L + 70
        for q in l:
            m = q.startswith('*'); q = q.lstrip('*'); w = c.d.textlength(q, font=f)
            if m: c.d.rectangle([x - 12, y + 4, x + w + 12, y + 148], fill='#ffe27a')
            c.t(x, y + 16, q, z, INK, 500); x += w
        y += 160
    y += 105
    c.foot(y, ["The school's letter gives no reason for the return. The school is part of the", 'Department of Education. Source: Epstein files, EFTA01108704, EFTA01616715.']); c.save('CARD.png')
def card2():
    n = round(EXEMPT / GIVEN); c = Card(); y = c.head("Jeffrey Epstein's company in the U.S. Virgin Islands, 2013 to 2017", ["Epstein's company gave $354,880.", 'Its tax break: about $73.6 million.'])
    assert n == 207; cols = 23; g = 16; q = (R - L - g * (cols - 1)) / cols
    sq = lambda i, j, top, col: c.d.rectangle([L + i * (q + g), top + j * (q + g), L + i * (q + g) + q, top + j * (q + g) + q], fill=col)
    c.t(L, y, 'Given to charity and public school programs', 92, ACCT, 700); y += 130; sq(0, 0, y, ACC); c.t(L + q + 40, y + q / 2, '$354,880', 104, ACCT, 700, 'lm'); y += q + 75
    c.t(L, y, 'Taxes it was let off: about 207 times as much', 92, INK, 700); y += 130
    for k in range(n): sq(k % cols, k // cols, y, '#4a4843')
    y += 9 * (q + g) + 45
    c.foot(y, ['Each square is $354,880. The tax deal asked for at least $250,000 in gifts over the', "five years. Source: the Virgin Islands government's compliance report, 2018."]); c.save('CARD_2.png')
if __name__ == '__main__': card1(); card2()
