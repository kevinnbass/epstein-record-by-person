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

<!-- post: money_homework -->
<!-- post form: 2; table -->
## A further post: money homework

![Picture 1 of the further post on Reid Hoffman: money homework](money_homework_picture_1.png)

![Picture 2 of the further post on Reid Hoffman: money homework](money_homework_picture_2.png)

![Picture 3 of the further post on Reid Hoffman: money homework](money_homework_picture_3.png)

**A fourth card, two of the lists side by side:**

![Jeffrey Epstein gave Reid Hoffman homework](CARD_homework.png)

[That card in words](CARD_homework__ALT.txt).

- `money_homework_post.txt`: the text written for this post.
- `money_homework_picture_1.png`: picture 1 of this post; `money_homework_picture_1.txt` says what it shows.
- `money_homework_picture_2.png`: picture 2 of this post; `money_homework_picture_2.txt` says what it shows.
- `money_homework_picture_3.png`: picture 3 of this post; `money_homework_picture_3.txt` says what it shows.
- `tables/money_homework_table.tsv`: the table of the post's documents (below); 48 rows: `document`, `day`, `from`, `how_it_entered`.
- `tables/money_homework_table_columns.tsv`: what each column of `tables/money_homework_table.tsv` means.
- `tables/money_homework_post_excerpts.tsv`: one row a quotation of the text or of a picture (`used_in` says which): its document, page, data set and words, the sha256 of the page image it was read on, and how the page ties the names.
- `tables/money_homework_post_numbers.tsv`: every number written in figures in `money_homework_post.txt`, in order, and what it is; a count names where it is recounted from.
- `tables/money_homework_picture_numbers.tsv`: the counts printed in figures in the pictures, and where each is recounted from.
- `tables/money_homework_rule.txt`: the rule of the count.

The rule of the count of the post `money_homework`, as `tables/money_homework_rule.txt` has it:

> What is counted here is messages between Reid Hoffman and Jeffrey Epstein about taxes, trusts, giving or planes. One message is one sent message: the message at the top of a document of the published Reid Hoffman entry, counted as a message to or from Hoffman only when that top message prints him on an address line (From, To, Cc or Bcc), less the documents set aside from publication. Its own header must print Hoffman and Epstein as sender and recipient, with no one else on the From, To or Cc line; where copies of one message differ, the copy that prints the most addressees decides. A message is counted on the day its own header prints, exactly as printed, with no conversion of time zones, and never on the day of an earlier message quoted below it. It is counted when its subject line or its own words (the text above the first quoted message) hold one of these words or forms: tax (any word that begins with tax, but not taxi), trustee or trustees, trust names, trust details, blind trust, holder trust, "it was a trust", estate planning, estate tax, donor advised, DAF, CRT, pour over will, installment sale, assignment of income, private foundation, foundation, philanthropy and its forms, charity, charities, charitable, plane, airplane, aircraft, Gulfstream, G5, G550, Global 5000, jet, dual-class, shareholder vote, stock split, "hold your stock"; or, when its own words hold none of them, when the message it answers holds one. Two limits apply: a message whose own words turn to another matter does not come in through the mail it quotes, and a listed word that speaks of a company's own business (a split of its shares, its valuation), or names a foundation only in passing, does not bring a message in. The words dual-class and shareholder vote bring in Hoffman's message of Aug. 25, 2016, which speaks of what could be done before the vote. Also not counted: mailings to many people (a newsletter, a book announcement, a save-the-date), travel bookings and the messages about one trip of September to December 2014 that hold plane words only, a message in which "plane" is a term of geometry and the two replies to it, and a message in which the word is one item in a long list of topics on another subject. Messages kept for a later chapter of this series are not counted. Copies of one message are counted once: same sender, days no more than one apart, and the same or nearly the same words. The words were searched in the machine-read text of the files, so each figure is a floor: "at least".

The table of the post `money_homework`, `tables/money_homework_table.tsv`:

- What one row is: one message sent by Reid Hoffman or Jeffrey Epstein to the other and no one else, about taxes, trusts, giving or planes by the rule above
- How the rows were made: from each document's text in the public dataset by the rule above, copies of one message counted once; 14 of the 48 were also read on the page image
- `document`: the number in the public dataset of one file that holds the message; other files may hold copies of it
- `day`: the day the message's own header prints, as printed
- `from`: who wrote the message, by surname in capitals
- `how_it_entered`: whether the words on taxes, trusts, giving or planes stand in the message's own words or in the message it answers

`tables/money_homework_table.tsv` is the statement of those who made it, not a reading by the program that builds this entry: its bytes were approved before the build, and that program recounts from its rows every count of the post that names it, and does not read the documents.

Each count in figures of the post `money_homework`, each date of `tables/money_homework_picture_numbers.tsv`, and where it is recounted from:

