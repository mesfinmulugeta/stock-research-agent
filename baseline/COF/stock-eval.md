Date: 2026-12-17
Skill: /us-stock-analysis:stock-eval COF (InvestSkill plugin us-stock-analysis 1.15.0), sector pack: **bank** (applied automatically, SIC 6021)
Input files:
- data/fundamentals/COF/COF.md (data pack, fetch-fundamentals.js, 2026-12-17; price line filled 2026-12-17). Used as-is; known errors listed below.
- data/filings/COF/COF_2026_10-K.txt (10-K FY ended 2025-12-31, accession 0000927628-26-000024)
- data/filings/COF/COF_2026_10-K.json (filing metadata)
Run note: run only on the files above, with no web search and no other data. Anything the skill asks for that these files do not contain is marked "not in inputs". Assumptions I chose myself are marked "ASSUMPTION".

---

# Capital One Financial Corporation (COF): Stock Evaluation (bank pack)

```
Data & Sources
  As of:      2025-12-31 (fiscal year end, FY2025) · price as of 2026-12-16 close
  Source:     SEC EDGAR 10-K FY2025 (filed 2026-02-19, accession 0000927628-26-000024): primary source for every bank KPI below
              Data pack (fetch-fundamentals.js, XBRL companyfacts, 2026-12-17): used only for share count and cash-flow lines; its revenue, debt and cash are wrong (see below)
              Shares: 602M per data pack (10-Q cover as of 2026-09-30; that 10-Q is not in inputs). 10-K: 625.1M at 2025-12-31
              Price: $163.51 close 2026-12-16, unadjusted, Yahoo Finance via yfinance 1.9.0 (fetched 2026-12-17)
  Retrieval:  pasted by user (local files in data/)
  Confidence: HIGH for 10-K figures · LOW for current-state conclusions (fundamentals end 350 days before the price)
```

> ⚠️ **Stale fundamentals.** The 10-K covers the year ended **2025-12-31**, 350 days before the price date. Q1–Q3 2026 10-Qs are not in inputs. The share price fell **33%** from the 10-K's year-end price of $242.36 (10-K Selected Financial Data) to $163.51. Nothing in the inputs explains that move.

**The data pack disagrees with the 10-K.** Per the skill's rule, I show both, prefer the primary source, and don't average:

| Item | Data pack | 10-K | Used |
|---|---|---|---|
| Revenue | $8,062M ("Total contract revenue", a fee sub-line) | **$53,434M** total net revenue | 10-K |
| Total debt | $1,087M (short-term borrowings only) | **$51,000M** borrowings | 10-K |
| Cash | $62,093M (incl. restricted cash for securitization investors) | $57,434M (balance sheet) | 10-K |
| Net margin | 30.4% | 4.6% (NI / total net revenue) | 10-K |
| FCF | $26,140M | not meaningful for a bank | dropped |

The pack also leaves 11 lines untagged and has no bank KPIs (NIM, CET1, NCO, deposits). Those gaps are recorded in notes/COF.md.

**Bank pack applied.** Swapped in: CET1, NIM, efficiency, NCO, allowance/loans, loan-to-deposit ratio, uninsured deposits, AOCI vs TCE, ROTCE and P/TBV. **Dropped** (not meaningful for a bank): P/E as the primary multiple, EV/EBITDA, Altman Z, Beneish, current ratio, DSO/DIO, debt/equity, FCF, Piotroski F-Score, and the FCF-based DCF. Deposits and loans are the business, not its financing.

## 1. Investment Thesis Summary

2025 was a **transition year**. Capital One closed its all-stock acquisition of Discover on 2025-05-18 ($51.8B consideration; $108.2B of loans; $106.9B of deposits), which brought a payments network (Discover/PULSE/Diners). Total net revenue rose 37% to $53.4B and NIM widened to 7.84%. GAAP profit collapsed (EPS $4.03 vs $11.59) because of an **$8.8B day-one allowance** for acquired non-PCD loans and $1.1B of integration costs, so reported ROTCE was only 3.2%. Adding those back, normalized EPS is about **$15** and ROTCE about **14%**. At $163.51 the stock trades at **1.52x TBV** (Dec 2025 TBV $107.72), roughly what a 14% ROTCE justifies at an assumed 10–11% cost of equity. **About fair, with integration and consumer-credit risk.**

