RegTech Adoption and the Cost of Capital
Sandy Lai, Chen Lin, and Xiaorong Ma*
First draft: August 24, 2020
Current draft: April 26, 2022
Abstract
This paper studies the cost of capital effect of a major RegTech event: the staggered implementation of the
SEC’s EDGAR system in the period from 1993 to 1996. This event represents a largely exogenous shock
to corporate information dissemination technologies, resulting in a considerable reduction in information
acquisition costs for investors. Using a difference-in-differences research design, we show that the cost of
equity capital declines substantially after a firm switches from paper filing to mandatory electronic filing
in EDGAR. The effect is stronger for small firms and firms with low analyst coverage and low institutional
ownership. We identify three channels through which EDGAR affects a firm’s cost of capital: the liquidity,
risk-taking, and corporate governance channels. EDGAR implementation also improves a firm’s
investment efficiency significantly. We find evidence that the marginal value of a firm’s capital investment
and cash is higher during the post-EDGAR period.
JEL Classification: G30, G32, G34
Keywords: RegTech, information acquisition cost, cost of capital, liquidity, corporate governance,
EDGAR.
* Lai is with the College of Management, National Taiwan University. Email: sandylai@ntu.edu.tw. Lin is
with the Faculty of Business and Economics, the University of Hong Kong. Email: chenlin1@hku.hk. Ma is
with the Faculty of Business Administration, University of Macau. Email: rachelma@um.edu.mo. We are
grateful to the Management Science editors and two anonymous referees for valuable comments. Lai
acknowledges financial support from the Ministry of Science and Technology, Taiwan (Grant No. 107-
2410-H-002-038-MY3 and 110-2410-H-002-079-MY2) and the E.Sun Academic Award. The work
described in this paper was partially supported by grants from the Research Grants Council of the Hong
Kong Special Administration Region, China (Project No. HKU R7054-18 and T35/710/20R). Ma
acknowledges research support from the University of Macau (Grant No. SRG2019-00158-FBA and
MYRG2020-00259-FBA).
Electronic copy available at: https://ssrn.com/abstract=3683046

1. Introduction
The issue of how the adoption of new technologies impacts financial markets and capital allocation is
central to the financial economics literature. In particular, technology-enabled innovation in financial
regulations (or, more succinctly, ‘RegTech’ or regulatory technology) has greatly transformed the
regulatory environment within which companies operate. Against this backdrop, this study examines how
a recent RegTech event affects firms’ costs of capital and investment efficiency.
We focus on the staggered implementation of the Securities and Exchange Commission’s (SEC’s)
Electronic Data Gathering, Analysis, and Retrieval (EDGAR) system in the period from 1993to1996,
which is arguably the first major RegTech event in recent times. This new regulation requires firms to file
financial statements electronically via EDGAR rather than mailing paper copies directly to the SEC, as was
done previously.1 Earlier studies by Qi, Wu, and Haw (2000); Asthana and Balsam (2001); and Asthana,
Balsam, and Sankaraguruswamy (2004) collectively show that 10-K filings on EDGAR contain new
information and that trading volume not only increases around filing dates but trades also become more
informative after EDGAR adoption. Recent studies further show that EDGAR implementation and the
resultant reduction in the cost of accessing mandatory corporate filings lead to more private information
production by corporate outsiders (Gao and Huang 2020) and that fund managers generate abnormal returns
from processing information downloaded from the SEC’s EDGAR servers (Chen et al. 2020). These
findings are consistent with the argument that some investors are capable of processing public disclosures
into private information (Blankespoor, deHaan, and Marinovic 2020), and that the enhanced accessibility
of public disclosures from EDGAR stimulates more private information production.
Prior theoretical research provides insights on the potential impact of EDGAR implementation on
firms’ costs of capital. The literature on limited stock market participation (e.g., Merton 1987; Basak and
Cuoco 1998; Shapiro 2002) posits that only a restricted set of investors participate in trading any particular
1 The EDGAR system took almost ten years to develop and was a major effort by the SEC to facilitate investor access
to corporate financial information (SEC 1993).
1
Electronic copy available at: https://ssrn.com/abstract=3683046

stock because of the information cost investors must pay to become aware of a firm. Hence, a reduction in
information costs should broaden a firm’s investor base and reduce its cost of equity (Merton 1987).
The literature on information acquisition in competitive markets (e.g., Grossman and Stiglitz 1980;
Verrecchia 1982) suggests that a reduction in information acquisition costs induces more investors to
become informed, and because price aggregates informed traders’ information and partially reveals it, in
equilibrium, the stock price becomes more informative due to more informed trading. The increased
information in the market can reduce the estimation risk associated with investors’ assessments of the
stock’s future payoff, lowering its required rate of return (Barry and Brown 1985). Relatedly, Lambert,
Leuz, and Verrecchia (2007) also suggest that increased information about a firm reduces its assessed
covariances with other firms’ cash flows, moving its cost of equity closer to zero.
EDGAR implementation might also impact a firm’s governance processes and therefore its cost of
capital. First, enhanced stock price informativeness can strengthen the internal control mechanism by
making managerial compensation more tightly linked to firm performance and therefore motivate managers
to create value for the firm.2 Second, timely and cheaply available corporate financial information reduces
outside shareholders’ costs of monitoring managers’ actions. Ceteris paribus, enhanced managerial
incentives and reduced external monitoring costs should increase investors’ willingness to finance the firm
and reduce its cost of capital.
However, there are also opposing views on how a reduction in information acquisition costs may
affect a firm’s cost of capital. In particular, Easley and O’Hara (2004) argue that private information
represents an undiversifiable information risk for uninformed traders, for which, in equilibrium, they
demand compensation. The increased private information production by some agents after EDGAR
implementation can, therefore, give rise to greater information asymmetry and a higher cost of capital.
Furthermore, Blankespoor, Miller, and White (2014) find an overall increase in abnormal bid-ask spreads
and a decrease in abnormal trading volume (especially for small trades) around 10-K filings when firms
2 Frydman and Saks (2010) document that stock and stock option grants have represented a large part of executive
compensation since 1980. The value of these holdings is linked directly to stock prices.
2
Electronic copy available at: https://ssrn.com/abstract=3683046

started reporting in XBRL (eXtensible Business Reporting Language) format in 2009. Their results indicate
that although the XBRL mandate was intended by the SEC to reduce investors’ data collection and
processing costs, it might have increased information asymmetry among some traders. Overall, whether
and how EDGAR implementation affects a firm’s cost of capital is an open empirical question.
We highlight that not all RegTech events are the same. The initial investment in technology and
knowledge required to collect and analyze data reported in XBRL means that small investors are at a
disadvantage. Indeed, Blankespoor et al.’s (2014) evidence is consistent with large investors possessing
better skills and having more resources for learning and processing XBRL taxonomy. By contrast, it is
relatively straightforward to download filings from EDGAR for all investors alike, suggesting that small
investors might actually experience a greater reduction in information acquisition costs than large investors
given the difficulty and high cost involved in accessing SEC filings prior to EDGAR. In light of the
uniqueness of each RegTech event, it is useful to examine a setting other than XBRL to better understand
how differences in the rules and implementation of RegTech might affect corporate outcomes.
The working assumption of our study is that the staggered implementation of the SEC’s EDGAR
system represents a largely exogenous shock to corporate information dissemination technologies, which
plausibly leads to reduced information acquisition costs for investors. We provide evidence consistent with
this assumption. Prior to the implementation of the EDGAR system, all publicly listed firms had to submit
their filings to the SEC in paper format, and most investors could view these filings only in the SEC’s public
reference rooms located in Chicago, New York, and Washington, DC. Although some investors could
obtain selected corporate disclosures from data vendors, the access was incomplete and highly costly. The
SEC introduced the EDGAR system in February 1993 and mandated that all publicly listed firms begin
filing their mandatory corporate disclosures (such as 10-Ks and 10-Qs) electronically through EDGAR in
ten discrete groups, with each group phased in on a different date. The first group started electronic filing
in April 1993, and the last group started in May 1996.
Because the SEC randomly assigned firms to groups, the staggered inclusion of firms into the
EDGAR system allows us to employ a difference-in-differences (DiD) approach to compare the cost of
3
Electronic copy available at: https://ssrn.com/abstract=3683046

capital for a set of treated firms that had just switched to electronic EDGAR filing to a set of nonswitchers
(i.e., the control firms) during the period.3 This research design has two advantages. First, it can disentangle
the effect of a change in information costs on a firm’s cost of capital from other confounding factors. For
an omitted variable to bias our results, it has to affect the cost of capital of different groups of treated firms
at different times in accordance with their EDGAR phase-in schedule. In other words, factors unrelated to
the phase-in schedule will not confound our findings. Second, because the implementation of the EDGAR
system represents a largely exogenous shock unrelated to any strategic actions taken by firms, it precludes
the usual reverse causality concerns in empirical research on corporate outcomes.
We first examine the effect of the change to EDGAR filing on a firm’s cost of equity capital at the
quarterly frequency from Q2 1992 to Q2 1997. We find strong evidence that the transition from paper filing
to electronic filing in EDGAR reduces a firm’s cost of equity. Relative to control firms that experience no
change in their filing method during the period, the average new EDGAR filer experiences an economically
and statistically significant decline of 39.5 basis points in the annual cost of equity capital, which is
approximately 6.95% (6.42%) of its standard deviation (mean). The effect is even stronger for small firms
and those with low pre-EDGAR analyst following and low institutional ownership. These results are robust
to controlling for a host of firm characteristics and firm and year-quarter fixed effects.
We then investigate the channels through which the change to EDGAR filing affects a firm’s cost
of capital. The evidence points to three channels: liquidity, risk-taking, and corporate governance. Our
results show that a firm’s monthly Amihud’s illiquidity measure declines by 5% (approximately 5.56% of
its standard deviation) and the effective bid-ask spread declines by 16.8 basis points (approximately 7.29%
of its standard deviation) after EDGAR adoption. The results are broadly consistent with Merton (1987) in
that reduced information costs lead to more trading and liquidity in a stock. The findings are also consistent
with the argument that the increased accessibility of company information reduces information asymmetry
3 As discussed in more detail in Section 3.1, there were two incidences of nonrandom assignment: Firms participating
in EDGAR’s pilot program were assigned to the first group, and smaller firms were assigned to the last group to give
them more time to adjust to the new filing method. We exclude these two groups of firms from our empirical analysis.
4
Electronic copy available at: https://ssrn.com/abstract=3683046

and the adverse selection component in bid-ask spreads (Glosten and Milgrom 1985 and Huang and Stoll
1997). In addition, we find that firms become less risky after the transition to EDGAR filing. For example,
the expected default probability (based on the Merton distance to default model) declines by 0.08
percentage points on average, approximately 6.25% of its standard deviation, for EDGAR filers relative to
their control firms. We also find evidence that managers engage in less earnings management after their
mandatory EDGAR filing. This finding suggests that the enhanced accessibility of company information
for investors creates a disciplinary effect on managers, pointing to a governance role of RegTech.
Last, we examine the effect of EDGAR implementation on a firm’s investment efficiency. We
employ the methodology suggested by Masulis, Wang, and Xie (2009) to compare the contribution of one
extra dollar of capital expenditure and cash to firm value before and after a firm’s transition to EDGAR
filing. We find that a one-standard-deviation increase in the quarterly change in capital expenditure raises
EDGAR filing firms’ quarterly abnormal stock returns by approximately 1.5 percentage points relative to
control firms. Similarly, the marginal value of cash also increases significantly after a firm switches to
EDGAR filing.
We conduct several additional tests. We examine the parallel-trends assumption of our
identification strategy by conducting two tests. In the first, we show that the pre-EDGAR time dummies
are not significantly related to the cost of capital. In the second, we employ a pseudo-EDGAR
implementation schedule, set as two or four years prior to the actual schedule or, alternatively, as two years
after the actual schedule. We find insignificant EDGAR effects in all three cases. Furthermore, our main
research design follows a propensity-score matching (PSM) method to construct a sample of treated and
control firms that shared similar traits before EDGAR implementation and then employs a stacked DiD
regression model (in which all cohorts of treated and control firms are aligned by event time and stacked
together in one regression, following Cengiz, Dube, Lindner, and Zipperer 2019) to compare the outcome
variables for the two groups of firms. Repeating the same analysis using a general regression-based DiD
approach (following Armstrong, Balakrishnan, and Cohen 2012 and Gao and Huang 2020) or an event-
study DiD specifications (following Callaway and Sant’Anna 2021) yields similar results.
5
Electronic copy available at: https://ssrn.com/abstract=3683046

The paper proceeds as follows. Section 2 surveys the related literature. Data and variable
construction are described in Section 3. Section 4 documents the cost of the capital effect of EDGAR
implementation, and Section 5 discusses the transmission channels. Section 6 examines the impact of
EDGAR adoption on corporate investment efficiency. Robustness tests are in Section 7, and Section 8
concludes the paper.
2. Related Literature
Our paper contributes to the nascent literature examining the effect of RegTech on financial
markets and capital allocation. Qi, Wu, and Haw (2000) and Asthana and Balsam (2001) are among the
earliest studies showing that 10-K filings on EDGAR contain new information and investors trade more
aggressively on news revealed by those filings during the post-EDGAR period. Asthana, Balsam, and
Sankaraguruswamy (2004) further document a substantial increase in small trades after EDGAR adoption
and show that these trades are informative. Gao and Huang (2020) document an increase in private
information production by stock analysts and some individual investors post-EDGAR, resulting in an
overall increase in stock price informativeness. Goldstein, Yang, and Zuo (2020) find that the investment-
to-price sensitivity declines significantly after a firm changes to EDGAR filing. Unlike our paper, these
prior studies have not examined whether and how EDGAR adoption impacts a firm’s cost of capital. In
addition, we contribute to this strand of the literature by documenting a significant increase in the marginal
value of a firm’s capital investment and cash during the post-EDGAR period.4 Given the recent
international roll-outs of EDGAR-like systems (McClure, Shi, and Watts 2021), the findings from the
current study are also instructive to countries who are considering implementing such systems or are in the
process of doing so.
The SEC’s mandate in 2009 that requires financial statements to be filed using XBRL represents
another recent RegTech event. Dong et al. (2016) show that stock price synchronicity declines after XBRL
4 Our findings suggest that firms’ investment efficiency increases during the post-EDGAR period. It is noted that
although Goldstein et al. (2020) document a decrease in the post-EDGAR investment-Q sensitivity, they show that it
was a result of stock prices containing less new information to managers during the period.
6
Electronic copy available at: https://ssrn.com/abstract=3683046

adoption. Blankespoor, Miller, and White (2014) find evidence consistent with large investors (presumably
institutional investors) benefiting more than small investors (presumably retail investors) from the XBRL
mandate. Bhattacharya, Cho, and Kim (2018) show that among institutional investors, small traders benefit
more than large traders. The existing literature, however, finds mixed evidence regarding the cost of capital
effect of XBRL. For example, Blankespoor, Miller, and White (2014) document an overall increase in bid-ask
spreads (around 10-K filings) for XBRL adopters relative to control firms, but Li, Ni, and Lin (2012) find the
opposite resultthey show an increase in stock liquidity and a decrease in the cost of capital after a firm starts
XBRL reporting.5 Liu et al. (2014) and Chen et al. (2015) also document conflicting results for the XBRL
effect in China.6 Given these mixed findings, it is useful to examine EDGAR implementation as another
regulatory technology to better understand the market outcomes of changes in information costs.
We highlight that the information costs referenced throughout this paper are the same as disclosure
processing costs (consisting of awareness, acquisition, and integration costs) discussed in Blankespoor et
al. (2020). For small investors, all three types of disclosure processing costs are likely to decline after
EDGAR adoption. For large investors, disclosure acquisition and integration costs may also decline, albeit
to a lesser extent.7
Our work is also related to a large body of literature examining the determinants of the cost of
equity. The classic capital asset pricing model states that the cost of equity depends solely on a firm’s
exposure to the market portfolio. Subsequent studies identify additional relevant risk factors, such as
illiquidity risk (Amihud and Mendelson 1986), information risk (Easley and O’Hara 2004), and default risk
(Chava and Purnanandam 2010). In addition, to the extent that agency costs reduce shareholder wealth, any
internal or external control mechanisms that help mitigate agency problems should also reduce a firm’s cost
5 Blankespoor et al. (2014) and Li et al. (2012) differ in their sample construction and empirical methodologies. The former
exclude voluntary adopters from their sample due to concerns of self-selection bias and employ a DiD test methodology.
The latter include voluntary adopters in their sample and conduct all tests using pooled regression models.
6 Liu et al. (2014) show that the cost of capital increases after XBRL adoption, but Chen et al. (2015) find the opposite.
7 Given that stock analysts provide a wider and more accurate coverage of listed firms and that stock prices are more
informative post-EDGAR, disclosure integration (i.e., analysis) costs are likely to decline for both small and large
investors.
7
Electronic copy available at: https://ssrn.com/abstract=3683046

