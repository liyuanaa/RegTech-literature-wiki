---
title: "If you can catch me: How does regulatory technology affect stock price crash risk?"
type: source
authors:
  - Ye, Yingzi
  - Xia, Changyuan
  - Yang, Junjie
  - Chan, Kam C.
year: 2026
slug: ye-if-you-can-catch-me-how-does-regulatory-technology-affect-stock-price-crash-risk
tags: [RegTech, ICPRS, stock price crash risk, bad news hoarding, corporate transparency, China]
raw_markdown: "[[raw_markdown/papers/ye-if-you-can-catch-me-how-does-regulatory-technology-affect-stock-price-crash-risk]]"
status: canonical
---

# If you can catch me: How does regulatory technology affect stock price crash risk? (2026)

> **Paper claim** — The ICPRS implementation significantly reduces stock price crash risk by promoting corporate transparency through enhanced regulatory oversight and detection capabilities.

Raw markdown: [[raw_markdown/papers/ye-if-you-can-catch-me-how-does-regulatory-technology-affect-stock-price-crash-risk]]

## Research Question

Does the adoption of regulatory technology (the ICPRS) reduce stock price crash risk, and through what mechanisms does this effect operate?

## Model / Experimental Design

Difference-in-differences design exploiting the staggered ICPRS adoption by SZSE (October 2018) and SSE (September 2019). Treatment group: SZSE-listed firms. Control group: SSE-listed firms. Sample period: Q1 2018 to Q2 2019 (three quarters before and after SZSE adoption). Sample: 7,014 firm-quarter observations. **Dependent variables**: NCSKEW (negative conditional skewness of firm-specific weekly returns) and DUVOL (down-to-up volatility ratio) in quarter t+1.

## Main Results

After ICPRS implementation, stock price crash risk decreases significantly. The coefficient on TREAT × POST is -0.108 for NCSKEW (p<0.05) and -0.078 for DUVOL (p<0.01), representing economically significant reductions of 14.50% and 16.81% of one standard deviation respectively, or approximately 20% relative to baseline crash risk.

Dynamic analysis shows no pre-trends and confirms effects begin in the quarter of ICPRS implementation (Q4 2018) and persist through subsequent quarters, with coefficients increasing in magnitude: TREAT × POST(0) = -0.138 (p<0.10), TREAT × POST(1) = -0.201 (p<0.01), TREAT × POST(2) = -0.169 (p<0.05).

Results robust to: propensity score matching (1:1, 1:3 nearest neighbor, radius matching), entropy balancing, placebo tests, province-industry/province-quarter/industry-quarter fixed effects, weekly-based crash measures, limit-adjusted returns, annual-level analysis, and expanded samples.

## Mechanisms Identified

> **Paper claim** — The ICPRS reduces crash risk by increasing timely disclosure of bad news through two channels: (1) increasing management's perceived regulatory risk of withholding bad news, and (2) reducing managers' ability to hoard bad news.

**Channel 1 - Timely bad news disclosure**: Post-ICPRS, treatment firms show significantly increased probability and frequency of negative earnings surprises and negative profit warnings, indicating accelerated release of bad news rather than gradual accumulation.

**Channel 2 - Regulatory risk perception**: The effect is stronger for firms with weak internal governance (low board independence, weak internal controls, non-Big Four auditors), suggesting the ICPRS serves as an external governance substitute when internal mechanisms are deficient.

**Cross-sectional evidence**: Effects more pronounced for firms with stronger bad-news-hoarding incentives (measured by high information opacity, high discretionary accruals, low analyst coverage), consistent with the ICPRS specifically constraining managerial concealment behavior.

Links: [[bad-news-hoarding]], [[regulatory-oversight]], [[corporate-transparency]], [[stock-price-crash-risk]]

## Methods and Measures

