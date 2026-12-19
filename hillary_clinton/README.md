# Hillary Clinton in the Epstein files

![Overview: what the files say of Hillary Clinton, in counts](overview_card.png)

![Excerpt: a crop of one page](excerpt_card.png)

`post.txt` is the text written for a post on this entry; a post as published may add opening and closing lines of the
author's own and may carry one card or more.

## What the overview and excerpt cards count

Every count printed in figures on the overview card, on the excerpt card or in `post.txt`, and what it counts.

| Where | Number | What it counts |
|---|---:|---|
| overview | 939 | Documents of the files' machine-read text that name Hillary Clinton and are rows of the published table documents.tsv, one row per document; a reader recounts it as the number of rows. Found by both of two independent counts; printed as "at least". Files are counted, not distinct papers. |
| overview | 939 | Documents of the files' machine-read text that name Hillary Clinton and are rows of the published table documents.tsv, one row per document; a reader recounts it as the number of rows. Found by both of two independent counts; printed as "at least". Files are counted, not distinct papers. |
| overview | 0 | Messages to or from Hillary Clinton found in the machine-read text of the files, including the From, To, Cc and Bcc lines. |
| overview | 0 | Flight records that print the name of Hillary Clinton in any form. |
| overview | 0 | Schedules or lists, among those read, that have Hillary Clinton as a party. |
| overview | 17 | Flight records that print the surname Clinton; none of them prints any form of the name of Hillary Clinton. |
| post | 939 | Documents of the files' machine-read text that name Hillary Clinton and are rows of the published table documents.tsv, one row per document; a reader recounts it as the number of rows. Found by both of two independent counts; printed as "at least". Files are counted, not distinct papers. |
| post | 17 | Flight records that print the surname Clinton; none of them prints any form of the name of Hillary Clinton. |
| post | 939 | Documents of the files' machine-read text that name Hillary Clinton and are rows of the published table documents.tsv, one row per document; a reader recounts it as the number of rows. Found by both of two independent counts; printed as "at least". Files are counted, not distinct papers. |
| post | 939 | Documents of the files' machine-read text that name Hillary Clinton and are rows of the published table documents.tsv, one row per document; a reader recounts it as the number of rows. Found by both of two independent counts; printed as "at least". Files are counted, not distinct papers. |

## The set

Counts of documents and messages are made in a public dataset, at commit
`31b06cc4`, a copy of the Epstein files in text form; a count made another way says so in its row of
`tables/counts.tsv`. A document is one `file_key`.
`tables/documents.tsv` lists 939 documents, one row each, with the class each was put in.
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
| EFTA00974897 | 1 | DataSet9 |

## Files

- `tables/documents.tsv`: one row a document: `file_key`, `dataset`, `class`, `names_hillary_clinton`, `date`, `text_sha256`.
- `tables/counts.tsv`: every count (`id`, `number`, `what_it_counts`). Where `rule` is filled, the number is that of the
  rows of `tables/documents.tsv` that meet it.
- `tables/card_numbers.tsv`: every count printed in figures on the overview card, on the excerpt card or in `post.txt`,
  with the row of `counts.tsv` it comes from.
- `tables/post_numbers.tsv`: every number written in figures in `post.txt`, in order, and what it is: a count (with its
  row of `counts.tsv`), a date, a year, a time, a page, a document, a data set, a commit, or other (with a note).
- `tables/excerpt.tsv`: the excerpt's document, page, data set and words, and the sha256 of the page image.
- `SHA256SUMS`: the sha256 of every other file here.

Source: U.S. Justice Department, Epstein releases, and the other collections named in the column `dataset`.
