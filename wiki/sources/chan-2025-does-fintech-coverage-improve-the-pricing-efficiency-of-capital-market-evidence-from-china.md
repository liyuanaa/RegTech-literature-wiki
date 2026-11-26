---
title: "Does FinTech coverage improve the pricing efficiency of capital market? Evidence from China"
type: source
authors: ["Chan, Kam C.", "Chen, Liangyin", "Huang, Jun", "Li, Ya"]
year: 2025
slug: chan-2025-does-fintech-coverage-improve-the-pricing-efficiency-of-capital-market-evidence-from-china
tags: ["FinTech", "stock price synchronicity", "pricing efficiency", "information asymmetry", "emerging markets", "China", "FinTech advisory firms"]
raw_markdown: "[[raw_markdown/papers/chan-2025-does-fintech-coverage-improve-the-pricing-efficiency-of-capital-market-evidence-from-china]]"
status: canonical
---

# Does FinTech coverage improve the pricing efficiency of capital market? Evidence from China (2025)

> **Paper claim** — FinTech advisory coverage from independent, technologically sophisticated firms reduces stock price synchronicity in China's emerging market by injecting firm-specific information into stock prices, particularly through finance and corporate governance topics, with FinTech coverage proving superior to traditional analyst coverage in emerging market information production.

Raw markdown: [[raw_markdown/papers/chan-2025-does-fintech-coverage-improve-the-pricing-efficiency-of-capital-market-evidence-from-china]]

## Research Question

Does coverage by FinTech advisory firms improve capital market pricing efficiency in China's emerging market? Specifically, does FinTech coverage reduce stock price synchronicity by incorporating more firm-specific information into stock prices, and how does this compare to traditional analyst coverage?

## Model / Experimental Design

The study examines all Chinese A-share listed firms from 2010-2019 and their coverage by FinTech advisory firms:

- **Sample**: 24,267 firm-year observations from Shanghai and Shenzhen Stock Exchanges (2010-2019), excluding financials, IPO years, distressed firms, missing data
- **Data sources**: China Stock Market and Accounting Research (CSMAR), WIND, China's FinTech Enterprises Database
- **Specification**: $\text{SYNCH}_{i,t} = \beta_0 + \beta_1 \text{FT}_{i,t} + \text{CONTROL} + \text{INDUSTRY} + \text{YEAR} + \varepsilon_{i,t}$
- **Fixed effects**: Industry and year fixed effects; standard errors clustered at firm level
- **Identification strategies**: Firm fixed effects, propensity score matching (1:1 with replacement), difference-in-differences using smart city pilot program as exogenous shock, 2SLS with provincial internet penetration as instrument

**Key measures:**
- **Stock price synchronicity (SYNCH)**: $\ln(R^2_i / (1 - R^2_i))$ where $R^2_i$ from market model: $\text{RET}_{i,t} = \alpha_0 + \alpha_1 \text{MARET}_t + \alpha_2 \text{INDRET}_{j,t} + \varepsilon_{i,t}$
- **FinTech coverage (FT)**: $\ln(1 + \text{number of times FinTech firms cover focal firm in year})$; identified by cross-checking FinTech firm names from database with CSMAR research reports
- **Alternative measures**: SYNCH_EQ (equally weighted market returns), SYNCH_LEADLAG (adding lead/lag returns per Dimson 1979)

**Control variables:** SIZE, ROA, LEV, CFO, GROWTH, SOE, BIG4, FIRSTHOLD, INDEPT, DUAL, QFII, MEDIA, ANALYST, VOLUNTARY

## Main Results

**Baseline results (Table 4):**
- FinTech coverage (FT) coefficient: **-0.048**, significant at 1% level
- **Economic magnitude**: One standard deviation increase in FT (0.551) translates to 0.026 decrease in SYNCH, approximately **8.18% of median firm's SYNCH**
- Results robust to both specifications (with/without full controls)

