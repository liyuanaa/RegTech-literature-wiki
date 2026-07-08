| HOW       | DOES BETTER |     | ACCESS         | TO             | PUBLIC     | FIRM        | DISCLOSURES | AFFECT |
| --------- | ----------- | --- | -------------- | -------------- | ---------- | ----------- | ----------- | ------ |
|           |             |     | IPO            | FIRM           | FINANCING? |             |             |        |
|           |             |     |                | A DISSERTATION |            |             |             |        |
| SUBMITTED |             | TO  | THE DEPARTMENT |                |            | OF GRADUATE | SCHOOL      | OF     |
BUSINESS
|     | AND        | THE | COMMITTEE   |         | ON            | GRADUATE            | STUDIES |     |
| --- | ---------- | --- | ----------- | ------- | ------------- | ------------------- | ------- | --- |
|     |            |     | OF STANFORD |         |               | UNIVERSITY          |         |     |
|     | IN PARTIAL |     | FULFILLMENT |         |               | OF THE REQUIREMENTS |         |     |
|     |            |     | FOR         | THE     | DEGREE        | OF                  |         |     |
|     |            |     | DOCTOR      |         | OF PHILOSOPHY |                     |         |     |
|     |            |     |             | Shawn   | Xiaofeng      | Shi                 |         |     |
|     |            |     |             | October |               | 2022                |         |     |

© 2022 by Xiaofeng Shi. All Rights Reserved.
Re-distributed by Stanford University under license with the author.
This work is licensed under a Creative Commons Attribution-
Noncommercial 3.0 United States License.
http://creativecommons.org/licenses/by-nc/3.0/us/
This dissertation is online at: https://purl.stanford.edu/bc403vn4271
ii

I certify that I have read this dissertation and that, in my opinion, it is fully adequate in
scope and quality as a dissertation for the degree of Doctor of Philosophy.
Charles Lee, Primary Adviser
I certify that I have read this dissertation and that, in my opinion, it is fully adequate in
scope and quality as a dissertation for the degree of Doctor of Philosophy.
Ivan Marinovic, Co-Adviser
I certify that I have read this dissertation and that, in my opinion, it is fully adequate in
scope and quality as a dissertation for the degree of Doctor of Philosophy.
Mary Barth
I certify that I have read this dissertation and that, in my opinion, it is fully adequate in
scope and quality as a dissertation for the degree of Doctor of Philosophy.
Brandon Gipper
I certify that I have read this dissertation and that, in my opinion, it is fully adequate in
scope and quality as a dissertation for the degree of Doctor of Philosophy.
John Kepler
Approved for the Stanford University Committee on Graduate Studies.
Stacey F. Bent, Vice Provost for Graduate Education
This signature page was generated electronically upon submission of this dissertation in
electronic format.
iii

Abstract
I study how improved access to public firm disclosures a↵ects private firm financing through IPOs.
TheoryindicatesthatalthoughimprovedaccesstopublicfirmdisclosurescanreduceIPOinvestors’
valuationuncertainty,itcanalsoleadtoincreasedadverseselection. Thistensionleavesthenete↵ect
ofpublicdisclosureimprovementsonIPOpricinguncertain. IexploittheintroductionofEDGARto
examine this question empirically. The results show IPO firm underpricing decreases systematically
as more public peer firms adopt EDGAR. This finding is stronger when IPO investors face more
valuation uncertainty, when peer firms’ information quality is high, when alternative information
sources are scarce, and when peer disclosures contain more industry-wide information. Increased
equityresearchcoverageofpublicpeersalsocontributestothisfinding. Together,theresultssuggest
betterdisseminationofpublicfirmdisclosurescanreducefrictionsforprivatefirmsseekingtoprocure
equity capital.
iv

