---
title: "IQ from IP: Simplifying search in portfolio choice"
type: source
authors: ["Chen, Huaizhi", "Cohen, Lauren", "Gurun, Umit", "Lou, Dong", "Malloy, Christopher"]
year: 2020
slug: chen-2020-iq-from-ip-simplifying-search-in-portfolio-choice
tags: ["institutional investors", "insider trading", "EDGAR", "portfolio choice", "search costs", "information acquisition", "tracking behavior", "abnormal returns"]
raw_markdown: "[[raw_markdown/papers/chen-2020-iq-from-ip-simplifying-search-in-portfolio-choice]]"
status: canonical
---

# IQ from IP: Simplifying search in portfolio choice (2020)

> **Paper claim** — Institutional investors simplify portfolio choice by persistently tracking a specific subset of corporate insiders through EDGAR, with tracked insider purchases generating 12% annualized alpha and tracked sales avoiding 7% annualized losses—demonstrating that investors develop comparative advantages by monitoring select insiders with whom they share educational and geographic connections.

Raw markdown: [[raw_markdown/papers/chen-2020-iq-from-ip-simplifying-search-in-portfolio-choice]]

## Research Question

How do institutional investors reduce the dimensionality of the portfolio choice problem in an era of information proliferation? Specifically, do fund managers track a persistent subset of corporate insiders, and if so, do trades following these tracked insiders generate abnormal returns?

## Model / Experimental Design

The study links SEC EDGAR web server logs to institutional trading data to observe fund manager information acquisition:

- **Sample period**: 2004-2015 (EDGAR logs) matched with 13F holdings (quarterly) and ANcerno trades (daily for subset)
- **IP address matching**: 779 unique 13F institutions from top 2,000 by AUM matched to IP addresses via MaxMind database; de-anonymized EDGAR cipher using static mapping
- **Sample size**: Over 400 million EDGAR form requests by institutional IPs; 1,964,350 insider trades (Forms 3, 4, 5)
- **Key innovation**: First study linking individual institutional investors' EDGAR search behavior to specific insider trades and portfolio choices
- **Data sources**: SEC EDGAR logs, Thomson Reuters 13F holdings, Thomson Reuters insider transactions, ANcerno daily trades, BoardEx (insider profiles), Morningstar (fund manager profiles)

**Persistence analysis specification:**
- **Firm-level**: $P(\text{CheckedFirm}_{i,t+1}) = f(\text{CheckedFirm}_{i,t}, \text{controls})$
- **Insider-level**: $P(\text{CheckedInsider}_{i,t+1}) = f(\text{CheckedInsider}_{i,t}, \text{controls})$
- Fixed effects: Portfolio FE, year × stock FE, year × stock × insider FE
- Standard errors: Double clustered by quarter and firm

**Trading direction specification:**
- $\text{FundDirection}_{i,t} = \alpha + \beta \text{CheckedInsiderDirection}_{i,t} + \gamma \text{UncheckedInsiderDirection}_{i,t} + \text{FE} + \varepsilon$
- FundDirection ∈ {-1, 0, 1}; CheckedInsiderDirection ∈ {-1, 0, 1}
- Fixed effects: Time FE, institution FE, or time × institution FE

**Return analysis:**
- Equal-weighted calendar-time portfolios over 135-month sample
- Timing: Observe tracking/trading in quarter t-1, measure returns in quarter t
- Benchmarks: Raw returns, DGTW-adjusted, Fama-French four-factor alpha
- Multiple counterfactuals: all other holdings, other buys/sells, checked but not traded, unchecked insider trades

## Main Results

**Tracking persistence (Table 4, Panel A):**
- Institution downloading insider filing from firm increases likelihood of downloading again next quarter by **41.3 percentage points** (t=14.37)
- **Unconditional probability** only 4.8%, so this represents **8-fold increase**
- With full fixed effects (portfolio + year × stock), persistence remains **25.5%** (t=11.86)
- **Individual insider-level**: 18.7pp increase in probability of downloading same executive's filing (t=9.20); with full FE: 13.3% (t=6.31)
- **Unconditional probability** of downloading specific insider: 1.13%

