Date: 2026-12-17
Skill: /us-stock-analysis:stock-valuation COF (InvestSkill plugin us-stock-analysis 1.15.0)
Input files:
- data/filings/COF/COF_2026_10-K.txt (10-K FY ended 2025-12-31, accession 0000927628-26-000024)
- data/fundamentals/COF/COF.md (data pack, 2026-12-17; price $163.51 = close 2026-12-16). Only its share count (602M) is used. Revenue, debt and cash in the pack are wrong for a bank (see notes/COF.md).
Run note: run only on the files above. Not in inputs: Rf, beta, ERP, peer multiples, multiple history, consensus, 52-week range, 2026 10-Qs. Cost of equity and the ROTCE path are ASSUMPTIONS.

---

```
Data & Sources
  As of:      2025-12-31 (FY2025 year end; book values at that date) · price 2026-12-16 close
  Source:     SEC EDGAR 10-K FY2025 (filed 2026-02-19, accession 0000927628-26-000024): TBVPS $107.72, BVPS $181.76, ROTCE, CET1
              Price: $163.51, Yahoo Finance via yfinance 1.9.0, close 2026-12-16 (unadjusted)
  Retrieval:  pasted by user (local files in data/)
  Confidence: LOW-MEDIUM (book value is 350 days older than the price; CoE assumed)
```

> ⚠️ **Cost-of-equity inputs not available** (Rf, β, ERP); the 11% base CoE is an ASSUMPTION. **Stale book:** valuation is anchored on Dec 2025 TBV. TBV at Dec 2026 is unknown; if 2026 earnings were retained net of buybacks, today's TBV is probably higher, which would lift every value below.

# Capital One Financial Corporation (COF): Multi-Method Valuation

## 1. Business Summary
Capital One is a US bank holding company: the largest card lender after acquiring Discover (Credit Card = 74% of FY2025 total net revenue of $53.4B), plus auto and retail banking and commercial banking. Since May 2025 it also owns the Discover/PULSE/Diners payment networks. FY2025 earnings were depressed (EPS $4.03, ROTCE 3.2%) by an $8.8B day-one allowance and $1.1B of integration costs. Its competitive position rests on scale, underwriting data, a deposit franchise ($475.8B; ~15% uninsured) and now a closed-loop network.

## 2. Method Selection Rationale

| Method | Used? | Why |
|---|---|---|
| DCF (FCF) | **No** | The skill's own table says banks → avoid. Deposits and loans are the business, so "FCF" is meaningless (the pack's $26.1B "FCF" is not a cash return to equity). |
| **Residual Income** | **Yes, primary** | The skill's recommended method for financials; anchored on tangible book |
| **Justified P/TBV (ROTCE vs CoE)** | Yes | The bank-pack valuation rule (stock-eval) |
| P/E on normalized EPS | Yes (illustrative multiples) | Cross-check; GAAP EPS is distorted |
| CCA | No | No peer data in inputs |
| EV/EBITDA | No | Not meaningful for a bank |
| DDM | No (noted only) | Yield 1.96%; buybacks dominate capital return, so DDM understates value |

## 3. Residual Income Model (replaces the DCF)

**Setup:**
```
Starting book:          TBVPS $107.72 (2025-12-31, 10-K; non-GAAP TCE / shares)
Model:                  V = TBV0 + Σ (ROTCE_t − CoE) × TBV_(t−1) / (1+CoE)^t  (5 explicit years)
                        + terminal: RI_6 / (CoE − g), discounted 5 years
TBV growth:             ROTCE × (1 − 60% payout)  (dividends + buybacks; ASSUMPTION)
Shares:                 per-share model; buybacks assumed at ~book-neutral prices
```

**Scenarios (ASSUMPTIONS):**
```
                       Bull                 Base                 Bear
Probability:           20%                  60%                  20%
ROTCE Y1–Y5:           13/15/16/17/17%      11/13/14/14/14%      7/9/11/12/12%
Cost of equity:        10%                  11%                  12%
Terminal growth (RI):  3.0%                 3.0%                 2.5%
```
**Anchors in the inputs:**
- ROTCE history: 13.04% (2023), 11.18% (2024), 3.16% (2025).
- Normalized 2025 ROTCE ≈ 13.9% after adding back the day-one allowance and integration costs (stock-eval §4).
- The base case assumes the merger restores roughly 2023 returns plus a little more; the bull case assumes network and scale synergies.

**Results:**
```
Scenario   RI value / share
Bull       $223.3
Base       $148.0
Bear       $99.4
Probability-weighted:   $153.3
```

**Sensitivity: base path, varying steady-state ROTCE (Y3 onward) and CoE** ($/share):
```
CoE \ ROTCE   12%    13%    14%    15%    16%
 9%           166    184    202    221    240
10%           141    156    171    187    203
11%           122    135    148    161    175   ← base
12%           108    119    130    141    153
13%            96    106    116    126    136
```
- **Reverse read:** $163.51 requires about **15.2% steady-state ROTCE at an 11% CoE**, or ~13.5% at 10%.
- 9 of the 25 cells exceed the price (five in the 9% row, three at 10%, one at 11%).
- No terminal-value warning applies: RI value is anchored on book (TBV is 73% of the base value).

