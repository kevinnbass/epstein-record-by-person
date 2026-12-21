# What the Epstein files say, person by person

Each folder but `the_document_set/` is one entry: a person named in the Epstein files, with an overview card (counts), an excerpt card (one passage as a crop of the original page or pages), the text of a post, a table of the documents counted and a table of every count. `the_document_set/` holds one card of a public dataset of the files in text form, and the table of its numbers.

## How these entries are made
- **Being named is not contact.** A count of documents that name a person says only that the name is printed in them. Messages to or from the person, and the days they are dated, are counted apart and said to be what they are.
- **Counts of documents and messages are made in the machine-read text of the files**, by two counts that did not see each other. Where a count is given as "at least", only the documents that both counts hold are counted. A count made another way says so in its row of the entry's `tables/counts.tsv`. Counts are of files, not of distinct papers.
- **A quotation is read on the image of the page**, word for word, and each excerpt names its document, page and data set. Redaction bars are left as they are on the page; nothing under or beside a bar is supplied.
- **Not quoted or shown:** documents about a victim or a minor and documents with explicit content. Documents flagged for these by a count of words, and documents held back for a faulty text, are on lists that hold for every entry, and no document on them is a row of an entry's table. The texts and pictures name no victim and no minor. A file key in a table is the document's name in its release, court docket or source collection.
- **What a document says and no more.** Nothing is called a crime that no court record states. Two dates on the cards are public court record and not pages of the files: Jeffrey Epstein's conviction in June 2008 and his arrest in July 2019.

## What is in a person's entry
`overview_card.png`, `excerpt_card.png`, `post.txt`, and `tables/`: `documents.tsv` (the documents counted, one row each), `counts.tsv` (each count and what it counts), `card_numbers.tsv` (the counts printed in figures on the two cards or in `post.txt`), `post_numbers.tsv` (every number written in figures in `post.txt`, in order, and what it is), `excerpt.tsv` (the passage, its document, page and the sha256 of the page image it was read on). An entry can hold a further card, with its text and its own table of excerpts, or a further post, with its picture and its tables. `SHA256SUMS` lists every other file of the entry. Each entry's `README.md` says the same of its own files.

## Entries
- `reid_hoffman/`: Reid Hoffman.
- `bill_clinton/`: Bill Clinton.
- `hillary_clinton/`: Hillary Clinton.
- `larry_summers/`: Larry Summers.
- `joi_ito/`: Joi Ito.
- `leon_black/`: Leon Black.
- `peter_thiel/`: Peter Thiel.
- `the_document_set/`: a card of the public dataset `kabasshouse/epstein-data` at commit `31b06cc4`.
