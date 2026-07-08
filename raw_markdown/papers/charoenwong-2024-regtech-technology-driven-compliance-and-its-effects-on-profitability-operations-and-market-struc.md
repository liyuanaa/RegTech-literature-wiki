JournalofFinancialEconomics154(2024)103792
Contents lists available at ScienceDirect
Journal of Financial Economics
journal homepage: www.elsevier.com/locate/jfec
RegTech: Technology-driven compliance and its effects on profitability,
☆
operations, and market structure
Ben Charoenwonga, Zachary T. Kowaleskib, Alan Kwanc, Andrew G. Sutherlandd,*
aNational University of Singapore Business School, 15 Kent Ridge Dr #07-69, 119245, Singapore
bUniversity of Texas at Austin, 2110 Speedway, Austin, TX 78705, United States
cHKU Business School, K.K. Leung Building 923, University Dr, Lung Fu Shan, Hong Kong
dMIT Sloan School of Business, 100 Main St, E62-683, Cambridge, MA 02142, United States
A R T I C L E I N F O A B S T R A C T
JEL classification: Compliance-driven investments in technology—or “RegTech”—are growing rapidly. To understand the effects on
G23 the financial sector, we study firms’ responses to new internal control requirements. Affected firms make sig-
G30 nificant investments in ERP and hardware. These expenditures then enable complementary investments that are
G38
leveraged for noncompliance purposes, leading to modest savings from avoided customer complaints and
L51
misconduct. IT budgets rise and profits fall, especially at small firms, and acquisition activity and market con-
M42
centration increase. Our results illustrate how regulation can directly and indirectly affect technology adoption,
O31
which in turn affects noncompliance functions and market structure.
Keywords:
RegTech
Fintech
Technology adoption
Financial regulation
Compliance burden
Internal controls
Complementary investments
1. Introduction $130 billion (Juniper, 2022). RegTech investments commonly involve
sweeping improvements in data collection and information systems.
In their compliance efforts, financial institutions (FIs) are increas- While regulators may intend for these improvements to enhance
ingly investing in information technology and hiring technological ex- investor protection, FIs report also using RegTech investments in their
perts, a development that industry participants refer to as “RegTech.” FIs operations management and strategy (Thomson Reuters, 2021). Addi-
spent over $30 billion on RegTech in 2020, and 2025 forecasts exceed tionally, interactions among regulation, big data, and market power are
☆ Philipp Schnabl was the editor for this article. We thank participants at the Asia-Pacific Online Corporate Finance Workshop, Columbia Business School, Duke
University, the 2022 FARS Midyear Meetings, the Georgia State University–Review of Financial Studies FinTech Conference, the Harvard Business School Infor-
mation, Markets and Organizations Conference, HKUST, the 2022 MFA Conference, MIT, Nanyang Technological University, National University of Singapore, Ohio
State University, the 6th Shanghai Financial Forefront Symposium, University of Cincinnati, University of Hong Kong, University of Mannheim, University of Notre
Dame, University of Texas at Austin, Villanova University, and Matthias Breuer, Michael Cusumano, Steve Dimmock, Maryam Farboodi, Kathleen Hanley, Zhiguo He,
Jonas Heese (discussant), Anya Kleymenova (discussant), Claire Yurong Hong (discussant), Kai Li, Will Shuo Liu, Tse-Chun Lin, Yang Liu, Deborah Lucas, Gregor
Matvos, Philipp Schnabl, Nemit Shroff, Willem van Vliet (discussant), Siddarth Vij (discussant), Ekaterina Volkova (discussant), Scott Yonker, Michal Zator
(discussant), Miao Ben Zhang (discussant), and Luigi Zingales for helpful comments. We also thank Nikita Kapshuk and Madhur Sarda at DASH Regulatory Tech-
nologies, Clemens Krause at Multitude SE, and Greg LaRoche at LaRoche Research Partners for helpful discussions about technology at financial institutions. This
paper was previously circulated under the title “RegTech.” Ben Charoenwong, ben.charoenwong@nus.edu.sg, National University of Singapore Business School, 15
Kent Ridge Dr #07–69, Singapore 119,245; Zachary T. Kowaleski, zkowaleski@utexas.edu, 2110 Speedway, Austin, TX 78,705; Alan Kwan, apkwan@hku.hk, K.K.
Leung Building 923, University Dr, Lung Fu Shan, Hong Kong; Andrew G. Sutherland, ags1@mit.edu, 100 Main St, E62–683, Cambridge, MA 02,142.
* Corresponding author.
E-mail address: ags1@mit.edu (A.G. Sutherland).
https://doi.org/10.1016/j.jfineco.2024.103792
Received 17 September 2022; Received in revised form 14 January 2024; Accepted 16 January 2024
Availableonline13February2024
0304-405X/©2024TheAuthors.PublishedbyElsevierB.V.ThisisanopenaccessarticleundertheCCBY-NC-NDlicense(http://creativecommons.org/licenses/by-
nc-nd/4.0/).

