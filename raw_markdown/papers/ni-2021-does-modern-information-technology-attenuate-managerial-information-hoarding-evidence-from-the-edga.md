JournalofCorporateFinance71(2021)102100
Contents lists available at ScienceDirect
Journal of Corporate Finance
journal homepage: www.elsevier.com/locate/jcorpfin
Does Modern Information Technology Attenuate Managerial
Information Hoarding? Evidence from the EDGAR Implementation
Xiaoran Nia, Ye Wangb, David Yinc,*
aDepartment of Finance, School of Economics & Wang Yanan Institute for Studies in Economics (WISE), Xiamen University, China
bSchool of Business, Stevens Institute of Technology, Castle Point Terrace, Hoboken, NJ 07030, United States of America
cDepartment of Finance, Farmer School of Business, Miami University, United States of America
A R T I C L E I N F O A B S T R A C T
JEL code: Exploiting the staggered implementation of the EDGAR system from 1993 to 1996 as exogenous
G12 shocks to information dissemination technologies, we document that faster dissemination of
G14 corporate disclosures through the internet increases firms’ future stock price crash risk. These
M41
results are robust to alternative sample constructions, measures of crash risk, and fixed effects.
D83
Supplemental evidence suggests two channels: an increase in stock liquidity and an increase in
O33
investors’ reliance on public disclosure, both of which exacerbate managers’ incentives to
Keywords:
withhold bad news. Overall, our findings suggest that modern information technology may have
Modern information technology
an unintended effect on managers’ bad news hoarding behavior.
EDGAR
Information hoarding
Stock price crash risk
Stock liquidity
1. Introduction
Information technologies have evolved drastically over the past decades, allowing for timely dissemination of information to a
broad base of investors at low costs. A growing body of literature has examined the effects of modern information technologies on
various corporate policies (e.g., Hodge et al., 2004; Blankespoor, 2019; Bird et al., 2021; Gao and Huang, 2020; Goldstein et al., 2020).
In this paper, we aim to shed new light on this line of research by exploring how modern information technologies affect managers’
abilities and incentives to withhold bad news. This issue is important, especially for academics and practitioners who are concerned
with assessing the overall impacts of modern information technologies on firm-level information environments and stock price
behavior.
Modern information technologies reduce information processing costs, encourage the timely release of information, allow outsiders
to produce information, and enhance stock liquidity (Asthana and Balsam, 2001; Asthana et al., 2004; Gao and Huang, 2020). On the
one hand, these changes allow investors to respond quickly to news contained in SEC filings, facilitate block formation, and encourage
external monitoring, which could attenuate managers’ ability to hide bad news from the public and reduce future stock price crash risk.
On the other hand, the benefits created by modern information technologies could magnify managers’ incentives to hoard bad news.
First, lowered information acquisition costs increase liquidity and attract more transient institutional investors who place excessive
focus on short-term performance (e.g., Fang et al., 2014; Chang et al., 2017). Second, modern information technologies increase
* Corresponding author.
E-mail addresses: nxr@xmu.edu.cn (X. Ni), ywang15@stevens.edu (Y. Wang), davidyin@miamioh.edu (D. Yin).
https://doi.org/10.1016/j.jcorpfin.2021.102100
Received 31 May 2021; Received in revised form 21 September 2021; Accepted 25 September 2021
Availableonline29September2021
0929-1199/©2021ElsevierB.V.Allrightsreserved.

X. Ni et al. J o u r n a l o f C o r p o r a t e F i n a n c e 71(2021)102100
Table 1
Summary statistics of main variables.
Num Mean Sd P25 Median P75
(1) (2) (3) (4) (5) (6)
NCSKEWt+1 27,598 (cid:0) 0.107 1.012 (cid:0) 0.693 (cid:0) 0.083 0.507
EDGARt 27,598 0.341 0.474 0.000 0.000 1.000
NCSKEWt 27,598 (cid:0) 0.048 1.003 (cid:0) 0.654 (cid:0) 0.057 0.527
DTURNt 27,598 (cid:0) 0.001 0.072 (cid:0) 0.020 (cid:0) 0.001 0.018
SIGMAt 27,598 0.070 0.035 0.045 0.064 0.088
RETt 27,598 (cid:0) 0.004 0.010 (cid:0) 0.010 (cid:0) 0.003 0.002
SIZEt 27,598 5.052 1.814 3.709 4.841 6.179
MTBt 27,598 2.939 3.555 1.208 1.994 3.391
LEVt 27,598 0.211 0.186 0.037 0.182 0.335
ROAt 27,598 (cid:0) 0.001 0.185 (cid:0) 0.009 0.040 0.081
ACCMt 27,598 0.220 0.191 0.095 0.165 0.282
This table reports summary statistics of variables used in the regressions estimated by the full sample consists of firm-year observations. Columns (1)
to (6) report the summary statistics of the variables in the full sample. Variable definitions are provided in Appendix A.
and deeper drops following the release of bad news via SEC filings during the post-adoption period compared to the pre-adoption
period. If this is the case, then managers should have much stronger incentives to withhold bad news during the post-adoption
period because its release will likely trigger significant stock price reactions.
In particular, financial reports (e.g., 10-K filings) are only used by investors when they can process the content of the report in a
cost-effective manner (Kim et al., 2019). This is especially pertinent in the context of EDGAR implementation, as the information
processing costs borne by outside investors are significantly reduced. Samuels et al. (2021) provide a theoretical model that shows that
public scrutiny increases the weight that investors place on earnings in valuing the firm, which in turn increases the benefits of
misreporting. That is, when investors pay more attention to corporate disclosures, the marginal benefits of hoarding bad news and
misreporting also increase. Empirically, Li and Zhang (2015) document that as a result of an increase in price reactions to bad news,
managers tend to provide more vague disclosures in the form of less readable financial reports. Kim et al. (2019) show that managers
can withhold adverse information by writing more complex financial reports. In sum, mandatory EDGAR adoption may lead to higher
stock price crash risk by creating incentives to hoard bad news. We formally state our alternative hypothesis as:
H2. The implementation of EDGAR increases managers’ incentives to hoard bad news from the public, which increases future stock price crash
risk.
Finally, the change from paper filing to EDGAR filing could have no material impact on future crash risk. Although EDGAR
adoption facilitates investors’ access to a firm’s public information, it presumably does not affect investors’ access to the firm’s private
information. Prior stock price crash literature attributes stock price crashes to the withholding of firm-specific bad news, most of which
is private information (especially after controlling for financial reporting opacity). To truly affect crash risk following EDGAR
adoption, investors should have better or worse access to private information. In this regard, the dissemination channel of public
information—whether EDGAR or paper filing—may not significantly alter managers’ incentives to hoard private information. We
formally state this hypothesis as:
H3. The implementation of EDGAR may have no significant effect on managers’ information hoarding.
3. Data and variable construction
3.1. Sample construction
To construct the sample for our analysis, we first obtain a list of firms listed under one of the ten groups from SEC Release No.
33–6977. The list contains each firm name, central index key (CIK), and phase-in group number (from 1 through 10). The first group
was required to adopt EDGAR filing in April 1993, and the last group was required to do so in May 1996. We provide detailed
implementation dates and summaries for the number of firms affected across the ten groups in Appendix B.
Using firms’ CIK, we match firms in these ten groups with Compustat and CRSP data to obtain their financial and stock return data.
Because our paper focuses its identification strategy on the staggered adoption of EDGAR, we start our sample period three years before
adoption and end the sample period three years later. Based on practices used in the related literature (e.g., Kim et al., 2011a, 2011b,
2016), we use explanatory variables for the current fiscal year to explain stock price crash risk in the next fiscal year. That is, the
explanatory variables span from 1990 to 1998, while the dependent variables span from 1991 to 1999. This allows us to examine
changes in crash risk around the time of adoption while avoiding incurring too much noise by using too long of a sample period.7
7 As the dependent variables are forwarded by one year, we intentionally stop the sample two years after the last event of EDGAR implementation
to address the concern that observed stock price crashes are attributed to the break of technology bubbles around 2000. Our findings are robust to
alternative choices of sample periods, such as 1990–1999, 1991–1998, or 1992–1997.
5

