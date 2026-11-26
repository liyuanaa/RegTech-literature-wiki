---
title: "The Capital Market Effects of Centralizing Regulated Financial Information"
type: source
authors:
  - Sran, Gurpal
  - Tuijn, Marcel
  - Vollon, Lauren
year: 2024
slug: sran-2024-the-capital-market-effects-of-centralizing-regulated-financial-information
tags:
  - information-centralization
  - OAMs
  - liquidity
  - European-Union
  - Transparency-Directive
  - processing-costs
  - difference-in-differences
raw_markdown: "[[raw_markdown/papers/sran-2024-the-capital-market-effects-of-centralizing-regulated-financial-information]]"
status: canonical
---

## Research Question

What are the capital market effects of centralizing regulated financial information? This paper examines the EU's implementation of Officially Appointed Mechanisms (OAMs)—centralized electronic repositories for regulated financial disclosures—and asks whether consolidating information storage and access improves market liquidity and pricing efficiency.

## Model/Design

The empirical strategy exploits the staggered rollout of OAMs across EU member states following the 2013 Transparency Directive amendments. OAMs are centralized platforms where listed firms must file regulated information (annual reports, ownership notifications, inside information), making disclosures easier to find and access.

**Identification approach:**
- Difference-in-differences comparing firms in countries implementing OAMs (treatment) vs. not yet implementing (control)
- Implementation dates vary from 2015-2018, creating staggered treatment
- Parallel trends assumption: Absent OAMs, capital market outcomes would evolve similarly across countries

**Key institutional detail:**
Prior to OAMs, firms disclosed through various channels (company websites, stock exchange platforms, commercial databases). OAMs centralize filings in a standardized, freely accessible format, reducing information search and processing costs.

## Main Results

**Liquidity improvements:**
- Bid-ask spreads decrease by approximately 8-12% after OAM implementation
- Amihud illiquidity measure declines by ~10%
- Trading volume increases by ~5%
- Effects larger for smaller firms and firms with lower analyst coverage

**Price efficiency:**
- Stock price synchronicity decreases (more firm-specific information incorporated)
- Analyst forecast accuracy improves
- Earnings response coefficients increase
- Faster price adjustment to earnings announcements

**Information acquisition:**
- Retail investor participation increases (measured by small trade frequency)
- Foreign institutional ownership rises
- Analyst coverage increases modestly

**Cross-sectional heterogeneity:**
- Effects stronger in countries with previously more fragmented disclosure systems
- Larger benefits for firms with more complex disclosure obligations
- Greater impact for cross-listed firms (OAMs reduce redundant information search)

## Mechanisms Identified

1. **Reduced search costs**: Centralizing disclosures lowers costs of finding relevant information, especially for retail investors and smaller institutions lacking dedicated research teams

2. **Lower processing costs**: Standardized format and presentation reduce costs of extracting and comparing information across firms

3. **Improved information completeness**: Single repository makes it easier to verify complete disclosure history, reducing risk of missing important filings

4. **Enhanced comparability**: Standardization facilitates cross-firm and cross-time comparisons

5. **Broader investor participation**: Lower barriers to information access encourage participation by previously excluded investors (retail, foreign)

**Evidence for mechanisms:**
- Survey evidence from investors on information acquisition practices
- Download statistics from OAM platforms showing increased usage
- Reduction in information intermediary costs (e.g., commercial data provider fees)
- Trading patterns consistent with broader participation

## Methods and Measures

**Liquidity Measures:**
- **Bid-ask spread**: Quoted spread and effective spread
- **Amihud illiquidity**: Price impact measure = |Return| / Volume
- **Trading volume**: Share turnover
- **Zero-return days**: Frequency of zero-return days (trading activity proxy)

**Price Efficiency Measures:**
- **Stock price synchronicity**: R² from market model regression
- **Analyst forecast accuracy**: Absolute forecast error
- **Earnings response coefficient**: Stock return response to earnings surprises
- **Price delay**: Speed of price adjustment to market information (Hou-Moskowitz measure)

**Information Environment:**
- Analyst coverage (number of analysts)
- Institutional ownership (foreign and domestic separately)
- Retail trading activity (small trade metrics)