B. Charoenwong et al. J o u r n a l o f F i n a n c i a l E c o n o m i c s 154(2024)103792
attracting attention from researchers and policymakers concerned with 2019).
compliance burdens, financial sector concentration, and financial ser- Our first analyses describe the nature and extent of compliance-
vice quality (Philippon, 2016). driven expenditures in the eight years around the amendment using
Despite growing interest in financial technology, we lack evidence on tests with BD and location-by-year fixed effects and an extensive set of
firms’ RegTech investments and their effect on operations and market size and business model controls. We show that, after the amendment,
structure. Few settings permit researchers to observe technological in- carrying BDs were 16 % more likely to add ERP software for the first
vestments at individual firms. When data are available, studying tech- time—notable because implementing an ERP system consumes signifi-
nology adoption is inherently difficult: adoption decisions are typically cant time and resources. Carrying BDs also employed 19 % more servers
endogenous, and in cases where adoption is driven by regulation, one and increased technology-based compliance jobs by over 10 %.
must be able to observe both affected and unaffected firms. In the years following these investments, IT budgets grew by 24 %
In this paper, we use new internal control requirements for a subset and profits declined by 14 %.1 However, these effects are not uniform
of U.S. broker-dealers (BDs) as a setting that allows us to observe firms’ across BDs. Profits decline most among those with less sophisticated
RegTech investment response. After first describing the nature and technology in the pre-amendment period, and smaller BDs worst posi-
extent of compliance investments, we turn to our main focus: investi- tioned to absorb the fixed costs associated with major technological
gating the broader consequences for the financial sector by examining investments.
changes in affected firms’ profitability, noncompliance investments, and Building on these initial analyses, we investigate the broader con-
operations, as well as the structure of the market. To do so, we assemble sequences of RegTech, beginning with complementary investment. This
a novel dataset covering multiple aspects of technological investment analysis is motivated by theoretical research highlighting the non-
and operations at both affected and unaffected BDs. We track software rivalrous nature of data and information systems: multiple corporate
and hardware investments using the Aberdeen Computer Intelligence functions can simultaneously use them without detracting from their
Database, website technology adoption using BuiltWith, and compliance role (Jones and Tonetti, 2020). Because of this nonrivalrous
technology-related labor demand using Revelio. For operations, we property, RegTech investments that improve a firm’s internal informa-
examine customer complaints and misconduct involving individual tion environment can increase the return on complementary assets
employees, publicly reported on the BrokerCheck website. BDs with (Teece, 1986; Brynjolfsson and Hitt, 2000; Hughes and Morton, 2006).
available data account for the majority of the assets and employment in For example, by enhancing the monitoring environment, communica-
the industry and include both publicly and privately held FIs. tion management tools can help BDs improve customer service and
Our findings are as follows. We begin by showing that BDs affected reduce the scope for complaints and misconduct. However, adopting
by the new requirements made significant investments in enterprise these tools requires first having adequate information system quality.
resource planning (ERP) software and servers that directly aid compli- From this perspective, RegTech investments can render the necessary
ance. IT budgets rose and profits fell, particularly at small BDs. These expenditures on these input factors sunk, and gains from complementary
initial results provide context for investigating broader financial sector investments can partially offset the RegTech investment cost.
consequences. First, we show that compliance investments can indi- Consistent with this hypothesis, we find that carrying BDs were more
rectly affect technology adoption. Intuitively, by compelling informa- likely to implement communication management programs following
tion systems investments that can be leveraged for noncompliance the amendment. We also observe significant adoption of CRM and pre-
purposes, regulation enables the adoption of communications and mium website technologies commonly linked to internal analytics tools
customer relationship management (CRM) tools that require high- and data infrastructure.2
quality information systems. Second, as a result of these technological To understand the operational effects of these technological in-
investments and the ensuing information environment improvement, vestments, we then examine customer complaints and employee
affected BDs saw fewer customer complaints and less employee misconduct after the amendment. Common incidents relate to unsuit-
misconduct. Finally, with cost structure changes and the scalable ben- able investment recommendations, excessive trading, and commis-
efits of improved data, we find acquisition activity and market con- sions—grievances unrelated to the amendment itself but conceivably
centration increased. reduced by monitoring via the BD’s internal information processes. At
The regulatory changes we study followed the discovery of large carrying BDs, the complaint and misconduct incident likelihood
Ponzi schemes in the late 2000s, when the SEC sought to improve declined by four percentage points. We find no evidence that these ef-
safeguards for BD custody of customer securities and funds. Accordingly, fects were driven by business model differences or other regulation
the 2014 amendments to Securities Exchange Act Rule 17a-5 (hence- including Dodd-Frank.3 We also find little indication that regulator or
forth Rule 17a-5 or “the amendment”) require certain BDs to report on auditor attention explain the decline, although we acknowledge that
their internal controls over compliance with rules concerning capitali- measuring attention is difficult.
zation and separation of customer and firm assets. Specifically, BDs must Instrumental variable tests point to the complaint and misconduct
maintain controls for and documentation demonstrating moment-to- declines happening through the technological investments studied in
moment compliance with requirements to hold adequate net capital and our earlier analyses. In additional tests examining the onset of COVID-19
segregate customer assets. Requirements of this sort are common in the as a natural experiment, we further establish a role for technology in
financial sector, and the recent FTX failure has drawn additional improving customer service. COVID-19 forced most BD employees to
attention to their design. While the amendment mandates internal work remotely, and we find BDs with superior technology beforehand
control attestation only for carrying BDs—those that maintain custody were better positioned to avoid customer complaints amid the signifi-
of customer assets—all BDs must publicly disclose financial information, cant market turmoil.
employee records, and complaint and misconduct details, providing a
control group for our analyses.
Before the amendment, many carrying BDs used “systems and tech-
nology that have been built in-house many years ago… and as a result, 1 See also Labro and Stice-Lawrence (2020), who find evidence that
regulation-driven accounting system updates impose significant costs on U.S.
have found it difficult to provide report logic details and report pa-
hospitals.
rameters to their auditors for testing” (Deloitte, 2015). After the 2 As examples, ThreatMetrix provides real-time fraud detection and trans-
amendment, carrying BDs began to “invest in shoring up technology or
action security, Pardot automates marketing and sales engagement, and
data architecture to alleviate data-related concerns, including rational- goMoxie allows live chat between the customer and BD.
izing data sources and centralizing data into a single data source. [thus 3 More generally, we note that back-office differences in carrying and non-
establishing] increased accuracy and completeness of source data” (EY, carrying BDs have little to do with the customer complaints we study.
2

B. Charoenwong et al. J o u r n a l o f F i n a n c i a l E c o n o m i c s 154(2024)103792
Despite potentially benefitting from complaint declines, the damages billion in revenue and $90 billion in income.
BDs avoided are modest, and for the smallest BDs, represent under one- A key characteristic distinguishing BDs is whether they maintain
tenth of their IT budget increase that followed the amendment. This custody of (or “carry”) customer assets. Carrying BDs face tighter
evidence raises questions about the market structure consequences of regulation because their direct control over customer assets creates
RegTech, which we explore in our final tests. opportunities for misappropriation and loss. To avoid this regulation, a
RegTech can affect market concentration through the relative noncarrying BD (or an “introducing” BD) must promptly transmit any
burden of compliance costs and the differential benefits of additional customer assets it receives to another BD. Though carrying and non-
data. SEC comment letters discuss how the amendment’s compliance carrying BDs both have customer-facing representatives, only carrying
costs have a sizable fixed component and how larger BDs can more easily BDs have the back-office custodial function that is affected by the reg-
bear them (SEC, 2013). In terms of benefits, large FIs use more hard ulatory change we study.4 Economies of scale and having compliance
information in their operations (Stein, 2002). We find the amendment expertise are amenable to being a carrying BD: carrying BDs tend to be
significantly increased market concentration among carrying BDs, and large, and switching between carrying and noncarrying status is
we link this to heightened acquisition activity and labor flows. The so- exceedingly rare. Roughly 5 % of BDs are carrying BDs.
cial welfare effects of RegTech and concentration are complex (Carlton, Carrying and noncarrying BDs offer similar fee schedules to cus-
2007; Covarrubias et al., 2020), and studying them is beyond the scope tomers, typically based on the customer’s portfolio size and trading
of our paper. Nevertheless, our evidence illustrates how regulation that frequency. Most customers are likely unaware of the distinction—it is
compels technology-driven compliance can affect market structure. difficult to find references to the BD’s carrying status on their website or
We make three contributions. By offering the first empirical analysis advertisements, for example. Instead, the websites typically promote the
of RegTech, we add to the growing literature on technology adoption at quality of advice provided, relationship building, and information about
FIs (D’Acunto et al., 2019; Crouzet et al., 2023; He et al., 2021; Higgins, products and locations.
2022; Kwan et al., 2021; Liberti et al., 2022; Pierri and Timmer, 2022) as
well as the broader FinTech literature (Buchak et al., 2018; Fuster et al., 2.2. Rule 17a-5 amendments and the regulatory environment
2019; Begenau et al., 2018). FIs increasingly rely on technology to
demonstrate compliance with reporting, capital, consumer protection, BD reporting is regulated under Rule 17a-5 of the 1934 Securities
and risk management regulations (Deloitte, 2021). We illustrate how Exchange Act. Each year, BDs must furnish audited reports containing
regulation can both directly and indirectly affect technology adoption. financial statements and accompanying regulatory schedules and re-
The direct effect manifests as significant improvements in data collec- ports. In 2014, the SEC amended Rule 17a-5 to increase focus on the
tion and information systems made for compliance purposes. The indi- regulatory schedules and reports. The amendments were made
rect effect stems from these improvements rendering sunk the data following the failure of the carrying BD MF Global, which exposed
infrastructure and information quality required to adopt complementary customer asset custody and segregation issues that are difficult for un-
software and CRM tools in noncompliance functions. sophisticated investors to monitor.
Second, we add to the literature on complaints and misconduct at The amendment’s Financial Responsibility Rules seek to manage the
BDs (Dimmock and Gerken, 2012; Charoenwong et al., 2019; Egan et al., risk of customer losses from unexpected BD failures in several ways.
2019, 2022; Kowaleski et al., 2020). Complaints are relevant to trust and First, BDs must maintain a minimum level of safe and liquid assets to
participation in the financial system (Guiso et al., 2008; Giannetti and cover firm obligations.5 Second, BDs must segregate customer from firm
Wang, 2016; Gurun et al., 2018), have resulted in billions of dollars of assets. Third, BDs must perform a periodic security count to affirm
settlements over the past decade, and are a major focus of BDs’ risk company records and send account statements to customers. Addition-
management. One challenge in monitoring complaints is that the advi- ally, the amendments newly require managers at carrying BDs to state
sory business is relationship-based (Dimmock et al., 2021; Gurun et al., that they have established and maintained internal controls that provide
2021), and individual employees have discretion in advising clients. We reasonable assurance that noncompliance with the Financial Re-
document a role for technology in improving financial service quality by sponsibility Rules will be prevented or detected on a timely basis.
enhancing employee monitoring. (See also Bachas et al., 2018; Heese Separate from Rule 17a-5, BDs also face oversight from the Financial
and Pacelli, 2022.) The associated savings we find, however, appear far Industry Regulatory Authority (FINRA), a self-regulatory enforcement
smaller than the total technology implementation costs, indicating that agency tasked with protecting investors. FINRA develops and enforces
investment complementarities are important to facilitating adoption. rules, conducts onsite exams, oversees firm and employee licensing, and
Finally, we add to research exploring direct and indirect benefits maintains a website, “BrokerCheck,” with profiles for every registered
from improving internal controls and the information environment in employee. The website includes each employee’s licenses, registration
response to regulation (e.g., Feng et al., 2009; Ellul and Yeramilli, 2013; status, employer (current and past), and detailed records of customer
Baxter et al., 2013; Feng et al., 2015; Gallemore and Labro, 2015; Shroff, complaints, civil proceedings, and regulatory sanctions.
2017; Miller et al., 2022; Schoenfeld, 2022). One implication of our Complaints can be reported by customers, regulators, or the BD. The
findings is that technological advances creating new opportunities for most common incidents involve unsuitable investment recommenda-
data collection and monitoring will strengthen the linkages across tions (21 % of incidents), misrepresentation (18 %), unauthorized
compliance and noncompliance functions that depend upon customer
and employee data.
4 Maintaining custody and clearing trades allows a BD to keep more of the
2. Broker-dealers and the rule 17a-5 amendments fees charged to their customer rather than outsourcing custodial requirements
and sharing fees with another BD. The largest carrying (noncarrying) BDs have
2.1. Broker-dealers over 10,000 employees, and include American Enterprise Investment Services
Inc, Charles Schwab & Co., and Wells Fargo Clearing Services (PFS Investments
Inc., Susquehanna Securities, and Wealth Enhancement Brokerage Services
BDs trade securities for themselves and their customers. Their cus-
LLC). The smallest carrying (noncarrying) BDs have just a handful of em-
tomers include individual households and institutions that invest in
ployees, and include Koonce Securities LLC and Marsco Investment Corporation
debt, equities, mortgage-backed securities, mutual funds, options, var-
(Cooper Malone McClain, Inc. and Diamant Investment Corporation).
iable life insurance, and other securities. According to FINRA’s industry 5 This requires BDs to document the investment haircuts and operational
snapshot (FINRA, 2022), as of 2021, there were over 610,000 registered charges that reduce net assets when computing Net Capital, the aggregate
employees, with 182 (12) at the average (median) BD. There are 3394 indebtedness that raises the minimum required Net Capital, and the reliability
registered BDs with nearly 150,000 branches, generating over $390 of systems that produce the information.
3

B. Charoenwong et al. J o u r n a l o f F i n a n c i a l E c o n o m i c s 154(2024)103792
activity (15 %), omission of key facts (12 %), commission-related issues 3. Empirical methodology
(9 %), and investment fraud (8 %) (Egan et al., 2019); these categories
are not mutually exclusive. This means the complaints we study relate to 3.1. Data and measures
employee-customer interactions and not firm issues of custody, capi-
talization, and regulatory reporting affected by the amendments. We construct our sample from the intersection of several datasets.
Indeed, under the Securities Exchange Act, financial statement auditors BD-level registration data (Form BD) come from FINRA, and BD
are neither tasked with nor liable for oversight of customer complaints customer complaints and employee data come from BrokerCheck. We
unrelated to financial reporting, at BDs or other businesses like restau- obtain our baseline BD-year panel using the Audit Analytics Broker-
rants or retailers.6 Dealer module, which assembles all annual Rule 17a-5 reports filed
with the SEC. Into this dataset, we merge the BrokerCheck complaint
2.3. Technological investment and employee data. The sample for our complaint analysis, after ac-
counting for all controls and sample filters, includes 3086 unique BDs
2.3.1. RegTech and 17,810 BD-year observations between 2010 and 2017. Our tech-
BDs made significant expenditures to comply with the amendment, nology adoption analysis samples contain fewer observations, depend-
including ERP implementations and hardware investments (EY, 2019; ing on data coverage in Aberdeen, BuiltWith, and Revelio. Appendix A.1
Palaparthi and Sarda, 2020). ERP implementations in particular are describes the merging procedures, sample restrictions, and data
known to be among the most costly and difficult IT projects that FIs coverage for each sample. As Fig. A.1 illustrates, coverage is better for
undertake. Industry publications and consulting guides suggest a typical the larger BDs. Thus, although these datasets cover just over half of
ERP adoption spans approximately a year. Delays and cost overruns are sample BDs, in terms of total assets or headcount our tests cover a large
quite common: “As fundamental as they are, three-fourths of ERP majority of the market, aiding the generalizability of our findings.
transformation projects fail to stay on schedule or within budget, and We identify carrying BDs using financial and registration data re-
two-thirds have a negative return on investment” (McKinsey, 2019). ported in 2015. We first ensure that the BD reports a required minimum
Similarly, respondents to a recent FI survey report that RegTech level of Net Capital of at least $250,000.7 Because other circumstances
implementations involve significant budget needs and efforts to upgrade may require noncarrying BDs to maintain net capital exceeding this
employee skillsets (Thomson Reuters, 2021). Overall, despite producing amount, we then review data filed under Form BD to identify BDs that
some side benefits associated with the improved information environ- report clearing trades for other BDs as well as those that report intro-
ment, the RegTech implementations following the amendment involved ducing arrangements.8 We use this information to distinguish between
significant costs, and we expect most FIs view them as mandatory rather carrying and noncarrying BDs, and validate our approach using public
than voluntary. and administrative sources.
In addition, during implementation, the systems are not fully func- Table 1, Panel A reports summary statistics for all BDs in our sam-
tional. Accordingly, because the amendment passed in 2013 and took ple.9 The mean (median) BD has approximately $1.26 billion
effect for carrying BDs with fiscal years ending on or after June 1, 2014 ($668,000) of assets and $648 million ($293,000) of net capital.10
(most BDs have December 31 fiscal year ends), we expect investments to Carrying BDs comprise 5.4 % of our sample, and 47.4 % of our obser-
begin in 2013 or 2014 and any complaint decline to appear a year later. vations are from the Post period. The mean (median) BD has 211 (11)
adviser and representative employees, with an average tenure of 6.2
2.3.2. Complementary investment years. On average, 29.4 % of employees are dually registered as in-
One way for FIs to offset, albeit incompletely, the burdensome vestment advisers, and 4.5 % of employees have a complaint on their
compliance investments is through complementary software and web- record. Appendix A.2 reports separate figures for carrying and non-
site investment. Adopting an ERP system opens up the possibility of carrying BDs; the largest raw differences relate to size. Later, we
adding other communication and marketing tools that leverage the describe how our matching analyses and robustness tests account for
improved information environment. For example, we would not expect such differences. The probability of a BD receiving any complaints in a
BDs to adopt ERP solely for the purposes of adding these tools, but the year is 9.9 %, while the probability of a customer-reported misconduct
amendment effectively renders the ERP cost sunk. For BDs, there are incident is 7.5 %.
several technological applications that monitor employees’ interactions
with customers and identify problematic behavior that results in costly
complaints or misconduct. As one example, a recent FINRA white paper
(FINRA, 2018) explains:
Some [software] tools that seek to employ a more predictive risk-
based surveillance model also focus on linking data streams previously 7 SEA Rule 15c3-1(a)(2) requires BDs that carry customer or BD accounts to
maintain net capital of not less than $250,000.
viewed largely in isolation. For instance, the relationship between
8 For each BD that reports minimum required Net Capital of $250,000 in
certain structured data (such as trade orders and cancels, market data,
2015, we check the following. If a BD reports that it “Clears for other BDs,” we
and customer portfolio) and unstructured data (such as emails, voice
code Treated as one. If not, we only code Treated as one when the BD reports
recordings, social media profiles and others [sic] communications) have
that it does not engage in any of the following introducing arrangements: 1)
historically been difficult to link together. However, [software] tools are refers or introduces customers to any other broker or dealer; 2) has an
being developed that would help to integrate these disparate data forms arrangement with any other person, firm, or organization under which any
and then identify and track related anomalies that merit attention (p. 4). books or records of applicant are kept or maintained by such other person, firm
or organization; 3) has an arrangement with any other person, firm, or orga-
nization under which accounts, funds, or securities of the applicant are held or
maintained by such other person, firm, or organization; or 4) has an arrange-
ment with any other person, firm, or organization under which accounts, funds,
or securities of customers of the applicant are held or maintained by such other
person, firm or organization.
9 These full sample statistics may differ from those reported in our regression
tables as the samples may differ due to merging, singletons, control variable
6 To confirm this, we reviewed LexisNexis for litigation against BD auditors. availability, and winsorization.
We found only two cases over the past 43 years involving the type of complaints 10 Assets refers to the BD’s own assets and not Assets under Management,
we study. which are not publicly available.
4

