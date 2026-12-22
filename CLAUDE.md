# stock-research-agent

Learning project: an AI agent that writes sourced stock research memos from
SEC EDGAR filings. Educational only, not financial advice.

## Current phase: EDGAR tools (Week 7)
Baseline is done (baseline/, notes/). Now:
1. Use the EdgarTools MCP server (MIT license) for filings and insider trades.
2. Benchmark its financial-facts tools against my hand-checked numbers in notes/.
3. Only if gaps remain: build our own get_financial_facts on the EdgarTools
   library (edgar_facts/ library + thin mcp_server.py). The verifier will
   import edgar_facts directly.
Never copy code from sec-edgar-mcp (AGPL); reading it for ideas is fine.

## InvestSkill (third-party, MIT license)
InvestSkill (github.com/yennanliu/InvestSkill) is a set of investment-
analysis frameworks written as prompts. It is our reference and baseline,
not part of our code. It is present in two forms:

- Plugin "us-stock-analysis", installed at local scope (this repo only).
  Call skills as /us-stock-analysis:<skill> <TICKER>.
  Skills used in the baseline phase (done): stock-eval, 10k-digest,
  bear-case, stock-valuation.
- Clone at ../InvestSkill, used only for its fetch scripts
  (scripts/fetch-edgar.js, scripts/fetch-fundamentals.js). Read-only:
  never edit it or write output into it.

Later phases adapt InvestSkill prompts into our own prompts/ folder.
Any adapted file must say which skill it came from, and the repo must
include InvestSkill's LICENSE (MIT requires the copyright notice).
The agent itself must never load the plugin (setting_sources=[]).

## Stocks under study
AAPL (steady), NVDA (growth), MU (cyclical), COF (financial)

## Layout
- data/filings/<TICKER>/       filings from fetch-edgar.js (inputs)
- data/fundamentals/<TICKER>/  data pack from fetch-fundamentals.js (inputs)
- baseline/<TICKER>/           skill outputs, one file per skill:
                               stock-eval.md (main baseline), 10k-digest.md,
                               bear-case.md, stock-valuation.md
- notes/<TICKER>.md            my review: right, wrong, missing, unsourced
- spec/memo-spec.md            the memo spec (main deliverable of this phase)
- scripts/fetch.sh             fetches all inputs for one ticker

## Fetching inputs
- Never write into ../InvestSkill. Always pass --out with an absolute path:
  - fetch-edgar.js: --out is the parent folder; the script adds <TICKER>/
    node ../InvestSkill/scripts/fetch-edgar.js AAPL --form 10-K \
      --out "$PWD/data/filings"
  - fetch-fundamentals.js: --out is the target folder itself
    node ../InvestSkill/scripts/fetch-fundamentals.js AAPL --json \
      --out "$PWD/data/fundamentals/AAPL"
- EDGAR_USER_AGENT must be set in my shell. Never write its value into any
  file in this repo. The same goes for the identity EdgarTools sends to
  EDGAR (EDGAR_IDENTITY), including in any MCP server config committed here.
- Price: the fundamentals pack leaves "price:" blank. Fill it with the
  closing price on 2026-12-16 for every ticker, fetched from a real source
  (yfinance), never from memory. Record the date and source next to the
  price. Every valuation uses that price.

## Rules
- Run skills only on the files in data/, so every run uses the same inputs.
- Save every skill output to a file, starting with the date, the skill
  name and the input files used.
- Never change InvestSkill files.
- No paid services, no API keys.
- Note the source of every number in a memo; mark any without a source
  UNSOURCED in notes/.
- COF is a bank: the fundamentals script reads standard company statement
  lines, so its data pack may be incomplete or odd. Note the gaps in
  notes/COF.md instead of working around them. That is a finding.

