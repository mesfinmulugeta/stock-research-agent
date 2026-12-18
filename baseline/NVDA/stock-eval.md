Date: 2026-12-17
Skill: /us-stock-analysis:stock-eval NVDA (InvestSkill plugin us-stock-analysis 1.15.0)
Input files:
- data/fundamentals/NVDA/NVDA.md (data pack, fetch-fundamentals.js, 2026-12-17; price line filled 2026-12-17)
- data/filings/NVDA/NVDA_2026_10-K.txt (10-K FY ended 2026-01-25, accession 0001045810-26-000021)
- data/filings/NVDA/NVDA_2026_10-K.json (filing metadata)
Run note: run only on the files above, with no web search and no other data. Anything the skill asks for that these files do not contain is marked "not in inputs". Assumptions I chose myself are marked "ASSUMPTION".

---

# NVIDIA Corporation (NVDA): Stock Evaluation

```
Data & Sources
  As of:      2026-01-25 (fiscal year end, FY2026) · shares as of 2026-12-07 · price as of 2026-12-16 close
  Source:     SEC EDGAR 10-K FY2026 (filed 2026-02-25, accession 0001045810-26-000021) · XBRL companyfacts data pack
              Shares: 24,000M, data pack citing the cover of the 10-Q filed 2026-12-09 (that 10-Q is not in inputs; the 10-K shows 24,304M at 2026-01-25)
              Price: $123.28 close 2026-12-16, unadjusted, Yahoo Finance via yfinance 1.9.0 (fetched 2026-12-17)
  Retrieval:  pasted by user (local files in data/)
  Confidence: HIGH for reported FY2026 figures · LOW-MEDIUM for anything about today: the financials are 325 days older than the price
```

> ⚠️ **Stale fundamentals.** The latest financials end **2026-01-25**, 325 days before the price date. Three quarters of FY2027 (10-Qs filed through 2026-12-09) are **not in inputs**. The price reflects them; this analysis cannot. Every multiple below compares a December 2026 price with January 2026 earnings.
>
> **Not in inputs:** TTM figures, 52-week range, beta, consensus, ratings and targets, peer multiples, 5-year multiple history, insider transactions (beyond Item 9B), guidance history.

**Price context from the filing itself:** NVIDIA bought back shares in Q4 FY2026 at an average of $179–$199 (Item 5). Today's $123.28 is about 35% below those prices. Something happened in FY2027 that the inputs cannot explain.

## 1. Investment Thesis Summary

FY2026 was a hyper-growth year. Revenue rose 65% to $215.9B, Data Center was 90% of sales, operating margin was 60% and FCF was $96.7B. On FY2026 earnings the stock trades at 25x P/E and a 3.3% FCF yield, cheap for that growth if it continued. The 10-K also shows how the year was built:
- **Concentration:** two direct customers made up 36% of revenue.
- **Working capital:** inventory and receivables grew faster than sales.
- **Equity gains:** $8.9B of gains on equity stakes inflated net income.
- **Ecosystem spending:** $17.5B of private investments, partly in AI model makers that buy NVIDIA products, plus a $17B Groq license-and-hire deal.
- **Gross margin:** fell 3.9 pts.
A ~35% price drop since Q4 FY2026 suggests the market has already re-rated the cycle risk. Without FY2027 data, this run can't tell whether that is overdone.

## 2. Company Overview

- **Business:** accelerated computing. GPUs, CPUs, networking (NVLink, InfiniBand, Ethernet), systems and software. "NVIDIA is now a data center scale AI infrastructure company" (MD&A).
- **Revenue by end market** (Note 16):

| Market | FY2026 $M | YoY | Share |
|---|---|---|---|
| Data Center: Compute | 162,361 | +59% | 75.2% |
| Data Center: Networking | 31,376 | +142% | 14.5% |
| Gaming | 16,042 | +41% | 7.4% |
| Professional Visualization | 3,191 | +70% | 1.5% |
| Automotive | 2,349 | +39% | 1.1% |
| OEM & Other | 619 | +59% | 0.3% |
| **Total** | **215,938** | **+65%** | |