B. Charoenwong et al.                                                                                                                                                                            J o  u  r n  a  l  o f   F i n  a  n  c i a  l  E  c o  n  o m   i c s  154(2024)103792
Table 1
Summary statistics.
Panel A: BD Characteristics
| Variable  |     |     | Mean  | SD  | P25  |     | Median  | P75  |
| --------- | --- | --- | ----- | --- | ---- | --- | ------- | ---- |
BD Characteristics:
| Total Assets ($000 s)  |     |     | 1261,841  | 16,879,300  | 143  |     | 668  | 4883  |
| ---------------------- | --- | --- | --------- | ----------- | ---- | --- | ---- | ----- |
Total Net Capital ($000 s)  647,952  87,408,383  61  293  1905
| Treated                  |     |     | 0.054  | 0.227  | 0      |     | 0      | 0      |
| ------------------------ | --- | --- | ------ | ------ | ------ | --- | ------ | ------ |
| Post                     |     |     | 0.474  | 0.499  | 0      |     | 0      | 1      |
| Lag Num. Employees       |     |     | 211    | 1709   | 5      |     | 11     | 37     |
| Lag Avg. Tenure (years)  |     |     | 6.219  | 5.311  | 2.600  |     | 4.800  | 8.027  |
Lag Fraction of Dual-Registered Employees  0.294  0.309  0.000  0.200  0.523
Fraction of Employees with Complaint History  0.045  0.101  0.000  0.000  0.041
Complaint Measures:
| 1(Complaints >0)                   |     |     | 0.099  | 0.299  | 0   |     | 0   | 0   |
| ---------------------------------- | --- | --- | ------ | ------ | --- | --- | --- | --- |
| 1(Customer-reported Misconduct>0)  |     |     | 0.075  | 0.264  | 0   |     | 0   | 0   |
Financial Measures:
(cid:0)
| Profitability  |     |     | 41.396  | 217.685  |     | 13.557  | 5.454  | 38.39  |
| -------------- | --- | --- | ------- | -------- | --- | ------- | ------ | ------ |
Panel B: RegTech Investments
Aberdeen Software:
| Adopts ERP (%)           |     |     | 12.689  | 33.292  | 0    |     | 0    | 0    |
| ------------------------ | --- | --- | ------- | ------- | ---- | --- | ---- | ---- |
| Adds Additional ERP (%)  |     |     | 87.900  | 32.623  | 100  |     | 100  | 100  |
Aberdeen Hardware:
| Servers             |     |     | 470     | 2723     | 2    |     | 6    | 45    |
| ------------------- | --- | --- | ------- | -------- | ---- | --- | ---- | ----- |
| IT Budget ($000 s)  |     |     | 49,921  | 311,872  | 110  |     | 447  | 3990  |
Revelio:
| RegTech Jobs             |     |     | 0.098  | 0.130  | 0.000  |     | 0.062  | 0.136  |
| ------------------------ | --- | --- | ------ | ------ | ------ | --- | ------ | ------ |
| Tech-based RegTech Jobs  |     |     | 0.051  | 0.096  | 0.000  |     | 0.012  | 0.061  |
| Compliance Jobs          |     |     | 0.047  | 0.084  | 0.000  |     | 0.025  | 0.062  |
This table presents summary statistics for BD characteristics in Panel A and RegTech investment variables in Panel B. All observations are at the BD-year level. The BD
characteristics sample has 26,721 BD-year observations from 4660 unique BDs. The profitability sample has 19,845 BD-year observations from 3990 unique BDs. The
Aberdeen Software sample has 7694 BD-year observations from 2524 unique BDs. The Aberdeen Hardware sample has 18,313 BD-year observations from 3227 unique
BDs. The Revelio sample has 13,805 BD-year observations from 2215 unique BDs. Subsequent tables provide the mean and standard deviation of dependent variables
for the particular regression sample.
3.2. Research design  FINRA district-by-year fixed effects that account for local economic
conditions as well as time-location level enforcement variation.13 The
Our empirical analyses use the following specification:  BD firm and FINRA district-by-year fixed effects absorb the Treated and
|         |                  |       |      | P o s t  m ai n |  e f f e c ts ,  r e s p e c | t iv e ly .   O u r   c o n | t ro l  v a r i a b | l e s  X i, (cid:0) c o n s is t  o f  t h e   |
| ------- | ---------------- | ----- | ---- | --------------- | ---------------------------- | --------------------------- | ------------------- | ---------------------------------------------- |
| y =α +α | +β×Post ×Treated | +Γ′×X | +ε , |                 |                              |                             |                     | t 1                                            |
i,t i f(i,t),t t i i,t(cid:0)1 i,t (1)   p r e v i ou s  fi s c a l  p e r i o d ’ s  e n d in g   l o g  t o t a l  a ss e t s,   t h e   fr a ct i o n   o f  e m p l o y e e s
with a previous complaint, the log average BD employee tenure, cubic
where i indexes BDs, t indexes years, and f(i,t)is the FINRA district for
controls for number of employees, and the fraction of employees who
BD i during year t. The sample period spans 2010 to 2017. The depen-
are dually registered as investment advisers. We include these lagged
| dent  variable  | measures  RegTech  | investments,  | complementary  | in- |     |     |     |     |
| --------------- | ------------------ | ------------- | -------------- | --- | --- | --- | --- | --- |
control variables to account for business model factors (size in partic-
vestments, customer complaints, employee misconduct, or acquisitions
ular) that are correlated with investment and complaints, but our in-
as described in subsequent sections. For count variables (e.g., the  ferences are similar if we omit controls.14 We also include a separate
number of servers or jobs) we use a Poisson estimation (Cohn et al.,
linear time trend for investment advisers, given they offer different
2022); otherwise we use OLS or fractional response regressions as
services than brokers (they are licensed to provide investment advice)
labeled.11
and face additional regulation (Charoenwong et al., 2019). We winso-
Post is an indicator variable equal to one beginning in 2014. Treated
rize all continuous dependent and independent variables at the 1 %
is an indicator variable equal to one for carrying BDs and is static within
level, and cluster standard errors by BD. We present event study plots for
each BD.12 Thus, β captures the investment, complaint, or misconduct
our key regression results in Fig. 1.1.
| difference  | between  carrying  | and  noncarrying  | BDs  caused  | by  the  |     |     |     |     |
| ----------- | ------------------ | ----------------- | ------------ | -------- | --- | --- | --- | --- |
amendment. α
i are BD firm fixed effects that account for time-invariant
BD features, including the business model and customer base. α ,t are  4. Empirical results
f(i,t)
|     |     |     |     | 4.1. Technology adoption  |     |     |     |     |
| --- | --- | --- | --- | ------------------------- | --- | --- | --- | --- |
11
| Our inferences are similar if we use OLS with dependent variable trans- |     |     |     | 4.1.1. RegTech  |     |     |     |     |
| ----------------------------------------------------------------------- | --- | --- | --- | --------------- | --- | --- | --- | --- |
formations (e.g., inverse hyperbolic sine or logarithmic) rather than a Poisson
We study BDs’ RegTech investments in software, hardware, and
specification.
|     |     |     |     | personnel.  | We  access  | Aberdeen’s  Computer  | Intelligence  | Database  |
| --- | --- | --- | --- | ----------- | ----------- | --------------------- | ------------- | --------- |
12 Our discussions with regulators and market participants and our review of
(“CiTDB”), which has been used to study digitization and technology
industry publications finds that switching between carrying and noncarrying
status is quite rare in general. This appears intuitive as switching from one
status to the other requires a costly transition from proprietary back-office
infrastructure to that of a new custodian, with whom the BD must now share
13 There are 11 FINRA districts, named for the location of their primary office:
fees.
San Francisco, Los Angeles, Denver, Kansas City, New Orleans, Dallas, Atlanta/
Boca Raton, Chicago, Philadelphia/Woodbridge, Long Island/New York, and
Boston.
14 Table A.2 presents results without controls.
5

B. Charoenwong et al. J o u r n a l o f F i n a n c i a l E c o n o m i c s 154(2024)103792
Fig. 1.1. RegTech Investments, Labor Demand, and Profitability. The figures below plot coefficients from an event-time version of our regressions in Tables 2
and 3. Adopts ERP (%) is 100 times an indicator variable for whether the BD first adopts an ERP system. Servers is the number of servers. RegTech Jobs and Tech-based
RegTech Jobs are the share of each job type as labeled. IT Budget is the log of the IT budget. Profitability is the ratio of net income to average pre-amendment capital
multiplied by 100. The plots for Adopts ERP (%), IT Budget, and Profitability (Servers, RegTech Jobs and Tech-based RegTech Jobs) are based on OLS (Poisson, fractional
regression) estimation. IT budget figures are winsorized at the 5 % level. The holdout year is 2010. Observations are at the BD-year level. All estimations include
controls from Eq. (1) and BD and FINRA district-by-year fixed effects. All plots include one standard error bars, where the standard errors are clustered by BD.
adoption (Bloom et al., 2012; Bloom et al., 2014; Graetz and Michaels, & Bradstreet figures on firm age, industry, revenue, employment, and
2018; He et al., 2021; Kwan et al., 2021; Tuzel and Zhang, 2021; Heese location. During our sample window, we can match 7694 BD-year ob-
and Pacelli, 2022; Pierri and Timmer, 2022). Aberdeen collects data servations to the software dataset and 18,313 BD-year observations to
from several sources. Each year, they survey senior IT executives about the hardware dataset.
software and hardware usage. Additionally, they conduct systematic The RegTech software investments that we consider include ERP
data collection efforts, including web-scraping job postings and pur- tools that enable the firm to develop, maintain, and report the infor-
chasing customer lists from vendors to identify software choices. mation required to demonstrate moment-to-moment compliance with
Our analyses use two CiTDB datasets. The first reports firm-level Rule 17a-5. Specifically, ERP allows for automation and better audit
software usage categorized by type, allowing us to study specific soft- trails. Firms with ERP systems can quickly generate financial reports,
ware investments around the amendment, as proxied by the adoption of monitor and control which employees access data, and reduce or elim-
a new software type. The second dataset tracks and estimates the total IT inate reliance on manual work that leads to delays, errors, and fraud.
budget for software, hardware, and staff across over 3 million estab- ERP software also integrates a company’s financials, reporting, opera-
lishments. Specifically, Aberdeen combines survey responses on budgets tions, and human resource activities. For this reason, ERP is often
and hardware and web-scraped data with imputed values based on Dun referred to as the central nervous system of a business.
6

