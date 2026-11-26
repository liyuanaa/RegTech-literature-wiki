---
title: "The Cost of Regulatory Compliance in the United States"
type: source
authors:
  - Trebbi, Francesco
  - Zhang, Miao Ben
  - Simkovic, Michael
year: 2026
slug: trebbi-2026-the-cost-of-regulatory-compliance-in-the-united-states
tags:
  - regulatory-compliance
  - compliance-costs
  - firm-size
  - occupational-data
  - United-States
  - financial-regulation
  - scale-effects
raw_markdown: "[[raw_markdown/papers/trebbi-2026-the-cost-of-regulatory-compliance-in-the-united-states]]"
status: canonical
---

## Research Question

What are the costs of regulatory compliance in the United States, and how do these costs vary across firm size? This paper seeks to quantify compliance burdens using a novel methodology based on establishment-level occupational employment data, addressing longstanding measurement challenges in the regulatory costs literature.

## Model/Design

The paper develops a new measure of regulatory compliance intensity (RegIndex) by identifying compliance-related occupations in establishment-level microdata from the Occupational Employment and Wage Statistics (OEWS) program. The key innovation is using detailed occupational classifications to isolate workers whose primary function is regulatory compliance.

**Measurement strategy:**
- Identify compliance occupations: compliance officers, regulatory affairs specialists, legal professionals focused on compliance
- Calculate establishment-level compliance intensity: (Compliance worker wages + benefits) / Total establishment wages
- Aggregate to firm level using establishment weights
- Construct RegIndex as residual compliance intensity after controlling for industry fixed effects

**Identification of compliance costs:**
The research design exploits variation in compliance intensity across establishments within narrowly defined industries, arguing that within-industry variation reflects differences in regulatory burden rather than fundamental business model differences.

## Main Results

**Core findings on compliance cost distribution:**
- Inverted-U relationship between firm size and compliance intensity
- Mid-sized firms (~500 employees) have RegIndex approximately:
  - 47% higher than smallest firms (< 20 employees)
  - 18% higher than largest firms (> 10,000 employees)
- Peak compliance burden at mid-size contradicts common assumption of monotonically declining per-unit costs

**Variation across sectors:**
- Financial services: Highest compliance intensity (RegIndex ~8-10%)
- Healthcare: Second highest (~6-7%)
- Manufacturing: Moderate (~3-4%)
- Retail/Hospitality: Lowest (~1-2%)

**Regulatory intensity over time (2004-2019):**
- Overall compliance costs increased ~30% 
- Increase steepest in financial services post-2008 crisis (Dodd-Frank Act)
- Mid-sized firms experienced disproportionate increases

**Geographic variation:**
- Higher compliance intensity in states with more stringent state-level regulations
- Concentration in major financial centers (NY, CA, IL)

## Mechanisms Identified

**Why mid-sized firms face highest compliance intensity:**

1. **Scale economies plateau**: Small firms lack resources to invest in compliance infrastructure; large firms achieve economies of scale; mid-sized firms are in the inefficient middle

2. **Complexity thresholds**: Certain size thresholds trigger additional regulatory requirements (e.g., SOX 404(b) for accelerated filers), disproportionately affecting mid-sized firms

3. **Specialization vs. generalization**: Smallest firms use generalists; largest firms have specialized compliance departments with scale efficiencies; mid-sized firms must specialize but can't achieve scale

4. **Regulatory arbitrage limitations**: Large firms can relocate activities or restructure to minimize compliance costs; mid-sized firms lack this flexibility

5. **Fixed costs of compliance systems**: Many compliance tools/systems have high fixed costs that mid-sized firms must absorb without large-firm volume

## Methods and Measures

**Key Variables:**
- **RegIndex**: Establishment compliance intensity residual after removing industry fixed effects
- **Compliance occupations**: Based on SOC codes for compliance officers (13-1041), regulatory affairs specialists, compliance attorneys
- **Firm size**: Number of employees, categorized into bins

**Data Sources:**
- **OEWS**: Establishment-level occupational employment and wage data, 2004-2019
- **Business Register**: Firm structure and establishment linkages
- **Compustat**: Public firm financials for validation
- Covers ~1.2 million establishments representing ~50% of US employment

