---
title: "Does Information Bundling Enhance or Impede Managerial Learning from Capital Markets?"
type: source
authors: ["Ahçı, Mustafa", "Martens, Tim", "Sextroh, Christoph J."]
year: 2025
slug: ahc-does-information-bundling-enhance-or-impede-managerial-learning-from-capital-markets
tags: ["capital market feedback", "information bundling", "managerial learning", "patent disclosures", "USPTO", "innovation", "stock price informativeness"]
raw_markdown: "[[raw_markdown/papers/ahc-does-information-bundling-enhance-or-impede-managerial-learning-from-capital-markets]]"
status: canonical
---

# Does Information Bundling Enhance or Impede Managerial Learning from Capital Markets? (2025)

> **Paper claim** — Bundling multiple patent disclosures on the same day reduces managers' ability to extract clear feedback from market reactions, with patents released separately receiving 1.64% more self-citations and firms with more separate information releases producing more valuable innovations in the future—demonstrating that the structure of information releases affects managerial learning from capital markets.

Raw markdown: [[raw_markdown/papers/ahc-does-information-bundling-enhance-or-impede-managerial-learning-from-capital-markets]]

## Research Question

Does the bundling of information releases affect managers' ability to gather decision-relevant information from capital market feedback? Specifically, when multiple pieces of firm-specific information are disclosed simultaneously (e.g., multiple patent grants on the same day), can managers still attribute market price reactions to specific disclosures to inform future investment decisions?

## Model / Experimental Design

The study exploits USPTO's "Patent Tuesdays" disclosure mechanism, which creates plausibly exogenous variation in information bundling:

- **Sample**: 1,964,350 patents granted to U.S. public firms (1976-2020) from Kogan et al. (2017) database
- **Setting**: USPTO publishes patent grants weekly on Tuesdays; exact timing determined by examination process, not by firms
- **Identification**: Within-firm, within-release-day variation in number and similarity of simultaneously granted patents
- **Specification**: $\log(1+\text{Self-citations}_{PATENT,10y}) = \omega_1 \text{Market feedback}_{PATENT} + \omega_2 \text{Separate info release}_{PATENT/TECH} + \omega_3 \text{Market feedback}_{PATENT} \times \text{Separate info release}_{PATENT/TECH} + \text{Controls} + \text{Fixed effects} + \varepsilon$
- **Fixed effects**: Firm × technology class, technology class × grant day, industry × year, release cluster (adjacent patent counts), number of patents
- **Standard errors**: Two-way clustered by firm and year

