# Design: stock-research-agent

Status: draft, written at the end of the baseline phase (Week 7), 2026-12-18.
Updated 2026-12-23 with the `edgar_facts` library (§3.11) and 2026-12-31
with 10-Qs and earnings releases as inputs (§3.2).
Educational project; not financial advice.

## 1. Goal

Build an agent that writes stock research memos in which **every number can
be traced to a source**. The source is a specific SEC filing, a dated price,
or an assumption that is labeled as one.

The hard part is not producing a plausible memo; language models do that
easily. The hard part is producing one where a reader can check each claim.
The design choices below mostly serve that goal.

### Non-goals

- Investment advice, trading signals to act on, or portfolio management.
- Live or real-time data. Memos are computed from a frozen snapshot.
- Broad coverage. Four tickers are studied in depth.

## 2. Approach: baseline first, spec second, agent third

```
fetch inputs ─▶ run InvestSkill baselines ─▶ review (notes/) ─▶ memo spec ─▶ build agent ─▶ evaluate against spec
   (done)              (done)                  (in progress)      (next)
```

**Decision.** Before writing any agent code, run an existing prompt library
(InvestSkill) on the same inputs the agent will get. Review its output, and
write the spec from what we find.

**Why.** A spec written from scratch encodes guesses about what a good memo
needs. A spec written from reviewing real output encodes observed failure
modes. The baselines also become the comparison point for evaluating the
agent: it should beat them on the spec's criteria.

**Trade-off.** This costs a phase of work before any code exists. It also risks
anchoring the spec to InvestSkill's structure. The mitigation is that `notes/`
records what is *missing* from the baselines, not just what is wrong.

## 3. Decisions

### 3.1 InvestSkill is a reference, not a dependency

| Form | Location | Used for | Rule |
|---|---|---|---|
| Claude Code plugin `us-stock-analysis` | local scope (this repo only) | Producing baselines | Called as `/us-stock-analysis:<skill>` |
| Git clone | `../InvestSkill` | Fetch scripts only | Read-only; never edited or written into |
| Adapted prompts (future) | `prompts/` | The agent's own prompts | Each file names its source skill; repo includes InvestSkill's MIT `LICENSE` |

- **The agent must never load the plugin** (`setting_sources=[]`). Otherwise an evaluation of "our agent" would partly measure InvestSkill's prompts leaking in through Claude Code settings.
- **Local plugin scope** keeps the skills from affecting other projects.
- **Read-only clone.** InvestSkill can be updated with `git pull` without merge conflicts. Its fetch scripts resolve relative `--out` paths against the clone, so `scripts/fetch.sh` always passes absolute paths.
- **Trade-off:** we depend on a third party's script behavior. For example, `fetch-edgar.js` adds `<TICKER>/` to `--out` but `fetch-fundamentals.js` doesn't. We document those quirks instead of fixing them upstream.

### 3.2 Frozen inputs; every run uses the same files

**Decision.** Skills and, later, the agent read only from `data/`. No web
search and no fetching during a run.

**Why.**
- Runs are comparable: baseline vs agent, and agent version N vs N+1.
- Any number in an output can be checked against a file on disk.
- It removes a class of errors: model-memory figures passed off as fetched data.

**Trade-offs.**
- **Staleness (baselines).** The newest 10-K can be old. At the 2026-12-16 price date, NVDA's 10-K period had ended 325 days earlier and COF's 350 days earlier. Several outputs had to lower their confidence for this reason.
- **Missing context.** Things a human analyst would use are absent: peers, beta, consensus and the 52-week range (and, for the baselines, 10-Qs). Skills marked these "not in inputs". As a result, comparable-company analysis was skipped and every discount rate is an assumption.
- **Share counts.** Data packs sometimes cite share counts from a 10-Q that was not in the baseline inputs (NVDA, COF). That breaks the "everything traceable to `data/`" rule in a subtle way.

