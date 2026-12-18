Date: 2026-12-17
Skill: /us-stock-analysis:10k-digest AAPL (InvestSkill plugin us-stock-analysis 1.15.0)
Input files:
- data/filings/AAPL/AAPL_2026_10-K.txt (10-K FY ended 2026-09-26, accession 0000320193-26-000026)
- data/filings/AAPL/AAPL_2026_10-K.json (filing metadata: URLs, dates, accession)
- data/fundamentals/AAPL/AAPL.md (cross-check of statement figures only)
Run note: retrieval path B (filing fetched with fetch-edgar.js before the run; nothing fetched during it). The prior-year 10-K and the 2027 proxy statement are not in inputs.

---

```
Data & Sources
  As of:      2026-09-26 (fiscal year end) · shares outstanding as of 2026-10-23
  Source:     SEC EDGAR 10-K FY2026, filed 2026-11-03, accession 0000320193-26-000026
  Retrieval:  pasted by user (data/filings/AAPL, downloaded with fetch-edgar.js on 2026-12-17)
  Confidence: HIGH
```

> **Incomplete-data flags:** (1) Items 10–14 are incorporated by reference from the 2027 proxy statement, which is not in inputs, so §3.9 is mostly empty. (2) The prior-year (FY2025) 10-K is not in inputs, so the Prior-Year Promise Tracker is N/A and risk-factor changes vs last year can't be identified. (3) The source is a plain-text conversion of the HTML filing, so references use Item headings and the filing's own page numbers where the text shows them.

# Apple Inc. (AAPL): 10-K Digest
**Fiscal Year:** FY2026, ending 09/26/2026 (52 weeks)
**Filed:** 2026-11-03
**Source:** SEC EDGAR, https://www.sec.gov/Archives/edgar/data/320193/000032019326000026/aapl-20260926.htm
**Prepared:** 2026-12-17
**Language:** English

## 2. Abstract

Apple designs and sells iPhone, Mac, iPad and wearables, and earns a fast-growing, high-margin Services stream (App Store, advertising, cloud, AppleCare, payments) on its installed base. FY2026 revenue rose 15% to $478.8B. Net income rose 18% to $132.2B and free cash flow rose 38% to $136.1B, driven by a 21% jump in iPhone sales (Pro models) and 28% growth in Greater China. The biggest strategic development is the AI build-out. R&D rose 32% on AI infrastructure. Apple launched Siri AI, and the filing adds extensive new language on dependence on compute capacity and third-party cloud providers. The most material disclosed risk is component supply: Apple says it "is experiencing supply constraints and rising costs" in semiconductors, memory and storage and expects them "to intensify." Regulatory action against the App Store (EU DMA, DOJ, Epic) is close behind. The tone is factual and cautious: management again says gross margins "will be subject to volatility and downward pressure" despite a 1.9-point expansion.

## 3. Section Summaries

### 3.1 Business Overview (Item 1)
Products are iPhone (now including iPhone Duo, iPhone 18 Pro and iPhone Air), Mac (including the new MacBook Neo), iPad, and Wearables/Home/Accessories (Apple Watch, AirPods, Vision Pro, and a new Apple HomeView smart-home display). Services covers advertising, AppleCare, cloud ("will provide expanded access to Apple Intelligence and Siri AI features"), digital content and payments. Apple reports five geographic segments, and about 60% of net sales go through indirect channels. New this year is a long passage on **compute capacity and data centers**: power, water, land, permits, and "limited third-party providers". It signals Apple now treats AI infrastructure as a supply-chain dependency. About 167,000 full-time-equivalent employees.

### 3.2 Risk Factors (Item 1A)
There are about 27 headed risk factors in five categories: Macroeconomic & Industry, Business, Legal & Regulatory Compliance, Financial, General. The count is approximate, because the headings were identified from plain text. The top three by prominence and space:
1. **Global economic, political and trade conditions**, including tariffs and geopolitical tension, listed first.
2. **Supply of components, compute capacity and storage**, with explicit statements of current constraints and rising memory costs.
3. **Legal and regulatory exposure**: DMA, antitrust, App Store rules, data privacy.

