---
title: "RegTech: Technology-driven compliance and its effects on profitability, operations, and market structure"
type: source
authors: ["Charoenwong, Ben", "Kowaleski, Zachary T.", "Kwan, Alan", "Sutherland, Andrew G."]
year: 2024
slug: charoenwong-2024-regtech-technology-driven-compliance-and-its-effects-on-profitability-operations-and-market-struc
tags: ["RegTech", "compliance technology", "financial regulation", "ERP systems", "market concentration", "broker-dealers", "internal controls", "complementary investments"]
raw_markdown: "[[raw_markdown/papers/charoenwong-2024-regtech-technology-driven-compliance-and-its-effects-on-profitability-operations-and-market-struc]]"
status: canonical
---

# RegTech: Technology-driven compliance and its effects on profitability, operations, and market structure (2024)

> **Paper claim** — Compliance-driven technology investments (RegTech) in response to new internal control requirements cause significant direct costs (higher IT budgets, lower profits especially at small firms) and broader consequences including complementary technology adoption for noncompliance functions, modest operational improvements (fewer customer complaints), and increased market concentration through acquisition activity.

Raw markdown: [[raw_markdown/papers/charoenwong-2024-regtech-technology-driven-compliance-and-its-effects-on-profitability-operations-and-market-struc]]

## Research Question

How do compliance-driven technology investments (RegTech) affect financial institutions' profitability, operations, and market structure? The paper examines firms' responses to new internal control requirements and investigates whether these mandated investments have broader consequences beyond compliance costs.

## Model / Experimental Design

The study exploits 2014 amendments to Securities Exchange Act Rule 17a-5, which required certain U.S. broker-dealers (BDs) to report on internal controls over compliance with capitalization and customer asset segregation rules:

- **Setting**: Rule 17a-5 amendments (passed 2013, effective for fiscal years ending June 1, 2014+) apply only to "carrying" BDs (those maintaining custody of customer assets), providing natural control group of "noncarrying" BDs
- **Sample**: 17,810 BD-year observations from 3,086 unique BDs (2010-2017); data from FINRA, BrokerCheck, Aberdeen Computer Intelligence Database, BuiltWith, Revelio
- **Identification**: Difference-in-differences comparing carrying vs. noncarrying BDs before/after amendment, with BD fixed effects and FINRA district-by-year fixed effects
- **Specification**: $y_{i,t} = \alpha_i + \alpha_{f(i,t),t} + \beta \times \text{Post}_t \times \text{Treated}_i + \Gamma' \times X_{i,t-1} + \varepsilon_{i,t}$
- **Data sources**: Aberdeen (software/hardware), BuiltWith (website technologies), Revelio (labor demand by skill category), BrokerCheck (complaints/misconduct)

**Key measures:**
- RegTech investments: ERP adoption (extensive/intensive margin), server count, IT budget, RegTech job shares (tech-based vs. compliance-based)
- Complementary investments: Communication management software, CRM website technologies, premium website technologies
- Operations: Customer complaints (any, customer-reported misconduct, >$5000), employee misconduct incidents
- Market structure: Acquisition activity, market concentration measures

## Main Results

**Direct RegTech investments (Table 2):**
- Carrying BDs **16.3% more likely** to adopt ERP for first time post-amendment (almost 60% lacked ERP pre-amendment; 22% of this group adopted by 2017)
- **19% increase** in number of servers (Poisson specification coefficient 0.189)
- RegTech jobs increase significantly; tech-based RegTech jobs up by one-sixteenth of mean
- Traditional compliance roles show insignificant increase

**Profitability consequences (Table 3):**
- **IT budgets increase 24%** for carrying BDs
- **Profits decline 14%** (approximately one-third of pre-amendment average)
- Effects **highly heterogeneous by size**:
  - Large BDs (>90th percentile headcount): insignificant 4% IT budget increase, no profit decline
  - Small BDs (<90th percentile): **29% IT budget increase**, significant profit decline
- Profit decline **larger for BDs with less sophisticated pre-amendment technology**
- Consistent with fixed compliance costs disproportionately burdening small firms

**Complementary investments (Table 4):**
- Carrying BDs **3% more likely** to adopt communication management software post-amendment
- **11% increase** in probability of adding CRM website technologies
- Significant adoption of premium website technologies
- These tools support employee monitoring, customer service, fraud detection (e.g., ThreatMetrix, Pardot, goMoxie)

**Operational effects (Table 5):**
- **Complaint likelihood declines 4 percentage points** (from 12.8% mean)
- **Customer-reported misconduct likelihood declines 3.6 percentage points** (from 9.9% mean)
- **Complaints >$5000 decline 4.3 percentage points** (from 11.8% mean)
- Effects not driven by business model differences, Dodd-Frank, or differential regulator/auditor attention
- Instrumental variable tests (using Treated×Post to instrument Tech Index) confirm complaints decline through technological investments

**COVID-19 natural experiment:**
- BDs with superior pre-pandemic technology better positioned to avoid complaints during remote work and market turmoil
- Technology's role in customer service quality validated

