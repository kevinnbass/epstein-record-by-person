# A public high school sent Jeffrey Epstein's $20,000 back, and his tax deal made his company keep giving

**In March 2016 a public high school in the U.S. Virgin Islands was ordered to return $20,000 to Jeffrey Epstein's company. Forty days later the governor texted him about his "annual donation". The tax deal that the same government had given the company required gifts of at least $50,000 a year, half of them to public school programs. By the government's count the company gave $354,880 in five years and was let off about $73.6 million in taxes.**

![The high school's check of March 4, 2016 for $20,000, marked Return to donor, above the governor's text message of April 13, 2016](CARD.png)

## The order of events

| Day | What happened | Record |
|---|---|---|
| January 17, 2014 | The government sends the tax certificate: at least $50,000 a year to charity, half of it to public school programs. It is one of 13 special conditions. | EFTA00800315 |
| December 14, 2015 | The principal sends a wish list: flutes, clarinets, iPads, repairs for two pianos. | EFTA01108698 |
| December 21, 2015 | Southern Trust sends the school $20,000. | EFTA01108701 |
| March 3, 2016 | The principal: "I deeply regret to inform you that I have to return the funds as per the directive of my immediate supervisor". | EFTA01108702 |
| March 4, 2016 | The school's check for $20,000, "Return to donor". | EFTA01108704 |
| April 13, 2016 | The governor: "Comm of ed will contact your offices for annual donation. Make payable Dept. Of Education." | EFTA01616715 |
| April 13, 2016 | The company's manager: "Are we making this donation to replace what was returned to us in 2015? Or, is this a new donation for 2016?" Epstein: "16". | EFTA00829487 |
| April 22, 2016 | The Department of Planning and Natural Resources sets a fine on Epstein's island company, which disputed it. | EFTA00300106, EFTA00300108 |
| April 26, 2016 | The governor asks Epstein to support an academy for students aged 14 to 18. | EFTA01620451 |
| October 24, 2016 | The company reports the $20,000 as given again, $10,000 each to two groups. | 22-cv-10904, document 194-18 |
| December 9, 2016 | The manager counts $10,000 for the governor's summer reading challenge as public education. | EFTA01059447 |
| December 20, 2016 | The manager: by the education commissioner's word the academy's group isn't an approved school program; "because the governor asked you (in writing)", it could be counted anyway. | EFTA02387069 |
| December 27, 2017 | Epstein orders $25,000 for the public library, to the department that runs all public libraries. | EFTA00938271 |
| November 19, 2018 | The government's report on the gifts: "The Beneficiary met the requirements of this special condition." | EFTA00809648 |
| December 1, 2022 | The attorney general settles with Epstein's estate and calls the tax benefits "fraudulently obtained". | usvidoj.com |

The exact words, files and pages are in `tables/1_the_order_of_events.tsv`.

## What the company gave, and what it was let off

| Year | Public school programs | Charities | Scholarship fund | Total |
|---|---:|---:|---:|---:|
| 2013 | $56,000 | $40,924 | $0 | $96,924 |
| 2014 | $55,696 | $31,310 | $6,000 | $93,006 |
| 2015 | $34,620 | $16,880 | $3,000 | $54,500 |
| 2016 | $25,000 | $28,250 | $3,000 | $56,250 |
| 2017 | $25,000 | $26,200 | $3,000 | $54,200 |
| **Five years** | **$196,316** | **$143,564** | **$15,000** | **$354,880** |

The report puts the tax exemptions for the same five years at "about $73,600,000". That is tax not collected, no payment. It is about 207 times the gifts.

![One square for the $354,880 given, 207 squares for the tax break](CARD_2.png)

The report on the school money of 2015, whole: "Of the total: $34,620 was directed to public school program and initiatives for the Ivanna Eudora Kean High School's Dancing Classroom and Junior Achievement US Virgin Islands, and Computers for public schools through the Board of Education." The sum is the $20,000 that the company says it gave again and $14,620 for computers.

## Sources

`sources.tsv` has each address, the day it was opened and the checksum of the copy used. Records whose numbers begin with EFTA come from the Epstein files of the U.S. Justice Department; the page images used are public copies with the number stamped on each page. The court documents (22-cv-10904) were read as machine-read text in a public dataset, not as page images.

## How to check

`python3 build/count.py --check` adds the years again, tests every number of the post and the cards, counts the days, and stops on any changed number. `python3 build/draw.py` draws the cards (needs Pillow).

What speaks against a big reading: `LIMITS.md`.
