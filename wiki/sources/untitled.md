---
title: "Financial RegTech and Informational Efficiency of China's Capital Market"
type: source
authors:
  - Zhang, Xuebin
  - Jiang, Xianling
  - Xu, Yujie
  - Du, Kunlun
year: 2025
slug: untitled
tags:
  - RegTech
  - stock-price-synchronicity
  - China
  - financial-supervision
  - information-efficiency
  - local-regulation
raw_markdown: "[[raw_markdown/papers/untitled]]"
status: canonical
---

## Research Question

Does the technologization of financial regulation (RegTech) improve capital market information efficiency in China? This paper examines whether local financial supervision authorities' adoption of big data monitoring platforms reduces stock price synchronicity, thereby enhancing the incorporation of firm-specific information into prices.

The study focuses on China's "central leadership with central-local coordination" regulatory framework, asking whether local financial supervision RegTech can effectively complement central securities regulation.

## Model/Design

The empirical strategy exploits the staggered rollout of financial risk big data monitoring and early warning platforms across Chinese provinces and major cities from 2017 to 2022. These platforms represent local financial supervision authorities' adoption of RegTech systems.

**Key institutional detail:**
China's financial supervision combines central authorities (National Financial Regulatory Administration, CSRC) with local financial supervision bureaus. Local platforms use big data, AI, and cloud computing to monitor enterprise risks, with information sharing mechanisms enabling coordination with central securities regulators.

**Identification approach:**
- Multi-period difference-in-differences comparing firms in regions that established platforms (treatment) vs. those that did not (control)
- 25 provinces/cities implemented platforms by 2022
- Sample: Chinese A-share listed firms, 2009-2022

**Dependent variable:**
Stock price synchronicity measured as log[R²/(1-R²)] from market model regressions, where higher values indicate less firm-specific information in prices.

## Main Results

**Primary findings:**
- RegTech adoption significantly reduces stock price synchronicity
- Effect emerges starting in year of platform launch and persists
- Results robust to parallel trends tests, placebo tests, PSM-DID, and CSDID estimator

**Cross-sectional heterogeneity:**
Effects stronger for:
- Firms in cities with stronger digital economy policy support
- Firms with higher degrees of digital transformation
- Private firms (vs. state-owned enterprises)

**No effects in:**
- Cities with weak digital economy development
- Firms with low digitalization
- State-owned enterprises (already under tight supervision)

## Mechanisms Identified

**1. Information effect:**
RegTech improves firm information disclosure quality, reducing information asymmetry between firms and investors.

Evidence:
- Positive interaction effects with poor ex-ante information quality measures:
  - Lower KV index (information opacity)
  - Lower company disclosure ratings
  - Non-Big-4 auditors
  - Higher earnings aggressiveness
- Suggests RegTech pushes low-quality disclosers to improve

**2. Governance effect:**
RegTech enhances corporate governance quality through external monitoring pressure, constraining managerial opportunism.

Evidence:
- Positive interaction effects with weak governance proxies:
  - Higher operating expense ratios (agency costs)
  - Higher management expense ratios
  - Lower analyst coverage (weak external monitoring)
  - Lower media coverage
- Suggests RegTech substitutes for weak governance

**Combined interpretation:**
RegTech simultaneously improves information transparency and governance, both channels reducing information asymmetry and thereby lowering stock price synchronicity.

## Methods and Measures

**Stock Price Synchronicity:**
- Primary: SYN_Mdos using market value-weighted returns
- Robustness: Five alternative measures using different weighting schemes (equal-weighted, total market cap, etc.)
- Calculated from weekly returns regressed on market and industry indices

**RegTech Measure:**
- Binary indicator (did) = 1 if province/city established big data monitoring platform in that year, 0 otherwise
- Hand-collected from local financial bureau websites and government announcements

**Information Quality Proxies:**
- KV index (price-volume relationship)
- Company opacity rating
- Auditor quality (Big-4 vs. non-Big-4)
- Earnings aggressiveness

**Governance Quality Proxies:**
- Operating expense ratio
- Management expense ratio
- Analyst coverage
- Media coverage

