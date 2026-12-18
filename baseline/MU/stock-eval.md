Date: 2026-12-17
Skill: /us-stock-analysis:stock-eval MU (InvestSkill plugin us-stock-analysis 1.15.0)
Input files:
- data/fundamentals/MU/MU.md (data pack, fetch-fundamentals.js, 2026-12-17; price line filled 2026-12-17)
- data/filings/MU/MU_2026_10-K.txt (10-K FY ended 2026-09-03, accession 0000723125-26-000023)
- data/filings/MU/MU_2026_10-K.json (filing metadata)
Run note: run only on the files above, with no web search and no other data. Anything the skill asks for that these files do not contain is marked "not in inputs". Assumptions I chose myself are marked "ASSUMPTION".

---

# Micron Technology, Inc. (MU): Stock Evaluation

```
Data & Sources
  As of:      2026-09-03 (fiscal year end, FY2026, 53 weeks) · shares as of 2026-10-02 · price as of 2026-12-16 close
  Source:     SEC EDGAR 10-K FY2026 (filed 2026-10-09, accession 0000723125-26-000023) · XBRL companyfacts data pack
              Price: $801.79 close 2026-12-16, unadjusted, Yahoo Finance via yfinance 1.9.0 (fetched 2026-12-17)
  Retrieval:  pasted by user (local files in data/)
  Confidence: HIGH for reported figures · LOW-MEDIUM for valuation (cycle position is the key unknown)
```

> ⚠️ **Not in inputs:** Q1 FY2027 results (quarter ended ~Dec 2026), 52-week range, beta, consensus, peer multiples, multiple history, insider transactions beyond Item 9B.

**Data caveats found while reading the inputs**
- **Debt:** the data pack's `total_debt_m` (2,792) **leaves out $2,387M of finance-lease liabilities**. Its "short-term debt 491" is in fact the current finance-lease liability. 10-K balance-sheet debt is **$5,179M** (current 491 + long-term 4,688).
- **Cash:** the data pack leaves out **$30,019M of long-term marketable investments**. Cash and investments per the 10-K are **$73.45B**.
- **Untagged in the pack:** PP&E ($63,310M per the 10-K) and accounts payable (reported only combined with accrued expenses: $22,605M).
- **Customer deposits:** $12,895M of noncurrent customer contract liabilities are **customer deposits**, "nearly all" repayable 2029–2031. This analysis treats them as debt-like.
- **Fiscal year:** FY2026 had 53 weeks vs 52, which flatters YoY growth by about 2%.

## 1. Investment Thesis Summary

Micron is in the strongest memory upcycle in its history. FY2026 revenue rose 256% to $133.2B as DRAM prices rose ~180% and NAND ~200%. Gross margin went from 40% to **81%**, and EPS from $7.59 to **$74.33**. At $801.79 the stock trades at only 10.8x trailing EPS and 7.7x EV/EBITDA. Memory history says peak earnings deserve trough multiples. Management argues this cycle is different: take-or-pay strategic agreements with price floors that yield margins "meaningfully above our peak quarterly margins in any past cycle," backed by **$134B of remaining performance obligations**. A cycle-aware DCF gives ~$527 base (prob-weighted ~$586). The price therefore needs the "structurally different" thesis to be largely right.

## 2. Company Overview

- **Business:** DRAM (75.6% of FY2026 revenue, incl. HBM), NAND (23.9%) and NOR. Micron manufactures its own products: fabs in the US, Japan, Singapore and Taiwan; assembly and test in Asia and India.
- **Business units** (MD&A):

| Unit | FY2026 $M | YoY | Op. margin |
|---|---|---|---|
| Cloud Memory (CMBU, incl. HBM) | 43,085 | +219% | 72% |
| Core Data Center (CDBU) | 37,592 | +420% | 79% |
| Mobile & Client (MCBU) | 36,601 | +209% | 80% |
| Automotive & Embedded (AEBU) | 15,886 | +234% | 71% |
| **Total** | **133,188** | **+256%** | |

- **Drivers:** "AI-driven memory and storage demand growth is outpacing industry supply." Revenue rose on price, with bit shipments up only in the mid-20% range.
- **Customers:** over half of revenue from the top ten; ~60% from the data center end market (Item 1A).
- **China:** CAC ban (2023) on sales to critical-information-infrastructure operators (Item 1A).
- **Moat:** **narrow.** Memory is a three-player oligopoly with process know-how and capex scale, but products are largely commodity-priced. HBM, long-term agreements and CHIPS Act support are widening it.

## 3. Financial Health

