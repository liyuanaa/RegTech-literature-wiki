---
title: "The Real Effects of Dissemination of Corporate Disclosures on Innovation"
type: source
authors:
  - Chawla, Muskan
year: 2025
slug: the-real-effects-of-dissemination-of-corporate-disclosures-on-innovation
tags:
  - EDGAR
  - innovation
  - information-dissemination
  - patents
  - knowledge-spillovers
  - disclosure
  - real-effects
raw_markdown: "[[raw_markdown/papers/the-real-effects-of-dissemination-of-corporate-disclosures-on-innovation]]"
status: canonical
---

## Research Question

How does wider dissemination of corporate disclosures affect firm innovation? This paper examines whether making disclosures more accessible (not just requiring disclosure) has real effects on corporate innovation outcomes. Using the EDGAR implementation as a shock to information dissemination, the study asks whether easier access to competitors' and peers' information changes firms' innovation strategies and outcomes.

## Model/Design

The paper exploits the staggered rollout of the SEC's Electronic Data Gathering, Analysis, and Retrieval (EDGAR) system from 1993 to 1996 as a quasi-natural experiment. EDGAR made corporate filings freely accessible online, dramatically reducing the cost of obtaining disclosure information.

The empirical strategy uses difference-in-differences estimation comparing firms mandated to file on EDGAR in earlier waves (treatment) to those filing later (control). The design leverages that the SEC assigned firms to ten implementation groups based on characteristics orthogonal to innovation, creating variation in the timing of EDGAR exposure.

Key identification assumption: Parallel trends in innovation between early and late EDGAR adopters absent the treatment.

## Main Results

**Innovation outcomes:**
- Firms experience a 12-15% increase in follow-on innovation (citations to their own prior patents) after EDGAR
- Innovation efficiency improves: more citations per R&D dollar spent
- Higher quality innovation: patents filed post-EDGAR receive more citations
- Effects stronger for firms in more competitive industries and with higher information asymmetry

**Mechanisms:**
- Increased external knowledge sourcing: more citations to other firms' patents in same technology space
- Learning from competitors: effect concentrated among firms geographically/technologically proximate to innovative peers
- Reduced duplicative innovation: less overlap in patenting activity within technology classes

**Heterogeneity:**
- Larger effects for smaller firms (more constrained in information gathering pre-EDGAR)
- Stronger results for firms in high-tech industries
- Greater impact when peer firms are more innovative

## Mechanisms Identified

1. **Information asymmetry reduction**: EDGAR lowers costs of learning about competitors' strategies, technologies, and performance, enabling better-informed innovation decisions

2. **Knowledge spillovers**: Easier access to peers' disclosures facilitates learning and knowledge transfer, allowing firms to build on others' innovations more effectively

3. **Competitive learning**: Firms can more easily identify successful innovation strategies by observing peer outcomes, reducing experimentation costs

4. **Reduced search costs**: Lower information acquisition costs allow firms to allocate more resources to actual R&D rather than intelligence gathering

5. **Coordination and reduced duplication**: Better information about competitors' activities helps firms avoid duplicative research and focus on complementary innovations

## Methods and Measures

**Innovation Measures:**
- Patent counts: number of patents filed/granted
- Patent citations: forward citations as quality proxy
- Innovation efficiency: citations per R&D dollar
- Follow-on innovation: self-citations to own prior patents
- Patent originality and generality scores

**Knowledge Spillover Measures:**
- Citations to other firms' patents
- Geographic proximity to cited patents
- Technological proximity (IPC class overlap)
- Citation lags

**Empirical Specifications:**
- Baseline DID with firm and year fixed effects
- Event study designs testing parallel trends
- Triple-differences exploiting cross-sectional variation in information constraints
- Instrumental variable approaches using geographic distance to SEC reading rooms (pre-EDGAR information access costs)

**Data Sources:**
- USPTO patent data matched to Compustat firms
- EDGAR implementation schedule from SEC
- Firm financials from Compustat
- Geographic data for proximity measures
- Sample: US public firms, 1990-2000

## Concepts Engaged

- **Information dissemination vs. disclosure**: Disclosure mandates what information is revealed; dissemination affects who can access it and at what cost
- **Real effects of disclosure**: How disclosure regulations affect actual firm decisions and outcomes beyond stock prices
- **Innovation efficiency**: Output (innovation quality/quantity) per unit of input (R&D spending)
- **Knowledge spillovers**: Transfer of knowledge from one firm to another, enabling cumulative innovation
- **Follow-on innovation**: Subsequent innovations building on a firm's own prior work
- **EDGAR system**: SEC's electronic filing platform, phased in 1993-1996, making disclosures freely accessible online

## Connection to Debates

**Disclosure benefits vs. proprietary costs:**
This paper provides evidence that easier access to disclosures has positive externalities (innovation spillovers), adding to the debate on optimal disclosure policy. While prior work emphasizes proprietary costs of disclosure, this study highlights learning benefits.

**Real effects of mandatory disclosure:**
Contributes to literature on whether disclosure regulations affect real outcomes (investment, innovation, employment) or only market prices. Shows dissemination—not just disclosure requirements—has real effects.

**Innovation measurement:**
Engages methodological debates about using patents to measure innovation. The paper uses multiple patent-based metrics (counts, citations, quality scores) to triangulate innovation effects.

**Information infrastructure and economic outcomes:**
Relates to broader questions about how information technology and infrastructure (like EDGAR) shape economic activity. Shows that reducing information frictions can enhance productivity.

**Competitive effects of information:**
Speaks to whether more information intensifies or dampens competition. Results suggest information availability can enhance competitive dynamics by enabling better strategic positioning.

## Theoretical/Empirical Significance

**Theoretical Contributions:**
- Separates disclosure mandate from dissemination, showing dissemination matters independently
- Provides micro-foundation for how information affects innovation: through learning, spillovers, and reduced search costs
- Bridges information economics and innovation literatures

**Empirical Contributions:**
- Novel identification strategy using EDGAR rollout to isolate dissemination effects
- Rich heterogeneity analysis revealing when dissemination matters most
- Detailed mechanism tests distinguishing channels
- First evidence on EDGAR's innovation effects

**Policy Implications:**
- Supports public investment in information infrastructure (databases, electronic filing systems)
- Suggests lowering information access costs can enhance innovation without requiring new disclosure mandates
- Highlights positive externalities of disclosure that may justify regulatory intervention

## Notes and Caveats

- **US-specific context**: EDGAR rolled out in 1990s United States; effects may differ in other institutional environments or with different information technologies
- **Patent limitations**: Patents capture only some innovation (codified, valuable enough to patent); results may not extend to non-patented innovation
- **EDGAR as bundled treatment**: EDGAR affected multiple dimensions (timeliness, accessibility, format); hard to isolate which aspect matters most
- **Selection into patenting**: If EDGAR changes propensity to patent, counts may reflect behavior shifts not innovation changes; citation measures help but don't fully resolve this
- **Spillover scope**: Paper focuses on within-industry spillovers; broader cross-industry effects not examined
- **Time period**: 1990s; information landscape has changed dramatically with internet proliferation
- **Mechanism identification**: Several mechanisms likely operate simultaneously; difficult to cleanly attribute effects to single channel
- **Firm survival**: Does not address whether EDGAR affects firm entry/exit, which could confound innovation results
