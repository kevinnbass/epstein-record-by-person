# Reid Hoffman in the Epstein files

![Overview: what the files say of Reid Hoffman, in counts](overview_card.png)

![Excerpt: a crop of one page](excerpt_card.png)

`post.txt` is the text written for a post on this entry; a post as published may add opening and closing lines of the
author's own and may carry one card or more.

## What the overview and excerpt cards count

Every count printed in figures on the overview card, on the excerpt card or in `post.txt`, and what it counts.

| Where | Number | What it counts |
|---|---:|---|
| overview | 333 | The number of distinct days, from July 11, 2013 to March 4, 2019, on which the messages with Reid Hoffman as sender or recipient are dated. A day is the day a document's own top header prints. |
| overview | 1217 | At least this many documents in the Epstein files are messages with Reid Hoffman as sender or recipient, counted as files, not distinct papers. A document is counted only when its top message prints him on its From, To, Cc or Bcc line. |
| overview | 2687 | At least this many documents in the Epstein files name Reid Hoffman, counted as files, not distinct papers. Being named is not contact. |
| overview | 54 | The number of distinct days in 2013 on which the messages with Reid Hoffman as sender or recipient are dated. |
| overview | 109 | The number of distinct days in 2014 on which the messages with Reid Hoffman as sender or recipient are dated. |
| overview | 54 | The number of distinct days in 2015 on which the messages with Reid Hoffman as sender or recipient are dated. |
| overview | 73 | The number of distinct days in 2016 on which the messages with Reid Hoffman as sender or recipient are dated. |
| overview | 18 | The number of distinct days in 2017 on which the messages with Reid Hoffman as sender or recipient are dated. |
| overview | 23 | The number of distinct days in 2018 on which the messages with Reid Hoffman as sender or recipient are dated. |
| overview | 2 | The number of distinct days in 2019 on which the messages with Reid Hoffman as sender or recipient are dated. |
| post | 333 | The number of distinct days, from July 11, 2013 to March 4, 2019, on which the messages with Reid Hoffman as sender or recipient are dated. A day is the day a document's own top header prints. |
| post | 2687 | At least this many documents in the Epstein files name Reid Hoffman, counted as files, not distinct papers. Being named is not contact. |
| post | 1217 | At least this many documents in the Epstein files are messages with Reid Hoffman as sender or recipient, counted as files, not distinct papers. A document is counted only when its top message prints him on its From, To, Cc or Bcc line. |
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
- Names stand as the page prints them. The texts and pictures name no victim and no minor; a file key is the document's
  name in its release, court docket or source collection.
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

<!-- post: deception -->
## A further post: deception

![The picture of the further post on Reid Hoffman: deception](deception_panel.png)

- `deception_post.txt`: the text written for this post.
- `deception_panel.png`: the picture of this post.
- `tables/deception_messages.tsv`: one row a message counted: the day it is dated, who wrote it, who received it or was copied, its document, page and data set, the sha256 of the page image, and where the word stands in it. For each message the table says where the word stands (`where_the_word_stands`) and whether the writer types it in the message itself (`word_in_own_text`).
- `tables/deception_post_excerpts.tsv`: one row a quotation of `deception_post.txt`: its document, page, data set and words, the sha256 of the page image it was read on, and how the page ties the names.
- `tables/deception_post_numbers.tsv`: every number written in figures in `deception_post.txt`, in order, and what it is; a count names where it is recounted from.
- `tables/deception_panel.tsv`: the numbers the picture is drawn from, by month and by writer.

A message of `tables/deception_messages.tsv` is counted by this rule:

> A message is counted when all of this holds. (1) One sent message is one message, however many documents hold it (a copy in another data set or a forward); copies are joined by sender, date and the message's words, and each row of the table names one document that holds the message. (2) Reid Hoffman stands plainly in its From, To or Cc line as printed on the page image (not only under a redaction bar or a strike-through, and not another person of that surname), and at least one of Jeffrey Epstein, Joi Ito or Kevin Slavin does too. (3) A form of the word (deception, deceptive, self-deception) stands in the message's own text, its own subject line or the name of its attachment; a reply that only quotes an earlier message, and whose own text, subject line and attachments lack the word, is not counted. (4) A message held only as a quotation inside another message is counted only when it is itself a message among those four persons. (5) Some documents that touch the exchange are left out of the table for other reasons, among them every document on the lists of documents that this repository keeps out of its tables; the count is a floor, which is why it is printed with "at least". Every message counted was read on the image of its page.

