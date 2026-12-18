# Design: stock-research-agent

Status: draft, written at the end of the baseline phase (Week 7), 2026-12-18.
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
- **Staleness.** The newest 10-K can be old. At the 2026-12-16 price date, NVDA's 10-K period had ended 325 days earlier and COF's 350 days earlier. Several outputs had to lower their confidence for this reason.
- **Missing context.** Things a human analyst would use are absent: peers, beta, consensus, the 52-week range and 10-Qs. Skills marked these "not in inputs". As a result, comparable-company analysis was skipped and every discount rate is an assumption.
- **Share counts.** Data packs sometimes cite share counts from a 10-Q that is not in the inputs (NVDA, COF). That breaks the "everything traceable to `data/`" rule in a subtle way.

**Open question.** Should the input set include the latest 10-Q? It would fix
most staleness at the cost of a second filing type to parse. It is the
likeliest change for the agent phase.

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
the separate perspectives and explains the disagreement.

## 4. Known limitations of the baseline

- **Discount rates are assumed.** No risk-free rate, beta or equity risk premium is in the inputs, so every valuation verdict depends on an assumed WACC or cost of equity. Sensitivity grids show how much.
- **Partial reads of long filings.** COF's 10-K is about 12,000 text lines, and the digest is based on selected sections, which it says. The agent needs a deliberate strategy for locating sections; reading everything won't fit.
- **One run per skill.** Model output varies between runs, and we have not measured how much.
- **Skill instructions loaded once.** The four skills were invoked for AAPL, and the same instructions were applied to the other tickers in the same session. That's equivalent in content but not a fresh run per ticker.
- **The Market data table's "Price" row** in each pack is still blank; only the `price:` line was filled.

## 5. Environment notes

- Node 16 on the dev machine is broken (a missing ICU library), so the fetch scripts need Node 18+.
- yfinance was run from a temporary virtual environment outside the repo. `Pipfile` declares Python 3.12 but no packages yet. If price fetching becomes a repo script, yfinance belongs in `Pipfile`.
- `EDGAR_USER_AGENT` lives only in the shell environment. `scripts/fetch.sh` refuses to run without it.

## 6. Next steps

1. Finish `notes/<TICKER>.md` (right, wrong, missing, UNSOURCED) for all 16 baselines.
2. Write `spec/memo-spec.md`. It should cover required sections, sourcing rules, a reconciliation step for structured data, numbers computed in code, sector modules, and how disagreeing signals are reported.
3. Decide whether the inputs add the latest 10-Q (§3.2).
4. Build the agent with `setting_sources=[]`, adapting prompts into `prompts/` with attribution and InvestSkill's `LICENSE`.
5. Evaluate the agent against the spec and against the baselines on the same frozen inputs.
