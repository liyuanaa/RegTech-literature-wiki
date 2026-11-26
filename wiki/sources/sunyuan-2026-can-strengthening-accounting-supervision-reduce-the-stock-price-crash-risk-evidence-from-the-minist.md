---
title: "Can strengthening accounting supervision reduce the stock price crash risk? Evidence from the Ministry of Finance pilot program in China"
type: source
authors:
  - Sun, Yu
  - Yuan, Wei
year: 2026
slug: sunyuan-2026-can-strengthening-accounting-supervision-reduce-the-stock-price-crash-risk-evidence-from-the-minist
tags:
  - accounting-supervision
  - crash-risk
  - China
  - regulatory-reform
  - generative-AI
  - information-quality
  - difference-in-differences
raw_markdown: "[[raw_markdown/papers/sunyuan-2026-can-strengthening-accounting-supervision-reduce-the-stock-price-crash-risk-evidence-from-the-minist]]"
status: canonical
---

## Research Question

Does strengthening accounting supervision reduce stock price crash risk? This paper examines a 2020 pilot program by China's Ministry of Finance (MOF) that enhanced accounting supervision capabilities in 11 local finance bureaus. The study asks whether more intensive regulatory oversight of accounting quality reduces the likelihood of extreme negative stock returns.

## Model/Design

The empirical strategy exploits the staggered implementation of the MOF pilot program starting in 2020, which strengthened accounting supervision in 11 provincial/municipal finance bureaus. The program enhanced supervisors' powers, resources, and monitoring technology for detecting accounting irregularities.

The research design uses difference-in-differences estimation comparing firms headquartered in pilot regions (treatment) to firms in non-pilot regions (control), before and after pilot implementation. The study also employs propensity score matching to construct comparable treatment and control samples.

A distinctive methodological contribution is the use of generative AI (specifically large language models) to analyze the textual content of disclosed accounting documents, measuring information quality changes induced by supervision.

## Main Results

**Primary findings:**
- Stock price crash risk (measured by NCSKEW and DUVOL) decreases by approximately 0.08-0.12 standard deviations after enhanced supervision
- Effect emerges starting in the year after pilot implementation and persists
- Reduction in both the frequency and magnitude of crash events

**Cross-sectional heterogeneity:**
- Effect stronger for firms with:
  - Weaker corporate governance (lower board independence, weaker internal controls)
  - Lower analyst coverage (less external monitoring)
  - Higher information opacity (more complex operations, lower disclosure quality)
  - Higher agency problems (higher free cash flow, weaker shareholder rights)

**Mechanism evidence:**
- Information disclosure quality improves (measured via AI textual analysis)
- Earnings management decreases (lower discretionary accruals)
- Bad news hoarding reduces (more timely loss recognition)

## Mechanisms Identified

1. **Information disclosure improvement**: Enhanced supervision incentivizes firms to improve accounting information quality, reducing the buildup of undisclosed bad news that precipitates crashes

2. **Earnings management constraint**: Stronger monitoring reduces managers' ability to manipulate earnings upward, preventing eventual corrections that cause crashes

3. **Bad news hoarding reduction**: Supervision pressure encourages more timely disclosure of negative information, avoiding sudden revelation episodes

4. **Governance enhancement**: External supervision complements internal governance, reducing agency conflicts that lead to information concealment

Evidence supporting mechanisms:
- AI-based textual analysis shows improved disclosure readability and informativeness
- Discretionary accruals decline significantly
- Asymmetric timeliness of earnings (faster bad news recognition) increases
- Effect concentrated among firms where these mechanisms are most binding

## Methods and Measures

**Crash Risk Measures:**
- **NCSKEW**: Negative coefficient of skewness of firm-specific weekly returns
- **DUVOL**: Down-to-up volatility ratio comparing volatility in down vs. up weeks
- Both capture likelihood and magnitude of extreme negative returns

**AI-Based Information Quality:**
- Generative AI models applied to annual report text to assess:
  - Disclosure readability and complexity
  - Information content and specificity
  - Tone and sentiment consistency
  - Disclosure completeness

**Empirical Specifications:**
- Baseline DID with firm and year fixed effects
- PSM-DID to address selection concerns
- Event study testing parallel trends
- Triple-difference exploiting firm-level heterogeneity
- Placebo tests using non-pilot cities and alternative timing