**Modest economic magnitude of savings:**
- Damages avoided from complaint declines are **modest**
- For smallest BDs, complaint savings represent **under one-tenth** of IT budget increase
- Suggests complementary investments important for adoption justification

**Market structure effects:**
- Amendment **significantly increased market concentration** among carrying BDs
- Linked to **heightened acquisition activity** and labor flows toward large firms
- Consistent with: (1) fixed compliance costs favoring large firms; (2) scalable benefits of additional data for large firms using more hard information (Stein 2002)

## Mechanisms Identified

> **Paper claim** — Regulation compels information systems investments that render sunk the data infrastructure required to adopt complementary software for noncompliance purposes. The nonrivalrous nature of data allows multiple corporate functions to simultaneously use RegTech investments, creating indirect technology adoption effects and modest operational benefits, but fixed compliance costs disproportionately burden small firms.

**Direct compliance channel:** Amendment mandates internal controls for moment-to-moment compliance with net capital requirements and customer asset segregation. Many carrying BDs used outdated in-house systems pre-amendment; post-amendment, they invested in ERP and servers to centralize data, improve accuracy, and provide audit trails.

**Complementary investment channel (key theoretical mechanism):**
- **Nonrivalrous nature of data**: Multiple functions can use information systems simultaneously without detracting from compliance role (Jones and Tonetti 2020)
- **Sunk infrastructure**: RegTech investments improve internal information environment, increasing return on complementary assets (Teece 1986; Brynjolfsson and Hitt 2000)
- **Rendering adoption viable**: Communication/CRM tools require high-quality information systems; compliance-driven investments render necessary input factors sunk
- **Example**: ERP allows supervisors to access employee communications combined with employee action information, enabling behavioral detection models

**Operational improvement channel:**
- Enhanced employee monitoring via digitized communications records
- Document management tools enabling AI-based analysis
- Real-time fraud detection and transaction security
- Improved customer service through better information access
- Effect modest in magnitude relative to costs

**Market structure channel:**
- **Fixed cost component**: Compliance costs have sizable fixed component (SEC 2013 comment letters); smaller BDs worst positioned to absorb
- **Differential benefits**: Large FIs use more hard information (Stein 2002); additional data has scalable benefits
- **Concentration mechanisms**: Acquisition activity increases; labor flows to large firms; small firms exit or consolidate

Links: [[RegTech]], [[complementary-investments]], [[information-systems]], [[market-concentration]]

## Methods and Measures

**Data assembly:**
- **Aberdeen Computer Intelligence Database**: Software usage by type, IT budget estimates for software/hardware/staff; survey + web-scraping + customer lists
- **BuiltWith**: Website technology adoption (cookies, chat, CRM, analytics, fraud prevention); regular internet scraping
- **Revelio**: Labor data from professional networks, job postings, reviews, H1-B; job roles classified by skills ("data," "software," "compliance," "risk management," etc.)
- **BrokerCheck (FINRA)**: Public profiles for all registered employees with complaints, proceedings, sanctions

**Treatment definition:**
- Carrying BDs: Report minimum net capital ≥$250,000 (SEA Rule 15c3-1(a)(2)) AND either clear for other BDs OR don't engage in introducing arrangements
- Validated using public/administrative sources; switching between carrying/noncarrying status extremely rare

**Identification approaches:**
- Difference-in-differences with BD and FINRA district-by-year fixed effects
- Event study plots (Fig. 1.1) showing no pre-trends, sharp post-treatment effects
- Propensity score matching (subclassification with 100 bins) on controls + product offerings
- Robustness: Drop bank affiliates, begin sample 2012 (post-Dodd-Frank), exclude mergers, use U.S. banks as alternative control group
- Size-specific trends (interaction with above-median headcount): insignificant, ruling out size effects
- Eliminate smallest/largest 1% or 5% of BDs: results robust

**Control variables:**
- Business model: Lagged log total assets, fraction employees with complaint history, log average tenure, cubic controls for employees, fraction dual-registered
- Separate linear time trend for investment advisers (different services, additional regulation)
- All continuous variables winsorized at 1% level
- Standard errors clustered by BD

Links: [[difference-in-differences]], [[propensity-score-matching]], [[event-study-design]]

## Concepts Engaged

- **RegTech**: Regulatory technology—compliance-driven investments in information technology, increasingly adopted by financial institutions
- **ERP systems**: Enterprise resource planning software integrating financials, operations, human resources; often called "central nervous system" of business
- **Complementary investments**: Assets whose return increases with presence of other assets (here: CRM/communication tools complementing compliance-driven data infrastructure)
- **Nonrivalrous data**: Multiple functions can use data simultaneously without reducing its value for other uses
- **Carrying broker-dealers**: BDs maintaining custody of customer assets, facing tighter regulation due to misappropriation/loss risks
- **Internal controls**: Processes ensuring moment-to-moment compliance with regulatory requirements (net capital, asset segregation, security counts)
- **Market concentration**: Degree to which market activity concentrated among small number of large firms

Links: [[RegTech]], [[ERP-systems]], [[broker-dealers]], [[internal-controls]], [[complementary-investments]], [[market-concentration]]

