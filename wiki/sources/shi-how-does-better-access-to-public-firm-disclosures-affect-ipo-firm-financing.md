---
title: "How Does Better Access to Public Firm Disclosures Affect IPO Firm Financing?"
type: source
authors:
  - Shi, Shawn Xiaofeng
year: 2022
slug: shi-how-does-better-access-to-public-firm-disclosures-affect-ipo-firm-financing
tags:
  - IPO-underpricing
  - EDGAR
  - information-asymmetry
  - peer-effects
  - valuation
  - disclosure
  - going-public
raw_markdown: "[[raw_markdown/papers/shi-how-does-better-access-to-public-firm-disclosures-affect-ipo-firm-financing]]"
status: canonical
---

## Research Question

How does improved access to public peer firm disclosures affect IPO underpricing? This dissertation examines whether the EDGAR system's reduction in information access costs influences the pricing of initial public offerings through better comparability with existing public firms. The central question is whether investors' ability to easily access peer company information reduces the valuation uncertainty that drives IPO underpricing.

## Model/Design

The empirical strategy exploits the staggered rollout of EDGAR from 1993 to 1996 to create variation in the accessibility of peer firm disclosures at the time of each IPO. The key insight is that an IPO's information environment depends not only on the IPO firm's own disclosures but also on the availability of information about comparable public firms.

The identification strategy uses peer-level variation: for each IPO, the author constructs a measure of what fraction of that IPO's peer firms (defined by industry and size) have adopted EDGAR at the IPO date. This creates variation even among IPOs occurring on the same date, as different IPOs have different peer groups with different EDGAR exposure.

**Empirical specification:**
- Dependent variable: IPO underpricing (first-day return)
- Key independent variable: Fraction of peer firms on EDGAR at IPO date
- Controls: IPO firm characteristics, market conditions, underwriter quality
- Fixed effects: Year-month, industry
- Identification: Peer EDGAR adoption timing driven by SEC's predetermined rollout schedule

## Main Results

**Main findings:**
- IPO underpricing decreases by approximately 2.9 percentage points when moving from zero to full peer EDGAR adoption
- Effect is economically meaningful: average underpricing is ~15% in sample, so result represents ~19% reduction
- Results robust to various peer group definitions and control specifications

**Cross-sectional heterogeneity:**
- Effect larger for IPOs with higher ex-ante information asymmetry (smaller firms, younger firms, high-tech industries)
- Stronger effect when peers are more comparable (same industry, similar size)
- More pronounced for IPOs with less reputable underwriters (suggesting underwriters use peer information)

**Timing:**
- Effect emerges starting when first few peers adopt EDGAR, not requiring full peer adoption
- Persistent: effect remains in years after EDGAR completion

## Mechanisms Identified

1. **Valuation uncertainty reduction**: Easier access to peer financial information helps investors benchmark IPO valuations, reducing uncertainty about appropriate pricing

2. **Information production by intermediaries**: Underwriters and analysts can more efficiently gather peer information to inform IPO pricing and research reports

3. **Investor learning**: Both institutional and retail investors can compare IPO firms to public peers more easily, improving price discovery

4. **Due diligence efficiency**: Lower costs of peer information gathering allow more thorough valuation analysis without increasing transaction costs

Evidence for mechanisms:
- Analyst forecast dispersion decreases for IPOs with more peer EDGAR coverage
- Trading volume patterns suggest improved information incorporation
- Underpricing reduction concentrated in components related to uncertainty (not predictable underpricing)

## Methods and Measures

**Key Variables:**
- **IPO underpricing**: (First closing price - Offer price) / Offer price
- **Peer EDGAR adoption**: Fraction of peer firms on EDGAR at IPO date
- **Peer group definition**: Firms in same 3-digit SIC, similar size (market cap within 25-400% of predicted IPO firm value)

**Identification Strategies:**
1. Baseline DID with peer-level variation
2. Instrumental variable: Average distance from peer firms' headquarters to SEC reading rooms (pre-EDGAR information access costs)
3. Matched sample analysis (match on observable characteristics)
4. Placebo tests using non-peer firms' EDGAR status