## 2. Company Overview

- **Segments (FY2025):**

| Segment | Total net revenue $M | Share | Net income $M |
|---|---|---|---|
| Credit Card | 39,560 | 74% | 645 (after the day-one provision) |
| Consumer Banking (auto, retail deposits) | 10,433 | 19% | 1,225 |
| Commercial Banking | 3,655 | 7% | 1,043 |
| Other | (214) | | (825) |
| **Total** | **53,434** | | **2,088** (continuing ops) |

- **Network:** Discover, PULSE and Diners Club ("Global Payment Network"), with $401.8B of network volume since closing. Capital One now issues cards, runs the network and acquires merchants.
- **Scale:** total assets $669.0B; loans HFI $453.6B; deposits $475.8B; 76,300 employees.
- **Pending deal:** **Brex** ($5.15B: ~$2.58B cash + ~10.6M shares; agreement dated 2026-01-22).
- **Divested:** Discover Home Loan Business (2025-11-24); income from discontinued operations was $365M.
- **Moat:** **narrow-to-wide.** Card scale, data and underwriting, and now a closed-loop network. It faces interchange litigation and pricing pressure (Item 1A).

## 3. Bank Financial Health (bank pack KPIs; all from the 10-K Selected Financial Data unless noted)

| KPI | 2025 | 2024 | 2023 | Read |
|---|---|---|---|---|
| Net interest margin | 7.84% | 6.88% | 6.63% | Very high (card-heavy); +96 bps |
| Total net revenue margin | 9.77% | 8.62% | 8.34% | |
| Efficiency ratio | 57.08% | 54.93% | 55.23% | **<60% = good**; worsened with integration |
| Operating efficiency ratio | 46.06% | 43.27% | 44.33% | |
| Net charge-off rate | 3.30% | 3.39% | 2.70% | Elevated vs 2023, improving; card-heavy book |
| 30+ day delinquency | 3.59% | 3.98% | 3.99% | Improving |
| Allowance / loans | 5.16% | 4.96% | 4.77% | Coverage rising |
| CET1 (Basel III standardized) | 14.3% | 13.5% | 12.9% | vs **9.0%** requirement (4.5% min + 4.5% SCB) → **~5.3 pts excess** |
| Tier 1 leverage | 12.5% | 11.6% | 11.2% | |
| TCE ratio | 10.7% | 8.6% | 8.2% | |
| ROA | 0.35% | 0.99% | 1.04% | Depressed by the day-one provision |
| ROTCE (reported) | 3.16% | 11.18% | 13.04% | Depressed |
| BVPS / TBVPS | $181.76 / $107.72 | $159.44 / $106.97 | $152.71 / $99.78 | TBV ~flat: goodwill and intangibles from Discover |

- **Funding and liquidity:**
  - Loan-to-deposit ratio 95.3% (453.6 / 475.8).
  - Estimated **uninsured deposits $71.9B, about 15% of deposits** (2024: 18%). This is a retail-funded base with low run risk.
  - Borrowings $51.0B.
- **AOCI:** −$5.5B, about **8% of TCE** (TCE ≈ $67.3B). HTM securities "not material," so there is no hidden HTM loss. Excluded from CET1 under Category III rules; the Basel III Finalization Proposal would phase it in.
- **Deposit beta:** not computable from inputs (needs the rate path). The 10-K cites "lower rates paid on deposits" as a NII driver.
- **Stress capital buffer:** 4.5% for Oct 2025–Sep 2026, held at current levels per the Fed's 2026-02-04 notice.

## 4. Valuation (bank multiples; price $163.51)

| Metric | Current | Basis |
|---|---|---|
| Market cap | $98.4B (602M sh) / $102.2B (625.1M sh) | data pack share count / 10-K year-end |
| **P/TBV** | **1.52x** | TBVPS $107.72 (Dec 2025) |
| P/B | 0.90x | BVPS $181.76 |
| P/E (GAAP) | 40.6x | EPS $4.03, distorted by the day-one provision |
| P/E (continuing ops) | 48.7x | $3.36 |
| P/E (normalized, ASSUMPTION) | **10.9x** | ~$14.95 EPS (below) |
| Dividend yield | 1.96% | $0.80 quarterly × 4 = $3.20 (raised from $0.60 in Q4 2025) |
| Dividend payout (2025, per 10-K) | 64.5% | Normalized: ~21% |

