# Bill Clinton in the Epstein files

![Overview: what the files say of Bill Clinton, in counts](overview_card.png)

![Excerpt: a crop of one page](excerpt_card.png)

`post.txt` is the text written for a post on this entry; a post as published may add opening and closing lines of the
author's own and may carry one card or more.

## What the overview and excerpt cards count

Every count printed in figures on the overview card, on the excerpt card or in `post.txt`, and what it counts.

| Where | Number | What it counts |
|---|---:|---|
| overview | 26 | Flight legs on which the pilot's log enters Bill Clinton as a passenger, February 2002 to November 2003: the 12 of C_LEGS and the 14 of C_SAME, the rows of legs.tsv. |
| overview | 12 | Flight legs in the pilot's log of Epstein's plane (EFTA01335688, DataSet10, pages 53 to 60 and 68) whose passenger entry prints Bill Clinton's name, read on the page images. |
| overview | 26 | Flight legs on which the pilot's log enters Bill Clinton as a passenger, February 2002 to November 2003: the 12 of C_LEGS and the 14 of C_SAME, the rows of legs.tsv. |
| overview | 12 | Flight legs in the pilot's log of Epstein's plane (EFTA01335688, DataSet10, pages 53 to 60 and 68) whose passenger entry prints Bill Clinton's name, read on the page images. |
| overview | 14 | Further legs of that log (nos. 101 to 104 and 137 to 146) that give no passenger list of their own and are entered as "SAME AS ABOVE", or inside the bracket of the same list, under a row that prints Bill Clinton's name; no note on them takes the name off. |
| overview | 2173 | Documents of the files' machine-read text that name Bill Clinton and are rows of the published table documents.tsv, one row per document: the number of rows of documents.tsv. Printed as "at least 2,173". |
| post | 26 | Flight legs on which the pilot's log enters Bill Clinton as a passenger, February 2002 to November 2003: the 12 of C_LEGS and the 14 of C_SAME, the rows of legs.tsv. |
| post | 12 | Flight legs in the pilot's log of Epstein's plane (EFTA01335688, DataSet10, pages 53 to 60 and 68) whose passenger entry prints Bill Clinton's name, read on the page images. |
| post | 14 | Further legs of that log (nos. 101 to 104 and 137 to 146) that give no passenger list of their own and are entered as "SAME AS ABOVE", or inside the bracket of the same list, under a row that prints Bill Clinton's name; no note on them takes the name off. |
| post | 2173 | Documents of the files' machine-read text that name Bill Clinton and are rows of the published table documents.tsv, one row per document: the number of rows of documents.tsv. Printed as "at least 2,173". |

## The set

Counts of documents and messages are made in a public dataset, at commit
`31b06cc4`, a copy of the Epstein files in text form; a count made another way says so in its row of
`tables/counts.tsv`. A document is one `file_key`.
`tables/documents.tsv` lists 2,173 documents, one row each, with the class each was put in.
No document of this entry's tables is on the lists of documents flagged for a victim, a minor or explicit content,
or held back for a faulty text, that the entry was built against (3 lists).

## How these entries are made

- Being named in a document is not contact with Jeffrey Epstein.
- A document counts toward the person when it prints the surname and ties it to the person; one that prints only a
  first name, a nickname or initials counts when the same document ties them to the person.
- Names stand as the page prints them. The texts and pictures name no victim and no minor; a file key is the document's
  name in its release, court docket or source collection.
- Nothing under or beside a redaction bar is supplied or guessed. Bars stay in the crop as they are.

## The excerpt

Read word for word from the page image.

| Document | Page | Data set |
|---|---:|---|
| EFTA00013640 | 2 | DataSet8 |

## Files

- `tables/documents.tsv`: one row a document: `file_key`, `dataset`, `class`, `kind`, `date`.
- `tables/counts.tsv`: every count (`id`, `number`, `what_it_counts`). Where `rule` is filled, the number is that of the
  rows of `tables/documents.tsv` that meet it.
- `tables/card_numbers.tsv`: every count printed in figures on the overview card, on the excerpt card or in `post.txt`,
  with the row of `counts.tsv` it comes from.
- `tables/post_numbers.tsv`: every number written in figures in `post.txt`, in order, and what it is: a count (with its
  row of `counts.tsv`), a date, a year, a time, a page, a document, a data set, a commit, or other (with a note).
