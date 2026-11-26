---
title: "The effect of modern information technology on corporate payout policy: Evidence from EDGAR implementation"
type: source
authors:
  - Trinh, Tri
year: 2025
slug: trinh-2025-the-effect-of-modern-information-technology-on-corporate-payout-policy-evidence-from-edgar-implemen
tags:
  - EDGAR
  - dividend-policy
  - payout-policy
  - agency-costs
  - monitoring
  - information-technology
  - difference-in-differences
raw_markdown: "[[raw_markdown/papers/trinh-2025-the-effect-of-modern-information-technology-on-corporate-payout-policy-evidence-from-edgar-implemen]]"
status: canonical
---

## Research Question

How does modern information technology affect corporate payout policy? This paper examines whether the EDGAR system's reduction in information access costs influences firms' dividend payment decisions. The study asks whether improved monitoring by minority shareholders through easier access to corporate information leads to higher dividend payouts.

## Model/Design

The empirical strategy exploits the staggered implementation of the SEC's EDGAR system from 1993 to 1996 as an exogenous shock to firms' information environments. EDGAR made corporate filings freely accessible online, dramatically reducing monitoring costs for outside investors, particularly minority shareholders.

**Identification approach:**
- Generalized difference-in-differences comparing firms mandated to file on EDGAR in earlier waves (treatment) vs. those filing later (control)
- Ten implementation groups (CF-01 through CF-10) assigned by SEC based on characteristics orthogonal to payout policy
- Sample period: 1990-1999 (three years before and after EDGAR rollout)

**Theoretical framework:**
Tests two competing hypotheses from La Porta et al. (2000):
- **Outcome hypothesis**: Better governance → higher dividends (monitoring forces payout)
- **Substitution hypothesis**: Better governance → lower dividends (governance substitutes for dividends)

## Main Results

**Primary findings:**
- Firms increase payout ratios by approximately 15% (0.121 percentage points on base of 0.829) after EDGAR adoption
- Propensity to pay dividends increases significantly
- Results support outcome hypothesis over substitution hypothesis

**Cross-sectional heterogeneity:**
- Effect larger for firms with higher ex-ante agency problems:
  - High bid-ask spread (high information asymmetry): significant effect
  - Low institutional ownership (weak monitoring): significant effect
  - Low bid-ask spread and high institutional ownership: no significant effect

**Alternative payout measures:**
- Results robust to using dividends/sales (DVC/S) and dividends/market equity (DVC/ME)
- Consistent effects on both payout level and likelihood of paying

**Timing:**
- No significant pre-trends (validates parallel trends assumption)
- Effect emerges in year of EDGAR adoption and persists afterward
- Dynamic effects show increasing magnitude over time

## Mechanisms Identified

1. **Enhanced external monitoring**: EDGAR reduces costs for minority shareholders to access and analyze firm information, increasing monitoring effectiveness

2. **Reduced agency costs**: Better monitoring constrains managers' ability to retain excess cash and invest in value-destroying projects

3. **Minority shareholder pressure**: Lower information access costs empower minority investors to demand distributions, reducing free cash flow problems

4. **Information asymmetry reduction**: More transparent information environment shifts bargaining power toward outside shareholders

**Evidence supporting mechanisms:**
- Effects concentrated among high-agency-problem firms (high bid-ask spread, low institutional ownership)
- No effect for firms with strong pre-existing monitoring (low asymmetry, high institutional ownership)
- Consistent with monitoring channel rather than signaling or other explanations

## Methods and Measures

**Payout Measures:**
- **DVC/AT**: Cash dividends on common stock / Total assets × 100
- **DVC/S**: Cash dividends / Sales × 100  
- **DVC/ME**: Cash dividends / Market value of equity × 100
- **Payer**: Binary indicator = 1 if firm pays dividends

**Agency Problem Proxies:**
- **Bid-ask spread**: Annual average of daily (ask-bid)/closing price (information asymmetry)
- **Institutional ownership**: Fraction of shares held by institutional investors (monitoring intensity)