**Decided 2026-12-31: add 10-Qs and earnings releases.** The inputs now include
every 10-Q filed after each 10-K, plus each company's latest earnings release,
all filed by 2026-12-16 (`scripts/fetch_filings.py`).

| Ticker | 10-Qs (period end) | Earnings release (period end) |
|---|---|---|
| AAPL | none | 2026-09-26 |
| NVDA | 2026-04-26, 2026-07-26, 2026-10-25 | 2026-10-25 |
| MU | none | 2026-09-03 |
| COF | 2026-03-31, 2026-06-30, 2026-09-30 | 2026-09-30 |

- **Why.** A memo can now see results newer than the 10-K. Valuation figures still come from the 10-K, so the staleness rule is unchanged (§3.9).
- **Unaudited.** 10-Qs and releases are not audited, and releases mix in non-GAAP figures. A 10-K or 10-Q wins over a release.
- **Baselines stay as they are.** They saw only 10-Ks, so a fair comparison runs the agent in a 10-K-only setting.
- **Trade-off.** The same measure now appears for several periods, so finding the right one is harder. A newer filing can also overtake an older one: NVDA's 10-K describes a new license to sell H200 chips in China, and its latest 10-Q says those sales have stopped.

### 3.3 One price date for every ticker

**Decision.** Every valuation uses the **closing price on 2026-12-16**,
fetched from Yahoo Finance via yfinance and never from memory. The value,
date and source are written next to the `price:` line in each pack.

**Why.**
- One date makes cross-ticker comparison fair.
- A dated price with a named source is checkable.
- The raw yfinance rows were reviewed before being written: adjusted close equals close on that date for all four tickers.

**Trade-offs.**
- yfinance is an unofficial, free source. That's acceptable for a learning project; it would not be for anything real.
- A single day's close is noisy. NVDA rose 11.8% the next day, so NVDA's verdicts are sensitive to the date chosen.
- Prices are 43–300 days newer than the filings, so price and fundamentals describe different moments.

### 3.4 Don't correct the data packs; record the gaps

**Decision.** The XBRL data packs are used as fetched. Each is compared with
its 10-K on five lines: revenue, net income, cash, total debt and shares.
Mismatches and untagged lines go in `notes/<TICKER>.md`. The only edit to a
pack is filling in the `price:` line.

**Why.** Pack errors are exactly what the agent must handle. If we silently
fixed them, the baseline would look better than the pipeline really is, and we
would lose the test cases.

**What the check found:**

| Ticker | Pack problem | Size |
|---|---|---|
| AAPL | Total debt leaves out commercial paper | 78,114 vs 80,111 ($M) |
| NVDA | Shares come from a 10-Q not in inputs | 24,000M vs 24,304M in the 10-K |
| MU | Debt leaves out finance leases; net cash leaves out long-term investments | Net cash understated by $27.6B |
| COF | "Revenue" is a fee sub-line; "debt" is short-term borrowings only; no bank metrics | 8,062 vs 53,434; 1,087 vs 51,000 ($M) |

**Trade-off.** Each analysis has to explain the discrepancy and say which value
it used (the 10-K, as the primary source). That makes outputs longer, but the
reasoning is visible.

**Design implication for the agent:** structured XBRL facts can't be trusted
on their own. The agent needs a reconciliation step that checks key tagged
figures against the filing's statements and prefers the filing.

### 3.5 Every number carries a source

**Decision.** Each number in a memo has one of these labels:
- a filing location (section, table or line);
- the dated price source;
- **ASSUMPTION** (chosen by the analyst, with a reason);
- **not in inputs**.

Review marks anything else **UNSOURCED** in `notes/`.

**Why.** This is the project's core quality bar (see §1).

