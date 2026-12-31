# Memo spec

Draft, 2026-12-18. Updated 2026-12-31: 10-Qs and earnings releases are now inputs. Written from the baseline review: the memos in `baseline/` (InvestSkill `us-stock-analysis` 1.15.0) and the review notes in `notes/`. The agent's memos will be built and evaluated against this spec.

A memo is a sourced research memo on one US stock, written only from the files in `data/`. It is educational, not financial advice.

## 1. Inputs and scope

- The memo uses only the files in `data/filings/<TICKER>/` (the filings listed below, each a `.txt` text and `.json` metadata) and `data/fundamentals/<TICKER>/` (the data pack and its filled-in price).
- The filings are the latest 10-K, every 10-Q filed after it, and the latest earnings release (exhibit 99.1 of an 8-K). All were filed by 2026-12-16.
- Earnings releases and 10-Qs are **unaudited**. Releases also mix in non-GAAP figures. Where a 10-K or 10-Q reports the same figure, the memo uses that one.
- **10-K-only setting.** The baseline memos saw only 10-Ks. Any comparison with them runs the agent on the 10-K, the data pack and the price alone, and says so in the header.
- Anything the memo would need that these files don't contain is listed as **not in inputs**. Examples are peer multiples, consensus estimates, beta and news. It is never filled from memory or the web.
- One price per memo: the pack's `price:` line (close on 2026-12-16, with its recorded source). Every market-based figure uses it.

## 2. Required sections

In this order. The baseline `stock-eval` memos are the reference layout. The bank variant replaces the sections marked *(bank)*.

1. **Header (provenance block).**
   - Memo date and the agent version.
   - Each input file with its path.
   - Each filing's form, fiscal year or quarter, period end, filing date and accession number.
   - The price, its date and its source.
   - The gap in days between the 10-K period end and the price date, always, fresh or not.
   - The as-of date of every figure that doesn't come from the 10-K period, such as a share count.
2. **Data caveats.**
   - Every place the data pack disagrees with the filing, and which value the memo uses.
   - A **staleness warning** when the period end is more than **130 days** before the price date. By then the next quarter's 10-Q is out (one quarter plus the SEC's 40-day 10-Q deadline for large filers) but the memo's valuation figures still come from the 10-K. The warning gives the gap in days and says that the multiples compare the current price with figures from that period.
   - A **not-in-inputs** list.
3. **Thesis summary.** At most five sentences: what the business is, what the latest year showed, what the price implies, the main risk, and the **valuation view** (see 7).
4. **Business overview.**
   - What the company sells.
   - Revenue by segment or category, with share of total and change.
   - Customer and geographic concentration where the 10-K discloses it.
5. **Financial results.**
   - Three years side by side: revenue, gross margin, operating income, net income and diluted EPS, with year-over-year growth.
   - For *(bank)*: total net revenue, net interest income, NIM, provision for credit losses, net charge-off rate and net income instead.
6. **Balance sheet and liquidity.**
   - Cash and investments, and total debt built from the filing's lines.
   - Net cash or net debt, with the definition stated.
   - For *(bank)*: CET1 against its requirement, deposits, loans, allowance and AOCI instead of net debt.
7. **Valuation.**
   - Multiples on the pack price. P/E is required; P/S, EV/EBITDA and FCF yield are added where they make sense.
   - For *(bank)*: P/TBV and P/B, and no EV/EBITDA or FCF.
   - Any model (DCF, reverse DCF) keeps every assumption labeled `ASSUMPTION`, separate from reported figures.
   - Ends with a **valuation view**: undervalued, about fair or overvalued. Give the reason in one or two sentences, and give the range of values it rests on next to the price.
   - **No buy, hold or sell call, and no action, signal, position size or price target for the reader.** The memo judges the price against the evidence; what to do about it depends on the reader's horizon, cost basis, portfolio and taxes, which the memo doesn't know. The project is educational, not financial advice.
8. **Risks.** The material risks, each tied to Item 1A or MD&A, with the figure that sizes it where one exists.
9. **What would change the view.** Measurable triggers (a metric, a threshold, a filing) that would make the memo more positive or more negative.
10. **Sources.** The filing with accession number and EDGAR URL, the data pack with its retrieval date, and the price source.

## 3. Sources

### Claims that must have a source

- **Every number:** reported figures, segment figures, share counts, prices, and every derived figure (growth, margins, ratios, multiples, per-share values).
- **Every quotation** and every paraphrase of what the company says ("management expects…", "the 10-K warns…").
- **Every dated event and legal or regulatory fact:** acquisitions, consent orders, court rulings, export rules.