**Normalized earnings (ASSUMPTION):** pre-tax $2,281M + day-one allowance $8,800M + integration $1,100M = $12,181M. Tax at 21% (reported ETR of 8.5% treated as non-recurring) gives $9,623M, less preferred and participating-securities dividends ($278M), = **~$9,345M**. Per share: $14.95 on 625.1M shares; $17.27 on 541M average diluted. This *understates* run-rate, because Discover is in the numbers for only ~7.5 months.

**Justified P/TBV = (ROTCE − g) / (CoE − g)**, with g = 3% (ASSUMPTION):

| CoE \ ROTCE | 12% | 14% | 16% |
|---|---|---|---|
| 10% | 1.29x → $139 | 1.57x → $169 | 1.86x → $200 |
| 11% | 1.12x → $121 | **1.38x → $148** | 1.62x → $175 |
| 12% | 1.00x → $108 | 1.22x → $132 | 1.44x → $156 |

Normalized ROTCE ≈ 9,345 / TCE 67,336 = **13.9%**. Base case (11% CoE, 14% ROTCE): **$148**. The price of $163.51 implies about 15% ROTCE at an 11% CoE, or 14% at a 10% CoE.

## 5. Key Ratios
The generic ratio table (current ratio, D/E, interest coverage, asset turnover, DSO/DIO) is **dropped per the bank pack.** The bank KPIs in §3 replace it. DuPont: ROA 0.35% × equity multiplier 6.3x (avg assets / avg equity) ≈ ROE 2.2%. Both factors are distorted by the merger year.

## 6. Peer Comparison
Not in inputs. 10-K data points: year-end market cap was $151.5B in 2025 vs $68.0B in 2024, mostly from issuing shares for Discover. Period-end price was $242.36 vs $178.32.

