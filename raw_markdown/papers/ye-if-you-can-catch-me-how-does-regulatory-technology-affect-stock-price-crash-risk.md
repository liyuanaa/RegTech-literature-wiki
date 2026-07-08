If you can catch me: How does China Finance
Review
regulatory technology affect stock International
price crash risk?
Yingzi Ye
Chongqing University of Technology, Chongqing, China
Changyuan Xia and Junjie Yang Received 6 August 2025
Revised 5 December 2025
Southwestern University of Finance and Economics, Chengdu, China, and Accepted 19 December 2025
Kam C. Chan
Shanghai Business School, Shanghai, China
Abstract
Purpose – This study aims to examine the impact of regulatory technology on stock price crash risk by analyzing
the implementation of the Intelligent Corporate Profile Regulatory (ICPR) system by the Shenzhen Stock
Exchange (SZSE).
Design/methodology/approach – We use a multiple regression model to examine the relationship.
Findings – The results show that after the ICPR system is adopted, firms experience a significant decline in
subsequent crash risk relative to the period before its adoption. The evidence suggests that regulatory technology
can promote corporate transparency, leading to lower crash risk. Further analyses suggest that timely disclosure
of bad news and increased regulatory risk are the main channels behind this effect. The effect is more
pronounced among firms with weaker internal governance, indicating that external technological oversight can
substitute for internal governance deficiencies.
Practical implications – The findings suggest that regulatory technology can promote corporate transparency,
leading to lower crash risk.
Originality/value – Collectively, these findings underscore the role of digital regulatory tools in promoting
capital market stability by alleviating resource constraints on oversight.
Keywords Regulatory technology, stock price crash risk, regulatory oversight, ICPR system
Paper type Research article
1. Introduction
Regulatory technology (RegTech) refers to the use of digital technologies to enhance the
information processing capabilities of financial regulators. Over the past 2 decades,
advancements in information technology have significantly transformed the regulatory
landscape. Prior research has treated the implementation of technologies such as XBRL and
EDGAR as exogenous shocks to assess their effects on corporate behavior (Blankespoor,
2019; Chang et al., 2024; Dambra et al., 2024; Kim et al., 2019a, b) [1]. In this study, we focus
on a more recent development in China’s securities regulatory framework, the Intelligent
Company Profile Regulatory (ICPR) system, which was adopted by the Shenzhen Stock
Exchange (SZSE) in 2018 and the Shanghai Stock Exchange (SSE) in 2019. Specifically, our
paper aims to investigate the effect of this technology on stock price crash risk, which reveals a
firm’s corporate transparency. This analysis is particularly relevant given the essential role of
information transparency in facilitating capital markets’ functions of resource aggregation and
allocation (Roychowdhury and Srinivasan, 2019; Roychowdhury et al., 2019), and the
theoretical relationship between regulatory effectiveness and information processing capacity
(Bonsall et al., 2024; Ege et al., 2020; Kubic and Toynbee, 2023).
Whether and how enhanced regulatory information processing capabilities enabled by
RegTech affect stock price crash risk remains unclear. First, the primary objective of securities
China Finance Review International
© Emerald Publishing Limited
e-ISSN: 2044-1401
Funding: This work was supported by the National Social Science Fund of China (No: 24FGLB045).
DOI 10.1108/C
p
F
-I
R
S
I
S
-0
N
8
:
- 2
2
0
0
2
4
5
4
-
-
0
1
5
3
4
9
0
8
Downloaded from http://www.emerald.com/cfri/article-pdf/doi/10.1108/CFRI-08-2025-0540/11188408/cfri-08-2025-0540en.pdf by Xiamen University user on 06 July 2026

CFRI regulation is to ensure firm compliance with applicable financial reporting and disclosure
requirements (CSRC, 2021). While RegTech may alleviate resource constraints and improve
regulatory efficiency, the extent to which it affects stock price crash risk is still unknown.
Second, the potential mechanisms—such as reduced managerial private benefits or increased
regulatory risk—that may encourage timely disclosure of bad news under enhanced regulatory
scrutiny require empirical validation. Third, the interaction between RegTech and existing
corporate governance mechanisms in mitigating stock price crash risk remains insufficiently
understood.
The implementation of the ICPR system provides an excellent context for examining the
role of RegTech on stock price crash risk for three key reasons. First, the ICPR system, similar
to RegTech initiatives in other countries [2], is a significant and recent development in China.
On October 28, 2018, the SZSE officially launched the ICPR system, which features four
distinct characteristics: (1) it is used exclusively by security regulators; (2) integration of
decentralized data; (3) enhanced data comparability across firms and periods; and (4)
automatic risk warning for potential non-compliance with disclosure requirements [3]. In
addition, the introduction of the ICPR system is an exogenous event for firms, as it is part of a
broader RegTech development initiative led by the China Securities Regulatory Commission
(CSRC) [4]. Furthermore, the ICPR system does not require companies to change the content,
quality, or timing of their disclosures, which provides us with a relatively ideal setting to
mitigate potential endogeneity concerns due to omitted variables.
Using a sample of firm-quarter observations, we examine the effect of the ICPR system on
firms’ stock price crash risk by using a difference-in-differences (DID) approach. We
document robust evidence that the increased information processing ability of regulators
through the ICPR system reduces stock price crash risk by nearly 20% relative to firms not
using the ICPR system. The dynamic analysis results provide further evidence that stock price
crash risk begins to decline in the first year following the implementation of the ICPR system,
and the reduction persists across subsequent quarters. The decrease in crash risk remains
robust when we apply propensity score matching to address potential confounding factors
arising from firm-level differences between SZSE and SSE firms. Moreover, we employ
placebo tests and include province-industry, province-quarter, and industry-quarter fixed
effects, as well as alternative measurements, to confirm the robustness of our findings.
In the second part of our empirical analysis, we examine the potential mechanisms through
which the ICPR system contributes to the reduction in stock price crash risk. First, cross-
sectional evidence shows that the effect of the ICPR system is more pronounced among firms
with stronger incentives to conceal negative information. Additionally, we observe a
significant increase in the timely disclosure of negative news and a rise in perceived regulatory
pressure among SZSE-listed firms following the implementation of the ICPR system. These
results offer direct support for the interpretation that the system enhances regulatory oversight
and promotes more timely disclosure practices, thereby reducing the likelihood of stock price
crashes.
As an extension, we further investigate whether the role of RegTech complements or
substitutes for existing corporate governance mechanisms. Our results show that the impact of
the ICPR system on crash risk is more pronounced for firms with weak corporate governance,
poor internal controls, and non-Big four auditors. These findings suggest that RegTech is
particularly effective in environments where traditional governance mechanisms are less
robust, and that its efficacy does not depend on the strength of existing governance structures.
Our study contributes to several strands of research. First, we extend the extensive literature
on stock price crash risk by introducing a new form of technology-enabled supervision. Earlier
research focuses on rule-based institutional changes, including IFRS adoption (DeFond et al.,
2015), XBRL implementation (Zhang et al., 2019), the launch of EDGAR (Ni et al., 2021),
expanded audit reports (Li et al., 2022), stock exchange comment letters (Lu and Qiu, 2023),
and accounting supervision (Liu et al., 2024). These reforms usually rely on clear and
transparent adjustments to disclosure rules or governance requirements. However, little is
Downloaded from http://www.emerald.com/cfri/article-pdf/doi/10.1108/CFRI-08-2025-0540/11188408/cfri-08-2025-0540en.pdf by Xiamen University user on 06 July 2026

known about how opaque, algorithm-driven monitoring influences managers’ incentives to China Finance
hide bad news and the resulting crash risk. A useful comparison comes from Ni et al. (2021), Review
who show that modern information technology can unintentionally encourage managers to International
withhold negative information. Our setting is different because the ICPR system is used only
by regulators and is not visible to investors. By showing that RegTech reduces crash risk, we
provide evidence that supervisory technologies can influence managerial behavior through
stronger regulatory detection rather than through market-based information transmission. This
finding highlights the importance of distinguishing public disclosure tools from internal
regulatory systems when evaluating the impact of digital reforms on crash risk.
Second, our study also contributes to research on digital technologies and regulatory
effectiveness. Prior work mainly examines tools that help investors and analysts obtain or
process public information. Studies on XBRL and EDGAR find that these systems lower the
cost of information collection and improve the quality of information produced by market
participants (Dong et al., 2016; Gao and Huang, 2020; Gibbons et al., 2021; Lai et al., 2024).
Blankespoor (2019) further finds that firms respond to improvements in market information
processing by increasing disclosure. A related study by He et al. (2025) shows that digitalizing
the commercial registration system improves transparency and strengthens external
monitoring, which then reduces crash risk. Their setting, however, improves the public
information environment. The ICPR system represents a different type of digital reform. The
system strengthens the regulator’s capacity by using automated screening and real-time
anomaly detection. Firms cannot fully predict which data indicators will attract regulatory
attention. This opaque structure makes ICPR different from disclosure-oriented technologies
and from broad institutional digitalization programs.
Third, it extends the literature on the governance implications of information transparency
by emphasizing the role of information users in shaping capital market outcomes. While prior
studies primarily focus on how disclosure decisions by information providers affect
transparency and market responses (e.g. An et al., 2020; Kim et al., 2019a, b; Nadeem,
2022), we provide causal evidence that regulators’ information-processing capabilities can
reduce stock price crash risk. Although recent work has recognized the importance of users’
capacity in shaping disclosure outcomes (Blankespoor, 2019; Ni et al., 2021), the empirical
relationship between regulatory information processing ability and firm-level crash risk
remains underexplored. By examining the introduction of the ICPR system, our findings
suggest that enhanced regulatory information processing can mitigate crash risk, thereby
reinforcing the disciplining effect of transparency in financial markets.
The remainder of the paper is organized as follows: Section 2 proposes the institutional
background and hypothesis development; Section 3 depicts the research design; the
corresponding results are given in Section 4; Section 5 provides the results of economic
mechanisms and cross-sectional analysis; and Section 6 summarizes what we find and offers
more discussion for further research.
2. Institutional background, literature review and hypothesis development
2.1 Institutional background
In traditional regulatory models, the limitation of regulatory resources constitutes a significant
constraint on regulatory efficiency. With the rise of digital technologies driven by big data,
artificial intelligence, and large language models, new solutions have emerged to address this
challenge. In recent years, the China Securities Regulatory Commission has actively promoted
the adoption of RegTech in regulatory practice. As frontline regulatory bodies within China’s
centralized securities regulatory framework, both the SZSE and SSE have engaged in
innovative explorations of RegTech applications. On October 28, 2018, the SZSE launched the
ICPR system, an intelligent regulatory assistance system. Subsequently, on September 2,
2019, the SSE introduced a similar system.
Downloaded from http://www.emerald.com/cfri/article-pdf/doi/10.1108/CFRI-08-2025-0540/11188408/cfri-08-2025-0540en.pdf by Xiamen University user on 06 July 2026

CFRI Based on field research and publicly available information, we summarize the
characteristics of the ICPR system as follows. First, integration of decentralized data. The
ICPR system consolidates financial, governance, public sentiment, and regulatory penalty
data for both listed and unlisted companies, linking this information with the national
industrial and commercial data system to collect business ownership and financial information
about companies and their stakeholders. This creates a substantial data foundation.
Additionally, the ICPR system allows regulatory personnel to quickly access necessary
information through interactive links, significantly reducing the cost of information
acquisition.
Second, the system enhances data comparability. Tailored to the usage habits of frontline
regulators, it incorporates multidimensional graphical visualization features that allow
regulatory personnel to easily analyze data across years, industries, and companies. This not
only improves the comparability of corporate information but also intelligently alerts
regulators to anomalies, thereby reducing the information processing burden on them.
Third, the system provides automatic risk warning for potential noncompliance with
disclosure requirements. By employing logical recognition of underlying data, the system
alerts regulators to potential compliance risks. It incorporates advanced algorithms, including
machine learning and artificial intelligence, to transform large volumes of capital market data
into actionable regulatory insights. Based on a pre-set risk labeling system, it delivers real-time
notifications of potentially risky information to regulators. For example, the SSE’s ICPR
system has established 80 risk labels and over 160 business rules that trigger alerts, effectively
converting structured and unstructured data into useful decision-making information. This
capability enables regulators to identify risks early and take preventive action during routine
supervision.
Since the implementation of the ICPR system in the SSE and SZSE, its effectiveness has
been remarkable. The SZSE utilized the ICPR system to automatically review the 2018 annual
reports of listed companies, generating a total of 14,000 abnormal alerts. Meanwhile, the SSE
compared the automatically generated audit briefs for the 2018 financial reports of listed
companies with the actual comment letters sent by regulatory personnel, achieving a coverage
rate of 60%. These examples demonstrate that the ICPR system significantly enhances the
information processing ability of regulators and improves the efficiency of information
disclosure oversight.
2.2 Literature review: policy shocks and stock price crash risk
A substantial body of research examines how regulatory shocks influence firms’ incentives to
conceal negative information, thereby affecting stock price crash risk. Existing studies can be
broadly categorized into three streams. The first stream investigates policies designed to
improve firms’ information environments. Evidence indicates that mandatory IFRS adoption
(DeFond et al., 2015), extended auditor reports (Li et al., 2022), and stock exchange comment
letters (Lu and Qiu, 2023) reduce crash risk by enhancing disclosure quality and regulatory
oversight. Evidence on technology-based reporting reforms is more mixed. The SEC’s XBRL
mandate lowers expected crash risk by reducing information processing costs (Zhang et al.,
2019). In contrast, the phased rollout of EDGAR raises crash risk because higher liquidity
increases managers’ incentives to withhold bad news (Ni et al., 2021). A second stream
focuses on interventions that strengthen internal or external monitoring. China’s fiscal and
accounting supervision program reduces crash risk by mitigating information asymmetry (Liu
et al., 2024). Executive pay ceilings, however, can weaken incentives and raise crash risk in
local SOEs (Bai et al., 2019). He et al. (2025) find that China’s digital commercial registration
reform lowers crash risk by improving transparency and reinforcing external supervision,
illustrating the growing role of institutional digitalization. A third set of studies shows that
political or institutional shocks also affect disclosure incentives. China’s anti-corruption
campaign, for instance, reduces crash risk by limiting political interference and curbing
Downloaded from http://www.emerald.com/cfri/article-pdf/doi/10.1108/CFRI-08-2025-0540/11188408/cfri-08-2025-0540en.pdf by Xiamen University user on 06 July 2026

managerial concealment (Chen et al., 2018). Appendix 1 provides a brief summary of these China Finance
studies. Review
Overall, prior research demonstrates that regulatory shocks can meaningfully affect bad- International
news hoarding behavior. Our study extends this literature by examining an opaque, algorithm-
driven regulatory technology that strengthens detection capabilities without altering
disclosure rules. This setting provides evidence on a distinct mechanism through which
modern supervisory tools influence crash risk.
2.3 Hypothesis development
Agency theory posits that managerial interests may diverge from those of shareholders.
Motivated by self-interest, such as career advancement, the desire to avoid stock price
volatility, and the enjoyment of a quiet life, managers may delay the disclosure of negative
information (Jin and Myer, 2006; Kothari et al., 2009; Kim et al., 2011a). However, when the
accumulated bad news exceeds a tolerable threshold, it may be disclosed abruptly, triggering a
stock price crash (Chang et al., 2017; Hutton et al., 2009; Kim et al., 2011b). As a result,
researchers have examined various potential mechanisms aimed at mitigating stock price crash
risk. Prior studies highlight the roles of independent directors, financial analysts, institutional
investors, and auditors in curbing managerial incentives to withhold bad news, thereby
decreasing stock price crash risk (Chen et al., 2023; Fang et al., 2021; Kim et al., 2019a, b;
Robin and Zhang, 2015; Callen et al., 2020). Unlike these studies, this paper focuses on the
role of regulators, who serve as critical gatekeepers in capital markets, as an external
mechanism for reducing crash risk.
Enhancing the regulation of information disclosure by listed companies and reducing
information asymmetry between management and shareholders are critical responsibilities of
capital market regulators (Bozanic et al., 2017; Hope and Lu, 2020; Johnston and Petacchi,
2017; Roychowdhury and Srinivasan, 2019). Early literature has found that stringent securities
regulation contributes to improved corporate governance (Johnston and Petacchi, 2017; Ke
and Zhang, 2021) and enhances audit quality (Abbott et al., 2013; Florou et al., 2020;
Lamoreaux et al., 2023). However, these studies implicitly assume that regulators face no
limitations in their information processing capacity. In reality, securities regulatory agencies
worldwide face significant regulatory pressure in their day-to-day operations due to limited
resources and increasing market complexity. Against this backdrop, introducing RegTech to
assist frontline regulators has emerged as a promising approach to enhance regulatory
efficiency. This paper examines the introduction of the ICPR system by Chinese securities
exchanges as an exogenous shock, investigating whether RegTech serves as an effective
external governance mechanism to reduce stock price crash risk.
Previous literature on RegTech has found that it can significantly enhance the information
processing ability of capital market participants (Dong et al., 2016; Gao and Huang, 2020; Lai
et al., 2024). The ICPR system, as a more advanced form of RegTech, integrates vast amounts
of underlying data, provides early warnings of potential disclosure risks, and improves data
comparability. This paper posits that the implementation of the ICPR system similarly
enhances regulators’ ability to process information and strengthens the effectiveness of
oversight over information disclosure. In this context, regulators can use the ICPR system to
detect instances of bad news hoarding by listed firms in a timely and accurate manner and
impose administrative penalties accordingly. This increases the difficulty for management to
hide bad news, thereby accelerating its release. Based on the above analysis, we propose the
following hypothesis.
H1. The application of RegTech is negatively associated with a firm’s stock price
crash risk.
Downloaded from http://www.emerald.com/cfri/article-pdf/doi/10.1108/CFRI-08-2025-0540/11188408/cfri-08-2025-0540en.pdf by Xiamen University user on 06 July 2026