- `tables/excerpt.tsv`: the excerpt's document, page, data set and words, and the sha256 of the page image.
- `tables/legs.tsv`: one row is a flight leg on which the pilot's log enters Bill Clinton as a passenger; 26 rows.
  The count `C_ENTERED` of `tables/counts.tsv` is the number of rows of `tables/legs.tsv`.
  The count `C_LEGS` of `tables/counts.tsv` is the number of rows of `tables/legs.tsv` whose `prints_the_name` is `yes`.
  The count `C_SAME` of `tables/counts.tsv` is the number of rows of `tables/legs.tsv` whose `prints_the_name` is `no`.
- `SHA256SUMS`: the sha256 of every other file here.

Source: U.S. Justice Department, Epstein releases, and the other collections named in the column `dataset`.

<!-- card: routes_1 -->
## A further card: routes 1

![A further card on Bill Clinton: routes 1](routes_1_card.png)

Every quotation on this card, with its document, page and the sha256 of the page image it was read on, is in `tables/routes_1_excerpts.tsv`.

| Document | Page | Data set |
|---|---:|---|
| EFTA01335688 | 53 | DataSet10 |
| EFTA01335688 | 54 | DataSet10 |
| EFTA01335688 | 56 | DataSet10 |
| EFTA01335688 | 58 | DataSet10 |

<!-- end card: routes_1 -->

<!-- card: routes_2 -->
## A further card: routes 2

![A further card on Bill Clinton: routes 2](routes_2_card.png)

Every quotation on this card, with its document, page and the sha256 of the page image it was read on, is in `tables/routes_2_excerpts.tsv`.

| Document | Page | Data set |
|---|---:|---|
| EFTA01335688 | 60 | DataSet10 |
| EFTA01335688 | 59 | DataSet10 |

<!-- end card: routes_2 -->

<!-- card: routes_3 -->
## A further card: routes 3

![A further card on Bill Clinton: routes 3](routes_3_card.png)

Every quotation on this card, with its document, page and the sha256 of the page image it was read on, is in `tables/routes_3_excerpts.tsv`.

| Document | Page | Data set |
|---|---:|---|
| EFTA01335688 | 68 | DataSet10 |

<!-- end card: routes_3 -->

<!-- post: clinton_maxwell -->
<!-- post form: 2; table -->
## A further post: clinton maxwell

![Picture 1 of the further post on Bill Clinton: clinton maxwell](clinton_maxwell_picture_1.png)

![Picture 2 of the further post on Bill Clinton: clinton maxwell](clinton_maxwell_picture_2.png)

- `clinton_maxwell_post.txt`: the text written for this post.
- `clinton_maxwell_picture_1.png`: picture 1 of this post; `clinton_maxwell_picture_1.txt` says what it shows.
- `clinton_maxwell_picture_2.png`: picture 2 of this post; `clinton_maxwell_picture_2.txt` says what it shows.
- `tables/clinton_maxwell_table.tsv`: the table of the post's documents (below); 5 rows: `document`, `day`, `date_as_printed`, `page`, `dataset`, `from`, `to`, `copied`, `in_the_post`, `how_the_page_ties_the_names`.
- `tables/clinton_maxwell_table_columns.tsv`: what each column of `tables/clinton_maxwell_table.tsv` means.
- `tables/clinton_maxwell_post_excerpts.tsv`: one row a quotation of the text or of a picture (`used_in` says which): its document, page, data set and words, the sha256 of the page image it was read on, and how the page ties the names.
- `tables/clinton_maxwell_post_numbers.tsv`: every number written in figures in `clinton_maxwell_post.txt`, in order, and what it is; a count names where it is recounted from.
- `tables/clinton_maxwell_picture_numbers.tsv`: the counts printed in figures in the pictures, and where each is recounted from.
- `tables/clinton_maxwell_rule.txt`: the rule of the count.

The rule of the count of the post `clinton_maxwell`, as `tables/clinton_maxwell_rule.txt` has it:

> One row of the table of this post is one message that its text quotes or tells of, read whole on the page image of the message: the planning mail from the office of Bill Clinton to Ghislaine Maxwell for the Africa trip, in each of its versions, and the message before it and the message after it that the text tells of. The day of a row is the day the message's own date line prints. From, to and copied are given as the header prints them, with the names of other people left out. The post counts nothing of its own: its two counts are the entry's, the documents that name Bill Clinton and the flight legs on which the pilot's log enters him.