## Connection to Debates

> **Paper claim** — The study illustrates how regulation can both directly and indirectly affect technology adoption, which in turn affects noncompliance functions and market structure, raising questions about social welfare effects when compliance costs have fixed components that burden small firms disproportionately.

**FinTech and technology adoption debate**: Extends literature on technology adoption at FIs (D'Acunto et al. 2019; Crouzet et al. 2023; He et al. 2021; Kwan et al. 2021) by showing regulation drives both direct compliance technology and indirect complementary adoption. First empirical analysis of RegTech specifically.

**Complaints and misconduct debate**: Adds to literature on BD complaints (Dimmock and Gerken 2012; Egan et al. 2019, 2022) by documenting technology's role in improving service quality via employee monitoring. Relationship-based advisory business gives employees discretion; technology enhances monitoring.

**Internal controls and information environment debate**: Contributes to research on benefits from improving internal controls in response to regulation (Feng et al. 2009; Ellul and Yeramilli 2013; Shroff 2017). Shows technological advances creating new data collection opportunities strengthen linkages across compliance and noncompliance functions.

**Market structure and concentration debate**: Raises policy-relevant questions about welfare effects when regulation creates fixed costs favoring large firms. Social welfare effects complex (Carlton 2007; Covarrubias et al. 2020); paper documents concentration increase without fully evaluating welfare.

**Compliance burden debate**: Contributes to discussions about regulatory burden on small firms (echoing JOBS Act, Sarbanes-Oxley debates). Fixed compliance costs can reshape market structure even when regulation aims only to improve investor protection.

Links: [[FinTech-debate]], [[regulatory-compliance-debate]], [[market-concentration-debate]]

## Theoretical / Empirical Significance

**Theoretical contributions:**
- Demonstrates how regulation drives **indirect technology adoption** via complementary investments, not just direct compliance technology
- Shows nonrivalrous nature of data creates linkages between compliance and noncompliance functions
- Illustrates trade-off: regulation improves controls/monitoring but imposes fixed costs that reshape market structure

**Empirical contributions:**
- **First comprehensive empirical analysis of RegTech** investments and broader consequences
- Novel dataset combining multiple sources (Aberdeen, BuiltWith, Revelio, BrokerCheck) covering technology, labor, operations
- Clean identification using rule applying only to carrying BDs with natural control group
- Documents heterogeneous effects by firm size and pre-existing technology sophistication
- Quantifies modest operational benefits relative to costs, highlighting role of complementary investments

**Policy implications:**
- Regulation mandating compliance technology can reshape market structure through fixed costs
- Complementary investment opportunities may partially offset compliance costs but don't eliminate burden on small firms
- Policymakers should consider market structure effects when designing regulations with technology/data requirements
- Improving internal controls has value beyond compliance (customer service, monitoring) but benefits don't fully justify costs for all firms

## Notes and Caveats

**Sample characteristics:**
- Carrying BDs comprise 5.4% of sample (158 of 3,086 unique BDs)
- Mean BD: $1.26B assets, $648M net capital, 211 employees (median 11)
- Data coverage favors larger BDs (Fig. A.1) but tests cover majority of market by assets/employment

**Limitations:**
- **Generalizability**: Results specific to U.S. broker-dealer context; may not apply to banks, asset managers, or international FIs
- **Welfare analysis**: Paper documents market concentration increase but doesn't fully evaluate social welfare effects (complex trade-offs)
- **Complaint measurement**: Only captures reported complaints; can't observe unreported issues or improved service not reflected in fewer complaints
- **Technology sophistication**: Tech Index (ERP + servers + CRM) is proxy; doesn't capture all dimensions of sophistication
- **Selection**: Switching between carrying/noncarrying status extremely rare, but carrying BDs may differ on unobservables

**Data constraints:**
- Aberdeen coverage better for larger BDs; smaller firms underrepresented in technology analyses
- BuiltWith website technology data less complete than Aberdeen software data
- Revelio labor data doesn't capture all BDs; 13,805 BD-years with nonmissing controls
- Cannot observe all dimensions of information systems quality or employee monitoring intensity

**Identification concerns:**
- **Dodd-Frank confound**: Addressed by dropping bank affiliates, starting sample 2012; results robust
- **Differential trends by size**: Addressed by size-specific trend interactions; insignificant
- **Alternative control group**: Results hold using U.S. banks as controls
- **Selection into carrying status**: Extremely rare to switch; treatment essentially determined by business model (custody function)

**Unresolved questions:**
- Long-term effects on market structure: Will concentration continue? Will small BDs exit entirely?
- Optimal level of regulation balancing investor protection and market structure effects
- Whether complementary investments sufficient to justify RegTech costs absent regulation
- Effects on innovation, service quality dimensions not captured by complaints
- Spillovers to other financial sectors (banks, asset managers) adopting similar RegTech
- International applicability: Do similar dynamics occur in other countries' financial sectors?
- Customer outcomes: Beyond fewer complaints, do customers benefit from RegTech through better service, lower fees, or improved protection?

