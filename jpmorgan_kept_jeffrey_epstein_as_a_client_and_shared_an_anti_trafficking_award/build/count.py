"""Check the tables, the page, the card and all pixels. --papers FOLDER looks up every quotation and value in its saved paper."""
import argparse
import csv
import hashlib
import html
import re
import sys
from pathlib import Path
from PIL import Image, ImageChops

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import draw_card
ROOT = Path(__file__).resolve().parent.parent
TITLE = 'JPMorgan kept Jeffrey Epstein as a client and shared an anti-trafficking award'


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def flat(t):
    return re.sub(r'[^a-z0-9$%]', '', re.sub(r'<[^>]+>', ' ', html.unescape(t)).lower())


def found(words, text):
    """A word in [ ] stands for a name: the pieces around it must follow each other, with at most 40 letters between them."""
    pieces = [re.escape(flat(z)) for z in re.split(r'\[[^\]]*\]', words) if flat(z)]
    return re.search('[a-z0-9$%]{1,40}'.join(pieces), text) is not None


def check(args):
    S, D, V = [draw_card.table(n) for n in ('the_sentences', 'the_dates', 'the_money')]
    page, limits, alt = [(ROOT/n).read_text(encoding='utf-8') for n in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need((len(S), len(D), len(V)) == (43, 8, 2), 'a row is missing')
    need([int(r['dollars']) for r in V] == [290000000, 75000000], 'the settlements')
    need([r['day'] for r in D] == ['2010-11', '2010-12-21', '2011-01-07', '2011-01-27', '2011-07-19', '2012-03', '2013-01-08', '2013-07-17'], 'the dates')
    need([r['kind'] for r in D].count('warning') == 4, 'four warnings')
    need(page.startswith('# '+TITLE+'\n') and alt.startswith('Title: '+TITLE+'.') and len(alt) < 1100, 'headline or ALT')
    keys = {r['key']: r for r in S}
    for r in D:
        need(f"| {r['as printed']} | {r['what happened']} |" in page, 'a date on the page')
        need(r['as printed'] in alt and keys[r['key of the sentence']]['saved file'] == r['saved file'], 'a date in the description')
    for r in V:
        need(f"| {r['settled with']} | ${int(r['dollars']):,} |" in page and f"{int(r['dollars']):,}" in r['the words'], 'a settlement on the page')
        need(f"${int(r['dollars'])//10**6} million" in alt, 'a settlement in the description')
    need(f"| Together | ${sum(int(r['dollars']) for r in V):,} |" in page and 'for $365 million' in page, 'the sum')
    need(all(r['the words'] in page for r in S if r['key'] not in ('two_hundred', 'plea')), 'a passage is wrong below the picture')
    drawn = (ROOT/'build/draw_card.py').read_text(encoding='utf-8')
    for name, words in (('the page', page), ('the limits', limits), ('the description', alt), ('the card', drawn)):
        for bad in ('closed almost 200', 'only press reports', 'knew only', 'won an award'):
            need(bad not in words, name+' says: '+bad)
    for words, where in (('it is a draft', limits), ('shared with Homeland Security', limits), ('recommendations, told of in a draft', page), ('a name covered', alt), ('a name is covered', drawn), ('as far as the report shows', drawn), ('according to CNBC', drawn), ('according to CNBC', page)):
        need(words in where, 'missing: '+words)
    said = [flat(r['the words']) for r in S]
    for name, words in (('the page', page), ('the description', alt)):
        for quoted in re.findall(r'"([^"]+)"', words):
            if quoted in ('will', 'with', 'last Tuesday', 'almost 200', 'touting'):
                continue
            need(any(flat(quoted) in w for w in said), name+' quotes what is in no table: '+quoted[:60])
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE):
            if r['address'].startswith('tables/'):
                need(digest(ROOT/r['address']) == r['sha256'], r['file'])
            elif args.papers:
                need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        text = {n: flat((args.papers/n).read_text(encoding='utf-8-sig', errors='replace')) for n in {r['saved file'] for r in S+V}}
        for r in S:
            need(found(r['the words'], text[r['saved file']]), r['saved file']+': '+r['the words'][:60])
        for r in V:
            need(flat(r['the words']) in text[r['saved file']], 'the settlement '+r['settled with'])
        print(len(S+V), 'quotations and settlements found in their documents.')
    for link in re.findall(r'\]\((?!https?:)([^)#]+)[^)]*\)', page+limits):
        need((ROOT/link).is_file(), 'local link '+link)
    for n, im in draw_card.pictures():
        with Image.open(ROOT/n) as saved:
            need(saved.size == im.size and ImageChops.difference(saved.convert('RGB'), im).getbbox() is None, 'Image differs: '+n)
    for line in (ROOT/'MANIFEST.sha256').read_text().splitlines():
        a, n = line.split('  ', 1)
        need(digest(ROOT/n) == a, n)
    print('Card, previews and manifest match.')
    print('count: PASS')


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--check', action='store_true')
    p.add_argument('--papers', type=Path)
    try:
        check(p.parse_args())
    except (ValueError, KeyError) as exc:
        sys.exit('count: FAIL — '+str(exc))