**Empirical Specifications:**
- Baseline multi-period DID with city, year, and industry fixed effects
- Event study with leads and lags
- Callaway and Sant'Anna (2021) CSDID estimator for heterogeneous treatment effects
- PSM-DID addressing selection concerns
- Triple-difference exploiting firm-level heterogeneity

**Controls:**
Extensive firm, governance, market, and city-level controls including size, leverage, profitability, growth, institutional ownership, board characteristics, stock returns, turnover, and city GDP.

**Data Sources:**
- Stock returns from CSMAR
- Financial data from CSMAR
- RegTech platform information from government websites
- Digital economy policy data from CNRDS
- Sample: 29,576 firm-year observations

## Concepts Engaged

- **Stock price synchronicity**: Degree to which stock returns move together with market/industry; inverse measure of firm-specific information in prices
- **RegTech (Regulatory Technology)**: Technology-driven regulatory compliance and supervision, including big data analytics, AI, and automated monitoring
- **Central-local regulatory coordination**: China's framework combining central authorities with local implementation
- **Information asymmetry**: Gap between information available to insiders vs. outside investors
- **Digital economy development**: Regional variation in digital infrastructure and technology adoption affecting RegTech effectiveness

## Connection to Debates

**RegTech effectiveness:**
Provides evidence that RegTech can effectively enhance supervision in emerging markets, contributing to debates on technology-enabled regulation in contexts with different institutional environments than developed markets.

**Central-local coordination:**
Demonstrates that local financial supervision can complement rather than conflict with central securities regulation, relevant for debates on optimal regulatory architecture in large countries.

**Stock price synchronicity determinants:**
Adds to literature identifying factors affecting information efficiency. Shows regulatory technology affects market-level outcomes beyond firm-specific impacts.

**Digital divide in regulation:**
Heterogeneity results suggest RegTech benefits depend on digital infrastructure and firm capabilities, raising equity concerns about uneven regulatory effectiveness.

## Theoretical/Empirical Significance

**Theoretical Contributions:**
- Extends RegTech literature to local/regional supervision context
- Provides framework for understanding how technology affects information environment and governance simultaneously
- Bridges regulatory technology and capital market efficiency literatures

**Empirical Contributions:**
- First large-sample evidence on local financial supervision RegTech in China
- Novel measurement of RegTech through platform establishment dates
- Comprehensive mechanism analysis distinguishing information from governance channels
- Demonstrates central-local regulatory coordination effects

**Policy Implications:**
- Supports investment in RegTech infrastructure at local levels
- Suggests need for digital economy development to enable RegTech effectiveness
- Highlights importance of coordination mechanisms between local and central regulators
- Implies RegTech may reduce but not eliminate need for firm-level digital transformation

## Notes and Caveats

- **China-specific context**: Results reflect Chinese institutional environment (state ownership, regulatory structure, enforcement practices); generalizability uncertain

- **RegTech measurement**: Binary platform establishment indicator; doesn't capture variation in platform sophistication, actual usage, or enforcement intensity

- **Short time window**: 2017-2022 with staggered rollout; long-run effects beyond sample period unknown

- **Mechanism identification**: Information and governance effects likely operate simultaneously; empirical tests provide suggestive evidence but can't definitively isolate relative contributions

- **Selection concerns**: Even with predetermined rollout schedule, platform adoption timing may correlate with unobservables; PSM helps but doesn't fully resolve

- **Spillover effects**: Doesn't examine whether RegTech in one region affects firms in other regions through competitive pressure or investor reallocation

- **Partial equilibrium**: Analyzes effect on synchronicity holding firm listing decisions fixed; doesn't examine whether RegTech affects IPO market or delisting

- **Alternative outcomes**: Focuses on synchronicity; doesn't analyze effects on other dimensions of information efficiency (e.g., price discovery speed, bid-ask spreads)

- **Concurrent reforms**: China implemented multiple regulatory reforms during period; difficult to perfectly isolate RegTech effects despite extensive controls

- **Platform heterogeneity**: Local platforms vary in features and capabilities; paper treats as homogeneous treatment