X. Ni et al. J o u r n a l o f C o r p o r a t e F i n a n c e 71(2021)102100
Finally, we obtain institutional ownership data from Thomson Reuters. Our final sample with the full set of control variables includes
5736 firms and 27,598 firm-year observations. Appendix A provides detailed information regarding variable construction, and Table 1
presents summary statistics for our main variables.
3.2. Stock price crash risk
We follow prior studies and construct the negative skewness of stock returns, NCSKEW, as the main measure of firm-specific stock
price crash risk (e.g., Chen et al., 2001; Jin and Myers, 2006; Hutton et al., 2009). In particular, we use weekly returns to estimate
residuals from the market model as follows:
r i,τ =α i +γ 1,i r m,τ(cid:0)2 +γ 2,i r m,τ(cid:0)1 +γ 3,i r m,τ +γ 4,i r m,τ+1 +γ 5,i r m,τ+2 +ε i,τ (1)
where ri, τ is the return of firm i in week τ and rm, t is the return on the CRSP value-weighted market return in week τ. We also include
two lead and two lag terms of market returns to allow for nonsynchronous trading (Dimson, 1979). Following Chen et al. (2001), we
denote the firm-specific weekly return, Wi, t, as the natural logarithm of one plus the residual term from Eq. (1).
We compute our main measure of crash risk, the negative conditional skewness (NCSKEW), by following Chen et al. (2001).
NCSKEWi, t is the negative coefficient of skewness of the weekly excess returns for firm i in fiscal year t, and it is calculated as the
negative value of the third moment of the weekly excess return scaled by the cubed standard deviation of the daily excess return in a
fiscal year, as shown below:
∑
n(n(cid:0) 1)3/2 W3
NCSKEW i,t = (cid:0) (∑ i,t) 3/2 (2)
(n(cid:0) 1)(n(cid:0) 2) W3
i,t
where n is the number of observations on weekly returns in a given year. Firms with a higher NCSKEW value have a more left-skewed
return distribution and thus have a higher crash risk.
We also include two alternative measures of crash risk as robustness checks. The first is DUVOL, the down-to-up volatility con-
structed following prior studies (e.g., Chen et al., 2001; Kim et al., 2011a, 2011b). For each fiscal year t, we calculate the standard
deviation of the firm-specific weekly returns for the “down weeks” and “up weeks” scenarios separately. DUVOL equals the natural
logarithm of the standard deviation in “down weeks” to the standard deviation in “up weeks”. EXSIGMA is the extreme sigma (Pa´stor
and Stambaugh, 2003; Andreou et al., 2017), which equals the negative value of the worst deviation of firm-specific weekly returns
(compared to the average firm-specific weekly return) divided by the standard deviation of firm-specific weekly returns in the fiscal
year.
4. Main empirical results
4.1. Effect of EDGAR adoption on stock price crash risk
To estimate the causal impact of EDGAR implementation on the one-year-ahead stock price crash risk, we estimate the following
difference-in-differences regression:
Crash i,t+1 =β 0 +β 1 EDGAR i,t +γCONTROL i,t +τ t +μ i +ε i,t+1 (3)
where the dependent variable is measured by NCSKEWt+1, which is the negative conditional skewness of firm-specific weekly returns
over the next fiscal year. Our main explanatory variable, EDGAR, is an indicator variable that equals one if the firm-year is subject to
mandatory filing through EDGAR. We control a set of well-documented determinants of crash risk following prior studies (Chen et al.,
2001; Hutton et al., 2009; Kim et al., 2011a, 2011b; An and Zhang, 2013; Kim and Zhang, 2016). First, stock return skewness, monthly
turnover, return volatility, and past returns are positively related to crash risk. Thus, we control for lagged NCSKREW, average monthly
turnover detrended by the prior year’s average monthly turnover (DTURN), the standard deviation of firm-specific weekly returns for a
year (SIGMA), and the average of firm-specific weekly returns for the fiscal year period (RET). Second, larger firms and firms with more
growth opportunities, more financial leverage, and worse operating performance are more likely to be subject to crash risk. We further
include firm size (SIZE), market to book (MTB), long-term leverage (LEV), return on assets (ROA), and accounting quality (ACCM). To
control for unobservable time-invariant firm characteristics across time and time-variant characteristics across firms, we include firm-
and year-fixed effects in our regressions. We cluster the standard errors at the firm level.
We report our main results of the effects of EDGAR implementation on crash risk in Table 2. The coefficient estimate on EDGAR is
0.085 and significant at the 1% level. In terms of economic significance, the adoption of EDGAR is associated with an increase of 8.4%
(0.085/1.012) of one standard deviation in crash risk. These results suggest that firms that become subject to mandatory filing through
6

X. Ni et al.                                                                                                                                                                    J  o  u r  n  a l  o  f  C  o  r p  o  r a  t e  F  i n  a n  c  e 71(2021)102100
Table 2
EDGAR implementation and stock price crash risk.
|           |     | NCSKEWt+1  | NCSKEWt+1           |
| --------- | --- | ---------- | ------------------- |
|           |     | (1)        | (2)                 |
| EDGARt    |     | 0.092***   | 0.085***            |
|           |     | (0.024)    | (0.027)             |
| NCSKEWt   |     |            | (cid:0) 0.089***    |
(0.009)
| DTURNt   |     |     | 0.564***    |
| -------- | --- | --- | ----------- |
(0.093)
| SIGMAt   |     |     | (cid:0) 0.702*    |
| -------- | --- | --- | ----------------- |
(0.358)
| RETt   |     |     | 16.848***    |
| ------ | --- | --- | ------------ |
(0.917)
| SIZEt   |     |     | 0.333***    |
| ------- | --- | --- | ----------- |
(0.021)
| MTBt   |     |     | 0.042***    |
| ------ | --- | --- | ----------- |
(0.003)
| LEVt   |     |     | (cid:0) 0.601***    |
| ------ | --- | --- | ------------------- |
(0.080)
| ROAt   |     |     | 0.389***    |
| ------ | --- | --- | ----------- |
(0.062)
| ACCMt   |     |     | 0.010    |
| ------- | --- | --- | -------- |
(0.057)
| Firm FE  |     | Y       | Y       |
| -------- | --- | ------- | ------- |
| Year FE  |     | Y       | Y       |
| N        |     | 33,562  | 27,598  |
| Adj_R2   |     | 0.016   | 0.079   |
This table estimates the effect of EDGAR implementation on stock price crash risk using
| difference-in-differences  | regressions  | around  staggered  EDGAR  | implementation.  |
| -------------------------- | ------------ | ------------------------- | ---------------- |
NCSKEW is the negative coefficient of skewness of weekly excess return, measured as the
negative of third moments of weekly excess return scaled by the cubed standard devi-
ation of daily excess return in a fiscal year. EDGAR is an indicator variable that equals
one if a firm is affected by the implementation of the EDGAR system in a given year, and
zero otherwise. Other variable definitions are provided in Appendix A. The sample
period covers 1990 through 1998. All columns control for firm and year fixed effects.
Robust standard errors clustered at the firm level are reported in parentheses. Co-
efficients marked with *, **, and *** are significant at 10%, 5%, and 1%, respectively.
EDGAR are associated with higher levels of stock price crash risk in the subsequent year.
The control variables carry the expected signs. Firms with higher crash risk in the last period are associated with lower crash risk in
the current period.8 Stock turnover (DTURN) is positively associated with crash risk. Firms with higher stock returns (RET) and
operating performance (ROA) face higher crash risk. Consistent with the literature, larger firms (SIZE) and firms with more growth
opportunities (MB) face higher crash risk (Chen et al., 2001).
4.2. Dynamic timing test
We next investigate the validity of our difference-in-differences design by examining whether there are any pretreatment trends in
changes in crash risk between the treatment and control groups. If the implementation of EDGAR and selection into phase-in groups is
truly exogenous, there should be no significant changes in the level of crash risk between treatment and control firms for years prior to
the implementation of EDGAR. To test the parallel trend assumption, we follow Bertrand and Mullainathan (2003) and allow the
effects of EDGAR to vary over time by including a series of indicator variables to decompose the effect of EDGAR into years relative to
actual implementation. Empirically, we estimate our main difference-in-differences regression (3) but replace EDGAR with the
following indicator variables: EDGAR((cid:0) 2), EDGAR((cid:0) 1), EDGAR(0), EDGAR(+1), and EDGAR(2+). These five variables are indicator
variables set to one if the firm (1) will adopt EDGAR in two years, (2) will adopt EDGAR in one year, (3) adopts EDGAR in the current
year, (4) adopted EDGAR last year, or (5) adopted EDGAR two or more years ago.
Table 3 presents the estimation results of the dynamic timing tests. The coefficient estimates on EDGAR((cid:0) 2) and EDGAR((cid:0) 1) are
positive but statistically insignificant, suggesting that there are no significant differences in firm-level crash risk up to two years before
the adoption of EDGAR. The coefficient estimate becomes significant for EDGAR(0), indicating that firms that have implemented
8 Consistent with prior studies, the coefficient estimates on crash risk proxies in period t-1 load turn positive and significant in prior studies when
controlling for industry-fixed effects (e.g., Kim et al., 2011a, 2011b). The coefficient estimates turn negative and significant when controlling for
firm-fixed effects (e.g., An and Zhang, 2013; Ni et al., 2020).
7

X. Ni et al.                                                                                                                                                                    J  o  u r  n  a l  o  f  C  o  r p  o  r a  t e  F  i n  a n  c  e 71(2021)102100
Table 3
Timing tests.
|                   | NCSKEWt+1  | NCSKEWt+1   |
| ----------------- | ---------- | ----------- |
|                   | (1)        | (2)         |
| EDGAR((cid:0) 2)  | 0.042      | 0.038       |
|                   | (0.030)    | (0.030)     |
| EDGAR((cid:0) 1)  | 0.045      | 0.026       |
|                   | (0.034)    | (0.036)     |
| EDGAR(0)          | 0.130***   | 0.107***    |
|                   | (0.038)    | (0.041)     |
| EDGAR(+1)         | 0.107***   | 0.093**     |
|                   | (0.041)    | (0.045)     |
EDGAR(2+)
|           | 0.153***  | 0.144***            |
| --------- | --------- | ------------------- |
|           | (0.041)   | (0.047)             |
| NCSKEWt   |           | (cid:0) 0.089***    |
(0.009)
| DTURNt   |     | 0.573***    |
| -------- | --- | ----------- |
(0.093)
| SIGMAt   |     | (cid:0) 0.695*    |
| -------- | --- | ----------------- |
(0.359)
| RETt   |     | 16.850***    |
| ------ | --- | ------------ |
(0.917)
| SIZEt   |     | 0.334***    |
| ------- | --- | ----------- |
(0.021)
| MTBt   |     | 0.042***    |
| ------ | --- | ----------- |
(0.003)
(cid:0)
| LEVt   |     | 0.602***    |
| ------ | --- | ----------- |
(0.080)
| ROAt   |     | 0.388***    |
| ------ | --- | ----------- |
(0.062)
| ACCMt   |     | 0.015    |
| ------- | --- | -------- |
(0.057)
| Firm FE  | Y       | Y       |
| -------- | ------- | ------- |
| Year FE  | Y       | Y       |
| N        | 33,562  | 27,598  |
| Adj_R2   | 0.016   | 0.079   |
This table estimates the dynamic effect of modern information technology on stock price
crash risk using difference-in-differences regressions around staggered EDGAR imple-
mentation. NCSKEW is the negative coefficient of skewness of weekly excess return,
measured as the negative of third moments of weekly excess return scaled by the cubed
| standard deviation of daily excess return in a fiscal year. EDGAR((cid:0) | 2) (EDGAR((cid:0) | 1)) is an  |
| ------------------------------------------------------------------------- | ----------------- | ---------- |
indicator variable that equals one if a firm will implement EDGAR in two (one) year(s), and
zero otherwise. EDGAR(0) is an indicator variable that equals one if a firm implements
EDGAR this year, and zero otherwise. EDGAR(+1) (EDGAR(2+)) is an indicator variable
that equals one if it is one (two) year(s) after a firm is affected by the implementation of the
EDGAR system, and zero otherwise. Other variable definitions are provided in Appendix A.
The sample period covers 1990 through 1998. All columns control for firm and year fixed
effects. Robust standard errors clustered at the firm level are reported in parentheses.
Coefficients marked with *, **, and *** are significant at 10%, 5%, and 1%, respectively.
EDGAR experience a significant increase in crash risk one year after the change. Coefficient estimates on EDGAR(+1) and EDGAR(2+)
remain positive and significant, suggesting that the impact of EDGAR on firm-level crash risk is long lasting. Overall, the evidence
drawn from the dynamic timing tests helps alleviate potential endogeneity concerns related to reverse causality and provides further
support for the conclusion that the experiment likely satisfies the parallel trend assumption.
4.3. Matched sample analysis
To address the concern that linear control may fail to control for differences in firm characteristics and that the positive relation
8

