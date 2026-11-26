---
title: "Information Centralization and Stock Price Crash Risk: Cross-Country Evidence"
type: source
authors:
  - Dong, Wenyi
  - Gao, Xin
  - Li, Donghui
  - Yang, Shijie
year: 2024
slug: dong-2024-information-centralization-and-stock-price-crash-risk-cross-country-evidence
tags:
  - information centralization
  - stock price crash risk
  - Transparency Directive
  - OAM
  - European Union
  - difference-in-differences
raw_markdown: "[[raw_markdown/papers/dong-2024-information-centralization-and-stock-price-crash-risk-cross-country-evidence]]"
status: canonical
---

## Research Question

How does information centralization through Officially Appointed Mechanisms (OAMs) affect stock price crash risk? Specifically, does the centralized dissemination of corporate information mandated by the EU Transparency Directive reduce information asymmetry and crash risk?

## Model/Design

- **Natural experiment**: Staggered implementation of OAM requirements across EU countries following Transparency Directive (TPD)
- **Method**: Difference-in-differences with firm and year fixed effects
- **Sample**: EU-listed firms from countries implementing TPD/OAM systems
- **Treatment**: Mandatory filing through centralized OAM platform (analogous to EDGAR in U.S.)
- **Outcome variable**: Stock price crash risk measured by negative coefficient of skewness (NCSKEW) and down-to-up volatility (DUVOL)

## Main Results

OAM implementation **significantly reduces stock price crash risk**:
- NCSKEW decreased by **0.089** (statistically significant, p<0.01)
- DUVOL decreased by **0.067** (p<0.01)
- Effects represent approximately **15-20% reduction** relative to pre-OAM mean crash risk

**Cross-sectional heterogeneity**:
- Stronger effects for firms with **higher information asymmetry** (smaller firms, lower analyst coverage)
- Greater reduction in **opaque institutional environments** (weaker investor protection, less developed capital markets)
- More pronounced for firms with **weaker corporate governance**

## Mechanisms

**Information transparency channel** drives crash risk reduction:
1. **Reduced information hoarding**: Centralized platforms make it harder for managers to withhold bad news
2. **Enhanced monitoring**: Easier access enables more effective investor and analyst scrutiny
3. **Lower information acquisition costs**: Centralized dissemination reduces search costs for investors

Evidence supporting mechanisms:
- **Analyst coverage increases** post-OAM implementation
- **Bid-ask spreads narrow**, indicating reduced information asymmetry
- **Trading volume increases**, suggesting more informed trading
- Effects stronger where **initial information asymmetry was higher**

## Methods/Measures

**Empirical approach**: Staggered DiD exploiting variation in OAM adoption timing across EU countries
- Country-level variation in TPD implementation dates (2004-2007 directive, 2007-2015 implementation)
- Firm fixed effects control for time-invariant firm characteristics
- Year fixed effects absorb common time trends

**Key variables**:
- **NCSKEW**: Negative conditional skewness of firm-specific weekly returns
- **DUVOL**: Log ratio of down-week to up-week return standard deviation
- **Information asymmetry**: Analyst coverage, firm size, bid-ask spread
- **OAM adoption**: Indicator for post-implementation period in each country

**Robustness**: Parallel trends tests, placebo tests, propensity score matching

## Concepts

- [[Stock Price Crash Risk]]: tendency for stock prices to experience sudden, extreme negative returns
- [[Information Centralization]]: consolidation of disclosure dissemination through single regulatory platform
- [[Officially Appointed Mechanisms (OAM)]]: EU-mandated centralized filing systems analogous to U.S. EDGAR
- [[Transparency Directive (TPD)]]: EU directive requiring standardized disclosure and centralized dissemination
- [[Information Asymmetry]]: differential information access between managers and outside investors

## Debates

This paper speaks to debates on **RegTech effectiveness across institutional contexts**:
- Provides **international evidence** complementing U.S.-focused EDGAR studies
- Shows crash risk reduction effect generalizes beyond U.S. setting
- Contrasts with mixed findings on EDGAR's crash risk effects in U.S. literature
  - Suggests institutional context matters: stronger effects in weaker governance environments
  - EU firms may have had **lower baseline transparency** than U.S. firms pre-reform

Relates to broader debate on **costs vs. benefits of mandatory disclosure**:
- Documents **benefit** through crash risk reduction (complements papers on liquidity, capital cost)
- Mechanism consistent with constraining managerial bad news hoarding

## Significance

**Key contribution**: First cross-country evidence on RegTech's crash risk effects using EU natural experiment

Advances understanding of:
- **External validity** of EDGAR findings—effects generalize internationally
- **Heterogeneous effects** across institutional environments—stronger where information problems more severe
- **Crash risk determinants**—centralized information infrastructure as crash risk mitigation tool

Policy implications:
- Supports mandatory centralized disclosure platforms for emerging markets
- Suggests greatest benefits where baseline transparency is low
- Demonstrates RegTech benefits extend beyond U.S. regulatory context

## Caveats

- **Selection concerns**: EU countries choosing earlier OAM adoption may differ systematically (partially addressed by country-level controls)
- **Concurrent reforms**: TPD included multiple provisions beyond OAM (hard to isolate pure centralization effect)
- **Short-run focus**: Long-term crash risk effects unknown
- **Generalizability**: Effects specific to EU regulatory environment and TPD design choices
- Cannot rule out **anticipation effects** if firms changed behavior before formal OAM launch
