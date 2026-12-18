Date: 2026-12-17
Skill: /us-stock-analysis:stock-valuation MU (InvestSkill plugin us-stock-analysis 1.15.0)
Input files:
- data/fundamentals/MU/MU.md (data pack, fetch-fundamentals.js, 2026-12-17; price $801.79 = close 2026-12-16)
- data/filings/MU/MU_2026_10-K.txt (10-K FY ended 2026-09-03, accession 0000723125-26-000023)
Run note: run only on the files above. The inputs contain no risk-free rate, beta, ERP, peer multiples, multiple history, consensus, 52-week range or memory-price data. Everything depending on those is an ASSUMPTION and labeled. CCA and Residual Income are excluded (see §2).

---

```
Data & Sources
  As of:      2026-09-03 (FY2026 year end; TTM unavailable) · price 2026-12-16 close
  Source:     SEC EDGAR 10-K FY2026 (filed 2026-10-09, accession 0000723125-26-000023) · XBRL data pack
              Price: $801.79, Yahoo Finance via yfinance 1.9.0, close 2026-12-16 (unadjusted)
  Retrieval:  pasted by user (local files in data/)
  Confidence: LOW-MEDIUM for valuation outputs (cycle path and WACC are assumptions)
```

> ⚠️ **WACC inputs not available** (Rf, β, ERP); the 11% base is an ASSUMPTION. **Cyclicality warning (skill pitfall #4):** FY2026 FCF is a record (44% margin vs 0.5% in FY2024 and 4.5% in FY2025). This valuation does **not** grow from the FY2026 base. It uses an explicit cycle path that includes a downturn.

# Micron Technology, Inc. (MU): Multi-Method Valuation

## 1. Business Summary
Micron is one of three global DRAM makers and a major NAND supplier, with HBM for AI accelerators a fast-growing high-margin line. FY2026 revenue was $133.2B (+256%), gross margin 80.7%, operating margin 74.6% and FCF $59.0B, all driven by ~180–200% higher selling prices amid AI-led shortage (10-K Item 7). Its competitive position is oligopoly scale plus process technology. Management argues new take-or-pay agreements (~$134B RPO, $12.75B deposits, price floors) make margins structurally higher.

## 2. Method Selection Rationale

| Method | Used? | Why |
|---|---|---|
| DCF | **Yes, primary**, using an explicit cycle path | Required to avoid capitalizing peak FCF |
| CCA | **No** | No peer data in inputs |
| P/E on normalized EPS | **Yes** (illustrative multiples) | Standard for cyclicals; multiples are ASSUMPTIONS |
| EV/EBITDA | Illustrative | On FY2026 (peak) EBITDA, shown for completeness |
| Residual income | No | Book value is swinging with the cycle; peak ROE of 88% is not a usable steady state |
| DDM | No | Yield 0.07% |

## 3. DCF Analysis

### Step 1: Base metrics (FY2026)
```
Revenue:                       $133,188M
Operating Cash Flow:           $89,675M
Capex (PP&E):                  $30,712M  (government incentives received $3,320M, in investing)
Free Cash Flow:                $58,963M  (44.3%; FY2025 4.5%; FY2024 0.5%)
SBC:                           $1,333M
SBC-adjusted FCF:              $57,630M
Shares:                        1,131M (2026-10-02) · diluted weighted avg 1,143M
Net cash (10-K basis):         $68,274M = cash 38,364 + ST 5,070 + LT investments 30,019 − debt (incl. finance leases) 5,179
Less customer deposits:        −$12,895M (repayable 2029–31)
Non-operating net assets used: $55,379M
Effective Tax Rate:            14.8%
```
The data pack's net cash (40,642) leaves out $30.0B of long-term investments and $2.4B of finance leases.

### Step 2: Scenarios (all ASSUMPTIONS)
```
                         Bull               Base                Bear
Probability:             20%                60%                 20%
Revenue FY27–31 ($B):    180/200/190/210/230 160/150/120/135/150 120/85/70/90/105
FCF margin FY27–31:      48/45/38/40/40%    45/40/25/30/33%     35/15/5/20/25%
Yr 6–10 growth:          7%→3.5%            6%→3%               4%→2%
Yr 6–10 FCF margin:      38%                30%                 22%
WACC:                    10%                11%                 12%
Terminal growth:         3.0%               2.5%                2.0%
```
**Anchors in the inputs:**
- FY2024–26 revenue went 25.1 → 37.4 → 133.2 ($B); FCF margin went 0.5% → 4.5% → 44.3%.
- Q4 FY2026 alone: OCF $44.0B, net capex $10.8B (Item 5), so the base year-1 value of $160B / 45% sits **below** the Q4 exit run-rate.
- Capex guidance: ~$25B in H1 FY2027, more in H2 (net of incentives). That supports base margins in the 40s in FY2027.
- Management claims floor-price margins exceed past peaks, which the bull case reflects.
- Price indices and competitor capacity: not in inputs.

### Step 3: WACC decomposition
```
Risk-Free Rate             not in inputs
Beta                       not in inputs
ERP                        not in inputs
Cost of Equity             ~11% ASSUMED (cyclical semiconductor)
Interest Expense (FY2026)  $106M (data pack); interest income (expense), net +$978M
Total Debt                 $5,179M
Pre-tax Cost of Debt       ~2.0% (106 / 5,179; capitalized interest lowers this)
E/V                        99.4% (market cap $906.8B)
D/V                        0.6%
WACC                       11.0% ASSUMED
```

### Step 4: Base-case DCF ($M)
```
Year  Revenue   FCF Mgn  FCF      DF     PV of FCF
1     160,000   45.0%    72,000   0.901  64,865
2     150,000   40.0%    60,000   0.812  48,697
3     120,000   25.0%    30,000   0.731  21,936
4     135,000   30.0%    40,500   0.659  26,679
5     150,000   33.0%    49,500   0.593  29,376
6     159,000   30.0%    47,700   0.535  25,502
7     166,950   30.0%    50,085   0.482  24,124
8     173,628   30.0%    52,088   0.434  22,603
9     179,705   30.0%    53,911   0.391  21,075
10    185,096   30.0%    55,529   0.352  19,556
Sum of PV (FCF 1-10):                304,413
Terminal Value (g 2.5%, WACC 11%):   669,612
PV of Terminal Value:                235,827
Enterprise Value:                    540,240
Plus: Non-operating net assets:       55,379
Equity Value:                        595,619
Shares:                                1,131M
DCF value per share (base):           $526.6
TV % of EV:                             43.7%
```
- **Scenarios:** bull **$1,109**, base **$527**, bear **$240**.
- **Probability-weighted:** **$586**.

### Step 5: Sensitivity (base path)
```
WACC \ g   1.5%   2.0%   2.5%   3.0%   3.5%
9.0%       622    644    669    698    732
10.0%      555    571    588    608    631
11.0%      503    514    527    541    557   ← base
12.0%      460    469    478    488    500
13.0%      425    432    439    447    455
```
**No cell reaches $801.79.** Under the base cycle path the stock is expensive at every discount rate tested. The price needs a path close to the bull case: no FCF margin below ~38% even in a downturn.

## 4. Comparable Company Analysis
**Not performed.** No peer data in inputs.

## 5. Multiple-Based Valuations (illustrative; multiples are ASSUMPTIONS)

At $801.79: **10.8x** FY2026 P/E, **7.7x** EV/EBITDA (EBITDA 108,843), 14.2x EV/FCF.

**P/E on normalized EPS** (diluted 1,143M shares, ETR 15%):

| Normalized case | EPS | 10x | 12x | 15x |
|---|---|---|---|---|
| Soft normal: revenue $100B, OM 25% | $19.3 | $193 | $231 | $289 |
| Mid-cycle: revenue $120B, OM 35% | $31.9 | $319 | $383 | $479 |
| Structurally higher: revenue $150B, OM 45% | $50.9 | $509 | $610 | $763 |

**P/E on FY2026 (peak) EPS $74.33:** 8x → $595; 10x → $743; 12x → $892.
**EV/EBITDA on FY2026 (peak) EBITDA:** 5x → $530; 7x → $723; 9x → $915.

Even the "structurally higher" normalized case at 15x ($763) sits below the price. Only peak multiples on peak earnings justify it.

## 6. Football Field ($ per share)

```
Current Market Price: $801.79 (2026-12-16)

Method                          Bear     Base     Bull     Confidence
DCF (cycle path)                $240     $527     $1,109   MEDIUM
CCA                             n/a      n/a      n/a      not performed
P/E on normalized EPS (12x)     $231     $383     $610     MEDIUM
EV/EBITDA on peak (5/7/9x)      $530     $723     $915     LOW (peak-cycle)
Residual Income                 n/a      n/a      n/a      excluded
52-Week Range                   not in inputs
Analyst Consensus               not in inputs
COMPOSITE                       $281     $520     $955

$231 |----bear----|-------base-------|------------bull------------| $1,109
                        ▲ $520–556 composite          ▲ $801.79 price
```

### Composite calculation
```
DCF (prob-weighted)           60%   $586
P/E normalized (mid-cycle)    25%   $383
EV/EBITDA on peak (7x)        15%   $723
Composite IV                        $555.6
Current price                       $801.79
Margin of safety                    −44.3%  (price 44% above IV)
Upside/(downside) to IV             −30.7%
```
The table's composite columns apply the same weights to each method's low, mid and high, using the DCF scenario values. So the base column ($520) is lower than the probability-weighted composite ($556), which uses the probability-weighted DCF.

## 7. Margin of Safety Assessment
The price is **~44% above** composite IV: a 30–50% premium, "Expensive: priced for perfection." It requires the contract-floor thesis to hold through the next supply wave.

## 8. Risk-Adjusted Expected Return
```
Scenario  Prob   Target    Return vs $801.79   Contribution
Bull      20%    $1,109    +38.3%              +7.7%
Base      60%    $527      −34.3%              −20.6%
Bear      20%    $240      −70.1%              −14.0%
Probability-weighted expected return:          −26.9%
```
Risk/reward: 38% upside / 70% downside = **0.55x**, far below 3:1.

## 9. Key Valuation Risks
1. **Cycle path (dominant).** If strategic agreements really put a floor above past peak margins, the bull path ($1,109) is the right anchor. The filing asserts this but gives no floor prices or volumes.
2. **Depth vs timing of the downturn.** Delaying the base trough by one year (FY2030 instead of FY2029, recovery delayed too) *lowers* value by about $22/share ($504) in this model. Depth matters more than timing: compare base $527 with bear $240.
3. **WACC.** Each 1 pt is worth about $40–60/share.
4. **Customer deposits.** Treated as debt (−$11/share). If forfeited in a downturn, they become income instead.
5. **Capex intensity.** FY2027 capex is guided higher. If the long-term FCF margin is 25% instead of 30%, base value falls by about $51 (to $475).

## 10. Analyst Consensus Comparison
Not in inputs.

## Thesis Invalidation (signal BEARISH on valuation)

**Breaks if:**
- All methods show >20% upside at the then-current price, e.g. the price falls below ~$440, or filed results lift normalized EPS above ~$60.
- Q1–Q2 FY2027 filings show gross margin ≥75% **and** disclosed contract floors that imply ≥60% gross margin through the cycle. If so, rebuild the base case on the bull path.
- A sourced WACC comes in ≤9% (then base ≈ $669, still below the price, but the gap narrows to ~17%).

**Re-run this analysis when:**
- [ ] Q1 FY2027 10-Q is added to data/
- [ ] Price moves ±15% from $801.79
- [ ] 60 days have elapsed
- [ ] Material news event (contract disclosure, capacity announcements, export rules)

## Standard Signal Output

```
╔══════════════════════════════════════════════╗
║              INVESTMENT SIGNAL               ║
╠══════════════════════════════════════════════╣
║ Signal:      BEARISH                         ║
║ Confidence:  MEDIUM                          ║
║ Horizon:     MEDIUM-TERM                     ║
║ Score:       3.5 / 10                        ║
╠══════════════════════════════════════════════╣
║ Action:      SELL                            ║
║ Conviction:  WEAK                            ║
╚══════════════════════════════════════════════╝
```

```json
{"investskill": "1", "skill": "stock-valuation", "ticker": "MU", "as_of": "2026-09-03", "signal": "BEARISH", "confidence": "MEDIUM", "horizon": "MEDIUM-TERM", "score": 3.5, "action": "SELL", "conviction": "WEAK", "retrieval": "pasted by user", "sources": ["SEC EDGAR 10-K FY2026, filed 2026-10-09, accession 0000723125-26-000023", "fetch-fundamentals.js data pack, 2026-12-17", "Yahoo Finance via yfinance 1.9.0, close 2026-12-16"]}
```

**Disclaimer:** Educational analysis only. Not financial advice.
