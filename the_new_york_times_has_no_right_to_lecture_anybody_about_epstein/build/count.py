"""Check the tables, the page, the card and all pixels. --papers FOLDER finds every passage in its saved paper and counts the emails again, none of them twice."""
import argparse
import csv
import hashlib
import re
import sys
from collections import Counter
from datetime import date
from difflib import SequenceMatcher
from itertools import combinations
from pathlib import Path
from PIL import Image, ImageChops

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import draw_card
ROOT = Path(__file__).resolve().parent.parent
TITLE = 'The New York Times has no right to lecture anybody about Epstein'
COL = 'emails from the reporter to Jeffrey Epstein, at least'


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def flat(t):
    return re.sub(r'[^a-z0-9$]', '', t.lower())


def like(a, b, run=30):
    return bool(a and b) and (a == b or SequenceMatcher(None, a, b, autojunk=False).find_longest_match(0, len(a), 0, len(b)).size >= run)


def doubles(rows):
    """Rows that are one email: clocks at most a minute apart (whole hours aside) with the same words or the same chain below, or the same long text at any clock."""
    out = []
    for a, b in combinations(rows, 2):
        if abs((date.fromisoformat(b['day_as_printed'])-date.fromisoformat(a['day_as_printed'])).days) > 1:
            continue
        x, y = a['words'], b['words']
        gap = abs(int(a['minute'])-int(b['minute']))
        near = min(gap, 60-gap) <= 1
        ends = x.endswith(y) or y.endswith(x) or x.startswith(y) or y.startswith(x)      # also when one of them is blacked out
        if near and (like(x, y) or ends and like(a['chain'], b['chain'])) or like(x, y, 40):
            out.append((a['n'], b['n']))
    return out


def check(args):
    S, Y = draw_card.table('the_sentences'), draw_card.table('the_emails_by_year')
    page, limits, alt = [(ROOT/n).read_text(encoding='utf-8') for n in ('README.md', 'LIMITS.md', 'ALT.txt')]
    by = {r['year']: int(r[COL]) for r in Y}
    need(len(S) == 25 and list(by) == [str(y) for y in range(2009, 2019)], 'a row is missing')
    need(sum(by.values()) == 361, 'the emails do not add up to 361')
    need((date(2018, 11, 29)-date(2018, 11, 28)).days == 1 and (date(2018, 12, 1)-date(2018, 11, 29)).days == 2, 'the days')
    need(page.startswith('# '+TITLE+'\n') and alt.startswith('Title: '+TITLE+'.'), 'headline or ALT')
    for y, n in by.items():
        need(re.search(rf'\| {y}[^|]*\| {n} \|', page), 'the year '+y+' on the page')
    for words, where in (('More than 350 emails', alt), ('**more than 350 emails**', page), ('it is 361 emails', page), ('more than 200 different days', page), ('At least 12 of them', page), ("No paper here says that it did", limits), ('not to the reporter', page), ('own up to the past', alt), ('The reporter told the editors', page), ('is an opinion', limits)):
        need(words in where, 'missing: '+words)
    known = [flat(r['the words']) for r in S]+[flat(TITLE)]
    for n, text in (('README.md', page), ('LIMITS.md', limits), ('ALT.txt', alt)):
        for x in re.findall(r'"([^"\n]+)"', re.sub(r'\]\([^)]*\)', ']', text)):
            need(x == 'Re:' or flat(x) and any(flat(x) in k for k in known), n+' quotes what is in no table: '+x[:70])
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE):
            if r['address'].startswith('tables/'):
                need(digest(ROOT/r['address']) == r['sha256'], r['file'])
            elif args.papers:
                need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        for r in S:
            need(flat(r['the words']) in flat((args.papers/r['saved file']).read_text(encoding='utf-8')), r['saved file']+': '+r['the words'][:60])
        with (args.papers/'emails_to_epstein.tsv').open(encoding='utf-8', newline='') as f:
            L = list(csv.DictReader(f, delimiter='\t'))
        need(not doubles(L), 'the same email twice: rows '+str(doubles(L)[:12]))
        r = next(r for r in L if 'EFTA02547068' in r['files'])
        need(doubles(L+[dict(r, n='control', minute=str((int(r['minute'])+1) % 60))]) == [(r['n'], 'control')], 'control: the same words one minute later must be seen as a double')
        days = [r['day_as_printed'] for r in L]
        files = [x for r in L for x in r['files'].split()]
        need(Counter(d[:4] for d in days) == Counter(by), 'the emails by year')
        need((min(days), max(days)) == ('2009-07-22', '2018-12-19') and len(set(days)) > 205, 'first day, last day, more than 200 days')
        need(sum(d >= '2018-09-01' for d in days) == 12, 'the emails from September 2018 on')
        need(len(files) == len(set(files)) == 515, 'a file twice, or not 515')
        need({'EFTA02440727', 'EFTA02613482', 'EFTA01014738', 'EFTA02724367'} <= set(files), 'control: the emails shown must be in the count')
        need('EFTA00383033' not in files, 'an email to the assistant is not one to Epstein')
        need({'EFTA01998001', 'EFTA01957374', 'HOUSE_OVERSIGHT_025295', 'HOUSE_OVERSIGHT_032506'} <= set(files), 'control: the files that earlier counts missed')
        print(len(S), 'passages found in their papers,', len(L), 'emails counted again.')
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
        sys.exit('count: FAIL: '+str(exc))
