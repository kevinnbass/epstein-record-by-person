# More than 1,500 emails went out from Jeffrey Epstein's account while he was serving his jail sentence

![Emails from Jeffrey Epstein's account by month during his jail term](CARD.png)

Jeffrey Epstein pleaded guilty on June 30, 2008 to solicitation of prostitution and to procuring a person under 18 for prostitution, and was sentenced to 18 months in a county jail. He was released on July 22, 2009. In that time more than 1,500 emails in the Epstein files went out from his Gmail account. From October 10, 2008 he was on work release and could leave the jail from 10 AM to 10 PM, six days a week.

- **The tables behind the card:** [the parts of the term](tables/counts.tsv), [by month](tables/by_month.tsv), [every minute with mail](tables/by_minute.tsv), [the documents in their own words](tables/the_documents.tsv) and [the three emails quoted](tables/the_emails.tsv).
- **The source:** [kabasshouse/epstein-data](https://huggingface.co/datasets/kabasshouse/epstein-data), the Epstein files as text. See [sources.tsv](sources.tsv).
- **What it does not show:** who typed an email, or from where. See [LIMITS.md](LIMITS.md).

## The parts of the term

| | Files, copies included | Floor of different emails |
| --- | ---: | ---: |
| Before work release, July 1 to October 9, 2008 | 129 | 32 |
| On work release, up to the prosecutors' letter of November 24, 2008 | 33 | 10 |
| On work release, after the letter | 3,887 | 1,997 |
| **The whole term** | **4,049** | **2,039** |

**The floor.** The same email often stands in several files, with its time written under different clocks. So the floor counts only the files that print universal time (+0000), all mail of one minute as one. These files share one clock, and files in any other form are left out, so a copy under another clock cannot count twice. A second program with its own reader gives 2,031.

## What the documents say

- The U.S. Attorney's Office, November 24, 2008, to his lawyer: "you again stated that Mr. Epstein would not apply for or receive work release and would spend his eighteen months incarcerated twenty-four hours a day at the Palm Beach County Stockade." And: "the U.S. Attorney's Office hereby gives notice that Mr. Epstein has violated the Non-Prosecution Agreement by failing to remain incarcerated twenty-four hours a day for the eighteen-month term of imprisonment."
- The Sheriff's Office: "Epstein was a participant of the work release program starting 10/10/08 and ending 07/22/09."
- The Justice Department's Office of Professional Responsibility, November 2020: the office "gave notice that it deemed Epstein's participation in work release to be a breach of the agreement but ultimately took no further action." A prosecutor had asked her superiors, "Can I indict him now?"

## Check it

```sh
python3 -IB build/count.py --check
python3 -IB build/controls.py
```

The last lines are `count: PASS` and `controls: PASS` (the second needs `duckdb`). To start from the dataset:

```sh
hf download kabasshouse/epstein-data --repo-type dataset --local-dir epstein-data
python3 build/extract.py --data epstein-data/data
```

The dataset is updated, so a later version can give slightly different numbers.

## Draw the card again

```sh
python3 -m pip install -r build/requirements.txt
python3 -IB build/redraw.py
```

It checks every file against `MANIFEST.sha256`, counts the tables again with its own rules (`build/count_card.py`), draws the card and compares it with this one. The last line is `redraw: PASS`. It needs no other folder and no network. The card was drawn with Python 3.14.4 and pillow 12.1.1. With another version of pillow the picture may differ by a few pixels, `ALT.txt` may not. The rules behind every number on the card are in [REPRODUCE.md](REPRODUCE.md).
