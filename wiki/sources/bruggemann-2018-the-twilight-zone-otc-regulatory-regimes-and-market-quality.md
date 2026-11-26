---
title: "The Twilight Zone: OTC Regulatory Regimes and Market Quality"
type: source
authors: ["Brüggemann, Ulf", "Kaul, Aditya", "Leuz, Christian", "Werner, Ingrid M."]
year: 2018
slug: bruggemann-2018-the-twilight-zone-otc-regulatory-regimes-and-market-quality
tags: ["OTC markets", "regulatory regimes", "market quality", "disclosure requirements", "liquidity", "crash risk", "SEC regulation", "state securities laws", "securities manuals"]
raw_markdown: "[[raw_markdown/papers/bruggemann-2018-the-twilight-zone-otc-regulatory-regimes-and-market-quality]]"
status: canonical
---

# The Twilight Zone: OTC Regulatory Regimes and Market Quality (2018)

> **Paper claim** — The U.S. OTC market comprises multiple regulatory and disclosure regimes (federal, state, and venue-based), and market quality increases monotonically with stricter regulatory requirements, revealing a fundamental trade-off between reducing compliance burdens for small firms and protecting investors.

Raw markdown: [[raw_markdown/papers/bruggemann-2018-the-twilight-zone-otc-regulatory-regimes-and-market-quality]]

## Research Question

How do different regulatory and disclosure regimes in the U.S. over-the-counter (OTC) market affect market quality? The paper examines whether stricter disclosure requirements and regulatory oversight improve liquidity and reduce crash risk, revealing trade-offs regulators face between supporting small firms and protecting investors.

## Model / Experimental Design

The study analyzes 10,294 domestic firms trading in U.S. OTC markets from 2001-2010 using comprehensive venue and regulatory data:

- **Sample**: All domestic firms trading on Bulletin Board (BB), Pink Sheets (PS), or Grey Market (GM), matched with NASDAQ venue history and OTC Markets Group proprietary data
- **Market quality proxies**: (1) Liquidity proxy from principal factor analysis of zero-return days and share turnover; (2) Crash risk proxy from principal factor analysis of negative return skewness and binary crash indicator (cumulative log return below -95%)
- **Regulatory dimensions**: Trading venue (BB/PS/GM), SEC filing status, securities manual inclusion (Mergent/S&P), state securities laws (merit review scores), Pink Sheets information tiers
- **Identification strategies**: Cross-sectional regressions with firm/industry fixed effects, propensity score matching, venue transition analysis, ticker suffix changes (E-ticker for BB delinquency), differential regulatory oversight for financial vs. non-financial firms

## Main Results

**Venue hierarchy and market quality:**
- Market liquidity and crash risk change **monotonically** across venues as regulatory strictness increases: Grey Market (worst) < Pink Sheets < Bulletin Board < Traditional Exchanges (best)
- Liquidity increases significantly when firms move to stricter venues; declines when moving to less regulated venues
- Results robust to firm fixed effects and venue transition event studies

**SEC filing requirements:**
- OTC firms filing 10-Ks and 10-Qs with SEC have **higher liquidity** (coefficient 0.042-0.061, 6-10% of liquidity standard deviation) and **lower crash risk** (coefficient -0.039 to -0.071, 14% of crash risk standard deviation)
- E-ticker analysis (BB delinquency flag): liquidity drops immediately when "E" suffix added; effect larger for firms forced off BB vs. those returning to compliance
- Results persist with firm fixed effects and propensity score matching

**Securities manual inclusion:**
- Firms in Mergent's Manual or S&P Corporation Records exhibit **higher liquidity** (coefficient 0.044-0.111) in all specifications
- **Lower crash risk** (coefficient -0.023 to -0.051) with industry fixed effects, but becomes insignificant with firm fixed effects (suggesting potential selection effects)
- Manual effects smaller or absent for SEC registrants, consistent with incremental disclosure benefits

