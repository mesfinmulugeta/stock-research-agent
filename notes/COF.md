# COF review notes

## Inputs check: data pack vs 10-K (2026-12-17)

**Filing:** 10-K for the fiscal year ended 2025-12-31, filed 2026-02-19 (accession 0000927628-26-000024). The file is named `COF_2026_10-K` but covers **FY2025**.
**Age at the 2026-12-16 price date:** period end was 350 days earlier; the filing was 300 days earlier. This is the oldest of the four. FY2025 also includes the Discover acquisition (the "Transaction"), so its year-over-year comparisons mix two different companies.

The table compares `data/fundamentals/COF/COF.md` with `data/filings/COF/COF_2026_10-K.txt`. Line numbers refer to that .txt file. $ millions. As instructed, I did **not** edit the data pack. The baseline runs on it as is.

| Item | Data pack | 10-K | Match? |
|---|---|---|---|
| Revenue | 8,062 | **53,434** total net revenue = net interest income 42,878 + non-interest income 10,556 (l.2122-2126, l.2628) | **No: about 15% of the real figure** |
| Net income | 2,453 | 2,453 (l.2147) | Yes |
| Cash & equivalents | 62,093 | 57,434 (balance sheet, l.4775) | **No: pack includes restricted cash** |
| Total debt | 1,087 | **51,000** = short-term borrowings 1,087 + long-term debt 49,913 (l.9222-9261) | **No: short-term borrowings only** |
| Shares outstanding | 602 M | 625.1 M at 2025-12-31 (l.6259); 621.9 M at 2026-01-31 (cover, l.108) | **Different source.** The pack uses the 10-Q filed 2026-11-03, as of 2026-09-30, which is not in data/. |

### Gaps (findings, not to be worked around)
- **Revenue is wrong.** 8,062 is "Total contract revenue" from the revenue-recognition note (l.11368). That is mostly card discount and interchange fees, and it leaves out net interest income, which is COF's main source of revenue. The prior-year 5,915 has the same problem. As a result, **revenue growth 36.3%** (10-K: 37%, l.2126, which happens to be close) and **net margin 30.4% / 80.3%** are not meaningful.
- **Total debt is wrong.** 1,087 is short-term borrowings only. `long_term_debt` is untagged, so 49,913 of long-term debt (including securitized debt) is missing. As a result, **net debt of -61,006** (a large net cash position) is wrong. For a bank, "net debt" is a poor measure anyway, because deposits are its main funding.
- **Cash includes restricted cash.** 62,093 is "Cash, cash equivalents and restricted cash for securitization investors" from the cash flow statement (l.6531). The balance sheet figure is 57,434.
- **FCF of 26,140 means little for a bank.** It is the pack's operating cash flow 27,718 minus capex 1,578. A bank's operating cash flow mixes in lending and trading flows. Also, the FCF-payout check in the pack's `expect:` block rests on this number.
- **Share count is from a later 10-Q** (602 M at 2026-09-30) that is not in data/. The 10-K shows 625.1 M at year end. The decline probably reflects buybacks, but I have not checked this.
- **Untagged in the pack (11):** cost_of_revenue, gross_profit, rnd_expense, sga_expense, operating_income, interest_expense, short_term_investments, receivables, inventory, accounts_payable, long_term_debt. Most of these lines do not exist for a bank. But `interest_expense` (15,818, l.2120) and `long_term_debt` (49,913) do appear in the 10-K under bank-specific line names.
- **Bank metrics are missing from the pack entirely:** net interest income, net interest margin, provision for credit losses, charge-offs, CET1, deposits, book value and tangible book value per share. These are what a bank analysis needs.
- **Price was blank** in the pack as fetched. Filled 2026-12-17 (`price:` line only, with your OK) from the yfinance 2026-12-16 close. The "| Price |" table row is still blank.

## Right

## Wrong

## Missing

## UNSOURCED numbers

## Number checks (2026-12-18)

Memo: `baseline/COF/stock-eval.md`. Filing: `data/filings/COF/COF_2026_10-K.txt`, line numbers in brackets. Fiscal year: calendar 2025 (year ended 2025-12-31); this is the latest 10-K in `data/`. Pack price $163.51 (close 2026-12-16). $ millions unless noted.

