# 99 of every 100 dated emails in the Epstein files were sent after he was convicted

![The emails in the Epstein files by year, before and after June 30, 2008](CARD.png)

**Correction in progress, Dec. 21, 2026.** Many emails stand in two data sets with the time written in two ways, and this count took those copies for separate emails. The totals on this page and on the card (988,727 emails, 5,679 before and 983,048 after, and 169,000 with a name blacked out) are too high. The share dated after June 30, 2008, about 99 of every 100, holds in every recount so far. Please do not cite the totals until this notice is gone.

The public text dataset of the Epstein files holds about a million emails with a readable date. 99.4% of them are dated after June 30, 2008, the day Jeffrey Epstein pleaded guilty in a Florida court to solicitation of prostitution and to procuring a person under 18 for prostitution. In at least 169,000 of them the name of the sender or of the recipient is blacked out.

- **The tables behind the card:** [every way of counting](tables/counts.tsv), [by year](tables/by_year.tsv), [by day](tables/by_day.tsv), [without the busiest days](tables/without_the_busiest_days.tsv), [by data set](tables/by_dataset.tsv), [his Gmail address by month](tables/gmail_address_by_month.tsv), [what was read](tables/documents_read.tsv) and [the numbers on this page](tables/summary.tsv).
- **The source:** [kabasshouse/epstein-data](https://huggingface.co/datasets/kabasshouse/epstein-data), the files as text. The addresses of the dataset, the plea and the two laws are in [sources.tsv](sources.tsv).
- **What it does not show:** who stands behind a bar, or why it is there. The law allows a bar that protects a victim. See [LIMITS.md](LIMITS.md).

## Counted several ways

| How the mail is counted | Dated emails | Up to June 30, 2008 | After it | Sender or recipient blacked out |
| --- | ---: | ---: | ---: | ---: |
| Every file | 1,083,695 | 6,594 | 99.39% | 198,753 |
| Once per message: same day, minute, sender and subject | 988,727 | 5,679 | 99.43% | 180,659 |
| Once per message, loosest: same day, minute and subject | 959,565 | 5,367 | 99.44% | 169,080 |
| Every file without automated mail and officials | 1,044,110 | 5,868 | 99.44% | 189,063 |

Without the 1,000 busiest days the share is still 98.9%. A second program with simpler rules, written apart from this one, gives 988,138 messages, 99.46% after June 30, 2008, and 187,695 messages with a blacked-out name.

## The two laws

- Public Law 119-38, section 2(b)(1): "No record shall be withheld, delayed, or redacted on the basis of embarrassment, reputational harm, or political sensitivity, including to any government official, public figure, or foreign dignitary." Section 2(c)(1) lists what may be redacted, first of all what identifies a victim.
- The Epstein Files Transparency Act II (H.R. 185, Public Law 119-164, Dec. 17, 2026) changes section 2(c)(2) to: "Each redaction must be accompanied by a written justification published in the Federal Register and submitted to Congress." On the written request of any Member of Congress the Attorney General shall give full, unredacted access to a record "not later than 7 calendar days after receiving the request".

## Check it

```sh
python3 -IB build/count.py --check
```

The last line is `count: PASS`. To start from the dataset (Python with `duckdb`, about a minute once it is downloaded):

```sh
hf download kabasshouse/epstein-data --repo-type dataset --local-dir epstein-data
python3 build/extract.py --data epstein-data/data
python3 -IB build/count.py --check
```

The dataset is updated, so a later version can give slightly different numbers. No name, sender, subject or document number is written to any table here.

## Draw the card again

```sh
python3 -m pip install -r build/requirements.txt
python3 -IB build/redraw.py
```

It checks every file against `MANIFEST.sha256`, counts the tables again with its own rules (`build/count_card.py`), draws the card and compares it with this one. The last line is `redraw: PASS`. It needs no other folder and no network. The card was drawn with Python 3.14.4 and pillow 12.1.1. With another version of pillow the picture may differ by a few pixels, `ALT.txt` may not. The rules behind every number on the card are in [REPRODUCE.md](REPRODUCE.md).
