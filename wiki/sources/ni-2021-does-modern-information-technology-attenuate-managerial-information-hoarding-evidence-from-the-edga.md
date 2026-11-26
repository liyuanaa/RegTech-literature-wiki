---
title: "Does Modern Information Technology Attenuate Managerial Information Hoarding? Evidence from the EDGAR Implementation"
type: source
authors:
  - Ni, Xiaoran
  - Wang, Ye
  - Yin, David
year: 2021
slug: ni-2021-does-modern-information-technology-attenuate-managerial-information-hoarding-evidence-from-the-edga
tags:
  - EDGAR
  - information-hoarding
  - crash-risk
  - disclosure-technology
  - managerial-incentives
raw_markdown: "[[raw_markdown/papers/ni-2021-does-modern-information-technology-attenuate-managerial-information-hoarding-evidence-from-the-edga]]"
status: canonical
---

# Does Modern Information Technology Attenuate Managerial Information Hoarding? Evidence from the EDGAR Implementation (2021)

> **Paper claim** — Faster dissemination of corporate disclosures through EDGAR increases firms' future stock price crash risk by magnifying managers' incentives to withhold bad news, contrary to expectations that improved information access would reduce information hoarding.

Raw markdown: [[raw_markdown/papers/ni-2021-does-modern-information-technology-attenuate-managerial-information-hoarding-evidence-from-the-edga]]

## Research Question

Does modern information technology attenuate or exacerbate managerial information hoarding? Specifically, how does the implementation of the EDGAR system affect managers' incentives to withhold bad news from the public, as measured by future stock price crash risk?

## Model / Experimental Design

The study employs a difference-in-differences design exploiting the staggered implementation of EDGAR across 10 phase-in groups from April 1993 to May 1996. The main specification is:

Crash_{i,t+1} = β_0 + β_1 EDGAR_{i,t} + γCONTROL_{i,t} + τ_t + μ_i + ε_{i,t+1}

Where:
- Crash_{i,t+1} is stock price crash risk measured by NCSKEW, DUVOL, or EXSIGMA
- EDGAR_{i,t} is an indicator equal to 1 if the firm is subject to mandatory EDGAR filing
- Controls include: lagged NCSKEW, detrended turnover (DTURN), return volatility (SIGMA), past returns (RET), firm size, market-to-book, leverage, ROA, and accounting quality (ACCM)
- Firm and year fixed effects included

Sample: 5,736 firms, 27,598 firm-year observations from 1990-1998 (3 years before first adoption to 3 years after last adoption).

## Main Results

**Main crash risk effects:**
- EDGAR adoption increases NCSKEW by 0.085 (t=5.27), representing 8.4% of one standard deviation
- Effect persists in matched sample analysis: coefficient of 0.073 (t=2.50)
- Alternative measures: DUVOL increases by 0.066 (8.0% of std dev), EXSIGMA by 0.034 (4.8% of std dev)

**Dynamic timing results:**
- Pre-treatment coefficients (EDGAR(-2), EDGAR(-1)): positive but insignificant (0.038-0.058)
- Post-treatment coefficients all positive and significant:
  - EDGAR(0): 0.107*** (t=2.61)
  - EDGAR(+1): 0.093** (t=2.07)
  - EDGAR(2+): 0.144*** (t=3.06)
- Impact grows over time and is long-lasting

**Channel evidence:**
- Stock liquidity increases: ILLIQ decreases by -0.455 (t=-2.42), TURNOVER increases by 0.009 (t=4.50)
- Path analysis: liquidity explains 2.72% (ILLIQ) to 7.90% (TURNOVER) of crash risk effect
- Earnings response coefficient (ERC) increases by 0.266 (t=2.44) quarterly, reaching 0.315*** two quarters post-adoption
- Institutional ownership declines (not shown in excerpt but referenced)

**Managerial response:**
- Voluntary disclosure declines: management forecasts decrease by -0.218 (t=-12.00)
- Forecast revisions decrease by -0.122 (t=-12.19)
- Investment-price sensitivity declines, coefficient on Q×Post: -1.619 (t=-3.78)

## Mechanisms Identified

> **Paper claim** — EDGAR increases crash risk through two channels: (1) increased stock liquidity attracts transient institutional investors focused on short-term performance, and (2) heightened investor reliance on and market reactions to public disclosures magnify the marginal benefits of withholding bad news.

**Liquidity channel:**
Improved information access increases liquidity, attracting short-term focused investors who place excessive emphasis on quarterly performance. This pressures managers to meet short-term targets, increasing bad news hoarding incentives.

**Disclosure reliance channel:**
When investors respond more strongly to earnings surprises (higher ERC), the potential stock price impact of bad news increases. This magnifies managers' incentives to delay disclosing negative information, as the eventual release triggers larger price drops.

Links: [[information-hoarding]], [[crash-risk]], [[liquidity]], [[managerial-incentives]]

## Methods and Measures

