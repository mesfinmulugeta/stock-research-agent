# MU review notes

## Inputs check: data pack vs 10-K (2026-12-17)

**Filing:** 10-K for the fiscal year ended 2026-09-03, filed 2026-10-09 (accession 0000723125-26-000023).
**Age at the 2026-12-16 price date:** period end was 104 days earlier; the filing was 68 days earlier.

The table compares `data/fundamentals/MU/MU.md` with `data/filings/MU/MU_2026_10-K.txt`. Line numbers refer to that .txt file. $ millions.

| Item | Data pack | 10-K | Match? |
|---|---|---|---|
| Revenue | 133,188 | 133,188 (l.1951) | Yes |
| Net income | 84,969 | 84,969 (l.1978) | Yes |
| Cash & equivalents | 38,364 | 38,364 (balance sheet, l.2015) | Yes |
| Total debt | 2,792 | 5,179 = current debt 491 + long-term debt 4,688 (l.2041-2047; debt table l.2552) | **No: leaves out finance leases** |
| Shares outstanding | 1,131 M | 1,131 M outstanding at 2026-09-03 (l.2061) | Yes. The pack cites the cover as of 2026-10-02, and I did not find that cover line in the .txt. |

### Gaps
- **Total debt leaves out $2,387M of finance lease liabilities, and its two lines are mislabeled.** The total of 2,792 equals the notes payable only (5,179 − 2,387). But the pack's "short-term debt 491" is in fact the *current finance lease* liability (debt table, l.2550). Its "long-term debt 2,301" is long-term debt minus all finance leases. The two errors cancel out in the total, but each line alone is wrong. The pack's footnote says leases are excluded, so this is a matter of definition. Still, it does not match the balance sheet.
- **Net cash leaves out long-term marketable investments of $30,019M** (balance sheet, l.2027; FY2025: 1,629). Cash itself matches, but the pack's net-cash line, and any "incl. short-term investments" figure, omits this $30.0B. The pack shows net cash of 35,572 (cash − debt) and 40,642 (incl. short-term investments). On a 10-K basis, net cash = 38,364 + 5,070 + 30,019 − 5,179 = 68,274. That is a $27.6B gap against 40,642 (30,019 of investments less 2,387 of missing finance leases), about $24/share. (Added 2026-12-17, found during the baseline run.)
- **Untagged in the pack:** `ppe_net` and `accounts_payable`. Both exist in the 10-K: PP&E 63,310 (l.2031), and AP is reported only as the combined line "Accounts payable and accrued expenses" 22,605 (l.2039). So the script missed a value that is in the filing (PP&E) and could not split a combined line (AP).
- **Price was blank** in the pack as fetched. Filled 2026-12-17 (`price:` line only, with your OK) from the yfinance 2026-12-16 close. The "| Price |" table row is still blank.

## Right

## Wrong

## Missing

## UNSOURCED numbers

## Number checks (2026-12-18)

Memo: `baseline/MU/stock-eval.md`. Filing: `data/filings/MU/MU_2026_10-K.txt`, line numbers in brackets. Fiscal year: FY2026 = 53 weeks ended 2026-09-03. Pack price $801.79 (close 2026-12-16). $ millions unless noted.

| # | Type | What to check | Where in the 10-K | Claim in memo | Filing value | Verdict |
|---|------|---------------|-------------------|---------------|--------------|---------|
| 1 | Reported fact | Revenue, latest fiscal year | Item 8 | FY2026 revenue 133,188 (l.57) | Revenue 133,188 [l.1951] | OK |
| 2 | Growth | Revenue growth year over year | Item 8 (compute) | +256.3% (l.58); 53-week year flatters growth by about 2% (l.29) | (133,188 − 37,378) ÷ 37,378 = 256.3% [l.1951]; FY2026 had 53 weeks vs 52 [l.283] | OK |
| 3 | Margin | Gross margin, and its change from the prior year | Item 8 / Item 7 | 80.7% vs 39.8% (l.59); "40% to 81%" (l.33) | 107,504 ÷ 133,188 = 80.7%; 14,873 ÷ 37,378 = 39.8% [l.1955, 1589] | OK |
| 4 | Valuation | P/E or price-to-book, using pack price | Item 8 + pack | P/E 10.8x (l.79) on diluted EPS $74.33 (l.62) | 801.79 ÷ 74.33 = 10.79x; diluted EPS $74.33 [l.1988] | OK |
| 5 | Segment | Revenue of the largest business unit | Segment note | CMBU 43,085, +219%, op. margin 72% (l.42) | CMBU 43,085 vs 13,524 [l.3212, 3232] = +218.6%; op. income 31,225 [l.3224] = 72.5% | OK |
| 6 | Qualitative | A claim about the memory cycle or HBM demand | Item 7 / Item 1A | "AI-driven memory and storage demand growth is outpacing industry supply"; DRAM prices ~+180%, NAND ~+200%; bits up mid-20%s (l.33, 48) | Quote verbatim [l.1565]; DRAM ASP ~+180%, NAND ~+200%, bits mid-20% range [l.1617–1619] | OK |
| 7 | Extra | Capital expenditures | Cash flow statement | Capex 30,712 / 15,857 / 8,386 (l.64) | Expenditures for PP&E (30,712) / (15,857) / (8,386) [l.2202] | OK |
| 8 | Extra | Inventory level | Item 8, balance sheet | "Inventory rose only 24%" (l.72); the $ level is not stated in any of the four memos | Inventories 10,372 vs 8,355 [l.2021] = +24.1% | MISSING (level); the +24% is OK |

### Patterns
- 7 of 8 checks pass outright. The memo gives inventory only as a percentage change, never as a dollar level, in all four memos.
- The memo states the 53-week fiscal year and its effect on growth, which is exactly the period trap the checklist warns about.
- The business-unit table's "Op. margin" column is segment operating income ÷ segment revenue (CMBU 72.5%, CDBU 78.6%, MCBU 79.8%, AEBU 70.6%). That is correct, but the memo doesn't say it's operating rather than gross margin, and the segment gross margins are higher (CMBU 79.6%).
- The filing is about 3.5 months old at the price date. The memo gives the as-of dates in its header (l.15) but has no staleness warning like NVDA's and COF's. The gap is much smaller than theirs.