- 31 in `money_homework_post.txt` and picture 1: the number of different days (`day`) of the rows of `tables/money_homework_table.tsv`.
- 48 in `money_homework_post.txt` and picture 1: the number of rows of `tables/money_homework_table.tsv`.
- 39 in `money_homework_post.txt` and picture 1, of those 48: the number of rows of `tables/money_homework_table.tsv` whose `from` is `EPSTEIN`.
- 9 in `money_homework_post.txt`, of those 48: the number of rows of `tables/money_homework_table.tsv` whose `from` is `HOFFMAN`.
- 8 in `money_homework_post.txt`, of those 31: the number of different days (`day`) of the rows of `tables/money_homework_table.tsv` whose `from` is `HOFFMAN`.
- 333 in `money_homework_post.txt`: the number of the row `C_DAYS` of `tables/counts.tsv` (The number of distinct days, from July 11, 2013 to March 4, 2019, on which the messages with Reid Hoffman as sender or recipient are dated. A day is the day a document's own top header prints).
- 2013-10-13 in picture 1: the first day (`day`) of the rows of `tables/money_homework_table.tsv`.
- 2017-01-27 in picture 1: the last day (`day`) of the rows of `tables/money_homework_table.tsv`.
- 4 in picture 1, of those 48: the number of rows of `tables/money_homework_table.tsv` whose `day` is in 2013.
- 3 in picture 1, of those 48: the number of rows of `tables/money_homework_table.tsv` whose `day` is in 2013 and whose `from` is `EPSTEIN`.
- 1 in picture 1, of those 48: the number of rows of `tables/money_homework_table.tsv` whose `day` is in 2013 and whose `from` is `HOFFMAN`.
- 2 in picture 1, of those 48: the number of rows of `tables/money_homework_table.tsv` whose `day` is in 2014.
- 2 in picture 1, of those 48: the number of rows of `tables/money_homework_table.tsv` whose `day` is in 2014 and whose `from` is `EPSTEIN`.
- 25 in picture 1, of those 48: the number of rows of `tables/money_homework_table.tsv` whose `day` is in 2015.
- 19 in picture 1, of those 48: the number of rows of `tables/money_homework_table.tsv` whose `day` is in 2015 and whose `from` is `EPSTEIN`.
- 6 in picture 1, of those 48: the number of rows of `tables/money_homework_table.tsv` whose `day` is in 2015 and whose `from` is `HOFFMAN`.
- 16 in picture 1, of those 48: the number of rows of `tables/money_homework_table.tsv` whose `day` is in 2016.
- 14 in picture 1, of those 48: the number of rows of `tables/money_homework_table.tsv` whose `day` is in 2016 and whose `from` is `EPSTEIN`.
- 2 in picture 1, of those 48: the number of rows of `tables/money_homework_table.tsv` whose `day` is in 2016 and whose `from` is `HOFFMAN`.
- 1 in picture 1, of those 48: the number of rows of `tables/money_homework_table.tsv` whose `day` is in 2017.
- 1 in picture 1, of those 48: the number of rows of `tables/money_homework_table.tsv` whose `day` is in 2017 and whose `from` is `EPSTEIN`.

Every quotation in `money_homework_post.txt`, with its document, page and the sha256 of the page image it was read on, is a row of `tables/money_homework_post_excerpts.tsv` whose `used_in` names `text`.

Every number written in figures in `money_homework_post.txt` is a row of `tables/money_homework_post_numbers.tsv`, in order; each count there was recounted from the file its source names. A count recounted from the rows of a table of documents or of messages, or from the days of the documents of such a table, or a count of `tables/counts.tsv` that the text gives as a number of days, has "at least" before it where the text first prints it; a part, a share of such a count printed before it with "at least" (its line above says "of those"), is recounted the same way and has no "at least" before it. A count taken from `tables/counts.tsv` is the number of its row there, and that row says what it counts.

Every number of `tables/money_homework_picture_numbers.tsv` was recounted from the file its source names. The figures inside a picture are not read by the program that builds this entry: that the table holds the counts the pictures print is a statement made by hand, and its bytes were approved before the build.

No document of the tables of the post `money_homework` is on the lists of documents flagged for a victim, a minor or explicit content, or held back for a faulty text, that the post was built against (3 lists).

The pages of the rows of `tables/money_homework_post_excerpts.tsv`:

| Document | Page | Data set |
|---|---:|---|
| EFTA00979879 | 1 | DataSet9 |
| EFTA00979884 | 1 | DataSet9 |
| EFTA00849488 | 1 | DataSet9 |
| EFTA00670575 | 1 | DataSet9 |
| EFTA00825773 | 1 | DataSet9 |
| EFTA00825775 | 1 | DataSet9 |
| EFTA02460635 | 1 | DataSet11 |
| EFTA00823366 | 1 | DataSet9 |
| EFTA00820371 | 1 | DataSet9 |
| EFTA01783709 | 1 | DataSet10 |
| EFTA01055617 | 1 | DataSet9 |

<!-- end post: money_homework -->

<!-- post: after_2015 -->
<!-- post form: 2; table -->
## A further post: after 2015

![Picture 1 of the further post on Reid Hoffman: after 2015](after_2015_picture_1.png)

![Picture 2 of the further post on Reid Hoffman: after 2015](after_2015_picture_2.png)

![Picture 3 of the further post on Reid Hoffman: after 2015](after_2015_picture_3.png)

- `after_2015_post.txt`: the text written for this post.
- `after_2015_picture_1.png`: picture 1 of this post; `after_2015_picture_1.txt` says what it shows.
- `after_2015_picture_2.png`: picture 2 of this post; `after_2015_picture_2.txt` says what it shows.
- `after_2015_picture_3.png`: picture 3 of this post; `after_2015_picture_3.txt` says what it shows.
- `tables/after_2015_table.tsv`: the table of the post's documents (below); 399 rows: `document`, `day`, `writer`.
- `tables/after_2015_table_columns.tsv`: what each column of `tables/after_2015_table.tsv` means.
- `tables/after_2015_post_excerpts.tsv`: one row a quotation of the text or of a picture (`used_in` says which): its document, page, data set and words, the sha256 of the page image it was read on, and how the page ties the names.
- `tables/after_2015_post_numbers.tsv`: every number written in figures in `after_2015_post.txt`, in order, and what it is; a count names where it is recounted from.
- `tables/after_2015_picture_numbers.tsv`: the counts printed in figures in the pictures, and where each is recounted from.
- `tables/after_2015_rule.txt`: the rule of the count.

The rule of the count of the post `after_2015`, as `tables/after_2015_rule.txt` has it:

> One document is one row of this entry's table of documents whose column message_to_from_both_counts is yes (the document's top message prints him on an address line: From, To, Cc or Bcc) and whose message_day is Jan. 1, 2016 or later. The day of a document is the day its own top header prints, as printed; a date that stands lower in the text, in a message it quotes, is not its day. The count is of documents: copies of one message in two files are not joined, so one message may count more than once. Days are the different values of message_day, each counted once. The writer of a document is the name on the From line of its top message: Reid Hoffman, Jeffrey Epstein, or other, which also takes a From line that could not be read. Two of the messages quoted, both of May 14, 2018, are not among the documents counted, because the table of documents has them as messages between others. The number of documents and the number of days are floors.