A dedicated AI risk factor covers reputational, legal and regulatory harm from AI features. Additions and removals vs the prior filing: N/A (prior filing not in inputs). Assessment: **specific and material.** Several risks are described as already happening, not hypothetical.

### 3.3 Unresolved Comments / Cybersecurity / Properties (Items 1B–2)
No unresolved staff comments are reported. Cybersecurity (Item 1C) is run by a Head of Corporate Information Security, with oversight from the Audit Committee. On properties, headquarters is in Cupertino; Apple owns or leases corporate, R&D, data center and retail facilities worldwide. There is no Selected Financial Data section (Item 6 [Reserved]).

### 3.4 MD&A (Item 7)
- **Revenue:** net sales $478.8B, +15% (FY2025: +6%). All growth was organic; no acquisitions are cited. iPhone +21%, Services +13% (advertising and cloud), Mac +13%, iPad and Wearables flat. FX helped Europe and Greater China and hurt Japan.
- **Margins:** gross margin 48.8%, up from 46.9%. Products went from 36.8% to 39.3% "due to product mix and tariff refunds, partially offset by higher costs, including memory". Services went from 75.4% to 76.2%. Operating margin is 33.0% (32.0%) even with R&D up 32%.
- **Tax:** the effective tax rate rose to 17.0% from 15.6%.
- **Tariffs:** the 2026-02-20 Supreme Court ruling struck down IEEPA tariffs. Apple applied for refunds and books them as a cut to cost of sales. New Section 301 tariffs and a possible Section 232 semiconductor action remain open.
- **Liquidity:** $136.9B in cash and marketable securities. Notes total $78.7B ($10.0B due within 12 months) and commercial paper $2.0B. Lease obligations are $17.8B and manufacturing purchase obligations $89.7B ($82.7B within 12 months).
- **Forward-looking:** no numeric guidance. Qualitative: memory/storage cost pressure "expected to intensify"; gross margins under "downward pressure"; dividend to be raised annually.

### 3.5 Financial Statements (Item 8)
- **Income:** revenue $478,834M (prior $416,161M); net income $132,175M ($112,010M); diluted EPS $8.98 ($7.46).
- **Cash flow:** OCF $145,097M; capex $9,041M; FCF $136,056M (FY2025: $111,482M / $12,715M / $98,767M).
- **Balance sheet:** total assets $404,548M; term debt $78,114M plus commercial paper $1,997M; shareholders' equity $112,093M (prior $73,733M).
- **Audit:** Ernst & Young LLP (auditor since 2009). Unqualified opinion on both the financial statements and internal control. The critical audit matter is uncertain tax positions.
- **Accounting changes:** adopted ASU 2023-09 (income tax disclosures) prospectively. No restatements.

### 3.6 Market Risk (Item 7A)
- **Interest rates:** +100bp lowers the investment portfolio's fair value by $2,608M and raises annual term-debt interest expense by $95M.
- **FX:** Apple is a net receiver of foreign currency. One-day 95% VaR on FX derivatives is $560M (prior $590M). No commodity sensitivity is disclosed.

### 3.7 Controls and Procedures (Item 9A)
Disclosure controls are effective, and internal control over financial reporting is effective as of 2026-09-26 (COSO 2013). No material weaknesses, and no changes in Q4.

### 3.8 Legal Proceedings (Item 3)
- **EU DMA:** a €500M fine and a cease-and-desist order in the Article 5(4) steering case (under appeal). Preliminary findings in the Article 6(4) case, where fines could reach **10% of worldwide net sales**.
- **DOJ:** a civil antitrust suit (smartphone monopolization), plus follow-on private suits.
- **Epic Games:** the 2025 injunction was partly upheld by the Ninth Circuit, which allowed "some commission" on link-outs. The **Supreme Court granted review on 2026-06-30** (civil-contempt standard).
- **Exposure:** no estimate is disclosed. Management sees no reasonable possibility of material loss beyond accruals (Note 13).

### 3.9 Executive Compensation & Governance (Items 10–14)
Incorporated by reference from the 2027 proxy statement (**not in inputs**). Item 9B discloses one Rule 10b5-1 plan: SVP Retail + People Deirdre O'Brien, adopted 2026-08-24, for sales of shares vesting April–October 2027.