CFRI 3. Research design and data
3.1 Empirical model and variables
The SZSE launched the ICPR system on October 28, 2018, followed later by the SSE in 2019.
To identify the causal effect of the ICPR system on stock price crash risk, we construct a DID
model to address potential endogeneity issues caused by omitted variables. In this setting,
firms listed on the SZSE are assigned to the treatment group, while firms listed on the SSE
serve as the control group. We define the second quarter of 2019 as the end of our sample
period, just before the SSE launched its own ICPR system. To ensure comparability, we focus
on a symmetric time window spanning three quarters before and three quarters after the
system’s implementation. Specifically, we select data from the first quarter of 2018 to the
second quarter of 2019. The DID model is specified as follows:
X
CRASH
i ;tþ1
¼ β
0
þ β
1
TREAT
i ;k
3POST
i;t
þ β
j
Controls
i ;j;t
þ γ
i
þ δ
t
þ ε
i ;t
(1)
where i, t, and k index firms, time (year-quarter), and the stock exchange where the firm is
listed, respectively. The dependent variable, CRASH
t þ1
, represents the firm’s stock price crash
risk in quarter tþ1, [5] measured by either of two proxies (NCSKEW
t þ1
or DUVOL
t þ1
) [6].
TREAT
i ,k
is a binary variable that equals one if the firm is listed on the SZSE, and zero
otherwise. POST
i ,t
is another binary variable that equals one for the post-treatment period (Q4
2018 to Q2 2019), and zero otherwise. The interaction term TREAT
i ,k
3 POST
i ,t
is the interest
variable of this study, with the estimated coefficient β
1
measuring the net effect of the ICPR
system on stock price crash risk.
For control variables, we follow prior literature (e.g. Hutton et al., 2009; Kim et al., 2011a,
b; Kim and Zhang, 2016; Xu et al., 2021; Liu, 2023) and include three types of potential
determinants that may affect stock price crash risk. First, operational determinants of the
company, including firm size (SIZE), leverage (LEV), return on assets (ROA), growth
(GROWTH), and firm value (TOBINQ). Second, stock market determinants, including stock
return (RET), stock volatility (SIGMA), excess turnover (DTURN), and current stock price
crash risk (NCSKEW
t
or DUVOL
t
). Third, corporate governance determinants, including the
degree of information asymmetry (OPAQUE), the ownership nature (SOE), and the proportion
of shares held by major shareholders (TOP10). Appendix 3 provides detailed definitions and
descriptions of all variables.
In addition, we include firm fixed effects (γ
i
), and year-quarter fixed effects (δ
t
), to control
for unobserved firm-specific characteristics and common time-varying shocks that may
influence stock price crash risk. In the baseline model of this study, the standard errors are
clustered at the firm level.
3.2 Sample construction and descriptive statistics
We collect a list of all Chinese A-share listed companies from 2018Q1 to 2019Q2, covering a
three-quarter window before and after the implementation of the ICPR system. Based on the
initial sample, we apply the following criteria: (1) exclude companies in the financial and real
estate industries; (2) exclude companies in financial distress; (3) exclude companies listed in
2018 and later; (4) exclude companies listed on the SME Board, ChiNext, or with cross-
listings; (5) exclude firm-quarters with fewer than 44 active trading days; and (6) exclude
observations with missing values for any control variables; (7) Non-balanced panel
observations. The final sample includes 7,014 firm-quarter observations. Appendix 4
summarizes our sample filtering procedures. Financial, corporate governance, and audit
characteristics data are sourced from the CSMAR database and supplemented with data from
the CNRDS platform. To reduce the influence of outliers, all continuous variables are
winsorized at the 1 and 99% levels.
Table 1 reports the descriptive statistics for the variables used in this study. The mean value
of the NCSKEW
t þ1
is �0.414, and that of DUVOL
t þ1
is �0.297, with standard deviations of
Downloaded from http://www.emerald.com/cfri/article-pdf/doi/10.1108/CFRI-08-2025-0540/11188408/cfri-08-2025-0540en.pdf by Xiamen University user on 06 July 2026

Table 1. Descriptive statistics China Finance
Review
Std. International
| Variable | Obs. Mean | dev. | Min Q1 Median | Q3 Max |
| -------- | --------- | ---- | ------------- | ------ |
NCSKEW   7,014 �0.414  0.745 �2.441  �0.850  �0.400  0.033 1.663
t þ1
DUVOL   7,014 �0.297  0.464 �1.341  �0.610  �0.310  0.007 0.912
t þ1
| POST  | 7,014 0.500 | 0.500 | 0.000 0.000 0.500 | 1.000 1.000 |
| ----- | ----------- | ----- | ----------------- | ----------- |
TREAT
|       | 7,014 0.212  | 0.409 | 0.000 0.000 0.000    | 0.000 1.000   |
| ----- | ------------ | ----- | -------------------- | ------------- |
| SIZE  | 7,014 22.537 | 1.284 | 20.211 21.592 22.426 | 23.402 26.502 |
t
| LEV  | 7,014 0.429 | 0.194 | 0.067 0.275 0.425 | 0.575 0.882 |
| ---- | ----------- | ----- | ----------------- | ----------- |
t
| ROA   | 7,014 0.026 | 0.032 | �0.069  0.006 0.018 | 0.039 0.143 |
| ----- | ----------- | ----- | ------------------- | ----------- |
t
GROWTH     7,014 0.299 0.831 �0.886  �0.727  0.460 0.979 2.280
  t
| TOBINQ t   | 7,014 1.921 | 1.183 | 0.814 1.142 1.538 | 2.254 7.485 |
| ---------- | ----------- | ----- | ----------------- | ----------- |
RET   7,014 �0.022  0.018 �0.100  �0.028  �0.017  �0.010  �0.002
t
| SIGMA   | 7,014 1.958 | 0.768 | 0.710 1.389 1.845 | 2.373 4.499 |
| ------- | ----------- | ----- | ----------------- | ----------- |
t
DTURN     7,014 �0.077  0.558 �2.079  �0.347  0.020 0.323 0.810
t
| OPAQUE t   | 7,014 0.049 | 0.051 | 0.001 0.016 0.033 | 0.064 0.345 |
| ---------- | ----------- | ----- | ----------------- | ----------- |

| SOE t   | 7,014 0.495 | 0.500 | 0.000 0.000 0.000 | 1.000 1.000 |
| ------- | ----------- | ----- | ----------------- | ----------- |
TOP10  7,014 61.102 15.094 25.850 49.780 62.775 72.970 92.010
t
Note(s): This table presents the summary statistics for the variables used in the estimated regressions.
Specifically, the table provides the observations, mean, standard deviation, minimum value, Q1 (25th
percentile), median, Q3 (75th percentile) and maximum value of the variables in the full sample. Appendix 3
provides variable definitions
0.745 and 0.464, respectively. These results indicate significant differences in stock price crash
risk across firms and years during our sample period. Among the independent variables, the
mean value of the policy shock variable POST is 0.5, suggesting that the study period is
relatively symmetric. The mean value of TREAT is 0.212, indicating that 21.2% of the
observations are affected by the implementation of the ICPR system [7]. The descriptive
statistics of other control variables are generally consistent with those reported in existing
literature.
4. Empirical results
4.1 Baseline results
Table 2 presents the baseline regression results for Equation (1). Columns (1) and (2) show
results that include only the current stock price crash risk indicators, while columns (3) and (4)
include all control variables. Across all specifications, the coefficients for the ICPR system
adoption (TREAT 3 POST)—which captures the net effect of the ICPR system—are
significantly negative at the 1% or 5% level. These findings support Hypothesis 1, suggesting
that the adoption of RegTech is associated with a statistically significant reduction in a firm’s
stock price crash risk. To interpret the economic magnitude of this effect, we calculate the
reduction in stock price crash risk relative to the standard deviation of each risk measure.
Based on the fully specified models in columns (3) and (4), the adoption of the ICPR system is
associated with a decline in stock price crash risk equivalent to 14.50 and 16.81% of one
| standard deviation of NCSKEW |     |   þ1 and DUVOL |   þ1 , respectively [8]. |     |
| ---------------------------- | --- | -------------- | ------------------------ | --- |
|                              |     | t              | t                        |     |
Among the control variables, the coefficients for the current stock price crash proxies,
   and DUVOL    , are significantly negative at the 1% level, consistent with Liu (2023).
| NCSKEW | t t |     |     |     |
| ------ | --- | --- | --- | --- |
The coefficients for LEV and DTURN are significantly positive at the 1% or 5% level,
suggesting that higher leverage and greater average turnover rate are associated with increased
crash risk. Conversely, the coefficient for GROWTH is significantly negative at the 1% level,
indicating that companies with higher growth opportunities have lower stock price crash risk.
Downloaded from http://www.emerald.com/cfri/article-pdf/doi/10.1108/CFRI-08-2025-0540/11188408/cfri-08-2025-0540en.pdf by Xiamen University user on 06 July 2026

CFRI Table 2. The ICPR system and stock price crash risk
|              | NCSKEW    | DUVOL      | NCSKEW    | DUVOL     |
| ------------ | --------- | ---------- | --------- | --------- |
|              | t þ1      | tþ1        | t þ1      | t þ1      |
|              | (1)       | (2)        | (3)       | (4)       |
| TREAT 3 POST | �0.093**  | �0.067***  | �0.108**  | �0.078*** |
|              | (�2.11)   | (�2.58)    | (�2.47)   | (�3.02)   |
| NCSKEW       | �0.138*** |            | �0.128*** |           |
t
|        | (�10.97) |           | (�9.70) |           |
| ------ | -------- | --------- | ------- | --------- |
| DUVOL  |          | �0.151*** |         | �0.140*** |
t
|       |     | (�12.50) |       | (�11.08) |
| ----- | --- | -------- | ----- | -------- |
| SIZE  |     |          | 0.124 | 0.043    |
t
|     |     |     | (0.94) | (0.54) |
| --- | --- | --- | ------ | ------ |
LEV
| t    |     |     | 0.754** | 0.367* |
| ---- | --- | --- | ------- | ------ |
|      |     |     | (2.33)  | (1.92) |
| ROA  |     |     | 0.181   | �0.076 |
t
|         |     |     | (0.32)     | (�0.21)   |
| ------- | --- | --- | ---------- | --------- |
| GROWTH  |     |     | �0.124***  |           |
| t       |     |     |            | �0.072*** |
|         |     |     | (�3.21)    | (�3.06)   |
| TOBINQ  |     |     | 0.233***   | 0.154***  |
t
|      |     |     | (9.35) | (9.19) |
| ---- | --- | --- | ------ | ------ |
| RET  |     |     | 4.032  | 1.416  |
t
|     |     |     | (1.53) | (0.83) |
| --- | --- | --- | ------ | ------ |
SIGMA
| t      |     |     | 0.103   | 0.028   |
| ------ | --- | --- | ------- | ------- |
|        |     |     | (1.50)  | (0.65)  |
| DTURN  |     |     | 0.044** | 0.029** |
t
|         |     |     | (1.97)  | (2.20) |
| ------- | --- | --- | ------- | ------ |
| OPAQUE  |     |     | �0.001  |        |
| t       |     |     |         | 0.066  |
(�0.00)
(0.35)
| SOE  |     |     | 0.243 | 0.207* |
| ---- | --- | --- | ----- | ------ |
t
|        |     |     | (1.38) | (1.94) |
| ------ | --- | --- | ------ | ------ |
| TOP10  |     |     | 0.004  | 0.004  |
t
|     |            |            | (0.69)  | (0.98) |
| --- | ---------- | ---------- | ------- | ------ |
|     | �0.450***  | �0.326***  | �4.465  | �2.066 |
Constant
|                           | (�71.72) | (�81.98) | (�1.57) | (�1.22) |
| ------------------------- | -------- | -------- | ------- | ------- |
| Firm and Year-Quarter FEs | Yes      | Yes      | Yes     | Yes     |
| N                         | 7,014    | 7,014    | 7,014   | 7,014   |
Adj. R2
|     | 0.106 | 0.121 | 0.122 | 0.138 |
| --- | ----- | ----- | ----- | ----- |
Note(s): This table reports the results of the difference-in-differences regressions to test the effect of regulatory
technology adoption on the stock price crash risk. The dependent variable is stock price crash risk measured by
  þ1 and DUVOL   þ1 . TREAT is an indicator variable that equals one for treatment firms. POST is an
| NCSKEW t t |     |     |     |     |
| ---------- | --- | --- | --- | --- |
indicator variable that equals one for observations since 2018Q4. All variables are defined in Appendix 3. All the
regressions include Firm and Year-Quarter fixed effects. The t-statistics based on errors clustered by firm are
shown in brackets. ***, **, and * denote significance at the 1%, 5%, and 10% level, respectively
4.2 Parallel trend tests and the dynamic impact of ICPR
In our baseline tests, we apply a DID setting to identify the causal effect of the ICPR system.
However, the validity of the DID model requires that there be no systematic differences
between the treatment and control groups before the event. To verify the parallel trends
between the treatment and control groups prior to the policy shock, we conduct a dynamic DID
analysis centered on the timing of the ICPR system. Specifically, we introduce a series of
quarterly dummy variables, POST(-3), POST(-2), POST(-1), POST(0), POST(1), and POST
(2), based on the event period in the baseline model [9]. We then use POST(-3) as the reference
period, then multiply each quarterly dummy variable by TREAT, and re-estimate Equation (1).
Columns (1) and (2) of Table 3 report the regression results for the parallel trends test and
the dynamic effect. For parallel trend test results, the findings show that in the three quarters
preceding the launch of the ICPR system by SZSE, the estimated coefficients on
Downloaded from http://www.emerald.com/cfri/article-pdf/doi/10.1108/CFRI-08-2025-0540/11188408/cfri-08-2025-0540en.pdf by Xiamen University user on 06 July 2026

| Table 3. Parallel trend analysis |     |     | China Finance  |
| -------------------------------- | --- | --- | -------------- |
Review
|                   | NCSKEW    | DUVOL     | International |
| ----------------- | --------- | --------- | ------------- |
|                   | t þ1      | t þ1      |               |
|                   | (1)       | (2)       |               |
| TREAT 3 POST(�2)  | �0.076    | �0.020    |               |
|                   | (�1.01)   | (�0.45)   |               |
| TREAT 3 POST(�1)  | �0.107    | �0.048    |               |
|                   | (�1.40)   | (�1.04)   |               |
| TREAT 3 POST(0)   | �0.138*   | �0.086*   |               |
|                   | (�1.92)   | (�1.96)   |               |
| TREAT 3 POST(1)   | �0.201*** | �0.133*** |               |
|                   | (�2.71)   | (�3.04)   |               |
TREAT 3 POST(2)
|         | �0.169**  | �0.085** |     |
| ------- | --------- | -------- | --- |
|         | (�2.20)   | (�1.98)  |     |
| NCSKEW  | �0.128*** |          |     |
t
(�9.70)
DUVOL
| t   |     | �0.140*** |     |
| --- | --- | --------- | --- |
(�11.06)
| SIZE  | 0.123 | 0.042 |     |
| ----- | ----- | ----- | --- |
t
|      | (0.93)  | (0.53) |     |
| ---- | ------- | ------ | --- |
| LEV  | 0.742** | 0.366* |     |
t
|     | (2.29) | (1.90) |     |
| --- | ------ | ------ | --- |
ROA
| t       | 0.173     | �0.071    |     |
| ------- | --------- | --------- | --- |
|         | (0.30)    | (�0.19)   |     |
| GROWTH  | �0.124*** | �0.072*** |     |
t
|     | (�3.20) | (�3.05) |     |
| --- | ------- | ------- | --- |
TOBINQ
| t    | 0.233*** | 0.154*** |     |
| ---- | -------- | -------- | --- |
|      | (9.34)   | (9.17)   |     |
| RET  | 3.967    | 1.353    |     |
t
|        | (1.50) | (0.80) |     |
| ------ | ------ | ------ | --- |
| SIGMA  | 0.103  | 0.027  |     |
t
|     | (1.49) | (0.62) |     |
| --- | ------ | ------ | --- |
DTURN
| t       | 0.044** | 0.030** |     |
| ------- | ------- | ------- | --- |
|         | (1.97)  | (2.23)  |     |
| OPAQUE  | 0.001   | 0.067   |     |
t
|     | (0.00) | (0.36) |     |
| --- | ------ | ------ | --- |
SOE
| t      | 0.246  | 0.208* |     |
| ------ | ------ | ------ | --- |
|        | (1.39) | (1.95) |     |
| TOP10  | 0.005  | 0.004  |     |
t
|                            | (0.73)  | (1.01)  |     |
| -------------------------- | ------- | ------- | --- |
| Constant                   | �4.453  | �2.048  |     |
|                            | (�1.56) | (�1.20) |     |
| Controls                   | Yes     | Yes     |     |
| Firm and Year-Quarter FEs  | Yes     | Yes     |     |
| N                          | 7,014   | 7,014   |     |
Adj. R2
|     | 0.122 | 0.138 |     |
| --- | ----- | ----- | --- |
Note(s): This table reports the results of the dynamic analysis of the regulatory technology implementation. The
dependent variable is stock price crash risk measured by NCSKEW   þ1 and DUVOL  tþ1 . The regression
specification is the same as eq. (1), except that we replace the POST dummy with five indicators marking the  t
surrounding the implementation of regulatory technology. TREAT is an indicator variable that equals one for
treatment firms. All variables are defined in Appendix 3. All the regressions include Firm and Year-Quarter
fixed effects. The t-statistics based on errors clustered by firm are shown in brackets. ***, **, and * denote
significance at the 1%, 5%, and 10% level, respectively
TREAT 3 POST(�2) and TREAT 3 POST(�1) are insignificant. These results support the
parallel trend assumption. In addition, Table 3 shows that in the quarter when the ICPR system
was implemented, the coefficient for TREAT 3 POST(0) is significantly negative at the 10%
Downloaded from http://www.emerald.com/cfri/article-pdf/doi/10.1108/CFRI-08-2025-0540/11188408/cfri-08-2025-0540en.pdf by Xiamen University user on 06 July 2026