X. Ni et al.                                                                                                                                                                    J  o  u r  n  a l  o  f  C  o  r p  o  r a  t e  F  i n  a n  c  e 71(2021)102100
Table 4
Effect of using a matched sample.
|         | NCSKEWt+1  | NCSKEWt+1   |
| ------- | ---------- | ----------- |
|         | (1)        | (2)         |
| EDGARt  | 0.073**    |             |
(0.033)
| EDGAR((cid:0) 2)   |     | 0.058    |
| ------------------ | --- | -------- |
(0.037)
EDGAR((cid:0)
| 1)   |     | 0.058    |
| ---- | --- | -------- |
(0.045)
| EDGAR(0)   |     | 0.145***    |
| ---------- | --- | ----------- |
(0.051)
EDGAR(+1)
0.097*
(0.058)
| EDGAR(2+)   |     | 0.114*    |
| ----------- | --- | --------- |
(0.064)
| Controls  | Y       | Y       |
| --------- | ------- | ------- |
| Firm FE   | Y       | Y       |
| Year FE   | Y       | Y       |
| N         | 15,256  | 15,256  |
| Adj_R2    | 0.084   | 0.084   |
This table estimates the effect of modern information technology on stock price crash risk
using difference-in-differences regressions around staggered EDGAR implementation on a
propensity score matched sample. Appendix C provides estimation results on the matching
process and post-match diagnostic tests. NCSKEW is the negative coefficient of skewness of
weekly excess return, measured as the negative of third moments of weekly excess return
scaled by the cubed standard deviation of daily excess return in a fiscal year. EDGAR is an
indicator variable that equals one if a firm is affected by the implementation of the EDGAR
| system in a given year, and zero otherwise. EDGAR((cid:0) | 2) (EDGAR((cid:0) 1)) is an indicator  |     |
| --------------------------------------------------------- | -------------------------------------- | --- |
variable that equals one if a firm will implement EDGAR in two (one) year(s), and zero
otherwise. EDGAR(0) is an indicator variable that equals one if a firm implements EDGAR
this year, and zero otherwise. EDGAR(+1) (EDGAR(2+)) is an indicator variable that
equals one if it is one (two) year(s) after a firm is affected by the implementation of the
EDGAR system, and zero otherwise. Other variable definitions are provided in Appendix A.
The sample period covers 1990 through 1998. All columns control for firm and year fixed
effects. Robust standard errors clustered at the firm level are reported in parentheses.
Coefficients marked with *, **, and *** are significant at 10%, 5%, and 1%, respectively.
between stock price crash risk and the implementation of the EDGAR system may be driven by observed firm characteristics correlated
with the assignment to groups, we re-estimate our difference-in-differences regression using a propensity score-matched sample.9
Control firms in this sample include only those control firms (in our main identification test) that are similar to treatment firms on the
set of control variables used above.
As there are multiple pre-event periods in the staggered difference-in-differences setting, we follow Gormley and Matsa (2011) and
create a cohort for each treatment. For each cohort, we include data for two years before and after the treatment and remove any
observations treated by another event. The purpose of this approach is to use every untreated observation— that is, firms that have not
yet been required to start filing electronically—for a particular point in time as a control for treated observations—that is, firms
required to use the new filing method—for that time period. Once required to start filing electronically, a firm will not appear in later
cohorts. We then stack the cohorts together and run a logistic regression to estimate the probability of being treated based on a list of
firm characteristics. We further match each treated firm with a control firm (with replacement) by year and nearest propensity scores.
In Appendix C, we ensure that treatment and control firms do not differ in any of the matching characteristics or propensity scores.
Finally, we re-estimate our baseline model for the propensity score-matched sample.
We continue to find a positive and significant impact of EDGAR implementation on stock price crash risk. Column (1) of Table 4
presents the estimation results. Consistent with our main findings, the coefficient on EDGAR continues to load positive and significant.
The economic magnitude is also similar to those documented in the baseline model: the change to EDGAR filing increases a firm’s stock
price crash risk significantly at a magnitude of 7.2% (0.073/1.012) for the sample standard deviation of NCSKEW. Column (2) shows
the dynamics of stock price crash risk around the time of EDGAR implementation. Specifically, we observe that the coefficients
9 As stated in SEC Release No. 33–6944 (Proposed Rulemaking for EDGAR System) published in July 1992, “the Commission has designed the
EDGAR system to accommodate small entities to the greatest degree possible while still carrying out its mandate to develop a system for the
electronic dissemination of information to the public. Small companies will be the last group phased into the system, allowing them to take
advantage of the substantial body of experience gained by those who precede them.” Therefore, one concern about using the staggered imple-
mentation of the SEC’s EDGAR system as an exogenous shock to information dissemination technologies is that SEC deliberately assigns small firms
to the last phase-in group so that they have more time to adjust to the new filing method.
9

X. Ni et al.                                                                                                                                                                    J  o  u r  n  a l  o  f  C  o  r p  o  r a  t e  F  i n  a n  c  e 71(2021)102100
Table 5
Additional robustness checks.
DUVOLt+1  ESIGMAt+1  NCSKEWt+1  NCSKEWt+1  NCSKEWt+1  NCSKEWt+1
|     | (1)  | (2)  | (3)  | (4)  | (5)  | (6)  |
| --- | ---- | ---- | ---- | ---- | ---- | ---- |
EDGARt  0.066***  0.034*  0.089***  0.086***  0.073***  0.060**
|     | (0.023)  | (0.019)  | (0.027)  | (0.033)  | (0.027)  | (0.029)  |
| --- | -------- | -------- | -------- | -------- | -------- | -------- |
NCSKEWt  (cid:0) 0.000  (cid:0) 0.058***  (cid:0) 0.088***  (cid:0) 0.099***  (cid:0) 0.076***  (cid:0) 0.104***
|     | (0.007)  | (0.006)  | (0.009)  | (0.011)  | (0.010)  | (0.010)  |
| --- | -------- | -------- | -------- | -------- | -------- | -------- |
DTURNt  0.647***  0.195***  0.574***  0.571***  0.742***  0.409***
|     | (0.076)  | (0.068)  | (0.094)  | (0.097)  | (0.110)  | (0.100)  |
| --- | -------- | -------- | -------- | -------- | -------- | -------- |
SIGMAt  (cid:0) 0.115  (cid:0) 1.858***  (cid:0) 0.710**  (cid:0) 0.617  (cid:0) 1.094***  (cid:0) 0.959**
|     | (0.288)  | (0.233)  | (0.360)  | (0.383)  | (0.397)  | (0.383)  |
| --- | -------- | -------- | -------- | -------- | -------- | -------- |
RETt  17.462***  6.467***  16.929***  15.880***  16.346***  16.741***
|     | (0.755)  | (0.629)  | (0.922)  | (1.009)  | (1.017)  | (1.011)  |
| --- | -------- | -------- | -------- | -------- | -------- | -------- |
SIZEt  0.344***  0.164***  0.335***  0.325***  0.326***  0.312***
|     | (0.018)  | (0.015)  | (0.021)  | (0.024)  | (0.022)  | (0.023)  |
| --- | -------- | -------- | -------- | -------- | -------- | -------- |
MTBt  0.041***  0.016***  0.043***  0.041***  0.042***  0.040***
|     | (0.003)  | (0.002)  | (0.003)  | (0.004)  | (0.004)  | (0.003)  |
| --- | -------- | -------- | -------- | -------- | -------- | -------- |
LEVt  (cid:0) 0.592***  (cid:0) 0.261***  (cid:0) 0.607***  (cid:0) 0.578***  (cid:0) 0.581***  (cid:0) 0.545***
|     | (0.068)  | (0.054)  | (0.080)  | (0.090)  | (0.084)  | (0.084)  |
| --- | -------- | -------- | -------- | -------- | -------- | -------- |
ROAt  0.325***  0.165***  0.385***  0.351***  0.454***  0.351***
|     | (0.053)  | (0.041)  | (0.062)  | (0.064)  | (0.073)  | (0.064)  |
| --- | -------- | -------- | -------- | -------- | -------- | -------- |
(cid:0)
| ACCMt                     | 0.072    | 0.040    | 0.006    | 0.018    | 0.062    | 0.017    |
| ------------------------- | -------- | -------- | -------- | -------- | -------- | -------- |
|                           | (0.048)  | (0.040)  | (0.058)  | (0.061)  | (0.062)  | (0.059)  |
| Firm FE                   | Y        | Y        | Y        | Y        | Y        | Y        |
| Year FE                   | Y        | Y        | Y        | Y        | Y        | N        |
| State-by-Year FE          | N        | N        | N        | N        | N        | Y        |
| Industry-by-Year FE       | N        | N        | N        | N        | N        | Y        |
| Incorporation-by-Year FE  | N        | N        | N        | N        | N        | Y        |
| N                         | 27,575   | 27,599   | 26,276   | 19,868   | 22,440   | 27,598   |
| Adj_R2                    | 0.081    | 0.068    | 0.079    | 0.074    | 0.079    | 0.099    |
This table provides estimation results of additional robustness checks. EDGAR is an indicator variable that equals one if a firm is affected by the
implementation of the EDGAR system in a given year, and zero otherwise. Columns (1) and (2) estimate our main difference-in-differences regression
using alternative measures of stock price crash risk. DUVOL is the down-to-up volatility, measured as the log of the ratio of the standard deviation of
weekly excess returns for the “down-week” sample to standard deviation of weekly excess returns for the “up-week” sample over the fiscal year.
ESIGMA is the extreme sigma, measured as the negative of the worst deviation of firm-specific weekly returns from the average firm-specific weekly
return divided by the standard deviation of firm-specific weekly returns in a fiscal year. Column (3) reports our main difference-in-differences
regression results but exclude firms assigned to Group CF-01, which contains “transitional” filers that volunteered to file electronically prior to
the mandatory phase-in of the EDGAR system in April 1993. Column (4) reports our main difference-in-differences regression results but exclude firms
assigned to Groups CF-01 to CF-04, during which filings are electronically filed but are available at a cost, which may limit the accessibility of these
filings. In Column (5), we exclude firms that go public after January 31, 1993, to eliminate the possibility that the timing of IPOs could be endogenous
to EDGAR implementation. Column (6) include additional fixed effects. All variables are as defined in Appendix A. The sample period covers 1990
through 1998. All columns control for firm and year fixed effects. Robust standard errors clustered at the firm level are reported in parentheses.
Coefficients marked with *, **, and *** are significant at 10%, 5%, and 1%, respectively.
| associated with EDGAR((cid:0) 2) and EDGAR((cid:0) |     |     |     |     |     |     |
| -------------------------------------------------- | --- | --- | --- | --- | --- | --- |
1) are statistically insignificant and that the coefficients associated with EDGAR(0), EDGAR
(+1), and EDGAR(2+) are positive and statistically significant. These findings suggest that there are no significant differences in firm-
level crash risk up to two years before the adoption of EDGAR, consistent with the parallel trend assumption being satisfied. Overall,
the evidence provided in this section suggests that our results are not driven by omitted variables related to nonlinear forms of our
control variables.
4.4. Additional robustness checks
We check the robustness of our main results in the following ways. First, we examine whether our results are robust to using
alternative measures of stock price crash risk—namely, down-to-up volatility (DUVOL) and the extreme sigma (EXSIGMA) mentioned
in Section 3.2. Columns (1) and (2) of Table 5 present the estimation results from difference-in-differences regressions on the effect of
EDGAR implementation on DUVOL and EXSIGMA. The coefficient estimates on EDGAR remain positive and significant in both col-
umns, suggesting that our main findings are robust to alternative measures of stock price crash risk. The level of economic magnitude is
also similar to those documented using our main crash risk measure. Specifically, we find that the shift to EDGAR filing is associated
with an increase of 8.0% (0.066/0.821) of one standard deviation in DUVOL and 4.8% (0.034/0.705) of one standard deviation in
ESIGMA.
Our second set of robustness checks focuses on specific groups in the pilot program where the treatment effects for these firms may
be different from those for the rest of the sample. In Column (3), we exclude firms assigned to Group CF-01, which contains “tran-
sitional” filers that volunteered to file electronically prior to the mandatory phasing in of the EDGAR system in April 1993. In Column
(4), we exclude firms that belong to the first four groups of the program because there is an interim period in which filings are
10