The table of the post `after_2015`, `tables/after_2015_table.tsv`:

- What one row is: one document counted by the rule above, a document whose top message prints him on an address line (From, To, Cc or Bcc) and whose own top header the entry's table of documents dates Jan. 1, 2016 or later
- How the rows were made: the documents and days from the entry's table of documents (the day its own top header prints); the writer from the From line of the top message in the public text, read by two separate programs that agree on every document; 10 of the 399 were also read on the page image
- `document`: the document's number in the public dataset
- `day`: the day the entry's table of documents gives for the document's message (its column message_day)
- `writer`: who wrote the document's top message by its From line: HOFFMAN for Reid Hoffman, EPSTEIN for Jeffrey Epstein or his address, OTHER for another writer or a From line that was not read

`tables/after_2015_table.tsv` is the statement of those who made it, not a reading by the program that builds this entry: its bytes were approved before the build, and that program recounts from its rows every count of the post that names it, and does not read the documents.

Each count in figures of the post `after_2015`, each date of `tables/after_2015_picture_numbers.tsv`, and where it is recounted from:

- 116 in `after_2015_post.txt` and picture 1: the number of different days (`message_day`) of the rows of `tables/documents.tsv` whose `message_to_from_both_counts` is `yes` and whose `message_day` is 2016-01-01 or later.
- 399 in `after_2015_post.txt` and picture 1: the number of rows of `tables/documents.tsv` whose `message_to_from_both_counts` is `yes` and whose `message_day` is 2016-01-01 or later.
- 333 in `after_2015_post.txt`: the number of the row `C_DAYS` of `tables/counts.tsv` (The number of distinct days, from July 11, 2013 to March 4, 2019, on which the messages with Reid Hoffman as sender or recipient are dated. A day is the day a document's own top header prints).
- 73 in picture 1, of those 116: the number of different days (`message_day`) of the rows of `tables/documents.tsv` whose `message_to_from_both_counts` is `yes` and whose `message_day` is 2016-01-01 or later and whose `message_year` is `2016`.
- 18 in picture 1, of those 116: the number of different days (`message_day`) of the rows of `tables/documents.tsv` whose `message_to_from_both_counts` is `yes` and whose `message_day` is 2016-01-01 or later and whose `message_year` is `2017`.
- 23 in picture 1, of those 116: the number of different days (`message_day`) of the rows of `tables/documents.tsv` whose `message_to_from_both_counts` is `yes` and whose `message_day` is 2016-01-01 or later and whose `message_year` is `2018`.
- 2 in picture 1, of those 116: the number of different days (`message_day`) of the rows of `tables/documents.tsv` whose `message_to_from_both_counts` is `yes` and whose `message_day` is 2016-01-01 or later and whose `message_year` is `2019`.
- 399 in picture 1: the number of rows of `tables/after_2015_table.tsv`.
- 134 in picture 1, of those 399: the number of rows of `tables/after_2015_table.tsv` whose `writer` is `HOFFMAN`.
- 231 in picture 1, of those 399: the number of rows of `tables/after_2015_table.tsv` whose `writer` is `EPSTEIN`.
- 34 in picture 1, of those 399: the number of rows of `tables/after_2015_table.tsv` whose `writer` is `OTHER`.
- April 9, 2016 in picture 2: the date of row 1 of `tables/after_2015_post_excerpts.tsv`.
- 2017 in picture 3: the date of row 4 of `tables/after_2015_post_excerpts.tsv`.
- 2019 in picture 3: the date of row 7 of `tables/after_2015_post_excerpts.tsv`.

Every quotation in `after_2015_post.txt`, with its document, page and the sha256 of the page image it was read on, is a row of `tables/after_2015_post_excerpts.tsv` whose `used_in` names `text`.

Every number written in figures in `after_2015_post.txt` is a row of `tables/after_2015_post_numbers.tsv`, in order; each count there was recounted from the file its source names. A count recounted from the rows of a table of documents or of messages, or from the days of the documents of such a table, or a count of `tables/counts.tsv` that the text gives as a number of days, has "at least" before it where the text first prints it. A count taken from `tables/counts.tsv` is the number of its row there, and that row says what it counts.

Every number of `tables/after_2015_picture_numbers.tsv` was recounted from the file its source names. The figures inside a picture are not read by the program that builds this entry: that the table holds the counts the pictures print is a statement made by hand, and its bytes were approved before the build.

No document of the tables of the post `after_2015` is on the lists of documents flagged for a victim, a minor or explicit content, or held back for a faulty text, that the post was built against (3 lists).

The pages of the rows of `tables/after_2015_post_excerpts.tsv`:

| Document | Page | Data set |
|---|---:|---|
| EFTA01186695 | 1 | DataSet9 |
| EFTA00326134 | 1 | DataSet9 |
| EFTA02646647 | 1 | DataSet11 |
| EFTA02661852 | 1 | DataSet11 |
| EFTA02663427 | 1 | DataSet11 |
| EFTA01029072 | 1 | DataSet9 |

<!-- end post: after_2015 -->

<!-- post: direct_messages -->
<!-- post form: 2; table -->
## A further post: direct messages

![Picture 1 of the further post on Reid Hoffman: direct messages](direct_messages_picture_1.png)

![Picture 2 of the further post on Reid Hoffman: direct messages](direct_messages_picture_2.png)

![Picture 3 of the further post on Reid Hoffman: direct messages](direct_messages_picture_3.png)

- `direct_messages_post.txt`: the text written for this post.
- `direct_messages_picture_1.png`: picture 1 of this post; `direct_messages_picture_1.txt` says what it shows.
- `direct_messages_picture_2.png`: picture 2 of this post; `direct_messages_picture_2.txt` says what it shows.
- `direct_messages_picture_3.png`: picture 3 of this post; `direct_messages_picture_3.txt` says what it shows.
- `tables/direct_messages_table.tsv`: the table of the post's documents (below); 1,314 rows: `document`, `day`, `dataset`, `message_to_or_from_him`, `copy_group`, `from`, `side_of_this_document`, `side_of_the_message`, `counted_document`, `in_the_wider_figure`, `how_it_entered`.
- `tables/direct_messages_table_columns.tsv`: what each column of `tables/direct_messages_table.tsv` means.
- `tables/direct_messages_post_excerpts.tsv`: one row a quotation of the text or of a picture (`used_in` says which): its document, page, data set and words, the sha256 of the page image it was read on, and how the page ties the names.
- `tables/direct_messages_post_numbers.tsv`: every number written in figures in `direct_messages_post.txt`, in order, and what it is; a count names where it is recounted from.
- `tables/direct_messages_picture_numbers.tsv`: the counts printed in figures in the pictures, and where each is recounted from.
- `tables/direct_messages_rule.txt`: the rule of the count.

The rule of the count of the post `direct_messages`, as `tables/direct_messages_rule.txt` has it:

> The set is the documents of the Reid Hoffman entry's documents table, less the documents the entry keeps out. A document is a message to or from Reid Hoffman when its top message prints him on an address line (From, To, Cc or Bcc), and every document counted here is one. Of each document only the top message is read, from the public text, in every layout; a label owns every line under it, so a second name on its own line under To is an addressee. A message is between the two when Reid Hoffman is its sender and Jeffrey Epstein stands on To, Cc or Bcc, or Epstein is its sender and Hoffman stands there, in any spelling of the name the header prints; a From line printed empty counts for neither. Its side is "Ito on a line" when any form of Joi Ito's name or address (joi, joichi, ito) is printed on From, To, Cc or Bcc; "cannot tell" when an address on one of those lines is wholly under a redaction bar or a name stands loose in the header under no label; otherwise "Ito on no line". Copies of one message are joined (same sender, same opening words, printed times within one minute, a whole-hour zone shift allowed), and the message takes the strictest side of any copy. The count takes a message on the side "Ito on no line" only when it has a copy in DataSet9, whose text marks every redaction bar, standing on that side by itself; the text of the other data sets drops bars without a mark. Documents whose own words concern a matter this entry does not yet cover are left out of the table and of every count. A message's day is the day its own top header prints, as printed; where two copies of one message print two days, the figure is the number of days that holds whichever copy is taken. Days are counted, and the documents that hold those messages (the DataSet9 copies). No number of messages is printed. In the table, counted_document is yes for exactly the documents counted, the column day gives each document's day, and message_to_or_from_him says whether its top message prints him on an address line.

The table of the post `direct_messages`, `tables/direct_messages_table.tsv`:

- What one row is: one document of this entry's table of documents whose top message was read by the rule above; the column message_to_or_from_him says whether that message prints him on an address line
- How the rows were made: from the header of the top message in each document's text in the public dataset, read by two programs that agree on every document; 11 of the 1,314 rows, 4 of them among the 428 counted, were also read on the page image
- `document`: the document's number in the public dataset
- `day`: the day the header of the document's own top message prints, as printed there (the corrected day of this entry's table of documents)
- `dataset`: the data set of the public release that holds the document
- `message_to_or_from_him`: yes when the document's top message prints him on an address line (From, To, Cc or Bcc), as this entry's table of documents has it; no when it names him elsewhere
- `copy_group`: a label shared by the documents that hold one and the same message
- `from`: who sent the top message, as its header prints the name; a bracket stands for a name not printed or not one of the three men
- `side_of_this_document`: whether this document's header prints Joi Ito on From, To, Cc or Bcc (ito_on_a_line), prints him on none (ito_on_no_line), cannot show it (cannot_tell), or holds no message between Hoffman and Epstein (not_pair)
- `side_of_the_message`: the same, for the message as a whole: the strictest side among all its copies
- `counted_document`: yes for exactly the documents counted: the DataSet9 copy of a message between the two men with Ito on no address line
- `in_the_wider_figure`: yes when the message is between the two men with Ito on no address line of any copy, whichever data set holds it
- `how_it_entered`: in plain words, why the document has its side

