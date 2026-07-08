Finance Research Letters 78 (2025) 107198
Contents lists available at ScienceDirect
Finance Research Letters
journal homepage: www.elsevier.com/locate/frl
RegTech and regulators’ error detection activities: Evidence
from China
Changyuan Xiaa, Yingzi Yeb, Haizong Yub,*
aInstitute of Chinese Financial Studies, Southwestern University of Finance and Economics, Chengdu 611130, PR China
bSchool of Accounting, Southwestern University of Finance and Economics, Chengdu 611130, PR China
A R T I C L E I N F O A B S T R A C T
Keywords: Focusing on the adoption of regulatory technology (RegTech) by Shenzhen Stock Exchange, this
RegTech study examined how it enhances the accuracy of the regulatory oversight process and found a
Error detection significant reduction in Type I (false positive) and Type II (false negative) errors. Furthermore,
Type I error
improved information accessibility and reduced resource constraints facilitate these improve-
Type II error
ments. These findings provide new insights into the role of digital technology in regulatory
Supervisory efficiency
oversight and offer broad implications for supervisory practices in financial markets.
1. Introduction
Effective financial regulation oversight and enforcement ensures capital markets’ stability (Granja and Leuz, 2024; Johnston and
Petacchi, 2017; Jiang and Wu, 2025; Roychowdhury and Srinivasan, 2019; Qin et al., 2023). However, dealing with substantial
volumes of data generated every day remains significantly challenging for regulatory authorities (Bonsall et al., 2024; Ege et al., 2020;
Kubic and Toynbee, 2023), increasingly necessitating the adoption of artificial intelligence-based tools.1Collectively known as reg-
ulatory technology (RegTech), these tools utilize machine learning, data mining, and text analysis to enhance regulatory efficiency.
Despite its rapid adoption, empirical research on RegTech remains limited, primarily due to the lack of publicly available details on its
implementation. This study aims to fill this gap by examining the introduction of RegTech by Shenzhen Stock Exchange (SZSE) in
China.
On August 31, 2018, the China Securities Regulatory Commission (CSRC) introduced the Overall Plan for the Construction of Reg-
ulatory Technology, marking a significant shift toward modernizing regulatory oversight. The SZSE and the Shanghai Stock Exchange
(SSE) launched their Intelligent Company Profile Regulatory Systems (ICPR) in October 2018 and September 2019, respectively,
advancing digital integration within Chinese capital markets. The ICPR system has three core functions. (1) It consolidates a
comprehensive database that integrates information on business operations, equity relationships, restructuring activities, and refi-
nancing. (2) Based on accumulated regulatory experience, it utilizes 441 indicators and 630 rules to identify anomalies and alert
regulators against potential risks. (3) It leverages big data technology to enhance data visualization, enabling regulators to analyze
trends across different periods, industries, and firms through interactive charts and timelines. Hence, China provides an ideal setting
for studying the impact of RegTech.
* Corresponding author.
E-mail address: yuhz@swufe.edu.cn(H. Yu).
1 For example, the SEC promotes RegTech projects such as the Market Information Data Analysis System, the Consolidated Audit Tracking System,
and the National Exam Analytics Tool. Similarly, regulators in the UK and Singapore have launched projects such as TechSprint and Apollo.
https://doi.org/10.1016/j.frl.2025.107198
Received 31 October 2024; Received in revised form 11 March 2025; Accepted 11 March 2025
Available online 12 March 2025
1544-6123/© 2025 Elsevier Inc. All rights are reserved, including those for text and data mining, AI training, and similar technologies.

C. Xia et al. F i n a n c e R e s e a r c h L e t t e r s 78 (2025) 107198
Table 1
Sample selection procedure.
Sample1(Type I error Sample2 (Type II error
test) test)
Initial sample (2017–2018) 7037 7037
Less: financial and real estate firms (418) (418)
Less: special treatment firms (146) (146)
Less: firms listed after 2017 (949) (949)
Less: firms with a debt-to-asset ratio exceeding 100 % (14) (14)
Less: firms that did not receive annual report comment letters (4905) ​
Less: firms not found to have committed information disclosure violations within the following three ​ (5067)
years
Final sample 605 443
Note: This table provides the sample selection process, where the numbers in parentheses indicate the quantity of firm-year observations to be
removed at each step.
RegTech enhances regulatory effectiveness by optimizing resource allocation, reducing misjudgments in oversight, and lowering
information processing costs, allowing regulators to focus on previously undetected risks. Hence, the ICPR is expected to enhance
regulatory accuracy by mitigating both false positives and false negatives.
This study makes several contributions. (1) Prior studies have indicated that RegTech facilitates information dissemination and
influences market participants’ decisions (Bird et al., 2021; Charoenwong et al., 2024; Gao and Huang, 2020), predominantly focusing
on investors and corporate managers and overlooking its direct effects on regulators. Focusing on RegTech’s economic impact, this
study fills these gaps. (2) Prior studies have focused on regulatory oversight’s determinants, including human capital allocation (Kubic,
2021), regulator continuity (Kubic and Toynbee, 2023), resource constraints (Ege et al., 2020), financial statement comparability
(Nam and Thompson, 2023), and fintech advancements (Chen et al., 2024), while this study provides new empirical evidence on how
RegTech improves regulatory efficiency.
The rest of this paper is structured as follows. Section 2presents research design, sample selection, and descriptive statistics. Section
3discusses empirical results. Section 4presents additional analyses, and Section 5concludes the paper.
2. Research design
2.1. Data and sample selection
To evaluate the impact of ICPR system—implemented in October 2018 and September 2019 by the SZSE and the SSE, respecti-
vely—on regulatory effectiveness, this study employed a short window difference-in-differences (DID) approach to analyze and
compare data of SZSE-listed firms (treatment group) with SSE-listed firms2(control group) spanning 2017–2018 for mitigating po-
tential confounding effects.
The initial sample included data spanning 2017–2018 to compare A-share-listed companies in Shanghai and Shenzhen stock
markets. Firms in the financial and real estate sectors, those under special treatment, those listed after 2017, those with a debt-to-asset
ratio exceeding 100 %, and those without comment letters (for the Type I error test3) or disclosure violations4in the preceding 3 years
(for the Type II error test) were excluded. Table 1presents the sample selection process. Violation data were sourced from penalty
announcements published by the CSRC, SSE, and SZSE, while the corporate governance and financial data were obtained from the
China Stock Market & Accounting Research Database and Chinese Research Data Services Platform. All continuous variables were
winsorized at the 1 % and 99 % levels.
2 To address concerns about anticipation effects, we tested whether SSE-listed firms altered their disclosure violations before and after the ICPR
system’s implementation on the SZSE. The results (difference =0.054, t-value =0.9589) showed no significant changes. Combined with the in-
dependent oversight of the SSE and SZSE and the short window DID approach; this finding supports the validity of using SSE firms as a control
group.
3 Following prior studies (Chou et al., 2021; DeFond et al., 2018), Type I error occurs when regulators mistakenly issue comment letters to firms
that have not committed information disclosure violations. Thus, the sample includes all firms that received comment letters. Conversely, Type II
error arises when the regulators fail to question companies that have violated information disclosure regulations, making the sample consist of all
companies that have committed such violations.
4 According to the “Regulations on Information Disclosure of Listed Firms” (China Securities Regulatory Commission Order No. 182, March 2021),
the primary purpose of comment letters is to enhance the quality of corporate information disclosure. Therefore, assessing disclosure violations
provides a direct measure of their effectiveness.
2