**What the baselines taught:**
- Unsourced claims slip in even under strict rules. In one baseline a detail recalled from memory (a date for COF's misclassification issue) made it into a draft and had to be replaced with the 10-K's own wording. The agent needs a mechanical check, not just an instruction.
- Arithmetic is a separate failure mode from sourcing. Several composite values, sensitivity-grid claims and probability-weighted targets were wrong on first pass and were caught by recomputing them in a script. **The agent should compute numbers in code, not in prose.**

### 3.6 Sector-appropriate methods instead of one template

**Decision.** Methods are chosen per business type, following InvestSkill's
own guidance:

| Ticker | Primary valuation | Why |
|---|---|---|
| AAPL | 10-year DCF | Stable FCF |
| NVDA | DCF with wide scenarios | Growth uncertainty dominates |
| MU | DCF on an explicit cycle path (boom, downturn, recovery) | Growing from peak FCF overvalues a cyclical |
| COF | Residual income + justified P/TBV; bank KPIs (CET1, NIM, efficiency, NCO) | FCF and EV/EBITDA mean nothing for a bank |

**Trade-off.** Outputs are less uniform, so they are harder to compare and to
evaluate automatically. The spec will need a common core (thesis, sources,
signal, invalidation triggers) plus sector-specific sections.

### 3.7 Output format: provenance header, signal box, JSON footer

Every output starts with:
- the date, skill name and input files;
- a `Data & Sources` block giving the as-of date, source, retrieval path and confidence.

It ends with a fixed signal box and a one-line JSON footer.

**Why.** The header makes provenance the first thing a reader sees. The JSON
footer lets runs be compared by script without parsing prose.

**Trade-off.** The signal fields (BULLISH, score 0–10) suggest more precision
than the analysis supports. Different skills also emit *conflicting* signals
from the same inputs:
- AAPL: stock-eval NEUTRAL 4.8 vs stock-valuation BEARISH 3.2.
- MU: stock-eval NEUTRAL 4.3 vs stock-valuation BEARISH 3.5.
- COF: bear-case weighted target $124 vs stock-valuation $154.

The memo spec must decide whether the agent emits one reconciled view or keeps
the separate perspectives and explains the disagreement. Part of this is now
decided: the agent emits a valuation view, not a signal or an action (§3.8).

### 3.8 A valuation view, not a buy/hold/sell call

**Decision.** A memo ends with one valuation view (undervalued, about fair or
overvalued), its reason, and the range of values it rests on. It gives no
buy, hold or sell call, action, signal, score or price target. The spec checks
this automatically (`spec/memo-spec.md`, check C6).

**Why.**
- The project is educational, not financial advice (§1 non-goals). A buy, hold or sell call is exactly what advice looks like.
- A call can't be traced to the filing. Whether to buy depends on the reader's horizon, cost basis, position size, taxes and risk tolerance, none of which is in the inputs. A view can be traced to sourced numbers.
- It removes the false precision noted in §3.7 (scores such as 4.8 vs 3.2).

**Trade-offs.**
- The memo is less directly actionable. The README's "Reading a valuation view" section explains how a reader can turn a view into their own decision.
- Comparing runs gets harder without a numeric score. The three-level view is still machine-readable, and the reasoning is in the prose.

### 3.9 Staleness cutoff: 130 days, tied to filing deadlines

**Decision.** Every memo states the gap in days between the 10-K period end and
the price date. A staleness warning is required when the gap is more than
**130 days**.

**Why 130.** The warning exists to tell the reader that newer results exist
than the 10-K figures its multiples use. Large filers must file a 10-Q within
40 days of quarter end, so the first newer filing appears about one quarter plus 40 days
(about 130 days) after the 10-K period ends. Before that, the memo is as
current as public data allows.

**Options considered** (gap at the 2026-12-16 price date):

| Ticker | Days | Newer 10-Q already filed? | 90-day rule | 130-day rule |
|---|---|---|---|---|
| AAPL | 81 | No | not flagged | not flagged |
| MU | 104 | No (Q1 FY2027 10-Q due mid-January) | **flagged wrongly** | not flagged |
| NVDA | 325 | Yes, three | flagged | flagged |
| COF | 350 | Yes, three | flagged | flagged |

A round 90-day cutoff flags MU, whose data is as fresh as possible. The 130-day
rule matches the filing reality for all four.

**Trade-offs.**
- It approximates the deadlines for large filers. Smaller companies get 45 days for a 10-Q, so the rule is a few days early for them. That's acceptable for this project.
- It is a date rule, not a check of EDGAR for newer filings. Checking EDGAR would be exact but would break the frozen-inputs rule (§3.2). The inputs now include 10-Qs (§3.2), but `edgar_facts` still reads only 10-Ks, so multiples still use 10-K figures and the gap still counts from the 10-K. Revisit this rule once memos can use 10-Q figures in valuations.

### 3.10 Scoring: verifier rules gate, rubric items score

**Decision.** The 10 verifier rules are pass/fail gates, and all must pass. The
5 rubric items are scored 2, 1 or 0 each. The rubric passes with no 0 and a
total of at least 8 of 10. A memo passes only if both pass. Results are
recorded in parts (e.g. `verifier 10/10 · rubric 8/10 · partial: C11, C13`).

**Why.**
- Verifier rules test the project's core promise (§3.5). Averaging them with judgment items would let a memo with an invented number pass on good writing.
- Rubric items are judgment calls. Scoring them with partial credit avoids failing memos on small labeling issues.
- Recording the parts shows whether an agent version improved, which one pass/fail hides.

**Options considered.**
- *One weighted score over all checks.* Rejected: it lets sourcing failures be offset.
- *All checks pass/fail, no partials.* Rejected: almost every memo would fail on minor issues, and the results would carry little information.
- *No 0s and at least 8 of 10.* Chosen as a starting point.

**Trade-offs.**
- The 8-of-10 bar is a guess until real agent memos are graded. It is to be revisited then.
- An LLM judge for the rubric can drift or be lenient. The mitigation is to grade the four baseline memos by hand first and use the judge only once it agrees. From the notes, expect COF to be weak on C12 and C14 (card charge-off rate), MU partial on C13 (inventory level) and AAPL partial on C11 (buyback basis).

### 3.11 `edgar_facts`: our own lookup for reported figures

**Decision.** We wrote a small library, `edgar_facts/`, on top of the
EdgarTools Python library. Its one public function, `get_facts(ticker,
concept, periods)`, returns either a figure with its full source or an explicit
"missing" record with the reason. The verifier will import it directly.
`mcp_server.py` offers the same function to the agent as a tool.

#### Background: what XBRL is

Since about 2009, US public companies have had to file their financial
statements in a form software can read, as well as in prose and tables. The
format is **XBRL** (eXtensible Business Reporting Language). In today's
version, *Inline* XBRL, the machine-readable tags sit invisibly inside the same
web page people read. Where Apple's 10-K shows "478,834", the tag around it says:

| Part | Value | Why it's needed |
|---|---|---|
| Line name | `us-gaap:RevenueFromContractWithCustomerExcludingAssessedTax` | Says what the number measures |
| Period | 2025-09-28 to 2026-09-26 | The same line appears for three years |
| Unit and scale | US dollars, in millions | 478,834 alone could be anything |
| Breakdown | none, so the whole company | The same line is also reported for iPhone, Services and so on |

XBRL calls such a tagged value a **fact**. It calls the breakdown a *dimension*.

Line names come from shared dictionaries called **taxonomies**. `us-gaap` covers
accounting lines, and `dei` covers facts about the filing itself, such as the
share count on the cover. A company can also define its own lines: Capital
One's CET1 ratio is tagged with the prefix `cof`.

#### Why we have a fact model

`Fact` in `edgar_facts/models.py` mirrors that idea: a number is never passed
around without its unit, exact period, filing ID (**accession number**) and line
names. There are two reasons:

- **Checking.** §3.5 says every number needs a source. The EdgarTools MCP server returned mostly correct numbers, but none carried its own filing ID or line name, so code couldn't check them (`notes/edgartools-benchmark.md`, answers 2 and 4). At best, `edgar_read` gives one filing ID for a whole response.
- **Honest gaps.** `MissingFact` is a separate record because silent gaps caused most of the errors we found. The data pack left Apple's commercial paper out of "total debt" without a flag on the number itself. A missing record names the lines tried and the reason, so nothing can be filled in quietly.

Network failures raise an error instead. "The SEC didn't answer" must never be
read as "the company didn't report it".

#### Why we have concepts

A **concept** is our own name for a measure, such as `revenue` or `total_debt`.
XBRL also uses the word "concept", for a single tag; in our code those are
called *lines*. We need our own layer because the shared dictionary has
thousands of lines and companies choose among them differently:

| Question | AAPL | NVDA | MU | COF |
|---|---|---|---|---|
| Revenue | `RevenueFromContract...` | `Revenues` | `RevenueFromContract...` | `InterestIncomeExpenseNet` + `NoninterestIncome` |
| Total debt | commercial paper + current + long-term debt | `DebtCurrent` + `LongTermDebtNoncurrent` | `DebtAndCapitalLeaseObligations` | `DebtAndCapitalLeaseObligations` |

The same line can also mean different things. For Apple,
`RevenueFromContractWithCustomerExcludingAssessedTax` is all revenue. For
Capital One it is only fees: 8,062 of 53,434 ($M). Using it for both is exactly
the data pack's COF error.

`edgar_facts/concepts.py` records these choices as data. Each concept has an
ordered list of recipes, where a recipe is one line or a sum of lines. Banks
have their own map with no fallback to the general one, because a bank earns
interest on loans rather than selling goods.

#### Rules that keep a figure safe to use

- **Sums must be complete.** If one part is absent, the result is "missing", not a total that is too low.
- **Whole company only, exact period only.** A segment's or a nearby period's value is never used instead.
- **One filing per figure,** the newest 10-K that has it. Balance sheets cover only two years, so a third year comes from the previous 10-K, and the record says so.
- **Disagreement is reported.** If a filing gives two different values, or a bank's sum differs from its own tagged total, neither is returned. Copies that differ only by rounding count as equal.

**Options considered.**
- *Use the EdgarTools MCP server as is.* Rejected: no provenance for each value, and basic EPS and later share counts were returned without a warning. Its text tools (`edgar_read`, `edgar_notes`) do show most values, including segments and bank metrics, but only as text that code would have to parse.
- *Use EdgarTools' standardized statements in Python.* Rejected: the mapping is outside our control, and we would have to check it for every company anyway.
- *Let the model pick the XBRL line.* Rejected: the choice would vary between runs and couldn't be tested.

**Trade-offs.**
- The map is built by hand and tested on four companies. Another company may get "missing" until its lines are added. That is the intended failure: visible, not wrong.
- The bank map comes from COF alone, and its CET1 line is COF's own.
- "Total debt" isn't defined identically everywhere: MU's and COF's line may include finance leases, while Apple's sum doesn't. `lines` shows which was used.
- It reads from the SEC, not from `data/`, which bends §3.2. Passing `as_of` fixes which filings are visible, and the accession number shows which one was used.

**Not covered yet:** quarters (10-Qs), segments, and figures that appear only in
the text. Net interest margin, charge-off rates and tangible book value per
share still need a check against the filing's text.

**Tests.** 51 hand-checked values from `notes/` are run both against saved
filings (offline) and live. They were read from the 10-Ks by hand, so they check
the library independently.

#### Further reading

- XBRL International: [An introduction to XBRL](https://www.xbrl.org/the-standard/what/an-introduction-to-xbrl/), [Inline XBRL](https://www.xbrl.org/the-standard/what/ixbrl/) and the [glossary](https://www.xbrl.org/guidance/xbrl-glossary/)
- SEC: [Structured data](https://www.sec.gov/data-research/structured-data), [Inline XBRL](https://www.sec.gov/data-research/structured-data/inline-xbrl) and the [standard taxonomies](https://www.sec.gov/data-research/standard-taxonomies)
- SEC: [EDGAR data APIs](https://www.sec.gov/search-filings/edgar-application-programming-interfaces) and [industry (SIC) codes](https://www.sec.gov/search-filings/standard-industrial-classification-sic-code-list), which we use to recognize banks
- Investor.gov: [How to read a 10-K](https://www.investor.gov/introduction-investing/getting-started/researching-investments/how-read-10-k)
- [EdgarTools documentation](https://edgartools.readthedocs.io/en/latest/) and the [Model Context Protocol](https://modelcontextprotocol.io/)

### 3.12 `filing_search`: finding passages in the filings

`edgar_facts` answers "what was the figure?". It can't answer "why did the
margin rise?". For that, the agent needs the right passage out of thousands,
because whole filings don't fit in a prompt.

For the modules and workflows, with diagrams, see [filing-search.md](filing-search.md).
This section gives the reasons behind them.

**How it works.** Each filing is cut into passages. An embedding model turns each
passage into a list of numbers, so that similar meanings lie close together. A
question gets the same treatment, and the search returns the closest passages.

**Decisions.**

| Decision | Why | Cost |
|---|---|---|
| Two splitters, compared | Tests whether structure is worth the extra code | The structured one relies on guesses about headings that hold for these filings |
| Read the .txt files, not the HTML | Citations are line numbers in the .txt, and the raw HTML isn't in the repo | Headings and tables must be recognized from their shape |
| bge-small-en-v1.5, through FastEmbed | Runs locally with no API key, and needs no PyTorch | A small model; a larger one may rank better |
| A copy of the model's tokenizer in the repo (MIT license) | Passages are measured exactly as the model will, offline | 0.7 MB, and it must match the model. A test marked `model` checks this |
| 512 tokens at most, added text included | The model ignores anything beyond that without a warning | Long tables and paragraphs are split |
| A line with company, form, period and section before each structured passage | A passage rarely says whose it is or when | It uses some of the 512 tokens. Added text never counts as finding an answer |
| One index per company | A question is about one company, and others can't crowd it out | No search across companies |
| LlamaIndex, with a stand-in LLM | Handles storage, search and filters. The stand-in makes sure no paid model is called | A large dependency for what is used |
| Any number of 10-Ks per company. A 10-Q or release counts its fiscal year from the latest 10-K year end before it | Next year's 10-K can be added beside this one, and each citation shows its year | Two years of near-identical text compete for the same places. There is no filter by year yet |
| Refuse the same accession number twice, or two filings with the same form and period | Their passages would be counted twice, or their citations couldn't be told apart | You have to remove one by hand |
| An index stores a fingerprint of its passages | A search refuses an index that no longer matches the filings or code | Loading takes a moment longer |

**Questions are embedded as plain text.** We use the integration's separate method
for questions, but for this model FastEmbed adds nothing to them. A test marked
`model` fails if a new version starts to.

**NVDA's Item 8** only points to Item 15, where the statements are. Passages from
there are labelled "Item 15 Financial Statements".

#### Question rewriting and reranking

Most misses ranked the right passage too low, so two steps were added. Each can
be switched on or off.

- **Rewriting** adds the filing's words to the question before the index is
  searched: "How much did it write off?" also searches for "net charge-offs".
- **Reranking** has a second model read each of the best 50 passages next to the
  question and reorder them. It can't bring back a passage that isn't among the 50.

| Decision | Why | Cost |
|---|---|---|
| Rewrite with rules, not an LLM | Free, repeatable and testable | It only knows the phrases it was given |
| Add terms, never replace the question | A wrong term does less harm | The added words pull the search away from the question a little |
| Take abbreviations from each company's own filings | No list to maintain. A name counts only if its first letters spell the abbreviation | Names that don't spell out, such as LPDDR for "Low-Power DRAM", are left out |
| A short glossary of general terms, `glossary.toml` | You can read and correct it | I wrote it, and I knew "write off" was a miss. See lesson 2 |
| Show what was searched (`Result.searched`) | You can see what was added | None |
| Rerank 50 candidates, not 20 | Three of the first eight misses ranked 23, 55 and 82 | Slower |
| Two models compared, both Apache-2.0: MiniLM (small) and bge-reranker-v2-m3 (large) | Both run locally without PyTorch. The jina v2 model was ruled out by its non-commercial license | About 700 MB of downloads |
| Cut a passage into overlapping parts when it doesn't fit the reranker, and keep the best score | The small model reads 512 tokens, question included, and drops the rest without a warning. The large one reads 8,192 | More to score |
| Score passages one at a time | The large model's scores moved by up to 0.36 depending on what else was in the batch | None; it was no slower |
| The reranker reads the question as asked | Keeps it a check on the added terms. Fixed before scoring | It may have been the wrong choice (see the notes) |

**Defaults.** Rewriting is on, and so is the large reranker.

- **Evidence.** Over all 40 questions, rewriting with the large reranker puts 22 answers in the top 5, against 17 with rewriting alone. It gained 10 and lost 5. It did as well or better on each of the three sets: 8 against 6 on the original 13, 8 against 8 on the 20 new ones, and 6 against 3 on the owner's 7.
- **Cost.** About 5 seconds per search instead of an instant, and a 570 MB download. That matters little to an agent writing a memo. `reranker=None`, or `--reranker none`, gives a fast search.
- **Doubts.** The sets are small, one of them is still a draft, and some good answers drop far down (one from rank 2 to 33). It still misses 18 of 40, so search is not reliable yet.
- **Rewriting** raised the 20 new questions from 6 to 8 by itself, but changed none of the owner's. With the large reranker it changed no top-5 count, except one more answer on the original questions when only 10-Ks are searched. It stays on because it costs nothing and can lift an answer into the 50 passages that are reranked.
- **To undo it,** set `RERANKER` in `filing_search/settings.py` to `None`.

It was off at first, because on the 20 new questions alone it did no better than
rewriting. The owner's questions tipped the balance.

**Questions in several parts** count as found only when the top 5 together hold
every part. Partial finds are counted apart, and parts that the filings don't
answer are recorded, not scored.

Scores are in [notes/filing-search.md](../notes/filing-search.md).

**Result of comparing the splitters.** No clear winner: structured found 5 of 13 answers in the top 5, naive
4 of 13. Ranking is the weak point, above all for tables. Structured is the
default because its passages keep tables whole and name the right Item. Details
and next ideas are in [notes/filing-search.md](../notes/filing-search.md).

## 4. Lessons learned

What the work up to Week 8 has shown, with the evidence and what to do about it.

**Measuring**

1. **Fix the rule and the questions before seeing a score.** The hit rule was committed before the first run. Counting "close enough" answers afterwards would have put the naive splitter ahead (6 of 13 against 5). *Practice:* commit the rule first, and keep every run.
2. **A holdout set only works if nothing leaks from it.** I wrote the 20 new questions and then the glossary, and 14 glossary phrases copied the questions' wording. Rewriting seemed to lift top-5 answers from 6 to 11 of 20; without those phrases it was 8. *Practice:* have someone else write the test questions, or write them last, and check for overlap with a test. The owner's questions bore this out: rewriting changed none of them.
3. **Look at what got worse, not only at the total.** The large reranker raised the top-5 count from 6 to 8 of 20, but moved one answer from rank 1 to 10 and another from 2 to 33. On the next 7 questions it gained three and lost none. *Practice:* list the losses for every change, and judge on more than one set.
4. **Report a strict and a loose count.** On the first 13 questions the naive splitter had 4 strict hits, but touched the right lines 9 times. One number would have hidden that. *Practice:* show both, and say which one decides.
5. **Read the misses.** Reading them, not the score, showed that Apple's iPad paragraph was labelled "Mac". *Practice:* open a few failures after every run.

**Searching filings**

6. **Search by meaning still misses different wording.** "Write off" ranked the net charge-off table 23rd; adding the filing's term put it first. The gap is in the question: rewriting changed nothing for questions already in filing language. *Practice:* ask in the filing's words, and let the agent try again with other words.
7. **Tables need their headings, and even then they are hard to find.** A quarter of the passages are mostly figures, but they took only 1 of the 25 top-five places on the original table questions. *Practice:* keep tables whole, and don't rely on search for figures.
8. **Take figures from structured data, and the reasons from the text.** `edgar_facts` returns a figure with its source or says it's missing. Search put at most 4 of 10 new table answers in the top 5, whatever the settings. *Practice:* `edgar_facts` for reported figures, search for the text around them.
9. **A score doesn't show that an answer is missing.** A question with no answer in the filings got the highest similarity of all (0.85). The rerankers' scores didn't separate such questions either. *Practice:* check that a passage answers the question before using it.

**Handling data**

10. **A gap must be visible.** The data pack left $1,997M of Apple's commercial paper out of total debt without a warning, and gave Capital One's revenue as $8.1B instead of $53.4B. *Practice:* return "missing" with a reason, never a substitute.
11. **Check which figure a name returns.** Asked for `eps`, the EdgarTools server gave Apple's basic EPS of $9.01, unlabelled, not the diluted $8.98. Capital One's whole-company charge-off rate (3.30%) was used for its cards (5.09%). *Practice:* name the basis, period and scope of every figure.
12. **Models cut long input without saying so.** Both the embedding model and the small reranker stop at 512 tokens. *Practice:* measure with the model's own tokenizer, and test the limit.

## 5. Known limitations of the baseline

- **Discount rates are assumed.** No risk-free rate, beta or equity risk premium is in the inputs, so every valuation verdict depends on an assumed WACC or cost of equity. Sensitivity grids show how much.
- **Partial reads of long filings.** COF's 10-K is about 12,000 text lines, and the digest is based on selected sections, which it says. The agent needs a deliberate strategy for locating sections; reading everything won't fit.
- **One run per skill.** Model output varies between runs, and we have not measured how much.
- **Skill instructions loaded once.** The four skills were invoked for AAPL, and the same instructions were applied to the other tickers in the same session. That's equivalent in content but not a fresh run per ticker.
- **The Market data table's "Price" row** in each pack is still blank; only the `price:` line was filled.

## 6. Environment notes

- Node 16 on the dev machine is broken (a missing ICU library), so the fetch scripts need Node 18+.
- yfinance was run from a temporary virtual environment outside the repo. `Pipfile` declares Python 3.12 and the packages `edgar_facts` needs. If price fetching becomes a repo script, yfinance belongs in `Pipfile`.
- `EDGAR_USER_AGENT` lives only in the shell environment. `scripts/fetch.sh` refuses to run without it.
- `EDGAR_IDENTITY` is the same thing for EdgarTools, and `edgar_facts` refuses to run without it. It also stays out of the repo.

## 7. Next steps

1. Finish `notes/<TICKER>.md` (right, wrong, missing, UNSOURCED) for all 16 baselines.
2. Finish `spec/memo-spec.md`. Drafted 2026-12-18 with required sections, sourcing rules, common failures, 15 checks and scoring (§3.8–3.10). Still to add: the reconciliation step for structured data and numbers computed in code.
3. Done 2026-12-31: the inputs add 10-Qs and earnings releases (§3.2), and `filing_search` finds passages in them (§3.12). Question rewriting and reranking helped a little; it still misses more than half the time, so the agent must not rely on it alone.
4. Build the agent with `setting_sources=[]`, adapting prompts into `prompts/` with attribution and InvestSkill's `LICENSE`.
5. Evaluate the agent against the spec and against the baselines on the same frozen inputs.
