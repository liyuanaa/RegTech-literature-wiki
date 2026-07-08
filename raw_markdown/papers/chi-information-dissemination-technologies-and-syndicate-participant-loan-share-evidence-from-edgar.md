Information Dissemination Technologies and Syndicate Participant
Loan Share: Evidence from EDGAR
Sabrina Chi Hengda Jin
California State University, Fullerton Texas A&M University
Simon Cui Edward Owens*
Saint Mary's College of California University of Utah
Karen Ton
Villanova University
June 2026
Abstract: Syndicated loan lead arrangers specialize in structuring loans and screening borrowers,
while participant lenders hold diversified credit risk. Efficient separation of roles requires
participant lenders to accept a relatively large loan share at loan inception. However, information
frictions between lead arrangers and participant lenders regarding borrower default risk can cause
participant lenders to require the lead arranger to retain a greater than optimal loan share, which
limits aggregate lending capacity and impedes efficient risk sharing. It is therefore important to
understand mechanisms that can reduce the information frictions between lead arrangers and
participant lenders. We study the role of information dissemination technologies using the SEC
EDGAR system as our setting. We find that participant lenders hold a larger aggregate share of a
syndicated loan after a borrower begins filing reports through EDGAR. We further find that
individual participant lenders heterogeneously search borrower EDGAR filings and that searches
are associated with larger individual participant lender loan shares. Cross-sectional analyses
corroborate our interpretation that the key mechanism is the mitigation of individual participant
lenders’ information frictions with the lead arranger. Overall, we provide novel evidence that
information dissemination technologies can facilitate more efficient risk sharing and capital
allocation in syndicated loan markets.
Keywords: information technologies; EDGAR; syndicated loans; individual participant lenders;
information asymmetry
JEL Classification: D82, D83, G21, M40
*Corresponding author: ed.owens@eccles.utah.edu
We thank Brad Badertscher, Jonathan Black, John Campbell, Ed deHaan, Peter Demerjian (discussant), John
Donovan, Al Ghosh, Sudarshan Jayaraman, Stephannie Larocque, Laurel Mazur (discussant), Terry Shevlin, Craig
Sisneros, Sang Woo Sohn, Matias Sokolowski, Oktay Urcan (discussant), Joanna Wu, Donny Zhao, Chenqi Zhu
(discussant), and seminar participants at City University of Hong Kong, Emory University, Georgia State University,
Indiana University, Oklahoma State University, Purdue University, Texas Tech University, UNC-Charlotte,
University of California Irvine, University of New South Wales, University of Notre Dame, University of Rochester,
Early Insights in Accounting Webinar, Western AAA Doctoral Student–Faculty Interchange, AAA Annual Meeting,
Conference on Financial Economics and Accounting, and Hawaii Accounting Research Conference for helpful
comments and suggestions. We also thank Mike Mauldin, former committee chairperson of the American Bankers
Association, for helpful discussions concerning institutional details within the syndicated loan market, and for access
to syndicated loan officers and confidential information memorandum from several banks.

1. Introduction
The U.S. syndicated loan market is an important source of financing, with total U.S.
syndicated lending reaching $2.4 trillion in 2023 (Barclay et al., 2024). Efficient operation of this
market requires separation of roles among banks—lead arrangers specialize in structuring loans
and screening borrowers, whereas participant lenders hold diversified credit risk. Information
frictions between lead arrangers and participant lenders regarding borrower default risk impede
this separation of responsibilities, because participant lenders respond by requiring lead arrangers
to retain larger than optimal loan shares at loan inception (e.g., Bushman et al., 2017). As a result,
aggregate lending capacity is diminished, and risks are not efficiently diversified. Accordingly, it
is important to understand mechanisms that can reduce these information frictions for syndicate
participant lenders. We examine the role of information dissemination technologies.
Technological advancements play an important role in capital markets by making it easier
to gather, interpret, and use financial information. Such technologies might seem to be of little
value in lending markets because many types of lenders communicate directly with borrowers and
can request private information (e.g., Goldstein et al., 2023). While this presumption may be true
for bilateral loans (i.e., a loan between a single lender and a single borrower) or lead arrangers in
syndicated loans (who directly contract with borrowers), it is less likely to be true for participant
lenders in syndicated loans. Relative to lead arrangers, participant lenders are less informed
because they do not have a direct relationship with the borrower. This motivates our investigation
of whether technology-based improvements in the dissemination of borrowers’ financial
1

information reduce information frictions between lead arrangers and syndicate participant lenders
and, in turn, affect loan share allocations at loan inception.1
In a syndicated loan, the lead arranger is the primary point of contact with the borrower
and is responsible for borrower screening (Sufi, 2007).2 Economic theory suggests that delegating
these responsibilities to the lead arranger is efficient because it reduces the costly duplication of
effort to collect borrower information and mitigates the free-rider problem in multiparty lending
arrangements (Leland and Pyle, 1977; Diamond, 1984). Under this arrangement, participant
lenders have limited direct contact with the borrower and are generally assumed to rely on the lead
arranger for information about borrower default risk (Ivashina, 2009; Amiram et al., 2017). The
lead arranger prepares and provides a “confidential information memorandum” (CIM, hereafter)
about the borrower to prospective participant lenders. In preparing the CIM, the lead arranger
typically summarizes the borrower’s financial information. The CIM generally does not contain
the borrower’s entire set of SEC filings, which include detailed disclosures in the 10-K, such as
footnotes, management discussion and analysis, and material contracts (see Appendix A).
Delegating borrower screening to the lead arranger introduces two information frictions
that can inhibit efficient loan share allocations: adverse selection and moral hazard (e.g., Ball et
al., 2008). Lead arrangers have preferential access to borrower information and typically earn an
upfront fee for syndicating the loan. These incentives create concerns that a lead arranger may
deliberately withhold unfavorable information about the borrower, i.e., the adverse selection
problem (e.g., Down et al., 2024), or fail to thoroughly screen the borrower, i.e., the moral hazard
1 Our interest is in the usefulness of these technologies to participant lenders during the syndication process. Our
study does not speak to the usefulness of these technologies for lead arrangers prior to participant lender involvement,
or for lead arrangers or participant lenders after loan inception (i.e., during the borrower monitoring phase). Those are
interesting questions that we leave for future research.
2 We use screening to refer to the ex ante evaluation of borrower default risk during the syndication process, whereas
monitoring refers to ex post oversight of borrower behavior after loan inception.
2

problem. These frictions introduce uncertainty about whether participant lenders observe all
default‑relevant borrower information (i.e., information risk), which can affect participation
decisions. The lead arranger generally acknowledges these risks and invites participant lenders to
independently acquire credit-relevant information about the borrower to supplement the CIM.
Advances in information dissemination technologies may lower participant lenders’ costs of
collecting additional information and help mitigate information frictions.
We study the SEC’s Electronic Data Gathering, Analysis, and Retrieval (EDGAR) system
as a significant development in information dissemination technology that reduces the cost of
accessing firm disclosures for capital market participants (e.g., Goldstein et al., 2023; Lai et al.,
2024).3 EDGAR provides an empirically compelling setting to examine how improved access to
public financial information may reduce information frictions between lead arrangers and
participant lenders. Its staggered implementation in the mid-1990s offers a plausibly exogenous
shock to the accessibility of borrower information. In addition, EDGAR log file data directly
capture participant lenders’ actual information acquisition behavior, offering a unique opportunity
to assess whether EDGAR usage is associated with syndicated loan share allocations.
Using stacked and traditional difference-in-differences designs around EDGAR’s
staggered implementation, we observe that participant lenders, in aggregate, hold larger shares of
loans issued after a borrower adopts EDGAR. This pattern is consistent with EDGAR reducing
participant lenders’ concerns about information frictions with the lead arranger by improving
access to borrower information. However, while the EDGAR implementation analyses provide
3 We do not intend to suggest that participant lenders rely exclusively on EDGAR filings, as there are numerous
alternative sources of information about a borrower. Rather, we focus on EDGAR as a proxy for an information
dissemination channel because it’s use is observable in our data, not because of its relative importance among
information sources.
3

evidence of aggregate effects, they do not provide direct evidence that these effects arise from
individual participant lenders’ use of borrower EDGAR filings.4
Accordingly, we next use EDGAR log data to examine the relationship between individual
participant lenders’ searches for borrower SEC filings during loan syndication periods (when
participant lenders make their participation decisions) and their subsequent loan share allocations
(i.e., the “individual participant lender search-share relation”). Holding borrower characteristics
(e.g. disclosure quality) and loan characteristics constant, we find a positive association between
an individual participant lender’s EDGAR search activity and its loan share at loan inception. We
further show that the relation between EDGAR searches and loan share is concentrated in searches
of current filings and 10-K/10-Q disclosures and is weaker when the 10-K is less readable.
To corroborate our interpretation that participant lenders’ use of EDGAR mitigates
information frictions in syndicated lending, we conduct a series of cross-sectional analyses to
examine whether the individual participant lender search-share relation varies in settings where
information frictions with the lead arranger are likely to be greater. First, we examine variation in
lead arranger experience (Sufi, 2007; Bushman & Wittenberg-Moerman, 2012; Bushman et al.,
2017). Next, we consider participant lender characteristics, such as loan materiality, portfolio
concentration, and lender size. Finally, we assess the borrower’s information environment, such
as equity analyst following, media coverage, and credit ratings availability. Consistent with our
expectations, we observe that the individual participant lender search-share relation is stronger
when the lead arranger has less experience or is less reputable, when the loan is more material to
the participant lender’s portfolio, when the participant lender is smaller, and when the borrower
4 For example, participant lenders’ moral hazard concerns could decline if they believe EDGAR makes it less costly
for the lead arranger to screen the borrower, even if participants themselves do not access the borrower’s EDGAR
filings.
4

operates in a relatively poor information environment. These patterns are consistent with
participant lenders relying more on EDGAR when information friction concerns are more severe.
We perform additional tests to ensure that our results are not sensitive to key aspects of our
research design and data structure. In a falsification test, we find, as expected, no association
between individual participant lender EDGAR searches and their loan share during the loan
documentation phase (i.e., the period after participant lenders have already made loan participation
decisions but before the loan is issued). Our results continue to hold when we exclude the financial
crisis period, loan amendments, and loans with overlapping syndication periods. We also find
consistent results in a subsample with data on historical ownership of IP addresses.
We make several contributions to the literature. First, we contribute to the literature that
examines factors affecting information frictions, and in turn, loan share allocations between lead
arrangers and syndicate participant lenders. Whereas prior studies provide evidence on factors that
increase these information frictions resulting in lower participant lender loan share (e.g., Lee and
Mullineaux, 2004; Sufi, 2007; Amiram et al., 2017), there is less evidence of specific mechanisms
used by participant lenders to resolve these information frictions and thereby facilitate more
efficient risk sharing and lending capacity in syndicated loan markets. Notably, our use of
EDGAR’s staggered implementation and web-log access data provides direct proxies for
participant lenders’ screening effort, which has historically been difficult to measure (e.g.
Gustafson et al., 2021).5 Accordingly, our identification strategy (e.g. measure and research
design) represents a meaningful step toward addressing this empirical challenge in the literature.
5 Gustafson et al. (2021) examine the association between lead arranger’s efforts of collecting borrowers’ information
for monitoring purposes (e.g., frequency of site visits) and various syndicated loan provisions. However, they do not
examine ex-ante screening efforts. Our identification strategy helps isolate the effect of participant lenders’ screening
efforts (e.g. their EDGAR searches of borrower SEC filings during the syndication period) on syndicated loan share
allocations.
5

Second, we add to the broad literature that examines how EDGAR—an information-
dissemination technology that reduces the cost of acquiring corporate disclosures—affects
financial markets (e.g., Gao & Huang, 2020) and the real economy (e.g., Goldstein et al., 2023;
Lai et al., 2024). We are the first to document a role for EDGAR in syndicated lending markets.
Whereas Goldstein et al. (2023) suggest EDGAR is not a valuable source of information for
debtholders in general, we provide evidence that EDGAR plays an important role for a specific
subset of less informed lenders—syndicate participant lenders. In doing so, we complement prior
studies on the usefulness of EDGAR for equity investors (e.g., Drake et al., 2015; Chen et al.,
2020; Drake et al., 2020; Gibbons et al., 2021; Crane et al., 2023).
Our study also provides evidence that challenges the conventional theory on the delegation
of information collection in multi-lender arrangements. Diamond (1984) predicts that participant
lenders rely on information provided by the lead arranger to avoid costly duplication of effort, and
this model is often used to characterize participant behavior (e.g., Ivashina, 2009, Amiram et al.,
2017). More broadly, prior literature emphasizes mechanisms that operate through the lead
arranger—such as retention and signaling (Leland and Pyle, 1977), delegated screening (Diamond,
1984), and reputation and relationship lending (Sufi, 2007). Our study shifts focus to how
participant lenders resolve information frictions. Our analysis of individual participant lenders’
EDGAR search behavior indicates that some participant lenders actively acquire public accounting
information to supplement information provided by the lead arranger. Importantly, these findings
suggest that a potential benefit of some duplication of lead arranger effort is that it helps facilitate
more efficient loan share allocations within lending syndicates.
6

2. Motivation and Hypothesis Development
2.1 SEC EDGAR background
The SEC introduced the EDGAR system to enhance public access to corporate financial
information and promote more informed participation in capital markets (SEC, 2006). Beginning
in 1993, public companies were required to submit their SEC filings electronically via EDGAR
under a three-year phase-in schedule. EDGAR compiles these filings in a publicly available
database, which increases the speed and reduces the cost of information acquisition.6
Studies exploiting EDGAR’s staggered implementation provide evidence that it improves
the informativeness of equity markets. Gao and Huang (2020) find that individual investors’ trades
become more informative about future stock returns following EDGAR implementation and that
sell-side analysts issue more frequent and more accurate earnings forecasts. Additionally,
Goldstein et al. (2023) and Lai et al. (2024) show that EDGAR implementation reduces the cost
of equity, leading to higher levels of corporate investment and greater investment efficiency,
respectively. Goldstein et al. (2023) also find that the implementation of EDGAR is associated
with an increase in firms’ equity financing but is not associated with firms’ net debt issuance.
Another strand of literature exploits EDGAR log file data, which captures information on
internet search traffic for SEC filings. These studies suggest that equity market participants search
EDGAR for information in a sophisticated manner. Investor information acquisition via EDGAR
is associated with improved price discovery (e.g., Drake et al., 2015; Chen et al., 2020; Drake et
al., 2020; Crane et al., 2023) and increased shareholder monitoring (Iliev et al., 2021). Relatedly,
analysts who acquire more information from EDGAR issue more accurate earnings forecasts
6 Prior to 1993, paper filings could only be accessed in one of three public reference rooms located in Washington
DC, New York, or Chicago (Goldstein et al., 2023). As such, the costs of acquiring financial information were
substantial before the introduction of EDGAR.
7