Acknowledgments
I am incredibly grateful to my advisor, Charles Lee, for his invaluable support and guidance during
my time at Stanford. I am also deeply indebted to my reading committee members, Mary Barth,
Brandon Gipper, John Kepler, and Ivan Marinovic. It has been an honor and a privilege to have
been mentored by them. I will do my best to continue their tradition of mentoring and scholarship.
IthankColleenHonigsbergforhermentorshipsinceIwasanundergraduatestudentatColumbia
University. Without Colleen, I would never think of becoming an academic.
This dissertation has benefited from feedback and comments provided by Anne Beyer, Jung
Ho Choi, Hans Christensen, Anna Costello, Ed deHaan, Mary Margaret Frank, Stefan Huber, Jin-
hwan Kim, Rebecca Lester, Christian Leuz, Xu Lu, Dawn Matsumoto, Charles McClure, Maureen
McNichols, Gregory Miller, Michael Minnis, Abhimanyu Mukerji, Maximilian Muhn, Venky Na-
gar, Suzie Noh, Joseph Piotroski, Haresh Sapra, Kevin Smith, Ido Spector, Christopher Stewart,
Jake Thornock, Edward Watts, Joanna Wu, Anastasia Zakolyukina, Rebecca Zhang, and seminar
participants at Columbia University, Duke University, London Business School, London School of
Economics and Political Science, New York University, Stanford University, University of California
Berkeley, University of Chicago, University of Michigan, University of Rochester, University of Vir-
ginia, University of Washington, and the 2021 Deloitte Doctoral Consortium. I thank Ellen Mo at
Morgan Stanley and several anonymous practitioners for their valuable industry insights.
I thank the donors of Stanford University for financial support during my Ph.D. years. In
particular,IwouldliketothankthedonorsoftheCharlesHorngrenFellowshipFund,theWilliamH.
BeaverPh.D.FellowshipFund,theSykesFamilyFoundationFellowshipFund,theKaneko/Lainovic
International Fellowship Fund, and the David S. Tappan Jr. Fellowship Fund. Their generosity
made this journey possible.
I thank my colleagues and friends in the Ph.D. program, especially Ido Spector, Xu Lu, Charlie
McClure, Eddie Watts, Abhi Mukerji, Stefan Huber, and Chloe Xie. They made my time at the
GSB wonderful.
Special thanks to my biggest cheerleader, YJ Lu, who is always there to support me.
Finally,Iamexceedinglygratefultomymotherforhernever-endingsupport. Herunconditional
love, care, encouragement, andrespectovertheyearsmeantheworldtome. Shealwaysencourages
v

me to follow my heart and do what I think is right. I would not be able to do this without her.
vi

Contents
| Abstract        |                      |                | iv  |
| --------------- | -------------------- | -------------- | --- |
| Acknowledgments |                      |                | v   |
| 1 Introduction  |                      |                | 1   |
| 2 Insitutional  | Setting, Literature, | and Hypothesis | 5   |
2.1 The IPO Process . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 5
2.2 The Use of Peer Firms’ Information in IPO Valuation . . . . . . . . . . . . . . . . . 6
2.3 Related Literature . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 7
2.4 Hypothesis Development . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 9
| 3 Empirical | Strategy |     | 12  |
| ----------- | -------- | --- | --- |
3.1 Setting: Staggered Implementation of EDGAR . . . . . . . . . . . . . . . . . . . . . 12
3.2 Identification and Research Design . . . . . . . . . . . . . . . . . . . . . . . . . . . . 13
3.3 Non-random EDGAR Phase-in Group Assignment: A Discussion . . . . . . . . . . . 15
| 4 Data |     |     | 16  |
| ------ | --- | --- | --- |
4.1 Sample Selection . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 16
4.2 Descriptive Statistics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 16
4.3 Validation Test . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 17
| 5 Results |     |     | 18  |
| --------- | --- | --- | --- |
5.1 Main Result: Access to Peer Disclosures and IPO Underpricing . . . . . . . . . . . . 18
5.2 Toward a Causal Interpretation: Addressing Endogeneity Concerns . . . . . . . . . . 19
5.3 Robustness Checks: Measurement Problems . . . . . . . . . . . . . . . . . . . . . . . 20
5.4 Mechanism . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 21
5.4.1 Informational Hypothesis . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 21
5.4.2 Bookbuilding Hypothesis . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 23
5.4.3 Agency Hypothesis . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 23
vii

