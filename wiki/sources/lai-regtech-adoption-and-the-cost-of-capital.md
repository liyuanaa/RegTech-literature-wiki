---
title: "RegTech Adoption and the Cost of Capital"
type: source
authors:
  - Lai, Sandy
  - Lin, Chen
  - Ma, Xiaorong
year: 2024
slug: lai-regtech-adoption-and-the-cost-of-capital
tags:
  - EDGAR
  - cost-of-capital
  - liquidity
  - information-asymmetry
  - disclosure-technology
raw_markdown: "[[raw_markdown/papers/lai-regtech-adoption-and-the-cost-of-capital]]"
status: canonical
---

# RegTech Adoption and the Cost of Capital (2024)

> **Paper claim** — EDGAR implementation reduced firms' annual cost of equity capital by 39.5 basis points (6.95% of standard deviation) through improved liquidity, reduced risk-taking, and enhanced corporate governance.

Raw markdown: [[raw_markdown/papers/lai-regtech-adoption-and-the-cost-of-capital]]

## Research Question

How does the adoption of regulatory technology affect firms' cost of equity capital? Specifically, what is the causal effect of EDGAR implementation on the cost of equity, and through which channels does this effect operate?

## Model / Experimental Design

Difference-in-differences design with staggered EDGAR implementation (1993-1996). Sample includes 1,414 matched firm pairs and 15,500 firm-quarter observations from Q2 1992 to Q2 1997.

Main specification:
ICC_{i,t} = α + β EDGAR_{i,t} + γ Controls_{i,t} + Firm FE + Quarter FE + ε_{i,t}

Where ICC is implied cost of capital averaged across four models (Gebhardt et al. 2001; Claus and Thomas 2001; Ohlson and Juettner-Nauroth 2005; Easton 2004).

Propensity score matching used to construct treatment and control samples based on pre-treatment characteristics.

## Main Results

**Cost of equity effects:**
- EDGAR reduces ICC by 39.5 basis points annually (statistically significant at 1% level)
- Effect represents 6.95% of sample standard deviation
- Results robust to alternative ICC estimation methods and matching procedures
- Effect emerges within first year post-implementation and persists

**Channel evidence:**
- **Liquidity:** Amihud illiquidity measure declines by 5% (statistically significant)
- **Risk-taking:** Default probability (Merton distance-to-default) decreases by 0.08 percentage points
- **Corporate governance:** Earnings management (discretionary accruals) reduced

**Cross-sectional heterogeneity:**
Effects stronger for:
- Small firms (below median market cap)
- Low analyst coverage firms (below median number of analysts)
- Low institutional ownership firms
- Firms with higher ex-ante information asymmetry

## Mechanisms Identified

> **Paper claim** — EDGAR reduces cost of capital through three channels: (1) improved stock liquidity by reducing information acquisition costs, (2) reduced corporate risk-taking through enhanced monitoring, and (3) better corporate governance constraining earnings manipulation.

**Liquidity channel:**
Digital disclosure reduces information acquisition costs, increasing trading activity and reducing bid-ask spreads. Lower liquidity risk translates to lower required returns.

**Risk reduction channel:**
Enhanced monitoring by outside investors constrains managers' ability to undertake excessively risky projects, reducing firm default probability.

**Governance channel:**
Greater transparency makes earnings manipulation more detectable, improving financial reporting quality and reducing information risk premium.

Links: [[cost-of-capital]], [[liquidity]], [[corporate-governance]], [[information-risk]]

## Methods and Measures

**Implied cost of capital (ICC):**
Average of four ex-ante models estimating expected returns from analyst forecasts and stock prices:
1. Gebhardt, Lee, and Swaminathan (2001) - residual income model
2. Claus and Thomas (2001) - abnormal earnings growth
3. Ohlson and Juettner-Nauroth (2005) - abnormal earnings growth with adjustments  
4. Easton (2004) - PEG ratio approach

**Liquidity measures:**
- Amihud (2002) illiquidity: |return| / dollar volume
- Bid-ask spread
- Share turnover

**Risk measures:**
- Merton (1974) distance-to-default model
- Stock return volatility
- Leverage ratios

**Earnings quality:**
- Discretionary accruals (modified Jones model)
- Accrual quality (Dechow and Dichev 2002)

