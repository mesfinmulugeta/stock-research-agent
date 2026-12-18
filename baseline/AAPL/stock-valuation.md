Date: 2026-12-17
Skill: /us-stock-analysis:stock-valuation AAPL (InvestSkill plugin us-stock-analysis 1.15.0)
Input files:
- data/fundamentals/AAPL/AAPL.md (data pack, fetch-fundamentals.js, 2026-12-17; price $326.57 = close 2026-12-16)
- data/filings/AAPL/AAPL_2026_10-K.txt (10-K FY ended 2026-09-26, accession 0000320193-26-000026)
Run note: run only on the files above. The inputs contain no risk-free rate, beta, ERP, peer multiples, own multiple history, consensus or 52-week range. Every number that depends on those is an ASSUMPTION I chose and is labeled as such. CCA and Residual Income are excluded (see §2).

---

```
Data & Sources
  As of:      2026-09-26 (FY2026 year end; no TTM beyond FY available) · price 2026-12-16 close
  Source:     SEC EDGAR 10-K FY2026 (filed 2026-11-03, accession 0000320193-26-000026) · XBRL data pack
              Price: $326.57, Yahoo Finance via yfinance 1.9.0, close 2026-12-16 (unadjusted)
  Retrieval:  pasted by user (local files in data/)
  Confidence: HIGH for reported inputs · LOW-MEDIUM for valuation outputs (WACC, growth and multiples are assumptions)
```

> ⚠️ **WACC inputs not available.** Rf, β, ERP and cost of debt are not in inputs, and Apple does not report interest expense as a line item. The WACC below is an assumed 9% base (8–10% across scenarios), not a computed figure. Read the sensitivity table, not the point estimate.

# Apple Inc. (AAPL): Multi-Method Valuation

## 1. Business Summary
Apple sells an integrated hardware/software ecosystem: iPhone is 53% of FY2026 sales, Mac/iPad/Wearables 21%, and Services (App Store, advertising, cloud, AppleCare, payments) 26% of sales but 40% of gross profit at a 76% gross margin. FY2026 revenue was $478.8B (+15%), operating margin 33.0%, FCF $136.1B (28.4% margin) (10-K Item 7/8). Its competitive position is a wide ecosystem moat. Disclosed pressures are component (memory) costs, AI infrastructure spending, tariffs and App Store regulation.

## 2. Method Selection Rationale

| Method | Used? | Why |
|---|---|---|
| DCF (FCF) | **Yes, primary** | Mature, FCF-positive, asset-light |
| CCA (peers) | **No** | No peer data in inputs; peers not fabricated |
| EV/EBITDA | Illustrative only | No peer or own-history multiple in inputs, so the bands are ASSUMPTIONS |
| P/E | Illustrative only | Same; no NTM consensus EPS in inputs |
| Residual income | **No** | Book equity ($112.1B) is shrunk by ~$86B/yr of buybacks; ROE of 142% makes RI meaningless |
| DDM | No | Payout of 12% of NI; dividends are a minor part of capital return |

## 3. DCF Analysis

### Step 1: Base metrics (FY2026; the 10-K is the latest annual period, so no TTM is available)
```
Revenue:                         $478,834M
Operating Cash Flow:             $145,097M
Capital Expenditures:            $9,041M
Free Cash Flow:                  $136,056M
FCF Margin:                      28.4%   (FY2025 23.7%, FY2024 27.8%)
Stock-Based Compensation:        $13,789M
SBC-adjusted FCF:                $122,267M (25.5%)
Shares outstanding (2026-10-23): 14,532M  (diluted weighted avg FY2026: 14,720M)
Net Cash:                        $56,824M = cash 36,305 + marketable securities 20,417 + 80,213
                                           − commercial paper 1,997 − term debt 78,114
Effective Tax Rate:              17.0%
```
The data pack's `net_debt_m` (+41,809) leaves out marketable securities and commercial paper. I use the 10-K balance sheet instead.

