# The Epstein files in one dataset

![The document set: documents per data set, and how many are re-read from the page images](card.png)

This card shows the public dataset `kabasshouse/epstein-data` (Hugging Face), the Epstein files in text
form, at commit `31b06cc4` (Dec. 17, 2026, 6:18 PM Central).

## What the card counts

Every count on the card is a line of the dataset's own card (its README) at that commit, or a sum or a
difference of such lines; the time is the commit's own time on the hub. `tables/claims.tsv` lists each number, the line it stands on and the words of that
line.

- **1,430,676 documents, one file each.** The layer `documents` has 1,430,678 rows; 2 of them are reports of
  the processing and no documents.
- **1,381,296 of them belong to DataSet1 to DataSet12**, the data sets the Department of Justice released.
  The other 49,380 are IMAGES001 to IMAGES012 (27,921), the court filings of USAvJE (11,145), HouseOversightEstate
  (8,819) and 25 small sets (1,495).
- **493,125 documents carry text re-read from the page images (1,130,345 pages):** 480,031 of DataSet9,
  13,090 of DataSet10 and 4 of DataSet11. Which documents count is defined on the dataset's card: a document
  carries re-read text "when `all_pages_valid` is true in its row of `reread_documents` and `models_served` names a
  model". 5,796 more documents in the re-read layer kept their earlier text.
- Counts are of files, not of distinct papers. Pages are counted only for the re-read documents.

## Files

`card.png`, `tables/claims.tsv`, and `SHA256SUMS`, which lists every other file of the entry.
