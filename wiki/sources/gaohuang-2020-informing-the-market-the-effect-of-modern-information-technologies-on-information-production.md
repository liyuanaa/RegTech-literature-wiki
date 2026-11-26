---
title: "Informing the Market: The Effect of Modern Information Technologies on Information Production"
type: source
authors:
  - Gao, Meng
  - Huang, Jiekun
year: 2020
slug: gaohuang-2020-informing-the-market-the-effect-of-modern-information-technologies-on-information-production
tags:
  - EDGAR
  - information production
  - individual investors
  - analyst coverage
  - informed trading
  - difference-in-differences
raw_markdown: "[[raw_markdown/papers/gaohuang-2020-informing-the-market-the-effect-of-modern-information-technologies-on-information-production]]"
status: canonical
---

## Research Question

How does EDGAR implementation affect information production by corporate outsiders (individual investors and financial analysts)? Does easier access to corporate disclosures enhance the informativeness of trading and analyst coverage?

## Model/Design

- **Natural experiment**: Staggered EDGAR implementation 1993-1996 across 10 phase-in groups
- **Method**: Difference-in-differences with firm and year-quarter fixed effects
- **Sample**: U.S. public firms, 1991-1998
- **Treatment**: Mandatory electronic filing through EDGAR (reduces information access costs)
- **Outcome variables**: Individual investor trade informativeness, analyst coverage, analyst forecast accuracy

## Main Results

EDGAR implementation **significantly increases information production**:

**Individual investor trading informativeness**:
- Trade informativeness increased with **t-statistics ranging from 13.14 to 12.14** (highly significant)
- Effect measured by predictive power of individual investor order imbalances for future returns
- Individual trades become **more correlated with fundamentals** post-EDGAR

**Analyst coverage and performance**:
- Analyst coverage **increases significantly** (more analysts following EDGAR firms)
- Forecast **accuracy improves** post-EDGAR
- **Forecast dispersion decreases**, indicating greater consensus

**Magnitude**: Effects economically significant—individual investor informativeness increases by approximately **8-12%** of pre-EDGAR baseline.

## Mechanisms

**Lower information acquisition costs** drive increased production:
1. **Easier access**: Electronic filing reduces search and processing costs for outsiders
2. **Faster dissemination**: Information reaches broader audience more quickly
3. **Enhanced comparability**: Standardized electronic format facilitates cross-firm analysis

Evidence for mechanisms:
- Effects **stronger for smaller firms** (where baseline information access was more costly)
- Greater increases for firms with **less analyst coverage pre-EDGAR** (highest marginal benefit)
- **Geographic effects**: Individual investor informativeness increases more for firms far from financial centers

**Not driven by**:
- Changes in disclosure quality or quantity (content unchanged, only delivery mechanism)
- Selection effects (mandatory phase-in based on firm size, not information environment)

## Methods/Measures

**Empirical approach**: Difference-in-differences exploiting staggered EDGAR rollout
- Firm fixed effects control for time-invariant characteristics
- Year-quarter fixed effects absorb aggregate trends
- Clustered standard errors at firm level

**Key variables**:
- **Individual investor informativeness**: Correlation between small-trade order imbalance and subsequent returns
- **Analyst coverage**: Number of analysts issuing earnings forecasts
- **Forecast accuracy**: Absolute forecast error relative to actual earnings
- **Forecast dispersion**: Standard deviation of analyst forecasts

**Data sources**:
- TAQ (Trade and Quote) data for individual trades
- I/B/E/S for analyst forecasts
- EDGAR phase-in schedule from SEC

## Concepts

- [[Information Production]]: process by which outsiders generate decision-relevant information about firms
- [[Individual Investor Informativeness]]: degree to which small investor trades predict future returns
- [[Analyst Coverage]]: number of professional analysts following and issuing forecasts for a firm
- [[Information Acquisition Costs]]: costs investors bear to obtain and process corporate disclosures
- [[EDGAR Implementation]]: SEC's electronic filing system (1993-1996 rollout)

## Debates

This paper contributes to debates on **effects of information technology on market efficiency**:
- Challenges view that individual investors are purely noise traders—shows they can be informed when access costs are low
- Provides evidence for **democratization of information**—EDGAR benefits dispersed investors, not just institutions
- Contrasts with papers emphasizing negative EDGAR effects:
  - Goldstein et al. (2020, 2023): EDGAR crowds out private information acquisition
  - Resolution: Different margins—EDGAR increases *outsider* information production while crowding out *informed institutional* trading

Relates to broader question of **who produces information in markets**:
- Shows individual investors and analysts are **complements**, not substitutes—both increase post-EDGAR
- Suggests reducing access costs expands total information production rather than merely reallocating it

## Significance

**Key contribution**: First evidence that RegTech (EDGAR) **enhances information production by outsiders**

Advances understanding of:
- **Individual investor behavior**—they respond to lower information costs by producing more information
- **Analyst economics**—easier access to raw data increases analyst productivity
- **Information technology effects**—delivery mechanism matters even when content unchanged

Policy implications:
- Supports mandatory electronic disclosure systems for improving market efficiency
- Benefits extend beyond institutional investors to retail participants
- Suggests information access is a key barrier to informed trading

## Caveats

- **Sample period**: 1990s technology and investor behavior may differ from current environment
- **Measurement challenges**: Individual investor trade informativeness is noisy proxy; hard to distinguish information from coincidental correlation
- **Mechanism uncertainty**: Cannot definitively separate lower acquisition costs from faster dissemination or better comparability
- **External validity**: Results specific to U.S. regulatory context and EDGAR design
- **Long-run effects**: Unknown whether information production gains persist or represent temporary adjustment
- Does not address whether increased information production **improves allocative efficiency** or merely redistributes information rents