`tables/direct_messages_table.tsv` is the statement of those who made it, not a reading by the program that builds this entry: its bytes were approved before the build, and that program recounts from its rows every count of the post that names it, and does not read the documents.

113 rows of `tables/direct_messages_table.tsv` give a day to a document to which `tables/documents.tsv` gives none (its `message_day` is empty); the column `day` says which day it gives.

Each count in figures of the post `direct_messages`, each date of `tables/direct_messages_picture_numbers.tsv`, and where it is recounted from:

- 233 in `direct_messages_post.txt` and picture 1: the number of different days (`day`) of the rows of `tables/direct_messages_table.tsv` whose `counted_document` is `yes`.
- 428 in `direct_messages_post.txt` and picture 1: the number of rows of `tables/direct_messages_table.tsv` whose `counted_document` is `yes`.
- 81 in `direct_messages_post.txt` and picture 1: the number of different days (`day`) of the rows of `tables/direct_messages_table.tsv` whose `counted_document` is `yes` and whose `from` is `Reid Hoffman`.
- 333 in `direct_messages_post.txt`: the number of the row `C_DAYS` of `tables/counts.tsv` (The number of distinct days, from July 11, 2013 to March 4, 2019, on which the messages with Reid Hoffman as sender or recipient are dated. A day is the day a document's own top header prints).
- 2013 in picture 1: the first day (`day`) of the rows of `tables/direct_messages_table.tsv` whose `counted_document` is `yes`.
- 2019 in picture 1: the last day (`day`) of the rows of `tables/direct_messages_table.tsv` whose `counted_document` is `yes`.
- 32 in picture 1, of those 233: the number of different days (`day`) of the rows of `tables/direct_messages_table.tsv` whose `counted_document` is `yes` and whose `day` is in 2013.
- 9 in picture 1, of those 81: the number of different days (`day`) of the rows of `tables/direct_messages_table.tsv` whose `counted_document` is `yes` and whose `from` is `Reid Hoffman` and whose `day` is in 2013.
- 55 in picture 1, of those 233: the number of different days (`day`) of the rows of `tables/direct_messages_table.tsv` whose `counted_document` is `yes` and whose `day` is in 2014.
- 14 in picture 1, of those 81: the number of different days (`day`) of the rows of `tables/direct_messages_table.tsv` whose `counted_document` is `yes` and whose `from` is `Reid Hoffman` and whose `day` is in 2014.
- 47 in picture 1, of those 233: the number of different days (`day`) of the rows of `tables/direct_messages_table.tsv` whose `counted_document` is `yes` and whose `day` is in 2015.
- 22 in picture 1, of those 81: the number of different days (`day`) of the rows of `tables/direct_messages_table.tsv` whose `counted_document` is `yes` and whose `from` is `Reid Hoffman` and whose `day` is in 2015.
- 61 in picture 1, of those 233: the number of different days (`day`) of the rows of `tables/direct_messages_table.tsv` whose `counted_document` is `yes` and whose `day` is in 2016.
- 24 in picture 1, of those 81: the number of different days (`day`) of the rows of `tables/direct_messages_table.tsv` whose `counted_document` is `yes` and whose `from` is `Reid Hoffman` and whose `day` is in 2016.
- 16 in picture 1, of those 233: the number of different days (`day`) of the rows of `tables/direct_messages_table.tsv` whose `counted_document` is `yes` and whose `day` is in 2017.
- 3 in picture 1, of those 81: the number of different days (`day`) of the rows of `tables/direct_messages_table.tsv` whose `counted_document` is `yes` and whose `from` is `Reid Hoffman` and whose `day` is in 2017.
- 20 in picture 1, of those 233: the number of different days (`day`) of the rows of `tables/direct_messages_table.tsv` whose `counted_document` is `yes` and whose `day` is in 2018.
- 8 in picture 1, of those 81: the number of different days (`day`) of the rows of `tables/direct_messages_table.tsv` whose `counted_document` is `yes` and whose `from` is `Reid Hoffman` and whose `day` is in 2018.
- 2 in picture 1, of those 233: the number of different days (`day`) of the rows of `tables/direct_messages_table.tsv` whose `counted_document` is `yes` and whose `day` is in 2019.
- 1 in picture 1, of those 81: the number of different days (`day`) of the rows of `tables/direct_messages_table.tsv` whose `counted_document` is `yes` and whose `from` is `Reid Hoffman` and whose `day` is in 2019.
- 47 in picture 1: the number of different days (`day`) of the rows of `tables/direct_messages_table.tsv` whose `side_of_the_message` is `ito_on_a_line`.
- 13 in picture 1, of those 47: the number of different days (`day`) of the rows of `tables/direct_messages_table.tsv` whose `side_of_the_message` is `ito_on_a_line` and whose `day` is in 2013.
- 19 in picture 1, of those 47: the number of different days (`day`) of the rows of `tables/direct_messages_table.tsv` whose `side_of_the_message` is `ito_on_a_line` and whose `day` is in 2014.
- 6 in picture 1, of those 47: the number of different days (`day`) of the rows of `tables/direct_messages_table.tsv` whose `side_of_the_message` is `ito_on_a_line` and whose `day` is in 2015.
- 5 in picture 1, of those 47: the number of different days (`day`) of the rows of `tables/direct_messages_table.tsv` whose `side_of_the_message` is `ito_on_a_line` and whose `day` is in 2016.
- 3 in picture 1, of those 47: the number of different days (`day`) of the rows of `tables/direct_messages_table.tsv` whose `side_of_the_message` is `ito_on_a_line` and whose `day` is in 2017.
- 1 in picture 1, of those 47: the number of different days (`day`) of the rows of `tables/direct_messages_table.tsv` whose `side_of_the_message` is `ito_on_a_line` and whose `day` is in 2018.
- 0 in picture 1, of those 47: the number of different days (`day`) of the rows of `tables/direct_messages_table.tsv` whose `side_of_the_message` is `ito_on_a_line` and whose `day` is in 2019.
- 2013-09-12 in picture 2: the date of row 1 of `tables/direct_messages_post_excerpts.tsv`.
- 2014-03-23 in picture 2: the date of row 2 of `tables/direct_messages_post_excerpts.tsv`.
- 2014-03-23 in picture 3: the date of row 3 of `tables/direct_messages_post_excerpts.tsv`.
- 2014-03-24 in picture 3: the date of row 4 of `tables/direct_messages_post_excerpts.tsv`.
- 2016-06-04 in picture 3: the date of row 8 of `tables/direct_messages_post_excerpts.tsv`.

Every quotation in `direct_messages_post.txt`, with its document, page and the sha256 of the page image it was read on, is a row of `tables/direct_messages_post_excerpts.tsv` whose `used_in` names `text`.

Every number written in figures in `direct_messages_post.txt` is a row of `tables/direct_messages_post_numbers.tsv`, in order; each count there was recounted from the file its source names. A count recounted from the rows of a table of documents or of messages, or from the days of the documents of such a table, or a count of `tables/counts.tsv` that the text gives as a number of days, has "at least" before it where the text first prints it. A count taken from `tables/counts.tsv` is the number of its row there, and that row says what it counts.

Every number of `tables/direct_messages_picture_numbers.tsv` was recounted from the file its source names. The figures inside a picture are not read by the program that builds this entry: that the table holds the counts the pictures print is a statement made by hand, and its bytes were approved before the build.

No document of the tables of the post `direct_messages` is on the lists of documents flagged for a victim, a minor or explicit content, or held back for a faulty text, that the post was built against (3 lists).

The pages of the rows of `tables/direct_messages_post_excerpts.tsv`:

| Document | Page | Data set |
|---|---:|---|
| EFTA01955616 | 1 | DataSet10 |
| EFTA01930770 | 1 | DataSet10 |
| EFTA01933518 | 1 | DataSet10 |
| EFTA02590752 | 1 | DataSet11 |
| EFTA01747292 | 1 | DataSet10 |
| EFTA00826209 | 1 | DataSet9 |

<!-- end post: direct_messages -->

<!-- post: first_six_months -->
<!-- post form: 2; table -->
## A further post: first six months

![Picture 1 of the further post on Reid Hoffman: first six months](first_six_months_picture_1.png)

![Picture 2 of the further post on Reid Hoffman: first six months](first_six_months_picture_2.png)

![Picture 3 of the further post on Reid Hoffman: first six months](first_six_months_picture_3.png)

![Picture 4 of the further post on Reid Hoffman: first six months](first_six_months_picture_4.png)

- `first_six_months_post.txt`: the text written for this post.
- `first_six_months_picture_1.png`: picture 1 of this post; `first_six_months_picture_1.txt` says what it shows.
- `first_six_months_picture_2.png`: picture 2 of this post; `first_six_months_picture_2.txt` says what it shows.
- `first_six_months_picture_3.png`: picture 3 of this post; `first_six_months_picture_3.txt` says what it shows.
- `first_six_months_picture_4.png`: picture 4 of this post; `first_six_months_picture_4.txt` says what it shows.
- `tables/first_six_months_table.tsv`: the table of the post's documents (below); 15 rows: `document`, `day`, `dataset`, `row_of_the_entry_table`, `writer`, `date_as_printed`, `what_the_row_is`, `panel_row`, `afterwards_fun_or_thanks`, `label_dates_from`.
- `tables/first_six_months_table_columns.tsv`: what each column of `tables/first_six_months_table.tsv` means.
- `tables/first_six_months_post_excerpts.tsv`: one row a quotation of the text or of a picture (`used_in` says which): its document, page, data set and words, the sha256 of the page image it was read on, and how the page ties the names.
- `tables/first_six_months_post_numbers.tsv`: every number written in figures in `first_six_months_post.txt`, in order, and what it is; a count names where it is recounted from.
- `tables/first_six_months_picture_numbers.tsv`: the counts printed in figures in the pictures, and where each is recounted from.
- `tables/first_six_months_rule.txt`: the rule of the count.

The rule of the count of the post `first_six_months`, as `tables/first_six_months_rule.txt` has it:

> A document is counted in the text and in the first picture only when it is a row of this entry's table of documents whose top message prints him on an address line (From, To, Cc or Bcc), with a day from July 1 to Dec. 31, 2013. Its day is the day its own top header prints, as printed; a date that stands lower in the text, in a message it quotes, is not its day. Copies of one message in two files are not joined, so the count is of documents, and the days are the different days among them, each counted once; both numbers are floors. The table of this post has one row for each message drawn in the second picture, the plan written before the day and the message written afterwards, and one row for each page of a scene of the text on the Friday of July 19, 2013; its count is of the rows whose message, written afterwards, says it was fun or thanks for a dinner, one row a message, and the scene pages that are not rows of the entry's table of documents enter no count.

The table of the post `first_six_months`, `tables/first_six_months_table.tsv`:

- What one row is: one message drawn in the second picture, a plan written before the day or a message written afterwards, or one page of a scene of the text on the Friday of July 19, 2013
- How the rows were made: the page images of the documents: the writer and the date as the page prints them, the day the document's own top header prints, and the words drawn; 15 of the 15 were read on the page image
- `document`: the document's number in the public dataset
- `day`: the day the document's own top header prints, as printed; for a document of the entry's table of documents whose top message is to or from him it is that table's message_day
- `dataset`: the data set of the public release that holds the document
- `row_of_the_entry_table`: yes where the document is a row of the entry's table of documents, no where it is a page of a scene that the table does not hold
- `writer`: who wrote the message the row stands for, by the page: Jeffrey Epstein (also where the From line prints jeffrey E. with his address), Reid Hoffman, Joi Ito, or an assistant
- `date_as_printed`: the date and time the page prints for the message the row stands for, which may be a message quoted lower on the page
- `what_the_row_is`: a plan written before the day, a message written afterwards, or a page of a scene of the text; where one document holds both, the row stands for the message written afterwards
- `panel_row`: the label of the row of the second picture under which the message is drawn; empty for a page of a scene that the picture does not draw
- `afterwards_fun_or_thanks`: yes where the message, written afterwards, says it was fun or thanks for a dinner; these are the messages of the count, one row a message
- `label_dates_from`: where the dates of the label of the picture's row come from

`tables/first_six_months_table.tsv` is the statement of those who made it, not a reading by the program that builds this entry: its bytes were approved before the build, and that program recounts from its rows every count of the post that names it, and does not read the documents.

2 rows of `tables/first_six_months_table.tsv` give a day to a document to which `tables/documents.tsv` gives none (its `message_day` is empty); the column `day` says which day it gives.

Each count in figures of the post `first_six_months`, each date of `tables/first_six_months_picture_numbers.tsv`, and where it is recounted from:

- 54 in `first_six_months_post.txt` and picture 1: the number of different days (`message_day`) of the rows of `tables/documents.tsv` whose `message_to_from_both_counts` is `yes` and whose `message_day` is 2013-07-01 or later and whose `message_day` is 2013-12-31 or earlier.
- 188 in `first_six_months_post.txt` and picture 1: the number of rows of `tables/documents.tsv` whose `message_to_from_both_counts` is `yes` and whose `message_day` is 2013-07-01 or later and whose `message_day` is 2013-12-31 or earlier.
- 333 in `first_six_months_post.txt` and picture 1: the number of the row `C_DAYS` of `tables/counts.tsv` (The number of distinct days, from July 11, 2013 to March 4, 2019, on which the messages with Reid Hoffman as sender or recipient are dated. A day is the day a document's own top header prints).
- 2 in picture 1, of those 54: the number of different days (`message_day`) of the rows of `tables/documents.tsv` whose `message_to_from_both_counts` is `yes` and whose `message_day` is 2013-07-01 or later and whose `message_day` is 2013-12-31 or earlier and whose `message_day` is 2013-07-31 or earlier.
- 4 in picture 1, of those 54: the number of different days (`message_day`) of the rows of `tables/documents.tsv` whose `message_to_from_both_counts` is `yes` and whose `message_day` is 2013-07-01 or later and whose `message_day` is 2013-12-31 or earlier and whose `message_day` is 2013-08-01 or later and whose `message_day` is 2013-08-31 or earlier.
- 11 in picture 1, of those 54: the number of different days (`message_day`) of the rows of `tables/documents.tsv` whose `message_to_from_both_counts` is `yes` and whose `message_day` is 2013-07-01 or later and whose `message_day` is 2013-12-31 or earlier and whose `message_day` is 2013-09-01 or later and whose `message_day` is 2013-09-30 or earlier.
- 11 in picture 1, of those 54: the number of different days (`message_day`) of the rows of `tables/documents.tsv` whose `message_to_from_both_counts` is `yes` and whose `message_day` is 2013-07-01 or later and whose `message_day` is 2013-12-31 or earlier and whose `message_day` is 2013-10-01 or later and whose `message_day` is 2013-10-31 or earlier.
- 9 in picture 1, of those 54: the number of different days (`message_day`) of the rows of `tables/documents.tsv` whose `message_to_from_both_counts` is `yes` and whose `message_day` is 2013-07-01 or later and whose `message_day` is 2013-12-31 or earlier and whose `message_day` is 2013-11-01 or later and whose `message_day` is 2013-11-30 or earlier.
- 17 in picture 1, of those 54: the number of different days (`message_day`) of the rows of `tables/documents.tsv` whose `message_to_from_both_counts` is `yes` and whose `message_day` is 2013-07-01 or later and whose `message_day` is 2013-12-31 or earlier and whose `message_day` is 2013-12-01 or later.
- 2013 in picture 1: the first day (`message_day`) of the rows of `tables/documents.tsv` whose `message_to_from_both_counts` is `yes` and whose `message_day` is 2013-07-01 or later and whose `message_day` is 2013-12-31 or earlier.
- 2019 in picture 1: the last day (`message_day`) of the rows of `tables/documents.tsv` whose `message_to_from_both_counts` is `yes`.
- 7 in picture 2: the number of rows of `tables/first_six_months_table.tsv` whose `afterwards_fun_or_thanks` is `yes`.
- 2013 in picture 2: the first day (`day`) of the rows of `tables/first_six_months_table.tsv` whose `afterwards_fun_or_thanks` is `yes`.
- 2016 in picture 2: the last day (`day`) of the rows of `tables/first_six_months_table.tsv` whose `afterwards_fun_or_thanks` is `yes`.
- July 19, 2013 in picture 2: the date of row 2 of `tables/first_six_months_post_excerpts.tsv`.
- 2013 in picture 2: the date of row 10 of `tables/first_six_months_post_excerpts.tsv`.
- March 18, 2014 in picture 2: the date of row 11 of `tables/first_six_months_post_excerpts.tsv`.
- 2014 in picture 2: the date of row 12 of `tables/first_six_months_post_excerpts.tsv`.
- 2014 in picture 2: the date of row 13 of `tables/first_six_months_post_excerpts.tsv`.
- 2015 in picture 2: the date of row 14 of `tables/first_six_months_post_excerpts.tsv`.
- April 9, 2016 in picture 2: the date of row 15 of `tables/first_six_months_post_excerpts.tsv`.
- April 30, 2016 in picture 2: the date of row 16 of `tables/first_six_months_post_excerpts.tsv`.
- 2013 in picture 3: the date of row 8 of `tables/first_six_months_post_excerpts.tsv`.
- December 23, 2013 in picture 3: the date of row 8 of `tables/first_six_months_post_excerpts.tsv`.
- 2013-12-25 in picture 3: the date of row 9 of `tables/first_six_months_post_excerpts.tsv`.
- Dec. 27, 2013 in picture 4: the date of row 6 of `tables/first_six_months_post_excerpts.tsv`.
- 2013-12-28 in picture 4: the date of row 7 of `tables/first_six_months_post_excerpts.tsv`.

Every quotation in `first_six_months_post.txt`, with its document, page and the sha256 of the page image it was read on, is a row of `tables/first_six_months_post_excerpts.tsv` whose `used_in` names `text`.

Every number written in figures in `first_six_months_post.txt` is a row of `tables/first_six_months_post_numbers.tsv`, in order; each count there was recounted from the file its source names. A count recounted from the rows of a table of documents or of messages, or from the days of the documents of such a table, or a count of `tables/counts.tsv` that the text gives as a number of days, has "at least" before it where the text first prints it. A count taken from `tables/counts.tsv` is the number of its row there, and that row says what it counts.

Every number of `tables/first_six_months_picture_numbers.tsv` was recounted from the file its source names. The figures inside a picture are not read by the program that builds this entry: that the table holds the counts the pictures print is a statement made by hand, and its bytes were approved before the build.

No document of the tables of the post `first_six_months` is on the lists of documents flagged for a victim, a minor or explicit content, or held back for a faulty text, that the post was built against (3 lists).

The pages of the rows of `tables/first_six_months_post_excerpts.tsv`:

| Document | Page | Data set |
|---|---:|---|
| EFTA01758113 | 1 | DataSet10 |
| EFTA01966900 | 1 | DataSet10 |
| EFTA00965473 | 1 | DataSet9 |
| EFTA02578807 | 1 | DataSet11 |
| EFTA00377501 | 1 | DataSet9 |
| EFTA01943049 | 1 | DataSet10 |
| EFTA01931550 | 1 | DataSet10 |
| EFTA01933518 | 1 | DataSet10 |
| EFTA01002152 | 1 | DataSet9 |
| EFTA00849572 | 1 | DataSet9 |
| EFTA01186695 | 1 | DataSet9 |
| EFTA00643567 | 1 | DataSet9 |

<!-- end post: first_six_months -->