**State securities laws:**
- Firms in states with tougher merit reviews have **higher liquidity** (statistically and economically significant)
- Effect **stronger in states without manual exemption** (where merit review cannot be substituted by manual publication)
- **No significant effect on crash risk** across merit review strictness
- Results robust to firm fixed effects exploiting headquarters relocations

**Pink Sheets information tiers (2007-2010):**
- Market liquidity increases monotonically from Pink No Information < Pink Limited < Pink Current Information
- Crash risk decreases monotonically across tiers
- Caveat Emptor label (fraud concerns) associated with lower liquidity and higher crash risk
- Effects present only for non-financial firms (financial firms have separate regulatory oversight), tightening identification
- Difference-in-differences around four regulatory changes: market quality in Pink Sheets **caught up** with Bulletin Board post-reforms

## Mechanisms Identified

> **Paper claim** — Stricter disclosure requirements reduce information asymmetry and adverse selection, improving liquidity; they also reduce opacity about fundamentals and strengthen short-sale constraints, lowering crash risk through two channels: preventing bad news accumulation and limiting price inflation by optimistic traders.

**Liquidity channel**: Limited disclosure exacerbates information asymmetry between insiders and outsiders, impairing liquidity (Copeland and Galai 1983; Kyle 1985; Diamond and Verrecchia 1991). Stricter regimes provide more information, reducing adverse selection.

**Crash risk channels**:
1. **Opacity and bad news accumulation**: Information asymmetry coupled with opacity allows bad news to accumulate; revelation leads to crashes (Jin and Myers 2006; Hutton et al. 2009)
2. **Short-sale constraints interaction**: Limited disclosure makes opinions diverge; illiquidity makes short-selling difficult, allowing optimistic traders to inflate prices before crashes (Miller 1977; Hong and Stein 2003)

Links: [[information-asymmetry]], [[adverse-selection]], [[short-sale-constraints]], [[crash-risk]]

## Methods and Measures

**Data sources:**
- NASDAQ proprietary venue history (2001-2010): all OTC and NASDAQ SCM securities
- OTC Markets Group: PS venue history (2003-2010), PS tier history (2007-2010)
- Direct EDGAR: 10-K and 10-Q filing histories, state of headquarters/incorporation
- Mergent's Manuals (2001-2010) and S&P Corporation Records (2003-2010)
- State securities law data: merit review scores (0-3 scale) from three sources averaged

**Market quality construction:**
- Liquidity proxy: principal factor from (1) proportion of zero-return days and (2) share turnover
- Crash risk proxy: principal factor from (1) negative return skewness and (2) binary crash indicator (cumulative log return < -95%)
- Both measured at firm-month level with controls for market value, return volatility, price levels

**Identification approaches:**
- Firm and industry fixed effects regressions
- Propensity score matching (caliper 0.0001, matched on size, volatility, industry, state, half-year)
- Event studies around venue transitions (6 months before/after)
- E-ticker analysis (BB delinquency flag) for within-BB variation
- Differential regulation tests (financial vs. non-financial firms)
- Headquarters relocation analysis for state law effects

Links: [[market-liquidity-measures]], [[crash-risk-measures]], [[propensity-score-matching]]

## Concepts Engaged

- **OTC markets**: Over-the-counter trading venues with less stringent requirements than traditional exchanges
- **Regulatory regimes**: Multilayered system including federal (SEC), state (blue sky laws), and venue-based rules
- **Market quality**: Liquidity and crash risk as key dimensions of market integrity and investor protection
- **Disclosure requirements**: Mandatory vs. voluntary information provision across different regulatory layers
- **Merit review**: State-level substantive review of securities offerings (vs. federal disclosure doctrine)
- **Manual exemption**: State exemption from registration for firms listed in nationally recognized securities manuals
- **Twilight zone**: OTC market characterized by multiple overlapping regulatory regimes, not simply "dark" or unregulated

