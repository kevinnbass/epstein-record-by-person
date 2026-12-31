"""The messages by half-year, from the rows of tables/messages_with_epstein.tsv. Writes tables/half_years.tsv, or compares it with --check. Needs no other file and no network."""
import collections
import csv
from pathlib import Path
import sys

T = Path(__file__).resolve().parent.parent / 'tables'
read = lambda name: list(csv.DictReader(open(T / name, encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE))
rows = read('messages_with_epstein.tsv')
half = collections.Counter((r['message_day'][:4], 'January to June' if r['message_day'][5:7] <= '06' else 'July to December') for r in rows)
text = 'half_year\tmessages\n' + ''.join(f'{y} {h}\t{n}\n' for (y, h), n in sorted(half.items()))
wrong = []
for r in read('by_year.tsv'):                      # the two halves of a year make the year
    if sum(n for (y, _), n in half.items() if y == r['year']) != int(r['messages']):
        wrong.append('by_year.tsv, ' + r['year'])
if '--check' not in sys.argv:
    (T / 'half_years.tsv').write_text(text, encoding='utf-8')
elif (T / 'half_years.tsv').read_text(encoding='utf-8') != text:
    wrong.append('half_years.tsv differs')
print('half_years: FAIL ' + '; '.join(wrong) if wrong else 'half_years: PASS')
sys.exit(bool(wrong))
