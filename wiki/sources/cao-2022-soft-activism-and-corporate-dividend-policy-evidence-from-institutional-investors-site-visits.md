---
title: "Soft activism and corporate dividend policy: Evidence from institutional investors site visits"
type: source
authors: ["Cao, Jerry", "Wang, Hanyang", "Zhou, Sili"]
year: 2022
slug: cao-2022-soft-activism-and-corporate-dividend-policy-evidence-from-institutional-investors-site-visits
tags: ["corporate governance", "institutional investors", "dividend policy", "site visits", "China", "exit threat", "soft activism"]
raw_markdown: "[[raw_markdown/papers/cao-2022-soft-activism-and-corporate-dividend-policy-evidence-from-institutional-investors-site-visits]]"
status: canonical
---

# Soft activism and corporate dividend policy: Evidence from institutional investors site visits (2022)

> **Paper claim** — Institutional site visits as a form of soft activism, combined with exit threats, increase corporate cash dividend payout by disciplining management in weak institutional environments.

Raw markdown: [[raw_markdown/papers/cao-2022-soft-activism-and-corporate-dividend-policy-evidence-from-institutional-investors-site-visits]]

## Research Question

How do institutional site visits affect corporate dividend policy in China's weak institutional environment? Can soft activism through site visits, combined with exit threats, serve as an effective governance mechanism to increase cash dividends?

## Model / Experimental Design

The study uses Chinese institutional investors' site visit data from 2009-2016, manually collected from all publicly listed firms on Shanghai and Shenzhen Stock Exchanges. The authors employ:

- **Baseline specification**: Regress dividend payout (likelihood and ratio) on site visit intensity, controlling for firm characteristics
- **Propensity score matching (PSM)**: Match visited firms with non-visited firms on observable characteristics pre-visit
- **Difference-in-differences (DiD)**: Compare dividend changes between visited and matched non-visited firms around first visit year
- **Instrumental variable (IV)**: Use distance between firm and institutional visitor headquarters as instrument for site visit intensity

Key measurement:
- Site visit intensity: Log(1 + number of site visits per year)
- Dividend payout: (1) Dummy for cash dividend payment; (2) Dividend per share / Earnings per share

## Main Results

**Baseline findings:**
- Firms with institutional site visits increase cash dividend payout ratio by **1.4%** in subsequent year compared to non-visited firms
- One standard deviation increase in site visit intensity leads to **4.1%** increase in standard deviation of payout ratio
- Effects hold with firm fixed effects and propensity score matching

**Identification:**
- DiD estimates confirm treatment effect: visited firms increase dividends relative to matched controls
- IV regression using geographic distance validates causal relationship
- Parallel trends assumption satisfied in event study analysis

**Exit threat mechanism:**
- Visiting funds reduce holdings by significant amounts when visited firms pay lower dividends than peers
- Effect stronger when affiliated analysts (from brokerages receiving fund commissions) conduct visits
- Coordinated action among multiple visiting investors strengthens exit threat credibility

**Cross-sectional variation:**
- Effect more pronounced for visits by **state-owned institutions** (stronger bargaining power, longer investment horizons)
- Works in both SOEs and non-SOEs, though state-owned visitors have stronger governance impact
- Effect present across different ownership structures, confirming exit threat mechanism

## Mechanisms Identified

> **Paper claim** — Site visits increase dividends through the **exit threat channel**: institutional investors credibly threaten to sell shares if firms underpay dividends, which disciplines management given the informative nature of long-term investors' trading.

Three complementary mechanisms:

1. **Exit threat credibility**: Site visits signal long-term investor commitment, making exit threats more binding. Visiting funds actually reduce holdings when visited firms underpay dividends.

2. **Information acquisition**: Site visits allow investors to observe production processes, verify unofficial information, and reduce information asymmetry about firm fundamentals and managerial behavior.

3. **Coordinated action**: Site visits provide opportunity for multiple small blockholders to coordinate, overcoming free-rider problems and strengthening collective exit threat.

Links: [[exit-threat-mechanism]], [[soft-activism]]