C. Xia et al.                                                                                                                                                                          F i n  a  n  c e    R  e s  e a  r c  h   L  e  t t e r s   78 (2025) 107198
Table 2
Summary statistics.
Panel A: Descriptive statistical results
| Variable      | N   |     | Mean   | SD    | Min    | P50    | Max    |
| ------------- | --- | --- | ------ | ----- | ------ | ------ | ------ |
| Type I Error  | 605 |     | 0.884  | 0.320 | 0.000  | 1.000  | 1.000  |
| Type II Error | 443 |     | 0.842  | 0.365 | 0.000  | 1.000  | 1.000  |
| Treat         | 978 |     | 0.722  | 0.448 | 0.000  | 1.000  | 1.000  |
| Post          | 978 |     | 0.552  | 0.498 | 0.000  | 1.000  | 1.000  |
| Size          | 978 |     | 22.132 | 1.141 | 19.918 | 22.092 | 25.569 |
| Lev           | 978 |     | 0.454  | 0.216 | 0.058  | 0.447  | 0.867  |
| Liq           | 978 |     | 2.188  | 2.215 | 0.296  | 1.455  | 14.299 |
| Loss          | 978 |     | 0.185  | 0.389 | 0.000  | 0.000  | 1.000  |
(cid:0)
| ROA     | 978 |     | 0.018  | 0.053 | 0.129         | 0.018  | 0.184  |
| ------- | --- | --- | ------ | ----- | ------------- | ------ | ------ |
| Complex | 978 |     | 0.638  | 0.506 | 0.020         | 0.490  | 2.301  |
| Growth  | 978 |     | 0.318  | 0.769 | (cid:0) 0.494 | 0.137  | 4.024  |
| Indep   | 978 |     | 0.376  | 0.051 | 0.333         | 0.364  | 0.571  |
| Board   | 978 |     | 2.220  | 0.173 | 1.792         | 2.303  | 2.773  |
| SOE     | 978 |     | 0.280  | 0.449 | 0.000         | 0.000  | 1.000  |
| Top1    | 978 |     | 0.301  | 0.137 | 0.084         | 0.280  | 0.728  |
| Inshold | 978 |     | 0.405  | 0.224 | 0.004         | 0.409  | 0.901  |
| Big10   | 978 |     | 0.555  | 0.497 | 0.000         | 1.000  | 1.000  |
| GDP_per | 978 |     | 11.134 | 0.408 | 10.241        | 11.212 | 11.832 |
(cid:0)
| GDP_growth | 978 |     | 7.936 | 8.631 | 25.600 | 9.890 | 20.500 |
| ---------- | --- | --- | ----- | ----- | ------ | ----- | ------ |
Panel B: Distribution of Type I and Type II errors1
|                     |     |     |     | Violation: Yes |     | Violation: No | Total |
| ------------------- | --- | --- | --- | -------------- | --- | ------------- | ----- |
| Comment letter: Yes |     |     |     | 70             |     | 535 [a]       | 605   |
| Comment letter: No  |     |     |     | 373 [b]        |     | -             | ​     |
| Total               |     |     |     | 443            |     | ​             | ​     |
Panel C: Sample distribution of the treatment and the control group before and after ICPR implementation
|               |     |     |        | Type I Error | Type II Error |     |     |
| ------------- | --- | --- | ------ | ------------ | ------------- | --- | --- |
| Control group |     |     | Post=0 | 90 (90.91%)  | 38 (80.85%)   |     |     |
Post=1
|                 |     |     |        | 96 (97.96%)  | 37 (94.87%)  |     |     |
| --------------- | --- | --- | ------ | ------------ | ------------ | --- | --- |
| Treatment group |     |     | Post=0 | 144 (91.14%) | 143 (91.08%) |     |     |
|                 |     |     | Post=1 | 205 (82.00%) | 155 (77.50%) |     |     |
| Total           |     |     |        | 535          | 373          |     |     |
Note: This table presents summary statistics for the main variables in our analysis. Variable definitions are provided in Appendix A.
1 [a] The company received a comment letter that year, but no information disclosure violations. This is a Type I error (false positive); [b] No
comment letter was received that year, but the company was found to have information disclosure violations, which is a Type II error (false negative).
2.2. Empirical model
To examine whether RegTech implementation improves regulatory accuracy, we estimated the following regression model.5
∑
| Error =β | +β 1Post ×Treat + | β jControls +γ | +δ +η | +ε  |     |     | (1) |
| -------- | ----------------- | -------------- | ----- | --- | --- | --- | --- |
0  d  t  k  i,t
where i, d, t, and k represent firm, industry, year, and stock exchange, respectively. The dependent variable, Error, represents Type I or
Type II Errors. Following Chou et al. (2021)and DeFond et al. (2018), we measured regulatory accuracy using error rates. In particular,
Type I Error =1 for a firm with a comment letter but no information disclosure violations during period under review, and zero
otherwise. Type II Error =1 for a firm with information disclosure violations6but no a comment letter in the previous three years, and
zero otherwise. Moreover, Treat = 1 for SZSE-listed firms, and zero otherwise. Post = 1 for years following the ICPR system’s
implementation, and zero otherwise. Controls refer to a series of control variables.7Appendix A defines all variables.
5 The linear probability model was preferred over a logit model due to its ability to better accommodate multidimensional fixed effects. In the
baseline specification, firm fixed effects were excluded to prevent the elimination of single-observation samples, which would have reduced the
sample size to 208, potentially compromising representativeness. However, subsequent robustness tests incorporated firm fixed effects for
validation.
6 According to the CSRC, information disclosure violations encompass various infractions, including fictitious profits, fictitious assets, false re-
cords, delayed disclosure, major omissions, and false disclosure.
7
Following prior research, we included firm characteristics related to supervision outcomes (Cassell et al., 2013; Kubic, 2021). We also controlled
for corporate governance factors (Cassell et al., 2013; Heese et al., 2017) considering the effects of monitoring and accountability mechanisms.
Furthermore, we controlled for auditor quality (Correia, 2014) and regional economic conditions (Kedia and Rajgopal, 2011) to capture external
factors influencing regulatory scrutiny.
3