CFRI level. This indicates that the regulatory effect of the ICPR system on crash risk began to
emerge during this period. The significance of the interaction terms for the subsequent periods,
TREAT 3 POST(1) and TREAT 3 POST(2), further increases, providing additional support
for the parallel trend assumption.
4.3 Robustness checks
4.3.1 Propensity score matching (PSM) and entropy balancing (EB) tests. Although our
baseline model in Equation (1) includes firm fixed effects and year-quarter fixed effects, one
may still be concerned that unobserved, time-invariant differences between treated and control
firms could bias the results [10]. To address this potential concern, we use both propensity
score matching (PSM) and entropy balancing (EB) methods to construct a more comparable
control group. For the PSM tests, we adopt three complementary matching approaches. First,
we estimate propensity scores using all control variables in Equation (1), thereby capturing a
comprehensive set of firm characteristics. Second, we implement an additional matching
procedure based on the most salient structural differences between the two exchanges, such as
industry classification and firm size [11]. The matching is conducted using the 1:3 nearest-
neighbor method with a caliper of 0.05. In addition, we perform a one-to-one nearest-neighbor
matching procedure without replacement. To assess the effectiveness of the PSM and EB, we
conduct balance tests for each method. Taking nearest neighbor matching as an example, the
balance test results are shown in Table 4, Panel A. The results report that prior to matching,
most covariates exhibit significant differences, with corresponding p-values significant at the
1% or 5% level. After matching, the standardized bias of all covariates is substantially reduced,
and there are no significant differences between the treatment and control group samples in the
matched variables, indicating a satisfactory matching effect. Table 4, Panel B reports the
regression results based on PSM and EB. Across columns (1) to (10), the coefficient on
TREAT 3 POST remains significantly negative at least at the 10% level, consistent with our
baseline findings.
4.3.2 Placebo tests. To rule out the possibility that our main findings are merely due to
random events, we also conduct placebo tests to identify the causal effect of the ICPR system
implementation on firms’ stock price crash risk. Specifically, we randomly generate the key
independent variables and distribute them randomly across the samples, performing 500
repeated estimates of Equation (1) to obtain the kernel density plots of the regression
coefficients and p-values (as shown in Figure 1). The results indicate that the mean estimated
coefficients obtained from the random simulations are close to zero, and the majority of
p-values are above 0.1. Furthermore, the actual estimated coefficients for TREAT 3 POST
with respect to NCSKEW
t þ1
(�0.108) and TREAT 3 POST with respect to DUVOL
t þ1
(�0.078) derived from Equation (1) fall within the range of low-probability events in the
kernel density plots. The results of the placebo tests, based on the fictitious treatment groups,
suggest that the main conclusions of this study are robust.
4.3.3 Addressing potential omitted variables. To control for potential omitted variable
issues, we include a set of fixed effects in Equation (1) to ensure robustness in our findings.
First, we include province-industry interaction fixed effects to account for fixed characteristics
at the provincial level that may arise from industry changes. The results are presented in
columns (1) and (2) of Table 5. Second, we include province-quarter interaction fixed effects to
account for time-varying characteristics at the provincial level. The results are presented in
columns (3) and (4) of Table 5. Third, we include industry-quarter interaction fixed effects to
account for time-varying characteristics at the industry level. The results are presented in
columns (5) and (6) of Table 5. Across all specifications, the coefficient on the interaction term
TREAT 3 POST remains significantly negative and consistent in magnitude.
4.3.4 Alternative measures of stock price crash risk. To ensure that our findings are not
driven by the specific construction of crash-risk variables, we employ several alternative
measures. First, following Hsu et al. (2022), we define a crash dummy variable, CRASH_
Downloaded from http://www.emerald.com/cfri/article-pdf/doi/10.1108/CFRI-08-2025-0540/11188408/cfri-08-2025-0540en.pdf by Xiamen University user on 06 July 2026

Tabl e4 . Propensity scor ematching (PSM) and entrop ybalancing (EB) results
Panel A: Th eeffectiveness of matching
Std .dev.
reduction
|        |           | Mean    |         | (%)    | P-value |
| ------ | --------- | ------- | ------- | ------ | ------- |
|        |           | Treated | Control |        |         |
|        |           | group   | group   |        |         |
| SIZE   | Unmatched | 22.867  | 22.448  | 82.9   | 0.000   |
|        | Matched   | 22.867  | 22.939  |        | 0.107   |
| LEV    | Unmatched | 0.474   | 0.417   | 91.9   | 0.000   |
|        | Matched   | 0.474   | 0.479   |        | 0.516   |
| ROA    | Unmatched | 0.020   | 0.028   | 88.9   | 0.000   |
|        | Matched   | 0.020   | 0.019   |        | 0.431   |
| GROWTH | Unmatched | 0.295   | 0.300   | �362.3 | 0.857   |
|        | Matched   | 0.295   | 0.275   |        | 0.514   |
| TOBINQ | Unmatched | 1.615   | 2.004   | 91.6   | 0.000   |
|        | Matched   | 1.615   | 1.582   |        | 0.330   |
| RET    | Unmatched | �0.022  | �0.022  | �703.2 | 0.878   |
|        | Matched   | �0.022  | �0.021  |        | 0.340   |
| SIGMA  | Unmatched | 1.952   | 1.960   | �264.8 | 0.722   |
|        | Matched   | 1.952   | 1.923   |        | 0.312   |
| DTURN  | Unmatched | �0.036  | �0.088  | 75.4   | 0.002   |
|        | Matched   | �0.036  | �0.024  |        | 0.512   |
| OPAQUE | Unmatched | 0.052   | 0.048   | 47.9   | 0.010   |
|        | Matched   | 0.052   | 0.050   |        | 0.305   |
| SOE    | Unmatched | 0.707   | 0.438   | 98.2   | 0.000   |
|        | Matched   | 0.707   | 0.702   |        | 0.768   |
| TOP10  | Unmatched | 54.345  | 62.921  | 98.5   | 0.000   |
|        | Matched   | 54.345  | 54.471  |        | 0.813   |
(continue d)
China Finance
International
Review
Downloaded from http://www.emerald.com/cfri/article-pdf/doi/10.1108/CFRI-08-2025-0540/11188408/cfri-08-2025-0540en.pdf by Xiamen University user on 06 July 2026

CFRI
Tabl e4 . Continued
| Panel B: PSM an dEB |   analyse s |     |     |     |     |     |     |     |     |     |
| ------------------- | ----------- | --- | --- | --- | --- | --- | --- | --- | --- | --- |

|     | Neighbor PSM1 |     | Neighbo rPSM2 |     | Neighbo rPSM3 |     | Radius PSM |     | EB   |     |
| --- | ------------- | --- | ------------- | --- | ------------- | --- | ---------- | --- | ---- | --- |
NCSKEW DUVOL tþ1  NCSKEW DUVO L NCSKEW DUVO L NCSKEW   DUVO L NCSKEW DUVO L
|     |     |  tþ1  |  tþ1  |     | tþ1   tþ1  |     | tþ1   tþ1  | tþ1  |  tþ1  | tþ1  |
| --- | --- | ----- | ----- | --- | ---------- | --- | ---------- | ---- | ----- | ---- |
|     | (1) | (2)   | (3)   | (4) | (5)        | (6) | (7)        | (8)  | (9)   | (10) |
TREAT  3 POS T �0.090* �0.059* * �0.122** �0.084***  �0.175** �0.113* * �0.107** �0.078***  �0.091* �0.061**

(�1.80) (�1.96 ) (�2.40) (�2.75 ) (�2.08) (�2.15 ) (�2.44) (�3.00 ) (�1.93) (�2.16)
Constant  �4.034 �1.57 6 �5.388 �1.82 2 �2.784 0.755 �4.879*  �2.276 �2.22 6 �0.553
(�1.04) (�0.66 ) (�1.52) (�0.86 ) (�0.43) (0.19) (�1.67 ) (�1.31) (�0.57 ) (�0.24)
| Controls       | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| -------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Fir man dYear- | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |

Quarte rFE s
N 3,797 3,797 3,880 3,880 2,011 2,011 6,863 6,863 7,014 7,014
Adj .R   2 0.137 0.137 0.126 0.143 0.133 0.144 0.121 0.136 0.137 0.151
Note(s): Thi stabl epresents th ePSM and E Bresults. Panel A show sth eeffectivenes sof matching, an dPanel B show sth eresults of th ePSM an dEB analyses. Th edependen t
|     |     |     |     |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
variable i sstock pric ecras hris kmeasured by NCSKEW and DUVO L . TREAT i san indicator variable that equal sone fo rtreatment firms .POST is a nindicato rvariabl ethat
|     |     |     |  tþ1  | tþ1  |     |     |     |     |     |     |
| --- | --- | --- | ----- | ---- | --- | --- | --- | --- | --- | --- |
equal son efor observation ssinc e2018Q4 .Contro lvariables are th esame as eq .(1). All variable sare define di nAppendi x3. All th eregressions include Fir man dYear-Quarte r

fixe deffects. Th et-statistics based on errors clustere dby fir   mare show ni nbrackets. *** ,**, an d* denot esignificance at th e1% ,5% ,an d10% level, respectively

Downloaded from http://www.emerald.com/cfri/article-pdf/doi/10.1108/CFRI-08-2025-0540/11188408/cfri-08-2025-0540en.pdf by Xiamen University user on 06 July 2026

4
3
2
1
0
DUM
t þ1
, that equals one if a firm’s adjusted daily abnormal return falls below 3.2 standard
deviations of its within-quarter distribution. Second, we compute NCSKEW2 and DUVOL2
using daily returns that exclude cash dividends as alternative continuous measures of crash
risk. To address concerns about the 10% daily price-limit mechanism in the Chinese market,
we conduct two additional robustness checks. We first construct weekly-based crash-risk
measures (NCSKEW_W, DUVOL_W) and re-estimate Equation (1) using these variables. As a
second and more direct approach, we re-estimate firm-specific residual returns after removing
all limit-up and limit-down trading days and then recompute the crash-risk measures
(NCSKEW3, DUVOL3) using these adjusted return series. We replace the dependent variable
in Equation (1) with each of these alternative measures and re-estimate the model. As shown in
Table 6, columns (1) to (7), the coefficients on the TREAT 3 POST remain significantly
negative across all specifications. Overall, these results confirm that our main findings are not
sensitive to variable construction.
4.3.5 Annual-level analysis. To mitigate potential biases arising from quarterly crash-risk
measures, we re-estimate the baseline model using annual data. Following Hutton et al.
(2009), we calculate the negative conditional skewness (NCSKEW_Y) and down-to-up
volatility ratio (DUVOL_Y) from weekly returns within each fiscal year. The sample spans
2014–2023 to ensure data completeness and a balanced window around the year of policy
implementation [12]. The key variable, REGTECH, equals one if a firm is subject to the ICPR
system in year t (from 2018 for SZSE firms and 2019 for SSE firms), and zero otherwise.
Control variables are consistent with those in the baseline analysis. As shown in Table 7, the
coefficients on REGTECH remain significantly negative, indicating that the ICPR system
continues to reduce crash risk when evaluated at the annual level. This evidence reinforces the
robustness of our main results.
4.3.6 Analysis across reporting periods. A common concern with quarterly crash-risk
measures is that managers may delay the release of most bad news until the annual report,
which is the most comprehensive and closely reviewed disclosure event. If this concern is
valid, the effect of the ICPR system should appear mainly in the annual report quarter. To
examine this possibility, the sample is divided into annual-report quarters and non-annual-
report quarters, and the baseline model is estimated separately for each group. Table 8 shows
that the coefficient on TREAT 3 POST remains significantly negative in quarters without
annual reports, suggesting that the ICPR system continues to reduce stock price crash risk
during these periods. This finding suggests that regulatory technology provides ongoing
monitoring rather than influencing only annual disclosures. Notably, the effect is stronger in
the annual-report quarter, consistent with more intensive bad-news hoarding before annual
eulav-p
15
10
5
0
setamitse
fo
ytisnedk
NCSKEWt+1
4
3
2
1
0
–0.14 –0.1 –0.06 –0.02 0.02 0.06 0.1
coefficient
kernel density p-value
eulav-p
20
15
10
5
0
setamitse
fo
ytisnedk
DUVOLt+1 China Finance
Review
International
–0.14 –0.1 –0.06 –0.02 0.02 0.06 0.1
coefficient
kernel density p-value
Figure 1. Placebo test results. This figure presents the distribution of the estimated coefficients obtained by
performing regressions using Eq. (1). The process was repeated 500 times using Monte Carlo simulation to
obtain the kernel density distribution of the estimated coefficients. The dependent variable of the figure on the
left is NCSKEW
t þ1
. The dependent variable of the figure on the right is DUVOL
t þ1
Downloaded from http://www.emerald.com/cfri/article-pdf/doi/10.1108/CFRI-08-2025-0540/11188408/cfri-08-2025-0540en.pdf by Xiamen University user on 06 July 2026

CFRI
Tabl e5 . Addressing potential omitted variables
NCSKEW  tþ1  DUVO L tþ1  NCSKEW  tþ1  DUVO L tþ1  NCSKE W tþ1  DUVO L tþ1

|     |     | (1) | (2) | (3) | (4) | (5) |     | (6) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
TREAT  3 POS T �0.108** �0.078*** �0.096** �0.071*** �0.088** �0.067**

|          |     | (�2.37) | (�2.88) | (�2.05) | (�2.58) | (�1.97) |     | (�2.55) |
| -------- | --- | ------- | ------- | ------- | ------- | ------- | --- | ------- |
| Constant |     | �4.491  | �2.013  | �5.162* | �2.388  | �5.896* |     | �2.543  |
|          |     | (�1.51) | (�1.14) | (�1.78) | (�1.38) | (�1.93) |     | (�1.41) |
| Controls |     | Yes     | Yes     | Yes     | Yes     | Yes     |     | Yes     |
| FirmFE   |     | Yes     | Yes     | Yes     | Yes     | Yes     |     | Yes     |

| Year-Quarte rF     |   E        | Yes   | Yes   | No  | No  | No  |     | No  |
| ------------------ | ---------- | ----- | ----- | --- | --- | --- | --- | --- |
| P r o v i n c  e 3 | I n d  F E | Y e s | Y e s | N o | N o | N o |     | N o |
|  3                 |            |       |       |     |     |     |     |     |
P r o v i n c  e Q u a r t e rF E N o N o Y e s Y e s N o N o
|                 |          |     |     |     |     |      |     |      |
| --------------- | -------- | --- | --- | --- | --- | ---- | --- | ---- |
| In d  3 Q u art | e  r F E | N o | N o | N o | N o | Ye s |     | Ye s |

