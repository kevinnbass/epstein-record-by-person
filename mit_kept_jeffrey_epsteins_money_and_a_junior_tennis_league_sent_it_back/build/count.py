"""Recount the gifts and the grants, and hold the page, the card and the files against the tables. Success ends with count: PASS.
python3 -IB build/count.py --check
python3 -IB build/count.py --check --papers FOLDER   (also looks up every quotation; FOLDER holds the papers as SOURCE.txt or SOURCE.pdf, for a PDF with pdftotext installed)
python3 -IB build/count.py --manifest   (writes MANIFEST.sha256 anew)"""
import argparse, csv, hashlib, json, re, subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent


def need(ok, what):
    if not ok:
        raise ValueError(what)


def table(n):
    with (ROOT/n).open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t'))


def plain(s):
    return re.sub(r'[^a-z0-9$]', '', s.lower())


def money(n):
    return f'${int(n):,}' if n not in ('', None) else ''


def count(page):
    g = table('tables/mit_gifts.tsv')
    s = lambda f: sum(int(r['dollars']) for r in g if f(r))
    n = {'all': s(lambda r: True), 'after': s(lambda r: r['before_or_after_the_plea'] == 'after'),
         'knew': s(lambda r: r['day'] >= '2013'), 'card': s(lambda r: r['day'] == '2013-05-30')}
    print(f"MIT: {len(g)} gifts {money(n['all'])}, after the plea {money(n['after'])}, from 2013 on {money(n['knew'])}, on the card {money(n['card'])}")
    need((len(g), n['all'], n['after'], n['knew'], n['card']) == (10, 850000, 750000, 650000, 100000), 'the sums of MIT')
    need(all((r['day'] > '2008-06-30') == (r['before_or_after_the_plea'] == 'after') for r in g), 'before or after the plea')
    for k in n.values():
        need(f'**{money(k)}** is' in page, 'the page does not explain '+money(k))
    for r in g:
        need(f"| {r['day']} | {money(r['dollars'])} | {r['for_whom_by_role']} | {r['what_mit_did']} |" in page, 'the page lacks the gift of '+r['day'])
    k = table('tables/two_years_of_his_grants.tsv')
    y = {x: [int(r['dollars']) for r in k if r['tax_year'] == x] for x in ('2016', '2018')}
    print('; '.join(f'{x}: {len(v)} grants, {money(sum(v))}' for x, v in y.items()))
    need(f"{len(y['2016'])} grants of {money(sum(y['2016']))} and {len(y['2018'])} grants of {money(sum(y['2018']))}" in page, 'the two years of grants')
    for r in k:
        need(f"| {r['tax_year']} | {r['who_is_listed']} | {money(r['dollars'])} |" in page, 'the page lacks '+r['who_is_listed'])
    for r in table('tables/who_said_no.tsv'):
        need(r['when'] < '2019-07-06' and f"| {r['when']} | {r['who']} | {money(r['dollars'])} | {r['what_it_did']} |" in page, 'the page lacks '+r['who'])


def card():
    d = json.loads((ROOT/'build/card.json').read_text(encoding='utf-8'))
    alt = (ROOT/'ALT.txt').read_text(encoding='utf-8')
    need(d['title'].replace('*', '') in alt and len(d['title'].split()) <= 12, 'the title of the card')
    for p in d['passage']:
        need(p['says'].replace('==', '') in alt, 'ALT.txt lacks a passage')
    return [('mit_report', '27', d['passage'][0]['says']), ('EFTA00590920', '1', d['passage'][1]['says'])]


def quotations(folder, more):
    text, k = {}, 0
    for r in [(r['source'], r['printed_page'], r['words']) for r in table('tables/the_sentences.tsv')]+[(r['source'], '', r['deciding_words']) for r in table('tables/who_said_no.tsv')]+more:
        src, page, words = r
        if (src, page) not in text:
            t, p = folder/(src+'.txt'), folder/(src+'.pdf')
            if t.exists():
                raw = t.read_text(encoding='utf-8', errors='replace')
            else:
                need(p.exists(), 'no paper '+src)
                at = [] if not page else ['-f', str(int(page)+2), '-l', str(int(page)+2)] if src == 'mit_report' else ['-f', page, '-l', page]
                raw = subprocess.run(['pdftotext', *at, str(p), '-'], capture_output=True, text=True, check=True).stdout
            text[src, page] = plain(raw)
        need(plain(words) in text[src, page], f'not in {src}, page {page}: {words}')
        k += 1
    need(plain('We will keep the money, but it will be listed as secret.') not in ''.join(text.values()), 'the control was found')
    print(k, 'quotations found in their papers, the wrong one not')


def files(write):
    m = ROOT/'MANIFEST.sha256'
    now = ''.join(f'{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.relative_to(ROOT).as_posix()}\n' for p in sorted(ROOT.rglob('*')) if p.is_file() and p != m)
    if write:
        m.write_text(now, encoding='utf-8')
    need(m.read_text(encoding='utf-8') == now, 'MANIFEST.sha256 does not fit the files')
    for n in ('README.md', 'LIMITS.md'):
        for a in re.findall(r'\]\((?!https?:)([^)#]+)\)', (ROOT/n).read_text(encoding='utf-8')):
            need((ROOT/a).exists(), f'{n} points to a missing file: {a}')


if __name__ == '__main__':
    a = argparse.ArgumentParser()
    a.add_argument('--check', action='store_true'); a.add_argument('--manifest', action='store_true'); a.add_argument('--papers', type=Path)
    a = a.parse_args()
    try:
        count((ROOT/'README.md').read_text(encoding='utf-8'))
        c = card()
        files(a.manifest)
        if a.papers:
            quotations(a.papers, c)
    except (ValueError, OSError) as e:
        sys.exit(f'count: FAIL: {e}')
    print('count: PASS')
