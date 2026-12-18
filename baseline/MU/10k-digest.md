Date: 2026-12-17
Skill: /us-stock-analysis:10k-digest MU (InvestSkill plugin us-stock-analysis 1.15.0)
Input files:
- data/filings/MU/MU_2026_10-K.txt (10-K FY ended 2026-09-03, accession 0000723125-26-000023)
- data/filings/MU/MU_2026_10-K.json (filing metadata: URLs, dates, accession)
- data/fundamentals/MU/MU.md (cross-check of statement figures only)
Run note: retrieval path B (filing fetched with fetch-edgar.js before the run; nothing fetched during it). The prior-year 10-K and the proxy statement are not in inputs.

---

```
Data & Sources
  As of:      2026-09-03 (fiscal year end, 53-week year) · shares outstanding as of 2026-10-02
  Source:     SEC EDGAR 10-K FY2026, filed 2026-10-09, accession 0000723125-26-000023
  Retrieval:  pasted by user (data/filings/MU, downloaded with fetch-edgar.js on 2026-12-17)
  Confidence: HIGH
```

> **Incomplete-data flags:** (1) Items 10–14 are incorporated from the proxy statement (not in inputs). (2) The FY2025 10-K is not in inputs, so the Promise Tracker is N/A and risk-factor changes can't be identified. (3) Plain-text source; references use the filing's own page numbers where visible.

# Micron Technology, Inc. (MU): 10-K Digest
**Fiscal Year:** FY2026, ending 09/03/2026 (53 weeks)
**Filed:** 2026-10-09
**Source:** SEC EDGAR, https://www.sec.gov/Archives/edgar/data/723125/000072312526000023/mu-20260903.htm
**Prepared:** 2026-12-17
**Language:** English

## 2. Abstract

Micron makes DRAM (76% of revenue, including HBM for AI accelerators) and NAND (24%) memory and storage. It sells through four business units aligned to cloud, data center, mobile/client and automotive/embedded markets. FY2026 was a record. Revenue rose 256% to $133.2B, gross margin went from 40% to 81% and net income from $8.5B to $85.0B, all on ~180–200% higher selling prices and mid-20% bit growth. The defining strategic development is **take-or-pay "strategic customer agreements"**: multi-year volume commitments, price floors and ceilings, and $12.75B of customer deposits. Management says even floor prices give margins above any past cycle's peak, and remaining performance obligations total about $134B. The most material risk is the memory cycle itself: price volatility is risk factor #1, and the company is adding major capacity (Idaho, New York, Taiwan, Singapore, Japan). The tone is confident, verging on promotional about cycle durability, with standard cautionary language.

## 3. Section Summaries

### 3.1 Business Overview (Item 1)
- **Business units:** CMBU (hyperscale memory and all HBM), CDBU (data-center storage and DRAM for OEMs), MCBU (mobile/PC) and AEBU (auto/industrial/consumer).
- **Manufacturing:** wafer fabs in the US, Japan, Singapore and Taiwan; back-end in Asia and India. About 61,000 employees.
- **Customers:** about half of revenue in each of the last three years came from the top ten customers. In FY2026 that was "over half," and ~60% of revenue came from data center.
- **Changes this year:**
  - Strategic customer agreements.
  - Acquisition of PSMC's Tongluo, Taiwan fab ($1.8B).
  - Micron Research Labs (~$10B over a decade).
  - First production of 1-alpha DDR4 at Manassas.
  - Ground broken on New York fab 1.

### 3.2 Risk Factors (Item 1A)
About **32 headed risk factors** in three groups: Business/Operations/Industry (~21), IP & Litigation (~6), Capitalization & Financial Markets (~5). The count is approximate, from plain-text headings. Top three by prominence:
1. **ASP volatility**: listed first.
2. **Gross margin pressure** from many factors, including "we may not be able to achieve expected returns from capacity expansions."
3. **Geopolitical and international risk**, including the China CAC ban (2023) on critical-information-infrastructure buyers.