X. Ni et al. J o u r n a l o f C o r p o r a t e F i n a n c e 71(2021)102100
electronically filed but available at a cost, potentially limiting the accessibility of these filings.10 In Column (5), we exclude firms that
became public after January 31, 1993 to eliminate the possibility that the timing of IPOs could be endogenous to EDGAR imple-
mentation (Gao and Huang, 2020). Our main findings remain robust in all of these specifications.
Our last robustness test aims to further alleviate concerns surrounding omitted variables that are associated with unobservable
heterogeneities at different levels (e.g., Callen and Fang, 2015a; Piotroski et al., 2015). Specifically, we include i) state-by-year-fixed
effects to address time-varying heterogeneity across headquarters locations; ii) industry-by-year-fixed effects based on the three-digit
SIC industry to control for time-varying heterogeneity across industries (e.g., demand shocks) in the incentives of managers to hoard
bad news from the public; and iii) incorporation-by-year-fixed effects based on firms’ incorporation states to control time-varying
heterogeneity across state corporate laws (e.g., regulatory changes) that may affect corporate governance as well as managerial
bad news disclosure strategies (Karpoff and Wittry, 2018; Basu and Liang, 2019).
Column (6) presents the estimation results of our main difference-in-differences regressions with additional fixed effects. The
coefficient estimate on EDGAR remains positive and significant at the 1% level. The economic magnitude is similar to that documented
in the baseline model, implying that our main findings are robust to controlling for omitted variables related to time-variant local
economic conditions, industry conditions, and incorporating laws.11
5. EDGAR implementation and crash risk: Channel tests
The evidence thus far suggests that the implementation of EDGAR increases firms’ future stock price crash risk. As discussed in our
hypothesis development section, such an effect can be due to increased stock liquidity and/or an increased reliance on market re-
actions to disclosure. Because the two channels are not mutually exclusive, we develop a list of tests to study the two channels
separately.
5.1. Direct evidence on the stock liquidity channel
We start by conducting a path analysis to directly examine whether increased liquidity is a channel that leads to increased crash
risk. We choose to use a path analysis because it allows us to separately examine direct and indirect paths between EDGAR imple-
mentation and crash risk. Unlike regression analysis, which requires a dependent variable and a list of explanatory variables, path
analysis requires us to specify source variables, mediating variables, and outcome variables (e.g., Bebchuk et al., 2011) as well as to test
how the source variable (i.e., the adoption of EDGAR) affects an outcome variable (i.e., future stock price crash risk) by separating the
association between the source variable and outcome variable into a direct path between these two variables and an indirect path
through the mediating variable(i.e., stock liquidity) (e.g., Bhattacharya et al., 2012; Pevzner et al., 2015).
We first examine whether EDGAR implementation directly increases stock liquidity. We adopt two measures of stock liquidity that
are commonly used in the literature. ILLIQ is the Amihud mean-adjusted illiquidity measure (Amihud, 2002). A higher ILLIQ indicates
lower stock liquidity. TURNOVER is the annual average of the ratio of the monthly number of shares traded to the total number of
shares outstanding (Bartov and Bodnar, 1996). A higher TURNOVER indicates higher stock liquidity. We estimate the impact of EDGAR
implementation on these two liquidity measures using our main specification in Table 2 with the full set of control variables. Panel A of
Table 6 presents the estimation results. In the firm- and year-fixed effects specification, the coefficient estimates on ILLIQ (TURNOVER)
are negative (positive) and significant, suggesting that the implementation of EDGAR is associated with a significant increase in stock
liquidity.
Then, we conduct the path analysis by estimating a structural equation model that includes the following two regressions:
Crash i,t+1 =β 0 +β 1 ×EDGAR i,t +β 2 ×Liquidity i,t +Σ k β k Controls i,t +ε i,t+1 (4)
Liquidity i,t =λ 0 +λ 1 ×EDGAR i,t +Σ k λ k Controls i,t +ε i,t (5)
where the controls of Eqs. (4) and (5) are the same as those used in Eq. (2). The estimated value of β 2 ×λ 1 captures the effect of EDGAR
adoption on stock price crash risk through improved stock liquidity.
Panels B and C of Table 6 summarize the path analysis results. In Panel B, we use ILLIQ as a measure of stock liquidity. P[EDGARt,
ILLIQt] and P[ILLIQt, NCSKEWt+1] are the path coefficients between EDGARt and ILLIQt and between ILLIQt and NCSKEWt+1,
respectively. The ratio of the mediated path to the total path is 2.72%, indicating that increased stock liquidity measured by ILLIQ
explains 2.72% of the association between EDGAR adoption and stock price crash risk. We use TURNOVER as an alternative measure of
stock liquidity in Panel C, and the ratio of the mediated path to the total path increases to 7.90%. Both results are consistent with our
conjecture that the adoption of modern information technology increases managerial incentives to hoard bad news by increasing stock
liquidity.
10 When the EDGAR system first got started, corporate filings on EDGAR were available electronically through Mead Data Central, a commercial
data vendor, which provided access to the information for a fee. Since January 17, 1994, all electronic EDGAR filings became freely available online
via a National Science Foundation grant to New York University (Gao and Huang, 2020).
11 Finally, in untabulated results, we also show the robustness of our results i) at the quarterly level and ii) to using various fixed effects rather than
control variables to control for heterogeneity across firms.
11

