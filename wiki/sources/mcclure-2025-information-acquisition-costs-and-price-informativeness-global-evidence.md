---
title: "Information Acquisition Costs and Price Informativeness: Global Evidence"
type: source
authors:
  - McClure, Charles G.
  - Shi, Shawn X.
  - Watts, Edward M.
year: 2025
slug: mcclure-2025-information-acquisition-costs-and-price-informativeness-global-evidence
tags:
  - EDGAR
  - CEDS
  - information-acquisition
  - price-informativeness
  - global-evidence
raw_markdown: "[[raw_markdown/papers/mcclure-2025-information-acquisition-costs-and-price-informativeness-global-evidence]]"
status: canonical
---

# Information Acquisition Costs and Price Informativeness: Global Evidence (2025)

> **Paper claim** — Reducing information acquisition costs through centralized electronic disclosure systems (CEDS) decreases private information acquisition and price informativeness, despite improving price efficiency.

Raw markdown: [[raw_markdown/papers/mcclure-2025-information-acquisition-costs-and-price-informativeness-global-evidence]]

## Research Question

How do global changes in information acquisition costs through disclosure technologies affect price informativeness? Specifically, does the adoption of centralized electronic disclosure systems (CEDS) enhance or reduce private information acquisition around earnings announcements?

## Model / Experimental Design

The study uses a difference-in-differences framework exploiting staggered CEDS implementation across 32 countries from 1992-2017. The identification strategy leverages variation in adoption timing, with Taiwan implementing first in 1995 and Singapore last in 2015. The main specification is:

y_{i,t} = α_i + α_t + β_1 Post_{i,t} + γX_{i,t} + ε_{i,t}

Where y_{i,t} is the price jump ratio (Weller 2018), Post_{i,t} indicates post-CEDS periods, X_{i,t} includes firm controls (size, asset growth, ROA, book-to-market, lagged NCSKEW, DTURN, SIGMA, RET) and country-level macroeconomic variables (GDP per capita, inflation, GDP growth).

## Main Results

**Primary findings:**
- CEDS adoption increases the price jump ratio by 0.040-0.048 (5.27-7.03 t-statistics), representing a 16% increase relative to sample mean (0.262)
- Future earnings response coefficient (FERC) decreases by -0.207 to -0.245 post-CEDS
- Abnormal stock price synchronicity in pre-earnings period increases by 0.008-0.010
- Earnings response coefficient (ERC) increases by 0.045-0.056 post-CEDS
- Abnormal volume during earnings increases by 0.023-0.066
- Abnormal volatility during earnings increases by 0.117-0.246

**Cross-sectional heterogeneity:**
Platform design matters significantly. Effects are stronger for:
- Higher quality platforms (coefficient difference p=0.080)
- Machine-readable documents (p=0.012)
- Industry search functions (p=0.026)
- Government-operated CEDS (p=0.014)

**Mechanism evidence:**
- Institutional ownership declines by -0.375 (t=-2.56)
- Bid-ask spreads narrow by -0.004 (t=-6.32)
- Path analysis shows liquidity explains 2.72% (ILLIQ) to 7.90% (TURNOVER) of crash risk effect

## Mechanisms Identified

> **Paper claim** — CEDS reduce price informativeness through two channels: (1) increased stock liquidity attracts transient investors focused on short-term performance, and (2) greater investor reliance on public disclosures increases market reactions to earnings news, both magnifying managers' incentives to withhold bad news.

The study identifies reduced informed trading as the key mechanism. CEDS lower information acquisition costs, crowding out sophisticated investors' private information production. This occurs because broader public disclosure access reduces the informational advantage from costly private signals.

Links: [[information-asymmetry]], [[price-discovery]], [[disclosure-technology]]

## Methods and Measures

**Price informativeness measures:**
- Price jump ratio: Ret[-1,2] / Ret[-21,2] (main measure)
- Future earnings response coefficient (FERC): pre-announcement returns regressed on earnings surprise
- Abnormal synchronicity: difference in R² between [T-21,T-1] and [T-252,T-64] periods

**Liquidity measures:**
- Amihud illiquidity measure (ILLIQ)
- Share turnover (TURNOVER)
- Bid-ask spreads

**Sample:**
- 32 countries, 23,354 unique firms, 239,971 firm-years (1992-2017)
- Excludes United States to focus on non-U.S. CEDS variations

**Econometric approach:**
- Difference-in-differences with staggered adoption
- Firm and year fixed effects
- Standard errors clustered by country-industry
- Propensity score matching for robustness
- Dynamic timing tests for parallel trends
- Path analysis for mediation effects

Links: [[difference-in-differences]], [[event-study]], [[price-efficiency]]

## Concepts Engaged

**Price informativeness vs. price efficiency:**
The study makes a critical distinction between price efficiency (how quickly prices reflect existing information) and price informativeness (the aggregate amount of private information in prices). CEDS improve efficiency but reduce informativeness.

**Information acquisition costs:**
Costs include awareness costs, integration costs, and processing costs. CEDS reduce all three by centralizing disclosures, providing free access, and enabling machine-readable formats.

**Crowding-out effect:**
Public information availability can crowd out private information acquisition when investors substitute cheaper public signals for costly private research.

Links: [[price-discovery]], [[market-microstructure]], [[information-economics]]

## Connection to Debates

> **Paper claim** — The study contributes to the debate on whether improving access to public information enhances or diminishes overall market quality, showing that the same technologies that improve price efficiency may simultaneously reduce price informativeness.

This creates a policy tradeoff: regulators promoting CEDS for retail investor access may inadvertently reduce the informational content of prices, which is critical for efficient capital and risk allocation.

The findings contrast with studies showing EDGAR benefits (e.g., Gao and Huang 2020 on individual investor information acquisition) but align with Bird et al. (2021) on reduced managerial learning from prices.

Links: [[regulatory-technology]], [[market-quality]], [[disclosure-regulation]]

## Theoretical / Empirical Significance

**Novel contributions:**
1. First comprehensive global study of CEDS effects on price informativeness (vs. single-country U.S. EDGAR studies)
2. Documents heterogeneous treatment effects based on platform design features
3. Provides direct evidence that disclosure technology impacts managerial decisions (voluntary disclosure reduction, lower investment-price sensitivity)

**External validity:**
The 32-country sample with varied institutional environments, implementation timing, and platform designs provides broader generalizability than U.S.-only studies.

**Policy implications:**
Regulators implementing CEDS face a tradeoff between democratizing information access and maintaining price informativeness. The study suggests platform design choices (machine readability, search functions, government operation) significantly influence outcomes.

## Notes and Caveats

**Limitations:**
1. Cannot observe historical CEDS features (only 2021 platform characteristics), introducing potential measurement error
2. Price informativeness is unobservable and must be proxied
3. Welfare implications unclear—cannot quantify whether benefits of broader access outweigh costs of reduced informativeness
4. External validity concerns: findings around earnings announcements may not generalize to overall price informativeness

**Data constraints:**
- Missing early platform features due to limited internet archival data
- Inability to identify voluntary early adopters in some countries
- Sample period ends 2017 to avoid confounding from other events

**Identification assumptions:**
- Parallel trends assumption supported by dynamic timing tests
- CEDS adoption timing largely exogenous (country-level characteristics weakly correlated except GDP per capita and EU membership)
- Exclusion restriction for IV analysis (mobile phone users affect fintech only through CEDS usage)