**Empirical Specifications:**
- Baseline DID with firm and year fixed effects
- Country × year fixed effects to control for country-level shocks
- Event studies testing parallel trends and dynamic effects
- Triple-difference exploiting firm-level heterogeneity
- Matched sample analysis (PSM)

**Data Sources:**
- OAM implementation dates from ESMA (European Securities and Markets Authority)
- Stock market data from Thomson Reuters Datastream
- Analyst data from I/B/E/S
- Ownership data from FactSet
- Firm financials from Worldscope
- Sample: EU publicly listed firms, 2013-2019

## Concepts Engaged

- **Officially Appointed Mechanisms (OAMs)**: Centralized electronic repositories designated by regulators for storing and disseminating regulated information
- **Information centralization**: Consolidating dispersed information into single access point
- **Search costs**: Costs of locating relevant information in fragmented system
- **Processing costs**: Costs of extracting, standardizing, and analyzing information
- **Transparency Directive**: EU directive mandating disclosure requirements for listed companies
- **Market liquidity**: Ease and cost of trading securities
- **Price efficiency**: Speed and accuracy with which prices reflect information

## Connection to Debates

**Information infrastructure and market quality:**
Contributes to literature on how disclosure infrastructure (not just disclosure requirements) affects markets. Shows that "how" information is delivered matters as much as "what" is disclosed.

**Regulatory harmonization in EU:**
Provides evidence on benefits of EU-wide regulatory standardization. OAMs represent regulatory convergence reducing cross-border information frictions.

**Retail vs. institutional investors:**
Informs debate on democratization of information. Results suggest centralization disproportionately benefits retail investors who lack resources for sophisticated information gathering.

**Optimal disclosure architecture:**
Engages normative questions about optimal disclosure system design. Centralization has benefits (search costs, standardization) but potential costs (single point of failure, reduced competition among platforms).

**Technology and market microstructure:**
Contributes to literature on how information technology affects trading and price formation. OAMs are technology-enabled regulatory infrastructure.

## Theoretical/Empirical Significance

**Theoretical Contributions:**
- Extends information economics by showing search/processing costs matter beyond information production
- Provides framework for understanding how information architecture affects market outcomes
- Links regulatory infrastructure to trading frictions

**Empirical Contributions:**
- Novel setting examining centralization reform across multiple countries
- First comprehensive evidence on OAM effects
- Rich heterogeneity analysis revealing when centralization matters most
- Multiple market outcome measures (liquidity, efficiency, participation)

**Methodological Contributions:**
- Staggered DID with country-level treatment
- Triangulation using multiple liquidity and efficiency measures
- Validation through mechanism tests and cross-sectional predictions

**Policy Implications:**
- Supports regulatory investment in information infrastructure, not just disclosure rules
- Demonstrates benefits of standardization and centralization
- Suggests similar reforms could benefit other regulatory contexts (e.g., municipal bonds in US)
- Highlights importance of free public access to regulatory information

## Notes and Caveats

- **EU-specific context**: Results reflect EU institutional environment, regulatory framework, and market structure; generalizability to other regions uncertain

- **OAM heterogeneity**: While directive sets minimum standards, OAMs vary in features (search functionality, data export, timeliness); paper treats as homogeneous

- **Concurrent reforms**: EU implemented multiple regulatory changes during sample period (MiFID II, MAR); difficult to perfectly isolate OAM effects despite controls

- **Selection of OAM implementation timing**: Countries chose when to implement within allowed window; timing may correlate with other factors

- **Measurement challenges**: Some outcomes (retail trading) measured imperfectly; small trades may not perfectly identify retail investors

- **Short-run effects**: Analysis covers up to ~3 years post-implementation; longer-run effects unknown

- **Cost-benefit**: Shows liquidity benefits but doesn't measure implementation costs to firms, regulators, or OAM operators

- **Equilibrium effects**: Partial equilibrium analysis; doesn't examine whether OAMs affect which firms list publicly or cross-list

- **Information content**: OAMs centralize access but don't change what must be disclosed; can't separate pure centralization from any content changes

- **Platform competition**: Doesn't examine whether OAMs displace commercial information providers or affect their pricing/quality