X. Ni et al.                                                                                                                                                                    J  o  u r  n  a l  o  f  C  o  r p  o  r a  t e  F  i n  a n  c  e 71(2021)102100
Table 6
EDGAR implementation and stock liquidity.
Panel A. The effect of EDGAR implementation on stock liquidity
|     | ILLIQ  |     |     | TURNOVER   |     |
| --- | ------ | --- | --- | ---------- | --- |
|     | (1)    |     |     | (2)        |     |
(cid:0)
| EDGARt   | 0.455**   |     |     | 0.009***           |     |
| -------- | --------- | --- | --- | ------------------ | --- |
|          | (0.188)   |     |     | (0.002)            |     |
| NCSKEWt  | 0.027     |     |     | (cid:0) 0.002***   |     |
|          | (0.053)   |     |     | (0.000)            |     |
| DTURNt   | 3.490***  |     |     | 0.467***           |     |
|          | (0.472)   |     |     | (0.007)            |     |
(cid:0)
| SIGMAt  | 5.053*     |     |     | 0.083***           |     |
| ------- | ---------- | --- | --- | ------------------ | --- |
|         | (2.840)    |     |     | (0.022)            |     |
| RETt    | 22.607***  |     |     | (cid:0) 0.742***   |     |
|         | (6.483)    |     |     | (0.055)            |     |
(cid:0)
| SIZEt  | 0.792***       |     |     | 0.037***   |     |
| ------ | -------------- | --- | --- | ---------- | --- |
|        | (0.123)        |     |     | (0.002)    |     |
| MTBt   | (cid:0) 0.013  |     |     | 0.001***   |     |
|        | (0.019)        |     |     | (0.000)    |     |
(cid:0)
| LEVt     | 1.638***       |     |     | 0.068***        |     |
| -------- | -------------- | --- | --- | --------------- | --- |
|          | (0.515)        |     |     | (0.005)         |     |
| ROAt     | 0.153          |     |     | (cid:0) 0.005   |     |
|          | (0.343)        |     |     | (0.005)         |     |
| ACCMt    | (cid:0) 0.249  |     |     | 0.036***        |     |
|          | (0.394)        |     |     | (0.005)         |     |
| Firm FE  |                | Y   |     | Y               |     |
| Year FE  |                | Y   |     | Y               |     |
| N        | 27,588         |     |     | 27,599          |     |
| Adj_R2   | 0.171          |     |     | 0.796           |     |
Panel B: Path analysis on ILLIQ
|                       |     |     | Coefficient  |     | t-statistic   |
| --------------------- | --- | --- | ------------ | --- | ------------- |
|                       |     |     | (1)          |     | (2)           |
| R[EDGARt, NCSKEWt+1]  |     |     | 0.049**      |     | 2.40          |
Direct Path
| P[EDGARt, NCSKEWt+1]  |     |     | 0.048***  |     | 2.34  |
| --------------------- | --- | --- | --------- | --- | ----- |
| Percentage            |     |     | 97.28%    |     |       |
Referee
Mediated Path
|                       |     |                 | (cid:0)                 |     | (cid:0)       |
| --------------------- | --- | --------------- | ----------------------- | --- | ------------- |
| P[EDGARt, ILLIQt]     |     |                 | 0.417***                |     | 3.04          |
| P[ILLIQt, NCSKEWt+1]  |     |                 | (cid:0) 0.003***        |     | (cid:0) 3.34  |
| Total mediated path   |     | 0.001 (=(cid:0) | 0.417 ×(cid:0) 0.003)   |     |               |
| Percentage            |     |                 | 2.72%                   |     |               |
Panel C: Path analysis on TURNOVER
|                       |     |     | Coefficient  |     | t-statistic   |
| --------------------- | --- | --- | ------------ | --- | ------------- |
|                       |     |     | (1)          |     | (2)           |
| R[EDGARt, NCSKEWt+1]  |     |     | 0.049**      |     | 2.40          |
Direct Path
| P[EDGARt, NCSKEWt+1]  |     |     | 0.045**  |     | 2.21  |
| --------------------- | --- | --- | -------- | --- | ----- |
| Percentage            |     |     | 92.10%   |     |       |
Mediated Path
| P[EDGARt, TURNOVERt]     |     |                         | 0.003***  |     | 3.27  |
| ------------------------ | --- | ----------------------- | --------- | --- | ----- |
| P[TURNOVERt, NCSKEWt+1]  |     |                         | 1.107***  |     | 9.01  |
| Total mediated path      |     | 0.003 (=0.003 ×1.107)   |           |     |       |
| Percentage               |     |                         | 7.90%     |     |       |
This table presents the results of our additional analysis on the channels through which EDGAR imple-
mentation affects future stock price crash risk. Panel A reports the effect of EDGAR implementation on stock
liquidity using difference-in-difference regressions around staggered EDGAR implementation. EDGAR is an
indicator variable that equals one if a firm is affected by the implementation of the EDGAR system in a given
year, and zero otherwise. ILLIQ is the annual average of the Amihud (2002) illiquidity measure and TURN-
OVER is the annual average of the ratio of the monthly number of shares traded to the total number of shares
outstanding. Panel B reports path analyses of the relation between EDGAR implementation and stock price
crash risk, a direct link, and a link mediated by stock liquidity measured by ILLIQ. Panel C reports path
analyses of the relation between EDGAR implementation and stock price crash risk, a direct link, and a link
12

X. Ni et al.                                                                                                                                                                    J  o  u r  n  a l  o  f  C  o  r p  o  r a  t e  F  i n  a n  c  e 71(2021)102100
mediated by stock liquidity measured by TURNOVER. R[] indicates regression coefficients and P[] indicates path coefficients. All variables are as
defined in Appendix A. The sample period covers 1990 through 1998. All columns control for firm and year fixed effects. Robust standard errors
clustered at the firm level are reported in parentheses. Coefficients marked with *, **, and *** are significant at 10%, 5%, and 1%, respectively.
Table 7
The effects on earnings response coefficients.
|              | CARt       | CARt   |
| ------------ | ---------- | ------ |
|              | (1)        | (2)    |
| EDGARt*SUEt  | 0.266**    |        |
(0.109)
EDGAR((cid:0)
| 2)*SUEt   |     | 0.188    |
| --------- | --- | -------- |
(0.236)
| EDGAR((cid:0) 1)*SUEt   |     | 0.092    |
| ----------------------- | --- | -------- |
(0.268)
| EDGAR(0)*SUEt   |     | 0.227    |
| --------------- | --- | -------- |
(0.260)
| EDGAR(+1)*SUEt   |     | 0.091    |
| ---------------- | --- | -------- |
(0.303)
| EDGAR(2+)*SUEt   |     | 0.315***    |
| ---------------- | --- | ----------- |
(0.119)
| EDGARt  | (cid:0) 0.001    |     |
| ------- | ---------------- | --- |
(0.001)
| EDGAR((cid:0) 2)t   |     | (cid:0) 0.002    |
| ------------------- | --- | ---------------- |
(0.002)
| EDGAR((cid:0) |     | (cid:0)  |
| ------------- | --- | -------- |
| 1)t           |     | 0.000    |
(0.002)
| EDGAR(0)t   |     | 0.001    |
| ----------- | --- | -------- |
(0.002)
| EDGAR(+1)t   |     | (cid:0) |
| ------------ | --- | ------- |
0.002
(0.002)
| EDGAR(2+)t   |     | (cid:0) 0.003    |
| ------------ | --- | ---------------- |
(0.002)
| SUEt                | 1.061***  | 1.041***   |
| ------------------- | --------- | ---------- |
|                     | (0.071)   | (0.074)    |
| Controls            | N         | N          |
| Firm FE             | Y         | Y          |
| Year-by-Quarter FE  | Y         | Y          |
| N                   | 42,450    | 42,450     |
| Adj_R2              | 0.047     | 0.047      |
This table estimates the effect of modern information technology on earnings response
coefficients (ERC) using difference-in-differences regressions around staggered EDGAR
implementation. CAR is the three-day cumulative market-adjusted abnormal returns
around quarterly earnings announcements. SUE is the standardized unexpected earnings
defined as actual earnings per share minus expected earnings per share, proxied by the
median value of analyst forecasts based on estimates in the 90 days prior to the earnings
announcement date, scaled by the closing price at the end of the quarter. EDGAR is an
indicator variable that equals one if a firm is affected by the implementation of the EDGAR
| system in a given quarter, and zero otherwise. EDGAR((cid:0) | 2) (EDGAR((cid:0) |     |
| ------------------------------------------------------------ | ----------------- | --- |
1)) is an indicator
variable that equals one if a firm will implement EDGAR in two (one) quarters, and zero
otherwise. EDGAR(0) is an indicator variable that equals one if a firm implements EDGAR
this quarter, and zero otherwise. EDGAR(+1) (EDGAR(2+)) is an indicator variable that
equals one if it is one (two) quarter(s) after a firm is affected by the implementation of the
EDGAR system, and zero otherwise. The sample period covers from the first quarter of 1990
to the last quarter of 1998. All columns control for firm and year-by-quarter fixed effects.
Robust standard errors clustered at the firm level are reported in parentheses. Coefficients
marked with *, **, and *** are significant at 10%, 5%, and 1%, respectively.
5.2. Direct evidence on the earnings response channel
In this section, we further examine whether investors’ increased reliance on and market reactions to corporate disclosures is
another channel that creates incentives to hoard bad news. To measure market reactions to corporate disclosures, we focus on the
earnings response coefficient (ERC), which is theoretically defined as “a change in the price induced by a one-dollar change in current
earnings” (Collins and Kothari, 1989). Empirically, ERC is measured as the slope coefficient in the linear regression between stock
returns on unexpected earnings (Markowitz, 1952). We estimate the following difference-in-differences regression using a sample of
quarterly earnings announcements:
13

