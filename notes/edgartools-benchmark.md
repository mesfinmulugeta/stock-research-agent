# EdgarTools MCP benchmark: AAPL and COF

Run 2026-12-23. Expected values come from the number checks in [AAPL.md](AAPL.md) and [COF.md](COF.md). Tool values come only from the EdgarTools MCP server. $ millions unless noted.

## How to read the tables

- **Tool order.** `edgar_trends`, `edgar_compare` and `edgar_company` come first. `edgar_read` and `edgar_notes` are used only where those three return nothing. The Tool column names the tool that produced the value.
- **MATCH from read or notes means the right number is in the returned text.** A person can read it there; code would have to parse it.
- **MISMATCH and WRONG PERIOD** rows keep the first tool's answer, even where another tool has the right one. The note says so.
- **MISMATCH** includes a value for the right period but on a different basis, or too rounded to check.
- **MISSING** means none of the five tools returns the value.
- **ID / XBRL** = does the result carry the accession number / the XBRL line name (e.g. `us-gaap:Revenues`)? "Response" means one accession number for the whole response. "Text block" means a name for a whole table, not for the number. Where two tools are listed, the columns describe read.
- Tool names are shortened: trends, compare, company, read, notes.
- Derived figures (growth, P/E, P/TBV, shares of revenue, net cash) and qualitative rows are left out. My two summed debt totals are kept, because "total debt" is a headline item.

**Rescored 2026-12-24.** The first version scored only the first three tools and listed read and notes as a side note. That marked 27 values MISSING that the text tools do return. It also said the Discover price (C34) wasn't found, which was wrong.

## AAPL (10-K for FY ended 2026-09-26, accession 0000320193-26-000026)

| # | Concept | My value | Tool | Tool value | Period returned | ID / XBRL | Status | Note |
|---|---|---|---|---|---|---|---|---|
| A1 | Total net sales | 478,834 | trends, compare, company | 478,834 | "2026" / none / "FY 2026" | No / No | MATCH |  |
| A2 | Total net sales, prior year | 416,161 | trends, company | 416,161 | "2025" / "FY 2025" | No / No | MATCH |  |
| A3 | Net income | 132,175 | trends, compare, company | 132,175 | "2026" / none / "FY 2026" | No / No | MATCH |  |
| A4 | Cash and cash equivalents | 36,305 | company, compare | 36,305 | "FY 2026" | No / No | MATCH |  |
| A5 | Marketable securities, current | 20,417 | read | 20,417 | "Sep 26, 2026" | Response / No | MATCH |  |
| A6 | Marketable securities, non-current | 80,213 | read | 80,213 | "Sep 26, 2026" | Response / No | MATCH |  |
| A7 | Commercial paper | 1,997 | read | 1,997 | "Sep 26, 2026" | Response / No | MATCH | Left out by company without a message; same gap as the data pack |
| A8 | Term debt, current | 9,906 | company, compare | 9,906 | "FY 2026" | No / No | MATCH |  |
| A9 | Term debt, non-current | 68,208 | company, compare | 68,208 | "FY 2026" | No / No | MATCH |  |
| A10 | Total debt incl. commercial paper (my sum) | 80,111 | company | no total; the debt lines shown add to 78,114 | "FY 2026" | No / No | MISSING | Adding the lines shown repeats the pack's 1,997 error. read shows all three parts, but no total |
| A11 | Term debt, prior year (current + non-current) | 90,678 | company, compare | 12,350 + 78,328 = 90,678 | "FY 2025" | No / No | MATCH |  |
| A12 | Commercial paper, prior year | 7,979 | read | 7,979 | "Sep 27, 2025" | Response / No | MATCH |  |
| A13 | Shares outstanding (cover, 2026-10-23) | 14,532,182,000 | company (profile) | 14,532,182,000 | **none** | No / No | MATCH | No date on the value |
| A14 | Diluted EPS | $8.98 | company, compare | 8.98 | "FY 2026" | No / No | MATCH |  |
| A15 | Diluted EPS via `eps` | $8.98 | trends | **9.01** | "2026" | No / No | MISMATCH | `eps` is basic EPS, and the output doesn't say so. company and compare have 8.98 (A14) |
| A16 | Gross margin %, total | 48.8% | compare | 48.8% | none | No / No | MATCH |  |
| A17 | Gross margin %, prior year | 46.9% | read | 46.9% | "2025" | Response / No | MATCH | Can also be computed from company |
| A18 | Services gross margin % | 76.2% | read | 76.2% | "2026" | Response / No | MATCH |  |
| A19 | Products net sales | 355,533 | read | 355,533 | "Sep 26, 2026" | Response / No | MATCH |  |
| A20 | Products cost of sales | 215,874 | read | 215,874 | "Sep 26, 2026" | Response / No | MATCH |  |
| A21 | Services net sales | 123,301 | read, notes | 123,301 | "Sep 26, 2026" / "2026" | Response / No | MATCH | notes: no filing ID |
| A22 | iPhone net sales | 254,098 | read, notes | 254,098 | "2026" | Response / No | MATCH | notes: no filing ID |
| A23 | Buybacks, cash flow basis | 86,390 | company | 86,390 | "FY 2026" | No / No | MATCH |  |
| A24 | Buybacks, equity statement basis | 86,485 | all five | not returned | n/a | n/a | MISSING | Checked again with the full financials section; it has no equity statement |
| A25 | Buybacks, program basis | $85.8B / 297M shares | notes | $85.8B / 297M shares | "During 2026" | No / Text block | MATCH | read has the $ figure only |

