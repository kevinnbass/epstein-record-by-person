"""Cuts the two passages out of the live pages and writes where the yellow goes. No name, byline or picture lies inside the cuts.
python3 -B build/cut.py OUT_FOLDER      (needs playwright with chromium, and pillow)"""
import io, json, sys
from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright
JOBS = [('crimson', 520, 9, 'https://www.thecrimson.com/article/2006/9/13/harvard-to-keep-epstein-gift-after/', 'The University is not considering returning this gift.'),
        ('harvard', 453, 3, 'https://www.harvard.edu/president/news-and-statements-by-president-bacow/2019/a-message-to-the-community-regarding-jeffrey-epstein/', 'Jeffrey Epstein\u2019s crimes were repulsive and reprehensible.')]
FIND = '''(w)=>{const n=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);let t;while(t=n.nextNode()){const i=t.data.indexOf(w);if(i<0||!t.parentElement.offsetParent)continue;
 const g=(a,b)=>{const r=document.createRange();r.setStart(t,a);r.setEnd(t,b);return r};g(i,i+1).startContainer.parentElement.scrollIntoView();window.scrollBy(0,g(i,i+1).getBoundingClientRect().top-500);
 const f=r=>[...r.getClientRects()].map(x=>[x.left,x.top,x.right,x.bottom]).filter(x=>x[2]-x[0]>2);return {all:f(g(0,t.data.length)),yellow:f(g(i,i+w.length)),text:t.data}}return null}'''
K = 8

if __name__ == '__main__':
    out, info = Path(sys.argv[1]), {}
    with sync_playwright() as p:
        b = p.chromium.launch(args=['--no-sandbox'])
        for name, width, most, url, words in JOBS:
            g = b.new_page(viewport={'width': width, 'height': 1100}, device_scale_factor=K)
            g.goto(url, wait_until='load', timeout=600000)
            g.wait_for_timeout(3000)
            g.evaluate(FIND, words)
            g.wait_for_timeout(700)
            d = g.evaluate(FIND, words)
            im = Image.open(io.BytesIO(g.screenshot())).convert('RGB')
            rows = d['all'][:most]
            x0, x1 = min(r[0] for r in rows)-4, max(r[2] for r in rows)+4
            y0, y1 = rows[0][1]-3, rows[-1][3]+3
            im = im.crop([round(v*K) for v in (x0, y0, x1, y1)])
            ground = im.getpixel((2, 2))                               # a grey ground of the page becomes white
            im = Image.merge('RGB', [c.point(lambda v, g=g0: min(255, round(v*255/g))) for c, g0 in zip(im.split(), ground)])
            im.save(out/f'{name}.png', optimize=True)
            info[name] = {'yellow': [[round((r[0]-x0-1)*K), round((r[1]-y0)*K), round((r[2]-x0+1)*K), round((r[3]-y0)*K)] for r in d['yellow']], 'text': d['text']}
    (out/'cuts.json').write_text(json.dumps(info, indent=1, ensure_ascii=False), encoding='utf-8')
    print(json.dumps(info, ensure_ascii=False)[:1800])
