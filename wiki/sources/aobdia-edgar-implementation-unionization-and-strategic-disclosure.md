---
title: "EDGAR Implementation, Unionization, and Strategic Disclosure"
type: source
authors: ["Aobdia, Daniel", "Cheng, Lin", "Tan, Qin", "Wu, Xuan"]
year: 2024
slug: aobdia-edgar-implementation-unionization-and-strategic-disclosure
tags: ["EDGAR", "disclosure processing costs", "labor unions", "strategic disclosure", "management forecasts", "financial statement disaggregation", "proprietary costs", "information asymmetry"]
raw_markdown: "[[raw_markdown/papers/aobdia-edgar-implementation-unionization-and-strategic-disclosure]]"
status: canonical
---

# EDGAR Implementation, Unionization, and Strategic Disclosure (2024)

> **Paper claim** — The SEC's EDGAR system, by dramatically reducing labor unions' information processing costs for SEC filings, caused firms facing strong organized labor to strategically reduce disclosure quality and quantity to maintain their information advantage for bargaining purposes—an unintended consequence of a mandate designed to benefit investors.

Raw markdown: [[raw_markdown/papers/aobdia-edgar-implementation-unionization-and-strategic-disclosure]]

## Research Question

How do firms facing strong labor unions respond to EDGAR implementation, which substantially reduced unions' costs of being aware of, acquiring, and processing information in SEC filings? Do these firms strategically alter their disclosures to maintain an information advantage over unions for labor bargaining purposes?

## Model / Experimental Design

The study exploits the staggered implementation of EDGAR from 1993-1996, when firms were randomly assigned (conditional on size) to ten phase-in groups:

- **Sample period**: 1991-1999 (three years before and after treatments)
- **Sample size**: 23,078 firm-years, 3,397 firms (excluding financials, requiring total assets > $10M)
- **Treatment dates**: January 17, 1994 (Groups 1-4, when filings became free online via NYU system), and revised dates for Groups 5-10 from SEC Release 33-7122
- **Identification**: Staggered difference-in-differences with continuous treatment intensity (UNION = industry unionization rate × firm labor intensity)
- **Specification**: Regress disclosure measures on UNION × POST, controlling for firm performance, risks, operational complexity, and information environment strength
- **Fixed effects**: Firm and year fixed effects; standard errors clustered at firm level

**Key measures:**
- **UNION**: Industry unionization rate (from Union Membership and Coverage Database by Census Industry Code) × firm labor intensity (employees/total assets)
- **DQ**: Financial statement disaggregation following Chen, Miao, and Shevlin (2015)—nonmissing ratio of Compustat subaccounts weighted by account balances
- **Management forecasts**: IBES data supplemented with hand-collected forecasts from PR Newswire, Business Wire, and Factiva (increases 1991-1994 forecasts from 126 to 974)
- **FORECAST**: Indicator for at least one forecast during fiscal year
- **FORECAST_N**: Total number of forecasts
- **GOODNEWS**: Percentage of forecasts conveying good news (positive size- and book-to-market-adjusted stock return on announcement date)

## Main Results

**Baseline difference-in-differences:**
- Highly unionized firms **reduce financial statement disaggregation** post-EDGAR (coefficient on UNION×POST negative and significant for DQ)
- Highly unionized firms **reduce management forecast likelihood** by **8.4%** with one standard deviation increase in UNION (coefficient -5.614, t-statistic -2.19)
- **Reduce forecast frequency** by **9.1%** (coefficient on FORECAST_N: -1,164.0, t-statistic -2.37)
- **Reduce proportion of good news forecasts** by **11.9%** (coefficient on GOODNEWS: -99.491, t-statistic -2.58)

**Dynamic analysis (no pre-trends):**
- No significant coefficients on UNION × PRE2, PRE3, PRE4plus (ruling out pre-existing trends)
- Treatment effects concentrated in **second year** post-EDGAR for DQ, FORECAST, FORECAST_N
- Treatment effects concentrated in **first year** post-EDGAR for GOODNEWS
- Graphical evidence: treatment firms' DQ dips post-EDGAR; both groups increase forecasts over time, but control firms increase **more steeply** (treatment firms resist the 1990s trend of increasing forecasts)

**Cross-sectional: Unions' awareness/acquisition costs:**
- **Distance from SEC reference rooms**: Effects stronger for firms farther from NYC/Chicago/DC (higher pre-EDGAR acquisition costs)
- **Employee education**: Effects stronger for firms with less educated workers (higher pre-EDGAR awareness costs)
- **Internet penetration**: Effects stronger in areas with higher household internet usage in Nov 1994 (greater EDGAR impact via electronic dissemination)