**Crash risk measures:**
- NCSKEW (negative conditional skewness): negative of third moment of weekly excess returns scaled by cubed standard deviation
- DUVOL (down-to-up volatility): log ratio of standard deviation in "down weeks" to "up weeks"
- EXSIGMA (extreme sigma): negative of worst deviation from mean firm-specific return divided by standard deviation

**Weekly returns model:**
r_{i,τ} = α_i + Σγ_k r_{m,τ+k} + ε_{i,τ} (k = -2, -1, 0, +1, +2)

Includes lead and lag terms to control for nonsynchronous trading (Dimson 1979).

**Propensity score matching:**
- Stacked cohort approach (Gormley and Matsa 2011)
- Each EDGAR implementation treated as separate shock
- Controls matched on firm characteristics one year before treatment
- Matching reduces sample to 15,256 observations

**Path analysis:**
Structural equation model separating direct and mediated effects through liquidity measures.

Links: [[event-study]], [[crash-risk-measurement]], [[propensity-score-matching]]

## Concepts Engaged

**Stock price crash risk:**
The tendency for large negative returns to occur with greater frequency than predicted by normal distribution. Attributed to managers' accumulation and eventual revelation of bad news.

**Information hoarding:**
Managers' strategic withholding of negative information to protect reputation, compensation, and career concerns. Accumulated bad news eventually reaches a tipping point where it must be disclosed, causing crashes.

**Modern information technology:**
Technologies that reduce information processing costs, enable timely information release, and allow outsiders to produce information more efficiently (EDGAR, XBRL, online platforms).

**Transient vs. dedicated institutional investors:**
Transient investors focus on short-term performance and trade frequently, while dedicated investors take long-term stakes and monitor management. EDGAR-induced liquidity attracts more transient investors.

Links: [[information-asymmetry]], [[market-microstructure]], [[corporate-governance]]

## Connection to Debates

> **Paper claim** — The study shows modern information technology has an unintended consequence: while improving information access and market transparency, it simultaneously exacerbates managers' bad news hoarding behavior, creating a tradeoff regulators must consider.

**Competing perspectives:**
- **H1 (Attenuation):** Better information access facilitates external monitoring, enables block formation, and allows investors to respond quickly to SEC filings, reducing managers' ability to hide bad news
- **H2 (Exacerbation):** Supported by the data. Lower acquisition costs increase liquidity and attract transient investors; higher market reactions increase marginal benefits of hoarding
- **H3 (No effect):** Public information dissemination may not affect private information hoarding

The findings align with Li and Zhang (2015) showing managers make disclosures less readable when price reactions increase, and Kim et al. (2019) on complex financial reports withholding information.

Links: [[disclosure-regulation]], [[regulatory-technology]], [[unintended-consequences]]

## Theoretical / Empirical Significance

**Key contributions:**
1. First study to show modern information technology can increase rather than decrease information asymmetry problems
2. Identifies specific mechanisms (liquidity and ERC channels) through which technology affects managerial incentives
3. Documents real effects: managers reduce voluntary disclosure and become less responsive to price signals
4. Uses clean quasi-natural experiment with staggered implementation for identification

**Reconciling prior evidence:**
- Complements Gao and Huang (2020): EDGAR helps retail investors acquire information but hurts overall market informativeness
- Consistent with Bird et al. (2021): managers learn less from prices post-EDGAR
- Shows technology's impact depends on which aspect of information environment is studied

**Policy implications:**
Regulators promoting information technology for investor protection should consider unintended effects on managerial behavior. Benefits must be weighed against costs of increased crash risk and reduced market informativeness.

## Notes and Caveats

**Limitations:**
1. Sample period 1990-1998 stops before tech bubble to avoid confounding, but limits generalizability to modern era
2. Crash risk attributed to private information hoarding; EDGAR presumably doesn't affect access to private information directly, raising questions about full mechanism
3. Cannot directly observe managerial hoarding decisions—must infer from crash risk
4. Focus on one dimension of market quality (crash risk); EDGAR may improve other dimensions

**Identification concerns addressed:**
- Pesaran CD test rejects weak cross-sectional dependence (CD statistics 170-207)
- Dynamic timing tests support parallel trends assumption
- Results robust to: excluding transitional filers (CF-01), excluding paid-access period (CF-01 to CF-04), excluding post-1993 IPOs, additional fixed effects (state×year, industry×year, incorporation×year)
- Propensity score matching confirms treatment effects not driven by firm characteristic differences

**Endogeneity of EDGAR adoption:**
SEC deliberately assigned small firms to later groups to allow adjustment time (Release No. 33-6944, July 1992). The PSM approach addresses concerns about non-random assignment by matching on pre-treatment characteristics.

**Sample construction choices:**
- Uses 3-year windows around implementation to balance identification and noise
- Results robust to alternative window lengths (1990-1999, 1991-1998, 1992-1997)
- Winsorizes continuous variables at 1st and 99th percentiles; crash measures at 5th and 95th