## COF (10-K for FY ended 2025-12-31, accession 0000927628-26-000024)

| # | Concept | My value | Tool | Tool value | Period returned | ID / XBRL | Status | Note |
|---|---|---|---|---|---|---|---|---|
| C1 | Total net revenue | 53,434 | trends, compare, company | 53,434 | "2025" / none / "FY 2025" | No / No | MATCH |  |
| C2 | Total net revenue, prior year | 39,112 | trends, company | 39,112 | "2024" / "FY 2024" | No / No | MATCH |  |
| C3 | Net interest income | 42,878 | company, compare | 42,878 | "FY 2025" | No / No | MATCH |  |
| C4 | Non-interest income | 10,556 | read, notes | 10,556 | "Dec 31, 2025" | Response / No | MATCH | notes: no filing ID |
| C5 | Total contract revenue (the pack's wrong "revenue") | 8,062 | notes | 8,062 | "2025" | No / Text block | MATCH | Good: it is not passed off as revenue |
| C6 | Net income | 2,453 | trends, compare, company | 2,453 | "2025" / none / "FY 2025" | No / No | MATCH |  |
| C7 | Net income, prior year | 4,750 | trends, company | 4,750 | "2024" / "FY 2024" | No / No | MATCH |  |
| C8 | Interest expense | 15,818 | company, compare | 15,818 | "FY 2025" | No / No | MATCH | Under "InterestExpenseOperating". The "Interest Expense" row is blank for FY 2025 |
| C9 | Provision for credit losses | 20,655 | company | 20,655 | "FY 2025" | No / No | MATCH | Listed under the cash flow statement; absent from the income statement |
| C10 | Cash and cash equivalents (balance sheet) | 57,434 | read | 57,434 | "Dec 31, 2025" | Response / No | MATCH | company returns only C11, without saying this is missing |
| C11 | Cash incl. restricted cash (cash flow statement) | 62,093 | company | 62,093 | "FY 2025" | No / No | MATCH | Correctly labeled as including restricted cash |
| C12 | Short-term borrowings | 1,087 | company, compare | 1,087 | "FY 2025" | No / No | MATCH |  |
| C13 | Long-term debt | 49,913 | company, compare | 49,913 | "FY 2025" | No / No | MATCH | The data pack missed this |
| C14 | Total debt (my sum) | 51,000 | company | no total; C12 + C13 = 51,000 | "FY 2025" | No / No | MISSING | The parts are complete here, unlike A10 |
| C15 | Operating cash flow | 27,718 | company | 27,718 | "FY 2025" | No / No | MATCH |  |
| C16 | Capex | 1,578 | company | 1,578 | "FY 2025" | No / No | MATCH |  |
| C17 | Shares outstanding at 2025-12-31 | 625.1M | company (profile) | **601,533,153** | **none** | No / No | WRONG PERIOD | read has 625,102,271 with its date. Same later count as the pack's 602M; `as_of=2026-03-01` doesn't change it |
| C18 | Shares outstanding, 10-K cover (2026-01-31) | 621.9M | company (profile) | **601,533,153** | **none** | No / No | WRONG PERIOD | Not found in any tool output |
| C19 | Diluted EPS | $4.03 | company, compare | 4.03 | "FY 2025" | No / No | MATCH |  |
| C20 | Diluted EPS, prior year | $11.59 | company, compare | 11.59 | "FY 2024" | No / No | MATCH |  |
| C21 | Diluted EPS, prior year, via `eps` | $11.59 | trends | **11.61** | "2024" | No / No | MISMATCH | Basic EPS, unlabeled (as A15). company and compare have 11.59 (C20) |
| C22 | Continuing-operations EPS | $3.36 | company, compare | **"$3"** | "FY 2025" | No / No | MISMATCH | read has 3.36. The table rounds it to whole dollars |
| C23 | Discontinued-operations EPS | $0.67 | read | 0.67 | "Dec 31, 2025" | Response / No | MATCH |  |
| C24 | Net interest margin (2025 / 2024 / 2023) | 7.84 / 6.88 / 6.63% | read | 7.84 / 6.88 / 6.63 | "2025 2024 2023" | Response / No | MATCH |  |
| C25 | CET1 ratio (2025 / 2024 / 2023) | 14.3 / 13.5 / 12.9% | read | 14.3 / 13.5 / 12.9% | "2025 2024 2023" | Response / No | MATCH | notes has 2025 and 2024 |
| C26 | Stress capital buffer | 4.5% | read | 4.5% | "October 1, 2025 through September 30, 2026" | Response / No | MATCH | In a sentence, not a table. The CET1 minimum is also 4.5%, so a parser could pick the wrong one |
| C27 | Net charge-offs | $13.1B | read | 13,102 | "2025" | Response / No | MATCH |  |
| C28 | Net charge-off rate, company | 3.30% | read | 3.30% | "2025" | Response / No | MATCH |  |
| C29 | Net charge-off rate, Credit Card segment | 5.09% (2024: 5.88%) | read | 5.09% (2024: 5.88%) | "2025 2024 2023" | Response / No | MATCH | My note first said 5.12%; see below |
| C30 | Credit Card segment revenue | 39,560 | read, notes | 39,560 | "2025" | Response / No | MATCH | notes: no filing ID |
| C31 | Credit Card segment income (continuing ops) | 645 | read, notes | 645 | "2025" | Response / No | MATCH | notes: no filing ID |
| C32 | Book value per share | $181.76 | read | 181.76 | "2025" | Response / No | MATCH |  |
| C33 | Tangible book value per share | $107.72 | read | 107.72 | "2025" | Response / No | MATCH |  |
| C34 | Discover purchase price | $51.8B | read | $51.8B | "As of the Closing Date" | Response / No | MATCH | In a sentence, in the business section. notes cuts Note 2 short |
| C35 | Discover loans / deposits acquired | $108.2B / $106.9B | read | $108.2B / $106.9B | "as of the Closing Date" | Response / No | MATCH | In sentences |

## Totals

| Ticker | Rows | MATCH, first three tools | MATCH, read or notes | MISMATCH | WRONG PERIOD | MISSING |
|---|---|---|---|---|---|---|
| AAPL | 25 | 11 | 11 | 1 | 0 | 2 |
| COF | 35 | 14 | 16 | 2 | 2 | 1 |
| Both | 60 | 25 | 27 | 3 | 2 | 3 |

The three MISSING rows are my two debt sums (A10, C14), whose parts are all available, and Apple's buybacks on the equity statement basis (A24).

## Error found in my own notes (C29)

The 10-K gives **5.12% for Domestic Card** and **5.09% for the whole Credit Card segment** (2024: 5.91% and 5.88%). See `COF_2026_10-K.txt` l.2982, 3106, 4589 and 4596. COF.md (row 5 and Patterns) called 5.12% the card segment's rate, and `spec/memo-spec.md` F7 repeated it as "the card rate". The conclusion doesn't change: both are well above the company-wide 3.30%. Both files were corrected on 2026-12-23.

## Answers

### 1. What revenue does it return for COF, and does it match the 10-K?

**53,434, which matches total net revenue (C1).** The first three tools agree, and the prior year (39,112, C2) matches too. It avoids the data pack's error of using contract revenue of 8,062 (C5). The output doesn't show which XBRL line the figure came from or whether it was computed, so I can't say why it is right.

### 2. Does every value carry its period, filing ID and XBRL line name?

**No. No value from any of the five tools carries its own filing ID or XBRL line name.**

- **Period:** usually only a label such as "2026" or "FY 2026", with no end date. `edgar_compare`'s metric values have no period, although its growth figure gives both dates. The profile's share counts have no date at all (A13, C17). `edgar_read` does better: its financial statements have full dates as column headings, though its MD&A tables often show only the year.
- **Filing ID:** `edgar_company` lists recent filings separately, but doesn't link any value to one. `edgar_read` gives the accession number once for the whole response. `edgar_notes` gives the filing date and period, but no accession number.
- **XBRL line name:** the tables show standardized labels ("Total Revenue"), not XBRL names. `edgar_notes` does return a concept name, but for a whole text block, not for the numbers inside it.

### 3. When a value doesn't exist, does it say so, or substitute something?

**It depends on the tool, and the silent cases are the risky ones.** Most of the omitted values can be found with read or notes, but only by someone who already knows they are missing.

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

**No.** The numbers are good, and with read and notes nearly all of them are there (52 of 60 rows match). The output is the problem:

1. **No provenance.** Code can't confirm which XBRL line a value came from (every row). Only `edgar_read` ties a response to a filing.
2. **Most values are in text.** `edgar_company` returns statements as drawn tables with wrapped labels and mixed formats ("14.7B shares", "$3"). Only `edgar_trends` and `edgar_compare` return plain numbers, and they cover about eight concepts.
3. **Wrong values look the same as right ones** (A15, C17, C21).
4. **The values memos need most are the hardest to use.** Segments (A18-A22, C30-C31), commercial paper (A7) and nearly all bank metrics (C24-C33) come only from read or notes. Code would have to find the right table, row and column, or a sentence (C26, C34, C35).

`edgar_trends` could serve as a quick cross-check on revenue and net income, with the period and basis checked separately.

## What this means for step 3 of the plan

The gap is sourcing and structure more than coverage: the tools show most values, but not in a form code can check. That still meets the condition for building our own `get_financial_facts`. The benchmark suggests it should return, for each value: the number, unit, exact period dates, accession number and XBRL line name, plus an explicit "not found". It would also need segment values.

Not tested: whether the EdgarTools **library** exposes these fields. This benchmark covers only the MCP server. Some bank metrics (NIM, charge-off rates, tangible book value) appear in MD&A, which usually has no XBRL tags, so they may need a text-based check instead. `edgar_read` returns all of them, which makes it a starting point.

## Rerun with our own `edgar_facts` library (2026-12-23)

Same expected values, using `get_facts(..., as_of="2026-12-16")`. Every value it returned matches, and each carries its period, accession number and XBRL line names.

**It answers 12 of the 35 rows that the first three tools didn't match.** Of the 8 rows still not MATCH in the tables above, it answers 7; only A24 is left.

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

**Still not covered (23 rows).** All but A24 can be read as text with `edgar_read` or `edgar_notes`:
- Segments and products: A18-A22, C30, C31.
- Marketable securities: A5, A6.
- Other bases for buybacks: A24, A25.
- Discontinued-operations EPS (C23), contract revenue (C5) and prior-year gross margin % (A17, which can be computed from `gross_profit` and `revenue`).
- Bank metrics and deal terms: C24, C26-C29, C32-C35.

**Matched by the first three tools, but not offered by `edgar_facts`:** gross margin % (A16, can be computed), cash including restricted cash (C11), COF's debt split (C12, C13; only the total is returned), and COF's operating cash flow and capex (C15, C16; deliberately "not applicable" to a bank).
