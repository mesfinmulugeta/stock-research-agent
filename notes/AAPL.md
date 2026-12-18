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
