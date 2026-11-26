---
title: "No News is Bad News: Strategic Disclosure on Online Interactive Platforms"
type: source
authors:
  - Huang, Yuqin
  - Xu, Maobin
  - Li, Tong
year: 2022
slug: huang-2022-no-news-is-bad-news-strategic-disclosure-on-online-interactive-platforms
tags:
  - strategic disclosure
  - non-answer responses
  - interactive platforms
  - price efficiency
  - stock price crash risk
  - machine learning
  - China
raw_markdown: "[[raw_markdown/papers/huang-2022-no-news-is-bad-news-strategic-disclosure-on-online-interactive-platforms]]"
status: canonical
---

## Research Question

How do firms strategically disclose information on online interactive platforms? Specifically, do firms use "non-answer" responses (providing no clear, specific, or useful information) to withhold unfavorable news, and what are the capital market consequences?

## Model/Design

- **Setting**: China stock exchange interactive platforms (SSE e-interaction, SZSE investor relations platforms) where investors ask questions and firms must respond
- **Method**: Machine learning (Support Vector Machine) to detect non-answers from text; panel regressions relating non-answers to future earnings news and market outcomes
- **Sample**: 3 million Q&A pairs from 2010-2020
- **Classification task**: Binary classifier distinguishing substantive answers from non-answers
- **Validation**: In-sample accuracy 94.18%, out-of-sample accuracy 80.66%

## Main Results

**Non-answers are prevalent and strategic**:
- **16% of firm responses are non-answers** (contain no clear/specific/useful information)
- Non-answer rate varies substantially across firms (std dev = 11.7%)

**Non-answers predict unfavorable earnings news**:
- Firms with **higher non-answer rates** subsequently report **worse earnings**
- Effect significant and economically meaningful
- Suggests firms withhold information when news is bad

**Capital market consequences**:
- Firms with higher non-answer rates have:
  - **Lower price efficiency** (higher price delay, lower return synchronicity)
  - **Higher stock price crash risk** (higher NCSKEW and DUVOL)
  - **Larger bid-ask spreads** (lower liquidity)
  - **More negative future returns** (suggesting markets eventually learn)

**Non-answer categories** (% of total non-answers):
- **Report reference** (40-45%): "Please refer to our annual report"
- **Cannot disclose** (15-20%): "Cannot disclose due to regulations"
- **Not sure** (10-20%): "Company is not clear on this matter"
- **Other evasive responses** (remaining)

## Mechanisms

**Strategic information hoarding**, not cost-saving or uncertainty:

1. **Withholding channel**:
   - Managers possess negative private information
   - Use non-answers to **delay revealing bad news**
   - Platform format appears interactive but allows evasion

2. **Not driven by legitimate reasons**:
   - Non-answers do **not** predict subsequent disclosures addressing the question (not deferred due to timing)
   - Effect stronger when managers have **incentives to withhold** (e.g., before equity issuance)
   - Not explained by business uncertainty (would predict neutral, not negative, news)

3. **Market learning is slow**:
   - Crash risk and future negative returns suggest markets **do not fully see through** non-answers initially
   - Eventual price correction as bad news emerges
   - Lower price efficiency indicates information not incorporated

Evidence for mechanisms:
- Non-answer rate **increases before bad earnings announcements**
- Effect stronger for firms with **weaker governance** (more agency problems)
- Non-answers concentrated in **qualitative/forward-looking questions** (harder to verify evasion)
- Regulatory policy (SZSE May 2019 inquiry letter) **reduces non-answers** for targeted firm

## Methods/Measures

**Machine learning approach**:
- **SVM classifier** trained on manually-labeled sample (1,000 Q&A pairs)
- Features: TF-IDF text representation, response length, question category
- **Performance**: In-sample accuracy 94.18%, out-of-sample 80.66%, F1-score 0.83
- Robustness: Alternative classifiers (Random Forest, Naive Bayes), human validation

**Key variables**:
- **Non-answer rate**: Percentage of firm's responses classified as non-answers in quarter
- **Future earnings**: Earnings surprise in subsequent quarters
- **Price efficiency**: Price delay (Hou & Moskowitz 2005), return synchronicity
- **Crash risk**: NCSKEW (negative coefficient of skewness), DUVOL (down-to-up volatility)
- **Liquidity**: Bid-ask spread

**Empirical design**:
- Panel regressions with firm and time fixed effects
- Instrumented regressions using platform features (response time requirements) as instruments
- Controls: firm size, profitability, leverage, volatility, analyst coverage

## Concepts

- [[Non-Answer Responses]]: firm responses that provide no clear, specific, or useful information despite appearing to respond
- [[Strategic Disclosure]]: deliberate managerial choices about what, when, and how to disclose information
- [[Interactive Platforms]]: online Q&A forums where investors ask questions and firms must respond
- [[Price Efficiency]]: speed and accuracy with which prices incorporate information
- [[Stock Price Crash Risk]]: tendency for extreme negative returns due to accumulated bad news release
- [[Information Hoarding]]: managerial withholding of negative information to delay price correction

## Debates

This paper contributes to debates on **mandatory disclosure effectiveness**:
- Shows firms can **comply formally while evading substantively**
- Interactive platforms appear transparent but allow strategic evasion
- Suggests disclosure mandates need **enforcement of content quality**, not just format compliance

Relates to debate on **disclosure channel choice**:
- Online platforms marketed as **democratizing information access**
- But firms use them strategically—platform format doesn't prevent withholding
- Challenges view that interactive disclosure is inherently more informative

Advances **strategic disclosure literature**:
- Traditional literature focuses on **what/when to disclose**—this shows **how to avoid disclosing** while appearing responsive
- Documents new evasion margin: non-informative responses
- Machine learning enables detection at scale (manual review infeasible for millions of responses)

Relates to **crash risk literature**:
- Provides micro-foundation for crash risk—non-answers allow **bad news accumulation**
- Shows specific disclosure behavior (non-answers) predicts crashes
- Suggests platform design matters for preventing information hoarding

## Significance

**Key contribution**: First large-scale evidence on strategic use of **non-answer responses** on interactive disclosure platforms

Advances understanding of:
- **Disclosure evasion tactics**—firms can avoid substance while maintaining appearance of compliance
- **Platform design limitations**—mandatory response doesn't guarantee informative disclosure
- **Crash risk determinants**—specific disclosure behaviors that enable bad news hoarding
- **Machine learning application**—enables detection of strategic behavior at scale

Policy implications:
- Regulators should monitor **response quality**, not just response rate
- Need enforcement mechanisms for substantive disclosure (SZSE 2019 policy example)
- Interactive platforms require **content standards** to prevent evasion
- Suggests audit or review of responses, not just question-answer matching

## Caveats

- **China institutional context**: Results may not generalize to U.S./European platforms with different enforcement
- **Classification error**: 80.66% out-of-sample accuracy means ~20% misclassification—measurement error attenuates estimates
- **Causality**: Non-answers predict bad news, but could reflect (rather than cause) underlying problems
- **Endogeneity**: Firms choosing higher non-answer rates may differ in unobservables (IV approach partially addresses)
- **Platform differences**: SSE and SZSE platforms have different designs—heterogeneity not fully explored
- **Question selection**: Cannot observe which questions firms **don't** answer at all (non-response another evasion margin)
- **Strategic investor questions**: Investors may ask differently when anticipating evasion (equilibrium effects)
- **Short-run focus**: Long-run market learning and reputation effects not examined