## 4. Key Metrics Table

| Metric | FY2026 | FY2025 | YoY Change |
|---|---|---|---|
| Revenue | $478.83 B | $416.16 B | +15.1% |
| Gross Profit | $233.60 B | $195.20 B | +19.7% |
| Gross Margin % | 48.8% | 46.9% | +190 bps |
| Operating Income | $158.06 B | $133.05 B | +18.8% |
| Operating Margin % | 33.0% | 32.0% | +100 bps |
| Net Income (GAAP) | $132.18 B | $112.01 B | +18.0% |
| EPS Diluted (GAAP) | $8.98 | $7.46 | +20.4% |
| Operating Cash Flow | $145.10 B | $111.48 B | +30.2% |
| Capital Expenditures | $9.04 B | $12.72 B | −28.9% |
| Free Cash Flow | $136.06 B | $98.77 B | +37.8% |
| Cash & Equivalents | $36.31 B | $35.93 B | +1.0% |
| Total Debt (term debt + CP) | $80.11 B | $98.66 B | −18.8% |
| Net Debt / (Net Cash), incl. all marketable securities | $(56.82) B | $(33.76) B | |
| Shares Outstanding (diluted weighted avg) | 14.72 B | 15.00 B | −1.9% |

Source: 10-K Item 8, Consolidated Statements of Operations (p. 32), Balance Sheets (p. 34), Cash Flows (p. 36); MD&A gross margin table (p. 27).
- Total debt here includes commercial paper ($1,997M / $7,979M). The data pack's total_debt (78,114) leaves it out.
- Net cash = cash + current and non-current marketable securities − debt. FY2025: 35,934 + 18,763 + 77,723 − 98,657 = 33,763.

## 5. Highlights & Concerns

**Highlights**
- **Revenue and EPS acceleration**: sales +15% and EPS +20%, after +6% in FY2025. *(Item 7)*
- **Greater China rebound**: +28% to $82.4B, reversing FY2025's −4%. *(Item 7)*
- **Gross-margin expansion**: 48.8%, with Products +2.5 pts and Services at 76.2%. *(Item 7)*
- **FCF of $136.1B and deleveraging**: debt cut by $18.5B; buybacks $86.4B; new $100B repurchase authorization in April 2026. *(Items 5, 7, 8)*
- **Clean audit and controls**: unqualified opinions, no material weakness. *(Items 8, 9A)*

**Concerns**
- **Memory and component cost inflation**: constraints are current and "expected to intensify"; components inventory rose from $2.1B to $10.4B. *(Items 1, 7; Note 7)*
- **Part of the margin gain is non-recurring**: tariff refunds contributed but are not quantified. *(Item 7)*
- **AI cost ramp**: R&D +32%; licensed intangible assets more than doubled to $20.9B net; dependence on third-party compute. *(Items 1, 7; Note 6)*
- **App Store regulation**: DMA Art. 6(4) (fines up to 10% of sales), DOJ suit, Epic at the Supreme Court. *(Item 3)*
- **iPhone concentration**: 53% of revenue, and FY2026 growth was Pro-model driven. *(Note 2)*

## 6. Management Outlook & Forward Guidance

The 10-K gives **no numeric guidance**. Qualitative forward statements:

| Guidance Item | What Management Said | Time Horizon | Source |
|---|---|---|---|
| Margin | Gross margins "subject to volatility and downward pressure" | Ongoing | Item 7 |
| Costs | Memory/storage supply constraints and cost increases "expected to intensify"; price increases "may not effectively mitigate" | Near-term | Items 1, 7 |
| Capex / capacity | Data-center investment "increase[s] the Company's capital expenditures, liabilities and obligations" | Multi-year | Item 1 |
| Capital allocation | Intends to raise the dividend annually; $14.0B left on the May 2025 program plus the new $100B program | Ongoing | Items 5, 7 |
| Liquidity | Cash plus operations "sufficient … over the next 12 months and beyond" | 12+ months | Item 7 |

## 7. Prior-Year Promise Tracker

N/A: prior filing not retrieved. The FY2025 10-K is not in data/filings/AAPL/.