| Item ($M) | FY2026 | FY2025 | FY2024 | Source |
|---|---|---|---|---|
| Revenue | 133,188 | 37,378 | 25,111 | 10-K |
| Growth | 256.3% | 48.9% | | calc |
| Gross margin | 80.7% | 39.8% | 22.4% | 10-K |
| Operating margin | 74.6% | 26.1% | 5.2% | 10-K |
| Net income | 84,969 | 8,539 | 778 | 10-K |
| Diluted EPS | $74.33 | $7.59 | n/a | 10-K / pack |
| OCF | 89,675 | 17,525 | 8,507 | 10-K MD&A |
| Capex (PP&E) | 30,712 | 15,857 | 8,386 | 10-K MD&A |
| FCF | 58,963 | 1,668 | 121 | calc |
| Gov't incentives received (investing) | 3,320 | 2,010 | 315 | 10-K MD&A |

- **Exit run-rate:** Q4 FY2026 alone produced OCF of **$43,973M** with net capex of $10,774M (Item 5 reconciliation), i.e. about **$33.2B of FCF in one quarter**. The FY2026 total understates the run-rate at year end.
- **Balance sheet:** cash 38,364 + short-term 5,070 + long-term 30,019 = **$73.45B**. Debt (incl. finance leases) **$5,179M**, so net cash is **$68.3B**, or $55.4B after customer deposits. Equity $138.4B (from $54.2B).
- **Debt:** $10.04B repaid in FY2026; the 2029 A Notes were repaid in February 2026.
- **Liquidity:** current ratio 3.31; quick ratio 2.90; interest coverage 937x.
- **Working capital:** NWC $63.6B (from $17.4B). On trade AR, DSO went from 70 to 89 days. Inventory rose only 24% while revenue rose 256%, so the business is supply-constrained, not inventory-heavy.
- **Capex intensity:** 23.1% of revenue, 3.2x D&A. Guidance: ~$11.5B in Q1 FY2027, ~$25B in H1, "higher in the second half" (net of incentives). New fabs: Idaho 1 (output mid-2027), Idaho 2 (late 2028), New York (2030), Taiwan Tongluo ($1.8B acquisition), Hiroshima, Singapore.

## 4. Valuation Metrics (price $801.79 × 1,131M shares = $906.8B market cap; EV $838.6B)

| Metric | Current (FY2026) | 1-Year Ago | 5-Year Avg | Sector Avg |
|---|---|---|---|---|
| P/E (TTM) | 10.8x | not in inputs | not in inputs | not in inputs |
| P/E on FY2025 EPS ($7.59) | 106x | | | |
| PEG | not meaningful (EPS +879%) | | | |
| Price/Book | 6.55x | | | |
| Price/Sales | 6.8x | | | |
| EV/EBITDA (EBITDA 108,843) | 7.7x | | | |
| EV/FCF | 14.2x (6.3x on Q4 annualized) | | | |
| FCF yield | 6.5% | | | |
| Dividend yield ($0.15 × 4) | 0.07% | | | |
| Payout (dividends / NI) | 0.7% | | | |

EV uses net cash of $68.3B (10-K basis), not the data pack's $40.6B.

## 5. Key Ratios

| Ratio | Current | Industry Avg | Assessment |
|---|---|---|---|
| ROE | 88.3% | not in inputs | Peak-cycle |
| ROA | 61.0% | | Peak-cycle |
| ROIC | 80.5% | | Peak-cycle; FY2024 was ~1–2% |
| Gross margin | 80.7% | | Record; FY2024 22.4% |
| Operating margin | 74.6% | | |
| Net margin | 63.8% | | |
| Current / Quick | 3.31 / 2.90 | | Strong |
| Debt/Equity | 0.04 | | Negligible |
| Interest coverage | 937x | | |
| Asset turnover | 0.68 | | Up from 0.45 |

- **DuPont:** 63.8% NM × 0.96 AT × 1.45 EM = ROE 88%. Driven almost entirely by **margin**, which for memory is the *most cyclical* factor. The skill's "margin-driven = sustainable" reading does not transfer to commodity memory.
- **Operating leverage:** FY2025 DOL 13.2 (operating income +649% on revenue +49%); FY2026 DOL 3.6 (+917% on +256%). Very high (>3x), in both directions.

## 6. Peer Comparison
Not in inputs. The 10-K's 5-year total-return graph (Aug 2021 → Aug 2026): MU **$1,298** vs SOX $354 vs S&P 500 $183, almost all of it in FY2026 ($165 → $1,298).

## Quality Scoring