Every quotation in `deception_post.txt`, with its document, page and the sha256 of the page image it was read on, is a row of `tables/deception_post_excerpts.tsv` or of the excerpts of a card of this entry.

The first count of messages in `deception_post.txt` is the number of rows of `tables/deception_messages.tsv`; each row is one message, with the day it is dated, who wrote it and where the word stands in it.

Every number written in figures in `deception_post.txt` is a row of `tables/deception_post_numbers.tsv`, in order; each count there is recounted from `tables/deception_messages.tsv` or `tables/counts.tsv`; a source `rows:COLUMN=VALUE` is the rows of `tables/deception_messages.tsv` whose COLUMN is exactly VALUE; a count of rows is printed with "at least" before it where the post first prints it.

Every number of `tables/deception_panel.tsv` is recounted from `tables/deception_messages.tsv` by month and by writer; the bytes of `deception_panel.png` are those the build was given, and the figures inside the picture are not read by it.

No document of `tables/deception_messages.tsv` or `tables/deception_post_excerpts.tsv` is on the lists of documents flagged for a victim, a minor or explicit content, or held back for a faulty text, that the post was built against (3 lists).

| Document | Page | Data set |
|---|---:|---|
| EFTA02572172 | 1 | DataSet11 |
| EFTA01962257 | 1 | DataSet10 |
| EFTA00969900 | 1 | DataSet9 |
| EFTA01943437 | 1 | DataSet10 |
| EFTA01945365 | 1 | DataSet10 |
| EFTA01941718 | 1 | DataSet10 |
| EFTA01931257 | 1 | DataSet10 |

<!-- end post: deception -->

<!-- post: zuckerberg_introduction -->
<!-- post form: 2 -->
## A further post: zuckerberg introduction

![Picture 1 of the further post on Reid Hoffman: zuckerberg introduction](zuckerberg_introduction_picture_1.png)

![Picture 2 of the further post on Reid Hoffman: zuckerberg introduction](zuckerberg_introduction_picture_2.png)

![Picture 3 of the further post on Reid Hoffman: zuckerberg introduction](zuckerberg_introduction_picture_3.png)

![Picture 4 of the further post on Reid Hoffman: zuckerberg introduction](zuckerberg_introduction_picture_4.png)

- `zuckerberg_introduction_post.txt`: the text written for this post.
- `zuckerberg_introduction_picture_1.png`: picture 1 of this post; `zuckerberg_introduction_picture_1.txt` says what it shows.
- `zuckerberg_introduction_picture_2.png`: picture 2 of this post; `zuckerberg_introduction_picture_2.txt` says what it shows.
- `zuckerberg_introduction_picture_3.png`: picture 3 of this post; `zuckerberg_introduction_picture_3.txt` says what it shows.
- `zuckerberg_introduction_picture_4.png`: picture 4 of this post; `zuckerberg_introduction_picture_4.txt` says what it shows.
- `tables/zuckerberg_introduction_messages.tsv`: one row a message; 7 rows: `row`, `date_as_printed`, `day`, `from`, `to`, `document`, `page`, `dataset`, `page_image_sha256`, `writer`, `name_form`.
- `tables/zuckerberg_introduction_post_excerpts.tsv`: one row a quotation of the text or of a picture (`used_in` says which): its document, page, data set and words, the sha256 of the page image it was read on, and how the page ties the names.
- `tables/zuckerberg_introduction_post_numbers.tsv`: every number written in figures in `zuckerberg_introduction_post.txt`, in order, and what it is; a count names where it is recounted from.
- `tables/zuckerberg_introduction_picture_numbers.tsv`: the counts printed in figures in the pictures, and where each is recounted from.
- `tables/zuckerberg_introduction_rule.txt`: the rule of the count.