| N   |     | 7,014 | 7,014 | 7,014 | 7,014 | 7,008 |     | 7,008 |
| --- | --- | ----- | ----- | ----- | ----- | ----- | --- | ----- |
2
| Adj .R   |     | 0.041 | 0.058 | 0.119 | 0.135 | 0.129 |     | 0.151 |
| -------- | --- | ----- | ----- | ----- | ----- | ----- | --- | ----- |
N o t e ( s ) :  T h i  s t a b l  e p r e s e n ts  t h  e r e s u l t s  o f  a d d r e s s in g  p o t e n t i a l  o m i tt e d  v a r i a b l e s .  T h e  d e p e n d e n t  v ar i a b l e  i s s to c  k p ri c  e c r a s  h r i s  k m e a s u re d  b y  N C S K E W a n  d D U V O  L .  T h  e
|     |     |     |     | 3   |     | 3   |   t þ 1  | t þ 1  |
| --- | --- | --- | --- | --- | --- | --- | -------- | ------ |
r e g r e s s i o n  s p e c i f i c a t i o  n is  t h  e s a m  e a  s i n  e q .  ( 1 ) ,  e x c e p t  t h a  t w  e i n c l u d e  P r o v i n c  e I n  d F E   i  n c o l u m n s  (1  ) a n  d ( 2 )  , P r o v i n c  e Q u a r t e  r F E   i n  c o lu m n  s ( 3 )  a n  d ( 4 )  , a n  d
| 3   |     |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
I n d  Q u a r t e  r F   E i  n c o lu m n s  (5  ) a n d  ( 6 )  . T R E A T  is  a  n i n d i c a t o r  v a r i a b l e  t h a t  e q u a l  s o n e  f o  r t r e a t m e n t  f i rm s  . P O S  T i  s a n  i n d i c a t o r  v a r ia b l e  t h a t  e q u a l  s o n e  f o r  o b s e rv a t i o n  s s i n c  e
2018Q4. Control variables are th esam ea seq. (1). Al lvariables are define di nAppendi x3. All th eregressions include Firm   an dYear-Quarter fixe deffects .Th et-statistic sbased on

errors clustered b yfir mare shown in brackets .***, ** ,and * denot esignificance at th e1% ,5% ,an d10% level, respectively
|     |     |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
Downloaded from http://www.emerald.com/cfri/article-pdf/doi/10.1108/CFRI-08-2025-0540/11188408/cfri-08-2025-0540en.pdf by Xiamen University user on 06 July 2026

Tabl e6 . Alternative measure sof stoc kpric ecras hrisk
|     | CRASH_  |             |         | NCSKEW_ | DUVOL _ |              |             |
| --- | ------- | ----------- | ------- | ------- | ------- | ------------ | ----------- |
|     | DUM     | NCSKEW2 tþ1 | DUVOL 2 | W       | W       | NCSKEW3 tþ1  | DUVOL3 tþ1  |
|     |  tþ1    |             | tþ1     |  tþ1    |  tþ1    |              |             |
|     | (1)     | (2)         | (3)     | (4)     | (5)     | (6)          | (7)         |
TREAT  3 POS T �0.032** �0.103** �0.077*** �0.078* �0.078* �0.111** �0.079***

|               | (�1.99)   | (�2.31) | (�2.95) | (�1.79) | (�1.70) | (�2.56) | (�3.06) |
| ------------- | --------- | ------- | ------- | ------- | ------- | ------- | ------- |
| CRASH_DUM  t  | �0.168*** |         |         |         |         |         |         |
(�11.81)
| NCSKEW2 t  |     | �0.140*** |     |     |     |     |     |
| ---------- | --- | --------- | --- | --- | --- | --- | --- |
(�10.68)
| DUVOL2 t  |     |     | �0.142*** |     |     |     |     |
| --------- | --- | --- | --------- | --- | --- | --- | --- |
(�11.50)
| NCSKEW_W |     |     |     | �0.171*** |     |     |     |
| -------- | --- | --- | --- | --------- | --- | --- | --- |
 t
(�14.56)
| DUVOL_W |     |     |     |     | �0.145*** |     |     |
| ------- | --- | --- | --- | --- | --------- | --- | --- |
 t
(�11.81)
| NCSKEW3 t  |     |     |     |     |     | �0.130*** |     |
| ---------- | --- | --- | --- | --- | --- | --------- | --- |
(�10.05)
| DUVOL3 t |     |     |     |     |     |     | �0.142*** |
| -------- | --- | --- | --- | --- | --- | --- | --------- |
(�11.26)
| SIZE  t | 0.026  | 0.180   | 0.078  | 0.182  | 0.251** | 0.130   | 0.044  |
| ------- | ------ | ------- | ------ | ------ | ------- | ------- | ------ |
|         | (0.63) | (1.29)  | (0.99) | (1.30) | (2.04)  | (0.99)  | (0.56) |
| LEV     | �0.013 | 0.703** | 0.344* | �0.424 | �0.052  | 0.728** | 0.361* |
 t
|     | (�0.11) | (2.05) | (1.73) | (�1.24) | (�0.15) | (2.27) | (1.88) |
| --- | ------- | ------ | ------ | ------- | ------- | ------ | ------ |
| ROA | 0.010   | �0.380 | �0.396 | �0.020  | 0.249   | 0.145  | �0.089 |
 t
|     | (0.05) | (�0.63) | (�1.03) | (�0.04) | (0.43) | (0.26) | (�0.24) |
| --- | ------ | ------- | ------- | ------- | ------ | ------ | ------- |
�0.027* �0.131*** �0.085*** �0.144*** �0.084* �0.127*** �0.073***
GROWTH  t
|     | (�1.88) | (�3.28) | (�3.59) | (�3.42) | (�1.89) | (�3.32) | (�3.11) |
| --- | ------- | ------- | ------- | ------- | ------- | ------- | ------- |
TOBINQ 0.001 0.220*** 0.146*** 0.093*** 0.039 0.223*** 0.149***
 t
|       | (0.06)  | (8.66) | (8.75) | (3.45)  | (1.44) | (9.31) | (9.14)  |
| ----- | ------- | ------ | ------ | ------- | ------ | ------ | ------- |
| RET t | �1.656* | 1.224  | 0.238  | �3.660  | 26.973 | 2.236  | �0.412  |
|       | (�1.85) | (0.46) | (0.14) | (�0.11) | (0.70) | (0.44) | (�0.13) |
(continue d)
China Finance
International
Review
Downloaded from http://www.emerald.com/cfri/article-pdf/doi/10.1108/CFRI-08-2025-0540/11188408/cfri-08-2025-0540en.pdf by Xiamen University user on 06 July 2026

CFRI
Tabl e6 . Continued
|     | CRASH_  |     |     | NCSKEW_ | DUVOL _ |     |     |
| --- | ------- | --- | --- | ------- | ------- | --- | --- |
DUM  tþ1 NCSKEW2 tþ1 DUVOL 2 tþ1 W  tþ1 W  tþ1 NCSKEW3 tþ1  DUVOL3 tþ1
|           | (1)       | (2)    | (3)     | (4)    | (5)    | (6)    | (7)     |
| --------- | --------- | ------ | ------- | ------ | ------ | ------ | ------- |
| SIGMA  t  | �0.072*** | 0.024  | �0.007  | 0.443  | 1.579  | 0.067  | �0.007  |
|           | (�2.87)   |        | (�0.17) |        |        |        | (�0.11) |
|           |           | (0.34) |         | (0.24) | (0.87) | (0.63) |         |
| DTURN     | 0.007     | 0.043* | 0.030** | �0.014 | 0.001  | 0.038* | 0.026** |
 t
|        | (0.80) | (1.90) | (2.22) | (�0.79) | (0.07) | (1.77) | (1.97) |
| ------ | ------ | ------ | ------ | ------- | ------ | ------ | ------ |
| OPAQUE | �0.036 | 0.096  | 0.118  | 0.070   | 0.018  | �0.014 | 0.067  |
 t
|     | (�0.35) | (0.33) | (0.62)  | (0.23) | (0.06) | (�0.05) | (0.36) |
| --- | ------- | ------ | ------- | ------ | ------ | ------- | ------ |
| SOE | 0.055   | 0.246  | 0.231** | 0.303  | 0.143  | 0.233   | 0.207* |
 t
|        | (0.91) | (1.38) | (2.21) | (0.90) | (0.46) | (1.32) | (1.93) |
| ------ | ------ | ------ | ------ | ------ | ------ | ------ | ------ |
| TOP1 0 | �0.003 | 0.005  | 0.004  | 0.007  | 0.007  | 0.004  | 0.004  |
t
|          | (�1.20) | (0.80)  | (1.00)  | (1.20)  | (1.34)   | (0.71)  | (1.05)  |
| -------- | ------- | ------- | ------- | ------- | -------- | ------- | ------- |
| Constant | �0.247  | �5.613* | �2.803  | �4.797  | �6.234** | �4.541  | �2.070  |
|          | (�0.28) | (�1.87) | (�1.62) | (�1.60) | (�2.43)  | (�1.61) | (�1.22) |
| FirmFE   | Yes     | Yes     | Yes     | Yes     | Yes      | Yes     | Yes     |

| Year-Quarte rFE | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| --------------- | --- | --- | --- | --- | --- | --- | --- |

| N   | 7,014 | 7,014 | 7,014 | 7,014 | 7,014 | 7,014 | 7,014 |
| --- | ----- | ----- | ----- | ----- | ----- | ----- | ----- |
2
| Adj .R   | 0.084 | 0.127 | 0.138 | 0.052 | 0.022 | 0.122 | 0.138 |
| -------- | ----- | ----- | ----- | ----- | ----- | ----- | ----- |
Note(s): Thi stabl ereport sth eresults of alternative measures of stoc kpric ecras hrisk. CRASH_DUM i sa dumm yvariable equal sone i fa quarter experiences a stoc kprice crash

an dzer ootherwise. A stock pric ecras his defined fo ra quarter if at leas tone da ydurin gth equarte rha sfirm-specifi creturn sthat fal lbelo wth eannual averag eby mor ethan 3. 2
|     |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- |
standard deviations. NCSKEW2(DUVOL2) is calculated using dail yreturn sthat exclude cash dividend san dth ecorresponding market return swithou tcash dividends .NCSKEW _
W(DUVOL_W) represen tweekly-base dcounterparts of negativ econditiona lskewnes san dth edown-to-u pvolatilit ymeasure, respectively, capturin gcrash risk a ta weekl y
frequency. NCSKEW3(DUVOL3) denotes th eadjusted negativ econditiona lskewnes s(down-to-up volatility) measur ebase don firm-specifi cresidual return scomputed fro m

limit-adjusted daily return series. The regression specificatio nis th esame as eq .(1). TREAT i san indicator variable that equal sone fo rtreatment firms .All variables are defined in
Appendix 3. Al lth eregressions includ eFirm and Year-Quarter fixe deffects .The t-statistic sbased on error sclustere dby fir mare show ni nbrackets. ***, **, an d* denote
|                                    |                      |     |     |     |     |     |     |
| ---------------------------------- | -------------------- | --- | --- | --- | --- | --- | --- |
| significance a tth e1%, 5%, and 10 | %level ,respectively |     |     |     |     |     |     |

Downloaded from http://www.emerald.com/cfri/article-pdf/doi/10.1108/CFRI-08-2025-0540/11188408/cfri-08-2025-0540en.pdf by Xiamen University user on 06 July 2026

| Table 7. Annual crash-risk measures |     |     | China Finance  |
| ----------------------------------- | --- | --- | -------------- |
Review
|         | NCSKEW_   | DUVOL_   | International |
| ------- | --------- | -------- | ------------- |
|         | Y         | Y        |               |
|         | tþ1       | tþ1      |               |
|         | (1)       | (2)      |               |
| REGTECH | �0.135*** | �0.058** |               |
|         | (�2.76)   | (�1.96)  |               |
NCSKEW_Y
| t   | �0.131*** |     |     |
| --- | --------- | --- | --- |
(�14.27)
| DUVOL_Y  |     | �0.136*** |     |
| -------- | --- | --------- | --- |
t
(�15.78)
| SIZE_Y  | 0.055** | 0.075*** |     |
| ------- | ------- | -------- | --- |
t
|        | (2.25)   | (4.47)    |     |
| ------ | -------- | --------- | --- |
| LEV_Y  | �0.226** | �0.153*** |     |
t
|        | (�2.55)   | (�2.72)   |     |
| ------ | --------- | --------- | --- |
| ROA_Y  | �0.513*** | �0.366*** |     |
t
|     | (�3.04) | (�3.26) |     |
| --- | ------- | ------- | --- |
GROWTH_Y
| t         | 0.012    | �0.000   |     |
| --------- | -------- | -------- | --- |
|           | (0.92)   | (�0.03)  |     |
| TOBINQ_Y  | 0.073*** | 0.056*** |     |
t
|     | (9.98) | (10.94) |     |
| --- | ------ | ------- | --- |
RET_Y
| t        | 68.079*** | 41.623*** |     |
| -------- | --------- | --------- | --- |
|          | (2.95)    | (2.78)    |     |
| SIGMA_Y  | 5.188***  | 3.227***  |     |
t
|          | (3.45)    | (3.38)    |     |
| -------- | --------- | --------- | --- |
| DTURN_Y  | �0.024*** | �0.017*** |     |
t
|     | (�2.98) | (�3.50) |     |
| --- | ------- | ------- | --- |
OPAQUE_Y
| t      | 0.219  | 0.113  |     |
| ------ | ------ | ------ | --- |
|        | (1.61) | (1.26) |     |
| SOE_Y  | 0.012  | �0.039 |     |
t
|     | (0.21) | (�1.02) |     |
| --- | ------ | ------- | --- |
TOP10_Y
| t        | 0.003**   | 0.002*    |     |
| -------- | --------- | --------- | --- |
|          | (2.08)    | (1.71)    |     |
| Constant | �1.836*** | �2.137*** |     |
|          | (�3.37)   | (�5.66)   |     |
| Firm FE  | Yes       | Yes       |     |
Year FE
|          | Yes    | Yes    |     |
| -------- | ------ | ------ | --- |
| N        | 14,841 | 14,841 |     |
| Adj. R2  | 0.093  | 0.095  |     |
Note(s): This table examines the impact of the ICPR system on firm-level stock price crash risk using annual
crash risk measures. REGTECH is a dummy variable that equals 1 if the firm is subject to the ICPR system in
year t, and 0 otherwise. NCSKEW_Y   þ1 and DUVOL_Y   þ1 represent the annual negative conditional skewness
t t
and the down-to-up volatility of weekly returns in year tþ1, respectively. All control variables are constructed at
the annual frequency, consistent in definition and construction with those in the baseline model. All the
regressions include Firm and Year fixed effects. The t-statistics based on errors clustered by firm are shown in
brackets. ***, **, and * denote significance at the 1%, 5%, and 10% level, respectively
disclosures. Together, these results support the validity of quarterly crash-risk measures in
capturing variation in disclosure behavior over the reporting cycle.
4.3.7 The effect of RegTech across the two exchanges. This subsection examines whether
the impact of the ICPR system is consistent across the two exchanges. We first treat the ICPR
system adoption in SSE as a policy shock, with SSE-listed firms as the treatment group and
SZSE-listed firms as the control group. The SSE implementation period (2019Q3–2020Q1)
defines the treatment window. As shown in Panel A of Table 9, the interaction term remains
negative and statistically significant, indicating that the SSE rollout also led to a reduction in
crash risk. The estimated effects are smaller than those in the SZSE setting, which is consistent
Downloaded from http://www.emerald.com/cfri/article-pdf/doi/10.1108/CFRI-08-2025-0540/11188408/cfri-08-2025-0540en.pdf by Xiamen University user on 06 July 2026

