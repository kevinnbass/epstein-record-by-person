# Reid Hoffman in the Epstein files

![Overview: what the files say of Reid Hoffman, in counts](overview_card.png)

![Excerpt: a crop of one page](excerpt_card.png)

`post.txt` is the text written for a post on this entry; a post as published may add opening and closing lines of the
author's own and may carry one card or more.

## What the overview and excerpt cards count

Every count printed in figures on the overview card, on the excerpt card or in `post.txt`, and what it counts.

| Where | Number | What it counts |
|---|---:|---|
| overview | 351 | The number of distinct days, from July 11, 2013 to March 4, 2019, on which the messages with Reid Hoffman as sender or recipient are dated. |
| overview | 1330 | At least this many documents in the Epstein files are messages with Reid Hoffman as sender or recipient, counted as files, not distinct papers. |
| overview | 2687 | At least this many documents in the Epstein files name Reid Hoffman, counted as files, not distinct papers. Being named is not contact. |
| overview | 5 | The number of documents that are messages with Reid Hoffman as sender or recipient and carry no readable date. |
| overview | 60 | The number of distinct days in 2013 on which the messages with Reid Hoffman as sender or recipient are dated. |
| overview | 113 | The number of distinct days in 2014 on which the messages with Reid Hoffman as sender or recipient are dated. |
| overview | 56 | The number of distinct days in 2015 on which the messages with Reid Hoffman as sender or recipient are dated. |
| overview | 76 | The number of distinct days in 2016 on which the messages with Reid Hoffman as sender or recipient are dated. |
| overview | 18 | The number of distinct days in 2017 on which the messages with Reid Hoffman as sender or recipient are dated. |
| overview | 26 | The number of distinct days in 2018 on which the messages with Reid Hoffman as sender or recipient are dated. |
| overview | 2 | The number of distinct days in 2019 on which the messages with Reid Hoffman as sender or recipient are dated. |
| post | 351 | The number of distinct days, from July 11, 2013 to March 4, 2019, on which the messages with Reid Hoffman as sender or recipient are dated. |
| post | 2687 | At least this many documents in the Epstein files name Reid Hoffman, counted as files, not distinct papers. Being named is not contact. |
| post | 1330 | At least this many documents in the Epstein files are messages with Reid Hoffman as sender or recipient, counted as files, not distinct papers. |
| post | 39 | The number of days from the Nov. 30, 2014 flight out of St. Thomas to Reid Hoffman's message to Jeffrey Epstein of Jan. 8, 2015. |

## The set

Counts of documents and messages are made in a public dataset, at commit
`31b06cc4`, a copy of the Epstein files in text form; a count made another way says so in its row of
`tables/counts.tsv`. A document is one `file_key`.
`tables/documents.tsv` lists 2,687 documents, one row each, with the class each was put in.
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
| EFTA00867052 | 1 | DataSet9 |

## Files

- `tables/documents.tsv`: one row a document: `file_key`, `dataset`, `class`, `names_reid_hoffman`, `message_to_from_both_counts`, `message_day`, `message_year`, `kind_count_1`, `kind_count_2`, `full_text_sha256`.
- `tables/counts.tsv`: every count (`id`, `number`, `what_it_counts`). Where `rule` is filled, the number is that of the
  rows of `tables/documents.tsv` that meet it.
- `tables/card_numbers.tsv`: every count printed in figures on the overview card, on the excerpt card or in `post.txt`,
  with the row of `counts.tsv` it comes from.
- `tables/post_numbers.tsv`: every number written in figures in `post.txt`, in order, and what it is: a count (with its
  row of `counts.tsv`), a date, a year, a time, a page, a document, a data set, a commit, or other (with a note).
- `tables/excerpt.tsv`: the excerpt's document, page, data set and words, and the sha256 of the page image.
- `SHA256SUMS`: the sha256 of every other file here.

Source: U.S. Justice Department, Epstein releases, and the other collections named in the column `dataset`.

<!-- card: deception -->
## A further card: deception

![A further card on Reid Hoffman: deception](deception_card.png)

Every quotation on this card, with its document, page and the sha256 of the page image it was read on, is in `tables/deception_excerpts.tsv`.

| Document | Page | Data set |
|---|---:|---|
| EFTA00384924 | 1 | DataSet9 |
| EFTA00678852 | 1 | DataSet9 |
| EFTA00965473 | 1 | DataSet9 |
| EFTA02573728 | 1 | DataSet11 |
| EFTA00384140 | 1 | DataSet9 |
| EFTA00969845 | 1 | DataSet9 |
| EFTA01947175 | 1 | DataSet10 |

<!-- end card: deception -->
