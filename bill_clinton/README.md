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
- Names stand as the page prints them. Victims and minors are not named.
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