**Empirical Specifications:**
- Non-parametric estimation of compliance-size relationship
- OLS regressions with firm size bins and industry fixed effects
- Quantile regressions to examine distribution
- Sector-specific analyses
- Robustness: Alternative occupation definitions, different size measures, time periods

**Validation:**
- Compare to survey-based compliance cost estimates (NAM, SBA studies)
- Correlate with firm-level measures from Compustat (legal expenses, audit fees)
- Cross-validate using alternative occupational classification systems

## Concepts Engaged

- **Regulatory compliance costs**: Resources firms expend to meet legal/regulatory requirements, including labor, systems, and reporting
- **Scale economies in compliance**: Per-unit compliance costs declining with firm size due to fixed costs being spread over larger base
- **Regressive regulation**: When compliance costs (as share of revenue/employment) are higher for smaller firms
- **Regulatory complexity**: Number and intricacy of regulations firms must navigate
- **Occupational approach to cost measurement**: Using worker occupation data to infer compliance burden
- **RegIndex**: Firm-level compliance intensity measure residualized by industry

## Connection to Debates

**Measurement of regulatory costs:**
Addresses key methodological debate in regulatory cost literature. Prior studies rely on surveys (subject to bias) or aggregate proxies (imprecise). This paper's occupational approach provides objective, granular measurement.

**Small business regulatory burden:**
Challenges conventional wisdom that small firms face disproportionate compliance burden. Shows mid-sized firms actually face highest intensity, with important implications for regulatory relief policies.

**Post-crisis financial regulation:**
Provides evidence on Dodd-Frank Act's compliance cost impacts. Shows substantial increases in financial sector compliance intensity, supporting claims of significant regulatory burden but also revealing distributional effects.

**Optimal firm size and regulation:**
Contributes to literature on how regulation affects firm size distribution. Inverted-U relationship suggests regulation may distort firm size, with potential implications for industry concentration and competition.

**Regulatory reform design:**
Informs debates about size-based exemptions and thresholds. Results suggest reforms targeting mid-sized firms could yield large efficiency gains.

## Theoretical/Empirical Significance

**Theoretical Contributions:**
- Challenges standard assumption of monotonic scale economies in compliance
- Provides micro-foundation for how regulatory complexity interacts with firm size
- Extends public economics literature on regulatory incidence

**Empirical Contributions:**
- Novel methodology for measuring compliance costs using occupational data
- First comprehensive, granular estimates of compliance costs across firm size distribution
- Documents inverted-U relationship, contradicting prior assumptions
- Extensive validation against alternative measures

**Methodological Innovation:**
- Demonstrates viability of occupational approach for measuring hard-to-observe costs
- Provides replicable framework applicable to other countries and regulatory domains
- Addresses measurement challenges that have limited prior research

**Policy Implications:**
- Size-based exemptions should consider that mid-sized firms face highest burden
- Regulatory reform could target threshold effects that disadvantage mid-sized firms
- Cost-benefit analysis of regulations should account for heterogeneous impacts
- Simplification and digitalization of compliance processes could reduce burden

## Notes and Caveats

- **Occupation classification**: Relies on SOC codes to identify compliance workers; some misclassification inevitable; validation suggests reasonable accuracy but not perfect

- **Indirect costs**: Captures labor costs of compliance but misses other costs (IT systems, consulting fees, opportunity costs); likely understates total burden

- **Causality**: Establishes correlation between firm size and compliance intensity but doesn't prove regulation causes the pattern (could reflect other factors)

- **Selection**: Firm size distribution may be affected by compliance costs (e.g., firms avoid growing past threshold); results show effects conditional on observed size

- **Sector coverage**: OEWS undersamples agriculture, self-employed, and very small establishments; results may not generalize to these sectors

- **Regulatory attribution**: Can't attribute compliance costs to specific regulations; shows aggregate burden

- **Time period**: 2004-2019; doesn't capture recent changes (COVID-19 era regulations, recent reforms)

- **US-specific**: Institutional and regulatory environment specific to United States; patterns may differ in other countries

- **Private vs. public firms**: Data covers both but can't distinguish; compliance patterns may differ (e.g., SOX affects only public firms)

- **Regional variation**: State-level regulatory differences not fully exploited; could be explored further