B. Charoenwong et al. J o u r n a l o f F i n a n c i a l E c o n o m i c s 154(2024)103792
To study labor demand, we gather data from Revelio. Revelio collects adoption increase after the amendment, and parallel trends across car-
labor data from a variety of sources, including professional networking rying and noncarrying BDs before. A similar pattern emerges for servers
websites, job postings, employee reviews, and H1-B visa filings. This and labor. This suggests that pre-trends or developments unrelated to
dataset allows researchers to track the number of jobs by role based on the amendment do not explain the differential technological investment
skill categories over time at a large set of firms (see also Li et al., 2022). we document.
We classify RegTech jobs at BDs based on the fraction of employees Second, carrying and noncarrying BDs may differ, for example, in
whose listed skills include the terms “data,” “software,” “databases,” their size or product offerings, and therefore their investments may have
“audit,” “compliance,” “risk management,” or “internal controls.” We evolved differently, even absent the amendment. Thus, although we
further categorize RegTech jobs as tech-based if they include the first include a range of business model controls in Eq. (1), the functional form
three of these skills and compliance-based if they include the last four may not fully account for the differences. Therefore, we conduct a
(the two job types are not mutually exclusive). Our final matched matching analysis using subclassifications (Cochran, 1968; Imbens and
BD-Revelio sample with nonmissing controls includes 13,766 BD-year Woodridge, 2009; Stuart, 2010). Subclassification maps data to a pro-
observations. pensity score and then stratifies them into different groups. Specifically,
Summary statistics for these variables are reported in Table 1, Panel we construct the matched sample based on all control variables plus the
B. For context, the median BD with nonmissing data in the software (IT number of product offerings, splitting continuous variables into 100
budget and hardware) sample has 37 (19) employees (dataset coverage subclasses. Fig. A.2 illustrates the raw and adjusted differences between
favors larger BDs, as shown in Fig. A.1). Of the BDs without ERP in the treatment and control samples; the noticeable raw differences relate to
pre-amendment period, the annual probability of adopting ERP in the assets and headcount, but the adjusted differences are small and none
post-amendment period is 12.7 %. Of the BDs with ERP in the pre- are statistically significant. Table A.3 shows that we find similar results,
amendment period, 87.9 % of them add an additional ERP program in regardless of whether we retain all matches and only focus on
the post-amendment period. (While a firm generally has one ERP system, within-subclass variation (column 1) or drop those with high
firms occasionally have multiple ERP programs, for example, because treatment-control imbalances, defined as those with more than 100
tools and functionality differ across programs, program offerings evolve, control BDs for each treated BD (column 2).
and business segments of the same firm can have different needs). The Third, although we include cubic size controls, we further evaluate
median BD has six servers and an IT budget of approximately $450,000. the possibility that size differences between carrying and noncarrying
At the typical BD, around 10 % of workers have a RegTech role, 5.1 % BDs could explain our results. Column 3 includes size-specific trends by
have a tech-based RegTech role, and 4.7 % have a compliance role. The interacting an indicator variable for BDs with above-median headcount
latter figure is comparable to Trebbi et al. (2022), who study a longer with our Post variable. Not only do our results remain but also this
sample period and broader set of FIs and regulations and find that over 3 interaction term is statistically and economically insignificant, sug-
% of FIs’ wage bill relates to regulatory compliance. gesting that our results cannot be explained by larger BDs more
Table 2 models RegTech investments and labor demand using Eq. aggressively adding ERP during our sample period or by data coverage
(1). Column 1 studies how many BDs adopt ERP for the first time (i.e., favoring larger BDs. Similarly, our results remain if we eliminate the
the extensive margin), and finds a 16.3 % greater increase for carrying smallest and largest 1 % or 5 % of carrying and noncarrying BDs from
BDs in the post-amendment period. For context, almost 60 % of carrying our sample.
BDs did not have ERP in the pre-amendment period, and by 2017, 22 % Fourth, in light of the numerous regulatory developments banks
of this group adopt. Column 2 examines BDs already having ERP in the faced over the past decade (e.g., Dodd-Frank), column 4 drops bank
pre-amendment period. We find an insignificant increase in the number affiliates without diminishing the effect. Our results also remain if we
of ERP software programs BDs employ (the intensive margin). Thus, in begin our sample in 2012 (column 5, Dodd-Frank passed in 2011); if we
terms of software, the amendment’s primary effect was to cause many include separate year fixed effects for registered investment advisers
carrying BDs to adopt ERP for the first time. (column 6), or if we omit BDs involved in mergers during our sample
The remaining Table 2 columns study RegTech hardware and labor window (column 7).
demand. Column 3 uses a Poisson specification, and finds an approxi- Fifth, we repeat our tests using an alternative control group: U.S.
mate 19 % increase in the number of servers for carrying BDs.15 For banks.17 If our RegTech investment results merely pick up a broader
labor demand in columns 4–6, we employ a fractional response regres- technology adoption trend in the financial sector, then we should find no
sion (e.g., Papke and Wooldridge, 2008; Dorta, 2016), as our dependent difference between carrying BDs and U.S. banks. However, column 8
variable is the share of the BD’s total jobs that relate to each RegTech job shows carrying BDs invest significantly more following the amendment.
category. Column 4 finds that carrying BDs increase overall RegTech
jobs. Column 5 shows a significant increase in technology-focused roles, 4.1.2. Profitability
and column 6 shows an insignificant increase for traditional compliance Table 3 studies the profitability implications of the amendment. We
roles.16 Based on the average marginal effects from our fractional begin by tracking IT budgets in column 1. We find a 24 % increase, in
response regression, carrying BDs increase the share of RegTech line with the amendment causing major ERP implementations, system
(Tech-based RegTech) jobs by nearly one-tenth (one-sixteenth) of the upgrades, and hiring. Column 2 studies profitability, measured as the
mean. Thus our evidence corroborates claims from BDs, regulators, ratio of the current year’s net income to average net capital in the pre-
auditors, and vendors that the amendment compelled significant tech- amendment period.18 Profits decline by 14 %, representing approxi-
nological investments and hiring. mately one-third of the pre-amendment average. The event time plots in
Next we assess the robustness of our technology adoption findings, the bottom of Fig. 1.1 show significant post-amendment profit and IT
focusing on BDs adopting ERP for the first time (i.e., the dependent budget differences and little pre-amendment differences.
variable in column 1 of Table 2). First, to more closely link the The remaining columns show these consequences are not uniform
amendment to investment increases, Fig. 1.1 models ERP investments in across BDs. The largest ones (defined as those with above the 90th
event time. The plotted coefficients are the difference between carrying percentile of headcount in the pre-amendment period) experience a
and noncarrying BD investments yearly. We find a significant ERP
17 Our specification includes cubic controls for lag headcount interacted with
15 We find a comparable increase if we scale the number of servers by pre- an indicator for whether the firm is a bank, and firm and state-year fixed effects.
amendment levels or by employee count. 18 Financial statement information provided by LaRoche Research Partners,
16 Our results are similar using a Poisson or OLS specification. LLC.
7

B. Charoenwong et al. J o u r n a l o f F i n a n c i a l E c o n o m i c s 154(2024)103792
Table 2
RegTech investments and labor demand.
Dep Var: Adopts ERP (%) Adds Additional ERP (%) Servers RegTech Jobs Tech-based RegTech Jobs Compliance Jobs
(1) (2) (3) (4) (5) (6)
Treated ×Post 16.332** 1.854 0.189** 0.118*** 0.122** 0.074
(7.583) (1.429) (0.081) (0.039) (0.048) (0.055)
N 2921 3443 16,378 13,766 13,766 13,766
R2 0.845 0.885 0.883 0.207 0.271 0.200
Treated Share 0.072 0.184 0.074 0.071 0.071 0.071
Mean of Dep Var 10.476 84.577 364.173 0.098 0.051 0.047
SD of Dep Var 30.629 36.122 1693.583 0.130 0.096 0.084
Sample No ERP in pre-period Has ERP in pre-period Full Full Full Full
This table studies RegTech investments and labor demand using Eq. (1). In column 1 (2), Adopts ERP% (Adds Additional ERP%) is 100 times an indicator variable for
adopting ERP for the first time (adding an additional ERP program). In columns 3–6, the dependent variable is the number of servers or the share of each job type as
labeled. Post is an indicator variable equal to one starting in 2014. Treated is an indicator variable equal to one for carrying BDs (static throughout the sample). Columns
1–2 (3, 4–6) use OLS (Poisson, fractional regression) estimation. The sample in column 1 (2) is limited to BDs without (with) ERP in the pre-amendment period.
Observations are at the BD-year level. All regressions include controls from Eq. (1) and BD and FINRA district-by-year fixed effects. Standard errors are clustered by BD
and shown in parentheses. * signifies p <0.1, ** signifies p <0.05, and *** signifies p <0.01. At the bottom of the table, we report the share of sample BDs that are
affected by the amendment (“Treated Share”), as well as the mean and standard deviation of the transformed dependent variable.
Table 3
Profitability.
Dep Var: IT Budget Profitability IT Budget IT Budget Profitability Profitability Profitability Profitability
(1) (2) (3) (4) (5) (6) (7) (8)
Treated ×Post 23.843*** (cid:0) 13.659** 4.286 28.737*** 0.246 (cid:0) 20.828* (cid:0) 13.392* (cid:0) 28.851***
(6.168) (6.586) (8.086) (9.949) (4.368) (11.551) (7.532) (11.007)
N 13,214 19,793 2259 10,676 2356 17,437 5804 5810
R2 0.938 0.624 0.942 0.917 0.763 0.620 0.687 0.655
Treated Share 0.074 0.055 0.231 0.043 0.229 0.031 0.129 0.031
Mean of Dep Var 1361.518 40.327 1621.668 1307.702 13.653 43.584 26.865 49.197
SD of Dep Var 250.942 209.742 228.453 218.540 54.256 221.343 158.237 209.785
Sample Full Full Large Small Large Small High IT Low IT
This table studies profitability using Eq. (1). In columns 1, 3 and 4, the dependent variable is IT Budget, 100 times the log of the IT budget. In columns 2 and 5–8 the
dependent variable is Profitability, the ratio of net income to average pre-amendment capital multiplied by 100. Post is an indicator variable equal to one starting in
2014. Treated is an indicator variable equal to one for carrying BDs. The sample in columns 3 and 5 (4 and 6) is limited to large (small) BDs. We define a large (small) BD
as one with more (less) than the 90th percentile of headcount in the pre-amendment period. The sample in column 7 (8) is limited to BDs with above (below) median
values of Tech Index in the pre-amendment period. Tech Index is the average Z-score for the BD’s investments in ERP software, servers, and CRM website technologies.
Observations are at the BD-year level. All regressions include controls from Eq. (1) and BD and FINRA district-by-year fixed effects. Standard errors are clustered by BD
and shown in parentheses. * signifies p <0.1, ** signifies p <0.05, and *** signifies p <0.01. At the bottom of the table, we report the share of sample BDs that are
affected by the amendment, as well as the mean and standard deviation of the transformed dependent variable.
statistically insignificant 4 % IT budget increase. Meanwhile, IT budgets presence of communications, web analytics, collaborate design & pub-
at smaller BDs (below the 90th percentile of headcount) grow signifi- lish, advertising, live chat, website, and retail & digital tools that
cantly, by nearly 29 %. Columns 5 and 6 show a similar pattern for broadly relate to customer communications. Useful for our purposes of
profitability: there is little effect for large BDs, and a big decline for small tracking complaint- and misconduct-relevant technologies, these tools
ones.19 Consistent with the profitability decline being driven by tech- support behavioral detection models to inform timely monitoring of
nology adoption, columns 7 and 8 find the decline is larger for BDs with employee conduct. For example, damages and sanctions resulting from
less sophisticated technology in the pre-amendment period. Using customer complaints are increasingly issued based on email or other
alternative profitability measures (e.g., return on assets) produces a communications initiated by employees (e.g., phone, video, social
similar pattern, as shown in Table A.4, as does employing other BD size media).21 To avoid costly customer complaints, BDs can adopt
thresholds (different levels of headcount or different bases such as As- communication programs that digitize records of employee communi-
sets). Thus, the amendment’s burden was much greater for smaller BDs, cations, and document management tools that allow artificial
consistent with the associated compliance costs having a sizable fixed intelligence-based analysis of collected data. Communications tools also
component.20 aid advertising and customer outreach in ways that can improve service
quality. Not only do each of these tools improve the information envi-
4.1.3. Complementary investments ronment, but they also interface with and benefit from the more foun-
We study two types of complementary technology adoption: soft- dational ERP software examined in our RegTech tests. For example, ERP
ware and website technologies. For software, we examine communica- systems allow supervisors to access and monitor employee communi-
tion management programs in Aberdeen. Specifically, we record the cations in combination with information about employee actions.
Second, we collect data on website technologies from BuiltWith, a
competitive intelligence firm that tracks technology adoption patterns
(Koning et al., 2022). BuiltWith regularly scrapes a substantial fraction
19 Note that Generally Accepted Accounting Principles allow investments in of the internet, and each time it visits a webpage it logs the presence of a
hardware and software to be capitalized and depreciated over time, rather than
expensed immediately, resulting in a delayed effect on profitability.
20 Similarly, public comment letters warn that small BDs would be dispro-
portionately harmed by the amendment, given the associated fixed compliance 21 See https://www.smarsh.com/blog/must-know-finra-trends-the-impact-o
costs (SEC, 2013). n-compliance/
8

