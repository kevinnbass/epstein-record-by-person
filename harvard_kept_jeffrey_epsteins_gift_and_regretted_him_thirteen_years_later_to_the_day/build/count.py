"""Recount the days between the two sentences and hold page, card, tables and files together. Success ends with count: PASS.
python3 -IB build/count.py --check
python3 -IB build/count.py --check --papers FOLDER   (also looks up every quotation; FOLDER holds the pages as SOURCE.html)
python3 -IB build/count.py --manifest   (writes MANIFEST.sha256 anew)"""
import argparse, csv, datetime, hashlib, html, json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
FIRST, SECOND = 'The University is not considering returning this gift.', "Jeffrey Epstein's crimes were repulsive and reprehensible."


def need(ok, what):
    if not ok:
        raise ValueError(what)


def table(n):
    with (ROOT/n).open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t'))


def plain(s):
    return re.sub(r'[^a-z0-9$]', '', s.lower())


def count():
    page, limits = [(ROOT/n).read_text(encoding='utf-8') for n in ('README.md', 'LIMITS.md')]
    t = table('tables/the_dated_words.tsv')
    a, b = [datetime.date.fromisoformat(next(r['day'] for r in t if r['words'] == w)) for w in (FIRST, SECOND)]
    n = (b-a).days
    print(f'{a} to {b}: {n:,} days, {b.year-a.year} years')
    need((a.month, a.day) == (b.month, b.day) and b.year-a.year == 13 and n == 4748, 'thirteen years to the day')
    need(f'{n:,} days, thirteen years to the day' in page, 'the page does not print the days')
    at = {r['source']: r['address'] for r in table('sources.tsv')}
    for r in t:
        need(r['address'] == at[r['source']] and f"| {r['day']} | {r['who_by_role']} | \"{r['words']}\" |" in page, 'the page lacks: '+r['words'])
    for r in table('tables/words_quoted_in_limits.tsv'):
        need(r['source'] in at, 'no source '+r['source'])
    d = json.loads((ROOT/'build/card.json').read_text(encoding='utf-8'))
    alt = (ROOT/'ALT.txt').read_text(encoding='utf-8')
    need(d['title'].replace('*', '') in alt and len(d['title'].split()) <= 12, 'the title of the card')
    for p, w, day in zip(d['passage'], (FIRST, SECOND), (a, b)):
        need('=='+w+'==' in p['says'] and p['label'] == f'{day:%B} {day.day}, {day.year}', 'the card: '+w)
    return [('crimson_2006', d['passage'][0]['says']), ('harvard_2019', d['passage'][1]['says'])]


def quotations(folder, more):
    text, k = {}, 0
    for src, words in [(r['source'], r['words']) for r in table('tables/the_dated_words.tsv')+table('tables/words_quoted_in_limits.tsv')]+more:
        if src not in text:
            s = re.sub(r'(?is)<(script|style)\b.*?</\1>', ' ', (folder/(src+'.html')).read_text(encoding='utf-8', errors='replace'))
            text[src] = plain(html.unescape(re.sub(r'<[^>]+>', '', s)))
        need(plain(words) in text[src], f'not in {src}: {words}')
        k += 1
    need('issueDate:"2006-09-13"' in (folder/'crimson_2006.html').read_text(encoding='utf-8', errors='replace'), 'the issue date of 2006')
    need('"datePublished":"2019-09-13T00:02:48Z"' in (folder/'harvard_2019.html').read_text(encoding='utf-8', errors='replace'), 'the hour of the letter of 2019')
    for r in table('sources.tsv'):
        need(hashlib.sha256((folder/(r['source']+'.html')).read_bytes()).hexdigest() == r['sha256_of_the_saved_copy'], 'another copy of '+r['source'])
    need(plain('The University is considering returning this gift.') not in ''.join(text.values()), 'the control was found')
    print(k, 'quotations found in their pages, the wrong one not; both dates as printed')


def files(write):
    m = ROOT/'MANIFEST.sha256'
    now = ''.join(f'{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.relative_to(ROOT).as_posix()}\n' for p in sorted(ROOT.rglob('*')) if p.is_file() and p != m)
    if write:
        m.write_text(now, encoding='utf-8')
    need(m.read_text(encoding='utf-8') == now, 'MANIFEST.sha256 does not fit the files')
    for n in ('README.md', 'LIMITS.md'):
        for a in re.findall(r'\]\((?!https?:|\.\./)([^)#]+)\)', (ROOT/n).read_text(encoding='utf-8')):
            need((ROOT/a).exists(), f'{n} points to a missing file: {a}')


if __name__ == '__main__':
    a = argparse.ArgumentParser()
    a.add_argument('--check', action='store_true'); a.add_argument('--manifest', action='store_true'); a.add_argument('--papers', type=Path)
    a = a.parse_args()
    try:
        c = count()
        files(a.manifest)
        if a.papers:
            quotations(a.papers, c)
    except (ValueError, OSError, KeyError, StopIteration) as e:
        sys.exit(f'count: FAIL: {e}')
    print('count: PASS')
