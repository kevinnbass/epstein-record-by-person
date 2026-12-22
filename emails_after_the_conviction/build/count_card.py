"""What the card says, counted from tables/by_day.tsv, and held against tables/counts.tsv and tables/by_year.tsv, which extract.py makes.
The two counts and the columns are email files, copies included. The share holds in every way of counting in tables/counts.tsv and tables/third_count.tsv. How many different emails there are is not known, so no total of them is printed."""
from words import fixed, need, rows, rule, text

TABLES = ("by_day", "by_year", "counts", "gmail_address_by_month", "third_count", "by_dataset")
PLEA = "2008-06-30"
FILES = "every file"
MORE_THAN, FLOOR = 50_000, 54_051                       # README.md, "Blacked-out names": its program is not part of this page
LAW = "No record shall be withheld, delayed, or redacted on the basis of embarrassment, reputational harm, or political sensitivity"


def sums(tables):
    days, years, cuts, gmail, third, sets = (rows(tables[n]) for n in TABLES)
    cuts = {r["cut"]: r for r in cuts}
    need(len({d["date"] for d in days}) == len(days), "a day twice")
    before = sum(int(d["files"]) for d in days if d["date"] <= PLEA)
    whole = sum(int(d["files"]) for d in days)
    by = {}
    for d in days:
        by[d["date"][:4]] = by.get(d["date"][:4], 0) + int(d["files"])
    need(by == {r["year"]: int(r["files"]) for r in years}, "the count differs from tables/by_year.tsv")
    need((before, whole) == (int(cuts[FILES]["up_to_june_30_2008"]), int(cuts[FILES]["emails"])), "the count differs from tables/counts.tsv")
    first = sum(int(d["files"]) for d in days if d["date"][:4] == "2008" and d["date"] <= PLEA)
    ways = {k: r for k, r in cuts.items() if not k.startswith("only ")}                 # the other lines count a part of the mail
    shares = sorted(float(r["after_june_30_2008_pct"]) for r in [*ways.values(), *third])
    need(all(99 <= x < 99.6 for x in shares), "not 99 of 100 in every way of counting")
    barred = sum(int(r["name_blacked_out"]) for r in sets)
    need(MORE_THAN < FLOOR < barred, "the number of blacked-out names is no floor")
    months = [(r["month"], int(r["files"])) for r in gmail]
    need(months == sorted(months) and [m for m, n in months if n >= 10][0] == "2008-07" and sum(n for m, n in months if m < "2008-07") < 10, "his Gmail account does not begin in earnest in July 2008")
    share_days = 100 * sum(d["date"] > PLEA for d in days) / len(days)
    return dict(before=before, whole=whole, by=by, first=first, share_days=share_days, shares=(shares[0], shares[-1]), barred=barred)


def card(tables, pictures=None):
    s = sums(tables)
    before, whole, by, first = s["before"], s["whole"], s["by"], s["first"]
    one = fixed(100 * before / whole, "1")
    need(one == 1 and fixed(100 * (whole - before) / whole, "1") == 99, "not 1 and 99")
    years = {str(y): by[str(y)] for y in range(2001, 2020)}
    need(max(years, key=years.get) == "2012", "2012 is not the highest column")
    side = lambda label, value, color, n: dict(label=label, value=value, color=color, note=f"{n:,} email files, copies included", parts=[])
    return [text("Of every 100 dated emails in the Epstein files", 56, (104, 96), color="body"),
            dict(kind="pair", bars=False, size=520, after=56, sides=[side("Up to June 30, 2008", str(one), "ink", before), side("After it", str(100 - one), "emphasis", whole - before)]),
            text("Mail from his Gmail account begins in earnest in these files in July 2008, the month after the plea.", 56, (84, 80), "bold", lines=2),
            rule(50), dict(kind="eras", years=years, year="2008", halves=[first, by["2008"] - first], line="June 30, 2008:\nEpstein pleads guilty", marks={"2012": f"{by['2012']:,} files"}, ticks=["2001", "2005", "2008", "2012", "2015", "2019"], height=600, after=70),
            text(f"More than {MORE_THAN:,} of these emails have the sender or the recipient blacked out.", 60, (124, 112), "bold", lines=2),
            text("The law allows bars that protect victims. A bar does not say who is behind it.", 50, (80, 74), color="body"),
            rule(46), text(f"“{LAW} ...”", 26, (84, 78), color="body", lines=3, face="serif"), text("Public Law 119-38, section 2(b)(1)", 44, (72, 68), color="body"),
            text("Files with a readable date in the public text dataset. Every file counted, copies included.", 22, (70, 66), color="body"),
            text("Counted once each it is 99 of 100 too.", 22, (70, 66), color="body"),
            text(f"By days with mail it is {fixed(s['share_days'], '1')}%.", 0, (70, 66), color="body")]


ALT = "Two very large numbers side by side, then one column a year from 2001 to 2019 with a line at June 30, 2008. The columns before the line are almost too low to see."


def rules(tables, pictures=None):
    s = sums(tables)
    before, whole, by, first = s["before"], s["whole"], s["by"], s["first"]
    gmail = rows(tables["gmail_address_by_month"])
    return f"""# The rules behind the card

- An email file is a document of the public text dataset with a "From:" line near its top and a date that can be read. The same email often stands in several files. The two counts under the large numbers and the columns are files, copies included: {whole:,}.
- "Up to June 30, 2008" is every file dated on that day or earlier: {before:,}, {100 * before / whole:.2f} of every 100. "After it" is every later one: {whole - before:,}, {100 * (whole - before) / whole:.2f} of every 100. Both are rounded. The day of the plea itself is counted on the left.
- The columns are the files of each year from 2001 to 2019 on one scale (`tables/by_year.tsv`, column `files`). 2008 is in two halves: {first:,} up to June 30 and {by['2008'] - first:,} after it (`tables/by_day.tsv`, column `files`). The {sum(v for y, v in by.items() if int(y) < 2001):,} files before 2001 and the {sum(v for y, v in by.items() if int(y) > 2019):,} after 2019 have no column, they are in the two numbers.
- "Counted once each it is 99 of 100 too": nobody can join all the copies without a mistake, so the card gives no number of different emails. The share does not depend on it: in every way of counting in `tables/counts.tsv` and `tables/third_count.tsv` it is {s['shares'][0]:.2f} to {s['shares'][1]:.2f}% after June 30, 2008. The lines "only officials" and "only automated mail" of that table count a part of the mail and are not used here.
- "More than {MORE_THAN:,}" is {FLOOR:,} rounded down. An email counts only if the bar holds under every rule for joining files. The files alone, copies included, are {s['barred']:,} (`tables/by_dataset.tsv`). A name counts as blacked out only when no letter of it can be read. A black bar over a name can be seen only where the page image was read again, so there can be more.
- "By days with mail" counts each day once, whatever the number of emails: {s['share_days']:.2f}% of the days with mail are after June 30, 2008.
- "Mail from his Gmail account begins in earnest in July 2008" rests on `tables/gmail_address_by_month.tsv`: files with his Gmail address on the From or the To line. {sum(int(r['files']) for r in gmail if r['month'] < '2008-07')} files carry an earlier date, {next(r['files'] for r in gmail if r['month'] == '2008-07')} are of July 2008.
- The law's sentence goes on after the words on the card: ", including to any government official, public figure, or foreign dignitary." The full text is in `README.md`.

`build/count.py --check` adds up the tables against each other. `build/redraw.py` counts them again with the rules in `build/count_card.py`, draws the card and compares.
"""
