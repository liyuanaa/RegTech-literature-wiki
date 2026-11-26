---
title: "The RegTech Edge: Digitalized SASAC Oversight and Mergers & Acquisitions"
type: source
authors:
  - Liao, et al.
year: 2025
slug: liao-2025-the-regtech-edge-digitalized-sasac-oversight-and-mergers-amp-acquisitions
tags:
  - RegTech
  - M&A
  - China
  - SASAC
  - SOSS
  - state-owned-enterprises
raw_markdown: "[[raw_markdown/papers/liao-2025-the-regtech-edge-digitalized-sasac-oversight-and-mergers-amp-acquisitions]]"
status: canonical
---

# The RegTech Edge: Digitalized SASAC Oversight and Mergers & Acquisitions (2025)

> **Paper claim** — The staggered implementation of SASAC's SOEs Online Supervision System (SOSS) in China improved M&A deal quality for state-owned enterprises, increasing announcement returns and enhancing long-term performance through digitalized regulatory oversight.

Raw markdown: [[raw_markdown/papers/liao-2025-the-regtech-edge-digitalized-sasac-oversight-and-mergers-amp-acquisitions]]

## Research Question

What is the impact of regulatory technology (RegTech) on merger and acquisition performance? Specifically, does the implementation of SASAC's digitalized online supervision system improve M&A outcomes for Chinese state-owned enterprises?

## Model / Experimental Design

Difference-in-differences design exploiting staggered implementation of SOSS across Chinese provinces from 2018-2021. 

Sample: 613 SOE deals and 2,208 non-SOE deals from 2014-2023.

Main specification:
M&A_Performance_{i,t} = α + β SOSS_{i,t} + γ Controls_{i,t} + Firm FE + Year FE + ε_{i,t}

Performance measured by:
- Announcement returns (CAR)
- Long-run stock performance
- Operating performance changes
- Deal completion time (Duration1)

## Main Results

**Deal quality improvements:**
- Higher announcement returns for SOE deals post-SOSS
- Better long-term stock performance
- Improved post-merger operating performance
- Deal completion time (Duration1) reduced by factor of 1.22x (faster completion)

**Cross-sectional heterogeneity:**
Effects stronger for:
- Firms with better technology infrastructure
- More opaque transactions (higher information asymmetry)
- Stronger external auditor quality
- Deals requiring more regulatory scrutiny

**Mechanism evidence:**
- Enhanced monitoring reduces agency problems
- Digital platform enables real-time oversight
- Reduces information asymmetry between regulators and SOE managers
- Facilitates better regulatory decision-making

## Mechanisms Identified

> **Paper claim** — SOSS improves M&A performance by enhancing regulatory monitoring efficiency through digitalization, reducing agency costs in SOEs, and enabling more timely regulatory intervention in problematic deals.

**Digitalized oversight:**
Real-time data submission and monitoring allows SASAC to identify potential issues earlier and intervene more effectively than traditional paper-based oversight.

**Information asymmetry reduction:**
Digital platform reduces information gaps between regulators and SOE management, constraining value-destroying deals.

Links: [[regulatory-technology]], [[M&A-performance]], [[state-owned-enterprises]]

## Methods and Measures

**M&A performance measures:**
- CAR (cumulative abnormal returns) around announcement
- Long-run buy-and-hold abnormal returns (BHAR)
- Operating performance: ROA, ROE changes
- Deal completion time: Duration1 (announcement to completion)

**SOSS implementation:**
Province-level staggered rollout 2018-2021. Treatment variable equals 1 for SOEs in provinces after SOSS implementation.

**Sample construction:**
- CSMAR database for M&A deals
- SOE classification based on ultimate controller
- Control sample of non-SOE deals for comparison

Links: [[event-study]], [[M&A-measurement]], [[regulatory-oversight]]

## Concepts Engaged

**RegTech (Regulatory Technology):**
Application of technology to regulatory monitoring and compliance. SOSS represents digitalization of traditional oversight.

**SASAC (State-Owned Assets Supervision and Administration Commission):**
Chinese government agency overseeing state-owned enterprises, responsible for approving major corporate actions including M&A.

**SOE agency problems:**
State-owned enterprises face unique agency issues due to separation of ownership (state) and control (managers/local governments).

Links: [[regulatory-technology]], [[corporate-governance]], [[institutional-environment]]

## Connection to Debates

> **Paper claim** — Study provides evidence that RegTech can improve regulatory effectiveness in emerging markets, particularly for monitoring state-owned enterprises where agency problems are severe.

Contributes to debates on:
- Whether technology can enhance government regulatory capacity
- Effectiveness of SOE governance reforms in China
- Role of digitalization in reducing corruption and improving efficiency

Links: [[fintech-regulation]], [[emerging-markets]], [[governance-reform]]

## Theoretical / Empirical Significance

First large-sample evidence on RegTech effects on corporate outcomes in emerging market context. Shows technology can enhance regulatory monitoring where traditional oversight is weak. Provides insights for other countries considering digitalization of regulatory oversight.

## Notes and Caveats

**Limitations:**
- Chinese institutional context limits external validity
- Cannot fully separate RegTech effect from concurrent SOE reforms
- Short post-treatment period (maximum 5 years)
- Performance measures may not capture all relevant outcomes

**Data constraints:**
- SOSS implementation dates hand-collected from provincial announcements
- Some provinces implemented gradually, creating measurement challenges
- Limited detail on specific SOSS platform features and usage