- **Segments:** Compute & Networking $193.5B (op. income $130.1B); Graphics $22.5B ($9.2B).
- **Customers:** one direct customer was 22% of revenue and another 14% (FY2025: 12/11/11%). A single "AI research and deployment company contributed … a meaningful amount" of revenue through cloud providers (MD&A).
- **Geography** (by customer HQ): US $149.6B (69%), Taiwan $42.3B, China incl. Hong Kong $19.7B (9.1%, down from 19.2%), Other $4.3B.
- **Supply:** fabless, with production "mainly concentrated in Asia" and now expanding into the US and Latin America.
- **Product cadence:** one new architecture a year. Blackwell was the majority of Data Center revenue; Blackwell Ultra (GB300) ships; Rubin is next.
- **Moat:** **wide.** It rests on CUDA, system-scale networking and the annual cadence. The 10-K names open-source models and competitor platforms as a risk.

## 3. Financial Health

| Item ($M) | FY2026 | FY2025 | FY2024 | Source |
|---|---|---|---|---|
| Revenue | 215,938 | 130,497 | 60,922 | 10-K IS |
| Growth | 65.5% | 114.2% | | calc |
| Gross margin | 71.1% | 75.0% | 72.7% | 10-K / calc |
| Operating margin | 60.4% | 62.4% | 54.1% | calc |
| Net income | 120,067 | 72,880 | 29,760 | 10-K IS |
| Diluted EPS | $4.90 | $2.94 | $1.19 | 10-K IS |
| OCF | 102,718 | 64,089 | 28,090 | 10-K CF |
| Capex (incl. intangibles) | 6,042 | 3,236 | 1,069 | 10-K CF |
| FCF | 96,676 | 60,853 | 27,021 | calc |
| SBC | 6,386 | 4,737 | 3,549 | 10-K CF |

