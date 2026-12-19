# Larry Summers in the Epstein files

![Overview: what the files say of Larry Summers, in counts](overview_card.png)

![Excerpt: a crop of one page](excerpt_card.png)

`post.txt` is the text written for a post on this entry; a post as published may add opening and closing lines of the
author's own and may carry one card or more.

## What the overview and excerpt cards count

Every count printed in figures on the overview card, on the excerpt card or in `post.txt`, and what it counts.

| Where | Number | What it counts |
|---|---:|---|
| overview | 567 | The 2,113 dated messages of the 2,115 fall on 567 distinct days, from March 14, 2010 to April 29, 2019. Counted from the machine-read text of the files (the public text dataset of the Epstein files, hub commit 31b06cc4); a count of files, not of distinct papers. |
| overview | 2115 | At least 2,115 of those documents are messages with Larry Summers as sender or recipient. Counted from the machine-read text of the files (the public text dataset of the Epstein files, hub commit 31b06cc4); a count of files, not of distinct papers. |
| overview | 567 | The 2,113 dated messages of the 2,115 fall on 567 distinct days, from March 14, 2010 to April 29, 2019. Counted from the machine-read text of the files (the public text dataset of the Epstein files, hub commit 31b06cc4); a count of files, not of distinct papers. |
| overview | 2115 | At least 2,115 of those documents are messages with Larry Summers as sender or recipient. Counted from the machine-read text of the files (the public text dataset of the Epstein files, hub commit 31b06cc4); a count of files, not of distinct papers. |
| overview | 6068 | At least 6,068 documents of the machine-read text of the Epstein files (the public text dataset, hub commit 31b06cc4) name Larry Summers and are rows of this documents table, one row per document. Being named is not contact. |
| overview | 8 | Of the 567 days with a message to or from Larry Summers, 8 are in 2010. Counted from the machine-read text of the files (the public text dataset of the Epstein files, hub commit 31b06cc4); a count of files, not of distinct papers. |
| overview | 75 | Of the 567 days with a message to or from Larry Summers, 75 are in 2011. Counted from the machine-read text of the files (the public text dataset of the Epstein files, hub commit 31b06cc4); a count of files, not of distinct papers. |
| overview | 26 | Of the 567 days with a message to or from Larry Summers, 26 are in 2012. Counted from the machine-read text of the files (the public text dataset of the Epstein files, hub commit 31b06cc4); a count of files, not of distinct papers. |
| overview | 50 | Of the 567 days with a message to or from Larry Summers, 50 are in 2013. Counted from the machine-read text of the files (the public text dataset of the Epstein files, hub commit 31b06cc4); a count of files, not of distinct papers. |
| overview | 116 | Of the 567 days with a message to or from Larry Summers, 116 are in 2014. Counted from the machine-read text of the files (the public text dataset of the Epstein files, hub commit 31b06cc4); a count of files, not of distinct papers. |
| overview | 88 | Of the 567 days with a message to or from Larry Summers, 88 are in 2015. Counted from the machine-read text of the files (the public text dataset of the Epstein files, hub commit 31b06cc4); a count of files, not of distinct papers. |
| overview | 71 | Of the 567 days with a message to or from Larry Summers, 71 are in 2016. Counted from the machine-read text of the files (the public text dataset of the Epstein files, hub commit 31b06cc4); a count of files, not of distinct papers. |
| overview | 35 | Of the 567 days with a message to or from Larry Summers, 35 are in 2017. Counted from the machine-read text of the files (the public text dataset of the Epstein files, hub commit 31b06cc4); a count of files, not of distinct papers. |
| overview | 64 | Of the 567 days with a message to or from Larry Summers, 64 are in 2018. Counted from the machine-read text of the files (the public text dataset of the Epstein files, hub commit 31b06cc4); a count of files, not of distinct papers. |
| overview | 34 | Of the 567 days with a message to or from Larry Summers, 34 are in 2019. Counted from the machine-read text of the files (the public text dataset of the Epstein files, hub commit 31b06cc4); a count of files, not of distinct papers. |
| post | 2115 | At least 2,115 of those documents are messages with Larry Summers as sender or recipient. Counted from the machine-read text of the files (the public text dataset of the Epstein files, hub commit 31b06cc4); a count of files, not of distinct papers. |
| post | 567 | The 2,113 dated messages of the 2,115 fall on 567 distinct days, from March 14, 2010 to April 29, 2019. Counted from the machine-read text of the files (the public text dataset of the Epstein files, hub commit 31b06cc4); a count of files, not of distinct papers. |

## The set

Counts of documents and messages are made in a public dataset, at commit
`31b06cc4`, a copy of the Epstein files in text form; a count made another way says so in its row of
`tables/counts.tsv`. A document is one `file_key`.
`tables/documents.tsv` lists 6,068 documents, one row each, with the class each was put in.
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
| EFTA02644466 | 1 | DataSet11 |

## Files

- `tables/documents.tsv`: one row a document: `file_key`, `dataset`, `class`, `kind`, `message_to_from_both_counts`, `message_day`, `message_year`.
- `tables/counts.tsv`: every count (`id`, `number`, `what_it_counts`). Where `rule` is filled, the number is that of the
  rows of `tables/documents.tsv` that meet it.
- `tables/card_numbers.tsv`: every count printed in figures on the overview card, on the excerpt card or in `post.txt`,
  with the row of `counts.tsv` it comes from.
- `tables/post_numbers.tsv`: every number written in figures in `post.txt`, in order, and what it is: a count (with its
  row of `counts.tsv`), a date, a year, a time, a page, a document, a data set, a commit, or other (with a note).
- `tables/excerpt.tsv`: the excerpt's document, page, data set and words, and the sha256 of the page image.
- `SHA256SUMS`: the sha256 of every other file here.

Source: U.S. Justice Department, Epstein releases, and the other collections named in the column `dataset`.