**Key measures:**
- **Separate info release (PATENT)**: $1 / \text{number of firm's patents granted on day } t$; higher values = more separate releases
- **Separate info release (TECH)**: $1 / \text{number of unique technology classes on day } t$; captures technology-level feedback clarity
- **Market feedback (PATENT)**: Natural log of Kogan et al. (2017) patent valuation based on market reactions (filters noise from raw returns)
- **Self-citations (PATENT, 10y)**: Number of times firm cites its own patent in future applications within 10 years; tracks follow-on investment
- **Explorativeness**: New knowledge citations / total citations; distinguishes exploratory vs. exploitative innovations

## Main Results

**Baseline information bundling effects (Table 2):**
- Patents released separately generate **1.64% more self-citations** than when two patents released same day (coefficient on Separate info release PATENT: 0.0324, p<0.05)
- Two patents in **same technology class** generate **1.48% more self-citations** than two in different classes (coefficient on Separate info release TECH: 0.0291, p<0.05)
- Market feedback coefficient on interaction: **0.0158** (p<0.01), indicating managers weigh market valuations more heavily when fewer patents released simultaneously

**Patent characteristics - Explorativeness (Table 4):**
- Effect **stronger for exploratory patents** (above-median new knowledge): interaction coefficient significantly larger (p<0.05)
- Managers rely more on market feedback for riskier innovative strategies where external signals most valuable
- Results not driven by correlation between innovation cycles and patent clustering

**Competitor learning (Table 5):**
- **Non-self-citations** (citations by other firms) also increase with separate information releases
- Market reactions to patent grants more predictive of competitor follow-on innovation when information unbundled
- Information structure affects not only focal firm but also competitors' ability to extract signals

**Firm-level innovation quality (Tables 6-7):**
- Firms with higher **Separate info release exposure** (average across all Patent Tuesdays in year) produce **more valuable future patent portfolios**
- Effect significant for patents applied for in t+1, t+2, t+3 (p<0.01 across all specifications)
- Results hold with firm fixed effects and industry-specific time trends, excluding extreme patent counts
- **Scientific quality** (citations, Kelly et al. 2021 importance measure) also increases with separate information exposure

**Robustness:**
- **Falsification test (Table 3)**: No effect for private firms (who cannot observe market reactions); effect significant only for public firms
- Release cluster fixed effects control for measurement error in market feedback due to information processing differences
- Results robust to: linear treatment variable, excluding concurrent events, excluding top/bottom 5% by patent count
- Alternative market feedback measures (aggregate daily value, characteristic-based allocation) yield consistent results

## Mechanisms Identified

> **Paper claim** — When multiple pieces of information are released simultaneously, the market reaction aggregates across all disclosed items, making it difficult for managers to attribute price signals to specific investments. Separate releases provide clearer feedback that managers can link to particular technologies, enabling more informed future investment decisions—especially for exploratory innovations where feedback is most valuable.

**How bundling impairs learning:**
- **Signal attribution problem**: Multiple patents released same day → aggregate market reaction reflects combined assessment → managers cannot infer clear feedback for individual patents
- **Technology-level feedback**: Even with same number of patents, releases in same technology class provide clearer technology-specific signals than releases across different classes
- **Nonlinearity**: Marginal effect of additional bundled patent decreases (inverse functional form captures diminishing confusion)

**Why managers need market feedback for innovation:**
- **Inherent uncertainty**: R&D success depends on factors outside firm control (Kumar and Li 2018; Manso 2011)
- **Continuous decision process**: Managers make micro-judgments repeatedly reassessed as uncertainty evolves (Packard et al. 2017)
- **Market as information aggregator**: Collective assessment of market participants reveals new information even to insiders (Grossman 1976; Hayek 1945)
- **Confirmatory signals**: Market reactions provide timely feedback on viability of ongoing activities and future opportunities

**Why effect stronger for exploratory patents:**
- **Less prior knowledge**: Managers have by definition less information about exploratory endeavors → greater need for external signals
- **Higher risk**: Exploratory innovations riskier than exploitative refinements → managers incorporate broader information set (Bai et al. 2016; Ferracuti and Stubben 2019)
- **Observable patterns**: Firms putting more weight on market feedback for exploratory patents suggests they're reacting to market signals, not just private information

**Firm-level mechanism:**
- **Rendering data infrastructure**: Better feedback → more informed investment allocation → higher-quality patent portfolios
- **Path dependency**: Self-citations indicate building on prior technologies; clearer feedback guides which paths to pursue
- **Competitive dynamics**: Separate releases also help competitors extract signals → may affect firm strategic disclosure choices

Links: [[capital-market-feedback]], [[information-bundling]], [[managerial-learning]], [[patent-disclosures]]

## Methods and Measures

**USPTO "Patent Tuesdays" as natural experiment:**
- Patent grants announced weekly on Tuesdays via Official Gazette (unless federal holiday)
- Average pendency: 24 months from filing to grant/abandonment; range much wider
- 73.3% of applications filed concurrently with other firm applications; only 4.4% also granted simultaneously
- After issue fee payment, average 50.7 days (SD 27.02) until grant
- Timing determined by USPTO administrative processes, not firm strategic considerations

**Self-citations as measure of follow-on investment:**
- Firms referencing own patents in new applications indicates building on existing knowledge (Hall et al. 2005; Bena and Li 2014)
- Demonstrates commitment to developing particular technology paths
- Patent-level measure allows tracking specific investments back to specific feedback signals
- 10-year window captures meaningful follow-on (robust to 3-year, 5-year windows)

**Market feedback measurement (Kogan et al. 2017):**
- Based on idiosyncratic returns (firm return minus market return) around patent grant, adjusted by unconditional grant probability
- Filters component related to patent value from noise more effectively than raw cumulative abnormal returns
- **Equal allocation assumption**: Aggregate market reaction divided equally among patents granted same day (principle of indifference)
- Validated through: (1) tests with aggregate daily value as feedback; (2) characteristic-based allocation models; (3) firm-level tests abstracting from allocation entirely

**Fixed effects strategy:**
- **Firm × technology class FE**: Control for differences in citation behavior within firm across technology classes (core vs. peripheral)
- **Technology class × grant day FE**: Avoid truncation bias (earlier grants have more time to accumulate citations)
- **Industry × year FE**: Control for industry-wide changes in innovation quality and investment strategies
- **Release cluster FE** (adjacent patent counts): Compare patents released with 1-2 patents vs. 2-3 patents vs. 3-4 patents, etc.; controls for measurement error
- **Number of patents FE**: Holds constant patent count, exploits variation in technology class distribution only

**Explorativeness measurement:**
- Following Benner and Tushman (2003), Custódio et al. (2019), Fitzgerald et al. (2021), Gao et al. (2018)
- New knowledge citations (not in firm's existing knowledge base t-5 to t-1) / total citations
- Firm's existing knowledge: patents produced by firm or cited by firm's patents in prior 5 years
- Higher values = more exploratory innovation

Links: [[USPTO-patent-system]], [[patent-valuation]], [[self-citations]], [[difference-in-differences]]

## Concepts Engaged

- **Capital market feedback**: Market prices reflecting collective information that managers observe and extract for real decisions (Bond et al. 2012; Goldstein 2022)
- **Information bundling**: Releasing multiple pieces of firm-specific information simultaneously (e.g., earnings with management forecasts, multiple patents same day)
- **Managerial learning**: Managers incorporating information from market reactions into subsequent decision-making (Chen et al. 2007; Luo 2005; Bakke and Whited 2010)
- **Patent Tuesdays**: USPTO's weekly publication of granted patents via Official Gazette every Tuesday
- **Self-citations**: Firm referencing its own prior patents in new patent applications; indicates building on existing technologies
- **Exploratory vs. exploitative innovation**: Exploration generates new knowledge; exploitation refines existing knowledge (March 1991)
- **Idiosyncratic volatility**: Stock return variation not explained by market factors; Kumar and Li (2018) show positive association with innovation investment response rate
- **Patent value**: Economic value of patent approximated by market reaction to grant announcement (Kogan et al. 2017; Pakes 1985)

Links: [[capital-market-feedback]], [[information-bundling]], [[patent-disclosures]], [[innovation-measurement]]

## Connection to Debates

> **Paper claim** — The study takes Ramanan (2015) theory to data, showing that bundling reduces managerial learning from market reactions, with important implications for disclosure regulation debates—mandatory bundled releases may impede managers' ability to benefit from market feedback, suggesting disclosure policies should consider both informational efficiency and feedback effects.

**Capital market feedback literature**: Extends evidence on managerial learning (Luo 2005; Chen et al. 2007; Bakke and Whited 2010; Goldstein et al. 2021 survey of Chinese firms) by showing feedback effectiveness depends on information structure, not just existence.

**Disclosure regulation debate**: While literature shows disclosures affect feedback (Bae et al. 2022; Fox et al. 2023 on soliciting feedback; Chen et al. 2021; Gao and Liang 2013; Goldstein and Yang 2019 on crowding out informed trading), this paper shows **how information is disclosed** matters—bundled mandatory releases may unintentionally impede feedback channel.

**Information bundling motivations**: Prior research documents strategic bundling to bury bad news (Kothari et al. 2009), manage perceptions (Chapman et al. 2019), or reduce information overload (deHaan et al. 2015). But managers may **prefer unbundling** to maximize feedback extraction (Ramanan 2015), creating nuanced trade-off.

**Innovation disclosure debate**: Contributes to discussion of benefits and costs of innovation-related disclosures (Glaeser and Lang 2024 review). Patent disclosures increase informational efficiency (Graham and Hegde 2015; Hegde et al. 2018) but also affect corporate decision-making by shaping information flowing from markets back to firms.

**Limited attention literature**: Connects to slow information diffusion (Hong and Stein 2007; Duffie 2010) and limited attention (Merton 1987; Hirshleifer and Teoh 2003). While that literature focuses on **investor** attention constraints, this paper shows managers also face **signal attribution** constraints when information bundled.

**Complementary vs. substitute information**: Contrasts with Hirshleifer and Sheng (2022) on complementary information facilitating price formation. Here, bundling may help price formation but impedes **feedback extraction** by managers—different market efficiency concepts.

Links: [[disclosure-regulation-debate]], [[capital-market-feedback-debate]], [[innovation-disclosure-debate]]

## Theoretical / Empirical Significance

**Theoretical contributions:**
- **First empirical test** of Ramanan (2015) theory that bundling impedes managerial learning from prices
- Demonstrates that disclosure structure affects **feedback channel** separately from informational efficiency
- Shows managers can extract information from both their own stock prices and competitors' prices, with both affected by information structure
- Establishes that feedback effects vary by innovation type (exploratory vs. exploitative)

**Empirical contributions:**
- **Novel identification strategy**: USPTO Patent Tuesdays provide plausibly exogenous variation in information bundling free from firm disclosure incentives
- **Granular measurement**: Self-citations link specific past signals to specific future decisions at patent level
- **Multiple levels of analysis**: Patent-level (self-citations), firm-level (future portfolio value), and competitor-level (non-self-citations)
- **Tight fixed effect structure**: Exploits within-firm, within-release-day, within-adjacent-patent-count variation
- **Falsification test with private firms**: Public firms show effects; private firms (no stock prices) show no effects

**Magnitude and economic significance:**
- 1.64% increase in self-citations may seem modest, but average patent receives only 1.13 self-citations over 10 years
- Effect captures only one dimension of feedback (self-citations); firms also adjust other features (citation patterns, technological focus, patent wording)
- Firm-level results show separate releases lead to significantly more valuable future patent portfolios across multiple years
- Scientific quality (not just market value) also improves, suggesting real innovation effects

**Policy implications:**
- **Disclosure regulation**: Policymakers should consider how **timing and structure** of mandatory disclosures affect feedback channel, not just informational efficiency
- **Patent system design**: USPTO could potentially stagger patent releases within firms (though administrative considerations matter)
- **Firm voluntary disclosure**: Results suggest managers may strategically time disclosures to facilitate learning, though this conflicts with other disclosure motives
- **Innovation policy**: Feedback effects suggest information infrastructure affects not just transparency but also real innovation quality

## Notes and Caveats

**Sample characteristics (Table 1):**
- Mean self-citations (10y): 1.130 (SD 3.098); median 0 (indicating many patents receive zero self-citations)
- Mean Separate info release PATENT: 0.235 (SD 0.315); min 0.002 (436 patents same day), max 1.000 (single patent)
- Mean #Patents per release day: 25.263 (SD 38.424); considerable variation from 1 to 436
- Mean explorativeness: 0.575 (SD 0.380); median 0.667

**Identification concerns:**
- **Correlated news**: Bundles may attract attention, sparking correlated news that managers use separately. Authors address with disclosure-level fixed effects (Tech class × Date FE) absorbing contemporaneous shocks. Empirical patterns opposite what correlated news predicts.
- **Firm control over timing**: While firms decide when to apply, 24-month average pendency and USPTO administrative processes make grant timing largely exogenous. Only 4.4% of concurrently filed applications also granted simultaneously.
- **Measurement error in market feedback**: Addressed through: (1) release cluster FE; (2) technology-class tests with number-of-patents FE; (3) alternative feedback measures; (4) firm-level tests abstracting from allocation
- **Omitted variables**: Fixed effect structure (firm × tech class, tech class × grant day, industry × year) absorbs major sources; falsification test with private firms rules out omitted variable story

**Limitations:**
- **Self-citations capture only one dimension** of managerial response; cannot observe all adjustments to innovation strategy
- **Economic magnitude modest** at patent level (1.64% increase), though average patent has low self-citation rate (1.13)
- **Patent Tuesday system specific** to USPTO; results may not generalize to other disclosure contexts where firms control timing
- **Exploratory vs. exploitative classification** based on citations; may not perfectly capture innovation risk/uncertainty
- **Cannot directly observe** manager decision-making process or information integration

**Data constraints:**
- Kogan et al. (2017) valuations available only for public firms; cannot examine market feedback for private firms (though use as falsification test)
- Patent grant announcements pre-date AIPA (2000) 18-month pre-grant disclosure for most sample; post-AIPA results may differ if markets already informed
- Self-citations require firm to file follow-on patents; firms abandoning technology or exiting market have mechanical zero self-citations
- Technology class classifications (USPTO) may not perfectly capture technological similarity

**Unresolved questions:**
- Optimal level of information bundling: At what point does bundling's benefit for price discovery outweigh cost for feedback extraction?
- Do managers consciously time disclosures to facilitate learning, or is effect unconscious?
- How do managers **actually** extract feedback? Surveys, executive interviews could illuminate mechanisms.
- Do effects extend beyond patents to other contexts (product launches, strategic initiatives, R&D progress)?
- Long-term effects: Does better feedback from separate releases compound over time as firms learn which paths work?
- Firm heterogeneity: Do some firms (e.g., more sophisticated, R&D-intensive) benefit more from clear feedback?
- Competitor effects: Do separate releases harm focal firm by giving competitors clearer signals?

