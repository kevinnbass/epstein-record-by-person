# Leon Black in the Epstein files

![Overview: what the files say of Leon Black, in counts](overview_card.png)

![Excerpt: a crop of one page](excerpt_card.png)

`post.txt` is the text written for a post on this entry; a post as published may add opening and closing lines of the
author's own and may carry one card or more.

## What the overview and excerpt cards count

Every count printed in figures on the overview card, on the excerpt card or in `post.txt`, and what it counts.

| Where | Number | What it counts |
|---|---:|---|
| overview | 7601 | At least this many documents in the Epstein files name Leon Black. A document is counted only when its text prints a full form of his name. Copies count separately. |
| overview | 409 | At least this many documents list Leon Black as sender or recipient in the machine-read text. A document is counted only when its top message prints his full name on a From, To, Cc or Bcc line. Copies count separately. |
| overview | 133 | At least this many distinct dates appear in the counted message documents. A date is counted only when the top message prints it in the Date or Sent field. Dates are read as printed, without time zone conversion. |
| post | 7,601 | At least this many documents in the Epstein files name Leon Black. A document is counted only when its text prints a full form of his name. Copies count separately. |
| post | 409 | At least this many documents list Leon Black as sender or recipient in the machine-read text. A document is counted only when its top message prints his full name on a From, To, Cc or Bcc line. Copies count separately. |
| post | 133 | At least this many distinct dates appear in the counted message documents. A date is counted only when the top message prints it in the Date or Sent field. Dates are read as printed, without time zone conversion. |

## The set

Counts of documents and messages are made in a public dataset, at commit
`e47ceec3`, a copy of the Epstein files in text form; a count made another way says so in its row of
`tables/counts.tsv`. A document is one `file_key`.
`tables/documents.tsv` lists 7,601 documents, one row each, with the class each was put in.
No document of this entry's tables is on the lists of documents flagged for a victim, a minor or explicit content,
or held back for a faulty text, that the entry was built against (4 lists).

## How these entries are made

- Being named in a document is not contact with Jeffrey Epstein.
- For the rule used to count documents naming Leon Black, see [C_NAME in the count table](tables/counts.tsv).
- Names stand as the page prints them. The texts and pictures name no victim and no minor; a file key is the document's
  name in its release, court docket or source collection.
- Nothing under or beside a redaction bar is supplied or guessed. Bars stay in the crop as they are.

## The excerpt

Read word for word from the page image.

| Document | Page | Data set |
|---|---:|---|
| EFTA00708318 | 1 | DataSet9 |
| EFTA00708318 | 1 | DataSet9 |

## Files

- `tables/documents.tsv`: one row a document: `file_key`, `dataset`, `class`, `names_leon_black`, `message_to_from_both_counts`, `message_day`, `message_year`, `full_text_sha256`.
- `tables/counts.tsv`: every count (`id`, `number`, `what_it_counts`). Where `rule` is filled, the number is that of the
  rows of `tables/documents.tsv` that meet it.
- `tables/card_numbers.tsv`: every count printed in figures on the overview card, on the excerpt card or in `post.txt`,
  with the row of `counts.tsv` it comes from.
- `tables/post_numbers.tsv`: every number written in figures in `post.txt`, in order, and what it is: a count (with its
  row of `counts.tsv`), a date, a year, a time, a page, a document, a data set, a commit, or other (with a note).
- `tables/excerpt.tsv`: the excerpt's document, page, data set and words, and the sha256 of the page image.
- `tables/supporting_passages.tsv`: one row is a quotation in the text with its release page and the SHA-256 of the page image; 1 row.
- `tables/background_sources.tsv`: one row is an outside source for the background in post.txt, separate from the archive documents identified in the source line below; 13 rows.
- `SHA256SUMS`: the sha256 of every other file here.

Source: U.S. Justice Department, Epstein releases, and the other collections named in the column `dataset`.
