# For more than nine years after he left jail, not one day passed without an email from Jeffrey Epstein's account

![One square for every day from July 22, 2009, all filled up to April 14, 2019](CARD.png)

Jeffrey Epstein was released from jail in Florida on July 22, 2009, after less than 13 months for procuring a person under 18 for prostitution, and registered as a sexual offender the same day. From that day to April 14, 2019 the Epstein files hold at least one email from his Gmail account for every single day: 3,554 days in a row. The first day without one is April 15, 2019. He was arrested again on July 6, 2019.

- **The tables behind the card:** [every day](tables/by_day.tsv), [by year](tables/by_year.tsv), [the same run by other rules](tables/other_rules.tsv), [the thinnest days, read on the page](tables/thin_days.tsv), [holidays](tables/holidays.tsv), [what the records say about the registry](tables/the_registry.tsv) and [the numbers on this page](tables/summary.tsv).
- **The source:** [kabasshouse/epstein-data](https://huggingface.co/datasets/kabasshouse/epstein-data), the Epstein files as text. See [sources.tsv](sources.tsv).
- **What it does not show:** who typed an email. An assistant can have done it. See [LIMITS.md](LIMITS.md).

## Why a day is the right thing to count

The same email often stands in several files, and nobody can say how many different emails there are. A day has no such problem. It counts once, whether the files hold one email for it or fifty copies. So the run was tested on what could break it: the clock, the reading of the date, and the thinnest days.

| A day counts when it has mail | Longest run | From | To |
| --- | ---: | --- | --- |
| Day in New York, every file | 3,554 | July 22, 2009 | April 14, 2019 |
| Day in New York, only files in universal time | 3,554 | July 22, 2009 | April 14, 2019 |
| The date as printed, no clock at all | 3,554 | July 22, 2009 | April 14, 2019 |
| Day in universal time | 3,554 | July 22, 2009 | April 14, 2019 |
| Day in Los Angeles | 3,554 | July 22, 2009 | April 14, 2019 |

A second program with its own way of reading the pages gives the same 3,554 days. On the median day of the run there are 34 different minutes with mail.

**The thinnest days were read on the images of the pages.** An AI model (Claude) read 91 emails of the 18 thinnest days. All of them are personal messages, none is an automatic answer or a calendar notice. One of the 91 is a mail to him and not from him, and its day stands without it.

## Somebody answered

On 3,552 of the 3,554 days the files also hold an answer to his account, an email to him whose subject begins with "Re:". On 3,068 days at least one of them has a sender who can be read, is not himself and is not an automatic service. The others are blacked out or missing on the page. Many of those who answered were his own staff. No name of anybody else and no words of an email are given on this page.

## The registry

He was a registered sex offender on every one of these days.

| Day | Record | What it says |
| --- | --- | --- |
| July 22, 2009, the first day | Justice Department, Office of Professional Responsibility, report of November 2020, page 143 of the 348 in the court's copy | "At this time, he registered as a sexual offender." |
| January 18, 2011 | Hearing in New York, as told in the federal court's order of July 18, 2019, page 19 of 33 | His lawyers and a Manhattan prosecutor asked for a lower level. The judge: "I have never seen the prosecutor's office do this. I have to tell you, I am shocked." He stayed at level three, "the highest category of risk to reoffend", and was ordered to report in New York every 90 days |
| November 17, 2011 | New York appeals court, People v. Epstein, 89 A.D.3d 570, the same order, page 20 of 33 | "unanimously affirmed" |
| February 6, 2018 | New York's public registry page, as filed in a Florida court | "Risk Level 3", with his addresses |
| March 15, 2019 | Virgin Islands Sexual Offender Registry, Notification of Duty to Report Travel | Initialed and signed by him |
| July 18, 2019 | United States v. Epstein, 19-cr-490, order on bail, pages 23 and 24 of 33 | "a registered Level III sex offender in New York and a registered sex offender in Florida (Level I) and the Virgin Islands (Level I)" |
| The time between | Government of the U.S. Virgin Islands, statement of facts of July 26, 2023, 22-cv-10904, document 246, no. 426, page 142 of 148, on sworn testimony of the registry's coordinator | "Epstein never failed to register as a sex offender." |

Florida requires him to register for life, says a report of the U.S. Marshals of August 19, 2019. The sentences and file numbers are in [tables/the_registry.tsv](tables/the_registry.tsv).

## Check it

```sh
python3 -IB build/count.py --check
python3 -IB build/controls.py
```

The last lines are `count: PASS` and `controls: PASS` (the second needs `duckdb`). `controls.py` sends made-up emails through the whole program, plants an email on the first empty day and takes one day away. To start from the dataset (Python with `duckdb`, under a minute once it is downloaded):

```sh
hf download kabasshouse/epstein-data --repo-type dataset --local-dir epstein-data
python3 build/extract.py --data epstein-data/data
python3 -IB build/count.py --check
```

The dataset is updated, so a later version can give slightly different numbers.

## Draw the card again

```sh
python3 -m pip install -r build/requirements.txt
python3 -IB build/redraw.py
```

It checks every file against `MANIFEST.sha256`, counts the tables again with its own rules (`build/count_card.py`), draws the card and compares it with this one. The last line is `redraw: PASS`. It needs no other folder and no network. The card was drawn with Python 3.14.4 and pillow 12.1.1. With another version of pillow the picture may differ by a few pixels, `ALT.txt` may not. The rules behind every number on the card are in [REPRODUCE.md](REPRODUCE.md).
