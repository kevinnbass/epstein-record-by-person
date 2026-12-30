"""Check the tables, the page, the card and all pixels. --papers FOLDER finds every quotation, day and sum in its saved paper again."""
import argparse
import csv
import hashlib
import html
import re
import sys
from datetime import date
from pathlib import Path
from PIL import Image, ImageChops

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import draw_card
ROOT = Path(__file__).resolve().parent.parent
TITLE = 'Harvard professor sent Epstein a $2M draft gift letter. Subject: "bill gates"'
STAFF = 'a person who worked for him'
SIX = [('2010-07-30', 'left open', 'Epstein'), ('2011-09-08', '$2,000,000', STAFF), ('2014-05-15', 'XXX', 'Epstein'),
       ('2014-06-04', '$2,000,000', 'Epstein'), ('2014-11-11', '$5,000,000', STAFF), ('2014-12-15', '$4,000,000', STAFF)]


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def flat(t):
    return re.sub(r'[^a-z0-9$%]', '', html.unescape(t).lower())


def day_forms(iso):
    d = date.fromisoformat(iso)
    return [flat(x) for x in (d.strftime('%d %b %Y'), f'{d.month}/{d.day}/{d.year}', d.strftime('%B ')+f'{d.day}, {d.year}')]


def check(args):
    S, X = draw_card.table('the_sentences'), draw_card.table('the_six_drafts')
    page, limits, alt = [(ROOT/n).read_text(encoding='utf-8') for n in ('README.md', 'LIMITS.md', 'ALT.txt')]
    q = {r['key']: r['the words'] for r in S}
    need((len(S), len(X)) == (50, 6), 'a row is missing')
    need([(r['day of the mail (as in its header)'], r['sum in the draft'], r['sent to']) for r in X] == SIX, 'a day, a sum or a receiver')
    need(sum(r['for whom'] == 'Leon Black' for r in X) == 3 and [r['number'] for r in X if 'bill gates' in r['for whom']] == ['4'], 'for whom')
    need((date.fromisoformat(SIX[3][0])-date.fromisoformat(SIX[2][0])).days == 20, '20 days')
    need(sum(a > '2013-12-31' for a, _, _ in SIX) == 4 and [b for _, _, b in SIX].count('Epstein') == 3, 'four after 2013, three to Epstein')
    need(q['slip_draft'] == q['slip_signed'] and ' worlds leading ' in q['slip_draft'], 'the missing apostrophe')
    need(all(r['the praise in the draft'].startswith("I am extremely impressed by Professor Nowak's") for r in X), 'the praise')
    need(page.startswith('# '+TITLE+'\n') and alt.startswith('Title: '+TITLE+'.') and len(alt) < 1500, 'headline or ALT')
    top, body = page.split('](CARD.png)', 1)
    for r in X:
        need(f"| {r['day of the mail (as in its header)']} | {r['sum in the draft']} | {r['for whom']} | {r['sent to']} | \"{r['the praise in the draft']}\" | {r['file']} |" in body, 'a draft on the page')
        need(r['on the card'] in alt and (r['sum in the draft'] in alt), 'a draft in the description')
    for words, where in (('No document I have shows whether Gates ever saw it', alt), ('Gates stands in one subject line', page), ('never add them up', page), ('their own money', alt), ('no more', limits), ('Four of the six drafts', page), ("we don't repeat them", page), ('two unnamed donors', alt), ('dispute this', page)):
        need(words in where, 'missing: '+words)
    known = [flat(w) for w in [*q.values(), *(' '.join(r.values()) for r in X), TITLE, 'multi-disciplinary and highly innovative work', 'President and Fellows of Harvard College', 'were lifted in 2023']]
    for n, text in (('README.md', page), ('LIMITS.md', limits), ('ALT.txt', alt)):
        for x in re.findall(r'"([^"]+)"', re.sub(r'"President and Fellows of Harvard College\."', '', re.sub(r'\]\([^)]*\)', ']', text.replace(TITLE, '')))):
            need(any(flat(x) in k for k in known), n+' quotes what is in no table: '+x[:70])
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE):
            if r['address'].startswith('tables/'):
                need(digest(ROOT/r['address']) == r['sha256'], r['file'])
            elif args.papers:
                need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        text = {n: flat((args.papers/n).read_text(encoding='utf-8', errors='replace')) for n in {r['saved file'] for r in S+X}}
        for r in S:
            need(flat(r['the words']) in text[r['saved file']], r['saved file']+': '+r['the words'][:60])
        for r in X:
            have = text[r['saved file']]
            need(all(flat(r[k]) in have for k in ('the words with the sum', 'the words on that', 'the praise in the draft')), 'draft '+r['number'])
            need(any(x in have for x in day_forms(r['day of the mail (as in its header)'])), 'the day of draft '+r['number'])
            need(r['sum in the draft'] == 'left open' or flat(r['sum in the draft']) in flat(r['the words with the sum']), 'the sum of draft '+r['number'])
        raw = {r['file']: (args.papers/r['saved file']).read_text(encoding='utf-8', errors='replace') for r in X}
        need(all(len(re.findall(r'the\s+worlds\s+leading', t)) == 1 for t in raw.values()), 'the slip stands in all six drafts')
        for n, slip, right in (('EFTA01130139.txt', 1, 0), ('EFTA02705184.txt', 0, 1)):  # the second is the control: Black's pledge has the apostrophe
            t = (args.papers/n).read_text(encoding='utf-8', errors='replace')
            need((len(re.findall(r'the\s+worlds\s+leading', t)), len(re.findall(r"the\s+world['’]s\s+leading", t))) == (slip, right), 'the slip in '+n)
        need(sum('President and Fellows of Harvard College' in t for t in raw.values()) == 5 and sum(bool(re.search(r'summer\s+salaries', t)) for t in raw.values()) == 5, 'five of six')
        need(all('347150' in t for t in raw.values()), 'the fund')
        need(text['EFTA00990278.txt'].count('gates') == 1, 'Gates stands once in the mail')
        print(len(S), 'quotations and', len(X), 'drafts found in their papers.')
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
