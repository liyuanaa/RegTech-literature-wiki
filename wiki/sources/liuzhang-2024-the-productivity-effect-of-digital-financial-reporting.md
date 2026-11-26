---
title: "The Productivity Effect of Digital Financial Reporting"
type: source
authors:
  - Liu, Zheng
  - Zhang, Ning
year: 2024
slug: liuzhang-2024-the-productivity-effect-of-digital-financial-reporting
tags:
  - EDGAR
  - productivity
  - TFP
  - information-asymmetry
  - investment-efficiency
raw_markdown: "[[raw_markdown/papers/liuzhang-2024-the-productivity-effect-of-digital-financial-reporting]]"
status: canonical
---

# The Productivity Effect of Digital Financial Reporting (2024)

> **Paper claim** — Digital financial reporting through EDGAR implementation increased firm-level total factor productivity by 3.5% by reducing information asymmetry and improving capital allocation efficiency.

Raw markdown: [[raw_markdown/papers/liuzhang-2024-the-productivity-effect-of-digital-financial-reporting]]

## Research Question

What is the causal effect of digital financial reporting on firm productivity? Does the EDGAR system's implementation affect total factor productivity (TFP) through improved information environments and reduced information asymmetry?

## Model / Experimental Design

Difference-in-differences design exploiting staggered EDGAR implementation across 10 phase-in groups from 1993-1996. Sample includes 21,342 firm-year observations from 1990-2000.

Main specification:
TFP_{i,t} = α + β EDGAR_{i,t} + γ Controls_{i,t} + Firm FE + Year FE + ε_{i,t}

TFP estimation follows Ackerberg et al. (2015) production function approach controlling for simultaneity bias and selection issues.

Controls include firm size, age, leverage, market-to-book ratio, cash holdings, and industry-year fixed effects in some specifications.

## Main Results

**Primary TFP effects:**
- EDGAR implementation increases TFP by approximately 3.5% (statistically significant at 1% level)
- Effect robust to alternative TFP estimation methods and control specifications
- Dynamic effects show impact emerges within 1-2 years post-implementation and persists

**Heterogeneous effects:**
- Larger impact for firms with:
  - Higher ex-ante information asymmetry
  - Greater reliance on external finance
  - More growth opportunities
  - Lower institutional ownership
- Effect concentrated among smaller firms and those in competitive industries

**Mechanism evidence:**
- Reduction in both overinvestment and underinvestment
- Improved investment efficiency (measured by deviation from predicted investment)
- Decline in investment-cash flow sensitivity
- Lower cost of capital (consistent with Lai et al. 2024)

## Mechanisms Identified

> **Paper claim** — EDGAR improves productivity through two primary channels: (1) mitigating overinvestment by enhancing external monitoring, and (2) reducing underinvestment by lowering information asymmetry and cost of capital.

**Information asymmetry reduction:**
Digital disclosure improves information quality and accessibility, reducing adverse selection problems in capital markets. This enables better capital allocation as investors can more accurately assess firm quality and growth opportunities.

**Investment efficiency:**
Better information environment helps managers make more efficient investment decisions and constrains empire-building tendencies through enhanced external monitoring.

Links: [[information-asymmetry]], [[investment-efficiency]], [[productivity]]

## Methods and Measures

**TFP estimation:**
Ackerberg, Caves, and Frazer (2015) approach:
- Production function: Y_{it} = β_l L_{it} + β_k K_{it} + β_m M_{it} + ω_{it} + ε_{it}
- Controls for simultaneity (managers observe productivity shock before choosing inputs)
- Two-step GMM estimation
- TFP = Y - β̂_l L - β̂_k K - β̂_m M

**Investment efficiency measures:**
- Overinvestment: actual investment exceeding predicted optimal investment
- Underinvestment: actual investment below predicted optimal investment
- Investment-cash flow sensitivity

**Sample construction:**
- Compustat and CRSP data merged with SEC phase-in group assignments
- 3-year windows around implementation (1990-2000)
- Firms matched to phase-in groups by CIK codes

Links: [[TFP-measurement]], [[production-function-estimation]], [[difference-in-differences]]

## Concepts Engaged

**Total Factor Productivity:**
Measure of productive efficiency calculated as output not explained by inputs (labor, capital, materials). Reflects technological efficiency and managerial quality.

**Information asymmetry:**
Difference in information available to firm insiders versus outside investors. EDGAR reduces this gap by improving disclosure accessibility and timeliness.

**Investment efficiency:**
Extent to which firms invest in positive-NPV projects and avoid negative-NPV projects. Information frictions can cause both over- and underinvestment.

Links: [[productivity-measurement]], [[information-economics]], [[capital-allocation]]

## Connection to Debates

> **Paper claim** — The study contributes to debates on real effects of disclosure regulation, showing that improved information dissemination has positive effects on real economic outcomes beyond just capital market effects.

Contrasts with studies showing negative unintended consequences of EDGAR (Ni et al. 2021 on crash risk, Li et al. on cash holdings). Shows that while EDGAR may have some negative effects on price informativeness, it generates positive real effects through improved resource allocation.

Links: [[disclosure-regulation]], [[real-effects-of-accounting]], [[regulatory-technology]]

## Theoretical / Empirical Significance

First large-sample evidence directly linking digital disclosure technology to firm productivity. Shows disclosure regulation can affect real economic outcomes beyond capital market effects. Provides evidence that benefits of reduced information asymmetry outweigh potential costs in terms of aggregate productivity.

## Notes and Caveats

**Limitations:**
- Sample period 1990-2000 may limit generalizability to current digital environment
- TFP measurement inherently noisy and sensitive to specification choices
- Cannot fully rule out alternative mechanisms or omitted variable concerns
- Focuses on productivity; other outcomes (innovation, employment) not examined

**Identification assumptions:**
- Parallel trends in TFP absent EDGAR (supported by pre-trend analysis)
- Phase-in group assignment exogenous conditional on controls
- TFP measurement error not systematically related to EDGAR timing