### Step 2: Scenarios (all ASSUMPTIONS)
```
                        Bull        Base        Bear
Probability:            20%         60%         20%
Revenue CAGR Y1-5:      10.0%       6.5%        3.0%
Revenue growth Y6-10:   fades to 5% fades to 3.5% fades to 2%
FCF Margin Y5:          30%         28%         25%
FCF Margin Y10:         29%         27%         24%
WACC:                   8%          9%          10%
Terminal Growth Rate:   3.0%        2.5%        2.0%
```
**Growth anchors:** FY2024–26 revenue CAGR is 10.7%, made up of one +6% year and one +15% year. Longer history, consensus and guidance are not in inputs, and the 10-K gives no numeric guidance. The base case sits between the two observed years. The margin trims reflect management's stated "downward pressure" and memory costs.

### Step 3: WACC decomposition
```
Component                          Value          Notes
Risk-Free Rate (Rf)                not in inputs
Beta (β)                           not in inputs
Equity Risk Premium                not in inputs
Cost of Equity                     ~9.1% ASSUMED  implied by the 9% WACC below
Interest Expense (TTM)             not reported   10-K gives no line item; data pack: untagged
Total Debt (incl. CP)              $80,111M       10-K balance sheet
Pre-tax cost of debt               not computable; term-debt effective rates 0.56%–5.13% (Note 10)
E/V                                98.3%          market cap $4,745.7B
D/V                                1.7%
WACC                               9.0% ASSUMED   debt weight makes Kd immaterial
```

### Step 4: Base-case DCF table ($M)
```
Year  Revenue   FCF Mgn  FCF       DF     PV of FCF
1     509,958   28.3%    144,477   0.917  132,548
2     543,105   28.2%    153,419   0.842  129,129
3     578,407   28.2%    162,912   0.772  125,798
4     616,004   28.1%    172,991   0.708  122,551
5     656,044   28.0%    183,692   0.650  119,387
6     694,751   27.8%    193,141   0.596  115,163
7     731,572   27.6%    201,914   0.547  110,454
8     765,956   27.4%    209,872   0.502  105,328
9     797,361   27.2%    216,882   0.460   99,859
10    825,268   27.0%    222,822   0.422   94,123
Sum of PV (FCF 1-10):                     1,154,340
Terminal Value (g 2.5%, WACC 9%):         3,513,738
PV of Terminal Value:                     1,484,241
Enterprise Value:                         2,638,581
Plus: Net Cash:                              56,824
Equity Value:                             2,695,405
Shares:                                      14,532M
DCF value per share (base):                 $185.48
TV as % of EV:                               56.3%  (below the 75% flag)
```
- **Scenario values:** bull **$313.5**, base **$185.5**, bear **$114.2**.
- **Probability-weighted DCF:** 0.2 × 313.5 + 0.6 × 185.5 + 0.2 × 114.2 = **$196.8**.
- **SBC-adjusted base** (FCF margin −2.9 pts): **$168.1**.

### Step 5: Sensitivity (base growth and margin path, $/share)
```
WACC \ g   1.5%   2.0%   2.5%   3.0%   3.5%
7.0%       235    251    269    292    322
8.0%       198    208    220    234    251
9.0%       171    178    185    195    205   ← base
10.0%      150    155    160    167    174
11.0%      134    137    141    146    151
```
**No cell reaches $326.57.** The highest, 7% / 3.5%, is $322. The stock looks expensive under every DCF combination in this table, unless growth runs above the base path.

## 4. Comparable Company Analysis
**Not performed.** data/ holds no peer filings or market data, and peer multiples are not filled from memory. A spec decision is needed: either add a peer data pack or drop CCA from the memo.

## 5. Multiple-Based Valuations (illustrative bands; multiples are ASSUMPTIONS)

At $326.57 Apple trades at **36.4x** trailing P/E, **27.3x** EV/EBITDA (EBITDA = OI 158,063 + D&A 13,423 = 171,486), 29.7x EV/EBIT and 34.5x EV/FCF.

| Method | Conservative | Base | Premium |
|---|---|---|---|
| P/E on FY2026 EPS $8.98 | 20x → $180 | 25x → $224 | 30x → $269 |
| EV/EBITDA on $171.5B (+ net cash) | 18x → $216 | 22x → $264 | 26x → $311 |
| EV/FCF on $136.1B (+ net cash) | 20x → $191 | 25x → $238 | 30x → $285 |

The current price needs ~36x P/E, ~27x EV/EBITDA or ~34x EV/FCF. Even the "premium" bands fall short of it.

## 6. Football Field ($ per share)

