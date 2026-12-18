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