C. Xia et al.                                                                                                                                                                          F i n  a  n  c e    R  e s  e a  r c  h   L  e  t t e r s   78 (2025) 107198
Table 3
Baseline regression results.
|     | Type I Error |     | Type II Error |     |
| --- | ------------ | --- | ------------- | --- |
|     | (1)          | (2) | (3)           | (4) |
Treat ×Post (cid:0) 0.110*** (cid:0) 0.162*** (cid:0) 0.122*** (cid:0) 0.266***
|                             | ((cid:0) | ((cid:0)        | ((cid:0) | ((cid:0)        |
| --------------------------- | -------- | --------------- | -------- | --------------- |
|                             | 4.002)   | 3.138)          | 3.565)   | 3.047)          |
| Size                        | ​        | (cid:0) 0.001   | ​        | 0.005           |
|                             | ​        | ((cid:0) 0.088) | ​        | (0.287)         |
|                             | ​        |                 | ​        | (cid:0)         |
| Lev                         |          | 0.000           |          | 0.065           |
|                             | ​        | (0.004)         | ​        | ((cid:0) 0.480) |
| Liq                         | ​        | 0.013**         | ​        | 0.005           |
|                             | ​        | (2.258)         | ​        | (0.536)         |
|                             | ​        | (cid:0)         | ​        | (cid:0)         |
| Loss                        |          | 0.046           |          | 0.250***        |
|                             | ​        | ((cid:0) 0.965) | ​        | ((cid:0) 3.020) |
| ROA                         | ​        | (cid:0) 0.117   | ​        | 0.762           |
|                             | ​        | ((cid:0)        | ​        |                 |
|                             |          | 0.326)          |          | (1.458)         |
| Complex                     | ​        | 0.009           | ​        | (cid:0) 0.066   |
|                             | ​        | (0.299)         | ​        | ((cid:0) 1.546) |
| Growth                      | ​        | 0.010           | ​        | (cid:0) 0.017   |
|                             | ​        |                 | ​        | ((cid:0)        |
|                             |          | (0.599)         |          | 0.572)          |
| Indep                       | ​        | 0.384           | ​        | 0.285           |
|                             | ​        | (1.321)         | ​        | (0.758)         |
|                             | ​        |                 | ​        |                 |
| Board                       |          | 0.009           |          | 0.139           |
|                             | ​        | (0.095)         | ​        | (1.109)         |
| SOE                         | ​        | 0.028           | ​        | 0.053           |
|                             | ​        | (0.838)         | ​        | (1.172)         |
|                             | ​        | (cid:0)         | ​        | (cid:0)         |
| Top1                        |          | 0.187           |          | 0.058           |
|                             | ​        | ((cid:0) 1.483) | ​        | ((cid:0) 0.375) |
| Inshold                     | ​        | 0.079           | ​        | (cid:0) 0.098   |
|                             | ​        |                 | ​        | ((cid:0)        |
|                             |          | (0.947)         |          | 1.119)          |
| Big10                       | ​        | 0.051*          | ​        | 0.071**         |
|                             | ​        | (1.843)         | ​        | (1.997)         |
| GDP_per                     | ​        | 0.007           | ​        | (cid:0) 0.029   |
|                             | ​        |                 | ​        | ((cid:0)        |
|                             |          | (0.180)         |          | 0.555)          |
| GDP_growth                  | ​        | (cid:0) 0.000   | ​        | 0.001           |
|                             | ​        | ((cid:0) 0.173) | ​        | (0.571)         |
| Constant                    | 0.930*** | 0.706           | 0.897*** | 0.815           |
|                             | (68.843) | (1.388)         | (46.386) | (1.022)         |
| Industry, Year, Exchange FE | No       | Yes             | No       | Yes             |
| Adj. R2                     | 0.027    | 0.030           | 0.026    | 0.165           |
| N                           | 605      | 605             | 443      | 443             |
Note: The t-statistics reported in parentheses are based on standard errors clustered at the firm level. Type I Error =1 if a company received a comment
letter but no information disclosure violations related to the period under review within the following 3 years, and zero otherwise. Type II Error =1 if a
company had information disclosure violations but no comment letter related to the period under review within the preceding 3 years, and zero
otherwise. Post =1 if the ICPR system was online that year, and zero otherwise. Treat =1 if the company was listed on the SZSE, and zero otherwise.
Other variable definitions are provided in Appendix A. Coefficients marked with *, **, and *** are significant at 10 %, 5 %, and 1 %, respectively.
2.3. Summary statistics
Panel A of Table 2shows the descriptive statistics of the main variables.8The mean value of Post is 0.552, indicating a balanced
distribution of pre and post policy periods; average Treat is 0.722, suggesting that 72.2 % of firm-year observations are subject to the
digital system. Panel C summarizes the changes in error rates before and after policy implementation. The rate of Type I and Type II
errors in the treatment and control groups decreased from 91.14 % to 82 % and from 91.08 % to 77.5 %, respectively, after ICPR
system’s introduction, suggesting that RegTech enhances regulatory efficiency.
3. Empirical results
3.1. Baseline regressions
Table 3reports the basic regression results. Columns (1) and (3) and Columns (2) and (4) report the estimates without and with the
control variables, respectively. As expected, the negative coefficient of Treat ×Post (β =(cid:0) 0.162, t-value =(cid:0)
|     |     | 1   | 3.138) indicates that  |     |
| --- | --- | --- | ---------------------- | --- |
RegTech’s adoption significantly reduced Type I errors. Economically, this corresponds to an 18.33 % reduction (0.162/0.884) in Type
8 The total number of observations for the explanatory and control variables is 978 (605 +443 (cid:0)
70), where the 70 observations represent firms
that committed violations and received regulatory scrutiny.
4

