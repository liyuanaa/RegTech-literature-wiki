---
title: "RegTech and regulators' error detection activities: Evidence from China"
type: source
authors:
  - Xia, Changyuan
  - Ye, Yingzi
  - Yu, Haizong
year: 2025
slug: xia-2025-regtech-and-regulators-error-detection-activities-evidence-from-china
tags: [RegTech, ICPRS, regulatory errors, Type I error, Type II error, China]
raw_markdown: "[[raw_markdown/papers/xia-2025-regtech-and-regulators-error-detection-activities-evidence-from-china]]"
status: canonical
---

# RegTech and regulators' error detection activities: Evidence from China (2025)

> **Paper claim** — The Intelligent Corporate Profile Regulatory System (ICPRS) significantly reduces both Type I errors (false positives) and Type II errors (false negatives) in regulatory oversight.

Raw markdown: [[raw_markdown/papers/xia-2025-regtech-and-regulators-error-detection-activities-evidence-from-china]]

## Research Question

How does the adoption of RegTech (specifically the ICPRS) affect the accuracy of regulatory oversight by reducing false positive and false negative errors in comment letter issuance?

## Model / Experimental Design

Short-window difference-in-differences design exploiting the staggered implementation of ICPRS by SZSE (October 2018) and SSE (September 2019). Treatment group: SZSE-listed firms (2017-2018). Control group: SSE-listed firms. Sample: 605 firm-years for Type I error analysis, 443 firm-years for Type II error analysis. **Type I error**: Firm received comment letter but had no information disclosure violations in following 3 years. **Type II error**: Firm committed disclosure violations but received no comment letter in preceding 3 years.

## Main Results

**Type I error reduction**: After ICPRS adoption, the Type I error rate decreases by 16.2 percentage points (p<0.01), representing an 18.33% reduction relative to the pre-ICPRS mean of 0.884. The effect is more pronounced in high-resource-constraint periods (coefficient = -0.272, p<0.01) compared to low-constraint periods (coefficient = -0.093, p<0.10).

**Type II error reduction**: The Type II error rate decreases by 26.6 percentage points (p<0.01), representing a 31.59% reduction relative to the pre-ICPRS mean of 0.842. The effect is stronger for firms with low transparency (coefficient = -0.420, p<0.01) compared to high-transparency firms (coefficient = -0.075, insignificant).

Parallel trend tests confirm no pre-trends in either error type. Placebo tests using random assignment of ICPRS dates show null results, supporting causal interpretation.

## Mechanisms Identified

> **Paper claim** — RegTech reduces regulatory errors through two channels: (1) alleviating resource constraints during peak filing periods, and (2) improving information accessibility for low-transparency firms.

**Resource constraint mechanism**: The ICPRS reduces Type I errors more during high-workload periods when daily annual report submissions exceed the median. By automating data storage, analysis, and labeling, the system allows efficient resource allocation and reduces misjudgments under time pressure.

**Information accessibility mechanism**: The ICPRS reduces Type II errors more for firms with low transparency (high organizational complexity measured by Herfindahl index). By integrating decentralized data and providing automatic risk warnings, the system helps regulators detect violations among opaque firms that previously escaped scrutiny.

Links: [[resource-constraints]], [[information-accessibility]], [[regulatory-efficiency]]

## Methods and Measures

**Dependent variables**: Binary indicators for Type I error (comment letter but no violation) and Type II error (violation but no comment letter). **Violation data**: From CSRC, SSE, and SZSE penalty announcements covering fictitious profits, false records, delayed disclosure, and major omissions. **Control variables**: Firm size, leverage, liquidity, loss, ROA, complexity, growth, board independence, auditor quality, analyst coverage, regional GDP. **Robustness**: PSM (1:1 and radius matching), firm fixed effects, regression discontinuity in time (RDiT), information disclosure-related comment letters only.

Links: [[regulatory-errors]], [[comment-letters]], [[disclosure-violations]]

## Concepts Engaged

**Type I error (false positive)**: Regulator issues comment letter to firm without actual violations. **Type II error (false negative)**: Regulator fails to issue comment letter to firm with actual violations. **RegTech**: Technology utilizing machine learning, data mining, and text analysis to enhance regulatory efficiency. **Resource constraints**: Limited regulatory personnel and time relative to oversight demands. **Information accessibility**: Ease with which regulators can obtain and process firm-specific data.

Links: [[regulatory-errors]], [[RegTech]], [[information-processing-costs]]

## Connection to Debates

> **Paper claim** — This paper demonstrates that RegTech improves not just detection rates but also detection accuracy, addressing concerns about whether automation increases false positives.

Extends the RegTech debate beyond efficiency gains to quality improvements. While prior studies show RegTech reduces information processing costs for market participants (Bird et al., 2021; Gao & Huang, 2020), this paper is the first to examine direct effects on regulatory error rates. The dual finding—reductions in both Type I and Type II errors—suggests RegTech enables more precise targeting rather than simply increasing surveillance intensity. Contrasts with concerns that algorithmic enforcement might mechanically flag innocent firms or miss sophisticated violations.

Links: [[RegTech-effectiveness]], [[regulatory-discretion-vs-rules]]

## Theoretical / Empirical Significance

First empirical evidence quantifying how RegTech affects regulatory error rates using actual violation data rather than proxies. Provides direct test of whether technology-enhanced regulation improves oversight quality. Unlike studies examining comment letter determinants (Nam & Thompson, 2023; Cunningham & Leidner, 2022), this paper assesses whether comment letters correctly target violators. The cross-sectional findings—stronger effects during resource constraints and for opaque firms—validate specific mechanisms and inform optimal RegTech deployment. Policy implication: RegTech is particularly valuable when regulatory resources are scarce and when monitoring complex or opaque entities.

## Notes and Caveats

The study cannot observe which specific ICPRS features (441 indicators, 630 rules, data visualization) drive error reduction. Violation data come from penalties issued up to 3 years later, introducing potential look-ahead bias if ICPRS itself affects violation detection timing. The short-window DID (2017-2018) limits ability to test long-run effects or dynamic patterns. Sample excludes firms that never receive comment letters (for Type I test) or never commit violations (for Type II test), potentially missing regime shifts in enforcement targeting. Results may not generalize beyond China's centralized regulatory system where exchanges conduct frontline oversight under CSRC supervision. The paper does not examine whether error reduction leads to improved corporate behavior or disclosure quality. Cross-sectional tests use coarse proxies (median splits) for resource constraints and transparency. External validity to other RegTech implementations (e.g., SEC's RoboCop, UK's TechSprint) remains uncertain.