**Control Variables:**
- Firm characteristics: Sales, age, venture backing, assets, leverage
- Offering features: Proceeds, underwriter reputation, number of underwriters
- Market conditions: Market returns, IPO market heat, NASDAQ indicator
- Information environment: Analyst coverage, institutional ownership

**Data Sources:**
- IPO data from SDC Platinum
- EDGAR adoption dates from SEC releases
- Firm financials from Compustat
- Stock returns from CRSP
- Underwriter data from Jay Ritter's database
- Sample: US IPOs 1993-1996

## Concepts Engaged

- **IPO underpricing**: Phenomenon where IPOs are systematically priced below their first-day trading value; average "money left on the table"
- **Information asymmetry in IPOs**: Gap between what IPO firms/insiders know vs. what outside investors know; major driver of underpricing
- **Peer effects in valuation**: Use of comparable firm information to benchmark valuations
- **EDGAR system**: SEC electronic filing platform making disclosures freely accessible, reducing information gathering costs
- **Price discovery**: Process by which market determines asset value through information aggregation
- **Valuation uncertainty**: Investor disagreement or lack of confidence about firm value

## Connection to Debates

**IPO underpricing theories:**
Provides evidence for information-based theories (uncertainty, asymmetric information) over behavioral explanations (sentiment, irrational exuberance). Shows underpricing responds to information environment improvements.

**Peer disclosure effects:**
Contributes to growing literature on externalities of disclosure: one firm's disclosure affects valuations of other firms. Shows peer disclosure accessibility matters, not just own-firm disclosure.

**Information vs. contracting theories:**
Results favor information-based explanations of underpricing over contracting/agency stories (like underwriter conflicts of interest), since peer information availability is orthogonal to IPO firm-underwriter relationships.

**Technology and information frictions:**
Demonstrates that information technology infrastructure (EDGAR) has real economic effects by reducing information frictions, contributing to literature on IT's economic impacts.

**Measuring information asymmetry:**
Uses EDGAR adoption as a continuous, objective measure of information environment changes, addressing measurement challenges in information asymmetry research.

## Theoretical/Empirical Significance

**Theoretical Contributions:**
- Extends IPO underpricing literature by highlighting peer information environment as determinant
- Contributes to understanding of how public disclosure infrastructure affects primary markets
- Provides micro-foundation for how information costs influence asset pricing

**Empirical Contributions:**
- Novel identification strategy using peer-level EDGAR variation
- First study to link EDGAR to IPO outcomes through peer channel
- Rich heterogeneity analysis revealing when peer information matters most
- Multiple identification approaches (DID, IV, matching) all pointing to consistent conclusions

**Policy Implications:**
- Supports public investment in disclosure infrastructure (electronic filing systems, databases)
- Suggests disclosure policy should consider externalities and ecosystem effects
- Implies coordination in disclosure timing/format can enhance overall market functioning
- Highlights benefits of disclosure even for non-disclosing firms

## Notes and Caveats

- **Sample period**: 1993-1996 US IPOs during EDGAR rollout; different IPO market conditions today
- **Peer definition**: Results somewhat sensitive to how peers are defined (industry classification, size bands); no single "correct" definition
- **EDGAR as bundled treatment**: EDGAR improved timeliness, accessibility, and format simultaneously; difficult to isolate which dimension matters most
- **Partial equilibrium**: Analyzes effect on IPO pricing holding IPO decision fixed; doesn't examine whether EDGAR affects which firms go public or timing
- **Mechanism identification**: Multiple mechanisms likely operate simultaneously; empirical tests provide suggestive evidence but can't definitively isolate channels
- **Selection concerns**: Even with predetermined EDGAR rollout, peer composition could be endogenous if related to IPO characteristics
- **External validity**: US institutional setting with specific IPO underpricing norms; effects may differ in other countries
- **Long-run effects**: Focuses on first-day underpricing; doesn't examine longer-term outcomes (long-run returns, survival)
- **Other outcomes**: Doesn't analyze effects on IPO proceeds, ownership dilution, or other offering terms beyond underpricing