**Propensity score matching:**
Firms matched on size, book-to-market, leverage, ROA, analyst coverage, institutional ownership. 1-to-1 nearest neighbor matching with replacement within same industry and quarter.

Links: [[cost-of-capital-measurement]], [[propensity-score-matching]], [[liquidity-measurement]]

## Concepts Engaged

**Cost of equity capital:**
Expected return investors require to hold a firm's stock. Reflects compensation for systematic risk, liquidity risk, and information risk.

**Information asymmetry and cost of capital:**
When insiders have more information than outsiders, investors demand higher returns to compensate for adverse selection risk (Diamond and Verrecchia 1991; Easley and O'Hara 2004).

**RegTech as disclosure technology:**
EDGAR represents regulatory technology that reduces information processing costs through digitalization, centralization, and standardization of corporate disclosures.

**Ex-ante vs. ex-post cost of capital:**
ICC measures are forward-looking (ex-ante) based on analyst forecasts, contrasting with realized returns (ex-post) which include unexpected shocks.

Links: [[information-asymmetry]], [[regulatory-technology]], [[disclosure-economics]]

## Connection to Debates

> **Paper claim** — The study provides evidence that disclosure regulation can reduce firms' cost of capital, supporting the view that mandatory disclosure benefits firms by reducing information asymmetry, contrary to concerns about regulatory burden and compliance costs.

**Related evidence:**
- Consistent with liquidity benefits documented by prior EDGAR studies
- Complements Liu and Zhang (2024) on productivity effects
- Contrasts with Ni et al. (2021) on increased crash risk—suggests overall benefits outweigh costs
- Supports Diamond and Verrecchia (1991) theory linking disclosure to cost of capital

**Policy implications:**
Benefits of reduced cost of capital (39.5 bps annually) may justify EDGAR implementation costs. Effect concentrated among firms with highest information asymmetry suggests regulation particularly valuable for smaller, less-followed firms.

Links: [[disclosure-regulation]], [[regulatory-costs-and-benefits]], [[market-efficiency]]

## Theoretical / Empirical Significance

**Key contributions:**
1. First large-sample causal evidence linking disclosure technology to cost of capital using quasi-experimental design
2. Identifies three distinct channels (liquidity, risk, governance) through which effect operates
3. Shows benefits concentrated among information-disadvantaged firms
4. Uses multiple ICC measures to ensure robustness

**Measurement innovation:**
Combining four ICC models reduces measurement error inherent in any single model. PSM approach ensures treatment and control firms comparable on pre-treatment characteristics.

**Economic magnitude:**
39.5 basis point reduction substantial given typical cost of equity around 10-12%. For firm with $1 billion market cap, translates to ~$4 million annual savings in required returns.

## Notes and Caveats

**Limitations:**
1. **ICC measurement error:** Ex-ante measures may not perfectly capture true cost of capital; require analyst forecast data limiting sample
2. **Short window:** Sample ends Q2 1997 to avoid Asian financial crisis, limiting long-run effect assessment
3. **Generalizability:** Pre-internet era implementation may differ from current digital environment
4. **Mechanism identification:** Cannot fully isolate channels—governance improvements may drive both risk reduction and liquidity enhancement
5. **External validity:** Results may not generalize to countries with different institutional environments or disclosure regimes

**Sample construction choices:**
- Uses firm-quarter data for more precise timing of effects
- Requires analyst forecast data, potentially biasing sample toward larger, more-followed firms
- 1,414 matched pairs from initial sample of ~3,000 firms due to data requirements
- Matching reduces but doesn't eliminate all confounding factors

**Identification assumptions:**
- Parallel trends: treatment and control firms would have similar ICC trends absent EDGAR
- PSM assumes selection on observables—no unobserved confounders correlated with both EDGAR timing and ICC
- Stable unit treatment value assumption (SUTVA): no spillovers between treatment and control firms
- ICC models correctly measure expected returns

**Robustness checks conducted:**
- Alternative ICC models (each individually and subsets)
- Different matching procedures (caliper matching, kernel matching)
- Alternative control samples (all non-treated firms vs. matched sample)
- Excluding voluntary early adopters
- Dynamic specifications testing pre-trends and effect persistence
- Cross-sectional tests supporting channel interpretations
