Received: 7 August 2025 | Revised: 16 March 2026 | Accepted: 17 March 2026
DOI: 10.1002/rfe.70047
ORIGINAL ARTICLE
Does informing investors tip off competitors? Evidence
from the EDGAR log
Cagri Berk Onuk 1 | Andy Fodor 2 | Dean Diavatopoulos 3
1College of Business and Public
Abstract
Management, Wenzhou- Kean
University, Wenzhou, China Using data from the EDGAR log, we construct a novel metric capturing the in-
2College of Business, Ohio University, tensity of information acquisition about a firm by its competitors relative to in-
Athens, Ohio, USA
vestors, who comprise the intended audience for regulatory disclosure. We show
3Albers School of Business &
that greater information acquisition by rivals, relative to investors, is more pro-
Economics, Seattle University, Seattle,
Washington, USA nounced for younger firms, R&D- intensive firms, and firms in more competitive
industries. Firms subject to greater relative information acquisition by rivals in-
Correspondence
vest less, have lower innovation, and suffer financially, both in terms of profit-
Andy Fodor, Albers School of Business
& Economics, Seattle University, ability and valuation. Taken together, these findings are suggestive of a negative
Seattle, WA, USA.
externality of mandatory disclosure requirements.
Email: fodora@ohio.edu
KEYWORDS
competition, disclosure, EDGAR log, information acquisition, innovation, investment,
valuation
JEL CLASSIFICATION
G14, G30, G38
1 | INTRODUCTION
A key force in capital markets is the efficient aggregation of information by investors. To facilitate this process, firms
make a series of mandatory and voluntary disclosures to provide investors information necessary to make decisions.
However, many scholars have noted the distinct possibility that disclosing to investors also risks disclosing to competi-
tors (Arrow, 1962), which is a particularly acute problem in the context of public firms (Bhattacharya & Ritter, 1983).
Hence, guided by the “proprietary cost” view, firms often avoid making disclosures altogether (Dambra et al., 2024; Ellis
et al., 2012; Ettredge et al., 2018; Kankanhalli et al., 2024; Verrecchia & Weber, 2006).
Given these contrasting views, two open questions remain: first, what information do rivals demand more than in-
vestors? Second, what is the net cost of information acquisition by rivals relative to that of investors? In this paper, we
pursue these questions. To measure information acquisition by both competitors and investors, we use data from the
Securities and Exchange Commission Electronic Data Gathering, Analysis, and Retrieval System's (EDGAR) Server Log.
The EDGAR log provides the SEC's records of all visitors to the EDGAR system, including their (partially masked) IP
address, time of visit, and the specific EDGAR filing accessed. We follow the procedures outlined by Chen et al. (2020)
and Crane et al. (2022) in constructing a historical mapping between IP addresses and Domain Name Service (DNS)
This is an open access article under the terms of the Creative Commons Attribution- NonCommercial- NoDerivs License, which permits use and distribution in any
medium, provided the original work is properly cited, the use is non- commercial and no modifications or adaptations are made.
© 2026 The Author(s). Review of Financial Economics published by Wiley Periodicals LLC on behalf of University of New Orleans.
|
Rev Financ Econ. 2026;44:e70047. wileyonlinelibrary.com/journal/rfe 1 of 22
https://doi.org/10.1002/rfe.70047