The rule of the count of the post `zuckerberg_introduction`, as `tables/zuckerberg_introduction_rule.txt` has it:

> A message is counted when it is one sent message between Reid Hoffman and Jeffrey Epstein, with both of them on its From and To lines, dated by its own top header from July 25 to Aug. 11, 2015, and when its writer's own words, not an earlier message quoted below them and not its subject line, are about Mark Zuckerberg in one of three forms: the surname or Zuck; Mark Z; or mark, where a page of the same exchange ties that name (the reply that quotes it, or the introduction of Aug. 5). One sent message is counted once, however many documents hold it, and each counted message was read on its page image. The counted messages run from July 26 to Aug. 11, 2015. The message of Aug. 5 in which an assistant to Epstein writes to Mark Zuckerberg's address is not counted: neither Hoffman nor Epstein stands on its From and To lines. Nor are Epstein's messages of those days to Joi Ito or to an assistant, which have Hoffman on neither line.

Each count in figures of the post `zuckerberg_introduction`, and where it is recounted from:

- 333 in `zuckerberg_introduction_post.txt`: the number of the row `C_DAYS` of `tables/counts.tsv` (The number of distinct days, from July 11, 2013 to March 4, 2019, on which the messages with Reid Hoffman as sender or recipient are dated. A day is the day a document's own top header prints).
- 7 in `zuckerberg_introduction_post.txt` and picture 1: the number of rows of `tables/zuckerberg_introduction_messages.tsv`.
- 3 in `zuckerberg_introduction_post.txt` and picture 1, of those 7: the number of rows of `tables/zuckerberg_introduction_messages.tsv` whose `writer` is `Hoffman`.
- 4 in `zuckerberg_introduction_post.txt`, of those 7: the number of rows of `tables/zuckerberg_introduction_messages.tsv` whose `writer` is `Epstein`.
- 3 in picture 1, of those 7: the number of rows of `tables/zuckerberg_introduction_messages.tsv` whose `name_form` is `surname or Zuck`.
- 2 in picture 1, of those 7: the number of rows of `tables/zuckerberg_introduction_messages.tsv` whose `name_form` is `Mark Z`.
- 2 in picture 1, of those 7: the number of rows of `tables/zuckerberg_introduction_messages.tsv` whose `name_form` is `mark`.

Every quotation in `zuckerberg_introduction_post.txt`, with its document, page and the sha256 of the page image it was read on, is a row of `tables/zuckerberg_introduction_post_excerpts.tsv` whose `used_in` names `text`.

Every number written in figures in `zuckerberg_introduction_post.txt` is a row of `tables/zuckerberg_introduction_post_numbers.tsv`, in order; each count there was recounted from the file its source names, and a count of rows of a table, or of the days of documents, has "at least" before it where the text first prints it; a part, a share of such a count printed before it with "at least" (its line above says "of those"), is recounted the same way and has no "at least" before it.

Every number of `tables/zuckerberg_introduction_picture_numbers.tsv` was recounted from the file its source names. The figures inside a picture are not read by the program that builds this entry: that the table holds the counts the pictures print is a statement made by hand, and its bytes were approved before the build.

No document of the tables of the post `zuckerberg_introduction` is on the lists of documents flagged for a victim, a minor or explicit content, or held back for a faulty text, that the post was built against (3 lists).

| Document | Page | Data set |
|---|---:|---|
| EFTA00850438 | 1 | DataSet9 |
| EFTA02493008 | 1 | DataSet11 |
| EFTA00850338 | 1 | DataSet9 |
| EFTA00344566 | 1 | DataSet9 |
| EFTA02493011 | 1 | DataSet11 |
| EFTA02074070 | 1 | DataSet10 |
| EFTA00691059 | 1 | DataSet9 |
| EFTA00849572 | 1 | DataSet9 |
| EFTA00849464 | 1 | DataSet9 |
| EFTA00849467 | 1 | DataSet9 |
| EFTA02493506 | 1 | DataSet11 |
| EFTA01789503 | 1 | DataSet10 |
| EFTA00848939 | 1 | DataSet9 |

<!-- end post: zuckerberg_introduction -->