### Piotroski F-Score: **8 / 9**

| # | Criterion | FY2026 vs FY2025 | Score |
|---|---|---|---|
| 1 | ROA > 0 | 43.4% | 1 |
| 2 | CFO > 0 | 89,675 | 1 |
| 3 | ΔROA | 43.4% vs 10.3% | 1 |
| 4 | CFO/TA > ROA | 45.8% > 43.4% | 1 |
| 5 | Leverage down | LT debt/TA 2.4% vs 16.9% | 1 |
| 6 | Current ratio up | 3.31 vs 2.52 | 1 |
| 7 | No dilution | shares 1,131M vs 1,122M (up) | 0 |
| 8 | Gross margin up | 80.7% vs 39.8% | 1 |
| 9 | Asset turnover up | 0.68 vs 0.45 | 1 |

Piotroski rewards *improvement*, so it reads highest at a cycle peak. Treat 8/9 as confirming the upcycle, not as durability.

### Earnings Quality
- **Accruals ratio:** −3.4% (cash-backed). **CFO/NI:** 1.06x.
- **Customer deposits:** $12.75B of deposits came in via *financing*, not OCF. Good: they don't inflate OCF.
- **Tax:** ETR 14.8%. Pillar Two "largely offsets" the Singapore incentives, which still delivered a $2.21B net benefit ($1.93/share).
- **Revenue recognition:** the critical audit matter (PwC, auditor since 1984). Price-protection and "consideration payable to customers for pricing adjustments" rose (MD&A). Under rising prices that is a normal accrual; watch it when prices turn.
- **Inventory:** valued as one DRAM+NAND+NOR pool for lower-of-cost-or-NRV. A single pool can delay write-downs in a downturn.

### ROIC vs WACC
ROIC is 80.5% vs an ASSUMED 11% WACC (cyclical semis; no β in inputs). Through the cycle, FY2024 ROIC was about 1%, **below** any WACC. FY2024–26 average ROIC is roughly 30%, still value-creating.

## DCF Framework (quick, cycle-aware; full model in stock-valuation)

Explicit revenue and FCF-margin path with a downturn built in. Non-operating: net cash 68,274 − customer deposits 12,895 = **$55,379M**. Shares 1,131M. All path values are **ASSUMPTIONS**.

| Assumption | Bear | Base | Bull |
|---|---|---|---|
| Revenue FY27–31 ($B) | 120 / 85 / 70 / 90 / 105 | 160 / 150 / 120 / 135 / 150 | 180 / 200 / 190 / 210 / 230 |
| FCF margin FY27–31 | 35 / 15 / 5 / 20 / 25% | 45 / 40 / 25 / 30 / 33% | 48 / 45 / 38 / 40 / 40% |
| Yr 6–10 growth / FCF margin | 4%→2% / 22% | 6%→3% / 30% | 7%→3.5% / 38% |
| WACC | 12% | 11% | 10% |
| Terminal growth | 2.0% | 2.5% | 3.0% |
| **Value / share** | **$240** | **$527** | **$1,109** |

Probability-weighted (20/60/20): **$586**. Terminal value is 44% of base EV.

**Sensitivity (base path):**

| WACC \ g | 1.5% | 2.0% | 2.5% | 3.0% | 3.5% |
|---|---|---|---|---|---|
| 9% | 622 | 644 | 669 | 698 | 732 |
| 10% | 555 | 571 | 588 | 608 | 631 |
| 11% | 503 | 514 | 527 | 541 | 557 |
| 12% | 460 | 469 | 478 | 488 | 500 |
| 13% | 425 | 432 | 439 | 447 | 455 |

**No cell reaches $801.79.** The price is consistent only with something close to the bull path: no real downturn and FCF margins ≥38% long-term.

**Margin of safety:** base $527 vs $801.79 is a **52% premium** to intrinsic value (prob-weighted: 37% premium).

## Management Quality Assessment

- **Capital allocation:** conservative. FY2026 returned only $1.26B (2.1% of FCF). Cash went to debt paydown ($10.0B), $30.7B of capex, $1.8B for the Tongluo fab, and a cash build of $61.5B.
- **New buyback authorization:** **$35.16B** effective 2026-12-09, sized to "100% of adjusted free cash flow" and constrained by CHIPS Act terms.
- **Q4 buyback price:** Q4 FY2026 repurchases averaged **$983.12** (912K shares), above today's $801.79.
- **Strategy:** moving to take-or-pay contracts with deposits (**$12.75B received**). If honored, this credibly reduces cyclicality.
- **Insider:** Item 9B: President/CTO Scott DeBoer adopted a 10b5-1 plan to sell up to 85,632 shares. Guidance history and ownership: not in inputs.