2 of 22 | ONUK et al.
records, and in turn uncover the firms and investors associated with those DNS records. This provides the number of
times a firm's filings were accessed by investors and competitors in any given quarter or year, to the extent DNS records
can capture their identity.1
The EDGAR log is a useful setting to study information acquisition by both investors and rivals. Firm disclosures
made through the EDGAR log are some of the most important information firms provide to investors, including quarterly
or annual financial statements, announcements of executive compensation, changes in management and corporate gov-
ernance, or irregular, unscheduled corporate announcements such as acquisitions and mergers or licensing agreements.
While a subset of this information is disseminated through financial media sites and other platforms, those interested in
the timeliest and most comprehensive information must read filings directly. Consequently, a number of studies employ
the EDGAR log to study the information acquisition activities of investors (see, among others, Chen et al., 2020; Crane
et al., 2022; Li et al., 2025). Meanwhile, a number of other studies employ the EDGAR log to study competitors. The key
methodological innovation of this study is to examine the relative consumption by both investors and rival firms and how
that affects a given firm's corporate investment.
We begin by developing a simple measure of information acquisition by competitors relative to investors. Our simple
baseline measure, CompRatio, is the log ratio of competitor reads of a firm's filings relative to investor reads for any given
firm- year. This provides a simple measure of competitors' demand for information relative to investors.
To provide a concrete illustration of the mechanism we study, we examine firm- years with unusually high levels
of competitor reading relative to investor reading. For example, Toll Brothers experiences one of the largest spikes in
competitor reading in our sample in 2013. This period coincides with a major strategic development for the firm: the
November 2013 acquisition of the homebuilding business of Shapell Industries for approximately $1.6 billion, which
significantly expanded Toll Brothers' presence in the California housing market. Similarly, QVC exhibits an unusually
large increase in competitor reading in 2016, a year in which the firm expanded its logistics network with the opening of
a new California distribution center and continued integrating the recently acquired online retailer Zulily. These episodes
illustrate how periods of heightened competitor attention to corporate disclosures often coincide with important strategic
decisions and industry developments. While purely illustrative, such cases are consistent with the idea that disclosures
may attract scrutiny from competitors seeking to learn about firms' strategies and operations.
Summary statistics suggest that CompRatio is generally above 0 for most firms, suggesting that the average firm is
followed more by competitors. To understand CompRatio, we examine how CompRatio varies along firm character-
istics. First, we correlate CompRatio with a firm's estimated product market fluidity (Hoberg et al., 2014; Hoberg &
Phillips, 2016). As expected, we find firms facing higher product market competition see higher information demand by
rivals relative to investors. On the investor side, we find that greater institutional ownership is associated with a lower
CompRatio. These two relatively obvious findings provide reassurance that the measure captures realistic variation in
rival activity. Interestingly, we also find more R&D- intensive firms see more information acquisition from rival firms,
which are arguably the firms with the highest proprietary cost from disclosure (Kankanhalli et al., 2024).
We next decompose the CompRatio for specific subsets of filings to understand what types of information competitors
demand more than investors. Later, we use this decomposition to understand what types of rival information acquisition
potentially cause the most harm to firms. We create six categories: governance, earnings, regulatory, special actions,
capital raising, and miscellaneous filings. In levels, we find that rival firms, relative to investors, are most interested in a
firm's special actions. The relationship between CompRatio and R&D intensity and product market fluidity is strongest
for earnings news and special actions, suggesting these are the categories of information that rivals value most in com-
petitive industries.
Next, we examine whether rivals' information acquisition activities are negatively related to the focal firms' corporate
investment and value. In a firm- year panel, we first present reduced form evidence correlating a firm's corporate financial
variables to the CompRatio. We find evidence for this prediction both in the cross- section (controlling for industry and
year fixed effects) or within firm (controlling for firm and year fixed effects). This finding is robust to industry-a djusted
capital expenditures (Capex) as well as Capex measured in the form of changes in tangible capital (e.g., changes in plant,
property and equipment) as well as knowledge capital. We also find this is negatively related to firm value. The magni-
tudes of these baseline correlations are reasonable. For Capex, a one standard- deviation increase in CompRatio leads
to a 4.13% decline relative to its mean with industry and year fixed effects. Similar magnitudes are obtained for other
measures of capital expenditure. The results are even greater with respect to intangible capital, where the impact of a
standard- deviation movement in CompRatio is around five times as large.
Of course, one challenge with the above analysis is Manski (1993). The relevant endogeneity concern would be
an omitted variable which could affect both CompRatio and the outcome variables we analyze simultaneously. To
18735924,
2026,
2,
Downloaded
from
https://onlinelibrary.wiley.com/doi/10.1002/rfe.70047
by
Xiamen
University,
Wiley
Online
Library
on
[05/07/2026].
See
the
Terms
and
Conditions
(https://onlinelibrary.wiley.com/terms-and-conditions)
on
Wiley
Online
Library
for
rules
of
use;
OA
articles
are
governed
by
the
applicable
Creative
Commons
License

ONUK et al. | 3 of 22
address endogeneity concerns, we conduct IV estimation. The choice of IV is an adaptation of the distraction mea-
sure proposed by Kempf et al. (2017). In particular, to instrument CompRatio, we use the number of distracting
events affecting a firm's rival readers from other industries. We measure these events by aggregating RavenPack news
articles relating to firms in industries unrelated to the focal firm. Such attention shocks are plausibly exogenous to
the focal firm's fundamentals but may shift competitors' allocation of attention, thereby influencing how frequently
they access the focal firm's disclosures.
Consistent with heightened competitive monitoring following attention shocks, the first- stage regression shows that
distracting events increase the frequency with which competitors access the focal firm's disclosures. In the second- stage
regressions we find evidence consistent with the baseline results. The coefficients on predicted CompRatio are always
negative and statistically significant with industry and year fixed effects. With firm and year fixed effects, the coefficients
are negative but not significant. The identifying variation in the distraction instrument appears to arise primarily from
cross- firm differences in competitors' exposure to distracting events rather than from short-r un within-f irm changes.
These analyses provide evidence that attention shocks affecting competitor firms are associated with increased access to
the focal firm's disclosures, with real effects for the focal firm.
Finally, having established the notion that information acquisition activity of rivals is harmful to focal firms, we
examine firm characteristics and the composition of information demand in moderating the effects found. First, we
study cross- sectional variation in firm characteristics to identify firms that are likely most negatively affected. The cross-
sectional variables analyzed are firm size, firm age, R&D expense intensity, and product market similarity (Hoberg &
Phillips, 2016). We find that the negative effects of competitor access are stronger for smaller firms and for firms whose
products are more similar to those of their competitors. These results are consistent with the idea that firms facing greater
competitive pressure or possessing fewer resources to absorb competitive shocks are more adversely affected by competi-
tor monitoring. In contrast, we do not find significant differences across firms based on age or R&D intensity. In addition,
we decompose information acquisition across different categories of SEC filings to examine which types of disclosures
drive the observed effects. The results indicate that the negative effects are primarily associated with competitor access
to earnings- related disclosures and special-a ction filings, which typically contain the most strategically relevant informa-
tion about firms' operations and corporate decisions.
The main literature we contribute to is on proprietary costs of corporate disclosure. Bernard et al. (2020) show
that a given focal firm's peers use the firm's corporate disclosures to inform their own investments. This paper shows
such information acquisition is potentially harmful to the focal firm's investment and firm value. This speaks to the
proprietary costs of disclosure studied variously throughout the accounting and finance literature (Ellis et al., 2012;
Ettredge et al., 2018; Kankanhalli et al., 2024; Verrecchia & Weber, 2006), which typically study the ex- ante decision
to not disclose. Relatedly, recent work shows that increased dissemination of disclosures through the SEC's EDGAR
system can reduce firms' innovation investment by facilitating learning by competitors (Dambra et al., 2024). Our
study differs by examining the consequences of actual information acquisition by peer firms, rather than changes
in disclosure dissemination, and by documenting how such acquisition affects a broader set of firm outcomes be-
yond innovation. Conditioning on disclosure, we argue that peer firms' acquisition seems to be harmful to the firm,
on- net, particularly for firms' intangible investments. The other incremental contribution is to establish the types
of information firms are interested in relative to investors, which may help firms assess the costs and benefits of
disclosure.
Another contribution is to the literature on competition and investment. Dixit (1980) theoretically shows that when
a competitor is about to enter an industry in which there is a single incumbent, the incumbent increases investment to
deter entry. In contrast, Fudenberg and Tirole (1984) demonstrate that in certain situations overinvestment is undesirable
since it may reduce the incentive to respond aggressively to competitors once entry has taken place. In empirical work,
Akdogu and MacKay (2008) find that due to a lack of competition, firms in monopolistic industries exhibit lower invest-
ment- Q sensitivity and are slower to invest than firms in competitive industries. In contrast, we illustrate that the pres-
ence of competitors that access a focal firm's disclosures leads to declines in the focal firm's investments. He et al. (2022)
demonstrate that if a firm belongs to a competitive industry, when its competitors disclose their customer identities, the
focal firm's total factor productivity increases.
We also contribute to the literature on information acquisition in finance. Most of this literature focuses on investor
information acquisition (Chen et al., 2020; Chung et al., 2024; Crane et al., 2022; Kwan & Zhu, 2020; Lai et al., 2024; Li
et al., 2025; Xiao, 2023).2 Some—but relatively few—studies do focus on measuring firm attention (Huang et al., 2020;
Kwan & Matthies, 2021). We focus on a novel combination thereof.
18735924,
2026,
2,
Downloaded
from
https://onlinelibrary.wiley.com/doi/10.1002/rfe.70047
by
Xiamen
University,
Wiley
Online
Library
on
[05/07/2026].
See
the
Terms
and
Conditions
(https://onlinelibrary.wiley.com/terms-and-conditions)
on
Wiley
Online
Library
for
rules
of
use;
OA
articles
are
governed
by
the
applicable
Creative
Commons
License

4 of 22 | ONUK et al.
2 | DATA AND EMPIRICAL METHODOLOGY
The main dataset we rely on is the Electronic Data Gathering, Analysis, and Retrieval System's (EDGAR) Server Log,
provided by the SEC. The log file displays all the instances when an entity accesses a US public firm's disclosure via the
online EDGAR facility. The log file stores information on the IP address of the device accessing the public filing, the
Central Index Key (CIK) of the public company whose disclosure is being accessed, and the date and time of access. We
follow Chen et al. (2020) to recover the final octet of the IP address. Our sample period runs from 2007 through 2017, and
the coverage is exhaustive of all public firm disclosures during this period.3
Crucial to the analysis here, we classify the entities accessing a firm's EDGAR forms into three categories via their IP
address: (1) investors, (2) competitors, and (3) bots. Following Crane et al. (2022), we use Maxmind to identify the name
of the registrant for a particular IP address at each point in time in our sample. Maxmind's database is based on Domain
Name Service records. DNS records only identify those firms who identify themselves as the registrant for an IP address.
Otherwise, by default it is typically registered to the firm's IP address.
We then map the name of the IP address owner identified in Maxmind to entities. We notice that a disproportionate
number of the most active IP addresses in the EDGAR log belong to Amazon, Google, and Microsoft and internet ser-
vice providers. It is reasonable to wonder if these reflect companies searching or investors systematically searching the
EDGAR log from a cloud service or through an IP address registered by default to the ISP. In our baseline specification,
we classify Amazon, Google, Microsoft, and any ISP or cloud service provider manually identified among the top 100
reading organizations as bots and exclude them from the final analysis.4
Then, to identify investors and competitors, we use the Refinitiv OpenPermID API to systematically map names from
Maxmind to companies in Refinitiv's database of companies (called the Organization Entity Data database). We keep
anything above a match score threshold of 40, which visual inspection suggests produces believable matches. To identify
investors, we obtain PermIDs for all institutional owners in the Refinitiv institutional ownership database.
Institutions are identified using a flag that shows whether the organization accessing the disclosure is a 13- F in-
stitution. In the United States, institutional investors with more than $100 million of assets under management are
required to file a 13- F report of their quarterly holdings to the SEC. We are particularly interested in the effects of
access by other non- investor firms (which are labeled competitors), so we use this binary variable to separate institu-
tional investors from competitors. A third category of readers includes bots, which we eliminate since we are unable
to assign who the ultimate reader is in those cases. In our sample period from 2007 to 2017, excluding bots, individual
SEC disclosures of firms are read around 8.32 billion times. Out of these total reads, institutional investors have a 37%
share, and firms have the remaining 63%. On average, a disclosing firm's complete set of filings is read 1703 times in
a given year.
In this study, our goal is to uncover the effects on firm outcomes of competitors' access to public disclosures. We use
Compustat to obtain standard firm-l evel variables such as capital expenditures and sales. In addition, we use two product
market variables, Fluidity (Hoberg et al., 2014) and Similarity (Hoberg & Phillips, 2016). Fluidity, or product market fluid-
ity, is a measure of competitive threats and represents the change in a firm's product space due to moves made by compet-
itors in the firm's product markets. Similarity is a measure of product similarity based on text- based analysis of firm 10- K
product descriptions. We make use of several intangible capital variables from Peters and Taylor (2017). Furthermore, we
use Daniel et al. (1997) characteristic- adjusted returns to gauge effects on stock performance. Finally, we use institutional
ownership data from Refinitiv 13- F Filings. Table 1 lists our variable definitions.
The unit of analysis is a firm- year. Our final sample has 49,335 observations. There are 7640 unique disclosing firms
in the final sample. To construct the final sample, we match CIKs in the EDGAR log dataset to GVKEY and use GVKEY
as the firm identifier.
Our main measure of the extent to which competitors versus investors access disclosure information about a firm in
the EDGAR log is CompRatio. CompRatio is the logarithm of the ratio between the number of competitor reads and the
number of institutional investor reads of a disclosing firm's SEC forms in a given year.5 Higher levels of CompRatio indi-
cate a firm's disclosures are being read more by competitors in a given year. Table 2 shows that the mean (median) value
of CompRatio is 2.278 (2.525). This is in line with the aforementioned finding that firms do the majority of the reading.
Figure 1 illustrates the histogram of CompRatio across the 7640 firms in our sample. As alluded to earlier, the central
value of CompRatio is around 2.5, which implies that for the typical firm, the reading by competitors is more extensive
compared with the reading by institutional investors. There is a small number of companies at the left tail where the
reading by institutional investors is more prevalent.
18735924,
2026,
2,
Downloaded
from
https://onlinelibrary.wiley.com/doi/10.1002/rfe.70047
by
Xiamen
University,
Wiley
Online
Library
on
[05/07/2026].
See
the
Terms
and
Conditions
(https://onlinelibrary.wiley.com/terms-and-conditions)
on
Wiley
Online
Library
for
rules
of
use;
OA
articles
are
governed
by
the
applicable
Creative
Commons
License

ONUK et al. | 5 of 22
TABLE 1 Variable definitions.
Variable Definition
CompRatio Logarithm of the ratio of the number of reads by competitors and the
number of reads by institutional investors of a firm's SEC forms in a given
year
CR Same ratio for SEC forms relating to corporate governance (e.g., Form 4,
gov
DEF14A)
CR Same ratio for SEC forms relating to corporate earnings (e.g., Form 10-K ,
earn
10- Q)
CR Same ratio for SEC forms relating to regulatory issues (e.g., Form ADV,
reg
N- 1)
CR Same ratio for SEC forms relating to special actions (e.g., Form 8-K , S- 4)
spec
CR Same ratio for SEC forms relating to capital raising (e.g, Form 144, C) cap
CR Same ratio for miscellaneous SEC forms (e.g., Form 10-D , AFDB)
misc
Fluidity Product market fluidity (Hoberg et al., 2014)—a measure of competitive
threats, represents the change in a firm's product space due to moves
made by competitors in the firm's product markets
Similarity Measure of product similarity based on text-b ased analysis of firm 10- K
product descriptions (Hoberg & Phillips, 2016)
Institutional Ownership Percentage institutional ownership or percentage of total float owned by
institutions filing 13- F forms
Capex Annual capital expenditures divided by previous year's total assets
Industry Adj. Capex Industry- adjusted capital expenditures, where the 2- digit NAICS average
annual Capex is deducted from a firm's annual capital expenditures
ΔPPE Percentage change in net property, plant, and equipment
Sales Sales divided by previous year's assets
Total Q Firm's market value divided by the sum of its physical and intangible
capital stocks as defined in Peters and Taylor (2017)
R&D Expense Research and development expenses divided by previous year's assets
ΔIntangible Capital Log difference between this year's assets minus property, plant, and
equipment minus cash and cash equivalents and the same value in the
prior year
ΔIntangible Capital PT Percentage change in intangible capital as defined in Peters and
Taylor (2017)
ΔKnowledge Capital Percentage change in the part of intangible capital that comes from R&D
Characteristics Adj. Return Annualized Daniel et al. (1997) characteristics- adjusted daily returns
Size Logarithm of assets
Age Number of years since a firm first appears in Compustat
Leverage Percentage debt over assets
Cash Cash holdings divided by previous year's assets
In the first part of the study, we predict CompRatio with a few firm-l evel variables such as Fluidity. The regression
setup is as follows:
CompRatio =𝛽 X +𝜃Controls +FEs+ϵ i,t+1 1 i,t i,t i,t (1)
where i indexes firms and t indexes years. X stands for Fluidity, R&D Expense, or Institutional Ownership. We try each variable
i,t
one at a time. R&D Expense is research and development expenses divided by previous year's assets. Institutional Ownership
is the percentage institutional ownership, or percentage of total float owned by institutions filing 13-F forms. Controls are
Size, Age, Leverage, and Cash. Size is logarithm of assets. Age is the number of years since a firm first appears in Compustat.
Leverage is percentage debt over assets. Cash is cash holdings divided by previous year's assets.
18735924,
2026,
2,
Downloaded
from
https://onlinelibrary.wiley.com/doi/10.1002/rfe.70047
by
Xiamen
University,
Wiley
Online
Library
on
[05/07/2026].
See
the
Terms
and
Conditions
(https://onlinelibrary.wiley.com/terms-and-conditions)
on
Wiley
Online
Library
for
rules
of
use;
OA
articles
are
governed
by
the
applicable
Creative
Commons
License

 18735924, 2026, 2, Downloaded from https://onlinelibrary.wiley.com/doi/10.1002/rfe.70047 by Xiamen University, Wiley Online Library on [05/07/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License
| 6 of 22  |      |     |     |     |     |     |     |     | ONUK et al. |     |
| --------------- | --- | --- | --- | --- | --- | --- | --- | ----------- | --- |
TABLE 2  Descriptive statistics.
| Variable |     | N   | Mean | SD  |     | Median | Minimum | Maximum |     |
| -------- | --- | --- | ---- | --- | --- | ------ | ------- | ------- | --- |
EDGAR log measures
| CompRatio |     | 49,335 | 2.278 | 1.453 |     | 2.525 | −1.099 | 7.792 |     |
| --------- | --- | ------ | ----- | ----- | --- | ----- | ------ | ----- | --- |
CRgov
|        |     | 45,888 | 2.487 | 2.049 |     | 2.609 | −1.099 | 6.585 |     |
| ------ | --- | ------ | ----- | ----- | --- | ----- | ------ | ----- | --- |
| CRearn |     | 40,809 | 2.268 | 1.167 |     | 2.411 | −0.693 | 5.273 |     |
| CRreg  |     | 45,706 | 2.680 | 1.679 |     | 2.708 | −1.179 | 7.774 |     |
| CRspec |     | 45,090 | 2.861 | 1.633 |     | 2.890 | −0.504 | 8.283 |     |
| CRcap  |     | 45,689 | 2.451 | 1.494 |     | 2.418 | −1.916 | 8.789 |     |
| CRmisc |     | 42,041 | 2.300 | 1.530 |     | 2.303 | −2.303 | 7.644 |     |
Firm characteristics
| Fluidity   |     | 31,242 | 6.647 | 3.647  |     | 5.766 | 1.448 | 18.312 |     |
| ---------- | --- | ------ | ----- | ------ | --- | ----- | ----- | ------ | --- |
| Similarity |     | 31,564 | 5.574 | 10.949 |     | 1.540 | 1     | 67.823 |     |
Institutional Ownership (%) 34,971 54.308 34.271 61.213 0.025 100
| Capex (%) |     | 47,589 | 5.576 | 9.462 |     | 2.735 | 0   | 73.056 |     |
| --------- | --- | ------ | ----- | ----- | --- | ----- | --- | ------ | --- |
Industry Adj. Capex (%) 47,589 −0.199 8.708 −1.946 −21.109 70.964
| ∆PPE (% Change)     |     | 46,085 | 21.117  | 115.623 |     | 1.226  | −98.082 | 1044.835 |     |
| ------------------- | --- | ------ | ------- | ------- | --- | ------ | ------- | -------- | --- |
| Sales (%)           |     | 47,743 | 102.570 | 97.994  |     | 79.690 | 0       | 593.320  |     |
| Total Q             |     | 38,455 | 1.453   | 2.183   |     | 0.700  | 0       | 10       |     |
| R&D Expense (%)     |     | 47,827 | 10.565  | 29.419  |     | 0.238  | 0       | 232.691  |     |
| ∆Intangible Capital |     | 47,931 | 0.064   | 0.401   |     | 0.018  | −1.186  | 2.006    |     |
∆Intangible Capital PT (% Change) 40,285 20.349 70.469 4.424 −42.104 603.855
∆Knowledge Capital (% Change) 24,144 12.324 32.605 5.480 −33.991 215.592
Characteristics Adj. Return (%)
|     |     | 27,698 | −3.882 | 41.624 |     | −7.228 | −84.416 | 158.567 |     |
| --- | --- | ------ | ------ | ------ | --- | ------ | ------- | ------- | --- |
Control Variables
| Size         |     | 48,125 | 5.616  | 2.759  |     | 5.770  | 0.012 | 12.325  |     |
| ------------ | --- | ------ | ------ | ------ | --- | ------ | ----- | ------- | --- |
| Age          |     | 49,335 | 17.240 | 15.087 |     | 14     | 0     | 64      |     |
| Leverage (%) |     | 47,805 | 35.769 | 65.104 |     | 18.961 | 0     | 366.557 |     |
| Cash (%)     |     | 45,965 | 32.500 | 57.509 |     | 14.090 | 0     | 399.860 |     |
Note: This table presents descriptive statistics for the main variables used in the empirical analyses over the 2007–2017 period. EDGAR Log measures are calculated
at the firm-y ear level by taking the logarithm of the ratio of the number times a firm's SEC forms are read by competitors and the number of times its SEC forms
are read by institutional investors (CompRatio). Higher levels of CompRatio indicate that a firm's SEC forms are read more by competitor firms. When calculating
this measure, CompRatio considers all SEC form types whereas, CR gov  considers only those form types relating to corporate governance (e.g., Form 4, DEF 14A).
Similarly, CR earn  considers form types relating to corporate earnings (e.g., Form 10-K  , 10-Q  ), CR reg  for regulatory (e.g., Form ADV, N-1 ), CR spec  for special action (e.g.,
Form 8- K, S- 4), CR  for capital raising (e.g., Form 144, C), and CR  for miscellaneous (e.g., Form 10-D  , AFDB). See Table 1 for other variable definitions.
cap misc
In addition to predicting CompRatio, we also predict its components. As mentioned earlier, CompRatio considers the
number of reads over all the various SEC form types such as 10-K  , 8- K, and Form 4. In the original dataset there are 443
different form types.6 We arrange them into 6 broad categories by topic. These are Governance (e.g., Form 4, DEF 14A),
Earnings (e.g., Form 10- K, 10- Q), Regulatory (e.g., Form ADV, N- 1), Special Action (e.g., Form 8-K  , S- 4), Capital Raising
(e.g., Form 144, C), and Miscellaneous (e.g., Form 10-D  , AFDB). For example, the disaggregated variable CR  calculates
gov
CompRatio over governance forms only. Out of total reads, governance forms are read 30.6%, earnings 11.5%, regulatory
7.0%, special action 30.4%, and capital raising 17.7% of the time, and the rest is miscellaneous.
In the second step of the analysis, we use CompRatio as the explanatory variable. The empirical specification is as follows:
|     | Y i,t+1 | =𝛽 CompRatio | +𝜃Controls |     | +FEs+𝜖 |     |     |     | (2) |
| --- | ------- | ------------ | ---------- | --- | ------ | --- | --- | --- | --- |
|     |         | 1            | i,t        |     | i,t    | i,t |     |     |     |
Y  is a firm- level outcome variable such as Capex or ∆Intangible Capital. ∆Intangible Capital is measured in two
i,t
ways. The first is the log difference between this year's assets minus property, plant, and equipment minus cash and cash
equivalents and the same value in the prior year. The second is the percentage change in intangible capital as defined in

ONUK et al. | 7 of 22
FIGURE 1 Histogram of CompRatio. This figure illustrates the histogram of CompRatio. For a given firm, CompRatio is the logarithm of
the ratio of the number of reads by competitors and the number of reads by institutional investors of its SEC forms in a given year. For this
figure, we use the average CompRatio over the years the firm is active. Higher levels of CompRatio indicate that a firm's SEC forms are read
more by competitor firms. The percentages are given on the y-a xis against the full set of 7640 firms available for this plot.
Peters and Taylor (2017). We refer to the second variable as ∆Intangible Capital PT to distinguish it from the first. Another
related variable is ∆Knowledge Capital, which is the percentage change in Intangible Capital PT that comes from R&D.
Building on the same concept, Total Q is the firm's market value divided by the sum of its physical and intangible stocks
as defined in Peters and Taylor (2017). Broadly speaking, we are interested in firm- level outcomes related to investment,
sales, valuation, innovation, and performance. In this second specification, we expect 𝛽 1 to be negative. As mentioned
earlier, we conjecture that as competitors read more of a company's SEC filings, they will replicate the company's success
in operations, financial position, corporate governance, etc., and as a result, the disclosing company will lose some of
its competitive strength. In all of the tests either industry and year or firm and year fixed effects are used. 2- digit NAICS
is used as the industry designation. We ensure the robustness of our findings with industry defined as 3- digit SIC or as
Fama–French 12 industries. We remove utilities (SIC codes between 4900 and 4999) and financials (SIC codes between
6000 and 6999) since these industries are more subject to regulation and firms might have less discretion in their policies.
In all tests, we cluster standard errors by firm. To remove outliers, we winsorize all variables at the 1% and 99% levels. We
ensure the robustness of the results with winsorization specified at (2.5%, 97.5%), and (5%, 95%) levels.
3 | BASELINE RESULTS
We first estimate Equation (1) where the LHS variable CompRatio is measured using all SEC form types. Table 3 displays
the results. In column (1) the explanatory variable is Fluidity. The coefficient on Fluidity is positive and statistically sig-
nificant. This indicates that as product market fluidity, or competitive threats, in an industry increase, competitors access
a firm's filings to a larger extent. In terms of economic significance, a one-s tandard- deviation increase in Fluidity (3.647)
increases CompRatio by 0.061 (3.647 × 0.017 = 0.061), which represents a 2.68% increase with respect to its mean.
In column (2), the explanatory variable is R&D Expense. The coefficient on R&D Expense, while positive, is not statis-
tically significant at conventional levels. Institutional Ownership is the explanatory variable in column (3). Its coefficient
is negative and statistically significant at the 1% level. Column (4) brings all three explanatory variables together. Fluidity
and Institutional Ownership maintain their economic and statistical significance. Size, Age, and Cash have a negative
coefficient while Leverage has a positive coefficient.
Table 3 Panel A displays results across all filing types, whereas Panel B displays them across only the top 5 most read
filings. These most read filings are Form 4, S-4 , 8-K , 10-K , and 10- Q. According to our earlier classification, Form 4 belongs
to governance, S-4 and 8-K to special action, and 10-K and 10- Q to earnings-r elated disclosures. Findings are very similar
across the two panels, indicating that previously stated relationships also hold for the most important and popular filings.
18735924,
2026,
2,
Downloaded
from
https://onlinelibrary.wiley.com/doi/10.1002/rfe.70047
by
Xiamen
University,
Wiley
Online
Library
on
[05/07/2026].
See
the
Terms
and
Conditions
(https://onlinelibrary.wiley.com/terms-and-conditions)
on
Wiley
Online
Library
for
rules
of
use;
OA
articles
are
governed
by
the
applicable
Creative
Commons
License

 18735924, 2026, 2, Downloaded from https://onlinelibrary.wiley.com/doi/10.1002/rfe.70047 by Xiamen University, Wiley Online Library on [05/07/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License
| 8 of 22  |      |     |     |     | ONUK et al. |
| --------------- | --- | --- | --- | ----------- |
TABLE 3  Explaining CompRatio: aggregate.
Panel A: All filings
CompRatio
|                         | (1)         | (2)         | (3)         | (4)         |
| ----------------------- | ----------- | ----------- | ----------- | ----------- |
| Fluidity                | 16.683***   |             |             | 14.102***   |
|                         | (5.36)      |             |             | (3.90)      |
| R&D Expense             |             | 0.405       |             | 0.700       |
|                         |             | (1.50)      |             | (1.11)      |
| Institutional Ownership |             |             | −2.471***   | −2.202***   |
|                         |             |             | (−4.81)     | (−4.46)     |
| Size                    | −64.221***  | −22.312**   | –3.175      | −53.193***  |
|                         | (−5.42)     | (−2.14)     | (−0.19)     | (−3.26)     |
| Age                     | −119.853*** | −180.671*** | –145.242*** | −106.851*** |
|                         | (−9.46)     | (−14.16)    | (−11.41)    | (−8.20)     |
| Leverage                | 0.700**     | 0.069       | 0.882**     | 0.872**     |
|                         | (2.47)      | (0.52)      | (2.30)      | (2.24)      |
| Cash                    | 0.037       | −0.121      | –0.351**    | −0.288      |
|                         | (0.28)      | (−1.22)     | (−2.08)     | (−1.34)     |
Fixed effects
| Year         | Yes    | Yes    | Yes    | Yes    |
| ------------ | ------ | ------ | ------ | ------ |
| Firm         | Yes    | Yes    | Yes    | Yes    |
| Observations | 32,976 | 51,784 | 31,082 | 26,699 |
| R- squared   | 0.786  | 0.696  | 0.733  | 0.797  |
Panel B: Top 5 filings only
CompRatio
|                         | (1)         | (2)         | (3)         | (4)         |
| ----------------------- | ----------- | ----------- | ----------- | ----------- |
| Fluidity                | 19.362***   |             |             | 16.383***   |
|                         | (5.85)      |             |             | (4.34)      |
| R&D Expense             |             | −0.011      |             | 0.592       |
|                         |             | (−0.04)     |             | (0.87)      |
| Institutional Ownership |             |             | −2.457***   | −2.626***   |
|                         |             |             | (−4.78)     | (−5.06)     |
| Size                    | −66.508***  | −67.019***  | –47.689***  | −54.003***  |
|                         | (−5.27)     | (−6.27)     | (−2.78)     | (−3.18)     |
| Age                     | −151.163*** | −200.480*** | –131.779*** | −136.167*** |
|                         | (−8.17)     | (−11.13)    | (−7.39)     | (−7.31)     |
| Leverage                | 0.636**     | −0.016      | 0.761**     | 0.882**     |
|                         | (2.13)      | (−0.11)     | (1.97)      | (2.19)      |
| Cash                    | 0.157       | 0.179*      | 0.031       | −0.140      |
|                         | (1.11)      | (1.75)      | (0.18)      | (−0.61)     |
Fixed effects
| Year         | Yes    | Yes    | Yes    | Yes    |
| ------------ | ------ | ------ | ------ | ------ |
| Firm         | Yes    | Yes    | Yes    | Yes    |
| Observations | 32,951 | 45,742 | 27,997 | 26,682 |
| R- squared   | 0.782  | 0.738  | 0.779  | 0.793  |
Note: Here, the dependent variable is CompRatio, which, for a given firm, is the logarithm of the ratio of the number of reads by competitors and the number of
reads by institutional investors of its SEC forms in a given year. Panel A (B) measures CompRatio over all filings (top 5 filings). Top 5 filings by number of reads
are Form 4, S-4 , 8- K, 10- K, and 10- Q. See Table 1 for other variable definitions. Fixed effects for year and firm are included as indicated. All regressions are
estimated over the 2007–2017 period. For ease of reading, CompRatio is multiplied by 1000. t-s tatistics are reported in parentheses, clustered by firm. Statistical
significance is indicated as follows: ***p < .01, **p < .05, *p < .1.

 18735924, 2026, 2, Downloaded from https://onlinelibrary.wiley.com/doi/10.1002/rfe.70047 by Xiamen University, Wiley Online Library on [05/07/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License
| ONUK et al. |     |     |     |     |     |     |      |  9 of 22 |
| ----------- | --- | --- | --- | --- | --- | --- | --------------- |
In Table 3, the dependent variable is CompRatio but it is worthwhile to study its disaggregated components as well.
There are six such components: CR  (governance), CR  (earnings), CR  (regulatory), CR  (special action), CR
|     | gov |     | earn |     | reg | spec | cap |
| --- | --- | --- | ---- | --- | --- | ---- | --- |
(capital raising), and CR  (miscellaneous). Table 2 illustrates that among the disaggregated CompRatio variables, CR
| misc |     |     |     |     |     |     | spec |
| ---- | --- | --- | --- | --- | --- | --- | ---- |
has the highest mean (2.861). This implies that, on average, competitors have the highest tendency to access disclosures
relating to special action, which includes Form 8-K  . Moving on to Table 4, each regression replicates column (4) in
Table 3 for a component of CompRatio. Fluidity has a positive and statistically significant coefficient when the dependent
variable is CR  or CR . The remaining Fluidity coefficients are not significant. A one- standard- deviation increase in
earn spec
Fluidity increases CR  (CR ) by 2.22% (1.77%) relative to its mean. Similarly, R&D Expense has a positive and signif-
earn spec
icant coefficient when the dependent variable is CR , CR , or CR . The strongest relationships between CompRatio
|     |     | earn | reg | spec |     |     |     |
| --- | --- | ---- | --- | ---- | --- | --- | --- |
and both R&D intensity and product market fluidity occur for earnings-r elated and special-a ction filings, indicating that
competitors disproportionately access these types of disclosures. Institutional Ownership has a negative and significant
coefficient when the dependent variable is CR , CR , CR , or CR . The remaining coefficients on Institutional
|     |     | gov | earn | spec | cap |     |     |
| --- | --- | --- | ---- | ---- | --- | --- | --- |
Ownership are not significant.
After observing that CompRatio and its components respond to certain firm-l evel variables, the next step is to establish
an association between CompRatio and certain firm outcomes. We classify firm outcomes as those relating to investment,
sales, valuation, innovation, and performance. Our hypothesis is that when competitors access a firm's SEC filings, they
replicate the firm's success in operations, governance, financing, etc. and thus the disclosing firm's competitive position
is weakened. As a result, we expect various firm- level outcomes to be negatively associated with CompRatio. Table 5 dis-
plays results for outcome variables relating to investment, sales, and valuation. These are our baseline results. Investment
variables are Capex, Industry Adj. Capex, and ∆PPE. For each outcome variable, we run two regressions, one with indus-
try and year fixed effects and a second one with firm and year fixed effects. Both specifications generate negative and
TABLE 4  Explaining CompRatio: disaggregate.
|             | CR      | CR        |     | CR      | CR        | CR      | CR      |
| ----------- | ------- | --------- | --- | ------- | --------- | ------- | ------- |
|             | gov     | earn      |     | reg     | spec      | cap     | misc    |
|             | (1)     | (2)       |     | (3)     | (4)       | (5)     | (6)     |
| Fluidity    | 2.194   | 13.787*** |     | −3.567  | 13.866*** | −7.407  | −4.203  |
|             | (0.44)  | (5.33)    |     | (−0.70) | (3.69)    | (−1.56) | (−0.72) |
| R&D Expense | −0.263  | 1.148**   |     | 1.578*  | 2.029***  | −0.842  | 0.791   |
|             | (−0.29) | (2.41)    |     | (1.93)  | (2.66)    | (−1.12) | (0.87)  |
Institutional Ownership −1.466** −1.638*** −0.297 −1.311** −1.638** −0.541
|      | (−2.08)    | (−4.65) |     | (−0.44) | (−2.48) | (−2.56)     | (−0.71) |
| ---- | ---------- | ------- | --- | ------- | ------- | ----------- | ------- |
| Size | −91.628*** | 16.230  |     | −17.594 | −6.961  | −114.367*** | −22.099 |
|      | (−4.00)    | (1.39)  |     | (−0.78) | (−0.37) | (−5.32)     | (−0.89) |
Age −105.060*** −106.362*** 7.648 −173.957*** −15.818 57.763*
|          | (−6.19)   | (−8.97) |     | (0.28)  | (−10.71) | (−0.72) | (1.68) |
| -------- | --------- | ------- | --- | ------- | -------- | ------- | ------ |
| Leverage | 1.774***  | 0.060   |     | −0.272  | 0.430    | −0.664  | 0.594  |
|          | (2.80)    | (0.22)  |     | (−0.60) | (1.05)   | (−1.31) | (1.05) |
| Cash     | −0.885*** | 0.357** |     | 0.464*  | −0.239   | −0.126  | 0.188  |
|          | (−2.98)   | (2.39)  |     | (1.79)  | (−0.96)  | (−0.58) | (0.70) |
Fixed effects
| Year         | Yes    | Yes    |     | Yes    | Yes    | Yes    | Yes    |
| ------------ | ------ | ------ | --- | ------ | ------ | ------ | ------ |
| Firm         | Yes    | Yes    |     | Yes    | Yes    | Yes    | Yes    |
| Observations | 26,669 | 26,624 |     | 26,076 | 26,685 | 26,342 | 23,955 |
| R- squared   | 0.800  | 0.843  |     | 0.754  | 0.800  | 0.646  | 0.643  |
Note: This table disaggregates CompRatio to its components, which are classified by the topic of SEC disclosures. CR  is the logarithm of the ratio of the
gov
number of competitor reads and the number of institutional investor reads of SEC forms related to corporate governance in a given firm-y ear. Examples of
governance forms are Form 4 and DEF 14A. Similarly, CR earn  is the same ratio for SEC forms relating to corporate earnings (e.g., Form 10-K  , 10- Q), CR reg  for
regulatory (e.g., Form ADV, N- 1), CR spec  for special action (e.g., Form 8- K, S- 4), CR cap  for capital raising (e.g., Form 144, C), and CR misc  for miscellaneous (e.g.,
Form 10- D, AFDB). See Table 1 for other variable definitions. Fixed effects for year and firm are included as indicated. All regressions are estimated over the
2007–2017 period. For ease of reading, all dependent variables are multiplied by 1000. t-s tatistics are reported in parentheses, clustered by firm. Statistical
significance is indicated as follows: ***p < .01, **p < .05, *p < .1.

 18735924, 2026, 2, Downloaded from https://onlinelibrary.wiley.com/doi/10.1002/rfe.70047 by Xiamen University, Wiley Online Library on [05/07/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License
10 of 22  |      ONUK et al.
|     |     | ***620.0− | ***113.0− )21.11−( ***542.0− |                  |            |  sa dedulcni era mrif dna ,yrtsudni ,raey rof stceffe dexiF .snoitinifed elbairav rof 1 elbaT eeS .elbairav tnednepedni eht si oitaRpmoC dna ,serusaem noitaulav dna selas ,tnemtsevni era selbairav tnedneped ,ereH :etoN  era scitsitats -t .1.0 yb deilpitlum si hsaC dna ,10.0 yb deilpitlum si egareveL ,01 yb deilpitlum era xepaC .jdA yrtsudnI dna xepaC ,gnidaer fo esae roF .doirep 7102–7002 eht revo detamitse era snoisserger llA .detacidni |
| --- | --- | --------- | ---------------------------- | ---------------- | ---------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
|     |     | )04.3−(   | )25.6−(                      | **611.0 ***430.0 |            |                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
|     |     |           |                              | )16.11(          |            | 594,63                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
|     |     |           |                              | )83.2(           |            | 067.0                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
|     |     | )01(      |                              |                  | seY oN seY |                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
|     |     | ***090.0− | ***050.0− ***210.0−          |                  |            |                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
)46.01−(
|     | Q latoT | )66.7−( | )29.5−( | ***115.0 ***480.0 |     |        |
| --- | ------- | ------- | ------- | ----------------- | --- | ------ |
|     |         |         |         | )58.01( )81.32(   |     | 594,63 |
161.0
|     |     | )9( |     |     | seY seY oN |     |
| --- | --- | --- | --- | --- | ---------- | --- |
***967.23−
***004.0−
|     |     | )90.1−( | )80.52−( ***200.4 | ***694.6 )81.4−( |     |        |
| --- | --- | ------- | ----------------- | ---------------- | --- | ------ |
|     |     | 882.0−  |                   |                  |     | 226,54 |
|     |     |         | )78.3(            | )12.3(           |     | 618.0  |
seY seY
|     |     | )8(       |                   |           | oN  |     |
| --- | --- | --------- | ----------------- | --------- | --- | --- |
|     |     | ***730.3− | ***026.5−         | ***803.2− |     |     |
|     |     |           | )65.31−( ***864.0 | )97.02−(  |     |     |
)34.6−(
|     | selaS |           | )56.7(     | 983.0 )81.0( |            | 226,54 052.0 |
| --- | ----- | --------- | ---------- | ------------ | ---------- | ------------ |
|     |       | )7(       |            |              | seY seY oN |              |
|     |       | ***336.1− | ***610.23− |              |            |              |
)86.31−(
|     |     | )86.2−( | 802.0− )12.0−( | 566.6− )55.1−( ***637.4 )55.31( |     |     |
| --- | --- | ------- | -------------- | ------------------------------- | --- | --- |
443,44
692.0
|     |     | )6( |     |     | seY oN seY |     |
| --- | --- | --- | --- | --- | ---------- | --- |
.1. < p* ,50. < p** ,10. < p*** :swollof sa detacidni si ecnacifingis lacitsitatS .mrif yb deretsulc ,sesehtnerap ni detroper
|     |     | ***992.2− | ***165.1− ***752.0− |     |     |     |
| --- | --- | --------- | ------------------- | --- | --- | --- |
***126.4
|     | EPP∆ | )31.4−( | )21.6−( )39.8−( | )87.71(      |     | 443,44 |
| --- | ---- | ------- | --------------- | ------------ | --- | ------ |
|     |      |         |                 | 752.0 )41.0( |     | 760.0  |
seY seY
|     |     | )5( |     |     | oN  |     |
| --- | --- | --- | --- | --- | --- | --- |
.noitaulav dna ,selas ,tnemtsevni – etagergga :oitaRpmoC fo stceffe gninimaxE
***273.42−
|     |                     | **987.0−  | )09.51−(       | *287.3− ***908.0 |         |        |
| --- | ------------------- | --------- | -------------- | ---------------- | ------- | ------ |
|     |                     | )30.2−(   | 285.0− )56.0−( | )56.1−(          |         | 774,54 |
|     |                     |           |                | )33.5(           |         | 925.0  |
|     | xepaC .jdA yrtsudnI |           |                |                  | seY seY |        |
|     |                     | )4(       |                |                  | oN      |        |
|     |                     | ***626.1− | ***524.0−      |                  |         |        |
|     |                     |           | ***005.1       | ***516.3         |         |        |
|     |                     | )02.3−(   | )42.9−(        | **252.0          |         | 774,54 |
|     |                     |           | )50.5(         | )46.2( )79.1(    |         | 900.0  |
seY seY
|     |     | )3( |     |     | oN  |     |
| --- | --- | --- | --- | --- | --- | --- |
***313.42−
|     |     |                 | )35.51−(       | ***558.0        |            |              |
| --- | --- | --------------- | -------------- | --------------- | ---------- | ------------ |
|     |     | *257.0− )09.1−( | 690.1− )12.1−( | *303.4− )78.1−( |            |              |
|     |     |                 |                | )66.5(          |            | 774,54 295.0 |
|     |     | )2(             |                |                 | seY oN seY |              |
noitaulav dna ,selas ,tnemtsevnI
|     |       | ***385.1− | ***224.0−        |                  |            |        |
| --- | ----- | --------- | ---------------- | ---------------- | ---------- | ------ |
|     |       | )01.3−(   | ***205.1 )81.9−( | ***535.3 **892.0 |            |        |
|     | xepaC |           |                  |                  |            | 774,54 |
|     |       |           | )50.5(           | )85.2( )43.2(    |            | 651.0  |
|     |       | )1(       |                  |                  | seY seY oN |        |
snoitavresbO
|          |     |           |     | stceffe dexiF |          | derauqs -R |
| -------- | --- | --------- | --- | ------------- | -------- | ---------- |
|  5 ELBAT |     | oitaRpmoC |     |               | yrtsudnI |            |
egareveL
raeY mriF
hsaC
|     |     |     | eziS egA |     |     |     |
| --- | --- | --- | -------- | --- | --- | --- |

ONUK et al. | 11 of 22
TABLE 6 Examining effects of CompRatio: aggregate—innovation and performance.
Innovation & performance
∆Intangible Capital ∆Intangible Capital PT ∆Knowledge Capital Characteristics Adj. Return
(1) (2) (3) (4) (5) (6) (7) (8)
CompRatio −0.963*** −0.522** −1.326*** −0.983*** −0.497** −0.205 −0.737** 0.120
(−4.99) (−2.44) (−4.19) (−2.82) (−2.11) (−1.05) (−2.21) (0.32)
Size 0.610*** −21.210*** 0.451*** −20.503*** 1.134*** 0.735 1.652*** −18.178***
(8.58) (−28.60) (3.23) (−14.62) (9.11) (1.14) (11.44) (−19.37)
Age −0.106*** −0.537 −0.409*** 0.059 −0.472*** −1.771* 0.038** 2.593***
(−9.45) (−0.81) (−18.86) (0.03) (−22.83) (−1.86) (2.46) (3.94)
Leverage −0.310 −0.314 −0.073 −5.407*** −2.266*** −0.866 −6.724*** 13.831***
(−0.95) (−0.37) (−0.09) (−3.22) (−4.10) (−0.95) (−4.71) (5.00)
Cash 1.272*** 1.330*** 2.014*** 1.786*** 1.178*** 0.735*** −0.002 −0.157
(22.12) (17.92) (17.23) (12.04) (18.23) (11.16) (−0.03) (−1.59)
Fixed effects
Year Yes Yes Yes Yes Yes Yes Yes Yes
Industry Yes No Yes No Yes No Yes No
Firm No Yes No Yes No Yes No Yes
Observations 45,603 45,603 37,564 37,564 22,852 22,852 27,378 27,378
R- squared 0.050 0.281 0.061 0.353 0.156 0.598 0.023 0.225
Note: Here, dependent variables are innovation and performance measures, and CompRatio is the independent variable. See Table 1 for variable definitions.
Fixed effects for year, industry, and firm are included as indicated. All regressions are estimated over the 2007–2017 period. For ease of reading, ∆Intangible
Capital is multiplied by 100, Leverage is multiplied by 0.01, and Cash is multiplied by 0.1. t-s tatistics are reported in parentheses, clustered by firm. Statistical
significance is indicated as follows: ***p < .01, **p < .05, *p < .1.
statistically significant coefficients on CompRatio for all three investment variables. For Capex, with industry (firm) and
year fixed effects, a one- standard- deviation increase in CompRatio leads to a 4.13% (1.96%) decline in the outcome vari-
able relative to its mean. For Sales, CompRatio is associated with a decline in the outcome variable only for the specifica-
tion with industry and year fixed effects. For Total Q, both specifications indicate a negative and statistically significant
relationship between CompRatio and the outcome variable.
Table 6 repeats the same exercise for innovation and performance variables. Innovation variables are ∆Intangible
Capital, ∆Intangible Capital PT, and ∆Knowledge Capital. The first two variables generate negative and statistically signif-
icant coefficients on CompRatio for both industry and year, and firm and year fixed effects. The third variable generates
negative and significant coefficients only for industry and year fixed effects. For ∆Intangible Capital, a one standard-
deviation increase in CompRatio leads to a 21.86% (11.85%) decline in the outcome variable relative to its mean using in-
dustry (firm) and year fixed effects. Our performance variable is Characteristics Adj. Return which only gives statistically
significant results using industry and year fixed effects.7
4 | INSTRUMENTAL VARIABLES ANALYSIS
Baseline results clearly show the impact of CompRatio on various firm-l evel outcomes. However, endogeneity concerns
may be relevant as there could be an omitted variable which could affect both CompRatio and the outcome variables
analyzed simultaneously. To address endogeneity concerns, we conduct IV estimation. Our idea for IV is borrowed from
Kempf et al. (2017). In particular, to instrument CompRatio, we use the number of distracting events for a firm's rival
readers in other industries. When competitors experience firm- specific news shocks, their allocation of attention across
external information sources may shift, affecting how frequently they access the focal firm's disclosures (inclusion restric-
tion). On the other hand, since we look at distracting events in firms from industries other than the focal firm's industry,
we conjecture that these distracting events would not affect firm- level outcomes of the focal firm other than their effect
through the reading of their disclosures (exclusion restriction).
18735924,
2026,
2,
Downloaded
from
https://onlinelibrary.wiley.com/doi/10.1002/rfe.70047
by
Xiamen
University,
Wiley
Online
Library
on
[05/07/2026].
See
the
Terms
and
Conditions
(https://onlinelibrary.wiley.com/terms-and-conditions)
on
Wiley
Online
Library
for
rules
of
use;
OA
articles
are
governed
by
the
applicable
Creative
Commons
License

 18735924, 2026, 2, Downloaded from https://onlinelibrary.wiley.com/doi/10.1002/rfe.70047 by Xiamen University, Wiley Online Library on [05/07/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License
| 12 of 22  |    |     |     |     |     |     |     |     | ONUK et al. |     |
| -------------- | --- | --- | --- | --- | --- | --- | --- | ----------- | --- |
The first- stage regression is as follows:
|     |     |     | CompRatio | =𝛽 Distract | +𝜃Controls | +FEs+𝜖 |     |     |     |
| --- | --- | --- | --------- | ----------- | ---------- | ------ | --- | --- | --- |
|     |     |     |           | i,t 1       | i,t        | i,t    | i,t |     | (3) |
Distract is the distraction score of competitor readers from other industries. Controls and fixed effects are the same as
before.
We estimate distraction scores by calculating a weighted sum of the number of news about a firm in RavenPack where
the weight is the relevance of the news event for the firm (The relevance in RavenPack ranges from 0 to 100 with higher
scores for events that are more relevant to a firm). For each focal firm- year, we observe which firms in other 2- digit
NAICS industries read the focal firm's disclosures and how many times. Then for the readers, we observe how many dis-
tracting events happen to them each year. More specifically, we observe their distraction scores. We multiply the number
of reads by the distraction score and sum it across all readers for a given firm. Finally, we divide the weighted reads by the
number of total reads for each firm- year to obtain Distract.
In the second stage of IV, we regress firm- level outcome variables on predicted CompRatio and controls, that is:
|     |     |     |         | =𝛽 Com̂pRatio | +𝜃Controls | +FEs+𝜖 |     |     |     |
| --- | --- | --- | ------- | ------------- | ---------- | ------ | --- | --- | --- |
|     |     |     | Y i,t+1 |               |            |        |     |     | (4) |
|     |     |     |         | 1             | i,t        | i,t    | i,t |     |     |
In the second stage, we expect β  to be negative as a higher predicted CompRatio should adversely affect various firm-l evel
1
outcome variables.
Table 7 presents our IV regression estimates. Columns (1) and (2) display results for the first- stage regression. The
coefficient on Distract is positive and significant in the specification with industry and year fixed effects. This implies
| TABLE 7  | Instrumental variables estimation. |     |              |     |     |     |     |     |     |
| -------- | ---------------------------------- | --- | ------------ | --- | --- | --- | --- | --- | --- |
|          | First stage                        |     | Second stage |     |     |     |     |     |     |
Characteristics Adj.
|          | CompRatio |        | Capex |     | Total Q |     | ∆Intangible Capital | Return   |     |
| -------- | --------- | ------ | ----- | --- | ------- | --- | ------------------- | -------- | --- |
|          | (1)       | (2)    | (3)   | (4) | (5)     | (6) | (7) (8)             | (9) (10) |     |
| Distract | 32.382*** | 5.919  |       |     |         |     |                     |          |     |
|          | (5.52)    | (0.91) |       |     |         |     |                     |          |     |
Com̂pRatio −39.245** −116.042 −1.790** −0.496 −27.800*** −30.859 −15.672** −11.289
(−2.55) (−0.72) (−2.11) (−0.74) (−3.49) (−0.56) (−2.05) (−0.71)
Size −40.108*** −49.900*** −0.033 −30.006*** −0.140*** −0.349*** −0.480 −22.798*** 0.358 −19.279***
(−13.08) (−4.11) −0.05 (−3.70) (−3.01) (−5.35) (−1.38) (−7.73) (0.53) (−10.78)
Age −0.480*** −251.492*** −0.430*** −30.105 −0.015*** −0.516 −0.114*** −8.160 0.091*** 0.871
(−1.15) (−14.15) (−8.77) (−0.74) (−6.64) (−1.33) (−7.26) (−0.58) (2.86) (0.35)
Leverage −0.358*** 0.000 2.410 −3.908 0.449*** 0.116** −1.257** −0.268 −8.125*** 14.233***
(−3.92) (0.00) (1.56) (−1.27) (7.51) (2.35) (−2.47) (−0.27) (−4.98) (4.92)
Cash −0.209** 0.045 0.219 0.927*** 0.081*** 0.034*** 1.212*** 1.347*** −0.101 −0.122
(−1.96) (0.37) (1.57) (4.21) (18.20) (11.36) (18.38) (15.69) (−1.24) (−1.09)
Fixed effects
| Year     | Yes | Yes | Yes | Yes | Yes | Yes | Yes Yes | Yes Yes |     |
| -------- | --- | --- | --- | --- | --- | --- | ------- | ------- | --- |
| Industry | Yes | No  | Yes | No  | Yes | No  | Yes No  | Yes No  |     |
| Firm     | No  | Yes | No  | Yes | No  | Yes | No Yes  | No Yes  |     |
Observations 45,665 45,665 45,378 45,378 36,422 36,422 45,505 45,505 27,372 27,372
R- squared 0.551 0.679 −0.017 −0.571 −0.709 0.716 −0.395 −0.125 −0.048 0.194
Note: This table reports instrumental variables estimation. The instrument used is the weighted sum of the number of news events in RavenPack for a
competitor firm reader in another industry. Columns (1) and (2) report the first-s tage regressions where CompRatio is regressed on Distract and controls.
Columns (3) to (10) report the second- stage regression where investment, valuation, innovation, and performance measures are regressed on fitted CompRatio
and controls. See Table 1 for variable definitions. Fixed effects for year, industry, and firm are included as indicated. All regressions are estimated over the
2007–2017 period. For ease of reading, in the first stage, CompRatio is multiplied by 1000. In the second-s tage regressions, ∆Intangible Capital is multiplied by
100, Leverage is multiplied by 0.01, and Cash is multiplied by 0.1. t-s tatistics are reported in parentheses, clustered by firm. Statistical significance is indicated as
follows: ***p < .01, **p < .05, *p < .1.

ONUK et al. | 13 of 22
that when competitors experience firm- specific news shocks, this may heighten strategic awareness or competitive mon-
itoring, leading them to intensify their scrutiny of the focal firm's disclosures. The significance of the Distract coefficient
validates the inclusion restriction. The firm- year fixed effect specification in column (2) generates positive but statisti-
cally insignificant results. That's why in the second stage we are more interested in the specifications with industry and
year fixed effects.
The industry and year fixed effect specifications in columns (3), (5), (7), and (9) all generate negative and statisti-
cally significant coefficients on predicted CompRatio. This implies that the negative effect of competitor reading on
investment, valuation, innovation, and performance measures continues to exist in an endogeneity- robust specification.
However, the results do not extend to firm and year fixed effects specifications. This might be because the identifying
variation in the distraction instrument arises primarily from cross- sectional differences in competitors' exposure to dis-
tracting events rather than from short- run within- firm changes. One possible explanation is that competitors of a focal
firm are relatively stable over time.
5 | CROSS- SECTIONAL AND DECOMPOSITION TESTS
Table 8 displays the results of cross- sectional tests. Even though the results so far have established a negative relationship
between CompRatio and various firm- level outcome variables, we are also interested in how the relationship varies in
the cross-s ection. The cross-s ectional variables analyzed are Size, Age, R&D Expense, and Similarity. Ultimately, we are
interested in uncovering whether the negative relationship between CompRatio and outcome variables is more salient
for small versus large firms, young versus old firms, firms with higher versus lower R&D expense intensity, or firms with
more versus less similar products to peers. Panels A display results pertaining to firm size. The coefficient of interest
is the interactive variable between CompRatio and Size. If the coefficient turns out to be negative, this would indicate
large firms are further disadvantaged when their competitors access their disclosures extensively. However, looking at
the coefficients on the interactive term in Panel A, among those that are statistically significant, three are positive and
only one is negative. Even though we don't want to overclaim, this is suggestive evidence that small firms are further
disadvantaged when access to disclosures by competitors is extensive. This might be expected since for large firms there
are numerous information sources whereas for small firms EDGAR disclosures might be of critical importance. In terms
of economic significance, for example with Capex, it is illustrative to compare the effect of a one-s tandard- deviation
increase in CompRatio when Size is at its 5th percentile versus 95th percentile. When Size is at its 5th percentile, a one-
standard- deviation increase in CompRatio decreases Capex by 4.158%, which is a 74.57% decline relative to its mean. In
contrast, when Size is at its 95th percentile, the same increase in CompRatio decreases Capex by only 0.681%, which is
12.21% relative to its mean.8
Panel B conducts the same cross- sectional test for firm age. If the interactive variable between CompRatio and Age is
negative, this would mean that older firms are hurt more when competitors access their filings more extensively. Among
the coefficients that are statistically significant, three are negative and four are positive. This precludes us from making
strong claims about the directionality of the relationship. The cross- sectional variable in Panel C is R&D Expense. Among
the interaction coefficients that are statistically significant, one is positive and one is negative. Thus, the direction of the
relationship is ambiguous. Finally, in Panel D the interactive variable is product similarity. One might expect that firms
with higher similarity to product market peers would be hurt more when competitor access to their filings is to a higher
extent. It is natural to think that product market peers that are highly similar to the focal firm can more easily replicate
the focal firm's strategies and end products. Among the interaction coefficients that are statistically significant, two are
negative and one is positive. Even though the result is not strong, there is some indication that indeed firms with high
product similarity are hurt more from competitor access.
Tables 5 and 6 display the baseline results where CompRatio is taken as the aggregate variable across all SEC form
types. However, the granularity of our data allows us to do more. As mentioned previously, we classify SEC disclosures
into six types: governance, earnings, regulatory, special action, capital raising, and miscellaneous. We are interested in
how the reading of forms by form group influences the results. In particular, we consider forms relating to earnings,
forms relating to special action, and all other form types. We are especially interested in earnings and special action forms
since important corporate disclosures such as the 10- K, 10- Q, and 8- K belong to them. The decomposition results are
illustrated in Table 9. CR generates negative and statistically significant results for all investment, sales, and perfor-
earn
mance variables with industry and year fixed effects. For example, a one- standard- deviation increase in CR reduces
earn
Capex by 0.400%, which is 7.17% relative to its mean. Again, with industry and year fixed effects, CR generates negative
spec
18735924,
2026,
2,
Downloaded
from
https://onlinelibrary.wiley.com/doi/10.1002/rfe.70047
by
Xiamen
University,
Wiley
Online
Library
on
[05/07/2026].
See
the
Terms
and
Conditions
(https://onlinelibrary.wiley.com/terms-and-conditions)
on
Wiley
Online
Library
for
rules
of
use;
OA
articles
are
governed
by
the
applicable
Creative
Commons
License

 18735924, 2026, 2, Downloaded from https://onlinelibrary.wiley.com/doi/10.1002/rfe.70047 by Xiamen University, Wiley Online Library on [05/07/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License
| 14 of 22  | |      |     |     |     |     |     |     |     |     |     |     | ONUK et al. |
| --------- | ------ | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ----------- |
***135.81−
|     |     |     |     | )63.91−( |     | ***109.31 |     |     |     |     |     |     |
| --- | --- | --- | --- | -------- | --- | --------- | --- | --- | --- | --- | --- | --- |
nruteR .jdA scitsiretcarahC 689.0− )72.1−( ***452.2 551.0− )75.1−( ***058.1
|     |     |      |     | *591.0 | )08.1( | )83.3( | )20.5( |        | 873,72 |                       | 394.0− | )50.1−( |
| --- | --- | ---- | --- | ------ | ------ | ------ | ------ | ------ | ------ | --------------------- | ------ | ------- |
|     |     | )01( |     |        |        |        |        |        | 522.0  |  .jdA scitsiretcarahC |        | )07.2(  |
|     |     |      |     |        |        |        |        | seY oN | seY    |                       | )01(   |         |
***982.1−
nruteR
|     |                     |           |                  |              |           |           |                        |         |              |                     |           | )72.3−( 920.0− )22.1−( |
| --- | ------------------- | --------- | ---------------- | ------------ | --------- | --------- | ---------------------- | ------- | ------------ | ------------------- | --------- | ---------------------- |
|     |                     | ***689.2− |                  |              |           | ***136.6− |                        |         |              |                     |           |                        |
|     |                     |           | ***618.0         | ***014.0     |           |           |                        |         |              |                     |           |                        |
|     |                     |           | )55.4−(          |              | **930.0   |           | )66.4−( 110.0− )81.0−( |         |              |                     | )9(       |                        |
|     |                     |           |                  | )53.3(       | )74.4(    | )05.2(    |                        |         | 873,72 420.0 |                     |           |                        |
|     |                     | )9(       |                  |              |           |           |                        | seY seY | oN           |                     |           |                        |
|     |                     |           |                  |              |           |           |                        |         |              |                     |           | )36.1−( )96.0−(        |
|     |                     |           |                  |              |           |           |                        |         |              |                     | 684.0−    | 974.0−                 |
|     |                     |           | ***322.12−       |              |           |           |                        |         |              | latipaC elbignatnI∆ |           |                        |
|     |                     |           |                  | )56.82−(     |           |           |                        |         |              |                     | )8(       |                        |
|     |                     |           | )92.1−(          |              |           | )28.0−(   | )73.0−( ***033.1       |         |              |                     |           |                        |
|     | latipaC elbignatnI∆ | 265.0−    |                  |              | 155.0−    | 613.0−    | )29.71(                |         | 306,54       |                     |           |                        |
|     |                     |           |                  | 700.0        | )21.0(    |           |                        |         | 182.0        |                     |           |                        |
|     |                     | )8(       |                  |              |           |           |                        | seY oN  | seY          |                     |           |                        |
|     |                     |           |                  |              |           |           |                        |         |              |                     | ***949.0− | ***401.0−              |
|     |                     |           |                  |              |           |           |                        |         |              |                     |           | )28.3−( )03.5−(        |
|     |                     | ***469.0− |                  |              | ***601.0− |           |                        |         |              |                     |           |                        |
|     |                     |           | )87.2−( ***016.0 |              |           | )44.9−(   | )59.0−( ***272.1       |         |              |                     | )7(       |                        |
|     |                     |           |                  |              |           | 013.0−    | )01.22(                |         | 306,54       |                     |           |                        |
|     |                     |           |                  | )48.4( 000.0 | )10.0(    |           |                        |         | 050.0        |                     |           |                        |
seY seY
|     |     | )7( |     |     |     |     |     |     | oN  |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
***741.0−
|     |     |     |     |     |     |     |     |     |     |     | **720.0 | )48.3−( |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ------- | ------- |
)13.2(
|     |     |          | ***172.0− | ***710.0− | ***102.0− |                 |                  |     |        |     | )6( |     |
| --- | --- | -------- | --------- | --------- | --------- | --------------- | ---------------- | --- | ------ | --- | --- | --- |
|     |     | ***470.0 |           | )24.9−(   | )75.5−(   | )84.5−( **511.0 | ***330.0 )85.11( |     |        |     |     |     |
|     |     |          | )63.3(    |           |           |                 | )73.2(           |     | 594,63 |     |     |     |
167.0
|     |         | )6(       |           |         |           |          |                 | seY oN  | seY    |         |           |                 |
| --- | ------- | --------- | --------- | ------- | --------- | -------- | --------------- | ------- | ------ | ------- | --------- | --------------- |
|     |         |           |           |         |           |          |                 |         |        |         | ***690.0− | ***210.0−       |
|     |         |           |           |         |           |          |                 |         |        | Q latoT |           | )19.5−( )26.7−( |
|     |         | ***201.0− | ***550.0− |         | ***110.0− |          |                 |         |        |         |           |                 |
|     |         |           |           |         |           | )16.01−( |                 |         |        |         | )5(       |                 |
|     | Q latoT |           | )46.3−(   | )42.4−( |           | ***215.0 | ***480.0        |         |        |         |           |                 |
|     |         |           |           |         | )05.0(    |          | )58.01( )71.32( |         | 594,63 |         |           |                 |
|     |         |           |           | 200.0   |           |          |                 |         | 161.0  |         |           |                 |
|     |         | )5(       |           |         |           |          |                 | seY seY | oN     |         |           |                 |
***842.1−
)30.3−(
|     |     |        | ***978.23− |          |          |          |           |     |        |     |     | **164.2 |
| --- | --- | ------ | ---------- | -------- | -------- | -------- | --------- | --- | ------ | --- | --- | ------- |
|     |     |        |            |          |          |          | ***004.0− |     |        |     |     | )93.2(  |
|     |     |        |            | )77.42−( | ***688.3 | ***684.6 |           |     |        |     |     |         |
|     |     | 126.0− | )07.0−(    |          |          |          | )61.4−(   |     | 226,54 |     | )4( |         |
|     |     |        |            | 950.0    | )54.0(   | )18.3(   | )02.3(    |     | 618.0  |     |     |         |
seY seY
|     |     | )4( |     |     |     |     |     | oN  |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
***517.3−
***373.0
)50.6−(
|     |       | ***976.3− | ***188.5− | )31.01−( |          |              | ***903.2− )48.02−( |         |        | selaS |     | )82.5( |
| --- | ----- | --------- | --------- | -------- | -------- | ------------ | ------------------ | ------- | ------ | ----- | --- | ------ |
|     |       |           | )61.3−(   |          | ***174.0 |              |                    |         |        |       |     |        |
|     |       |           |           |          |          |              |                    |         | 226,54 |       | )3( |        |
|     | selaS |           |           | 511.0    | )86.0(   | )76.7( 104.0 | )91.0(             |         | 052.0  |       |     |        |
|     |       | )3(       |           |          |          |              |                    | seY seY |        |       |     |        |
oN
***522.42−
|     |     |        |         | )23.51−( |                | *592.4− | ***558.0 |        |        |     | *640.1 | )68.1( *097.1 )97.1( |
| --- | --- | ------ | ------- | -------- | -------------- | ------- | -------- | ------ | ------ | --- | ------ | -------------------- |
|     |     | 684.0− | )94.0−( | 740.0−   | )43.0−( 400.1− | )01.1−( | )78.1−(  |        | 774,54 |     |        |                      |
|     |     |        |         |          |                |         | )66.5(   |        | 295.0  |     | )2(    |                      |
|     |     | )2(    |         |          |                |         |          | seY oN | seY    |     |        |                      |
***782.0−
| .stset lanoitces -ssorC |       | ***699.2− |         |        | ***714.0− |                  |               |         |        |       |        |                 |
| ----------------------- | ----- | --------- | ------- | ------ | --------- | ---------------- | ------------- | ------- | ------ | ----- | ------ | --------------- |
|                         |       |           | )97.2−( |        |           | )60.9−( ***065.3 |               |         |        | xepaC | 816.0− | )19.0−( )45.4−( |
|                         | xepaC |           | **929.0 | *252.0 |           |                  | **492.0       |         | 774,54 |       |        |                 |
|                         |       |           |         | )30.2( | )66.1(    |                  | )06.2( )13.2( |         | 651.0  |       |        |                 |
|                         |       |           |         |        |           |                  |               | seY seY |        |       | )1(    |                 |
|                         |       | )1(       |         |        |           |                  |               |         | oN     |       |        |                 |
eziS × oitaRpmoC
snoitavresbO
|          | eziS :A lenaP |           |     |     |     |     |               |          | egA :B lenaP |     |           |     |
| -------- | ------------- | --------- | --- | --- | --- | --- | ------------- | -------- | ------------ | --- | --------- | --- |
|          |               |           |     |     |     |     | stceffe dexiF |          | derauqs -R   |     |           |     |
|  8 ELBAT |               | oitaRpmoC |     |     |     |     |               | yrtsudnI |              |     | oitaRpmoC |     |
egareveL
raeY mriF
hsaC
|     |     |     | eziS |     | egA |     |     |     |     |     |     | egA |
| --- | --- | --- | ---- | --- | --- | --- | --- | --- | --- | --- | --- | --- |

 18735924, 2026, 2, Downloaded from https://onlinelibrary.wiley.com/doi/10.1002/rfe.70047 by Xiamen University, Wiley Online Library on [05/07/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License
| ONUK et al. |     |     |     |     |     |     |     |     |     |     |     |     |     |      |  15 of 22 |
| ----------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---------------- |
)seunitnoC(
***782.81−
|     |     |          |     | ***727.31 |                |     |     |        |     |     |     |     |     | ***483.71− |
| --- | --- | -------- | --- | --------- | -------------- | --- | --- | ------ | --- | --- | --- | --- | --- | ---------- |
|     |     | ***230.0 |     | )43.91−(  |                |     |     |        |     |     |     |     |     |            |
|     |     |          |     |           | 541.0− )64.1−( |     |     | 873,72 |     |     |     |     |     | )82.81−(   |
 .jdA scitsiretcarahC )87.2( )79.4( 522.0 **731.0 600.0− )53.0−(
|     |     | )01( |     |     |     | seY | seY |     |  .jdA scitsiretcarahC |      | 271.0 )54.0( | )32.2( |     |     |
| --- | --- | ---- | --- | --- | --- | --- | --- | --- | --------------------- | ---- | ------------ | ------ | --- | --- |
|     |     |      |     |     |     |     | oN  |     |                       | )01( |              |        |     |     |
***537.6−
|     | nruteR | ***430.0 | ***166.1 |         |                        |     |     |        |     |        | **177.0− | ***711.0 |              | ***919.1 |
| --- | ------ | -------- | -------- | ------- | ---------------------- | --- | --- | ------ | --- | ------ | -------- | -------- | ------------ | -------- |
|     |        |          |          | )05.11( | )27.4−( 600.0− )90.0−( |     |     | 873,72 |     | nruteR | )22.2−(  |          |              | )02.31(  |
|     |        |          | )54.3(   |         |                        |     |     | 320.0  |     |        |          | )13.3(   | 210.0 )09.0( |          |
seY seY
|     |                     | )9(    |            |          |                  |     | oN  |        |     | )9(                     |         |          |           |            |
| --- | ------------------- | ------ | ---------- | -------- | ---------------- | --- | --- | ------ | --- | ----------------------- | ------- | -------- | --------- | ---------- |
|     |                     |        | ***602.12− |          |                  |     |     |        |     |                         |         |          | ***320.0− | ***491.02− |
|     |                     |        |            | )85.82−( |                  |     |     |        |     |                         |         |          |           | )51.72−(   |
|     |                     |        | )32.0−(    |          | )73.0−( ***923.1 |     |     |        |     |                         | )92.1−( | ***571.0 | )28.2−(   |            |
|     |                     | 200.0− |            | 313.0−   | )19.71(          |     |     | 306,54 |     |                         | 482.0−  | )09.5(   |           |            |
|     | latipaC elbignatnI∆ |        |            |          |                  |     |     | 182.0  |     |                         |         |          |           |            |
|     |                     | )8(    |            |          |                  | seY | seY |        |     | latipaC elbignatnI∆ )8( |         |          |           |            |
oN
|     |     |     | ***016.0 |     | ***272.1 |     |     |     |     |     | ***349.0− |     |     |     |
| --- | --- | --- | -------- | --- | -------- | --- | --- | --- | --- | --- | --------- | --- | --- | --- |
100.0− )31.0−( 013.0− )59.0−( )21.22( 306,54 ***270.0 ***697.0
|     |     |     |     | )75.8( |     |     |     | 050.0 |     |     | )28.4−( |        |              | )18.01( |
| --- | --- | --- | --- | ------ | --- | --- | --- | ----- | --- | --- | ------- | ------ | ------------ | ------- |
|     |     |     |     |        |     | seY | seY |       |     |     |         | )80.4( | 100.0 )71.0( |         |
|     |     | )7( |     |        |     |     | oN  |       |     |     |         |        |              |         |
)7(
|     |     | ***300.0− | ***503.0− |     |     |     |     |     |     |     |     |     |     |     |
| --- | --- | --------- | --------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
)59.01−(
|     |     |     | )33.8−( | **711.0 | ***330.0 )64.11( |     |     |        |     |     |           |     |     |           |
| --- | --- | --- | ------- | ------- | ---------------- | --- | --- | ------ | --- | --- | --------- | --- | --- | --------- |
|     |     |     |         |         | )14.2(           |     |     | 594,63 |     |     | ***920.0− |     |     | ***262.0− |
167.0
|     |     | )6( |     |     |     | seY | oN seY |     |     |     | )98.3−( | ***500.0 |        | )81.9−( |
| --- | --- | --- | --- | --- | --- | --- | ------ | --- | --- | --- | ------- | -------- | ------ | ------- |
|     |     |     |     |     |     |     |        |     |     |     |         | )79.2(   | )14.0( |         |
000.0
)6(
***050.0−
|     | Q latoT |       |        | )19.5−( ***115.0 | )58.01( ***480.0 )81.32( |     |        |        |     |         |           |          |                |           |
| --- | ------- | ----- | ------ | ---------------- | ------------------------ | --- | ------ | ------ | --- | ------- | --------- | -------- | -------------- | --------- |
|     |         |       | )96.0( |                  |                          |     |        | 594,63 |     |         |           |          |                |           |
|     |         | 000.0 |        |                  |                          |     |        | 161.0  |     |         | ***480.0− |          |                | ***340.0− |
|     |         | )5(   |        |                  |                          | seY | seY oN |        |     | Q latoT |           | ***400.0 |                |           |
|     |         |       |        |                  |                          |     |        |        |     |         | )69.6−(   |          | 100.0− )12.1−( | )98.4−(   |
)95.2(
)5(
***388.23−
|     |     |          |        |                   | ***783.0− |     |     |        |     |     |                |         |                | ***776.13− |
| --- | --- | -------- | ------ | ----------------- | --------- | --- | --- | ------ | --- | --- | -------------- | ------- | -------------- | ---------- |
|     |     | ***950.0 |        | )01.52−( ***654.6 | )20.4−(   |     |     |        |     |     |                |         |                |            |
|     |     |          |        |                   |           |     |     | 226,54 |     |     |                |         |                | )02.32−(   |
|     |     |          | )18.3( |                   | )91.3(    |     |     | 618.0  |     |     | 612.0− )57.0−( | **251.0 | 900.0− )44.0−( |            |
|     |     |          |        |                   |           | seY | seY |        |     |     |                | )04.2(  |                |            |
|     |     | )4(      |        |                   |           |     | oN  |        |     |     |                |         |                |            |
)4(
***706.5−
|     |     |         |     | )35.31−( | **803.2− )08.02−( |     |     |     |     |     | ***576.3− | ***982.0− |     | ***340.6− |
| --- | --- | ------- | --- | -------- | ----------------- | --- | --- | --- | --- | --- | --------- | --------- | --- | --------- |
|     |     | **740.0 |     |          |                   |     |     |     |     |     |           |           |     | )91.41−(  |
selaS )41.2( 704.0 )91.0( 226,54 052.0 )73.7−( )99.4−( ***250.0
)16.2(
|     |     | )3( |     |     |     | seY | seY oN |     |     | selaS |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | ------ | --- | --- | ----- | --- | --- | --- | --- |
)3(
***139.12−
|     |     | ***111.0− | ***790.42− |          |                  |     |     |        |     |     |         |          |         |          |
| --- | --- | --------- | ---------- | -------- | ---------------- | --- | --- | ------ | --- | --- | ------- | -------- | ------- | -------- |
|     |     |           |            | )54.51−( |                  |     |     |        |     |     | )55.1−( | ***813.0 | )38.0−( | )58.31−( |
|     |     |           | )39.5−(    | *822.4−  | )48.1−( ***038.0 |     |     |        |     |     | 746.0−  |          | 410.0−  |          |
|     |     |           |            |          | )94.5(           |     |     | 774,54 |     |     |         | )98.4(   |         |          |
295.0
|     |     | )2( |     |     |     | seY | oN seY |     |     | )2( |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | ------ | --- | --- | --- | --- | --- | --- | --- |
***467.1−
|     |     | ***660.0− |          |     |     |     |     |     |     |       |         |     |     | ***186.1 |
| --- | --- | --------- | -------- | --- | --- | --- | --- | --- | --- | ----- | ------- | --- | --- | -------- |
|     |     |           | ***484.1 |     |     |     |     |     |     | xepaC | )52.3−( |     |     |          |
xepaC )01.3−( **905.3 **892.0 774,54 630.0 )27.0( 810.0 )79.0( )93.5(
|             |     |                 |     | )99.4( | )65.2( )43.2( |     |     | 651.0 |                      |     |     |     |                 |     |
| ----------- | --- | --------------- | --- | ------ | ------------- | --- | --- | ----- | -------------------- | --- | --- | --- | --------------- | --- |
|             |     |                 |     |        |               | seY | seY |       |                      | )1( |     |     |                 |     |
|             |     | )1(             |     |        |               |     | oN  |       |                      |     |     |     |                 |     |
| )deunitnoC( |     |                 |     |        |               |     |     |       | esnepxE D&R :C lenaP |     |     |     |                 |     |
|             |     | egA × oitaRpmoC |     |        |               |     |     |       |                      |     |     |     | D&R × oitaRpmoC |     |
snoitavresbO
egA :B lenaP
|          |     |     |     |     |     | stceffe dexiF |          | derauqs -R |     |     |           |     |     |     |
| -------- | --- | --- | --- | --- | --- | ------------- | -------- | ---------- | --- | --- | --------- | --- | --- | --- |
|  8 ELBAT |     |     |     |     |     |               | yrtsudnI |            |     |     | oitaRpmoC |     |     |     |
egareveL
raeY mriF
|     |     |     |      |     | hsaC |     |     |     |     |     |     | D&R |     |      |
| --- | --- | --- | ---- | --- | ---- | --- | --- | --- | --- | --- | --- | --- | --- | ---- |
|     |     |     | eziS |     |      |     |     |     |     |     |     |     |     | eziS |

 18735924, 2026, 2, Downloaded from https://onlinelibrary.wiley.com/doi/10.1002/rfe.70047 by Xiamen University, Wiley Online Library on [05/07/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License
| 16 of 22  | |      |     |     |     |     |     |     |     |     |     |     |     |     | ONUK et al. |
| --------- | ------ | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ----------- |
***671.81−
|     |                       |      |          | ***832.31 |                |     |        |                       |      |                |              |              | )12.91−( | ***995.2 |
| --- | --------------------- | ---- | -------- | --------- | -------------- | --- | ------ | --------------------- | ---- | -------------- | ------------ | ------------ | -------- | -------- |
|     |                       |      | ***525.2 |           |                |     |        |  .jdA scitsiretcarahC |      | 220.0− )60.0−( |              |              |          |          |
|     |                       |      |          |           | 601.0− )60.1−( |     | 873,72 |                       |      |                | 860.0 )35.0( | 240.0 )20.1( |          | )98.3(   |
|     |  .jdA scitsiretcarahC |      | )58.3(   | )96.4(    |                |     | 622.0  |                       | )01( |                |              |              |          |          |
|     |                       | )01( |          |           |                | seY | seY    |                       |      |                |              |              |          |          |
oN
***471.1−
|     |     |        |          | ***307.6− |                |     |              |     |        |         |                | ***090.0 | ***546.1 | ***140.0 |
| --- | --- | ------ | -------- | --------- | -------------- | --- | ------------ | --- | ------ | ------- | -------------- | -------- | -------- | -------- |
|     |     |        | ***740.0 |           |                |     |              |     | nruteR | )63.3−( | 870.0− )16.1−( |          | )13.11(  |          |
|     |     | nruteR |          | )67.4−(   | 701.0− )16.1−( |     |              |     |        |         |                | )51.3(   |          | )85.2(   |
|     |     |        | )20.3(   |           |                |     | 873,72 520.0 |     |        |         |                |          |          |          |
)9(
|     |     | )9( |     |     |     | seY seY | oN  |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | ------- | --- | --- | --- | --- | --- | --- | --- | --- |
***604.32−
)11.72−(
|     |     |     |         |         |          |     |     |     |     |     | ***326.0 | )30.1−( |     |     |
| --- | --- | --- | ------- | ------- | -------- | --- | --- | --- | --- | --- | -------- | ------- | --- | --- |
|     |     |     | )30.1−( | )26.1−( | ***093.1 |     |     |     |     |     |          | 140.0−  |     |     |
286.0− 044.1− )34.81( 145,54 latipaC elbignatnI∆ 060.0 )71.0( )58.5( 751.0 )22.0(
|     |     |                         |     |     |     |        | 482.0 |     | )8( |     |     |     |     |     |
| --- | --- | ----------------------- | --- | --- | --- | ------ | ----- | --- | --- | --- | --- | --- | --- | --- |
|     |     | latipaC elbignatnI∆ )8( |     |     |     | seY oN | seY   |     |     |     |     |     |     |     |
***701.0−
|     |     |     |           |           |          |         |        |     |     | **467.0− |                |              | ***856.0  |           |
| --- | --- | --- | --------- | --------- | -------- | ------- | ------ | --- | --- | -------- | -------------- | ------------ | --------- | --------- |
|     |     |     | ***101.0− | ***830.1− |          |         |        |     |     | )34.2−(  | 710.0− )73.0−( |              |           | )51.8−(   |
|     |     |     |           |           | ***622.1 |         |        |     |     |          |                | 020.0 )77.0( | )51.5(    |           |
|     |     |     | )39.8−(   | )50.3−(   | )30.12(  |         | 145,54 |     |     |          |                |              |           |           |
|     |     |     |           |           |          |         | 350.0  |     | )7( |          |                |              |           |           |
|     |     |     |           |           |          | seY seY |        |     |     |          |                |              |           |           |
|     |     | )7( |           |           |          |         | oN     |     |     |          |                |              |           |           |
|     |     |     |           |           |          |         |        |     |     | **620.0− |                |              | ***092.0− | ***081.0− |
|     |     |     |           |           |          |         |        |     |     | )35.2−(  |                | )25.0−(      | )30.9−(   | )86.4−(   |
|     |     |     | ***842.0− |           |          |         |        |     |     |          |                | 100.0−       |           |           |
000.0 )30.0(
|     |     |     | )76.6−( |        | ***730.0 )27.21( |        |        |     |     |           |     |     |     |           |
| --- | --- | --- | ------- | ------ | ---------------- | ------ | ------ | --- | --- | --------- | --- | --- | --- | --------- |
|     |     |     |         | )15.1( |                  |        | 744,63 |     | )6( |           |     |     |     |           |
|     |     |     |         | 770.0  |                  |        | 267.0  |     |     |           |     |     |     |           |
|     |     | )6( |         |        |                  | seY oN | seY    |     |     |           |     |     |     |           |
|     |     |     |         |        |                  |        |        |     |     | ***090.0− |     |     |     | ***110.0− |
***550.0
|     |     |         |           |          |          |         |        |     | Q latoT | )46.5−( |        | 200.0− )73.1−( |        | )86.9−( |
| --- | --- | ------- | --------- | -------- | -------- | ------- | ------ | --- | ------- | ------- | ------ | -------------- | ------ | ------- |
|     |     |         | ***110.0− |          |          |         |        |     |         |         | )26.0( |                | )88.4( |         |
|     |     | Q latoT | )33.01−(  | ***954.0 | ***380.0 |         |        |     |         |         | 200.0  |                |        |         |
|     |     |         |           |          | )88.22(  |         | 744,63 |     | )5(     |         |        |                |        |         |
|     |     |         |           | )23.9(   |          |         | 951.0  |     |         |         |        |                |        |         |
|     |     |         |           |          |          | seY seY |        |     |         |         |        |                |        |         |
|     |     | )5(     |           |          |          |         | oN     |     |         |         |        |                |        |         |
***251.53−
***271.0−
***419.3 ***175.5 ***400.1 ***627.0 )53.5−( )08.52−( ***442.4
|     |     |       |          |        | 643.0− )75.3−( |         | 226,54 |     |       |              |           |           |           |               |
| --- | --- | ----- | -------- | ------ | -------------- | ------- | ------ | --- | ----- | ------------ | --------- | --------- | --------- | ------------- |
|     |     |       | )97.3(   | )57.2( |                |         | 618.0  |     |       | )36.2(       | )37.5(    |           |           | )00.4(        |
|     |     | )4(   |          |        |                | seY oN  | seY    |     | )4(   |              |           |           |           |               |
|     |     |       |          |        | ***781.2−      |         |        |     |       |              | ***800.1− | ***313.0− | ***382.5− |               |
|     |     |       |          |        | )29.91−(       |         |        |     |       |              | )09.11−(  |           |           |               |
|     |     |       | ***054.0 |        |                |         |        |     |       |              |           | )29.7−(   | )03.9−(   |               |
|     |     |       | )43.7(   | )37.0( |                |         | 226,54 |     | selaS | 641.0 )12.0( |           |           |           | *731.0 )69.1( |
|     |     | selaS |          | 945.1  |                |         | 252.0  |     |       |              |           |           |           |               |
|     |     | )3(   |          |        |                | seY seY | oN     |     | )3(   |              |           |           |           |               |
***732.02−
|     |     |     |           | ***433.6− |          |     |        |     |     | **911.1−  |           |              |          |                |
| --- | --- | --- | --------- | --------- | -------- | --- | ------ | --- | --- | --------- | --------- | ------------ | -------- | -------------- |
|     |     |     | )34.1−(   | )87.2−(   | ***479.0 |     |        |     |     |           | ***807.0  |              | )59.21−( |                |
|     |     |     | 962.1−    |           |          |     | 774,54 |     |     | )79.1−(   |           |              |          | 510.1− )21.1−( |
|     |     |     |           |           | )23.6(   |     | 495.0  |     |     |           | )45.5(    | 650.0 )93.1( |          |                |
|     |     |     |           |           |          | seY | seY    |     |     |           |           |              |          |                |
|     |     | )2( |           |           |          | oN  |        |     | )2( |           |           |              |          |                |
|     |     |     | ***814.0− |           |          |     |        |     |     | ***389.1− | ***422.0− |              |          | ***914.0−      |
xepaC )60.9−( **469.2 **452.0 )56.2−( )70.3−( 100.0− )30.0−( )79.7−(
|     |     |     |     | )81.2( | )69.1( |     | 774,54 651.0 |     | xepaC |     |     |     | )88.0( |     |
| --- | --- | --- | --- | ------ | ------ | --- | ------------ | --- | ----- | --- | --- | --- | ------ | --- |
553.0
|     |     | )1( |     |     |     | seY seY | oN  |     | )1( |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | ------- | --- | --- | --- | --- | --- | --- | --- | --- |
)deunitnoC( esnepxE D&R :C lenaP
ytiralimiS :D lenaP
.miS × oitaRpmoC
snoitavresbO
|          |     |     |     |     |     | stceffe dexiF | derauqs -R |     |     |           |     |     |     |     |
| -------- | --- | --- | --- | --- | --- | ------------- | ---------- | --- | --- | --------- | --- | --- | --- | --- |
|  8 ELBAT |     |     |     |     |     | yrtsudnI      |            |     |     | oitaRpmoC |     |     |     |     |
ytiralimiS
egareveL
|     |     |     |     |     |     | raeY | mriF |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | ---- | ---- | --- | --- | --- | --- | --- | --- | --- |
hsaC
|     |     |     | egA |     |     |     |     |     |     |     |     |     | eziS | egA |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---- | --- |

 18735924, 2026, 2, Downloaded from https://onlinelibrary.wiley.com/doi/10.1002/rfe.70047 by Xiamen University, Wiley Online Library on [05/07/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License
ONUK et al.      |  17 of 22
 si egareveL ,001 yb deilpitlum si latipaC elbignatnI∆ ,01 yb deilpitlum era xepaC .jdA yrtsudnI dna xepaC ,gnidaer fo esae roF .doirep 7102–7002 eht revo detamitse era snoisserger llA .detacidni sa dedulcni era mrif dna
| ***386.31             |                |  ,yrtsudni ,raey rof stceffe dexiF .snoitinifed elbairav rof 1 elbaT eeS .)D lenaP( ytiralimis tcudorp dna ,)C lenaP( sesnepxe D&R ,)B lenaP( ega mrif ,)A lenaP( ezis no desab stset lanoitces -ssorc stroper elbat sihT :etoN |
| --------------------- | -------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
|  .jdA scitsiretcarahC | 651.0− )85.1−( |                                                                                                                                                                                                                                 |
|                       | )09.4(         | 441,72 622.0                                                                                                                                                                                                                    |
)01(
seY oN seY
***519.6−
| nruteR | )28.4−( 510.0− )12.0−( | 441,72 |
| ------ | ---------------------- | ------ |
420.0
seY seY
| )9( |     | oN  |
| --- | --- | --- |
.1. < p* ,50. < p** ,10. < p*** :swollof sa detacidni si ecnacifingis lacitsitatS .mrif yb deretsulc ,sesehtnerap ni detroper era scitsitats -t .1.0 yb deilpitlum si hsaC dna ,10.0 yb deilpitlum
***348.7−
)31.3−( ***377.1
|                     | )50.51( | 890,13 |
| ------------------- | ------- | ------ |
| latipaC elbignatnI∆ |         | 692.0  |
| )8(                 | seY     | seY    |
oN
| **230.3− | ***094.1        |        |
| -------- | --------------- | ------ |
|          | )84.2−( )98.61( | 890,13 |
460.0
seY seY
| )7( |     | oN  |
| --- | --- | --- |
***430.0
457,52
| 850.0 | )67.0( )51.9( | 257.0 |
| ----- | ------------- | ----- |
seY seY
| )6( | oN  |     |
| --- | --- | --- |
***780.0
| Q latoT 430.0− | )63.0−( )77.71( |     |
| -------------- | --------------- | --- |
457,52
141.0
| )5( | seY seY | oN  |
| --- | ------- | --- |
***384.0−
| *443.5− | )88.1−( )86.5−( |     |
| ------- | --------------- | --- |
611,13
388.0
seY seY
| )4(       | oN        |     |
| --------- | --------- | --- |
| **905.21− | ***900.2− |     |
)28.51−(
)82.2−(
| selaS |         | 611,13 243.0 |
| ----- | ------- | ------------ |
| )3(   | seY seY | oN           |
***175.02−
***565.0
|     | )95.4−( | 870,13 |
| --- | ------- | ------ |
|     | )39.3(  | 466.0  |
seY seY
| )2(    | oN                     |        |
| ------ | ---------------------- | ------ |
| 532.0− | )80.0−( 160.0− )14.0−( |        |
| xepaC  |                        | 870,13 |
732.0
| )1( | seY seY | oN  |
| --- | ------- | --- |
)deunitnoC(
ytiralimiS :D lenaP
snoitavresbO
|     | stceffe dexiF | derauqs -R |
| --- | ------------- | ---------- |
yrtsudnI
 8 ELBAT egareveL
raeY mriF
hsaC

 18735924, 2026, 2, Downloaded from https://onlinelibrary.wiley.com/doi/10.1002/rfe.70047 by Xiamen University, Wiley Online Library on [05/07/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License
| 18 of 22  |      |                                                |     |     |     |     | ONUK et al. |
| ---------------- | ---------------------------------------------- | --- | --- | --- | --- | ----------- |
| TABLE 9          | Examining effects of CompRatio: decomposition. |     |     |     |     |             |
Panel A: Investment, Sales & Valuation
|     | Capex   | Industry Adj. Capex | ∆PPE |     | Sales   | Total Q  |
| --- | ------- | ------------------- | ---- | --- | ------- | -------- |
|     | (1) (2) | (3) (4)             | (5)  | (6) | (7) (8) | (9) (10) |
CRearn −3.425*** −1.248 −3.259*** −0.927 −2.389** −0.935 −2.580*** −1.171* −0.022 0.045***
(−3.65) (−1.62) (−3.51) (−1.24) (−2.00) (−0.72) (−2.66) (−1.74) (−0.97) (2.76)
CRspec −0.634 0.587 −0.662 0.623 −0.921 0.208 −0.237 0.337 −0.088*** 0.010
(−1.25) (1.35) (−1.31) (1.45) (−1.30) (0.28) (−0.41) (0.96) (−6.61) (1.07)
CRother −1.455*** −0.664* −1.392*** −0.613* −1.539*** −1.013* 0.898* 0.241 −0.047*** −0.027***
(−3.38) (−1.79) (−3.25) (−1.69) (−2.67) (−1.72) (1.83) (0.84) (−4.45) (−3.83)
Size 0.829** −20.119*** 0.843** −20.252*** −1.842*** −30.209*** −5.511*** −34.580*** −0.054*** −0.235***
(2.46) (−13.58) (2.50) (−13.89) (−5.64) (−12.05) (−10.80) (−23.52) (−5.12) (−7.68)
Age −0.316*** −0.372 −0.319*** 0.054 −0.221*** −0.030 0.384*** 4.540*** −0.011*** −0.197***
(−6.46) (−0.41) (−6.53) (0.06) (−7.12) (−0.03) (5.66) (4.26) (−9.32) (−5.17)
Leverage 2.853** −1.858 2.996** −1.297 −0.949 −6.257 −0.252 6.137*** 0.535*** 0.144***
(2.02) (−0.74) (2.11) (−0.52) (−0.49) (−1.35) (−0.11) (2.84) (10.47) (2.69)
Cash 0.250* 0.811*** 0.217 0.779*** 4.473*** 4.767*** −2.448*** −0.373*** 0.083*** 0.035***
(1.75) (5.03) (1.52) (4.84) (15.07) (11.82) (−19.13) (−3.24) (20.59) (10.77)
Fixed effects
| Year     | Yes Yes | Yes Yes | Yes | Yes | Yes Yes | Yes Yes |
| -------- | ------- | ------- | --- | --- | ------- | ------- |
| Industry | Yes No  | Yes No  | Yes | No  | Yes No  | Yes No  |
| Firm     | No Yes  | No Yes  | No  | Yes | No Yes  | No Yes  |
Observations 38,014 38,014 38,014 38,014 36,994 36,994 38,134 38,134 30,553 30,553
R- squared 0.171 0.606 0.008 0.538 0.062 0.288 0.252 0.820 0.163 0.766
Panel B: Innovation & Performance
∆Intangible Capital ∆Intangible Capital PT ∆Knowledge Capital Characteristics Adj. Return
|     | (1) (2) | (3) | (4) | (5) | (6) (7) | (8) |
| --- | ------- | --- | --- | --- | ------- | --- |
CRearn −0.048 0.327 1.373** 3.067*** −0.080 0.800** −1.650*** −0.843
|     | (−0.13) (0.76) | (2.05) | (4.38) | (−0.18) | (2.22) (−3.20) | (−1.42) |
| --- | -------------- | ------ | ------ | ------- | -------------- | ------- |
CRspec −0.487** 0.061 −1.795*** −0.978*** −0.414 −0.055 −0.967*** −0.451
(−2.11) (0.24) (−4.99) (−2.58) (−1.61) (−0.27) (−3.07) (−1.28)
CRother −0.394** −0.128 −1.173*** −0.975*** −0.461** −0.203 0.780*** 0.876***
(−2.13) (−0.66) (−3.84) (−3.18) (−2.02) (−1.11) (3.11) (3.31)
Size 0.637*** −22.222*** 0.244 −19.553*** 1.272*** 2.185*** 1.581*** −18.603***
(7.43) (−27.73) (1.40) (−12.70) (8.38) (3.26) (10.57) (−19.49)
Age −0.085*** 0.108 −0.366*** 1.778 −0.444*** −1.758* 0.039** 2.514***
(−7.02) (0.16) (−16.38) (0.84) (−20.27) (−1.96) (2.50) (3.77)
Leverage −0.165 −0.118 −0.261 −5.251*** −2.009*** −0.470 −7.024*** 13.790***
(−0.49) (−0.14) (−0.31) (−2.97) (−3.40) (−0.50) (−4.81) (4.93)
Cash 1.181*** 1.296*** 1.834*** 1.624*** 1.000*** 0.623*** 0.029 −0.153
|     | (18.73) (15.63) | (13.91) | (9.71) | (14.61) | (9.28) (0.42) | (−1.46) |
| --- | --------------- | ------- | ------ | ------- | ------------- | ------- |
Fixed effects
| Year     | Yes Yes | Yes | Yes | Yes | Yes Yes | Yes |
| -------- | ------- | --- | --- | --- | ------- | --- |
| Industry | Yes No  | Yes | No  | Yes | No Yes  | No  |
| Firm     | No Yes  | No  | Yes | No  | Yes No  | Yes |

ONUK et al. | 19 of 22
TABLE 9 (Continued)
Panel B: Innovation & Performance
∆Intangible Capital ∆Intangible Capital PT ∆Knowledge Capital Characteristics Adj. Return
(1) (2) (3) (4) (5) (6) (7) (8)
Observations 38,121 38,121 31,417 31,417 19,025 19,025 27,155 27,155
R- squared 0.047 0.282 0.057 0.356 0.147 0.604 0.024 0.227
Note: This table decomposes CompRatio on the RHS into CR , CR , and CR . CR is the logarithm of the ratio of the number of reads by competitors
earn spec other earn
and the number of reads by institutional investors of a firm's SEC forms relating to corporate earnings in a given year. Examples of such forms are 10-K and
10- Q. CR is the same ratio for SEC forms relating to special action. Examples are 8-K and S- 4. CR combines all the other form types: those relating
spec other
to governance, regulatory, capital raising, and miscellaneous issues. See Table 1 for other variable definitions. Fixed effects for year, industry, and firm are
included as indicated. All regressions are estimated over the 2007–2017 period. For ease of reading, Capex and Industry Adj. Capex are multiplied by 10,
∆Intangible Capital is multiplied by 100, Leverage is multiplied by 0.01, and Cash is multiplied by 0.1. t-s tatistics are reported in parentheses, clustered by firm.
Statistical significance is indicated as follows: ***p < .01, **p < .05, *p < .1.
and statistically significant coefficients for most valuation, innovation, and performance variables. With industry and
year fixed effects, CR generates negative and statistically significant results for all investment, valuation, and innova- other
tion variables.
6 | CONCLUSION
From the perspective of regulators, corporate disclosures are desirable for informing investors about a given company.
This paper shows a side effect of disclosures that takes place via competing firms. We construct a novel measure that
captures the relative extent of competitor access to a firm's EDGAR filings compared with institutional investor access.
We demonstrate that for firms with higher product market fluidity, R&D expenses, and lower institutional ownership,
relative competitor access to EDGAR filings is higher. We then show that extensive competitor access has negative effects
for the disclosing firm's investment, innovation, sales, valuation, and performance. This phenomenon takes place since
when the competitors have access to these disclosures, they can imitate the disclosing firm in these dimensions, thereby
hurting the firm's competitive position. We address endogeneity issues by conducting instrumental variables tests where
the instrument captures distracting events for competitor firms. In further cross- sectional tests, we show the effect of
competitor access is more harmful for the disclosing firm especially when the firm is smaller or has higher product simi-
larity. Finally, we find that in more competitive industries rivals value earnings and special actions related news more
than other types of news. Overall, we show corporate disclosures have negative externalities for disclosing firms.
Our findings also have potential implications for disclosure policy. Mandatory disclosure requirements such as those
implemented through the SEC's EDGAR system are designed primarily to improve information availability for investors.
However, our results suggest that the same disclosures may generate negative externalities by facilitating information
acquisition by competitors. One potential approach to mitigating these costs would be to allow limited flexibility in
the timing or level of detail of certain disclosures that contain highly strategic information. For example, regulators
could consider modest reporting delays or partial redaction for selected categories of filings, particularly special-a ction
disclosures such as certain types of Form 8- K announcements, where competitive spillovers may be most pronounced.
Similarly, regulators might explore whether younger firms or firms with substantial R&D investments should be granted
greater flexibility in the presentation or timing of disclosures, as these firms may face higher proprietary costs from
revealing strategic information. Another possibility is encouraging the use of more aggregated disclosures in certain
contexts, which could preserve the informational value of filings for investors while limiting the ability of competitors to
infer detailed operational strategies.
These potential policy adjustments involve clear tradeoffs. Greater disclosure flexibility could reduce proprietary costs
and protect firms' incentives to invest in innovation and strategic initiatives. At the same time, delaying or redacting
disclosures may reduce transparency for investors and potentially weaken market discipline. A balanced approach may
therefore involve targeted adjustments focused on disclosure categories where competitive spillovers are most likely to
arise, rather than broad reductions in transparency. For example, temporary delays or selective aggregation for highly
strategic announcements could preserve most of the informational benefits for investors while limiting the speed at
which competitors can respond to new information.
18735924,
2026,
2,
Downloaded
from
https://onlinelibrary.wiley.com/doi/10.1002/rfe.70047
by
Xiamen
University,
Wiley
Online
Library
on
[05/07/2026].
See
the
Terms
and
Conditions
(https://onlinelibrary.wiley.com/terms-and-conditions)
on
Wiley
Online
Library
for
rules
of
use;
OA
articles
are
governed
by
the
applicable
Creative
Commons
License

20 of 22 | ONUK et al.
Our results also suggest several directions for future research. First, further work could attempt to develop stron-
ger causal identification strategies to isolate the effects of competitor information acquisition. Natural experiments
involving regulatory changes to disclosure rules or staggered adoption of reporting requirements could provide useful
settings for examining how disclosure access affects competitive behavior. Second, future studies could explore alter-
native instrumental variables or shocks that shift firms' exposure to competitor monitoring, such as product market
disruptions, industry- specific information shocks, or changes in the accessibility of disclosure platforms. Third, ad-
ditional research could examine how the format and channel of disclosure influence competitive spillovers. For ex-
ample, disclosures disseminated through structured machine- readable formats or easily searchable platforms may be
more readily processed by automated systems or algorithmic readers. Understanding how disclosure design interacts
with technological changes in information processing may therefore be an important avenue for future work. More
broadly, exploring how firms strategically adapt their disclosure policies when facing heightened competitor moni-
toring could further illuminate the tradeoffs between transparency and proprietary costs in modern capital markets.
ACKNOWLEDGMENTS
We are grateful to Alan Kwan and Gaurav Kankanhalli for their great support at every stage of the research process. We
are especially indebted to Alan Kwan for his valuable help and guidance. All remaining errors are our own.
DATA AVAILABILITY STATEMENT
The data that support the findings of this study are available on request from the corresponding author. The data are not
publicly available due to privacy or ethical restrictions.
Endnotes
1 Typically, larger and more mature firms will register DNS records. Prior research using the EDGAR log (e.g., Iliev et al., 2021) has concluded this
tends toward larger firms, which might have multiple IP addresses, the resources to purchase static IP addresses, and thus greater incentive or
ability to register ownership over the IP. This suggests we have a slight bias against smaller firms and investors.
2 Relatedly, recent work shows that firms adjust their disclosures when they expect machine readers or algorithmic processing of filings (Cao
et al., 2023).
3 Notice that public firm disclosures can be accessed via other means such as the filing firm's own website. However, since most firms
track who accesses their filings on their website (Hodge & Pronk, 2006), most investors and competitors have an incentive to choose the
EDGAR facility.
4 In a robustness specification, in addition to the filtering above, we use keywords to filter out ISP or cloud service providers among the top
500 reading organizations. The keywords we use are: internet, isp, network, telecom, communication, broadband, cable, cloud, data center.
5 For example, Apple's disclosures were read 137,419 (13,347) times by competitors (institutional investors) in 2010. CompRatio for Apple in 2010
would be log((137,419 + 1)/(13,347 + 1)) = 2.33.
6 The data includes amended forms such as 10-K /A for an amended 10-K . We aggregate reads over original and amended forms for a form type in a
given firm- year.
7 Table A1 does a robustness analysis on bots where in addition to Amazon, Google, and Microsoft as well as manually identified ISP or cloud service
providers in the top 100 readers, keyword-i dentified ISP or cloud providers in the top 500 readers are also identified as bots. Results are very similar.
In Table A1 and later in IV and cross- sectional analysis tables, we display a subset of the original outcome variables to make the presentation of
results more manageable. The full set of results is available from authors upon request.
8 These magnitudes are calculated by the marginal effect of CompRatio on Capex. The 5th percentile of Size is 0.532 and the 95th percentile is 10.027.
The marginal effect of CompRatio at the 5th percentile of Size is −2.862 (−2.996 + 0.252 * 0.532). The marginal effect of CompRatio at the 95th
percentile of Size is −0.469 (−2.996 + 0.252 * 10.027). The standard deviation of CompRatio is 1.453; thus, a one- standard- deviation increase in
CompRatio reduces Capex by −4.158 (−0.681) when Size is at its 5th (95th) percentile. This corresponds to a decline of 74.57% (12.21%) relative to
the mean of Capex.
REFERENCES
Akdogu, E., & MacKay, P. (2008). Investment and competition. Journal of Financial and Quantitative Analysis, 43(2), 299–330. https:// doi. org/
10. 1017/ S0022 10900 0003537
Arrow, K. J. (1962). Economic welfare and the allocation of resources for invention. In R. R. Nelson (Ed.), The rate and direction of inventive
activity: Economic and social factors (pp. 609–626). Princeton University Press. https:// doi. org/ 10. 1515/ 97814 00879 762- 024
Bernard, D., Blackburne, T., & Thornock, J. (2020). Information flows among rivals and corporate investment. Journal of Financial Economics,
136(3), 760–779. https:// doi. org/ 10. 1016/j. jfine co. 2019. 11. 008
18735924,
2026,
2,
Downloaded
from
https://onlinelibrary.wiley.com/doi/10.1002/rfe.70047
by
Xiamen
University,
Wiley
Online
Library
on
[05/07/2026].
See
the
Terms
and
Conditions
(https://onlinelibrary.wiley.com/terms-and-conditions)
on
Wiley
Online
Library
for
rules
of
use;
OA
articles
are
governed
by
the
applicable
Creative
Commons
License

ONUK et al. | 21 of 22
Bhattacharya, S., & Ritter, J. R. (1983). Innovation and communication: Signalling with partial disclosure. The Review of Economic Studies,
50(2), 331–346. https:// doi. org/ 10. 2307/ 2297419
Cao, S., Jiang, W., Yang, B., & Zhang, A. L. (2023). How to talk when a machine is listening: Corporate disclosure in the age of AI. The Review
of Financial Studies, 36(9), 3603–3642. https:// doi. org/ 10. 1093/ rfs/ hhad021
Chen, H., Cohen, L., Gurun, U., Lou, D., & Malloy, C. (2020). IQ from IP: Simplifying search in portfolio choice. Journal of Financial Economics,
138(1), 118–137. https:// doi. org/ 10. 1016/j. jfine co. 2020. 04. 014
Chung, C. Y., Fard, A., & Sul, H. K. (2024). The effect of corporate annual report quality on the relationship between institutional blockholder
monitoring and firm's information environment. International Review of Finance, 24(1), 139–153. https:// doi. org/ 10. 1111/ irfi. 12430
Crane, A., Crotty, K., & Umar, T. (2022). Hedge funds and public information acquisition. Management Science, 69(6), 4466. https:// doi. org/
10. 1287/ mnsc. 2022. 4466
Dambra, M., Mihov, A., & Sanz, L. (2024). Unintended real effects of EDGAR: Evidence from corporate innovation. The Accounting Review,
99(6), 75–99. https:// doi. org/ 10. 2308/ TAR- 2023- 0310
Daniel, K., Grinblatt, M., Titman, S., & Wermers, R. (1997). Measuring mutual fund performance with characteristic- based benchmarks. The
Journal of Finance, 52(3), 1035–1058. https:// doi. org/ 10. 1111/j. 1540- 6261. 1997. tb027 24. x
Dixit, A. (1980). The role of investment in entry- deterrence. The Economic Journal, 90(357), 95–106. https:// doi. org/ 10. 2307/ 2231658
Ellis, J. A., Fee, C. E., & Thomas, S. E. (2012). Proprietary costs and the disclosure of information about customers. Journal of Accounting
Research, 50(3), 685–727. https:// doi. org/ 10. 1111/j. 1475- 679X. 2012. 00441. x
Ettredge, M., Guo, F., Lisic, L. L., & Tseng, K. (2018). Technology spillover and corporate technology disclosures. Available at SSRN 2727933.
Fudenberg, D., & Tirole, J. (1984). The fat- cat effect, the puppy- dog ploy, and the lean and hungry look. The American Economic Review, 74(2),
361–366.
He, J., Chen, X., & Chan, K. C. (2022). Know your competitors: Customer identity disclosure by competitors and a firm's production efficiency.
International Review of Finance, 22(4), 777–792. https:// doi. org/ 10. 1111/ irfi. 12373
Hoberg, G., & Phillips, G. (2016). Text-b ased network industries and endogenous product differentiation. Journal of Political Economy, 124(5),
1423–1465. https:// doi. org/ 10. 1086/ 688176
Hoberg, G., Phillips, G., & Prabhala, N. (2014). Product market threats, payouts, and financial flexibility. The Journal of Finance, 69(1), 293–
324. https:// doi. org/ 10. 1111/ jofi. 12050
Hodge, F., & Pronk, M. (2006). The impact of expertise and investment familiarity on investors' use of online financial report information.
Journal of Accounting, Auditing and Finance, 21(3), 267–292. https:// doi. org/ 10. 1177/ 01485 58X06 02100304
Huang, W., Karolyi, A., & Kwan, A. (2020). Paying attention to esg: Evidence from big data analytics. Working Paper.
Iliev, P., Kalodimos, J., & Lowry, M. (2021). Investors' attention to corporate governance. The Review of Financial Studies, 34(12), 1–48. https://
doi. org/ 10. 1093/ rfs/ hhab003
Kankanhalli, G., Kwan, A., & Merkley, K. J. (2024). The paradox of innovation nondisclosure: Evidence from licensing contracts. American
Economic Journal: Applied Economics, 16(4), 220–256. https:// doi. org/ 10. 1257/ app. 20230046
Kempf, E., Manconi, A., & Spalt, O. (2017). Distracted shareholders and corporate actions. Review of Financial Studies, 30(5), 1660–1695.
https:// doi. org/ 10. 1093/ rfs/ hhw082
Kwan, A., & Matthies, B. (2021). Measuring remote knowledge work using big data. Working Paper.
Kwan, A., & Zhu, C. (2020). Does context matter? Evidence from internet research activity by sophisticated investors. Available at SSRN 3501801.
Lai, S., Lin, C., & Ma, X. (2024). RegTech adoption and the cost of capital. Management Science, 70(1), 309–331. https:// doi. org/ 10. 1287/ mnsc.
2022. 4660
Li, O. Z., Lin, Y., Zhang, J., & Zhang, Z. (2025). Peer default and EDGAR searches. Journal of Corporate Finance, 95, 102891. https:// doi. org/
10. 1016/j. jcorp fin. 2025. 102891
Manski, C. F. (1993). Identification of endogenous social effects: The reflection problem. The Review of Economic Studies, 60(3), 531–542.
https:// doi. org/ 10. 2307/ 2298123
Peters, R. H., & Taylor, L. A. (2017). Intangible capital and the investment- q relation. Journal of Financial Economics, 123(2), 251–272. https://
doi. org/ 10. 1016/j. jfine co. 2016. 03. 011
Verrecchia, R. E., & Weber, J. (2006). Redacted disclosure. Journal of Accounting Research, 44(4), 791–814. https:// doi. org/ 10. 1111/j. 1475- 679X.
2006. 00216. x
Xiao, H. (2023). Institutional investors' corporate site visits and corporate investment efficiency. International Review of Finance, 23(2), 359–
392. https:// doi. org/ 10. 1111/ irfi. 12401
How to cite this article: Onuk, C. B., Fodor, A., & Diavatopoulos, D. (2026). Does informing investors tip off
competitors? Evidence from the EDGAR log. Review of Financial Economics, 44, e70047. https://doi.org/10.1002/
rfe.70047
18735924,
2026,
2,
Downloaded
from
https://onlinelibrary.wiley.com/doi/10.1002/rfe.70047
by
Xiamen
University,
Wiley
Online
Library
on
[05/07/2026].
See
the
Terms
and
Conditions
(https://onlinelibrary.wiley.com/terms-and-conditions)
on
Wiley
Online
Library
for
rules
of
use;
OA
articles
are
governed
by
the
applicable
Creative
Commons
License

 18735924, 2026, 2, Downloaded from https://onlinelibrary.wiley.com/doi/10.1002/rfe.70047 by Xiamen University, Wiley Online Library on [05/07/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License
22 of 22  |      ONUK et al.
 fo tsil eht rof txet niam eht eeS .sdrowyek gnisu 005 pot eht ni stob seifissalc ti ,sredaer 001 pot eht gnoma stob gniyfissalc yllaunam ot noitidda ni ,ralucitrap nI .stob rof noitacifissalc evitanretla na sesu elbat sihT :etoN  yb deilpitlum si latipaC elbignatnI∆ ,01 yb deilpitlum si xepaC ,gnidaer fo esae roF .doirep 7102–7002 eht revo detamitse era snoisserger llA .detacidni sa dedulcni era mrif dna ,yrtsudni ,raey rof stceffe dexiF .sdrowyek
***671.81−
| nruteR .jdA scitsiretcarahC |            | )73.91−( |          | ***928.31 |                |        |
| --------------------------- | ---------- | -------- | -------- | --------- | -------------- | ------ |
|                             |            |          | ***795.2 |           | 751.0− )95.1−( |        |
|                             | )04.0(     |          | )59.3(   | )00.5(    |                | 873,72 |
|                             | )01( 641.0 |          |          |           |                | 522.0  |
|                             |            |          |          |           | seY oN         | seY    |
.1. < p* ,50. < p** ,10. < p*** :swollof sa detacidni si ecnacifingis lacitsitatS .mrif yb deretsulc ,sesehtnerap ni detroper era scitsitats -t .1.0 yb deilpitlum si hsaC dna ,10.0 yb deilpitlum si egareveL ,001
***617.6−
***466.1
|     | *416.0− )68.1−( | )35.11( | **830.0 | )17.4−( | 100.0− )20.0−( |              |
| --- | --------------- | ------- | ------- | ------- | -------------- | ------------ |
|     |                 |         | )44.2(  |         |                | 873,72 320.0 |
|     | )9(             |         |         |         | seY seY        | oN           |
***822.12−
***165.0−
|     |         | )06.82−( |                |                | ***233.1 |        |
| --- | ------- | -------- | -------------- | -------------- | -------- | ------ |
|     | )46.2−( |          | 245.0− )28.0−( | 792.0− )53.0−( | )39.71(  | 495,54 |
282.0
| latipaC elbignatnI∆ |           |          |           |                | seY      | seY    |
| ------------------- | --------- | -------- | --------- | -------------- | -------- | ------ |
|                     | )8(       |          |           |                | oN       |        |
|                     | ***899.0− |          | ***601.0− |                |          |        |
|                     | )71.5−(   | ***116.0 | )24.9−(   | 603.0− )39.0−( | ***372.1 |        |
|                     |           | )85.8(   |           |                | )21.22(  | 495,54 |
150.0
|     | )7(       |           |           |     | seY seY | oN  |
| --- | --------- | --------- | --------- | --- | ------- | --- |
|     | ***720.0− | ***113.0− | ***642.0− |     |         |     |
)01.11−(
|     | )66.3−( |     | )45.6−( | **711.0 | ***430.0 )85.11( |        |
| --- | ------- | --- | ------- | ------- | ---------------- | ------ |
|     |         |     |         | )83.2(  |                  | 784,63 |
067.0
|         | )6(       |           |           |          | seY oN   | seY    |
| ------- | --------- | --------- | --------- | -------- | -------- | ------ |
|         | ***190.0− | ***050.0− | ***110.0− |          |          |        |
| Q latoT |           |           | )06.01−(  | ***215.0 | ***480.0 |        |
|         | )07.7−(   | )09.5−(   |           | )68.01(  | )51.32(  | 784,63 |
161.0
|     |     |            |     |     | seY seY   |     |
| --- | --- | ---------- | --- | --- | --------- | --- |
|     | )5( |            |     |     |           | oN  |
|     |     | ***808.23− |     |     | ***204.0− |     |
)80.52−(
|     | )41.1−( |     | ***200.4 | ***325.6 | )81.4−( |        |
| --- | ------- | --- | -------- | -------- | ------- | ------ |
|     | 892.0−  |     | )78.3(   | )12.3(   |         | 316,54 |
618.0
|       | )4(       |           |          |        | seY oN    | seY    |
| ----- | --------- | --------- | -------- | ------ | --------- | ------ |
|       | ***749.2− | ***516.5− |          |        | ***703.2− |        |
|       |           | )45.31−(  |          |        | )67.02−(  |        |
|       | )82.6−(   |           | ***964.0 |        |           |        |
|       |           |           | )76.7(   | )91.0( |           | 316,54 |
| selaS |           |           |          | 404.0  |           | 052.0  |
|       | )3(       |           |          |        | seY seY   | oN     |
.noitacifissalc tob evitanretla :ssentsuboR
***733.42−
|       |                 | )35.51−( |                |                 | ***848.0 |              |
| ----- | --------------- | -------- | -------------- | --------------- | -------- | ------------ |
|       | *177.0− )69.1−( |          | 390.1− )12.1−( | *423.4− )78.1−( |          |              |
|       |                 |          |                |                 | )06.5(   | 864,54 295.0 |
|       | )2(             |          |                |                 | seY oN   | seY          |
|       | ***356.1−       |          | ***124.0−      |                 |          |              |
|       |                 | ***105.1 |                | ***635.3        |          |              |
| xepaC | )72.3−(         |          | )71.9−(        |                 | **592.0  | 864,54       |
|       |                 | )50.5(   |                | )85.2(          | )13.2(   | 651.0        |
|       | )1(             |          |                |                 | seY seY  | oN           |
A XIDNEPPA
snoitavresbO
|  1A ELBAT |           |     |     |     | stceffe dexiF | derauqs -R |
| --------- | --------- | --- | --- | --- | ------------- | ---------- |
|           | oitaRpmoC |     |     |     | yrtsudnI      |            |
egareveL
|     |     |     |     |     | raeY | mriF |
| --- | --- | --- | --- | --- | ---- | ---- |
hsaC
|     |     | eziS | egA |     |     |     |
| --- | --- | ---- | --- | --- | --- | --- |