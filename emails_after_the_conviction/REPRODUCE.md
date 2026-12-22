# The rules behind the card

- An email is a document of the public text dataset with a "From:" line near its top and a date that can be read. Copies are counted once: same day, minute, sender and subject. That gives 988,727 emails.
- "Up to June 30, 2008" is every email dated on that day or earlier: 5,679, 0.57 of every 100. "After it" is every later one: 983,048, 99.43 of every 100. Both are rounded. The day of the plea itself is counted on the left.
- The columns are the emails of each year from 2001 to 2019 on one scale (`tables/by_year.tsv`, column `once_per_message`). 2008 is in two halves: 761 up to June 30 and 1,112 after it (`tables/by_day.tsv`). The 15 emails before 2001 and the 10,017 after 2019 have no column, they are in the two numbers.
- "At least 169,000" is 169,080 rounded down, the lowest of the ways of joining copies: same day, minute and subject. A name counts as blacked out only when no letter of it can be read. A black bar over a name can be seen only where the page image was read again, so there can be more.
- "By days with mail" counts each day once, whatever the number of emails: 86.29% of the days with mail are after June 30, 2008.
- "Mail from his Gmail account begins in earnest in July 2008" rests on `tables/gmail_address_by_month.tsv`: files with his Gmail address on the From or the To line. 3 files carry an earlier date, 30 are of July 2008.
- The law's sentence goes on after the words on the card: ", including to any government official, public figure, or foreign dignitary." The full text is in `README.md`.

`build/count.py --check` adds up the tables against each other. `build/redraw.py` counts them again with the rules in `build/count_card.py`, draws the card and compares.
