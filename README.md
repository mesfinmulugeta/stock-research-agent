# stock-research-agent

A learning project: an AI agent that writes **sourced** stock research memos
from SEC EDGAR filings.

> Educational only. Nothing here is financial advice.

## Status

**Phase: baseline (Week 7).** There is no agent code yet.

This phase produces baseline memos with a third-party prompt library
([InvestSkill](https://github.com/yennanliu/InvestSkill)), reviews them, and
turns what we learn into a memo spec (`spec/memo-spec.md`). The agent will
later be built and evaluated against that spec.

| Done | In progress |
|---|---|
| Inputs fetched for 4 tickers | Reviewing baselines (`notes/<TICKER>.md`) |
| Data packs checked against the 10-K, gaps recorded | Writing the memo spec |
| 16 baseline outputs (4 skills × 4 tickers) | |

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
data/filings/<TICKER>/       10-K text and metadata (inputs, from fetch-edgar.js;
                               raw .htm is gitignored, see .gitignore)
data/fundamentals/<TICKER>/  XBRL data pack, .md and .json (inputs, from fetch-fundamentals.js)
baseline/<TICKER>/           InvestSkill outputs, one file per skill:
                               stock-eval.md (main baseline), 10k-digest.md,
                               bear-case.md, stock-valuation.md
notes/<TICKER>.md            review of each baseline: right, wrong, missing, UNSOURCED
spec/memo-spec.md            the memo spec (main deliverable of this phase)
scripts/fetch.sh             fetches all inputs for one ticker
docs/design.md               design decisions and trade-offs
CLAUDE.md                    working rules for Claude Code in this repo
```

## Setup

You need:

- **Node 18+** for the fetch scripts. Node 16 does not work.
- **Python 3.12** (`Pipfile`). Only used for fetching prices.
- **The InvestSkill clone** at `../InvestSkill`, next to this repo. It is read-only: never edit it or write into it.
- **The InvestSkill Claude Code plugin** `us-stock-analysis`, installed at local scope (this repo only). It is enabled in `.claude/settings.local.json`, which is gitignored, so after cloning install and enable the plugin yourself.
- **`EDGAR_USER_AGENT`** set in your shell. The SEC requires a name and contact email. Never write its value into any file in this repo.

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