## Methods and Measures

**Site visit data collection:**
- Hand-collected from Juchao Website (official disclosure platform) and CNRDS database
- CSRC requires public disclosure of site visit activities (unique to Chinese market)
- Sample: 2009-2016, all Shanghai and Shenzhen Stock Exchange listed firms
- Variables: visitor type, visit date, number of visitors, meeting transcripts

**Econometric methods:**
- Propensity score matching with one-to-one nearest neighbor (caliper 0.01)
- Difference-in-differences with matched sample
- Instrumental variables (2SLS) using geographic distance
- Event study with five-year window around first visit

**Key controls:**
- Firm size (log total assets), age, profitability (EBIT/TA)
- Financial structure (leverage, Tobin's Q, cash holdings)
- Industry and province fixed effects
- Clustering at firm level

Links: [[propensity-score-matching]], [[difference-in-differences]], [[instrumental-variables]]

## Concepts Engaged

- **Soft activism**: Governance through communication and engagement rather than voting or proxy fights
- **Exit threat**: Disciplining mechanism where investors threaten to sell shares, depressing stock prices
- **Site visits**: Physical visits to company headquarters and production facilities by institutional investors
- **Weak institutional environment**: Settings with lax investor protection and poor information quality
- **Information asymmetry**: Gap between managers' and investors' information about firm fundamentals

Links: [[soft-activism]], [[exit-threat]], [[institutional-activism]], [[information-asymmetry]], [[emerging-markets-governance]]

## Connection to Debates

> **Paper claim** — The study contributes to debates about effective governance mechanisms in weak institutional environments, showing that market-oriented mechanisms (exit threat) combined with soft activism can substitute for formal legal protections.

**Governance in emerging markets**: While most literature focuses on voting and formal activism, this paper shows soft activism works in China where formal mechanisms are weak.

**Site visit effects**: Prior literature emphasizes information acquisition benefits (analyst forecasts, reduced information costs). This study identifies a distinct governance channel through exit threat.

**Dividend policy determinants**: Extends literature showing institutional activism drives dividend payouts (Brav et al. 2008) to emerging market context.

**Agency theory**: Demonstrates how external monitoring can mitigate agency conflicts even when legal investor protection is limited.

Links: [[institutional-activism-debate]], [[emerging-market-governance-debate]], [[dividend-policy-debate]]

## Theoretical / Empirical Significance

**Theoretical contributions:**
- Identifies new governance channel combining soft activism with exit threats
- Shows how institutional features (site visit disclosure requirements) enable governance
- Extends Levit (2018) theory of soft activism to emerging market setting

**Empirical contributions:**
- First evidence on governance effects of site visits beyond information acquisition
- Establishes causal link using multiple identification strategies
- Documents cross-sectional heterogeneity (state ownership, analyst affiliation)

**Policy implications:**
- Mandatory site visit disclosure improves corporate governance
- Market-oriented mechanisms can work where formal protections are weak
- Transparency about investor-management communication benefits minority shareholders

## Notes and Caveats

**Limitations:**
- Sample limited to China (unique institutional setting with mandatory site visit disclosure)
- Cannot fully rule out selection on unobservables despite multiple identification strategies
- Exit threat measured indirectly through holding changes (actual exit threats unobserved)
- Limited to dividend policy outcome (other governance effects not examined)

**External validity concerns:**
- Site visit disclosure requirement unique to China; mechanism may not generalize to markets without such disclosure
- Chinese market characteristics (state ownership, weak legal protection) may limit applicability
- Sample period (2009-2016) predates recent regulatory changes

**Data limitations:**
- Institutional holding data at semi-annual frequency (may miss high-frequency trading responses)
- Cannot observe private communications between investors and management
- Hand-collection process may introduce measurement error

**Unresolved questions:**
- Long-term effects of site visits on firm value and investment efficiency
- Optimal frequency and intensity of site visits
- Whether mechanism works for other stakeholders (debt holders, suppliers)
- Interaction with other governance mechanisms (board monitoring, external audits)