**Control Variables:**
- Firm characteristics: Size, leverage, ROA, book-to-market, turnover
- Governance: Board structure, ownership concentration, institutional holdings
- Information environment: Analyst coverage, disclosure frequency
- Market conditions: Returns, volatility

**Data Sources:**
- Stock return data from CSMAR database
- Financial statement data from Wind, CNRCD
- Pilot program details from MOF announcements
- Corporate governance data from CSMAR
- AI analysis conducted using GPT-based models
- Sample: Chinese A-share firms, 2018-2022

## Concepts Engaged

- **Stock price crash risk**: Likelihood of extreme negative returns; often attributed to sudden revelation of accumulated bad news
- **Bad news hoarding**: Managers' tendency to conceal negative information, leading to eventual disclosure shocks
- **Accounting supervision**: Regulatory oversight of accounting quality and financial reporting integrity
- **Generative AI in research**: Use of large language models to analyze textual data at scale
- **Information asymmetry**: Gap between managers' and investors' information; key driver of crash risk
- **Regulatory intensity**: Variation in stringency and enforcement of accounting oversight

## Connection to Debates

**Effectiveness of accounting supervision:**
Contributes evidence that regulatory supervision can be effective when properly resourced and implemented. Addresses debate on whether supervision deters misconduct or merely displaces it.

**AI in accounting research:**
Pioneers application of generative AI for measuring information quality in financial disclosures. Engages methodological debates about using AI tools in empirical research and their advantages over traditional textual analysis.

**Determinants of crash risk:**
Adds to literature identifying drivers of crash risk. Shows external supervision is important complement to internal governance and market discipline in preventing crashes.

**Regulatory reform design:**
Pilot program structure provides insights for literature on gradual reform implementation. Demonstrates value of targeted, well-resourced supervision over blanket regulation.

**China's regulatory environment:**
Contributes to understanding of how regulatory institutions function in China's context. Shows local enforcement capacity matters for regulatory effectiveness.

## Theoretical/Empirical Significance

**Theoretical Contributions:**
- Extends agency theory by showing how external supervision mitigates information concealment
- Links accounting supervision to stock price formation through information channel
- Provides framework for understanding supervision's role in financial stability

**Empirical Contributions:**
- Novel identification using MOF pilot program rollout
- First application of generative AI to measure disclosure quality in crash risk research
- Comprehensive mechanism analysis distinguishing information from governance channels
- Rich heterogeneity results revealing where supervision matters most

**Methodological Innovation:**
- Demonstrates feasibility and validity of AI-based textual analysis
- Provides template for using pilot programs as natural experiments
- Shows complementarity of traditional financial metrics and AI-extracted measures

**Policy Implications:**
- Supports investment in accounting supervision capacity
- Suggests targeting supervision toward high-risk firms (weak governance, high opacity)
- Demonstrates that well-designed pilot programs can inform broader reforms
- Highlights importance of enforcement, not just rules

## Notes and Caveats

- **China-specific setting**: Results reflect China's institutional environment (state ownership, regulatory structure, enforcement practices); generalizability to other countries uncertain

- **Pilot program scope**: Limited to 11 jurisdictions; not a comprehensive national reform; may face different challenges at scale

- **AI tool validation**: While paper validates AI measures against traditional metrics, generative AI tools continue evolving and may produce different results with different models or prompts

- **Short time window**: Analysis covers 2018-2022 with pilot starting 2020; long-run effects beyond 2-3 years unknown

- **Mechanism identification**: Multiple mechanisms likely operate simultaneously; difficult to definitively isolate relative importance

- **Selection into treatment**: Even with predetermined pilot sites, firms in those regions may differ on unobservables; PSM helps but doesn't fully resolve

- **Spillover effects**: Doesn't examine whether pilot affects non-pilot regions through competitive pressure or investor reallocation

- **Supervision quality**: Treats pilot as homogeneous treatment; actual supervision intensity may vary across pilot sites

- **Firm responses**: Focuses on crash risk reduction but doesn't analyze whether firms reduce real risk or just improve disclosure

- **Alternative channels**: Enhanced supervision might affect crash risk through routes beyond information quality (e.g., deterring fraud, reducing risk-taking)