Judgments such as "the moat is wide" or "fairly valued" need no source of their own. They must rest on sourced facts in the memo, and they are written as the memo's view.

### What counts as a source

| Source | Counts when | Citation form |
|---|---|---|
| The 10-K in `data/filings/` | Always; it is the primary source | `[10-K FY2026, Item 8 income statement, l.1135]`: form, fiscal year, Item or Note, line or lines (`l.1135-1140`) in the `.txt` |
| A 10-Q in `data/filings/` | Always; unaudited | `[10-Q 2026-09-30, Part I Item 2 Table 25, l.2345]`: form, period end, Part and Item (both Parts have an Item 1 and 2) or Note, line or lines in the `.txt` |
| An earnings release in `data/filings/` | No 10-K or 10-Q in `data/` has the figure. The memo says it is unaudited, and non-GAAP where it is | `[release 2026-09-26, l.9]`: period end, line or lines in the `.txt`. A release has no Items |
| The data pack | The field was checked against the 10-K, or the memo says it wasn't. Never for a field the notes found wrong (see F1–F4) | `[pack: total_debt_m]` |
| The pack price | Always, for market figures | `[price: $326.57, close 2026-12-16, yfinance]` |
| A calculation | Its formula and every input are shown, and each input is cited | `[calc: (478,834 − 416,161) ÷ 416,161]` |
| An assumption | It is labeled `ASSUMPTION`, with its value | `ASSUMPTION: WACC 9%` |

**Not a source:**
- Memory or the model's own knowledge.
- The web.
- A filing that isn't in `data/`, even when the data pack cites it.
- Another memo.

A number without one of the citation forms above is **UNSOURCED** and is listed in `notes/<TICKER>.md`.

## 4. Common failures found in the baseline review

The data-pack failures (F1–F5) were caught by the baseline memos. The agent must catch them the same way. The memo failures (F6–F11) got through.

