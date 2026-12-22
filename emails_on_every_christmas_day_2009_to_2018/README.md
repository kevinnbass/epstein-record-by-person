# Jeffrey Epstein's account sent emails on every single Christmas Day from 2009 to 2018

![Ten equal squares with the years 2009 to 2018, all filled](CARD.png)

The Epstein files hold at least one email from Jeffrey Epstein's Gmail account for every Christmas Day from 2009 to 2018. He was a registered sex offender on all ten of them. He had left jail in Florida in July 2009, and he was arrested again in July 2019.

| Christmas Day | Email from his account | Registered sex offender |
| --- | --- | --- |
| December 25, 2009 | yes | yes |
| December 25, 2010 | yes | yes |
| December 25, 2011 | yes | yes |
| December 25, 2012 | yes | yes |
| December 25, 2013 | yes | yes |
| December 25, 2014 | yes | yes |
| December 25, 2015 | yes | yes |
| December 25, 2016 | yes | yes |
| December 25, 2017 | yes | yes |
| December 25, 2018 | yes | yes |

- **The table:** [the ten days](tables/ten_christmas_days.tsv).
- **The source:** [the page on every day from July 22, 2009 to April 14, 2019](../emails_every_day_for_nine_years/), with [a table of all 3,554 days](../emails_every_day_for_nine_years/tables/by_day.tsv) and [the records on the registry](../emails_every_day_for_nine_years/tables/the_registry.tsv). See [sources.tsv](sources.tsv).
- **What it does not show:** who typed an email. An assistant can have done it. See [LIMITS.md](LIMITS.md).

## Check it

```sh
python3 -IB build/count.py --check
```

It takes the ten days from the table of the other page in this repository. The last line is `count: PASS`. How that table was made from the files, and how to make it again, stands on [the other page](../emails_every_day_for_nine_years/#check-it).

## Who read it

No email was read for this page. Programs written by Claude, an AI model, counted the days, and a second program, written apart, finds the same ten.

## Draw the card again

```sh
python3 -m pip install -r build/requirements.txt
python3 -IB build/draw_card.py
```

It checks every file against `MANIFEST.sha256`, takes the numbers from the tables, draws the card and compares it with this one. The last line is `card: PASS`. It needs no other folder and no network. The card was drawn with Python 3.14.4 and pillow 12.1.1. With another version of pillow the picture may differ by a few pixels. The ten squares are of one size and one color on purpose. The card says that there is an email on each of the ten days and not how many. The years come from `tables/ten_christmas_days.tsv`.