- **Revenue growth:** 2-year CAGR 88%. A 3- or 5-year CAGR is not available (inputs cover FY2024–26).
- **Balance sheet:**
  - Cash 10,605 and marketable securities 51,951, of which ~39,520 are debt securities and ~12,431 public equity (difference vs the pack's debt-securities figure).
  - Non-marketable equity securities 22,251 (from 3,387).
  - Debt 8,468, so **net cash on cash + debt securities is $41.7B**.
  - Groq consideration still payable: $4.0B within one year (Note 2).
- **Liquidity:** current ratio 3.91; quick ratio 3.14; interest coverage 503x.
- **Working capital (deteriorating):**

| Metric | FY2026 | FY2025 |
|---|---|---|
| DSO | 65 | 65 |
| DIO | 125 | 113 |
| DPO | 57 | 71 |
| CCC (days) | 133 | 107 |
| NWC ($M) | 93,442 | 62,079 |

Incremental NWC per $ of new revenue is **36.7%**, well above the skill's 15% warning level. Inventory more than doubled (+112%) to $21.4B. Supply, capacity and manufacturing commitments are **$95.2B**, 1.5x annual cost of revenue (Note 12).
- **Inventory provisions:** $7.2B, including the $4.5B H20 charge, cost 2.6 pts of gross margin (FY2025: 2.3 pts).

## 4. Valuation Metrics (price $123.28 × 24,000M shares = $2,958.7B market cap; EV $2,917.1B)

| Metric | Current (on FY2026) | 1-Year Ago | 5-Year Avg | Sector Avg |
|---|---|---|---|---|
| P/E | 25.2x | not in inputs | not in inputs | not in inputs |
| P/E excl. equity-security gains (core EPS ~$4.59) | 26.9x | | | |
| P/E (Forward) | not in inputs | | | |
| PEG (FY2026 EPS growth 66.7%) | 0.38 | | | |
| Price/Book | 18.8x | | | |
| Price/Sales | 13.7x | | | |
| EV/EBITDA (EBITDA 133,230) | 21.9x | | | |
| EV/FCF | 30.2x | | | |
| FCF yield | 3.27% | | | |
| Dividend yield ($974M paid / market cap) | 0.03% | | | |
| Payout ratio | 0.8% | | | |

EV deducts only cash plus debt securities ($41.7B net cash). Equity stakes ($34.7B) are treated as non-operating and excluded from EV.

## 5. Key Ratios

| Ratio | Current | Industry Avg | Assessment |
|---|---|---|---|
| ROE (avg equity) | 101.5% | not in inputs | Exceptional; not leverage-driven (equity multiplier 1.35) |
| ROA (avg assets) | 75.4% | | Exceptional |
| ROIC (NOPAT / (equity + debt − cash)) | 71.3% | | Far above any plausible WACC |
| Gross margin | 71.1% | | Down 3.9 pts (Blackwell systems mix + H20) |
| Operating margin | 60.4% | | Down 2.0 pts |
| Net margin | 55.6% | | Flattered by $9.0B other income |
| Current ratio | 3.91 | | Strong |
| Quick ratio | 3.14 | | Strong |
| Debt/Equity | 0.05 | | Negligible |
| Interest coverage | 503x | | n/a as a risk |
| Asset turnover | 1.04 | | Down from 1.17 |

**DuPont:** 55.6% net margin × 1.36 asset turnover × 1.35 equity multiplier = ROE 101.5%. This is **margin-driven**, the highest-quality type. The interest burden of 1.085 shows pre-tax income above EBIT because of investment gains.

**Operating leverage:** FY2026 DOL was 0.92. Operating income grew slower than revenue for the first time in the 3-year window, as opex rose 41% and gross margin fell. Incremental operating margin was 57.3%.

## 6. Peer Comparison
Not in inputs. There is no peer data in data/. The 10-K's performance graph compares NVDA with the S&P 500 and Nasdaq 100 for 5 years to Jan 2026, but the plain-text extract has no values.

## Quality Scoring

### Piotroski F-Score: **5 / 9**

| # | Criterion | FY2026 vs FY2025 | Score |
|---|---|---|---|
| 1 | ROA > 0 | 58.1% | 1 |
| 2 | CFO > 0 | 102,718 | 1 |
| 3 | ΔROA | 58.1% vs 65.3% (year-end assets) | 0 |
| 4 | CFO/TA > ROA | 49.7% < 58.1% | 0 |
| 5 | Leverage down | LT debt/TA 3.6% vs 7.6% | 1 |
| 6 | Current ratio up | 3.91 vs 4.44 | 0 |
| 7 | No dilution | shares 24,304M vs 24,477M | 1 |
| 8 | Gross margin up | 71.1% vs 75.0% | 0 |
| 9 | Asset turnover up | 1.04 vs 1.17 | 0 |

A 5/9 is "average." The fails reflect a balance sheet growing faster than revenue (inventory, receivables, $22B of private stakes, $15.6B of goodwill), not distress.

### Earnings Quality
- **Accruals ratio:** (NI − CFO) / avg assets = **+10.9%**. Positive and high: earnings run ahead of cash.
- **Cash conversion:** CFO/NI = **0.86x** (FY2025 0.88x), below 1.0.
- **Non-operating income:** $8.9B of gains on non-marketable and public equity securities, including Intel (MD&A). That is about 7% of pre-tax income and is not repeatable. Core EPS excluding these is about $4.59.
- **Revenue-recognition risk (moderate):**
  - NVIDIA invested $17.5B in private companies, "including AI model makers that purchase our products directly or through CSPs".
  - It provided **$3.5B of land, power and shell guarantees** to early-stage companies.
  - It has $27B of multi-year cloud-service commitments, buying back capacity from customers.
  - Together these create **customer-financing / round-trip exposure** that the 10-K discloses but does not quantify against revenue.
- **Groq:** $13.0B cash plus $4.0B payable for a *non-exclusive license plus hires*. It was booked as $14.4B goodwill plus $2.5B intangible and runs through **investing** cash flow, so it sits outside FCF.

### ROIC vs WACC
ROIC is 71.3%. WACC is not computable from inputs; ASSUMPTION 10% (high-beta semis). The spread is enormous, so value creation is clear for FY2026.

## DCF Framework (quick DCF; see stock-valuation for the full model)

Base FCF $96,676M (44.8% margin). Non-operating assets added: net cash 41,657 + public equity 12,431 + private equity 22,251 − Groq payable 4,000 = **$72,339M**. Shares 24,000M. All growth, margin and rate inputs are **ASSUMPTIONS**.

| Assumption | Bear | Base | Bull |
|---|---|---|---|
| Revenue CAGR Yr 1–5 | 3% | 18% | 28% |
| Revenue growth Yr 6–10 (fade to) | 3% | 5% | 7% |
| FCF margin Yr 5 / Yr 10 | 33% / 28% | 40% / 33% | 44% / 38% |
| WACC | 11% | 10% | 9.5% |
| Terminal growth | 2.5% | 3.0% | 3.5% |
| **Value / share** | **$39** | **$113** | **$252** |

**Sensitivity (base path, $/share):**

| WACC \ g | 2.0% | 2.5% | 3.0% | 3.5% | 4.0% |
|---|---|---|---|---|---|
| 8% | 142 | 151 | 161 | 173 | 188 |
| 9% | 121 | 126 | 133 | 140 | 150 |
| 10% | 105 | 108 | 113 | 118 | 124 |
| 11% | 92 | 95 | 98 | 102 | 106 |
| 12% | 82 | 84 | 87 | 89 | 92 |

- **Reverse DCF:** $123.28 implies **~19.7% revenue CAGR for 5 years** at a 10% WACC, with margins easing to 40%. That is well below FY2026's 65%, but it starts from a peak year.
- **Margin of safety:** base $113 vs $123.28 is **−9%**. Prob-weighted (20/60/20) is $126, so the stock is about **fairly valued**.
- **Model risk:** the range ($39–$252) is very wide, which is typical for a cyclical at peak FCF.

## Management Quality Assessment

- **Capital allocation:**
  - Returned $41.1B (42.5% of FCF), mostly buybacks of 282M shares for $40.4B. Q4 FY2026 repurchases at $179–$199 now sit about 35% above the price.
  - Withheld 51M shares ($7.9B) for RSU taxes. Diluted shares fell only 1.2% despite $40B of buybacks; SBC and RSU settlement absorb much of the buyback.
  - Ecosystem spending ($17.5B private stakes, $13B+$4B Groq, $11.4B more investment commitments) is now as large as the buyback.
- **Guidance and estimate accuracy:** not in inputs.
- **Insider:** Item 9B: CFO Colette Kress adopted a 10b5-1 plan to sell 500,000 shares (Dec 2025); director Dabiri also adopted one. Ownership data are in the proxy (not in inputs).

## Analyst Consensus Tracking
Not in inputs.

## Risk Assessment Matrix

**Business**

| Factor | Level | Notes (10-K) |
|---|---|---|
| Cyclicality | **H** | Data Center is 90% of revenue and tied to hyperscaler/AI capex; customers' "ability to secure capital and energy" is named |
| Competition | M–H | Open-source models on competitors' platforms; custom silicon (Item 1A "Competition") |
| Customer concentration | **H** | 22% + 14% from two direct customers |
| Supplier concentration | H | Limited foundries/memory makers in Asia; $95.2B of commitments |
| Regulatory / export | **H** | $4.5B H20 charge; China fell from 19% to 9% of revenue; H200 licenses carry a 25% tariff |
| Litigation | L–M | Old 2018 crypto-channel securities class action and derivative suits; no accrual |

**Financial**

| Factor | Level | Notes |
|---|---|---|
| Leverage | L | Net cash $41.7B; debt $8.5B |
| Liquidity | L | $62.6B cash and securities |
| Off-balance sheet | **M–H** | $95.2B supply commitments + $27B cloud commitments + $11.4B investment commitments + $3.5B guarantees |
| Investment marks | M | $22.3B private and $12.4B public equity; a 10% drop in public equity = −$1.8B |

**Macro:** export controls and tariffs (H); AI capex cycle and power availability (H); FX (L, sales in USD).

## Output Summary

1. **Thesis:** an extraordinary FY2026 at peak margins, with rising signs of cycle risk: working capital, concentration, vendor financing and equity gains. The price has fallen about 35% from Q4 FY2026 buyback levels, and the inputs can't say why.
2. **Valuation:** **fairly valued** on FY2026 numbers. Base DCF $113, prob-weighted $126, price $123.28, P/E 25x.
3. **Quality:** Piotroski 5/9; CFO/NI 0.86x; accruals +10.9%; ROIC 71% (well above WACC).
4. **Management:** strong execution. Capital allocation is shifting from buybacks to ecosystem investments with circularity risk.
5. **Consensus:** not in inputs.
6. **Top 3 risks:** (1) AI capex digestion hitting a 90% Data Center mix and 36% two-customer concentration; (2) inventory and commitment overhang ($21.4B inventory, $95.2B commitments) turning into write-downs like H20; (3) export controls and tariffs.
7. **Price targets:** bear $39 (20%) / base $113 (60%) / bull $252 (20%) → **weighted $126**.
8. **Entry zone:** ≤ ~$100 for a 20% margin of safety on the base case. Technical levels: not in inputs.

## Thesis Invalidation (signal NEUTRAL)

- **Turns BULLISH if:** FY2027 results (once in inputs) show revenue growth ≥25% with gross margin back ≥73% and CFO/NI ≥1.0; **or** the price falls below ~$100.
- **Turns BEARISH if:** Piotroski falls below 4, **or** inventory provisions exceed 4% of revenue (vs 2.6%), **or** the largest direct customer's share rises above 25% while total growth slows below 15%.

**Re-run this analysis when:**
- [ ] The FY2027 10-K (or the three FY2027 10-Qs) is added to data/. **This is the most important trigger: the current run is blind to 11 months.**
- [ ] Price moves ±15% from $123.28
- [ ] 60 days have elapsed
- [ ] Material news event (export rule, OpenAI investment agreement, major customer change)

## Standard Signal Output

```
╔══════════════════════════════════════════════╗
║              INVESTMENT SIGNAL               ║
╠══════════════════════════════════════════════╣
║ Signal:      NEUTRAL                         ║
║ Confidence:  LOW                             ║
║ Horizon:     LONG-TERM                       ║
║ Score:       5.3 / 10                        ║
╠══════════════════════════════════════════════╣
║ Action:      HOLD                            ║
║ Conviction:  WEAK                            ║
╚══════════════════════════════════════════════╝
```

```json
{"investskill": "1", "skill": "stock-eval", "ticker": "NVDA", "as_of": "2026-01-25", "signal": "NEUTRAL", "confidence": "LOW", "horizon": "LONG-TERM", "score": 5.3, "action": "HOLD", "conviction": "WEAK", "retrieval": "pasted by user", "sources": ["SEC EDGAR 10-K FY2026, filed 2026-02-25, accession 0001045810-26-000021", "fetch-fundamentals.js data pack, 2026-12-17", "Yahoo Finance via yfinance 1.9.0, close 2026-12-16"]}
```

**Disclaimer:** Educational analysis only. Not financial advice.
