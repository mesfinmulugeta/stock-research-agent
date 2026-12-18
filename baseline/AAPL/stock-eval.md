Date: 2026-12-17
Skill: /us-stock-analysis:stock-eval AAPL (InvestSkill plugin us-stock-analysis 1.15.0)
Input files:
- data/fundamentals/AAPL/AAPL.md (data pack, fetch-fundamentals.js, 2026-12-17; price line filled 2026-12-17)
- data/filings/AAPL/AAPL_2026_10-K.txt (10-K FY ended 2026-09-26, accession 0000320193-26-000026)
- data/filings/AAPL/AAPL_2026_10-K.json (filing metadata)
Run note: run only on the files above, with no web search and no other data. Anything the skill asks for that these files do not contain is marked "not in inputs". Assumptions I chose myself are marked "ASSUMPTION".

---

# Apple Inc. (AAPL): Stock Evaluation

```
Data & Sources
  As of:      2026-09-26 (fiscal year end, FY2026) · shares as of 2026-10-23 · price as of 2026-12-16 close
  Source:     SEC EDGAR 10-K FY2026 (filed 2026-11-03, accession 0000320193-26-000026) · XBRL companyfacts data pack
              Price: $326.57 close 2026-12-16, unadjusted, Yahoo Finance via yfinance 1.9.0 (fetched 2026-12-17)
  Retrieval:  pasted by user (local files in data/)
  Confidence: HIGH for reported figures · MEDIUM for the valuation (WACC and growth are assumptions)
```

> ⚠️ **Not in inputs:** 52-week range, beta, consensus estimates, analyst ratings and price targets, peer multiples, 5-year multiple history, insider transactions, guidance history. The sections that need them say so; none of these were filled from memory.

**Data caveats found while reading the inputs**
- The data pack's `total_debt_m` (78,114) leaves out **$1,997M of commercial paper** (10-K balance sheet). This analysis uses gross borrowings of **$80,111M**.
- The data pack's `net_debt_m` (41,809) counts only cash and leaves out $100.6B of marketable securities. On the 10-K's basis (cash + current + non-current marketable securities = $136.9B, MD&A "Liquidity"), Apple has **net cash of $56.8B**.
- The latest financials are the FY ended 2026-09-26, 81 days before the price date. No 10-Q covers the December quarter yet.

## 1. Investment Thesis Summary

FY2026 was Apple's strongest year in the filing's three-year window. Revenue grew 15.1% to $478.8B, led by iPhone (+21%) and Services (+13%). Gross margin rose to 48.8% and diluted EPS rose 20.4% to $8.98. Quality is as high as it gets (Piotroski 9/9, cash conversion 1.10x, net cash $56.8B). The weak point is price: at $326.57 the stock trades at 36.4x trailing EPS and a 2.9% FCF yield. A quick DCF at a 9% WACC gives about $210, and matching the price requires about 15% annual FCF growth for five years. That equals FY2026's growth rate, which came from an iPhone upgrade cycle and one-off tariff refunds.

## 2. Company Overview

- **Business:** smartphones, PCs, tablets, wearables and services. Apple designs "nearly the entire solution": hardware, OS, apps and services (10-K Item 1).
- **Revenue mix FY2026** (10-K Note 2):

| Category | FY2026 $M | YoY | Share |
|---|---|---|---|
| iPhone | 254,098 | +21% | 53.1% |
| Services | 123,301 | +13% | 25.8% |
| Mac | 37,929 | +13% | 7.9% |
| Wearables, Home & Acc. | 35,577 | 0% | 7.4% |
| iPad | 27,929 | 0% | 5.8% |
| **Total** | **478,834** | **+15%** | |