X. Ni et al. J o u r n a l o f C o r p o r a t e F i n a n c e 71(2021)102100
CAR i,t =β 0 +β 1 ×EDGAR i,t +β 2 ×EDGAR i,t ×SUE i,t +β 3 SUE i,t +μ i +ε t (6)
where CAR is the three-day cumulative market-adjusted returns around quarterly earnings announcements. SUE is the standardized
unexpected earnings defined as actual earnings per share minus expected earnings per share, proxied by the median value of analyst
forecasts based on estimates in the 90 days prior to the earnings announcement date, scaled by the closing price at the end of the
quarter (Livnat and Mendenhall, 2006). The coefficient estimate on SUE is, therefore, the earnings response coefficient (ERC). The
interaction term between EDGAR and SUE is the incremental effect of EDGAR implementation on ERC. We further include firm- and
year-by-quarter-fixed effects in the model so that we are estimating within-firm variation in ERC due to EDGAR implementation.
Table 7 reports the estimation results. The coefficient estimate on the interaction term between EDGAR and SUE in Column (1) is
positive and significant, suggesting that investors respond more strongly and in a more timely manner to earnings surprises after
EDGAR implementation. We next allow the effects of EDGAR implementation to vary over time by including a series of indicator
variables to decompose the effect of EDGAR into quarters relative to actual implementation. Empirically, we estimate the same
difference-in-differences regression but replace EDGAR with the following indicator variables: EDGAR((cid:0) 2), EDGAR((cid:0) 1), EDGAR(0),
EDGAR(+1), and EDGAR(2+). These five variables are indicator variables set to one if the firm (1) will adopt EDGAR in two quarters,
(2) will adopt EDGAR in one quarter, (3) adopts EDGAR in the current quarter, (4) adopted EDGAR in the previous quarter, or (5)
adopted EDGAR two quarters ago. Column (2) of Table 7 presents the estimation results. The coefficient estimate on the interaction
terms between EDGAR and SUE only becomes positive and statistically significant two quarters after the implementation of EDGAR,
suggesting that investors adapt to new information technologies and that the earnings response coefficients increase over time.
Overall, the evidence from Table 7 suggests that the implementation of modern information technologies does increase investors’
reliance on and market reactions to disclosures, which exacerbates the incentives for managers to hoard bad news.
5.3. Cross-sectional analysis
We now exploit cross-sectional variation in the impact of the implementation of EDGAR on crash risk to i) shed additional light on
the underlying channels and ii) further alleviate concerns regarding omitted variables. If the proposed mechanisms explain our un-
derlying results, we should observe in the cross-section that the effect of the implementation of EDGAR on crash risk is stronger among
firms that are more affected by this new information dissemination technology. In addition, for any omitted variables to explain our
results, they must be uncorrelated with the control variables and able to explain the cross-sectional pattern.
5.3.1. Cross-sectional variation based on ex ante firm characteristics
We start by testing whether certain firms that should be more affected by the implementation of EDGAR experience a greater
increase in crash risk by focusing on several ex ante firm characteristics. Because our identification strategy exploits the staggered
phase-in of the EDGAR system across four years, a firm can be a treatment firm in one shock but a control firm in other shocks. This
creates an empirical challenge for the cross-sectional tests that rely on ex ante firm characteristics, which we illustrate in the footnote.12
To overcome this challenge, we create a “stacked” cohort sample following prior studies (e.g., Gormley and Matsa, 2011, 2016; Gao
and Huang, 2020). Specifically, we treat each EDGAR implementation as a separate shock cohort and retain firm-year observations in
the treatment and control groups three years before and after each EDGAR implementation event. Within each cohort, we can identify
the t–1 characteristics of each firm and test for heterogeneity based on these characteristics (Gormley and Matsa, 2016). Following Gao
and Huang (2020), we define treatment firms as those that switched from being a non-filer to an EDGAR filer in that month. Control
firms are firms that do not switch in that month or in the 12 months before or 12 months after. We then stack the ten cohorts and
estimate the following cross-sectional difference-in-differences regression:
Crash i,c,t+1 =γ 0 EDGAR i,t +γ 1 EDGAR i,t ×X i,c +γ 2 X i,c +τ t ×ω c +μ i ×ω c +ε it (7)
where Xic is one of several variables used to identify cross-sectional differences, the selection of which is based on t-1 characteristics for
each firm in each cohort. In the spirit of Angrist and Pischke (2009) and Gormley and Matsa (2011, 2014, 2016), we deliberately do not
control for any time-varying variables in these regressions because these control variables are likely also affected by EDGAR imple-
mentation and will confound estimates of the variable of interest. Instead, we include high-degree-fixed effects such as firm-by-cohort-
fixed effects (μ i ×ω c) to control for time-invariant unobserved heterogeneity across firms that could also explain their selection into a
specific cohort, and we include year-by-cohort-fixed effects (τ t ×ω c) to control for time-varying heterogeneity across years. The firm-
level characteristics (Xic) are absorbed by those fixed effects and therefore will not be reported in the table. Including these fixed effects
12 We explain why we cannot fix a unique t-1 value for the cross-sectional variables using the following example. Suppose firm A is in the CF-01
group (April 26, 1993) and firm B is in the CF-07 group (May 1995). When firm A is treated in 1993, the value of the cross-sectional variable should
be “locked” to its pre-treatment value in 1992 in the post-treatment period. The problem is that no matter how we assign the value of this cross-
sectional variable for control firms, we will introduce bias into the estimation. Under a traditional single shock framework, the value of this cross-
sectional variable is its value in 1992 for both treatment and control firms in the post-treatment periods. However, when there are multiple shocks as
in our identification strategy, control firms will also be treated in the future periods. In our example, firm B becomes treated in 1995 while firm A is
still in the post-treatment period. Because the value of the cross-sectional variable never changes, we are biasing the estimation by comparing the
value of this variable in 1992 with the value of this variable in 1994. We, therefore, have to use a staggered cohort approach (e.g., Gormley and
Matsa, 2011, 2016; Gao and Huang, 2020).
14

X. Ni et al. J o u r n a l o f C o r p o r a t e F i n a n c e 71(2021)102100
Table 8
Cross-sectional variation based on the ex-ante firm characteristics.
NCSKEWt+1 NCSKEWt+1
(1) (2)
EDGARt 0.080*** 0.144***
(0.026) (0.030)
EDGARt*ILLIQt 0.002*
(0.001)
EDGARt*TURNOVERt (cid:0) 0.618***
(0.155)
Year-by-Cohort FE Y Y
Firm-by-Cohort FE Y Y
N 87,283 86,696
Adj_R2 0.018 0.018
This table reports the cross-sectional effect of modern information technology on stock price crash
risk concerning various stock liquidity measures. Regressions are estimated using difference-in-
differences regressions around staggered EDGAR implementation. NCSKEW is the negative coef-
ficient of skewness of weekly excess return, measured as the negative of third moments of weekly
excess return scaled by the cubed standard deviation of daily excess return in a fiscal year. EDGAR
is an indicator variable that equals one if a firm is affected by the implementation of the EDGAR
system in a given year, and zero otherwise. ILLIQ is the annual average of the Amihud (2002)
illiquidity measure and TURNOVER is the annual average of the ratio of the monthly number of
shares traded to the total number of shares outstanding. The sample period covers 1990 through
1998. All columns control for year-by-cohort and firm-by-cohort fixed effects. Robust standard
errors clustered at the firm level are reported in parentheses. Coefficients marked with *, **, and
*** are significant at 10%, 5%, and 1%, respectively.
is more conservative than using simple firm- and year-fixed effects because they allow the heterogeneities to vary across cohorts
(Gormley and Matsa, 2011).
If an increase in stock liquidity is a channel through which EDGAR implementation affects stock price crash risk, we would expect
the impact of EDGAR implementation to be stronger among firms that are more likely to benefit from an increase in stock liquidity
through a better information environment. Empirically, we use the same stock liquidity measures as those used in Section 5.1 and
create interaction variables between these measures and the EDGAR indicator to examine their joint effects on future stock price crash
risk. Columns (1) and (2) of Table 8 present the estimation results.
The coefficient estimate on the interaction term between EDGAR and ILLIQ is positive and significant, while the coefficient estimate
on the interaction term between EDGAR and TURNOVER is negative and significant, implying that firms with lower ex ante stock
liquidity are more affected by the implementation of EDGAR. These results suggest that firms with ex ante, more illiquid stocks
experience a greater increase in stock price crash risk, consistent with the conjecture above.
5.3.2. Cross-sectional variation based on the ex post changes in the channel variables
Our second set of cross-sectional tests exploits the actual changes in stock liquidity and ERC. If improvements in stock liquidity and
investors’ reliance on disclosures are the underlying channels, we expect the impact of EDGAR implementation on stock price crash
risk to be stronger among firms with the greatest increase in these variables. ΔILLIQ, ΔTURNOVER, and ΔERC measure the change in
each variable each year.13 Because this test utilizes the annual changes for each of these variables and the values are different each
year, we are able to estimate the effects in the main sample.14
Table 9 presents the estimation results. We first examine changes in stock liquidity measured by ΔILLIQ and ΔTURNOVER in
Columns (1) and (2). The coefficient estimates on the interaction terms between EDGAR and ΔILLIQ (EDGAR and ΔTURNOVER) are
negative (positive) and significant, suggesting that firms that experienced a greater increase in stock liquidity due to the imple-
mentation of EDGAR have a greater increase in crash risk. Column (3) documents similar results on ΔERC. The coefficient estimate on
the interaction term between EDGAR x ΔERC is positive and significant, suggesting that managers of firms with a greater improvement
in ERC engage in more bad news hoarding and that the effect of EDGAR implementation on future stock price crash risk is thus stronger
in these firms.
Overall, the results in Table 9 suggest that firms that experienced a greater increase in i) stock liquidity and ii) investors’ reliance on
and market reactions to disclosures have a greater increase in crash risk. The combined evidence from Tables 7 to 9 in Section 5
13 We calculate an annual firm-level ERC for both pre- and post-EDGAR implementation period using quarterly earnings announcements. Spe-
cifically, for each firm in our sample, we regress 3-day cumulative abnormal returns around the quarterly earnings announcements (3-day CARs) on
the standardized unexpected earnings (SUE). We follow Livnat and Mendenhall (2006) and define SUE as actual EPS minus the analyst consensus
estimate, scaled by the closing price at the end of the quarter.
14 Note that the cross-sectional tests in Section 5.3.1 are conducted on a stacked sample in order to capture the values of each variable at the pre-
shock level.
15