**Trading coordination (Table 5):**
- Institutions trade in same direction as checked insiders: coefficient on CheckedInsiderDirection **0.087** (t=4.75)
- **Economic magnitude**: If checked insider buys, institution's buy probability increases 15% of unconditional likelihood (51% to 59%); if checked insider sells, institution's sell probability increases 16% (47% to 55%)
- Effect significant controlling for time × institution fixed effects (absorbing all institution-quarter trading patterns)
- CheckedInsiderDirection coefficient **significantly different** from UncheckedInsiderDirection (Wald test p<0.001)

**Portfolio returns - Tracked insider buys (Table 6, Panel A):**
- Average institutional holding: 34 bps four-factor alpha per quarter (t=2.16)
- **Tracked insider buy + institution buy**: long-short spread vs. all other non-checked holdings: **300 bps per quarter** (t=2.08), or **12% annualized alpha**
- Tracked buy vs. all other institution buys: **300 bps per quarter** (t=2.10)
- Tracked buy vs. checked but not bought: **325 bps per quarter** (t=1.91)
- Tracked buy vs. unchecked insider buy + institution buy: **297 bps per quarter** (t=2.09)
- Returns concentrated in long leg (tracked trades), not short leg

**Portfolio returns - Tracked insider sells (Table 6, Panel B):**
- Tracked insider sell + institution sell vs. all other non-checked holdings: **-189 bps per quarter** (t=-3.50), or **7.6% annualized avoidance**
- Tracked sell vs. all other institution sells: **-190 bps per quarter** (t=-3.48)
- Tracked sell vs. checked but not sold: **-149 bps per quarter** (t=-2.15)
- Tracked sell vs. unchecked insider sell + institution sell: **-183 bps per quarter** (t=-3.41)

**Returns across firm characteristics (Table 7, Panel A):**
- Outperformance holds across: **large and small firms**, **value and growth**, **high and low past returns**, **high and low turnover**
- Slightly stronger in **low institutional ownership** firms (four-factor alpha difference significant)

**Returns across insider characteristics (Table 7, Panel B):**
- **Routine vs. opportunistic** trades (Cohen et al. 2012): outperformance in both, larger for opportunistic (454 bps vs. 346 bps per quarter)
- **Top officers** (CEO, chairman, CFO, president): 410 bps per quarter (t=2.97)
- **CEO & chairman specifically**: 333 bps per quarter (t=1.71)
- Managers able to identify profitable trades **within** subsets known to be more informative

**Timing from daily ANcerno data (Figs. 2-3):**
- Almost **50% of tracked trades occur within 30 days** after insider trade filing
- Far less trading occurs before insider trade or after 30-day window
- Substantial return accrual in days/weeks following tracked trade
- Chi-square test rejects equal distribution across time windows (p<0.001)

**Long-run returns (Online Appendix Fig. A1):**
- Outperformance **persists for multiple quarters**; does not reverse
- Suggests information in tracked trades important for **fundamental firm value**, not temporary mispricing

## Mechanisms Identified

> **Paper claim** — Fund managers rationally choose to track insiders with whom they have comparative advantages in interpreting public trades—through alumni networks, geographic proximity, or other connections—allowing them to obtain private contextual information about public trades (e.g., whether a sale is for personal liquidity vs. information-based) that helps them profitably act on a subset of insider transactions.