of equity (Shleifer and Vishny 1997). Our study adds to this strand of the literature by providing novel
empirical evidence that EDGAR adoptiona RegTech event providing investors free online access to
corporate filings substantially reduces a firm’s cost of equity via liquidity, risk-taking, and corporate
governance channels.
3. Data
3.1 The EDGAR system and its phase-in schedule
As discussed in the introduction, prior to the introduction of the EDGAR system investors could only view
mandatory corporate filings in the SEC’s public reference rooms in either paper or microfiche format.
Although a few data vendors offered access to selected SEC filings of selected firms to subscribers, the
overall charge was prohibitively high to many investors (Griffith 1988).8,9
In 1983, the SEC embarked on an initiative to develop an electronic disclosure system. A pilot
system started in May 1984 and concluded in July 1992. On February 23, 1993, the SEC issued rules to
mandate that all publicly listed domestic firms begin filing their mandatory corporate disclosures
electronically through EDGAR in ten discrete groups, with each group phased in on a different date (SEC
1993). The first group of firms began electronic filing in April 1993, and the final group started in May
1996. (See Appendix A for the published schedule.)
Gao and Huang (2020) and SEC documents (SEC, 1993 and Release No. 33-6944) indicate that
the SEC assignment to the ten EDGAR phase-in groups was random with the exception that voluntary filers
(who participated in the pilot program to file some or all of their filings electronically) were assigned to the
8 For example, Mead Data Central’s Nexis/Lexis data service and SEC Online offered full-text access to some
corporate filings. The former charged a monthly subscription fee of $125, plus a connection charge of $32 an hour,
plus $14 per filing, plus 2 cents per line of data for viewing or printing. The latter could be accessed via the DIALOG
data service, which charged a monthly subscription fee plus a flat fee of $120 per hour of connection time.
9 Subscription to abstracted information of some SEC filings was available from some data vendors. Investors could
access these data by paying a monthly subscription fee plus an online connection fee of approximately $45-$126 an
hour, plus $0.78-$17 per record printed offline or $0.68-$13 per record displayed online. As of 1992, Compustat
offered income and balance sheet data of selected firms on CD-ROMs and data on annual reports, 10K, 10Q, and
proxy statements at $9,000-$18,000 per year (http://www.bio.net/bionet/mm/ag-forst/1992-January/000187.html).
8
Electronic copy available at: https://ssrn.com/abstract=3683046

first group and that smaller firms were assigned to the final group to give them more time to adjust to the
new filing method. We therefore exclude the first and the last group of firms from our empirical analysis.
3.2 Estimating the cost of equity capital
We follow Hail and Leuz (2009) in using the simple average of estimates from four commonly used implied
cost of capital (ICC) models (Gebhardt, Lee, and Swaminathan 2001; Claus and Thomas 2001; Easton 2004;
and Ohlson and Juettner-Nauroth 2005) to proxy for the ex-ante cost of equity capital. The details on our
implementation of the four ICC models are summarized in Appendix B. We conduct several robustness
checks to ensure that our results are not driven by measurement errors in the estimation of the ICC. First,
our findings are robust to using the ICC estimate from any of the four models. Second, we also conduct
analysis using the first principal component of the estimates obtained from these four models. Third, instead
of assigning equal weight to the four ICC estimates, we weight them by the fit (i.e., regression R-squared)
of each individual ICC model. Fourth, we estimate a weighted ordinary least squares (OLS) regression
using the accuracy of analysts’ forecasts as the weight, following Hail and Leuz (2009).
3.3 Variable construction and summary statistics
We obtain accounting data from Standard & Poor’s quarterly Compustat database, market data from the
Center for Research in Security Prices (CRSP), and analysts’ forecast data from the Institutional Brokers
Estimate System (I/B/E/S) database. To estimate the ICC, we keep firm-quarters with nonmissing values
on the book value of equity, numbers of shares outstanding, earnings, dividends, and analysts’ forecasts on
one- and two-year-ahead earnings per share and long-term earnings growth. Firms are required to have at
least one quarter of data both before and after EDGAR adoption to be included in our sample. We use the
accounting data from the most recent fiscal year, ending at least three months before the ICC calculation to
ensure that the accounting information is publicly available and incorporated into stock prices at the time
we estimate the ICC. We constrain the ICC estimates to be positive and treat negative estimates as missing
values. The risk-free rate is proxied by the annualized one-month T-bill rate. We estimate the ICC at the
end of each quarter based on the most recent analysts’ forecasts for the sample period from Q2 1992 to Q2
1997 (i.e., from one year before the start date of the first group of EDGAR filers to one year after the start
9
Electronic copy available at: https://ssrn.com/abstract=3683046

date of the final group). Our main sample includes 1,414 propensity-score matched pairs of treated and
control firms, with a total of 15,500 firm-quarter observations.
The use of the IBES data imposes some limitations on our study. First, because we require firms to
have analyst forecast data from IBES to be included in our sample, our findings apply to only those firms
covered by IBES analysts. We caution not to generalize our evidence to smaller firms without any analyst
following. Second, analysts may not always update their forecasts in a timely manner. If staleness in analyst
forecasts represents some random errors, it will bias against us finding any significant EDGAR effect.
We construct three monthly measures of stock liquidity: the Amihud illiquidity measure, relative
quoted spread, and relative effective spread, following Amihud (2002); Chordia, Roll, and Subrahmanyam
(2001); and Lesmond, Ogden, and Trzcinka (1999). The quarterly expected default probability is estimated
based on the Merton distance to default model, following the procedure described in Bharath and Shumway
(2008). We also construct three measures of absolute discretionary accruals estimated based on the modified
Jones (1991), Dechow and Dichev (2002), and McNichols (2002) models.
[Insert Table 1 here]
Table 1 shows that the COC (the average ICC in excess of the risk-free rate) has a mean (median)
of 6.15% (5%) per annum, with the difference between the 25th and 75th percentiles at a magnitude of
approximately 5.25%. These estimates are broadly in line with those reported in the literature (e.g., Hail
and Leuz 2009; Hou, Van Dijk, and Zhang 2012; and Houston, Lin, and Xie, 2018). The Amihud illiquidity
measure is small and highly right-skewed, so we multiply it by 106 and then apply a natural log
transformation. The transformed measure, logAmihud, has a mean (median) of 0.585 (0.101) and a standard
deviation of 0.954. Table 1 also shows that the average expected default probability and earnings
management measures vary substantially across firms. Detailed definitions of all variables are provided in
Appendix C.
4. Cost of Capital Effect of EDGAR Implementation
4.1 Baseline results: using the full sample
In this subsection, we employ a general DiD test methodology with the following specification:
10
Electronic copy available at: https://ssrn.com/abstract=3683046

𝐶𝑂𝐶 = 𝛼 +𝛽 +𝜃 𝑃𝑜𝑠𝑡𝐸𝐷𝐺𝐴𝑅 +𝜀 , (1)
𝑖,𝑡 𝑖 𝑡 1 𝑖,𝑡 𝑖,𝑡
where i indexes firms and t indexes year-quarters. 𝛼 denotes firm fixed effects, and 𝛽 denotes year-quarter
𝑖 𝑡
fixed effects. The dependent variable 𝐶𝑂𝐶 is the average annualized cost of equity (estimated from the
𝑖,𝑡
four ICC models) in excess of the risk-free rate for firm i in year-quarter t. 𝑃𝑜𝑠𝑡𝐸𝐷𝐺𝐴𝑅 is a dummy
𝑖,𝑡
variable that takes value 1 if firm i is subject to mandatory EDGAR filing by year-quarter t and zero
otherwise. 𝜀 is the residual term. Note that our regression specification in Eq. (1) is identical to Eq. (4.1)
𝑖,𝑡
in Athey and Imbens (2022). In Theorem 1 of their paper, they show that under certain assumptions, the
expected value of the OLS estimator 𝜃̂ equals the population treatment effect of the policy (i.e., the
1
population treatment effect of EDGAR adoption in our case).10
We estimate Eq. (1) using the OLS approach, with standard errors clustered at the firm level to
allow for unspecified correlation in the error terms over time. Table 2, Column 1 reports the result. The
estimate of 𝑃𝑜𝑠𝑡𝐸𝐷𝐺𝐴𝑅 is -0.313, suggesting that the transition to EDGAR filing reduces a firm’s cost
𝑖,𝑡
of equity substantially at a magnitude of 31.3 basis points, approximately 5.11% (5.09%) of the standard
deviation (mean) of the variable.
[Insert Table 2 here]
To further increase the precision of the regression estimates, we expand Eq. (1) to include a set of
firm-level controls, 𝑋 . In addition, progress in information technology during our sample period might
𝑖,𝑡−1
have led to heterogeneous declines in the cost of capital across different industries. We thus follow Moser
and Voena (2012) to include a separate time trend for each industry as follows:
𝐶𝑂𝐶 = 𝛼 +𝛽 +𝜃 𝑃𝑜𝑠𝑡𝐸𝐷𝐺𝐴𝑅 +𝛾 𝑋 +𝜑 𝐼 ×𝑡+𝜀 , (2)
𝑖,𝑡 𝑖 𝑡 1 𝑖,𝑡 𝑖,𝑡−1 𝑐 𝑖,𝑡
where 𝐼 is an indicator variable for industry c, with the industry assignment being based on the Fama-
𝑐
French industry classification with 48 industries. We then multiply the indicator variable by 𝑡 (with a slight
abuse of notation, the value of 𝑡 here is set to equal 1 for the 1st quarter, 2 for the 2nd quarter, etc.) to allow
10 One of the key assumptions in Theorem 1 of Athey and Imbens (2022) is that treatment effects are constant over
time. In Section 7.3 and Panel B of Table 11, we carry out additional tests based on Cengiz et al. (2019) and Callaway
and Sant’Anna (2021), which are robust under dynamic treatment effects.
11
Electronic copy available at: https://ssrn.com/abstract=3683046

for industry-specific time trends. 𝑋 is a vector of firm characteristics measured in quarter t-1, including
𝑖,𝑡−1
the natural logarithm of total book assets (𝑙𝑜𝑔𝑆𝑖𝑧𝑒 ), book value to market value of equity (𝐵𝑀 ),
𝑖,𝑡−1 𝑖,𝑡−1
leverage ratio (𝐿𝑒𝑣𝑒𝑟𝑎𝑔𝑒 ), the previous quarter’s stock returns (𝑅𝑒𝑡 ), standard deviation of the
𝑖,𝑡−1 𝑖,𝑡−1
previous quarter’s daily returns (𝑆𝑡𝑑𝑅𝑒𝑡 ), and analyst forecast bias (𝐹𝐵𝑖𝑎𝑠 ), following Hail and
𝑖,𝑡−1 𝑖,𝑡−1
Leuz (2009) and Chava and Purnanandam (2010).11 All control variables are winsorized at the 1% and 99%
levels to minimize the effect of outliers.
Table 2, Columns 2-3, reports the estimation result of Eq. (2). The estimate of 𝑃𝑜𝑠𝑡𝐸𝐷𝐺𝐴𝑅 is -
𝑖,𝑡
0.318 (t-stat=-2.99) when control variables 𝑋 are not included, and it increases slightly to -0.333 (t-
𝑖,𝑡−1
stat=-3.14) when control variables are included. In Column 4, we replace 𝐶𝑂𝐶 with the first principal
𝑖,𝑡
component of the four ICC estimates (labeled 𝑅𝑃𝐶) and then re-estimate Eq. (2). The coefficient of
𝑖,𝑡
𝑃𝑜𝑠𝑡𝐸𝐷𝐺𝐴𝑅 , -0.681 is again highly statistically significant. In Column 5, we calculate a weighted-
𝑖,𝑡
𝑀𝑜𝑑𝑒𝑙 𝑓𝑖𝑡
average cost of equity capital (labeled 𝑅 ), which uses the regression r-squared of each individual
𝑖,𝑡
ICC model as the weight. In Column 6, we re-estimate Eq. (2) using a weighted OLS technique, with the
inverse of the absolute one-year-ahead analyst forecast error (scaled by lagged total assets) as the weight.
To differentiate this weighted OLS specification from the baseline OLS regression reported in Column 3,
𝐴𝑐𝑐𝑢𝑟𝑎𝑐𝑦
we rename the dependent variable in this specification 𝑅 . Our result remains robust to these two
𝑖,𝑡
alternative regression specifications.
4.2 Baseline results: using the propensity score matched sample
If firm assignment to groups is completely random, the OLS estimator 𝜃̂ in Eq. (1) for the EDGAR
1
treatment effect is unbiased and consistent. In the scenario in which firm assignment is random only after
conditioning on some observable firm characteristics, one can obtain an unbiased and consistent estimate
of the EDGAR treatment effect using the regression specification in Eq. (2) as long as the conditioning
variables are included in 𝑋 (Robert and Whited 2013). An alternative way of addressing this so-called
𝑖,𝑡−1
11 Because firm risk may be affected by EDGAR implementation, we set the control variable 𝑆𝑡𝑑𝑅𝑒𝑡 at its latest
𝑖,𝑡−1
value prior to quarter k, where k=min (t, event year-quarter t*).
12
Electronic copy available at: https://ssrn.com/abstract=3683046

“selection on observables” issue is to employ a PSM method. Angrist and Pischke (2008) suggest that
because these two methods rely on the same core assumption (i.e., unconfoundedness and overlap) for
causal inference, they are unlikely to have any material empirical differences.
In this subsection, we seek to establish our baseline results using the PSM approach. We first
identify a matching firm for each treated firm, following a similar method employed by Gao and Huang
(2020). Specifically, for each quarter when a group of firms switches to EDGAR filing, we create a cohort
consisting of treated firms (i.e., firms that change from paper filing to electronic filing during the quarter)
and control firms (i.e., EDGAR filers or nonfilers that have not changed their filing method from four
quarters prior to this event quarter to four quarters afterward). We then pool all eight cohorts of treated and
control firms into a panel and estimate a logistic regression to predict the likelihood that a firm becomes
treated using a list of key firm characteristics and cohort and industry fixed effects. Then, we use the
predicted probabilities (namely, the estimated propensity scores) from this logit estimation to perform one-
to-one nearest-neighbor matching with replacement. This process generates 1,414 matched pairs of treated
and control firms.
Panel A of Table 3 reports the balance test result on treated firms and their matched control firms.
Columns 1 and 2 report the mean of each firm characteristic for treated firms and control firms, respectively.
The mean difference between the two groups is reported in Column 3, and the p-value for the test of the
equality of their means is reported in Column 4. The corresponding descriptive statistics and equality test
results using median values are reported in Columns 5-8. Both sets of tests indicate that treated firms and
control firms are statistically indistinguishable along the twelve matching characteristics.
[Insert Table 3 here]
Next, we align the eight cohorts of matching treated and control firms by event time and then
estimate the following regression model, using data from four quarters prior to the event quarter to four
quarters afterward, with the event quarter excluded:
𝐶𝑂𝐶 = 𝛼 +𝛽 +𝜗 +𝛿 𝑇𝑟𝑒𝑎𝑡 ×𝑃𝑜𝑠𝑡 +𝛿 𝑇𝑟𝑒𝑎𝑡 +𝛾 𝑋 +𝜑 𝐼 ×𝑡+𝜀 , (3)
𝑖,𝑡 𝑖 𝑡 𝑔 1 𝑖 𝑖,𝑡 2 𝑖 𝑖,𝑡−1 𝑐 𝑖,𝑡
13
Electronic copy available at: https://ssrn.com/abstract=3683046

where 𝑇𝑟𝑒𝑎𝑡 is a dummy variable for treated firms; 𝑃𝑜𝑠𝑡 is a post-EDGAR dummy; and 𝐶𝑂𝐶 , 𝑋 ,
𝑖 𝑖,𝑡 𝑖,𝑡 𝑖,𝑡−1
and 𝐼 ×𝑡 are the same as those in Eq. (2). 𝛼 , 𝛽 , and 𝜗 denote firm, year-quarter, and cohort fixed effects,
𝑐 𝑖 𝑡 𝑔
respectively. (Without loss of clarity, we omit the cohort subscript 𝑔 from the variables 𝑇𝑟𝑒𝑎𝑡 and 𝑃𝑜𝑠𝑡
𝑖 𝑖,𝑡
for simplicity.) Panel B of Table 3 reports the results. The dependent variable in Columns 1-3 is the implied
cost of capital 𝐶𝑂𝐶 . As shown in Column 3, with the full set of control variables, the estimate of the
𝑖,𝑡
interaction term 𝑇𝑟𝑒𝑎𝑡×𝑃𝑜𝑠𝑡 is -0.395, which is statistically significant at the 1% level and quantitatively
close to the estimate of -0.333 reported in Table 2, Column 3. As in the previous subsection, we also test
the robustness of our baseline result using alternative measures of the cost of capital as well as a weighted
OLS technique, with the results reported in Columns 4-6. The estimates of the interaction term, 𝑇𝑟𝑒𝑎𝑡×
𝑃𝑜𝑠𝑡, are -0.967 (t-stat=-3.64), -0.355 (t-stat=-3.2), and -0.325 (t-stat=-3.06) in Columns 4-6, respectively,
all of which are highly significant at the 1% level.
In summary, both the general DiD approach (employed in the previous subsection) and the PSM
method (employed in this subsection) provide qualitatively similar results: Firms experience a substantial
decline in their costs of equity capital after switching to online EDGAR filing. For brevity, we report only
the results using the PSM method for the rest of our analyses.
4.3 Heterogeneous effects across firms
Firms with less media and analyst coverage typically are associated with higher information costs for
investors. Such firms are more opaque, and they tend to be smaller and have relatively more retail investors.
The enhanced accessibility of corporate filings during the post-EDGAR period should be particularly
beneficial for such firms. To test this hypothesis, we split our sample into two based on the median value
of three different firm characteristics: firm size, institutional ownership (IO), and analyst coverage,
measured prior to EDGAR implementation.
[Insert Table 4 here]
Table 4 reports the estimation results of Eq. (3) separately for small, large, low IO, high IO, low analyst
coverage, and high analyst coverage firms. We find consistent evidence that the EDGAR effect is stronger
14
Electronic copy available at: https://ssrn.com/abstract=3683046

for small firms and those with low institutional ownership and low analyst coverage. The results show that
small, low IO, and low analyst coverage firms, on average, experience a decline of 92.3, 66.2, and 59.4
basis points, respectively, in the cost of equity capital after EDGAR adoption, representing approximately
9-13% of their respective mean. In contrast, large, high IO, and high analyst coverage firms show a much
smaller decline, approximately 0-4% of their respective mean. Overall, the evidence suggests that the
EDGAR effect is stronger for firms with a less transparent pre-EDGAR information environment.
5. Channels through which EDGAR filing affects financing costs
5.1 Stock liquidity
The investor recognition hypothesis advanced by Merton (1987) implies that a reduction in information
costs should increase investor participation in the stock market. Consistent with this argument, Gao and
Huang (2020) find an increase in retail trading volume following a firm’s transition to EDGAR filing. More
investors trading a stock can increase its liquidity. We therefore conjecture that stock liquidity might be a
channel through which EDGAR impacts a firm’s cost of capital.
We investigate this hypothesis using a stacked regression model similar to Eq. (3). Because stock
liquidity measures are available for a large set of firms and at a higher frequency, we have a total of 63,285
firm-month observations for treated and control firms combined.12 Our empirical specification is as follows:
𝐼𝑙𝑖𝑞𝑢𝑖𝑑𝑖𝑡𝑦 = 𝛼 +𝛽 +𝜗 +𝛿 𝑇𝑟𝑒𝑎𝑡 ×𝑃𝑜𝑠𝑡 +𝛿 𝑇𝑟𝑒𝑎𝑡 +𝛾 𝑋 +𝜑 𝐼 ×𝑚+𝜀 , (4)
𝑖,𝑚 𝑖 𝑚 𝑔 1 𝑖 𝑖,𝑚 2 𝑖 𝑖,𝑚−1 𝑐 𝑖,𝑚
where i indexes firms and m indexes year-months. The dependent variable, 𝐼𝑙𝑖𝑞𝑢𝑖𝑑𝑖𝑡𝑦 , represents one
𝑖,𝑚
of the three stock illiquidity measures: the logarithmic Amihud illiquidity ratio (logAmihud), relative
effective bid-ask spreads, and relative quoted bid-ask spreads. The measures are constructed based on
Amihud (2002), Chordia et al. (2001), and Lesmond et al. (1999). 𝑇𝑟𝑒𝑎𝑡 is a dummy variable for treated
𝑖
firms; 𝑃𝑜𝑠𝑡 is a post-EDGAR dummy that takes value 1 if firm i is subject to mandatory EDGAR filing
𝑖,𝑚
by year-month m and zero otherwise. (Again, without loss of clarity, we omit the cohort subscript 𝑔 from
12 We have 1,802 matched pairs of treated and control firms in this sample. The list of matching characteristics is the
same as that reported in Table 3A except that FBias is replaced by Prc. The (untabulated) balance test results show
that the characteristics are not statistically different between treatment and control firms in this sample.
15
Electronic copy available at: https://ssrn.com/abstract=3683046

the variables 𝑇𝑟𝑒𝑎𝑡 and 𝑃𝑜𝑠𝑡 for simplicity.) 𝛼 , 𝛽 , and 𝜗 are firm, year-month, and cohort fixed
𝑖 𝑖,𝑚 𝑖 𝑚 𝑔
effects, respectively. 𝐼 is an indicator variable for industry c. The indicator variable is then multiplied by
𝑐
m to allow for industry-specific time trends; again, with a slight abuse of notation, the value of m is set to
equal 1 for the 1st month, 2 for the 2nd month, etc. For firm-level controls, 𝑋 , we include the logarithmic
𝑖,𝑚−1
total assets ( 𝑙𝑜𝑔𝑆𝑖𝑧𝑒 ), book value to market value of equity ( 𝐵𝑀 ), leverage ratio
𝑖,𝑚−1 𝑖,𝑚−1
(𝐿𝑒𝑣𝑒𝑟𝑎𝑔𝑒 ), the previous month’s stock returns (𝑅𝑒𝑡 ), standard deviation of the previous
𝑖,𝑚−1 𝑖,𝑚−1
month’s daily returns (𝑆𝑡𝑑𝑅𝑒𝑡 ), and stock price (𝑃𝑟𝑐 ) at the end of the month.13
𝑖,𝑚−1 𝑖,𝑚−1
[Insert Table 5 here]
Table 5 shows that both the high-frequency measures of stock illiquidity (i.e., relative effective and
quoted spreads) and the low-frequency measure (i.e., the Amihud illiquidity ratio) decrease significantly
after EDGAR adoption. The estimate in Column 1 shows that the monthly Amihud illiquidity ratio drops
by 5.2% (approximately 5.45% of its standard deviation and 8.89% of its mean) after firms switch to
EDGAR filing. Columns 2–3 show a similar pattern for the other two measures of stock illiquidity, with
the relative effective spreads dropping by 16.8 basis points (approximately 7.29% of the standard deviation
and 7.51% of the mean) and relative quoted spreads by 21.5 basis points (approximately 6.76% of the
standard deviation and 6.88% of the mean) for EDGAR filers. The overall results provide strong support
for the stock liquidity channel of the EDGAR effect.
5.2 Corporate risk taking
Firm risk might decline after EDGAR implementation for two reasons. First, enhanced accessibility of
company information during the post-EDGAR period might lead to more efficient external monitoring,
which in turn improves managerial incentives and discourages excessive risk-taking. Second, the increased
private information production and overall stock price informativeness post-EDGAR might help firm
managers make better investment decisions without taking undue risks. We therefore conjecture that a
reduction in firm risk might be another channel through which EDGAR impacts a firm’s cost of capital.
13 We define the variable 𝑆𝑡𝑑𝑅𝑒𝑡 as its latest value prior to month k, where k=min (m, event year-month m*).
𝑖,𝑚−1
16
Electronic copy available at: https://ssrn.com/abstract=3683046

To investigate this channel, we consider two firm risk measures: stock return volatility and the
expected default probability. Stock return volatility is estimated by the (annualized) standard deviation of
daily stock returns in the quarter (French, Schwert, and Stambaugh 1987). We estimate the expected default
probability based on the Merton distance to default model, following the procedure described in Bharath
and Shumway (2008). We then estimate the following regression model for treated firms and their matched
control firms:
𝐹𝑖𝑟𝑚𝑅𝑖𝑠𝑘 = 𝛼 +𝛽 +𝜗 +𝛿 𝑇𝑟𝑒𝑎𝑡 ×𝑃𝑜𝑠𝑡 +𝛿 𝑇𝑟𝑒𝑎𝑡 +𝛾 𝑋 +𝜑 𝐼 ×𝑡+𝜀 , (5)
𝑖,𝑡 𝑖 𝑡 𝑔 1 𝑖 𝑖,𝑡 2 𝑖 𝑖,𝑡−1 𝑐 𝑖,𝑡
where i indexes firms and t indexes year-quarters. The dependent variable, 𝐹𝑖𝑟𝑚𝑅𝑖𝑠𝑘 , represents one of
𝑖,𝑡
the two aforementioned proxies for firm risk. 𝛼 , 𝛽 , 𝜗 , 𝐼 ×𝑡, 𝑇𝑟𝑒𝑎𝑡 , and 𝑃𝑜𝑠𝑡 are the same as those
𝑖 𝑡 𝑔 𝑐 𝑖 𝑖,𝑡
in Eq. (3). The set of control variables 𝑋 includes 𝑙𝑜𝑔𝑆𝑖𝑧𝑒 , 𝐵𝑀 , 𝐿𝑒𝑣𝑒𝑟𝑎𝑔𝑒 , and 𝑅𝑒𝑡 .
𝑖,𝑡−1 𝑖,𝑡−1 𝑖,𝑡−1 𝑖,𝑡−1 𝑖,𝑡−1
[Insert Table 6 here]
The results, reported in Table 6, show that the estimate of the interaction term 𝑇𝑟𝑒𝑎𝑡 ×𝑃𝑜𝑠𝑡 is
𝑖 𝑖,𝑡
negative and statistically significant at the 5% level across both models. Its economic magnitude is also
large. For example, Column 2 of the table shows that the expected default probability decreases by 0.8
percentage points (approximately 6.25% of its standard deviation) after a firm changes to EDGAR filing.
The decline in realized stock return volatility is also substantial. Overall, the evidence supports the risk-
taking channel of the EDGAR effect.
5.3 Corporate governance: Earnings management
Timely and cheaply available corporate financial information coupled with increased stock price
informativeness after EDGAR adoption might strengthen a firm’s internal and external control mechanisms.
The former is achieved via better alignment between managerial compensation (which is linked to stock
prices through stock grants and options) and firm performance, and the latter is achieved via more effective
external monitoring. We therefore conjecture that improved corporate governance might be another channel
for the documented EDGAR effect.
17
Electronic copy available at: https://ssrn.com/abstract=3683046

To investigate this channel, we construct three measures of absolute discretionary accruals
(𝐴𝑐𝑐𝑟𝑢𝑎𝑙𝑠𝑀𝑜𝑑_𝐽𝑜𝑛𝑒𝑠, 𝐴𝑐𝑐𝑟𝑢𝑎𝑙𝑠𝐷𝐷, and 𝐴𝑐𝑐𝑟𝑢𝑎𝑙𝑠𝑀𝐶), estimated based on the modified Jones (1991),
Dechow and Dichev (2002), and McNichols (2002) models, respectively. In these models, discretionary
accruals are estimated as the residuals from a regression of actual accruals on a number of economic
determinants. Large absolute discretionary accruals are indicative of managers transferring earnings from
one period to another.
We then estimate the following regression specification with various earnings management proxies:
𝐸𝑀 = 𝛼 +𝛽 +𝜗 +𝛿 𝑇𝑟𝑒𝑎𝑡 ×𝑃𝑜𝑠𝑡 +𝛿 𝑇𝑟𝑒𝑎𝑡 +𝛾 𝑋 +𝜑 𝐼 ×𝑡+𝜀 , (6)
𝑖,𝑡 𝑖 𝑡 𝑔 1 𝑖 𝑖,𝑡 2 𝑖 𝑖,𝑡−1 𝑐 𝑖,𝑡
where i indexes firms and t indexes year-quarters. 𝛼 , 𝛽 , 𝜗 , 𝐼 ×𝑡, 𝑇𝑟𝑒𝑎𝑡 , and 𝑃𝑜𝑠𝑡 are the same as
𝑖 𝑡 𝑔 𝑐 𝑖 𝑖,𝑡
those in Eq. (3). 𝐸𝑀 refers to 𝐴𝑐𝑐𝑟𝑢𝑎𝑙𝑠𝑀𝑜𝑑_𝐽𝑜𝑛𝑒𝑠, 𝐴𝑐𝑐𝑟𝑢𝑎𝑙𝑠𝐷𝐷, or 𝐴𝑐𝑐𝑟𝑢𝑎𝑙𝑠𝑀𝐶. 𝑋 represents a vector
𝑖,𝑡−1
of firm-level controls. Table 7, Panel A, shows that the coefficient of the interaction term 𝑇𝑟𝑒𝑎𝑡 ×𝑃𝑜𝑠𝑡
𝑖 𝑖,𝑡
is large and significantly negative across all models. Take the estimate in Column 3, for example. It shows
that 𝐴𝑐𝑐𝑟𝑢𝑎𝑙𝑠𝑀𝐶 (measured relative to lagged assets) decreases by 23.4 basis points after EDGAR adoption,
approximately 7.46% of its standard deviation.
[Insert Table 7 here]
We also use the F-score (i.e., Fscore) calculated based on the fitted value of Model 1 of Dechow
et al. (2011) as an alternative proxy for a firm’s earnings management activities. Dechow et al. use the
model to predict the likelihood of a firm overstating its earnings and later being subject to SEC enforcement
actions for intentional misrepresentation of results. A higher Fscore indicates a greater likelihood of
earnings misstatement by the firm. They also show that a large proportion of earnings manipulators fall in
the top quintile of firms ranked by the F-score, so we further define an indicator variable, 𝐻𝑖𝑔ℎ𝐹_20𝑝, for
this subset of firms. We then estimate Eq. (6) but replace 𝐸𝑀 with 𝐹𝑠𝑐𝑜𝑟𝑒 or 𝐻𝑖𝑔ℎ𝐹_20𝑝 . The results,
𝑖,𝑡 𝑖,𝑡 𝑖,𝑡
reported in Panel B of Table 7, show that the coefficient of the interaction term 𝑇𝑟𝑒𝑎𝑡𝑒𝑑 ×𝑃𝑜𝑠𝑡 is
𝑖 𝑖,𝑡
significantly negative at the 5% level across all specifications. The marginal effect reported in Column 5
indicates that the likelihood of a firm being classified as an earnings manipulator (i.e., among the top 20%
18
Electronic copy available at: https://ssrn.com/abstract=3683046

with the highest F-scores) is 2.4 percentage points lower after EDGAR adoption. The overall results lend
strong support to the governance channel of the EDGAR effect.
6. EDGAR adoption and corporate investment efficiency
We have thus far documented a significant EDGAR effect on a firm’s cost of capital. An interesting
question is whether EDGAR adoption has any real effectsin particular, does it affect a firm’s investment
efficiency? In this section, we employ the methodology suggested by Masulis, Wang, and Xie (2009) to
compare the contribution of one extra dollar of capital expenditure and cash to firm value before and after
a firm’s transition to EDGAR filing.
  Specifically, we estimate the following model for the matched pairs of treated and control firms in
our sample:
−𝑅𝐵
|     | 𝑟       | = 𝛼 | +𝛽 +𝜗  | +𝜃     |  𝑇𝑟𝑒𝑎𝑡        | ×𝑃𝑜𝑠𝑡 |       | ×∆𝐶𝐴𝑃𝑋 | +𝜃  |  𝑇𝑟𝑒𝑎𝑡 | ×𝑃𝑜𝑠𝑡 |      |
| --- | ------- | --- | ------ | ------ | ------------- | ----- | ----- | ------ | --- | ------ | ----- | ---- |
|     | 𝑖,𝑡 𝑖,𝑡 | 𝑖   | 𝑡      | 𝑔      | 1             | 𝑖     | 𝑖,𝑡   |        | 𝑖,𝑡 | 2      | 𝑖 𝑖,𝑡 |      |
|     |         | +𝜃  |  𝑇𝑟𝑒𝑎𝑡 | ×∆𝐶𝐴𝑃𝑋 |               | +𝜃    |  𝑃𝑜𝑠𝑡 | ×∆𝐶𝐴𝑃𝑋 | +𝜃  |  𝑇𝑟𝑒𝑎𝑡 |       |      |
|     |         |     | 3      | 𝑖      |               | 𝑖,𝑡 4 | 𝑖,𝑡   |        | 𝑖,𝑡 | 5      | 𝑖     |      |
|     |         | +𝜃  |  ∆𝐶𝐴𝑃𝑋 | +𝜑 𝐼   | ×𝑡+𝑐𝑜𝑛𝑡𝑟𝑜𝑙𝑠+𝜀 |       |       |        | ,   |        |       | (7)  |
|     |         |     | 6      | 𝑖,𝑡    | 𝑐             |       |       | 𝑖,𝑡    |     |        |       |      |

where the dependent variable is the abnormal return of a firm’s stock in quarter t, measured by the difference
between its raw stock return (𝑟 ) and the benchmark return (𝑅𝐵). The latter is proxied by either 𝑅𝐼𝑁𝐷 (the
|     |     |     | 𝑖,𝑡 |     |     |     |     | 𝑖,𝑡 |     |     |     | 𝑖,𝑡 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
value-weighted average return of stock i’s industry) or 𝑅𝑆𝑖𝑧𝑒,𝐵𝑀 (the value-weighted average return of stock
𝑖,𝑡
i’s matching Fama–French size and book-to-market portfolio). 𝐶𝐴𝑃𝑋  is the capital expenditure in quarter
𝑖,𝑡
t scaled by total book assets in quarter t-1. ∆𝐶𝐴𝑃𝑋  is the change in capital expenditure from quarter t-1
𝑖,𝑡
to t, scaled by total book assets in quarter t-1. 𝛼 , 𝛽 , 𝜗 , 𝑇𝑟𝑒𝑎𝑡 , 𝑃𝑜𝑠𝑡 , and 𝐼 ×𝑡 are the same as those
|     |     |     |     |     |     | 𝑖 𝑡 | 𝑔   | 𝑖   | 𝑖,𝑡 | 𝑐   |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
in Eq. (3). Following Masulis et al. (2009), we control for a list of firm characteristics (∆𝑊  and 𝑋 )
|     |     |     |     |     |     |     |     |     |     |     | 𝑖,𝑡 | 𝑖,𝑡−1 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ----- |
that may be correlated with stock returns. ∆𝑊  measures the change in 𝑊 from quarter t-1 to t, which
𝑖,𝑡
includes  earnings  before  interest  and  extraordinary  items,  interest  expenses,  total  dividends,  R&D
expenditures, and total assets net of cash. 𝑋  includes lagged capital expenditure, leverage, and net
𝑖,𝑡−1
external financing. Both ∆𝑊  and 𝑋  are scaled by lagged book assets. We also control for the
|     |     |     | 𝑖,𝑡 | 𝑖,𝑡−1 |     |     |     |     |     |     |     |     |
| --- | --- | --- | --- | ----- | --- | --- | --- | --- | --- | --- | --- | --- |
interaction terms between firm characteristics and ∆𝐶𝐴𝑃𝑋  to mitigate any confounding effect firm-level
𝑖,𝑡
19

Electronic copy available at: https://ssrn.com/abstract=3683046

factors might have on our estimate of 𝜃 (deHaan et al. 2021). The estimation uses data from four quarters
1
prior to the event quarter to four quarters afterward, with the event quarter excluded.
[Insert Table 8 here]
Table 8 reports the results. The dependent variable is the quarterly industry-adjusted stock return
(𝑟 −𝑅𝐼𝑁𝐷) in Columns 1-3 and the size-BM adjusted stock return (𝑟 −𝑅𝑆𝑖𝑧𝑒,𝐵𝑀) in Columns 4-6. The
𝑖,𝑡 𝑖,𝑡 𝑖,𝑡 𝑖,𝑡
main independent variable of interest is the interaction term 𝑇𝑟𝑒𝑎𝑡 ×𝑃𝑜𝑠𝑡 ×∆𝐶𝐴𝑃𝑋 . Its coefficient
𝑖 𝑖,𝑡 𝑖,𝑡
𝜃 captures the effect of EDGAR adoption on the marginal value of capital investment, which is estimated
1
by the increase in abnormal stock returns per unit change in a firm’s capital expenditure. We find that the
estimate of 𝜃 is large and significantly positive at the 5% level across all models. Specifically, a one-
1
standard-deviation increase in ∆𝐶𝐴𝑃𝑋 raises an average firm’s quarterly abnormal returns by
𝑖,𝑡
approximately 1.5 percentage points during the post-EDGAR period relative to control firms.
[Insert Table 9 here]
Next, we examine whether EDGAR implementation has any impact on the marginal value of cash.
Following Masulis et al. (2009), we re-estimate Eq. (7) but replace 𝐶𝐴𝑃𝑋 and ∆𝐶𝐴𝑃𝑋 with 𝐶𝑎𝑠ℎ and
𝑖,𝑡 𝑖,𝑡 𝑖,𝑡
∆𝐶𝑎𝑠ℎ . We measure 𝐶𝑎𝑠ℎ by the sum of a firm’s cash and marketable securities in quarter t, scaled by
𝑖,𝑡 𝑖,𝑡
its total book assets in quarter t-1. ∆𝐶𝑎𝑠ℎ is the change in cash and marketable securities from quarter t-
𝑖,𝑡
1 to t, scaled by lagged total book assets. Table 9 reports the results. The estimates of the triple interaction
term 𝑇𝑟𝑒𝑎𝑡 ×𝑃𝑜𝑠𝑡 ×∆𝐶𝑎𝑠ℎ are highly statistically and economically significant across all models.
𝑖 𝑖,𝑡 𝑖,𝑡
Take Column, 5 for example. The point estimate of 0.265 for 𝜃 suggests that a one-standard-deviation
1
increase in ∆𝐶𝑎𝑠ℎ raises an average EDGAR filing firm’s abnormal stock returns by approximately 1.8
𝑖,𝑡
percentage points per quarter relative to control firms. The overall results indicate that managers are able
to create more firm value from their capital expenditure and cash holdings during the post-EDGAR period.
7. Robustness
7.1 Biases in analyst forecasts
20
Electronic copy available at: https://ssrn.com/abstract=3683046

Gao and Huang (2020) show that analysts’ forecasts are more accurate post-EDGAR. If large pre-EDGAR
forecast errors generally signal overly optimistic earnings forecasts, our estimates of the cost of capital will
be upward biased. We employ three approaches to address this concern.
First, we compute a modified earnings forecast measure, following Chava and Purnanandam (2010):
𝐸𝑃𝑆 𝑚𝑜𝑑𝑖𝑓𝑖𝑒𝑑 = 𝑥 𝐿𝑜𝑤𝐸𝑃𝑆 +(1−𝑥 )𝐻𝑖𝑔ℎ𝐸𝑃𝑆 , (8)
𝑖,𝑡 𝑖 𝑖,𝑡 𝑖 𝑖,𝑡
where 𝐿𝑜𝑤𝐸𝑃𝑆 and 𝐻𝑖𝑔ℎ𝐸𝑃𝑆 denote the lowest and the highest earnings forecasts for the firm-quarter,
𝑖,𝑡 𝑖,𝑡
respectively, and 𝑥 denotes the percentile ranking of firm i’s consensus one-year ahead signed earnings
𝑖
forecast error (defined as the consensus forecasted earnings less actual earnings, divided by lagged total
assets) among all firms in quarter t-1, with 𝑥 ranging between zero and 1. We then use this modified EPS
𝑖
to estimate the ICC models. We label the resultant average cost of equity as 𝑅𝐹𝐸.
𝑖,𝑡
Second, prior studies (e.g., Rajan and Servaes 1997) show that analysts exhibit optimism bias
toward firms with large investment banking businesses. To adjust for this potential bias, we compute a
modified earnings forecast measure according to Eq. (8) but with 𝑥 defined as the percentile ranking of a
𝑖
firm’s net external financing during the year preceding quarter t. We calculate a firm’s net external
financing based on the method suggested by Chava and Purnanandam (2010). The average cost of equity
capital estimated using this modified earnings forecast measure is labeled 𝑅𝐸𝑥𝑡𝐹𝑖𝑛.
𝑖,𝑡
Third, the literature (e.g., Michaley and Womack 1999) documents that analysts affiliated with
investment banks are likely to exhibit bias in favor of the banks’ clients. We classify an analyst as affiliated
if the brokerage house she works for is an underwriter of the covered firm’s initial public offerings (IPOs)
in the past five years, seasoned equity offerings (SEOs) in the past two years, or bond issues in the past
year. We then use the median forecasts issued by unaffiliated analysts in the estimation of the ICC models
𝑢𝑛𝑎𝑓𝑓𝑖𝑙𝑖𝑎𝑡𝑒𝑑
and label the estimated cost of equity as 𝑅 .
𝑖,𝑡
[Insert Table 10 here]
We then estimate Eq. (3) with 𝑅𝐹𝐸, 𝑅𝐸𝑥𝑡𝐹𝑖𝑛, or 𝑅 𝑢𝑛𝑎𝑓𝑓𝑖𝑙𝑖𝑎𝑡𝑒𝑑 as the dependent variable. The results,
𝑖,𝑡 𝑖,𝑡 𝑖,𝑡
reported in Table 10, show that the EDGAR effect remains strong in all three cases.
21
Electronic copy available at: https://ssrn.com/abstract=3683046

7.2 Pre-trend and falsification tests
Our identification strategy assumes that absent EDGAR implementation, there will be no significant
difference in the cost of equity capital between treated and control firms. To examine this identifying
assumption, we define two additional dummy variables: 𝑃𝑜𝑠𝑡(−𝑗),𝑗 = 1 or 2, takes value 1 in the jth quarter
before a firm switches to EDGAR filing, zero otherwise. In Table 11, Column 1, we add two additional
interaction terms, 𝑇𝑟𝑒𝑎𝑡 ×𝑃𝑜𝑠𝑡 (−2) and 𝑇𝑟𝑒𝑎𝑡 ×𝑃𝑜𝑠𝑡 (−1). The results show that the estimates of
𝑖 𝑖,𝑡 𝑖 𝑖,𝑡
the two pre-event interaction terms are both insignificant, suggesting no discernible difference in the cost
of capital between treated and control firms prior to EDGAR adoption.
[Insert Table 11 here]
We also implement three falsification tests. In the first, we define pseudo-event dates (April 1991–
May 1994) of EDGAR filers as two years prior to the actual event dates (April 1993–May 1996). In the
second, we set pseudo-event dates (April 1989–May 1992) as four years prior to the actual dates (April
1993–May 1996) so that the former will not overlap with the latter. In the third, we set pseudo-event dates
(April 1995–May 1998) as two years after the actual dates. We then re-estimate Eq. (3) using these pseudo-
event dates.14 Columns 2–4 of Table 11 report the results. In all three tests, the estimates of 𝑇𝑟𝑒𝑎𝑡𝑒𝑑 ×
𝑖
𝑃𝑜𝑠𝑡 are insignificantly different from zero.
𝑖,𝑡
7.3 Dynamic treatment effects
So far, we have not considered the possibility of heterogeneous treatment effects over time. Baker, Larcker,
and Wang (2022); Cengiz et al. (2019); and Callaway and Sant’Anna (2021) suggest that in the presence
of dynamic treatment effects, bias can arise if early-treatment groups are used as control firms for late-
treatment groups. We address this concern in two ways.
14 We end the sample period of the first and second falsification tests in Q1 1993 and start the third falsification test
in Q3 1996 to avoid overlapping with the actual event period. We start the second falsification test in Q1 1989 to
avoid unnecessary complications from the stock market crash of 1987–1988. There are relatively few observations in
the third falsification test because we require (i) that a treated firm have at least one quarter of data before and after
the pseudo EDGAR event, (ii) that a control firm has not changed its filing method four quarters prior to the event
quarter and four quarters afterward, and (iii) that all observations after Q4 1998 be dropped to avoid any estimation
bias that might arise due to the internet bubble of 1999-2000.
22
Electronic copy available at: https://ssrn.com/abstract=3683046

First, we follow Cengiz et al. (2019) to conduct a robustness test using only those firms that have
never been treated before as our control firms. They show that the use of “clean” control firms helps address
the issue of heterogeneous treatment effects in a staggered treatment design. In our setting, the pool of
“clean” control firms consists of those firms that have not been treated until after quarter t+4, with t being
the event quarter. We include only those firms in EDGAR phase-in groups 2-5 as our treated firms. For
each treated firm, we identify a matching clean control firm using the estimated propensity scores from a
logit model to perform one-to-one nearest-neighbor matching with replacement. We then re-estimate Eq.
(3) using this smaller sample of treated firms and their matched clean control firms, with an eight-quarter
event window.15 The result is reported in Column 1 of Panel B of Table 11. The estimate of the interaction
term 𝑇𝑟𝑒𝑎𝑡 ×𝑃𝑜𝑠𝑡 is -0.477 (t-stat=-3.01), which is qualitatively similar to the estimate of -0.395 (t-
𝑖 𝑖,𝑡
stat=-3.19) from our baseline model, reported in Column 3 of Panel B of Table 3.
Second, Callaway and Sant’Anna (2021) propose a DiD test methodology that is unbiased and
consistent in the presence of heterogeneous treatment effects in multiple treatment events and periods. We
follow their approach to estimate the cost of capital effect of EDGAR implementation. Specifically, we
again include only those firms in EDGAR phase-in groups 2-5 as our treated firms. For each cohort of
treated firms at quarter t+k (with t being the event quarter and k ranging from 1 to 4), we estimate their
average treatment effect using those firms still not yet treated at the time as the comparison (or control)
group. To ensure that the covariates of treated and control firms are balanced, control firms that have
attributes more (less) similar to firms in the treated group receive more (less) weight, with similarity
measured based on a propensity score model. We then calculate the aggregate treatment effect using the
simple aggregation procedure from Eq. (3.10) in their paper, which gives more weight to groups with larger
group sizes. Following Callaway and Sant’Anna (2021), we report two versions of the estimated average
treatment effect: unconditional and conditional. The former (reported in Column 2 of Panel B of Table 11)
assumes unconditional parallel trends, and the latter (reported in Column 3) assumes that parallel trends
15 Because a firm i can only be a treated or a control firm but not both in this specification, the treated firm dummy
𝑇𝑟𝑒𝑎𝑡 needs to be removed from Eq. (3) to avoid perfect multicollinearity.
𝑖
23
Electronic copy available at: https://ssrn.com/abstract=3683046

hold between treated and control firms after conditioning on covariates (i.e., the variables listed in Table
3A in our setting). The estimated cost of capital effects of EDGAR adoption are -0.431 (t-stat=-3.6) and -
0.482 (t-stat=-4.03) under the assumption of unconditional and conditional parallel trends, respectively.
These estimates are again qualitatively similar to the estimate of -0.395 from our baseline model reported
in Table 3.
7.4 Other robustness tests
We conduct several additional robustness tests in this subsection. First, we estimate two alternative
measures of the implied cost of capital, 𝑅𝑃𝑆𝑆 and 𝑅𝑃𝐸𝐺. The former (𝑅𝑃𝑆𝑆) is estimated based on Pastor,
Sinha, and Swaminathan (2008), which is similar to that proposed by Gebhardt, Lee, and Swaminathan
(2001) but with a few different assumptions. The latter (𝑅𝑃𝐸𝐺) is estimated based on the price-earnings
growth ratio model. We describe the two models in detail in Appendix B. We re-estimate Eq. (3) with these
two alternative measures of the cost of capital and report the results in Table 11, Columns 5-6. We still find
a highly economically and statistically significant EDGAR effect. Second, we re-estimate Eq. (3) with
standard deviations clustered at the firm and year-quarter levels and find that the interaction term 𝑇𝑟𝑒𝑎𝑡 ×
𝑖
𝑃𝑜𝑠𝑡 remains highly significant at the 1% level, as reported in Column 7 of Table 11.
𝑖,𝑡
Third, electronic EDGAR filings were initially accessible only through a commercial data vendor
and became freely available on January 17, 1994. Given that the initial data subscription fee might have
deterred some investors from accessing EDGAR filings, we redefine the event month as January 1994 for
firms that filed in EDGAR before 1994. For these firms, the modified 𝑃𝑜𝑠𝑡 variable takes value 1 from
𝑖,𝑡
Q2 1994 onward and zero otherwise. In addition, we create an Interim indicator for these firms, which takes
value 1 over the period from Q3 1993 to Q1 1994, 0 otherwise. We then re-estimate Eq. (3) with the
modified 𝑃𝑜𝑠𝑡 variable plus two additional terms, 𝐼𝑛𝑡𝑒𝑟𝑖𝑚 and 𝑇𝑟𝑒𝑎𝑡 ×𝐼𝑛𝑡𝑒𝑟𝑖𝑚 . Column 8 of
𝑖,𝑡 𝑖,𝑡 𝑖 𝑖,𝑡
Table 11 shows that the estimate of 𝑇𝑟𝑒𝑎𝑡 ×𝐼𝑛𝑡𝑒𝑟𝑖𝑚 is negative but statistically insignificant, whereas
𝑖 𝑖,𝑡
the estimate of 𝑇𝑟𝑒𝑎𝑡 ×𝑃𝑜𝑠𝑡 is economically large and highly significant at the 1% level.
𝑖 𝑖,𝑡
24
Electronic copy available at: https://ssrn.com/abstract=3683046

Last, we examine whether the cost of capital effect occurs only after a firm begins filing in EDGAR.
To this end, we create two dummy variables: 𝐹_𝑃𝑜𝑠𝑡 and 𝑁𝐹_𝑃𝑜𝑠𝑡 . The former (latter) takes value 1
𝑖,𝑚 𝑖,𝑚
if firm i is subject to mandatory EDGAR filing and has (has not) filed its first filing in EDGAR by year-
month m.16 We then re-estimate Eq. (4) with 𝑃𝑜𝑠𝑡 replaced by these two new dummy variables. For all
𝑖,𝑚
three measures of stock illiquidity, the estimate of the interaction term 𝑇𝑟𝑒𝑎𝑡 ×𝐹_𝑃𝑜𝑠𝑡 is highly
𝑖 𝑖,𝑚
significantly negative at the 1% level. Although the coefficient of the term 𝑇𝑟𝑒𝑎𝑡 ×𝑁𝐹_𝑃𝑜𝑠𝑡 is also
𝑖 𝑖,𝑚
negative, it is relatively small in magnitude and statistically insignificant. Our results thus suggest that the
bulk of the EDGAR effect occurs only after a firm actually files in EDGAR.
8. Conclusion
The effects of RegTech adoption on a firm’s capital allocation and investment efficiency have so far not
received significant attention in the literature. This study focuses on the first major RegTech event in recent
times, the implementation of EDGAR in the period 1993-1996. The EDGAR system was introduced to
make corporate filings more easily accessible to financial market participants and to generate more
informed securities markets (SEC 1993). We find evidence that aside from the expected securities markets
effect, EDGAR adoption has substantial impact on a firm’s risk, stock liquidity, governance, and cost of
capital. In addition, the marginal values of a firm’s capital investment and cash also increase significantly
post-EDGAR.
16 We obtain the EDGAR index file from the SEC’s website at https://www.sec.gov/os/accessing-edgar-data, which
provides company name, form type, and date filed of each public filing available in EDGAR from 1993 onward.
25
Electronic copy available at: https://ssrn.com/abstract=3683046

References
Amihud Y (2002) Illiquidity and stock returns: Cross-section and time-series effects. J. Financ. Mark. 5(1):
31–56.
Amihud Y, Mendelson H (1986) Asset pricing and the bid-ask spread. J. Financial Econom. 17(2): 223–
249.
Angrist JD, Pischke JS (2008) Mostly harmless econometrics: An empiricist's companion. Princeton
university press.
Armstrong CS, Balakrishnan K, Cohen D (2012) Corporate governance and the information environment:
Evidence from state antitakeover laws. J. Accounting Econom. 53(1-2): 185–204.
Armstrong CS, Larcker DF, Ormazabal G, Taylor DJ (2013) The relation between equity incentives and
misreporting: The role of risk-taking incentives. J. Financial Econom. 109(2): 327–350.
Asthana S, Balsam S (2001) The effect of EDGAR on the market reaction to 10-K filings. Journal of
Accounting and Public Policy, 20(4-5): 349–372.
Asthana S, Balsam S, Sankaraguruswamy S (2004) Differential response of small versus large investors to
10-K filings on EDGAR. Accounting Rev. 79(3): 571–589.
Athey S, Imbens GW (2022) Design-based analysis in difference-in-differences settings with staggered
adoption. J. Econometrics 226(1), 62–79.
Baker A, Larcker DF, Wang CC (2022) How much should we trust staggered difference-in-differences
estimates?. J. Financial Econom. Forthcoming.
Barry CB, Brown SJ (1985) Differential information and security market equilibrium. J. Financial Quant.
Anal. 20(4): 407–422.
Basak S, Cuoco D (1998) An equilibrium model with restricted stock market participation. Rev. Financial
Stud. 11(2): 309–341.
Bharath ST, Shumway T (2008) Forecasting default with the Merton distance to default model. Rev.
Financial Stud. 21(3): 1339–1369.
Bhattacharya N, Cho YJ, Kim JB (2018) Leveling the playing field between large and small institutions:
Evidence from the SEC’s XBRL mandate. Accounting Rev. 93(5): 51–71.
Blankespoor E, Miller BP, White HD (2014) Initial evidence on the market impact of the XBRL mandate.
Rev. Accounting Stud. 19(4): 1468–1503.
Blankespoor E, deHaan E, Marinovic, I (2020) Disclosure processing costs, investors’ information choice,
and equity market outcomes: A review. J. Accounting Econom. 70(2-3): 101344.
Botosan CA, Plumlee MA (2005) Assessing alternative proxies for the expected risk premium. Accounting
Rev. 80(1): 21–53.
Callaway B, Sant’Anna PH (2021) Difference-in-differences with multiple time periods. J. Econometrics
225 (2) 200–230.
Cengiz D, Dube A, Lindner A, Zipperer B (2019) The effect of minimum wages on low-wage jobs.
Quarterly J. of Econometrics 134(3): 1405-1454.
Chava S, Purnanandam A (2010) Is default risk negatively related to stock returns? Rev. Financial Stud.
23(6): 2523–2559.
Chen H, Cohen L, Gurun U, Lou D, Malloy C (2020) IQ from IP: Simplifying search in portfolio choice.
J. Financial Econom. 138(1): 118–137.
Chen S, Harris L, Li W, Wu D (2015) How does XBRL affect the cost of equity capital? Evidence from an
emerging market. J. International Accounting Res. 14(2): 123–145.
Chordia T, Roll R, Subrahmanyam A (2001) Market liquidity and trading activity. J. Finance 56(2): 501–
530.
Claus J, Thomas J (2001) Equity premia as low as three percent? Evidence from analysts’ earnings forecasts
for domestic and international stock markets. J. Finance 56(5): 1629–1666.
Dechow PM, Dichev ID (2002) The quality of accruals and earnings: The role of accrual estimation errors.
Accounting Rev. 77: 35–59.
26
Electronic copy available at: https://ssrn.com/abstract=3683046

Dechow PM, Ge W, Larson CR, Sloan RG (2011) Predicting material accounting misstatements.
Contemporary Accounting Res. 28(1): 17–82.
deHaan E, Moon J, Shipman JE, Swanquist QT, Whited RL (2021) Control variables in interactive models.
Working paper, University of Washington.
Dong Y, Li OZ, Lin Y, Ni C (2016) Does information-processing cost affect firm-specific information
acquisition? Evidence from XBRL adoption. J. Financial Quant. Anal. 51(2): 435–462.
Easley D, O’Hara M (2004) Information and the cost of capital. J. Finance 59(4): 1553–1583.
Easton PD (2004) PE ratios, PEG ratios, and estimating the implied expected rate of return on equity capital.
Accounting Rev. 79(1): 73–95.
Fama E, Jensen MC (1983) Separation of ownership and control. J. Law Econ. 26(2): 301–325.
French KR, Schwert GW, Stambaugh RF (1987) Expected stock returns and volatility. J. Financial Econom.
19: 3–29.
Frydman C, Saks R (2010) Executive compensation: A new view from a long-term perspective, 1936–2005.
Rev. Financial Stud. 23(5): 2099–2138.
Gao M, Huang J (2020) Informing the market: The effect of modern information technologies on
information production. Rev. Financial Stud. 33(4): 1367–1411.
Gebhardt WR, Lee CMC, Swaminathan B (2001) Toward an implied cost of capital. J. Accounting Res.
39(1): 135–176.
Glosten LR, Milgrom PR (1985) Bid, ask and transaction prices in a specialist market with heterogeneously
informed traders. J. Financial Econom. 14(1): 71–100.
Gode D, Mohanram P (2003) Inferring the cost of capital using the Ohlson–Juettner model. Rev. Accounting
Stud. 8(4): 399–431.
Goldstein I, Yang S, Zuo L (2020) The real effects of modern information technologies. Working paper,
University of Pennsylvania.
Griffith, Cary (1988) The SEC Online. Information Today. May 1988: 17–40.
Grossman SJ, Stiglitz JE (1980) On the impossibility of informationally efficient markets. Amer. Econom.
Rev. 70(3): 393–408.
Hail L, Leuz C (2009) Cost of capital effects and changes in growth expectations around U.S. cross-listings.
J. Financial Econom. 93(3): 428–454.
Hou K, van Dijk MA, Zhang Y (2012) The implied cost of capital: A new approach. J. Accounting Econom.
53: 504–526.
Huang RD, Stoll HR (1997) The components of the bid-ask spread: A general approach. Rev. Financial
Stud. 10(4): 995–1034.
Houston JF, Lin C, Xie W (2018) Shareholder protection and the cost of capital. J. Law Econ. 61(4): 677–
710.
Jones JJ (1991) Earnings management during import relief investigations. J. Accounting Res. 29(2): 193–
228.
Lambert R, Leuz C, Verrecchia RE (2007) Accounting information, disclosure, and the cost of capital. J.
Accounting Res. 45(2): 385–420.
Lesmond DA, Ogden JP, Trzcinka CA (1999) A new estimate of transaction costs. Rev. Financial Stud.
12(5): 1113–1141.
Li OZ, Ni C, Lin Y (2012) Does XBRL adoption reduce the cost of equity capital?. Available at SSRN
2131001.
Liu C, Luo XR, Sia CL, O'farrell G, Teo HH (2014) The impact of XBRL adoption in PR China. Decision
Support Systems 59: 242–249.
Masulis RW, Wang C, Xie F (2009) Agency problems at dual‐class companies. J. Finance 64(4): 1697–
1727.
McNichols MF (2002) Discussion of the quality of accruals and earnings: The role of accrual estimation
errors. Accounting Rev. 77: 61–69.
Michaley R, Womack K. 1999. Conflict of interest and the credibility of underwriter analyst
recommendations. Rev. Financial Stud. 12: 653–686.
27
Electronic copy available at: https://ssrn.com/abstract=3683046

Merton RC (1974) On the pricing of corporate debt: The risk structure of interest rates. J. Finance 29(2):
449–470.
Merton RC (1987) A simple model of capital market equilibrium with incomplete information. J. Finance
42(3): 483–510.
Moser P, Voena A (2012) Compulsory licensing: Evidence from the trading with the enemy act. Amer.
Econom. Rev. 102(1): 396–427.
McClure C, Shi S, Watts E (2021) Disclosure Processing Costs and Market Feedback Around the World.
Chicago Booth Research Paper No. 21-05.
New York Times (1982) S.E.C. Data: Difficult hunt. May 19.
New York Times (1993) Plan opens more data to public. October 22.
Ohlson JA, Juettner-Nauroth BE (2005) Expected EPS and EPS growth as determinants of value. Rev.
Accounting Stud. 10(2): 349–365.
Pástor L, Sinha M, Swaminathan B (2008) Estimating the intertemporal risk–return tradeoff using the
implied cost of capital. J. Finance 63(6): 2859–2897.
Petersen MA (2009) Estimating standard errors in finance panel data sets: comparing approached. Rev.
Financial Stud. 22: 435–480.
Qi D, Wu W, Haw IM (2000) The incremental information content of SEC 10-K reports filed under the
EDGAR system. Journal of Accounting, Auditing & Finance 15(1): 25–46.
Rajan R, Servaes H (1997) Analyst following of initial public offering. J. Finance 52: 507–529.
Richardson SA, Sloan RG, Soliman MT, Tuna I (2005) Accrual reliability, earnings persistence and stock
prices. J. Accounting Econom. 39(3): 437–485.
Roberts MR, Whited TM (2013) Endogeneity in empirical corporate finance. Constantinides GM, Harris
M, Stulz TM, eds. Handbook of the Economics of Finance Volume 2A (Elsevier), 493–572.
Securities and Exchange Commission (SEC) (1989) The fifty-fifth annual report of the Securities and
Exchange Commission.
Securities and Exchange Commission (SEC) (1993) Electronic filing and the EDGAR system: A regulatory
overview.
Shapiro A (2002) The investor recognition hypothesis in a dynamic general equilibrium: Theory and
evidence. Rev. Financial Stud. 15(1): 97–141.
Shivakumar L (2000) Do firms mislead investors by overstating earnings before seasoned equity offerings?
J. Accounting Econom. 29: 339–371.
Shleifer A, Vishny RW (1997) A survey of corporate governance. J. Finance 52(2): 737–783.
Verrecchia RE (1982) Information acquisition in a noisy rational expectations economy. Econometrica
50(6): 1415–1430.
Wall Street Journal (1993) Science foundation funds plan to make SEC filings available through Internet.
October 25.
28
Electronic copy available at: https://ssrn.com/abstract=3683046

Table 1: Summary statistics
This table reports the summary statistics of the variables used in our main analyses with propensity score matched samples. Panel A reports the
statistics at the quarterly frequency, and Panel B does so at the monthly frequency. Detailed variable definitions are provided in Appendix C.
Panel A: Quarterly Frequency
Variables No. Mean Std. Dev. P25 Median P75 Variables No. Mean Std. Dev. P25 Median P75
COC (%) 15500 6.151 5.686 2.636 5.001 7.890 R&D 21365 0.010 0.023 0.000 0.000 0.010
Treat 19762 0.519 0.500 0.000 1.000 1.000 StdCF 21365 0.038 0.038 0.017 0.028 0.047
Post 19762 0.509 0.500 0.000 1.000 1.000 StdSales 21365 0.058 0.050 0.023 0.044 0.077
logSize 19762 5.704 2.103 4.124 5.588 7.166 Tangibility 21365 0.302 0.230 0.118 0.243 0.440
BM 19762 0.616 0.393 0.343 0.544 0.783 Fscore 21365 0.831 0.515 0.413 0.718 1.142
Leverage 19762 0.234 0.166 0.098 0.212 0.344 HighF_20p 21365 0.209 0.406 0.000 0.000 0.000
Ret 19762 0.024 0.188 -0.077 0.022 0.123 IO 15047 0.269 0.238 0.058 0.208 0.444
FBias 15500 -0.014 0.060 -0.008 -0.000 0.002 Sales growth 19471 0.137 1.908 -0.038 0.038 0.129
RPC (%) 15500 12.449 11.318 5.489 10.257 15.710 r - RIND 17918 -0.012 0.199 -0.129 -0.024 0.083
RModel fit (%) 15500 6.078 5.258 2.859 5.063 7.711 r - RSize, BM 18088 -0.000 0.192 -0.115 -0.014 0.090
RFE (%) 15500 6.001 5.717 2.549 4.817 7.653 ΔCAPX 16902 0.001 0.018 -0.004 0.000 0.005
RExtFin (%) 15500 5.841 5.640 2.390 4.654 7.482 CAPX 16902 0.018 0.023 0.005 0.012 0.022
RUnaffiliated (%) 15500 5.962 5.823 2.446 4.725 7.554 ΔCash 18088 0.003 0.068 -0.014 0.000 0.013
RPSS (%) 13152 7.861 8.908 1.805 5.574 10.667 Cash 18088 0.134 0.173 0.017 0.060 0.186
RPEG (%) 8939 7.257 5.592 3.596 6.630 9.762 Net financing 18088 0.013 0.069 -0.006 0.000 0.006
Stock return volatility (StdRet) 19011 0.416 0.222 0.249 0.364 0.529 ΔEarnings 18088 0.001 0.028 -0.006 0.001 0.007
Expected default probability 19762 0.069 0.128 0.000 0.001 0.076 ΔNetAsset 18088 0.030 0.097 -0.012 0.015 0.055
AccrualsMod_Jones 13215 3.533 4.572 0.972 2.151 4.370 ΔR&D 18088 0.000 0.009 0.000 0.000 0.000
AccrualsDD 18159 2.051 2.600 0.560 1.312 2.739 ΔInterest 18088 0.000 0.001 -0.000 0.000 0.000
AccrualsMC 14497 2.357 3.133 0.539 1.348 2.915 ΔDividend 18088 0.000 0.002 0.000 0.000 0.000
Age 21365 20.093 12.684 10.000 16.000 29.000 Interim 15500 0.093 0.290 0.000 0.000 0.000
ROA 21365 0.004 0.047 0.002 0.012 0.023
Panel B: Monthly Frequency
logAmihud 63285 0.585 0.954 0.011 0.101 0.744 Leverage 63285 0.214 0.185 0.045 0.186 0.337
Effective bid-ask spread (%) 37145 2.236 2.306 0.613 1.407 3.006 Ret 63285 0.174 1.480 -0.667 0.000 0.857
Quoted bid-ask spread (%) 37145 3.127 3.182 0.862 1.938 4.239 StdRet 63285 0.523 0.357 0.273 0.428 0.661
logSize 63285 5.081 2.003 3.566 5.013 6.437 Prc 63285 18.306 16.030 6.250 13.750 25.688
BM 63285 0.566 0.392 0.291 0.481 0.743
29
Electronic copy available at: https://ssrn.com/abstract=3683046

Table 2. The cost of capital effect of EDGAR adoption
(the full sample)

This table examines the effect of EDGAR adoption on a firm’s cost of equity capital. We estimate the effect
using the full set of panel data in our sample, which consists of 40,016 firm-quarter observations from Q2
1992 to Q2 1997. In Columns 1-3, the dependent variable 𝐶𝑂𝐶  is the cost of equity capital (proxied by
𝑖,𝑡
the average estimate from the four ICC models) in excess of the risk-free rate (proxied by the annualized
one-month T-bill rate) for firm i in year-quarter t. The main variable of interest is 𝑃𝑜𝑠𝑡𝐸𝐷𝐺𝐴𝑅 , which is
𝑖,𝑡
a dummy variable that takes value 1 if firm i is subject to mandatory EDGAR filing by year-quarter t and
zero otherwise. Because a firm’s inclusion in the EDGAR system always starts in the middle of a quarter,
we exclude that quarter from our main analysis. In Column 4, the dependent variable is the first principal
component of the four ICC estimates (labeled 𝑅𝑃𝐶). In Column 5, we use as the dependent variable a
𝑖,𝑡
𝑀𝑜𝑑𝑒𝑙 𝑓𝑖𝑡
weighted average cost of equity capital in excess of the risk-free rate (labeled 𝑅 ). Columns 1–5 are
𝑖,𝑡
estimated using OLS regressions. In Column 6, we repeat the estimation of Column 3 but use a weighted
OLS technique. To differentiate this weighted OLS specification from the baseline OLS regression reported
𝐴𝑐𝑐𝑢𝑟𝑎𝑐𝑦
in Column 3, we rename the dependent variable in this specification 𝑅 . All of the cost of capital
𝑖,𝑡
proxies are measured in percentages. Robust t-statistics are reported in parentheses, calculated using
standard errors clustered at the firm level. *, **, and *** denote statistical significance at the 10%, 5%, and
1% levels, respectively. A detailed description of the four ICC models is in Appendix B. Detailed variable
definitions are provided in Appendix C.

|              |     | COC  | COC  |      | COC  |      |     | RPC  | RModel fit  |      |     | RAccuracy  |
| ------------ | --- | ---- | ---- | ---- | ---- | ---- | --- | ---- | ----------- | ---- | --- | ---------- |
| Indep. Var.  |     | (1)  |      | (2)  |      | (3)  |     | (4)  |             | (5)  |     | (6)        |
PostEDGAR  -0.313***  -0.318***  -0.333***  -0.681***  -0.319***  -0.325***
|                      |     | (-2.93)  | (-2.99)  |     | (-3.19)    |     | (-3.35)    |     | (-3.09)    |         |            | (-3.53)  |
| -------------------- | --- | -------- | -------- | --- | ---------- | --- | ---------- | --- | ---------- | ------- | ---------- | -------- |
| logSize              |     |          |          |     | 0.217      |     | 0.393      |     |            | 0.236   | 0.404***   |          |
|                      |     |          |          |     | (1.29)     |     | (1.24)     |     |            | (1.39)  |            | (2.89)   |
| BM                   |     |          |          |     | 1.588***   |     | 3.458***   |     | 1.476***   |         | 1.288***   |          |
|                      |     |          |          |     | (8.16)     |     | (9.15)     |     |            | (7.40)  |            | (7.61)   |
| Leverage             |     |          |          |     | 3.211***   |     | 6.134***   |     | 3.059***   |         | 2.673***   |          |
|                      |     |          |          |     | (6.53)     |     | (6.55)     |     |            | (6.19)  |            | (6.64)   |
| Ret                  |     |          |          |     | -0.310***  |     | -0.566***  |     | -0.310***  |         | -0.311***  |          |
|                      |     |          |          |     | (-10.79)   |     | (-9.88)    |     | (-10.85)   |         | (-12.84)   |          |
| StdRet               |     |          |          |     | 2.579***   |     | 5.162***   |     | 2.567***   |         | 2.480***   |          |
|                      |     |          |          |     | (8.14)     |     | (8.56)     |     |            | (7.82)  |            | (9.22)   |
| FBias                |     |          |          |     | -1.752     |     | 1.446      |     | -2.662**   |         | -2.291**   |          |
|                      |     |          |          |     | (-1.46)    |     | (0.69)     |     | (-1.98)    |         |            | (-2.08)  |
|                      |     |          |          |     |            |     |            |     |            |         |            |          |
| Industry time trend  |     | N        |          | Y   |            | Y   |            | Y   |            | Y       |            | Y        |
| Year-quarter FE      |     | Y        |          | Y   |            | Y   |            | Y   |            | Y       |            | Y        |
| Firm FE              |     | Y        |          | Y   |            | Y   |            | Y   |            | Y       |            | Y        |
| Obs.                 |     | 40016    | 40016    |     | 40016      |     | 40016      |     |            | 40016   |            | 39988    |
| Adj R2               |     | 0.789    | 0.791    |     | 0.798      |     | 0.761      |     |            | 0.807   |            | 0.819    |

|     |     |     |     |     |     |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
30

Electronic copy available at: https://ssrn.com/abstract=3683046

Table 3. The cost of capital effect of EDGAR adoption
(the propensity score matched sample)
This table examines the effect of EDGAR adoption on a firm’s cost of equity capital using the propensity
score matched sample. The sample consists of 1,414 pairs of treated firms and control firms. Panel A reports
the balance test results for the matching characteristics used in the logistic regression. Columns 1 and 2
report the mean of each firm characteristic for treated firms and control firms, respectively. The mean
difference between the two groups is reported in Column 3, and the p-value for the test of equality of their
means is reported in Column 4. The corresponding statistics and equality test results using median values
are reported in Columns 5-8. In Panel B, we align the eight cohorts of matching treated and control firms
by event time and then estimate stacked DiD regression models. The main variable of interest is the
interaction term 𝑇𝑟𝑒𝑎𝑡 × 𝑃𝑜𝑠𝑡 , where 𝑇𝑟𝑒𝑎𝑡 is a dummy variable for treated firms and 𝑃𝑜𝑠𝑡 is a
𝑖 𝑖,𝑡 𝑖 𝑖,𝑡
post-EDGAR dummy. All the dependent and control variables are defined in the same way as those in
Table 2. All regression models use data from four quarters prior to the event quarter to four quarters
afterward, with the event quarter excluded. Robust t-statistics are reported in parentheses, calculated using
standard errors clustered at the firm level. *, **, and *** denote statistical significance at the 10%, 5%, and
1% levels, respectively. Detailed variable definitions are provided in Appendix C.
31
Electronic copy available at: https://ssrn.com/abstract=3683046

Table 3 (cont’d)

|     |     |     |       |     | Panel A: Balance test  |     |     |     |         |     |     |     |
| --- | --- | --- | ----- | --- | ---------------------- | --- | --- | --- | ------- | --- | --- | --- |
|     |     |     | Mean  |     |                        |     |     |     | Median  |     |     |     |
  Treat  Control  Difference  p-value  Treat  Control  Difference  p-value
| Firm characteristic  | (1)  | (2)  |     | (3)  | (4)  |     | (5)  | (6)  |     | (7)  |     | (8)  |
| -------------------- | ---- | ---- | --- | ---- | ---- | --- | ---- | ---- | --- | ---- | --- | ---- |
logSize  5.965  5.922  0.043  0.544  5.750  5.851  -0.101  0.546
| BM  | 0.578  | 0.577  |     | 0.001  | 0.946  | 0.521  |     | 0.511  |     | 0.010  |     | 0.972  |
| --- | ------ | ------ | --- | ------ | ------ | ------ | --- | ------ | --- | ------ | --- | ------ |
Leverage  0.160  0.156  0.004  0.491  0.113  0.099  0.014  0.635
Ret
|     | 0.098  | 0.105  |     | -0.007  | 0.783  | 0.207  |     | 0.191  |     | 0.016  |     | 0.938  |
| --- | ------ | ------ | --- | ------- | ------ | ------ | --- | ------ | --- | ------ | --- | ------ |
StdRet  0.094  0.092  0.002  0.218  0.083  0.082  0.001  0.162
FBias  -0.019  -0.017  -0.002  0.445  0.000  0.000  0.000  0.215
ROA  0.009  0.010  -0.001  0.336  0.010  0.011  -0.001  0.165
Tangibility  0.285  0.273  0.012  0.210  0.216  0.191  0.025  0.175
Sales growth  0.054  0.047  0.007  0.492  0.039  0.034  0.005  0.620
CAPX  0.015  0.015  0.000  0.271  0.010  0.009  0.001  0.181
| R&D  | 0.008  | 0.007  |     | 0.001   | 0.267  | 0.000  |     | 0.000  |     | 0.000  |     | 0.766  |
| ---- | ------ | ------ | --- | ------- | ------ | ------ | --- | ------ | --- | ------ | --- | ------ |
| IO   | 0.279  | 0.281  |     | -0.002  | 0.800  | 0.257  |     | 0.238  |     | 0.019  |     | 0.885  |

|              |     | COC  |     | COC  | COC  |      |     | RPC  | RModel fit  |      | RAccuracy  |      |
| ------------ | --- | ---- | --- | ---- | ---- | ---- | --- | ---- | ----------- | ---- | ---------- | ---- |
| Indep. Var.  |     | (1)  |     | (2)  |      | (3)  |     | (4)  |             | (5)  |            | (6)  |
Treat ×Post  -0.308**  -0.307**  -0.395***  -0.967***  -0.355***  -0.325***
|                      |     | (-2.47)  |     | (-2.46)  | (-3.19)    |     | (-3.64)    |     | (-3.20)    |     | (-3.06)    |     |
| -------------------- | --- | -------- | --- | -------- | ---------- | --- | ---------- | --- | ---------- | --- | ---------- | --- |
| Treat                |     | 0.019    |     | 0.011    | 0.087      |     | 0.352      |     | 0.067      |     | 0.086      |     |
|                      |     | (0.14)   |     | (0.08)   | (0.66)     |     | (1.30)     |     | (0.57)     |     | (0.73)     |     |
| logSize              |     |          |     |          | -0.350     |     | -0.399     |     | -0.095     |     | -0.080     |     |
|                      |     |          |     |          | (-1.11)    |     | (-0.61)    |     | (-0.35)    |     | (-0.31)    |     |
| BM                   |     |          |     |          | 1.417***   |     | 2.763***   |     | 1.157***   |     | 1.083***   |     |
|                      |     |          |     |          | (3.96)     |     | (3.72)     |     | (3.93)     |     | (3.34)     |     |
| Leverage             |     |          |     |          | 4.035***   |     | 7.888***   |     | 3.144***   |     | 2.644***   |     |
|                      |     |          |     |          | (3.62)     |     | (3.64)     |     | (3.34)     |     | (3.14)     |     |
| Ret                  |     |          |     |          | -0.277***  |     | -0.509***  |     | -0.255***  |     | -0.295***  |     |
|                      |     |          |     |          | (-6.03)    |     | (-4.53)    |     | (-5.67)    |     | (-7.31)    |     |
| StdRet               |     |          |     |          | 2.633***   |     | 6.231***   |     | 2.346***   |     | 2.327***   |     |
|                      |     |          |     |          | (4.58)     |     | (5.21)     |     | (4.81)     |     | (5.06)     |     |
| FBias                |     |          |     |          | -1.794     |     | 2.782      |     | -0.502     |     | -0.814     |     |
|                      |     |          |     |          | (-0.80)    |     | (0.68)     |     | (-0.31)    |     | (-0.41)    |     |
|                      |     |          |     |          |            |     |            |     |            |     |            |     |
| Industry time trend  |     |          | N   | Y        |            | Y   |            | Y   |            | Y   |            | Y   |
| Year-quarter FE      |     |          | Y   | Y        |            | Y   |            | Y   |            | Y   |            | Y   |
| Cohort FE            |     |          | Y   | Y        |            | Y   |            | Y   |            | Y   |            | Y   |
| Firm FE              |     |          | Y   | Y        |            | Y   |            | Y   |            | Y   |            | Y   |
| Obs.                 |     | 15500    |     | 15500    | 15500      |     | 15500      |     | 15500      |     | 15500      |     |
| Adj R2               |     | 0.838    |     | 0.84     | 0.845      |     | 0.816      |     | 0.855      |     | 0.861      |     |

|     |     |     |     |     |     |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
32

Electronic copy available at: https://ssrn.com/abstract=3683046

Table 4: Subsample analysis

This table examines the heterogeneous effect of EDGAR implementation on different groups of firms: small,
large, low IO, high IO, low analyst coverage, and high analyst coverage firms. The analysis uses the
propensity score matched sample. The dependent variable is the cost of equity capital, 𝐶𝑂𝐶 , and the
𝑖,𝑡
independent variables are the same as those in Table 3, Column 3. The last two rows report the Chi-squared
statistic X2(1) and p-value for the null hypothesis of equal coefficients of the interaction term, Treat ×Post,
between small firms and large firms (or between firms with low and high institutional ownership or between
firms with low and high analyst coverage). Robust t-statistics are reported in parentheses and are calculated
using standard errors clustered at the firm level. *, **, and *** denote statistical significance at the 10%,
5%, and 1% levels, respectively.

|              |     |     | Firm size  |        |      | Institutional ownership  |      |       | Analyst coverage  |      |       |      |
| ------------ | --- | --- | ---------- | ------ | ---- | ------------------------ | ---- | ----- | ----------------- | ---- | ----- | ---- |
|              |     |     | Small      | Large  |      | Low                      |      | High  | Low               |      | High  |      |
| Indep. Var.  |     |     | (1)        |        | (2)  |                          | (3)  | (4)   |                   | (5)  |       | (6)  |
Treat ×Post  -0.923***  -0.001  -0.662***  -0.102  -0.594***  -0.223
|          |     |     | (-4.07)   | (-0.00)  |         | (-3.10)   |     | (-0.55)  | (-2.93)   |     | (-1.36)   |     |
| -------- | --- | --- | --------- | -------- | ------- | --------- | --- | -------- | --------- | --- | --------- | --- |
| Treat    |     |     | -0.187    |          | 0.013   | 0.182     |     | -0.035   | 0.121     |     | 0.156     |     |
|          |     |     | (-0.68)   |          | (0.10)  | (0.82)    |     | (-0.19)  | (0.54)    |     | (1.10)    |     |
| logSize  |     |     | -0.672    |          | 0.113   | -0.597    |     | 0.306    | -0.866*   |     | 0.096     |     |
|          |     |     | (-1.51)   |          | (0.25)  | (-0.91)   |     | (1.00)   | (-1.71)   |     | (0.24)    |     |
| BM       |     |     | 2.189***  |          | 0.458   | 1.985***  |     | 1.203**  | 1.727***  |     | 1.201***  |     |
|          |     |     | (4.39)    |          | (0.91)  | (3.32)    |     | (2.42)   | (3.27)    |     | (2.75)    |     |
Leverage  4.240**  3.909***  4.589**  1.109  5.274**  2.693***
|     |     |     | (2.36)  |     | (3.58)  | (2.43)  |     | (1.32)  | (2.55)  |     | (2.88)  |     |
| --- | --- | --- | ------- | --- | ------- | ------- | --- | ------- | ------- | --- | ------- | --- |
Ret  -0.341***  -0.195***  -0.251***  -0.275***  -0.351***  -0.203***
|     |     |     | (-4.80)  | (-3.59)  |     | (-3.14)  |     | (-4.55)  | (-4.69)  |     | (-3.68)  |     |
| --- | --- | --- | -------- | -------- | --- | -------- | --- | -------- | -------- | --- | -------- | --- |
StdRet  2.735***  1.743**  1.859**  2.295***  2.534***  2.932***
|                      |     |     | (3.66)  |           | (2.27)  | (2.49)   |       | (2.77)   | (3.24)  |     | (3.55)   |     |
| -------------------- | --- | --- | ------- | --------- | ------- | -------- | ----- | -------- | ------- | --- | -------- | --- |
| FBias                |     |     | 2.885   | -9.727**  |         | -1.714   |       | 6.432**  | 0.092   |     | -5.604   |     |
|                      |     |     | (1.34)  | (-2.09)   |         | (-0.51)  |       | (2.49)   | (0.04)  |     | (-0.97)  |     |
|                      |     |     |         |           |         |          |       |          |         |     |          |     |
| Industry time trend  |     |     | Y       |           | Y       |          | Y     | Y        |         | Y   |          | Y   |
| Year-quarter FE      |     |     | Y       |           | Y       |          | Y     | Y        |         | Y   |          | Y   |
| Cohort FE            |     |     | Y       |           | Y       |          | Y     | Y        |         | Y   |          | Y   |
| Firm FE              |     |     | Y       |           | Y       |          | Y     | Y        |         | Y   |          | Y   |
| Obs.                 |     |     | 6554    |           | 8896    |          | 5487  | 6360     | 6754    |     | 7995     |     |
| Adj R2               |     |     | 0.813   |           | 0.880   | 0.722    |       | 0.809    | 0.801   |     | 0.901    |     |
Chi2 test  X2(1)= 10.68; p=.001  X2(1)= 3.95; p=0.05  X2(1)= 2.06; p= 0.16

|     |     |     |     |     |     |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
33

Electronic copy available at: https://ssrn.com/abstract=3683046

Table 5: EDGAR filing and stock liquidity

This table examines the effect of EDGAR implementation on stock liquidity. The analysis uses the
propensity score matched sample. The dependent variables are the natural logarithm of the monthly Amihud
illiquidity ratio (logAmihud), the relative effective bid-ask spread, and the relative quoted bid-ask spread in
Columns 1-3, respectively. The variable of interest is the interaction term 𝑇𝑟𝑒𝑎𝑡 ×𝑃𝑜𝑠𝑡 , where 𝑇𝑟𝑒𝑎𝑡
|     |     |     |     |     |     |     |     | 𝑖   |     | 𝑖,𝑚 𝑖 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ----- |
is a dummy variable for treated firms and 𝑃𝑜𝑠𝑡  is a post-EDGAR dummy that takes value 1 if firm i is
𝑖,𝑚
subject to mandatory EDGAR filing by year-month m and zero otherwise. The firm-level controls include
the logarithmic total assets (𝑙𝑜𝑔𝑆𝑖𝑧𝑒 ), book value to market value of equity (𝐵𝑀 ), leverage ratio
|     |     | 𝑖,𝑚−1 |     |     |     |     |     |     | 𝑖,𝑚−1 |     |
| --- | --- | ----- | --- | --- | --- | --- | --- | --- | ----- | --- |
(𝐿𝑒𝑣𝑒𝑟𝑎𝑔𝑒 ), previous month’s stock returns (𝑅𝑒𝑡 ), standard deviation of the previous month’s
| 𝑖,𝑚−1 |     |     |     |     | 𝑖,𝑚−1 |     |     |     |     |     |
| ----- | --- | --- | --- | --- | ----- | --- | --- | --- | --- | --- |
daily returns (𝑆𝑡𝑑𝑅𝑒𝑡 ), and stock price at the end of the month (𝑃𝑟𝑐 ). Robust t-statistics are
|     | 𝑖,𝑚−1 |     |     |     |     |     |     | 𝑖,𝑚−1 |     |     |
| --- | ----- | --- | --- | --- | --- | --- | --- | ----- | --- | --- |
reported in parentheses and calculated using standard errors clustered at the firm level. *, **, and *** denote
statistical significance at the 10%, 5%, and 1% levels, respectively.

|                      |     |     |             |          |                 | Effective  |          |                 | Quoted     |          |
| -------------------- | --- | --- | ----------- | -------- | --------------- | ---------- | -------- | --------------- | ---------- | -------- |
|                      |     |     | logAmihud   |          | Bid-ask Spread  |            |          | Bid-ask Spread  |            |          |
| Indep. Var.          |     |     |             | (1)      |                 |            | (2)      |                 |            | (3)      |
| Treat ×Post          |     |     | -0.052***   |          |                 | -0.168***  |          |                 | -0.215***  |          |
|                      |     |     |             | (-3.46)  |                 |            | (-3.68)  |                 |            | (-3.52)  |
| Treat                |     |     | -0.041**    |          |                 |            | 0.008    |                 |            | 0.026    |
|                      |     |     |             | (-2.42)  |                 |            | (0.19)   |                 |            | (0.45)   |
| logSize              |     |     | -0.324***   |          |                 | -0.602***  |          |                 | -0.861***  |          |
|                      |     |     | (-12.89)    |          |                 |            | (-8.04)  |                 |            | (-8.99)  |
| BM                   |     |     | 0.586***    |          |                 | 1.157***   |          |                 | 1.567***   |          |
|                      |     |     |             | (16.05)  |                 |            | (10.82)  |                 |            | (11.64)  |
| Leverage             |     |     | 0.520***    |          |                 | 1.369***   |          |                 | 1.907***   |          |
|                      |     |     |             | (7.14)   |                 |            | (6.94)   |                 |            | (7.12)   |
| Ret                  |     |     | -0.052***   |          |                 | -0.104***  |          |                 | -0.156***  |          |
|                      |     |     | (-22.61)    |          |                 | (-18.87)   |          |                 | (-23.09)   |          |
| StdRet               |     |     | 0.377***    |          |                 | 0.987***   |          |                 | 1.370***   |          |
|                      |     |     |             | (17.34)  |                 |            | (15.36)  |                 |            | (17.64)  |
| Prc                  |     |     | 0.002***    |          |                 | -0.007***  |          |                 | -0.011***  |          |
|                      |     |     |             | (3.68)   |                 |            | (-4.57)  |                 |            | (-4.90)  |
|                      |     |     |             |          |                 |            |          |                 |            |          |
| Industry time trend  |     |     |             | Y        |                 |            | Y        |                 |            | Y        |
| Year-month FE        |     |     |             | Y        |                 |            | Y        |                 |            | Y        |
| Cohort FE            |     |     |             | Y        |                 |            | Y        |                 |            | Y        |
| Firm FE              |     |     |             | Y        |                 |            | Y        |                 |            | Y        |
| Obs.                 |     |     |             | 63285    |                 |            | 37145    |                 |            | 37145    |
| Adj R2               |     |     |             | 0.823    |                 |            | 0.859    |                 |            | 0.904    |

34

Electronic copy available at: https://ssrn.com/abstract=3683046

Table 6: EDGAR filing and firm risk

This table examines the effect of EDGAR implementation on firm risk. The analysis uses the propensity
score matched sample. The dependent variable is stock return volatility in Column 1 and expected default
probability in Column 2. All independent variables are defined in the same way as those in Table 3. Robust
t-statistics are reported in parentheses and calculated using standard errors clustered at the firm level. *, **,
and *** denote statistical significance at the 10%, 5%, and 1% levels, respectively.

|     | Stock Return  | Expected Default  |     |
| --- | ------------- | ----------------- | --- |

|                      |     | Volatility  Probability  |           |
| -------------------- | --- | ------------------------ | --------- |
| Indep. Var.          |     | (1)                      | (2)       |
| Treat ×Post          |     | -0.012**                 | -0.008**  |
|                      |     | (-2.19)                  | (-2.21)   |
| Treat                |     | 0.002                    | 0.006     |
|                      |     | (0.33)                   | (1.41)    |
| logSize              |     | -0.057***                | 0.037***  |
|                      |     | (-17.06)                 | (4.76)    |
| BM                   |     | 0.069***                 | -0.015*   |
|                      |     | (5.96)                   | (-1.75)   |
| Leverage             |     | 0.087***                 | 0.163***  |
|                      |     | (3.37)                   | (7.69)    |
| Ret                  |     | -0.021***                | -0.009    |
|                      |     | (-6.21)                  | (-1.30)   |
|                      |     |                          |           |
| Industry time trend  |     | Y                        | Y         |
| Year-quarter FE      |     | Y                        | Y         |
| Cohort FE            |     | Y                        | Y         |
| Firm FE              |     | Y                        | Y         |
| Obs.                 |     | 19011                    | 19762     |
Adj R2
|     |     | 0.693  | 0.378  |
| --- | --- | ------ | ------ |

35

Electronic copy available at: https://ssrn.com/abstract=3683046

Table 7: EDGAR filing and earnings management

This table reports the effect of EDGAR implementation on a firm’s earnings management quality. The
analysis uses the propensity score matched sample. Panel A measures earnings management by the firm’s
absolute  discretionary  accruals  (𝐴𝑐𝑐𝑟𝑢𝑎𝑙𝑠𝑀𝑜𝑑_𝐽𝑜𝑛𝑒𝑠, 𝐴𝑐𝑐𝑟𝑢𝑎𝑙𝑠𝐷𝐷,  and 𝐴𝑐𝑐𝑟𝑢𝑎𝑙𝑠𝑀𝐶)  based  on  the
modified Jones (1991), Dechow and Dichev (2002), and McNichols (2002) models, respectively. Panel B
uses the F-score (i.e., Fscore) developed by Dechow et al. (2011) as a measure of the firm’s likelihood of
earnings manipulation or misstatement. HighF_20p is a dummy variable that takes value 1 if the firm's
Fscore is among the top 20% of the sample. The independent variables, 𝑇𝑟𝑒𝑎𝑡 , 𝑃𝑜𝑠𝑡 , 𝑙𝑜𝑔𝑆𝑖𝑧𝑒 ,
|     |     |     |     |     |     |     |     |     | 𝑖 𝑖,𝑡 |     | 𝑖,𝑡−1 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | ----- | --- | ----- |
𝐵𝑀 , 𝐿𝑒𝑣𝑒𝑟𝑎𝑔𝑒 , and 𝑅𝑒𝑡  are the same as those in Table 3. Firm age (𝐴𝑔𝑒 ), return on assets
| 𝑖,𝑡−1 | 𝑖,𝑡−1 |     | 𝑖,𝑡−1 |     |     |     |     |     | 𝑖,𝑡−1 |     |     |
| ----- | ----- | --- | ----- | --- | --- | --- | --- | --- | ----- | --- | --- |
(𝑅𝑂𝐴 ), R&D to assets ratio (𝑅&𝐷 ), standard deviation of the past 12 quarters’ cash flows from
| 𝑖,𝑡−1 |     |     |     | 𝑖,𝑡−1 |     |     |     |     |     |     |     |
| ----- | --- | --- | --- | ----- | --- | --- | --- | --- | --- | --- | --- |
operation scaled by total assets (𝑆𝑡𝑑𝐶𝐹 ), standard deviation of the past 12 quarters’ sales scaled by total
𝑖,𝑡−1
assets (𝑆𝑡𝑑𝑆𝑎𝑙𝑒𝑠 ), and asset tangibility (𝑇𝑎𝑛𝑔𝑖𝑏𝑖𝑙𝑖𝑡𝑦 ) are included as additional regressors. Robust
|     | 𝑖,𝑡−1 |     |     |     |     | 𝑖,𝑡−1 |     |     |     |     |     |
| --- | ----- | --- | --- | --- | --- | ----- | --- | --- | --- | --- | --- |
t-statistics are reported in parentheses and calculated using standard errors clustered at the firm level. *, **,
and *** denote statistical significance the 10%, 5%, and 1% levels, respectively.
   Panel A: Absolute Discretionary Accruals  Panel B: Accounting Misstatement Score
  AccrualsMod_Jones  AccrualsDD  AccrualsMC  Fscore  HighF_20p
| Indep. Var.  |     |     | (1)  |     | (2)  |     | (3)  |     | (4)  |     | (5)  |
| ------------ | --- | --- | ---- | --- | ---- | --- | ---- | --- | ---- | --- | ---- |
Treat ×Post  -0.343**  -0.231***  -0.234**  -0.030**  -0.024**
|                      |     |           | (-2.33)  |            | (-2.93)  | (-2.00)   |         |            | (-2.52)  |            | (-2.32)  |
| -------------------- | --- | --------- | -------- | ---------- | -------- | --------- | ------- | ---------- | -------- | ---------- | -------- |
| Treat                |     |           | 0.254*   |            | 0.055    |           | 0.182   |            | 0.020*   |            | 0.014    |
|                      |     |           | (1.85)   |            | (0.99)   |           | (1.62)  |            | (1.80)   |            | (1.47)   |
| logSize              |     |           | -0.501   |            | 0.037    |           | 0.168   | -0.055**   |          |            | -0.027   |
|                      |     |           | (-1.53)  |            | (0.21)   |           | (0.77)  |            | (-2.45)  |            | (-1.36)  |
| BM                   |     |           | 0.133    | 0.428**    |          | -0.376*   |         | -0.195***  |          | -0.110***  |          |
|                      |     |           | (0.44)   |            | (2.21)   | (-1.75)   |         |            | (-9.44)  |            | (-6.56)  |
| Leverage             |     | -1.134*   |          |            | -0.448   |           | -0.795  |            | 0.096*   |            | 0.068    |
|                      |     |           | (-1.65)  |            | (-1.18)  | (-1.28)   |         |            | (1.79)   |            | (1.51)   |
| Age                  |     |           | 0.090    | 0.136***   |          |           | 0.019   |            | 0.004    |            | -0.001   |
|                      |     |           | (1.32)   |            | (3.76)   |           | (0.39)  |            | (0.69)   |            | (-0.15)  |
| ROA                  |     |           | -3.872   | -5.949***  |          | -4.125**  |         | 0.435***   |          | 0.246**    |          |
|                      |     |           | (-1.57)  |            | (-2.84)  | (-2.31)   |         |            | (3.67)   |            | (2.47)   |
| R&D                  |     |           | 0.365    |            | 3.950    |           | -1.503  |            | -0.324   |            | -0.021   |
|                      |     |           | (0.09)   |            | (0.73)   | (-0.43)   |         |            | (-1.41)  |            | (-0.10)  |
| StdCF                |     |           | -4.177   | -4.684**   |          |           | 3.377   |            | 0.169    |            | -0.018   |
|                      |     |           | (-0.82)  |            | (-2.43)  |           | (1.01)  |            | (0.50)   |            | (-0.08)  |
| StdSales             |     | -6.601**  |          |            | 0.496    |           | -1.823  |            | 0.107    |            | 0.080    |
|                      |     |           | (-2.30)  |            | (0.30)   | (-0.94)   |         |            | (0.50)   |            | (0.45)   |
| Tangibility          |     |           | -1.770   |            | -0.161   |           | -1.017  | -0.297***  |          | -0.261***  |          |
|                      |     |           | (-1.19)  |            | (-0.21)  | (-0.88)   |         |            | (-3.34)  |            | (-3.88)  |
|                      |     |           |          |            |          |           |         |            |          |            |          |
| Industry time trend  |     |           | Y        |            | Y        |           | Y       |            | Y        |            | Y        |
| Year-quarter FE      |     |           | Y        |            | Y        |           | Y       |            | Y        |            | Y        |
| Cohort FE            |     |           | Y        |            | Y        |           | Y       |            | Y        |            | Y        |
| Firm FE              |     |           | Y        |            | Y        |           | Y       |            | Y        |            | Y        |
| Obs.                 |     |           | 13215    |            | 18159    |           | 14497   |            | 21365    |            | 21365    |
| Adj R2               |     |           | 0.327    |            | 0.277    |           | 0.349   |            | 0.606    |            | 0.498    |

|     |     |     |     |     |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
36

Electronic copy available at: https://ssrn.com/abstract=3683046

Table 8: The marginal value of capital investment

This table examines the impact of EDGAR adoption on the marginal value of a firm’s capital expenditure.
The analysis uses the propensity score matched sample. The dependent variable is the abnormal return of a
firm’s stock in quarter t, measured by the difference between its raw stock return (𝑟 ) and the benchmark
𝑖,𝑡
return (𝑅𝐵
). The benchmark return is proxied by the value-weighted average return of the stock’s
𝑖,𝑡
corresponding industry (𝑅𝐼𝑁𝐷) in Columns 1-3 and by that of the stock’s corresponding Fama–French size
𝑖,𝑡
and book-to-market portfolio (𝑅𝑆𝑖𝑧𝑒,𝐵𝑀) in Columns 4-5. The variable of interest is the triple interaction
𝑖,𝑡
term ∆𝐶𝐴𝑃𝑋 ×𝑇𝑟𝑒𝑎𝑡 ×𝑃𝑜𝑠𝑡 , where ∆𝐶𝐴𝑃𝑋  is the change in capital expenditure from quarter t-1
|     | 𝑖,𝑡 𝑖 |     | 𝑖,𝑡 | 𝑖,𝑡 |     |     |     |     |
| --- | ----- | --- | --- | --- | --- | --- | --- | --- |
to t, scaled by total book assets in quarter t-1. Robust t-statistics are reported in parentheses and calculated
using standard errors clustered at the firm level. *, **, and *** denote statistical significance the 10%, 5%,
and 1% levels, respectively.

|     |     |     |     | r - RIND  |     |     | r - RSize, BM  |     |
| --- | --- | --- | --- | --------- | --- | --- | -------------- | --- |

Indep. Var.         (1)         (2)        (3)        (4)        (5)        (6)
ΔCAPX ×Treat ×Post  0.933**  0.959**  0.905**  0.907**  0.929**  0.841**
|              |     |     | (2.26)  | (2.33)  | (2.20)  | (2.21)  | (2.28)  | (2.05)  |
| ------------ | --- | --- | ------- | ------- | ------- | ------- | ------- | ------- |
| Treat ×Post  |     |     | 0.000   | 0.001   | 0.001   | 0.007   | 0.007   | 0.007   |
|              |     |     | (0.02)  | (0.07)  | (0.08)  | (0.89)  | (0.95)  | (0.98)  |
ΔCAPX × Treated  0.001  -0.001  -0.446*  0.006  0.005  -0.214
|     |     |     | (0.12)  | (-0.09)  | (-1.68)  | (0.92)  | (0.69)  | (-0.80)  |
| --- | --- | --- | ------- | -------- | -------- | ------- | ------- | -------- |
ΔCAPX × Post  -0.500*  -0.512**  -0.481*  -0.327  -0.335  -0.300
|                               |     |     | (-1.94)  | (-2.00)  | (-1.80)  | (-1.25)  | (-1.28)  | (-1.11)  |
| ----------------------------- | --- | --- | -------- | -------- | -------- | -------- | -------- | -------- |
| Treated                       |     |     | -0.433   | -0.470*  | -0.000   | -0.213   | -0.240   | 0.005    |
|                               |     |     | (-1.62)  | (-1.77)  | (-0.07)  | (-0.78)  | (-0.89)  | (0.69)   |
| ΔCAPX                         |     |     | 0.417**  | 0.306    | 0.237    | 0.137    | -0.095   | -0.045   |
|                               |     |     | (2.16)   | (1.48)   | (0.84)   | (0.67)   | (-0.43)  | (-0.17)  |
|                               |     |     |          |          |          |          |          |          |
| Firm characteristics          |     |     | N        | N        | Y        | N        | N        | Y        |
| Firm characteristics × ΔCAPX  |     |     | N        | Y        | Y        | N        | Y        | Y        |
| Industry time trend           |     |     | Y        | Y        | Y        | Y        | Y        | Y        |
| Year-quarter FE               |     |     | Y        | Y        | Y        | Y        | Y        | Y        |
| Cohort FE                     |     |     | Y        | Y        | Y        | Y        | Y        | Y        |
| Firm FE                       |     |     | Y        | Y        | Y        | Y        | Y        | Y        |
| Obs.                          |     |     | 16735    | 16735    | 16735    | 16902    | 16902    | 16902    |
| Adj R2                        |     |     | 0.050    | 0.054    | 0.055    | 0.061    | 0.065    | 0.066    |

|     |     |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
37

Electronic copy available at: https://ssrn.com/abstract=3683046

Table 9: The marginal value of cash
This table examines the impact of EDGAR adoption on the marginal value of a firm’s cash. The analysis
uses the propensity score matched sample. The dependent variable is the abnormal return of a firm’s stock
in quarter t, measured by the difference between its raw stock return (𝑟 ) and the benchmark return (𝑅𝐵).
𝑖,𝑡 𝑖,𝑡
The benchmark return is proxied by the value-weighted average return of the stock’s corresponding industry
(𝑅𝐼𝑁𝐷) in Columns 1-3 and by that of the stock’s corresponding Fama–French size and book-to-market
𝑖,𝑡
portfolio ( 𝑅𝑆𝑖𝑧𝑒,𝐵𝑀 ) in Columns 4-6. The variable of interest is the triple interaction term
𝑖,𝑡
∆𝐶𝑎𝑠ℎ ×𝑇𝑟𝑒𝑎𝑡 ×𝑃𝑜𝑠𝑡 , where ∆𝐶𝑎𝑠ℎ is the change in cash and marketable securities from quarter
𝑖,𝑡 𝑖 𝑖,𝑡 𝑖,𝑡
t-1 to t, scaled by total book assets in quarter t-1. Robust t-statistics are reported in parentheses and
calculated using standard errors clustered at the firm level. *, **, and *** denote statistical significance at
the 10%, 5%, and 1% levels, respectively.
r - RIND r - RSize, BM
Indep. Var. (1) (2) (3) (4) (5) (6)
ΔCash × Treat ×Post 0.294** 0.293** 0.341** 0.268** 0.265** 0.305**
(2.09) (2.12) (2.52) (2.09) (2.08) (2.37)
Treat × Post 0.008 0.008 0.008 0.013* 0.013* 0.013*
(1.16) (1.12) (1.11) (1.96) (1.93) (1.93)
ΔCash × Treat -0.006 -0.007 -0.121 0.002 0.002 -0.081
(-1.08) (-1.15) (-1.26) (0.39) (0.32) (-0.88)
ΔCash × Post -0.155 -0.167* -0.194** -0.091 -0.098 -0.123
(-1.47) (-1.66) (-1.99) (-0.97) (-1.07) (-1.30)
Treat -0.120 -0.113 -0.007 -0.084 -0.077 0.002
(-1.11) (-1.11) (-1.17) (-0.89) (-0.84) (0.29)
ΔCash 0.156* 0.193** 0.182* 0.099 0.128* 0.119
(1.75) (2.24) (1.86) (1.32) (1.69) (1.24)
Firm characteristics N N Y N N Y
Firm characteristics × ΔCash N Y Y N Y Y
Industry time trend Y Y Y Y Y Y
Year-quarter FE Y Y Y Y Y Y
Cohort FE Y Y Y Y Y Y
Firm FE Y Y Y Y Y Y
Obs. 17918 17918 17918 18088 18088 18088
Adj R2 0.041 0.047 0.048 0.056 0.061 0.062
38
Electronic copy available at: https://ssrn.com/abstract=3683046

Table 10: Bias in analyst forecasts

This table re-estimates Eq. (3) but with ICC models estimated based on three alternative modified EPS
measures. The first two measures are calculated using the following formula:
𝑚𝑜𝑑𝑖𝑓𝑖𝑒𝑑
|     |     | 𝐸𝑃𝑆 |     | = 𝑥 𝐿𝑜𝑤𝐸𝑃𝑆 |     | +(1−𝑥 | )𝐻𝑖𝑔ℎ𝐸𝑃𝑆 |     | ,   |     |     | (8)  |
| --- | --- | --- | --- | ---------- | --- | ----- | -------- | --- | --- | --- | --- | ---- |
|     |     | 𝑖,𝑡 |     | 𝑖          |     | 𝑖,𝑡   | 𝑖        |     | 𝑖,𝑡 |     |     |      |
where 𝐿𝑜𝑤𝐸𝑃𝑆  and 𝐻𝑖𝑔ℎ𝐸𝑃𝑆  denote the lowest and the highest earnings forecast available for firm i
|     | 𝑖,𝑡 |     | 𝑖,𝑡 |     |     |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
in quarter t, respectively. In Column 1, we define 𝑥  as the percentile ranking of the firm’s consensus one-
𝑖
year ahead signed earnings forecast errors in quarter t-1. The average cost of equity capital estimated using
this modified earnings forecast measure is labeled as 𝑅𝐹𝐸. In Column 2, we define 𝑥
 as the percentile
|     |     |     |     |     |     | 𝑖,𝑡 |     |     |     | 𝑖   |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
ranking of the firm’s net external financing over the past year and label the estimated average cost of equity
capital as 𝑅𝐸𝑥𝑡𝐹𝑖𝑛. In Column 3, we remove forecasts made by affiliated analysts and use the median
𝑖,𝑡
forecast made by unaffiliated analysts as the consensus forecast. The resulting estimate of the average cost
of equity is labeled 𝑅 𝑈𝑛𝑎𝑓𝑓𝑖𝑙𝑖𝑎𝑡𝑒𝑑 . The independent variables are defined in the same way as those in Table
𝑖,𝑡
3. Robust t-statistics are reported in parentheses and calculated using standard errors clustered at the firm
level. *, **, and *** denote statistical significance at the 10%, 5%, and 1% levels, respectively.

|     |                      |     |     |     |           | RFE  |            | RExtFin  |     | RUnaffiliated  |          |     |
| --- | -------------------- | --- | --- | --- | --------- | ---- | ---------- | -------- | --- | -------------- | -------- | --- |
|     | Indep. Var.          |     |     |     |           | (1)  |            | (2)      |     |                | (3)      |     |
|     | Treat ×Post          |     |     |     | -0.309**  |      | -0.299**   |          |     | -0.320**       |          |     |
|     |                      |     |     |     | (-2.22)   |      |            | (-2.15)  |     |                | (-2.36)  |     |
|     | Treat                |     |     |     | -0.007    |      |            | -0.039   |     |                | 0.083    |     |
|     |                      |     |     |     | (-0.06)   |      |            | (-0.31)  |     |                | (0.64)   |     |
|     | logSize              |     |     |     | -0.642*   |      | -1.049***  |          |     | -0.733**       |          |     |
|     |                      |     |     |     | (-1.86)   |      |            | (-2.95)  |     |                | (-2.18)  |     |
|     | BM                   |     |     |     | 1.697***  |      | 1.601***   |          |     | 1.575***       |          |     |
|     |                      |     |     |     | (4.32)    |      |            | (4.01)   |     |                | (4.14)   |     |
|     | Leverage             |     |     |     | 4.659***  |      | 4.777***   |          |     | 4.673***       |          |     |
|     |                      |     |     |     | (3.51)    |      |            | (3.62)   |     |                | (3.62)   |     |
|     | Ret                  |     |     |     | 0.083*    |      | 0.155***   |          |     | 0.090**        |          |     |
|     |                      |     |     |     | (1.65)    |      |            | (3.05)   |     |                | (1.97)   |     |
|     | StdRet               |     |     |     | 1.867***  |      | 2.245***   |          |     | 1.979***       |          |     |
|     |                      |     |     |     | (2.98)    |      |            | (3.45)   |     |                | (3.17)   |     |
|     |                      |     |     |     |           |      |            |          |     |                |          |     |
|     | Industry time trend  |     |     |     |           | Y    |            | Y        |     |                | Y        |     |
|     | Year-quarter FE      |     |     |     |           | Y    |            | Y        |     |                | Y        |     |
|     | Cohort FE            |     |     |     |           | Y    |            | Y        |     |                | Y        |     |
|     | Firm FE              |     |     |     |           | Y    |            | Y        |     |                | Y        |     |
|     | Obs.                 |     |     |     | 15500     |      |            | 15500    |     |                | 15500    |     |
|     | Adj R2               |     |     |     | 0.789     |      |            | 0.781    |     |                | 0.822    |     |

39

Electronic copy available at: https://ssrn.com/abstract=3683046

Table 11: Robustness

Panel A of this table reports the results of several robustness tests using the propensity score matched sample. In Column 1, we re-estimate Eq. (3)
with two additional regressors, 𝑇𝑟𝑒𝑎𝑡 ×𝑃𝑜𝑠𝑡 (−2) and 𝑇𝑟𝑒𝑎𝑡 ×𝑃𝑜𝑠𝑡 (−1), where 𝑃𝑜𝑠𝑡(−𝑗),𝑗 = 1 or 2, takes value 1 in the jth quarter before
|     |     | 𝑖   | 𝑖,𝑡 |     |     | 𝑖   | 𝑖,𝑡 |     |     |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
a firm switches to EDGAR filing and zero otherwise. In Columns 2–4, we report the results of three falsification tests. In the first, we define pseudo-
event dates (April 1991–May 1994) for the eight cohorts of EDGAR filers as two years prior to the actual event dates (April 1993–May 1996). We
then re-estimate Eq. (3) with the 𝑃𝑜𝑠𝑡  dummy redefined based on this pseudo-event schedule. In the second test, reported in Column 3, we set
𝑖,𝑡
pseudo-event dates (April 1989–May 1992) as four years prior to the actual dates (April 1993–May 1996). In the third test, reported in Column 4,
we set pseudo-event dates (April 1995–May 1998) as two years after the actual dates. In Columns 5 and 6, we re-estimate Eq. (3) with two alternative
measures of the implied cost of capital, 𝑅𝑃𝑆𝑆 and 𝑅𝑃𝐸𝐺. The former is estimated based on the approach proposed by Pastor, Sinha, and Swaminathan
(2008), and the latter is based on the price-earnings growth (PEG) ratio model. In Column 7, we re-estimate Eq. (3) with standard errors clustered
at the firm and year-quarter levels. In Column 8, we redefine the event month as January 1994 for firms that filed in EDGAR before 1994. For these
firms, the modified 𝑃𝑜𝑠𝑡  variable takes value 1 from Q2 1994 onward and zero otherwise. In addition, we create an Interim indicator for these
𝑖,𝑡
firms during this interim period. Except for Columns 5-6, the dependent variable is 𝐶𝑂𝐶 . Robust t-statistics are reported in parentheses and
𝑖,𝑡
calculated using standard errors clustered at the firm level. *, **, and *** denote statistical significance at the 10%, 5%, and 1% levels, respectively.
Panel A: Pre-trend, falsification tests, two-way clustering, interim dummy, and alternative cost of capital measures
|     |     |     | Falsification  |     | Falsification  |     | Falsification  |     |     |     |     | Cluster at firm  |     | Include Interim  |     |     |
| --- | --- | --- | -------------- | --- | -------------- | --- | -------------- | --- | --- | --- | --- | ---------------- | --- | ---------------- | --- | --- |
   Pre-trend  Test I  Test II  Test III  RPSS  RPEG  and time  dummy
| Indep. Var.  |     | (1)  |     | (2)  | (3)  |     | (4)  |     | (5)  |     | (6)  |     | (7)  |     | (8)  |     |
| ------------ | --- | ---- | --- | ---- | ---- | --- | ---- | --- | ---- | --- | ---- | --- | ---- | --- | ---- | --- |
Treat × Post  -0.454***  -0.212  0.122  -0.164  -0.681***  -0.537***  -0.395**  -0.425***
  (3.20)  (-0.97)  (0.80)  (-0.54)  (-2.68)  (-3.53)  (2.95)  (3.14)
| Treat × Post (-2)    |     | -0.110  |     |     |     |     |     |     |     |     |     |     |     |     |     |         |
| -------------------- | --- | ------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ------- |
|                      |     | (0.70)  |     |     |     |     |     |     |     |     |     |     |     |     |     |         |
| Treat × Post (-1)    |     | -0.119  |     |     |     |     |     |     |     |     |     |     |     |     |     |         |
|                      |     | (1.28)  |     |     |     |     |     |     |     |     |     |     |     |     |     |         |
| Treat × Interim      |     |         |     |     |     |     |     |     |     |     |     |     |     |     |     | -0.153  |
|                      |     |         |     |     |     |     |     |     |     |     |     |     |     |     |     | (0.90)  |
| Firm-level controls  |     |         | Y   |     | Y   | Y   |     | Y   |     | Y   |     | Y   |     | Y   |     | Y       |
| Industry time trend  |     |         | Y   |     | Y   | Y   |     | Y   |     | Y   |     | Y   |     | Y   |     | Y       |
| Year-quarter FE      |     |         | Y   |     | Y   | Y   |     | Y   |     | Y   |     | Y   |     | Y   |     | Y       |
Y
| Cohort FE  |     |        | Y   |       | Y   | Y      |     | Y     |        | Y   |     | Y     |     | Y      |     |        |
| ---------- | --- | ------ | --- | ----- | --- | ------ | --- | ----- | ------ | --- | --- | ----- | --- | ------ | --- | ------ |
| Firm FE    |     |        | Y   |       | Y   | Y      |     | Y     |        | Y   |     | Y     |     | Y      |     | Y      |
| Obs.       |     | 15500  |     | 9635  |     | 10850  |     | 3051  | 13152  |     |     | 8939  |     | 15500  |     | 15500  |
Adj R2  0.845  0.810  0.841  0.857  0.792  0.830  0.845  0.845
|     |     |     |     |     |     |     |     |     |     |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
40

Electronic copy available at: https://ssrn.com/abstract=3683046

Table 11 (cont’d)
Panel B of the table reports the average cost of capital effect of EDGAR adoption using two alternative estimation methods, based on Cengiz, Dube,
Lindner, and Zipperer (2019); and Callaway and Sant’Anna (2021). In these tests, we include only those firms in EDGAR phase-in groups 2-5 as
our treated firms. In Column 1, we report the result based on Cengiz et al. (2019). Specifically, for each treated firm, we identify a matching clean
control firm using the estimated propensity scores from a logit model. We then re-estimate Eq. (3) with this smaller sample of matched pairs of
firms. The estimate of the interaction term 𝑇𝑟𝑒𝑎𝑡 ×𝑃𝑜𝑠𝑡 is reported in the main entry, and the robust t-statistic calculated using standard errors
𝑖 𝑖,𝑡
clustered at the firm level is reported in parentheses. The number of firm-quarter observations and adjusted-R2 are 11,249 and 0.857, respectively.
In Columns 2 and 3, we report the estimation results based on Callaway and Sant’Anna (2021). Column 2 assumes unconditional parallel trends,
and Column 3 assumes that parallel trends hold between treated and control firms after conditioning on covariates (i.e., the variables listed in Table
3A in our setting). The estimates of the cost of capital effect of EDGAR adoption are reported in the main entries, and the t-statistics calculated
based on the bootstrap procedure described in Callaway and Sant’Anna (2021) are reported in parentheses. The number of observations is 19,432
firm-quarters. *, **, and *** denote statistical significance at the 10%, 5%, and 1% levels, respectively.
Panel B: Alternative estimation methods
Callaway and Sant’Anna (2021)
Cengiz, Dube, Lindner, and
Zipperer (2019) Unconditional Conditional
(1) (2) (3)
-0.477*** -0.431*** -0.482***
(-3.01) (-3.60) (-4.03)
41
Electronic copy available at: https://ssrn.com/abstract=3683046

Appendix A: EDGAR phase-in schedule
This appendix documents the phase-in schedule for the SEC’s EDGAR system for each group of firms
according to SEC Release No. 33-6977.
April 26, 1993: Phase-in of Group 1.
July 19, 1993: Phase-in of Group 2.
October 4, 1993: Phase-in of Group 3.
December 6, 1993: Phase-in of Group 4.
August 1994: Phase-in of Group 5.
November 1994: Phase-in of Group 6.
May 1995: Phase-in of Group 7.
August 1995: Phase-in of Group 8.
November 1995: Phase-in of Group 9.
May 1996: Phase-in of Group 10.
42
Electronic copy available at: https://ssrn.com/abstract=3683046

Appendix B: Implied cost of equity capital models
This appendix describes the six implied cost of equity capital (ICC) models we use in this paper. We estimate these
models at the end of each quarter 𝜏 from Q2 1992 to Q2 1997.

| ICC model           | Formula and assumptions  |      |      |                        |     |                        |       |
| ------------------- | ------------------------ | ---- | ---- | ---------------------- | --- | ---------------------- | ----- |
|                     |                          |      |      |                        |     |                        |       |
| Gebhardt, Lee, and  |                          |      |      | (𝑥̂ 𝜏+𝑘 − 𝑅 ∙ 𝐵𝑉𝜏+𝑘−1) |     | (𝑥̂ 𝜏+12 − 𝑅 ∙ 𝐵𝑉𝜏+11) |       |
|                     | 𝑃                        | = 𝐵𝑉 | +∑11 |                        | +   |                        | ,     |
|                     | 𝜏                        | 𝜏    | 𝑘=1  | (1+𝑅)𝑘                 |     | 𝑅(1+𝑅)11               |       |
Swaminathan
|     |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- |
(2001)
where 𝑃 is the stock price of a firm at date τ, R is the implied cost of equity capital, 𝐵𝑉 is the book equity
𝜏 𝜏
per share at date τ, and 𝐵𝑉  is the expected book equity per share at [(date 𝜏)+(𝑘−1) years]. 𝑥̂
𝜏+𝑘−1 𝜏+𝑘
is the expected future earnings per share for the period [(date 𝜏)+(𝑘−1) years,(date 𝜏)+𝑘 years].
𝑥̂  and 𝑥̂  are obtained directly from median analyst one- and two-year ahead earnings per share
|     | 𝜏+1 |     | 𝜏+2 |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- |
forecasts in I/B/E/S. 𝑥̂  is estimated by the relation: 𝑥̂ =𝑥̂ ∙(1+𝑙𝑡𝑔), where 𝑙𝑡𝑔 is the forecast of
|     |     |     |     | 𝜏+3 |     |     | 𝜏+3 𝜏+2 |
| --- | --- | --- | --- | --- | --- | --- | ------- |
long-term earnings growth from I/B/E/S. After the first three years, the forecasted return on equity (i.e.,
𝑥̂ /𝐵𝑉 ) is assumed to revert linearly to the historical sector-specific median return on equity (ROE)
𝜏+𝑘 𝜏+𝑘−1
by year 11 and remains constant afterward. We identify each sector by its two-digit SIC code and compute
the median ROE using data over the past ten years for all firms with nonnegative earnings. The expected
−𝑑̂
future book equity is calculated based on clean surplus accounting: 𝐵 = 𝐵 +𝑥̂ , where
𝜏+𝑘 𝜏+𝑘−1 𝜏+𝑘 𝜏+𝑘
𝑑̂  is the expected dividend per share at time 𝜏+𝑘. The dividend payout ratio is estimated as the current
𝜏+𝑘
dividends divided by the current earnings for firms with positive earnings or as current dividends divided
by (0.06  total assets) for firms with negative earnings. We use a numerical approximation program
to solve for the implied cost of capital R. This model represents a special case of the residual income
valuation model.

Claus and Thomas  (𝑥̂ 𝜏+𝑘 − 𝑅 ∙ 𝐵𝑉𝜏+𝑘−1) (𝑥̂ 𝜏+5 − 𝑅 ∙ 𝐵𝑉𝜏+4)(1+𝑔)
|         | 𝑃   | = 𝐵𝑉 | +∑5 |        | +   |             | ,     |
| ------- | --- | ---- | --- | ------ | --- | ----------- | ----- |
|         | 𝜏   | 𝜏    | 𝑘=1 |        |     |             |       |
| (2001)  |     |      |     | (1+𝑅)𝑘 |     | (𝑅−𝑔)(1+𝑅)5 |       |

where 𝑃, 𝐵𝑉, 𝐵𝑉 , 𝑥̂ , and 𝑥̂  are the same as those defined in the description of the Gebhardt,
|     |     | 𝜏   | 𝜏 𝜏+𝑘−1 | 𝜏+1 | 𝜏+2 |     |     |
| --- | --- | --- | ------- | --- | --- | --- | --- |
Lee, and Swaminathan (2001) model. 𝑥̂ ,𝑘 = 3 to 5, is estimated by the relation: 𝑥̂ =𝑥̂ ∙(1+
𝜏+𝑘 𝜏+𝑘 𝜏+𝑘−1
𝑙𝑡𝑔), where 𝑙𝑡𝑔 is the forecast of long-term earnings growth from I/B/E/S. After the first five years, the
nominal residual income (𝑥̂  − 𝑅 ∙ 𝐵𝑉 ) is assumed to grow at the rate 𝑔, which is set to the
|     |     |     |     | 𝜏+𝑘 |     | 𝜏+𝑘−1 |     |
| --- | --- | --- | --- | --- | --- | ----- | --- |
contemporaneous (annualized) risk-free rate minus 3%. Then, we use a numerical approximation program
to solve for the implied cost of capital R. This model represents a special case of the residual income
valuation model.

| Ohlson and  |     |         | (𝑔𝑆𝑇 − 𝑔𝐿𝑇 + 𝑅 ∙ 𝑑̂ |             |     |     |     |
| ----------- | --- | ------- | ------------------- | ----------- | --- | --- | --- |
|             |     | 𝑥̂ 𝜏+1∙ |                     | 𝜏+1/𝑥̂ 𝜏+1) | ,   |     |     |
𝑃 𝜏 =
| Juettner-Nauroth  |     | 𝑅   |     | (𝑅−𝑔𝐿𝑇) |     |     |     |
| ----------------- | --- | --- | --- | ------- | --- | --- | --- |
| (2005)            |     |     |     |         |     |     |     |
where 𝑃 , 𝑥̂ , and 𝑑̂  are the same as those defined in the description of the Gebhardt, Lee, and
|     |     | 𝜏   | 𝜏+1 | 𝜏+1 |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- |
Swaminathan (2001) model. Following Gode and Mohanram (2003), we set the short-term growth rate 𝑔
𝑆𝑇
as the average between the percentage change from one-year-ahead to two-year-ahead earnings forecast and
the five-year-ahead earnings growth forecast provided by financial analysts in the I/B/E/S database. The
growth in abnormal earnings per share beyond the first year is referred to as the long-term growth rate 𝑔 ,
𝐿𝑇
which is assumed to equal the contemporaneous (annualized) risk-free rate minus 3%. The implementation
of this model requires a positive change in forecasted earnings to yield a numerical solution. We use a
numerical approximation program to solve for the implied cost of capital R. This model represents a
special case of the abnormal earnings growth valuation model proposed by Ohlson and Juettner-Nauroth
(2005).

| Modified price-  |     | (𝑥̂ 𝜏+2 −𝑥̂ | 𝜏+1+ 𝑅 ∙ 𝑑̂ | 𝜏+1) |     |     |     |
| ---------------- | --- | ----------- | ----------- | ---- | --- | --- | --- |
|                  | 𝑃   | =           |             | ,    |     |     |     |
| earnings growth  | 𝜏   |             | 𝑅2          |      |     |     |     |
| ratio model      |     |             |             |      |     |     |     |
where 𝑃, 𝑥̂ , 𝑥̂ , and 𝑑̂  are the same as those defined in the description of the Gebhardt, Lee, and
| (MPEG) by Easton  |     | 𝜏   | 𝜏+1 𝜏+2 | 𝜏+1 |     |     |     |
| ----------------- | --- | --- | ------- | --- | --- | --- | --- |
(2004)  Swaminathan (2001) model. The implementation of this model requires a positive change in forecasted
earnings to yield a numerical solution. We use a numerical approximation program to solve for the implied
cost of capital R. This model is also a special case of the abnormal earnings growth valuation model proposed
by Ohlson and Juettner-Nauroth (2005).
|     |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- |
43

Electronic copy available at: https://ssrn.com/abstract=3683046

| ICC model       | Formula and assumptions  |      |     |     |     |     |
| --------------- | ------------------------ | ---- | --- | --- | --- | --- |
| Price-earnings  | (𝑥̂ 𝜏+5 −𝑥̂              | 𝜏+4) |     |     |     |     |
|                 | 𝑃 =                      | ,    |     |     |     |     |
𝜏
| growth ratio (PEG)  |     | 𝑅2  |     |     |     |     |
| ------------------- | --- | --- | --- | --- | --- | --- |

by Botosan and
Plumlee (2005)  where 𝑃 is the stock price of a firm at date τ, R is the implied cost of equity capital, 𝑥̂  is the expected
|     | 𝜏   |     |     |     |     | 𝜏+𝑘 |
| --- | --- | --- | --- | --- | --- | --- |
future earnings per share for the period [(date 𝜏)+(𝑘−1) years,(date 𝜏)+𝑘 years]. 𝑥̂  and 𝑥̂  are
𝜏+1 𝜏+2
obtained directly from median analyst one- and two-year ahead earnings per share forecasts in I/B/E/S.
𝑥̂ ,𝑘 = 3 to 5, is estimated by the relation: 𝑥̂ =𝑥̂ ∙(1+𝑙𝑡𝑔), where 𝑙𝑡𝑔 is the forecast of long-
|     | 𝜏+𝑘 |     |     | 𝜏+𝑘 | 𝜏+𝑘−1 |     |
| --- | --- | --- | --- | --- | ----- | --- |
term earnings growth from I/B/E/S.

| Pastor, Sinha and  | 𝑃 = ∑15 | 𝑥̂ 𝜏+𝑘 (1− 𝑏𝜏+𝑘) | + 𝑥̂ 𝜏+16 ,    |     |     |     |
| ------------------ | ------- | ---------------- | -------------- | --- | --- | --- |
𝜏 𝑘=1
| Swaminathan  |     | (1+𝑅)𝑘 | 𝑅(1+𝑅)15 |     |     |     |
| ------------ | --- | ------ | -------- | --- | --- | --- |
(2008)  where 𝑃  is the stock price of a firm at date τ, and R is the implied cost of equity capital. 𝑥̂  is the
𝜏 𝜏+𝑘
expected future earnings per share for the period [(date 𝜏)+(𝑘−1) years,(date 𝜏)+𝑘 years]. 𝑥̂
𝜏+1
and 𝑥̂ 𝜏+2  are obtained directly from median analyst one- and two-year ahead earnings per share forecasts
in I/B/E/S. 𝑥̂  is estimated by the relation: 𝑥̂ =𝑥̂ ∙(1+𝑙𝑡𝑔), where 𝑙𝑡𝑔 is the forecast of long-
|     |     | 𝜏+3 |     | 𝜏+3 | 𝜏+2 |     |
| --- | --- | --- | --- | --- | --- | --- |
term earnings growth from I/B/E/S. Firms with growth rates above 100% (below 2%) are assigned values
of 100% (2%). The plowback rate for the first 2 years (𝑏 𝜏+𝑘 , where k=1, 2) is assumed to be one minus the
firm’s most recent net payout ratio (which is the sum of dividends and share repurchases minus any
issuance of new stock, scaled by net income).

The forecasted earnings 𝑥̂  for 𝑘 = 4 to 16 are calculated as 𝑥̂ =𝑥̂ ∙(1+𝑔 ), with 𝑔 =
|     |     |     | 𝜏+𝑘 |     | 𝜏+𝑘 | 𝜏+𝑘−1 𝜏+𝑘 𝜏+𝑘 |
| --- | --- | --- | --- | --- | --- | ------------- |
𝑔 ∙𝑒𝑥𝑝[𝑙𝑜𝑔(𝑔/𝑔 )/(𝑇−1)]. We set 𝑔  as 𝑙𝑡𝑔, or as (𝑥̂ /𝑥̂ )−1 if 𝑙𝑡𝑔 is not available.
|     | 𝜏+𝑘−1 |     |  𝜏+3 | 𝜏+3 | 𝜏+2 | 𝜏+1 |
| --- | ----- | --- | ---- | --- | --- | --- |
𝑏𝜏+2−𝑏
The plowback rate 𝑏  for 𝑘 = 3 to 15 is calculated as 𝑏 =𝑏 − . That is, after the first
|     |     | 𝜏+𝑘 |     |     | 𝜏+𝑘 𝜏+𝑘−1 | 14  |
| --- | --- | --- | --- | --- | --------- | --- |
three years, the earnings growth rate is assumed to revert linearly to the long-run nominal GDP growth
rate 𝑔 by year 𝜏+17 and remains constant afterward. In addition, after the first two years, the plowback
rate is assumed to revert linearly to a steady-state value 𝑏 by year 𝜏+16. 𝑔 is the sum of the long-run real
|     | GDP growth rate and the long-run average rate of inflation, and 𝑏 |     |     |     | =𝑔/𝑅.  |     |
| --- | ----------------------------------------------------------------- | --- | --- | --- | ------ | --- |

44

Electronic copy available at: https://ssrn.com/abstract=3683046

Appendix C: Variable definitions
This appendix provides the definitions of the variables used in our analyses. Accounting variables are defined similarly for
quarterly and monthly data and are measured based on the latest data available from Compustat prior to the end of the period.
Variable Definition
Quarterly frequency
COC (%) Cost of equity in excess of the risk-free rate (in percent). The cost of equity is proxied by the equal-weighted average of the
implied cost of capital (ICC) estimates from four different models: Gebhardt et al. (2001), Claus and Thomas (2001), Ohlson
and Jeuttner-Nauroth (2005), and Easton (2004). The risk-free rate is the annualized one-month T-bill rate. (Sources: CRSP
and I/B/E/S)
RPC (%) First principal component of the four ICC estimates. (Sources: CRSP and I/B/E/S)
RModel fit (%) Weighted average of the four ICC estimates in excess of the risk-free rate (in percent), where the weight is the regression r-
squared of each individual ICC model. (Sources: CRSP and I/B/E/S)
RFE (%) Forecast error-adjusted cost of equity in excess of the risk-free rate (in percent). We first compute a modified earnings forecast
measure using Eq. (12), in which xi is the percentile ranking of firm i’s consensus one-year ahead signed earnings forecast
error in the previous quarter. We then use this modified earnings forecast to estimate the four ICC models. RFE is the
weighted average of the four ICC estimates in excess of the risk-free rate. (Sources: CRSP and I/B/E/S)
RExtFin (%) External financing-adjusted cost of equity in excess of the risk-free rate (in percent). It is calculated in the same way as RFE
except that xi is the percentile ranking of firm i’s net external financing over the past year. (Sources: CRSP, I/B/E/S, and
Compustat)
RUnaffiliated (%) Cost of equity in excess of the risk-free rate (in percent), calculated based on forecasts made by unaffiliated analysts only. It
is computed in the same way as COC, except that the consensus analyst forecast is replaced by the median forecast made by
unaffiliated analysts. We classify an analyst as affiliated if the brokerage house she works for is an underwriter for the covered
firm’s IPO in the past five years, SEOs in the past two years, or bond issues in the past year. (Sources: CRSP and I/B/E/S)
PostEDGAR A dummy variable that takes value 1 if firm i is subject to mandatory EDGAR filing by year-quarter t, zero otherwise.
Treat A dummy variable for treated firms.
Post A dummy variable for the post-event period.
logSize Natural logarithm of total book assets. (Source: Compustat)
BM Ratio of book value to market value of equity. (Source: Compustat)
Leverage Total debt divided by total book assets (Source: Compustat)
Ret Stock returns during the quarter. (Source: CRSP)
FBias One-year-ahead analyst forecast error. It is the difference between analysts’ consensus one-year ahead earnings forecast and
actual earnings, divided by total assets. (Sources: CRSP, Compustat, and I/B/E/S)
Age Number of years since a firm first appears in the Compustat database. (Source: Compustat)
Sales growth Growth of quarterly sales from four quarters earlier to the current quarter. (Source: Compustat)
Tangibility Net property, plant, and equipment divided by total assets. (Source: Compustat)
IO Number of shares held by institutional investors relative to the total number of shares outstanding. (Sources: Thomson-
Reuters 13F and CRSP)
R&D R&D expenditure scaled by total assets. (Source: Compustat)
ROA Ratio of net income to total assets. (Source: Compustat)
StdCF Standard deviation of the past 12 quarters’ cash flows from operations scaled by total assets. (Source: Compustat)
StdSales Standard deviation of the past 12 quarters’ sales scaled by total asset. (Source: Compustat)
Stock return Annualized stock return volatility. It is estimated by the standard deviation of the daily stock returns during the quarter
volatility (StdRet) multiplied by the squared root of 252. If there are fewer than 20 nonmissing daily returns in a given quarter, we set it as a
missing value. (Source: CRSP)
45
Electronic copy available at: https://ssrn.com/abstract=3683046

Variable  Definition
Quarterly frequency
Expected default  The probability that the value of a firm will fall below the face value of debt at the one-year forecasting horizon. Specifically,
probability  we follow the procedure described in Bharath and Shumway (2008) to estimate the following two nonlinear equations under
the Merton distance to default model:
|                                   |     |     |     |     | ln(𝑉         | 2)𝑇 |          |     |       |     |     |     |
| --------------------------------- | --- | --- | --- | --- | ------------ | --- | -------- | --- | ----- | --- | --- | --- |
| (1) 𝐸=𝑉𝑁(𝑑1)−𝑑−𝑟𝑇𝐹𝑁(𝑑2),where 𝑑1= |     |     |     |     | 𝐹 )+(𝑟+0.5𝜎𝑉 |     |          |     |       |     |     |     |
|                                   |     |     |     |     |              |     | ,𝑑2=𝑑1−𝜎 | 𝑉   | √𝑇.   |     |     |     |
𝜎𝑉√𝑇
E and V refer to the market value of the firm’s equity and assets, respectively. F is the face value of debt, 𝜎  is the volatility
𝑉
of assets, and r is the risk-free rate. 𝑁(∙) is the cumulative standard normal distribution function.
𝑉
| (2) 𝜎 | =( )𝑁(𝑑1)𝜎 |     | −𝑑−𝑟𝑇𝐹𝑁(𝑑2), where 𝜎 |     |  the volatility of the firm’s equity.  |     |     |     |     |     |     |     |
| ----- | ---------- | --- | -------------------- | --- | -------------------------------------- | --- | --- | --- | --- | --- | --- | --- |
|       | 𝐸 𝐸        | 𝑉   |                      |     | 𝐸                                      |     |     |     |     |     |     |     |
We set the forecasting horizon T to one year, and use the observed values of a firm’s E, 𝜎 , F, and r as the input to solve for
𝐸
𝜎 .
𝑉

AccrualsMod_Jones
Absolute value of discretionary accruals scaled by the previous quarter's total assets, where the discretionary accruals are
estimated based on the modified Jones (1991) model. We follow a similar approach used by Shivakumar (2000) and
Armstrong et al. (2013) to estimate expected accruals. Specifically, for each 2-digit SIC industry-quarter with at least 15
observations, we estimate the cross-sectional version of the modified Jones model as follows:
|     |     | 𝑎𝑐𝑖,𝑡 | =𝛽  | +𝛽 [(∆𝑟𝑒𝑣 | −∆𝑟𝑒𝑐 )/𝐴 |       | ]+𝛽 (𝑝𝑝𝑒 | /𝐴  | )+𝜀   | ,   |     | (A1)  |
| --- | --- | ----- | --- | --------- | --------- | ----- | -------- | --- | ----- | --- | --- | ----- |
|     |     |       | 1   | 2         | 𝑖,𝑡 𝑖,𝑡   | 𝑖,𝑡−1 | 3        | 𝑖,𝑡 | 𝑖,𝑡−1 | 𝑖,𝑡 |     |       |
𝐴𝑖,𝑡−1
where 𝑎𝑐  denotes total accruals of firm i in quarter t. We calculate total accruals as the difference between earnings before
𝑖,𝑡
extraordinary items and cash flows from operations. 𝐴  is the total assets for the firm at the end of quarter t-1; ∆𝑟𝑒𝑣  and
|     |     |     |     |     | 𝑖,𝑡−1 |     |     |     |     |     |     | 𝑖,𝑡 |
| --- | --- | --- | --- | --- | ----- | --- | --- | --- | --- | --- | --- | --- |
∆𝑟𝑒𝑐  refer to, respectively, the change in net sales and the change in accounts receivable, from quarter t-1 to quarter t;
𝑖,𝑡
𝑝𝑝𝑒 𝑖,𝑡  represents the gross property, plant, and equipment at the end of quarter t; and 𝜀 𝑖,𝑡  is the error term. We then estimate
expected accruals for firm i in quarter t as
𝐸̂𝑀𝑜𝑑_𝐽𝑜𝑛𝑒𝑠
|     |     |     |     | =𝛽̂ +𝛽̂ | [(∆𝑟𝑒𝑣 −∆𝑟𝑒𝑐 |     | )/𝐴   | ]+𝛽̂ (𝑝𝑝𝑒 | /𝐴  | ),    |     | (A2)  |
| --- | --- | --- | --- | ------- | ------------ | --- | ----- | --------- | --- | ----- | --- | ----- |
|     |     |     | 𝑖,𝑡 | 1       | 2 𝑖,𝑡        | 𝑖,𝑡 | 𝑖,𝑡−1 | 3         | 𝑖,𝑡 | 𝑖,𝑡−1 |     |       |
where 𝛽̂ ,𝛽̂ , and 𝛽̂  are the OLS estimates of 𝛽 , 𝛽 , and 𝛽 , respectively. The absolute discretionary accruals are calculated
|     | 1 2 | 3   |     |     | 1 2 | 3   |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
as
|     |     |     |     | 𝐴𝑐𝑐𝑟𝑢𝑎𝑙𝑠𝑀𝑜𝑑_𝐽𝑜𝑛𝑒𝑠 |     | 𝑎𝑐𝑖,𝑡  | −𝐸̂𝑀𝑜𝑑_𝐽𝑜𝑛𝑒𝑠|  |     |     |     |     |       |
| --- | --- | --- | --- | ----------------- | --- | ------ | -------------- | --- | --- | --- | --- | ----- |
|     |     |     |     |                   | =|  |        |                |     |     |     |     | (A3)  |
|     |     |     |     |                   | 𝑖,𝑡 | 𝐴𝑖,𝑡−1 | 𝑖,𝑡            |     |     |     |     |       |

AccrualsDD  Absolute value of discretionary accruals scaled by the previous quarter's total assets, where the discretionary accruals are
estimated based on the Dechow and Dichev (2002) model. It is calculated using a similar approach as that for AccrualsMod_Jones
except that we replace Eq. (A1) with Eq. (A4). The absolute discretionary accruals (𝐴𝑐𝑐𝑟𝑢𝑎𝑙𝑠𝐷𝐷) are the absolute difference
between the actual accruals and the estimated expected accruals, with the latter calculated as the fitted value of Eq. (A4).
|     |     | 𝑎𝑐𝑖,𝑡 | =𝜃 +𝜃 | [(𝐶𝐹𝑂   | )/𝐴 ]+𝜃 | (𝐶𝐹𝑂 | /𝐴        | )+𝜃 | (𝐶𝐹𝑂 | /𝐴          | )+𝜖 ,    | (A4)  |
| --- | --- | ----- | ----- | ------- | ------- | ---- | --------- | --- | ---- | ----------- | -------- | ----- |
|     |     |       | 1     | 2 𝑖,𝑡−1 | 𝑖,𝑡−1   | 3    | 𝑖,𝑡 𝑖,𝑡−1 |     | 4    | 𝑖,𝑡+1 𝑖,𝑡−1 | 𝑖,𝑡      |       |
𝐴𝑖,𝑡−1
| where 𝐶𝐹𝑂 |  denotes cash flow from operations for firm i in quarter t.  |     |     |     |     |     |     |     |     |     |     |     |
| --------- | ------------------------------------------------------------ | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
𝑖,𝑡

AccrualsMC  Absolute value of discretionary accruals scaled by the previous quarter's total assets, where the discretionary accruals are
estimated based on the McNichols (2002) model. It is calculated using a similar approach as that for AccrualsMod_Jones except
that we replace Eq. (A1) with Eq. (A5). The absolute discretionary accruals (𝐴𝑐𝑐𝑟𝑢𝑎𝑙𝑠𝑀𝐶) are the absolute difference
between the actual accruals and the estimated expected accruals, with the latter calculated as the fitted value of Eq. (A5).
|     | 𝑎𝑐𝑖,𝑡 |     |     |     | 𝐶𝐹𝑂𝑖,𝑡)+𝛾 |     | 𝐶𝐹𝑂𝑖,𝑡+1)+𝛾 |     |     |     | 𝑔𝑝𝑝𝑒𝑖,𝑡)+𝜇 |     |
| --- | ----- | --- | --- | --- | --------- | --- | ----------- | --- | --- | --- | ---------- | --- |
=𝛾 1 +𝛾 2 [(𝐶𝐹𝑂 𝑖,𝑡−1 )/𝐴 𝑖,𝑡−1 ]+𝛾 3 ( 4 ( 5 [∆𝑟𝑒𝑣 𝑖,𝑡 /𝐴 𝑖,𝑡−1 ]+𝛾 6 ( 𝑖,𝑡 .  (A5)
|     | 𝐴𝑖,𝑡−1 |     |     |     | 𝐴𝑖,𝑡−1 |     | 𝐴𝑖,𝑡−1 |     |     |     | 𝐴𝑖,𝑡−1 |     |
| --- | ------ | --- | --- | --- | ------ | --- | ------ | --- | --- | --- | ------ | --- |

CAPX  Capital expenditure scaled by lagged total book assets, where capital expenditure is measured by change in net property,
plant, and equipment plus depreciation. (Source: Compustat)
ΔCAPX  Change in capital expenditure, scaled by lagged total book assets. (Source: Compustat)
Cash  Cash and marketable securities, scaled by lagged total book assets. (Source: Compustat)
ΔCash  Change in cash and marketable securities, scaled by lagged total book assets. (Source: Compustat)

46

Electronic copy available at: https://ssrn.com/abstract=3683046

Variable Definition
Quarterly frequency
Fscore F-score calculated based on Model 1 of Dechow et al. (2011). Specifically, for each firm-quarter, we use Model 1 in Table
7 of Dechow et al. (2011) to calculate the predicted value 𝑧 of the model as follows:
𝑧=−0.7893+0.790×𝑅𝑠𝑠𝑡𝐴𝑐𝑐+2.518×𝐶ℎ𝑅𝑒𝑐+1.191×𝐶ℎ𝐼𝑛𝑣+1.979×𝑆𝑜𝑓𝑡𝐴𝑠𝑠𝑒𝑡𝑠+0.171×𝐶ℎ𝐶𝑠−
0.932×𝐶ℎ𝑅𝑜𝑎+1.029×𝐼𝑠𝑠𝑢𝑒, (A6)
where 𝑅𝑠𝑠𝑡𝐴𝑐𝑐 denotes the accruals calculated based on Richardson, Sloan, Soliman, and Tuna (2005); 𝐶ℎ𝑅𝑒𝑐 is the change
in receivables during the period (from the end of quarter t-1 to the end of quarter t) scaled by average total assets during the
period; 𝐶ℎ𝐼𝑛𝑣 is the change in inventory during the quarter scaled by average total assets during the period; 𝐶ℎ𝐶𝑠 is the
percentage change in cash sales during the quarter; 𝐶ℎ𝑅𝑜𝑎 is change in return on assets from quarter t-1 to quarter t;
𝑆𝑜𝑓𝑡𝐴𝑠𝑠𝑒𝑡𝑠 is calculated as (total assets  gross property, plant, and equipment  cash and cash equivalent) scaled by total
assets at the end of the quarter; 𝐼𝑠𝑠𝑢𝑒 is an indicator variable coded 1 if the firm issued securities during the quarter. Because
the model is estimated based on a logistic regression, the probability of misstatement 𝑌 is the cumulative standard logistic
1 𝑒𝑧
distribution function, evaluated at predicted value 𝑧. That is, 𝑌= = . We then use the unconditional probability
1+𝑒−𝑧 1+𝑒𝑧
0.0037 provided by Dechow et al. (2011) to calculate the F-score as 𝑌/0.0037. (Source: Compustat and Dechow et al. 2011)
HighF_20p A dummy variable that takes the value of 1 if the firm's Fscore ranks among top 20% of the sample in the quarter.
r - RIND A firm's quarterly stock return minus the corresponding value-weighted average industry return in the same quarter, where
industries are defined based on the Fama–French 48-industry classification. (Professor Kenneth French's website.)
r - RSize,BM A firm's quarterly stock return minus the corresponding value-weighted Fama–French size and book-to-market portfolio
return in the same quarter. (Professor Kenneth French's website.)
Net financing Total equity issuance minus repurchases plus debt issuance minus debt redemption, scaled by lagged total book assets.
(Source: Compustat)
ΔEarnings Change in earnings before extraordinary items plus interest, deferred tax credits, and investment tax credits, scaled by lagged
total book assets. (Source: Compustat)
ΔNetAsset Change in net assets, scaled by lagged total book assets. Net assets are total assets minus cash holdings. (Source: Compustat)
ΔR&D Change in R&D expenditure, scaled by lagged total book assets. (Source: Compustat)
ΔInterest Change in interest expense, scaled by lagged total book assets. (Source: Compustat)
ΔDividend Change in common dividends paid, scaled by lagged total book assets. (Source: Compustat)
Interim For firms that filed in EDGAR before 1994, this dummy variable takes value 1 from Q3 1993 to Q1 1994, 0 otherwise. For
firms that began filing in EDGAR after 1994, this variable takes value 0.
Monthly frequency
logAmihud Natural logarithm of the Amihud illiquidity measure. For each stock, we first calculate the ratio of its daily absolute return
to its dollar trading volume on the day. We then average the ratio over the month, multiply it by 106, and apply a natural log
transformation. (Source: CRSP)
Effective bid-ask Relative effective spread (in percent). It is calculated as twice the difference between the execution price and the midpoint
spread (%) of the prevailing best quotes divided by the midpoint of the prevailing best quotes, averaged over all intraday spreads for the
day and then over all trading days in the month. (Source: TAQ)
Quoted bid-ask Relative quoted spread (in percent). It is calculated as the spread of the national best bid and ask quotes divided by the
spread (%) midpoint of the quotes, averaged over all intraday spreads for the day and then over all trading days in the month. (Source:
TAQ)
Ret Stock returns during the month. (Source: CRSP)
Prc Stock price at the end of the month. (Source: CRSP)
StdRet Annualized stock return volatility. It is estimated by the standard deviation of the daily stock returns during the month
multiplied by the squared root of 252. If there are fewer than 15 nonmissing daily returns in a given month, we set it as a
missing value. (Source: CRSP)
47
Electronic copy available at: https://ssrn.com/abstract=3683046