CFRI Table 8. The impact of the ICPR system across reporting periods
|     |         | Non-    |         | Non-     |
| --- | ------- | ------- | ------- | -------- |
|     | Annual- | annual- | Annual- | annual-  |
|     | report  | report  | report  | report   |
period
|              | period   | period    |          | period  |
| ------------ | -------- | --------- | -------- | ------- |
|              | NCSKEW   |           | DUVOL    |         |
|              | t þ1     |           | t þ1     |         |
|              | (1)      | (2)       | (3)      | (4)     |
| TREAT 3 POST | �0.141*  | �0.085*   | �0.106** | �0.059* |
|              | (�1.81)  | (�1.72)   | (�2.40)  | (�1.93) |
| NCSKEW       | 0.028    | �0.108*** |          |         |
t
|     | (0.84) | (�6.13) |     |     |
| --- | ------ | ------- | --- | --- |
DUVOL
| t     |       |        | 0.012  | �0.126*** |
| ----- | ----- | ------ | ------ | --------- |
|       |       |        | (0.39) | (�7.18)   |
| SIZE  | 0.246 | �0.051 | 0.127  | �0.096    |
t
|     | (1.23) | (�0.29) | (0.90) | (�0.93) |
| --- | ------ | ------- | ------ | ------- |
LEV
| t    | 0.270  | 0.955** | 0.003  | 0.544** |
| ---- | ------ | ------- | ------ | ------- |
|      | (0.48) | (2.21)  | (0.01) | (1.99)  |
| ROA  | 1.652  | �0.413  | 0.694  | �0.224  |
t
|         | (0.87) | (�0.62) | (0.62) | (�0.53) |
| ------- | ------ | ------- | ------ | ------- |
| GROWTH  | �0.130 | �0.054  | �0.104 | �0.021  |
t
|     | (�1.12) | (�0.92) | (�1.53) | (�0.58) |
| --- | ------- | ------- | ------- | ------- |
TOBINQ
| t    | 0.235*** | 0.199*** | 0.151*** | 0.137*** |
| ---- | -------- | -------- | -------- | -------- |
|      | (4.18)   | (6.25)   | (4.32)   | (6.25)   |
| RET  | 4.891    | 2.339    | 4.795    | �0.377   |
t
|     | (0.81) | (0.70) | (1.34) | (�0.17) |
| --- | ------ | ------ | ------ | ------- |
SIGMA
| t   | 0.152 | 0.069 | 0.123 | �0.011 |
| --- | ----- | ----- | ----- | ------ |
(�0.21)
|        | (1.02) | (0.80) | (1.37) |         |
| ------ | ------ | ------ | ------ | ------- |
| DTURN  | 0.057  | 0.047* | 0.043  | 0.033** |
t
|         | (1.02) | (1.82) | (1.31) | (1.98) |
| ------- | ------ | ------ | ------ | ------ |
| OPAQUE  | 0.440  | �0.199 | 0.154  | 0.067  |
t
|     | (0.89) | (�0.55) | (0.52) | (0.27) |
| --- | ------ | ------- | ------ | ------ |
SOE
| t      | 0.163  | 0.352* | 0.185  | 0.167  |
| ------ | ------ | ------ | ------ | ------ |
|        | (0.60) | (1.73) | (1.11) | (1.35) |
| TOP10  | 0.011  | 0.003  | 0.008  | 0.003  |
t
|                 | (1.19)  | (0.36)  | (1.37)  | (0.61) |
| --------------- | ------- | ------- | ------- | ------ |
| Constant        | �7.547* | �0.448  | �4.161  | 1.144  |
|                 | (�1.75) | (�0.12) | (�1.35) | (0.52) |
| Firm FE         | Yes     | Yes     | Yes     | Yes    |
| Year-Quarter FE | Yes     | Yes     | Yes     | Yes    |
| N               | 2,338   | 4,676   | 2,338   | 4,676  |
Adj. R2
|     | 0.076 | 0.114 | 0.122 | 0.132 |
| --- | ----- | ----- | ----- | ----- |
Note(s): This table examines the differential impact of the ICPR system on stock price crash risk between the
annual-report period and non-annual-report periods. The dependent variable is stock price crash risk measured
by NCSKEW   þ1 and DUVOL   þ1 . TREAT is an indicator variable that equals one for treatment firms. POST is an
t t
indicator variable that equals one for observations since 2018Q4. All variables are defined in Appendix 3. All the
regressions include Firm and Year-Quarter fixed effects. The t-statistics based on errors clustered by firm are
shown in brackets. ***, **, and * denote significance at the 1%, 5%, and 10% level, respectively
with firms and investors already anticipating the system’s impact after observing its earlier
implementation in Shenzhen. We then extend the analysis to both exchanges after the full
rollout of the ICPR system (2018Q1–2020Q2). Similarly, the key variable REGTECH, defined
as in Section 4.3.5, equals one if a firm is subject to the ICPR system and zero otherwise. As
reported in Panel B of Table 9, the coefficient on REGTECH remains negative and significant,
indicating that the decline in crash risk persists once the reform is fully implemented across
both markets. Overall, the results suggest that the ICPR system generates consistent effects
Downloaded from http://www.emerald.com/cfri/article-pdf/doi/10.1108/CFRI-08-2025-0540/11188408/cfri-08-2025-0540en.pdf by Xiamen University user on 06 July 2026

Table 9. Extended analysis of the effects across two exchanges China Finance
Review
|     | NCSKEW   | DUVOL   | International |
| --- | -------- | ------- | ------------- |
|     | t þ1     | t þ1    |               |
|     | (1)      | (2)     |               |
Panel A: Using SSE adoption as a policy shock
| TREAT_SSE 3 POST_SSE | �0.071*  | �0.049**  |     |
| -------------------- | -------- | --------- | --- |
|                      | (�1.81)  | (�2.02)   |     |
| Constant             | �5.493** | �3.977*** |     |
|                      | (�2.56)  | (�2.66)   |     |
| Controls             | Yes      | Yes       |     |
| Firm FE              | Yes      | Yes       |     |
| Year-Quarter FE      | Yes      | Yes       |     |
| N                    | 7,757    | 7,757     |     |
| Adj. R2              | 0.074    | 0.097     |     |
Panel B: Analysis after full implementation at both exchanges
| REGTECH  | �0.053**  | �0.032** |     |
| -------- | --------- | -------- | --- |
|          | (�2.19)   | (�1.99)  |     |
| Constant | �3.299*** | �2.094** |     |
|          | (�2.61)   | (�2.35)  |     |
| Controls | Yes       | Yes      |     |
| Firm FE  | Yes       | Yes      |     |
Year-Quarter FE
|          | Yes    | Yes    |     |
| -------- | ------ | ------ | --- |
| N        | 13,053 | 13,053 |     |
| Adj. R2  | 0.087  | 0.114  |     |
Note(s): This table reports the results of the extended analysis of the effects across two exchanges. The
dependent variable is stock price crash risk measured by NCSKEW   þ1 and DUVOL   þ1 . TREAT_SSE is an
t t
indicator variable that equals one for treatment firms. POST_SSE is an indicator variable that equals one for
observations since 2019Q3. All variables are defined in Appendix 3. All the regressions include Firm and Year-
Quarter fixed effects. The t-statistics based on errors clustered by firm are shown in brackets. ***, **, and *
denote significance at the 1%, 5%, and 10% level, respectively
across exchanges and over time, guiding market participants toward a more transparent and
stable environment.
4.3.8 Expanded samples. To further assess whether the findings are sensitive to the size of
the treated sample, this subsection relaxes several screening criteria and re-estimates the
baseline specification on progressively larger samples. These expanded samples introduce
additional firms into the analysis and increase the number of treated observations, allowing us
to evaluate whether the estimated effect of the ICPR system remains consistent. Panel A of
Table 10 adds observations from the unbalanced panel that are excluded due to incomplete
quarterly trading records. Panel B further includes cross-listed firms, increasing both the
overall sample size and the number of treated firms. Panel C incorporates additional
observations previously removed due to industry classification, listing status, or listing year,
while still excluding firms on the SME and ChiNext boards to maintain comparability across
disclosure regimes. Across all expanded samples, the coefficient on TREAT 3 POST continues
to be negative and statistically significant. The magnitude of the estimates is highly consistent
with the baseline results, indicating that the documented effect of the ICPR system is not
driven by sample restrictions.
4.3.9 Analysis of alternative explanation. A possible alternative explanation is that the
mechanism documented by Ni et al. (2021) may also operate in our setting. Their study shows
that the EDGAR rollout in the U.S. raised crash risk by increasing stock liquidity and
strengthening investor reliance on public disclosure. If the ICPR system influences these same
market-based channels, our findings might reflect similar forces rather than a distinct
supervisory effect. To examine this possibility, we follow Ni et al. (2021) and test whether the
ICPR system alters stock liquidity or the market’s sensitivity to earnings news. Table 11
Downloaded from http://www.emerald.com/cfri/article-pdf/doi/10.1108/CFRI-08-2025-0540/11188408/cfri-08-2025-0540en.pdf by Xiamen University user on 06 July 2026

CFRI Table 10. Robustness tests with expanded samples
|     | NCSKEW   | DUVOL   |
| --- | -------- | ------- |
|     | t þ1     | t þ1    |
|     | (1)      | (2)     |
Panel A: Including unbalanced-panel observations
| TREAT 3 POST  | �0.107** | �0.077*** |
| ------------- | -------- | --------- |
|               | (�2.56)  | (�3.07)   |
Constant
|                  | �4.927** | �2.809* |
| ---------------- | -------- | ------- |
|                  | (�2.08)  | (�1.76) |
| Controls         | Yes      | Yes     |
| Firm FE          | Yes      | Yes     |
| Year-Quarter FE  | Yes      | Yes     |
| N                | 7,782    | 7,782   |
| Adj. R2          | 0.121    | 0.138   |
Panel B: Including unbalanced-panel and cross-listed observations
|     | NCSKEW  | DUVOL  |
| --- | ------- | ------ |
|     | tþ1     | tþ1    |
|     | (1)     | (2)    |
TREAT 3 POST
|          | �0.107*** | �0.073*** |
| -------- | --------- | --------- |
|          | (�2.69)   | (�3.09)   |
| Constant | �4.097*   | �2.311    |
|          | (�1.83)   | (�1.57)   |
| Controls | Yes       | Yes       |
Firm FE
|                 | Yes   | Yes   |
| --------------- | ----- | ----- |
| Year-Quarter FE | Yes   | Yes   |
| N               | 8,506 | 8,506 |
| Adj. R2         | 0.123 | 0.139 |
Panel C: Including additional observations (unbalanced-panel, cross-listed, financial/real estate, pre-2018
listings and special listing status firms)
|              | NCSKEW   | DUVOL     |
| ------------ | -------- | --------- |
|              | tþ1      | tþ1       |
|              | (1)      | (2)       |
| TREAT 3 POST | �0.097** | �0.066*** |
|              | (�2.56)  | (�2.89)   |
|              | �3.801*  | �2.153    |
Constant
|          | (�1.81) | (�1.55) |
| -------- | ------- | ------- |
| Controls | Yes     | Yes     |
| Firm FE  | Yes     | Yes     |
Year-Quarter FE
|          | Yes   | Yes   |
| -------- | ----- | ----- |
| N        | 9,440 | 9,440 |
| Adj. R2  | 0.120 | 0.134 |
Note(s): This table reports the results of the difference-in-differences regressions to test the effect of regulatory
technology adoption on the stock price crash risk. The dependent variable is stock price crash risk measured by
NCSKEW   þ1 and DUVOL   þ1 . TREAT is an indicator variable that equals one for treatment firms. POST is an
t t
indicator variable that equals one for observations since 2018Q4. All variables are defined in Appendix 3. All the
regressions include Firm and Year-Quarter fixed effects. The t-statistics based on errors clustered by firm are
shown in brackets. ***, **, and * denote significance at the 1%, 5%, and 10% level, respectively
presents the results. Across all specifications, neither liquidity nor earnings-response
sensitivity shows any systematic change after the ICPR system adoption, suggesting that the
two channels emphasized by Ni et al. (2021) appear comparatively weak in our setting based
on the evidence presented. This result is also intuitive. EDGAR reduces investors’
information-acquisition costs and directly reshapes market reactions. By contrast, ICPR is a
supervisory tool, not a public disclosure channel; outside investors neither observe its inputs
nor anticipate its use. As a result, ICPR does not alter market information processing, and the
decline in crash risk reflects regulatory oversight rather than disclosure-driven effects.
Downloaded from http://www.emerald.com/cfri/article-pdf/doi/10.1108/CFRI-08-2025-0540/11188408/cfri-08-2025-0540en.pdf by Xiamen University user on 06 July 2026

| Table 11. Test of alternative explanation |     |     |     | China Finance  |
| ----------------------------------------- | --- | --- | --- | -------------- |
Review
|                     | ILLIQ  | TURNOVER | CAR    | International |
| ------------------- | ------ | -------- | ------ | ------------- |
|                     | (1)    | (2)      | (3)    |               |
| TREAT 3 POST        | 0.002  | 0.080    | 0.003  |               |
|                     | (0.34) | (1.02)   | (1.30) |               |
| TREAT 3 POST 3 SUE  |        |          | 0.003  |               |
(1.57)
| SUE |     |     | 0.005*** |     |
| --- | --- | --- | -------- | --- |
(6.24)
| NCSKEW | �0.000   | �0.024     |           |     |
| ------ | -------- | ---------- | --------- | --- |
|        | (�0.17)  | (�1.00)    |           |     |
| SIZE   | 0.005    | 0.873***   | 0.006     |     |
|        | (0.11)   | (3.65)     | (0.72)    |     |
| LEV    | �0.043   | �0.317     | �0.024    |     |
|        | (�1.02)  | (�0.50)    | (�1.22)   |     |
| ROA    | �0.165** | 2.255**    | �0.017    |     |
|        | (�2.09)  | (2.15)     | (�0.45)   |     |
| GROWTH | 0.005    | �0.049     | 0.013***  |     |
|        | (0.54)   | (�0.59)    | (5.20)    |     |
| TOBINQ | �0.007   | 0.543***   | �0.010*** |     |
|        | (�0.70)  | (6.72)     | (�3.80)   |     |
| RET    | �5.219   | �76.185*** | 0.162     |     |
|        | (�1.34)  | (�9.42)    | (0.94)    |     |
| SIGMA  | �0.115   | �0.883***  | 0.002     |     |
|        | (�1.38)  | (�5.36)    | (0.56)    |     |
| DTURN  | 0.007    | �0.004     | �0.001    |     |
|        |          | (�0.11)    | (�1.05)   |     |
(0.77)
| OPAQUE | 0.106   | 0.203   | 0.006   |     |
| ------ | ------- | ------- | ------- | --- |
|        | (1.28)  | (0.31)  | (0.35)  |     |
| SOE    | �0.002  | �0.100  | �0.002  |     |
|        | (�0.13) | (�0.37) | (�0.24) |     |
�0.071***
| TOP10    | 0.001  |            | 0.000  |     |
| -------- | ------ | ---------- | ------ | --- |
|          | (1.04) | (�5.26)    | (1.10) |     |
| Constant | 0.031  | �15.004*** | 0.031  |     |
|          | (0.04) | (�3.13)    | (0.04) |     |
Firm FE
|                 | Yes   | Yes   | Yes   |     |
| --------------- | ----- | ----- | ----- | --- |
| Year-Quarter FE | Yes   | Yes   | Yes   |     |
| N               | 7,014 | 7,014 | 5,860 |     |
| Adj. R2         | 0.041 | 0.509 | 0.094 |     |
Note(s): This table reports the results of effect of regulatory technology adoption on stock liquidity and earnings
response coefficients. The dependent variable, ILLIQ, denotes the mean-adjusted illiquidity measure developed
by Amihud (2002). A higher ILLIQ value signifies lower liquidity. TURNOVER represents the quarterly average
of the monthly share turnover ratio, following Bartov and Bodnar (1996). A higher TURNOVER value indicates
greater liquidity. CAR is the three-day cumulative market-adjusted abnormal returns around quarterly earnings
announcements. SUE is the standardized unexpected earnings. TREAT is an indicator variable that equals one for
treatment firms. POST is an indicator variable that equals one for observations since 2018Q4. All variables are
defined in Appendix 3. All the regressions include Firm and Year-Quarter fixed effects. The t-statistics based on
errors clustered by firm are shown in brackets. ***, **, and * denote significance at the 1%, 5%, and 10% level,
respectively
5. Economic mechanisms and cross-sectional analysis
5.1 Mechanism of the effect
5.1.1 Managerial incentive to withhold bad news. As discussed above, improved regulatory
efficiency reduces future stock price crash risk by decreasing insiders’ bad news concealment.
If this mechanism holds, the effect should be more pronounced in firms where managers have a
stronger incentive to withhold negative information. To test this prediction, we examine
Downloaded from http://www.emerald.com/cfri/article-pdf/doi/10.1108/CFRI-08-2025-0540/11188408/cfri-08-2025-0540en.pdf by Xiamen University user on 06 July 2026

