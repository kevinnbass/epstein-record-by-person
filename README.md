# What the Epstein files say, person by person

This repository holds two kinds of entries: counts of the whole set of files, and one folder for each person.

## The whole set of files

![Of every 100 dated emails in the Epstein files, 1 is dated up to June 30, 2008 and 99 after it](emails_after_the_conviction/CARD.png)

- [At a page a minute, eight hours a day, every single day, reading the Epstein files takes until the summer of 2042](reading_every_page_would_take_until_2042/) · 2,731,789 pages in the twelve data sets, counted from the lists that come with them. Arithmetic, and the pace is ours.
- [99 of every 100 dated emails in the Epstein files were sent after he was convicted](emails_after_the_conviction/) · All the dated mail in the public text of the files, by day and by year, before and after Jeffrey Epstein's guilty plea of June 30, 2008. In more than 50,000 of the emails the name of the sender or the recipient is blacked out. Many emails stand in several files, so the page gives numbers that hold in every way of counting. A bar does not say who is behind it, and the law allows bars that protect victims. Corrected on December 21, 2026.
- [More than 1,500 emails went out from Jeffrey Epstein's account while he was serving his jail sentence](emails_from_his_account_during_the_jail_term/) · The mail from his Gmail account from July 2008 to July 2009, month by month, beside what the prosecutors and the Sheriff's Office wrote about his work release. "From his account" does not say who typed an email, or where.
- [Jeffrey Epstein's account sent emails on every single Christmas Day from 2009 to 2018](emails_on_every_christmas_day_2009_to_2018/) · The ten days taken from the page on every day. He was a registered sex offender on all ten. No email was read for it, and "from his account" does not say who typed one.
- [For more than nine years after he left jail, not one day passed without an email from Jeffrey Epstein's account](emails_every_day_for_nine_years/) · 3,554 days in a row, July 22, 2009 to April 14, 2019, counted by the day, so copies of an email do not matter. Beside it, what the records say about his registration as a sex offender over the same years. "From his account" does not say who typed an email.
- [The Epstein files in one dataset](the_document_set/) · What the public dataset holds: documents for each data set, and how many were read again from the images of their pages.

## Person by person

Each folder but `kathryn_ruemmler/`, `stacey_plaskett/`, `the_document_set/`, `emails_after_the_conviction/`, `emails_from_his_account_during_the_jail_term/`, `emails_every_day_for_nine_years/`, `emails_on_every_christmas_day_2009_to_2018/`, `reading_every_page_would_take_until_2042/` and `harvard_professor_sent_epstein_a_2m_draft_gift_letter_subject_bill_gates/` is one entry: a person named in the Epstein files, with an overview card (counts), an excerpt card (one passage as a crop of the original page or pages), the text of a post, a table of the documents counted and a table of every count. `kathryn_ruemmler/` has a form of its own: the messages between Kathryn Ruemmler and Jeffrey Epstein, one row each with the day and the direction, what she told the House about him in July 2026, and her signature on his 2018 trust, with two cards. `stacey_plaskett/` has a form of its own, too: the donations to her campaigns for Congress by Jeffrey Epstein and by four people he had named in an email, from the reports to the Federal Election Commission, with emails of 2014 and 2016, what she has said about it, and two cards. `the_document_set/` holds one card of a public dataset of the files in text form, and the table of its numbers. `harvard_professor_sent_epstein_a_2m_draft_gift_letter_subject_bill_gates/` holds six draft letters that a Harvard professor sent to Jeffrey Epstein or to people who worked for him, the signed letter of 2010 with the same words, and one card.

## How these entries are made
- **Being named is not contact.** A count of documents that name a person says only that the name is printed in them. Messages to or from the person, and the days they are dated, are counted apart and said to be what they are.
- **Counts of documents and messages are made in the machine-read text of the files**, by two counts that did not see each other. Where a count is given as "at least", only the documents that both counts hold are counted. On the page of Kathryn Ruemmler the second count found more than the first, and every file that only the second one had read correctly was looked at one by one. A count made another way says so in its row of the entry's `tables/counts.tsv`. Counts are of files, not of distinct papers. Only on the page of Kathryn Ruemmler do copies of one message count once. The donations on the page of Stacey Plaskett are not counted in the files. They come from the Federal Election Commission.
- **A quotation is read on the image of the page**, word for word, and each excerpt names its document, page and data set. Redaction bars are left as they are on the page; nothing under or beside a bar is supplied.
- **Not quoted or shown:** documents about a victim or a minor and documents with explicit content. Documents flagged for these by a count of words, and documents held back for a faulty text, are on lists that hold for every entry, and no document on them is a row of an entry's table. The count of messages on the page of Kathryn Ruemmler takes in all documents, and its table names none. The texts and pictures name no victim and no minor. A file key in a table is the document's name in its release, court docket or source collection.
- **What a document says and no more.** Nothing is called a crime that no court record states. Two dates on the cards are public court record and not pages of the files: Jeffrey Epstein's conviction in June 2008 and his arrest in July 2019. On the two cards of Stacey Plaskett the donations and the dates of the late report come from the campaign's reports to the Federal Election Commission.

## What is in a person's entry
`overview_card.png`, `excerpt_card.png`, `post.txt`, and `tables/`: `documents.tsv` (the documents counted, one row each), `counts.tsv` (each count and what it counts), `card_numbers.tsv` (the counts printed in figures on the two cards or in `post.txt`), `post_numbers.tsv` (every number written in figures in `post.txt`, in order, and what it is), `excerpt.tsv` (the passage, its document, page and the sha256 of the page image it was read on). An entry can hold a further card, with its text and its own table of excerpts, or a further post, with its picture and its tables. `SHA256SUMS` lists every other file of the entry. Each entry's `README.md` says the same of its own files.

## Entries
- [Harvard professor sent Epstein a $2M draft gift letter. Subject: "bill gates"](harvard_professor_sent_epstein_a_2m_draft_gift_letter_subject_bill_gates/) · On June 4, 2014 the Harvard professor Martin Nowak sent Jeffrey Epstein the unsigned draft of a letter for a donor to sign, $2,000,000 for Nowak's program, subject line 'bill gates'. It is one of at least six such drafts, 2010 to 2014, each with praise of the professor. A foundation's signed letter of September 2010 has the same praise and the same missing apostrophe, and $4 million from Leon Black arrived in December 2014. What speaks against a big reading: no document read shows whether Gates ever saw the draft; two unnamed donors told Harvard that it was their own money and decision; Harvard's review found no evidence that Epstein directed Black's gifts; Black signed a different, longer pledge; the checks were to go to Harvard; no Harvard policy covered donors whom Epstein encouraged; Nowak is not accused of a crime.
- [Reid Hoffman](reid_hoffman/)
- [Bill Clinton](bill_clinton/)
- [Hillary Clinton](hillary_clinton/)
- [Larry Summers](larry_summers/)
- [Joi Ito](joi_ito/)
- [Leon Black](leon_black/)
- [Peter Thiel](peter_thiel/)
- [Kathryn Ruemmler](kathryn_ruemmler/), at least 5,268 messages between her and Jeffrey Epstein on 1,258 days, and her signature as a trustee of his 2018 trust, which he revoked in January 2019. A count of messages says nothing about what is in them.
- [Stacey Plaskett](stacey_plaskett/), her campaigns for Congress got $8,100 from Jeffrey Epstein and $26,600 from four people he had named in an email. The records print who gave and not whose money it was.
- [The document set](the_document_set/), a card of the public dataset `kabasshouse/epstein-data` at commit `31b06cc4`.
- [The emails after the conviction](emails_after_the_conviction/), all the dated mail counted.
- [The emails during the jail term](emails_from_his_account_during_the_jail_term/), the mail from his account counted.
- [An email every day for nine years](emails_every_day_for_nine_years/), the days with mail from his account counted.
- [Every Christmas Day](emails_on_every_christmas_day_2009_to_2018/), the same table, ten days of it.
- [Reading every page](reading_every_page_would_take_until_2042/), the pages of the twelve data sets counted, and how long it takes to read them.