**Crash risk measures**: (1) NCSKEW: negative conditional skewness of firm-specific weekly returns; (2) DUVOL: ratio of standard deviation of down-week returns to up-week returns. **Alternative measures**: crash dummy (daily return <-3.2 SD), NCSKEW2/DUVOL2 excluding cash dividends, NCSKEW_W/DUVOL_W (weekly), NCSKEW3/DUVOL3 (limit-adjusted), annual measures NCSKEW_Y/DUVOL_Y.

**Empirical specification**: Logit/OLS regression with TREAT × POST interaction, controlling for lagged crash risk, firm size, leverage, ROA, growth, Tobin's Q, stock returns, return volatility, turnover, opacity, SOE status, and top-10 shareholder concentration. Firm and year-quarter fixed effects. Standard errors clustered at firm level.

Links: [[stock-price-crash-risk]], [[bad-news-hoarding]], [[difference-in-differences]]

## Concepts Engaged

**Stock price crash risk**: The risk that accumulated bad news is released suddenly, causing extreme negative returns. Measured by third-moment (skewness) of return distribution. **Bad news hoarding**: Managers' strategic concealment of negative information to protect private benefits, avoid price volatility, or preserve career concerns. **Regulatory technology (RegTech)**: Digital tools using machine learning, data mining, and text analysis to enhance regulatory information processing. **Corporate transparency**: The quality and timeliness of information disclosure to outside stakeholders.

Links: [[stock-price-crash-risk]], [[bad-news-hoarding]], [[RegTech]], [[corporate-transparency]]

## Connection to Debates

> **Paper claim** — This paper shows that opaque, algorithm-driven supervisory technology can reduce crash risk through detection effects, contrasting with Ni et al. (2021) who find that transparent disclosure technology (EDGAR) increases crash risk through liquidity effects.

Contributes to debates on how technology-enabled regulation affects corporate disclosure behavior. Unlike XBRL or EDGAR that lower information costs for public users and may increase managers' withholding incentives (Ni et al., 2021), the ICPRS operates behind a regulatory veil—firms cannot observe or predict which indicators trigger scrutiny. This opacity makes concealment riskier. The finding diverges from prior studies showing information technology can inadvertently encourage non-disclosure (Ni et al., 2021) or have ambiguous effects depending on market liquidity channels. Tests confirm the ICPRS does not operate through liquidity or earnings response coefficient changes, distinguishing regulatory monitoring from market-based information dissemination mechanisms.

Links: [[RegTech-effectiveness]], [[disclosure-technology-vs-surveillance-technology]]

## Theoretical / Empirical Significance

First evidence linking regulatory technology adoption to stock price crash risk, extending crash risk literature beyond rule-based institutional changes (IFRS, XBRL, expanded auditor reports, comment letters) to algorithm-driven surveillance. Demonstrates that supervisory technologies influence managerial behavior through detection risk rather than information dissemination. The governance substitution findings (stronger effects with weak internal governance) suggest RegTech can partially compensate for deficient firm-level monitoring. Informs debate on optimal regulatory technology design: opaque algorithmic systems may deter misconduct more effectively than transparent disclosure platforms when enforcement credibility is high.

## Notes and Caveats

The study cannot directly observe whether the ICPRS specifically flags bad-news hoarding or which of the 441 indicators and 630 rules drive the effect. Crash risk measures based on quarterly data may miss within-quarter bad news releases. The short event window (3 quarters before/after) limits assessment of long-run effects or adaptation behavior. Results reflect the SZSE context where the ICPRS complements existing manual review processes; effects may differ in settings with weaker baseline enforcement. External validity beyond China's regulatory environment (where exchanges conduct frontline oversight and regulators have strong disciplinary power) is uncertain. The paper does not examine whether crash risk reduction reflects improved governance or merely shifted timing of bad news disclosure. Alternative explanation tests (liquidity, ERC) are limited to available proxies. The study cannot rule out confounding effects from other concurrent regulatory initiatives in China's capital markets. Subsample analyses (weak governance, high opacity) are correlational and may reflect selection rather than treatment heterogeneity.
