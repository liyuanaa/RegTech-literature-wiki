---
title: "Fintech, Regtech, and Financial Development: Evidence from China"
type: source
authors:
  - Muganyi, Tadiwanashe
  - Yan, Linnan
  - Yin, Yingkai
  - Sun, Huaping
  - Gong, Xiangbin
  - Taghizadeh-Hesary, Farhad
year: 2022
slug: muganyi-2022-fintech-regtech-and-financial-development-evidence-from-china
tags:
  - fintech
  - regtech
  - financial-development
  - China
  - financial-inclusion
  - interest-rate-liberalization
raw_markdown: "[[raw_markdown/papers/muganyi-2022-fintech-regtech-and-financial-development-evidence-from-china]]"
status: canonical
---

# Fintech, Regtech, and Financial Development: Evidence from China (2022)

> **Paper claim** — Fintech positively impacts financial development by enhancing access, depth, and stability within China's financial institutions, with regulatory technology (regtech) significantly improving these outcomes.

Raw markdown: [[raw_markdown/papers/muganyi-2022-fintech-regtech-and-financial-development-evidence-from-china]]

## Research Question

How does fintech influence financial development across China's cities and provinces? Specifically, does fintech support financial sector development through access (loans), depth (deposits), and stability (savings), and can the emergence of regtech significantly improve financial development outcomes?

## Model / Experimental Design

The study uses panel data from 290 Chinese cities and 31 provinces for 2011-2018. The base model employs two-stage least squares (2SLS) instrumental variable regression:

**Base model:**
FD_{i,t} = α_0 + α_1 Fintech_{i,t-1} + α_2 Finreg_{i,t-1} + α_3 (Fintech × Finreg)_{i,t-1} + α_c Control_{i,t-1} + η_t + ζ_i + ε_{i,t}

Where:
- FD_{i,t} represents three dimensions: FD_(D) (deposits), FD_(A) (loans), FD_(S) (savings)
- Fintech measured by Peking University Digital Financial Inclusion Index (PKU-DFII)
- Finreg is fiscal expenditure on financial regulatory matters
- Fintech × Finreg captures regtech deployment
- Controls: GDP per capita, financial openness (foreign investment), industrialization (secondary industry value-added)
- City and year fixed effects

**IV specification:**
Fintech_{i,t} = π_0 + π_1 Mpu_{i,t} + π_2 FI_{i,t-1} + θ_{i,t}

Mobile phone users (Mpu) used as instrument for fintech.

**Interest rate liberalization analysis:**
Difference-in-differences estimator with IRL_{i,t} = 1 after July 2013 policy implementation.

## Main Results

**City-level fintech effects (IV-2SLS):**
- Financial access (loans): +0.757*** (largest impact)
  - 10% increase in fintech → 7.5% increase in loan balances
- Financial depth (deposits): +0.450***
- Financial stability (savings): +0.437***
- All significant at 1% level

**Regtech effects (interaction term):**
- Financial access: +0.455*** (1% significance)
- Financial depth: +0.223*** (1% significance)
- Financial stability: +0.163** (5% significance)

**Control variables:**
- GDP per capita: positive and significant across all dimensions (0.211-0.275***)
- Financial openness: negative coefficients for depth (-0.012***) and stability (-0.014***)
- Industrialization: negative and significant for depth (-0.140***) and stability (-0.171***)

**Provincial-level robustness (Model A):**
- Fintech coefficient: 0.219*** for financial access
- Results consistent with city-level findings

**Interest rate liberalization (D-I-D):**
- Positive impact on all three dimensions:
  - Depth: +0.697*** to +0.804***
  - Stability: +0.721*** to +0.799***
  - Access: +0.843*** to +0.948***

## Mechanisms Identified

> **Paper claim** — Fintech supports financial development through multiple channels: reducing information asymmetry, lowering transaction costs, enhancing credit supply to underserved segments (SMEs), and enabling personalized financial services through big data and AI.

**Primary mechanisms:**
1. **Financial inclusion:** Fintech provides access to market segments below traditional banks' financing thresholds
2. **Technology leverage:** Big data, AI, biometrics, and blockchain enable more efficient, personalized services
3. **Alternative credit assessment:** Allows lending to small and medium enterprises that lack traditional credit histories
4. **Regtech risk mitigation:** Deployment of fintech in regulation reduces risks associated with digital financial services

**Drivers of fintech growth in China:**
- Technology: Big data analytics, AI, cloud computing, blockchain, 5G, IoT
- Funding: Readily available venture capital (USD 25.5 billion in 2018, 46% of global fintech investment)
- Consumer demand: 87% fintech adoption rate (Ernst & Young 2019); 95% for mobile payments
- Regulatory evolution: Stricter regulation promoting quality growth
- Financial service integration: Traditional banks partnering with fintech providers

Links: [[financial-inclusion]], [[fintech-innovation]], [[regulatory-technology]]

## Methods and Measures

**Financial development measures:**
- Access (FD_A): Financial institutions' loan balances (log)
- Depth (FD_D): Financial institutions' deposit balances (log)
- Stability (FD_S): Urban and rural residents' savings (log)

**Fintech index:**
PKU Digital Financial Inclusion Index capturing:
- Coverage breadth
- Usage depth
- Mobile payments, insurance, monetary funds, investment, credit
- Level of digitization

