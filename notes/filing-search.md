# Filing search: what helps it find more?

Three rounds of scoring, with `python -m filing_search.score`. The
[latest](#the-owners-questions) uses the project owner's own 8 questions, the
[second](#rewriting-and-reranking) added question rewriting and reranking (both
2027-01-01), and the [first round](#first-round-how-to-split-the-filings) compared ways of splitting
the filings (2026-12-31).

**Short answer:** both steps help a little, and search is still not reliable.
With rewriting on, 8 of 20 new questions have their answer in the top 5, up from
6. On the owner's 7 answerable questions, rewriting changed nothing, and the
large reranker found 6 instead of 3. Over all 40
questions it finds 22 against 17, so it is now on by default, along with
rewriting. In the tables below, "default" means the default when they were made:
rewriting alone.

## The owner's questions

Eight questions from the project owner, whom I had asked not to look at the
glossary. I had no part in them, so this is the fairest test so far. The answers came from reading the filings and were committed before any
search. No setting was changed because of them. They are in
`evals/filing_questions_mes.json`.

Some questions have two or three parts. A full hit means the top 5 together hold
every part. One question has no answer in the filings, so 7 are scored.

| All filings, top 5 | Full | At least one part | Full, 10-K questions on 10-Ks only |
|---|---|---|---|
| structured | 3/7 | 3/7 | 4/5 |
| structured + rewrite (default) | 3/7 | 3/7 | 4/5 |
| structured + small | 4/7 | 5/7 | 4/5 |
| structured + large | 6/7 | 6/7 | 5/5 |
| structured + rewrite + small | 4/7 | 5/7 | 4/5 |
| structured + rewrite + large | 6/7 | 6/7 | 5/5 |
| naive | 5/7 | 6/7 | 4/5 |
| naive + large | 6/7 | 6/7 | 5/5 |

Rank at which the last part turns up:

| Question | naive | default | + small | + large | Why the default missed |
|---|---|---|---|---|---|
| Apple: what drove Services | 1 | 2 | 4 | 1 | |
| Apple: Greater China sales | 1 | 12 | 8 | 3 | Short paragraphs on each region rank above the tables. Rank 1 says sales rose, without the figure |
| Micron: planned spending | 1 | 1 | 2 | 1 | |
| Micron: inventory and its parts | 50 | 7 | 9 | 1 | The release's yearly highlights and general Micron text rank above the note |
| Nvidia: direct customers over 10% | 4 | 2 | 5 | 1 | |
| Nvidia: margin and the Rubin ramp | 20 | 7 | 2 | 3 | Five of the six passages above it come from the earnings release, and one from the April 10-Q. The sentence sits in a passage on the whole quarter |
| Capital One: rate paid on deposits | 5 | 15 | 10 | 6 | Summaries of the quarter rank first. With large, it is one place short: ranks 2 and 3 say the rates paid on deposits fell, without the figure |

**Rewriting changed nothing.** It added no terms to any of these questions,
because they already use the filings' words. It only helps when a question
doesn't.

**Naive beat structured** before reranking, 5 to 3. One likely reason is that its larger
passages hold a table together with the text around it. With the large reranker they tie at 6.

**What the filings don't say:**

- Capital One's realized synergies: no amount, neither realized nor planned.
- The share of Micron's spending tied to the CHIPS Act, and a figure for the full year.
- How much advertising and cloud services each added at Apple.

For the synergies question, the search returned five passages that describe the
Discover deal. Their best similarity (0.75) was below every answerable question's
(0.78 or more), but the large reranker's score was not, and in the first set a
question without an answer had the highest similarity of all.

**`edgar_facts` on the same figures:** it returns Micron's total inventory for
both years correctly. It doesn't cover the rest: sales by region, the parts of
inventory, customer shares, planned spending, and the quarterly rate paid on
deposits.

### All three sets together

| Top 5 | Original (13) | New (20) | Owner's (7) | All (40) |
|---|---|---|---|---|
| structured | 5 | 6 | 3 | 14 |
| structured + rewrite (default) | 6 | 8 | 3 | 17 |
| structured + small | 6 | 8 | 4 | 18 |
| structured + large | 8 | 8 | 6 | 22 |
| structured + rewrite + large | 8 | 8 | 6 | 22 |
| naive | 4 | 5 | 5 | 14 |
| naive + rewrite | 5 | 7 | 5 | 17 |
| naive + large | 5 | 8 | 6 | 19 |

Against the default, adding the large reranker brings 10 answers into the top 5
and drops 5. It did as well as the default or better on every set. That is why
it is now the default: 5 seconds matters little to an agent. It still
misses 18 of 40, and 7 of the owner's questions are too few to settle it alone.

## Rewriting and reranking

- **rewrite** adds filing terms to the question before the index is searched.
- **small** and **large** are rerankers: a second model rereads the best 50 passages and reorders them. Small is MiniLM, large is bge-reranker-v2-m3.

There are two question sets. The 13 **original** questions are weaker evidence,
because their misses led to these ideas. The 20 **new** questions were written
before the code, and decide the defaults. They are drafts, not yet checked by a second person.

| New questions, all filings | Top 1 | Top 3 | **Top 5** | Text, top 5 | Tables, top 5 | Touches, top 5 |
|---|---|---|---|---|---|---|
| structured | 3/20 | 6/20 | 6/20 | 4/10 | 2/10 | 6/20 |
| structured + rewrite (default) | 4/20 | 7/20 | 8/20 | 5/10 | 3/10 | 8/20 |
| structured + small | 1/20 | 4/20 | 8/20 | 5/10 | 3/10 | 8/20 |
| structured + large | 2/20 | 7/20 | 8/20 | 6/10 | 2/10 | 8/20 |
| structured + rewrite + small | 1/20 | 4/20 | 8/20 | 5/10 | 3/10 | 8/20 |
| structured + rewrite + large | 2/20 | 7/20 | 8/20 | 6/10 | 2/10 | 8/20 |
| naive | 1/20 | 3/20 | 5/20 | 4/10 | 1/10 | 6/20 |
| naive + rewrite | 2/20 | 5/20 | 7/20 | 5/10 | 2/10 | 8/20 |
| naive + rewrite + large | 1/20 | 5/20 | 8/20 | 4/10 | 4/10 | 10/20 |

| Original questions, all filings | Top 1 | Top 3 | **Top 5** | Text, top 5 | Tables, top 5 | Touches, top 5 |
|---|---|---|---|---|---|---|
| structured | 3/13 | 3/13 | 5/13 | 4/8 | 1/5 | 5/13 |
| structured + rewrite (default) | 5/13 | 5/13 | 6/13 | 4/8 | 2/5 | 6/13 |
| structured + small | 3/13 | 5/13 | 6/13 | 4/8 | 2/5 | 6/13 |
| structured + large | 4/13 | 6/13 | 8/13 | 6/8 | 2/5 | 8/13 |
| structured + rewrite + small | 3/13 | 5/13 | 6/13 | 4/8 | 2/5 | 6/13 |
| structured + rewrite + large | 4/13 | 6/13 | 8/13 | 6/8 | 2/5 | 8/13 |

| 10-Ks only, top 5 | New (16) | Original (9) |
|---|---|---|
| structured | 8 | 2 |
| structured + rewrite | 8 | 4 |
| structured + small | 9 | 4 |
| structured + large | 9 | 7 |
| structured + rewrite + large | 9 | 8 |

| How high the answer is before reranking | Top 20 | Top 50 | Top 100 |
|---|---|---|---|
| new, structured | 13/20 | 13/20 | 18/20 |
| new, structured + rewrite | 14/20 | 14/20 | 18/20 |
| original, structured | 10/13 | 11/13 | 13/13 |
| original, structured + rewrite | 11/13 | 12/13 | 13/13 |

A reranker sees only the top 50, so 14 of 20 is the most it could reach on the
new questions. Seconds per search on this Mac: 0.01 without a reranker, 0.4 with
small, 4.8 with large.

### What got worse

- **rewrite**: nothing on the new questions. On the original ones, `nvda-cloud-commitments` went from 13 to 16.
- **small**: 6 of 20 new answers rank lower, among them `aapl-rd-jump` (1 to 13) and `cof-loss-cushion` (2 to 37).
- **large**: 4 of 20, including the same two (1 to 10 and 2 to 33). On the original ones, `cof-card-nco` went from 23 to 42.

Ranks for every question and variant are in
`evals/results/filing_search_4_clean_glossary.json`.

### The first glossary copied the test questions

I wrote the new questions and then the glossary. Looking at what the glossary had
added, I found 14 phrases with the questions' own wording, such as "biggest
buyers" and "scarcer". With them, rewriting scored 11 of 20. I removed them and
ran everything again, which gave the 8 above. The first run is kept in
`filing_search_3_rewrite_rerank.json`, and a test now checks for copying.

The set still isn't a clean test of rewriting, because I know both sides of it.
Of the two new answers it brought into the top 5, one came from "factories" and
"machinery" and the other from "unsold". "Write off" was a known miss too. The
rerankers don't have this problem when used alone.

### Should the reranker see the added terms?

It reads the question as asked, which was decided before scoring. As a side note,
letting it read the added terms gave 9 of 20 with small and 8 with large on the
new questions, and 7 and 9 of 13 on the original ones. That looks slightly
better, but it's too close to call. Test it on questions nobody has used yet.

### Questions without an answer

Neither reranker's scores separate the two unanswerable questions. The small one
gives `mu-hbm-revenue` 6.3, above every answerable question (6.0 at most). The
large one gives the two 4.3 and 3.7, in the middle of the range for answerable
ones (-1.6 to 7.0). This matters for Week 9.

## Why table questions do so badly

An embedding captures what a passage is about. A table is mostly figures, which
say little about that, and its few words are short labels such as "MCBU". Prose
on the same subject looks more like the question, so it ranks first.

In the structured index, 890 of 3,547 passages (25%) are mostly figures. They
took only 1 of the 25 top-five places on the five original table questions.
Rewriting helps when the table's wording is the problem (`cof-card-nco`, 23 to
1), but not when the row is one among many (`nvda-networking`, still below 50).

Cutting the tables differently is unlikely to fix this, since they are already
whole. Reported figures should come from `edgar_facts`, and search should find
the text that explains them. For figures `edgar_facts` doesn't cover, such as
segments and charge-off rates, keyword search is the next thing to try.

## What to do next

1. **Check the 20 new questions**, which are still drafts.
2. **Add keyword search beside the embeddings.** It could catch exact terms in tables.
3. **Limit a search to one filing or period** when the question names one.
4. **Let the agent search again in other words** when the first results don't answer the question.

# First round: how to split the filings

2026-12-31. `python -m filing_search.score` on the 13 answerable questions in
`evals/filing_questions.json`, with the default settings of that day. Nothing was tuned to the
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
comparison, but I expect little from it. Not built.

## Recommendation

Keep **structured** as the default, for reasons other than this score: its
passages hold whole tables with their headings, and each has the right Item for
a citation. On finding answers, treat the two as tied.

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