## 8. Bull vs. Bear Synthesis

**Bull case**
- Broad-based acceleration: four of five geographic segments grew ≥11% (Japan +8%), plus FCF of $136B.
- Services is $123B at 76% gross margin, 40% of gross profit, and still growing 13%.
- A net-cash, deleveraging balance sheet funds a $100B+ yearly capital return.
- Piotroski-type quality: margins, turnover and liquidity all improved, with a falling share count.

**Bear case**
- Margin tailwinds (tariff refunds, Pro mix) may reverse just as memory costs "intensify."
- The AI catch-up is expensive (R&D +32%, licensed IP, third-party cloud) and its revenue payoff isn't yet visible.
- Regulators are targeting the highest-margin line (App Store commissions).
- Growth leans on one product cycle (iPhone +21%), while iPad and Wearables are flat.

**Net read:** the filing shows a business at a cyclical and operational high point with clearly flagged cost and regulatory headwinds. On the filing alone that is **neutral-to-positive**. For a valuation call, see stock-eval and stock-valuation.

## 9. Notable Disclosures

- **New $100B buyback** (April 2026) and dividend raised to $0.27/quarter; $10B of accelerated share repurchases (ASRs) completed in August 2026.
- **Tariff refunds** booked as a reduction in cost of sales after the Supreme Court IEEPA ruling of 2026-02-20.
- **Licensed intangible assets** grew from $16.1B to $29.6B gross; amortization is $6.6B in FY2027.
- **Inventory components** quadrupled to $10.4B, consistent with buying ahead on constrained parts.
- **Gross unrecognized tax benefits** of $22.5B ($10.6B affecting the effective tax rate); the State Aid matter is in Note 8.
- **Fair value of notes** is $64.0B vs $78.7B principal, so the debt trades well below par.
- **10b5-1 plan** adopted by SVP Deirdre O'Brien (Item 9B).
- No auditor change, no going-concern language, no material acquisitions disclosed.

## 10. References

1. **SEC EDGAR filing**: Apple Inc. 10-K, FY2026
   URL: https://www.sec.gov/Archives/edgar/data/320193/000032019326000026/0000320193-26-000026-index.htm
   Filed: 2026-11-03 | Accession No.: 0000320193-26-000026
2. **Item 1, Business** (pp. 1–4)
3. **Item 1A, Risk Factors** (pp. 5–19)
4. **Item 3, Legal Proceedings** (pp. 20–21)
5. **Item 5, Market for Common Equity** (pp. 22–23)
6. **Item 7, MD&A** (pp. 24–29)
7. **Item 7A, Market Risk** (p. 30)
8. **Item 8, Financial Statements and Notes** (pp. 31–56)
9. **Item 9A, Controls and Procedures** (p. 57)
10. Data pack data/fundamentals/AAPL/AAPL.md (XBRL companyfacts, retrieved 2026-12-17), used only to cross-check figures

## Thesis Invalidation

**Re-run this digest when:**
- [ ] Apple files its FY2027 10-K or a 10-K/A
- [ ] A material 8-K discloses a restatement or auditor change
- [ ] 12 months have elapsed since 2026-11-03

```
╔══════════════════════════════════════════════╗
║              INVESTMENT SIGNAL               ║
╠══════════════════════════════════════════════╣
║ Signal:      NEUTRAL                         ║
║ Confidence:  MEDIUM                          ║
║ Horizon:     LONG-TERM                       ║
║ Score:       5.5 / 10                        ║
╠══════════════════════════════════════════════╣
║ Action:      HOLD                            ║
║ Conviction:  WEAK                            ║
╚══════════════════════════════════════════════╝
```

```json
{"investskill": "1", "skill": "10k-digest", "ticker": "AAPL", "as_of": "2026-09-26", "signal": "NEUTRAL", "confidence": "MEDIUM", "horizon": "LONG-TERM", "score": 5.5, "action": "HOLD", "conviction": "WEAK", "retrieval": "pasted by user", "sources": ["SEC EDGAR 10-K FY2026, filed 2026-11-03, accession 0000320193-26-000026"]}
```

**Disclaimer:** Educational analysis only. Not financial advice.