Also prominent: **customer and end-market concentration**; **government-incentive clawbacks** and CHIPS Act limits on the business (including buybacks). Added or removed vs the prior filing: N/A. Assessment: **specific and material.**

### 3.3 Unresolved Comments / Cybersecurity / Properties (Items 1B–2)
No unresolved staff comments. Cybersecurity has Board oversight (Item 1C). Properties: major fabs in Boise (Idaho), Manassas (Virginia), Hiroshima (Japan), Singapore and Taiwan (Taichung, Taoyuan, and now Tongluo), plus construction in Idaho and Clay, New York. No Selected Financial Data.

### 3.4 MD&A (Item 7)
- **Revenue:** $133.2B, +256%, all organic. The 53-week year adds about 2%. DRAM +252% (ASP ~+180%, bits mid-20s%); NAND +274% (ASP ~+200%, bits mid-20s%). Every business unit grew more than 200%. MCBU bit shipments *fell* as supply was redirected to data-center units.
- **Margins:** gross margin 81% (40%); operating margin 75% (26%). R&D +49%, SG&A +62% (variable comp).
- **Tax:** ETR 14.8%. Pillar Two is now effective in Singapore, which largely offsets the incentives.
- **Liquidity:** cash and investments $73.45B; debt cut by $10.04B; $12.75B of customer deposits received, repayable 2029–31 if purchase commitments are met.
- **Forward-looking:**
  - Capex ~$11.5B in Q1 FY2027, ~$25B in H1, "higher in the second half."
  - Fab timelines: Idaho 1 mid-2027, Idaho 2 late 2028, New York 2030, Tongluo shipments mid-2027, Singapore HBM packaging early 2027.
  - Strategic agreements to "continue."
  - Buyback authorization raised to $35.16B from 2026-12-09.

### 3.5 Financial Statements (Item 8)
- **Income:** revenue $133,188M (prior $37,378M); net income $84,969M ($8,539M); diluted EPS $74.33 ($7.59).
- **Cash flow:** OCF $89,675M; capex $30,712M; FCF $58,963M (prior $1,668M).
- **Balance sheet:** total assets $195,888M; debt $5,179M (incl. finance leases); equity $138,378M.
- **Audit:** PricewaterhouseCoopers LLP (auditor since 1984). **Unqualified.** The critical audit matter is **revenue recognition** (high auditor effort).
- No restatements.

### 3.6 Market Risk (Item 7A)
- **Interest rates:** +1% lowers the investment portfolio by ~$520M (from $20M, since the portfolio is much larger). Fixed-rate debt carrying value is $2.79B.
- **FX:** functional currency USD, but costs are in CAD, CNY, EUR, INR, JPY, MYR, TWD and SGD. A 10% adverse move = **~$2.91B loss** (from $572M).

### 3.7 Controls (Item 9A)
Disclosure controls and ICFR are effective (COSO 2013). No changes in Q4.

### 3.8 Legal Proceedings (Item 3 → Note 11)
- **Netlist** patent suits (HBM, DIMMs, an ITC Section 337 exclusion request) were **settled on 2026-10-05** under settlement and license agreements. Terms are not disclosed in the excerpt read.
- **BeSang** (3D NAND): non-infringement judgment, now on appeal.
- No material accruals disclosed.

### 3.9 Governance (Items 10–14)
Incorporated from the proxy (not in inputs). Item 9B: **President and Chief Technology and Products Officer Scott DeBoer adopted a 10b5-1 plan** to sell up to 85,632 shares (2026-07-17).

## 4. Key Metrics Table

