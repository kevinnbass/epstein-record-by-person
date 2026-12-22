# 99 of every 100 dated emails in the Epstein files were sent after he was convicted

![The emails in the Epstein files by year, before and after June 30, 2008](CARD.png)

The public text dataset of the Epstein files holds 1,083,695 email files with a readable date, copies included. 99.4% of them are dated after June 30, 2008, the day Jeffrey Epstein pleaded guilty in a Florida court to solicitation of prostitution and to procuring a person under 18 for prostitution. In more than 50,000 emails, by the strictest reading of all files, the name of the sender or of the recipient is blacked out.

- **The tables behind the card:** [every way of counting](tables/counts.tsv), [by year](tables/by_year.tsv), [by day](tables/by_day.tsv), [without the busiest days](tables/without_the_busiest_days.tsv), [by data set](tables/by_dataset.tsv), [his Gmail address by month](tables/gmail_address_by_month.tsv), [what was read](tables/documents_read.tsv), [the third count](tables/third_count.tsv), [the check of the joining](tables/join_check.tsv) and [the numbers on this page](tables/summary.tsv).
- **The source:** [kabasshouse/epstein-data](https://huggingface.co/datasets/kabasshouse/epstein-data), the files as text. The addresses of the dataset, the plea and the two laws are in [sources.tsv](sources.tsv).
- **What it does not show:** who stands behind a bar, or why it is there. The law allows a bar that protects a victim. See [LIMITS.md](LIMITS.md).

## Counted several ways

The same email often stands in several files, and nobody can join all the copies without a mistake. So the share was counted in every way that can matter. It is always 99 of 100.

| What is counted | Counted | Dated after June 30, 2008 |
| --- | ---: | ---: |
| Every file, copies included | 1,083,695 | 99.39% |
| Every file without automated mail and the mail of officials | 1,044,110 | 99.44% |
| Copies joined on the minute and the subject or first words | 922,595 | 99.39% |
| All mail of one minute counted as one | 582,771 | 99.27% |
| Files in universal time alone, all mail of one minute as one | 338,902 | 99.18% |
| A third program: files in universal time alone | 339,843 | 99.22% |
| A third program: files with a.m. or p.m. alone | 250,599 | 99.51% |
| A third program: universal time, and what cannot be a copy of it at any whole hour up to 14 | 346,919 | 99.07% |

The third program shares no code with the first and never joins two forms of time ([third_count.tsv](tables/third_count.tsv)).

**Blacked-out names.** 197,180 files have the sender or the recipient blacked out, copies included. Counted as emails the floor is 53,573. An email counts only if the bar holds under every rule for joining files.

## Corrected on December 21, 2026

The first version of this page, published earlier the same evening, gave 988,727 and 959,565 emails and "at least 169,000" with a blacked-out name. These numbers are withdrawn. They counted copies twice, because the files write the time of one email in different forms, for example 19:00:31 +0000 and 7:01 PM. The share of 99 of 100 did not change.

Later the same evening three rows of the table above and the floor of blacked-out names changed a little (931,241, 612,548, 339,889 and 54,051 before), because the program took the hour of some emails from a quoted line. `build/controls.py` now tests for this.

**Why no total is given.** Copies stand under clocks that differ by whole hours, some without a zone. Depending on how they are joined the files hold between about 340,000 and 930,000 different emails. No number in between can be proven, so the page gives none, and nobody should cite one.

## The two laws

- Public Law 119-38, section 2(b)(1): "No record shall be withheld, delayed, or redacted on the basis of embarrassment, reputational harm, or political sensitivity, including to any government official, public figure, or foreign dignitary." Section 2(c)(1) lists what may be redacted, first of all what identifies a victim.
- The Epstein Files Transparency Act II (H.R. 185, Public Law 119-164, Dec. 17, 2026) changes section 2(c)(2) to: "Each redaction must be accompanied by a written justification published in the Federal Register and submitted to Congress." On the written request of any Member of Congress the Attorney General shall give full, unredacted access to a record "not later than 7 calendar days after receiving the request".

## Check it

```sh
python3 -IB build/count.py --check
python3 -IB build/controls.py
```

The last lines are `count: PASS` and `controls: PASS` (the second needs `duckdb`). To start from the dataset (Python with `duckdb`, about a minute once it is downloaded):

```sh
hf download kabasshouse/epstein-data --repo-type dataset --local-dir epstein-data
python3 build/extract.py --data epstein-data/data
python3 build/third_count.py --data epstein-data/data
python3 -IB build/count.py --check
```

The dataset is updated, so a later version can give slightly different numbers. No name, sender, subject or document number is written to any table here.

## Draw the card again

```sh
python3 -m pip install -r build/requirements.txt
python3 -IB build/redraw.py
```

It checks every file against `MANIFEST.sha256`, counts the tables again with its own rules (`build/count_card.py`), draws the card and compares it with this one. The last line is `redraw: PASS`. It needs no other folder and no network. The card was drawn with Python 3.14.4 and pillow 12.1.1. With another version of pillow the picture may differ by a few pixels, `ALT.txt` may not. The rules behind every number on the card are in [REPRODUCE.md](REPRODUCE.md).