## 4. Comparable Company Analysis
**Not performed.** No peer data in inputs.

## 5. Multiple-Based Valuations

**Justified P/TBV = (ROTCE − g) / (CoE − g)**, g = 3% (from stock-eval):

| | Bear (12% / 12%) | Base (14% / 11%) | Bull (16% / 10%) |
|---|---|---|---|
| P/TBV | 1.00x | 1.38x | 1.86x |
| Value | $108 | $148 | $200 |

**P/E on normalized EPS** (~$14.95: FY2025 pre-tax + $8.8B day-one allowance + $1.1B integration, taxed at 21%, less preferred dividends, over 625.1M shares; ASSUMPTION):

| Multiple (ASSUMPTION) | 9x | 11x | 13x |
|---|---|---|---|
| Value | $135 | $164 | $194 |

Current multiples: P/TBV 1.52x; P/B 0.90x; GAAP P/E 40.6x; normalized P/E 10.9x.

## 6. Football Field ($ per share)

```
Current Market Price: $163.51 (2026-12-16)

Method                          Bear     Base     Bull     Confidence
Residual Income                 $99      $148     $223     MEDIUM
Justified P/TBV                 $108     $148     $200     MEDIUM
P/E on normalized EPS           $135     $164     $194     LOW
DCF / EV/EBITDA / CCA           n/a      n/a      n/a      not used (bank / no peers)
52-Week Range                   not in inputs
Analyst Consensus               not in inputs
COMPOSITE                       $107     $151     $213

$99 |-------bear-------|-----base-----|---------bull---------| $223
                                ▲ $153.7 IV   ▲ $163.51 price
```

### Composite calculation
```
Residual income (prob-weighted)   60%   $153.3
Justified P/TBV (base)            25%   $148.1
P/E normalized (11x)              15%   $164.5
Composite IV                            $153.7
Current price                           $163.51
Margin of safety                        −6.4%  (price 6% above IV)
Upside/(downside) to IV                 −6.0%
```

## 7. Margin of Safety Assessment
The price is **~6% above** composite IV: "0–10% premium, fairly priced, limited margin of safety." The 33% fall since the 10-K's year-end price ($242.36) has removed most of the premium the market paid at Dec 2025.

## 8. Risk-Adjusted Expected Return
```
Scenario  Prob   Target   Return vs $163.51   Contribution
Bull      20%    $223     +36.6%              +7.3%
Base      60%    $148     −9.5%               −5.7%
Bear      20%    $99      −39.2%              −7.8%
Probability-weighted expected return:          −6.2%
```
Risk/reward: 37% upside / 39% downside = **0.93x**, well short of 3:1.

## 9. Key Valuation Risks
1. **Steady-state ROTCE** (dominant): each 1 pt is worth about $13/share at an 11% CoE.
2. **Cost of equity:** each 1 pt is worth about $18–25/share. A card lender's beta is not in inputs.
3. **Stale book:** a full year of 2026 retained earnings and buybacks is missing. If TBV rose ~8% (e.g. to ~$116), base RI value rises roughly proportionally, to ~$160.
4. **Credit cycle:** a recession taking NCOs to ~6% would cut TBV and push near-term ROTCE below the bear path.
5. **Regulation:** AOCI phase-in (−$5.5B ≈ 8% of TCE) and a Category II crossing would raise the capital required, lowering distributable returns.

## 10. Analyst Consensus Comparison
Not in inputs.

## Thesis Invalidation (signal NEUTRAL)
- **Turns BULLISH if:** the price falls below ~$130 (≥15% discount to IV), **or** FY2026 filings show ROTCE ≥15% with TBV ≥$115 (base IV then ≈ $175+).
- **Turns BEARISH if:** FY2026 ROTCE is below 10% **or** the NCO rate is above 4%. Base value then moves toward the bear path (~$100–120).

**Re-run this analysis when:**
- [ ] FY2026 10-K (or 2026 10-Qs) is added to data/. **Essential: refreshes TBV.**
- [ ] Price moves ±15% from $163.51
- [ ] 60 days have elapsed
- [ ] Material news event (Brex closing, SCB change, consent-order action)

## Standard Signal Output

```
╔══════════════════════════════════════════════╗
║              INVESTMENT SIGNAL               ║
╠══════════════════════════════════════════════╣
║ Signal:      NEUTRAL                         ║
║ Confidence:  LOW                             ║
║ Horizon:     MEDIUM-TERM                     ║
║ Score:       4.6 / 10                        ║
╠══════════════════════════════════════════════╣
║ Action:      HOLD                            ║
║ Conviction:  WEAK                            ║
╚══════════════════════════════════════════════╝
```

```json
{"investskill": "1", "skill": "stock-valuation", "ticker": "COF", "as_of": "2025-12-31", "signal": "NEUTRAL", "confidence": "LOW", "horizon": "MEDIUM-TERM", "score": 4.6, "action": "HOLD", "conviction": "WEAK", "retrieval": "pasted by user", "sources": ["SEC EDGAR 10-K FY2025, filed 2026-02-19, accession 0000927628-26-000024", "fetch-fundamentals.js data pack, 2026-12-17 (share count only)", "Yahoo Finance via yfinance 1.9.0, close 2026-12-16"]}
```

**Disclaimer:** Educational analysis only. Not financial advice.