C. Xia et al.                                                                                                                                                                          F i n  a  n  c e    R  e s  e a  r c  h   L  e  t t e r s   78 (2025) 107198
Table 4
Mechanism analyses.
PanelA: RegTech, resource constraints, and Type I error
Type I Error
|                             | High regulatory resource constraints |     | Low regulatory resource constraints |
| --------------------------- | ------------------------------------ | --- | ----------------------------------- |
|                             | (1)                                  |     | (2)                                 |
| Treat ×Post                 | (cid:0) 0.272***                     |     | (cid:0) 0.093*                      |
|                             | ((cid:0) 2.648)                      |     | ((cid:0) 1.667)                     |
| Constant                    | 0.889                                |     | 0.651                               |
|                             | (0.742)                              |     | (1.350)                             |
| Controls                    | Yes                                  |     | Yes                                 |
| Industry, Year, Exchange FE | Yes                                  |     | Yes                                 |
| Adj. R2                     | (cid:0)                              |     |                                     |
|                             | 0.010                                |     | 0.083                               |
| N                           | 274                                  |     | 331                                 |
| Intergroup difference       | p-value=0.0760                       |     |                                     |
Panel B: RegTech, information accessibility, and Type II error
Type II Error
Low transparency High transparency
(1) (2)
| Treat ×Post |     | (cid:0) 0.420***  | (cid:0) 0.075  |
| ----------- | --- | ----------------- | -------------- |
((cid:0) 2.699) ((cid:0) 0.555)
(cid:0)
| Constant |     | 1.291  | 1.823  |
| -------- | --- | ------ | ------ |
((cid:0) 1.024) (1.388)
| Controls                    |     | Yes | Yes |
| --------------------------- | --- | --- | --- |
| Industry, Year, Exchange FE |     | Yes | Yes |
Adj. R2
0.100 0.190
| N                     |     | 202            | 241 |
| --------------------- | --- | -------------- | --- |
| Intergroup difference |     | p-value=0.0500 |     |
Note: The t-statistics reported in parentheses are based on standard errors clustered at the firm level. Type I Error =1 if a company had a comment
letter but no information disclosure violations related to the period under review within the following 3 years, and zero otherwise. Type II Error =1 if
a company had information disclosure violations but no comment letter related to the period under review within the preceding 3 years, and zero
otherwise. Post =1 if the ICPR system was online in that year, and zero otherwise. Treat =1 if the company was listed on the SZSE, and zero
otherwise. Other variable definitions are provided in Appendix A. The empirical P-value tests whether a significant difference exists in the coefficient
of Treat ×Post between the two sample groups. It is calculated using Fisher’s Permutation Test with 500 repetitions, based on the Bootstrap
resampling method. Coefficients marked with *, **, and *** are significant at 10 %, 5 %, and 1 %, respectively.
I errors. Similarly, in Column (4), the coefficient of Treat ×Post is (cid:0)
0.266, which is statistically significant at the 1 % level, suggesting
that implementing the ICPR system enhances regulatory accuracy by improving violation detection and reducing misjudgments.
3.2. Underlying mechanism
RegTech’s mechanisms enhance regulatory accuracy by (1) alleviating regulatory burdens through data storage, analysis, and
automatic labeling, thus allowing for efficient resource allocation and reduced Type I errors, and (2) strengthening regulators’ ability
to detect corporate violations through lowering information processing costs and improving access to complex data.
Fluctuating regulatory workloads, especially during firm disclosure schedules such as annual report reviews, require extensive
resources due to their complexity (Gunny and Hermis, 2020). In China, listed companies must submit annual reports by April 30 of the
following year, and surging in filings near the deadline poses significant resource constraints on regulators. To examine this effect, the
daily number of firms submitting annual reports was calculated. Observations were classified into high- and low-resource-constraint
groups, depending on whether daily disclosures exceeded or fell below the median. Panel A of Table 4shows a pronounced effect in the
high-resource-constraint group, where the coefficient on Treat × Post is (cid:0) 0.272 (p-value <
0.01), being less pronounced in the
low-regulatory-constraint group. These findings suggest that RegTech alleviates resource limitations during peak periods, thereby
reducing regulatory errors.
Corporate transparency impacts firm-specific information accessibility to external parties (Bushman et al., 2004). Lower trans-
parency restricts public access to corporate data, making regulatory oversight more challenging. Following Naveen (2006), this study
used the Herfindahl index as a proxy for organizational complexity. The sample was divided based on the industry-year median
transparency levels and re-estimated Eq. (1)for each group. Panel B of Table 4shows a significantly negative coefficient of Treat ×Post
at the 1 % level for firms with lower transparency, indicating that RegTech reduces information processing costs and enhances su-
pervisory efficiency.
5

