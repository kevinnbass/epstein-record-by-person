"""What the card says, counted from tables/by_day.tsv, one row a day, and held against tables/other_rules.tsv and tables/summary.tsv, which extract.py and count.py make.
A day counts when at least one email in the files has his Gmail address on the From line."""
from datetime import date, timedelta
import json
from words import need, rows, rule, text

TABLES = ("by_day", "other_rules", "summary", "the_registry")
LEFT_JAIL, ARRESTED, FORM = date(2009, 7, 22), date(2019, 7, 6), date(2019, 3, 15)


def say(day):
    return f"{day:%B} {day.day}, {day.year}"


def longest(days):
    """The longest run of days that count, as first day and length."""
    best = run = (None, 0)
    for day, on in days:
        run = (run[0] if run[1] else day, run[1] + 1) if on else (None, 0)
        best = max(best, run, key=lambda x: x[1])
    return best


def sums(tables):
    lines, rules_, summary, registry = (rows(tables[n]) for n in TABLES)
    days = [(date.fromisoformat(r["date"]), int(r["files"]) > 0) for r in lines]
    need([d for d, _ in days] == [LEFT_JAIL + timedelta(i) for i in range((ARRESTED - LEFT_JAIL).days)], "a day of the calendar is missing")
    first, length = longest(days)
    last, empty = first + timedelta(length - 1), [d for d, on in days if not on]
    need(first == LEFT_JAIL and empty[0] == last + timedelta(1), "the run does not begin on the day he left jail")
    every = [r for r in rules_ if "at least" not in r["a_day_counts_when"]]
    need(len(every) >= 5 and all((int(r["longest_run_days"]), r["from"], r["to"]) == (length, first.isoformat(), last.isoformat()) for r in every), "the run differs in tables/other_rules.tsv")
    said = {r["what"]: r["value"] for r in summary}
    need(said["days in a row with an email from his account"] == str(length) and said["first day without"] == empty[0].isoformat(), "the run differs from tables/summary.tsv")
    on_the_day = [x for x in registry if x["date"] == first.isoformat() and "he registered as a sexual offender" in x["words"]]
    after = [x for x in registry if x["date"] > last.isoformat() and "He is a registered" in x["words"]]
    between = [x for x in registry if "never failed to register" in x["words"]]
    form = [x for x in registry if x["date"] == FORM.isoformat() and "EFTA00076028" in x["record"]]
    need(on_the_day and form and after and between, "the registry does not cover the run from its first day to its last")
    return days, first, last, length, empty, len(every)


def card(tables, pictures):
    days, first, last, length, empty, _ = sums(tables)
    cut = json.loads(pictures["CUT.json"])
    need(cut["document"] == "EFTA00076028" and "On this 15th day of Mar, 2019" in cut["words"] and cut["marked_words"] in cut["words"], "not the cut of the form")
    return [text("Not one day without an email from Jeffrey Epstein's account", 74, (160, 140), "bold", lines=2),
            text(f"{length:,} days in a row", 54, (330, 240), color="emphasis", face="serif"),
            text(f"{say(first)}, the day he left jail, to {say(last)}", 74, (100, 90), color="body"),
            dict(kind="wall", start=first.isoformat(), days="".join("1" if on else "0" for _, on in days), after=80,
                 named=[[empty[0].isoformat(), f"{say(empty[0])}, the first day without", "left"], [ARRESTED.isoformat(), f"{say(ARRESTED)}, arrested", "right"]]),
            dict(kind="aside", file="CUT.png", marks=cut["marks"], words=cut["marked_words"], where="He was a registered sex offender on every one of these days.", small=f"Virgin Islands registry form, {say(FORM)}", after=60),
            text("A day counts when at least one email in the files has his Gmail address on the From line. An assistant can have typed it.", 0, (80, 70), color="body", lines=2)]


ALT = "A very large number, then a wall of small bricks, one for every day, five rows a year from 2009 to 2019. The wall has no gap until the last rows, where ten bricks are open. Below it is a cut from the registry form he signed."


def rules(tables, pictures):
    days, first, last, length, empty, ways = sums(tables)
    cut = json.loads(pictures["CUT.json"])
    return f"""# The rules behind the card

- A day counts when at least one email in the files has his Gmail address on the From line (`tables/by_day.tsv`, column `files`, more than 0). It counts once, whether the files hold one email for it or fifty copies. It does not say who typed the email.
- "{length:,} days in a row" is the longest run of such days: {first.isoformat()} to {last.isoformat()}. It is the same run in {ways} ways of setting the clock (`tables/other_rules.tsv`). Stricter rules, two or three different minutes a day, end it earlier. They are in the same table and in `LIMITS.md`.
- Each brick is one day, {len(days):,} from {first.isoformat()} to {days[-1][0].isoformat()}, the day before the arrest. A filled brick is a day with an email, an open one a day without: {', '.join(d.isoformat() for d in empty)}.
- A year has five rows of 73 bricks, 365 days. In 2012 and 2016 December 31 is the 366th day and stands out by one brick. 2009 begins with July 22, 2019 ends with July 5.
- "He was a registered sex offender on every one of these days" rests on `tables/the_registry.tsv`. The day he left jail he registered. A federal judge's order of July 18, 2019, after the run, calls him a registered sex offender in New York, Florida and the Virgin Islands. For the time between, the government of the Virgin Islands says in its statement of facts, on sworn testimony: "Epstein never failed to register as a sex offender." `LIMITS.md` says what he is reported not to have done in New York.
- `page/CUT.png` is a cut from the Virgin Islands registry form, {cut['document']}, page {cut['page']}. {cut['how']} The tint marks: "{cut['marked_words']}". The form is dated {say(FORM)}, his signature stands on its second page (EFTA00076029) and is not shown. The hash of the file and the place of the cut are in `page/CUT.json`, where the file comes from is in `sources.tsv`.
- The mark "{say(ARRESTED)}, arrested" stands one brick after the last day of the table.

`build/count.py --check` adds up the tables against each other. `build/redraw.py` counts them again with the rules in `build/count_card.py`, draws the card and compares.
"""
