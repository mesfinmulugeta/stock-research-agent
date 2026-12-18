# AAPL review notes

## Inputs check: data pack vs 10-K (2026-12-17)

**Filing:** 10-K for the fiscal year ended 2026-09-26, filed 2026-11-03 (accession 0000320193-26-000026).
**Age at the 2026-12-16 price date:** period end was 81 days earlier; the filing was 43 days earlier.

The table compares `data/fundamentals/AAPL/AAPL.md` with `data/filings/AAPL/AAPL_2026_10-K.txt`. Line numbers refer to that .txt file. $ millions.

| Item | Data pack | 10-K | Match? |
|---|---|---|---|
| Revenue | 478,834 | 478,834 (Total net sales, l.1135) | Yes |
| Net income | 132,175 | 132,175 (l.1163) | Yes |
| Cash & equivalents | 36,305 | 36,305 (l.1238) | Yes |
| Total debt | 78,114 | 80,111 = commercial paper 1,997 + current term debt 9,906 + non-current term debt 68,208 (l.1276-1284) | **No: leaves out commercial paper** |
| Shares outstanding | 14,532 M | 14,532,182,000 as of 2026-10-23 (cover, l.106) | Yes |

### Gaps
- **Total debt is understated by $1,997M.** Commercial paper is missing from `total_debt_m`. The pack's own Notes section says so ("Commercial paper of 1,997M is tagged but not included in total debt"), but the headline field and net debt still leave it out. The prior year's total (90,678) also leaves out 7,979 of commercial paper. Because of this, the pack's net debt (41,809) is also too low.
- **Untagged in the pack:** `interest_expense` and `goodwill`. The 10-K has no goodwill line on its balance sheet and does not show interest expense as a separate line on its income statement. These gaps come from Apple's reporting, not from a script error.
- **Price was blank** in the pack as fetched. Filled 2026-12-17 (`price:` line only, with your OK) from the yfinance 2026-12-16 close. The "| Price |" table row is still blank.

## Right

## Wrong

## Missing

## UNSOURCED numbers

## Number checks (2026-12-18)

Memo: `baseline/AAPL/stock-eval.md` (other memos where named). Filing: `data/filings/AAPL/AAPL_2026_10-K.txt`, line numbers in brackets. Fiscal year: FY2026 = year ended 2026-09-26. Pack price $326.57 (close 2026-12-16). $ millions unless noted.

| # | Type | What to check | Where in the 10-K | Claim in memo | Filing value | Verdict |
|---|------|---------------|-------------------|---------------|--------------|---------|
| 1 | Reported fact | Total net sales, latest fiscal year | Item 8, income statement | FY2026 revenue 478,834 (l.57) | Total net sales 478,834 FY2026 [l.1135] | OK |
| 2 | Growth | Net sales growth year over year | Item 8 (compute) or Item 7 "Change" column | +15.1% FY2026 vs FY2025 (l.31, 58) | (478,834 − 416,161) ÷ 416,161 = 15.06% [l.1135] | OK |
| 3 | Margin | Gross margin, total or products vs. services | Item 8 / Item 7 | Total 48.8% (FY2025 46.9%); Services 76.2%, Products 39.3% (l.48, 59) | Total 48.8% / 46.9%; Services 76.2% [l.932–934]; Products 1 − 215,874 ÷ 355,533 = 39.3% [l.1131, 1139] | OK |
| 4 | Valuation | P/E (pack price ÷ diluted EPS) | Item 8, EPS line | 36.4x on diluted EPS $8.98 (l.31, 91) | 326.57 ÷ 8.98 = 36.37x; diluted EPS $8.98 [l.1169] | OK |
| 5 | Segment | Services revenue or iPhone revenue, and its share of total | Item 7, net sales by category | Services 123,301, +13%, 25.8%; iPhone 254,098, +21%, 53.1% (l.40–41) | Services 123,301 [l.1133] = 25.75%; iPhone 254,098, +21% [l.877] = 53.07% | OK |
| 6 | Qualitative | A named risk (e.g., China, tariffs, App Store regulation) | Item 1A | App Store regulation: DMA Art. 6(4), Epic, DOJ (l.235, 242) | DMA [l.602–604, Item 1A]; Art. 6(4) investigation, fines up to 10% of sales [l.688]; DOJ lawsuit [l.692]; Epic, Supreme Court review granted 2026-06-30 [l.698] | OK |
| 7 | Extra | Share buybacks in the year | Cash flow statement; Item 5 | Buybacks $86.4B (l.193) | 86,390 cash paid [l.1431]. Other bases: 86,485 equity statement [l.1348]; $85.8B, 297M shares [l.1016, 2221] | OK (cash-flow basis) |
| 8 | Extra | Cash and marketable securities vs. total debt | Item 8, balance sheet; debt note | Cash + securities $136.9B vs debt $80.1B incl. CP; net cash $56.8B (l.70) | 36,305 + 20,417 + 80,213 = 136,935 [l.1238, 1240, 1254]; CP 1,997 + term debt 9,906 + 68,208 = 80,111 [l.1276–1284] | OK |

### Patterns
- All 8 checks pass. Every claim refers to FY2026, labeled correctly; no period mix-ups.
- The memo fixed both errors in the data pack: it adds commercial paper to debt and counts marketable securities as cash, so its net cash ($56.8B) differs from the pack's net debt (41,809).
- Buybacks are reported three ways in the 10-K (86,390 / 86,485 / $85.8B). The memo uses the cash-flow figure without saying which basis it chose. The memo spec should require naming the basis.
