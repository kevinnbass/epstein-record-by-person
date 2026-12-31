"""Check the page, the limits and the description against the tables. --papers FOLDER looks up every passage on its page of the saved report."""
import argparse
import csv
import hashlib
import html
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TITLE = "Gary King's letter thanked Jeffrey Epstein for his friendship"


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def table(name):
    with (ROOT/name).open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))


def flat(t):
    return re.sub(r'[^a-z0-9$%]', '', re.sub(r'<[^>]+>', ' ', html.unescape(t)).lower())


def found(words, text):
    """A word in [ ] is ours: the pieces around it must follow each other, with at most 40 letters between them.
    A note number of the report may stand between two sentences."""
    words = words.replace('[solicitation]', 'solicitation')
    pieces = []
    for z in re.split(r'\[[^\]]*\]', words):
        parts = [re.escape(flat(s)) for s in re.split(r'(?<=[.”?])\s+', z) if flat(s)]
        if parts:
            pieces.append(r'(?:\d{3,4})?'.join(parts))
    return re.search('[a-z0-9$%]{1,40}'.join(pieces), text) is not None


def check(args):
    S, W, M, sources = table('tables/the_sentences.tsv'), table('tables/the_passages.tsv'), table('tables/the_money.tsv'), table('sources.tsv')
    page, limits, alt = [(ROOT/n).read_text(encoding='utf-8') for n in ('README.md', 'LIMITS.md', 'ALT.txt')]
    texts = (('the page', page), ('the limits', limits), ('the description', alt))
    need((len(S), len(W), len(M)) == (11, 36, 9), 'a row is missing')
    need(page.startswith('# '+TITLE+'\n'), 'the headline')
    keys = {r['key']: r for r in W}
    need(len(keys) == len(W), 'a key stands twice')

    # The money: every sum is worked out from the nine rows.
    total = sum(int(r['dollars']) for r in M)
    back = sum(int(r['dollars']) for r in M if r['went back'] == 'yes')
    need((total, back, sum(r['went back'] == 'yes' for r in M)) == (46000, 35600, 7), 'the sums of the money')
    need(f'${total:,}' in keys['total']['the words'] and f'${back:,}' in keys['newspaper']['the words'], 'the sums in the report')
    need(f'| | Together | ${total:,} | ${back:,} |' in page and f'${total-back:,} has no record' in page, 'the sums on the page')
    need(f'{back*100/total:.0f} of every 100 dollars' in limits, 'the share')
    for r in M:
        need(f"| {r['from']} | ${int(r['dollars']):,} | {r['went back']} |" in page, 'a contribution on the page: '+r['from'])
    allowed = {total, back, total-back, 50000} | {int(r['dollars']) for r in M}
    for name, words in texts:
        for n in re.findall(r'\$([\d,]*\d)', words):
            need(int(n.replace(',', '')) in allowed, name+' has a sum that is in no table: $'+n)

    # The sentences: each stands on the page with every one of its passages, its page and its address.
    lines = page.splitlines()
    for r in S:
        row = [z for z in lines if z.startswith(f"| {r['number']} | {r['sentence of the post']} |")]
        need(len(row) == 1 and row[0].endswith(f"| {r['note']} |"), 'sentence '+r['number'])
        used = r['keys of the passages'].split()
        need((r['kind'] == 'shown') == bool(used), 'a sentence without a passage: '+r['number'])
        for k in used:
            p = keys[k]
            need(f"[page {p['page']}]({p['address']}): \"{p['the words']}\"" in row[0], f"sentence {r['number']}: {k}")
    if args.post:
        need([z.strip() for z in args.post.read_text(encoding='utf-8').splitlines() if z.strip()] == [r['sentence of the post'] for r in S], 'the post has other sentences')
        print('The post has these', len(S), 'sentences and no other.')

    # Every quotation is in a passage or in the post. Every page named is a page of a passage.
    said = [flat(r['the words']) for r in W]
    posted = [flat(r['sentence of the post']) for r in S]
    ours = {flat('co s'), flat('[solicitation]'), flat('To Epstein')}
    n = 0
    for name, words in texts:
        for r in S:
            words = words.replace(f"| {r['sentence of the post']} |", '|')
        need(words.count('"') % 2 == 0, name+' has an open quotation')
        for quoted in re.findall(r'"([^"]+)"', words):
            q = flat(quoted)
            need(q in ours or any(q in w or q in w.replace('solicitation', '') for w in said), name+' quotes what is in no table: '+quoted[:60])
            n += 1
        for a, b in re.findall(r'\bpages? (\d+)(?: and (\d+))?', words):
            for z in filter(None, (a, b)):
                need(z in {r['page'] for r in W+M}, name+' names a page that is in no table: '+z)
        for a, b in re.findall(r'\[(?:page )?(\d+)\]\([^)]*#page=(\d+)\)', words):
            need(a == b, name+' links page '+a+' to '+b)
    need(posted[5] in flat(keys['letter']['the words']) and flat('It means a lot to have your friendship and support.') in flat(alt), 'the sentence on the card')

    # What must stand with it, and what must not be said.
    for words, where in (('King says he had no knowledge that the letters were sent to Epstein.', re.sub(r'!\[[^\]]*\]', '', page)), ('King says he had no knowledge that the letters were sent to Epstein.', alt),
                         ('The report found no direct evidence of a failed duty.', page), ('Most of the money went back.', page), ('That King lied.', limits), ('That the letter was newly found.', limits)):
        need(words in where, 'missing: '+words)
    for name, words in (('the page', page), ('the description', alt), ('the limits', limits.split('## What we never say')[0])):
        for bad in ('lied', 'bribe', 'newly found', 'paid $50,000', '$50,000 was paid'):
            need(not re.search(r'(?<![a-z])'+re.escape(bad), words, re.I), name+' says: '+bad)

    for r in sources:
        if r['address'].startswith('tables/'):
            need(digest(ROOT/r['address']) == r['sha256'], r['file'])
    if args.papers:
        for r in sources:
            if not r['address'].startswith('tables/') and (args.papers/r['file']).is_file() and digest(args.papers/r['file']) != r['sha256']:
                print('Another copy than ours:', r['file'])
        report = [flat(p) for p in (args.papers/'nm_final_report.txt').read_text(encoding='utf-8').split('\f')]
        story = flat((args.papers/'srn_reuters.html').read_text(encoding='utf-8'))
        for r in W:
            need(found(r['the words'], report[int(r['page'])-1] if r['page'] else story), f"not on page {r['page']}: {r['key']}")
        for r in M:
            y, m, d = map(int, r['day'].split('-'))
            need(flat(r['from'].split(', the lawyer')[0]) in report[int(r['page'])-1] and flat(f"{m}/{d}/{y}") in report[int(r['page'])-1] and flat(f"${int(r['dollars']):,}.00") in report[int(r['page'])-1], 'contribution: '+r['from'])
        print(len(W), 'passages and', len(M), 'contributions found on their pages.')

    for link in re.findall(r'\]\((?!https?:)([^)#]+)[^)]*\)', page+limits):
        need((ROOT/link).is_file(), 'local link '+link)
    listed = set()
    for line in (ROOT/'MANIFEST.sha256').read_text().splitlines():
        a, name = line.split('  ', 1)
        need(digest(ROOT/name) == a, 'another file than listed: '+name)
        listed.add(name)
    here = {str(p.relative_to(ROOT)) for p in ROOT.rglob('*') if p.is_file()} - {'MANIFEST.sha256'}
    need(here == listed, 'files and manifest differ: '+', '.join(sorted(here ^ listed)))
    print(n, 'quotations are in the tables. The sums, pages, links and manifest match.')
    print('count: PASS')


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--check', action='store_true')
    p.add_argument('--papers', type=Path)
    p.add_argument('--post', type=Path)
    try:
        check(p.parse_args())
    except (ValueError, KeyError) as exc:
        sys.exit('count: FAIL: '+str(exc))