| # | Type | What to check | Where in the 10-K | Claim in memo | Filing value | Verdict |
|---|------|---------------|-------------------|---------------|--------------|---------|
| 1 | Reported fact | Total net revenue (did the memo use the $8B figure from the data pack?) | Item 8 / Item 7 | Rejected the pack's $8,062M ("Total contract revenue", a fee sub-line); used total net revenue 53,434 (l.30) | Total net revenue 53,434 [l.2126] | OK (did not use the pack figure) |
| 2 | Growth | Revenue or net income growth, and whether the Discover acquisition is called out | Item 7 | Revenue +37% to $53.4B; EPS $4.03 vs $11.59; Discover closed 2025-05-18 for $51.8B, $108.2B loans, $106.9B deposits (l.42) | (53,434 − 39,112) ÷ 39,112 = 36.6%; net income 2,453 vs 4,750, −48% [l.2126, 2147]; Discover terms [l.683, 708] | OK; Discover called out |
| 3 | Margin | Net interest margin | Item 7 | NIM 7.84% / 6.88% / 6.63% (l.66) | 7.84 / 6.88 / 6.63 [l.2230] | OK |
| 4 | Valuation | Price-to-book or price-to-tangible-book (or did it use EV/EBITDA?) | Item 8 + pack | P/TBV 1.52x on TBV $107.72; P/B 0.90x on BVPS $181.76; EV/EBITDA dropped (l.38, 42, 94) | 163.51 ÷ 107.72 = 1.518x [l.2186]; 163.51 ÷ 181.76 = 0.90x [l.2183] | OK (bank multiples, no EV/EBITDA) |
| 5 | Segment | Credit card segment results or its net charge-off rate | Segment note; Item 7 credit tables | Card revenue 39,560 (74%), NI 645 (l.50). The NCO rate cited (3.30%, l.70, 149) is the **total-company** rate, next to "card-heavy book" | Card revenue 39,560 = 74%, NI 645 [l.2897]; company NCO 3.30% [l.2257]; **card segment NCO 5.09%** (5.88% in 2024) [l.2982, 4596]; Domestic Card only: 5.12% (5.91%) [l.3106, 4589] | Revenue OK; card NCO rate MISSING |
| 6 | Qualitative | A Discover integration or network claim | Item 7 / Item 1A | Fed consent order (April 2025) over card misclassification, which Capital One committed to satisfy; Discover excluded from ICFR (l.126) | Federal Reserve Order 2025-04-18; Capital One and CONA "committed to satisfy" [l.11512]; ICFR excludes Discover, 21% of assets and 20% of revenue [l.5904] | OK |
| 7 | Extra | Provision for credit losses | Item 8, income statement | Provision $20.7B vs NCOs $13.1B (l.123) | Provision 20,655 [l.6063] | OK |
| 8 | Extra | CET1 capital ratio | Item 7, capital section | CET1 14.3% / 13.5% / 12.9% vs 9.0% requirement (4.5% min + 4.5% SCB) (l.73) | 14.3% / 13.5% / 12.9% [l.2304, 2366]; SCB 4.5% [l.837] | OK |

### Patterns
- The memo avoided the data-pack trap: it rejected the $8B "revenue" and the pack's debt and cash, and switched to bank metrics (NIM, CET1, NCO, P/TBV). This is the strongest memo against the pack's gaps.
- **Card credit is understated.** The memo uses the company-wide NCO rate of 3.30% in places that talk about the card book. The card segment's own rate is 5.09%, so the memo's credit-risk discussion reads milder than the filing. (Corrected 2026-12-23: an earlier version of this note gave 5.12%, which is the Domestic Card rate.)
- **This is the oldest data of the four.** The latest 10-K covers 2025; the FY2026 10-K isn't due until about February 2027. P/TBV divides a December 2026 price by TBV as of December 2025, almost a year apart. The memo has a "Stale fundamentals" warning at the top (l.24) that gives the 350-day gap and the 33% price fall since year end. Unlike NVDA's, it doesn't say that the multiples compare a December 2026 price with December 2025 book value. (Corrected 2026-12-18: an earlier version of this note said the memo didn't flag the gap.)
- The GAAP EPS of $4.03 (P/E 40.6x) includes $0.67 from discontinued operations. Continuing-operations EPS is $3.36 [l.2171], which gives a P/E of 48.7x. The memo calls P/E distorted but doesn't separate the two.
