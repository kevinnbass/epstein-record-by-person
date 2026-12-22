"""What the card says, counted from tables/by_minute.tsv, and held against tables/by_month.tsv and tables/counts.tsv.
The columns count only the files that print universal time, all mail of one minute as one. These files share one clock, so two minutes are two emails. The large number is that count rounded down to a floor."""
from calendar import monthrange
from datetime import date
import json
from words import need, rows, rule, text

TABLES = ("by_minute", "by_month", "counts", "the_documents")
FIRST, LAST = "2008-07-01", "2009-07-21"
WORK_RELEASE, LETTER = date(2008, 10, 10), date(2008, 11, 24)
MORE_THAN = 1_500
SAID = "ultimately took no further action."


def sums(tables):
    minutes, months, parts, papers = (rows(tables[n]) for n in TABLES)
    stamps = {m["minute_florida_summer_time"]: int(m["files"]) for m in minutes}
    need(len(stamps) == len(minutes) and FIRST <= min(stamps)[:10] and max(stamps)[:10] <= LAST, "a minute twice or outside the term")
    need(all(0 <= int(m["of_these_in_universal_time"]) <= int(m["files"]) for m in minutes), "more files in universal time than files")
    kept = [m["minute_florida_summer_time"] for m in minutes if int(m["of_these_in_universal_time"])]
    by, files = {}, {}
    for s in kept:
        by[s[:7]] = by.get(s[:7], 0) + 1
    for s, n in stamps.items():
        files[s[:7]] = files.get(s[:7], 0) + n
    by = dict(sorted(by.items()))
    need(by == {m["month"]: int(m["floor_of_different_emails"]) for m in months} and files == {m["month"]: int(m["files_copies_included"]) for m in months} and len(by) == 13, "the count differs from tables/by_month.tsv")
    whole, after = len(kept), sum(s[:10] > LETTER.isoformat() for s in kept)
    need((whole, after, sum(files.values())) == (int(parts[0]["floor_of_different_emails"]), int(parts[3]["floor_of_different_emails"]), int(parts[0]["files_copies_included"])), "the count differs from tables/counts.tsv")
    need(MORE_THAN < whole <= len(stamps), "the large number is no floor")
    need(any(SAID in p["words"] and "breach of the agreement but" in p["words"] for p in papers), "not the review's words")
    return dict(by=by, whole=whole, after=after, files=sum(files.values()), days=len({s[:10] for s in stamps}))


def at(day):
    """Where a day begins on the row of months, July 2008 = 0."""
    return (day.year - 2008) * 12 + day.month - 7 + (day.day - 1) / monthrange(day.year, day.month)[1]


def card(tables, pictures):
    s, cut = sums(tables), json.loads(pictures["CUT.json"])
    by = s["by"]
    return [text(f"More than {MORE_THAN:,}", 60, (440, 300), color="emphasis", face="serif"),
            text("emails went out from Jeffrey Epstein's account while he was serving his jail sentence.", 50, (112, 98), "bold", lines=2), rule(54),
            dict(kind="months", months=by, height=640, after=64, ticks={"2008-07": "July 2008", "2008-10": "Oct.", "2009-01": "Jan. 2009", "2009-04": "April", "2009-07": "July"},
                 marks={m: str(by[m]) for m in ("2008-07", "2009-04", max(by, key=by.get))},
                 events=[dict(at=at(WORK_RELEASE), side="left", lines=["Oct. 10, 2008:", "work release begins,", "10 AM to 10 PM,", "six days a week"]),
                         dict(at=at(LETTER), side="right", lines=["Nov. 24, 2008:", "prosecutors give notice", "that he “has violated”", "his agreement"])]),
            dict(kind="picture", file="CUT.png", marks=cut["marks"], words=cut["marked_words"], where="Letter of the U.S. Attorney's Office, Nov. 24, 2008", after=60),
            text(f"The prosecutors' office “{SAID}”", 28, (112, 98), "bold", lines=2),
            text("Justice Department review, November 2020", 44, (76, 70), color="body"), rule(40),
            text("Emails with his Gmail address on the From line. Only files that print universal time, one email a minute, so that no copy counts twice: "
                 f"{s['whole']:,}.", 22, (70, 64), color="body", lines=2),
            text("July 21, 2009 is the last day counted. An assistant can have typed some of them.", 0, (70, 64), color="body")]


ALT = "One very large number, then one column a month from July 2008 to July 2009. The columns are very low until early 2009 and high from April on. Two lines stand in the low part, at October 10 and November 24, 2008. Below them is a cut from a letter."


def rules(tables, pictures):
    s, cut = sums(tables), json.loads(pictures["CUT.json"])
    by = s["by"]
    return f"""# The rules behind the card

- "Went out from Jeffrey Epstein's account" means that the From line of the email shows the address of his Gmail account. It does not say who typed it, or where.
- "While he was serving his jail sentence" is July 1, 2008 to July 21, 2009. He was sentenced on June 30, 2008 and released on July 22, 2009.
- The columns are the emails of each month on one scale (`tables/by_month.tsv`, column `floor_of_different_emails`): {', '.join(f'{m} {v:,}' for m, v in by.items())}. They add up to {s['whole']:,}, {s['after']:,} of it after November 24, 2008. July 2009 ends on the 21st.
- One email often stands in several files, with its time written under different clocks. So only the files that print universal time (+0000) are counted, all mail of one minute as one. They share one clock, and files in any other form are left out, so no copy can count twice. With all copies and all forms of time there are {s['files']:,} files (`tables/counts.tsv`).
- "More than {MORE_THAN:,}" is a round number below that count of {s['whole']:,}. By other rules for copies the count is lower or higher, `LIMITS.md` names both ends.
- The line at October 10, 2008 is the day on which work release began, in the words of the Sheriff's Office. The hours are in a record of the Florida Department of Law Enforcement of December 15, 2008. Both are in `tables/the_documents.tsv`.
- The line at November 24, 2008 is the date of the letter. The letter gives notice that he "has violated the Non-Prosecution Agreement".
- `page/CUT.png` is the letter's own passage, {cut['document']}, page {cut['page']}. {cut['how']} The tint marks: "{cut['marked_words']}". The sentence ends on the next page: "term of imprisonment." The hash of the file and the place of the cut are in `page/CUT.json`, where the file comes from is in `sources.tsv`.
- "The prosecutors' office “{SAID}”" is the review of the Justice Department's Office of Professional Responsibility. The whole clause: "on November 24, 2008, the USAO gave notice that it deemed Epstein's participation in work release to be a breach of the agreement but {SAID}"

`build/count.py --check` adds up the tables against each other. `build/redraw.py` counts them again with the rules in `build/count_card.py`, draws the card and compares.
"""