5.5 Channels: Information Dissemination vs. Production . . . . . . . . . . . . . . . . . 24
5.5.1 Analyst Information Production . . . . . . . . . . . . . . . . . . . . . . . . . 24
5.5.2 Media Coverage . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 24
| 6 Corroborative | Evidence | 26  |
| --------------- | -------- | --- |
6.1 Investors’ Use of Peer Disclosures . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 26
6.2 Analyst Use of Peer Disclosures . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 27
| 7 Conclusion |             | 29  |
| ------------ | ----------- | --- |
| 8 Tables     | and Figures | 36  |
| A Variable   | Definitions | 50  |
B Treatment Intensity Variable and Identification Strategy 53
viii

List of Tables
1 Sample Selection . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 39
2 Descriptive Statistics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 40
3 E↵ect of Peer Information Dissemination on IPO Underpricing . . . . . . . . . . . . 42
4 Addressing Endogeneity Concerns . . . . . . . . . . . . . . . . . . . . . . . . . . . . 45
5 Addressing Measurement Concerns . . . . . . . . . . . . . . . . . . . . . . . . . . . . 46
6 Mechanism . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 47
7 Information Production Channel . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 48
8 Corroborative Evidence: Spillover E↵ects in the Secondary Market . . . . . . . . . . 49
ix

List of Figures
1 The IPO Process. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 37
2 IPO Underpricing, Gross Spread, and Net Proceeds. . . . . . . . . . . . . . . . . . . 38
3 Assessing the Strength of the Identification Strategy. . . . . . . . . . . . . . . . . . 41
4 Quantile Regression Estimates. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 43
5 Economic Magnitudes and Statistical Significance: Falsification Test. . . . . . . . . . 44
A-1 Construction of Treatment Intensity Variable. . . . . . . . . . . . . . . . . . . . . . 53
A-2 Illustration of Identification Strategy. . . . . . . . . . . . . . . . . . . . . . . . . . . 54
x

Chapter 1
Introduction
Economicgrowthreliesontheformationofcapital,whichcannotbeachievedwithoutwell-functioning
capital markets (Levine, 2005). The market for initial public o↵erings (IPO)—also known as the
“primary market”—is especially important. The IPO market allows fast-growing and innovative
companies to raise capital needed to pursue business opportunities, develop new technologies, and
create jobs—all of which contribute to economic growth (SEC, 2021).
A unique challenge that firms seeking to procure capital from the IPO market face is that the
capitalraisedisconsistentlylessthanwhatafirmwillbeworthafterthefirstdayoftrading. Because
of “IPO underpricing,” American issuers have forfeited more than $200 billion since 1980. As such,
lowering IPO firms’ financing costs is a key focus of securities regulators around the world.
I hypothesize that better access to peer disclosures has the potential to a↵ect IPO underpricing,
because extant studies attribute underpricing to informational problems (see Lowry, Michaely, and
Volkova, 2017 for a review). Specifically, IPO valuation is typically carried out using limited data
and without access to the full range of information commonly available to public market investors
(e.g., historical prices, corporate disclosures, and analyst reports). As such, all participants face
valuation uncertainty that is much larger than the public market. Beatty and Ritter (1986) argue
underpricingreflectsariskpremiumbecauseitreflectstheamountofmoneythataccruestoinvestors
who purchase at the IPO o↵er price as compensation for bearing the uncertainty. Indeed, in their
surveyof336CFOsfromfirmsthatrecentlywentpublic,BrauandFawcett(2006)find“[thesurveyed
CFOs]feelthatunderpricingexistsprimarilytocompensateinvestorsfortakingtheriskofinvesting
intheIPO.”Betteraccesstopeerdisclosuresallowsinvestorstomakemoreinformedchoicesofpeer
firms used in multiples analysis, better understand industry-wide forces, and evaluate the validity
of the use of IPO proceeds, all of which can reduce investors’ valuation uncertainty. Accordingly,
underpricing should decrease.
However, access to peer disclosures could increase IPO underpricing. Participants in the IPO
market do not have equal access to value-relevant information. Therefore, some investors are more
1

