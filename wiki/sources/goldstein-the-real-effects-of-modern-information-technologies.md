---
title: "The Real Effects of Modern Information Technologies"
type: source
authors:
  - Goldstein, Itay
  - Yang, Shijie
  - Zuo, Luo
year: 2020
slug: goldstein-the-real-effects-of-modern-information-technologies
tags:
  - EDGAR
  - real effects
  - equity financing
  - private information
  - price efficiency
  - revelatory efficiency
  - forecasting efficiency
  - difference-in-differences
raw_markdown: "[[raw_markdown/papers/goldstein-the-real-effects-of-modern-information-technologies]]"
status: canonical
---

## Research Question

What are the benefits and costs of modern information technologies like EDGAR on the real economy? How does easier public information access affect both corporate financing decisions and private information acquisition?

## Model/Design

- **Natural experiment**: Staggered EDGAR implementation 1993-1996 across 10 phase-in groups
- **Method**: Difference-in-differences with firm and year-quarter fixed effects
- **Sample**: U.S. public firms, 1990-2001
- **Treatment**: Mandatory electronic filing through EDGAR (reduces public information access costs)
- **Outcome variables**: Equity financing, corporate investment, private information acquisition, price efficiency measures

## Main Results

EDGAR has **dual effects on the real economy**:

**Positive effects (equity financing channel)**:
- Equity issuance **increases significantly** post-EDGAR
- Corporate investment **rises** due to relaxed financing constraints
- Cost of equity capital **decreases**
- Stock liquidity **improves** (bid-ask spreads narrow)

**Negative effects (crowding out channel)**:
- Private information acquisition **declines** (institutional ownership falls, PIN decreases)
- **Revelatory price efficiency falls**—prices contain less decision-relevant information for managers
- Effect on investment becomes **negative for high-growth firms** that rely on price signals

**Heterogeneity by firm type**:
- **Value firms**: Benefits dominate—financing improvement outweighs learning loss
- **High-growth firms**: Costs dominate—loss of price informativeness more harmful than financing gains
- Cross-over point approximately at median market-to-book ratio

## Mechanisms

**Two competing channels**:

1. **Equity financing channel (positive)**:
   - Lower information acquisition costs → broader investor base
   - Increased liquidity and trading volume
   - Reduced cost of capital
   - Facilitates equity issuance → more investment
   - **Strongest for value firms** with stable, verifiable cash flows

2. **Crowding out of private information (negative)**:
   - Public information becomes cheaper → informed investors reduce research effort
   - Institutional investors **substitute away** from informed trading
   - Stock prices contain **less private information**
   - **Revelatory efficiency declines**—prices less useful for guiding managerial decisions
   - **Strongest for growth firms** with uncertain prospects requiring price guidance

**Key distinction**: **Forecasting efficiency vs. revelatory efficiency**
- **Forecasting efficiency**: how well prices predict future cash flows (may improve post-EDGAR)
- **Revelatory efficiency**: how well prices guide current corporate decisions (declines post-EDGAR)
- EDGAR can improve one while harming the other

Evidence for mechanisms:
- Institutional ownership **falls by 2.5 percentage points** post-EDGAR
- PIN (informed trading probability) **decreases significantly**
- Investment-to-price sensitivity **declines for growth firms**
- Equity issuance response strongest for firms with **higher pre-EDGAR information costs**

## Methods/Measures

**Empirical approach**: Difference-in-differences with staggered treatment timing
- Exploits phase-in schedule based on firm size
- Firm and time fixed effects
- Triple-difference specifications for heterogeneity tests (interacting with value/growth status)

**Key variables**:
- **Equity financing**: Net equity issuance / lagged assets
- **Investment**: Capital expenditures / lagged assets
- **Private information**: Institutional ownership, PIN, analyst coverage
- **Revelatory efficiency**: Investment-to-price sensitivity (how much managers learn from prices)
- **Forecasting efficiency**: Variance of analyst forecast errors
- **Liquidity**: Bid-ask spread, Amihud illiquidity, trading volume

**Identification strategy**: 
- Staggered phase-in creates quasi-random variation in treatment timing
- Parallel trends assumption supported by event study graphs
- Robustness: propensity score matching, alternative measures

## Concepts

- [[Revelatory Price Efficiency]]: degree to which prices reveal information useful for corporate decision-making
- [[Forecasting Price Efficiency]]: degree to which prices accurately predict future cash flows
- [[Private Information Acquisition]]: costly effort by investors to gather non-public information
- [[Crowding Out]]: displacement of private information production when public information becomes more accessible
- [[Equity Financing Channel]]: mechanism by which information dissemination affects investment through cost of capital
- [[Managerial Learning]]: managers' extraction of decision-relevant information from stock prices
- [[EDGAR Implementation]]: SEC's electronic filing system (1993-1996 rollout)

## Debates

This paper contributes to debates on **net welfare effects of mandatory disclosure**:
- Challenges unqualified view that transparency is beneficial—shows meaningful **trade-offs**
- Documents both benefits (financing) and costs (crowding out) operating simultaneously
- Heterogeneity matters: **optimal disclosure policy may vary by firm type**

Advances debate on **dimensions of price efficiency**:
- Introduces distinction between **forecasting vs. revelatory** efficiency
- Shows they can move in **opposite directions**—policy improving one may harm the other
- Challenges Fama's efficient markets framework where all efficiency dimensions move together

Relates to **informed trading literature**:
- Provides evidence that informed trading **benefits real economy** through managerial learning
- Suggests optimal level of **public information is finite**—too much crowds out valuable private information
- Contrasts with Kyle (1985) model where public info unambiguously improves price efficiency

## Significance

**Key contribution**: First evidence documenting **dual effects** of RegTech—benefits through financing, costs through crowding out

Advances understanding of:
- **Trade-offs in disclosure policy**—more transparency not always better
- **Heterogeneous effects**—same policy helps some firms, harms others
- **Price efficiency dimensions**—revelatory vs. forecasting efficiency can diverge
- **Role of informed trading**—provides real value through managerial learning channel

Policy implications:
- Regulators should consider **crowding out effects** when mandating disclosure
- One-size-fits-all transparency may be **suboptimal**
- Potential case for **differentiated disclosure** by firm growth characteristics
- Suggests limits to benefits of increasing public information availability

## Caveats

- **Working paper** (NBER version)—not yet peer-reviewed (later published as Goldstein et al. 2023 JAR)
- **Mechanism identification**: Hard to perfectly separate financing channel from learning channel
- **Revelatory efficiency measurement**: Investment-to-price sensitivity is imperfect proxy
- **External validity**: 1990s market environment differs from today (passive investing, algorithms)
- **Growth firm effects**: Limited sample size reduces statistical power for some heterogeneity tests
- Does not measure **total welfare**—cannot quantify net social benefit
- Cannot rule out **alternative mechanisms** beyond financing and crowding out
- Parallel trends assumption not directly testable (relies on event study visual inspection)