C. Xia et al.                                                                                                                                                                          F i n  a  n  c e    R  e s  e a  r c  h   L  e  t t e r s   78 (2025) 107198
Table 5
Parallel trend results.
|              | Type I Error | Type II Error  |
| ------------ | ------------ | -------------- |
|              | (1)          | (2)            |
| Treat ×Y2016 | 0.006        | (cid:0) 0.077  |
((cid:0)
|                             | (0.086)           | 0.716)            |
| --------------------------- | ----------------- | ----------------- |
| Treat ×Y2018                | (cid:0) 0.163***  | (cid:0) 0.253***  |
|                             | ((cid:0) 3.170)   | ((cid:0) 2.855)   |
| Constant                    | 0.686             | 0.738             |
|                             | (1.492)           | (1.026)           |
| Controls                    | Yes               | Yes               |
| Industry, Year, Exchange FE | Yes               | Yes               |
Adj. R2
|     | 0.030 | 0.170 |
| --- | ----- | ----- |
| N   | 806   | 583   |
Note: The t-statistics reported in parentheses are based on standard errors clustered at the firm level.
Type I Error =1 if a company had received a comment letter but no information disclosure violations
related to the period under review within the following 3 years, and zero otherwise. Type II Error =1 if a
company had committed information disclosure violations but no comment letter related to the period
under review within the preceding 3 years, and zero otherwise. Treat =1 if the company was listed on
the SZSE, and zero otherwise. Y2016 =1 if the observation was made in 2016, and zero otherwise.
Y2018 =1 if the observation fell in 2018, and zero otherwise. Other variable definitions are provided in
Appendix A. Coefficients marked with *, **, and *** are significant at 10 %, 5 %, and 1 %, respectively.
Fig. 1. Placebo test results.
Note: This figure presents the distribution of the estimated coefficients obtained from performing regressions using Eq. (1). The process was repeated
500 times using Monte Carlo simulation to obtain the kernel density distribution of the estimated coefficients. The dependent variable of the left
figure is Type I Error and that of the right figure is Type II Error.
3.3. Robustness tests
3.3.1. Parallel trend test
The validity of the DID approach relies on the parallel trend assumption. Both the SZSE and SSE began publicly disclosing comment
letters in 2015 and 2016, respectively. Due to data limitations, the study focused only on 2016–2018. In particular, Post was replaced
with year-specific variables (Y2016, Y2017, Y2018), with 2017 as the baseline year. Table 5shows statistically insignificant coefficient
of Treat ×Y2016, supporting the parallel trend assumption.
3.3.2. Placebo test
To validate the results, a placebo test was conducted by randomly assigning ICPR system implementation dates and repeating the
analysis 500 times. Fig. 1shows that, under random assignment, the estimated impact of RegTech on regulatory errors is approxi-
mately 0, validating the previous findings.
3.3.3. Endogeneity test
To address potential endogeneity concerns, the study applied the propensity score matching (PSM) approach, using covariates of
Eq. (1)and included firm fixed effects to control for unobservable firm-specific factors.
6