CHAPTER 1. INTRODUCTION 2
informed than others and are better at selecting high-quality IPOs. Rock (1986) posits that less
informed investors bear an adverse-selection risk of having a higher chance of choosing low-quality
IPOs than more informed investors. To encourage investor participation, firms underprice their
shares to compensate less informed investors for this adverse selection. As such, prior studies show
underpricingincreasesinadverseselectionandisgenerallylargerinsettingswithagreaterproportion
ofinformedinvestors(MichaelyandShaw,1994;Amihud,Hauser,andKirsh,2003). Ifbetteraccess
to peer disclosures reduces investors’ costs of becoming informed and increases the proportion of
informed investors, uninformed investors will likely bear higher adverse-selection risks and demand
additional compensation in the form of higher underpricing.
Inaddition,themajorityofinvestorsparticipatingintheIPOmarketareinstitutionalinvestors.
Their information acquisition and production abilities are above average. To the extent that IPO
investors can easily acquire and process peer disclosures or produce private information that can
substitute for public information, peer-disclosure dissemination will not a↵ect IPO underpricing.
Given these countervailing forces, the net e↵ect on underpricingis ultimately an empirical question.
Toaddresstheresearchquestion,IexaminetheimplementationoftheElectronicDataGathering,
Analysis, and Retrieval (EDGAR) system. From April 1993 through May 1996, the SEC required
that all public companies begin filing to EDGAR in 10 pre-assigned groups. IPO documents, such
as S-1s, were not filed on EDGAR until all already public firms finished transitioning to EDGAR
filings. An important advantage of this setting is that the staggered implementation was not based
onindustry. Asaresult,economicallysimilarfirmsarenotscheduledtotransitiontoEDGARatthe
same time, creating variation in the number of firms filing on EDGAR within an industry over time
and across industries at a given point in time. This variation provides a powerful setting to study
information spillover by allowing me to accurately observe the public peers’ electronic disclosures
available to IPO investors.
To measure the access of value-relevant information available to primary market investors, I
use variation in an IPO firm’s industry peer disclosures EDGAR. Specifically, I use the number of
firms scheduled to file on EDGAR in the same industry the quarter before an IPO to capture the
accessibility of peer disclosures. For the research design, I regress underpricing on peer disclosures,
firm and deal characteristics, and industry and time fixed e↵ects. This research design compares
underpricing across di↵erent industries at a time, and within an industry over time.1
TheanalysisexploitingtheEDGARsettingproceedsinfivesteps. First, usingasampleof1,743
IPOs, I find the magnitude of underpricing decreases in the number of peers switching to EDGAR.
Second,Iaddresspotentialmeasurementandendogeneityconcernsinanumberofways. Iexplicitly
1UnlikethestaggeredDiDdesigninpapersusingthesamesetting(e.g.,GaoandHuang,2020;Chang,Ljungqvist,
Hsiao,andTseng,2019;Gomez,2020;Bird,Karolyi,Ruchti,andTruong,2020;Goldstein,Yang,andZuo,2021),my
researchdesignusesrepeatedcross-sectionaldata(i.e.,IPOeventswithinayear)anddoesnothaveclear“treatment”
and“control”groupsorclear“pre”and“post”periods. Rather,everyIPOistreated,buttheintensityoftreatment
isdi↵erentfordi↵erentindustriesatatimeandthesameindustryovertime,dependingontheextentofmandatory
EDGARfilingsamongtheIPOfirm’sindustrypeers.

