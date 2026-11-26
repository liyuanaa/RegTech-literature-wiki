---
title: "The Real Effects of Modern Information Technologies: Evidence from the EDGAR Implementation"
type: source
authors:
  - Goldstein, Itay
  - Yang, Shijie
  - Zuo, Luo
year: 2023
slug: goldstein-2023-the-real-effects-of-modern-information-technologies-evidence-from-the-edgar-implementation
tags:
  - EDGAR
  - corporate investment
  - real effects
  - managerial learning
  - equity financing
  - investment-to-price sensitivity
  - difference-in-differences
raw_markdown: "[[raw_markdown/papers/goldstein-2023-the-real-effects-of-modern-information-technologies-evidence-from-the-edgar-implementation]]"
status: canonical
---

## Research Question

How does the reduction in disclosure processing costs through EDGAR affect corporate investment decisions? What are the mechanisms linking improved information dissemination to real corporate outcomes?

## Model/Design

- **Natural experiment**: Staggered EDGAR implementation 1993-1996 across 10 phase-in groups
- **Method**: Difference-in-differences with firm and year-quarter fixed effects
- **Sample**: U.S. public firms, 1991-2001
- **Treatment**: Mandatory electronic filing through EDGAR
- **Outcome variables**: Corporate investment (capital expenditures scaled by assets), equity financing, investment-to-price sensitivity

## Main Results

EDGAR implementation **increases corporate investment**:
- Investment rate increased significantly (economically meaningful magnitude)
- Effect **concentrated in value firms** (low market-to-book ratio)
- **No significant effect or negative effect** for high-growth firms

**Investment-to-price sensitivity declines**:
- Coefficient on investment-to-price sensitivity decreased by **0.392** (p<0.01)
- Represents **21% decline** in managerial learning from stock prices post-EDGAR
- Suggests managers rely **less on price signals** for investment guidance after EDGAR

**Equity financing channel**:
- Equity issuance **increases significantly** post-EDGAR
- Effect stronger for value firms that benefit from improved investor access
- Cost of equity capital **decreases** (measured by implied cost of capital)

**Stock market effects**:
- Liquidity **increases** (bid-ask spreads narrow, trading volume rises)
- Price efficiency improves for some dimensions but **revelatory efficiency declines**

## Mechanisms

**Two competing channels**:

1. **Positive: Improved equity financing**
   - Lower information acquisition costs → broader investor base
   - Increased liquidity → lower cost of capital
   - Facilitates equity issuance → relaxes financing constraints
   - **Dominates for value firms** with stable cash flows

2. **Negative: Crowding out of managerial learning**
   - EDGAR crowds out informed trading by specialists
   - Stock prices contain **less decision-relevant information** (lower revelatory efficiency)
   - Managers extract less guidance from prices for investment decisions
   - Investment-to-price sensitivity declines by **21%**
   - **Dominates for growth firms** that rely heavily on price signals

Evidence for mechanisms:
- Institutional ownership **decreases** post-EDGAR (informed investors crowd out)
- PIN (probability of informed trading) **declines**
- Bid-ask spreads narrow but price informativeness for decisions **falls**
- Cross-sectional pattern: value firms benefit, growth firms harmed

## Methods/Measures

**Empirical approach**: Difference-in-differences exploiting staggered EDGAR rollout
- Firm fixed effects control for time-invariant characteristics
- Year-quarter fixed effects absorb aggregate shocks
- Controls for firm size, profitability, leverage, Tobin's Q
- Propensity score matching for robustness

**Key variables**:
- **Investment**: Capital expenditures / lagged total assets
- **Investment-to-price sensitivity**: Coefficient on stock returns in investment regression (managerial learning measure)
- **Equity financing**: Equity issuance / lagged total assets
- **Liquidity**: Bid-ask spread, Amihud illiquidity measure, trading volume
- **Price informativeness**: PIN, institutional ownership, price non-synchronicity
- **Cost of capital**: Implied cost of equity from analyst forecasts

**Identification**: Staggered phase-in by firm size creates exogenous variation in timing

## Concepts

- [[Revelatory Price Efficiency]]: extent to which prices reveal information useful for corporate decisions (distinct from forecasting efficiency)
- [[Managerial Learning from Stock Prices]]: managers' use of price signals to guide investment and operating decisions
- [[Investment-to-Price Sensitivity]]: responsiveness of corporate investment to stock price movements
- [[Equity Financing Channel]]: mechanism by which disclosure affects investment through cost of capital and financing access
- [[Crowding Out of Informed Trading]]: displacement of specialized investors when public information becomes more accessible
- [[EDGAR Implementation]]: SEC's electronic filing system (1993-1996 rollout)

## Debates

This paper contributes to debates on **net real effects of mandatory disclosure**:
- Shows EDGAR has **heterogeneous effects**—benefits and costs depend on firm type
- Reconciles conflicting findings in literature:
  - Positive investment effects (this paper, for value firms) vs. negative innovation effects (Dambra et al. 2024)
  - Resolution: Different investment types (routine capex vs. R&D) and different firm types
  
Advances debate on **price efficiency dimensions**:
- Distinguishes **forecasting efficiency** (predicting cash flows) from **revelatory efficiency** (guiding decisions)
- EDGAR may improve forecasting while **reducing revelatory** efficiency
- Challenges view that all forms of price efficiency are beneficial

Relates to **managerial learning literature**:
- Provides direct evidence that disclosure policy affects **learning channel**
- Shows investment-to-price sensitivity is **not structural**—it responds to information environment changes
- Suggests prices contain decision-relevant information beyond publicly available data

## Significance

**Key contribution**: First evidence on **heterogeneous real effects** of RegTech—benefits for value firms, costs for growth firms

Advances understanding of:
- **Channels linking disclosure to investment**—financing vs. learning mechanisms
- **Trade-offs in disclosure policy**—improved access vs. crowded-out informed trading
- **Price efficiency dimensions**—not all efficiency improvements benefit real decisions

Policy implications:
- One-size-fits-all disclosure may be **suboptimal**—different firm types face different trade-offs
- Regulators should consider **managerial learning channel** when designing transparency rules
- Suggests potential for **tailored disclosure requirements** by firm characteristics

## Caveats

- **Mechanism identification**: Cannot perfectly separate financing channel from learning channel (both operate simultaneously)
- **Investment-to-price sensitivity measurement**: Noisy proxy for managerial learning; could reflect other forces
- **Sample period**: 1990s market structure differs from current environment (rise of passive investing, algorithmic trading)
- **External validity**: Results specific to U.S. context and EDGAR design
- **Growth firm results**: Smaller sample size for high-growth firms reduces statistical power
- Does not address **long-run effects** on firm value or allocative efficiency
- Cannot rule out that growth firms face other concurrent shocks correlated with EDGAR timing