C. Xia et al.                                                                                                                                                                          F i n  a  n  c e    R  e s  e a  r c  h   L  e  t t e r s   78 (2025) 107198
Table 6
Endogeneity tests.
Panel A: PSM test
|     | 1:1 nearest neighbor matching |               | radius matching |               |
| --- | ----------------------------- | ------------- | --------------- | ------------- |
|     | Type I Error                  | Type II Error | Type I Error    | Type II Error |
|     | (1)                           | (2)           | (3)             | (4)           |
Treat ×Post (cid:0) 0.241** (cid:0) 0.372*** (cid:0) 0.161*** (cid:0) 0.263***
((cid:0) 2.503) ((cid:0) 2.858) ((cid:0) 3.104) ((cid:0) 3.038)
| Constant                    | 1.747*  | 3.020** | 0.744   | 0.841   |
| --------------------------- | ------- | ------- | ------- | ------- |
|                             | (1.911) | (2.153) | (1.435) | (1.060) |
| Controls                    | Yes     | Yes     | Yes     | Yes     |
| Industry, Year, Exchange FE | Yes     | Yes     | Yes     | Yes     |
Adj. R2
|     | 0.006 | 0.093 | 0.030 | 0.156 |
| --- | ----- | ----- | ----- | ----- |
| N   | 245   | 170   | 597   | 437   |
Panel B: Control firm fixed effect
|                         | Type I Error |     | Type II Error |     |
| ----------------------- | ------------ | --- | ------------- | --- |
|                         | (1)          |     | (2)           |     |
| Treat ×Post             | (cid:0)      |     | (cid:0)       |     |
|                         | 0.209**      |     | 0.459**       |     |
|                         | ((cid:0)     |     | ((cid:0)      |     |
|                         | 2.199)       |     | 2.198)        |     |
| Constant                | 4.106        |     | 14.877**      |     |
|                         | (0.579)      |     | (2.152)       |     |
| Controls                | Yes          |     | Yes           |     |
| Firm, Year, Exchange FE | Yes          |     | Yes           |     |
| Adj. R2                 | 0.198        |     | 0.366         |     |
| N                       | 208          |     | 118           |     |
Panel C: Regression discontinuity in time (RDiT)
|                | Type I Error    |     | Type II Error   |     |
| -------------- | --------------- | --- | --------------- | --- |
|                | (1)             |     | (2)             |     |
|                | (cid:0)         |     | (cid:0)         |     |
| Dum_Time       | 0.139***        |     | 0.215***        |     |
|                | ((cid:0) 2.531) |     | ((cid:0) 3.488) |     |
| f(T)           | 0.065*          |     | 0.090**         |     |
|                | (1.736)         |     | (2.057)         |     |
| Dum_Time ×f(T) | (cid:0)         |     | (cid:0)         |     |
|                | 0.052           |     | 0.137***        |     |
|                | ((cid:0) 1.261) |     | ((cid:0) 2.801) |     |
| Constant       | 0.862**         |     | (cid:0) 0.466   |     |
((cid:0)
|             | (2.009) |     | 0.678) |     |
| ----------- | ------- | --- | ------ | --- |
| Controls    | Yes     |     | Yes    |     |
| Industry FE | Yes     |     | Yes    |     |
Adj. R2
|     | 0.027 |     | 0.247 |     |
| --- | ----- | --- | ----- | --- |
| N   | 1302  |     | 836   |     |
Note: The t-statistics reported in parentheses are based on standard errors clustered at the firm level. Panel A reports the results of the propensity score
matching (PSM) test, where a 1:1 nearest neighbor matching method was used in Columns (1) and (2), and a radius matching method was applied in
Columns (3) and (4). Type I Error =1 if a firm had received a comment letter but no information disclosure violations related to the period under
review within the following 3 years and zero otherwise. Type II Error =1 if a firm later had information disclosure violations but no comment letter
related to the period under review within the preceding 3 years and zero otherwise. Post =1 if the ICPR system was online that year and zero
otherwise. Treat =1 if the company was listed on the SZSE, and zero otherwise. Other variable definitions are provided in Appendix A. Panel B
presents the results incorporating firm fixed effects. Panel C shows the results of the RDiT approach. Dum_Time is a dummy variable equal to one after
policy implementation and zero otherwise. f(T) represents the distance from the cutpoint. Coefficients marked with *, **, and *** are significant at 10
%, 5 %, and 1 %, respectively.
Following prior studies (Dang and Trinh, 2021; Hausman and Rapson, 2018; Tu et al., 2020), a regression discontinuity in time
(RDiT) approach was applied that estimated the following model.9
∑
Error =β +β 1Dum_Time +β 2f(T) +β 3Dum_Time ×f(T) + β jControls +γ +ε (2)
0  d  i,t
where Dum_Time is a dummy variable =1 after policy implementation, and zero otherwise. f(T) represents the distance from the cut
point. Generally, a narrower bandwidth improves the similarity of factors on both sides of the cutoff, thereby enhancing treatment
effect estimation. To reduce potential bias, a narrow two-year bandwidth was used.10Table 6supports the robustness of the findings.
9
Year-fixed effects were excluded to mitigate concerns of severe multicollinearity. Similarly, exchange-fixed effects were omitted since the model
exclusively focused on SZSE-listed firms.
10 We also tested a one-year bandwidth; however, the interaction term (Dum_Time ×f(T)) was dropped due to multicollinearity. Therefore, results
are reported using a two-year bandwidth to ensure a more stable estimation.
7