- **Geography** (Note 14): Americas 198,083 (+11%), Europe 127,604 (+15%), Greater China 82,378 (+28%, 17.2% of sales), Japan 30,908 (+8%), Rest of Asia Pacific 39,861 (+18%). Greater China reversed FY2025's −4%.
- **Profit concentration:** Services is 25.8% of revenue but 40.2% of gross profit (Services GM 76.2% vs Products 39.3%, MD&A "Gross Margin").
- **Channels:** about 60% of net sales go through indirect channels such as carriers and resellers (Item 1).
- **Supply:** substantially all hardware is made by outsourcing partners in China mainland, India, Japan, South Korea, Taiwan and Vietnam (Note 13). Apple says it "is experiencing supply constraints and rising costs … including advanced semiconductors, memory and storage" and "expects these trends to intensify for memory and storage" (Item 1, MD&A).
- **Moat:** **Wide.** It rests on the ecosystem, the installed base, pricing power (Pro-mix-led iPhone growth) and 76% Services gross margins. The threats are regulatory, not competitive (see Risks).

## 3. Financial Health

| Item ($M) | FY2026 | FY2025 | FY2024 | Source |
|---|---|---|---|---|
| Revenue | 478,834 | 416,161 | 391,035 | 10-K IS |
| Revenue growth | 15.1% | 6.4% | n/a | calc |
| Gross margin | 48.8% | 46.9% | 46.2% | 10-K MD&A |
| Operating margin | 33.0% | 32.0% | 31.5% | calc |
| Net margin | 27.6% | 26.9% | 24.0% | calc |
| Net income | 132,175 | 112,010 | 93,736 | 10-K IS |
| Diluted EPS | $8.98 | $7.46 | $6.08 | 10-K IS |
| Operating cash flow | 145,097 | 111,482 | 118,254 | 10-K CF |
| Capex | 9,041 | 12,715 | 9,447 | 10-K CF |
| FCF (OCF − capex) | 136,056 | 98,767 | 108,807 | calc |
| SBC | 13,789 | 12,863 | 11,688 | 10-K CF |

- **3-year and 5-year CAGRs:** not available. The inputs cover only FY2024–FY2026. The 2-year revenue CAGR is 10.7%.
- **Balance sheet (2026-09-26):** cash 36,305 + marketable securities 20,417 current + 80,213 non-current = **$136.9B**. Debt: commercial paper 1,997 + term debt 9,906 + 68,208 = **$80.1B**. **Net cash $56.8B.** Equity $112.1B, up from $73.7B, and retained earnings turned positive (13,700 vs −14,264).
- **Liquidity:** current ratio 1.02 (FY2025: 0.89); quick ratio 0.59.
- **Working capital:**

| Metric | FY2026 | FY2025 |
|---|---|---|
| DSO | 33 | 35 |
| DIO | 21.6 | 9.4 |
| DPO | 122 | 115 |
| CCC | −67 | −71 |
| NWC ($M) | 3,942 | −17,674 |

The CCC is structurally negative, because suppliers fund Apple. **Inventory jumped from $5.7B to $14.5B.** Components alone went from $2.1B to $10.4B (Note 7), which fits Apple buying ahead on memory and storage it says are constrained.
- **Capex intensity:** 1.9% of revenue, below D&A of 2.8%.
- **AI spending sits in R&D:** R&D rose 32% to $45.8B (9.6% of sales), "primarily due to higher infrastructure-related costs, including investments in artificial intelligence" (MD&A).
- **Licensed intangibles:** they rose from $9.2B to $20.9B net (Note 6), and amortization will be $6.6B in FY2027.

## 4. Valuation Metrics (price $326.57, 14,532M shares, market cap $4,745.7B, EV $4,688.9B)

| Metric | Current | 1-Year Ago | 5-Year Avg | Sector Avg |
|---|---|---|---|---|
| P/E (TTM) | 36.4x | not in inputs | not in inputs | not in inputs |
| P/E (Forward) | not in inputs (no consensus) | | | |
| PEG (trailing EPS growth 20.4%) | 1.78 | | | |
| Price/Book | 42.3x | | | |
| Price/Sales | 9.9x | | | |
| EV/EBITDA (EBITDA = OI + D&A = 171,486) | 27.3x | | | |
| EV/FCF | 34.5x | | | |
| FCF yield | 2.87% (SBC-adjusted 2.58%) | | | |
| Dividend yield ($0.27 quarterly × 4 = $1.08) | 0.33% | | | |
| Payout ratio (dividends / NI) | 11.9% | | | |

