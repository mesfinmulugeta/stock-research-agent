# EdgarTools MCP benchmark: AAPL and COF

Run 2026-12-23. Expected values come from the number checks in [AAPL.md](AAPL.md) and [COF.md](COF.md). Tool values come only from the EdgarTools MCP server. $ millions unless noted.

## How to read the tables

- **Status covers the three financial-facts tools**: `edgar_trends`, `edgar_compare` and `edgar_company`. If none of them returns the value, the row is MISSING, even if a text tool has it.
- **Text fallback** says whether `edgar_read` or `edgar_notes` shows the value inside filing text. A person can read it there; code would have to parse it.
- **ID / XBRL** = does the result carry the accession number / the XBRL line name (e.g. `us-gaap:Revenues`)?
- **MISMATCH** includes a value for the right period but on a different basis, or too rounded to check.
- Tool names are shortened: trends, compare, company, read, notes.
- Derived figures (growth, P/E, P/TBV, shares of revenue, net cash) and qualitative rows are left out. My two summed debt totals are kept, because "total debt" is a headline item.

## AAPL (10-K for FY ended 2026-09-26, accession 0000320193-26-000026)

| # | Concept | My value | Tool | Tool value | Period returned | ID / XBRL | Status | Text fallback / note |
|---|---|---|---|---|---|---|---|---|
| A1 | Total net sales | 478,834 | trends, compare, company | 478,834 | "2026" / none / "FY 2026" | No / No | MATCH | |
| A2 | Total net sales, prior year | 416,161 | trends, company | 416,161 | "2025" / "FY 2025" | No / No | MATCH | |
| A3 | Net income | 132,175 | trends, compare, company | 132,175 | "2026" / none / "FY 2026" | No / No | MATCH | |
| A4 | Cash and cash equivalents | 36,305 | company, compare | 36,305 | "FY 2026" | No / No | MATCH | |
| A5 | Marketable securities, current | 20,417 | company | not returned | n/a | n/a | MISSING | read |
| A6 | Marketable securities, non-current | 80,213 | company | not returned | n/a | n/a | MISSING | read |
| A7 | Commercial paper | 1,997 | company | not returned | n/a | n/a | MISSING | read. Same gap as the data pack |
| A8 | Term debt, current | 9,906 | company, compare | 9,906 | "FY 2026" | No / No | MATCH | |
| A9 | Term debt, non-current | 68,208 | company, compare | 68,208 | "FY 2026" | No / No | MATCH | |
| A10 | Total debt incl. commercial paper (my sum) | 80,111 | company | no total; the debt lines shown add to 78,114 | "FY 2026" | No / No | MISSING | Adding the lines shown repeats the pack's 1,997 error |
| A11 | Term debt, prior year (current + non-current) | 90,678 | company, compare | 12,350 + 78,328 = 90,678 | "FY 2025" | No / No | MATCH | |
| A12 | Commercial paper, prior year | 7,979 | company | not returned | n/a | n/a | MISSING | read |
| A13 | Shares outstanding (cover, 2026-10-23) | 14,532,182,000 | company (profile) | 14,532,182,000 | **none** | No / No | MATCH | No date on the value |
| A14 | Diluted EPS | $8.98 | company, compare | 8.98 | "FY 2026" | No / No | MATCH | |
| A15 | Diluted EPS via `eps` | $8.98 | trends | **9.01** | "2026" | No / No | MISMATCH | `eps` is basic EPS, and the output doesn't say so |
| A16 | Gross margin %, total | 48.8% | compare | 48.8% | none | No / No | MATCH | |
| A17 | Gross margin %, prior year | 46.9% | compare | not returned | n/a | n/a | MISSING | read. Can be computed from company |
| A18 | Services gross margin % | 76.2% | none | not returned | n/a | n/a | MISSING | read |
| A19 | Products net sales | 355,533 | company | not returned | n/a | n/a | MISSING | read |
| A20 | Products cost of sales | 215,874 | company | not returned | n/a | n/a | MISSING | read |
| A21 | Services net sales | 123,301 | company | not returned | n/a | n/a | MISSING | read, notes |
| A22 | iPhone net sales | 254,098 | company | not returned | n/a | n/a | MISSING | read, notes |
| A23 | Buybacks, cash flow basis | 86,390 | company | 86,390 | "FY 2026" | No / No | MATCH | |
| A24 | Buybacks, equity statement basis | 86,485 | company | not returned | n/a | n/a | MISSING | Not found in any tool output I read |
| A25 | Buybacks, program basis | $85.8B / 297M shares | company | not returned | n/a | n/a | MISSING | read ($ only), notes (both) |