B. Charoenwong et al.                                                                                                                                                                            J o  u  r n  a  l  o f   F i n  a  n  c i a  l  E  c o  n  o m   i c s  154(2024)103792
| technology or tool. For example, BuiltWith may track whether a website  |     |     |     | Table 5  |     |     |     |
| ----------------------------------------------------------------------- | --- | --- | --- | -------- | --- | --- | --- |
uses a cookie to track visitors, has a chat function or transaction fraud  Technological investment, customer complaints, and misconduct.
prevention tool, or has integrated social media such as Twitter or
Panel A: Reduced-Form
Facebook. FIs commonly employ CRM website technologies to track user
|     |     |     |     | Dep Var:   | Complaint  | Customer-reported  | Complaint  |
| --- | --- | --- | --- | ---------- | ---------- | ------------------ | ---------- |
patterns and collect information about customers. These website tech- Misconduct  >$5000
nologies are often linked to the internal software programs mentioned  (1)  (2)  (3)
above that help track communications, and other tools that perform risk  Treated × (cid:0) (cid:0) (cid:0)
|                                                                               |     |     |     |        | 4.420***  | 3.580**  | 4.321***    |
| ----------------------------------------------------------------------------- | --- | --- | --- | ------ | --------- | -------- | ----------- |
| and profitability analysis. CRM tools are also a key part of online portals,  |     |     |     | Post   |           |          |             |
which are used by advisers to communicate with customers. In turn, the  (1.482)  (1.391)  (1.536)
portals can help customers identify issues with, for example, securities  N   17,810  17,810  17,810
R2
they own, advice they have received, or commissions they are charged.  0.700  0.668  0.695
|     |     |     |     | Treated  | 0.073  | 0.073  | 0.073  |
| --- | --- | --- | --- | -------- | ------ | ------ | ------ |
Accordingly, we record when each BD adopts new CRM website tech-
Share
nologies. We also measure the adoption of premium (i.e., paid for)
|                                                                     |     |     |     | Mean of    | 12.847  | 9.888   | 11.786  |
| ------------------------------------------------------------------- | --- | --- | --- | ---------- | ------- | ------- | ------- |
| website technologies. Premium website technologies commonly have a  |     |     |     | Dep Var    |         |         |         |
|                                                                     |     |     |     | SD of Dep  | 33.462  | 29.981  | 32.245  |
marketing focus but can require richer databases and better cyberse-
Var
| curity,  webpage  | development,  | and  overall  infrastructure.  | Because  |     |     |     |     |
| ----------------- | ------------- | ------------------------------ | -------- | --- | --- | --- | --- |
Panel B: Instrumental Variables
website technologies evolve and old ones get removed when outdated
|     |     |     |     | Dep Var:  Tech  | Complaint  | Customer-reported  | Complaint  |
| --- | --- | --- | --- | --------------- | ---------- | ------------------ | ---------- |
(e.g., Adobe Shockwave or Microsoft Silverlight), we measure the
|     |     |     |     | Index  |     | Misconduct  | >$5000   |
| --- | --- | --- | --- | ------ | --- | ----------- | -------- |
extensive margin—whether the BD adopts a new technology that year.
|     |     |     |     | (1)  | (2)  | (3)  | (4)  |
| --- | --- | --- | --- | ---- | ---- | ---- | ---- |
Collectively, these software tools and website technologies facilitate  Treated × 0.173***
| employee monitoring by both BDs and customers.  |     |     |     | Post  |     |     |     |
| ----------------------------------------------- | --- | --- | --- | ----- | --- | --- | --- |
Table 4 studies complementary investments using Eq. (1). Column 1  (0.029)
|     |     |     |     | Tech Index   | (cid:0) 25.557***  | (cid:0) 20.704**  | (cid:0) 24.984**    |
| --- | --- | --- | --- | ------------ | ------------------ | ----------------- | ------------------- |
finds that, following the amendment, carrying BDs are 3 % more likely
|     |     |     |     |     | (9.496)  | (8.474)  | (9.823)  |
| --- | --- | --- | --- | --- | -------- | -------- | -------- |
to adopt communications software. Similarly, column 2 finds an 11 %
|     |     |     |     | F-Statistic  35.7     |     |     |     |
| --- | --- | --- | --- | --------------------- | --- | --- | --- |
increase in the probability that the BD adds CRM website technologies in
|     |     |     |     | N  17,810  | 17,810  | 17,810  | 17,810  |
| --- | --- | --- | --- | ---------- | ------- | ------- | ------- |
|     |     |     |     | R2  0.866  | 0.654   | 0.634   | 0.649   |
a given year, and column 3 finds an 11 % increase for premium website
|     |     |     |     | Treated  0.073  | 0.073  | 0.073  | 0.073  |
| --- | --- | --- | --- | --------------- | ------ | ------ | ------ |
technologies.
Share
One concern about our complementary investment results is that  Mean of  0.000  12.847  9.888  11.786
| they are driven by omitted factors unrelated to the amendment.  |     |     |     | Dep Var  |     |     |     |
| --------------------------------------------------------------- | --- | --- | --- | -------- | --- | --- | --- |
Therefore, column 4 conducts a placebo test, where we study in- SD of Dep  0.784  33.462  29.981  32.245
| vestments in job applicant management and payroll software. We find  |     |     |     | Var  |     |     |     |
| -------------------------------------------------------------------- | --- | --- | --- | ---- | --- | --- | --- |
no difference in carrying and noncarrying BD investments for this soft- This table studies customer complaints and misconduct using Eq. (1). The
ware type.  dependent variable in Panel A, column 1 is 100 times an indicator variable for
whether the BD has a customer complaint recorded on BrokerCheck that year.
The dependent variable in column 2 is 100 times an indicator variable for
4.2. Customer complaints and employee misconduct
whether the BD has a customer-reported misconduct incident that year. The
dependent variable in column 3 is 100 times an indicator variable for whether
To understand the effects of technology adoption on operations, we
the BD has a complaint with alleged damages of at least $5000. In Panel B, Tech
study complaints and employee misconduct using Eq. (1). Our measures  Index is the average Z-score for the BD’s investments in ERP software, servers,
are 100 times an indicator variable for whether the BD’s employees
and CRM website technologies. Post is an indicator variable equal to one starting
in 2014, and Treated is an indicator variable equal to one for carrying BDs.
Table 4  Observations are at the BD-year level. All regressions include controls from Eq.
(1) and BD and FINRA district-by-year fixed effects. Standard errors are clus-
Complementary investments.
tered by BD and shown in parentheses. * signifies p <0.1, ** signifies p <0.05,
Dep Var:  Comm.  Website  Website  Job App. And  and *** signifies p <0.01. At the bottom of the table, we report the share of
|     | Management  | CRM  Premium  | Payroll   |     |     |     |     |
| --- | ----------- | ------------- | --------- | --- | --- | --- | --- |
sample BDs that are affected by the amendment, as well as the mean and stan-
|     | (1)  | (2)  (3)  | (4)  |     |     |     |     |
| --- | ---- | --------- | ---- | --- | --- | --- | --- |
dard deviation of the transformed dependent variable.
Treated ×
|     | 3.005**  | 10.507***  10.573***  | 0.469   |     |     |     |     |
| --- | -------- | --------------------- | ------- | --- | --- | --- | --- |
Post
receive a customer complaint or have a customer-reported misconduct
|     | (1.416)  | (2.872)  (2.876)  | (1.720)  |     |     |     |     |
| --- | -------- | ----------------- | -------- | --- | --- | --- | --- |
N  6262  10,654  10,654  6262  incident recorded that year. For complaints, following Charoenwong
| R2  | 0.965  | 0.290  0.314  | 0.832  |     |     |     |     |
| --- | ------ | ------------- | ------ | --- | --- | --- | --- |
et al. (2019), we consider all types regardless of ultimate resolution. For
| Treated  | 0.133  | 0.094  0.094  | 0.133  |     |     |     |     |
| -------- | ------ | ------------- | ------ | --- | --- | --- | --- |
misconduct, we follow Egan et al. (2019) and identify resolved in-
Share
cidents, focusing on customer-reported misconduct to avoid regulator
| Mean of Dep  | 25.515  | 18.315  20.412  | 24.501  |     |     |     |     |
| ------------ | ------- | --------------- | ------- | --- | --- | --- | --- |
Var  attention-driven effects (see 4.2.1 for additional discussion).
SD of Dep  43.598  38.681  40.307  43.013  Column 1 in Panel A of Table 5 shows that after the amendment, the
Var  complaint probability falls by 4.4 % more for carrying BDs. Column 2
This table studies complementary investments using Eq. (1). The dependent  shows a 3.6 % decline in the probability of a customer-reported
variables in columns 1 and 4 are 100 times indicator variables for having the  misconduct incident, and column 3 shows a 4.3 % decline in the num-
software type labeled in the column header. The dependent variables in columns  ber of incidents resulting in $5000 or more of damages. Thus, technol-
2 and 3 are 100 times indicators for adding a new website technology of the type  ogy not only improves customer service (as proxied by a decline in
labeled in the column header. Post is an indicator variable equal to one starting
customer complaints), but also reduces costly misconduct.
in 2014, and Treated is an indicator variable equal to one for carrying BDs.
Fig. 1.2 presents event time plots based on columns 1 and 2. Com-
Observations are at the BD-year level. All regressions include controls from Eq.
plaints and customer-reported misconduct evolve similarly for the two
(1) and BD and FINRA district-by-year fixed effects. Standard errors are clus-
tered by BD and shown in parentheses. * signifies p <0.1, ** signifies p <0.05,  types of BDs in the pre-amendment period and drop for carrying BDs
and *** signifies p <0.01. At the bottom of the table, we report the share of  starting in 2014. Recall from Fig. 1.1 that carrying BDs’ ERP investments
begin in 2013 and, from Section 2.3.1, that these types of investments
sample BDs that are affected by the amendment, as well as the mean and stan-
dard deviation of the transformed dependent variable.  can take a year or more. Thus a sustained complaint and misconduct
9

