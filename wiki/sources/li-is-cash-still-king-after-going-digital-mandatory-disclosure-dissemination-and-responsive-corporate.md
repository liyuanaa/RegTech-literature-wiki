---
title: "Is Cash Still King After Going Digital? Mandatory Disclosure Dissemination and Responsive Corporate Cash Holdings"
type: source
authors:
  - Li, Dongxu
  - Ni, Xiaoran
  - Yin, David
year: 2024
slug: li-is-cash-still-king-after-going-digital-mandatory-disclosure-dissemination-and-responsive-corporate
tags:
  - EDGAR
  - cash-holdings
  - price-efficiency
  - precautionary-savings
  - information-asymmetry
raw_markdown: "[[raw_markdown/papers/li-is-cash-still-king-after-going-digital-mandatory-disclosure-dissemination-and-responsive-corporate]]"
status: canonical
---

# Is Cash Still King After Going Digital? Mandatory Disclosure Dissemination and Responsive Corporate Cash Holdings (2024)

> **Paper claim** — EDGAR implementation surprisingly increased corporate cash holdings by 12.6% through reduced revelatory price efficiency, which increased managerial uncertainty and precautionary savings motives despite improved forecasting price efficiency.

Raw markdown: [[raw_markdown/papers/li-is-cash-still-king-after-going-digital-mandatory-disclosure-dissemination-and-responsive-corporate]]

## Research Question

How does mandatory disclosure dissemination technology affect corporate cash holdings? Does EDGAR's digital disclosure reduce or increase firms' cash holdings, and through what mechanism?

## Model / Experimental Design

Difference-in-differences with staggered EDGAR implementation (1993-1996). Sample: 20,853 firm-year observations from 1990-1998.

Main specification using stack-cohort approach:
Cash_{i,t} = α + β EDGAR_{i,t} + γ Controls_{i,t} + Firm FE + Year FE + ε_{i,t}

Where Cash is cash and marketable securities scaled by total assets.

Controls: firm size, cash flow, market-to-book, leverage, R&D, capital expenditures, acquisition activity, dividend payer dummy, industry sigma.

Stack-cohort approach creates separate treatment-control pairs for each EDGAR phase-in group.

## Main Results

**Cash holdings effect:**
- EDGAR increases cash holdings by 12.6% relative to pre-treatment mean (statistically significant at 1% level)
- Effect emerges within 1-2 years post-implementation
- Robust to alternative cash measure specifications and control variables

**Mechanism evidence:**
- **Revelatory price efficiency declines:** Pre-announcement returns less predictive of earnings surprises
- **Forecasting efficiency improves:** Post-announcement returns more informative
- **Savings-to-price sensitivity decreases:** Cash holdings respond less to stock price signals post-EDGAR
- **Value of cash increases:** Marginal value of $1 cash rises from $0.90 to $1.20 post-EDGAR
- **Information asymmetry increases:** PIN (probability of informed trading) decreases; institutional ownership declines

**Cross-sectional heterogeneity:**
Effects amplified for:
- Firms with higher ex-ante uncertainty (earnings volatility, return volatility)
- Growth firms (high market-to-book)
- Firms with lower analyst coverage
- Smaller firms
- Firms with more volatile cash flows

## Mechanisms Identified

> **Paper claim** — EDGAR reduces revelatory price efficiency (pre-announcement information incorporation) while improving forecasting efficiency (post-announcement incorporation). The decline in revelatory efficiency increases managerial uncertainty about firm prospects, triggering precautionary cash accumulation.

**Two types of price efficiency:**
1. **Revelatory efficiency:** Information incorporated into prices before public disclosure (through private information acquisition)
2. **Forecasting efficiency:** Information incorporated after public disclosure

**Precautionary savings channel:**
When stock prices contain less forward-looking private information (lower revelatory efficiency), managers face greater uncertainty about true firm value and future prospects. This uncertainty increases precautionary savings demand.

**Price informativeness and cash policy:**
Managers use stock prices to extract information from informed investors. When prices become less informative (fewer informed traders), managers become more uncertain and hold more cash as buffer.

Links: [[cash-holdings]], [[price-efficiency]], [[managerial-learning]], [[precautionary-savings]]

## Methods and Measures

**Cash holdings:**
Primary: (Cash + marketable securities) / Total assets
Alternative: Industry-adjusted cash, excess cash (deviation from predicted)

**Price efficiency measures:**
- **Revelatory efficiency:** Coefficient from regressing pre-announcement returns [-60,-2] on earnings surprise (Future ERC)
- **Forecasting efficiency:** Coefficient from regressing post-announcement returns [0,+60] on earnings surprise (ERC)
- **Price jump ratio:** CAR[0,+2] / (CAR[-60,-2] + CAR[0,+2])

**Information asymmetry proxies:**
- PIN (Probability of Informed Trading) - Easley et al. (1996)
- Institutional ownership percentage
- Analyst following (number of analysts)
- Bid-ask spreads

