"""Recount the decisions, the week and the permits, and hold the page, the pictures and the files against the tables. Success ends with count: PASS.
python3 -IB build/count.py --check
python3 -IB build/count.py --check --papers FOLDER   (FOLDER holds the papers as SOURCE.txt, or as SOURCE.pdf with pdftotext installed)"""
import argparse, csv, hashlib, re, subprocess, sys
from collections import Counter
from datetime import date
from pathlib import Path
sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
ROOT = Path(__file__).resolve().parent.parent
WAYS = ('HIS WAY', 'AGAINST', 'SPLIT', 'UNCLEAR')
SHERIFF = "Palm Beach Sheriff's Office"


def need(ok, what):
    if not ok:
        raise ValueError(what)


def table(n):
    with (ROOT/n).open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t'))


def plain(s):
    return re.sub(r'[^a-z0-9$]', '', s.replace('’', "'").lower())


def said(folder, source):
    """one paper as bare letters, once as it is and once without the line numbers of a transcript"""
    t, p = folder/(source+'.txt'), folder/(source+'.pdf')
    if t.exists():
        s = t.read_text(encoding='utf-8', errors='replace')
    elif p.exists():
        s = subprocess.run(['pdftotext', '-layout', str(p), '-'], capture_output=True, text=True, check=True).stdout
    else:
        return None
    return plain(s), plain(re.sub(r'(?m)^\s*\d{1,2}\s+', ' ', s)), s


def on_page(page, words):
    need(words in page, 'the page does not say: '+words)


def count(page):
    d = table('tables/all_the_decisions.tsv')
    need([r['no'] for r in d] == [str(i) for i in range(1, 79)], 'the 78 decisions')
    for r in d:
        same = r['first_reader'] == r['second_reader'] and r['first_reader'] in WAYS
        need(r['counted_as'] == (r['first_reader'] if same else 'NOT COUNTED'), 'the mark of decision '+r['no'])
        need(bool(r['why_not_counted']) == (not same), 'the reason of decision '+r['no'])
        need(r['deciding_words'] and r['page'] and r['source'], 'the source of decision '+r['no'])
        on_page(page, f"| {r['no']} | {r['day']} | {r['the_choice']} | {r['counted_as'].capitalize()} | {r['page']} |")
    c = Counter(r['counted_as'] for r in d)
    n = {w: c[w] for w in WAYS}
    total = sum(n.values())
    print(f"{len(d)} decisions listed, {total} counted: {n['HIS WAY']} his way, {n['AGAINST']} against him, {n['SPLIT']} split, {n['UNCLEAR']} unclear")
    on_page(page, f"**{total} decisions: {n['HIS WAY']} went his way, {n['AGAINST']} went against him, {n['SPLIT']} was split and {n['UNCLEAR']} are unclear.**")
    for who, k in (('first', 'first_reader'), ('second', 'second_reader')):
        q = Counter(r[k] for r in d)
        on_page(page, f"the {who} reader alone has {q['HIS WAY']} his way and {q['AGAINST']} against")
    by = Counter((r['office'], r['counted_as']) for r in d)
    offices = table('tables/by_office.tsv')
    need({r['office'] for r in offices} == {r['office'] for r in d}, 'the offices')
    for r in offices:
        a = [by[r['office'], w] for w in WAYS]
        row = [*a, sum(a), sum(a)+by[r['office'], 'NOT COUNTED']]
        need([int(r[k]) for k in ('his_way', 'against', 'split', 'unclear', 'counted', 'listed')] == row, 'the row of '+r['office'])
        on_page(page, f"| {r['office']} | "+' | '.join(map(str, row))+' |')
    need([by[SHERIFF, w] for w in WAYS] == [3, 0, 0, 0], 'the three decisions of the sheriff')
    week = table('tables/the_week.tsv')
    need(len(week) == 7 and [date.fromisoformat(r['day']).strftime('%A') for r in week] == [r['weekday'] for r in week], 'the seven days')
    home = {r['day']: r for r in table('tables/home_visits.tsv')}
    for r in week:
        h = [int(r[k].split(':')[0]) for k in ('list_time_out', 'list_time_in')]
        need(h[1]-h[0] == 16, '16 hours on '+r['day'])
        v = home.get(r['day'])
        need((r['home_from'], r['home_until']) == ((v['at_the_house_from'], v['until']) if v else ('', '')), 'the visit home of '+r['day'])
        on_page(page, f"| {r['weekday']}, {r['day']} | {r['list_time_out']} | {r['list_time_in']} | {r['home_from']+' to '+r['home_until'] if v else ''} |")
    print(f'7 days of the list, each 16 hours; {len(home)} visits home in the reports')
    need(len(home) == 4, 'four visits home')
    men = table('tables/the_other_men.tsv')
    for r in men:
        if r['list_time_out']:
            a, b = (int(r[k].split(':')[0])+int(r[k].split(':')[1])/60 for k in ('list_time_out', 'list_time_in'))
            need(float(r['hours']) == b-a, 'the hours of another man on '+r['day'])
    k = Counter(r['hours'] for r in men)
    need(k == {'12': 17, '12.5': 1, '13': 1, 'corrected by hand': 1}, 'the hours of the other men')
    on_page(page, f"{k['12']} of the {len(men)} give them 12 hours")
    print(f"{len(men)} lines for {len({r['man'] for r in men})} other men, {k['12']} with 12 hours")
    p = table('tables/travel_permits.tsv')
    fly = [r for r in p if r['method'] == 'Private Plane']
    need(len(fly) == 21 and len(p) == 22 and p[-1]['method'] == 'Car', 'the permits')
    need(all('New York' in r['where'] or 'Virgin Islands' in r['where'] for r in fly), 'where the permits go')
    pairs = len({(r['departure_as_printed'], r['return_as_printed']) for r in fly})
    on_page(page, f'{len(fly)} travel permits with {pairs} pairs of days')
    print(f'{len(fly)} permits by private plane, {pairs} pairs of days')
    return d, home


