# Jeffrey Epstein sent LinkedIn's co-founder twelve steps for buying a plane

![The email of August 4, 2015, set in type, with three passages in yellow: "I will hold your hand all along the way.", "pilots should be local to you and married." and "take off your clothes. go to sleep in your own bed with your own sheets and pillows."](CARD.png)

[The card in words](ALT.txt) · [What this page does not show](LIMITS.md) · [390 px](preview390.png) · [1000 px](preview1000.png)

On August 4, 2015, Jeffrey Epstein sent Reid Hoffman a list with twelve numbered steps for buying a private jet. It opens: "airplane steps. I will hold your hand all along the way."

Reid Hoffman is "Co-Founder of LinkedIn", by [Hoffman's website](https://www.reidhoffman.org/). Epstein had been a convicted sex offender since 2008: "On June 30, 2008, Epstein pleaded guilty in Florida state court to (1) solicitation of prostitution and (2) procuring a person under the age of 18 for prostitution" ([a federal court of appeals, 2021](https://media.ca11.uscourts.gov/opinions/pub/files/201913843.enb.pdf)).

## The emails about the plane

| Day | Who to whom | Words | The print |
| --- | --- | --- | --- |
| July 15, 2015 | Epstein to Hoffman | "plane talk is for you and me" | [EFTA00851138](emails/EFTA00851138.png), lower half |
| July 15, 2015 | Hoffman to Epstein, the answer | "I'm in the process of looking at strategies on planes and have a bunch of things to talk with you on philanthropy." | [EFTA00851138](emails/EFTA00851138.png) |
| August 4, 2015 | Epstein to Hoffman | The twelve steps. "I will hold your hand all along the way." Step 3: "price 12-25m." Step 7: "pilots should be local to you and married." Step 12: "you can get on , take off your clothes. go to sleep in your own bed with your own sheets and pillows." | [EFTA00849488](emails/EFTA00849488.png) |
| August 11, 2015 | Epstein to Hoffman | "would the plane be in your personal or co name?" | [EFTA00670575](emails/EFTA00670575.png), lower half |
| August 11, 2015 | Hoffman to Epstein, the answer | "personal LLC probably -- are there better thoughts?" | [EFTA00670575](emails/EFTA00670575.png) |
| August 27, 2015 | Hoffman to Epstein | "occupied by other priorities at the moment, so stalled on plane thinking at the moment, among other things." | EFTA00847760, by the text in [the dataset](https://huggingface.co/datasets/kabasshouse/epstein-data) |
| January 27, 2017 | Epstein to Hoffman | "Did you buy s plane yet" | [EFTA01055617](emails/EFTA01055617.png) |

[All twelve steps, word for word](tables/the_twelve_steps.tsv) · [Every quotation with its source](tables/the_words.tsv)

The misspellings are in the emails. In the prints the black bars are the government's. The gray bars are ours: they cover email addresses and the first name of a private person in step 12.

## What speaks against a big reading

1. **No email here says that Hoffman bought a plane,** from Epstein, through Epstein or at all.
2. **Three weeks after the list the plan was "stalled",** in Hoffman's words of August 27, 2015.
3. **No answer to the twelve steps is on this page.** The answer of August 11 is to a later question, about whose name the plane would be in.
4. **Step 12 is about sleeping on board.** "take off your clothes" goes on with "go to sleep in your own bed with your own sheets and pillows".
5. **Much of the list is ordinary advice:** hours flown count more than the year, look at several planes, set up the accounting.
6. **Hoffman has voiced regret.** The Wall Street Journal reported in September 2023, as [Wikipedia sums it up](https://en.wikipedia.org/wiki/Reid_Hoffman), that Hoffman regretted interacting with Epstein and gave raising money for MIT as the purpose of a visit to Epstein's island.

More on the two, with the counts of their messages: [Reid Hoffman in the Epstein files](../reid_hoffman/).

## How to check it

```sh
python3 -m pip install -r build/requirements.txt
python3 -IB build/count.py --check
```

It checks the quotations against this page, the twelve steps, the card pixel by pixel and every file. Success ends with `count: PASS`. With a folder of the documents, `--papers FOLDER` finds each quotation in its source and needs `pdftotext`. [Addresses and file hashes](sources.tsv).