**Value of cash (Faulkender and Wang 2006):**
Excess return_{i,t} = β₀ + β₁ ΔCash_{i,t} + β₂ ΔCash_{i,t} × Characteristics + controls

**Stack-cohort approach:**
Creates 10 separate cohorts, one for each EDGAR phase-in group. Each cohort includes 3 years before and after treatment. Stacking increases power and allows firm fixed effects.

Links: [[cash-policy]], [[price-informativeness-measurement]], [[managerial-information-use]]

## Concepts Engaged

**Revelatory vs. forecasting price efficiency:**
Key distinction from Ball and Brown (1968) and subsequent literature. Prices can be efficient at incorporating disclosed information while simultaneously containing less private information about undisclosed fundamentals.

**Precautionary cash holdings:**
Firms hold cash as buffer against future shocks when external financing is costly (Opler et al. 1999). Motive strengthens when uncertainty about firm prospects increases.

**Managerial learning from prices:**
Managers extract information from stock prices to guide corporate decisions (Dow and Gorton 1997; Chen et al. 2007). Less informative prices reduce managerial learning.

**Informed trading and price discovery:**
Sophisticated investors acquire private information and trade on it, incorporating their information into prices. EDGAR crowds out this informed trading by making public information more accessible.

Links: [[corporate-finance]], [[price-discovery]], [[information-economics]]

## Connection to Debates

> **Paper claim** — The study reveals an unintended consequence of disclosure technology: while EDGAR democratizes information access and improves responsiveness to public news, it crowds out private information acquisition, making prices less forward-looking and increasing corporate cash hoarding.

**Paradoxical finding:**
Contradicts predictions that better disclosure reduces precautionary savings by decreasing information asymmetry. Shows disclosure technology can increase rather than decrease managerial uncertainty by changing nature of information in prices.

**Related evidence:**
- Consistent with McClure et al. (2025) on reduced price informativeness globally
- Complements Bird et al. (2021) on reduced managerial learning from prices
- Contrasts with Lai et al. (2024) on reduced cost of capital—different aspects of information environment affected differently
- Aligns with Ni et al. (2021) on increased crash risk through liquidity channel

**Policy implications:**
Regulators should consider that disclosure technology affects not just information availability but also information production incentives. Crowding out informed trading has real corporate policy consequences beyond capital market effects.

Links: [[disclosure-regulation]], [[unintended-consequences]], [[information-production]]

## Theoretical / Empirical Significance

**Novel contributions:**
1. First evidence that disclosure technology can increase corporate cash holdings through reduced price informativeness
2. Distinguishes revelatory from forecasting efficiency, showing EDGAR affects them differently
3. Documents real corporate policy consequences of changes in informed trading
4. Challenges conventional wisdom that more disclosure always reduces uncertainty

**Measurement innovation:**
- Separates pre- and post-announcement returns to isolate revelatory vs. forecasting efficiency
- Uses stack-cohort approach for cleaner identification with staggered treatment
- Employs multiple information asymmetry proxies to triangulate mechanism

**Economic magnitude:**
12.6% increase in cash holdings substantial. For median firm with $500 million assets and 10% cash ratio, represents $6.3 million additional cash. Aggregated across all firms, implies billions in capital locked in cash rather than invested.

## Notes and Caveats

**Limitations:**
1. **Short sample period:** 1990-1998 window limited by data availability and desire to avoid tech bubble
2. **Mechanism inference:** Cannot directly observe managerial beliefs or uncertainty—must infer from behavior
3. **Competing explanations:** Other factors changing in mid-1990s could affect cash holdings
4. **External validity:** Pre-internet era results may differ from current environment with multiple information sources
5. **Cash as residual:** Firms may hold cash for many reasons; difficult to isolate precautionary motive

**Alternative explanations considered and rejected:**
- **Liquidity increase:** Would predict decreased not increased cash (more liquid stocks easier to issue equity)
- **Cost of capital decrease:** Lower cost of capital typically associated with lower not higher cash
- **Agency problems:** Would predict cash increase for all firms, not concentrated in high-uncertainty firms
- **Financial constraints:** Cross-sectional results inconsistent with financial constraints story

**Identification challenges:**
- Parallel trends assumption crucial—tested with dynamic specifications showing no pre-trends
- Stack-cohort approach addresses concerns about negative weighting in staggered DiD (Goodman-Bacon 2021)
- Requires assumption that EDGAR timing exogenous conditional on controls
- Cannot rule out all omitted variables, though fixed effects control for time-invariant confounders

**Sample construction:**
- Requires Compustat data (excludes private firms)
- Requires CRSP data for price efficiency measures (biases toward larger, more liquid firms)
- Requires analyst data for some tests (further limits sample)
- Final sample 20,853 firm-years from initial ~40,000 due to data requirements

**Robustness:**
- Alternative cash measures (industry-adjusted, excess cash)
- Different control variables
- Subsample analyses (excluding financial crisis periods, tech firms, small firms)
- Alternative price efficiency measures
- Placebo tests with random treatment assignment
