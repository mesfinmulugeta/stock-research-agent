# Filing search: does splitting by structure find more?

2026-12-31. `python -m filing_search.score` on the 13 answerable questions in
`evals/filing_questions.json`, with default settings. Nothing was tuned to the
questions.

**Short answer:** there is no clear winner, and neither is good enough yet.
Splitting by structure got 5 of 13 answers into the top 5, and the naive
splitter 4 of 13. One question is not evidence with a set this small. What
limits both is the ranking of passages, not where the text is cut.

## What was compared

- **naive**: 300 words with a 50-word overlap, ignoring structure.
- **structured**: cut at Items, headings, paragraphs and tables. A line in front of each passage names the company, form, period and section.
- **structured-no-label**: the same cuts without that line, to see what the line itself adds.

A passage is a **hit** when it comes from the right filing and holds the whole
cited paragraph or, for a table, a cited line with the figure. This rule was
committed before any result was seen. **Touches** counts passages that overlap
the cited lines at all, even by a few words.

## Results

These are from the second run (see "One bug fixed" below). Every count is the
same in the first.

| All filings | Top 1 | Top 3 | **Top 5** | Text, top 5 | Tables, top 5 | Touches, top 5 |
|---|---|---|---|---|---|---|
| naive | 1/13 | 4/13 | 4/13 | 3/8 | 1/5 | 9/13 |
| structured | 3/13 | 3/13 | 5/13 | 4/8 | 1/5 | 5/13 |
| structured-no-label | 3/13 | 3/13 | 3/13 | 3/8 | 0/5 | 3/13 |

| 10-K questions, 10-Ks only | Top 1 | Top 3 | **Top 5** | Text, top 5 | Tables, top 5 | Touches, top 5 |
|---|---|---|---|---|---|---|
| naive | 1/9 | 3/9 | 3/9 | 2/5 | 1/4 | 5/9 |
| structured | 1/9 | 1/9 | 2/9 | 2/5 | 0/4 | 2/9 |
| structured-no-label | 1/9 | 1/9 | 3/9 | 2/5 | 1/4 | 3/9 |

Rank of the first hit (– means not in the top 50); 10-K-only in brackets

| Question | Type | naive | structured | structured-no-label |
|---|---|---|---|---|
| aapl-products-margin | text | 1 (1) | 8 (7) | 17 (13) |
| aapl-google-search | text | – (–) | 1 (1) | 1 (1) |
| mu-contract-floor | text | 3 (2) | 6 (6) | 9 (8) |
| mu-mcbu-op-margin | table | 26 (18) | – (–) | 50 (40) |
| nvda-networking | table | 45 (14) | – (16) | – (15) |
| nvda-cloud-commitments | text | – (23) | 13 (4) | 31 (10) |
| cof-nim | table | 2 (2) | 11 (6) | 11 (5) |
| cof-card-nco | table | 11 (7) | 23 (9) | – (36) |
| cof-integration-cost | text | – (26) | 14 (7) | 13 (5) |
| nvda-china-h200 | text | – | 5 | 6 |
| nvda-ai-cloud-backstop | text | – | 1 | 1 |
| cof-card-nco-q3 | table | – | 5 | 28 |
| aapl-tariff-refunds-q4 | text | 2 | 1 | 1 |

Top score where the filings have no answer

| Question | naive | structured | structured-no-label |
|---|---|---|---|
| aapl-iphone-units | 0.791 | 0.804 | 0.771 |
| mu-hbm-revenue | 0.821 | 0.853 | 0.865 |

## Reading the results

**The strict rule is hard on the naive splitter.** It cut every copy of three
long paragraphs (`aapl-google-search`, `nvda-china-h200`,
`nvda-ai-cloud-backstop`), so it could not score on them. I read what it did
return in the top 5:

- `nvda-china-h200`: the part of the paragraph at rank 4 does answer the question.
- `nvda-ai-cloud-backstop`: rank 5 has the $36 billion and what reduces it, but the table's column headings are cut off.
- `aapl-google-search`: rank 1 has the licensing link and the remedies order, but stops before the appeal.
- `nvda-cloud-commitments` (rank 3) and `cof-card-nco-q3` (rank 1) touch the right lines but don't hold the figure.

Counting the first two would put the naive splitter at 6 of 13, ahead of 5. That
is a judgment made after seeing the results, so the table keeps the strict rule.
It does show that the order of the two depends on how a hit is defined.

**The label line seems to help a little.** With it, the answer ranks higher on 6
questions, lower on 2 and the same on 5. Top 5 goes from 3 to 5.

**Leaving out 10-Qs and releases helps ranks.** The structured splitter's answer
moves up on most 10-K questions, because near-copies from other periods are gone.

**A score can't show that an answer is missing.** The top score for
`mu-hbm-revenue`, which has no answer, is higher than the top score of every
answerable question. A simple cutoff would not separate them. This is for Week 9.

## Why the structured splitter missed

In all 8 misses the answer was whole, inside one passage. It was ranked too low.

| Question | Rank | Why |
|---|---|---|
| `aapl-products-margin` | 8 | Near miss. Short passages on Mac, iPad and regional sales are about the same topic, and the filing says "products", not "hardware". |
| `mu-contract-floor` | 6 | Near miss. Broader passages on customers and falling prices rank above it. |
| `mu-mcbu-op-margin` | 82 | The table says only "MCBU", never "mobile and client". Company-wide results in the release rank first. |
| `nvda-networking` | 55 | One row in a table of numbers. Prose about data centers ranks first. |
| `nvda-cloud-commitments` | 13 | The passage also covers supply and capacity. General passages on data center growth, and newer 10-Qs, rank above it. |
| `cof-nim` | 11 | The passage starts with footnotes from the table before it. General earnings summaries rank first. |
| `cof-card-nco` | 23 | The question says "write off"; the filing says "net charge-off". The same company introduction from several filings takes the top five. |
| `cof-integration-cost` | 14 | The same note on the Discover deal, from three 10-Qs, takes the top three. |

The naive splitter's misses have the same causes, plus cut paragraphs and tables
whose rows are mixed with unrelated text (`mu-mcbu-op-margin` 26,
`nvda-networking` 45, `cof-card-nco` 11). On `cof-integration-cost`, three
passages from 10-Qs also come first.

## Tables

Table questions did badly: 1 of 5 for both splitters. The passages themselves
are intact, with titles, units and periods, so the text files are probably not
the main cause. The cause looks like how little an embedding gets from rows of
numbers and abbreviations. Splitting from the saved HTML instead is worth a
comparison, but I expect less from it than from the ideas below. Not built.

## Recommendation

Keep **structured** as the default, for reasons other than this score: its
passages hold whole tables with their headings, and each has the right Item for
a citation. On finding answers, treat the two as tied.

Worth trying next, one at a time, and judged on new questions as well as these:

1. Add keyword search beside the embeddings. It could catch "networking" and exact terms.
2. Ask in the filing's own words, for example "net charge-off rate" for "write off". The agent can do this.
3. Limit a search to one filing or period when the question names one.

## One bug fixed after the first run

Headings that start with a small letter (iPhone, iPad) weren't recognized, so
AAPL's iPad paragraph was labelled "Mac". Reading the misses showed this. The
fix changed 4 of AAPL's 294 structured passages and nothing else. One answer
moved, `aapl-products-margin` from rank 9 to 8 (8 to 7 with 10-Ks only). No count
changed. Both runs are saved:
`evals/results/filing_search_1_default.json` and
`evals/results/filing_search_2_heading_fix.json`.

## Limits

- 13 questions, one model, one setting for each splitter.
- I wrote the questions and the hit rule. Questions avoid the filing's wording on purpose, which makes search harder.
- The label line is only on the structured passages, so naive against structured compares more than the cuts.
