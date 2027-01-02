# stock-research-agent

Learning project: an AI agent that writes sourced stock research memos from
SEC EDGAR filings. Educational only, not financial advice.

## Status
Done: baseline (baseline/, notes/) and EDGAR tools (Week 7). The benchmark
(notes/edgartools-benchmark.md) found gaps in the EdgarTools MCP server, so we
built our own lookup, edgar_facts/, on the EdgarTools library (MIT license).
Filing search (Week 8): filing_search/, scored in notes/filing-search.md. It
finds too few answers to rely on yet.
Next: the verifier (spec/memo-spec.md, section 5), then the agent.

## edgar_facts
- get_facts(ticker, concept, periods, as_of=...) returns a Fact with its
  source, or a MissingFact with the reason. Never return a substitute value.
- Reported figures come from edgar_facts, not from the EdgarTools MCP server.
  The verifier imports edgar_facts directly.
- Pass as_of="2026-12-16" whenever a result must be repeatable.
- mcp_server.py stays thin: no logic of its own.
- To support a new line or company, add a recipe in edgar_facts/concepts.py
  with a test. If a new XBRL line is added, rerun tests/make_fixtures.py.
- tests/expected.py holds my hand-checked values. Never change one to make a
  test pass.
- Tests: `pytest` (offline); `pytest -m integration` (calls the SEC, needs
  EDGAR_IDENTITY). Run both after changing edgar_facts.
- Not covered yet: quarters, segments, and MD&A-only figures such as NIM and
  charge-off rates. Background and decisions: docs/design.md section 3.11.
- Never copy code from sec-edgar-mcp (AGPL); reading it for ideas is fine.

## filing_search
- search_filings(ticker, question, top_k, only_10k=..., rewrite=...,
  reranker=...) returns passages with citations. It always returns something,
  so read a passage before using it.
- Rebuild the indexes after changing a filing, a splitter or a setting:
  `python -m filing_search.build` (about 3 minutes). They live in .cache/.
- rewrite adds filing terms from filing_search/glossary.toml and the company's
  own abbreviations (on by default). reranker is "large" (the default,
  about 5 seconds), "small" or None (instant).
- `python -m filing_search.score` scores every variant on all three question
  sets (about 20 minutes). Don't tune settings to its questions, and don't change its
  hit rule to improve a result. Keep past runs in evals/results/.
- Never copy a test question's wording into the glossary. It happened once and
  inflated the score; a test now checks the holdout set.
- evals/filing_questions_holdout.json is a draft until I have checked it.
- evals/filing_questions_mes.json holds my own questions. Never tune to them.
- Tests: `pytest` uses a fake embedding; `pytest -m model` uses the real one.
- How the modules fit together: docs/filing-search.md. Update it when a module,
  function or workflow it names changes.
- No LLM and no API key. Background and decisions: docs/design.md section 3.12.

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
- data/filings/<TICKER>/       inputs: 10-Ks (from fetch-edgar.js; one per
                               company now, more are allowed), newer
                               10-Qs and the latest earnings release (from
                               scripts/fetch_filings.py)
- data/fundamentals/<TICKER>/  data pack from fetch-fundamentals.js (inputs)
- baseline/<TICKER>/           skill outputs, one file per skill:
                               stock-eval.md (main baseline), 10k-digest.md,
                               bear-case.md, stock-valuation.md
- notes/<TICKER>.md            my review: right, wrong, missing, unsourced
- notes/edgartools-benchmark.md  EdgarTools MCP server vs my numbers
- spec/memo-spec.md            the memo spec
- edgar_facts/                 sourced 10-K figures (library)
- mcp_server.py                edgar_facts as an MCP tool
- tests/                       tests and saved filing facts (fixtures/)
- docs/design.md               design decisions, trade-offs, lessons learned
- scripts/fetch.sh             fetches the 10-K and data pack for one ticker
- scripts/fetch_filings.py     fetches the 10-Qs and earnings release
- filing_search/               finds passages in the filings for a question
- docs/filing-search.md        how filing_search works: modules and workflows
- notes/filing-search.md       search results, and why it missed
- evals/filing_questions.json  test questions for filing search; the _holdout
                               file has the ones that decide defaults
- evals/results/               saved scoring runs

## Fetching inputs
- Never write into ../InvestSkill. Always pass --out with an absolute path:
  - fetch-edgar.js: --out is the parent folder; the script adds <TICKER>/
    node ../InvestSkill/scripts/fetch-edgar.js AAPL --form 10-K \
      --out "$PWD/data/filings"
  - fetch-fundamentals.js: --out is the target folder itself
    node ../InvestSkill/scripts/fetch-fundamentals.js AAPL --json \
      --out "$PWD/data/fundamentals/AAPL"
- 10-Qs and earnings releases: python scripts/fetch_filings.py AAPL
  Only filings made by 2026-12-16. Needs EDGAR_IDENTITY.
- EDGAR_USER_AGENT must be set in my shell. Never write its value into any
  file in this repo. The same goes for the identity EdgarTools sends to
  EDGAR (EDGAR_IDENTITY, needed by edgar_facts), including in any MCP server
  config committed here.
- Price: the fundamentals pack leaves "price:" blank. Fill it with the
  closing price on 2026-12-16 for every ticker, fetched from a real source
  (yfinance), never from memory. Record the date and source next to the
  price. Every valuation uses that price.

## Rules
- Run skills only on the files in data/, so every run uses the same inputs.
- Earnings releases and 10-Qs are unaudited. Prefer a 10-K or 10-Q figure over
  a release.
- The baselines saw only 10-Ks. Compare the agent with them only in a
  10-K-only setting.
- Save every skill output to a file, starting with the date, the skill
  name and the input files used.
- Never change InvestSkill files.
- No paid services, no API keys.
- Note the source of every number in a memo; mark any without a source
  UNSOURCED in notes/.
- COF is a bank: the fundamentals script reads standard company statement
  lines, so its data pack may be incomplete or odd. Note the gaps in
  notes/COF.md instead of working around them. That is a finding.