def papers(folder, d, home):
    words = d+list(home.values())+table('tables/the_sentences.tsv')
    text = {s: said(folder, s) for s in {r['source'] for r in words}}
    done = 0
    for r in words:
        t = text[r['source']]
        if t is None:
            continue
        for part in re.split(r'\[[^\]]*\]', r['deciding_words']) if r['source'] == 'OPR' and r.get('no') == '16' else [r['deciding_words']]:
            need(any(plain(part) in x for x in t[:2]), 'not in '+r['source']+': '+r['deciding_words'][:70])
        done += 1
    t = text.get('EFTA01308629')
    if t:
        k = len(re.findall(r'EPSTEIN, JEFFREY\s+(?:\[ \]|NO)?\s*7:00\s+23:00', t[2]))
        need(k >= 7, 'the lists of the jail')
        print(f'{k} lists of the jail print him out at 7:00 and in at 23:00')
    t = text.get('EFTA00181807')
    if t:
        k = len(re.findall(r'(?i)Method of Travel:?\s*Private\s+Plan', t[2]))
        need(k >= 21, 'the permits by private plane')
    print(f'{done} of {len(words)} quotations stand in the papers of the folder')
    gone = sorted(s for s in text if text[s] is None)
    if gone:
        print('no file in the folder for: '+', '.join(gone))


def files(page):
    from PIL import Image, ImageChops
    import draw_card
    for name, im in (('CARD', draw_card.week()), ('TIMELINE', draw_card.timeline())):
        with Image.open(ROOT/f'{name}.png') as saved:
            need(saved.size == im.size and ImageChops.difference(saved.convert('RGB'), im).getbbox() is None, 'the picture differs: '+name)
    limits = (ROOT/'LIMITS.md').read_text(encoding='utf-8')
    for link in re.findall(r'\]\((?!https?:|\.\./)([^)#]+)[^)]*\)', page+limits):
        need((ROOT/link).is_file(), 'local link '+link)
    have = {r['source'] for r in table('sources.tsv')}
    need({r['source'] for n in ('all_the_decisions', 'home_visits', 'the_sentences') for r in table(f'tables/{n}.tsv')} <= have, 'a source without address')
    listed = set()
    for line in (ROOT/'MANIFEST.sha256').read_text().splitlines():
        h, n = line.split('  ', 1)
        need(hashlib.sha256((ROOT/n).read_bytes()).hexdigest() == h, 'changed: '+n)
        listed.add(n)
    there = {str(p.relative_to(ROOT)) for p in ROOT.rglob('*') if p.is_file()}-{'MANIFEST.sha256'}
    need(there == listed, 'files and list differ: '+', '.join(sorted(there ^ listed)))
    print('The pictures and all files match.')


if __name__ == '__main__':
    a = argparse.ArgumentParser()
    a.add_argument('--check', action='store_true', help='also hold the pictures, the links and the files against the list')
    a.add_argument('--papers', type=Path)
    a = a.parse_args()
    try:
        page = (ROOT/'README.md').read_text(encoding='utf-8')
        d, home = count(page)
        if a.papers:
            papers(a.papers, d, home)
        if a.check:
            files(page)
        print('count: PASS')
    except (ValueError, KeyError, OSError, AssertionError) as exc:
        sys.exit('count: FAIL: '+str(exc))
