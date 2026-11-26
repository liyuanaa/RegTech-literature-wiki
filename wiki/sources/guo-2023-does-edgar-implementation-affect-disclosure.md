---
title: "Does EDGAR Implementation Affect Disclosure?"
type: source
authors:
  - Guo, Feng
  - Jensen, Tyler K.
  - Liu, Tingting
year: 2023
slug: guo-2023-does-edgar-implementation-affect-disclosure
tags:
  - EDGAR
  - disclosure policy
  - MD&A
  - convergence
  - disclosure tone
  - litigation risk
  - cosine similarity
raw_markdown: "[[raw_markdown/papers/guo-2023-does-edgar-implementation-affect-disclosure]]"
status: canonical
---

## Research Question

Does EDGAR adoption affect firm disclosure policies and content? Specifically, does easier information dissemination change *what* firms disclose (beyond the delivery mechanism)?

## Model/Design

- **Natural experiment**: Staggered EDGAR implementation 1993-1996
- **Method**: Difference-in-differences with firm and year fixed effects
- **Sample**: Firms with manually-compiled MD&A data from Compact Disclosure database, 1990-1999
- **Treatment**: Mandatory electronic filing through EDGAR
- **Outcome variables**: MD&A disclosure similarity (year-to-year cosine similarity), disclosure tone (negative word frequency), disclosure change magnitude

## Main Results

EDGAR implementation causes **disclosure convergence**:
- Average year-to-year MD&A similarity **decreases by 0.013** (t=-12.45, p<0.01)
- Represents **convergence to mean disclosure levels**:
  - **High-change group** (high pre-EDGAR variance): similarity score decreases by **-0.060** (t=-25.12, p<0.01)
  - **Low-change group** (low pre-EDGAR variance): similarity score increases by **0.019** (t=9.87, p<0.01)
- Effect: firms with historically high year-to-year changes **moderate** their disclosure volatility; firms with low historical changes **increase** variation

**Disclosure tone becomes more negative**:
- Frequency of negative words in MD&A **increases significantly** post-EDGAR
- Effect concentrated in **high litigation risk industries** (biotech, computers, electronics, retailing per Francis et al. 1994)
- Suggests firms disclose more negative information when transparency increases

**Post-EDGAR disclosure changes reflect negative information**:
- Changes in MD&A content post-EDGAR predict **negative future returns**
- Pre-EDGAR: disclosure changes showed no predictive power for returns
- Post-EDGAR: disclosure changes are informative—contain negative news not fully incorporated in prices

## Mechanisms

**Strategic disclosure behavior shifts**:

1. **Increased disclosure costs**:
   - EDGAR makes disclosures **more accessible to broader audience** (competitors, litigants, regulators)
   - Firms face higher **litigation risk** when disclosures reach more investors
   - Managers become more **cautious** about disclosure volatility

2. **Convergence to equilibrium**:
   - Pre-EDGAR: firms with high disclosure variance faced low scrutiny (hard to access)
   - Post-EDGAR: **all firms face equal scrutiny**—no hiding through obscurity
   - High-variance firms **moderate** changes; low-variance firms less constrained

3. **Information content channel**:
   - Post-EGAR disclosure changes contain **more decision-relevant information**
   - Negative tone increase suggests firms **reveal previously withheld bad news**
   - Litigation pressure in high-risk industries forces negative disclosure

Evidence for mechanisms:
- Litigation risk heterogeneity: effects strongest in high-litigation industries
- Return predictability emerges only post-EDGAR (information content increases)
- No evidence disclosure quality or informativeness uniformly improves—rather, strategic behavior changes

## Methods/Measures

**Empirical approach**: Difference-in-differences with staggered treatment
- Firm fixed effects control for time-invariant disclosure style
- Year fixed effects absorb aggregate trends
- Controls: firm size, profitability, leverage, market-to-book, return volatility

