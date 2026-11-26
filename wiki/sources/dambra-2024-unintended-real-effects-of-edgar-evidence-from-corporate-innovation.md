---
title: "Unintended Real Effects of EDGAR: Evidence from Corporate Innovation"
type: source
authors:
  - Dambra, Michael
  - Mihov, Atanas
  - Sanz, Leandro
year: 2024
slug: dambra-2024-unintended-real-effects-of-edgar-evidence-from-corporate-innovation
tags:
  - EDGAR
  - corporate innovation
  - R&D investment
  - proprietary costs
  - information spillovers
  - difference-in-differences
raw_markdown: "[[raw_markdown/papers/dambra-2024-unintended-real-effects-of-edgar-evidence-from-corporate-innovation]]"
status: canonical
---

## Research Question

How does the EDGAR system implementation affect corporate innovation decisions? Specifically, does increased transparency through EDGAR impact firms' R&D investment choices?

## Model/Design

- **Natural experiment**: Staggered EDGAR implementation from 1993-1996 across 10 phase-in groups
- **Method**: Stacked difference-in-differences with firm×cohort and quarter×cohort fixed effects
- **Sample**: U.S. public firms required to file through EDGAR system
- **Treatment**: Mandatory electronic filing requirement (exposure to increased information transparency)
- **Outcome variables**: R&D spending (scaled by total assets), patent applications, patent citations

## Main Results

EDGAR implementation **reduces R&D investment**:
- R&D spending decreased by **0.22 percentage points** (11% decrease relative to mean) for EDGAR filers
- Effect equivalent to approximately **$2.8 million reduction** in annual R&D spending for average firm
- Patent applications declined by **13.14%** post-EDGAR
- Patent citations decreased, indicating lower innovation quality

**Heterogeneity**:
- Effect concentrated in **high-R&D intensity industries** and **product market competition**
- Stronger effects for firms with **more proprietary information**
- Greater impact in industries where **competitors can exploit disclosed information**

## Mechanisms

**Proprietary disclosure costs** drive the reduction:
1. **Information spillovers to competitors**: EDGAR makes technical and strategic information accessible to rivals
2. **Increased competitive threat**: Competitors can more easily identify and imitate innovative projects
3. **Strategic reduction in disclosure-sensitive R&D**: Firms reduce innovation that would reveal valuable proprietary information

Evidence for mechanism:
- Effect stronger when competitors are geographically closer
- Greater reduction in R&D that generates **product market patents** (vs. process patents)
- Firms increase **secrecy mechanisms** (e.g., trade secrets) relative to patent protection

## Methods/Measures

**Empirical approach**: Stacked DiD estimator to address bias in staggered treatment designs
- Controls for time-varying firm characteristics
- Allows firm-fixed effects and time-fixed effects to vary by cohort
- Propensity-score matching within cohorts for robustness

**Key variables**:
- R&D intensity: R&D expenditures / total assets
- Innovation output: Patent counts (application-based), patent citations
- Proprietary costs: Text-based measures of technical disclosure in 10-K filings

## Concepts

- [[Proprietary Costs of Disclosure]]: costs firms incur when competitors gain access to strategic information
- [[Information Spillovers]]: transfer of knowledge from disclosing firm to competitors
- [[Corporate Innovation]]: firms' investments in R&D and generation of patents
- [[EDGAR Implementation]]: SEC's electronic filing system (1993-1996 rollout)

## Debates

This paper contributes to the debate on **net benefits of mandatory disclosure**:
- Challenges view that disclosure unambiguously benefits firms through lower cost of capital
- Shows **real costs** through reduced innovation investment
- Contrasts with papers finding positive effects of EDGAR on investment (e.g., Goldstein et al. 2023)
  - Resolution: Different types of investment—routine capital expenditure increases, but risky innovation decreases

## Significance

**Key contribution**: First evidence linking RegTech (EDGAR) to **negative innovation effects**

Policy implications:
- Regulators face tradeoff: transparency benefits vs. proprietary cost channel
- One-size-fits-all disclosure may be **suboptimal** for innovation-intensive firms
- Suggests potential for **tailored disclosure rules** that protect proprietary R&D information

## Caveats

- Effect may vary with **strength of intellectual property protection** (focus on U.S. context)
- Cannot fully disentangle whether firms **truly reduce innovation** vs. **shift to non-patented innovation**
- Long-run effects on innovation unknown (sample ends shortly after implementation)
- Staggered DiD requires parallel trends assumption (supported by event studies but not directly testable)
