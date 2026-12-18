Date: 2026-12-17
Skill: /us-stock-analysis:10k-digest COF (InvestSkill plugin us-stock-analysis 1.15.0)
Input files:
- data/filings/COF/COF_2026_10-K.txt (10-K FY ended 2025-12-31, accession 0000927628-26-000024)
- data/filings/COF/COF_2026_10-K.json (filing metadata: URLs, dates, accession)
- data/fundamentals/COF/COF.md (cross-check only; its revenue, debt and cash do not match the 10-K, see §4)
Run note: retrieval path B (filing fetched with fetch-edgar.js before the run; nothing fetched during it). The file is named "COF_2026_10-K" but covers **fiscal year 2025**. The prior-year 10-K, the proxy and all 2026 10-Qs are not in inputs.

---

```
Data & Sources
  As of:      2025-12-31 (fiscal year end) · shares outstanding as of 2026-01-31 (cover)
  Source:     SEC EDGAR 10-K FY2025, filed 2026-02-19, accession 0000927628-26-000024
  Retrieval:  pasted by user (data/filings/COF, downloaded with fetch-edgar.js on 2026-12-17)
  Confidence: HIGH (for the filing) · note: the filing is 300 days old at the 2026-12-16 price date
```

> **Incomplete-data flags:** (1) Items 10–14 are incorporated from the proxy (not in inputs). (2) The FY2024 10-K is not in inputs, so the Promise Tracker is N/A. (3) Three 2026 10-Qs exist and are not in inputs. (4) This is a very long filing (~12,000 text lines); the digest is based on the Business section, Risk Factors headings, MD&A Selected Financial Data, Executive Summary and segment tables, the capital section, cash flow statement, Note 2 deal summary, Note 19 legal and the auditor's report. Not every note was read in full.

# Capital One Financial Corporation (COF): 10-K Digest
**Fiscal Year:** FY2025, ending 12/31/2025
**Filed:** 2026-02-19
**Source:** SEC EDGAR, https://www.sec.gov/Archives/edgar/data/927628/000092762826000024/cof-20251231.htm
**Prepared:** 2026-12-17
**Language:** English

## 2. Abstract

Capital One is a bank holding company focused on credit cards (74% of revenue), auto and retail banking, and commercial banking. Since May 2025 it also owns the Discover, PULSE and Diners Club payment networks. FY2025 was defined by the **Discover acquisition** (closed 2025-05-18; $51.8B all-stock; $108.2B of loans and $106.9B of deposits). Total net revenue rose 37% to $53.4B and NIM rose to 7.84%. Net income fell 48% to $2.5B ($4.03/share vs $11.59), mainly from an $8.8B day-one allowance on acquired loans and $1.1B of integration costs. Capital strengthened (CET1 14.3%); the quarterly dividend went from $0.60 to $0.80; a $16B buyback was authorized; and a $5.15B acquisition of **Brex** was signed in January 2026. The most material risks are Discover integration (Discover was excluded from the 2025 ICFR assessment and remains under a Federal Reserve consent order) and consumer credit. The tone is measured and heavily regulatory.

## 3. Section Summaries

### 3.1 Business Overview (Item 1)
- **Segments:** Credit Card (domestic and international card, plus the Global Payment Network), Consumer Banking (auto and retail deposits) and Commercial Banking.
- **Structure:** the bank subsidiary is a national association insured by the FDIC.
- **Changes this year:** the Discover merger; sale of the Discover Home Loan Business (2025-11-24); the Brex agreement (2026-01-22; ~$2.58B cash + ~10.6M shares).
- **Headcount:** 76,300 employees (from 52,600).
- **Regulation:** a Category III institution under the tailoring rules. It notes that crossing $700B of assets could change that (assets were $669B).

### 3.2 Risk Factors (Item 1A)
About 30–35 headed risk factors (count approximate from plain-text headings) in groups led by **"Risks Relating to the Transaction and Integration of Discover"** (five integration risks, listed first). Then come macro and credit, liquidity and capital, operational and technology (including models and AI), regulatory and litigation, competition and network-specific risks, and general risks. The top three by prominence:
1. Integration of Discover (cost, time, diversion, attrition).
2. Credit losses and reserve adequacy ("we may incorrectly estimate expected losses").
3. Capital and liquidity requirements and the ability to return capital.