**Robustness tests (Table 5):**
- **Firm fixed effects**: Coefficients remain negative and significant at 1% level
- **PSM matching**: Coefficients negative at 1% level after matching treatment (covered) and control (uncovered) firms on all covariates
- **Exclusion of double-counting**: Using FT_exclusion (deleting info also reported by non-FinTech firms), coefficients remain negative at 1%
- **Alternative synchronicity measures**: Results hold for SYNCH_EQ and SYNCH_LEADLAG
- **DID with smart city shock**: TREAT×POST coefficients significantly negative; smart city pilot program (2012-2014) provides exogenous shock to FinTech coverage
- **IV estimation**: Using provincial internet penetration (INTERNET) as instrument; first-stage F-statistic 35.7, second-stage coefficients significantly negative

**Heterogeneous effects:**
- Effect **more salient** for firms with:
  - **High information asymmetry**: Chairperson and CEO same individual (DUAL=1)
  - **Less media coverage**
  - **Fewer analysts following**
  - **High-tech industries** (harder for investors to assess)

**Transmission mechanisms:**
- FinTech coverage reduces stock price synchronicity **primarily by reducing information asymmetry**
- Information gaps between companies and investors are key channel

**Economic outcomes:**
- FinTech coverage **increases stock liquidity** (measured by turnover, reduces illiquidity and bid-ask spread)
- **Reduces cost of debt** (COD) and **cost of equity** (COE)
- Improved pricing efficiency translates to real firm benefits

**Topic analysis:**
- **Topic diversity** lowers stock price synchronicity (more diverse coverage = more comprehensive information)
- **Finance-related coverage** particularly effective (coefficient on Finance_num significantly negative)
- **Corporate governance-related coverage** particularly effective (coefficient on CG_num significantly negative)
- **Negative tone coverage** more effective than positive/neutral (investors value critical assessment)
- **Firm-specific information** (measured by residuals from market/industry model of content) significantly reduces synchronicity

**Comparison with traditional analyst coverage:**
- **Univariate analysis**: FinTech coverage encompasses **more firm-specific information** than traditional analyst coverage (measured by FT_specific vs. analyst report content)
- Result consistent with FinTech coverage superior to traditional analysts in emerging market context

## Mechanisms Identified

> **Paper claim** — FinTech advisory firms use powerful computing capacity to synthesize information from multiple sources (public data via web scraping, non-public data from specialized providers, wisdom of crowds from social media) and provide independent, objective coverage (revenue from member subscriptions, not firm compensation), thereby reducing information asymmetry between firms and investors more effectively than traditional analysts in emerging markets.

**Independence and objectivity:**
- FinTech firms don't receive compensation from covered firms (unlike traditional analysts who may have conflicts)
- Revenue from member subscription fees, indirectly reflecting information usefulness
- No sell-side pressure or underwriting relationships

**Technological superiority:**
- More powerful computing capacity than traditional media or brokerage firms
- Can synthesize existing information across multiple channels
- Real-time data processing and analysis capabilities