X. Ni et al.                                                                                                                                                                    J  o  u r  n  a l  o  f  C  o  r p  o  r a  t e  F  i n  a n  c  e 71(2021)102100
Table 9
Cross-sectional variation based on the ex-post changes in the channel variables around the timing of EDGAR implementation.
|                | NCSKEWt+1          | NCSKEWt+1  | NCSKEWt+1   |
| -------------- | ------------------ | ---------- | ----------- |
|                | (1)                | (2)        | (3)         |
| EDGARt         | 0.018              | 0.015      | 0.052       |
|                | (0.036)            | (0.036)    | (0.047)     |
| EDGARt*ΔILLIQ  | (cid:0) 0.003*     |            |             |
(0.002)
| EDGARt*ΔTURNOVER   |     | 0.459**     |     |
| ------------------ | --- | ----------- | --- |
(0.195)
| EDGARt*ΔERC    |     |     | 0.040*     |
| -------------- | --- | --- | ---------- |
(0.023)
| Controls  | Y       | Y       | Y       |
| --------- | ------- | ------- | ------- |
| Firm FE   | Y       | Y       | Y       |
| Year FE   | Y       | Y       | Y       |
| N         | 17,136  | 17,120  | 10,835  |
| Adj_R2    | 0.086   | 0.086   | 0.080   |
This table reports the cross-sectional effect of modern information technology on stock price crash risk concerning variation in the in-
crease in stock liquidity and ERC. Regressions are estimated using difference-in-differences regressions around staggered EDGAR
implementation. NCSKEW is the negative coefficient of skewness of weekly excess return, measured as the negative of third moments of
weekly excess return scaled by the cubed standard deviation of daily excess return in a fiscal year. EDGAR is an indicator variable that
equals one if a firm is affected by the implementation of the EDGAR system in a given year, and zero otherwise. ΔILLIQ is the ILLIQ in the
year after the EDGAR implementation minus ILLIQ in the year before the EDGAR implementation. ΔTURNOVER is the TURNOVER in the
year after the EDGAR implementation minus TURNOVER in the year before the EDGAR implementation. ΔERC is the ERC in the year after
the EDGAR implementation minus ERC in the year before the EDGAR implementation. Other variable definitions are provided in
Appendix A. The sample period covers 1990 through 1998. All columns control for year-by-cohort and firm-by-cohort fixed effects.
Robust standard errors clustered at the firm level are reported in parentheses. Coefficients marked with *, **, and *** are significant at
10%, 5%, and 1%, respectively.
supports the increased incentives to hoard bad news as the underlying channel that drives the positive relation between EDGAR
implementation and future crash risk.
6. Conclusion
Exploiting the staggered implementation of the EDGAR system from 1993 to 1996 as shocks to information dissemination tech-
nologies, we document that the implementation of modern information technology is associated with an increased stock price crash
risk. This result is robust to various model specifications, sample constructions, and alternative measures. We provide supplemental
evidence that the documented effect occurs through two channels: an increase in the underlying stock liquidity and an increase in
investors’ reliance on and market reactions to corporate disclosures, both of which increase corporate managers’ incentives to hoard
bad news. The former channel of improved liquidity draws transient institutional investors, who emphasize short-term performance.
The second channel of increased reliance on and market reactions to disclosure increases the marginal benefits of bad news hoarding.
In sum, our paper suggests that despite the many benefits brought by modern information technologies, one should be cautious about
their effects on managers’ incentives to hoard bad news.
Acknowledgements
Ni acknowledges financial support from the National Natural Science Foundation of China (No.71802170), the Fundamental
Scientific Center for Econometric Modeling and Economic Policy Studies, National Science Foundation of China (No. 71988101), and
the Key Laboratory of Econometrics (Xiamen University), Ministry of Education. Yin acknowledges financial support from the Frank H.
Jellinek Jr. Endowed Assistant Professor Chair. We especially thank an anonymous referee for valuable comments that help us
significantly improve the paper. All errors are our responsibility.
Appendix A. Variable definitions
Variables  Definition
Crash Risk
Measures
The negative coefficient of skewness of weekly excess return, measured as the negative of third moments of weekly excess return scaled by the
NCSKEW
cubed standard deviation of daily excess return in a fiscal year.
The down-to-up volatility, measured as the log of the ratio of the standard deviation of weekly excess returns for the “down-week” sample to
DUVOL  the standard deviation of weekly excess returns for the “up-week” sample over the fiscal year.
(continued on next page)
16

X. Ni et al.                                                                                                                                                                    J  o  u r  n  a l  o  f  C  o  r p  o  r a  t e  F  i n  a n  c  e 71(2021)102100
(continued)
Variables  Definition
ESIGMA  The extreme sigma, measured as the negative of the worst deviation of firm-specific weekly returns from the average firm-specific weekly
return divided by the standard deviation of firm-specific weekly returns in a fiscal year.
Main Measure
EDGAR  An indicator variable that equals one if a firm is affected by the implementation of the EDGAR system in a given year, and zero otherwise.
Control Variables – All Regressions
The de-trended stock turnover, measured as the average monthly share turnover over the current fiscal year period (TURNOVER) minus the
DTURN  average monthly share turnover over the previous fiscal year period, where monthly share turnover is calculated as the monthly trading
volume divided by the total number of shares outstanding during the month.
SIGMA  Firm-specific stock return volatility, measured as the standard deviation of firm-specific weekly returns over the fiscal year period.
RET  Firm-specific stock return, the average of firm-specific weekly returns over the fiscal year period.
SIZE  Firm size, the natural log of total assets (AT).
MTB  Market-to-book ratio, the ratio of the market value of equity (PRCC_F ×CSHO) to the book value of equity (CEQ).
LEV  Long-term leverage, the ratio of long-term debt (DLTT) to total assets (AT).
ROA  Return on assets, the ratio of net income (NI) to total assets (AT).
Accounting quality, the prior three years’ moving sum of the absolute value of discretionary accruals, where discretionary accruals are
ACCM
estimated from the modified Jones model (Dechow et al., 1995), as shown below.
Other Variables
An indicator variable that equals one if it is two years before a firm is affected by the implementation of the EDGAR system, and zero
EDGAR((cid:0) 2)
otherwise.
EDGAR((cid:0)
1)  An indicator variable that equals one if it is one year before a firm is affected by the implementation of the EDGAR system, and zero otherwise.
An indicator variable that equals one if it is the year in which a firm is affected by the implementation of the EDGAR system, and zero
EDGAR(0)
otherwise.
EDGAR(+1)
An indicator variable that equals one if it is one year after a firm is affected by the implementation of the EDGAR system, and zero otherwise.
EDGAR(2+)
An indicator variable that equals one if it is two years after a firm is affected by the implementation of the EDGAR system, and zero otherwise.
Annual average of the Amihud (2002) illiquidity measure, measured as the absolute value of the daily stock returns divided by trading
ILLIQ
volume in dollar amounts multiplied by 1,000,000 in the fiscal year.
TURNOVER  The ratio of the total number of shares traded to the number of shares outstanding.
The standardized unexpected earnings defined as actual earnings per share minus the expected earnings per share, proxied by the median
SUE  value of analyst forecasts based on estimates in the 90 days prior to the earnings announcement date, scaled by the closing price at the end of
the quarter.
ERC  Earnings Response Coefficient. It is measured as the slope coefficient in the linear regression between stock returns on unexpected earnings.
Appendix B. The schedule of the implementation of the EDGAR filing system
| Group No.  | Date              | Number of Affected Firms  |
| ---------- | ----------------- | ------------------------- |
| CF-01      | April 26, 1993    | 139                       |
| CF-02      | July 19, 1993     | 512                       |
| CF-03      | October 4, 1993   | 460                       |
| CF-04      | December 6, 1993  | 598                       |
| CF-05      | August 1994       | 791                       |
| CF-06      | November 1994     | 649                       |
| CF-07      | May 1995          | 691                       |
| CF-08      | August 1995       | 502                       |
| CF-09      | November 1995     | 184                       |
| CF-10      | May 1996          | 719                       |
Appendix C. Statistics of propensity score matching
This table presents statistics of propensity score matching. Panel A presents parameter estimates from the logistic model used to
estimate propensity scores for firms in the treatment and control groups. In Panel B, Column (1) presents the sample average of firm
characteristics in the treated group; Column (2) presents the sample average of firm characteristics in the control group; Column (3)
presents the sample-mean difference test between Columns (1) and (2); Column (4) presents the t-value of the sample-mean difference
test between Columns (1) and (2). Robust standard errors are reported in parentheses. Definitions of all these variables are provided in
Appendix A. Coefficients marked with *, **, and *** are significant at 10%, 5%, and 1%, respectively.
Panel A: Pre-match regression and post-match diagnostic regression
|     | Pre-match  | Post-match   |
| --- | ---------- | ------------ |
|     | (1)        | (2)          |
(cid:0)
| NCSKEW  | 0.040  | 0.055  |
| ------- | ------ | ------ |
(continued on next page)
17

X. Ni et al.                                                                                                                                                                    J  o  u r  n  a l  o  f  C  o  r p  o  r a  t e  F  i n  a n  c  e 71(2021)102100
(continued)
Panel A: Pre-match regression and post-match diagnostic regression
|        |     | Pre-match      |     | Post-match      |     |
| ------ | --- | -------------- | --- | --------------- | --- |
|        |     | (1)            |     | (2)             |     |
|        |     | (0.031)        |     | (0.050)         |     |
| DTURN  |     | 1.529***       |     | 0.441           |     |
|        |     | (0.375)        |     | (0.579)         |     |
| SIGMA  |     | (cid:0) 0.084  |     | (cid:0) 0.424   |     |
|        |     | (1.070)        |     | (1.634)         |     |
| RET    |     | 11.561***      |     | 4.236           |     |
|        |     | (3.475)        |     | (5.435)         |     |
| SIZE   |     | 0.028          |     | (cid:0) 0.001   |     |
|        |     | (0.018)        |     | (0.029)         |     |
(cid:0)
| MTB          |     | 0.021***  |     | 0.005    |     |
| ------------ | --- | --------- | --- | -------- | --- |
|              |     | (0.008)   |     | (0.013)  |     |
| LEV          |     | 0.018     |     | 0.053    |     |
|              |     | (0.150)   |     | (0.239)  |     |
|              |     | (cid:0)   |     | (cid:0)  |     |
| ROA          |     | 0.157     |     | 0.098    |     |
|              |     | (0.155)   |     | (0.239)  |     |
| ACCM         |     | 0.785***  |     | 0.086    |     |
|              |     | (0.138)   |     | (0.228)  |     |
| Cohort FE    |     | Y         |     | Y        |     |
| Industry FE  |     | Y         |     | Y        |     |
| State FE     |     | Y         |     | Y        |     |
| N            |     | 12,463    |     | 2842     |     |
| Pseudo_R2    |     | 0.084     |     | 0.012    |     |
Panel B: Post-match differences
|         | Treated        |     | Control        | Differences    | T-value       |
| ------- | -------------- | --- | -------------- | -------------- | ------------- |
|         | (N =1421)      |     | (N =1421)      |                |               |
|         | (1)            |     | (2)            | (3)            | (4)           |
| NCSKEW  | (cid:0) 0.112  |     | (cid:0) 0.071  | (cid:0) 0.041  | (cid:0) 1.00  |
| DTURN   | 0.001          |     | 0.000          | 0.001          | 0.48          |
| SIGMA   | 0.065          |     | 0.065          | 0.000          | 0.06          |
| RET     | (cid:0) 0.003  |     | (cid:0) 0.003  | 0.000          | 0.41          |
| SIZE    | 4.832          |     | 4.908          | (cid:0) 0.077  | (cid:0) 1.01  |
| MTB     | 2.886          |     | 2.713          | 0.173          | 1.28          |
(cid:0)
| LEV   | 0.204          |     | 0.204          | 0.000          | 0.04           |
| ----- | -------------- | --- | -------------- | -------------- | -------------- |
| ROA   | (cid:0) 0.003  |     | (cid:0) 0.001  | (cid:0) 0.003  | (cid:0) 0.38   |
| ACCM  | 0.225          |     | 0.226          | (cid:0) 0.001  | (cid:0) 0.17   |
References
Admati, A.R., Pfleiderer, P., 2009. The “Wall Street Walk” and shareholder activism: exit as a form of voice. Rev. Financ. Stud. 22 (7), 2645–2685.
Amihud, Y., 2002. Illiquidity and stock returns: cross-section and time-series effects. J. Financ. Mark. 5 (1), 31–56.
An, H., Zhang, T., 2013. Stock price synchronicity, crash risk, and institutional investors. J. Corp. Finan. 21, 1–15.
Andreou, P.C., Louca, C., Petrou, A.P., 2017. CEO age and stock price crash risk. Rev. Finan. 21 (3), 1287–1325.
Angrist, J.D., Pischke, J.S., 2009. Instrumental variables in action: sometimes you get what you need. In: Mostly Harmless Econometrics: An Empiricist’s Companion,
pp. 113–220.
Asthana, S., Balsam, S., 2001. The effect of EDGAR on the market reaction to 10-K filings. J. Account. Public Policy 20 (4–5), 349–372.
Asthana, S., Balsam, S., Sankaraguruswamy, S., 2004. Differential response of small versus large investors to 10-K filings on EDGAR. Account. Rev. 79 (3), 571–589.
Bartov, E., Bodnar, G.M., 1996. Alternative accounting methods, information asymmetry and liquidity: theory and evidence. Account. Rev. 397–418.
Basu, S., Liang, Y., 2019. Director–liability–reduction laws and conditional conservatism. J. Account. Res. 57 (4), 889–917.
Bebchuk, L.A., Cremers, K.M., Peyer, U.C., 2011. The CEO pay slice. J. Financ. Econ. 102 (1), 199–221.
Bertrand, M., Mullainathan, S., 2003. Enjoying the quiet life? Corporate governance and managerial preferences. J. Polit. Econ. 111 (5), 1043–1075.
Bhattacharya, N., Ecker, F., Olsson, P.M., Schipper, K., 2012. Direct and mediated associations among earnings quality, information asymmetry, and the cost of equity.
The Accounting Review 87 (2), 449–482.
Bird, A., Karolyi, S.A., Ruchti, T.G., Truong, P., 2021. More is less: publicizing information and market feedback. Rev. Finan. 25 (3), 745–775.
Blankespoor, E., 2019. The impact of information processing costs on firm disclosure choice: evidence from the XBRL mandate. J. Account. Res. 57 (4), 919–967.
Callen, J.L., Fang, X., 2015a. Religion and stock price crash risk. J. Financ. Quant. Anal. 169–195.
Callen, J.L., Fang, X., 2015b. Short interest and stock price crash risk. J. Bank. Financ. 60, 181–194.
Chang, X., Chen, Y., Zolotoy, L., 2017. Stock liquidity and stock price crash risk. J. Financ. Quant. Anal. 52 (4), 1605–1637.
Chang, Y.C., Hsiao, P.J., Ljungqvist, A., Tseng, K., 2021. Testing disagreement models. J. Financ. forthcoming.
Chen, J., Hong, H., Stein, J.C., 2001. Forecasting crashes: trading volume, past returns, and conditional skewness in stock prices. J. Financ. Econ. 61 (3), 345–381.
Chen, H., Cohen, L., Gurun, U., Lou, D., Malloy, C., 2020. IQ from IP: simplifying search in portfolio choice. J. Financ. Econ. 138 (1), 118–137.
18

