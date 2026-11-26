---
title: "Centralized electronic disclosure system and financial statement comparability"
type: source
authors:
  - Zhang, Yang
year: 2025
slug: zhang-centralized-electronic-disclosure-system-and-financial-statement-comparability
tags: [CEDS, financial statement comparability, information dissemination, peer learning, investor attention, international]
raw_markdown: "[[raw_markdown/papers/zhang-centralized-electronic-disclosure-system-and-financial-statement-comparability]]"
status: canonical
---

# Centralized electronic disclosure system and financial statement comparability (2025)

> **Paper claim** — The worldwide adoption of centralized electronic disclosure systems (CEDS) significantly increases financial statement comparability by reducing firms' costs to learn from peers and increasing pressure to compete for investor attention.

Raw markdown: [[raw_markdown/papers/zhang-centralized-electronic-disclosure-system-and-financial-statement-comparability]]

## Research Question

Does the adoption of centralized electronic disclosure systems (CEDS), such as the SEC's EDGAR, improve financial statement comparability, and what mechanisms drive this effect?

## Model / Experimental Design

Staggered difference-in-differences design exploiting the adoption of CEDS across 28 countries/regions from 1992-2017 (excluding U.S. and Canada in main tests to avoid dominance). Sample: 259,775 firm-years from 25,362 unique firms. Treatment timing varies: Taiwan (1995), Hong Kong (2007), Singapore (2017), etc. Control group: countries without CEDS in a given year. **Main measure of comparability**: Accrual distance metric following Francis, Pinnuck, and Watanabe (2014)—lower distance indicates higher comparability.

## Main Results

Financial statement comparability increases significantly after CEDS adoption. The accrual distance measure decreases by approximately 20% of the sample mean post-adoption, representing economically meaningful improvement in comparability. Dynamic tests show no pre-trends and gradual strengthening of effects over time following CEDS implementation.

**Cross-sectional heterogeneity**: Effects are stronger when: (1) CEDS operated by regulators vs. third parties; (2) regulatory environment is stronger (higher rule of law, better regulatory quality); (3) pre-existing financial markets are more efficient (higher market capitalization/GDP, turnover); (4) information infrastructure is more developed (higher initial Internet usage).

Results robust to: including U.S. and Canada, dropping observations with constant treatment status, entropy balancing, placebo adoption dates (500 simulations), specification curve analysis across 192 model specifications, alternative comparability measures.

## Mechanisms Identified

> **Paper claim** — CEDS increases comparability through two mechanisms: (1) reducing firms' costs to learn from and mimic peers' accounting practices, and (2) increasing firms' incentives to adopt comparable reporting to facilitate external financing.

**Mechanism 1 - Peer learning**: Effects are significantly stronger in highly competitive industries (measured by Herfindahl index), where firms have greater incentives to benchmark against peers. CEDS lower the costs to collect and analyze peers' financial information, enabling more efficient mimicking of peers' reporting practices.

**Mechanism 2 - Competing for investor attention**: Effects are significantly stronger in financially dependent industries (Rajan & Zingales, 1998 measure), where firms face greater pressure to attract external capital. Because low comparability makes firms difficult to value, CEDS increase firms' incentives to adopt comparable reporting to facilitate financing.

**2×2 subsample analysis**: The effect is strongest in industries that are both highly competitive AND financially dependent, confirming both mechanisms operate jointly.

Links: [[peer-learning]], [[investor-attention]], [[financial-statement-comparability]], [[information-dissemination-technology]]

## Methods and Measures

**Comparability measure**: Accrual distance = absolute difference between firm i's accruals and mean industry accruals, following Francis et al. (2014). Lower values indicate higher comparability. **Alternative measure**: Output-based comparability following De Franco, Kothari, and Verdi (2011)—correlation of earnings-returns mappings between firm pairs.