**Comparative advantage logic:**
- Fund managers evaluated on **relative performance** vs. peers (Morningstar, Kiplinger, Barron's rankings)
- Tournament setup incentivizes finding signals with **comparative advantage** over other managers
- Insider trades attractive because: (1) insiders have privileged information by definition; (2) connections enable private contextual information acquisition
- Example: After insider sells, connected manager can inquire whether sale for vacation home purchase (legal to discuss) vs. negative firm information

**What institutions track (Table 8):**
- **CEOs**: 28.7% of downloads vs. 9.8% of all insider profiles (difference +18.8%, p<0.001)
- **Presidents**: 33.7% vs. 19.9% (+13.8%, p<0.001)
- **Chairmen**: 27.3% vs. 9.5% (+17.8%, p<0.001)
- **CFOs**: 16.2% vs. 10.0% (+6.2%, p<0.001)
- **Accountants**: 15.6% vs. 11.3% (+4.3%, p<0.001)
- **Outside directors**: 54.6% vs. 70.2% (-15.7%, p<0.001) — tracked **less**
- **PhDs**: 6.5% vs. 7.2% (-0.7%, p<0.001) — tracked **less**

**Cherry-picker fund managers (Table 9):**
- Within 13F families, identify individual portfolio managers whose trades correlate most with checked insider trades (β significant at 90% level)
- Cherry-pickers disproportionately located in **Massachusetts** (30.6% vs. 22.7%, +8.0%, p<0.01) and **Maryland** (11.4% vs. 7.4%, +4.0%, p<0.10)
- Cherry-pickers disproportionately attended **Wisconsin** (+1.5%, p<0.01), **SUNY** (+0.7%, p<0.01)

**Education and location links (Table 10):**
- **Education link** (same university): increases match probability **0.349%** (t=2.76); with full FE: **0.391%** (t=3.91)
- **Location link** (same state): increases match probability **1.40%** (t=4.98); with full FE: **0.502%** (t=2.20)
- **Lagged match**: 21.9% (t=12.32), showing persistence even controlling for links
- Results hold with insider education FE, manager education FE, insider location FE, manager location FE

**Why tracking works:**
- Insiders may legally share contextual information about their trades (personal liquidity needs, vacation home, divorce) that isn't material non-public information
- Connected managers can more easily/cheaply contact insiders to obtain this context
- Public trade becomes more interpretable with private contextual information
- Competitor funds without connections face higher costs obtaining same information

Links: [[institutional-investors]], [[insider-trading]], [[EDGAR]], [[comparative-advantage]], [[information-acquisition]]

## Methods and Measures

**IP address de-anonymization (Online Appendix A5):**
- SEC EDGAR logs mask fourth octet of IP with three-letter cipher (e.g., 68.4.102.bdc)
- Authors construct cipher table mapping masked octets to actual values (Table 1)
- Hand-match 13F institution names to MaxMind IP ownership database
- Identify 779 unique institutions from top 2,000 by AUM

**Insider trade identification:**
- Forms 3, 4, 5 and amendments from SEC EDGAR
- Each form has accession number (e.g., 0000891020-04-000160 for Tim Cook trade)
- Match accession numbers to Thomson Reuters insider transaction database
- Hand-collect management forecasts from PR Newswire, Business Wire, Factiva (increases 1991-1994 forecasts from 126 to 974)

**Cherry-picker identification:**
- For each portfolio j in 13F family k, run: $\text{FundDirection}_{j,i,t} = \alpha_{j,t} + \beta_{j,t} \cdot \text{InsiderDirection}_{k,i,t} + \varepsilon_{j,i,t}$
- If β significant at 10% level, label fund j as "cherry picker" at time t
- FundDirection ∈ {-1, 0, 1}: sell, hold, buy
- InsiderDirection ∈ {-1, 0, 1}: checked insiders sold, no trade, bought

**Biographical data collection:**
- **BoardEx**: 53,744 corporate insider profiles (education, positions, memberships)
- **Morningstar**: 225 mutual fund manager profiles matched to sample
- Manual parsing of fund manager education to match current manager at trade time

**Portfolio return construction:**
- **Timing convention**: Track/trade in quarter t-1, measure returns in quarter t
- **Weighting schemes**: Equal-weighted (main), value-weighted (holdings), trade-weighted (trade size) in appendix
- **Conservative timing test** (Online Appendix A1): Insider trade and download in quarter t-1, manager trade in quarter t-2, returns measured in quarter t → still significant
- **ANcerno daily trades**: Subset of 91 institutions matched to 13F data for daily timing tests

**Form download patterns (Table 2, Panel A):**
- After removing mass downloads (>3,000 filings/day), Form 4 represents **7.2%** of institutional downloads
- Form 4 represents **36.6%** of all EDGAR forms filed (most common filing type)
- Institutions also download 10-K (17.5%), 10-Q (17.4%), 8-K (17.8%)

Links: [[EDGAR-data]], [[IP-address-matching]], [[institutional-trading-data]]

## Concepts Engaged

- **Search problem in portfolio choice**: With hundreds of thousands of daily information signals, investors must reduce dimensionality to identify profitable signals (Grossman-Stiglitz)
- **EDGAR**: SEC's Electronic Data Gathering, Analysis, and Retrieval system; electronic filing platform since 1993-1996 phase-in
- **Insider trading**: Corporate insiders (officers, directors, 10% owners) trading own company stock; must file Forms 3, 4, 5 with SEC
- **Form 4**: Filed within 2 business days of insider transaction; reports changes in beneficial ownership
- **Comparative advantage in information processing**: Investor's relative edge in collecting/interpreting specific signals vs. competitors
- **13F filings**: Quarterly reports by institutional investment managers with >$100M AUM disclosing long equity positions
- **Tracking behavior**: Persistent monitoring of specific firms or insiders through repeated EDGAR downloads
- **Cherry-picker fund managers**: Individual portfolio managers within institutional families whose trades correlate most with checked insider trades
- **ANcerno database**: Daily institutional trading data from consulting firm working with pension sponsors, mutual fund families, brokerages

Links: [[search-costs]], [[EDGAR]], [[insider-trading]], [[institutional-investors]]

## Connection to Debates

> **Paper claim** — The study provides micro-foundations for how delegated portfolio managers approach the fundamental search problem, showing they rationally specialize in monitoring select insiders rather than attempting to process all signals—shifting focus from what managers trade to how they decide what to monitor, with implications for understanding active management value-added.

**Mutual fund performance debate**: Contributes to literature on whether managers exhibit stock-picking ability. While many studies find managers fail to outperform (Jensen 1968; Malkiel 1995; Carhart 1997), others find ability (Grinblatt and Titman 1989, 1993; Daniel et al. 1997). This paper shows managers **do** outperform on tracked subset.

**Insider trading literature**: Extends findings that insider buys predict positive returns (~50-100 bps/month) but insider sells show little predictability (Lorie and Niederhoffer 1968; Jaffe 1974; Jeng et al. 2003). **Key contribution**: institutions profitably track **both** buys and sells—solving puzzle of uninformative insider sales (which represent >80% of insider trades).

**Characteristics predicting insider trade profitability**: Prior work shows CEO/top officer trades (Ravina and Sapienza 2010) and opportunistic trades (Cohen et al. 2012) more profitable. This paper shows managers can **further select within** these subsets, identifying which CEO/opportunistic trades to follow.

**Information acquisition and EDGAR**: Builds on literature showing EDGAR improves information environment (Drake et al. 2015; Gao and Huang 2020) by demonstrating institutional investors' **heterogeneous usage**—not all investors use EDGAR equally, and tracking patterns reveal comparative advantages.

**Connections and networks**: Extends evidence that fund managers earn higher returns on holdings connected through education networks (Cohen et al. 2008) and that location matters (Coval and Moskowitz 1999, 2001). Shows connections facilitate **information acquisition** about insiders, not just firms.

**Limited attention and dimensionality reduction**: Relates to literature on investors' bounded attention (Merton 1987; Hirshleifer and Teoh 2003) and information overload. While that literature focuses on **what** investors miss, this paper shows **how** successful investors cope—by specializing in monitoring specific insiders.

Links: [[mutual-fund-performance-debate]], [[insider-trading-literature]], [[information-acquisition-debate]]

## Theoretical / Empirical Significance

**Theoretical contributions:**
- **Micro-foundations for search**: First paper showing exactly what large portfolio managers monitor and how this translates to portfolio choices
- **Comparative advantage mechanism**: Institutions rationally specialize in signals where they have edge over competitors (via connections)
- **Tournament model implications**: Relative performance evaluation incentivizes finding signals with comparative advantage, not necessarily signals with highest absolute returns
- **Solves insider-sale puzzle**: Shows insider sales **are** informative to connected institutions who can distinguish liquidity-driven from information-driven sales

**Empirical contributions:**
- **Novel data**: First linking of institutional IP addresses to EDGAR downloads and specific insider trades at daily/filing level
- **Persistence measurement**: Tracking persists over time (41.3pp increase firm-level, 18.7pp insider-level)
- **Return predictability**: 12% annualized alpha on buys, 7.6% annualized alpha on sells—economically large
- **Mechanism evidence**: Education/location links predict tracking; cherry-picker fund managers concentrated in fundamental stock-picking hubs (Boston, Maryland)
- **Timing evidence**: Daily ANcerno data shows most tracking trades occur within 30 days post-insider-trade

**Magnitude and economic significance:**
- 300 bps per quarter = **12% annualized** four-factor alpha on tracked buys
- 190 bps per quarter = **7.6% annualized** avoidance on tracked sells
- Returns do not reverse over multiple quarters, suggesting fundamental information
- Institutions only download 4.8% of portfolio firm insiders each quarter, but those downloads highly predictive

**Practical implications:**
- **For investors**: Developing connections to specific insiders through alumni networks, location may provide edge
- **For regulators**: Tracking behavior suggests some sophisticated investors extract significant alpha from public filings; raises questions about level playing field
- **For firms/insiders**: Connected institutions may trade on contextual information about insiders' personal circumstances, not material non-public information
- **For active management**: Evidence suggests value-added comes from specialization and connections, not broad monitoring

## Notes and Caveats

**Sample characteristics:**
- 779 institutions matched (from top 2,000 by AUM); coverage biases toward large, sophisticated investors
- Over 400 million EDGAR form requests; Form 4 downloads 7.2% after removing mass downloads
- Top 30 institutions (Table 3) include: Capital Research, Fidelity, T. Rowe Price, Wellington, Vanguard—major fundamental stock pickers
- Form 4 represents 36.6% of all EDGAR forms filed (most common filing type)

**Identification and causality:**
- **Timing**: Majority of tracked trades occur **after** insider trade filing (Figs. 2-3), not before
- **Conservative test** (Online Appendix A1): Forcing minimum 90 days from insider trade to return measurement; results still significant
- **Falsification**: Institutions choosing **not to follow** checked insider trades show weaker return predictability
- **Counterfactuals**: Multiple benchmarks (all holdings, other buys/sells, checked but not traded, unchecked insider trades) all show tracked trades outperform

**Limitations:**
- **Cannot directly observe** private conversations between fund managers and insiders; mechanism inferred from education/location links
- **Sample period** 2004-2015; post-sample performance unknown (though Online Appendix A4 excludes post-2013, results similar)
- **Survivorship**: Only observe institutions/managers persisting through sample period
- **Tracking measurement**: IP ranges from myip.ms based on past 5 years; historical ownership (WHOWAS) test in subset (6,308 obs) confirms results
- **ANcerno subsample small**: Only 91 institutions matched for daily timing tests; lower statistical power but patterns consistent

**Data constraints:**
- **IP address changes**: myip.ms captures current ownership; historical test (ARIN WHOWAS) limited to U.S. lenders in North America
- **13F quarterly reporting**: Holdings reported quarterly with 45-day lag; daily ANcerno data provides more granular timing for subset
- **Institution vs. fund manager**: 13F reports at management company level; cherry-picker tests isolate individual portfolio managers
- **Insider classification**: BoardEx profiles may miss some insiders; Morningstar fund manager data incomplete for all funds

**Unresolved questions:**
- **Mechanism details**: Exactly what contextual information do connected managers obtain from insiders? Surveys/interviews could illuminate.
- **Optimal tracking intensity**: How many insiders should a manager track? Diminishing returns to monitoring?
- **Competitive dynamics**: As more institutions track same insiders, do returns decline? Arms race in connection-building?
- **Regulatory implications**: Should regulators restrict contextual information sharing? Define boundaries of material non-public information?
- **Scalability**: Can strategy scale, or does it rely on small number of well-connected managers?
- **International applicability**: Does tracking work in other countries with different insider trading regulations?
- **Other signals**: Do managers also track analyst reports, media articles, patent filings with similar persistence?