(Gibbons et al., 2021). In summary, whether examining the staggered implementation of EDGAR
in the 1990s or analyzing the EDGAR log file data, prior studies consistently show that equity
market participants acquire public information via EDGAR to reduce information uncertainty. We
extend the literature by examining EDGAR’s role in lending markets.
2.2 Loan syndication background
A loan syndicate consists of lead arrangers and participant lenders. The lead arranger
establishes and maintains the relationship with the borrower and is responsible for screening the
borrower, negotiating the agreement, providing information about the borrower to potential
participant lenders, coordinating documentation and closing, funding advances, administering
repayments, allocating shares to participant lenders, and monitoring the borrower after inception
(e.g., Dennis & Mullineaux, 2000; Sufi, 2007; Dagostino et al., 2023).7 Lead arrangers have
incentives to successfully syndicate loans because they typically collect an upfront fee from the
borrower for arranging and managing the syndicated loan (e.g. Office of the Comptroller of the
Currency, 2008; Sufi, 2007). The syndication process consists of three distinct periods prior to
loan inception: 1) contracting, 2) syndication, and 3) documentation (e.g., Rhodes, 2000; Murfin,
2012; Loan Market Association, 2018).
The contracting period begins with the borrower identifying and selecting the lead
arranger. The lead arranger conducts due diligence and signs a mandate with the borrower
(Ivashina & Sun, 2011). This mandate is a preliminary loan agreement that outlines terms such as
the loan amount, interest rate range, covenants, fees, and collateral (Sufi, 2007). The lead arranger
then prepares a CIM that summarizes the proposed transaction and provides details on the
7 A comprehensive discussion of the loan syndication process is provided in Sufi (2007), the Loan Syndications and
Trading Association’s (LSTA) handbook of loan syndications and trading (2007, 2022), and S&P Capital IQ’s
syndicated loan primer (2014; 2016). We refer interested readers to these sources for further detail and summarize the
key points here for context.
8

borrower’s industry, financials, and management team (e.g., Loan Syndications and Trading
Association, 2007; PNC Financial Services Group, Inc., 2016). The CIM typically includes a
disclaimer that it may not contain all credit-relevant information and recommends that each
potential participant lender conduct additional investigations of the borrower as needed.8
Appendix A provides excerpts of a representative CIM obtained from banking industry contacts.
While the CIM contains financial information, it generally includes only a subset of the
information available in the borrower’s full SEC filings. Beyond audited financial statements, SEC
filings include other useful information such as risk factors, material contracts, legal proceedings,
MD&A, footnote disclosures, and governance and compensation information.
At the beginning of the syndication period, the lead arranger distributes the CIM to
potential participant lenders along with invitations for loan share commitments. Often, the lead
arranger will host a meeting or conference call to provide potential participant lenders an
opportunity to interact with the borrower’s management team and learn more about the potential
loan (e.g. Loan Syndications and Trading Association, 2007, 180–181; Ivashina & Sun, 2011;
PNC Financial Services Group, Inc., 2016; S&P Global Market Intelligence, 2016). However,
contact between participants and the borrower is limited relative to the contact between the lead
arranger and the borrower (Sufi, 2007), which exacerbates information frictions with the lead
arranger. During this phase, potential participants evaluate the loan proposal and make share
participation decisions (Office of the Comptroller of the Currency, 2020).
After receiving and reviewing loan share commitments from participant lenders who wish
to join the syndicate, the lead arranger finalizes the loan share allocations and distributes the credit
agreement to all syndicate participant lenders (PNC Financial Services Group, Inc., 2016). This
8 Litigation by participants is rare because loan agreements typically limit the lead bank’s liability, and syndicated
loans are not regulated by the Securities Act of 1933 (Ivashina, 2009).
9

begins the documentation period. Once all parties have signed the agreement, the loan is closed
and funded. The final terms are documented in detailed credit and security agreements (S&P
Global Market Intelligence, 2016).
2.3 Information frictions between lead arrangers and syndicate participants
A key issue in the syndicated loan market is inefficient lead arranger loan share retention,
which arises from two information frictions between the lead arranger and participant lenders:
moral hazard and adverse selection. Moral hazard concerns arise when lead arrangers shirk in
performing due diligence on the borrower (e.g., Sufi, 2007; Ball et al., 2008) and thus fail to
identify all default-risk-relevant information about the borrower. Because much of the loan
exposure is passed on to participant lenders, the lead arranger does not bear the full consequences
of such shirking. Adverse selection concerns arise when the lead arranger can exploit their private
information advantage by concealing unfavorable borrower information or by retaining larger
shares of high-quality loans while offloading lower-quality ones (e.g., Down et al., 2024). While
moral hazard and adverse selection are conceptually distinct, both produce the same informational
outcome for participant lenders: uncertainty about whether the information set provided by the
lead arranger is complete and representative with respect to borrower default risk. The literature
refers to this uncertainty as “information risk” (e.g., Barry & Brown, 1985; Bharath et al., 2008).
Prior literature documents that participant lenders respond to these information frictions by
accepting a smaller share of the loan, thereby requiring lead arrangers to retain a larger share of
the loan (Holmstrom & Tirole, 1997; Dennis & Mullineaux 2000; Sufi, 2007; Ivashina, 2009;
Bushman et al., 2017).9 Whereas prior studies focus on how lead arrangers mitigate these frictions
9 According to Ivashina (2009, p. 304), “loan amount and other non-pricing features—such as maturity, collateral, and
covenants—are fixed before the syndication process.” Ivashina and Sun (2011, p. 506) also find that loan spread
adjustments are relatively infrequent prior to loan closure in syndicated loan bank tranches.
10

through retention and incentive alignment (e.g., Sufi 2007), we shift the focus to participant lenders
and examine whether they can independently mitigate information risk by directly accessing
borrower disclosures through EDGAR.
2.4 Hypothesis development
EDGAR use by participant lenders can affect their willingness to accept loan share through
two channels: (1) borrower default risk estimates, and (2) information risk regarding those
borrower default risk estimates. Through the first channel, relative to the information provided by
the lead arranger, EDGAR searches may uncover (a) new favorable borrower information that
decreases default risk estimates, (b) new unfavorable borrower information that increases default
risk estimates, or (c) no new borrower information, leaving borrower default risk estimates
unchanged. Considering this first channel, ceteris paribus, these outcomes are expected to lead to
(a) increased participant lender loan share, (b) decreased participant lender loan share, and (c) no
effect on participant lender loan share, respectively.
We next incorporate the second channel, which relates to information risk. Participant
lenders do not know whether the lead arranger has omitted default-risk-relevant information, either
due to insufficient screening or deliberate withholding of known information. This uncertainty
about potential missing information is the primary friction that leads participant lenders to accept
less than an otherwise efficient loan share. Regardless of which of the three EDGAR search
outcomes (i.e., new favorable, new unfavorable, or no new borrower information) is realized,
acquiring borrower EDGAR filings reduces this information risk by lowering the likelihood that
participant lenders are unaware of relevant default-risk-relevant borrower information.
Importantly, a reduction in information risk occurs even if EDGAR searches do not reveal any
new default‑risk‑relevant borrower information beyond what is provided by the lead arranger. In
11

other words, if EDGAR searches merely convey reassurance that the lead arranger provided all
material borrower information, information risk is reduced.
Combining these two channels leads to the following predictions. In case (a), where
EDGAR searches uncover new favorable borrower information, the two channels reinforce each
other—default risk estimates and information risk both decrease—leading to a positive association
between participant lender EDGAR searches and participant lender loan share. In case (b), where
EDGAR searches uncover new unfavorable borrower information, the two channels work in
opposite directions—default risk estimates increase while information risk decreases—so the net
effect depends on their relative magnitudes.10 As such, we do not predict the sign of this net effect.
In case (c), where EDGAR searches uncover no new borrower information, default risk estimates
are unchanged while there is a decrease in information risk—leading to a positive association
between participant lender EDGAR searches and participant lender loan share.
On the other hand, EDGAR may not affect participant lenders’ participation decisions for
several reasons. First, participant lenders may obtain supplemental borrower information from
non-EDGAR sources. Second, participant lenders may search borrowers’ EDGAR filings but may
not use the information in lending decisions due to significant integration costs (e.g., Blankespoor
et al., 2020). Third, participant lenders may primarily rely on information provided by the lead
arranger for borrower credit evaluation, as commonly assumed in the literature (e.g. Diamond,
1984; Ivashina, 2009; Amiram et al., 2017).11 Finally, incentives to screen may be weak due to the
rise of institutional investors and the increased use of loan securitization (e.g., Wang & Xia, 2014;
10 It is possible that if unfavorable borrower information increases default risk estimates beyond a certain threshold, a
participant lender may choose not to participate in the loan rather than adjust its loan share. Because this decision is
unobservable in the data, our analyses are conditional on participant lenders remaining in the deal.
11 Diamond’s (1984) theory suggests that EDGAR would not affect syndicated loan share allocations because
participant lenders rely on information provided by lead arrangers and do not conduct an independent search.
12

Bozanic et al., 2018; Lin et al., 2024). If participant lenders expect to offload their loan positions
shortly after inception, they may be less concerned with evaluating borrower credit quality or
resolving information frictions with lead arrangers. In these settings, EDGAR is unlikely to affect
loan share allocations and we would expect no association between participant lenders’ EDGAR
searches and loan shares.
Accordingly, the association between participant lenders’ EDGAR searches and loan share
is an empirical question. We state our hypothesis in null form:
H1: EDGAR use by participant lenders does not affect loan share allocations between the lead
arranger and syndicate participant lenders.
We test this hypothesis using two settings: (1) EDGAR’s staggered implementation, which
provides a plausibly exogenous shock to the accessibility of borrowers’ SEC filings, and (2)
participant lenders’ actual acquisition of borrower EDGAR filings using EDGAR log file data.
3. EDGAR Implementation and Participant Loan Share
We exploit the staggered rollout of EDGAR across public firms to estimate changes in loan
share allocations using difference‑in‑differences (DiD) designs. Given recent research highlighting
potential biases in staggered difference-in-differences designs (e.g., Baker et al., 2022), we employ
two complementary approaches —a stacked DiD and traditional DiD—to assess the impact of
EDGAR implementation on participant loan share.
3.1 Data and sample
We identify firms’ EDGAR implementation using the phase-in schedule outlined in SEC
Release No. 33-6977, following prior literature (e.g., Gao & Huang, 2020). The EDGAR rollout
began in April 1993 and concluded in May 1996, as detailed in Table 1, Panel A. A total of 10,460
registrants were subject to EDGAR implementation. Our treated sample includes 596 public firms
13

that obtained syndicated loans during this period. Our sample period spans 1990 through 1999,
covering three years before and after the first and last EDGAR adoption cohorts, respectively.
Because all public firms eventually adopt EDGAR—albeit at different times—we use private firms
with syndicated loans from DealScan as a control group to strengthen identification.12
We obtain syndicated loan data from DealScan, which identifies lead arrangers, individual
participant lenders, and each lender’s share of the loan. The primary unit of observation in
DealScan is a loan “facility.” A single loan agreement (referred to as the loan “package”) between
the borrower and the syndicate can include multiple facilities. Each facility within a package can
have different pricing characteristics and share allocations.
3.2 Stacked difference-in-differences
To assess the impact of EDGAR implementation on syndicated loan share allocations, we
employ a stacked difference-in-differences (DiD) design following prior studies (e.g., Baker et al.,
2022; Chang et al., 2023; Goldstein et al., 2023). We construct ten cohorts based on the ten dates
in the phase-in schedule. For each cohort, public firms that obtain a loan are treated firms, while
private firms that obtain loans are control firms. Because private firms never adopt EDGAR, they
provide a stable counterfactual and allow us to avoid including previously treated or not-yet-treated
observations in the control group.
Each cohort-specific subsample includes a six-year event window: three years before and
three years after the cohort’s EDGAR adoption date. These subsamples are then stacked to form
the combined dataset used for estimation. The final sample contains 25,779 cohort-borrower-
facility-level observations. Table 1, Panel B presents descriptive statistics for the key variables in
12 We identify private firms as those firms in DealScan without a valid ticker symbol.
14

this analysis. On average, a syndicated loan in this sample has approximately four lead arrangers
and six participants.13 The mean aggregate share held by participant lenders is 45.49%.
Using this dataset, we estimate the following model:
AggPartShare =γ +γEDGAR +LoanControls +Cohort×FirmFE
f 0 1 f f
+Cohort×LoanTypeFE+Cohort×LoanPurposeFE (1)
+Cohort×YearQuarterFE+ε .
f
AggPartShare, represents the aggregate shares held by participant lenders in loan facility f. Our
f
key variable of interest, EDGAR, is an indicator equal to one if the loan facility for a public firm
f
in the treatment group originates after the firm’s EDGAR adoption date, and zero otherwise. An
insignificant γ coefficient would be consistent with theoretical predictions (Diamond, 1984),
1
suggesting that EDGAR has no effect on syndicate loan share allocations because participant
lenders rely primarily on the lead arranger for borrower screening or have limited incentives for
independent screening. A positive (negative) γ coefficient would indicate that participant lenders,
1
in aggregate, hold more (less) loan share in loans originating after a borrower implements EDGAR.
We include a set of loan facility-specific control variables: facility amount (FacilityAmt),
f
loan maturity (Maturity), an indicator for whether the loan is collateralized (Secured), loan spread
f f
(Spread), and number of covenants (NCovenants). All continuous variables are winsorized at the
f f
1st and 99th percentiles. Detailed variable definitions are provided in Appendix B. Following
Baker et al. (2022), we incorporate cohort-specific fixed effects, including cohort-firm, cohort-
loan type, cohort-loan purpose, and cohort-year-quarter fixed effects. Standard errors are clustered
at the borrower level to account for within-firm correlation.
13 It is common for syndicates to have multiple lead arrangers, where each is responsible for different administrative
tasks during loan syndication (e.g., François & Missonier-Piera, 2007).
15