**CEDS adoption dates**: Hand-collected from McClure, Shi, and Watts (2021) and regulatory websites. **Control variables**: Firm size, leverage, ROA, sales growth, loss indicator, tangibility, cash holdings, capital intensity. Country-level controls: GDP growth, market capitalization/GDP, rule of law. Country and year fixed effects. Standard errors clustered at country level.

**Stacked regression**: Create separate cohorts for each adoption date, estimate DID within each cohort, then stack results to address treatment timing heterogeneity (Cengiz et al., 2019).

Links: [[financial-statement-comparability]], [[difference-in-differences]], [[peer-learning]]

## Concepts Engaged

**Centralized electronic disclosure systems (CEDS)**: Platforms that gather public company documents into a central digital database (e.g., SEC EDGAR, Hong Kong HKEXnews). **Financial statement comparability**: The extent to which firms translate similar economic events into similar accounting outcomes. **Information dissemination technology**: Systems that lower costs to search, obtain, and analyze corporate disclosures. **Peer learning**: Firms' tendency to observe and mimic peers' practices. **Investor attention**: Scarce cognitive resources investors allocate across investment opportunities.

Links: [[CEDS]], [[financial-statement-comparability]], [[information-dissemination-technology]], [[peer-learning]]

## Connection to Debates

> **Paper claim** — This paper demonstrates that information infrastructure—not just accounting standards or economic agents—shapes comparability, challenging the standard-setter-centric view of comparability determinants.

Extends comparability literature beyond accounting standards (IFRS adoption) and economic agents (auditors, institutional investors) to technological infrastructure. Prior studies focus on supply-side factors (Lang, Maffett, & Owens, 2010; Barth et al., 2012; Francis et al., 2014; Fang, Maffett, & Zhang, 2015). This paper shows that demand-side information access also matters. Contributes to debates on whether comparability emerges from regulatory mandates or from market forces—findings suggest technology-enabled market forces (peer learning, capital competition) drive convergence even without standard changes. The cross-country setting shows effects are stronger with better enforcement and infrastructure, echoing debates on IFRS adoption effectiveness (Daske et al., 2008; Christensen et al., 2016).

Links: [[financial-statement-comparability]], [[accounting-standards-vs-infrastructure]], [[IFRS-adoption]]

## Theoretical / Empirical Significance

First large-scale evidence on how information dissemination technology affects financial statement comparability across countries. While prior studies examine EDGAR's effects on information asymmetry and trading (e.g., Blankespoor, 2019), this is the first to link CEDS to accounting output comparability. Demonstrates that technological infrastructure can substitute for or complement formal accounting harmonization efforts. The peer learning and investor attention mechanisms have implications for optimal disclosure platform design. Suggests that beyond standard-setting, regulators should invest in information infrastructure to promote comparability. The international setting provides external validity beyond single-country U.S.-focused studies.

## Notes and Caveats

The study cannot observe what specific features of CEDS (centralization, search functions, standardization) drive comparability increases. CEDS adoption is not randomly assigned; countries with better institutions may adopt earlier, though cross-sectional tests partially address this by showing stronger effects with better enforcement. The accrual distance measure may capture factors beyond true comparability (e.g., industry homogeneity). The study excludes U.S. and Canada from main tests due to sample dominance, potentially limiting generalizability. Cannot rule out confounding from concurrent regulatory reforms or accounting standard changes, though sensitivity tests (specification curve, placebo tests) mitigate this concern. The peer learning mechanism is inferred from industry competition proxies rather than directly observed. The study does not examine whether increased comparability improves market outcomes (e.g., liquidity, cost of capital) or whether it reflects strategic mimicry vs. genuine economic similarity. The cross-country sample introduces heterogeneity in accounting regimes, enforcement, and market development that may attenuate effects. Dynamic tests show gradual strengthening, suggesting firms adapt over time, but the study does not model this learning process. External validity to other information technologies (e.g., XBRL, RegTech platforms) is uncertain.