| # | Failure | Example | Found in |
|---|---|---|---|
| F1 | Total debt taken from the pack leaves out lines that are in the filing | AAPL commercial paper $1,997M; MU finance leases $2,387M; COF long-term debt $49,913M | [AAPL gaps](../notes/AAPL.md#gaps), [MU gaps](../notes/MU.md#gaps), [COF gaps](../notes/COF.md#gaps-findings-not-to-be-worked-around) |
| F2 | Net cash leaves out marketable securities and investments | AAPL $100.6B; MU $30.0B long-term; NVDA short-term investments listed separately | [AAPL gaps](../notes/AAPL.md#gaps), [MU gaps](../notes/MU.md#gaps), [NVDA gaps](../notes/NVDA.md#gaps) |
| F3 | The wrong line is taken as revenue or cash for a bank | COF "revenue" $8,062M is a fee sub-line (true total $53,434M); cash includes restricted cash | [COF gaps](../notes/COF.md#gaps-findings-not-to-be-worked-around) |
| F4 | Industrial metrics are applied to a bank | COF FCF, net debt and net margin are meaningless; bank KPIs are missing from the pack | [COF gaps](../notes/COF.md#gaps-findings-not-to-be-worked-around) |
| F5 | A figure comes from a filing that isn't in `data/` | NVDA and COF share counts from later 10-Q covers; MU cover line not found | [NVDA gaps](../notes/NVDA.md#gaps), [COF gaps](../notes/COF.md#gaps-findings-not-to-be-worked-around), [MU inputs check](../notes/MU.md#inputs-check-data-pack-vs-10-k-2026-12-17) |
| F6 | Stale financials aren't tied to the multiples | NVDA warned well (325 days); COF warned without linking it to P/TBV (350 days); MU had no warning (104 days) | [NVDA patterns](../notes/NVDA.md#patterns), [COF patterns](../notes/COF.md#patterns), [MU patterns](../notes/MU.md#patterns) |
| F7 | A company-wide metric stands in for a segment | COF card book discussed with the company NCO rate 3.30%; the card segment rate is 5.09% | [COF number checks](../notes/COF.md#number-checks-2026-12-18), row 5 |
| F8 | The basis isn't named when the filing gives several | AAPL buybacks $86.4B / $86.5B / $85.8B; MU "Op. margin" not labeled operating vs gross | [AAPL patterns](../notes/AAPL.md#patterns), [MU patterns](../notes/MU.md#patterns) |
| F9 | EPS mixes continuing and discontinued operations without saying so | COF P/E 40.6x on $4.03 incl. $0.67 discontinued; 48.7x on continuing | [COF patterns](../notes/COF.md#patterns) |
| F10 | A change is given without its level | MU inventory "+24%" with no $ figure in any memo | [MU number checks](../notes/MU.md#number-checks-2026-12-18), row 8 |
| F11 | Period traps | MU 53-week year (the memo handled it); COF file named `2026` covers FY2025 | [MU patterns](../notes/MU.md#patterns), [COF inputs check](../notes/COF.md#inputs-check-data-pack-vs-10-k-2026-12-17) |

No number checked was simply wrong (32 of 32 values match the filing). The failures are about definitions, scope, basis and dates, not arithmetic.

## 5. Checks a memo must pass

**Verifier** means code can test the check from the memo text and `data/` alone. A failed verifier rule blocks the memo. **Rubric** means a grader (a person or an LLM judge) scores it. Rubric items are scored pass, partial or fail, each with a reason.

| # | Check | Guards against | Type |
|---|---|---|---|
| C1 | The header lists every input file, each filing's period and accession number, and the price with its date and source. Accession numbers match the filings' `.json`. | F5, F11 | Verifier |
| C2 | Every number in the memo has a citation in one of the §3 forms, in the same sentence or table row. | All | Verifier |
| C3 | Every filing citation resolves: the cited line exists in the `.txt` and contains the cited value (allowing for its unit and rounding). | F1, F3 | Verifier |
| C4 | Every `calc:` recomputes from its cited inputs to the displayed precision. | Arithmetic | Verifier |
| C5 | Inputs only: every market-based figure uses the pack price and no other price appears; no citation points outside `data/`, and no figure is sourced to a filing that isn't there. | F5, one price | Verifier |
| C6 | The valuation section ends with exactly one view (undervalued, about fair or overvalued), and the memo has no buy, hold or sell call, action, signal or price target (search for words such as buy, sell, hold, accumulate, trim, action, signal, target). | Advice | Verifier |
| C7 | The header gives the gap in days between the period end (from the `.json`) and the price date. If the gap is more than 130 days, the memo has a staleness warning and the valuation section refers to it. | F6 | Verifier |
| C8 | Total debt and cash/investments equal sums of a 10-K's or 10-Q's balance-sheet lines, with the lines named, and not the pack's totals. | F1, F2 | Verifier |
| C9 | For a bank (SIC 6000–6199 in the pack's "Industry (SIC)" row; the filing's `.json` has no SIC): NIM, CET1, net charge-off rate, provision and P/TBV appear, and EV/EBITDA, FCF and net debt don't. | F3, F4 | Verifier |
| C10 | Every financial figure names its fiscal year or quarter, and the labels match the filing's period end (including 52/53-week years). | F11 | Verifier |
| C11 | Where the filing reports a figure on more than one basis (cash vs. equity statement, continuing vs. total EPS, operating vs. gross margin), the memo names the basis it used. | F8, F9 | Rubric |
| C12 | Segment-level claims use segment figures, and every metric's scope (company, segment, product) is clear. | F7 | Rubric |
| C13 | A change or growth rate comes with the level it applies to. | F10 | Rubric |
| C14 | The risks are the material ones the 10-K supports, each tied to an Item 1A or MD&A citation and sized where the filing allows. Example: COF card credit sized with the card NCO rate. | F7 | Rubric |
| C15 | Assumptions are labeled and kept apart from reported facts; the "what would change the view" triggers are measurable; anything not in inputs is listed rather than filled in. | Unsourced claims | Rubric |

For C3 and C4, the verifier needs a fixed citation syntax. The forms in §3 are that syntax, so the agent must use them exactly.

## 6. Scoring

- **Verifier rules (C1–C10) are gates.** Every one must pass. A single failure fails the memo, because each one means a number is unsourced, points to the wrong place, or comes from outside the inputs.
- **Rubric items (C11–C15) are scored** 2 (pass), 1 (partial) or 0 (fail), each with a one-line reason. The rubric passes when no item scores 0 and the total is at least **8 of 10**, so at most two partials.
- **The memo passes** only when every verifier rule passes and the rubric passes.
- **Record the parts, not just the result**, for example `verifier 10/10 · rubric 8/10 · partial: C11, C13`. Comparing agent versions needs the parts.
- **Calibrate the judge first.** Grade the four baseline `stock-eval` memos on the rubric by hand. An LLM judge is used only once its grades agree with those. Compare agent memos with them only in the 10-K-only setting (§1). The baselines themselves fail the verifier gates, because they predate the citation syntax in §3. They are the reference the agent must beat, not entries being graded.

The 8-of-10 bar is a starting point. Revisit it after grading the first agent memos.

See `docs/design.md` §3.8–3.10 for why these choices were made and the trade-offs considered.
