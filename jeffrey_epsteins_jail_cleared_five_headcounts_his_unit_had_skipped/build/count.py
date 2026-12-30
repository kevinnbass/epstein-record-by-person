"""Check tables, page, card and all pixels. --papers FOLDER reads every number and sentence again, by a second way."""
import argparse
import csv
import hashlib
import re
import subprocess
import sys
from pathlib import Path
from PIL import Image, ImageChops

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import draw_card
ROOT = Path(__file__).resolve().parent.parent
TITLE = "Jeffrey Epstein's jail cleared five headcounts. His unit had skipped all five."


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def flat(s):
    return ' '.join(s.replace('\u2019', "'").replace('\u201c', '"').replace('\u201d', '"').split())


def check(args):
    R, A, Q = [draw_card.table(n) for n in ('five_counts', 'all_thirteen_areas', 'the_sentences')]
    k = list(R[0])
    page, limits, alt = [(ROOT/n).read_text(encoding='utf-8') for n in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need(len(R) == 5 and len(A) == 65 and len(Q) == 38, 'a row is missing')
    for r in R:
        rows = {a['area code']: a for a in A if (a['day of 2019'], a['count due']) == (r[k[0]], r[k[1]])}
        need(len(rows) == 13, 'an area is missing')
        for a in rows.values():
            need(int(a["on the jail's list"])-int(a['counted elsewhere']) == int(a['to be counted in the area']), 'an area does not add up')
        need(sum(int(a["on the jail's list"]) for a in rows.values()) == int(r[k[6]]), 'the whole jail')
        need(rows['Z-A']['to be counted in the area'] == r[k[4]] and rows['R-A']['to be counted in the area'] == r[k[5]], 'the unit or the receiving area')
        need('| '+' | '.join(r[k[i]] for i in (1, 2, 3, 4, 5, 6, 9, 10))+' |' in page, 'a row on the page')
        need(f"{r[k[1]]}, cleared {r[k[2]]}: slip {r[k[3]]}, {r[k[7]]}; list {r[k[4]]}, {r[k[8]]}." in alt, 'a row in the description')
    need(len(alt) <= 1000, 'the description is longer than 1,000 characters')
    need([r[k[3]] == r[k[4]] for r in R] == [True, True, False, True, True], 'only midnight differs')
    need([r[k[7]] for r in R] == ['one too many']*3+['right']*2 and [r[k[8]] for r in R] == ['one too many']*2+['right']*3, 'right or wrong')
    need({r[k[9]] for r in R} == {'nobody'}, 'who counted')
    need(page.startswith('# '+TITLE+'\n') and alt.startswith('Title: '+TITLE), 'headline or description')
    need(all('"'+r['exact words']+'"' in page for r in Q), 'a sentence on the page')
    for x in ("wasn't Epstein", 'ruled a suicide', "isn't a new disclosure", 'No conviction', 'correctly accounted for', 'one man out with a lawyer', 'prints it as "73 + 1"', 'She denied it'):
        need(x in page, 'a limit is missing: '+x)
    need(not any(re.search(r'correctly included|Nobody ever looked|\u201cEveryone was tired|"Everyone was tired', x) for x in (page, limits, alt)), 'words that the report does not carry')
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        S = list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
    if args.papers:
        P = args.papers
        for r in S:
            need(digest(P/r['file']) == r['sha256'], r['file'])

        def text(n):
            if n.startswith('EFTA028'):
                return subprocess.run(['pdftotext', '-layout', str(P/(n+'.pdf')), '-'], capture_output=True, text=True, check=True).stdout
            return (P/(n+'.txt')).read_text()
        for r in Q:
            n = r['file of the Justice Department']
            t = text(n)
            if 'interview' in r['place']:
                t = re.sub(r'(?m)^\s*\d{1,2}[ \t\n]+(?=\S)', '', t)
            if 'pp. 61 and 62' in r['place']:
                t += ' '+text('EFTA00039093')
            need(flat(r['exact words']) in flat(t), 'not in its file: '+r['about'])
        # second way: other copies of the five sheets, and the times out of the indictment
        for r, n in zip(R, ('59432', '59413', '61360', '59409', '59410')):
            got = {}
            for line in text('EFTA000'+n).splitlines():
                m = re.match(r"\s*([A-Z]-[A-Z])\s+(\d+)\s.*?(\d+)\s+\1\W*$", line)
                if m:
                    got[m[1]] = m[2], m[3]
            want = {a['area code']: (a["on the jail's list"], a['to be counted in the area']) for a in A if (a['day of 2019'], a['count due']) == (r[k[0]], r[k[1]])}
            need(got == want, 'the second copy of a count sheet: '+r[k[1]])
        out = re.search(r'Z-A\s+(\d+)\s+(\d+)\s', text('EFTA00059432'))
        need(out.groups() == ('76', '1'), 'one man of the unit out with a lawyer at 4 p.m.')
        ind = flat(re.sub(r'\d+\s+EFTA\d+\s+Case[^\n]*', ' ', text('EFTA02845736')))
        times = re.findall(r'\d+:\d+ [ap]\.m\.', ' '.join(re.findall(r'In reliance on.{0,140}?Control Center', ind)))
        need(times == [r[k[2]] for r in R], 'the times in the indictment: '+str(times))
        need(re.findall(r'False Rec\w+ - (\d+ [ap]\.m\.) Count', ind) == [r[k[1]] for r in R], 'the five charges')
        slips = [re.search(r'Unit: ZA .*?Count: (\d+)', flat(text('EFTA000'+n)))[1] for n in ('61345', '61393', '61364', '59561', '59659')]
        need(slips == [R[0][k[3]], R[2][k[3]], R[2][k[3]], R[3][k[3]], R[4][k[3]]], 'the slips')
        need('10 p.m. SHU count slip, which listed '+R[1][k[3]]+' inmates' in flat(text('EFTA00039095')), 'the 10 p.m. slip')
        print('Numbers, times and sentences read again from the saved files.')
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