**Empirical Specifications:**
- Baseline DID with firm and year fixed effects, clustered standard errors at firm level
- Event study testing parallel trends and dynamic effects
- Propensity score matching to address selection concerns
- Subsample analyses by agency problem proxies

**Control Variables:**
- Firm size (log total assets)
- Market-to-book ratio
- Leverage
- Profitability (ROA)
- Cash holdings
- Capital expenditure
- R&D expenditure
- Property, plant & equipment
- Firm age
- Prior year dividend payment

**Data Sources:**
- Compustat for financials and dividends
- CRSP for stock market data (bid-ask spreads)
- SEC Release No. 33-6,977 for EDGAR implementation schedule
- Sample: US public firms, 1990-1999, 35,650 firm-years

## Concepts Engaged

- **Payout policy**: Firm decisions about distributing cash to shareholders via dividends or repurchases
- **Agency costs of free cash flow**: Managers' incentive to retain cash for private benefits rather than distribute to shareholders (Jensen 1986)
- **Outcome vs. substitution models**: Competing theories about relationship between governance quality and dividends (La Porta et al. 2000)
- **Minority shareholder monitoring**: External oversight by non-controlling investors
- **Information access costs**: Barriers to obtaining and processing firm information
- **EDGAR system**: SEC electronic filing platform reducing information access costs

## Connection to Debates

**Payout policy determinants:**
Contributes evidence on monitoring as driver of dividends. Shows external information environment affects payout, complementing literature on internal governance effects.

**Information shocks and payout:**
Provides clearer evidence than prior mixed results on information shocks (IFRS studies). EDGAR's focus on minority investor access makes it particularly suited to test monitoring mechanisms.

**Agency theories of dividends:**
Supports agency-based explanation (outcome model) over signaling or behavioral theories. Cross-sectional results showing effects concentrated among high-agency firms are consistent with monitoring reducing agency costs.

**Technology and corporate finance:**
Demonstrates that information technology infrastructure has real effects on corporate financial policies, not just market prices.

**Minority shareholder rights:**
Provides evidence that empowering minority shareholders through better information access affects corporate behavior, relevant for corporate governance policy.

## Theoretical/Empirical Significance

**Theoretical Contributions:**
- Provides evidence distinguishing outcome from substitution hypothesis in payout policy
- Shows information access (not just disclosure requirements) affects corporate decisions
- Links information technology infrastructure to agency problems

**Empirical Contributions:**
- Novel application of EDGAR rollout to study payout policy
- Rich cross-sectional tests revealing mechanisms
- Multiple payout measures and robustness checks
- Addresses mixed prior evidence on information shocks and payouts

**Methodological Contributions:**
- Exploits staggered implementation with clean identification
- Propensity score matching to address selection
- Event studies validating parallel trends

**Policy Implications:**
- Supports public investment in information infrastructure to reduce agency costs
- Suggests policies enhancing minority shareholder access to information can substitute for mandatory payout rules
- Relevant for emerging markets considering dividend regulations

## Notes and Caveats

- **Sample period**: 1990-1999 during EDGAR rollout; modern information environment differs substantially with internet proliferation

- **US institutional context**: Results reflect US corporate governance system, shareholder rights, and enforcement; may not generalize to other countries

- **EDGAR as bundled treatment**: EDGAR affected multiple dimensions (timeliness, accessibility, format); difficult to isolate which aspect drives results

- **Payout vs. repurchases**: Focuses on dividends; repurchases became more prevalent later; complete payout story would include buybacks

- **Mechanism identification**: Multiple mechanisms likely operate; cross-sectional tests provide suggestive evidence but can't definitively isolate channels

- **Selection concerns**: Even with predetermined rollout, PSM analysis only controls for observables; unobservable differences may remain

- **Equilibrium effects**: Partial equilibrium analysis; doesn't examine whether EDGAR affects which firms go public or stay public

- **Financial vs. utility firms**: Excluded from sample due to different regulatory environments; results may not apply to these sectors

- **Firm survival**: Doesn't address whether EDGAR affects firm exit, which could confound results if exit correlates with payout policy

- **Long-run effects**: Analysis covers up to three years post-EDGAR completion; longer-term effects beyond sample period unknown
