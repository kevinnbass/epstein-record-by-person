"""Draws CARD.png from build/card.json with build/bigcard.py: two cuts of the real pages, each under a large line with who, when and how much.
python3 -B build/draw_card.py OUT_FOLDER      (needs pillow)
python3 -B build/draw_card.py OUT_FOLDER --cut MIT_REPORT.pdf LEAGUE_LETTER.pdf      (cuts the two passages again first; needs pdftoppm and pdfimages)"""
import json, subprocess, sys, tempfile
from pathlib import Path
from PIL import Image
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import bigcard

MIT_BOX = (1180, 1262, 3860, 2125)      # page 27 of the report (PDF page 29) at 600 dots an inch
LEAGUE_BOX = (132, 320, 756, 466)       # the letter's own picture, 816 x 1056


class Card(bigcard.Card):
    """the line above each passage is set large"""
    def fit(self, s, mark, sizes, w, serif, width, most):
        if w == 620 and not serif:
            sizes, w, serif, most = range(110, 79, -2), 650, True, 1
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


def cut(mit, league):
    with tempfile.TemporaryDirectory() as t:
        subprocess.run(['pdftoppm', '-r', '600', '-f', '29', '-l', '29', '-gray', '-png', mit, t+'/m'], check=True)
        subprocess.run(['pdfimages', '-png', '-f', '1', '-l', '1', league, t+'/l'], check=True)
        Image.open(next(Path(t).glob('m*.png'))).crop(MIT_BOX).save(HERE/'crops/mit.png', optimize=True)
        Image.open(next(Path(t).glob('l*.png'))).convert('RGB').crop(LEAGUE_BOX).save(HERE/'crops/league.png', optimize=True)


if __name__ == '__main__':
    out = Path(sys.argv[1])
    if '--cut' in sys.argv:
        cut(*sys.argv[sys.argv.index('--cut')+1:][:2])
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
