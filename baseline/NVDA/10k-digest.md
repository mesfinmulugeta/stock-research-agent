Date: 2026-12-17
Skill: /us-stock-analysis:10k-digest NVDA (InvestSkill plugin us-stock-analysis 1.15.0)
Input files:
- data/filings/NVDA/NVDA_2026_10-K.txt (10-K FY ended 2026-01-25, accession 0001045810-26-000021)
- data/filings/NVDA/NVDA_2026_10-K.json (filing metadata: URLs, dates, accession)
- data/fundamentals/NVDA/NVDA.md (cross-check of statement figures only)
Run note: retrieval path B (filing fetched with fetch-edgar.js before the run; nothing fetched during it). The prior-year 10-K, the 2026 proxy and all FY2027 10-Qs are not in inputs.

---

```
Data & Sources
  As of:      2026-01-25 (fiscal year end) · shares outstanding as of 2026-02-20
  Source:     SEC EDGAR 10-K FY2026, filed 2026-02-25, accession 0001045810-26-000021
  Retrieval:  pasted by user (data/filings/NVDA, downloaded with fetch-edgar.js on 2026-12-17)
  Confidence: HIGH (for the filing) · note: the filing is 294 days old at the 2026-12-16 price date
```

> **Incomplete-data flags:** (1) Items 10–14 are incorporated from the 2026 proxy statement (not in inputs). (2) The FY2025 10-K is not in inputs, so the Promise Tracker is N/A and risk-factor changes can't be identified. (3) Three FY2027 10-Qs have been filed since this 10-K and are not in inputs, so this digest describes a year that ended 11 months ago. (4) Plain-text source, so page references are the filing's own page numbers where visible.

# NVIDIA Corporation (NVDA): 10-K Digest
**Fiscal Year:** FY2026, ending 01/25/2026
**Filed:** 2026-02-25
**Source:** SEC EDGAR, https://www.sec.gov/Archives/edgar/data/1045810/000104581026000021/nvda-20260125.htm
**Prepared:** 2026-12-17
**Language:** English

## 2. Abstract

NVIDIA sells accelerated-computing platforms: GPUs, CPUs, networking, systems and software. These now make it "a data center scale AI infrastructure company," with Data Center at 90% of revenue. FY2026 revenue rose 65% to $215.9B, net income rose 65% to $120.1B and free cash flow reached $96.7B. Gross margin fell 3.9 pts to 71.1%, from the shift to full-rack Blackwell systems and a $4.5B H20 charge after China export licensing. The key strategic development is NVIDIA's move into **financing and seeding its own ecosystem**: $17.5B of private investments (including AI model makers that buy its products), a ~$17B Groq license-and-hire, $3.5B of data-center guarantees, and a pending OpenAI investment. The most material risks are export controls, plus a supply-and-demand mismatch with $95.2B of supply commitments against a customer base where two direct customers make up 36% of revenue. The tone is confident but noticeably more cautionary: capital, energy and data-center availability for *customers* is now flagged as "crucial."

## 3. Section Summaries

### 3.1 Business Overview (Item 1)
- **Segments:** Compute & Networking ($193.5B) and Graphics ($22.5B).
- **End markets:** Data Center $193.7B (compute $162.4B, networking $31.4B), Gaming $16.0B, ProViz $3.2B, Automotive $2.3B.
- **Product cadence:** one new architecture a year. Blackwell is the majority of Data Center revenue; Blackwell Ultra (GB300) began shipping in Q2 FY2026; Rubin is next.
- **Manufacturing:** fabless, with supply "mainly concentrated in Asia" and now expanding into the US and Latin America.
- **People:** about 42,000 employees in 38 countries (31,000 in R&D), including about 6,000 in Israel.
- **New this year:** the Groq license, the ecosystem investment program, and the change to reporting geography by customer HQ.

