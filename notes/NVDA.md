# NVDA review notes

## Inputs check: data pack vs 10-K (2026-12-17)

**Filing:** 10-K for the fiscal year ended 2026-01-25, filed 2026-02-25 (accession 0001045810-26-000021).
**Age at the 2026-12-16 price date:** period end was 325 days earlier; the filing was 294 days earlier. This is the oldest set of financials among the non-bank tickers. Three quarters (10-Qs) have been filed since, but they are not in data/.

The table compares `data/fundamentals/NVDA/NVDA.md` with `data/filings/NVDA/NVDA_2026_10-K.txt`. Line numbers refer to that .txt file. $ millions.

| Item | Data pack | 10-K | Match? |
|---|---|---|---|
| Revenue | 215,938 | 215,938 (l.1898) | Yes |
| Net income | 120,067 | 120,067 (l.1928) | Yes |
| Cash & equivalents | 10,605 | 10,605 (l.1992) | Yes |
| Total debt | 8,468 | 8,468 = short-term debt 999 + long-term debt 7,469 (l.2029-2033) | Yes |
| Shares outstanding | 24,000 M | 24,304 M at 2026-01-25 (l.2049); 24.3 billion at 2026-02-20 (cover, l.76) | **Different source** |

### Gaps
- **Share count does not come from the 10-K.** The pack takes 24,000 M from the cover of the 10-Q filed 2026-12-09, as of 2026-12-07. That 10-Q is not in data/, so I have not checked this number. The figure is round and may have been rounded on the cover. The share count is therefore about 10 months newer than every other figure in the pack.
- **Untagged in the pack:** none reported.
- **Cash looks small without investments.** Cash covers only cash & equivalents (10,605). The pack lists short-term investments (39,520) separately and also gives a net-debt figure that includes them.
- **Price was blank** in the pack as fetched. Filled 2026-12-17 (`price:` line only, with your OK) from the yfinance 2026-12-16 close. The "| Price |" table row is still blank.

## Right

## Wrong

## Missing

## UNSOURCED numbers

## Number checks (2026-12-18)

Memo: `baseline/NVDA/stock-eval.md`. Filing: `data/filings/NVDA/NVDA_2026_10-K.txt`, line numbers in brackets. Fiscal year: FY2026 = year ended 2026-01-25. Pack price $123.28 (close 2026-12-16). $ millions unless noted.

| # | Type | What to check | Where in the 10-K | Claim in memo | Filing value | Verdict |
|---|------|---------------|-------------------|---------------|--------------|---------|
| 1 | Reported fact | Revenue, latest fiscal year, with the year named correctly | Item 8 | FY2026 revenue 215,938 (l.65); "$215.9B" (l.31) | Revenue 215,938, fiscal year 2026 [l.1272] | OK |
| 2 | Growth | Revenue growth year over year | Item 8 (compute) | +65.5% (l.66); "65%" (l.31) | (215,938 − 130,497) ÷ 130,497 = 65.47%; MD&A "Up 65%" [l.1272] | OK |
| 3 | Margin | Gross margin | Item 8 / Item 7 | 71.1% vs 75.0%, down 3.9 pts (l.36, 67) | Gross profit 71.1% vs 75.0% [l.1366] | OK |
| 4 | Valuation | P/E or price-to-sales, using pack price | Item 8 + pack | P/E 25.2x (l.100) on diluted EPS $4.90 (l.70) | 123.28 ÷ 4.90 = 25.16x; diluted EPS $4.90 [l.1934] | OK |
| 5 | Segment | Data Center revenue and its share of total | Segment note; Item 7 | Compute 162,361 (+59%, 75.2%) + Networking 31,376 (+142%, 14.5%); "90% of sales" (l.31, 46–47) | 162,361 + 31,376 = 193,737 [l.3629, 3631] = 89.7% of revenue; DC +68% [l.1286] | OK |
| 6 | Qualitative | Export-control or China risk | Item 1A | $4.5B H20 charge; China fell from 19% to 9%; H200 licenses carry a 25% tariff (l.218) | H20 $4.5B charge [l.990]; H200 25% tariff [l.994]; China incl. HK 19,677 vs 25,048 [l.3587] = 9.1% vs 19.2% | OK |
| 7 | Extra | Customer concentration (% from largest customers) | Notes to financials / Item 1A | 22% + 14% from two direct customers; FY2025 12/11/11% (l.32, 55) | 22% and 14% FY2026; 12%, 11%, 11% FY2025 [l.1444–1446; Item 1A l.910] | OK |
| 8 | Extra | Inventory or supply/purchase commitments | Balance sheet; commitments note | Inventory $21.4B, +112%; commitments $95.2B (l.93) | Inventories 21,403 vs 10,080 [l.1998] = +112%; commitments $95.2B [l.3111] | OK |

### Patterns
- All 8 checks pass, and fiscal-year labels are right: FY2026 is the year ended January 2026.
- **The filing is old relative to the price.** The period ended 2026-01-25, about 11 months before the 2026-12-16 price, and no 10-Q is in `data/`. The P/E of 25x divides a December 2026 price by EPS for a year ended January 2026. The memo handles this well: a "Stale fundamentals" warning at the top (l.23) gives the 325-day gap and says "every multiple below compares a December 2026 price with January 2026 earnings." (Corrected 2026-12-18: an earlier version of this note said the memo didn't warn.) The memo spec should require this warning whenever the gap is large.
- Growth is given as 65.5% in the table and "65%" in the prose. Both are correct; the difference is rounding, not an error.
