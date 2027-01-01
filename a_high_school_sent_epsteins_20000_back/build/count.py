#!/usr/bin/env python3
"""Tests every number of this page against tables/ (Python 3, standard library only).
  python3 build/count.py           prints the sums
  python3 build/count.py --check   the same; exit 1 when a number or a table has changed"""
import csv, datetime, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/tables/{n}.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t'))
YEARS = tsv('2_gifts_by_year'); N = {r['id']: r['number'] for r in tsv('3_numbers')}; T = tsv('1_the_order_of_events')
S = lambda k: sum(int(r[k]) for r in YEARS)
GIVEN = S('total'); EXEMPT = int(N['tax_exemptions_2013_2017'])
def main():
    bad = []
    def ok(what, got, want): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    I = lambda k: int(N[k]); day = lambda k: datetime.date.fromisoformat(next(r['day'] for r in T if r['id'] == k))
    ok('five years', [r['year'] for r in YEARS], ['2013', '2014', '2015', '2016', '2017'])
    ok('each year: schools + charities + scholarship fund = total', [int(r['public_school_programs']) + int(r['charities']) + int(r['scholarship_fund']) - int(r['total']) for r in YEARS], [0] * 5)
    ok('each year as the report prints it', [int(r['total']) for r in YEARS], [96924, 93006, 54500, 56250, 54200])
    ok('public school programs, by year', [int(r['public_school_programs']) for r in YEARS], [56000, 55696, 34620, 25000, 25000])
    ok('five years added, and the sum that the report prints', (GIVEN, I('given_2013_2017')), (354880, 354880)); ok('by kind', (S('public_school_programs'), S('charities'), S('scholarship_fund')), (196316, 143564, 15000))
    ok('least that the certificate asked for, and the surplus', (5 * I('least_a_year'), GIVEN - 5 * I('least_a_year'), I('over_the_least')), (250000, 104880, 104880)); ok('least for public school programs a year', I('least_a_year') // 2, 25000)
    ok('tax exemptions, about', EXEMPT, 73600000); ok('times the gifts', round(EXEMPT / GIVEN), 207); ok('income tax lies inside the exemptions', I('income_tax_part') < EXEMPT, True); ok('income tax part', I('income_tax_part'), 71328241)
    ok('school money of 2015: returned and given again + computers', (I('school_check'), I('computers_2015'), I('school_check') + I('computers_2015')), (20000, 14620, 34620)); ok('given again in two parts', 2 * I('given_again_each'), I('school_check'))
    ok('school money of 2016: reading challenge + academy group', (I('reading_challenge_2016'), I('academy_group_2016'), I('reading_challenge_2016') + I('academy_group_2016')), (10000, 15000, 25000)); ok('library check', I('library_check'), 25000); ok('special conditions', I('special_conditions'), 13)
    ok('days from the return check to the text', (day('text') - day('return_check')).days, 40); ok('days from the wish list to the check', (day('check') - day('wish_list')).days, 7); ok('events in order', [r['day'] for r in T], sorted(r['day'] for r in T)); ok('rows', (len(T), len(N)), (18, 16))
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__': sys.exit(main())