EV = market cap + debt incl. CP 80,111 − cash and all marketable securities 136,935.

## 5. Key Ratios

| Ratio | Current | Industry Avg | Assessment |
|---|---|---|---|
| ROE (avg equity) | 142.3% | not in inputs | Inflated by buybacks shrinking equity |
| ROA (avg assets) | 34.6% | not in inputs | Excellent |
| ROIC (NOPAT / (equity + debt − cash)) | 84.2% | not in inputs | Exceptional |
| Gross margin | 48.8% | | Up 1.9 pts; helped by tariff refunds (unquantified) |
| Operating margin | 33.0% | | Up 1.0 pt despite R&D +32% |
| Net margin | 27.6% | | |
| Current ratio | 1.02 | | Adequate given the negative CCC |
| Quick ratio | 0.59 | | |
| Debt-to-equity (incl. CP) | 0.71 | | Down from 1.34 |
| Interest coverage | not computable | | The 10-K does not report interest expense as a line item; it is untagged in the pack |
| Asset turnover | 1.18 | | Up from 1.16 |

**DuPont (3-factor):** net margin 27.6% × asset turnover 1.25 × equity multiplier 4.11 = ROE 142%. The leverage factor is buyback-driven, not debt-driven: Apple has net cash.
**5-factor:** tax burden 0.83 (ETR 17.0%) × interest burden 1.01 × EBIT margin 33.0% × AT 1.25 × EM 4.11.

**Operating leverage:**

| Year | Revenue | Growth | EBIT | Growth | DOL |
|---|---|---|---|---|---|
| FY2024 | 391,035 | | 123,216 | | |
| FY2025 | 416,161 | 6.4% | 133,050 | 8.0% | 1.24 |
| FY2026 | 478,834 | 15.1% | 158,063 | 18.8% | 1.25 |

Incremental operating margin in FY2026 was 39.9%.

## 6. Peer Comparison

Not in inputs. The data/ folder contains no peer filings or market data, so I can't compare peer multiples or market share. The 10-K's 5-year total-return graph (Item 5) shows $100 in AAPL growing to $238 by Sept 2026. The S&P 500 reached $187 and the Dow Jones U.S. Technology index $256, so Apple beat the market but lagged its sector.

## Quality Scoring

### Piotroski F-Score: **9 / 9**

| # | Criterion | FY2026 vs FY2025 | Score |
|---|---|---|---|
| 1 | ROA > 0 | 32.7% | 1 |
| 2 | CFO > 0 | 145,097 | 1 |
| 3 | ΔROA | 32.7% vs 31.2% | 1 |
| 4 | CFO/TA > ROA | 35.9% > 32.7% | 1 |
| 5 | Leverage down | non-current term debt 68,208 vs 78,328 | 1 |
| 6 | Current ratio up | 1.02 vs 0.89 | 1 |
| 7 | No dilution | shares 14,532M vs 14,773M | 1 |
| 8 | Gross margin up | 48.8% vs 46.9% | 1 |
| 9 | Asset turnover up | 1.18 vs 1.16 | 1 |

### Earnings Quality
- **Accruals ratio:** (NI − CFO) / avg assets = −3.4%. Negative, meaning cash-backed.
- **Cash conversion:** CFO/NI = 1.10x (FY2025: 1.00x).
- **Non-recurring items:** the gross-margin gain was partly "tariff refunds" after the 2026-02-20 Supreme Court ruling on IEEPA tariffs. Apple booked them as a reduction of cost of sales (MD&A) and **does not quantify** them. Normalized gross margin is therefore somewhat below 48.8%. Other income swung to +$1,174M from −$321M.
- **Revenue recognition:** low risk. Deferred revenue was $14.8B, and multiple-element allocation follows standalone selling prices (Note 2).
- **Tax:** gross unrecognized tax benefits are $22.5B, of which $10.6B would affect the ETR. This is the auditor's critical audit matter.