X. Ni et al. J o u r n a l o f C o r p o r a t e F i n a n c e 71(2021)102100
Collins, D.W., Kothari, S.P., 1989. An analysis of intertemporal and cross-sectional determinants of earnings response coefficients. J. Account. Econ. 11 (2-3),
143–181.
Dechow, P.M., Sloan, R.G., Sweeney, A.P., 1995. Detecting earnings management. Accounting review 193–225.
Dimson, E., 1979. Risk measurement when shares are subject to infrequent trading. J. Financ. Econ. 7 (2), 197–226.
Easley, D., O’hara, M., 1987. Price, trade size, and information in securities markets. J. Financ. Econ. 19 (1), 69–90.
Edmans, A., 2009. Blockholder trading, market efficiency, and managerial myopia. J. Financ. 64 (6), 2481–2513.
Edmans, A., Manso, G., 2011. Governance through trading and intervention: a theory of multiple blockholders. Rev. Financ. Stud. 24 (7), 2395–2428.
Edmans, A., Fang, V.W., Zur, E., 2013. The effect of liquidity on governance. Rev. Financ. Stud. 26 (6), 1443–1482.
Fang, V.W., Tian, X., Tice, S., 2014. Does stock liquidity enhance or impede firm innovation? J. Financ. 69 (5), 2085–2125.
Gao, M., Huang, J., 2020. Informing the market: the effect of modern information technologies on information production. Rev. Financ. Stud. 33 (4), 1367–1411.
Glosten, L.R., Milgrom, P.R., 1985. Bid, ask and transaction prices in a specialist market with heterogeneously informed traders. J. Financ. Econ. 14 (1), 71–100.
Goldstein, I., Yang, S., Zuo, L., 2020. The real effects of modern information technologies (No. w27529). Research. Working Paper, National Bureau of Economic.
Gomez, E., 2020. The Effect of Mandatory Disclosure Dissemination on Information Asymmetry: evidence from the Implementation of the EDGAR System. Available at
SSRN 3577162. Working Paper.
Gormley, T.A., Matsa, D.A., 2011. Growing out of trouble? Corporate responses to liability risk. Rev. Financ. Stud. 24 (8), 2781–2821.
Gormley, T.A., Matsa, D.A., 2014. Common errors: how to (and not to) control for unobserved heterogeneity. Rev. Financ. Stud. 27 (2), 617–661.
Gormley, T.A., Matsa, D.A., 2016. Playing it safe? Managerial preferences, risk, and agency conflicts. J. Financ. Econ. 122 (3), 431–455.
Grossman, S.J., Stiglitz, J.E., 1980. On the impossibility of informationally efficient markets. Am. Econ. Rev. 70 (3), 393–408.
Guo, F., Lisic, L.L., Stuart, M.D., Wang, C., 2019. The impact of information technology on stock price crash risk: Evidence from the EDGAR implementation. Available
at SSRN 3223521.
Hodge, F.D., Kennedy, J.J., Maines, L.A., 2004. Does search-facilitating technology improve the transparency of financial reporting? Account. Rev. 79 (3), 687–703.
Holmstro¨m, B., Tirole, J., 1993. Market liquidity and performance monitoring. J. Polit. Econ. 101 (4), 678–709.
Hutton, A.P., Marcus, A.J., Tehranian, H., 2009. Opaque financial reports, R2, and crash risk. J. Financ. Econ. 94 (1), 67–86.
Jin, L., Myers, S.C., 2006. R2 around the world: new theory and new tests. J. Financ. Econ. 79 (2), 257–292.
Karpoff, J.M., Wittry, M.D., 2018. Institutional and legal context in natural experiments: the case of state antitakeover laws. J. Financ. 73 (2), 657–714.
Kim, J.B., Zhang, L., 2014. Financial reporting opacity and expected crash risk: evidence from implied volatility smirks. Contemp. Account. Res. 31 (3), 851–875.
Kim, J.B., Zhang, L., 2016. Accounting conservatism and stock price crash risk: firm-level evidence. Contemp. Account. Res. 33 (1), 412–441.
Kim, J.B., Li, Y., Zhang, L., 2011a. Corporate tax avoidance and stock price crash risk: firm-level analysis. J. Financ. Econ. 100 (3), 639–662.
Kim, J.B., Li, Y., Zhang, L., 2011b. CFOs versus CEOs: equity incentives and crashes. J. Financ. Econ. 101 (3), 713–730.
Kim, Y., Li, H., Li, S., 2014. Corporate social responsibility and stock price crash risk. J. Bank. Financ. 43, 1–13.
Kim, J.B., Wang, Z., Zhang, L., 2016. CEO overconfidence and stock price crash risk. Contemp. Account. Res. 33 (4), 1720–1749.
Kim, C., Wang, K., Zhang, L., 2019. Readability of 10-K reports and stock price crash risk. Contemp. Account. Res. 36 (2), 1184–1216.
Kyle, A.S., 1985. Continuous auctions and insider trading. Econometrica: J. Econometric Soc. 1315–1335.
Lai, S., Lin, C., Ma, X., 2020. RegTech adoption and the cost of capital. Working Paper.
Li, Y., Zhang, L., 2015. Short selling pressure, stock price behavior, and management forecast precision: evidence from a natural experiment. J. Account. Res. 53 (1),
79–117.
Liu, Y., 2019. Information Acquisition Costs and Misreporting: Evidence from the Implementation of EDGAR. Working Paper.
Livnat, J., Mendenhall, R.R., 2006. Comparing the post–earnings announcement drift for surprises calculated from analyst and time series forecasts. J. Account. Res.
44 (1), 177–205.
Markowitz, H., 1952. Portfolio selection. J. Financ. 7, 77–91.
Maug, E., 1998. Large shareholders as monitors: is there a trade-off between liquidity and control? J. Financ. 53 (1), 65–98.
Merton, R.C., 1987. A simple model of capital market equilibrium with incomplete information.
Ni, X., Peng, Q., Yin, S., Zhang, T., 2020. Attention! Distracted institutional investors and stock price crash. J. Corp. Finan. 64, 101701.
Pa´stor, L ˇ ., Stambaugh, R.F., 2003. Liquidity risk and expected stock returns. J. Polit. Econ. 111 (3), 642–685.
Pevzner, M., Xie, F., Xin, X., 2015. When firms talk, do investors listen? The role of trust in stock market reactions to corporate earnings announcements. J. Financ.
Econ. 117 (1), 190–223.
Piotroski, J.D., Wong, T.J., Zhang, T., 2015. Political incentives to suppress negative information: evidence from Chinese listed firms. J. Account. Res. 53 (2),
405–459.
Samuels, D., Taylor, D.J., Verrecchia, R.E., 2021. The economics of misreporting and the role of public scrutiny. J. Account. Econ. 71 (1), 101340.
Wall Street Journal, 1991. SEC Gets Closer to Electronic Filing. By Sandra Block.
Zhang, Y., Guan, Y., Kim, J.B., 2019. XBRL adoption and expected crash risk. J. Account. Public Policy 38 (1), 31–52.
19