**Econometric approach:**
- Two-stage least squares with instrumental variables
- Pesaran CD test for cross-sectional dependence (rejected H_0: CD statistics 170-207, p=0.0000)
- Standard errors clustered at city level
- Post-estimation tests:
  - Endogeneity test: Chi-sq 6.108** to 12.404*** (reject exogeneity)
  - Underidentification test: LM statistic 143.125*** (reject underidentification)
  - Weak instrument test: Cragg-Donald Wald F = 78.001 (exceeds Stock-Yogo critical values)
  - Sargan test: fail to reject H_0 (instruments valid)

**Sample characteristics:**
- City-level: 290 cities, 2,311-2,312 observations
- Provincial-level: 31 provinces, 248 observations
- Data sources: Wind Data Service, PKU Institute of Digital Finance, China City Statistical Yearbook, EPS Database

Links: [[instrumental-variables]], [[panel-data-methods]], [[financial-development-measurement]]

## Concepts Engaged

**Financial development dimensions (Sahay et al. 2015):**
- **Access:** Ability of individuals and firms to access financial services
- **Depth:** Size and liquidity of financial markets
- **Efficiency:** Ability of institutions to provide financial services at low cost
- **Stability:** Ability to withstand shocks (not directly measured in this study)

**Fintech ecosystem stakeholders:**
1. Fintech start-ups
2. Tech developers
3. Financial consumers
4. Incumbent financial institutions
5. Regulators

**Regtech:**
Application of fintech technologies to financial regulation, helping regulators monitor risks and enforce compliance more efficiently. Accelerates transition to new regulatory systems while maintaining stability.

**Interest rate liberalization:**
Process of ceding control over interest rate setting from regulators to market forces. China's July 2013 policy eliminated minimum lending rates, marking transition toward market-based financial system.

Links: [[financial-liberalization]], [[digital-finance]], [[fintech-ecosystem]]

## Connection to Debates

> **Paper claim** — While fintech presents new dimensions of risk to financial markets, it can also be employed to mitigate those risks through regtech applications, presenting a tradeoff for regulators seeking to promote growth without negatively impacting consumer confidence.

**Competing perspectives:**
- **Positive view:** Fintech promotes financial inclusion, reduces inefficiencies, creates economic opportunities (Leong et al. 2017; Jagtiani and Lemieux 2018)
- **Risk concerns:** Rapid growth creates regulatory challenges, systemic risks, consumer protection issues
- **Regtech solution:** Technology can both create and solve problems—regtech helps maintain stability while enabling innovation

**China's unique context:**
- Highest fintech adoption rate globally (87%)
- Low credit card penetration created opportunities for mobile payments
- Concentration among large players (Ant Group serves 600+ million users)
- Regulators playing "catch-up" with innovation pace

**Integration vs. disruption:**
Study shows traditional banks partnering with fintech providers rather than pure substitution, suggesting complement rather than substitute relationship.

Links: [[fintech-regulation]], [[financial-stability]], [[regulatory-innovation]]

## Theoretical / Empirical Significance

**Novel contributions:**
1. First comprehensive empirical study linking fintech to multiple dimensions of financial development at city level in China
2. Demonstrates regtech's positive role in enhancing financial development outcomes
3. Shows active policy initiatives (interest rate liberalization) complement fintech effects
4. Addresses data limitations that have held back fintech-finance development research

**Measurement innovation:**
Uses PKU-DFII, the most comprehensive measure of fintech development in China, capturing county, city, and provincial dimensions beyond simple "private credit to GDP" ratios.

**Policy framework developed:**
Provides 10-point policy framework for fintech regulation in emerging markets, including:
- Accelerating regulatory frameworks
- Embracing regtech
- Fostering global cooperation
- Supporting digital transformation of traditional banks
- Strengthening fundamental research

**External validity:**
China's unique internet ecosystem (Great Firewall) limits generalizability, but lessons apply to developing countries seeking to leverage fintech for financial development.

## Notes and Caveats

**Limitations acknowledged:**
1. **Data constraints:** Limited availability hindered scope of econometric analysis
2. **Generalizability:** China's unique internet infrastructure and regulatory environment limit external validity
3. **Measurement challenges:** Financial development is multidimensional and difficult to capture comprehensively
4. **Causality direction:** While IV approach addresses endogeneity, complex feedback loops between fintech and finance remain
5. **Missing dimension:** Study does not directly measure financial efficiency (fourth dimension of financial development)

**Cross-sectional dependence:**
Strong cross-sectional dependence found (Pesaran CD test), attributed to:
- Changes in financial regulatory policies affecting all cities simultaneously
- Systemic shocks to financial industry during 2011-2018
- Corrected by clustering standard errors at city level

**Instrument validity:**
Mobile phone users appropriate IV because:
- Consumer fintech platforms primarily accessed via mobile applications
- Strong relevance (Cragg-Donald F = 78.001)
- Satisfies exclusion restriction (affects fintech but not financial development directly)

**Sample period considerations:**
2011-2018 captures China's fintech boom period but misses:
- Pre-2011 early development
- Post-2018 regulatory tightening (Ant Group IPO suspension in 2020)
- COVID-19 acceleration of digital finance

**Provincial analysis limitations:**
Weak instrument test results for Model B (with regtech interaction) cast doubt on accuracy of some provincial-level parameters, though Model A results support city-level findings.