**Information sources (from paper's investigation):**
1. **Public information via web scraping**: E-commerce transaction data, social media discussions, investor interaction platforms
2. **Non-public information**: Private channels, offline store transaction data from specialized providers
3. **Wisdom of crowds**: Aggregated insights from multiple information sources

**Information advantages over traditional analysts:**
- **Timeliness**: Real-time updates vs. periodic analyst reports
- **Comprehensiveness**: Multiple topics (production, marketing, operations, finance, governance) vs. narrower analyst focus
- **Reduced processing costs**: Lower costs for investors to acquire firm-specific information
- **Built-in monitoring**: Coverage itself creates governance pressure

**Why FinTech coverage works in emerging markets:**
- Traditional analysts **fail to disseminate firm-specific information** in China (Chan and Hameed 2006; Xu et al. 2013)
- Analysts in emerging markets may face greater conflicts of interest, less independence
- FinTech firms' technology-driven model provides alternative information channel
- Addresses opacity problem: China has high baseline stock price synchronicity (Chan and Hameed 2006)

**Topic-specific mechanisms:**
- **Finance and corporate governance topics**: More challenging for investors to assess independently; FinTech processing adds particular value
- **Diverse coverage**: Comprehensive picture across multiple dimensions reduces information gaps
- **Negative sentiment**: Critical assessment provides valuable counterweight to positive corporate communications

Links: [[information-asymmetry]], [[stock-price-synchronicity]], [[FinTech]], [[emerging-markets]]

## Methods and Measures

**FinTech coverage construction (following Ding et al. 2020):**
1. Identify FinTech advisory firm names from China's FinTech Enterprises Database (http://www.fintechdb.cn/)
2. Cross-check names with research reports in CSMAR to identify specific coverage
3. Count frequency of coverage per year, apply natural logarithm: FT = ln(1 + frequency)

**Stock price synchronicity (following Morck et al. 2000):**
- Run market model at firm-year level using weekly returns: $\text{RET}_{i,t} = \alpha_0 + \alpha_1 \text{MARET}_t + \alpha_2 \text{INDRET}_{j,t} + \varepsilon_{i,t}$
- Industry returns use CSRC industry classification
- Transform R-squared: $\text{SYNCH} = \ln(R^2_i / (1 - R^2_i))$
- Higher SYNCH = greater co-movement with market = less firm-specific information

**Identification strategies:**
1. **Firm fixed effects**: Control for time-invariant firm characteristics
2. **PSM**: 1:1 matching with replacement using all covariates to match treatment (covered) and control (uncovered) firms
3. **DID with smart city shock**: Smart city pilot program (2012-2014) as exogenous shock; improved information infrastructure enhances local FinTech development
   - TREAT = 1 if firm in pilot smart city, 0 otherwise
   - POST = 1 after city selected as pilot, 0 otherwise
   - Predict FinTech coverage increases for firms in treated cities
4. **IV approach**: Provincial internet penetration (households with internet / total households) as instrument
   - Relevance: Higher internet availability → more developed FinTech firms → greater coverage
   - Exclusion: Province-level internet unlikely to directly affect stock synchronicity (investors dispersed nationally)

**Topic analysis (Chinese textual analysis):**
- Classify coverage into topics: Operation, Investment, Finance, Corporate Governance
- Measure topic diversity: number of distinct topics covered
- Sentiment analysis: Positive, negative, neutral word counts
- Firm-specific information: Residuals from regressing normalized content on normalized industry and market content

**Comparison with analyst coverage:**
- Univariate analysis comparing firm-specific information content in FinTech vs. analyst reports
- Use same methodology (residuals from market/industry model) for both types of coverage

Links: [[stock-price-synchronicity]], [[textual-analysis]], [[difference-in-differences]], [[instrumental-variables]]

## Concepts Engaged

- **Stock price synchronicity**: Extent to which stock price moves with aggregate market; R² from market model
- **Firm-specific information**: Information about individual firm fundamentals (vs. market-wide information)
- **FinTech advisory firms**: Technology-driven firms providing financial analysis and investment advice (e.g., Lufax, Bairong in China)
- **Pricing efficiency**: Degree to which stock prices reflect all available information
- **Information asymmetry**: Gap in information between firm insiders and outside investors
- **Emerging markets**: Developing economies with less mature capital markets; higher baseline stock price synchronicity
- **Smart city**: Urban areas using information technology to improve government, economic, social functions; pilot program in China 2012-2014

Links: [[stock-price-synchronicity]], [[FinTech]], [[pricing-efficiency]], [[information-asymmetry]], [[emerging-markets]]

## Connection to Debates

> **Paper claim** — The study contributes to debates about FinTech's role in capital markets and information intermediaries in emerging markets, showing that technology-driven, independent coverage can improve pricing efficiency where traditional analysts fail, with particular implications for emerging market regulation and information infrastructure development.

**FinTech impact on capital markets**: Extends Chen et al. (2014) on SeekingAlpha and Grennan and Roni (2021) on U.S. FinTech coverage. Goes beyond by: (1) examining emerging market; (2) analyzing covered topics; (3) explicitly comparing with traditional analyst coverage.

**Information intermediaries in emerging markets**: Challenges conventional wisdom that emerging markets lack effective information channels. Shows FinTech can fill gap left by traditional analysts who fail to disseminate firm-specific information in China (Chan and Hameed 2006; Xu et al. 2013).

**Analyst effectiveness debate**: Contrasts with U.S. evidence where analysts improve market efficiency (Frankel et al. 2006; Devos et al. 2015). In China, traditional analysts increase stock price synchronicity; FinTech coverage decreases it.

**Technology and information processing**: Demonstrates that powerful computing capacity combined with independence can overcome information processing challenges for investors, particularly for hard-to-assess information (finance, corporate governance).

**Regulatory infrastructure debate**: Smart city pilot program (improving information infrastructure) enhances FinTech development, suggesting policy lever for improving market efficiency in emerging markets.

Links: [[FinTech-debate]], [[information-intermediaries-debate]], [[emerging-markets-debate]]

## Theoretical / Empirical Significance

**Theoretical contributions:**
- Shows technology-driven information intermediaries can succeed where traditional analysts fail in emerging markets
- Demonstrates that independence (subscription-based revenue) + technological capacity = effective information dissemination
- Extends stock price synchronicity literature to new type of information intermediary

**Empirical contributions:**
- **First comprehensive analysis** of FinTech advisory coverage effect on stock price synchronicity in emerging market
- **Novel dataset**: Hand-collected FinTech coverage from 40 firms over 2010-2019
- **Advanced Chinese textual analysis**: Topic classification, sentiment analysis, firm-specific information extraction
- **Multiple identification strategies**: Firm FE, PSM, DID with smart city shock, IV with internet penetration
- **Direct comparison**: FinTech vs. traditional analyst coverage in firm-specific information production

**Policy implications:**
- Information infrastructure investment (smart cities) can indirectly improve market efficiency via FinTech development
- Independence of information intermediaries matters—subscription model may work better than firm-compensation model in emerging markets
- Topic diversity and critical coverage (negative sentiment) valuable for investors
- Regulators should consider facilitating FinTech advisory development as complement/alternative to traditional analysts

## Notes and Caveats

**Sample characteristics:**
- Mean SYNCH: -0.394 (SD 0.879), comparable to other China studies (Xu et al. 2013)
- Mean FT: 0.331 (SD 0.551), indicating large variance across firms in coverage
- 40 FinTech advisory firms identified, initiating services 2010-2019

**Case study validation:**
- Kingkey Smart Agriculture: Received heightened FinTech attention during 2016-2018 control battle; synchronicity declined
- Guanghong Holdings (comparable firm): Lacked FinTech attention, no significant synchronicity decline
- Provides anecdotal support for causal relationship

**Limitations:**
- **China-specific**: Results may not generalize to other emerging markets or developed markets
- **FinTech firm selection**: Limited to firms in China's FinTech Enterprises Database; may miss some coverage
- **Causality**: Despite multiple identification strategies, residual endogeneity possible (firms seeking coverage, reverse causality)
- **Mechanism measurement**: Cannot directly observe investors' information processing; infer from synchronicity changes
- **Analyst comparison**: Univariate only; no multivariate comparison controlling for coverage characteristics

**Data constraints:**
- FinTech coverage data starts 2010; cannot examine longer-term trends
- Cannot observe individual investor behavior or trading based on FinTech coverage
- Topic classification relies on keyword matching; may miss nuanced content
- Firm-specific information measure is indirect (residuals from model)

**Identification concerns:**
- **Smart city selection**: Pilot cities chosen based on criteria (security, infrastructure, databases); may not be random
- **Internet penetration IV**: Province-level instrument may face weak instrument concerns (F-stat 35.7 acceptable but not very strong)
- **Omitted variables**: Other contemporaneous changes in China's market (e.g., increased retail investor participation) could confound

**Unresolved questions:**
- Mechanism by which individual investors use FinTech coverage (do they subscribe? Read free summaries? Learn from social media discussions?)
- Optimal level of FinTech coverage (diminishing returns? Threshold effects?)
- Whether FinTech coverage complements or substitutes for traditional analyst coverage
- Long-term effects: Will traditional analysts adapt? Will FinTech firms face conflicts of interest as they grow?
- Other market outcomes: Does FinTech coverage affect corporate decisions (investment, disclosure, governance)?
- International applicability: Can FinTech advisory model work in other emerging markets with different institutional features?