Links: [[OTC-markets]], [[regulatory-regimes]], [[disclosure-regulation]], [[state-securities-laws]], [[market-quality]]

## Connection to Debates

> **Paper claim** — The study demonstrates a fundamental regulatory trade-off: lowering disclosure requirements reduces compliance costs for small firms but significantly reduces market quality (lower liquidity, higher crash risk), informing debates about optimal regulation for small and emerging companies.

**Small firm regulation debate**: Directly addresses trade-offs in JOBS Act (2012) which expanded SEC registration exemptions. Shows that reduced regulatory burdens come at measurable market quality costs.

**Dark firms misconception**: Challenges characterization of non-SEC-filing OTC firms as simply "dark"—they face state securities laws, venue rules, and potentially manual disclosure requirements. The market is a "twilight zone" with gradations of disclosure.

**International applicability**: Findings for opaque U.S. OTC market relevant to countries' regulatory regimes for small and young firms, extending international literature on legal institutions and investor protection (La Porta et al. 1997, 1998).

**Venue-based regulation**: Provides novel evidence that private venue operators (OTC Markets Group) can implement disclosure tiers that meaningfully affect market quality, complementing government regulation.

Links: [[small-firm-regulation-debate]], [[disclosure-policy-debate]], [[securities-regulation-debate]]

## Theoretical / Empirical Significance

**Theoretical contributions:**
- Demonstrates regulatory trade-off between supporting small firms and protecting investors with clean empirical measures
- Shows that multiple regulatory layers (federal, state, venue) can coexist and each independently affect market quality
- Extends theory on information asymmetry and market quality to setting with heterogeneous disclosure regimes

**Empirical contributions:**
- First comprehensive characterization of U.S. OTC market structure and regulatory regimes
- Novel dataset linking venue history, SEC filing status, state laws, and manual inclusion
- Multiple identification strategies (fixed effects, PSM, event studies, E-ticker, differential regulation) strengthen causal inference
- Documents that venue-based disclosure tiers (Pink Sheets 2007 reforms) meaningfully improved market quality

**Policy implications:**
- Lowering regulatory requirements (as in JOBS Act) has measurable costs in market quality
- Securities manual disclosure can partially substitute for SEC filing requirements
- State securities laws have real effects despite being less visible than federal regulation
- Private venue operators can implement credible disclosure regimes

## Notes and Caveats

**Sample characteristics:**
- OTC market primarily micro-cap stocks (average $50M market value, median share price $0.97)
- 17% are "fallen angels" (delisted from exchanges); 29% are new entrants without prior exchange listing
- Very few (7%) eventually "trade up" to exchanges—OTC not a breeding ground for new growth firms
- Five-year survival rate 52-72%; median firm quoted for almost 9 years

**Limitations:**
- **Selection issues**: Firm choices (manual inclusion, voluntary SEC filing) raise endogeneity concerns despite multiple identification approaches
- **External validity**: Results specific to U.S. institutional setting; unique features (state laws, manual system) may not generalize
- **Causal identification**: Despite extensive robustness tests, cannot fully rule out selection on unobservables
- **Manual inclusion**: Effects on crash risk not robust to firm fixed effects, suggesting selection may drive some results

**Data constraints:**
- State registration filings not publicly available (unlike SEC filings), limiting understanding of merit review mechanism
- PS venue and tier history covers shorter period (2003-2010, 2007-2010) than full sample
- Cannot directly observe all firm choices regarding regulatory regime selection

**Unresolved questions:**
- Optimal level of disclosure requirements balancing costs and benefits for small firms
- Why so few OTC firms eventually trade up to exchanges (what determines graduation)?
- Long-term effects of Pink Sheets reforms on firm entry, survival, and capital raising
- Interaction effects between different regulatory layers (federal, state, venue)
- Whether findings apply to other countries' junior markets or alternative trading systems

