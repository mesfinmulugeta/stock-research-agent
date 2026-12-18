Date: 2026-12-17
Skill: /us-stock-analysis:stock-valuation NVDA (InvestSkill plugin us-stock-analysis 1.15.0)
Input files:
- data/fundamentals/NVDA/NVDA.md (data pack, fetch-fundamentals.js, 2026-12-17; price $123.28 = close 2026-12-16)
- data/filings/NVDA/NVDA_2026_10-K.txt (10-K FY ended 2026-01-25, accession 0001045810-26-000021)
Run note: run only on the files above. The inputs contain no risk-free rate, beta, ERP, peer multiples, own multiple history, consensus, 52-week range or FY2027 data. Every number that depends on those is an ASSUMPTION I chose and is labeled. CCA and Residual Income are excluded (see §2).

---

```
Data & Sources
  As of:      2026-01-25 (FY2026 year end; TTM unavailable, three FY2027 quarters not in inputs) · price 2026-12-16 close
  Source:     SEC EDGAR 10-K FY2026 (filed 2026-02-25, accession 0001045810-26-000021) · XBRL data pack
              Shares 24,000M per data pack (cover of 10-Q filed 2026-12-09; not in inputs, not verified)
              Price: $123.28, Yahoo Finance via yfinance 1.9.0, close 2026-12-16 (unadjusted)
  Retrieval:  pasted by user (local files in data/)
  Confidence: LOW for valuation outputs (assumed WACC, peak-cycle base, 11-month-old fundamentals)
```

