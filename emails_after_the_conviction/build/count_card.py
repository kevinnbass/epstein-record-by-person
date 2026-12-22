"""What the card says, counted from tables/by_day.tsv, and held against tables/counts.tsv and tables/by_year.tsv, which extract.py makes.
Copies of one email are counted once: same day, minute, sender and subject. For the blacked-out names the loosest joining is used, the lowest of the counts."""
from words import fixed, need, rows, rule, text

TABLES = ("by_day", "by_year", "counts", "gmail_address_by_month")
PLEA = "2008-06-30"
ONCE, LOOSEST = "once per message (day, minute, sender, subject)", "once per message, loosest (day, minute, subject)"
LAW = "No record shall be withheld, delayed, or redacted on the basis of embarrassment, reputational harm, or political sensitivity"


def sums(tables):
    days, years, cuts, gmail = (rows(tables[n]) for n in TABLES)
    cuts = {r["cut"]: r for r in cuts}
    need(len({d["date"] for d in days}) == len(days), "a day twice")
    before = sum(int(d["once_per_message"]) for d in days if d["date"] <= PLEA)
    whole = sum(int(d["once_per_message"]) for d in days)
    by = {}
    for d in days:
        by[d["date"][:4]] = by.get(d["date"][:4], 0) + int(d["once_per_message"])
    need(by == {r["year"]: int(r["once_per_message"]) for r in years}, "the count differs from tables/by_year.tsv")
    need((before, whole) == (int(cuts[ONCE]["before_2008_07_01"]), int(cuts[ONCE]["messages"])), "the count differs from tables/counts.tsv")
    first = sum(int(d["once_per_message"]) for d in days if d["date"][:4] == "2008" and d["date"] <= PLEA)
    gone = int(cuts[LOOSEST]["name_gone"])
    need(gone == min(int(r["name_gone"]) for k, r in cuts.items() if k.startswith("once per message (") or k.startswith("once per message, loosest") or k == "every file"), "not the lowest count of blacked-out names")
    need(gone == sum(int(r["name_blacked_out_loosest"]) for r in years), "the blacked-out names differ from tables/by_year.tsv")
    months = [(r["month"], int(r["files"])) for r in gmail]
    need(months == sorted(months) and [m for m, n in months if n >= 10][0] == "2008-07" and sum(n for m, n in months if m < "2008-07") < 10, "his Gmail account does not begin in earnest in July 2008")
    share_days = 100 * sum(d["date"] > PLEA for d in days) / len(days)
    need(all(99 <= float(r["after_the_conviction_pct"]) < 99.5 for k, r in cuts.items() if k.startswith(("every", "once", "without"))), "not 99 of 100 in every way of counting")
    return before, whole, by, first, gone, share_days


def card(tables, pictures=None):
    before, whole, by, first, gone, share_days = sums(tables)
    one = fixed(100 * before / whole, "1")
    need(one == 1 and fixed(100 * (whole - before) / whole, "1") == 99, "not 1 and 99")
    years = {str(y): by[str(y)] for y in range(2001, 2020)}
    side = lambda label, value, color, n: dict(label=label, value=value, color=color, note=f"{n:,} emails", parts=[])
    return [text("Of every 100 dated emails in the Epstein files", 56, (104, 96), color="body"),
            dict(kind="pair", bars=False, size=520, after=56, sides=[side("Up to June 30, 2008", str(one), "ink", before), side("After it", str(100 - one), "emphasis", whole - before)]),
            text("Mail from his Gmail account begins in earnest in these files in July 2008, the month after the plea.", 56, (84, 80), "bold", lines=2),
            rule(50), dict(kind="eras", years=years, year="2008", halves=[first, by["2008"] - first], line="June 30, 2008:\nEpstein pleads guilty", marks={"2012": f"{by['2012']:,}"}, ticks=["2001", "2005", "2008", "2012", "2015", "2019"], height=600, after=70),
            text(f"At least {gone // 1000 * 1000:,} of these emails have the sender or the recipient blacked out.", 60, (124, 112), "bold", lines=2),
            text("The law allows bars that protect victims. A bar does not say who is behind it.", 50, (80, 74), color="body"),
            rule(46), text(f"“{LAW} ...”", 26, (84, 78), color="body", lines=3, face="serif"), text("Public Law 119-38, section 2(b)(1)", 44, (72, 68), color="body"),
            text("Emails with a readable date in the public text dataset, copies counted once.", 22, (70, 66), color="body"),
            text(f"One column a year. By days with mail it is {fixed(share_days, '1')}%.", 0, (70, 66), color="body")]


ALT = "Two very large numbers side by side, then one column a year from 2001 to 2019 with a line at June 30, 2008. The columns before the line are almost too low to see."


def rules(tables, pictures=None):
    before, whole, by, first, gone, share_days = sums(tables)
    return f"""# The rules behind the card

- An email is a document of the public text dataset with a "From:" line near its top and a date that can be read. Copies are counted once: same day, minute, sender and subject. That gives {whole:,} emails.
- "Up to June 30, 2008" is every email dated on that day or earlier: {before:,}, {100 * before / whole:.2f} of every 100. "After it" is every later one: {whole - before:,}, {100 * (whole - before) / whole:.2f} of every 100. Both are rounded. The day of the plea itself is counted on the left.
- The columns are the emails of each year from 2001 to 2019 on one scale (`tables/by_year.tsv`, column `once_per_message`). 2008 is in two halves: {first:,} up to June 30 and {by['2008'] - first:,} after it (`tables/by_day.tsv`). The {sum(v for y, v in by.items() if int(y) < 2001):,} emails before 2001 and the {sum(v for y, v in by.items() if int(y) > 2019):,} after 2019 have no column, they are in the two numbers.
- "At least {gone // 1000 * 1000:,}" is {gone:,} rounded down, the lowest of the ways of joining copies: same day, minute and subject. A name counts as blacked out only when no letter of it can be read. A black bar over a name can be seen only where the page image was read again, so there can be more.
- "By days with mail" counts each day once, whatever the number of emails: {share_days:.2f}% of the days with mail are after June 30, 2008.
- "Mail from his Gmail account begins in earnest in July 2008" rests on `tables/gmail_address_by_month.tsv`: files with his Gmail address on the From or the To line. {sum(int(r['files']) for r in rows(tables['gmail_address_by_month']) if r['month'] < '2008-07')} files carry an earlier date, {next(r['files'] for r in rows(tables['gmail_address_by_month']) if r['month'] == '2008-07')} are of July 2008.
- The law's sentence goes on after the words on the card: ", including to any government official, public figure, or foreign dignitary." The full text is in `README.md`.

`build/count.py --check` adds up the tables against each other. `build/redraw.py` counts them again with the rules in `build/count_card.py`, draws the card and compares.
"""