**Key variables**:
- **Disclosure similarity**: Cosine similarity between year t and t-1 MD&A sections
  - Higher score = more similar (less change year-to-year)
  - Measured using manually-extracted MD&A text from Compact Disclosure database
- **Disclosure tone**: Frequency of negative words (Loughran-McDonald dictionary)
- **Litigation risk**: Industry classification per Francis et al. (1994)—biotech, computers, electronics, retailing
- **Disclosure change groups**: 
  - High-change: top tercile of historical disclosure variance
  - Low-change: bottom tercile

**Data sources**:
- Compact Disclosure database for MD&A text 1990-1999 (manually compiled—labor-intensive)
- CRSP/Compustat for firm characteristics
- EDGAR phase-in schedule from SEC

## Concepts

- [[Disclosure Convergence]]: tendency for firm disclosure policies to move toward common equilibrium after regulatory change
- [[MD&A (Management Discussion and Analysis)]]: narrative section of 10-K where managers discuss operations, results, outlook
- [[Cosine Similarity]]: text similarity measure based on word frequency vectors (1 = identical, 0 = no overlap)
- [[Disclosure Tone]]: sentiment reflected in disclosure language (frequency of positive/negative words)
- [[Litigation Risk]]: probability of securities litigation following disclosure
- [[Strategic Disclosure]]: managers' deliberate choices about what, when, and how much to disclose

## Debates

This paper contributes to debates on **how disclosure mandates affect disclosure content**:
- Challenges view that delivery mechanism changes are **neutral**—shows EDGAR affects *what* firms say, not just *how* they deliver it
- Documents **strategic response** to increased transparency—firms change disclosure behavior when audience expands
- Provides evidence for **litigation cost channel**—firms respond to heightened litigation exposure

Relates to debate on **EDGAR effects**:
- Complements papers on investment effects (Goldstein et al. 2023) and information production (Gao & Huang 2020)
- Shows firms **actively adjust** disclosure policies in response to RegTech
- Suggests EDGAR effects operate partially through **endogenous firm behavior**, not just exogenous information cost reduction

Advances **disclosure tone literature**:
- Shows tone changes are **strategic responses** to regulatory environment, not just sentiment
- Negative tone increase in high-litigation industries consistent with safe harbor seeking behavior
- Suggests tone is **not neutral**—managers use it strategically to manage legal risk

## Significance

**Key contribution**: First evidence that EDGAR affects **disclosure content and strategy**, not just delivery mechanism

Advances understanding of:
- **Firm responses to transparency mandates**—strategic disclosure adjustment to increased scrutiny
- **Disclosure convergence**—firms with extreme policies moderate when transparency increases
- **Litigation risk channel**—important driver of disclosure responses to RegTech
- **Information content of disclosure changes**—post-EDGAR changes more informative

Policy implications:
- Regulators should anticipate **endogenous firm responses** to transparency mandates
- Increased accessibility may cause **unintended disclosure behavior changes**
- Litigation environment interacts with disclosure mandates—joint consideration needed
- Suggests disclosure mandates have **indirect effects** through changing firm incentives

## Caveats

- **Data limitations**: Manual MD&A extraction labor-intensive—sample smaller than typical EDGAR studies
- **Sample period**: 1990s disclosure environment differs from current (Reg FD 2000, SOX 2002 changed disclosure landscape)
- **Cosine similarity**: Imperfect measure of disclosure content—captures word frequency changes but not qualitative meaning shifts
- **Mechanism identification**: Cannot perfectly separate litigation risk from other strategic considerations (e.g., competitive costs)
- **Tone measurement**: Loughran-McDonald dictionary is general—may miss context-specific negative language
- **Selection concerns**: Firms with available Compact Disclosure data may differ from full population
- **Return predictability**: Could reflect market inefficiency rather than information content (joint hypothesis problem)
- Cannot observe **managerial intent** directly—strategic behavior inferred from outcomes