### 3.2 Risk Factors (Item 1A)
There are **23 summary risk factors** in four groups: Industry & Markets (2), Demand/Supply/Manufacturing (3), Global Operating Business (10), Regulatory/Legal/Stock (8). Top three by prominence and space:
1. **Supply/demand mismatch** from long lead times and non-cancellable orders, which has *already* led to mismatches (H20).
2. **Export controls:** an extended discussion of China and AI-diffusion rules. NVIDIA says its "competitive position has been harmed."
3. **Competition and evolving industry needs**, including open-source models deployed on competitors' platforms.

Also new-feeling: **"Commercial arrangements expose us to counterparty risks,"** tied to the guarantees and investments. Additions and removals vs the prior filing: N/A. Assessment: **specific and material.**

### 3.3 Unresolved Comments / Cybersecurity / Properties (Items 1B–2)
No unresolved staff comments. Cybersecurity is overseen through management and the board (Item 1C). Long-lived assets total $10.4B: US $5.1B, Taiwan $3.2B, Israel $1.5B. No Selected Financial Data (Item 6 [Reserved]).

### 3.4 MD&A (Item 7)
- **Revenue:** $215.9B, +65%, all organic as stated. Data Center +68% (compute +59%, networking +142% on NVLink for GB200/GB300); Gaming +41%; ProViz +70%; Auto +39%.
- **Margins:** gross margin 71.1% (−3.9 pts). Inventory provisions of $7.2B (incl. H20) less $1.5B of releases cost 2.6 pts. Opex +41%: R&D +43% (compute and infrastructure +79%). Operating margin 60.4% (−2.0 pts).
- **Other income:** $9.0B, mainly unrealized gains on equity stakes including Intel.
- **Tax:** ETR 15.1% (13.3%); OBBBA effects included.
- **Liquidity:** $62.6B cash and marketable securities; debt $8.5B ($1.0B due within a year); commercial paper program raised to $25B (none outstanding).
- **Forward-looking:**
  - Capex will **increase** in FY2027.
  - Supply constraints will hurt Gaming from Q1 FY2027.
  - An OpenAI investment and partnership agreement is being finalized, with no assurance it closes.
  - H200 China licenses carry a 25% US import tariff, and no revenue has come from them yet.

### 3.5 Financial Statements (Item 8)
- **Income:** revenue $215,938M (prior $130,497M); net income $120,067M ($72,880M); diluted EPS $4.90 ($2.94).
- **Cash flow:** OCF $102,718M; capex $6,042M; FCF $96,676M (prior $60,853M).
- **Balance sheet:** total assets $206,803M; debt $8,468M; equity $157,293M.
- **Audit:** PricewaterhouseCoopers LLP (auditor since 2004). **Unqualified** opinions on the statements and on internal control. The critical audit matter is **inventory provisions and excess purchase commitments**.
- No restatements.

### 3.6 Market Risk (Item 7A)
- **Interest rates:** a 0.5% yield-curve decrease changes the investment portfolio's fair value by about $0.2B. The notes are fixed-rate.
- **Equity prices:** a 10% fall in public equity holdings = −$1.8B (up from insignificant a year ago). Private stakes have no sensitivity disclosed.
- **FX:** minimal, since sales are in USD. A 10% USD move = −$180M (AOCI) / −$124M (pre-tax).

### 3.7 Controls (Item 9A)
Disclosure controls and ICFR are effective (COSO 2013). No material weakness. A phased ERP upgrade is ongoing.

### 3.8 Legal Proceedings (Item 3 → Note 12)
- A 2018 securities class action (crypto-related channel inventory, 2017–18) and related derivative suits remain pending. The Supreme Court dismissed NVIDIA's cert petition as improvidently granted.
- **No accrual.** Loss is "reasonably possible" but not estimable.

### 3.9 Governance (Items 10–14)
Mostly incorporated from the 2026 proxy (not in inputs). Item 9B: **CFO Colette Kress adopted a 10b5-1 plan to sell 500,000 shares** (2025-12-18, expiring 2027-03-23), and director John Dabiri adopted one (~3,984 shares). An agreement with Microsoft is cited as a possible change-of-control deterrent (Item 1A).