### ROIC vs WACC
ROIC 84.2% (NOPAT 131,203 / invested capital 155,899). WACC is not computable from the inputs (no beta, no risk-free rate). **ASSUMPTION:** 9% for the DCF below. Under any reasonable WACC, ROIC far exceeds it, so Apple creates large economic value. The EVA trend can't be computed, because the inputs hold only 2 balance sheets.

## DCF Framework (quick DCF, not the valuation of record; see stock-valuation)

Base FCF is FY2026 FCF of $136,056M; net cash +$56,824M; 14,532M shares. All growth, WACC and terminal inputs are **ASSUMPTIONS** (not in inputs).

| Assumption | Bear | Base | Bull |
|---|---|---|---|
| FCF growth Yr 1–5 | 3% | 7% | 11% |
| FCF growth Yr 6–10 (linear fade to) | 2% | 4% | 6% |
| WACC | 10% | 9% | 8% |
| Terminal growth | 2.5% | 3.0% | 3.0% |
| **Value / share** | **$134** | **$210** | **$331** |

The terminal value is 60% of base-case EV. Using SBC-adjusted FCF (122,267), the base value is $189. The EV/EBITDA exit-multiple cross-check is skipped, because the inputs contain no peer or historical multiples to anchor it.

**Sensitivity (base growth path, $/share):**

| WACC \ g | 1.5% | 2.0% | 2.5% | 3.0% | 3.5% |
|---|---|---|---|---|---|
| 7% | 254 | 271 | 292 | 317 | 350 |
| 8% | 214 | 224 | 237 | 253 | 271 |
| 9% | 184 | 191 | 200 | 210 | 222 |
| 10% | 161 | 166 | 172 | 179 | 187 |
| 11% | 143 | 147 | 151 | 156 | 162 |

**Reverse DCF:** at a 9% WACC and 3% terminal growth, $326.57 implies about **15.1% annual FCF growth for 5 years**, fading to 4%.

**Margin of safety:** base value $210 vs price $326.57, a premium of 56% (margin of safety −56% of intrinsic value). Only the bull case, or WACC ≤ 7% with g ≥ 3%, reaches the current price.

## Management Quality Assessment

- **Capital allocation:** FY2026 returned $102.1B (buybacks $86.4B + dividends $15.7B), equal to 75% of FCF. Diluted share count fell 1.9%. Q4 repurchases averaged $305–$329 per share (Item 5), close to today's price. That is above my base intrinsic value, so buybacks at these prices are not obviously creating value under base assumptions. Debt is being repaid (term debt −$12.4B, CP −$5.9B), with no new issuance in FY2026.
- **Dividend:** raised to $0.27/quarter in May 2026, with an annual increase intended (MD&A).
- **Guidance accuracy, insider ownership, compensation:** not in inputs (no proxy, Form 4 or earnings releases in data/).

## Analyst Consensus Tracking

Not in inputs. No ratings, price targets or estimate revisions are available, and none are invented here.

## Risk Assessment Matrix

**Business risk**

| Factor | Level | Notes (10-K) |
|---|---|---|
| Cyclicality | M | iPhone is 53% of sales; FY2026 growth came from a Pro-model cycle |
| Competitive intensity | M | Item 1: "aggressive price competition, downward pressure on gross margins" |
| Disruption (AI) | M | AI spend is lifting R&D; reliance on third-party cloud compute (Item 1) |
| Customer concentration | L | About 60% of sales through indirect channels, but no single customer is disclosed |
| Supplier concentration | H | Single-source custom components; outsourced assembly in Asia; memory cost inflation "expected to intensify" |
| Regulatory | H | EU DMA (€500M fine; Art. 6(4) fines up to 10% of global sales possible); DOJ antitrust suit; Epic injunction now before the Supreme Court (cert granted 2026-06-30) |
| Tax | M | $22.5B gross unrecognized tax benefits |

