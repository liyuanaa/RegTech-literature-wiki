---
title: "Can internal regulatory technology (RegTech) mitigate bank credit risk? Evidence from the banking sector in China"
type: source
authors:
  - Shi, Zhengxu
  - Xia, Yufei
  - He, Lingyun
  - Sun, Naili
  - Zheng, Qiong
year: 2025
slug: shi-2025-can-internal-regulatory-technology-regtech-mitigate-bank-credit-risk-evidence-from-the-banking-se
tags:
  - RegTech
  - banking
  - credit-risk
  - China
  - difference-in-differences
  - non-performing-loans
raw_markdown: "[[raw_markdown/papers/shi-2025-can-internal-regulatory-technology-regtech-mitigate-bank-credit-risk-evidence-from-the-banking-se]]"
status: canonical
---

## Research Question

Does the adoption of internal regulatory technology (RegTech) reduce bank credit risk? Using China's banking sector as the setting, this study examines whether RegTech implementation helps banks mitigate non-performing loan (NPL) ratios.

## Model/Design

The paper employs a difference-in-differences (DID) research design exploiting the staggered adoption of RegTech systems across Chinese banks. The treatment group consists of banks that implemented RegTech during the sample period, while the control group comprises banks that did not adopt RegTech. The study also uses instrumental variable (Bartik IV) estimation to address endogeneity concerns.

The empirical specification models NPL ratio as a function of RegTech adoption, controlling for bank characteristics (size, profitability, liquidity, capital adequacy), macroeconomic conditions, and bank/year fixed effects. The Bartik instrument leverages city-level variation in digital economy development interacted with banks' branch network distribution.

## Main Results

- **Primary finding**: RegTech adoption reduces the non-performing loan ratio by approximately 7.858 percentage points (Bartik IV results)
- The effect is stronger for:
  - Banks with weaker initial risk management capabilities
  - Banks operating in regions with more developed digital infrastructure
  - Joint-stock commercial banks compared to large state-owned banks
- Mechanism tests show RegTech works through:
  - Enhanced information processing and risk identification
  - Improved internal control and monitoring
  - More efficient credit allocation decisions

## Mechanisms Identified

1. **Information processing channel**: RegTech systems enable real-time data collection and analysis, allowing banks to better identify risky borrowers and emerging credit problems
2. **Internal control improvement**: Automated compliance monitoring and standardized risk assessment procedures reduce operational risks
3. **Credit allocation efficiency**: Better screening and monitoring lead to more prudent lending decisions and improved portfolio quality

## Methods and Measures

**Key Variables:**
- Dependent variable: Non-performing loan (NPL) ratio = Non-performing loans / Total loans
- Treatment variable: Binary indicator for RegTech adoption
- Instrumental variable: Bartik-style instrument based on city-level digital economy development × bank branch distribution

**Empirical Strategy:**
- Baseline DID with two-way fixed effects
- Bartik IV-2SLS estimation for causal inference
- Parallel trends tests
- Heterogeneity analysis by bank type, region, and initial risk management capacity
- Mechanism tests through mediation analysis

**Data Sources:**
- Bank financial data from CSMAR and Wind databases
- RegTech adoption information from bank annual reports and corporate announcements
- City-level digital economy indicators from government statistical yearbooks
- Sample: Chinese commercial banks, 2012-2022

## Concepts Engaged

- **RegTech (Regulatory Technology)**: Technology-driven solutions for regulatory compliance and risk management, including AI, big data analytics, and automated monitoring systems
- **Credit risk**: The risk of loss due to borrower default or deterioration in credit quality
- **Non-performing loans (NPLs)**: Loans on which borrowers have failed to make scheduled payments for a specified period
- **Digital economy development**: Regional variation in digital infrastructure, internet penetration, and technology adoption
- **Internal vs. external RegTech**: This paper focuses on internal RegTech (bank-implemented systems) rather than external regulatory supervision technology

## Connection to Debates

This paper contributes to several ongoing debates:

1. **RegTech effectiveness in emerging markets**: Provides evidence that RegTech can work in developing country contexts with different institutional environments than advanced economies

2. **Technology and financial stability**: Adds to the debate on whether fintech/RegTech enhances or threatens financial stability, showing risk-mitigation benefits

3. **Regulatory compliance vs. risk management**: Demonstrates that RegTech serves dual purposes—not just meeting regulatory requirements but also improving substantive risk management

4. **Digital divide in finance**: Heterogeneity results suggest RegTech benefits may be concentrated among banks with resources to invest in technology and regions with digital infrastructure

## Theoretical/Empirical Significance

**Theoretical Contributions:**
- Extends RegTech literature beyond advanced economies to emerging market contexts
- Provides micro-level evidence on how technology affects bank risk management, complementing macro studies on financial stability
- Bridges fintech and banking regulation literatures

**Empirical Contributions:**
- First large-sample evidence on internal RegTech adoption and credit risk in China
- Novel Bartik IV strategy leveraging geographic variation in digital development
- Detailed mechanism analysis distinguishing information, control, and allocation channels

**Policy Implications:**
- Supports regulatory encouragement of RegTech adoption by financial institutions
- Suggests need for public investment in digital infrastructure to enable broader RegTech benefits
- Highlights importance of building organizational capacity to effectively implement RegTech

## Notes and Caveats

- **Sample limitation**: Focuses on Chinese banking sector; generalizability to other countries/financial systems uncertain
- **Measurement challenges**: RegTech adoption is a binary indicator; does not capture heterogeneity in system sophistication or implementation quality
- **Selection concerns**: Despite IV strategy, banks adopting RegTech may differ on unobservables; results show risk reduction but not whether this is first-best allocation
- **Time horizon**: Study covers 2012-2022; long-run effects beyond this window unknown
- **Spillover effects**: Does not examine whether RegTech adoption by some banks affects competitors or systemic risk
- **Cost-benefit analysis**: Shows risk reduction benefits but does not measure implementation costs or net welfare effects