C. Xia et al.                                                                                                                                                                          F i n  a  n  c e    R  e s  e a  r c  h   L  e  t t e r s   78 (2025) 107198
Table 7
| Focus on information disclosure(cid:0) | related comment letters. |                         |                          |     |
| -------------------------------------- | ------------------------ | ----------------------- | ------------------------ | --- |
|                                        |                          | Type I Error_disclosure | Type II Error_disclosure |     |
|                                        |                          | (1)                     | (2)                      |     |
| Treat ×Post                            |                          | (cid:0) 0.174***        | (cid:0) 0.273***         |     |
|                                        |                          | ((cid:0)                | ((cid:0)                 |     |
|                                        |                          | 3.342)                  | 3.144)                   |     |
| Constant                               |                          | 0.793                   | 1.077                    |     |
|                                        |                          | (1.568)                 | (1.446)                  |     |
| Controls                               |                          | Yes                     | Yes                      |     |
| Industry, Year, Exchange FE            |                          | Yes                     | Yes                      |     |
| Adj. R2                                |                          | 0.033                   | 0.175                    |     |
| N                                      |                          | 594                     | 443                      |     |
Note: This table provides the results of robustness tests focusing on information disclosure-related comment letters. The t-
statistics reported in parentheses are based on standard errors clustered at the firm level. Type I Error_disclosure =1 if a
company received a comment letter regarding disclosure but had no information disclosure violations related to the period
under review within the following 3 years, and zero otherwise. Type II Error_disclosure =1 if a company had committed
information disclosure violations but had not received a disclosure–related comment letter within the preceding 3 years,
and zero otherwise. Post =1 if the ICPR system was online that year, and zero otherwise. Treat =1 if the firm was listed on
the SZSE, and zero otherwise. Other variable definitions are provided in Appendix A. Coefficients marked with *, **, and
*** are significant at 10 %, 5 %, and 1 %, respectively.
Table 8
Additional analyses.
|                             | CL_que   | CL_length | Det_opr         | Det_manager |
| --------------------------- | -------- | --------- | --------------- | ----------- |
|                             | (1)      | (2)       | (3)             | (4)         |
| Treat ×Post                 | 0.166**  | 0.367***  | 0.009           | 0.121***    |
|                             | (2.519)  | (5.133)   | (0.349)         | (3.023)     |
| Constant                    | 2.747*** | 3.860***  | (cid:0) 0.199   | 0.649       |
|                             | (3.882)  | (5.271)   | ((cid:0) 0.950) | (1.463)     |
| Controls                    | Yes      | Yes       | Yes             | Yes         |
| Industry, Year, Exchange FE | Yes      | Yes       | Yes             | Yes         |
| Adj. R2                     | 0.108    | 0.194     | 0.078           | 0.039       |
| N                           | 603      | 603       | 603             | 603         |
Note: The t-statistics reported in parentheses are based on standard errors clustered at the firm level. CL_que represents the number of questions in the
comment letters, while CL_length measures the length of the comment letters based on the word count. Det_opr captured operational violations,
including fraudulent listings, capital contribution violations, unauthorized fund usage changes, occupation of company assets, and illegal guarantees.
Det_manager captured leadership violations, such as insider trading, illegal, or irregular stock trading, and stock price manipulation. Post =1 if the
ICPR system was online that year, and zero otherwise. Treat =1 if the firm was listed on the SZSE, and zero otherwise. Other variable definitions are
provided in Appendix A. Coefficients marked with *, **, and *** are significant at 10 %, 5 %, and 1 %, respectively.
Information disclosure–related comment letters
3.3.4.
All annual report comment letters were classified, retaining only those related to information disclosure violations. Thus, two new
dependent variables were defined as follows: Type I Error_disclosure and Type II Error_disclosure. The re-estimated results in Table 7
remained statistically significant and directionally consistent, reinforcing the findings’ validity.
4. Additional analyses
While the ICPR system improves frontline supervisory efficiency, its effect on supervisory intensity was further examined. The
dependent variables were replaced with the number of questions in comment letters (CL_que) and comment letter length (CL_length).
After RegTech’s implementation, an increase in both measures (Columns (1) and (2) of Table 8) indicated heightened supervisory
scrutiny.
Furthermore, assessment of whether the improved error detection rate applies uniformly across different types of violations was
conducted. The study differentiated between operational violations (Det_opr), such as fraudulent listings, capital contribution viola-
tions, unauthorized fund use, and illegal guarantees, and leadership violations (Det_manager), such as insider trading, illegal stock
trading, and stock price manipulation. Columns (3) and (4) of Table 8indicate RegTech’s limited impact on detecting operational
violations but its significantly detection rate of leadership violations.
5. Conclusion
Investigating RegTech’s impact, specifically the ICPR system in China, this study investigated supervisory accuracy. A narrow
window DID estimation was used to examine whether RegTech adoption significantly reduces Type I and Type II errors in regulatory
oversight. The results provide empirical evidence suggesting that enhanced information accessibility and reduced resource constraints
8

C. Xia et al. F i n a n c e R e s e a r c h L e t t e r s 78 (2025) 107198
in RegTech implementation improve regulatory accuracy, complementing prior research on RegTech’s effects on market response
(Bird et al., 2021; Gao and Huang, 2020) and corporate financial behavior (Charoenwong et al., 2024). RegTech ensures enhancement
of oversight and offers valuable insights for policymakers.
Funding
The work was supported by the National Natural Science Foundation of China (72,002,177), and the Humanities and Social Sci-
ences Foundation of the Ministry of Education (24YJC630238), and the Guanghua Talent Project of Southwestern University of
Finance and Economics.
CRediT authorship contribution statement
Changyuan Xia: Writing – review & editing, Funding acquisition, Formal analysis. Yingzi Ye: Writing – review & editing, Writing
– original draft, Data curation. Haizong Yu: Supervision, Conceptualization.
Declaration of competing interest
The authors declare that they have no known competing financial interests or personal relationships that could have appeared to
influence the work reported in this paper.
Acknowledgment
We acknowledge financial support from the National Natural Science Foundation of China (72002177), the Humanities and Social
Sciences Foundation of the Ministry of Education (24YJC630238), and the Guanghua Talent Project of Southwestern University of
Finance and Economics.
Appendix A. Variable definitions
Variable Definition
Type I Error An indicator variable =1 for a firm with a comment letter but without any information disclosure violations related to the period under review
within the following 3 years, and zero otherwise
Type II Error An indicator variable =1 for a firm with information disclosure violations but no comment letter related to the period under review within the
preceding 3 years, and zero otherwise
Treat An indicator variable =1 if the company was listed on the SZSE, and zero otherwise
Post An indicator variable =1 if the ICPR system was online in that year, and zero otherwise
Size The natural logarithm of total assets plus one
Lev Total debt scaled by total assets
Liq Current assets were divided by current liabilities
Loss An indicator variable =1 if net income was negative, and zero otherwise
ROA Net profit was divided by total assets
Complex The sum of accounts receivable and inventory, scaled by total operating income
Growth The difference between the current year’s operating income and the previous year’s operating income was divided by the previous year’s operating
income
Indep Number of independent directors divided by number of board members
Board The natural logarithm of the total number of board members
SOE An indicator variable =1 if the company was a state-owned enterprise, and 0 otherwise
Top1 The proportion of the company’s largest shareholder’s shareholding to the total number of shares
Inshold The proportion of the company’s institutional investors’ holdings to the total number of shares at the end of the year
Big10 An indicator =1 if the auditor was a Big 10 auditor, and zero otherwise
GDP_per The natural logarithm of the per capita GDP of the province where the enterprise was located
GDP_growth The GDP growth rate of the province where the enterprise is located
Data availability
The authors do not have permission to share data.
9

