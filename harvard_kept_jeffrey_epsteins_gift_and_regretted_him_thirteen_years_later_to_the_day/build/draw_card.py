"""Draws CARD.png from build/card.json with build/bigcard.py: two cuts of the real pages, each under its day in large letters. build/cut.py makes the cuts.
python3 -B build/draw_card.py OUT_FOLDER      (needs pillow)"""
import json, sys
from pathlib import Path
from PIL import Image
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import bigcard


class Card(bigcard.Card):
    """the line above each passage is set large"""
    def fit(self, s, mark, sizes, w, serif, width, most):
        if w == 620 and not serif:
            sizes, w, serif, most = range(170, 79, -2), 650, True, 1
            self.after = 22
        return super().fit(s, mark, sizes, w, serif, width, most)

    def rows(self, *a, **k):
        y = super().rows(*a, **k)
        self.y += getattr(self, 'after', 0)
        self.after = 0
        return y


def title_rows(ws, f, width):
    """the title breaks where card.json says"""
    out, i = [], 0
    for s in TITLE:
        n = len(s.split())
        out += bigcard.lines(ws[i:i+n], f, width)
        i += n
    return out


if __name__ == '__main__':
    out = Path(sys.argv[1])
    d = json.loads((HERE/'card.json').read_text(encoding='utf-8'))
    TITLE = d['title_lines']
    if ' '.join(TITLE) != d['title'].replace('*', ''):
        raise SystemExit('the title and its lines differ')
    bigcard.even = title_rows
    bad = bigcard.rules(d)
    if bad:
        raise SystemExit('REFUSED: '+'; '.join(bad))
    im, _ = Card(bigcard.curl(d)).draw(HERE)
    im.save(out/'CARD.png', optimize=True)
    for w in (390, 1000):
        im.resize((w, round(im.height*w/im.width)), Image.Resampling.LANCZOS).save(out/f'CARD_{w}.png', optimize=True)
    (out/'ALT.txt').write_text(bigcard.alt(d), encoding='utf-8')
    print('ok', im.size)