CFRI managerial incentives to withhold bad news along two dimensions: equity pledge and equity-
based compensation.
With regard to equity pledging, existing research has found that companies whose
controlling shareholders have pledged their shares are more likely to engage in value
extraction behaviors, often accompanied by the concealment of adverse information (Zhou
et al., 2021). We expect that the ICPR system has a stronger mitigating effect on stock price
crash risk in firms where controlling shareholders have active equity pledges, due to their
heightened incentives to suppress bad news. We test our conjecture by examining groups with
equity pledges (i.e. High incentive to conceal bad news) and without equity pledges (i.e. Low
incentive to conceal bad news). Results are shown in Table 12, Panel A.
Columns (1) and (2) of Table 12, Panel A report the results for firms with low and high
incentives to conceal bad news, respectively, using NCSKEW   þ1 as the proxy for stock price
t
crash risk. Column (2) shows a significantly negative coefficient on TREAT 3 POST for high
incentive to conceal the bad news group, whereas column (1) shows an insignificant
coefficient on TREAT 3 POST for low incentive to conceal the bad news group. An F-test
finds that the difference between the two coefficients is statistically significant. Columns (3)
and (4) reveal similar findings using DUVOL   þ1 as an alternative proxy. The coefficient on
t
TREAT 3 POST in column (4) is significant and negative. In column (3), the coefficient on
TREAT 3 POST is significant; however, its absolute value is smaller than that in column (4).
An F-test finds that the difference between the two coefficients is statistically significant. The
Table 12. Managerial incentive to withhold bad news
|     | NCSKEW   þ1  |           | DUVOL     |           |
| --- | ------------ | --------- | --------- | --------- |
|     | t            | High      | t þ1      |           |
|     | Low          |           | Low       | High      |
|     | incentive    | incentive | incentive | incentive |
|     | (1)          | (2)       | (3)       | (4)       |
Panel A: Equity pledge
| TREAT 3 POST              | �0.068  | �0.217***  | �0.065**  | �0.111** |
| ------------------------- | ------- | ---------- | --------- | -------- |
|                           | (�1.27) | (�2.73)    | (�2.04)   | (�2.26)  |
| Constant                  | 0.583   | �9.165**   | 1.233     | �6.100** |
|                           | (0.12)  | (�2.56)    | (0.43)    | (�2.52)  |
| Controls                  | Yes     | Yes        | Yes       | Yes      |
| Firm and Year-Quarter FEs | Yes     | Yes        | Yes       | Yes      |
| N                         | 4,794   | 2,220      | 4,794     | 2,220    |
| Adj. R2                   | 0.125   | 0.122      | 0.147     | 0.120    |
p-value for difference in coefficients
|     | 0.002 |     | 0.022 |     |
| --- | ----- | --- | ----- | --- |
Panel B: Equity incentives
| TREAT 3 POST              | �0.073   | �0.196*  | �0.057**  | �0.184** |
| ------------------------- | -------- | -------- | --------- | -------- |
|                           | (�1.48)  | (�1.78)  | (�2.02)   | (�2.34)  |
| Constant                  | �2.539   | �4.585   | �0.623    | �4.927   |
|                           | (�0.81)  | (�0.55)  | (�0.35)   | (�0.98)  |
| Controls                  | Yes      | Yes      | Yes       | Yes      |
| Firm and Year-Quarter FEs | Yes      | Yes      | Yes       | Yes      |
| N                         | 5,466    | 1,548    | 5,466     | 1,548    |
| Adj. R2                   | 0.124    | 0.126    | 0.141     | 0.144    |
p-value for difference in coefficients
|     | 0.000 |     | 0.000 |     |
| --- | ----- | --- | ----- | --- |
Note(s): This table presents the results from examining the role of managerial incentive to withhold bad news in
the impact of the ICPR system on stock price crash risk. In Panel A, we focus on equity pledge whereas in Panel
B we focus on equity incentives. In Panel A, companies with high managerial incentives to withhold bad news
(High Incentive) are defined as those with equity pledges by controlling shareholders, while those with low
managerial incentives to withhold bad news (Low Incentive) are defined as companies without such pledges.
The regression specification is the same as in eq. (1). All variables are defined in Appendix 3. All the regressions
include Firm and Year-Quarter fixed effects. The t-statistics based on errors clustered by firm are shown in
brackets. ***, **, and * denote significance at the 1%, 5%, and 10% level, respectively
Downloaded from http://www.emerald.com/cfri/article-pdf/doi/10.1108/CFRI-08-2025-0540/11188408/cfri-08-2025-0540en.pdf by Xiamen University user on 06 July 2026

findings indicate that stock price crash risk is more pronounced in companies whose China Finance
controlling shareholders have pledged their equity. Review
Next, we examine managerial incentives to withhold bad news from the equity incentives International
perspective. Equity incentives create clear welfare motives and self-interest for executives,
leading those with such incentives to manipulate information to meet performance targets
(Kim et al., 2011b). We label observations as high incentive to conceal bad news when a
company has announced an equity incentive plan for executives; otherwise, we label
observations as low incentive to conceal bad news.
Table 12, Panel B presents the results of examining the incentive to withhold bad news
during the adoption of the ICPR system. In column (1), the coefficient on TREAT 3 POST
indicates no change in NCSKEW
t þ1
in response to the ICPR system adoption when a company
does not have an equity incentive plan for executives (Low Incentive group). In contrast, in
column (2), the coefficient on TREAT 3 POST indicates a significant downward shift in
NCSKEW
t þ1
in response to the ICPR system adoption when a company has an equity incentive
plan for executives (High Incentive group). An F-test finds that the difference between the two
coefficients is statistically significant. Columns (3) to (4) show similar results for DUVOL
t þ1
,
with TREAT 3 POST displaying a significant and negative coefficient for observations.
However, the absolute coefficient on TREAT 3 POST in column (4) is larger than that in
column (3). An F-test finds the difference is statistically significant. Overall, the findings in
Table 12 Panels A and B provide evidence of the regulatory efficiency of the ICPR system,
particularly when equity pledges and equity incentives heighten the incentive to withhold
bad news.
5.1.2 Direct evidence on the stock price crash risk. As discussed above, the implementation
of RegTech improves regulatory efficiency, thereby increasing regulatory pressure on listed
companies. In response, firms may reduce their tendency to hoard bad news, thus mitigating
stock price crash risk. To directly examine the underlying mechanism, we explore two
channels: regulatory pressure and corporate disclosure behavior. Specifically, we adopt two
proxies to measure managerial concealment of: the conservatism of accounting information
(CSCORE) and the public disclosure of negative earnings forecasts (BADNEWS).
For CSCORE, a more conservative accounting policy implies that bad news is recognized
and disclosed more promptly than good news (Basu, 1997). We compute CSCORE following
the approach of Khan and Watts (2009), where a higher value indicates stronger accounting
conservatism. We replace the dependent variable in Equation (1) with CSCORE and present
the results in column (1) of Table 13, Panel A. The coefficient on TREAT 3 POST is 0.006,
significant at the 1% level, suggesting that accounting conservatism improved by 0.6%
following the implementation of the ICPR system. In addition, we construct a dummy variable
BADNEWS that takes a value of one if a company discloses negative earnings forecasts, and
zero otherwise. The negative earnings forecast is a good proxy for determining whether a
company discloses bad news. This is because negative earnings forecasts are voluntarily
disclosed and occur infrequently, making negative earnings-related disclosures attract more
investor attention compared to positive earnings-related disclosures (Skinner, 1994). We
replace the dependent variable in Equation (1) with BADNEWS, and present the results in
Panel A of Table 13, column (2). The coefficient on TREAT 3 POST is 0.027, positive and
significant at the 1% level, suggesting that the implementation of the ICPR system encourages
companies to disclose bad news about their performance when voluntarily announcing
earnings forecasts. These results indicate that the ICPR system can encourage companies to
disclose bad news in a timely manner.
We next examine the impact of the ICPR system on regulatory risk. Specifically, we assess
the intensity of regulatory sanctions imposed on listed companies using the variable
SANCTIONS, measured as the natural logarithm of the dollar administrative penalties imposed
by the China Securities Regulatory Commission by the end of the quarter. We replace the
dependent variable in Equation (1) with SANCTIONS and present the results in Table 13,
column (3). The coefficient on the interaction term TREAT 3 POST is 0.096. This suggests that
Downloaded from http://www.emerald.com/cfri/article-pdf/doi/10.1108/CFRI-08-2025-0540/11188408/cfri-08-2025-0540en.pdf by Xiamen University user on 06 July 2026

CFRI Table 13. The ICPR, timely disclosure of bad news, and regulatory risk
|     | CSCORE | BADNEWS | SANCTIONS |
| --- | ------ | ------- | --------- |
|     | (1)    | (2)     | (3)       |
Panel A: Mechanism analysis
| TREAT 3 POST               | 0.006***  | 0.027*** | 0.096** |
| -------------------------- | --------- | -------- | ------- |
|                            | (3.13)    | (4.63)   | (1.98)  |
| Constant                   | �1.478*** | 0.527*   | �1.935  |
|                            | (�8.42)   | (1.85)   | (�0.53) |
| Controls                   | Yes       | Yes      | Yes     |
| Firm and Year-Quarter FEs  | Yes       | Yes      | Yes     |
| N                          | 7,014     | 7,014    | 7,014   |
Adj. R2
|     | 0.693 | 0.050 | 0.083 |
| --- | ----- | ----- | ----- |
Panel B: Parallel-trend tests for mechanism channels
| TREAT 3 POST(�3) | �0.000  | �0.002  | 0.038  |
| ---------------- | ------- | ------- | ------ |
|                  | (�0.02) | (�0.33) | (0.54) |
TREAT 3 POST(�2)
|                 | �0.004   | �0.005   | 0.107   |
| --------------- | -------- | -------- | ------- |
|                 | (�1.15)  | (�0.83)  | (1.25)  |
| TREAT 3 POST(0) | 0.011*** | 0.075*** | 0.159** |
|                 | (2.67)   | (12.57)  | (2.20)  |
| TREAT 3 POST(1) | 0.005    | �0.000   | 0.163** |
|                 | (1.39)   | (�0.07)  | (2.24)  |
TREAT 3 POST(2)
|          | 0.004     | �0.002   | 0.112   |
| -------- | --------- | -------- | ------- |
|          | (0.92)    | (�0.33)  | (1.50)  |
| Constant | �1.470*** | 0.594*** | �1.906  |
|          | (�8.39)   | (2.65)   | (�0.52) |
| Controls | Yes       | Yes      | Yes     |
Firm and Year-Quarter FEs
|          | Yes   | Yes   | Yes   |
| -------- | ----- | ----- | ----- |
| N        | 7,014 | 7,014 | 7,014 |
| Adj. R2  | 0.693 | 0.084 | 0.083 |
Note(s): This table reports the results of the impact of the ICPR system on the timely disclosure of bad news and
regulatory risk. The regression specification is the same as eq. (1), except that we replace the dependent variable.
For the dependent variable, we use CSCORE in column (1), BADNEWS in column (2), and SANCTIONS in
column (3). CSCORE is measured using the model from Khan and Watts (2009), the larger the value of this
indicator, the higher the accounting conservatism. BADNEWS is a dummy variable that equals one if the
company discloses bad information when voluntarily choosing whether to disclose earnings forecasts, and zero
otherwise. Bad information includes large decrease, slight decrease, continued loss, and turning to loss.
SANCTIONS is the natural logarithm of the amount of administrative penalties imposed by the China Securities
Regulatory Commission (CSRC) up to the end of the quarter. TREAT is an indicator variable that equals one for
treatment firms. All variables are defined in Appendix 3. All the regressions include Firm and Year-Quarter
fixed effects. The t-statistics based on errors clustered by firm are shown in brackets. ***, **, and * denote
significance at the 1%, 5%, and 10% level, respectively
the dollar amount of penalties imposed by regulatory authorities increased by 9.6% after the
implementation of the ICPR system, significantly raising the regulatory risks faced by
companies. Overall, these results suggest that the ICPR system can reduce future stock price
crashes by improving regulator efficiency and encouraging firms to disclose bad news.
To further verify the validity of these mechanism tests, we conduct a parallel-trend analysis
corresponding to the above three models. Specifically, we estimate the dynamic effects of the
ICPR system on CSCORE, BADNEWS, and SANCTIONS by including a series of interaction
terms between the treatment indicator and event-time dummies. As reported in Table 13, Panel
B, the coefficients on the pre-treatment interaction terms are statistically insignificant across
all three models, indicating no systematic differences between treated and control firms before
the ICPR implementation. After implementation, all three outcomes show positive effects in
the policy quarter. However, CSCORE and BADNEWS are significant only in the
implementation quarter, reflecting a short-term effect, while SANCTIONS remain positive
Downloaded from http://www.emerald.com/cfri/article-pdf/doi/10.1108/CFRI-08-2025-0540/11188408/cfri-08-2025-0540en.pdf by Xiamen University user on 06 July 2026

in the immediate post-treatment quarters. These results confirm that the observed effects are China Finance
driven by the ICPR system rather than pre-existing trends. Review
International
5.2 Cross-sectional analysis of corporate governance, internal control, and auditors
To better understand the governance effect of the ICPR system on crash risk, we examine the
supplementary relationship between the ICPR system and internal corporate governance
mechanisms. Prior literature finds that effective governance can limit crash risk. Internal
control quality (Chen et al., 2017a, b) and auditor oversight (Callen and Fang, 2017; Li et al.,
2022) both play important roles in restricting bad-news hoarding. These studies imply that the
enhanced regulatory effectiveness created by the ICPR system should matter more for firms
with weak governance. When governance is strong, the marginal effect of external regulation
may be limited (Stigler and Friedland, 1962; Ye et al., 2024). When governance is weak, strict
securities regulation can be undermined through various managerial actions. To test how the
effect of the ICPR system varies across governance environments, we conduct cross-sectional
analyses based on firms’ overall governance level, internal control quality, and auditor
characteristics.
5.2.1 Overall corporate governance level. Following Cao et al. (2025), we use principal
component analysis to construct a composite measure of corporate governance. The measure
is based on six indicators: CEO-chair duality, the proportion of independent directors, board
size, institutional investor holdings, the degree of shareholder checks and balances, and the
ownership concentration among the ten largest shareholders. A higher value of this indicator
represents better corporate governance. Firms with values below the sample median are
classified as Low Corporate Governance, and those above the median are classified as High
Corporate Governance. Table 14 Panel A reports the results. In column (1), the coefficient on
TREAT 3 POST is significantly negative, while column (2) shows an insignificant coefficient.
An F-test confirms that the difference between the two coefficients is statistically significant.
5.2.2 Internal control. We measure internal control quality using internal control
deficiencies (ICDEFICIENCY), following Ashbaugh-Skaife et al. (2008). ICDEFICIENCY
equals one when a firm reports internal control deficiencies and zero otherwise. We classify
firms with deficiencies as Low Corporate Governance and those without deficiencies as High
Corporate Governance. Results are shown in Table 14 Panel B. Columns (1) and (2) display the
results for Low Corporate Governance and High Corporate Governance, respectively, using
NCSKEW
t þ1
to proxy for stock price crash risk. Column (1) shows a significant and negative
coefficient on TREAT 3 POST for the low corporate internal governance group, while column
(2) reports an insignificant coefficient on TREAT 3 POST for the high corporate internal
governance group. Columns (3) and (4) reveal similar findings using DUVOL
t þ1
as the proxy
for stock price crash risk. Specifically, the coefficients on TREAT 3 POST in columns (3) and
(4) are significant and negative. However, the absolute value of the coefficient in column (3) is
larger than that in column (4).
5.2.3 Auditor. We next examine whether the effect of the ICPR system varies with auditor
quality. Firms audited by Big Four accounting firms are classified as High Corporate
Governance, and those audited by other firms are classified as Low Corporate Governance.
Table 14 Panel C reports the findings. In the group audited by non-Big Four firms, the
coefficients on TREAT 3 POST in columns (1) and (3) are �0.106 and �0.082, respectively,
both statistically significant at the 5 and 1% levels. In contrast, the coefficients on
TREAT 3 POST in columns (2) and (4) are insignificant. These results indicate that the
monitoring effect of the ICPR system is stronger for firms with weak governance, poor internal
control, or lower-quality auditors. The evidence suggests that regulatory technology
complements internal governance mechanisms in reducing stock price crash risk.
Downloaded from http://www.emerald.com/cfri/article-pdf/doi/10.1108/CFRI-08-2025-0540/11188408/cfri-08-2025-0540en.pdf by Xiamen University user on 06 July 2026

CFRI Table 14. Corporate governance
|     | NCSKEW   |      | DUVOL   |      |
| --- | -------- | ---- | ------- | ---- |
|     | t þ1     |      | t þ1    |      |
|     | Low      | High | Low     | High |
|     | (1)      | (2)  | (3)     | (4)  |
Panel A: Corporate internal governance level
| TREAT 3 POST | �0.176***  | �0.062   | �0.116**  | �0.038 |
| ------------ | ---------- | -------- | --------- | ------ |
|              | (�2.61)    | (�1.02)  | (�2.43)   |        |
(�0.75)
| Constant                                | �4.794  | �3.196  | �6.766*  | �0.044  |
| --------------------------------------- | ------- | ------- | -------- | ------- |
|                                         | (�1.11) | (�0.75) | (�1.87)  | (�0.02) |
| Controls                                | Yes     | Yes     | Yes      | Yes     |
| Firm and Year-Quarter FEs               | Yes     | Yes     | Yes      | Yes     |
| N                                       | 3,507   | 3,503   | 2,345    | 2,347   |
| Adj. R2                                 | 0.110   | 0.133   | 0.142    | 0.206   |
| p-value for difference in coefficients  | 0.018   |         | 0.020    |         |
Panel B: Internal control deficiencies
| TREAT 3 POST | �0.202***  | �0.228  | �0.140***  |     |
| ------------ | ---------- | ------- | ---------- | --- |
�0.075**
|     | (�2.73)  | (�1.14)  | (�3.03)  |     |
| --- | -------- | -------- | -------- | --- |
(�2.15)
| Constant | �3.804  | �2.784  | �1.618  | �2.440  |
| -------- | ------- | ------- | ------- | ------- |
|          | (�1.13) | (�0.19) | (�0.87) | (�0.64) |
| Controls | Yes     | Yes     | Yes     | Yes     |
Firm and Year-Quarter FEs
|                                         | Yes   | Yes   | Yes   | Yes   |
| --------------------------------------- | ----- | ----- | ----- | ----- |
| N                                       | 3,802 | 3,212 | 3,802 | 3,212 |
| Adj. R2                                 | 0.114 | 0.128 | 0.135 | 0.140 |
| p-value for difference in coefficients  | 0.054 |       | 0.026 |       |
Panel C: Big4
| TREAT 3 POST | �0.106**  | �0.228  | �0.082***  |     |
| ------------ | --------- | ------- | ---------- | --- |
�0.063
|          | (�2.35)  | (�1.14)  | (�3.08)  | (�0.48) |
| -------- | -------- | -------- | -------- | ------- |
| Constant | �4.255   | �2.784   | �2.078   | �1.225  |
|          | (�1.46)  | (�0.19)  | (�1.21)  | (�0.14) |
| Controls | Yes      | Yes      | Yes      | Yes     |
Firm and Year-Quarter FEs
|                                        | Yes   | Yes   | Yes   | Yes   |
| -------------------------------------- | ----- | ----- | ----- | ----- |
| N                                      | 6,626 | 388   | 6,626 | 388   |
| Adj. R2                                | 0.114 | 0.263 | 0.131 | 0.239 |
| p-value for difference in coefficients | 0.000 |       | 0.004 |       |
Note(s): This table presents the results from examining the role of corporate governance in the impact of the
ICPR system on crash risk. In Panel A, we focus on internal control deficiencies. In Panel B, we focus on the
comprehensive corporate internal governance level. In Panel C, we focus on Big 4. Companies with a lower
governance level are defined as those with internal control deficiencies, a comprehensive corporate internal
governance level below the sample median, or a lack of audit by the Big 4 (Low Corporate Governance).
Conversely, companies with a higher governance level are defined as those without internal control deficiencies,
a comprehensive corporate internal governance level above the sample median, and have been audited by the
Big 4. The regression specification is the same as in eq. (1). All variables are defined in Appendix 3. All the
regressions include Firm and Year-Quarter fixed effects. The t-statistics based on errors clustered by firm are
shown in brackets. ***, **, and * denote significance at the 1%, 5%, and 10% level, respectively
6. Conclusions
This study investigates the impact of RegTech on firms’ stock price crash risk. Using a
difference-in-differences research design, we provide robust evidence that the ICPR system
adopted by SZSE in China significantly reduces the future stock price crash risk of firms under
its supervision, relative to firms listed on the SSE. Our mechanism analyses suggest that
enhanced disclosure of bad news and increased regulatory scrutiny are key channels through
which RegTech mitigates crash risk. Furthermore, we find that the ICPR system complements
existing internal and external governance mechanisms, with its effects more pronounced
among firms with weaker corporate governance.
Downloaded from http://www.emerald.com/cfri/article-pdf/doi/10.1108/CFRI-08-2025-0540/11188408/cfri-08-2025-0540en.pdf by Xiamen University user on 06 July 2026

