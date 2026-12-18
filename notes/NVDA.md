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