Table 2, Column (1) presents the results from estimating Eq. (1). The coefficient on
EDGAR is significantly positive (coeff. est. 4.698; t-stat 1.97). This implies that, relative to private
f
borrowers, participant lenders’ collective loan share increases by 4.698 percentage points after a
borrower adopts EDGAR. This result is consistent with EDGAR reducing information frictions
between participant lenders and lead arrangers.14
A key assumption of the difference-in-differences design is that treated and control groups
follow similar trends prior to treatment. To assess this, we follow Amiram et al. (2017) and
examine trends in our outcome variable immediately before EDGAR adoption. We modify Eq. (1)
by introducing an indicator variable, LastLoanPreEDGARPublic, which equals one if a loan
f
facility is the last one originated for a public borrower before EDGAR adoption, and zero otherwise.
The associated coefficient captures whether loan outcomes differ systematically between a public
borrower’s last pre-EDGAR loan and its earlier pre-EDGAR loans, with a significant coefficient
indicating a pre-existing trend. Table 2, Panel A, Column (2) shows that the coefficient is
statistically insignificant, which supports the validity of the parallel trends assumption. Finally, to
account for differences across lead arrangers, we include cohort-lead arranger fixed effects in
Table 2, Panel A, Column (3).15 Our results remain robust with this specification.
14 Although loan share is the primary outcome that varies during syndication, loan spread may also fluctuate within a
relatively narrow range (Ivashina, 2009). While banks can adjust the spread before a loan is closed, Ivashina and Sun
(2011) document that spread adjustments occur in only about 10% of bank tranches. To examine whether our results
reflect a trade-off in loan terms, we re-estimate Equation (1) using loan spread (Spread) as the dependent variable. In
f
untabulated results, we do not find a significant association between EDGAR implementation and loan spread. This
suggests that participant lenders are not taking a larger share of the loan in exchange for a higher loan spread when
borrowers are perceived as riskier (e.g., Sufi, 2007; Ivashina, 2009). We also find no association between participant
lenders’ EDGAR search activity and the number of covenants or upfront fees, consistent with these terms being
determined prior to syndication.
15 To designate a lead arranger for each loan facility, we follow Bharath et al. (2007) by identifying the institution
holding the largest share of the loan as the lead arranger. If multiple arrangers hold equal shares, we designate the
administrative agent as the lead. Facilities for which a lead arranger cannot be clearly determined are excluded from
analyses that include lead arranger fixed effects.
16

3.3 Traditional difference-in-differences
Although the stacked DiD design allows us to account for staggered adoption, it may be
susceptible to period-specific shocks that coincide with the EDGAR phase-in window. To mitigate
this concern, we implement a traditional DiD approach following Dambra et al. (2024). In this
specification, we exclude all loan facilities originating between 1993Q2 and 1996Q2 (the period
during which EDGAR was gradually rolled out). We then compare loans for public versus private
firms across two distinct windows: the pre-EDGAR period (1990Q1 – 1993Q1) and the post-
implementation period (1996Q3 – 1999Q4). We estimate the following model:
AggPartShare =γ +γEDGAR +LoanControls +FirmFE+LoanTypeFE
f 0 1 f f
(2)
+LoanPurposeFE+YearQuarterFE+ε .
f
As shown in Table 2, Panel B, we find a significantly positive coefficient on EDGAR, indicating
that participant lenders, in aggregate, hold a larger share in loans to public firms relative to private
firms following full EDGAR implementation.
3.4 Summary
While these findings are consistent with participant lenders using EDGAR filings to
mitigate information frictions with the lead arranger, we acknowledge potential alternative
mechanisms discussed in prior literature. For example, EDGAR may simultaneously alter both the
dissemination and the underlying quality of borrower disclosures (e.g., Goldstein et al., 2023).16
In addition, the availability of EDGAR may discipline lead arrangers’ behavior, reducing
incentives to withhold information or to shirk in screening. In these cases, participant lenders may
16 In examining the effect of EDGAR on equity markets, Goldstein et al. (2023, p. 1705) caveat that “the increased
timeliness and reduced costs of accessing firm disclosures might alter managers’ reporting incentives (by enhancing
investor monitoring and/or increasing capital market pressure) and affect firms’ disclosure quality. Thus, the EDGAR
implementation shock may represent changes to information dissemination and disclosure quality at the same time.
This possibility adds nuance to the interpretation of our results but does not change our inference that the documented
real effects of the EDGAR shock are due to a reduction in investors’ costs of accessing corporate filings.”
17

have fewer concerns about moral hazard and adverse selection even without directly relying on
EDGAR. We therefore turn to an analysis based on participant lenders’ actual EDGAR usage to
better identify the mechanism.
4. Acquisition of EDGAR Filings and Participant Loan Share
4.1 EDGAR log files overview
The SEC provides a publicly available web server log file that records the IP address of
each EDGAR search request, which has enabled researchers to study the demand for SEC filings
by market participants (e.g., Drake et al., 2015). We use the EDGAR log files to identify instances
where individual participant lenders accessed borrower SEC filings.
The EDGAR log file data include a count of SEC filings searched by users. Each log entry
contains the following: (1) the IP address of the requesting user, with the first three octets of the
IP address visible and the fourth octet masked with three unique letters (i.e., 68.4.102.bdc); (2) the
date and time of the request; (3) the Central Index Key (CIK) of the filing company; (4) the
accession number of the document requested; and (5) the SEC filing date. We use the CIK to
identify borrower firms and match each accession number to the Master Index File to identify the
SEC filing requested.17 We remove log entries corresponding to indices and images to avoid
duplicate requests (e.g., Drake et al., 2015; Loughran & McDonald, 2017). We also remove
observations from IP addresses with more than 50 filing requests per day because these are likely
generated by automated web crawlers (Loughran & McDonald, 2017).
4.2 Research design
We examine whether participant lenders’ EDGAR searches of borrowers’ SEC filings
during the syndication period (i.e., the period during which participant lenders evaluate the loan
17 CIK lookup is available at https://www.sec.gov/edgar/searchedgar/cik.htm. The EDGAR Master Index File is
available at https://www.sec.gov/Archives/edgar/full-index/.
18

opportunity) are associated with loan share allocations. Practitioners estimate that the typical
duration between the lead arranger’s mandate date and loan issuance date is approximately two
months (Rhodes, 2000), while academic studies often assume a syndication period closer to three
months (e.g., Murfin, 2012). The documentation period (i.e., the period after loan share
commitments have been finalized) is typically around 30 days, based on the Loan Market
Association’s (2018) recommended timeline. Accordingly, we define the syndication period as
spanning 31–90 days prior to loan issuance, and the documentation period as spanning 1–30 days
prior. Figure 1 illustrates this loan syndication timeline.
4.2.1 Facility-level analysis
We begin by examining whether the aggregate volume of EDGAR searches by participant
lenders is associated with aggregate participant lender loan share. Specifically, we estimate the
following regression at the loan facility level:
AggPartShare =α +αAggESV +BorrowerControls +LoanControls +FE+ε , (3)
f 0 1 f f f f
where AggPartShare is the aggregate shares held by participant lenders in loan facility f. Our key
f
variable of interest, AggESV, is the natural logarithm of one plus the total number of EDGAR
f
searches conducted by all participant lenders for the borrower’s filings during the loan syndication
period. Based on the EDGAR implementation results, we expect α to be positive, which would
1
indicate that participant lenders’ information acquisition via EDGAR is associated with larger
aggregate participant lender share at loan inception.
We obtain borrower data from Compustat and CRSP. BorrowerControls is a vector of
borrower-specific characteristics based on the borrower’s most recent annual report prior to loan
inception. These include size (Size), return on assets (ROA), leverage (Leverage), book-to-market
f f f
19

(BtM), asset tangibility (Tangibility), and default probability (BSMProb). The model includes
f f f
various fixed effects, and standard errors are clustered at the borrower level.
4.2.2 Facility-participant-level analysis
We next examine whether an individual participant lender’s EDGAR search activity is
positively associated with the lender’s share of the syndicated loan at loan inception. We estimate
the following regression at the facility-participant level:
PartShare =β +βESV +SyndicateControls +BorrowerControls
p,f 0 1 p,f p,f f
(4)
+LoanControls +FixEffs+ε .
f p,f
PartShare represents individual participant lender p’s share of loan facility f. ESV , our key
p,f p,f
variable of interest, is the natural logarithm of one plus the number of EDGAR searches conducted
by participant lender p for the borrower’s SEC filings during the syndication period.18
We also control for syndicate-specific characteristics (SyndicateControls ) that may
p,f
mitigate information frictions between the lead arranger and participant lenders. These controls
include the geographical distance between the lead arranger and a participant lender
(SameCountry ) and whether the lead arranger and participant lender have had a prior lending
p,f
relationship within the past year (LeadParRelation ). In addition, because prior relationships
p,f
between participant lenders and borrowers significantly increase the likelihood of participation
(Sufi, 2007), we include an indicator for whether the participant lender has an existing lending
relationship with the borrower (BorrowerParRelation ). We include borrower and loan controls,
p,f
fixed effects, and cluster standard errors at the borrower level.
18 We re-estimate our analyses considering alternate definitions of the syndication period window in Section 4.6.
20

4.3 Data and sample
4.3.1 Sample construction
We first identify individual participant lenders’ IP address ranges and match them to the
EDGAR log data. Due to the intensity of data collection and manual verification, we focus on the
top 150 lenders in DealScan. For each lender, we manually search for IP address ranges using the
institution’s name and website via the myip.ms database. We are not able to identify IP ranges for
some non-U.S. banks and lenders that use proxy servers to mask their identities. To identify
EDGAR search activity, we match the lender IP ranges to the first three octets of IP addresses
recorded in the EDGAR log files. Importantly, we only retain participant lenders that exhibit
EDGAR search activity during the sample period. Thus, each lender in our sample uses EDGAR
to access at least one borrower SEC filing during our sample period. This empirical choice ensures
that our sample captures active EDGAR users only and helps mitigate concerns that bank-specific
preferences affect the choice of information sources used to acquire information about borrowers.
Our final sample consists of 78 participant lenders with EDGAR search activity. These
lenders are involved in 80.2% of the syndicated loan facilities recorded in DealScan during our
sample period. We further require each facility to have non-missing share data for at least two
participant lenders, which allows us to include facility fixed effects for identification. The EDGAR
log file sample begins in January 2004, because SEC filing requests were sparse in 2003 (Loughran
& McDonald, 2017). Our DealScan sample begins in April 2004 to ensure coverage of EDGAR
search activity during the 90 days prior to loan inception.19 The sample ends in June 2017, when
19 The SEC acknowledges that log file data between September 24, 2005, and May 10, 2006, are either missing or
corrupt (e.g., Loughran & McDonald, 2017). Because we use a 90-day search window, we exclude loan facilities that
originated between September 24, 2005, and August 10, 2006.
21

the SEC stopped updating EDGAR log data with users’ IP addresses. This process yields a sample
of 13,999 participant-facility observations across 2,703 unique loan facilities.
4.3.2 EDGAR search behavior
Table 3 presents the distribution of SEC filings searched by participant lenders during the
syndication and documentation periods. Panel A shows that participant lender EDGAR searches
are concentrated on SEC filings related to financial reporting and current events. Specifically,
participant lenders search for annual 10-K (41%), quarterly 10-Q (29%), and 8-K (17%) filings
more frequently than other types of SEC filings during the syndication period.20 These patterns
suggest that lenders focus on financial disclosures when evaluating loan opportunities.
Interestingly, the overall search frequency during the 30-day documentation period is similar to
that during the 60-day syndication period. However, we do not expect searches conducted during
the documentation period to be associated with loan share allocations because loan share decisions
are typically finalized prior to this stage. Panel B shows that participant lenders overwhelmingly
search for current SEC filings more often than historical filings (78% and 22%, respectively),
consistent with lenders seeking up-to-date information to assess the loan.
Panel C reports that approximately 16% of individual participant lenders conduct EDGAR
searches for SEC filings during syndication periods. This indicates that while all participant
lenders in our sample use EDGAR at least once during the sample period, the majority do not
engage in search activity for most loan observations. This pattern is consistent with Diamond’s
(1984) theoretical prediction that it can be costly for participant lenders to duplicate lead arranger
efforts. Although EDGAR reduces the cost of acquiring borrower SEC filings, integration costs
20 Compared to participant lenders’ EDGAR searches, EDGAR searches by all users are more evenly distributed
across filings. Table 2 Panel B in Drake et al. (2015) shows that the most searched filings include Form 10-K (21%),
Form 10-Q (16%), Form 8-K (19%), and Form 4 (9%).
22

(i.e., processing and interpreting the information) are nontrivial (e.g., Gomez, 2024). As a result,
participant lenders must assess whether the benefits of acquiring additional borrower information
via EDGAR outweigh the costs on a case-by-case basis. Among the loan observations with non-
zero search activity, individual participant lenders most frequently conduct one to two searches of
borrower SEC filings during the syndication period.
4.3.3 Descriptive statistics
We present descriptive statistics in Table 4. On average, a syndicate consists of
approximately three lead arrangers and 13 participant lenders. The mean (median) aggregate
participant lenders’ share of the loan (AggPartShare) is 63.41% (66.00%). Participant lenders in
f
aggregate conduct an average of 4.78 EDGAR searches per facility during the syndication period
(AggESV). 21 At the individual level, the mean (median) participant lender’s loan share
f
(PartShare ) is 5.66% (5.00%), and the average number of EDGAR searches per participant is
p,f
0.82 borrower SEC filings per facility during the syndication period (ESV ).22 The average
p,f
(median) interest rate spread is 149.4 (140) basis points.
4.4 Empirical results
4.4.1 Facility-level analysis
Table 5 presents the results from estimating Eq. (3) using three different fixed-effect
structures. Column (1) includes industry and year fixed effects. Column (2) adds loan type and
loan purpose fixed effects. Column (3) further incorporates lead arranger fixed effect. Across all
specifications, the coefficient on AggESV is significantly positive, indicating that aggregate
f
21 AggESV and ESV in Table 4 are the count of EDGAR searches during the syndication period. We use the natural
f p,f
logarithms of one plus the count of EDGAR searches in our regression analyses.
22 Because the bank IP range captures EDGAR searches by the entire bank, it is possible that ESV captures EDGAR
search activity from both the commercial bank and investment bank divisions. Any activity from the investment bank
division introduces measurement error into ESV and would bias against finding an association between EDGAR
searches and loan share.
23