C. Xia et al. F i n a n c e R e s e a r c h L e t t e r s 78 (2025) 107198
References
Bird, A., Karolyi, S.A., Ruchti, T.G., Truong, P., 2021. More is less: publicizing information and market feedback. Rev. Financ. 25, 745–775. https://doi.org/10.1093/
rof/rfaa028.
Bonsall, S.B., Holzman, E.R., Miller, B.P., 2024. Wearing out the watchdog: the impact of SEC case backlog on the formal investigation process. Account. Rev. 99,
81–104. https://doi.org/10.2308/TAR-2020-0157.
Bushman, R.M., Piotroski, J.D., Smith, A.J., 2004. What determines corporate transparency? J. Account. Res. 42, 207–252. https://doi.org/10.1111/j.1475-
679X.2004.00136.x.
Cassell, C.A., Dreher, L.M., Myers, L.A., 2013. Reviewing the SEC’s review process: 10-K comment letters and the cost of remediation. Account. Res. 88, 1875–1908.
https://doi.org/10.2308/accr-50538.
Charoenwong, B., Kowaleski, Z.T., Kwan, A., Sutherland, A.G., 2024. RegTech: technology-driven compliance and its effects on profitability, operations, and market
structure. J. Financ. Econ. 154, 103792. https://doi.org/10.1016/j.jfineco.2024.103792.
Chen, Y., Che, Z., Wan, D., 2024. How does the financial technology innovation regulatory pilot influence financial regulation? Financ. Res. Lett. 69, 106255. https://
doi.org/10.1016/j.frl.2024.106255.
Chou, T.K., Pittman, J.A., Zhuang, Z., 2021. The importance of partner narcissism to audit quality: evidence from Taiwan. Account. Rev. 96, 103–127. https://doi.
org/10.2308/TAR-2018-0420.
Correia, M.M., 2014. Political connections and SEC enforcement. J. Account. Econ. 57, 241–262. https://doi.org/10.1016/j.jacceco.2014.04.004.
Dang, H-A.H., Trinh, T.A., 2021. Does the COVID-19 lockdown improve global air quality? New cross-national evidence on its unintended consequences. J. Environ.
Econ. Manage. 105, 102401. https://doi.org/10.1016/j.jeem.2020.102401.
Defond, M.L., Francis, J.R., Hallman, N.J., 2018. Awareness of SEC enforcement and auditor reporting decisions. Contemp. Account. Res. 35, 277–313. https://doi.
org/10.1111/1911-3846.12352.
Ege, M., Glenn, J.L., Robinson, J.R., 2020. Unexpected SEC resource constraints and comment letter quality. Contemp. Account. Res. 37, 33–67. https://doi.org/
10.1111/1911-3846.12505.
Gao, M., Huang, J., 2020. Informing the market: the effect of modern information technologies on information production. Rev. Financ. Stud. 33, 1367–1411. https://
doi.org/10.1093/rfs/hhz100.
Granja, J., Leuz, C., 2024. The death of a regulator: strict supervision, bank lending, and business activity. J. Financ. Econ. 158, 103871. https://doi.org/10.1016/j.
jfineco.2024.103871.
Gunny, K.A., Hermis, J.M., 2020. How busyness influences SEC compliance activities: evidence from the filing review process and comment letters. Contemp.
Account. Res. 37, 7–32. https://doi.org/10.1111/1911-3846.12507.
Hausman, C., Rapson, D.S., 2018. Regression discontinuity in time: considerations for empirical applications. Annu. Rev. Resour. Econ. 10, 533–552. https://doi.org/
10.1146/annurev-resource-121517-033306.
Heese, J., Khan, M., Ramanna, K., 2017. Is the SEC captured? Evidence from comment-letter reviews. J. Account. Econ. 64, 98–122. https://doi.org/10.1016/j.
jacceco.2017.06.002.
Jiang, T., Wu, G., 2025. Can strict financial regulation improve analysts’ forecast accuracy? Evidence based on a quasi-natural experiment in China. Financ. Res. Lett.
74, 106752. https://doi.org/10.1016/j.frl.2025.106752.
Johnston, R., Petacchi, R., 2017. Regulatory oversight of financial reporting: securities and exchange commission comment letters. Contemp. Account. Res. 34,
1128–1155. https://doi.org/10.1111/1911-3846.12297.
Kedia, S., Rajgopal, S., 2011. Do the SEC’s enforcement preferences affect corporate misconduct? J. Account. Econ. 51, 259–278. https://doi.org/10.1016/
jjacceco.2011.01.004.
Kubic, M., 2021. Examining the examiners: SEC error detection rates and human capital allocation. Account. Rev. 96, 313–341. https://doi.org/10.2308/TAR-2017-
0581.
Kubic, M., Toynbee, S., 2023. Regulator continuity and decision-making quality: evidence from SEC comment letters. Account. Rev. 98, 365–398. https://doi.org/
10.2308/TAR-2021-0432.
Nam, J.S., Thompson, R.A., 2023. Does financial statement comparability facilitate SEC oversight? Contemp. Account. Res. 40, 1315–1349. https://doi.org/10.1111/
1911-3846.12835.
Naveen, L., 2006. Organizational complexity and succession planning. J. Financ. Quant. Anal. 41, 661–683. https://doi.org/10.1017/S002210900000257X.
Qin, Y., Nguyen, D.K., Cifuentes-Faura, J., Zhong, K., 2023. Strong financial regulation and corporate bankruptcy risk in China. Financ. Res. Lett. 58, 104343. https://
doi.org/10.1016/j.frl.2023.104343.
Roychowdhury, S., Srinivasan, S., 2019. The role of gatekeepers in capital markets. J. Account. Res. 57, 295–322. https://doi.org/10.1111/1475-679X.12266.
Tu, M., Zhang, B., Xu, J., Lu, F., 2020. Mass media, information and demand for environmental quality: evidence from the “under the dome. J. Dev. Econ. 143,
102402. https://doi.org/10.1016/j.jdeveco.2019.102402.
10