| Metric | FY2026 | FY2025 | YoY Change |
|---|---|---|---|
| Revenue | $133.19 B | $37.38 B | +256.3% |
| Gross Profit | $107.50 B | $14.87 B | +622.8% |
| Gross Margin % | 80.7% | 39.8% | +4,090 bps |
| Operating Income | $99.34 B | $9.77 B | +916.8% |
| Operating Margin % | 74.6% | 26.1% | +4,850 bps |
| Net Income (GAAP) | $84.97 B | $8.54 B | +895.1% |
| EPS Diluted (GAAP) | $74.33 | $7.59 | +879.3% |
| Operating Cash Flow | $89.68 B | $17.53 B | +411.7% |
| Capital Expenditures | $30.71 B | $15.86 B | +93.7% |
| Free Cash Flow | $58.96 B | $1.67 B | n/m |
| Cash & Equivalents | $38.36 B | $9.64 B | +297.9% |
| Total Debt (incl. finance leases) | $5.18 B | $14.58 B | −64.5% |
| Net Debt / (Net Cash), incl. ST + LT investments | $(68.27) B | $(2.64) B | |
| Shares Outstanding (diluted weighted avg) | 1.143 B | 1.125 B | +1.6% |

Source: Item 8 Consolidated Statements of Operations, Balance Sheets, Cash Flows; MD&A (pp. 55–62).
- FY2025 net cash = 9,642 + 665 + 1,629 − 14,577 = −2,641.
- The data pack shows total debt of $2.79B / $11.53B, which excludes finance leases, and excludes long-term marketable investments from net debt.

## 5. Highlights & Concerns

**Highlights**
- **Record year:** revenue +256%, gross margin 81%, EPS $74.33. *(Item 7)*
- **Take-or-pay contracts** with price floors; ~$134B of remaining performance obligations; $12.75B of deposits. *(Item 7; Note 16)*
- **Balance sheet transformed:** net cash went from ~$2.6B to $68.3B; $10B of debt repaid. *(Items 7, 8)*
- **HBM and data-center mix:** CMBU and CDBU were 60% of revenue at 72–79% operating margins. *(Item 7)*
- **Capital return expanding:** $35.16B buyback authorization; dividend "aim to grow." *(Item 5)*

