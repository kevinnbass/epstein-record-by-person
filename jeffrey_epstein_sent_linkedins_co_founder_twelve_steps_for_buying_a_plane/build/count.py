"""Check the quotations, the page, the picture and the file list. Success ends with count: PASS."""
import argparse, csv, hashlib, html, json, re, subprocess, sys
from pathlib import Path
from PIL import Image, ImageChops
sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
ROOT = Path(__file__).resolve().parent.parent


def need(ok, what):
    if not ok:
        raise ValueError(what)


def rows(p):
    with p.open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t'))


def digest(b):
    return hashlib.sha256(b).hexdigest()


def plain(s):
    return re.sub(r'\s+', '', s.replace('’', "'"))


def paper(folder, r):
    """the words of one source as text"""
    j = folder/(r['source']+'.json')
    if j.exists():
        t = json.loads(j.read_text(encoding='utf-8'))['rows'][0]['row']['full_text']
        need(digest(t.encode()) == r['sha256_of_the_text_in_the_dataset'], 'text of '+r['source'])
        return t
    f = folder/r['file']
    if f.suffix == '.pdf':
        return re.sub(r'\n\s*USCA11 Case[^\n]*', '', subprocess.run(['pdftotext', '-layout', f, '-'], capture_output=True, text=True, check=True).stdout)
    return html.unescape(re.sub('<[^>]*>', ' ', f.read_text(encoding='utf-8', errors='replace')))


def check(papers):
    words, src = rows(ROOT/'tables/the_words.tsv'), {r['source']: r for r in rows(ROOT/'sources.tsv')}
    page, limits = [(ROOT/n).read_text(encoding='utf-8') for n in ('README.md', 'LIMITS.md')]
    for r in words:
        need(r['source'] in src, 'no source '+r['source'])
        need(plain(r['words']) in plain(page), 'not on the page: '+r['words'][:60])
    steps = ROOT/'tables/the_twelve_steps.tsv'
    if steps.exists():
        s = rows(steps)
        need([r['step'] for r in s] == ['opening']+[str(i) for i in range(1, 13)], 'twelve steps')
        need(all(r['words'].startswith(r['step']) for r in s[1:]), 'the numbers of the steps')
    if papers:
        for r in src.values():
            need(digest((papers/r['file']).read_bytes()) == r['sha256_of_the_file_or_page_image'], 'file of '+r['source'])
        said = {k: plain(paper(papers, r)) for k, r in src.items()}
        for r in words:
            need(plain(r['words']) in said[r['source']], 'not in its source: '+r['words'][:60])
        if steps.exists():
            whole = plain(' '.join(r['words'] for r in s))
            a, b = whole.split(plain('[a first name]'))
            t = said['EFTA00849488']
            i = t.find(a)
            need(i >= 0 and 0 < t.find(b, i+len(a))-i-len(a) < 12, 'the whole email')
            print('The whole email stands in its source, word for word, but for one name.')
        print(f'{len(words)} quotations stand in their sources.')
    for link in re.findall(r'\]\((?!https?:|\.\./)([^)#]+)[^)]*\)', page+limits):
        need((ROOT/link).is_file(), 'local link '+link)
    import draw_card
    for name, im in draw_card.pictures():
        with Image.open(ROOT/name) as saved:
            need(saved.size == im.size and ImageChops.difference(saved.convert('RGB'), im).getbbox() is None, 'picture differs: '+name)
    listed = set()
    for line in (ROOT/'MANIFEST.sha256').read_text().splitlines():
        h, n = line.split('  ', 1)
        need(digest((ROOT/n).read_bytes()) == h, 'changed: '+n)
        listed.add(n)
    print('The card, the previews and all files match.')
    print('count: PASS')


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--check', action='store_true')
    p.add_argument('--papers', type=Path)
    try:
        check(p.parse_args().papers)
    except (ValueError, KeyError, OSError) as exc:
        sys.exit('count: FAIL: '+str(exc))
