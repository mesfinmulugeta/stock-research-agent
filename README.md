# stock-research-agent

A learning project: an AI agent that writes **sourced** stock research memos
from SEC EDGAR filings. Educational only. Nothing here is financial advice.

## Status

**Phase: filing search (Week 8).** The baseline is done. There is no agent yet,
but `edgar_facts/` can look up reported figures with their sources, and
`filing_search/` can find passages in the filings for a question.

The baseline phase produced baseline memos with a third-party prompt library
([InvestSkill](https://github.com/yennanliu/InvestSkill)), reviewed them, and
turned what we learned into a memo spec (`spec/memo-spec.md`). The agent will
later be built and evaluated against that spec.

| Done | In progress |
|---|---|
| Inputs fetched for 4 tickers | Reviewing baselines (`notes/<TICKER>.md`) |
| Data packs checked against the 10-K, gaps recorded | Writing the memo spec |
| 16 baseline outputs (4 skills × 4 tickers) | |
| `edgar_facts` library and MCP server | |
| `filing_search`: splitting, question rewriting and reranking, scored on three question sets | |

See [docs/design.md](docs/design.md) for the design decisions and trade-offs.

## Stocks under study

| Ticker | Role | Why it's in the set |
|---|---|---|
| AAPL | steady | Mature, predictable cash flows: the easy case |
| NVDA | growth | Valuation depends on long-horizon growth assumptions |
| MU | cyclical | Peak-cycle earnings trap naive valuation |
| COF | financial | A bank: generic company metrics don't apply |

## Layout

```
data/filings/<TICKER>/       text and metadata of the 10-K (from fetch-edgar.js), and
                               of the 10-Qs filed after it and the latest earnings
                               release (from scripts/fetch_filings.py);
                               raw .htm is gitignored, see .gitignore
data/fundamentals/<TICKER>/  XBRL data pack, .md and .json (inputs, from fetch-fundamentals.js)
baseline/<TICKER>/           InvestSkill outputs, one file per skill:
                               stock-eval.md (main baseline), 10k-digest.md,
                               bear-case.md, stock-valuation.md
notes/<TICKER>.md            review of each baseline: right, wrong, missing, UNSOURCED
notes/edgartools-benchmark.md  EdgarTools' MCP server vs the hand-checked numbers
spec/memo-spec.md            the memo spec
edgar_facts/                 looks up reported figures, each with its source
mcp_server.py                offers edgar_facts to an AI agent as a tool
filing_search/               finds passages in the filings for a question
filing_search/glossary.toml  finance terms added to a question before searching
evals/filing_questions.json  15 test questions for filing_search, with answers
evals/filing_questions_holdout.json  20 more, drafts, used to choose the defaults
evals/filing_questions_mes.json  the project owner's own 8 questions
docs/filing-search.md        how filing_search works: its parts and workflows, with diagrams
notes/filing-search.md       how well each kind of search did, and why it missed
tests/                       tests for edgar_facts, filing_search and the scripts
scripts/fetch.sh             fetches the 10-K and data pack for one ticker
scripts/fetch_filings.py     fetches the 10-Qs and earnings release
docs/design.md               design decisions, trade-offs and lessons learned
CLAUDE.md                    working rules for Claude Code in this repo
```

## Setup

You need:

- **Node 18+** for the fetch scripts. Node 16 does not work.
- **Python 3.12.** Run `pipenv install --dev` for `edgar_facts`, `filing_search` and their tests.
- **The InvestSkill clone** at `../InvestSkill`, next to this repo. It is read-only: never edit it or write into it.
- **The InvestSkill Claude Code plugin** `us-stock-analysis`, installed at local scope (this repo only). It is enabled in `.claude/settings.local.json`, which is gitignored, so after cloning install and enable the plugin yourself.
- **`EDGAR_USER_AGENT`** and **`EDGAR_IDENTITY`** set in your shell, for the fetch scripts and for `edgar_facts`. Both hold the name and contact email the SEC requires. Never write their values into any file in this repo.

No paid services and no API keys are used.

## Usage

### 1. Fetch inputs

```bash
export EDGAR_USER_AGENT="Your Name you@example.com"   # in your shell profile, not the repo
scripts/fetch.sh AAPL
```

This writes the latest 10-K to `data/filings/AAPL/` and the data pack to
`data/fundamentals/AAPL/`. The script passes absolute `--out` paths, so
nothing is written into `../InvestSkill`.

```bash
python scripts/fetch_filings.py AAPL
```

This adds the 10-Qs filed after the latest 10-K and the latest earnings release, up
to 2026-12-16. AAPL and MU had no newer 10-Q by then.

### 2. Fill in the price

The data pack leaves `price:` blank. Fill it with the **closing price on
2026-12-16** for every ticker, fetched from a real source (yfinance), never
from memory. Record the date and the source next to the value:

```
price: 326.57  # close 2026-12-16, unadjusted, source: Yahoo Finance via yfinance 1.9.0, fetched 2026-12-17
```

### 3. Run the baseline skills

In Claude Code, from this repo:

```
/us-stock-analysis:stock-eval AAPL
/us-stock-analysis:10k-digest AAPL
/us-stock-analysis:bear-case AAPL
/us-stock-analysis:stock-valuation AAPL
```

Rules for each run:

- Use only the files in `data/`.
- Save each output to `baseline/<TICKER>/<skill>.md`.
- Start each output with the date, the skill name and the input files used.

### 4. Review

Record what each baseline got right, wrong and missing in `notes/<TICKER>.md`.
Mark any number without a source as **UNSOURCED**.

### 5. Look up reported figures

```python
from edgar_facts import get_facts

[debt] = get_facts("AAPL", "total_debt", as_of="2026-12-16")
debt.value       # 80111000000
debt.accession   # '0000320193-26-000026'
debt.lines       # the three XBRL lines that were added up
```

A figure that can't be found comes back as a record with `status="missing"`
and a reason, never as a similar number. `edgar_facts/concepts.py` lists what
can be looked up, and [docs/design.md](docs/design.md) §3.11 explains XBRL and
the choices behind it.

```bash
pytest                  # offline, about 10 seconds
pytest -m integration   # the same values, live from the SEC
python mcp_server.py    # the MCP server, for an AI agent to connect to
```

### 6. Search the filings

Build the indexes once, and again whenever the filings or the splitting code
change. The first run downloads a small embedding model (67 MB). It runs on
your computer, with no API key.

```bash
python -m filing_search.build
```

```bash
python -m filing_search NVDA "How much of revenue came from networking?"
```

Each passage comes with a citation, such as
`[10-Q 2026-09-30, Part I Item 2, l.2327-2361]`. Add `--only-10k` to leave out
10-Qs and earnings releases. A search always returns something, even when the
filings have no answer, so read the passage before using it.

The first line shows what was searched. Filing terms are added to your question,
such as "net charge-offs" for "write off"; `--no-rewrite` turns that off.

A second model then rereads the best 50 passages and reorders them. This takes
about 5 seconds, on top of a few to start up, and finds more answers. For a fast search, turn it off with
`--reranker none`, or use `--reranker small` (about half a second). The first
search downloads the model (570 MB, once) and says so.

```bash
python -m filing_search COF "How much did it write off?" --reranker none
```

```bash
python -m filing_search.score   # score every kind of search, about 20 minutes
pytest -m model                 # tests that need the real models
```

[docs/filing-search.md](docs/filing-search.md) shows how the parts work together.
The results are in [notes/filing-search.md](notes/filing-search.md), and
[docs/design.md](docs/design.md) §3.12 explains the choices. Its section 4 lists the lessons learned.

## Rules

- Note the source of every number in a memo.
- Don't correct the data packs. A pack that disagrees with its 10-K is a finding: record it in `notes/`.
- COF is a bank, and the fundamentals script reads standard company statement lines. Gaps in its pack are noted, not worked around.
- Never change InvestSkill files.

## Reading a valuation view

The memos end with a **valuation view** (undervalued, about fair or
overvalued), not a buy, hold or sell call. A view judges the price against
the evidence. A call is advice about what *you* should do, and that depends
on things a memo can't know: your time horizon, what you paid, how big the
position is in your portfolio, your taxes and how much risk you can take.

To turn a view into your own decision, look for these in the memo:

1. **What the price assumes.** A reverse DCF shows the growth the price needs.
   Compare it with the company's history and its cycle. AAPL's price needs
   about 15% FCF growth for five years, which is FY2026's growth rate, and
   that year was helped by an iPhone cycle and one-off tariff refunds.
2. **A range, not one number.** Bear, base and bull values tell you how much
   the answer depends on assumptions. A price far below the bear case
   leaves a margin of safety. A price above the bull case needs everything
   to go right.
3. **The quality of the earnings the valuation starts from.** Peak-cycle or
   one-off profits flatter multiples. MU looks cheap at 10.8x trailing
   earnings, but they are record-peak earnings. Its cycle-aware DCF gives
   about $527 against a price of $801.79.
4. **How old the data is.** NVDA's and COF's financials are 325 and 350
   days older than the price, so their multiples compare today's price with
   last year's business.
5. **The size and balance of the risks.** What does the downside look like
   if the main risk happens, compared with the upside if it doesn't?
6. **What would change the view.** Good memos give measurable triggers,
   such as a margin floor, a growth rate or a price level. These are what
   you would watch after deciding.

As a rough frame for learning, not advice: a price well below the range of
values, on sound earnings, leans toward buying. A price inside the range
leans toward holding if you own the stock. A price above the range, or one
that needs implausible assumptions, leans toward selling or staying away.
Your own circumstances then decide.

## Credits and license

[InvestSkill](https://github.com/yennanliu/InvestSkill) by yennanliu (MIT
license) supplies the analysis prompts and the fetch scripts. It is used as a
reference and baseline; it is not part of this repo's code.

Later phases will adapt some InvestSkill prompts into `prompts/`. Each adapted
file will name the skill it came from, and InvestSkill's `LICENSE` (with its
copyright notice) will be added to this repo at that point, as the MIT
license requires.
