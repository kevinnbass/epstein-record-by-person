# The New York Times has no right to lecture anybody about Epstein

![The title, then two emails cut out of the released pages, the reporter's name under a gray bar: July 22, 2009, subject "Re: Welcome back to the world!", and November 29, 2018, subject "How are you holding up?". Between them: more than 350 emails.](CARD.png)

[The card in words](ALT.txt) · [What this page does not show](LIMITS.md) · [390 px](preview390.png) · [430 px](preview430.png) · [1000 px](preview1000.png)

**Jeffrey Epstein had a friend on its staff.** On July 22, 2009, the day Epstein got out of jail in Florida, a finance reporter of The New York Times emailed him under the subject "Welcome back to the world!". The released files hold **more than 350 emails** from that reporter to Epstein up to December 19, 2018. In August 2018 the Times benched the reporter from professional contact with Epstein. The emails went on.

The first line is an opinion. What it rests on stands below, each passage with its file.

## The order of events

| Day | What happened | File |
| --- | --- | --- |
| June 30, 2008 | Epstein pleads guilty in Florida. One charge is "procurement of minors to engage in prostitution". | EFTA00095558 |
| July 22, 2009 | Epstein "was released from custody to a one-year term of home detention". | EFTA00095558 |
| July 22, 2009 | The reporter to Epstein, subject "Re: Welcome back to the world!": "Do you get your passport back?" Then: "London -- come and visit and you can show me around...." | EFTA02440727 |
| September 10, 2010 | The reporter to Epstein: "not quoting you by the way -- wanted to but editors not ready to hear from you given the legal issues. so under the radar you will stay." | EFTA02420756 |
| September 24, 2013 | The reporter to Epstein: "pick up my favorite newspaper in the morning and see my old friend Jeffrey Epstein" | EFTA02724367 |
| March 6, 2015 | The reporter to Epstein: "Do you want to match my $500 donation to this early childhood outfit in Harlem?" | EFTA01746904 |
| 2017 | "NPR found tax records that reflect a $30,000 donation in 2017 to a Montessori preschool" in Harlem, from a foundation that Epstein had controlled. | [NPR](https://www.wgbh.org/news/national/2019-08-22/a-dead-cat-a-lawyers-call-and-a-5-figure-donation-how-media-fell-short-on-epstein) |
| August 2018 | The reporter tells the editors about the $30,000. "His editors benched him instantly from any professional contact with Epstein", NPR writes. | [NPR](https://www.wgbh.org/news/national/2019-08-22/a-dead-cat-a-lawyers-call-and-a-5-figure-donation-how-media-fell-short-on-epstein) |
| November 28, 2018 | The Miami Herald publishes its investigation of the case. It "painted a portrait of federal and state prosecutors who had ignored serious criminal conduct". | EFTA00095558 |
| November 29, 2018 | The reporter to Epstein, subject "How are you holding up?" | EFTA02613482 |
| December 1, 2018 | Epstein to the reporter, 8:55 AM: "I appreciate your friendhship and candor." | EFTA01014738 |
| December 1, 2018 | The reporter to Epstein, 10:56 AM: "If the record is wrong, correct it. Where the record is right, own up to it." | EFTA01014738 |
| December 1, 2018 | The reporter to Epstein, 11:19 AM: "In a way you need to introduce yourself to the public." | EFTA01014738 |
| December 19, 2018 | The reporter to Epstein about a book on Epstein's life: "I would need standard assurances from you that you would not interfere" with the reporting. | EFTA02611990 |
| January 2019 | The reporter is gone from the Times, "though the inspiration for his departure was not shared with the public". | [NPR](https://www.wgbh.org/news/national/2019-08-22/a-dead-cat-a-lawyers-call-and-a-5-figure-donation-how-media-fell-short-on-epstein) |
| August 22, 2019 | NPR tells it. | [NPR](https://www.wgbh.org/news/national/2019-08-22/a-dead-cat-a-lawyers-call-and-a-5-figure-donation-how-media-fell-short-on-epstein) |
| September 7, 2019 | NPR's media correspondent on the Times: "not been particularly transparent with its readers in its own pages about its ouster of a reporter, as NPR first reported". | [NPR](https://www.nprillinois.org/education-desk/2019-09-07/mit-media-lab-director-resigns-over-reported-epstein-ties) |

"friendhship" is spelled as in the email. The clock of the header of December 1 is in UTC, 4:19 PM; in New York it was 11:19 AM. The subject line of July 22, 2009 comes with "Re:"; the reporter's first email of that day stands only as a quotation below the later ones.

The files are those that the Justice Department released ([where to find them by file number](https://www.justice.gov/epstein/doj-disclosures)). EFTA00095558 is the summary of a report by the department's Office of Professional Responsibility, November 2020.

## The emails by year

| Year | Emails from the reporter to Epstein, at least |
| --- | ---: |
| 2009, from July 22 | 27 |
| 2010 | 31 |
| 2011 | 13 |
| 2012 | 8 |
| 2013 | 32 |
| 2014 | 15 |
| 2015 | 49 |
| 2016 | 60 |
| 2017 | 67 |
| 2018, to December 19 | 59 |
| **Sum** | **361** |

They were written on more than 200 different days. At least 12 of them are dated September 1, 2018 or later. NPR gives only the month of the benching, August 2018, so the emails of that month are not among the 12.

**How it was counted:** in the public text of the files (dataset `kabasshouse/epstein-data`, commit `31b06cc4`), every file whose own header has the reporter as sender and Epstein as receiver, July 22, 2009 to December 19, 2018. That is 515 files, and with the copies taken as one it is 361 emails. The same email often lies in several releases, once with the seconds and once rounded to the nearest minute. Copies with the same words, or the same quoted chain below them, whose clocks are at most one minute apart were taken as one, also when the clocks stand whole hours apart. For three emails the clocks of two copies differ by more than a minute (HOUSE_OVERSIGHT_025295, HOUSE_OVERSIGHT_026637 and HOUSE_OVERSIGHT_033239). A second machine reading of the same pages (dataset `notesbymuneeb/epstein-emails`, commit `fcce1eb6`) gives the last two the clock of the other copy. The first has the same words, the same attachment and the same seconds as its copy. These were taken as one, too. Not in the number: emails that stand only as quotations below somebody's reply, emails with the sender's name blacked out in the header, and emails to Epstein's assistant.

## What speaks against a big reading

1. **The reporter told the editors.** NPR writes that the reporter raised the $30,000 with them.
2. **The editors acted.** The Times's spokesperson told NPR: "As soon as editors became aware of it, they took action." In 2010, by the reporter's own email, the editors were "not ready to hear from you given the legal issues".
3. **The money went to a school,** a preschool in Harlem, not to the reporter.
4. **The advice was also to own up.** "If the record is wrong, correct it. Where the record is right, own up to it." And: "you will need to subject yourself to tough, uncomfortable questions".
5. **For the book the reporter asked for a free hand:** "I would need standard assurances from you that you would not interfere".
6. **Epstein was a source.** NPR: "Epstein had been a great source for years and had become something of a friend as well".
7. **NPR's account rests on five current and former Times staffers who aren't named.** It says: "while the Times confirmed the contours of the incident, it declined to authorize its journalists to comment". The reporter declined to comment to NPR.
8. **It was one reporter,** gone since January 2019, and NPR told of the gift and the benching that same year.
9. **Being in the files is no crime,** and no paper here accuses the reporter of one.

## The tables

- [Every passage quoted](tables/the_sentences.tsv)
- [The emails by year](tables/the_emails_by_year.tsv)

The list of the 515 files is not here, because each of them prints the reporter's name.

## How to check it

Python 3.11 or later and [Pillow](build/requirements.txt). From this directory:

```sh
python3 -IB build/count.py --check
sha256sum -c MANIFEST.sha256
```

Success ends with `count: PASS`. With the saved papers, `--papers FOLDER` finds every passage in its paper and counts the emails again. [Addresses and file hashes](sources.tsv). The cut-outs come from pictures of the original pages, enlarged. The yellow and the gray bars are ours. They cover the reporter's name and an email address.