Overall, our study adds to the collective evidence regarding the governance effect of China Finance
information transparency on managers’ unethical behavior. In addition, we contribute to the Review
emerging literature on how new modern information technologies enhance regulatory International
efficacy. As we provide some suggestive but inconclusive evidence of RegTech’s suppressive
effect on stock price crash risk, we call for future research to better theoretically understand,
causally identify, and empirically document RegTech’s impact on other unethical behaviors.
Appendix 1
Table A1. Summary of prior studies on policy shocks and crash risk
Paper Policy/shock Policy objective Main findings
DeFond Mandatory IFRS adoption Enhance financial Decreases crash risk in non-
et al. (Worldwide) reporting financial firms, particularly in
(2015), comparability poor information environments
TAR and where IFRS introduces
greater GAAP change. No
effect for financial firms
Zhang et al. Mandated eXtensible Business Reduce information Decreases expected crash risk.
(2019), Reporting Language (XBRL) processing costs Effect is stronger for firms with
JAPP adoption in 2009 (U.S.) higher financial opacity,
earnings volatility, and analyst
forecast dispersion
Ni et al. Staggered EDGAR Improve disclosure Increases crash risk. Channels
(2021), JCF Implementation (U.S.) efficiency include increased stock liquidity
and investor reliance on public
disclosures, which incentivize
bad news hoarding
Liu et al. Finance and accounting Ensure compliance Decreases crash risk.
(2024), supervision in SOEs (China) with fiscal and Mechanism: mitigates
IRFA accounting rules information asymmetry. Effect
is stronger in highly
financialized firms, those with
higher management ownership,
and weaker governance
He et al. The Market Supervision Facilitate real-time Decreases crash risk. Channels:
(2025), JCF Administration of each city monitoring and enhanced information
introduced various digital transparency environment and strengthened
technologies in a staggered external monitoring
manner (China)
Chen et al. Anti-Corruption Campaign Deter official Decreases crash risk for firms in
(2018), JCF (China) corruption prosecuted officials’
jurisdictions. Channels: reduced
political risk and bad news
hoarding
Bai et al. Executive Pay Ceiling in SOEs Mitigate the strong Increases crash risk for local
(2019), (China) social discontent about SOEs, but no significant effect
PBFJ pay inequality for central SOEs
Li et al. Auditing standard change in 2013 Make the auditor’s Decreases crash risk for firms
(2022), JCF (HK) report more adopting the expanded audit
informative and reports
relevant to users
Lu and Qiu Stock Exchange Inquiry Letters Improve disclosure Decreases crash risk, especially
(2023), JBF (China) compliance for firms with greater
concealment incentives
Downloaded from http://www.emerald.com/cfri/article-pdf/doi/10.1108/CFRI-08-2025-0540/11188408/cfri-08-2025-0540en.pdf by Xiamen University user on 06 July 2026

CFRI Appendix 2
Measurement of stock price crash risk
Building on existing studies (Hutton et al., 2009; Kim et al., 2011a, b), we employ two indicators to
capture firm-specific stock price crash risk, including negative conditional skewness of returns
  þ1 ) and the ratio of upside to downside volatility (DUVOL   þ1 ). First, we calculate the market-