The table of the post `clinton_maxwell`, `tables/clinton_maxwell_table.tsv`:

- What one row is: one message that the text quotes or tells of, with its date, sender and addressees as its page prints them
- How the rows were made: from the page image of each message, read whole; all 5 of the 5 rows were read on the page image
- `document`: the document's number in the public dataset
- `day`: the day the message's own date line prints (Sent or Date), as YYYY-MM-DD
- `date_as_printed`: the date line of the message as its page prints it
- `page`: the pages of the document that were read on their images
- `dataset`: the data set of the public release that holds the document
- `from`: the sender as the From line prints it
- `to`: the addressees as the To line prints them, other people's names left out
- `copied`: those copied as the Cc line prints them, other people's names left out
- `in_the_post`: where the message stands in the post: quoted, or told without a quotation
- `how_the_page_ties_the_names`: the lines of the page that tie the message to Bill Clinton and to Ghislaine Maxwell or Jeffrey Epstein

`tables/clinton_maxwell_table.tsv` is the statement of those who made it, not a reading by the program that builds this entry: its bytes were approved before the build, and that program recounts from its rows every count of the post that names it, and does not read the documents.

Each count in figures of the post `clinton_maxwell`, each date of `tables/clinton_maxwell_picture_numbers.tsv`, and where it is recounted from:

- 2,173 in `clinton_maxwell_post.txt`: the number of the row `C_NAME` of `tables/counts.tsv` (Documents of the files' machine-read text that name Bill Clinton and are rows of the published table documents.tsv, one row per document: the number of rows of documents.tsv. Printed as "at least 2,173").
- 26 in `clinton_maxwell_post.txt`: the number of the row `C_ENTERED` of `tables/counts.tsv` (Flight legs on which the pilot's log enters Bill Clinton as a passenger, February 2002 to November 2003: the 12 of C_LEGS and the 14 of C_SAME, the rows of legs.tsv).
- 2001 in picture 1 and picture 2: the first day (`day`) of the rows of `tables/clinton_maxwell_table.tsv`.
- 2001-12-25 in picture 1: the first day (`day`) of the rows of `tables/clinton_maxwell_table.tsv`.
- 2009 in picture 1 and picture 2: the last day (`day`) of the rows of `tables/clinton_maxwell_table.tsv`.
- 2009-10-21 in picture 2: the last day (`day`) of the rows of `tables/clinton_maxwell_table.tsv`.
- 2002-09-10 in picture 1: the first day (`day`) of the rows of `tables/clinton_maxwell_table.tsv` whose `day` is in 2002.
- 2002-09-14 in picture 2: the last day (`day`) of the rows of `tables/clinton_maxwell_table.tsv` whose `day` is in 2002.

Every quotation in `clinton_maxwell_post.txt`, with its document, page and the sha256 of the page image it was read on, is a row of `tables/clinton_maxwell_post_excerpts.tsv` whose `used_in` names `text`.

Every number written in figures in `clinton_maxwell_post.txt` is a row of `tables/clinton_maxwell_post_numbers.tsv`, in order; each count there was recounted from the file its source names. A count recounted from the rows of a table of documents or of messages, or from the days of the documents of such a table, or a count of `tables/counts.tsv` that the text gives as a number of days, has "at least" before it where the text first prints it. A count taken from `tables/counts.tsv` is the number of its row there, and that row says what it counts.

Every number of `tables/clinton_maxwell_picture_numbers.tsv` was recounted from the file its source names. The figures inside a picture are not read by the program that builds this entry: that the table holds the counts the pictures print is a statement made by hand, and its bytes were approved before the build.

No document of the tables of the post `clinton_maxwell` is on the lists of documents flagged for a victim, a minor or explicit content, or held back for a faulty text, that the post was built against (3 lists).

The pages of the rows of `tables/clinton_maxwell_post_excerpts.tsv`:

| Document | Page | Data set |
|---|---:|---|
| EFTA02335882 | 1 | DataSet11 |
| EFTA00578629 | 1 | DataSet9 |
| EFTA00578629 | 3 | DataSet9 |
| EFTA02334388 | 1 | DataSet11 |
| EFTA02438537 | 1 | DataSet11 |

<!-- end post: clinton_maxwell -->