## COF (10-K for FY ended 2025-12-31, accession 0000927628-26-000024)

| # | Concept | My value | Tool | Tool value | Period returned | ID / XBRL | Status | Text fallback / note |
|---|---|---|---|---|---|---|---|---|
| C1 | Total net revenue | 53,434 | trends, compare, company | 53,434 | "2025" / none / "FY 2025" | No / No | MATCH | |
| C2 | Total net revenue, prior year | 39,112 | trends, company | 39,112 | "2024" / "FY 2024" | No / No | MATCH | |
| C3 | Net interest income | 42,878 | company, compare | 42,878 | "FY 2025" | No / No | MATCH | |
| C4 | Non-interest income | 10,556 | company | not returned | n/a | n/a | MISSING | read, notes |
| C5 | Total contract revenue (the pack's wrong "revenue") | 8,062 | company | not returned | n/a | n/a | MISSING | notes. Good: it is not passed off as revenue |
| C6 | Net income | 2,453 | trends, compare, company | 2,453 | "2025" / none / "FY 2025" | No / No | MATCH | |
| C7 | Net income, prior year | 4,750 | trends, company | 4,750 | "2024" / "FY 2024" | No / No | MATCH | |
| C8 | Interest expense | 15,818 | company, compare | 15,818 | "FY 2025" | No / No | MATCH | Under "InterestExpenseOperating". The "Interest Expense" row is blank for FY 2025 |
| C9 | Provision for credit losses | 20,655 | company | 20,655 | "FY 2025" | No / No | MATCH | Listed under the cash flow statement; absent from the income statement |
| C10 | Cash and cash equivalents (balance sheet) | 57,434 | company | not returned | n/a | n/a | MISSING | read. The only cash figure returned is C11 |
| C11 | Cash incl. restricted cash (cash flow statement) | 62,093 | company | 62,093 | "FY 2025" | No / No | MATCH | Correctly labeled as including restricted cash |
| C12 | Short-term borrowings | 1,087 | company, compare | 1,087 | "FY 2025" | No / No | MATCH | |
| C13 | Long-term debt | 49,913 | company, compare | 49,913 | "FY 2025" | No / No | MATCH | The data pack missed this |
| C14 | Total debt (my sum) | 51,000 | company | no total; C12 + C13 = 51,000 | "FY 2025" | No / No | MISSING | The parts are complete here, unlike A10 |
| C15 | Operating cash flow | 27,718 | company | 27,718 | "FY 2025" | No / No | MATCH | |
| C16 | Capex | 1,578 | company | 1,578 | "FY 2025" | No / No | MATCH | |
| C17 | Shares outstanding at 2025-12-31 | 625.1M | company (profile) | **601,533,153** | **none** | No / No | WRONG PERIOD | read. Same later count as the pack's 602M; `as_of=2026-03-01` doesn't change it |
| C18 | Shares outstanding, 10-K cover (2026-01-31) | 621.9M | company (profile) | **601,533,153** | **none** | No / No | WRONG PERIOD | Not found in any tool output I read |
| C19 | Diluted EPS | $4.03 | company, compare | 4.03 | "FY 2025" | No / No | MATCH | |
| C20 | Diluted EPS, prior year | $11.59 | company, compare | 11.59 | "FY 2024" | No / No | MATCH | |
| C21 | Diluted EPS, prior year, via `eps` | $11.59 | trends | **11.61** | "2024" | No / No | MISMATCH | Basic EPS, unlabeled (as A15) |
| C22 | Continuing-operations EPS | $3.36 | company, compare | **"$3"** | "FY 2025" | No / No | MISMATCH | read has 3.36. The table rounds it to whole dollars |
| C23 | Discontinued-operations EPS | $0.67 | company | not returned | n/a | n/a | MISSING | read |
| C24 | Net interest margin (2025 / 2024 / 2023) | 7.84 / 6.88 / 6.63% | none | not returned | n/a | n/a | MISSING | read |
| C25 | CET1 ratio (2025 / 2024 / 2023) | 14.3 / 13.5 / 12.9% | none | not returned | n/a | n/a | MISSING | read (all three), notes (2025, 2024) |
| C26 | Stress capital buffer | 4.5% | none | not returned | n/a | n/a | MISSING | read |
| C27 | Net charge-offs | $13.1B | none | not returned | n/a | n/a | MISSING | read (13,102) |
| C28 | Net charge-off rate, company | 3.30% | none | not returned | n/a | n/a | MISSING | read |
| C29 | Net charge-off rate, Credit Card segment | 5.09% (2024: 5.88%) | none | not returned | n/a | n/a | MISSING | read. My note first said 5.12%; see below |
| C30 | Credit Card segment revenue | 39,560 | none | not returned | n/a | n/a | MISSING | read, notes |
| C31 | Credit Card segment income (continuing ops) | 645 | none | not returned | n/a | n/a | MISSING | notes |
| C32 | Book value per share | $181.76 | none | not returned | n/a | n/a | MISSING | read |
| C33 | Tangible book value per share | $107.72 | none | not returned | n/a | n/a | MISSING | read |
| C34 | Discover purchase price | $51.8B | none | not returned | n/a | n/a | MISSING | Not found; the notes tool cuts Note 2 short |
| C35 | Discover loans / deposits acquired | $108.2B / $106.9B | none | not returned | n/a | n/a | MISSING | read |

## Totals

| Ticker | Rows | MATCH | MISMATCH | WRONG PERIOD | MISSING |
|---|---|---|---|---|---|
| AAPL | 25 | 11 | 1 | 0 | 13 |
| COF | 35 | 14 | 2 | 2 | 17 |
| Both | 60 | 25 | 3 | 2 | 30 |

## Error found in my own notes (C29)

The 10-K gives **5.12% for Domestic Card** and **5.09% for the whole Credit Card segment** (2024: 5.91% and 5.88%). See `COF_2026_10-K.txt` l.2982, 3106, 4589 and 4596. COF.md (row 5 and Patterns) called 5.12% the card segment's rate, and `spec/memo-spec.md` F7 repeated it as "the card rate". The conclusion doesn't change: both are well above the company-wide 3.30%. Both files were corrected on 2026-12-23.

## Answers

### 1. What revenue does it return for COF, and does it match the 10-K?

**53,434, which matches total net revenue (C1).** All three tools agree, and the prior year (39,112, C2) matches too. It avoids the data pack's error of using contract revenue of 8,062 (C5). The output doesn't show which XBRL line the figure came from or whether it was computed, so I can't say why it is right.

### 2. Does every value carry its period, filing ID and XBRL line name?

**No. No value from the three tools carries a filing ID or an XBRL line name.**

- **Period:** usually only a label such as "2026" or "FY 2026", with no end date. `edgar_compare`'s metric values have no period, although its growth figure gives both dates. Share counts have no date at all (A13, C17).
- **Filing ID:** `edgar_company` lists recent filings separately, but doesn't link any value to one. `edgar_read` gives the accession number once for the whole response. `edgar_notes` gives the filing date and period, but no accession number.
- **XBRL line name:** the tables show standardized labels ("Total Revenue"), not XBRL names. `edgar_notes` does return a concept name, but for a whole text block, not for the numbers inside it.

### 3. When a value doesn't exist, does it say so, or substitute something?

**It depends on the tool, and the silent cases are the risky ones.**

Says so:
- `edgar_trends` returns "No data available" for COF gross profit and operating income.
- `edgar_notes` returns an error and lists the available notes when a topic isn't found.

Silent omission:
- `edgar_compare` drops COF gross profit and operating income without a message.
- `edgar_company` leaves out lines such as commercial paper (A7) and balance-sheet cash (C10). A reader could take 78,114 as total debt (A10) or 62,093 as cash (C11).
- `edgar_read` returned `success: true` with a null section for a section name that doesn't exist.

Returns something else without a warning:
- Basic EPS for `eps` (A15, C21).
- A later share count in place of the year-end one, even with `as_of` set (C17, C18).
- Quarterly `edgar_trends` for COF skips 2025-Q4. It then reports 2026-Q1 growth of -0.8%, which is really the change from 2025-Q3, two quarters earlier.

### 4. Could a verifier written in code use this output directly?

**No.** The numbers are good: where the tools return a value for the right concept and period, it matches, apart from the rounding in C22. The output is the problem:

1. **No provenance.** Code can't confirm which filing or XBRL line a value came from (every row).
2. **Most values are in text tables.** `edgar_company` returns statements as drawn tables with wrapped labels and mixed formats ("14.7B shares", "$3"). Only `edgar_trends` and `edgar_compare` return plain numbers, and they cover about eight concepts.
3. **Wrong values look the same as right ones** (A15, C17, C21).
4. **Coverage is thin where the memos need it:** segments (A19-A22, C30-C31), commercial paper (A7) and nearly all bank metrics (C24-C33).

`edgar_trends` could serve as a quick cross-check on revenue and net income, with the period and basis checked separately.

## What this means for step 3 of the plan

Gaps remain, so the condition in CLAUDE.md for building our own `get_financial_facts` is met. The benchmark suggests it should return, for each value: the number, unit, exact period dates, accession number and XBRL line name, plus an explicit "not found". It would also need segment values.

Not tested: whether the EdgarTools **library** exposes these fields. This benchmark covers only the MCP server. Some bank metrics (NIM, charge-off rates, tangible book value) appear in MD&A, which usually has no XBRL tags, so they may need a text-based check instead.

## Rerun with our own `edgar_facts` library (2026-12-23)

Same expected values, using `get_facts(..., as_of="2026-12-16")`. Every value it returned matches, and each carries its period, accession number and XBRL line names.

**Now answered: 12 of the 35 rows that weren't MATCH before.**

| Rows | Concept | Result |
|---|---|---|
| A7, A12 | Commercial paper, both years | 1,997 and 7,979, listed as parts of `total_debt` |
| A10, C14 | Total debt | 80,111 and 51,000 |
| A15, C21 | Diluted EPS | 8.98 and 11.59; basic EPS is never returned |
| C4 | Non-interest income | 10,556 |
| C10 | Cash without restricted cash | 57,434 |
| C17, C18 | Shares at year end and on the cover | 625,102,271 and 621,931,593, each with its date |
| C22 | Continuing-operations EPS | 3.36, not "$3" |
| C25 | CET1 ratio, three years | 14.3 / 13.5 / 12.9% |

**Still not covered (23 rows):**
- Segments and products: A18-A22, C30, C31.
- Marketable securities: A5, A6.
- Other bases for buybacks: A24, A25.
- Discontinued-operations EPS (C23), contract revenue (C5) and prior-year gross margin % (A17, which can be computed from `gross_profit` and `revenue`).
- Bank metrics and deal terms: C24, C26-C29, C32-C35.

**Matched before, but not offered now:** gross margin % (A16, can be computed), cash including restricted cash (C11), COF's debt split (C12, C13; only the total is returned), and COF's operating cash flow and capex (C15, C16; deliberately "not applicable" to a bank).