## Quality Scoring (bank pack)
- **Piotroski F-Score: dropped** (bank pack "ignore" list; leverage, liquidity and margin tests don't apply to deposit-funded lenders).
- **Earnings quality:**
  - The 2025 GAAP loss of earnings power comes from a **non-cash, day-one CECL charge** (an accounting artifact of acquisitions under CECL) plus disclosed integration costs. Both are identifiable.
  - Provision of $20.7B vs NCOs of $13.1B: reserve build of ~$7.6B, almost all the acquisition allowance.
  - ETR 8.5% (vs ~19–20% before): low and unexplained in the sections read. Treated as non-recurring.
  - **Critical audit matters (EY, auditor since 1994):** (1) allowance for credit losses, card ($20.1B); (2) business-combination fair values of intangibles (PCCR, Discover network, Discover brand).
- **Controls:** management **excluded Discover** from its 2025 ICFR assessment, as the SEC permits for acquisitions. Discover had a **Federal Reserve consent order** (April 2025) over its card-misclassification problem, covering governance, risk management and internal controls. Capital One has committed to satisfy it.

**ROTCE vs cost of equity:** reported 3.2% < CoE (value-destroying in 2025, as reported). Normalized ~14% > an assumed 10–11% CoE (value-creating). 2026 results, not in inputs, decide which is true.

## DCF Framework
**Dropped per bank pack:** an FCF DCF is not meaningful for a bank. The P/TBV–ROTCE framework above takes its place. stock-valuation adds a residual-income model.

## Management Quality Assessment
- **Capital allocation:**
  - Completed the largest card-industry merger; sold the Discover home-loan unit; agreed to buy Brex ($5.15B).
  - Raised the dividend 33% ($0.60 → $0.80).
  - **$16B buyback** authorized 2025-10-20; $3.8B repurchased in 2025 (~4% of market cap).
  - CET1 rose to 14.3% despite the deal.
- **Credibility:** integration costs ($1.1B in 2025) are disclosed. Synergy targets and guidance history are not in inputs.
- **Insider:** Item 9B lists 10b5-1 sale plans by the CIO (≤8,241 sh), President Commercial Banking (≤36,488 sh) and President Global Payment Network (≤11,938 sh). These are routine sizes.

## Analyst Consensus Tracking
Not in inputs.

## Risk Assessment Matrix (bank pack: deposit flight, rate marks, credit)

| Risk | Level | Notes (10-K) |
|---|---|---|
| Consumer credit cycle | **H** | Card is 74% of revenue; NCO 3.30%; allowance $23.4B (5.16%) |
| Integration / execution | **H** | Discover systems, network and controls; Fed consent order; Discover excluded from ICFR |
| Regulatory / Category III → II scaling | M–H | Total assets $669B, near the $700B threshold ("could affect … classification as a Category III institution"); AOCI phase-in proposal |
| Interchange / network litigation | M | Interchange-fee antitrust suits; Discover merchant class settlements; network acceptance |
| Deposit flight | L–M | Uninsured 15%; retail-funded |
| Rate marks (AOCI/HTM) | L | AOCI −$5.5B ≈ 8% of TCE; no material HTM |
| Capital | L | CET1 14.3% vs 9.0% requirement |
| Model / AI risk | M | Item 1A "extensive use of models and data … evolving use of AI" |

## Output Summary
1. **Thesis:** a transformational merger year that hides the earnings power. Normalized ~14% ROTCE vs 1.52x TBV is roughly fair. The 33% drop since year end is unexplained by the inputs.
2. **Valuation:** **fairly valued to slightly overvalued** on the base case (justified $148 vs $163.51). Fair if normalized ROTCE ≥15%.
3. **Quality (bank pack):** strong capital (CET1 14.3%); good efficiency (57%); credit metrics improving; clean audit, but Discover is outside ICFR for 2025.
4. **Management:** decisive acquirer; shareholder returns are re-accelerating.
5. **Consensus:** not in inputs.
6. **Top 3 risks:** consumer-credit deterioration in a card-heavy book; Discover integration and controls; regulatory tier change and AOCI phase-in.
7. **Price targets (P/TBV on Dec 2025 TBV):** bear $108 (1.0x; 12% ROTCE / 12% CoE; 25%) / base $148 (60%) / bull $200 (1.86x; 16% / 10%; 15%) → **weighted $146**.
8. **Entry zone:** ≤ ~$130 (≤1.2x TBV) for a margin of safety. Technical levels: not in inputs.

## Thesis Invalidation (signal NEUTRAL)
- **Turns BULLISH if:** 2026 filings (once in data/) show ROTCE ≥15% with NCO ≤3.5% and CET1 ≥13%, **or** the price falls to ≤1.2x TBV (~$130).
- **Turns BEARISH if:** the NCO rate rises above 4.0%, **or** CET1 falls below 12% (buybacks plus Brex), **or** integration costs exceed $2B a year with efficiency above 60%.

**Re-run this analysis when:**
- [ ] The FY2026 10-K (or 2026 10-Qs) is added to data/. **Essential: the current run can't see 2026.**
- [ ] Price moves ±15% from $163.51
- [ ] 60 days have elapsed
- [ ] Material news event (Brex closing, stress-test result or SCB change, consent-order action)

## Standard Signal Output

```
╔══════════════════════════════════════════════╗
║              INVESTMENT SIGNAL               ║
╠══════════════════════════════════════════════╣
║ Signal:      NEUTRAL                         ║
║ Confidence:  LOW                             ║
║ Horizon:     MEDIUM-TERM                     ║
║ Score:       4.8 / 10                        ║
╠══════════════════════════════════════════════╣
║ Action:      HOLD                            ║
║ Conviction:  WEAK                            ║
╚══════════════════════════════════════════════╝
```

```json
{"investskill": "1", "skill": "stock-eval", "ticker": "COF", "as_of": "2025-12-31", "signal": "NEUTRAL", "confidence": "LOW", "horizon": "MEDIUM-TERM", "score": 4.8, "action": "HOLD", "conviction": "WEAK", "retrieval": "pasted by user", "sources": ["SEC EDGAR 10-K FY2025, filed 2026-02-19, accession 0000927628-26-000024", "fetch-fundamentals.js data pack, 2026-12-17 (share count only; revenue/debt/cash rejected)", "Yahoo Finance via yfinance 1.9.0, close 2026-12-16"]}
```

**Disclaimer:** Educational analysis only. Not financial advice.