## 4. Key Metrics Table

| Metric | FY2026 | FY2025 | YoY Change |
|---|---|---|---|
| Revenue | $215.94 B | $130.50 B | +65.5% |
| Gross Profit | $153.46 B | $97.86 B | +56.8% |
| Gross Margin % | 71.1% | 75.0% | −390 bps |
| Operating Income | $130.39 B | $81.45 B | +60.1% |
| Operating Margin % | 60.4% | 62.4% | −200 bps |
| Net Income (GAAP) | $120.07 B | $72.88 B | +64.7% |
| EPS Diluted (GAAP) | $4.90 | $2.94 | +66.7% |
| Operating Cash Flow | $102.72 B | $64.09 B | +60.3% |
| Capital Expenditures | $6.04 B | $3.24 B | +86.7% |
| Free Cash Flow | $96.68 B | $60.85 B | +58.9% |
| Cash & Equivalents | $10.61 B | $8.59 B | +23.5% |
| Total Debt | $8.47 B | $8.46 B | +0.1% |
| Net Debt / (Net Cash), cash + all marketable securities | $(54.09) B | $(34.75) B | |
| Shares Outstanding (diluted weighted avg) | 24.51 B | 24.80 B | −1.2% |

Source: Item 8 / Part IV Item 15 Consolidated Statements of Income, Balance Sheets and Cash Flows; MD&A Liquidity (p. 42–44). Marketable securities of $51.95B include about $12.4B of public equity.

## 5. Highlights & Concerns

**Highlights**
- **Revenue +65% to $215.9B**, with networking +142% as NVLink rack-scale systems ramp. *(Item 7)*
- **FCF $96.7B**; net cash; interest coverage above 500x. *(Item 8)*
- **One-year architecture cadence** maintained: Blackwell → Blackwell Ultra → Rubin. *(Item 7)*
- **US-led demand:** US-HQ customers are 69% of revenue, which reduces dependence on China (9%). *(Note 16)*
- **New $60B buyback authorization** (Aug 2025); $58.5B remaining at year end. *(Item 5)*