B. Charoenwong et al. J o u r n a l o f F i n a n c i a l E c o n o m i c s 154(2024)103792
Fig. 1.2. Complementary Investments, Customer Complaints, and Employee Misconduct. The figures below plot coefficients from an event-time version of our
regressions in Tables 4 and 5. Comm. Management is 100 times an indicator variable for having communications management software. Website CRM is 100 times an
indicator variable for adding a new CRM website technology. Complaint is 100 times an indicator variable for whether the BD has a customer complaint recorded on
BrokerCheck. Customer-Reported Misconduct is 100 times an indicator variable for whether the BD has a customer-reported misconduct incident. All plots are based on
OLS estimation. The holdout year is 2010. Observations are at the BD-year level. All estimations include controls from Eq. (1) and BD and FINRA district-by-year fixed
effects. All plots include one standard error bars, where the standard errors are clustered by BD.
decline beginning in 2014 is consistent with the amendment causing BDs saw only an insignificant increase). The budget increase outstrips
major technological investments that ultimately aid monitoring. the savings from avoided complaints by a factor of over 10. Of course,
We then trace the complaint and misconduct decline to technological this is a simple exercise that requires us to abstract away from other
investments using an instrumental variables analysis. Specifically, we considerations (e.g., reputation penalties). Although not definitive, this
construct an index, Tech Index, that encompasses the technological in- evidence complements our profitability tests by showing the savings
vestments examined in our prior tests. First, we take the inverse hy- from avoided complaints and misconduct are rather modest compared to
perbolic sine of each of the number of servers, ERP software types, and the IT expenditures BDs undertake in response to the amendment.22
CRM website technologies. Second, we take the Z-score of each of these
three measures. Third, we average the Z-scores across the available 4.2.1. Additional evidence on complaints and technological investment
measures for each BD. For example, a BD with a Z-score of 1 for the We cannot be certain that the exclusion restriction condition un-
transformed server variable and 0.5 for the transformed CRM website derlying our instrumental variables test is satisfied. Although the
technology variable but no available software data will have an index amendment focused on internal controls over compliance, it may have
value of (1 +0.5)/2 =0.75. been enacted as part of a larger effort to improve customer protection
Panel B presents the results. In the first stage, we find a significantly and tighten enforcement across multiple aspects of BD operations. Then,
positive relation between Treated×Post and Tech Index, and the first- the complaint decline could stem from heightened regulator or auditor
stage F-statistic is 35.7. Columns 2–4 then find that BDs making larger attention and not technological monitoring (regulator or auditor atten-
investments are significantly less likely to have complaints, misconduct, tion could bias the IV estimation in favor of fewer complaints). There-
or financial damages resulting from a complaint. fore, we conduct several additional tests exploring both attention and
The benefit of our approach is that it is holistic: it considers multiple technology adoption.
aspects of BDs’ technological expenditure response, while allowing us to First, we study regulator attention. We use Form BD filings to identify
develop a sufficient sample for an instrumental variables analysis. (Our BD product offerings. We classify BDs as retail-focused if they offer in-
Aberdeen and BuiltWith samples do not fully overlap, and our approach vestment advice, mutual funds, variable life insurance, or debt products.
allows us to include BDs with partial coverage.) Nevertheless, we find As retail investors are less sophisticated than institutional investors,
similar results under a range of alternative approaches, including
studying servers, labor demand, CRM technologies, or the IT budget
alone, or employing a PCA estimation. 22 To further illustrate and link to our profitability findings, suppose customer
To put our findings in perspective, we collect data on financial tracking software costs F2, but using this software requires a firm to have ERP
damages associated with customer complaints. Damages are publicly costing F1. The total cost of adopting the customer tracking software is F1 +F2.
disclosed in complaint filings, and can take the form of fines, sanctions, The marginal benefit from the customer tracking software is B, with F1 <B <
and settlements. We then compare the avoided damages (assuming a 5 % F1 +F2. A firm without ERP does not invest because B <F1 +F2. However, if a
complaint decline based on our Table 5, column 1 coefficient) with the firm incurs F1 for regulatory purposes, the marginal cost of purchasing the
customer tracking software is now F2 <B. Overall, the profits will decline by F1
29 % IT budget increase shown in Table 3, column 4 for small BDs (large
+F2 – B, which is less than if it had incurred F1 alone.
10

B. Charoenwong et al. J o u r n a l o f F i n a n c i a l E c o n o m i c s 154(2024)103792
Table 6
Investigating regulator and auditor attention.
Dep Var: Complaint Regulator- Regulator- Complaint Complaint Auditor-related Not Auditor-related
reported reported Complaint Complaint
(1) (2) (3) (4) (5) (6) (7)
Treated ×Post (cid:0) 0.895 0.931 (cid:0) 0.468 (cid:0) 4.108** (cid:0) 5.286*** 0.056 (cid:0) 4.710***
(1.376) (1.933) (2.395) (1.948) (2.017) (1.303) (1.460)
Treated ×Post ×Retail (cid:0) 4.986**
(2.434)
Treated ×Post ×Distant 2.683 2.170
(3.710) (2.868)
Treated ×Post ×Auditor (cid:0) 0.323
Tolerant
(3.024)
N 17,810 10,944 10,944 16,035 17,802 17,810 17,810
R2 0.699 0.492 0.492 0.703 0.699 0.503 0.702
Treated Share 0.073 0.083 0.083 0.077 0.073 0.073 0.073
Mean of Dep Var 12.847 10.124 10.124 13.096 12.847 3.330 12.487
SD of Dep Var 33.462 30.166 30.166 34.737 33.462 17.941 33.058
Sample Full Retail Retail Full Full Full Full
This table studies complaints using Eq. (1). The dependent variable is 100 times an indicator variable for whether the BD has a complaint of the type labeled in the
column header recorded on BrokerCheck that year. Post is an indicator variable equal to one starting in 2014, and Treated is an indicator variable equal to one for
carrying BDs. Retail is an indicator variable for whether the BD offers retail-facing products, including investment advice, mutual funds, variable life insurance, and
debt products. In column 3 (5), Distant is an indicator variable for whether the BD is farther than the median from its nearest FINRA office (from its auditor’s office).
Auditor Tolerant is an indicator for the BD’s auditor having a size-adjusted above-median share of clients with a customer complaint recorded on BrokerCheck between
2010 and 2013. The sample in columns 2 and 3 is limited to Retail BDs. All regressions include controls from Eq. (1) and BD and FINRA district-by-year fixed effects.
Standard errors are clustered by BD and shown in parentheses. * signifies p <0.1, ** signifies p <0.05, and *** signifies p <0.01. At the bottom of the table, we report
the share of sample BDs that are affected by the amendment, as well as the mean and standard deviation of the transformed dependent variable.
FINRA focuses on protecting them from predatory BD sales tactics. Column 5 shows that the complaint decline does not depend on the
Under a regulator attention interpretation of Table 5, regulator-reported auditor-BD distance. Second, some complaints involve employee
complaints should decline at retail-focused BDs, and the decline should behavior that might draw scrutiny from auditors and plausibly relate to
vary with the BD’s distance to the nearest FINRA office. However, col- their work. To investigate this, we build on Cook et al. (2020) and
umns 1–3 of Table 6 present a different pattern. Customer-reported identify complaints with references to “churn,” “embezzle,” “forge,”
complaints decline at retail-focused BDs, consistent with improved “fraud,” “misappropriate,” “stole,” “unauthorized,” “unregistered,” and
technology helping BDs monitor interactions between their employees variants of these phrases (Auditor-Related Complaints). Approximately 10
and customers. Meanwhile, we see no change in regulator-reported % of all complaints in our sample are Auditor-Related Complaints. Our
complaints at retail-focused BDs, and these complaints appear insensi- assumption is that the amendment leads to more involved audits for
tive to the distance between the BD and regulator. affected BDs, and the nature and seriousness of complaints referencing
We also consider whether regulation unrelated to Rule 17a-5 could forgery, fraud, and theft will draw extra auditor attention. Thus, under
explain the complaint declines. For example, banks had staggered an auditor attention-based explanation, we should see starker declines
deadlines for adopting provisions of Basel III. In column 4 of Table A.5, in Auditor-Related Complaints than those involving behavior less relevant
we drop all BDs that are bank affiliates or subsidiaries. Our results to auditors. However, Columns 6 and 7 of Table 6 show the opposite
remain. Likewise, Dodd-Frank affects only a subset of BDs and our main pattern: we find no economic or statistical change in Auditor-Related
specification controls for differential trends for them.23 Complaints and a significant decline in Non-Auditor-Related Complaints.
Second, we examine auditor attention. Because audits are a credence Last, we use the onset of COVID-19 as a natural experiment that
good, reputation plays an important role in the audit market. The most disrupted BDs’ interactions with customers. COVID-19 forced most BD
reputable auditors avoid clients engaging in wrongdoing, even that employees to work remotely, effectively shifting customer communi-
which does not pertain to financial reporting (Cook et al., 2020). If our cations from the office (where they can be more easily monitored) to
Table 5 results stem from auditor attention, then we expect the employees’ homes. Technology can aid complaint oversight in such
complaint decline to be concentrated in BDs whose auditors are least working conditions. Table A.6 presents the results. Column 1 shows that,
tolerant of wrongdoing. To test this, we interact Auditor Tolerant, an in the post-COVID-19 period, BDs with better technology are signifi-
indicator for the BD’s audit firm having an above-median proportion of cantly less likely to experience a complaint. Column 2 studies variation
clients (excluding the focal BD) with complaints in the pre-amendment in the extent of work from home using the log number of COVID-19 cases
period, with Post x Treated. The Auditor Tolerant measure is size-adjusted in each county. For BDs with branches in multiple counties, we take the
in that we first assign auditors to size terciles based on their number of weighted average number of cases by weighting each location by the
clients in the same period. Column 4 of Table 6 shows an insignificant number of BD employees in the county.24 We find technological in-
triple interaction coefficient, suggesting our results are not driven by vestments reduce complaints most in counties with more cases. For
auditor attention. context, the standard deviation of log cases is 5.2, so a one-standard-
We conduct two additional tests exploring auditor attention. First, deviation increase in cases corresponds to a 0.84 % (5.2 ×0.161) in-
similar to column 3, we measure the distance between the BD and the crease in the probability of a complaint. By comparison, a one-standard-
auditor’s office, given that monitoring is easier for closer auditors. deviation increase in Tech Index is 0.9, so a one-standard-deviation in-
crease in the index corresponds to a nearly one-half reduction of this
23 Table A.5 investigates a variety of explanations related to BD business
model differences. We find a complaint decline across a range of specifications 24 Our specification here follows research on forecasting COVID cases
that control for such differences via matching approaches, time-varying size (Kraemer et al. 2020; Charoenwong, Kwan, and Pursiainen, 2020; Friedman
controls, and subsample analyses. et al. 2021).
11

B. Charoenwong et al. J o u r n a l o f F i n a n c i a l E c o n o m i c s 154(2024)103792
effect ((cid:0) 0.118×0.9/0.161=(cid:0) 65 %). Collectively, our evidence points with inferior technology prior to the amendment. Similarly, the third
to technological investment driving the Table 5 complaint and plot finds no acquisition increase for small BDs. Together, the evidence
misconduct decline. However, regulator and auditor attention are points to the amendment hindering smaller, less technologically so-
difficult to measure and we cannot be certain that they do not play some phisticated BDs, and providing new opportunities for larger ones to
role in the decline. expand the size and scope of their operations.
Beyond consolidation, market structure is also affected by hiring.
5. RegTech and market structure Then, because the amendment compels technological investment at
carrying BDs, it can lead to more advisers leaving noncarrying BDs for
Our final analyses investigate the interaction between the amend- (typically larger) carrying BDs.27 Given the importance of advisers to BD
ment and market structure. Our motivation is threefold. First, because size (advisers are the primary employee type, and employee-client re-
technological investments have a large fixed component, the amend- lationships drive assets under management), such turnover has direct
ment’s burden falls more heavily on smaller BDs. The SEC’s summary of implications for market structure.
and response to public comment letters on the amendment illustrate this We use the following OLS specification to study employee flows:
concern, describing how “the costs could disproportionately impact
smaller broker-dealers due to the fixed cost components … of compli- y i,j,t =α i,j +α t +β×PairType i,j ×Post t +ε i,j,t , (2)
ance with these requirements” (SEC, 2013). Our profitability results
where i indexes origin BDs (where the employee leaves), j indexes
support this claim.
destination BDs (where the employee joins), and t indexes years. Thus
Second, research illustrates how large FIs make greater use of hard
the unit of observation is BD firm pair-year. The dependent variable is
information in their operations (Stein, 2002; Berger et al., 2017).
100 times an indicator for whether an employee left BDi for BDj during
Related, RegTech can create additional hard information, both by
the year. PairType refers to indicator variables for each combination of
hardening soft information and enabling measurement of previously
origin and destination BD type (leaves noncarrying, joins carrying;
unrecorded activity. Third, to the extent that RegTech investment
leaves carrying, joins noncarrying; and leaves carrying, joins carrying;
complementarities are scalable, larger BDs may disproportionately gain.
the holdout pair is leaves noncarrying, joins noncarrying). Post is an
For example, larger firms have more customers and therefore more data indicator variable equal to one beginning in 2014. α i,j are BD firm pair
to construct profitability, risk, and fraud prediction models. As a result, fixed effects, and α t are year fixed effects. We cluster standard errors by
their models will be more accurate and can incorporate more nuances
BDi and BDj. Our sample contains only those BDs i and j where at least
than those of smaller rivals with less data. Similarly, in virtue of their
one employee leaves or joins during the sample period. Intuitively, our
scale and scope, larger firms will have more investment, cross-selling,
specification compares switching from one BD type to another across the
and synergistic opportunities.25
pre- and post-amendment periods, while holding both BD firm-pair-level
Increasing compliance costs can lead to industry consolidation. For
and year-level heterogeneity constant.
example, a post-Dodd-Frank survey of small banks reports that 26 % are
Table 7 shows that after the amendment, the likelihood of an
contemplating mergers as a response to the increasing regulatory burden
employee switching from a noncarrying to a carrying BD increases. The
and 95 % anticipate industry consolidation (Peirce et al., 2014). To
0.038 coefficient on Leaves Noncarrying, Joins Carrying x Post represents
study consolidation systematically in our setting, we use an event time
23 % of the unconditional mean switch rate. Column 2 adds interaction
version of Eq. (1) to model the propensity for BDs to engage in acqui-
terms for other combinations of origin and destination BD type. The
sitions. We consider acquisitions of both other BDs and registered in-
coefficient on Leaves Noncarrying, Joins Carrying x Post remains signifi-
vestment advisers (IAs), to ensure a sufficient sample of transactions to
cant. By contrast, we find no change in other switch types in the post-
study. As in other markets, acquisitions are major events, and examining
amendment period. Finally, column 3 adds origin BD x year fixed ef-
the broadest possible set of transactions is amenable to our BD-year level
fects, to control for economic shocks at the BD that employees depart.
empirical framework. IAs are natural acquisition targets for BDs: most
Again, our results remain.
individual IA employees are dually-registered as BDs (Egan et al., 2019),
The fourth plot in Fig. 1.3 presents an event time version of column
and IAs and BDs often perform similar services (albeit with different
1. We find little movement in the pre-amendment period, indicating pre-
compensation structures and standards of care for customers). IAs can
trends are not responsible for our Table 7 findings. Then switching
therefore benefit from the back-office infrastructure carrying BDs can
ramps up in 2014 and 2015, before leveling off (i.e., the amendment
offer.
appears to have induced a one-time shift from noncarrying to carrying
We identify mergers as instances where a given BD or IA disappears
BDs).
from the public registration data, and in the subsequent year 90 % or
Finally, to combine the effects of consolidation and labor flow, we
more of its employees join the same BD. Based on our search of media
study market concentration at the county-year level. Following Gelman
coverage of acquisitions and discussions with a merger advisor in the BD
et al. (2021), we measure each BD’s market share as the ratio of the total
market, this approach is well suited to measuring consolidation. We
headcount across their branches in the county to total headcount across
classify BDs according to their pre-amendment size and technological
all branches from all BDs in the county. To ensure sufficient power for
sophistication.26
our tests, we study only counties with at least 25 employees in the
The first plot in Fig. 1.3 shows an acquisition spike in 2014 for larger
pre-amendment period. To focus on the effects of the amendment, we
BDs with superior technology prior to the amendment. Economically,
include only those working at carrying BDs in this calculation. We
the increase translates into a doubling in the annual acquisition proba-
categorize counties according to their exposure to the amendment, by
bility. By contrast, the second plot shows a mild decrease for large BDs
measuring the proportion of employees in the county working at car-
rying BDs. High exposure counties are above the median for this pro-
portion (with roughly 17 % or more employees at carrying BDs in 2014).
25 Routledge (2018) discusses Amazon’s acquisition of Whole Foods as an
example: “The data Amazon extracts from Whole Foods has more value the
larger is Amazon … Big data (and related processing) has larger impacts on 27 To illustrate, a recent industry report explains: “Greater scale enables firms
large companies” (p. 90). to increase these relatively fixed investments and returns on those investments
26 For size, we split the sample at the median headcount, rather than at the can increase significantly when they support a larger number of advisors and
90th percentile of headcount as in Table 3, to ensure a sufficient number of assets under management … in one of (our) most recent surveys, technology was
observations in each group. For technological sophistication, we split the tied for the top spot among the factors most frequently cited by advisors as influ-
sample at the median Tech Index as in Table 3. encing their decision to join a BD” (Martin, 2021; emphasis added).
12

B. Charoenwong et al. J o u r n a l o f F i n a n c i a l E c o n o m i c s 154(2024)103792
Fig. 1.3. Consolidation, Employee Switching, and Market Concentration. The figures below plot coefficients from an event-time version of our acquisition
analysis in Section 5 and the regressions in Table 7 column 1 and Table 8. Acquisition is 100 times an indicator variable for whether the BD conducts an acquisition. A
large (small) BD is one with more (less) than the median headcount in the pre-amendment period, and a high (low) IT BD is one with above (below) median values of
Tech Index in the pre-amendment period. Has Switcher is 100 times an indicator variable for whether the BD has an employee join from another specific BD that year,
e.g., BDi from BDj. HHI is the Herfindahl-Hirschman index for the county, where the index is based on headcount and spans [0,10,000]. The holdout year is 2010. All
plots are based on OLS estimation and include the controls and fixed effects from the corresponding regression. Observations for the acquisition (switching, HHI)
analyses are at the BD-year (BD-pair-year, county-year) level. All plots include one standard error bars, where the standard errors are clustered as in the corre-
sponding regression table.
Table 8 finds nontrivial concentration increases among carrying BDs fifth and sixth plots in Fig. 1.3 show a post-amendment concentration
in high exposure counties. The column 1 High Exposure x Post coefficient increase for carrying BDs but not noncarrying BDs. Last, Panel C of
of 292.5 represents just over one-third of the within-county standard Table 8 examines the number of carrying BDs, and finds a significant
deviation in HHI. Columns 2 and 3 repeat the test using different decline, in line with both our acquisition and concentration evidence.
exposure thresholds (based on the top quartile or decile of carrying BD
employment share, respectively). Our results are similar. 6. Conclusion
Panel B then repeats these tests, but based on market shares for
noncarrying BDs (i.e., those unaffected by the amendment). We find no Using amendments to internal control requirements at U.S. BDs, we
statistical or economic evidence of concentration changes, indicating show RegTech investments have broad consequences for the financial
that our Panel A findings are driven by the amendment rather than sector that extend beyond compliance. We first establish that these re-
common market structure trends in the financial sector. Likewise, the quirements directly affect technology adoption by compelling both
13

B. Charoenwong et al.                                                                                                                                                                            J o  u  r n  a  l  o f   F i n  a  n  c i a  l  E  c o  n  o m   i c s  154(2024)103792
| Table 7               |                  |                     |            | Table 8                          |               |              |
| --------------------- | ---------------- | ------------------- | ---------- | -------------------------------- | ------------- | ------------ |
| Employee switching.   |                  |                     |            | Market concentration.            |               |              |
| Dep Var:              |                  | Has  Has            | Has        | Panel A: HHI among Carrying BDs  |               |              |
|                       |                  | Switcher  Switcher  | Switcher   |                                  |               |              |
|                       |                  | (1)  (2)            | (3)        | Dep Var:                         | HHI           |              |
|                       |                  |                     |            | High Exposure Share Threshold    | Median  75th  | 90th         |
| Le av e s  N o n car  | r y in g, Joins  | 0.038**  0.041**    | 0.041**    |                                  |               |              |
|  ×                    |                  |                     |            | =                                | Percentile    | Percentile   |
| C a rr y in g         | P o s t          |                     |            |                                  |               |              |
|                       |                  |                     |            |                                  | (1)  (2)      | (3)          |
(0.016)  (0.016)  (0.016)  High Exposure ×Post  292.527***  240.494***  268.672***
Leaves Carrying, Joins  0.024
|     |     |     |     |     | (65.818)  (61.475)  | (87.479)  |
| --- | --- | --- | --- | --- | ------------------- | --------- |
Noncarrying ×Post
|     |     |                  |     | N   | 8800  8800  | 8800  |
| --- | --- | ---------------- | --- | --- | ----------- | ----- |
|     |     | ( 0 .0 1 5 )     |     | R2  |             |       |
Leaves Carrying x Joins Carrying × 0 .0 9 6        0.855  0.854  0.854
|     |     |     |     | Mean of Dep Var  | 3468.320  3468.320  | 3468.320  |
| --- | --- | --- | --- | ---------------- | ------------------- | --------- |
Post
|     |     |     |     | SD of Dep Var  | 2087.640  2087.640  | 2087.640  |
| --- | --- | --- | --- | -------------- | ------------------- | --------- |
(0.096)
|     |     |     |     | Num. Treated Counties  | 671  228  | 53  |
| --- | --- | --- | --- | ---------------------- | --------- | --- |
N  53,595,473  53,595,473  53,595,473  Panel B: HHI among Noncarrying BDs
| R2            |     | 0.387  0.387  | 0.388  |           |      |     |
| ------------- | --- | ------------- | ------ | --------- | ---- | --- |
| Mean Dep Var  |     | 0.163  0.163  | 0.163  | Dep Var:  | HHI  |     |
SD Dep Var  4.029  4.029  4.029  High Exposure Share Threshold  Median  75th  90th
=
This table studies employee switching using Eq. (2). The dependent variable is  Percentile  Percentile
|     |     |     |     |     | (1)  (2)  | (3)  |
| --- | --- | --- | --- | --- | --------- | ---- |
100 times an indicator variable for whether the BD has an employee join from
|     |     |     |     | High Exposure ×Post  | (cid:0) 11.420  20.296  | 41.841   |
| --- | --- | --- | --- | -------------------- | ----------------------- | -------- |
another specific BD that year, e.g., BDi from BDj. The independent variables are
|     |     |     |     |     | (18.047)  (23.507)  | (47.201)  |
| --- | --- | --- | --- | --- | ------------------- | --------- |
indicators for combinations of types of origin and destination BDs for the  N  8800  8800  8800
employee, times Post, an indicator variable equal to one starting in 2014. The  R2  0.938  0.938  0.938
sample includes all pairs of destination and origin BDs involving BDs with at  Mean of Dep Var  1244.835  1244.835  1244.835
|     |     |     |     | SD of Dep Var  | 838.210  838.210  | 838.210  |
| --- | --- | --- | --- | -------------- | ----------------- | -------- |
least one employee switch during the sample window. Observations are at the
Panel C: Number of Carrying BDs
BD firm pair-year level. Columns 1 and 2 include origin-by-destination BD-pair
|     |     |     |     | Dep Var:  | Number of Carrying BDs  |     |
| --- | --- | --- | --- | --------- | ----------------------- | --- |
and year fixed effects, and column 3 adds origin-by-year fixed effects. Standard
errors are clustered by BDi and BDj and shown in parentheses. * signifies p <0.1,  High Exposure Share Threshold  Median  75th  90th
|     |     |     |     | =   | Percentile  | Percentile   |
| --- | --- | --- | --- | --- | ----------- | ------------ |
** signifies p <0.05, and *** signifies p <0.01.
|     |     |     |     |                      | (1)  (2)            | (3)        |
| --- | --- | --- | --- | -------------------- | ------------------- | ---------- |
|     |     |     |     | High Exposure ×Post  | (cid:0) (cid:0)     | (cid:0)    |
|     |     |     |     |                      | 0.070***  0.059***  | 0.091***   |
|     |     |     |     |                      | (0.008)  (0.010)    | (0.021)    |
|     |     |     |     | N                    | 8776  8776          | 8776       |
investments in ERP and hiring of technological experts to improve
|     |     |     |     | R2  | 0.992  0.992  | 0.992  |
| --- | --- | --- | --- | --- | ------------- | ------ |
controls and record-keeping. IT budgets rise and profitability declines,  Mean of Dep Var  8.230  8.230  8.230
|     |     |     |     | SD of Dep Var  | 9.103  9.103  | 9.103  |
| --- | --- | --- | --- | -------------- | ------------- | ------ |
particularly for smaller BDs.
Then, we show an indirect effect on technology adoption, stemming  This table studies market concentration. The dependent variable in Panels A and
from these investments rendering sunk the information quality expen- B is the Herfindahl-Hirschman index for the county-year, where the index is
ditures that facilitate adoption of complementary software and CRM  based on headcount and spans [0,10,000]. The dependent variable in Panel C is
tools. As a result of this technological investment, carrying BDs subject  the number of carrying BDs in the county. High Exposure an indicator variable
to the amendment experience significant declines in customer com- equal to one for counties with an above-threshold proportion of pre-amendment
plaints and employee misconduct. However, the estimated savings  employment at carrying BDs. The threshold is labeled in the column header. Post
associated with avoided complaints and misconduct are much less than  is an indicator variable equal to one starting in 2014. Panels A and B (C) use OLS
(Poisson) estimation. Observations are at the county-year level. All regressions
the IT budget increases. These effects have important consequences for
include county and year fixed effects, and standard errors are clustered by
market structure: acquisition activity and market concentration among
county and shown in parentheses. * signifies p <0.1, ** signifies p <0.05, and
BDs affected by the amendment increase. Overall, our results shed new  *** signifies p <0.01.
light on the consequences of technology-driven compliance, and add to
the growing body of work studying technology adoption at FIs from
different perspectives (D’Acunto et al., 2019; Fuster et al., 2019; Crouzet  draft, Formal analysis, Data curation, Conceptualization. Zachary T.
Kowaleski: Writing – review & editing, Writing – original draft, Data
et al., 2023; Liberti et al., 2022; Pierri and Timmer, 2022).  curation, Conceptualization. Alan Kwan: Writing – review & editing,
Though the BD setting has unique features, the nature of the regu-
Writing – original draft, Formal analysis, Data curation, Conceptuali-
lation (internal control attestation) and response (technological invest-
zation. Andrew G. Sutherland: Writing – review & editing, Writing –
ment) that we examine are common to other FIs, and are attracting
original draft, Conceptualization.
growing attention following the collapse of FTX. Our results point to two
potential implications of the growth in RegTech investments in the
financial sector. First, technological advances will strengthen the link-
Declaration of competing interest
ages between compliance and operating functions, especially as FIs
increasingly rely upon RegTech solutions for compliance and more  The authors whose names are listed immediately below certify that
customer information is digitized. As our results illustrate, such linkages  they have NO affiliations with or involvement in any organization or
can have important effects on FI service quality and employee miscon- entity with any financial interest (such as honoraria; educational grants;
duct. Second, when combined with large fixed compliance costs, com- participation in speakers’ bureaus; membership, employment, consul-
plementarities of the type we document could increase the optimal size
tancies, stock ownership, or other equity interest; and expert testimony
of FIs and lead to greater market concentration. Although we cannot
or patent-licensing arrangements), or non-financial interest (such as
speak to the welfare effects of technology-based compliance and con-
personal or professional relationships, affiliations, knowledge or beliefs)
centration, our study motivates additional research on RegTech in-
in the subject matter or materials discussed in this manuscript.
vestments and market structure.
Data availability
CRediT authorship contribution statement
The authors do not have permission to share data. https://doi.
Ben Charoenwong: Writing – review & editing, Writing – original
org/10.17632/69mtxvt8zx.2.
14

B. Charoenwong et al. J o u r n a l o f F i n a n c i a l E c o n o m i c s 154(2024)103792
Supplementary materials Gelman, M., Khan, Z., Shoham, A., Tarba, S.Y., 2021. Does local competition and firm
market power affect investment adviser misconduct? J. Corp. Financ. 66, 101810.
Giannetti, M., Wang, T.Y., 2016. Corporate scandals and household stock market
Supplementary material associated with this article can be found, in participation. J. Financ. 71 (6), 2591–2636.
the online version, at doi:10.1016/j.jfineco.2024.103792. Graetz, G., Michaels, G., 2018. Robots at work. Rev. Econ. Stat. 100 (5), 753–768.
Guiso, L., Sapienza, P., Zingales, L., 2008. Trusting the stock market. J. Financ. 63 (6),
2557–2600.
References
Gurun, U.G., Stoffman, N., Yonker, S.E., 2018. Trust busting: the effect of fraud on
investor behavior. Rev. Financ. Stud. 31 (4), 1341–1376.
Bachas, P., Gertler, P., Higgins, S., Seira, E., 2018. Digital financial services go a long Gurun, U.G., Stoffman, N., Yonker, S.E., 2021. Unlocking clients: the importance of
way: transaction costs and financial inclusion. AEA Pap. Proc. 108, 444–448. relationships in the financial advisory industry. J. Financ. Econ. 141 (3), 1218–1243.
Baxter, R., Bedard, J.C., Hoitash, R., Yezegel, A., 2013. Enterprise risk management He, Z., Jiang, S., Xu, D., Yin, X., 2021. Investing in Lending technology: IT Spending in
program quality: determinants, value relevance, and the financial crisis. Contemp. banking. Unpublished working Paper. University of Chicago, University of Florida,
Account. Res. 30 (4), 1264–1295. University College London.
Begenau, J., Farboodi, M., Veldkamp, L., 2018. Big data in finance and the growth of Heese, J., Pacelli, J., 2022. Does Information Technology Reduce Corporate misconduct?
large firms. J. Monet. Econ. 97, 71–87. Unpublished working paper. Harvard University.
Berger, P.G., Minnis, M., Sutherland, A., 2017. Commercial lending concentration and Higgins, S., 2022. Financial technology adoption: network externalities of cashless
bank expertise: evidence from borrower financial statements. J. Account. Econ. 64 payments in Mexico. Am. Econ. Rev.
(2–3), 253–277. Hughes, A., Morton, M.S.S., 2006. The transforming power of complementary assets. MIT
Bloom, N., Garicano, L., Sadun, R., Van Reenen, J., 2014. The distinct effects of Sloan Manag. Rev. 47 (4), 50.
information technology and communication technology on firm organization. Imbens, G.W., Wooldridge, J.M., 2009. Recent developments in the econometrics of
Manage Sci. 60 (12), 2859–2885. program evaluation. J. Econ. Lit. 47 (1), 5–86.
Bloom, N., Sadun, R., Van Reenen, J., 2012. Americans do IT better: US multinationals Jones, C.I., Tonetti, C., 2020. Nonrivalry and the economics of data. Am. Econ. Rev. 110
and the productivity miracle. Am. Econ. Rev. 102 (1), 167–201. (9), 2819–2858.
Brynjolfsson, E., Hitt, L.M., 2000. Beyond computation: information technology, Juniper. (2022). RegTech: market forecasts, emerging trends & regulatory impact 2022-
organizational transformation and business performance. J. Econ. Perspect. 14 (4), 2026. Available at: https://www.juniperresearch.com/researchstore/fintech-pay
23–48. ments/regtech-research-report (Accessed September 1, 2022).
Buchak, G., Matvos, G., Piskorski, T., Seru, A., 2018. Fintech, regulatory arbitrage, and Koning, R., Hasan, S., Chatterji, A., 2022. Experimentation and startup performance:
the rise of shadow banks. J. Financ. Econ. 130 (3), 453–483. evidence from A/B testing. Manag. Sci. forthcoming.
Carlton, D.W., 2007. Does antitrust need to be modernized? J. Econ. Perspect. 21 (3), Kowaleski, Z.T., Sutherland, A., Vetter, F., 2020. Can ethics be taught? Evidence from
155–176. securities exams and investment adviser misconduct. J. Financ. Econ. 138 (1),
Charoenwong, B., Kwan, A., Pursiainen, V., 2020. Social connections with COVID- 159–175.
19–affected areas increase compliance with mobility restrictions. Sci. Adv. 6 (47), Kraemer, M.U., Yang, C.H., Gutierrez, B., Wu, C.H., Klein, B., Pigott, D.M., Scarpino, S.V.,
eabc3054. 2020. The effect of human mobility and control measures on the COVID-19 epidemic
Charoenwong, B., Kwan, A., Umar, T., 2019. Does regulatory jurisdiction affect the in China. Science 368 (6490), 493–497 (1979).
quality of investment-adviser regulation? Am. Econ. Rev. 109 (10), 3681–3712. Kwan A., Lin C., Pursiainen V., & Tai M. (2021). Stress Testing Banks’ Digital
Cochran, W.G., 1968. The effectiveness of adjustment by subclassification in removing Capabilities: Evidence from the COVID-19 Pandemic. Unpublished Working Paper.
bias in observational studies. Biometrics 295–313. The University of Hong Kong, University of St. Gallen.
Cohn, J.B., Liu, Z., Wardlaw, M.I., 2022. Count (and count-like) data in finance. Labro, E., Stice-Lawrence, L., 2020. Updating accounting systems: longitudinal evidence
J. Financ. Econ. 146 (2), 529–551. from the healthcare sector. Manag. Sci. 66 (12), 6042–6061.
Cook, J.A., Kowaleski, Z.T., Minnis, M., Sutherland, A., Zehms, K.M., 2020. Auditors are Li, Q., Lourie, B., Nekrasov, A., Shevlin, T., 2022. Employee turnover and firm
known by the companies they keep. J. Account. Econ. 69 (2–3). performance: large-sample archival evidence. Manag. Sci. 68 (8), 5667–5683.
Covarrubias, M., Guti´errez, G., Philippon, T., 2020. From Good to Bad Concentration? US Liberti, J.M., Sturgess, J., Sutherland, A., 2022. How voluntary information sharing
Industries over the past 30 years. NBER Macroecon. Annu 34 (1), 1–46. systems form: evidence from a US commercial credit bureau. J. Financ. Econ. 145
Crouzet, N., Gupta, A., Mezzanotti, F., 2023. Shocks and technology adoption: evidence (3), 827–849.
from electronic payment systems. J. Political Econ. forthcoming. Martin J. (2021). Big firms get even bigger, Cerulli says. Available at: https://www.advis
D’Acunto, F., Prabhala, N., Rossi, A.G., 2019. The promises and pitfalls of robo-advising. orhub.com/big-firms-get-even-bigger-cerulli-says/ (Accessed March 7, 2021).
Rev. Financ. Stud. 32 (5), 1983–2020. McKinsey. (2019). Agile in enterprise resource planning: a myth no more. Available at:
Deloitte. (2015). SEC Rule 17a-5: one year later. Available at: https://www2.deloitte. https://www.mckinsey.com/capabilities/mckinsey-digital/our-insights/agile-in
com/content/dam/Deloitte/us/Documents/regulatory/us-advisory-sec-one-year-la -enterprise-resource-planning-a-myth-no-more (Accessed February 8, 2023).
ter.pdf (Accessed June 21, 2021). Miller, B.P., Sheneman, A., Williams, B., 2022. The impact of control systems on
Deloitte. (2021). RegTech universe 2021: take a closer look at who is orbiting in the corporate innovation. Contemp. Account. Res. 39 (2), 1425–1454.
RegTech space. Available at: https://www2.deloitte.com/lu/en/pages/technology/ Palaparthi V., & Sarda M. (2020). 2020 & beyond – our view on the US broker-dealer
articles/regtech-companies-compliance.html (Accessed March 7, 2021). industry. Available at: https://www.dashregtech.com/wp-content/uploads/2021/
Dimmock, S.G., Gerken, W.C., 2012. Predicting fraud by investment managers. J. Financ. 09/DASH-RegTech-Vision-Final.pdf.
Econ. 105 (1), 153–173. Papke, L.E., Wooldridge, J.M., 2008. Panel data methods for fractional response
Dimmock, S.G., Gerken, W.C., Van Alfen, T., 2021. Real estate shocks and financial variables with an application to test pass rates. J. Econ. 145 (1–2), 121–133.
advisor misconduct. J. Financ. 76 (6), 3309–3346. Peirce, H., Robinson, I., Stratmann, T., 2014. How Are Small Banks Faring Under Dodd-
Dorta, M., 2016. Introduction to fractional outcome regression models using the fracreg Frank? Unpublished working paper. George Mason University, The Mercatus Center.
and betareg commands. Stata J. Philippon, T., 2016. The Fintech Opportunity Unpublished working Paper. NBER.
EY. (2019). How broker-dealers can overcome regulatory reporting challenges. EY Pierri, N., Timmer, Y., 2022. The importance of technology in banking during a crisis.
Regulatory Reporting Brief. J. Monet. Econ. 128, 88–104.
Egan, M., Matvos, G., Seru, A., 2019. The market for financial adviser misconduct. Routledge, B.R., 2018. Comments on: big data in finance and the growth of large firms,
J. Political Econ. 127 (1), 233–295. by Juliane Begenau & Maryam Farboodi & Laura Veldkamp. J. Monet. Econ. 97,
Egan, M., Matvos, G., Seru, A., 2022. When Harry fired Sally: the double standard in 88–90.
punishing misconduct. J. Political Econ. 130 (5), 1184–1248. Schoenfeld, J., 2022. Cyber Risk and Voluntary Service Organization Control Audits.
Ellul, A., Yerramilli, V., 2013. Stronger risk controls, lower risk: evidence from US bank Unpublished working paper. Dartmouth College.
holding companies. J. Financ. 68 (5), 1757–1803. SEC. (2013). Broker-dealer reports. release No. 34-70073; File No. S7–23-11.
FINRA. (2018). Technology based innovations for regulatory compliance (“RegTech”) in Shroff, N., 2017. Corporate investment and changes in GAAP. Rev. Account. Stud. 22 (1),
the securities industry. September 2018. Available at: https://www.finra.org/sites/ 1–63.
default/files/2018_RegTech_Report.pdf (Accessed March 3, 2021). Stein, J.C., 2002. Information production and capital allocation: decentralized versus
FINRA. (2022) Industry snapshot. available at: https://www.finra.org/sites/default/f hierarchical firms. J. Financ. 57 (5), 1891–1921.
iles/2022-03/2022-industry-snapshot.pdf (Accessed February 28, 2023). Stuart, E.A., 2010. Matching methods for causal inference: a review and a look forward.
Feng, M., Li, C., McVay, S.E., 2009. Internal control and management guidance. Stat. Sci. 25 (1), 1 a review journal of the Institute of Mathematical Statistics.
J. Account. Econ. 48 (2–3), 190–209. Teece, D.J., 1986. Profiting from technological innovation: implications for integration,
Feng, M., Li, C., McVay, S.E., Skaife, H., 2015. Does ineffective internal control over collaboration, licensing and public policy. Res. Policy 15 (6), 285–305.
financial reporting affect a firm’s operations? Evidence from firms’ inventory Thomson Reuters. (2021). FinTech, RegTech and the role of compliance 2021. Available
management. Account. Rev. 90 (2), 529–557. at: https://www.thomsonreuters.com/en-us/posts/corporates/fintech-regtech-rep
Friedman, J., Liu, P., Troeger, C.E., Carter, A., Reiner, R.C., Barber, R.M., Gakidou, E., ort-2021/ (Accessed March 8, 2021).
2021. Predictive performance of international COVID-19 mortality forecasting Trebbi, F., Zhang, M.B., Simkovic, M., 2022. The Cost of Regulatory Compliance in the
models. Nat. Commun. 12 (1), 1–13. United States. Unpublished working paper. University of California, Berkeley,
Fuster, A., Plosser, M., Schnabl, P., Vickery, J., 2019. The role of technology in mortgage University of Southern California.
lending. Rev. Financ. Stud. 32 (5), 1854–1899. Tuzel, S., Zhang, M.B., 2021. Economic stimulus at the expense of routine-task jobs.
Gallemore, J., Labro, E., 2015. The importance of the internal information environment J. Financ. 76 (6), 3347–3399.
for tax avoidance. J. Account. Econ. 60 (1), 149–167.
15