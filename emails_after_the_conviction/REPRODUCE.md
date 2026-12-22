# The rules behind the card

- An email file is a document of the public text dataset with a "From:" line near its top and a date that can be read. The same email often stands in several files. The two counts under the large numbers and the columns are files, copies included: 1,083,695.
- "Up to June 30, 2008" is every file dated on that day or earlier: 6,594, 0.61 of every 100. "After it" is every later one: 1,077,101, 99.39 of every 100. Both are rounded. The day of the plea itself is counted on the left.
- The columns are the files of each year from 2001 to 2019 on one scale (`tables/by_year.tsv`, column `files`). 2008 is in two halves: 900 up to June 30 and 1,328 after it (`tables/by_day.tsv`, column `files`). The 15 files before 2001 and the 10,158 after 2019 have no column, they are in the two numbers.
- "Counted once each it is 99 of 100 too": nobody can join all the copies without a mistake, so the card gives no number of different emails. The share does not depend on it: in every way of counting in `tables/counts.tsv` and `tables/third_count.tsv` it is 99.07 to 99.51% after June 30, 2008. The lines "only officials" and "only automated mail" of that table count a part of the mail and are not used here.
- "More than 50,000" is 54,051 rounded down. An email counts only if the bar holds under every rule for joining files. The files alone, copies included, are 197,180 (`tables/by_dataset.tsv`). A name counts as blacked out only when no letter of it can be read. A black bar over a name can be seen only where the page image was read again, so there can be more.
- "By days with mail" counts each day once, whatever the number of emails: 86.29% of the days with mail are after June 30, 2008.
- "Mail from his Gmail account begins in earnest in July 2008" rests on `tables/gmail_address_by_month.tsv`: files with his Gmail address on the From or the To line. 3 files carry an earlier date, 30 are of July 2008.
- The law's sentence goes on after the words on the card: ", including to any government official, public figure, or foreign dignitary." The full text is in `README.md`.

`build/count.py --check` adds up the tables against each other. `build/redraw.py` counts them again with the rules in `build/count_card.py`, draws the card and compares.
