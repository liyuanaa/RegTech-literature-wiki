---
title: "Too Much to Learn: The Unintended Consequences of RegTech Development on Mergers and Acquisitions"
type: source
authors:
  - Gu, Ming
  - Li, Dongxu
  - Ni, Xiaoran
year: 2022
slug: gu-2022-too-much-to-learn-the-un-intended-consequences-of-regtech-development-on-mergers-and-acquisitions
tags:
  - EDGAR
  - mergers and acquisitions
  - managerial learning
  - informed trading
  - acquisition decisions
  - difference-in-differences
raw_markdown: "[[raw_markdown/papers/gu-2022-too-much-to-learn-the-un-intended-consequences-of-regtech-development-on-mergers-and-acquisitions]]"
status: canonical
---

## Research Question

How does RegTech development (specifically EDGAR implementation) affect firm acquisitiveness and M&A decisions? Does improved public information availability unintentionally reduce corporate acquisition activity?

## Model/Design

- **Natural experiment**: Staggered EDGAR implementation 1993-1996 across 10 phase-in groups
- **Method**: Difference-in-differences with firm and year-quarter fixed effects; stack-cohort approach for robustness
- **Sample**: 35,915 firm-year-quarter observations from 1990Q2-1999Q2
- **Treatment**: Mandatory electronic filing through EDGAR
- **Outcome variables**: Acquisition probability (indicator for M&A announcement), acquirer announcement returns, deal characteristics

## Main Results

EDGAR implementation **reduces corporate acquisitiveness**:
- Acquisition probability decreased by **2.5 percentage points** (statistically significant, p<0.01)
- Represents **21.6% reduction** relative to baseline acquisition rate of 11.6%
- Effect robust to stack-cohort DiD addressing staggered treatment concerns

**Announcement returns decline**:
- Acquirer 3-day cumulative abnormal returns (CAR) become **more negative** post-EDGAR
- Coefficient: **-0.011** (t-statistic = -2.304, p<0.05)
- Suggests deals completed post-EDGAR are **lower quality** on average

**Cross-sectional heterogeneity**:
- Effect **more pronounced for growth firms** (high market-to-book) than value firms
- **Solo-bidder deals** more affected than multiple-bidder competitions
- **Stock-financed acquisitions** decline more than cash deals
- Greater reduction for deals requiring **more managerial discretion** and information

## Mechanisms

**Dampened managerial learning channel** drives the reduction:

1. **EDGAR crowds out informed trading**:
   - Institutional ownership **decreases significantly** post-EDGAR
   - PIN (probability of informed trading) **declines**, especially for growth firms
   - Stock prices contain **less private information** useful for M&A decisions

2. **Managers learn less from prices**:
   - Acquisition decisions require private information about synergies and target value
   - When prices contain less informed trading, managers extract **less decision guidance**
   - Growth firms particularly affected (rely more on price signals for uncertain opportunities)

3. **Higher information costs for discretionary deals**:
   - Solo-bidder deals require more **unilateral judgment** (no market validation from competition)
   - Stock deals require accurate **relative valuation** (which prices inform less post-EDGAR)
   - Both types decline more post-EDGAR

Evidence for mechanism:
- Effect **strongest when informed trading declines most** (growth firms, low institutional ownership firms)
- No effect on **routine investment**—only discretionary M&A affected
- Reduction concentrated in deals where **managerial learning matters most**

**Not driven by**:
- Changes in target availability or deal competition (number of targets unchanged)
- Financing constraints (no evidence of liquidity or capital access problems)
- General deterrence from transparency (would affect all deals equally)

## Methods/Measures

**Empirical approach**: 
- Baseline: Firm-quarter panel DiD with staggered treatment
- Robustness: Stack-cohort approach stacking each cohort with never-treated firms
- Controls: Firm size, profitability, leverage, cash holdings, Tobin's Q, past stock returns

**Key variables**:
- **Acquisition probability**: Indicator equal to 1 if firm announces M&A in quarter
- **Acquirer CAR**: 3-day cumulative abnormal return around announcement
- **Deal characteristics**: Payment method (stock/cash/mixed), bidder competition (solo/multiple)
- **Informed trading**: Institutional ownership, PIN, bid-ask spread
- **Growth status**: Market-to-book ratio terciles

**Data sources**:
- SDC Platinum for M&A deals
- CRSP/Compustat for firm characteristics
- Thomson Reuters 13F for institutional ownership
- TAQ for PIN calculation

## Concepts

- [[Managerial Learning from Stock Prices]]: managers' use of price signals to guide acquisition and investment decisions
- [[Informed Trading]]: trading based on private information not reflected in public disclosures
- [[Acquisitiveness]]: firm's propensity to pursue mergers and acquisitions
- [[Probability of Informed Trading (PIN)]]: measure of fraction of trades driven by private information
- [[Solo-Bidder Deals]]: acquisitions with single bidder (require more managerial discretion than competitive auctions)
- [[EDGAR Implementation]]: SEC's electronic filing system (1993-1996 rollout)

## Debates

This paper contributes to debates on **real effects of disclosure regulation**:
- Documents **unintended negative consequence** of RegTech—reduced M&A activity
- Contrasts with positive effects on routine investment (Goldstein et al. 2023)
  - Resolution: Different decision types—discretionary M&A vs. routine capex have different information needs
- Shows **costs of crowding out informed trading** extend beyond investment to corporate strategy

Advances debate on **managerial learning from prices**:
- Provides direct evidence that M&A decisions **respond to price informativeness**
- Shows learning channel is **economically meaningful**—affects major strategic choices
- Supports theories (e.g., Chen, Goldstein, Jiang 2007) that managers learn from prices

Relates to **M&A efficiency literature**:
- Lower announcement returns suggest **worse deal selection** post-EDGAR
- Implies informed prices help managers **avoid bad acquisitions**
- Suggests crowding out informed trading has **welfare costs** through misallocation

## Significance

**Key contribution**: First evidence linking RegTech to **reduced M&A activity** through dampened managerial learning

Advances understanding of:
- **Channels linking disclosure to corporate decisions**—learning from prices matters for strategic choices
- **Heterogeneity in RegTech effects**—harms discretionary decisions requiring price guidance
- **Costs of crowding out informed trading**—extends beyond investment to M&A
- **Information needs for different decisions**—M&A more sensitive to price informativeness than routine investment

Policy implications:
- Regulators should consider **managerial learning channel** when designing disclosure rules
- Trade-off: transparency benefits vs. crowding out of decision-useful price information
- Suggests **differentiated disclosure** may be optimal—less stringent for growth firms relying on price signals
- Potential for **unintended consequences** in corporate strategy beyond intended disclosure benefits

## Caveats

- **Sample period**: 1990s M&A environment differs from current context (hostile takeovers, megadeals more common today)
- **Mechanism identification**: Cannot perfectly separate managerial learning from other channels (e.g., target information changes)
- **Selection concerns**: Observed deals may differ in quality post-EDGAR even if learning unchanged
- **External validity**: Results specific to U.S. regulatory context and EDGAR design
- **Long-run effects**: Unknown whether acquisition rates recover as firms adapt to new information environment
- **Welfare implications**: Lower M&A could be efficient (fewer bad deals) or inefficient (forgone synergies)—net welfare unclear
- Cannot directly observe **managerial beliefs** or **information extracted from prices** (relies on proxies)