CHAPTER 1. INTRODUCTION 3
showtheimplementationofEDGARdoesnota↵ectprivatefirms’tendencytogopublic. Inaddition,
I show this paper’s findings are robust to two matching approaches, falsification tests with placebo-
treatment timings, alternative measures of underpricing, alternative fixed-e↵ects structures, and
alternative peer definitions.
Third, to better understand the mechanism via which information access a↵ects IPO pricing, I
perform a battery of cross-sectional analyses and falsification tests. Ritter and Welch (2002) posit
that multiple theories are likely to jointly explain underpricing. To provide evidence in support of
my hypothesis, I perform three cross-sectional tests. The intuition behind these partitions is that
if my result is indeed information driven, it should vary along various dimensions of information.
I find my result is stronger when investors’ valuation uncertainty is high, in industries with higher
informationquality,whenalternativesourcesofinformation(e.g.,informationproducedbybusiness
associations and IPO firms’ own disclosures) are scarce and when peer disclosures contain more
industry-wide information. To further rule out the possibility that my finding is explained by
alternative hypotheses, I rely on institutional details and various falsification tests.
Fourth, I explore alternative channels through which information access can a↵ect IPO pric-
ing. Whereas IPO investors can benefit directly from peer firms’ disclosures being more accessible,
EDGAR can indirectly a↵ect IPO valuation through information produced by equity research ana-
lystsandfinancialjournalists. Myfindingssuggestincreasedinitialcoverageofpublicfirmscanhelp
IPO investors make more informed valuation decisions. I do not find a change in media coverage of
IPO firms.
Fifth, because EDGAR search log data are not available in this paper’s sample period, I cannot
directly document IPO investors’ acquisition of peer disclosures. Instead, I use the same EDGAR
setting to examine information spillover within the secondary market. If the implementation of
EDGAR indeed changed the way investors acquire peer disclosures, spillover e↵ects should occur
among public firms as well. Consistent with this prediction, the findings show public firms experi-
ence improved liquidity and price informativeness when investors have better access to peer firms’
information. One limitation of this analysis is that the liquidity and price e ciency improvements
could be driven by small investors who do not have access to the IPO market. To provide further
evidence, Ishowanalystcoverageincreaseswhenequityresearchanalystshavebetteraccesstopeer
disclosures,suggestingEDGARbenefitseventhesophisticatedmarketparticipants. Together,these
tests provide complementary evidence that EDGAR induced market participants to increase their
consumption of peer disclosures.
This study makes two contributions. First, it extends the disclosure processing costs literature
by investigating the economic externalities of information dissemination. As reviewed by Blanke-
spoor, deHaan, and Marinovic (2020), prior research examines extensively how information access
andprocessinga↵ectinvestordecisionsandmarketoutcomes. Thosestudiesfocuson”maine↵ects,”
that is, how the access and processing of a firm’s information a↵ect economic outcomes of the same

CHAPTER 1. INTRODUCTION 4
firm. Building on the idea that economically linked firms share similar institutional characteris-
tics and operating environments (Dye, 1990; Admati and Pfleiderer, 2000), this study extends the
information-processingliteraturebyinvestigatingtheeconomicexternalitiesofdisclosureprocessing
costs.
Second,bystudyinginformationspillover,thisstudyalsocontributestoaliteratureondisclosure
externalitiesinthreedimensions. Thefirstdimensionisthatstudiesondisclosureexternalitiesfocus
on disclosure per se. Those studies exploit cross-sectional variation in the intensity and quality of
corporate disclosure and assume disclosure is costlessly disseminated and equally available to the
investing public. This distinction is important for policymakers: rather than mandating additional
disclosuresfromIPOfirmsorpublicpeers,regulatorscouldinsteadconsiderimprovingmarket-wide
informationdisseminationtofacilitatecapitalformation. Theseconddimensionisthatpriorstudies
on information spillover often rely on cross-sectional variation in public-firm presence. Leuz and
Wysocki (2016) and Roychowdhury, Shro↵, and Verdi (2019) argue these studies are subject to an
endogeneity concern that Manski (1993) call a “reflection problem,” that is, the possibility that
the results reflect industry-wide shocks rather than public-firm presence. This study answers their
calls to address this problem. An innovation of this paper is to overcome the reflection problem
econometrically by exploiting the fact that the SEC predetermines the EDGAR phase-in schedule.
The third dimension is to provide novel evidence of the existence of peer e↵ects on equity analysts
and peer-firm investors. By showing disclosure dissemination encourages information acquisition by
publicpeers’analystsandinvestors, thisstudyenrichesourunderstandingofthescopeofdisclosure
externalities.
Theremainderofthispaperproceedsasfollows. Thenextsectiondiscussestheinstitutionalset-
ting, reviews the literature, and develops the hypothesis. Section 3 outlines the empirical method-
ology. Section 4 describes the data used in the study and presents summary statistics. Section
5 discusses the findings of the paper, and section 6 provides corroborative evidence. Section 7
concludes.
Reproduced with permission of copyright owner. Further reproduction prohibited without permission.