| (NCSKEW t |     | t   |     |     |
| --------- | --- | --- | --- | --- |
adjusted returns for stock i using its daily returns as shown in Equation A1. We use daily returns rather
than weekly returns because using conventional weekly returns for quarterly stock price crash risk would
lead to at most 13 observations, which could significantly bias the final model estimation (Callen and
Fang, 2015; Chen et al., 2017a, b; Kong et al., 2023; Anastasiou et al., 2025). In addition, we include
lagged and lead terms of market returns in Equation A2 to account for the effects of nonsynchronous
trading.
r  ¼ β  þ β    r  þ β    r  þ β    r  þ β  ;  r  þ β    r  þ ε
i;j  0  1  ;   m;j−2  2  ;   m;j−1  3  ;   m;j  4  i  m;jþ1  5  ;   m;jþ2  ;j  (A1)
|     | i i | i   | i i |     |
| --- | --- | --- | --- | --- |
where r   ,j is the return for stock i on day j in each quarter, r   ,j is the value-weighted average return of
| the overall market on day j, and ε i |   ,j represents the portion of the stock return that cannot be explained by  | m   |     |     |
| ------------------------------------ | ---------------------------------------------------------------------------- | --- | --- | --- |
market fluctuations. We take the residuals ε  i i,j from the above model and apply a logarithmic adjustment to
obtain the market-adjusted firm-specific daily return W   5 ln(1þε  i,j ). Furthermore, we define the
i ,j
negative conditional skewness (NCSKEW) and the ratio of upside to downside volatility (DUVOL) for
stock i in quarter t as shown in Equations A2 and A3.
3P
−nðn � 1Þ2  W 3
|     | NCSKEW  ¼  | ij    |     |      |
| --- | ---------- | ----- | --- | ---- |
|     | it         | �  �3 |     | (A2) |
P
|     | ðn � 1Þðn � 2Þ  | 2   |     |     |
| --- | --------------- | --- | --- | --- |
W2
ij
where n is the number of trading days for stock i in quarter t. A higher value of NCSKEW indicates that
the stock’s returns are more skewed towards negative extremes, suggesting greater stock price crash risk.
|     |     | 0 P 1           |     |     |
| --- | --- | --------------- | --- | --- |
|     |     | ð n  � 1Þ  W  2 |     |     |
|     |     | u  i jC         |     |     |
B
|     | DUVOL   ¼ ln@ | d Pown A       |     | (A3) |
| --- | ------------- | -------------- | --- | ---- |
|     | i t           | ðn  � 1Þ   W 2 |     |      |
|     |               | d  i j         |     |      |
up
where n    (n    ) represents the number of days where daily returns of stock i exceed (below) the average
u d
return for the quarter. A higher value of DUVOL signifies a greater degree of left skewness in returns,
indicating increased stock price crash risk.
Appendix 3
Table A2. Variable definitions
| Variable Definition |     |     |     |     |
| ------------------- | --- | --- | --- | --- |
Negative skewness of firm-specific daily returns during a quarter. The larger the value of
NCSKEW
NCSKEW, the more the stock returns are skewed toward negative extremes, indicating higher
stock price crash risk
DUVOL Logarithm of the ratio of the standard deviations of firm-specific returns in down days to the
standard deviations in up days during a quarter. Firm-specific daily returns below (above) the
quarterly average are classified as down (up) days. A larger DUVOL value indicates a greater
degree of left-skewness in returns, suggesting higher stock price crash risk
CRASH_ A dummy variable equals one if a quarter experiences a stock price crash and zero otherwise.
DUM A stock price crash is defined for a quarter if at least one day during the quarter has firm-
specific returns that fall below the annual average by more than 3.2 standard deviations
(continued )
Downloaded from http://www.emerald.com/cfri/article-pdf/doi/10.1108/CFRI-08-2025-0540/11188408/cfri-08-2025-0540en.pdf by Xiamen University user on 06 July 2026

Table A2. Continued China Finance
Review
Variable Definition International
NCSKEW2 The degree of negative skewness in daily stock returns is calculated using daily returns that
exclude cash dividends and the corresponding market returns without cash dividends. A larger
NCSKEW2 value indicates that the stock returns are more skewed toward negative extremes,
suggesting higher stock price crash risk
DUVOL2 The natural logarithm of the ratio between the standard deviation of down-day returns and up-
day returns, calculated using daily returns that exclude cash dividends and the corresponding
market returns
NCSKEW_W The negative conditional skewness of firm-specific weekly returns over a quarter
DUVOL_W The log ratio of the standard deviation of down-week returns to the standard deviation of up-
week returns within a quarter, based on firm-specific weekly returns
NCSKEW3 Negative skewness of firm-specific daily returns during a quarter, calculated using daily return
series that have been adjusted for price-limit constraints
DUVOL3 Logarithm of the ratio between the standard deviation of firm-specific returns on down days
and the standard deviation of firm-specific returns on up days during a quarter, where daily
returns have been adjusted for price-limit effects before estimating firm-specific residuals
NCSKEW_Y The negative conditional skewness of firm-specific weekly returns calculated on an annual
basis
DUVOL_Y The down-to-up volatility measure of firm-specific weekly returns within a year
TREAT A dummy variable equals one if the firm is listed on the Shenzhen Stock Exchange and zero
otherwise
POST A dummy variable equals one after the ICPR system was introduced by the Shenzhen Stock
Exchange (i.e. from 2018 Q4 to 2019 Q2) and zero otherwise (i.e. from 2018 Q1 to 2018 Q3)
TREAT_SSE A dummy variable equals one if the firm is listed on the Shanghai Stock Exchange and zero
otherwise
POST_SSE A dummy variable equals one after the ICPR system was introduced by the Shanghai Stock
Exchange (i.e. from 2019 Q3 to 2020 Q1) and zero otherwise (i.e. from 2018 Q4 to 2019 Q2)
SIZE The natural logarithm of total assets at the end of the quarter
LEV The ratio of total liabilities to total assets at the end of the quarter
ROA The ratio of current net income to total assets at the end of the quarter
GROWTH The difference between current operating income and the previous quarter’s operating
income, divided by the previous quarter’s operating income
TOBINQ The ratio of the company’s total market value to total book assets at the end of the quarter
RET The average intra-quarter value of the stock’s mean (daily) abnormal returns, multiplied by
100
SIGMA The intra-quarter standard deviation of the stock’s market-adjusted (daily) returns, multiplied
by 100
DTURN The intra-quarter standard deviation of the stock’s market-adjusted daily returns, multiplied
by 100
OPAQUE The company’s information opacity is measured by its earnings quality, which is gauged using
the absolute value of the residuals from the modified Jones model
SOE A dummy variable that equals one if the firm is a state-owned enterprise, and zero otherwise
TOP10 The ownership percentage of the top ten shareholders of the company at the end of the quarter
POST(�3) A dummy variable that equals one in the first quarter of 2018 and zero otherwise
POST(�2) A dummy variable that equals one in the second quarter of 2018 and zero otherwise
POST(�1) A dummy variable that equals one in the third quarter of 2018 and zero otherwise
POST(0) A dummy variable that equals one in the fourth quarter of 2018 and zero otherwise
POST(1) A dummy variable that equals one in the first quarter of 2019 and zero otherwise
POST(2) A dummy variable that equals one in the second quarter of 2019 and zero otherwise
ILLIQ The mean-adjusted illiquidity measure developed by Amihud (2002)
TURNOVER The quarterly average of the monthly share turnover ratio
CAR Three-day cumulative market-adjusted abnormal returns around quarterly earnings
announcements
SUE Standardized unexpected earnings
CSCORE Measured using the model from Khan and Watts (2009), the larger the value of this indicator,
the higher the accounting conservatism
(continued )
Downloaded from http://www.emerald.com/cfri/article-pdf/doi/10.1108/CFRI-08-2025-0540/11188408/cfri-08-2025-0540en.pdf by Xiamen University user on 06 July 2026

CFRI Table A2. Continued
Variable Definition
BADNEWS A dummy variable that equals one if the company discloses bad information when voluntarily
choosing whether to disclose earnings forecasts, and zero otherwise. Bad information includes
large decrease, slight decrease, continued loss, and turning to loss
SANCTIONS The natural logarithm of the dollar amount of administrative penalties imposed by the China
Securities Regulatory Commission (CSRC) up to the end of the quarter
Appendix 4
Table A3. Sample selection process
N
Initial sample (2018Q1–2019Q2) 21,516
Less: Observations with fewer than 44 active trading days in a quarter (1,122)
Less: Financial and real estate industry observations (1,236)
Less: Observations under abnormal listing status (994)
Less: Observations listed in 2018 or later (398)
Less: Observations listed on the SME, ChiNext, or cross-listed (9,566)
Less: Observations without necessary data to calculate control variables (418)
Less: Non-balanced panel observations (768)
Final sample 7,014
Notes
1. The Electronic Data Gathering, Analysis, and Retrieval (EDGAR) system and eXtensible Business
Reporting Language (XBRL) are key components of regulatory technology. The introduction of the
EDGAR system has replaced the previous practice of mailing paper copies of financial statements to
the SEC, requiring firms to file their financial statements electronically via EDGAR. XBRL, on the
other hand, is an interactive electronic application system that uses a standardized format for
preparing and communicating financial information. Within this system, financial data is tagged
according to standard definitions.
2. For example, the U.S. Securities and Exchange Commission has implemented several RegTech
projects, including the Market Information Data Analytics System (MIDAS), the Consolidated Audit
Trail (CAT), and the National Exam Analytics Tool (NEAT). Similarly, financial regulators in the
UK, Australia, and Singapore have launched their own RegTech initiatives, such as the TechSprint
project, the Enhanced Investigation Analytics (EIA) system, and Apollo.
3. For detailed information on the ICPR system, please see Section 2.1.
4. The China Securities Regulatory Commission’s RegTech development plan outlines the creation of
an efficient regulatory big data platform that leverages data analysis techniques such as electronic
early warning, statistical analysis, and data mining. This platform will focus on key activities in the
capital market, enabling real-time monitoring and historical analysis to assist regulators in
conducting comprehensive analyses of market participants. It will also allow for continuous
monitoring of the overall market, helping to detect potential violations such as insider trading and
market manipulation, thus fulfilling regulatory duties and maintaining market order. The ICPR
system is one of the key regulatory big data platforms in this initiative.
5. Although firm crash risk is typically measured using annual data, the short implementation window
of the ICPR policy makes quarterly frequency better suited to our research design. The use of
quarterly data aligns the measurement period with the event window, thus improving the precision of
Downloaded from http://www.emerald.com/cfri/article-pdf/doi/10.1108/CFRI-08-2025-0540/11188408/cfri-08-2025-0540en.pdf by Xiamen University user on 06 July 2026

our identification strategy. This approach is consistent with several studies that also employ higher- China Finance
frequency data in similar settings (Callen and Fang, 2015; Chen et al., 2017a, b; Kong et al., 2023; Review
Anastasiou et al., 2025). International
6. Please see Appendix 2 for more detailed information on the calculation process of the two-stock price
crash risk measures.
7. Given the potential fixed characteristic differences between the treatment group (i.e. companies
listed on the SZSE) and the control group (i.e. companies listed on the SSE), we construct a PSM
regression in the robustness test.
8. For NCSKEW, �0.108/0.745 3 100% 5 �14.50%; For DUVOL, �0.078/0.464 3 100% 5 �16.81%.
9. For instance, POST(2) is a dummy variable that equals one if the observations are from the second
quarter after the adoption of the ICPR system (i.e. the second quarter of 2019), and zero otherwise.
Definitions for the remaining variables can be found in Appendix 3.
10. For example, the SZSE and SSE have different IPO requirements.
11. We thank an anonymous reviewer for highlighting that matching on key structural characteristics of
the two exchanges could further enhance comparability.
12. Because the calculation of crash-risk measures requires returns in the subsequent year, 2024 is the last
available period, making 2014 the appropriate starting point.
References
Abbott, L.J., Gunny, K.A. and Zhang, T.C. (2013), “When the PCAOB talks, who listens? Evidence
from stakeholder reaction to GAAP-deficient PCAOB inspection reports of small auditors”,
Auditing: A Journal of Practice and Theory, Vol. 32 No. 2, pp. 1-31, doi: 10.2308/ajpt-50374.
Amihud, Y. (2002), “Illiquidity and stock returns: cross-section and time-series effects”, Journal of
Financial Markets, Vol. 5 No. 1, pp. 31-56, doi: 10.1016/s1386-4181(01)00024-6.
An, Z., Chen, C., Naiker, V. and Wang, J. (2020), “Does media coverage deter firms from withholding
bad news? Evidence from stock price crash risk”, Journal of Corporate Finance, Vol. 64,
101664, doi: 10.1016/j.jcorpfin.2020.101664.
Anastasiou, D., Katsafados, A. and Tzomakas, C. (2025), “Banks’ stock price crash risk prediction with
textual analysis: a machine learning approach”, Annals of Operations Research, pp. 1-23, doi:
10.1007/s10479-025-06567-y.
Ashbaugh-Skaife, H., Collins, D.W., Kinney, W.R., Jr and LaFond, R. (2008), “The effect of SOX
internal control deficiencies and their remediation on accrual quality”, The Accounting Review,
Vol. 83 No. 1, pp. 217-250, doi: 10.2308/accr.2008.83.1.217.
Bai, M., Wang, R.X., Yu, C.-F. and Zheng, J.M. (2019), “Limits on executive pay and stock price crash
risk: evidence from a quasi-natural experiment”, Pacific-Basin Finance Journal, Vol. 55,
pp. 206-221, doi: 10.1016/j.pacfin.2019.04.003.
Bartov, E. and Bodnar, G.M. (1996), “Alternative accounting methods, information asymmetry and
liquidity: theory and evidence”, The Accounting Review, Vol. 71 No. 3, pp. 397-418.
Basu, S. (1997), “The conservatism principle and the asymmetric timeliness of earnings”, Journal of
Accounting and Economics, Vol. 24 No. 1, pp. 3-37, doi: 10.1016/s0165-4101(97)00014-1.
Blankespoor, E. (2019), “The impact of information processing costs on firm disclosure choice:
evidence from the XBRL mandate”, Journal of Accounting Research, Vol. 57 No. 4,
pp. 919-967, doi: 10.1111/1475-679x.12268.
Bonsall, S.B., Holzman, E.R. and Miller, B.P. (2024), “Wearing out the watchdog: the impact of SEC
case backlog on the formal investigation process”, The Accounting Review, Vol. 99 No. 1,
pp. 81-104, doi: 10.2308/tar-2020-0157.
Bozanic, Z., Dietrich, J.R. and Johnson, B.A. (2017), “SEC comment letters and firm disclosure”,
Journal of Accounting and Public Policy, Vol. 36 No. 5, pp. 337-357, doi: 10.1016/
j.jaccpubpol.2017.07.004.
Downloaded from http://www.emerald.com/cfri/article-pdf/doi/10.1108/CFRI-08-2025-0540/11188408/cfri-08-2025-0540en.pdf by Xiamen University user on 06 July 2026

CFRI Callen, J.L. and Fang, X.H. (2015), “Religion and stock price crash risk”, Journal of Financial and
Quantitative Analysis, Vol. 50 No. 8, pp. 169-195, doi: 10.1017/s0022109015000046.
Callen, J.L. and Fang, X. (2017), “Crash risk and the auditor–client relationship”, Contemporary
Accounting Research, Vol. 34 No. 3, pp. 1715-1750, doi: 10.1111/1911-3846.12311.
Callen, J.L., Fang, X., Xin, B. and Zhang, W. (2020), “Capital market consequences of audit office
size: evidence from stock price crash risk”, Auditing: A Journal of Practice and Theory, Vol. 39
No. 2, pp. 1-26, doi: 10.2308/ajpt-18-015.
Cao, S.S., Gong, G., Kim, Y., Shi, H. and Wang, A. (2025), “Site visits and corporate investment
efficiency”, Management Science, Vol. 71 No. 1, pp. 635-658.
Chang, X., Chen, Y. and Zolotoy, L. (2017), “Stock liquidity and stock price crash risk”, Journal of
Financial and Quantitative Analysis, Vol. 52 No. 4, pp. 1605-1637, doi: 10.1017/
s0022109017000473.
Chang, Y.C., Tseng, K. and Yu, T.W. (2024), “Access to financial disclosure and knowledge spillover”,
The Accounting Review, Vol. 99 No. 5, pp. 147-170, doi: 10.2308/tar-2023-0406.
Chen, C.L., Kim, J.B. and Yao, L. (2017a), “Earnings smoothing: does it exacerbate or constrain stock
price crash risk?”, Journal of Corporate Finance, Vol. 42, pp. 36-54, doi: 10.1016/
j.jcorpfin.2016.11.004.
Chen, J., Chan, K.C., Dong, W. and Zhang, F. (2017b), “Internal control and stock price crash risk:
evidence from China”, European Accounting Review, Vol. 26 No. 1, pp. 125-152, doi: 10.1080/
09638180.2015.1117008.
Chen, Y.S., Xie, Y., You, H. and Zhang, Y.A. (2018), “Does crackdown on corruption reduce stock
price crash risk? Evidence from China”, Journal of Corporate Finance, Vol. 51, pp. 125-141,
doi: 10.1016/j.jcorpfin.2018.05.005.
Chen, S., Ma, H., Wu, Q. and Zhang, H. (2023), “Common institutional ownership and stock price
crash risk”, Contemporary Accounting Research, Vol. 41 No. 1, pp. 679-711, doi: 10.1111/1911-
3846.12915.
CSRC (2021), available at: http://www.csrc.gov.cn/csrc/c100028/
cddeb91a7e5fb4d8eb81e27b69c62c4f3/content.shtml
Dambra, M., Mihov, A. and Sanz, L. (2024), “Unintended real effects of EDGAR: evidence from
corporate innovation”, The Accounting Review, Vol. 99 No. 6, pp. 75-99, doi: 10.2308/tar-
2023-0310.
DeFond, M.L., Hung, M.Y., Li, S.Q. and Li, Y.H. (2015), “Does mandatory IFRS adoption affect crash
risk?”, The Accounting Review, Vol. 90 No. 1, pp. 265-299, doi: 10.2308/accr-50859.
Dong, Y., Li, O.Z., Lin, Y. and Ni, C. (2016), “Does information-processing cost affect firm-specific
information acquisition? Evidence from XBRL adoption”, Journal of Financial and Quantitative
Analysis, Vol. 51 No. 2, pp. 435-462, doi: 10.1017/s0022109016000235.
Ege, M., Glenn, J.L. and Robinson, J.R. (2020), “Unexpected SEC resource constraints and comment
letter quality”, Contemporary Accounting Research, Vol. 37 No. 1, pp. 33-67, doi: 10.1111/1911-
3846.12505.
Fang, X., Pittman, J. and Zhao, Y. (2021), “The importance of director external social networks to stock
price crash risk”, Contemporary Accounting Research, Vol. 38 No. 2, pp. 903-941, doi: 10.1111/
1911-3846.12647.
Florou, A., Morricone, S. and Pope, P.F. (2020), “Proactive financial reporting enforcement: audit fees
and financial reporting quality effects”, The Accounting Review, Vol. 95 No. 2, pp. 167-197, doi:
10.2308/accr-52497.
Gao, M. and Huang, J. (2020), “Informing the market: the effect of modern information technologies
on information production”, Review of Financial Studies, Vol. 33 No. 4, pp. 1367-1411, doi:
10.1093/rfs/hhz100.
Gibbons, B., Iliev, P. and Kalodimos, J. (2021), “Analyst information acquisition via EDGAR”,
Management Science, Vol. 67 No. 2, pp. 769-793, doi: 10.1287/mnsc.2019.3465.
Downloaded from http://www.emerald.com/cfri/article-pdf/doi/10.1108/CFRI-08-2025-0540/11188408/cfri-08-2025-0540en.pdf by Xiamen University user on 06 July 2026

He, G.M., Li, Z.C. and Zhou, Z.Q. (2025), “Does commercial reform embracing digital technologies China Finance
mitigate stock price crash risk?”, Journal of Corporate Finance, Vol. 91, 102741, doi: 10.1016/ Review
j.jcorpfin.2025.102741. International
Hope, O. and Lu, H.R. (2020), “Economic consequences of corporate governance disclosure: evidence
from the 2006 SEC regulation on related-party transactions”, The Accounting Review, Vol. 95
No. 4, pp. 263-290, doi: 10.2308/accr-52608.
Hsu, C., Wang, R. and Whipple, B.C. (2022), “Non-GAAP earnings and stock price crash risk”,
Journal of Accounting and Economics, Vol. 73 Nos 2-3, 101473, doi: 10.1016/
j.jacceco.2021.101473.
Hutton, A.P., Marcus, A.J. and Tehranian, H. (2009), “Opaque financial reports, R2 , and crash risk”,
Journal of Financial Economics, Vol. 94 No. 1, pp. 67-86, doi: 10.1016/j.jfineco.2008.10.003.
Jin, L. and Myer, S.C. (2006), “R2 around the world: new theory and new tests”, Journal of Financial
Economics, Vol. 79 No. 2, pp. 257-292, doi: 10.1016/j.jfineco.2004.11.003.
Johnston, R. and Petacchi, R. (2017), “Regulatory oversight of financial reporting: securities and
exchange commission comment letters”, Contemporary Accounting Research, Vol. 34 No. 2,
pp. 1128-1155, doi: 10.1111/1911-3846.12297.
Ke, B. and Zhang, X. (2021), “Does public enforcement work in weak investor protection countries?
Evidence from China”, Contemporary Accounting Research, Vol. 38 No. 2, pp. 1231-1273, doi:
10.1111/1911-3846.12652.
Khan, M. and Watts, R.L. (2009), “Estimation and empirical properties of a firm-year measure of
accounting conservatism”, Journal of Accounting and Economics, Vol. 48 Nos 2-3, pp. 132-150,
doi: 10.1016/j.jacceco.2009.08.002.
Kim, J.B. and Zhang, L. (2016), “Accounting conservatism and stock price crash risk: firm-level
evidence”, Contemporary Accounting Research, Vol. 33 No. 1, pp. 412-441, doi: 10.1111/1911-
3846.12112.
Kim, J.B., Li, Y. and Zhang, L. (2011a), “Corporate tax avoidance and stock price crash risk: firm-level
analysis”, Journal of Financial Economics, Vol. 100 No. 3, pp. 639-662, doi: 10.1016/
j.jfineco.2010.07.007.
Kim, J.B., Li, Y. and Zhang, L. (2011b), “CFOs versus CEOs: equity incentives and crashes”, Journal
of Financial Economics, Vol. 101 No. 3, pp. 713-730, doi: 10.1016/j.jfineco.2011.03.013.
Kim, C., Wang, K. and Zhang, L. (2019a), “Readability of 10-K reports and stock price crash risk”,
Contemporary Accounting Research, Vol. 36 No. 2, pp. 1184-1216, doi: 10.1111/1911-
3846.12452.
Kim, J.B., Kim, J.W. and Lim, J.H. (2019b), “Does XBRL adoption constrain earnings management?
Early evidence from mandated US filers”, Contemporary Accounting Research, Vol. 36 No. 4,
pp. 2610-2634, doi: 10.1111/1911-3846.12493.
Kong, X.W., Jin, Y.F., Liu, L.H. and Xu, J.L. (2023), “Firms’ exposures on COVID-19 and stock price
crash risk: evidence from China”, Finance Research Letters, Vol. 52, 103562, doi: 10.1016/
j.frl.2022.103562.
Kothari, S.P., Shu, S. and Wysocki, P. (2009), “Do managers withhold bad news”, Journal of
Accounting Research, Vol. 47 No. 1, pp. 241-276, doi: 10.1111/j.1475-679x.2008.00318.x.
Kubic, M. and Toynbee, S. (2023), “Regulator continuity and decision-making quality: evidence from
SEC comment letters”, The Accounting Review, Vol. 98 No. 1, pp. 365-398, doi: 10.2308/tar-
2021-0432.
Lai, S., Lin, C. and Ma, X. (2024), “RegTech adoption and the cost of capital”, Management Science,
Vol. 70 No. 1, pp. 309-331, doi: 10.1287/mnsc.2022.4660.
Lamoreaux, P.T., Mowchan, M. and Zhang, W. (2023), “Does public company accounting oversight
board regulatory enforcement deter low-quality audits?”, The Accounting Review, Vol. 98 No. 3,
pp. 335-366, doi: 10.2308/tar-2020-0658.
Downloaded from http://www.emerald.com/cfri/article-pdf/doi/10.1108/CFRI-08-2025-0540/11188408/cfri-08-2025-0540en.pdf by Xiamen University user on 06 July 2026

CFRI Li, D., Xing, L. and Zhao, Y. (2022), “Does extended auditor disclosure deter managerial bad-news
hoarding? Evidence from crash risk”, Journal of Corporate Finance, Vol. 76, 102256, doi:
10.1016/j.jcorpfin.2022.102256.
Liu, Y.R. (2023), “Judicial independence and crash risk: evidence from a natural experiment in China”,
Journal of Corporate Finance, Vol. 83, 102490, doi: 10.1016/j.jcorpfin.2023.102490.
Liu, G.Q., Xie, Z.Q., Liu, X.W. and Zhang, S.Y. (2024), “How does finance and accounting supervision
affect stock price crash risk?”, International Review of Financial Analysis, Vol. 96, 103672, doi:
10.1016/j.irfa.2024.103672.
Lu, J. and Qiu, Y.H. (2023), “Does non-punitive regulation diminish stock price crash risk?”, Journal
of Banking and Finance, Vol. 148, 106731, doi: 10.1016/j.jbankfin.2022.106731.
Nadeem, M. (2022), “Board gender diversity and managerial obfuscation: evidence from the
readability of narrative disclosure in 10-K reports”, Journal of Business Ethics, Vol. 179 No. 1,
pp. 153-177, doi: 10.1007/s10551-021-04830-3.
Ni, X., Wang, Y. and Yin, D. (2021), “Does modern information technology attenuate managerial
information hoarding? Evidence from the Edgar implementation”, Journal of Corporate
Finance, Vol. 71, 102100, doi: 10.1016/j.jcorpfin.2021.102100.
Robin, A.J. and Zhang, H. (2015), “Do industry-specialist auditors influence stock price crash risk?”,
Auditing: A Journal of Practice and Theory, Vol. 34 No. 3, pp. 47-79, doi: 10.2308/ajpt-50950.
Roychowdhury, S. and Srinivasan, S. (2019), “The role of gatekeepers in capital markets”, Journal of
Accounting Research, Vol. 57 No. 2, pp. 295-322, doi: 10.1111/1475-679x.12266.
Roychowdhury, S., Shroff, N. and Verdi, R.S. (2019), “The effects of financial reporting and disclosure
on corporate investment: a review”, Journal of Accounting and Economics, Vol. 68 Nos 2-3,
101246, doi: 10.1016/j.jacceco.2019.101246.
Skinner, D.J. (1994), “Why firms voluntarily disclose bad news”, Journal of Accounting Research,
Vol. 32 No. 1, pp. 38-60, doi: 10.2307/2491386.
Stigler, G.J. and Friedland, C. (1962), “What can regulators regulate? The case of electricity”, Journal
of Law and Economics, Vol. 5, pp. 1-16, doi: 10.1086/466579.
Xu, Y.X., Xuan, Y.H. and Zhen, G.P. (2021), “Internet searching and stock price crash risk: evidence
from a quasi-natural experiment”, Journal of Financial Economics, Vol. 141 No. 1, pp. 255-275,
doi: 10.1016/j.jfineco.2021.03.003.
Ye, P., Zeng, Q. and Zhang, C. (2024), “Sell-by-plan mandate and opportunistic insider selling:
evidence from China”, Journal of Accounting and Economics, Vol. 79 Nos 2-3, 101757, doi:
10.1016/j.jacceco.2024.101757.
Zhang, Y.Y., Guan, Y.Y. and Kim, J.-B. (2019), “XBRL adoption and expected crash risk”, Journal of
Accounting and Public Policy, Vol. 38 No. 1, pp. 31-52, doi: 10.1016/j.jaccpubpol.2019.01.003.
Zhou, J., Li, W., Yan, Z. and Lyu, H. (2021), “Controlling shareholder share pledging and stock price
crash risk: evidence from China”, International Review of Financial Analysis, Vol. 77, 101839,
doi: 10.1016/j.irfa.2021.101839.
Corresponding author
Kam C. Chan can be contacted at: johnny.chan@wku.edu
For instructions on how to order reprints of this article, please visit our website:
www.emeraldgrouppublishing.com/licensing/reprints.htm
Or contact us for further details: permissions@emeraldinsight.com
Downloaded from http://www.emerald.com/cfri/article-pdf/doi/10.1108/CFRI-08-2025-0540/11188408/cfri-08-2025-0540en.pdf by Xiamen University user on 06 July 2026