> ⚠️ **WACC inputs not available** (Rf, β, ERP). The 10% base WACC is an ASSUMPTION. **The fundamentals are also stale:** FY2026 ended 325 days before the price date. DCFs starting from a possibly-peak FCF year are especially fragile here (skill pitfall #4, "ignoring cyclicality").

# NVIDIA Corporation (NVDA): Multi-Method Valuation

## 1. Business Summary
NVIDIA sells accelerated-computing platforms (GPUs, CPUs, NVLink/InfiniBand/Ethernet networking, systems, software) to cloud providers, AI model makers and enterprises. Data Center was 90% of FY2026 revenue of $215.9B (+65%). Operating margin was 60.4% and FCF $96.7B (44.8% margin). Its competitive position rests on CUDA, a one-year architecture cadence and rack-scale systems. Disclosed pressures: export controls, customer concentration (36% from two direct customers), supply commitments and margin mix (10-K Items 1, 1A, 7).

## 2. Method Selection Rationale

| Method | Used? | Why |
|---|---|---|
| DCF | **Yes, primary**, with wide scenarios | FCF-positive, but cyclical; the base year may be a peak |
| CCA | **No** | No peer data in inputs |
| EV/EBITDA | Illustrative | Multiples are ASSUMPTIONS (no peer or history data) |
| P/E | Illustrative | Same; core EPS ex equity gains shown |
| Residual income | No | ROE above 100% and an asset-light, intangible-driven business make RI uninformative |
| DDM | No | Dividend yield 0.03% |

## 3. DCF Analysis

### Step 1: Base metrics (FY2026)
```
Revenue:                       $215,938M
Operating Cash Flow:           $102,718M
Capex (PP&E + intangibles):    $6,042M
Free Cash Flow:                $96,676M  (44.8% margin; FY2025 46.6%, FY2024 44.4%)
SBC:                           $6,386M
SBC-adjusted FCF:              $90,290M
"All-in" FCF after Groq $13.0B, private stakes $17.5B, acquisitions $1.5B:  $64,639M
Shares:                        24,000M (pack) · diluted weighted avg FY2026 24,514M
Non-operating net assets:      $72,339M = cash 10,605 + debt securities 39,520 + public equity 12,431
                                         + non-marketable equity 22,251 − debt 8,468 − Groq payable 4,000
Effective Tax Rate:            15.1%
```

### Step 2: Scenarios (all ASSUMPTIONS)
```
                        Bull        Base        Bear
Probability:            20%         60%         20%
Revenue CAGR Y1-5:      28%         18%         3%
Revenue growth Y6-10:   fades to 7% fades to 5% 3%
FCF Margin Y5:          44%         40%         33%
FCF Margin Y10:         38%         33%         28%
WACC:                   9.5%        10%         11%
Terminal Growth Rate:   3.5%        3.0%        2.5%
```
**Anchors:** the FY2024–26 CAGR is 88%, from +114% and +65% years. That is not usable as a forward anchor. Consensus and guidance are not in inputs, and the 10-K gives no numeric outlook. FY2027 has 3 quarters reported but not in inputs. The base case assumes a sharp deceleration and margin normalization toward the FY2024 level.

### Step 3: WACC decomposition
```
Risk-Free Rate             not in inputs
Beta                       not in inputs
ERP                        not in inputs
Cost of Equity             ~10.0% ASSUMED
Interest Expense (FY2026)  $259M (10-K IS)
Total Debt                 $8,468M
Pre-tax Cost of Debt       ~3.1% (259 / 8,468)
After-tax Cost of Debt     ~2.6% (ETR 15.1%)
E/V                        99.7% (market cap $2,958.7B)
D/V                        0.3%
WACC                       10.0% ASSUMED (debt immaterial)
```

### Step 4: Base-case DCF ($M)
```
Year  Revenue   FCF Mgn  FCF       DF     PV of FCF
1     254,807   43.8%    111,647   0.909  101,497
2     300,672   42.9%    128,875   0.826  106,508
3     354,793   41.9%    148,687   0.751  111,711
4     418,656   41.0%    171,457   0.683  117,107
5     494,014   40.0%    197,606   0.621  122,697
6     570,092   38.6%    220,055   0.564  124,216
7     643,064   37.2%    239,220   0.513  122,758
8     708,656   35.8%    253,699   0.467  118,352
9     762,514   34.4%    262,305   0.424  111,243
10    800,640   33.0%    264,211   0.386  101,865
Sum of PV (FCF 1-10):              1,137,953
Terminal Value (g 3%, WACC 10%):   3,887,678
PV of Terminal Value:              1,498,868
Enterprise Value:                  2,636,822
Plus: Non-operating net assets:       72,339
Equity Value:                      2,709,161
Shares:                               24,000M
DCF value per share (base):          $112.88
TV % of EV:                            56.8%
```
- **Scenarios:** bull **$251.6**, base **$112.9**, bear **$38.6**.
- **Probability-weighted DCF:** **$125.8**.
- **SBC-adjusted base:** **$103.5**.

### Step 5: Sensitivity (base path)
```
WACC \ g   2.0%   2.5%   3.0%   3.5%   4.0%
8.0%       142    151    161    173    188
9.0%       121    126    133    140    150
10.0%      105    108    113    118    124   ← base
11.0%       92     95     98    102    106
12.0%       82     84     87     89     92
```
11 of the 25 cells are at or above $123.28: the 8% and 9% rows, plus 10%/4.0%. **The verdict depends on the discount rate.** Fair value is "around today's price" only at WACC ≤ ~10%.

**Reverse DCF:** the price implies ~19.7% revenue CAGR in years 1–5, with margins and fade as in the base case.

## 4. Comparable Company Analysis
**Not performed.** No peer data in inputs.

## 5. Multiple-Based Valuations (illustrative; multiples are ASSUMPTIONS)
At $123.28: **25.2x** P/E (26.9x on core EPS of $4.59 excluding equity gains), **21.9x** EV/EBITDA, 30.2x EV/FCF.

| Method | Conservative | Base | Premium |
|---|---|---|---|
| P/E on FY2026 EPS $4.90 | 18x → $88 | 22x → $108 | 26x → $127 |
| P/E on core EPS $4.59 | 18x → $83 | 22x → $101 | 26x → $119 |
| EV/EBITDA on $133.2B (+ net cash $41.7B) | 15x → $85 | 20x → $113 | 25x → $141 |

Peak-cycle caveat: applying "normal" multiples to peak earnings overstates value for a cyclical. See the bear-case output for normalized-EPS targets.

## 6. Football Field ($ per share)

```
Current Market Price: $123.28 (2026-12-16)

Method                      Bear     Base     Bull     Confidence
DCF (scenarios)             $39      $113     $252     LOW-MEDIUM
CCA                         n/a      n/a      n/a      not performed
EV/EBITDA (illustrative)    $85      $113     $141     LOW
P/E (illustrative, GAAP)    $88      $108     $127     LOW
Residual Income             n/a      n/a      n/a      excluded
52-Week Range               not in inputs
Analyst Consensus           not in inputs
COMPOSITE                   $53      $121     $216

$39 |----bear----|-------base-------|--------------bull--------------| $252
                        ▲ $121 composite / ▲ $123.28 price
```

### Composite calculation
```
DCF (prob-weighted)     70%   $125.8
EV/EBITDA (base 20x)    15%   $112.8
P/E (base 22x)          15%   $107.8
Composite IV                  $121.1
Current price                 $123.28
Margin of safety              −1.8%  (price ~2% above IV)
Upside/(downside) to IV       −1.8%
```

## 7. Margin of Safety Assessment
The price is within 2% of composite IV, so **fairly priced: limited margin of safety.** The composite masks a very wide distribution ($39–$252), which is the real message.

## 8. Risk-Adjusted Expected Return
```
Scenario  Prob   Target   Return vs $123.28   Contribution
Bull      20%    $251.6   +104.1%             +20.8%
Base      60%    $112.9   −8.4%               −5.1%
Bear      20%    $38.6    −68.7%              −13.7%
Probability-weighted expected return:         +2.0%
```
Risk/reward: bull upside 104% / bear downside 69% = **1.5x**, below the 3:1 standard.

## 9. Key Valuation Risks
1. **Cycle position (largest).** The base year may be peak FCF. FY2027 data, not in inputs, would settle whether the base path (18% CAGR) is too high or too low.
2. **WACC.** Each 1 pt is worth about $15–20/share near the base. β is not sourced.
3. **Margin normalization.** Each 1 pt of terminal FCF margin is worth about $3–4/share. Gross margin has already fallen 3.9 pts.
4. **What counts as FCF.** Treating Groq and ecosystem investments as recurring capital uses (all-in FCF $64.6B, 30% margin) would cut the base value by roughly a third.
5. **Non-operating assets.** $22.3B of private stakes are marked at round prices. A haircut of 50% is worth about −$0.46/share (small).

## 10. Analyst Consensus Comparison
Not in inputs.

## Thesis Invalidation (signal NEUTRAL)

**Turns BULLISH if:**
- All methods show >20% upside, e.g. the price falls below ~$97 or updated FY2027 data lift the base DCF above ~$150.
- FY2027 revenue growth ≥25% with FCF margin ≥42% is confirmed in filings.

**Turns BEARISH if:**
- Composite IV falls >20%, e.g. FY2027 shows revenue flat or down, or FCF margin ≤35%.
- A sourced WACC ≥11% (then base ≈ $98, about 20% below the price).

**Re-run this analysis when:**
- [ ] The FY2027 10-K/10-Qs are added to data/ (essential)
- [ ] Price moves ±15% from $123.28
- [ ] 60 days have elapsed
- [ ] Material news event (export rule, OpenAI agreement, major customer capex change)

## Standard Signal Output

```
╔══════════════════════════════════════════════╗
║              INVESTMENT SIGNAL               ║
╠══════════════════════════════════════════════╣
║ Signal:      NEUTRAL                         ║
║ Confidence:  LOW                             ║
║ Horizon:     LONG-TERM                       ║
║ Score:       5.0 / 10                        ║
╠══════════════════════════════════════════════╣
║ Action:      HOLD                            ║
║ Conviction:  WEAK                            ║
╚══════════════════════════════════════════════╝
```

```json
{"investskill": "1", "skill": "stock-valuation", "ticker": "NVDA", "as_of": "2026-01-25", "signal": "NEUTRAL", "confidence": "LOW", "horizon": "LONG-TERM", "score": 5.0, "action": "HOLD", "conviction": "WEAK", "retrieval": "pasted by user", "sources": ["SEC EDGAR 10-K FY2026, filed 2026-02-25, accession 0001045810-26-000021", "fetch-fundamentals.js data pack, 2026-12-17", "Yahoo Finance via yfinance 1.9.0, close 2026-12-16"]}
```

**Disclaimer:** Educational analysis only. Not financial advice.