```
Current Market Price: $326.57 (2026-12-16)

Method                      Bear     Base     Bull     Confidence
DCF (scenarios)             $114     $186     $314     MEDIUM
CCA (peers)                 n/a      n/a      n/a      not performed
EV/EBITDA (illustrative)    $216     $264     $311     LOW
P/E (illustrative)          $180     $224     $269     LOW
Residual Income             n/a      n/a      n/a      excluded
52-Week Range               not in inputs
Analyst Consensus           not in inputs
COMPOSITE                   $140     $211     $307

$114 |---bear---|------------base------------|--------bull--------| $314
                          ▲ $211 composite                              ▲ $326.57 price
```

### Composite calculation
```
DCF (prob-weighted)     70%   $196.8
EV/EBITDA (base 22x)    15%   $264
P/E (base 25x)          15%   $224
Composite IV                  $211.1
Current price                 $326.57
Margin of safety              −54.7%  (price 55% above IV)
Upside/(downside) to IV       −35.4%
```
The composite bear and bull columns apply the same weights to each method's low and high values.

## 7. Margin of Safety Assessment
The price is about **55% above** composite IV. On the skill's scale that is ">50% premium: very expensive, significant risk of multiple compression." No investor-type minimum (value, GARP, growth) is met.

## 8. Risk-Adjusted Expected Return (DCF scenarios)
```
Scenario  Prob   Target   Return vs $326.57   Contribution
Bull      20%    $313.5   −4.0%               −0.8%
Base      60%    $185.5   −43.2%              −25.9%
Bear      20%    $114.2   −65.0%              −13.0%
Probability-weighted expected return:         −39.7%
```
Risk/reward: no scenario shows upside, so the ratio is undefined (no upside vs 65% bear downside).

## 9. Key Valuation Risks (what would change the answer most)
1. **Growth persistence.** If FY2026's 15% is the new run-rate and not a cycle peak, values rise sharply. The bull case (10% CAGR at 8% WACC) gets to $314.
2. **Discount rate.** Moving WACC from 9% to 7% adds $64–$117/share across the g range ($84 at the base 2.5%). Without a sourced Rf and β, this is the biggest open input.
3. **FCF margin.** Each ±1 pt of FCF margin moves base value by about ±$7. Memory costs and the end of tariff refunds argue down; Services mix argues up.
4. **SBC treatment** is worth about $17/share in the base case.
5. **Regulatory outcomes** on App Store commissions affect the 76%-margin Services line.

## 10. Analyst Consensus Comparison
Not in inputs, so the model-vs-Street comparison can't be made.

## Thesis Invalidation (signal BEARISH on valuation)

**Breaks if:**
- All valuation methods show >20% upside at the then-current price simultaneously. For example, the price falls below ~$170, or updated inputs lift the base DCF above ~$390.
- FY2027 revenue growth ≥12% **and** FCF margin ≥28%. That would put the bull path in play, and the base case should be rebuilt.
- A sourced WACC (actual Rf, β) comes in ≤7.5%, which moves the base case close to the price.

**Re-run this analysis when:**
- [ ] Next earnings release (Q1 FY2027 10-Q)
- [ ] Price moves ±15% from $326.57
- [ ] 60 days have elapsed
- [ ] Material news event (Epic Supreme Court ruling, DMA decision, tariff change)

## Standard Signal Output

```
╔══════════════════════════════════════════════╗
║              INVESTMENT SIGNAL               ║
╠══════════════════════════════════════════════╣
║ Signal:      BEARISH                         ║
║ Confidence:  MEDIUM                          ║
║ Horizon:     LONG-TERM                       ║
║ Score:       3.2 / 10                        ║
╠══════════════════════════════════════════════╣
║ Action:      SELL                            ║
║ Conviction:  WEAK                            ║
╚══════════════════════════════════════════════╝
```

```json
{"investskill": "1", "skill": "stock-valuation", "ticker": "AAPL", "as_of": "2026-09-26", "signal": "BEARISH", "confidence": "MEDIUM", "horizon": "LONG-TERM", "score": 3.2, "action": "SELL", "conviction": "WEAK", "retrieval": "pasted by user", "sources": ["SEC EDGAR 10-K FY2026, filed 2026-11-03, accession 0000320193-26-000026", "fetch-fundamentals.js data pack, 2026-12-17", "Yahoo Finance via yfinance 1.9.0, close 2026-12-16"]}
```

**Disclaimer:** Educational analysis only. Not financial advice.