## Analyst Consensus Tracking
Not in inputs.

## Risk Assessment Matrix

**Business**

| Factor | Level | Notes |
|---|---|---|
| Cyclicality | **H** | Commodity pricing: GM went 22% → 40% → 81% in two years |
| Competition | H | Oligopoly peers; state-backed entrants ("governments … may intervene in support of national industries") |
| Capacity cycle | **H** | Industry-wide capex response; Micron's own new fabs 2027–2030 |
| Customer concentration | M–H | Top ten > 50%; data center ~60% |
| Regulatory | M | China CAC ban; export controls; CHIPS conditions and clawback |
| Litigation | L | Netlist settled (2026-10-05); BeSang on appeal after a non-infringement judgment |

**Financial**

| Factor | Level | Notes |
|---|---|---|
| Leverage | L | Net cash $68.3B |
| Liquidity | L | $73.45B cash and investments; $2B revolver |
| Refinancing | L | Debt $5.2B |
| Off-balance sheet / contingent | M | $12.9B customer deposits (repayable 2029–31); government incentive clawbacks; purchase obligations of $4.18B for PP&E |

**Macro:** AI capex (H); FX (M; a 10% adverse move = −$2.91B); tariffs and export controls (M).

## Output Summary

1. **Thesis:** record-peak earnings at a low trailing multiple. Whether the stock is cheap depends entirely on whether long-term agreements have broken the memory cycle.
2. **Valuation:** **overvalued** on a cycle-aware DCF (base $527, prob-weighted $586 vs $801.79). It looks cheap only on peak multiples (10.8x P/E, 7.7x EV/EBITDA).
3. **Quality:** Piotroski 8/9; CFO/NI 1.06x; ROIC 80% (peak) vs ~1% in FY2024.
4. **Management:** balance-sheet repair done; disciplined; buyback capacity now $35B.
5. **Consensus:** not in inputs.
6. **Top 3 risks:** (1) memory price reversal as industry supply catches up (Micron's own Idaho, Taiwan and Singapore capacity arrives 2027–28); (2) customers failing or renegotiating take-or-pay commitments in a downturn; (3) AI capex slowdown (data center ~60% of revenue).
7. **Price targets:** bear $240 (20%) / base $527 (60%) / bull $1,109 (20%) → **weighted $586**.
8. **Entry zone:** ≤ ~$530 (base DCF); ≤ ~$420 for a 20% margin of safety. Technical levels: not in inputs.

## Thesis Invalidation (signal NEUTRAL, leaning bearish)

- **Turns BULLISH if:** Q1–Q2 FY2027 filings show gross margin ≥75% *and* strategic-agreement revenue becoming a disclosed, growing share of sales, **or** the price falls below ~$550.
- **Turns BEARISH if:** gross margin falls below 60% in any FY2027 quarter, **or** customer-deposit forfeitures or contract renegotiations are disclosed, **or** Piotroski drops below 5.

**Re-run this analysis when:**
- [ ] Q1 FY2027 10-Q (quarter ended ~early Dec 2026) is added to data/
- [ ] Price moves ±15% from $801.79
- [ ] 60 days have elapsed
- [ ] Material news event (contract terms disclosed, export rule, competitor capacity announcement)

## Standard Signal Output

```
╔══════════════════════════════════════════════╗
║              INVESTMENT SIGNAL               ║
╠══════════════════════════════════════════════╣
║ Signal:      NEUTRAL                         ║
║ Confidence:  MEDIUM                          ║
║ Horizon:     MEDIUM-TERM                     ║
║ Score:       4.3 / 10                        ║
╠══════════════════════════════════════════════╣
║ Action:      HOLD                            ║
║ Conviction:  WEAK                            ║
╚══════════════════════════════════════════════╝
```

```json
{"investskill": "1", "skill": "stock-eval", "ticker": "MU", "as_of": "2026-09-03", "signal": "NEUTRAL", "confidence": "MEDIUM", "horizon": "MEDIUM-TERM", "score": 4.3, "action": "HOLD", "conviction": "WEAK", "retrieval": "pasted by user", "sources": ["SEC EDGAR 10-K FY2026, filed 2026-10-09, accession 0000723125-26-000023", "fetch-fundamentals.js data pack, 2026-12-17", "Yahoo Finance via yfinance 1.9.0, close 2026-12-16"]}
```

**Disclaimer:** Educational analysis only. Not financial advice.