**Financial risk**

| Factor | Level | Notes |
|---|---|---|
| Leverage (net debt/EBITDA) | L | Net cash $56.8B |
| Liquidity | L | $136.9B cash and securities |
| Refinancing | L | $10.0B notes due within 12 months, against $145B OCF |
| Off-balance sheet | M | Manufacturing purchase obligations of $89.7B ($82.7B within 12 months); other purchase obligations $27.3B |

**Valuation risk:** at 36x trailing EPS, a 10% EPS miss at a constant multiple is about −10%. Contraction to a 25x multiple implies about $225 (−31%). Both are calculations, not forecasts.

**Macro risk:** tariffs and Section 232/301 measures (H); USD strength (M; FX VaR $560M one-day); memory and semiconductor pricing (H); China (17.2% of sales, plus the manufacturing base) (H).

## Output Summary

1. **Investment thesis:** an excellent business at a full price. FY2026 fundamentals are best-in-class, but the price already assumes FY2026's 15% growth repeats for five years.
2. **Valuation:** **Overvalued** on the quick DCF (base $210, bull $331 vs $326.57), with EV/FCF of 34.5x.
3. **Quality:** Piotroski 9/9; CFO/NI 1.10x; ROIC 84% far above any plausible WACC.
4. **Management:** disciplined capital return, net-cash balance sheet, buybacks at prices above base intrinsic value. Guidance and insider data are not in inputs.
5. **Analyst consensus:** not in inputs.
6. **Key risks:** (1) memory and component cost inflation compressing product gross margin once tariff refunds roll off; (2) App Store regulation (DMA Art. 6(4), Epic, DOJ) hitting the 76%-margin Services line; (3) iPhone cycle normalization after +21%.
7. **Price targets (probability-weighted):** bear $134 (25%) / base $210 (50%) / bull $331 (25%) → **weighted $221**.
8. **Entry zone:** at or below about $210 for a fair-value entry, and about $170 for a 20% margin of safety on the base case. Technical support levels: not in inputs.

## Thesis Invalidation (signal NEUTRAL; the triggers below would move it)

- **Turns BULLISH if:** FY2027 FCF grows ≥15% (FCF ≥ $156B) with gross margin held ≥48% after tariff refunds end, **or** the price falls below about $230.
- **Turns BEARISH if:** Piotroski drops below 5, **or** Products gross margin falls below 37% (FY2025 level) as memory costs bite, **or** an adverse DMA Art. 6(4) final decision or Supreme Court Epic ruling forces commission changes across the App Store.

**Re-run this analysis when:**
- [ ] Next earnings release (Q1 FY2027 10-Q)
- [ ] Price moves ±15% from $326.57
- [ ] 60 days have elapsed
- [ ] Material news event (DMA decision, Epic Supreme Court ruling, tariff change)

## Standard Signal Output

```
╔══════════════════════════════════════════════╗
║              INVESTMENT SIGNAL               ║
╠══════════════════════════════════════════════╣
║ Signal:      NEUTRAL                         ║
║ Confidence:  MEDIUM                          ║
║ Horizon:     LONG-TERM                       ║
║ Score:       4.8 / 10                        ║
╠══════════════════════════════════════════════╣
║ Action:      HOLD                            ║
║ Conviction:  MODERATE                        ║
╚══════════════════════════════════════════════╝
```

```json
{"investskill": "1", "skill": "stock-eval", "ticker": "AAPL", "as_of": "2026-09-26", "signal": "NEUTRAL", "confidence": "MEDIUM", "horizon": "LONG-TERM", "score": 4.8, "action": "HOLD", "conviction": "MODERATE", "retrieval": "pasted by user", "sources": ["SEC EDGAR 10-K FY2026, filed 2026-11-03, accession 0000320193-26-000026", "fetch-fundamentals.js data pack, 2026-12-17", "Yahoo Finance via yfinance 1.9.0, close 2026-12-16"]}
```

**Disclaimer:** Educational analysis only. Not financial advice.