**Concerns**
- **Customer concentration jumped:** two direct customers are 22% + 14% of revenue, and one AI company contributed "a meaningful amount" indirectly. *(Item 7)*
- **Gross margin −3.9 pts**, and **$7.2B of inventory provisions**; inventory valuation is the critical audit matter. *(Item 7, auditor's report)*
- **Working capital swelling:** inventory +112%, receivables +67%, and $95.2B of supply commitments. *(Items 7, 8; Note 12)*
- **Vendor-financing exposure:** $17.5B of private investments including customers, $3.5B of guarantees, $27B of cloud buy-back commitments. *(Item 7; Note 12)*
- **Export controls:** $4.5B H20 charge; China share halved; new 25% tariff on H200 licenses. *(Items 1A, 7)*

## 6. Management Outlook & Forward Guidance

No numeric revenue or margin guidance in the 10-K.

| Guidance Item | What Management Said | Time Horizon | Source |
|---|---|---|---|
| Capex | "We expect to increase capital expenditures in fiscal year 2027" | FY2027 | Item 7 |
| Gaming | Supply constraints "a headwind … in the first quarter of fiscal 2027 and beyond" | Q1 FY2027+ | Item 7 |
| Product roadmap | One-year cadence; Rubin platform next | Multi-year | Item 7 |
| Ecosystem investing | "Expect to continue investing in our ecosystem"; finalizing an OpenAI agreement; $11.4B of investment commitments through FY2027 | FY2027 | Item 7; Note 12 |
| Capital return | $58.5B authorization remaining; dividends at the Board's discretion | Ongoing | Item 5 |
| Supply chain | Expanding into the US and Latin America | Multi-year | Item 7 |

## 7. Prior-Year Promise Tracker
N/A: prior filing not retrieved (the FY2025 10-K is not in data/filings/NVDA/).

## 8. Bull vs. Bear Synthesis

**Bull case**
- Unmatched scale and growth: $216B revenue, +65%, 60% operating margin, $97B FCF.
- Platform breadth: networking +142% shows NVIDIA sells whole systems, not just chips.
- A fortress balance sheet funds both buybacks and ecosystem lock-in.
- Demand has shifted to the US (69%), reducing China and export-control exposure.

**Bear case**
- The cycle shows: working capital, $95B of commitments, inventory provisions and the H20 write-off.
- Concentration plus circularity: two customers are 36% of revenue, and NVIDIA is investing in, guaranteeing and buying capacity from its customers.
- Margins are past peak (75% → 71%) as the mix shifts to full systems.
- About 7% of pre-tax income came from equity gains, not operations.

**Net read:** the filing shows peak-cycle strength with clearly rising risk markers. On the filing alone, neutral-to-cautious. For a valuation call, see stock-eval and stock-valuation.

## 9. Notable Disclosures

- **Groq (Note 2):** a non-exclusive license plus hires, not an acquisition, yet it produced **$14.4B of goodwill** and a $2.5B intangible. $13.0B paid, plus $4.0B due within a year.
- **Non-marketable equity securities** rose from $3.4B to **$22.3B** ($17.4B of net additions).
- **$3.5B of land, power and shell guarantees** to early-stage data-center companies.
- **$27B of multi-year cloud service commitments**, buying compute from CSPs for R&D.
- **Geography method changed** to customer-HQ basis in Q3 FY2026, with prior periods recast.
- **Product warranty liability** rose from $1.3B to $2.8B, consistent with system-level complexity.
- **Unrecognized tax benefits of $4.0B**; IRS is examining FY2023–24.
- **10b5-1 plan by the CFO** (500,000 shares).

## 10. References

1. **SEC EDGAR filing**: NVIDIA Corporation 10-K, FY2026
   URL: https://www.sec.gov/Archives/edgar/data/1045810/000104581026000021/0001045810-26-000021-index.htm
   Filed: 2026-02-25 | Accession No.: 0001045810-26-000021
2. **Item 1, Business**
3. **Item 1A, Risk Factors**
4. **Item 5, Market for Common Equity** (pp. 33–35)
5. **Item 7, MD&A** (pp. 36–44)
6. **Item 7A, Market Risk** (pp. 44–45)
7. **Item 9A, Controls and Procedures** (pp. 45–46)
8. **Part IV Item 15, Financial Statements and Notes** (Notes 2, 5, 8, 11, 12, 16)
9. Data pack data/fundamentals/NVDA/NVDA.md (XBRL companyfacts, retrieved 2026-12-17), used only to cross-check figures

## Thesis Invalidation

**Re-run this digest when:**
- [ ] NVIDIA files its FY2027 10-K or a 10-K/A. **Due around late February 2027; the current digest is already 10 months old.**
- [ ] A material 8-K discloses a restatement or auditor change
- [ ] 12 months have elapsed since 2026-02-25 (2027-02-25)

```
╔══════════════════════════════════════════════╗
║              INVESTMENT SIGNAL               ║
╠══════════════════════════════════════════════╣
║ Signal:      NEUTRAL                         ║
║ Confidence:  LOW                             ║
║ Horizon:     LONG-TERM                       ║
║ Score:       5.5 / 10                        ║
╠══════════════════════════════════════════════╣
║ Action:      HOLD                            ║
║ Conviction:  WEAK                            ║
╚══════════════════════════════════════════════╝
```

```json
{"investskill": "1", "skill": "10k-digest", "ticker": "NVDA", "as_of": "2026-01-25", "signal": "NEUTRAL", "confidence": "LOW", "horizon": "LONG-TERM", "score": 5.5, "action": "HOLD", "conviction": "WEAK", "retrieval": "pasted by user", "sources": ["SEC EDGAR 10-K FY2026, filed 2026-02-25, accession 0001045810-26-000021"]}
```

**Disclaimer:** Educational analysis only. Not financial advice.