**Concerns**
- **Earnings rest on price:** bits grew only mid-20s% while ASPs roughly tripled. *(Item 7)*
- **Capacity wave coming:** Micron's own fabs (2027–2030) plus "returns from capacity expansions" listed as a risk. *(Items 1A, 7)*
- **Concentration:** top ten customers are over half of revenue; data center ~60%. *(Item 1A)*
- **Revenue recognition is the critical audit matter;** pricing-adjustment liabilities to customers are rising. *(Auditor's report; Item 7)*
- **FX exposure up 5x** (10% move = $2.91B); government-incentive clawback risk. *(Items 7A, 1A)*

## 6. Management Outlook & Forward Guidance

| Guidance Item | What Management Said | Time Horizon | Source |
|---|---|---|---|
| Margin | Strategic agreements, "even at floor pricing levels," to give gross margins "meaningfully above our peak quarterly margins in any past cycle" | Multi-year | Item 7 |
| Capex | ~$11.5B in Q1 FY2027; ~$25B in H1 FY2027; higher in H2 (net of incentives) | FY2027 | Item 7 |
| Capacity | Idaho 1 DRAM output mid-2027; Idaho 2 late 2028; NY fab 1 in 2030; Tongluo mid-2027; Singapore HBM packaging early 2027 and NAND fab H2 2028; Hiroshima late 2028 | 2027–2030 | Item 7 |
| Capital allocation | Buyback authorization $35.16B from 2026-12-09 (100% of adjusted FCF, less CHIPS grants); $0.15 quarterly dividend, "aim to grow" | Ongoing | Item 5 |
| R&D | Micron Research Labs, ~$10B over 10 years | Decade | Item 7 |
| Bit share | Objective of "maintaining stable bit share" | Long-term | Item 7 |

No explicit revenue guidance in the 10-K.

## 7. Prior-Year Promise Tracker
N/A: prior filing not retrieved. Partial evidence from this filing: the June 2025 plan for a second Idaho fab moved to construction in 2026, and the New York ground-breaking happened in January 2026. Both are consistent with stated plans, but the prior 10-K's exact commitments can't be checked.

## 8. Bull vs. Bear Synthesis

**Bull case**
- AI demand is "outpacing industry supply," and HBM and data-center mix lift structural margins.
- Take-or-pay contracts with floors and deposits could dampen the memory cycle for the first time.
- A net-cash balance sheet funds capacity *and* a $35B buyback.
- Every business unit runs ≥71% operating margins, so strength is broad.

**Bear case**
- Earnings are price-driven at record margins. Memory has always mean-reverted (GM was 22% in FY2024).
- Industry and Micron capacity additions land in 2027–2028.
- Take-or-pay contracts are only as strong as customers' willingness to honor them in a glut. Deposits must be returned if commitments are met, so they are not revenue.
- The 53-week year and price-protection accruals add noise; revenue recognition is the critical audit matter.

**Net read:** an exceptional filing describing a cycle peak, with a credible but unproven argument that the cycle has changed. Neutral. Valuation is judged in stock-eval and stock-valuation.

## 9. Notable Disclosures

- **Remaining performance obligations of ~$134B** under strategic agreements, "not expected to be indicative of future revenue."
- **$12.75B of customer deposits** (financing inflow), repayable 2029–2031; letters of credit required from some customers.
- **Tongluo fab acquisition** from PSMC for $1.8B cash (March 2026).
- **Pillar Two** effective in Singapore; the tax-incentive benefit is now $2.21B ($1.93/share).
- **Q4 FY2026 alone:** OCF $43.97B and net capex $10.77B (Item 5 adjusted-FCF reconciliation).
- **Netlist settlement** (2026-10-05) after an ITC investigation was instituted (2026-09-23).
- **Inventory is tested for NRV as a single pool** across DRAM, NAND and NOR.
- **10b5-1 plan** by the President/CTO.

## 10. References

1. **SEC EDGAR filing**: Micron Technology, Inc. 10-K, FY2026
   URL: https://www.sec.gov/Archives/edgar/data/723125/000072312526000023/0000723125-26-000023-index.htm
   Filed: 2026-10-09 | Accession No.: 0000723125-26-000023
2. **Item 1, Business**
3. **Item 1A, Risk Factors**
4. **Item 5, Market for Common Equity** (pp. 52–54)
5. **Item 7, MD&A** (pp. 55–64)
6. **Item 7A, Market Risk** (p. 65)
7. **Item 8, Financial Statements and Notes** (Notes 9, 11, 15, 16, 20)
8. **Item 9A, Controls and Procedures** (p. 97)
9. Data pack data/fundamentals/MU/MU.md (XBRL companyfacts, retrieved 2026-12-17), used only to cross-check figures

## Thesis Invalidation

**Re-run this digest when:**
- [ ] Micron files its FY2027 10-K or a 10-K/A
- [ ] A material 8-K discloses a restatement, auditor change or strategic-agreement renegotiation
- [ ] 12 months have elapsed since 2026-10-09

```
╔══════════════════════════════════════════════╗
║              INVESTMENT SIGNAL               ║
╠══════════════════════════════════════════════╣
║ Signal:      NEUTRAL                         ║
║ Confidence:  MEDIUM                          ║
║ Horizon:     MEDIUM-TERM                     ║
║ Score:       5.0 / 10                        ║
╠══════════════════════════════════════════════╣
║ Action:      HOLD                            ║
║ Conviction:  WEAK                            ║
╚══════════════════════════════════════════════╝
```

```json
{"investskill": "1", "skill": "10k-digest", "ticker": "MU", "as_of": "2026-09-03", "signal": "NEUTRAL", "confidence": "MEDIUM", "horizon": "MEDIUM-TERM", "score": 5.0, "action": "HOLD", "conviction": "WEAK", "retrieval": "pasted by user", "sources": ["SEC EDGAR 10-K FY2026, filed 2026-10-09, accession 0000723125-26-000023"]}
```

**Disclaimer:** Educational analysis only. Not financial advice.
