#!/usr/bin/env python3
"""Draw CARD__v2.png (the letter of Goldman Sachs) and CARD__v3.png (the messages by half-year) again and compare them with this folder's files.

    python3 -IB build/card_v2/draw.py [--out NEW_FOLDER]

The words are in settings.json, the letter is page/CUT_LETTER.png, the numbers are tables/half_years.tsv and must add up to the number in tables/summary.tsv."""
import argparse
import csv
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
import sys

from PIL import Image, ImageChops, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
FOLDER = HERE.parent.parent
PAPER, INK, INK2, MUTED, LINE, ACCENT, ACCENT_TEXT, YELLOW = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', (255, 226, 122)
W, M, CW, TALLEST = 2000, 90, 1820, 2500


def font(name, size, *axes):
    f = ImageFont.truetype(str(HERE.parent / 'fonts' / name), size)
    f.set_variation_by_axes(list(axes))
    return f


def inter(size, weight=400):
    return font('inter.woff2', size, min(32, max(14, size)), weight)


def serif(size):
    return font('newsreader.woff2', size, 650, 72)


def wrap(text, f, width):
    out, line = [], ''
    for word in text.split():
        longer = (line + ' ' + word).strip()
        if f.getlength(longer) <= width:
            line = longer
        else:
            out.append(line)
            line = word
    return out + [line]


def even(text, f):
    """As few lines as fit, and those as even as they get."""
    best, low, high = wrap(text, f, CW), CW * .5, CW
    if len(best) > 1:
        for _ in range(10):
            middle = (low + high) / 2
            lines = wrap(text, f, middle)
            if len(lines) <= len(best) and max(map(f.getlength, lines)) <= middle:
                high, best = middle, lines
            else:
                low = middle
    return best


def yellow(image, boxes):
    layer = Image.new('RGB', image.size, 'white')
    for box in boxes:
        ImageDraw.Draw(layer).rectangle(box, fill=YELLOW)
    return ImageChops.multiply(image, layer)


class Card:
    def __init__(self):
        self.image = Image.new('RGB', (W, 9000), PAPER)
        self.draw, self.y = ImageDraw.Draw(self.image), 78

    def text(self, words, f, fill, height):
        for line in even(words, f):
            self.draw.text((M, self.y), line, font=f, fill=fill)
            self.y += round(f.size * height)

    def rule(self):
        self.draw.rectangle([M, self.y, W - M, self.y + 3], fill=LINE)
        self.y += 4

    def panel(self, image, bar):
        left = 24 if bar else 0
        width = CW - 60 - left
        if image.width != width:
            image = image.resize((width, round(image.height * width / image.width)), Image.LANCZOS)
        high = image.height + 60
        self.draw.rectangle([M, self.y, W - M, self.y + high], fill='white' if bar else image.getpixel((2, 2)), outline=LINE, width=4)
        if bar:
            self.draw.rectangle([M, self.y, M + 13, self.y + high], fill=ACCENT)
        self.image.paste(image, (M + 30 + left, self.y + 30))
        self.y += high

    def done(self):
        return self.image.crop((0, 0, W, self.y + 66)) if self.y + 66 <= TALLEST else None


def letter(s):
    """The paragraph as it stands on the page, its marked words once more, enlarged."""
    cut = json.loads((FOLDER / f"page/{s['cut']}.json").read_text(encoding='utf-8'))
    page = Image.open(FOLDER / f"page/{s['cut']}.png").convert('RGB')
    pieces = [page.crop(box) for box in cut['marks']]
    pieces = [yellow(p, [[0, 0, p.width, p.height]]) for p in pieces]
    for size in (112, 100, 88, 76):
        c = Card()
        c.text(s['top'], inter(60, 600), INK2, 1.2)
        c.y += 14
        c.rule()
        c.y += 40
        c.panel(yellow(page, cut['marks']), False)
        c.y += 26
        scale = min(size / min(p.height for p in pieces), (CW - 84) / max(p.width for p in pieces))
        big, y = Image.new('RGB', (CW - 84, sum(round(p.height * scale) + 14 for p in pieces)), 'white'), 0
        for p in pieces:
            p = p.resize((round(p.width * scale), round(p.height * scale)), Image.LANCZOS)
            big.paste(p, (0, y))
            y += p.height + 14
        c.panel(big, True)
        c.y += 48
        c.text(s['below'], serif(84), INK, 1.1)
        c.y += 14
        c.text(s['foot'], inter(48), MUTED, 1.35)
        if c.done():
            return c.done()
    raise SystemExit('the card is too tall')


def bars(s):
    read = lambda name: list(csv.DictReader(open(FOLDER / f'tables/{name}.tsv', encoding='utf-8'), delimiter='\t'))
    rows = [(r['half_year'], int(r['messages'])) for r in read(s['table'])]
    whole = next(int(r['value']) for r in read('summary') if r['what'] == 'different messages between the two, at least')
    if sum(n for _, n in rows) != whole or f'{whole:,}' not in s['top']:
        raise SystemExit('the bars do not add up to the number in the title')
    for thick, step, size in ((74, 34, 54), (56, 24, 50), (44, 16, 48)):
        c, bold = Card(), inter(size + 4, 700)
        c.text(s['top'], serif(104), INK, 1.08)
        c.y += 16
        c.text(s['below'], inter(50), INK2, 1.3)
        c.y += 24
        c.rule()
        c.y += 28
        room = max(bold.getlength(str(n)) for _, n in rows) + 30
        for half, n in rows:
            on = half == s['point']
            c.text(half[:4] + ',' + half[4:], inter(size, 600 if on else 500), ACCENT_TEXT if on else INK, 1.25)
            wide = (CW - room) * n / max(v for _, v in rows)
            c.y += 4
            c.draw.rectangle([M, c.y, M + wide, c.y + thick], fill=ACCENT if on else INK2)
            c.draw.text((M + wide + 22, c.y + thick / 2), str(n), font=bold, fill=INK, anchor='lm')
            c.y += thick + step
        c.rule()
        c.y += 22
        c.text(s['foot'], inter(48), MUTED, 1.32)
        if c.done():
            return c.done()
    raise SystemExit('the card is too tall')


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--out', type=Path)
    a = cli.parse_args()
    for line in (FOLDER / 'MANIFEST.sha256').read_text().splitlines():
        digest, name = line.split('  ', 1)
        if sha256((FOLDER / name).read_bytes()).hexdigest() != digest:
            raise SystemExit('changed file: ' + name)
    if a.out:
        if a.out.resolve().is_relative_to(FOLDER):
            raise SystemExit('use a new folder outside this one')
        a.out.mkdir(parents=True, exist_ok=True)
    wrong = []
    for name, s in json.loads((HERE / 'settings.json').read_text(encoding='utf-8')).items():
        image = letter(s) if 'cut' in s else bars(s)
        png = BytesIO()
        image.save(png, format='PNG')
        if a.out:
            (a.out / name).write_bytes(png.getvalue())
        there = Image.open(FOLDER / name).convert('RGB')
        same = there.size == image.size and ImageChops.difference(there, image).getbbox() is None
        print('SAME ' if same else 'OTHER', name)
        wrong += [] if same else [name]
    if wrong:
        raise SystemExit('card_v2: DIFFERENT ' + ', '.join(wrong))
    print('card_v2: PASS')


if __name__ == '__main__':
    main()