EDGAR search volume by participant lenders during the syndication period is associated with a
higher share of the loan held by these lenders.23 We focus on Column (1) to gauge economic
significance: a one-standard-deviation increase in aggregate participant lenders’ EDGAR search
volume corresponds to a 3.8% increase in the aggregate participant loan share relative to the
mean.24 This positive association is consistent with the evidence in Section 3 and suggests that
participant lenders’ information acquisition via EDGAR is associated with higher loan share.25
4.4.2 Facility-participant-level analysis
Table 6, Panel A reports the results from estimating Eq. (4), which examines the
relationship between individual participant lenders’ EDGAR search activity and their respective
loan shares. Column (1) reports an OLS specification that includes borrower and loan
characteristics along with industry and year fixed effects.
Column (2) reports the second stage of a two-stage least squares (2SLS) approach. The
instrumental variable is the interaction between borrower complexity prior to loan inception (Dong
et al., 2016) and the geographic proximity between lead banks and participant lenders (Agarwal &
Hauswald, 2010).26 This instrument is motivated by the intuition that participant lenders are more
likely to acquire information via EDGAR when complex borrowers are located farther from
lenders, making private evaluation more costly. We measure borrower complexity using the
number of business segments reported 365 days prior to loan inception (#Segment), and we
f
23 We also find a significantly positive relation between aggregate participant EDGAR search activity and aggregate
participant share at the package level (untabulated). These results are qualitatively similar to the facility-level findings.
24 We calculate the economic magnitude by multiplying the coefficient on AggESV (2.006) from Table 5, Column (1)
f
by the standard deviation of AggESV (1.199) in natural logarithm (untabulated), and dividing the result by the sample
f
mean of AggPartShare (63.406) from Table 4. This magnitude is comparable to the 5.3% reduction in lead arranger
f
loan share associated with positive media sentiment documented by Bushman et al. (2017).
25 We also examine whether aggregate EDGAR search volume by participant lenders is associated with loan spread
by replacing AggPartShare in Eq. (3) with loan spread (Spread). We do not find a significant association between
f f
aggregate EDGAR search volume and loan spread (untabulated).
26 We thank an anonymous referee for this suggestion.
24

measure geographic proximity using an indicator for whether the participant lender and lead bank
are headquartered in the same country (SameCountry ). The first-stage regression includes the
p,f
interaction term between #Segment and SameCountry , as well as their main effects.27
f p,f
Column (3) returns to the OLS specification and includes facility and year fixed effects,
which absorb all borrower-level, loan-level, and lead arranger-level characteristics that do not vary
within a facility (e.g., borrower’s disclosure quality, borrower’s capital structure, and lead
arranger’s relationship with the borrower). Importantly, because the lead arranger’s information
acquisition activity is constant within a facility, the inclusion of facility fixed effects accounts for
any EDGAR searches conducted by the lead arranger, holding these constant across participant
lenders. This specification compares participant lenders within the same facility who differ in their
EDGAR search activity, allowing for a more direct test of whether the observed effects operate
through participant lenders’ information acquisition behavior.
Column (4) adds participant lender fixed effects to control for lender-specific
characteristics, and Column (5) further incorporates lead arranger fixed effects to control for lead
arranger-specific characteristics. Because facility fixed effects already absorb all borrower and
loan characteristics, these variables are not separately identified in Columns (3) through (5).
Across all specifications, we find a positive and significant relation between ESV and
p,f
PartShare , which suggests that an individual participant lender that conducts more EDGAR
p,f
searches of borrower SEC filings during the syndication period tends to hold a larger share of the
loan.28 We focus on column (1) to gauge economic significance: a one-standard-deviation increase
27 The instrument is statistically strong, with a partial F-statistic of 236.60, and shows no evidence of over-
identification (Hansen J-statistic = 1.46, p =0.48).
28 In untabulated analyses, our results are robust to using an indicator for EDGAR search activity, defined as one if
the participant lender searched borrower accounting reports during the syndication period, and zero otherwise. Further,
when we use separate indicators for one to two searches versus three or more searches, both coefficients are
significantly positive and not statistically different from each other.
25

in an individual participant lender’s EDGAR search volume corresponds to a 2.76% increase in
loan share relative to the mean.29 We find a similar relation between individual participant loan
shares and control variables documented by prior literature. For example, BorrowerParRelation is
significantly and positively associated with participant loan share, indicating that pre-existing
relationships between participant lender and borrower facilitate greater capital provision.
Table 6, Panel B explores whether EDGAR searches for various types of SEC filings are
differentially associated with loan share allocations. First, we decompose ESV into searches for
p,f
current (ESV_Curr ) and historical (ESV_Hist ) SEC filings, defined respectively as reports filed
p,f p,f
within 360 days and more than 360 days prior to the search date (Drake et al., 2016). Column (1)
shows that the positive relation between EDGAR searches and loan share is concentrated in
searches for current SEC filings, consistent with more recent borrower information being more
informative in mitigating information frictions with the lead arranger. This differs from Drake et
al. (2016) who document that EDGAR activity is often concentrated in historical accounting
reports (the average downloaded report is 398 days old). Next, we decompose ESV into searches
p,f
for 10-K and 10-Q filings (ESV_10X ) and all other filing types (ESV_Non10X ). Column (2)
p,f p,f
shows that the individual participant lender search-share relation is concentrated in searches for
10-Ks and 10-Qs.
Finally, we examine whether EDGAR searches are more informative for participant
lenders when financial disclosures are easier to read, as greater readability lowers processing costs
29 We calculate the economic magnitude by multiplying the coefficient on ESV (0.250) in Table 6, Panel A, Column
p,f
(1) by the standard deviation of ESV (0.627) in natural logarithm (untabulated), and dividing the result by the sample
p,f
mean of PartShare (5.663) from Table 4. To provide a more direct interpretation, we estimate a specification using
p,f
the unlogged EDGAR search volume and find that a single EDGAR search is associated with a 0.053 percentage point
increase in a participant lender’s loan share, corresponding to approximately a $150,000 increase in the amount lent.
While the mechanical cost of accessing EDGAR is minimal, the primary economic cost of EDGAR searches stems
from integrating the information into lending decisions. Prior work highlights that information integration costs can
be substantial even when acquisition costs are low (e.g., Blankespoor et al., 2020). Taken together, these estimates
suggest that modest search activity can have economically meaningful effects on loan share allocations.
26

and makes it easier for participant lenders to assess borrower default risk. Accordingly, we expect
a stronger relationship between participant lenders’ EDGAR searches and loan share when 10-K
readability is high. We measure 10-K readability using the Bog index (Bog) of the borrower’s 10-
f
K filed prior to loan inception, where a higher Bog index indicates lower readability (Bonsall et
al., 2017).30 As reported in Table 6, Panel B, column (3), the interaction of ESV with Bog is
p,f f
negative and statistically significant (estimated using an interaction specification as presented in
Eq. 5), suggesting that participant lenders rely less on EDGAR when the borrower’s 10-K is harder
to read.
4.5 Cross-sectional analyses
Our results suggest that EDGAR is a useful resource for syndicate participant lenders in
mitigating information frictions with the lead arranger, which enables more efficient loan share
allocations. To corroborate this interpretation, we examine whether the relation between
participant lender loan share and EDGAR search activity varies with proxies for information
frictions between participant lenders and the lead arranger. Specifically, we estimate OLS
regressions that incorporate participant lender and facility fixed effects as follows:
PartShare =β +βESV +βXSVar+βESV *XSVar+SyndicateControls
p,f 0 1 p,f 2 3 p,f p,f
(5)
+FixEffs+ε .
p,f
XSVar refers to three sets of cross-sectional variables (lead arranger characteristics,
participant lender characteristics, and borrower characteristics) that we posit will influence
participant lenders’ concerns about information frictions with the lead arranger. We expect the
coefficient on the interaction term, β , to be negative (positive) if XSVar reduces (exacerbates)
3
these concerns, consistent with participant lenders relying less (more) on EDGAR.
30 The mean Bog index in our sample is 85.48, consistent with Bonsall et al. (2017).
27

BorrowerControls and LoanControls are not separately identified because they are absorbed by
facility fixed effects. The sample varies slightly across specifications due to data availability for
each cross-sectional variable.
4.5.1 Lead arranger characteristics
Because syndicated lending often involves repeated interactions among market
participants, certain lead arranger characteristics may reduce participant lenders’ concerns about
information frictions (e.g., Sufi, 2007). First, we capture lead arranger reputation based on their
market share in the year of loan inception (Bushman & Wittenberg-Moerman, 2012). TopLead is
f
an indicator variable that equals one if any of the facility’s lead arrangers ranks among the top ten
lead arrangers by market share and equals zero otherwise. Market share is measured by the dollar
amount of loans that the lender syndicated as a lead arranger during that year.31 Approximately
75% of loan facilities in our sample are syndicated by a top lead arranger (Table 7, Panel A).
Second, we capture lead arranger experience using the intensity of prior lending
relationships between lead arrangers and participant lenders. Specifically, we count the number of
times that any participant lender on facility f has worked with any lead arranger on a previous loan
within the 365 days before loan inception (e.g., Beatty et al., 2019). We define SyndExperience as
f
an indicator variable equal to one if this count is above the sample median, and zero otherwise.
Table 7, Panel B presents the results. In both Columns (1) and (2), the coefficient on ESV ,
p,f
which reflects the individual participant lender search-share relation when lead arranger reputation
or experience is low, remains significantly positive. The main effect of both lead arranger
reputation and experience (TopLead and SyndExperience, respectively) are absorbed by facility
fixed effects, as lead arranger characteristics do not vary within a facility. Consistent with our
31 Our inferences are unchanged if we define TopLead as an indicator that equals one if any lead arranger is a top
f
three or top five lead arranger (untabulated).
28

predictions, the interaction terms (ESV *TopLead and ESV *SyndExperience) are significantly
p,f f p,f f
negative, indicating that participant lenders rely less on EDGAR to mitigate information frictions
when the lead arranger is more reputable or more experienced.
4.5.2 Participant lender characteristics
We next analyze three participant lender characteristics. First, we expect that participant
lenders may be more sensitive to information frictions when a loan is more material to their overall
portfolio. To proxy for loan materiality, we scale the dollar amount of the loan facility by the
participant lender’s total assets (LoanMateriality ). As shown in Column (1) of Table 8, Panel B,
p,f
the interaction between LoanMateriality and ESV is significantly positive, suggesting that
p,f p,f
participant lenders rely more on EDGAR to mitigate information frictions with the lead arranger
when the loan is more material to their portfolio.32
Second, participant lenders may be more concerned about information frictions when a
loan increases the industry concentration of their portfolio (e.g., Berger et al., 2017). We measure
this using the change in the Hirschman–Herfindahl index (HHI) of the participant lender’s
portfolio (∆Concentration ). Column (2) of Table 8, Panel B shows the interaction between
p,f
∆Concentration and ESV is statistically insignificant, suggesting that changes in portfolio
p,f p,f
concentration do not strongly affect the individual participant lender search-share relation.
Third, we consider participant lender size, as larger lenders may have greater risk tolerance,
expertise, and more sophisticated information-gathering capabilities that may include alternative
sources of borrower information beyond EDGAR. We measure size using the natural logarithm of
the participant lender’s total assets (PartSize ). Column (3) of Table 8, Panel B shows that the
p
32 We do not include participant fixed effects in this regression because we are interested in whether a specific
participant-level characteristic, which is likely invariant within a lender, explains the individual participant search-
share relation. Our inferences remain unchanged when we include participant fixed effects.
29

interaction between PartSize and ESV is significantly negative, suggesting that larger participant
p p,f
lenders rely less on EDGAR to address information frictions with the lead arranger. Overall, these
results suggest that EDGAR is more useful to participant lenders when concerns about information
frictions with the lead arranger are exacerbated.
4.5.3 Borrower information environment
The general availability of information about a borrower contributes to a richer information
environment, which can alleviate participant lenders’ concerns about information frictions with
the lead arranger. Accordingly, we expect participant lenders to rely less on EDGAR when
alternative sources of borrower information are more readily available. We examine three proxies
capturing different dimensions of a borrower’s information environment.
First, prior research suggests that equity analysts improve the information environment for
covered firms (e.g., Güntay & Hackbarth, 2010; Mansi et al., 2011; Hallman et al., 2023). We use
I/B/E/S to measure equity analyst following (NAnalyst) as the natural logarithm of one plus the
f
number of analysts who issue earnings forecasts for the borrower during the 365 days before loan
inception. Second, Bushman et al. (2017) find that borrower media coverage reduces information
frictions between lead arrangers and participant lenders. We use RavenPack to measure media
coverage (NNews) as the natural logarithm of one plus the number of news articles about the
f
borrower from four major news outlets during the 365 days before loan inception. Third, the
existence of a borrower credit rating has been shown to reduce information frictions (e.g., Sufi,
2007). We measure the availability of credit ratings (CRDummy) as an indicator variable equal to
f
one if the borrower has both a long-term credit rating and a short-term credit rating at the end of
the most recent quarter before loan inception, and zero otherwise.
30

Table 9 Panel A shows that, on average, borrowers are covered by 10.70 equity analysts
and mentioned in 6.46 news articles, and 30% of observations have both a long-term and a short-
term credit rating. Table 9, Panel B presents our multivariate analysis, with each borrower
information environment variable considered separately in columns (1)–(3). The main effects for
NAnalyst, NNews, and CRDummy are absorbed by facility fixed effects because these
f f f
characteristics do not vary within a facility. Consistent with our predictions, the coefficients on the
interactions of ESV with NAnalyst, NNews, and CRDummy in columns (1)-(3) are significantly
p,f f f f
negative. This is consistent with participant lenders relying less on EDGAR when the borrower
has a richer information environment.
4.6 Additional analyses
4.6.1 Alternative EDGAR search windows
Our primary analysis focuses on individual participant lenders’ EDGAR searches during
the [31, 90] days before loan inception, which we use to proxy for the loan syndication period
when participant make share participation decisions. By contrast, EDGAR searches by individual
participant lenders during the documentation period (i.e., [1, 30] days before loan inception), when
share allocation decisions have already been made, are likely to be conducted for compliance
purposes. Hence, we do not expect participant lenders’ EDGAR searches during the
documentation period to be significantly associated with loan share.
Although we rely on existing literature to estimate syndication and documentation periods,
these periods may vary across loans. For example, the syndication period may begin earlier for
lenders without prior experience with a borrower. To address potential measurement error in
defining the syndication window, we replace ESV with ESV[b,e] (where b and e denote the
p,f p,f
31

beginning and ending days of the window, respectively) in Eq. (4) and examine alternative search
windows.
As reported in Table 10, EDGAR search volume during the 30-day documentation period
is not significantly associated with PartShare (Column 6). In contrast, the relation between
p,f
EDGAR search activity and loan share is significant during the syndication sub-periods, including
both the [−60, −31] and [−90, −61] windows, but is relatively weaker during the [−60, −31]
window. The individual participant lender search-share relation is also significant during the
[−120, −91] window (albeit with lower magnitude than the [−90, −61] window), but becomes
insignificant in the more distant [−180, −151] and [−150, −121] windows. Overall, these results
support the use of the [−90, −31] window as a reasonable proxy for the syndication period,
although significance in the [−120, −91] window suggests that some loans may have a slightly
longer syndication period.
4.6.2 Financial crisis
Credit markets are more difficult to access during crisis periods. Shocks to bank capital can
restrict loan supply, which can affect both lead arranger loan share and loan spread (Ivashina &
Scharfstein, 2010a; Ivashina & Scharfstein, 2010b; Santos, 2010). Because our sample includes
loans issued during the financial crisis, we re-estimate our primary analysis after excluding loans
initiated between 2008:Q3 and 2010:Q1 (Bolton et al., 2016). In untabulated results, the individual
participant lender search-share relation remains significantly positive.
4.6.3 Loan amendments
DealScan syndicated loan data include some observations that are amendments to existing
loans rather than new loan initiations (Roberts & Sufi, 2009). Non-material amendments must be
approved by a simple majority of syndicate members, while more significant changes, such as
32

adjustments to the rate, amortization, term, security, or collateral require unanimous consent.
Importantly, loan amendments do not change loan allocations among syndicate participant lenders.
However, participant lenders with larger loan share may be more likely to search SEC filings prior
to approving a proposed loan amendment. To address this concern, we re-estimate our primary
analysis after excluding observations flagged as loan amendments in DealScan. The individual
participant lender search-share relation remains significantly positive (untabulated).
4.6.4 Multiple loans
Our primary analysis associates an individual participant lender’s loan share with its
EDGAR searches during the [31, 90] days prior to loan inception. Although uncommon, a
borrower may obtain multiple loans involving the same participant lender within a 90-day window.
This overlap introduces noise into the analysis by making it difficult to link EDGAR searches to
specific loans and to distinguish between the syndication and documentation periods. To address
this concern, we exclude observations in which the same borrower initiates another loan within 90
days (before or after) of loan inception and re-estimate our main analysis. The individual
participant lender search-share relation remains significantly positive (untabulated).
4.6.5 Historical IP addresses
The IP address ranges used in our primary analysis are obtained from myip.ms, which is
based on IP ownership within the past five years (referred to as “WHOIS”). Because IP ownership
can change over time, we examine a subsample that has historical IP ownership data (referred to
as “WHOWAS”) available from The American Registry for Internet Numbers (ARIN).33 We
manually request the ownership history of each IP address range from WHOWAS. Because ARIN
mainly tracks domestic registrations, we limit this robustness test to U.S. lenders headquartered in
33 https://www.arin.net/reference/research/whowas/
33

North America. We obtain historical IP data for 23 lenders, yielding a subsample of 6,308
observations out of 13,999 observations in the full sample. Re-estimating Eq. (3) with this
subsample, we continue to find a significantly positive relation between EDGAR search activity
and participant loan share (untabulated).
5. Conclusion
In syndicated loans, lead arrangers have an information advantage over participant lenders
with respect to borrower default risk. Faced with the associated moral hazard and adverse selection
concerns, participant lenders respond by requiring lead arrangers to retain a higher loan share,
resulting in inefficient loan share allocations. We investigate whether advancements in information
dissemination technologies affect syndicated loan share allocations by mitigating these
information frictions between lead arrangers and participant lenders.
Using the SEC EDGAR system as an example of a technological advancement that
improves information dissemination, we conduct a series of tests to examine how EDGAR affects
the allocation of shares between lead arrangers and participant lenders. We first conduct stacked
and traditional difference-in-differences analyses around the SEC’s implementation of EDGAR
and find that participant lenders, in aggregate, hold a greater share of the loan after a borrower files
on EDGAR. Next, we use detailed data on individual participant lender searches of borrowers’
EDGAR filings and find that these searches are positively associated with their loan share. Our
cross-sectional analyses further corroborate our interpretation that this relation is attributable to
participant lenders’ acquisition of borrower EDGAR filings to mitigate information frictions with
the lead arranger.
Our study contributes to the broad literature that investigates the effect of information
dissemination technologies on financial markets and the real economy. We extend this stream of
34

research by being the first to demonstrate that such technologies affect capital allocation decisions
in syndicated loan markets. We also contribute to the syndicated loan literature by specifically
examining individual participant behavior. While prior studies focus on lead arranger and
aggregate participant lender behavior, we find evidence that individual participant lenders use
EDGAR heterogeneously to mitigate information frictions with the lead arranger.
Because our sample consists of firms that borrow in the syndicated loan market, our
findings speak to the role of information dissemination technologies in resolving information
frictions within the syndicated loan market and may not generalize to public firms that rely
primarily on alternative financing channels, such as public equity or public debt markets.
Moreover, our findings may not generalize to the usefulness of information dissemination
technologies in the leveraged loan and collateralized loan obligation markets, because our sample
contains very few observations that could plausibly be held by CLOs. With these caveats in mind,
our findings highlight an important role of information dissemination technologies in resolving
information frictions in the loan syndication process, which facilitates more efficient risk sharing
and capital allocation in syndicated loan markets.
35

REFERENCES
Agarwal, S., & Hauswald, R. (2010). Distance and private information in lending. The Review of
Financial Studies, 23(7), 2757-2788.
Amiram, D., Beaver, B., Landsman, W., & Zhao, J. (2017). The effects of credit default swap
trading on information asymmetry in syndicated loans. Journal of Financial Economics,
126(2), 364-382.
Baker, A. C., Larcker, D. F., & Wang, C. C. (2022). How much should we trust staggered
difference-in-differences estimates? Journal of Financial Economics, 144(2), 370-395.
Ball, R., Bushman, R., & Vasvari, F. (2008). The debt-contracting value of accounting information
and loan syndicate structure. Journal of Accounting Research, 46(2), 247–287.
Barclay, M., Fanning, T. M., Rashid S. I., Mott, C. G, & Witkow, S. (2024). What’s Market: 2023
Year-End Trends in Large Cap and Middle Market Loans. American Bar Association.
Barry, C., & Brown, S. (1985). Differential information and security market equilibrium. Journal
of Financial and Quantitative Analysis, 20(4), 407-422.
Beatty, A., Liao, S., & Zhang, H. (2019). The effect of banks’ financial reporting on syndicated-
loan structures. Journal of Accounting and Economics, 67(2-3), 496-520.
Berger, P., Minnis, M., & Sutherland, A. (2017). Commercial lending concentration and bank
expertise: evidence from borrower financial statements. Journal of Accounting and
Economics, 64(2-3), 253-277.
Bharath, S., Dahiya, S., Saunders, A., & Srinivasan, A. (2007). So what do I get? The bank's view
of lending relationships. Journal of Financial Economics, 85(2), 368-419.
Bharath, S., Sunder, J., & Sunder, S. (2008). Accounting quality and debt contracting. The
Accounting Review, 83(1), 1-28.
Blankespoor, E., deHaan, E., & Marinovic I. (2020). Disclosure processing costs, investors’
information choice, and equity market outcomes: A review. Journal of Accounting and
Economics, 70(2-3), 101344.
Bolton, P., Freixas, X., Gambacorta, L., & Mistrulli, P. (2016). Relationship and transaction
lending in a crisis. The Review of Financial Studies, 29(10), 2643-2676.
Bonsall IV, S. B., Leone, A. J., Miller, B. P., & Rennekamp, K. (2017). A plain English measure
of financial reporting readability. Journal of Accounting and Economics, 63(2-3), 329-357.
Bozanic, Z., Loumioti, M., & Vasvari, F. (2018). Corporate loan securitization and the
standardization of financial covenants. Journal of Accounting Research, 56(1), 45-83.
Bozanic, Z., Roulstone, D. T., & Van Buskirk, A. (2018). Management earnings forecasts and
other forward-looking statements. Journal of Accounting and Economics, 65(1), 1-20.
Bushman, R. M., & Wittenberg‐Moerman, R. (2012). The role of bank reputation in “certifying”
future performance implications of borrowers’ accounting numbers. Journal of Accounting
Research, 50(4), 883-930.
Bushman, R., Williams, C., & Wittenberg-Moerman, R. (2017). The informational role of the
media in private lending. Journal of Accounting Research, 55(1), 115–152.
Chang, Y. C., Ljungqvist, A., & Tseng, K. (2023). Do corporate disclosures constrain strategic
analyst behavior? The Review of Financial Studies, 36(8), 3163-3212.
Chen, H., Cohen, L., Gurun, U., Lou, D., & Malloy, C. (2020). IQ from IP: Simplifying search in
portfolio choice. Journal of Financial Economics, 138(1), 118-137.
Crane, A., Crotty, K., & Umar, T. (2023). Hedge funds and public information
acquisition. Management Science, 69(6), 3241-3262.
36

Dagostino, R., Gao, J., & Ma, P. (2023). Partisanship in loan pricing. Journal of Financial
Economics, 150(3), 103717.
Dambra, M., Mihov, A., & Sanz, L. (2024). Unintended real effects of EDGAR: evidence from
corporate innovation. The Accounting Review, 99(6), 75-99.
Dennis, S., & Mullineaux, D. (2000). Syndicated loans. Journal of Financial Intermediation, 9(4),
404-426.
Diamond, D. W. (1984). Financial intermediation and delegated monitoring. Review of Economic
Studies, 51(3), 393-414.
Dong, Y., Li, O. Z., Lin, Y., & Ni, C. (2016). Does information-processing cost affect firm-specific
information acquisition? Evidence from XBRL adoption. Journal of Financial and
Quantitative Analysis, 51(2), 435-462.
Down, A., Williams, C., & Wittenberg-Moerman, R. (2024). Strategic syndication: Is bad news
shared in loan syndicates? Review of Accounting Studies, 29(1), 194-236.
Drake, M., Roulstone, D., & Thornock, J. (2015). The determinants and consequences of
information acquisition via EDGAR. Contemporary Accounting Research, 32(3), 1128–
1161.
Drake, M., Roulstone, D., & Thornock, J. (2016). The usefulness of historical accounting reports.
Journal of Accounting and Economics, 61(2–3), 448–464.
Drake, M., Johnson, B., Roulstone, D., & Thornock, J. (2020). Is there information content in
information acquisition? The Accounting Review, 95(2), 113-139.
François, P., & Missonier-Piera, F. (2007). The agency structure of loan syndicates. Financial
Review, 42(2), 227–245.
Gao, M., & Huang, J. (2020). Informing the market: The effect of modern information
technologies on information production. The Review of Financial Studies, 33(4), 1367-
1411.
Gibbons, B., Iliev, P., & Kalodimos, J. (2021). Analyst information acquisition via EDGAR.
Management Science, 67(2), 769-793.
Goldstein, I., Yang, S., & Zuo, L. (2023). The real effects of modern information technologies:
Evidence from the EDGAR implementation. Journal of Accounting Research, 61(5), 1699-
1733.
Gomez, E. A. (2024). The Effect of Mandatory Disclosure Dissemination on Information
Asymmetry among Investors: Evidence from the Implementation of the EDGAR System.
The Accounting Review, 99(1), 235-257.
Güntay, L., & Hackbarth, D. (2010). Corporate bond credit spreads and forecast
dispersion. Journal of Banking & Finance, 34(10), 2328-2345.
Gustafson, M., Ivanov, I., & Meisenzahl, R. (2021). Bank monitoring: Evidence from syndicated
loans. Journal of Financial Economics, 139(2), 452-477.
Hallman, N., Howe, J. S., & Wang, W. (2023). Analyst coverage and syndicated lending. Review
of Accounting Studies, 28(3), 1531-1569.
Hillegeist, S. A., Keating, E. K., Cram, D. P., & Lundstedt, K. G. (2004). Assessing the probability
of bankruptcy. Review of Accounting Studies, 9(1), 5-34.
Holmstrom, B., & Tirole, J. (1997). Financial intermediation, loanable funds, and the real
sector. Quarterly Journal of Economics, 112(3), 663-691.
Iliev, P., Kalodimos, J., & Lowry, M. (2021). Investors’ attention to corporate governance. The
Review of Financial Studies, 34(12), 5581-5628.
37

Ivashina, V. (2009). Asymmetric information effects on loan spreads. Journal of Financial
Economics, 92(2), 300–319.
Ivashina, V., & Scharfstein, D. (2010a). Bank lending during the financial crisis of 2008. Journal
of Financial Economics, 97(3), 319–338.
Ivashina, V., & Scharfstein, D. (2010b). Loan syndication and credit cycles. American Economic
Review, 100(2), 57–61.
Ivashina, V., & Z. Sun. (2011). Institutional demand pressure and the cost of corporate loans.
Journal of Financial Economics, 99(3): 500–522.
Lai, S., Lin, C., & Ma, X. (2024). RegTech adoption and the cost of capital. Management Science,
70, 309-331.
Lee, S., & Mullineaux, D. (2004). Monitoring, financial distress, and the structure of commercial
lending syndicates. Financial Management, 33(3), 107-130.
Leland, H., & Pyle, D. (1977). Informational asymmetries, financial structure, and financial
intermediation. Journal of Finance, 32(2), 371-387.
Lin, Y. P., Vyas, D., & Xu, W. R. (2024). CLO-Bank Relationships: Evidence from
Bankruptcy and Restructuring Outcomes of CLO-held Loans. Working paper.
Loan Market Association. (2018). Documents & Guidelines. https://www.lma.eu.com/documents-
guidelines/documents? itemid=427&search_str=timeline#.
Loan Syndications and Trading Association. (2007). The handbook of loan syndications and
trading (A. Taylor & A. Sansone, Eds.). New York, NY: McGraw-Hill.
Loan Syndications and Trading Association. (2022). The handbook of loan syndications and
trading (L. M. Shaiman & B. K. Marsh, Eds.). New York, NY: McGraw-Hill
Education.
Loughran, T., & McDonald, B. (2017). The use of EDGAR filings by investors. Journal of
Behavioral Finance, 18(2), 231–248.
Mansi, S., Maxwell, W., & Miller, D. (2011). Analyst forecast characteristics and the cost of
debt. Review of Accounting Studies, 16(1), 116-142.
Murfin, J., 2012. The supply-side determinants of loan contract strictness. The Journal of Finance,
67(5), 1565–1601.
Office of the Comptroller of the Currency. (2008). Comptroller’s handbook: Leveraged lending.
Washington, DC: Office of the Comptroller of the Currency.
https://www.occ.gov/publications-and-resources/publications/comptrollers-
handbook/files/leveraged-lending/index-leveraged-lending.html.
Office of the Comptroller of the Currency. (2020). OCC Bulletin 2020-81 Credit Risk: Risk
Management of Loan Purchase Activities. Washington, DC: Office of the Comptroller of
the Currency. https://www.occ.gov/news-issuances/bulletins/2020/bulletin-2020-81.html.
PNC Financial Services Group, Inc. (2016). Anatomy of a Loan Transaction. Minnesota
Association for Financial Professionals.
www.mnafp.org/resource/resmgr/2016_Conference_Handouts/2016_3A_Anatomy_of_a_
Loan_Tr.pdf.
Rhodes, T. (2000), Syndicated Lending: Practice and Documentation (Euromoney Institutional
Investor Plc, London).
Roberts, M., & Sufi, A. (2009). Renegotiation of financial contracts: Evidence from private credit
agreements. Journal of Financial Economics, 93(2), 159–184.
38

Santos, J. (2010). Bank corporate loan pricing following the subprime crisis. The Review of
Financial Studies, 24(6), 1916-1943.
S&P Capital IQ. (2014). A syndicated loan primer. The McGraw-Hill Companies, Inc.
S&P Global Market Intelligence. (2016). A syndicated loan primer. S&P Global Inc.
Sufi, A. (2007). Information asymmetry and financing arrangements: Evidence from syndicated
loans. The Journal of Finance, 62(2), 629–668.
Wang, Y., & Xia, H. (2014). Do lenders still monitor when they can securitize loans? The Review
of Financial Studies, 27(8), 2354-2391.
39

Appendix A: Excerpts from a Confidential Information Memorandum
This appendix presents excerpts from a confidential information memorandum for a loan package that
includes a $2,700,000,000 term loan and a $700,000,000 revolver.
40

Appendix A, cont’d.
41

Appendix A, cont’d.
Excerpt from “Section 1. Disclaimers” (bold italic font added for emphasis):
“The Evaluation Material has been prepared to assist interested parties in making their own evaluation of
the Borrower, the Company and the Facility and does not purport to be all-inclusive or to contain all of the
information or a discussion of all of the risks that a prospective participant may consider material or
desirable in making its decision to become a lender. Each Recipient of the information and data contained
herein should take such steps as it deems necessary to assure that it has the information it considers
material or desirable in making its decision to become a lender and should perform its own independent
investigation and analysis of the Facility or the transactions contemplated thereby and the
creditworthiness of the Borrower, the Company and its affiliates, including by supplementing the
information contained in the Confidential Information Memorandum with other Evaluation Material.
By providing the Evaluation Material, none of the Arrangers or their affiliates has the responsibility or
authority to provide or has provided investment advice in a fiduciary, advisory or similar capacity. The
Recipient represents that it is sophisticated and experienced in extending credit to entities similar to the
Borrower and the Company. The information and data contained herein are not a substitute for the
Recipient’s independent evaluation and analysis and should not be considered as a recommendation by
the Arrangers, the Company or any of their respective affiliates or Representatives that any Recipient enter
into the Facility. The Evaluation Material is provided as part of the general marketing and advertising
activities of the Arrangers.”
Excerpts from “Section 6. Historical Financials” (with firm names redacted):
42

Appendix A, cont’d.
43

Appendix B: Variable Definitions
Variable Definition Source
AggESV The natural logarithm of one plus the count of the number of SEC
f
aggregate syndicate participant lenders’ EDGAR searches for SEC EDGAR
filings of the borrower on loan facility f from 90 days before loan
inception to 31 days before loan inception.
AggPartShare The aggregate participant lenders’ share (in percentage points) of loan DealScan
f
facility f.
BtM The ratio of the borrower’s (on loan facility f) book value of equity to Compustat
f
the market value of equity, measured at the end of the most recent
fiscal quarter before loan inception.
Bog Bog index of the borrower’s 10-K filed prior to loan inception. Bonsall et al.
f
(2017)
BorrowerParRelation An indicator variable equal to one if participant lender p has another DealScan
p,f
pre-existing loan outstanding with the borrower on facility f, and zero
otherwise.
BSMProb The borrower’s (on loan facility f) Black-Scholes-Merton default Compustat,
f
probability (estimated following Hillegeist et al., 2004) as of the end CRSP
of the most recent fiscal quarter before loan inception.
∆Concentration The change of Hirschman–Herfindahl index (HHI) of participant DealScan
p,f
lender p’s portfolio due to participating in loan facility f. HHI is the
sum of the squares of the dollar amounts of all outstanding loans held
by participant lender p by four-digit SIC industry, scaled by the total
dollar amount of all loans held by participant lender p.
CRDummy An indicator variable equal to one if the borrower on loan facility f Compustat
f
has both a long-term and a short-term credit rating at the end of the
most recent fiscal quarter before loan inception, and zero otherwise.
EDGAR An indicator variable equal to one if the loan inception date is after the SEC
f
EDGAR phase-in date for the borrower on facility f, and zero
otherwise.
ESV The natural logarithm of one plus the count of the number of SEC
p,f
individual participant lender p’s EDGAR searches for SEC filings of EDGAR
the borrower on loan facility f from 90 days before loan inception to
31 days before loan inception.
ESV_Curr The natural logarithm of one plus the count of the number of SEC
p,f
individual participant lender p’s EDGAR searches for current SEC EDGAR
filings (filed within 360 days prior to the search date) of the borrower
on loan facility f from 90 days before loan inception to 31 days before
loan inception.
ESV_Hist The natural logarithm of one plus the count of the number of SEC
p,f
individual participant lender p’s EDGAR searches for historical SEC EDGAR
filings (filed more than 360 days prior to the search date) of the
borrower on loan facility f from 90 days before loan inception to 31
days before loan inception.
ESV_10X The natural logarithm of one plus the count of the number of SEC
p,f
individual participant lender p’s EDGAR searches for 10-Ks and 10- EDGAR
Qs of the borrower on loan facility f from 90 days before loan
inception to 31 days before loan inception.
ESV_Non10X The natural logarithm of one plus the count of the number of SEC
p,f
individual participant lender p’s EDGAR searches for all SEC filings EDGAR
other than 10-Ks and 10-Qs of the borrower on loan facility f from 90
days before loan inception to 31 days before loan inception.
ESV[b,e] The natural logarithm of one plus the count of the number of SEC
p,f
individual participant lender p’s EDGAR searches for SEC filings of EDGAR
44

the borrower on loan facility f from b days before loan inception to e
days before loan inception.
FacilityAmt The natural logarithm of one plus dollar amount of the loan facility f DealScan
f
(in millions).
LastLoanPreEDGARf An indicator equal to one if loan facility f is the borrower’s last loan DealScan
before the borrower’s EDGAR implementation, and zero otherwise.
LeadParRelation An indicator variable equal to one if the number of times participant DealScan
p,f
lender p worked with any lead arranger (on loan facility f) on a prior
loan (within the previous 365 days prior to inception of facility f) is
above the sample median, and zero otherwise.
LeadShare The total lead arranger share (in percentage points) of loan facility f. DealScan
f
Leverage The ratio of the borrower’s (on loan facility f) long-term debt to total Compustat
f
assets, measured at the end of the most recent fiscal quarter before
loan inception.
LoanMateriality The dollar amount of loan facility f scaled by participant lender p’s DealScan
p,f
total assets (multiplied by 1,000,000 for expositional purposes).
Maturity The natural logarithm of one plus the number of months that loan DealScan
f
facility f will be outstanding from inception date to maturity date.
NAnalyst The natural logarithm of one plus the number of analysts that issue I/B/E/S
f
earnings forecast for the borrower on loan facility f during the 365
days immediately prior to loan inception.
NCovenants The number of covenants on loan facility f. DealScan
f
NLeadArrangers The number of lead arrangers on loan facility f. DealScan
f
NNews The natural logarithm of one plus the number of news articles from RavenPack
f
the Wall Street Journal, New York Times, USA Today, and
Washington Post about the borrower on loan facility f during the 365
days immediately prior to loan inception.
NParticipants The number of syndicate participant lenders on loan facility f. DealScan
f
PartSize The natural logarithm of participant lender p’s total assets, measured Compustat
p,f
at the end of the most recent fiscal quarter before loan inception.
PartShare Participant lender p’s share (percentage points) of loan facility f. DealScan
p,f
ROA The ratio of the borrower’s (on loan facility f) net income before Compustat
f
extraordinary items to total assets, measured at the end of the most
recent fiscal quarter before loan inception.
SameCountry An indicator variable equal to one if participant lender p is DealScan
p,f
headquartered in the same country with at least one lead arranger on
facility f, and zero otherwise.
Secured An indicator variable equal to one if loan facility f is secured by DealScan
f
collateral; zero otherwise.
Size The natural logarithm of the borrower’s (on loan facility f) market Compustat
f
value of equity measured at the end of the most recent fiscal quarter
before loan inception.
Spread The all-in drawn spread the borrower pays in basis points over LIBOR DealScan
f
on loan facility f.
SyndExperience An indicator that equals one if the number of times any lead arranger DealScan
f
on loan facility f worked with any participant lender (on loan facility f)
on a prior loan (within the previous 365 days prior to inception of
facility f) is above the sample median, and zero otherwise.
Tangibility The ratio of the borrower’s (on loan facility f) net PP&E to total Compustat
f
assets, measured at the end of the most recent fiscal quarter before
loan inception.
TopLead An indicator variable equal to one if any of the lead arrangers on loan DealScan
f
facility f is a top ten lead arranger based on market share, and zero
otherwise. Market share is measured as the dollar amount of loans that
the lender syndicated as lead arranger in the year of loan inception.
45

Figure 1
Loan Syndication Timeline
Figure 1 provides an overview of the syndication process timeline. Loan syndications include contracting, syndication,
and documentation periods. The lead arranger establishes a relationship and screens the borrower during the
contracting period. Syndication is initiated when the borrower grants a mandate to the lead arranger. Potential
participant lenders evaluate the borrower and the proposed loan and make participation decisions during the
syndication period. Syndicate participant lenders review, circulate, and comment on the credit agreement during the
documentation period. The loan is issued on the inception date.
Contracting Syndication Documentation
Period Period Period
[-180, -91] [-90, -31] [-30, -1]
Mandate Share Commitments Inception
Finalized
Date Date
Participant lenders acquire borrower
information (if desired) and
communicate maximum share
willingness to Lead Arranger
46

Table 1
Descriptive Statistics for the EDGAR Implementation Analysis
Panel A presents the EDGAR phase-in schedule, including the number of public entities assigned to each EDGAR
phase-in group and the number of public firms in our sample assigned to each group. Panel B reports summary
statistics for the variables used in the EDGAR implementation analysis. All variables are defined in Appendix B.

Panel A: EDGAR Phase-in schedule
|     |     | All EDGAR companies  |     |     |     | Sample firms  |     |
| --- | --- | -------------------- | --- | --- | --- | ------------- | --- |
Group  Date  Number of Firms  Percent (%)  Number of Firms  Percent (%)
| 1      | 26-Apr-93   |         | 217  | 2.07   |     | 23   | 3.86   |
| ------ | ----------- | ------- | ---- | ------ | --- | ---- | ------ |
| 2      | 19-July-93  |         | 696  | 6.65   |     | 113  | 18.96  |
| 3      | 4-Oct-93    |         | 618  | 5.91   |     | 107  | 17.95  |
| 4      | 6-Dec-93    |         | 940  | 8.99   |     | 103  | 17.28  |
| 5      | 30-Jan-95   | 1,082   |      | 10.34  |     | 69   | 11.58  |
| 6      | 6-Mar-95    | 1,174   |      | 11.22  |     | 20   | 3.36   |
| 7      | 1-May-95    | 1,190   |      | 11.38  |     | 11   | 1.85   |
| 8      | 7-Aug-95    | 1,195   |      | 11.42  |     | 1    | 0.17   |
| 9      | 6-Nov-95    | 1,038   |      | 9.92   |     | 11   | 1.85   |
| 10     | 6-May-96    | 2,310   |      | 22.08  |     | 138  | 23.15  |
| Total  |             | 10,460  |      | 100    |     | 596  | 100    |

Panel B: Facility-level descriptive statistics
|     |     | N   | Mean  | Std  | P25  | Median  | P75  |
| --- | --- | --- | ----- | ---- | ---- | ------- | ---- |
AggPartShare  25,779  45.491  30.854  17.334  49.595  70.792
f
| EDGAR  |     | 25,779  | 0.040  | 0.196  | 0.000  | 0.000  | 0.000  |
| ------ | --- | ------- | ------ | ------ | ------ | ------ | ------ |
f
| FacilityAmt  |     | 25,779  | 4.195  | 1.187  | 3.434  | 4.111  | 4.984  |
| ------------ | --- | ------- | ------ | ------ | ------ | ------ | ------ |
f
| Maturity  f |     | 25,779  | 3.866  | 0.667  | 3.611  | 4.111  | 4.290  |
| ----------- | --- | ------- | ------ | ------ | ------ | ------ | ------ |
| Secured     |     | 25,779  | 0.429  | 0.495  | 0.000  | 0.000  | 1.000  |
f
| NCovenants  |     | 25,779  | 0.838  | 1.470  | 0.000  | 0.000  | 2.000  |
| ----------- | --- | ------- | ------ | ------ | ------ | ------ | ------ |
f
| Spread  |     | 25,779  | 134.190  | 94.365  | 50.000  | 100.000  | 200.000  |
| ------- | --- | ------- | -------- | ------- | ------- | -------- | -------- |
f
| NLeadArrangers  |     | 25,779  | 4.455  | 5.127  | 1.000  | 2.000  | 6.000  |
| --------------- | --- | ------- | ------ | ------ | ------ | ------ | ------ |
f
| NParticipants  | f   | 25,779  | 5.971  | 6.943  | 1.000  | 4.000  | 8.000  |
| -------------- | --- | ------- | ------ | ------ | ------ | ------ | ------ |
47

Table 2
EDGAR Implementation and Loan Outcomes
This table reports stacked and traditional DiD regressions of aggregate participant lender share on EDGAR
implementation. All variables are defined in Appendix B. Standard errors are clustered by firm, and t-statistics are
reported in parentheses. ***, **, and * denote two-tailed significance at the 1%, 5%, and 10% levels, respectively.

Panel A Stacked DiD
|                 |     | (1)           |     | (2)           |     | (3)           |     |
| --------------- | --- | ------------- | --- | ------------- | --- | ------------- | --- |
| Dependent Var.  |     | AggPartShare  |     | AggPartShare  |     | AggPartShare  |     |
|                 |     |               | f   |               | f   |               | f   |
| EDGAR           |     | 4.698**       |     | 8.541**       |     | 4.728*        |     |
f
|                         |     | (1.97)  |     | (2.16)  |     | (1.88)   |     |
| ----------------------- | --- | ------- | --- | ------- | --- | -------- | --- |
| LastLoanPreEDGARPublic  | f   |         |     | 4.269   |     |          |     |
|                         |     |         |     | (1.37)  |     |          |     |
| FacilityAmt             |     | -0.479  |     | -0.482  |     | 1.373**  |     |
f
|           |     | (-0.67)  |     | (-0.68)  |     | (2.19)  |     |
| --------- | --- | -------- | --- | -------- | --- | ------- | --- |
| Maturity  |     | -0.675   |     | -0.693   |     | -0.011  |     |
f
|          |     | (-0.58)  |     | (-0.60)  |     | (-0.01)  |     |
| -------- | --- | -------- | --- | -------- | --- | -------- | --- |
| Secured  |     | -3.701   |     | -3.732   |     | -1.983   |     |
f
|             |     | (-1.49)   |     | (-1.50)   |     | (-0.82)  |     |
| ----------- | --- | --------- | --- | --------- | --- | -------- | --- |
| NCovenants  |     | 2.264***  |     | 2.269***  |     | 1.872**  |     |
f
|                          |     | (2.88)   |     | (2.89)   |     | (2.17)   |     |
| ------------------------ | --- | -------- | --- | -------- | --- | -------- | --- |
| Spread  f                |     | -0.004   |     | -0.004   |     | -0.013   |     |
|                          |     | (-0.29)  |     | (-0.27)  |     | (-0.98)  |     |
| Cohort*Firm FE           |     | Yes      |     | Yes      |     | Yes      |     |
| Cohort*Loan Type FE      |     | Yes      |     | Yes      |     | Yes      |     |
| Cohort*Loan Purpose FE   |     | Yes      |     | Yes      |     | Yes      |     |
| Cohort*Lead Arranger FE  |     | No       |     | No       |     | Yes      |     |
| Cohort*Year-Quarter FE   |     | Yes      |     | Yes      |     | Yes      |     |
| # of Obs.                |     | 25,779   |     | 25,779   |     | 21,860   |     |
| Adj. R2                  |     | 0.49     |     | 0.49     |     | 0.64     |     |

Panel B Traditional DiD
|                   |     |     |     |     |                | (1)  |     |
| ----------------- | --- | --- | --- | --- | -------------- | ---- | --- |
| Dependent Var.    |     |     |     |     | AggPartSharef  |      |     |
| EDGARf            |     |     |     |     | 12.544**       |      |     |
|                   |     |     |     |     | (2.35)         |      |     |
| FacilityAmtf      |     |     |     |     | 1.790***       |      |     |
|                   |     |     |     |     | (3.00)         |      |     |
| Maturityf         |     |     |     |     | -0.738         |      |     |
|                   |     |     |     |     | (-0.72)        |      |     |
| Securedf          |     |     |     |     | 0.328          |      |     |
|                   |     |     |     |     | (0.17)         |      |     |
| NCovenantsf       |     |     |     |     | 3.396***       |      |     |
|                   |     |     |     |     | (3.11)         |      |     |
| Spreadf           |     |     |     |     | -0.019         |      |     |
|                   |     |     |     |     | (-1.31)        |      |     |
| Firm FE           |     |     |     |     | Yes            |      |     |
| Loan Type FE      |     |     |     |     | Yes            |      |     |
| Loan Purpose FE   |     |     |     |     | Yes            |      |     |
| Lead Arranger FE  |     |     |     |     | Yes            |      |     |
| Year-Quarter FE   |     |     |     |     | Yes            |      |     |
| # of Obs.         |     |     |     |     | 3,391          |      |     |
Adj. R2
0.66
48

Table 3
Participant Lender EDGAR Searches
This table presents descriptive information about borrower SEC filings searched by participant lenders on EDGAR
from 1 to 90 days prior to loan inception, where the syndication period is 31 to 90 days and the documentation period
is 1 to 30 days prior to loan inception. All variables are defined in Appendix B.

Panel A: Total search distribution by filing type

|         | Search window [-90, -31]  |              | Search window [-30, -1]  |              |
| ------- | ------------------------- | ------------ | ------------------------ | ------------ |
|         | Frequency                 | Percent (%)  | Frequency                | Percent (%)  |
| 10-K    | 4,329                     | 40.79        | 3,806                    | 41.20        |
| 10-Q    | 3,078                     | 29.00        | 2,419                    | 26.19        |
| 8-K     | 1,783                     | 16.80        | 1,690                    | 18.29        |
| 424     | 368                       | 3.47         | 328                      | 3.55         |
| S       | 361                       | 3.40         | 314                      | 3.40         |
| DEF     | 181                       | 1.71         | 143                      | 1.55         |
| Others  | 514                       | 4.84         | 538                      | 5.82         |
| Total   | 10,614                    | 100.00       | 9,238                    | 100.00       |

Panel B: Total search distribution by filing date

|     | Search window [-90, -31]  |              | Search window [-30, -1]  |              |
| --- | ------------------------- | ------------ | ------------------------ | ------------ |
|     | Frequency                 | Percent (%)  | Frequency                | Percent (%)  |
Current Filings (filings ≤ 360 days)  8,308  78.27  7,007  75.85
Historical Filings (filings > 360 days)  2,306  21.73  2,231  24.15
| Total  | 10,614  | 100.00  | 9,238  | 100.00  |
| ------ | ------- | ------- | ------ | ------- |

Panel C: Participant lender-facility search frequency distribution

|                    | Search window [-90, -31]  |              | Search window [-30, -1]  |              |
| ------------------ | ------------------------- | ------------ | ------------------------ | ------------ |
|                    | Frequency                 | Percent (%)  | Frequency                | Percent (%)  |
| No search          | 11,730                    | 83.79        | 11,987                   | 85.63        |
| 1 to 2 times       | 1,064                     | 7.60         | 965                      | 6.89         |
| 3 to 5 times       | 422                       | 3.01         | 353                      | 2.52         |
| More than 6 times  | 783                       | 5.59         | 694                      | 4.96         |
| Total              | 13,999                    | 100.00       | 13,999                   | 100.00       |

49

Table 4
Descriptive Statistics for the EDGAR Log Files Analyses
This table presents summary statistics for the variables used in EDGAR log file analyses. All variables are defined in
Appendix B.

|     | N   | Mean  | Std  | P25  | Median  | P75  |
| --- | --- | ----- | ---- | ---- | ------- | ---- |
Facility-Level Characteristics
| AggPartShare  | 2,703  | 63.406  | 16.494  | 53.333  | 66.000  | 75.834  |
| ------------- | ------ | ------- | ------- | ------- | ------- | ------- |
f
| AggESV (non-log)  | 2,703  | 4.784  | 9.456  | 0.000  | 1.000  | 5.000  |
| ----------------- | ------ | ------ | ------ | ------ | ------ | ------ |
f
| Size  f | 2,703  | 8.479  | 1.373  | 7.522  | 8.382  | 9.464  |
| ------- | ------ | ------ | ------ | ------ | ------ | ------ |
| ROA     | 2,703  | 0.013  | 0.017  | 0.006  | 0.012  | 0.021  |
f
| Leverage  | 2,703  | 0.251  | 0.152  | 0.143  | 0.244  | 0.344  |
| --------- | ------ | ------ | ------ | ------ | ------ | ------ |
f
| BtM  | 2,703  | 0.502  | 0.308  | 0.279  | 0.445  | 0.677  |
| ---- | ------ | ------ | ------ | ------ | ------ | ------ |
f
| Tangibility  | 2,703  | 0.330  | 0.272  | 0.103  | 0.229  | 0.556  |
| ------------ | ------ | ------ | ------ | ------ | ------ | ------ |
f
| FacilityAmt  f | 2,703  | 6.354  | 1.029  | 5.707  | 6.312  | 7.004  |
| -------------- | ------ | ------ | ------ | ------ | ------ | ------ |
| Maturity       | 2,703  | 3.868  | 0.469  | 3.850  | 4.111  | 4.111  |
f
| NLeadArrangers  | 2,703  | 3.438  | 2.234  | 2.000  | 3.000  | 4.000  |
| --------------- | ------ | ------ | ------ | ------ | ------ | ------ |
f
| NParticipants  | 2,703  | 12.869  | 7.475  | 7.000  | 11.000  | 17.000  |
| -------------- | ------ | ------- | ------ | ------ | ------- | ------- |
f
| Secured  | 2,703  | 0.313  | 0.464  | 0.000  | 0.000  | 1.000  |
| -------- | ------ | ------ | ------ | ------ | ------ | ------ |
f
| Spread  f   | 2,703  | 149.442  | 83.031  | 95.000  | 140.000  | 200.000  |
| ----------- | ------ | -------- | ------- | ------- | -------- | -------- |
| NCovenants  | 2,703  | 1.575    | 1.014   | 1.000   | 2.000    | 2.000    |
f
| BSMProb  | 2,703  | 0.004  | 0.021  | 0.000  | 0.000  | 0.000  |
| -------- | ------ | ------ | ------ | ------ | ------ | ------ |
f
Participant Lender- Facility Level Characteristics
| PartSharep,f      | 13,999  | 5.663  | 3.461  | 3.330  | 5.000  | 7.330  |
| ----------------- | ------- | ------ | ------ | ------ | ------ | ------ |
| ESVp,f (non-log)  | 13,999  | 0.816  | 2.808  | 0.000  | 0.000  | 0.000  |
| SameCountryp,f    | 13,999  | 0.444  | 0.497  | 0.000  | 0.000  | 1.000  |
LeadParRelationp,f  13,999  0.505  0.500  0.000  1.000  1.000
BorrowerParRelation   13,999  0.462  0.499  0.000  0.000  1.000
p,f
50

Table 5
Aggregate Participant Lender EDGAR Search Volume and Loan Outcomes
This table reports coefficient estimates from the OLS regressions of loan outcomes on aggregate participant lenders’
EDGAR search volume at the facility level. All variables are defined in Appendix B. Standard errors are clustered by
firm, and t-statistics are reported in parentheses. ***, **, and * denote two-tailed significance at the 1%, 5%, and 10%
levels, respectively.

|     | (1)           |     | (2)           |     | (3)           |     |
| --- | ------------- | --- | ------------- | --- | ------------- | --- |
|     | AggPartShare  |     | AggPartShare  |     | AggPartShare  |     |
|     |               | f   |               | f   |               | f   |
|     | 2.006***      |     | 1.906***      |     | 1.686***      |     |
AggESV   f
|       | (6.15)  |     | (5.88)  |     | (5.12)  |     |
| ----- | ------- | --- | ------- | --- | ------- | --- |
| Size  | 0.527   |     | 0.695   |     | 0.492   |     |
f
|      | (1.12)  |     | (1.51)  |     | (1.00)  |     |
| ---- | ------- | --- | ------- | --- | ------- | --- |
| ROA  | -3.045  |     | -2.316  |     | -5.273  |     |
f
|           | (-0.13)  |     | (-0.10)  |     | (-0.22)  |     |
| --------- | -------- | --- | -------- | --- | -------- | --- |
| Leverage  | -0.341   |     | -1.233   |     | -1.406   |     |
f
|      | (-0.12)  |     | (-0.43)  |     | (-0.48)  |     |
| ---- | -------- | --- | -------- | --- | -------- | --- |
| BtM  | -1.681   |     | -2.298   |     | -2.385   |     |
f
|     | (-1.05)  |     | (-1.44)  |     | (-1.40)  |     |
| --- | -------- | --- | -------- | --- | -------- | --- |

| Tangibility  | 2.293  |     | 2.555  |     | 2.564  |     |
| ------------ | ------ | --- | ------ | --- | ------ | --- |
f
|          | (0.87)  |     | (1.02)  |     | (1.00)  |     |
| -------- | ------- | --- | ------- | --- | ------- | --- |
| BSMProb  | 11.001  |     | 19.361  |     | 14.939  |     |
f
|                | (0.47)  |     | (0.81)   |     | (0.62)   |     |
| -------------- | ------- | --- | -------- | --- | -------- | --- |
|                |         |     | 1.096**  |     | 1.046**  |     |
| FacilityAmt  f | 0.697   |     |          |     |          |     |
|                | (1.43)  |     | (2.25)   |     | (2.04)   |     |
1.979***
| Maturity  f |         |     | 1.201   |     | 1.656   |     |
| ----------- | ------- | --- | ------- | --- | ------- | --- |
|             | (2.68)  |     | (0.84)  |     | (1.15)  |     |
| Secured     | 0.613   |     | 1.082   |     | 0.885   |     |
f
|             | (0.63)    |     | (1.13)    |     | (0.91)   |     |
| ----------- | --------- | --- | --------- | --- | -------- | --- |
| NCovenants  | 1.286***  |     | 1.341***  |     | 1.219**  |     |
f
|         | (2.86)  |     | (2.98)  |     | (2.53)  |     |
| ------- | ------- | --- | ------- | --- | ------- | --- |
| Spread  | -0.006  |     | -0.000  |     | -0.005  |     |
f
|                   | (-0.68)  |     | (-0.04)  |     | (-0.55)  |     |
| ----------------- | -------- | --- | -------- | --- | -------- | --- |
| Industry FE       | Yes      |     | Yes      |     | Yes      |     |
| Loan Type FE      | No       |     | Yes      |     | Yes      |     |
| Loan Purpose FE   | No       |     | Yes      |     | Yes      |     |
| Lead Arranger FE  | No       |     | No       |     | Yes      |     |
| Year FE           | Yes      |     | Yes      |     | Yes      |     |
| # of Obs.         | 2,703    |     | 2,703    |     | 2,692    |     |
| Adj. R2           | 0.18     |     | 0.23     |     | 0.25     |     |

51

Table 6
Individual Participant Lender EDGAR Search Volume and Loan Share
This table reports coefficient estimates from the regressions of an individual participant lender’s share on the
individual participant lender’s EDGAR search volume. Panel A reports aggregate results. Column (1) report OLS
regression with industry and year fixed effects. Column (2) reports the second-stage of a 2SLS regression with industry
and year fixed effects. Columns (3)–(5) sequentially add facility, participant lender, and lead arranger fixed effects to
the OLS specification in Column (1). Panel B reports results based on filing characteristics, where the main effect for
Bog (Column 3) is not included as it is absorbed by facility fixed effects. All variables are defined in Appendix B.
Standard errors are clustered by firm, and t-statistics are reported in parentheses. ***, **, and * denote two-tailed
significance at the 1%, 5%, and 10% levels, respectively.

Panel A: Individual participant lender EDGAR search volume and loan share
|     |     | (1)  | (2)  | (3)  | (4)  | (5)  |
| --- | --- | ---- | ---- | ---- | ---- | ---- |
  PartShare   PartShare   PartShare   PartShare   PartShare
|     |     | p,f       | p,f       | p,f       | p,f       | p,f       |
| --- | --- | --------- | --------- | --------- | --------- | --------- |
|     |     | 0.250***  | 0.846***  | 0.161***  | 0.131***  | 0.132***  |
ESV p,f
|             |     | (4.65)   | (3.09)  | (4.06)  | (3.10)    | (3.09)    |
| ----------- | --- | -------- | ------- | ------- | --------- | --------- |
| SameCountry |     | 0.173**  |         | -0.000  | 0.268***  | 0.270***  |
p,f
|     |     | (2.25)  |     | (-0.01)  | (2.86)  | (2.86)  |
| --- | --- | ------- | --- | -------- | ------- | ------- |
LeadParRelation p,f   -0.039  -0.082  0.689***  0.334***  0.330***
|     |     | (-0.45)  | (-0.91)  | (9.44)  | (4.34)  | (4.28)  |
| --- | --- | -------- | -------- | ------- | ------- | ------- |
BorrowerParRelation   0.571***  0.561***  0.503***  0.603***  0.604***
p,f
|       |     | (7.38)     | (7.29)     | (8.87)  | (10.77)  | (10.72)  |
| ----- | --- | ---------- | ---------- | ------- | -------- | -------- |
| Size  |     | -0.757***  | -0.757***  |         |          |          |
f
|           |     | (-9.71)    | (-9.79)    |     |     |     |
| --------- | --- | ---------- | ---------- | --- | --- | --- |
|           |     | 13.164***  | 13.075***  |     |     |     |
| ROA  f    |     |            |            |     |     |     |
|           |     | (3.95)     | (3.95)     |     |     |     |
| Leverage  |     | -1.261***  | -1.229***  |     |     |     |
f
|              |     | (-2.71)  | (-2.68)  |     |     |     |
| ------------ | --- | -------- | -------- | --- | --- | --- |
| BtM  f       |     | -0.305   | -0.255   |     |     |     |
|              |     | (-1.43)  | (-1.19)  |     |     |     |
| Tangibility  |     | 0.579    | 0.568    |     |     |     |
f
|          |     | (1.39)  | (1.38)  |     |     |     |
| -------- | --- | ------- | ------- | --- | --- | --- |
| BSMProb  |     | 1.263   | 0.937   |     |     |     |
f
|              |     | (0.43)     | (0.31)     |     |     |     |
| ------------ | --- | ---------- | ---------- | --- | --- | --- |
|              |     | -1.077***  | -1.091***  |     |     |     |
| FacilityAmt  | f   |            |            |     |     |     |
|              |     | (-12.55)   | (-12.70)   |     |     |     |
| Maturity     |     | -0.685***  | -0.668***  |     |     |     |
f
|            |     | (-5.90)    | (-5.80)    |     |     |     |
| ---------- | --- | ---------- | ---------- | --- | --- | --- |
| Secured  f |     | -0.434***  | -0.454***  |     |     |     |
|            |     | (-2.82)    | (-2.94)    |     |     |     |
| Spread     |     | -0.005***  | -0.005***  |     |     |     |
f
|             |     | (-4.06)  | (-4.15)  |     |     |     |
| ----------- | --- | -------- | -------- | --- | --- | --- |
| NCovenants  |     | -0.051   | -0.058   |     |     |     |
f
|                        |     | (-0.72)   | (-0.83)   |         |         |         |
| ---------------------- | --- | --------- | --------- | ------- | ------- | ------- |
|                        |     | 0.013***  | 0.013***  |         |         |         |
| LeadShare              | f   |           |           |         |         |         |
|                        |     | (3.08)    | (3.22)    |         |         |         |
| Model                  |     | OLS       | 2SLS      | OLS     | OLS     | OLS     |
| Industry FE            |     | Yes       | Yes       | No      | No      | No      |
| Facility FE            |     | No        | No        | Yes     | Yes     | Yes     |
| Participant Lender FE  |     | No        | No        | No      | Yes     | Yes     |
| Lead Arranger FE       |     | No        | No        | No      | No      | Yes     |
| Year FE                |     | Yes       | Yes       | Yes     | Yes     | Yes     |
| # of Obs.              |     | 13,999    | 13,999    | 13,999  | 13,999  | 13,969  |
| Adj. R2                |     | 0.27      | 0.26      | 0.64    | 0.69    | 0.68    |
52

Table 6, cont’d.

Panel B: Individual participant lender search-share relation by filing characteristics
|          |     | (1)           | (2)           | (3)           |
| -------- | --- | ------------- | ------------- | ------------- |
|          |     | PartSharep,f  | PartSharep,f  | PartSharep,f  |
| ESV_Curr |     | 0.135***      |               |               |
p,f
|          |        | (2.68)  |           |     |
| -------- | ------ | ------- | --------- | --- |
| ESV_Hist | p,f    | 0.061   |           |     |
|          |        | (0.76)  |           |     |
| ESV_10X  |        |         | 0.143***  |     |
p,f
|                        |        |         | (2.96)  |            |
| ---------------------- | ------ | ------- | ------- | ---------- |
| ESV_Non10X             | p,f    |         | 0.043   |            |
|                        |        |         | (0.57)  |            |
|                        |        |         |         | 1.255***   |
| ESVp,f                 |        |         |         |            |
|                        |        |         |         | (2.86)     |
| ESV * Bog              |        |         |         | -0.013***  |
| p,f                    | f      |         |         |            |
|                        |        |         |         | (-2.67)    |
| Controls               |        | Yes     | Yes     | Yes        |
| Facility FE            |        | Yes     | Yes     | Yes        |
| Participant Lender FE  |        | Yes     | Yes     | Yes        |
| Year FE                |        | Yes     | Yes     | Yes        |
| # of Obs.              |        | 13,999  | 13,999  | 12,315     |
Adj. R2
|     |     | 0.69  | 0.69  | 0.66  |
| --- | --- | ----- | ----- | ----- |

53

Table 7
Individual Participant Lender Search-Share Relation: Lead Arranger Characteristics
Panel A reports summary statistics for measures of lead arranger reputation and experience. Panel B reports coefficient
estimates from estimation of Eq. (5). Main effects for TopLead and SyndExperience are not included as they are
|     |     |     |     | f   |     | f   |     |
| --- | --- | --- | --- | --- | --- | --- | --- |
absorbed by facility fixed effects. All variables are defined in Appendix B. Standard errors are clustered by firm, and
t-statistics are reported in parentheses. ***, **, and * denote two-tailed significance at the 1%, 5%, and 10% levels,
respectively.

Panel A: Summary statistics
|                 |     | N      | Mean   | Std    | P25    | Median  | P75    |
| --------------- | --- | ------ | ------ | ------ | ------ | ------- | ------ |
| TopLeadf        |     | 2,703  | 0.745  | 0.436  | 0.000  | 1.000   | 1.000  |
| SyndExperience  | f   | 2,703  | 0.501  | 0.500  | 0.000  | 1.000   | 1.000  |

Panel B: Regression results
|     |     |     |     | (1)           |     | (2)           |     |
| --- | --- | --- | --- | ------------- | --- | ------------- | --- |
|     |     |     |     | PartSharep,f  |     | PartSharep,f  |     |
|     |     |     |     | 0.357***      |     | 0.266***      |     |
ESVp,f
|                         |     |     |     | (3.75)     |     | (3.36)    |     |
| ----------------------- | --- | --- | --- | ---------- | --- | --------- | --- |
| ESVp,f * TopLeadf       |     |     |     | -0.277***  |     |           |     |
|                         |     |     |     | (-2.76)    |     |           |     |
| ESVp,f * SyndExperience |     |     |     |            |     | -0.197**  |     |
f
|     |     |     |     |     |     | (-2.29)  |     |
| --- | --- | --- | --- | --- | --- | -------- | --- |

| Controls               |     |     |     | Yes     |     | Yes     |     |
| ---------------------- | --- | --- | --- | ------- | --- | ------- | --- |
| Facility FE            |     |     |     | Yes     |     | Yes     |     |
| Participant Lender FE  |     |     |     | Yes     |     | Yes     |     |
| Year FE                |     |     |     | Yes     |     | Yes     |     |
| # of Obs.              |     |     |     | 13,999  |     | 13,999  |     |
| Adj. R2                |     |     |     | 0.69    |     | 0.69    |     |

54

Table 8
Individual Participant Lender Search-Share Relation: Participant Characteristics
Panel A reports summary statistics for participant characteristics. Panel B reports coefficient estimates from estimation
of Eq. (5). All variables are defined in Appendix B. Standard errors are clustered by firm, and t-statistics are reported
in parentheses. ***, **, and * denote two-tailed significance at the 1%, 5%, and 10% levels, respectively.

Panel A: Summary statistics
|     |     |     | N   | Mean  |     | Std  | P25  | Median  |     | P75  |
| --- | --- | --- | --- | ----- | --- | ---- | ---- | ------- | --- | ---- |
LoanMateriality p,f   12,001  9.683  14.059  1.913  4.250  10.364
| ∆Concentration |     |     | 13,999  | 1.452  |     | 4.505  | 0.029  | 0.152  |     | 0.769  |
| -------------- | --- | --- | ------- | ------ | --- | ------ | ------ | ------ | --- | ------ |
p,f
| PartSize   |     |     | 12,001  | 13.660  |     | 1.050  | 13.386  | 13.927  |     | 14.485  |
| ---------- | --- | --- | ------- | ------- | --- | ------ | ------- | ------- | --- | ------- |
p,f

Panel B: Regression results
|     |     |     |     |     | (1)  |     | (2)  |     |     | (3)  |
| --- | --- | --- | --- | --- | ---- | --- | ---- | --- | --- | ---- |

|       |     |     |     |     | PartSharep,f  |     | PartSharep,f  |     | PartSharep,f  |          |
| ----- | --- | --- | --- | --- | ------------- | --- | ------------- | --- | ------------- | -------- |
| ESV   |     |     |     |     | 0.064         |     | 0.114**       |     |               | 1.092**  |
p,f
|                 |     |     |     |     | (1.12)     |     | (2.54)  |     |     | (2.16)  |
| --------------- | --- | --- | --- | --- | ---------- | --- | ------- | --- | --- | ------- |
| LoanMateriality |     |     |     |     | -0.086***  |     |         |     |     |         |
p,f
|                        |     |     |     |     | (-7.39)  |     |           |     |     |     |
| ---------------------- | --- | --- | --- | --- | -------- | --- | --------- | --- | --- | --- |
| ESV  * LoanMateriality |     |     |     |     | 0.013*   |     |           |     |     |     |
| p,f                    |     | p,f |     |     |          |     |           |     |     |     |
|                        |     |     |     |     | (1.75)   |     |           |     |     |     |
| ∆Concentration         |     |     |     |     |          |     | 0.079***  |     |     |     |
p,f
|                           |     |       |     |     |     |     | (11.03)  |     |     |        |
| ------------------------- | --- | ----- | --- | --- | --- | --- | -------- | --- | --- | ------ |
| ESV p,f  * ∆Concentration |     | p,f   |     |     |     |     | 0.001    |     |     |        |
|                           |     |       |     |     |     |     | (0.09)   |     |     |        |
| PartSize                  |     |       |     |     |     |     |          |     |     | 0.020  |
p,f
|                        |     |     |     |     |         |     |         |     |          | (0.13)    |
| ---------------------- | --- | --- | --- | --- | ------- | --- | ------- | --- | -------- | --------- |
| ESV  * PartSize        |     |     |     |     |         |     |         |     |          | -0.074**  |
| p,f                    | p,f |     |     |     |         |     |         |     |          |           |
|                        |     |     |     |     |         |     |         |     | (-1.98)  |           |
| Controls               |     |     |     |     | Yes     |     | Yes     |     |          | Yes       |
| Facility FE            |     |     |     |     | Yes     |     | Yes     |     |          | Yes       |
| Participant Lender FE  |     |     |     |     | Yes     |     | Yes     |     |          | Yes       |
| Year FE                |     |     |     |     | Yes     |     | Yes     |     |          | Yes       |
| # of Obs.              |     |     |     |     | 12,001  |     | 13,999  |     |          | 12,001    |
| Adj. R2                |     |     |     |     | 0.68    |     | 0.69    |     |          | 0.68      |
55

Table 9
Individual Participant Lender Search-Share Relation: Borrower Information Environment
Panel A reports summary statistics for measures of borrower information environment. Panel B reports coefficient
estimates from estimation of Eq. (5). Main effects for NAnalyst, NNews, and CRDummy are not included as they are
absorbed by facility fixed effects. All variables are defined in Appendix B. Standard errors are clustered by firm, and
t-statistics are reported in parentheses. ***, **, and * denote two-tailed significance at the 1%, 5%, and 10% levels,
respectively.

Panel A: Summary statistics
|             |     | N      | Mean   | Std    | P25    | Median  | P75    |
| ----------- | --- | ------ | ------ | ------ | ------ | ------- | ------ |
| NAnalyst  f |     | 2,703  | 2.460  | 0.776  | 2.197  | 2.639   | 2.944  |
| NNews       |     | 2,703  | 2.010  | 2.082  | 0.000  | 1.609   | 3.638  |
f
| CRDummy  |     | 2,703  | 0.298  | 0.457  | 0.000  | 0.000  | 1.000  |
| -------- | --- | ------ | ------ | ------ | ------ | ------ | ------ |
f
| Bog  |     | 1,872  | 85.481  | 6.781  | 81.000  | 85.000  | 90.000  |
| ---- | --- | ------ | ------- | ------ | ------- | ------- | ------- |
f

Panel B: Regression results
|         |     |     | (1)           |     | (2)           |     | (3)           |
| ------- | --- | --- | ------------- | --- | ------------- | --- | ------------- |
|         |     |     | PartSharep,f  |     | PartSharep,f  |     | PartSharep,f  |
| ESVp,f  |     |     | 0.506***      |     | 0.197***      |     | 0.181***      |
|         |     |     | (3.33)        |     | (3.43)        |     | (3.50)        |
-0.139**
| ESVp,f * NAnalyst | f   |     |          |     |          |     |     |
| ----------------- | --- | --- | -------- | --- | -------- | --- | --- |
|                   |     |     | (-2.56)  |     |          |     |     |
| ESVp,f * NNews    |     |     |          |     | -0.027*  |     |     |
f
|                  |     |     |     |     | (-1.74)  |     |          |
| ---------------- | --- | --- | --- | --- | -------- | --- | -------- |
| ESVp,f * CRDummy |     |     |     |     |          |     | -0.130*  |
f
|                        |     |     |         |     |         |     | (-1.77)  |
| ---------------------- | --- | --- | ------- | --- | ------- | --- | -------- |
| Controls               |     |     | Yes     |     | Yes     |     | Yes      |
| Facility FE            |     |     | Yes     |     | Yes     |     | Yes      |
| Participant Lender FE  |     |     | Yes     |     | Yes     |     | Yes      |
| Year FE                |     |     | Yes     |     | Yes     |     | Yes      |
| # of Obs.              |     |     | 13,999  |     | 13,999  |     | 13,999   |
| Adj. R2                |     |     | 0.69    |     | 0.69    |     | 0.69     |

56

Table 10
Individual Participant Lender Search-Share Relation: Alternative Search Windows
This table reports coefficient estimates from the OLS regressions of individual participant lender’s share on individual
participant lender’s EDGAR search volume with alternative search windows (i.e., a variant of Eq. 4). All variables
are defined in Appendix B. Standard errors are clustered by firm, and t-statistics are reported in parentheses. ***, **,
and * denote two-tailed significance at the 1%, 5%, and 10% levels, respectively. # denotes one-tailed significance at
the 10% level.

|     | (1)  |     | (2)  | (3)  |     | (4)  | (5)  |     | (6)  |     |
| --- | ---- | --- | ---- | ---- | --- | ---- | ---- | --- | ---- | --- |
  PartShare   PartShare   PartShare   PartShare   PartShare   PartShare
|     |     | p,f | p,f |     | p,f | p,f |     | p,f |     | p,f |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
[b,e] Search Window  [-180,-151]  [-150,-121]  [-120,-91]  [-90,-61]  [-60,-31]  [-30,-1]
| ESV[b,e]    | 0.040  |     | 0.008  | 0.107**  |     | 0.187***  | 0.079#  |     | -0.064  |     |
| ----------- | ------ | --- | ------ | -------- | --- | --------- | ------- | --- | ------- | --- |
p,f
|                        | (0.61)  |     | (0.12)  | (1.99)  |     | (3.11)  | (1.55)  |     | (-1.50)  |     |
| ---------------------- | ------- | --- | ------- | ------- | --- | ------- | ------- | --- | -------- | --- |
| Controls               | Yes     |     | Yes     | Yes     |     | Yes     | Yes     |     | Yes      |     |
| Facility FE            | Yes     |     | Yes     | Yes     |     | Yes     | Yes     |     | Yes      |     |
| Participant Lender FE  | Yes     |     | Yes     | Yes     |     | Yes     | Yes     |     | Yes      |     |
| Year FE                | Yes     |     | Yes     | Yes     |     | Yes     | Yes     |     | Yes      |     |
| # of Obs.              | 13,999  |     | 13,999  | 13,999  |     | 13,999  | 13,999  |     | 13,999   |     |
| Adj. R2                | 0.69    |     | 0.69    | 0.69    |     | 0.69    | 0.69    |     | 0.69     |     |

57