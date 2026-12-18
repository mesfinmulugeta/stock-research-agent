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
