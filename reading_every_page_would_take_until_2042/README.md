# At a page a minute, eight hours a day, every single day, reading the Epstein files takes until the summer of 2042

![One small square for each month from January 2027. The squares stand in sixteen rows, and the last ones to be filled, the summer of 2042, are in color](CARD.png)

The Justice Department has released the Epstein files in twelve data sets. Together they have 2,731,789 pages. This page works out how long it takes to read them all.

| | |
| --- | ---: |
| Pages in the twelve data sets | 2,731,789 |
| Pages a day, one a minute for eight hours | 480 |
| Days of reading, no weekend and no holiday | 5,692 |
| Years | 15.6 |
| First day | January 1, 2027 |
| Still reading in | **the summer of 2042** |

Even with every text read only once, it takes into the 2040s.

- **The tables:** [pages in each data set](tables/by_data_set.tsv), [month by month](tables/by_month.tsv), [the reading time](tables/the_reading_time.tsv).
- **The source:** the page lists that come with the [twelve data sets](https://www.justice.gov/epstein/doj-disclosures) of the Justice Department. See [sources.tsv](sources.tsv).
- **What it does not show:** what stands in the files, or that anybody has to read every page. The pace is ours, at two pages a minute it takes half the time. See [LIMITS.md](LIMITS.md).

## The twelve data sets

| Data set | Files | Pages | Years of reading |
| ---: | ---: | ---: | ---: |
| 1 | 3,158 | 3,158 | under 0.1 |
| 2 | 574 | 699 | under 0.1 |
| 3 | 67 | 1,847 | under 0.1 |
| 4 | 152 | 2,704 | under 0.1 |
| 5 | 120 | 120 | under 0.1 |
| 6 | 13 | 487 | under 0.1 |
| 7 | 17 | 660 | under 0.1 |
| 8 | 10,595 | 29,349 | 0.2 |
| 9 | 531,307 | 1,223,757 | 7.0 |
| 10 | 503,154 | 950,101 | 5.4 |
| 11 | 331,655 | 517,382 | 3.0 |
| 12 | 152 | 1,525 | under 0.1 |

## Check it

```sh
python3 -IB build/count.py --check
```

It works out everything on this page again from the tables. The last line is `count: PASS`. To count the pages again, unpack the lists from the download of each data set into one folder:

```sh
python3 -IB build/pages_from_lists.py FOLDER
```

Both need nothing but Python.

## Who read it

No document was read for this page. Programs written by Claude, an AI model, counted the pages from two different lists, one with a line for every page and one with the first and last page of every file. Both give 2,731,789.

## Draw the card again

```sh
python3 -m pip install -r build/requirements.txt
python3 -IB build/draw_card.py
```

It checks every file against `MANIFEST.sha256`, takes the numbers from the tables, draws the card and compares it with this one. The last line is `card: PASS`. It needs no other folder and no network. The card was drawn with Python 3.14.4 and pillow 12.1.1. With another version of pillow the picture may differ by a few pixels. Every square comes from `tables/by_month.tsv`, column `on_the_card`, one square for each of its 192 months.