**Cross-sectional: Proprietary costs of disclosure:**
- **Pension obligations**: Effects stronger for firms with higher pension expense/assets (greater pressure to bargain against unions)
- **Profitability (ROA)**: Effects stronger for more profitable firms (face heightened public scrutiny and union rent extraction)
- **Executive compensation (TOP5PAY)**: Effects stronger when top-5 executive pay is higher (unions use this information to bargain for higher wages)
- **Peer EDGAR adoption (PEER_EDGAR)**: Effects weaker when more large peers already phased in EDGAR (peer disclosures reduce focal firm's proprietary costs)

## Mechanisms Identified

> **Paper claim** — EDGAR combined with the rise of the internet reduced labor unions' awareness and acquisition costs for SEC filings, eroding managers' information advantage. To offset this erosion and maintain bargaining power, managers of highly unionized firms strategically reduce disclosure quality (disaggregation) and quantity (management forecasts), particularly good news forecasts that unions would use to extract rents.

**How EDGAR helped unions:**
1. **Immediate electronic access**: Various filing types (10-Qs, 8-Ks, Form 4) previously unavailable via postal mail became immediately accessible online
2. **Validation of hearsay**: Unions could verify unofficial information with formal SEC filings at low cost
3. **Timeliness**: Critical during negotiations (typically last a few months); pre-EDGAR, filings often unavailable even by visiting reference rooms
4. **Indirect information channels**: EDGAR enriched analyst and journalist information production, creating more informative secondary sources for unions
5. **Peer information**: Unions use industry and peer firm benchmarks for bargaining; EDGAR made peer filings easily accessible
6. **Reduced agency problems within unions**: Regular workers could better monitor union leaders, pushing them to negotiate more aggressively

**Why firms reduce disclosures despite stickiness:**
- Management forecasts notoriously sticky (commitment costs, investor expectations); nevertheless, labor bargaining concerns strong enough to overcome stickiness
- Cross-sectional results show reductions concentrated where unions benefited most from EDGAR or where proprietary costs highest
- Firms simultaneously reduce comparability and manage earnings downward (corroborating evidence)

Links: [[information-processing-costs]], [[strategic-disclosure]], [[proprietary-costs]], [[labor-bargaining]]

## Methods and Measures

**Union strength measurement:**
- **Industry-level** unionization rate justified by "spillover effects" (Rosen 1969; Bronars and Deere 1994): union threat in industry affects all firms, not just unionized ones
- **Firm-level** robustness check: hand-collected percentage of unionized employees from 10-Ks (following Cheng 2017); 2,482 10-Ks disclose this information
- UNION_FS constructed for post-treatment using disclosed percentages; for pre-treatment using first post-EDGAR 10-K percentage

**Data collection:**
- **Hand-collected management forecasts**: PR Newswire and Business Wire via Lexis Nexis (following Chuk, Matsumoto, Miller 2013); Factiva for other news channels
- Search string: [(forecast, guidance, outlook, expectation, expect, guide, anticipate, expected, anticipated) within 25 words of (earnings, profit, loss, income, sales, EBITDA, revenue, cash flow)]
- **IBES alone**: 4,574 forecasts; **+hand-collected EPS**: 5,255; **+sales and capex**: 6,369 total

**Identification approaches:**
- Staggered DiD with continuous treatment intensity (UNION × POST interaction)
- Propensity score matching on pre-treatment market cap (following Chang et al. 2022)
- Stacked regression limiting controls to not-yet-treated firms (addresses "wrong sign" problem per Roth et al. 2023)
- Alternative settings: gradual internet adoption (1997-2010), SOX implementation (1998-2006)
- Firm-specific unionization measure (UNION_FS) as robustness

**Control variables:**
- Performance/growth: 12-month returns (MOMENTUM), earnings change (EARN_CH), book-to-market (BM)
- Risks/complexity: leverage (LEVERAGE), litigation risk (LITIGATION), return volatility (RET_VOL), segment count (SEGMENT_N)
- Information environment: size (SIZE), institutional ownership (IHOLD), analyst following (ANALYST)

Links: [[difference-in-differences]], [[staggered-treatment-design]], [[propensity-score-matching]]

## Concepts Engaged

- **Information processing costs**: Awareness costs (knowing information exists), acquisition costs (obtaining it), integration costs (analyzing it)—taxonomy from Blankespoor, deHaan, Wertz, Zhu (2019)
- **EDGAR**: Electronic Data Gathering, Analysis, and Retrieval system; SEC's electronic filing platform phased in 1993-1996
- **Proprietary costs of disclosure**: Costs firms incur when disclosures benefit competitors, unions, or other stakeholders at firm's expense (Verrecchia 1983)
- **Strategic disclosure**: Managers' deliberate choices about what, when, and how to disclose information based on expected costs and benefits
- **Labor bargaining**: Negotiation process between management and unions over wages, benefits, working conditions, and other employment terms
- **Disclosure stickiness**: Phenomenon where firms find it difficult to reduce voluntary disclosures once a precedent is set (Stocken 2000; Einhorn and Ziv 2008)
- **Financial statement disaggregation**: Level of detail in financial statements; more subaccounts = higher disaggregation

Links: [[information-processing-costs]], [[EDGAR]], [[proprietary-costs]], [[strategic-disclosure]], [[labor-unions]], [[disclosure-stickiness]]

## Connection to Debates

> **Paper claim** — This is the first study to show that shocks to information processing costs in equity markets can spill over to labor markets, with firms strategically responding to maintain information advantages over non-investor stakeholders despite well-known disclosure stickiness.

**Information processing costs beyond equity markets**: Extends literature reviewed by Blankespoor, deHaan, Marinovic (2020) which noted limited understanding of how processing costs influence markets beyond equity. Authors note: "effects of processing costs on efficient outcomes may be even greater in settings where arbitrage forces are not as powerful as equity markets."

**Direction of disclosure response**: Contrasts with equity market studies finding negative relation between processing costs and disclosure supply (e.g., Blankespoor 2019 on XBRL; Abramova, Core, Sutherland 2020 on attention). When labor-related proprietary costs are high, **decreased** processing costs can lead to **reduced** disclosures.

**Labor relations and disclosure**: Contributes to literature on union influence on corporate disclosure (Hilary 2006; Bova, Dou, Hope 2015) by introducing exogenous shock (EDGAR) that improves identification and alleviates joint-determination concerns.

**EDGAR literature**: Complements studies showing EDGAR benefited investors (Qi, Wu, Haw 2000; Asthana and Balsam 2001; Gao and Huang 2020; Chang et al. 2022, 2023; Lai et al. 2024) by showing **unintended strategic responses** by firms facing high proprietary costs—first to show firms alter disclosure **content** in response to EDGAR.

**Disclosure stickiness**: Provides evidence that labor bargaining concerns can overcome well-documented stickiness of management forecasts (Graham et al. 2005; Call et al. 2024).

Links: [[disclosure-processing-costs-debate]], [[labor-markets-disclosure-debate]], [[EDGAR-effects-debate]]

## Theoretical / Empirical Significance

**Theoretical contributions:**
- Shows information processing cost shocks can have **opposite effects** in different markets: same technology (EDGAR) increases disclosure to equity markets but decreases disclosure when labor proprietary costs dominate
- Demonstrates that mandatory information infrastructure can trigger **strategic disclosure responses** that partially offset intended benefits
- Extends understanding of disclosure equilibria when multiple stakeholders (investors, unions) have conflicting information demands

**Empirical contributions:**
- First causal evidence on **spillover effects** of information processing cost shocks from capital markets to labor markets
- Introduces EDGAR as shock to union information costs, exploiting staggered timing for identification
- Documents that disclosure stickiness, while real, **can be overcome** when proprietary costs are sufficiently high
- Hand-collects management forecasts pre-EDGAR (increases 1991-1994 sample from 126 to 974 forecasts), enabling analysis in period with limited data

**Policy implications:**
- SEC mandates designed to help investors can have **unintended consequences** for other stakeholders
- Transparency-enhancing regulation may trigger strategic firm responses that partially undermine goals
- Policymakers should consider **multi-stakeholder effects** when designing disclosure infrastructure
- Despite strategic responses, net information environment improvement occurred (lower bid-ask spread, lower illiquidity)

## Notes and Caveats

**Limitations:**
- **Disclosure stickiness**: Despite documenting reductions, economic magnitude relatively modest (8-12% decreases); firms limited in how much they can cut
- **Measurement**: DQ standard deviation only 0.056, limiting variation; economic effect on DQ is small (-0.3%)
- **Alternative mechanisms**: Cannot fully separate managers' desire to withhold information from unions vs. from other stakeholders (though cross-sectional tests support union-specific channel)
- **Firm choices**: Some firms voluntarily switched phase-in groups (73 firms, 2.15% of sample), though analysis shows switching unrelated to unionization

**Identification concerns:**
- **Selection**: Assignment to phase-in groups random conditional on size, but size differences exist; addressed via PSM matching on market cap
- **SUTVA violation**: Highly unionized firms reducing disclosures might affect less unionized control firms in same industry; addressed by matching controls from different industries
- **Stacked regression weakness**: Using only not-yet-treated controls substantially reduces power for firm-year sample (only 1994 treatment usable); firm-quarter sample restores power

**Data constraints:**
- **Management forecast data**: IBES coverage limited pre-1995; hand-collection mitigates but introduces potential measurement error
- **Internet usage data**: Only available from CPS Nov 1994 (8 questions); subsequent years have different questions, limiting longitudinal analysis
- **Union data**: Industry-level measure may miss firm-specific variation; firm-level measure (UNION_FS) only available post-EDGAR from 10-Ks

**Robustness:**
- Results hold with industry fixed effects (instead of firm FE)
- Results hold treating UNION as indicator (highest quintile) or decile ranks (instead of continuous)
- Results hold excluding fiscal years containing phase-in dates
- Results hold using IBES-only forecasts or IBES + hand-collected EPS only
- Results hold in alternative settings (gradual internet adoption, SOX implementation)
- Results hold excluding group switchers

**Unresolved questions:**
- Long-term effects: Do firms eventually return to higher disclosure levels as unions adapt?
- Magnitude of welfare effects: How much does strategic response harm investors vs. benefit shareholders via improved bargaining position?
- Other stakeholders: Did EDGAR trigger similar strategic responses toward customers, suppliers, or competitors?
- Optimal disclosure policy: What disclosure requirements balance investor protection, small firm compliance costs, and labor market effects?
- Union sophistication: Which specific union activities (organizing, negotiations, strikes) benefited most from EDGAR?