**New-type risks** tied to owning a network: merchant acceptance, network-participant defaults and interchange-fee litigation. Assessment: **specific and material.**

### 3.3 Cybersecurity / Properties (Items 1B–2)
No unresolved staff comments. Cybersecurity has Board-level oversight (Item 1C), and integration is flagged as raising cyber risk. Headquarters is in McLean, Virginia; operations are US-centric, with UK and Canada card businesses. The 10-K includes a "Selected Financial Data" three-year table in MD&A.

### 3.4 MD&A (Item 7)
- **Revenue:** total net revenue $53.4B, +37%: NII $42.9B (+37%) and non-interest income $10.6B (+34%). Growth is largely **inorganic**: the Transaction added $108.2B of loans; average loans rose 25%.
- **Margins and costs:** NIM 7.84% (+96 bps). Efficiency ratio 57.08% (+215 bps). Non-interest expense +42% to $30.5B (integration $1.1B, technology, marketing +29%).
- **Credit:** provision $20.7B (+76%), including the $8.8B non-PCD initial allowance. NCO rate 3.30% (−9 bps); 30+ delinquency 3.59% (−39 bps); allowance $23.4B (5.16% of loans).
- **Capital and liquidity:**
  - CET1 14.3%, Tier 1 leverage 12.5%, TCE 10.7%.
  - Stress capital buffer 4.5% (held at current levels per the Fed's 2026-02-04 notice).
  - Deposits $475.8B; estimated uninsured deposits $71.9B (15%).
  - Borrowings $51.0B.
- **Forward-looking:** no numeric guidance. The NII-sensitivity baseline assumes a 3.25% Fed funds upper bound at end-2026 and end-2027, and NII rises in higher-rate scenarios. The Basel III Finalization Proposal would phase AOCI into CET1.

### 3.5 Financial Statements (Item 8)
- **Income:** total net revenue $53,434M (prior $39,112M); net income $2,453M ($4,750M), including +$365M from discontinued operations; diluted EPS $4.03 ($11.59); continuing ops $3.36.
- **Cash flow:** OCF $27,718M; premises and equipment $1,578M. Bank cash flows are not an FCF measure.
- **Balance sheet:** total assets $669,009M; borrowings $51,000M; stockholders' equity $113,616M; BVPS $181.76; TBVPS $107.72.
- **Audit:** Ernst & Young LLP (auditor since 1994). **Unqualified.** Critical audit matters: (1) allowance for credit losses, credit card ($20.1B); (2) business-combination fair value of intangibles (purchased credit card relationships, Discover network, Discover brand).
- No restatement.

### 3.6 Market Risk (Item 7A → MD&A "Market Risk Profile")
- **Interest rates:** NII sensitivity (12-month, vs a market-implied baseline) is asset-sensitive: NII rises with rates and falls with cuts. Economic value of equity sensitivity is disclosed. The numeric tables were not extracted cleanly from the plain text, so values are not quoted here.
- **FX:** translation risk on UK and Canada operations is hedged with net-investment hedges.

### 3.7 Controls (Item 9A)
Disclosure controls are effective. ICFR is effective, **excluding Discover**, as the SEC permits in the year of acquisition. Discover is being incorporated into ICFR.

### 3.8 Legal Proceedings (Item 3 → Note 19)
- **Interchange litigation:** card-network antitrust suits, now including the acquired Discover network.
- **Discover Card Product Misclassification:** a Federal Reserve consent order (2025-04-18) covering governance, risk management and controls, plus a civil money penalty paid before closing. Merchant class actions are being settled (preliminary approval). The shareholder suit was dismissed (2025-03-31).
- **CFPB consent order (2020)** on Discover student-loan servicing.
- Specific exposure amounts are in Note 19 (not quantified here).

### 3.9 Governance (Items 10–14)
Incorporated from the proxy (not in inputs). Item 9B: 10b5-1 sale plans by the CIO, the President of Commercial Banking and the President of the Global Payment Network (small share counts).

## 4. Key Metrics Table (bank-adapted)

The skill's generic table (gross profit, operating income, FCF, net debt) does not fit a bank. Bank-relevant lines are substituted.

| Metric | FY2025 | FY2024 | YoY Change |
|---|---|---|---|
| Total net revenue | $53.43 B | $39.11 B | +36.6% |
| Net interest income | $42.88 B | $31.21 B | +37.4% |
| Non-interest income | $10.56 B | $7.90 B | +33.6% |
| Provision for credit losses | $20.66 B | $11.72 B | +76.3% |
| Non-interest expense | $30.50 B | $21.49 B | +41.9% |
| Net Income (GAAP) | $2.45 B | $4.75 B | −48.4% |
| EPS Diluted (GAAP) | $4.03 | $11.59 | −65.2% |
| NIM | 7.84% | 6.88% | +96 bps |
| Efficiency ratio | 57.08% | 54.93% | +215 bps |
| NCO rate | 3.30% | 3.39% | −9 bps |
| CET1 | 14.3% | 13.5% | +80 bps |
| Loans HFI (period-end) | $453.62 B | $327.78 B | +38.4% |
| Total deposits (period-end) | $475.77 B | $362.71 B | +31.2% |
| Borrowings (period-end) | $51.00 B | $45.55 B | +12.0% |
| Cash & equivalents (balance sheet) | $57.43 B | $43.23 B | +32.9% |
| Common shares outstanding (period-end) | 625.1 M | 381.2 M | +64.0% |
| TBV per share | $107.72 | $106.97 | +0.7% |

Source: MD&A "Three-Year Summary of Selected Financial Data" (pp. 60–62); Consolidated Balance Sheets; Cash Flows.

**Data pack vs 10-K:**

| Item | Data pack | 10-K |
|---|---|---|
| Revenue | $8,062M ("Total contract revenue", a fee sub-line) | $53,434M |
| Total debt | $1,087M (short-term borrowings only) | $51,000M |
| Cash | $62,093M (incl. restricted cash for securitization investors) | $57,434M |

## 5. Highlights & Concerns

**Highlights**
- **Discover closed:** a payments network plus $108B of loans; revenue +37%, NIM 7.84%. *(Items 1, 7)*
- **Capital stronger after the deal:** CET1 14.3% (+80 bps), TCE 10.7%. *(Item 7)*
- **Credit improving:** NCO −9 bps, 30+ delinquency −39 bps, coverage up to 5.16%. *(Item 7)*
- **Shareholder returns up:** dividend +33%; $16B buyback authorization. *(Item 7)*
- **Stable funding:** uninsured deposits down to 15% of total. *(Item 7)*

**Concerns**
- **GAAP earnings collapsed:** EPS −65%, reported ROTCE 3.2%; day-one CECL allowance of $8.8B. *(Item 7)*
- **Integration and controls:** Discover excluded from ICFR; Fed consent order on Discover governance and controls. *(Items 9A; Note 19)*
- **Efficiency worsened:** opex +45%, integration costs $1.1B and continuing. *(Items 1A, 7)*
- **Card-heavy credit risk:** Credit Card is 74% of revenue; NCO 3.30% vs 2.70% in 2023. *(Item 7)*
- **More deals:** Brex ($5.15B) before Discover integration is finished. *(Item 1)*

## 6. Management Outlook & Forward Guidance

No numeric revenue or EPS guidance.

| Guidance Item | What Management Said | Time Horizon | Source |
|---|---|---|---|
| Rates baseline | Fed funds upper bound 3.25% at end-2026 and end-2027 (sensitivity baseline, not a forecast) | 2026–27 | Item 7 Market Risk |
| Integration | "Will continue to incur substantial expenses related to the integration of Discover" | Ongoing | Item 1A |
| Capital return | $16B buyback authorization (2025-10-21); dividend $0.80/quarter | Ongoing | Item 7 |
| M&A | Brex acquisition expected to close subject to conditions | 2026 | Item 1 |
| Capital rules | SCB 4.5% through Sep 2026, held at current level; AOCI phase-in proposal (3-year transition) | 2026+ | Item 1 |

## 7. Prior-Year Promise Tracker
N/A: prior filing not retrieved. Partial evidence: the Discover merger agreed in Feb 2024 closed in May 2025, so the stated deal was delivered.

## 8. Bull vs. Bear Synthesis

**Bull case**
- Closed-loop network plus the largest card issuer gives economics (interchange, network fees) no other US issuer has.
- NIM of 7.84% and an efficiency ratio of 57% show strong core profitability before one-offs.
- CET1 14.3% is ~5 pts above requirement, leaving room for buybacks and Brex.
- Credit trends improved through 2025.

**Bear case**
- Reported returns are poor (ROTCE 3.2%), and normalization depends on integration going right.
- Discover's control failures (misclassification, consent order) now belong to Capital One.
- The card-heavy book is the most cyclical consumer credit.
- A second acquisition (Brex) adds execution risk.

**Net read:** a strategically transformative but noisy year. The filing supports normalization, but proof sits in 2026 results that are not in inputs. Neutral.

## 9. Notable Disclosures

- **Discover purchase accounting:** consideration $51.8B; identifiable assets $168.6B; intangibles (PCCR, network, brand) are a critical audit matter; goodwill rose to $28.5B.
- **Day-one CECL allowance of $8.8B** on non-PCD acquired loans, run through provision.
- **Discontinued operations:** Discover Home Loan Business sold (2025-11-24); +$365M.
- **Effective tax rate 8.5%** (vs 19.7%). The drivers are not detailed in the sections read.
- **Brex agreement:** $5.15B (2026-01-22).
- **Category III status** at risk above $700B of assets.
- **Dividend raised to $0.80** (Q4 2025); 2025 payout ratio 64.5% on depressed EPS.
- **Data-pack mismatch:** XBRL "revenue" maps to contract revenue only ($8,062M). Any tool using the tag will understate a bank's revenue by ~85%.

## 10. References

1. **SEC EDGAR filing**: Capital One Financial Corporation 10-K, FY2025
   URL: https://www.sec.gov/Archives/edgar/data/927628/000092762826000024/0000927628-26-000024-index.htm
   Filed: 2026-02-19 | Accession No.: 0000927628-26-000024
2. **Item 1, Business** (Discover Acquisition; Agreement to Acquire Brex; Supervision and Regulation)
3. **Item 1A, Risk Factors**
4. **Item 7, MD&A** (Selected Financial Data pp. 60–62; Executive Summary p. 63; Business Segment Results Table 7; Capital Management; Market Risk Profile p. 123)
5. **Item 8, Financial Statements** (Balance Sheet; Cash Flows; Note 2 Business Combinations; Note 19 Commitments, Contingencies, Guarantees and Others; auditor's report pp. 142–143)
6. **Item 9A, Controls and Procedures** (p. 252)
7. Data pack data/fundamentals/COF/COF.md (XBRL companyfacts, retrieved 2026-12-17), used for cross-check; mismatches noted

## Thesis Invalidation

**Re-run this digest when:**
- [ ] Capital One files its FY2026 10-K (due ~Feb 2027) or a 10-K/A
- [ ] A material 8-K discloses a restatement, auditor change, consent-order action or Brex closing
- [ ] 12 months have elapsed since 2026-02-19 (2027-02-19)

```
╔══════════════════════════════════════════════╗
║              INVESTMENT SIGNAL               ║
╠══════════════════════════════════════════════╣
║ Signal:      NEUTRAL                         ║
║ Confidence:  LOW                             ║
║ Horizon:     MEDIUM-TERM                     ║
║ Score:       5.0 / 10                        ║
╠══════════════════════════════════════════════╣
║ Action:      HOLD                            ║
║ Conviction:  WEAK                            ║
╚══════════════════════════════════════════════╝
```

```json
{"investskill": "1", "skill": "10k-digest", "ticker": "COF", "as_of": "2025-12-31", "signal": "NEUTRAL", "confidence": "LOW", "horizon": "MEDIUM-TERM", "score": 5.0, "action": "HOLD", "conviction": "WEAK", "retrieval": "pasted by user", "sources": ["SEC EDGAR 10-K FY2025, filed 2026-02-19, accession 0000927628-26-000024"]}
```

**Disclaimer:** Educational analysis only. Not financial advice.
