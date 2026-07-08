Does EDGAR implementation affect disclosure? *
Feng Guo
Ivy College of Business
Iowa State University
fengguo@iastate.edu
Tyler K. Jensen
Ivy College of Business
Iowa State University
tkjensen@iastate.edu
Tingting Liu
Ivy College of Business
Iowa State University
ttliu@iastate.edu
This version: Nov 2023
* We are very grateful for helpful comments from Jamie Brown, Brian Baugh, Brian Bratten, Arnie
Cowan, Kelly Cai, Monika Causholli, Ben Commerford, Donna Dudney, Truong Duong, Cameron
Ellis, Jon Garfinkel, Itay Goldstein, Tyler Kleppe, Jiekun Huang, Yonghong Jia, Shunyao Jin, Alex
Johanns, Paul Koch, Jing Kong, Hei-Wai Lee, Erik Lie, Amrita Nain, Charlie McClure, Jeff Payne,
Shaoting Pi, Alberto Martin-Utrera, Aaron Roeschley, Jay Sa-Aadu, Vivek Singh, Roberto Stein, Ashish
Tiwari, Anand Vijh, Qian Wang, Liying Wang, Xiaolu Wang, Michael Wittry, Julie Wu, Yan Xie, Jiajie
Xu, Tong Yao, Dave Ziebart, conference participants at the 2023 Midwest Finance Conference and
seminar participants at Iowa State University, University of Iowa, University of Kentucky, University
of Michigan Dearborn, and University of Nebraska.
Electronic copy available at: https://ssrn.com/abstract=4640519

Does EDGAR implementation affect disclosure?
This version: Nov 2023
ABSTRACT
Using manually-compiled data from firms’ Management Discussion and Analysis section
(MD&A), we investigate whether EDGAR adoption affects firm disclosures. In contrast to
prior literature, which views EDGAR as a pure exogenous shock to information
dissemination, we find that EDGAR adoption also significantly alters firm disclosure
behavior. Post-EDGAR, there is strong convergence across firms in the amount of change
in MD&A disclosure year over year. In particular, firms with high (low) disclosure
variance pre-EDGAR significantly moderate their disclosures to lower (higher) levels to
approach the mean. Moreover, while changes in pre-EDGAR disclosure largely reflect
idiosyncratic firm news, changes in post-EDGAR disclosure more systematically reflect
negative information, which is not fully-incorporated into asset prices around the filing
date. Cross-sectionally, these results appear focused in high litigation risk firms, consistent
with disclosure adjusting to a heightened likelihood of shareholder litigation post-EDGAR.
Our results suggest caution for the growing literature which views the implementation of
EDGAR as a pure shock to information recipients by showing that firm disclosure policy
is significantly affected as well.
Keywords: Firm disclosure behavior; EDGAR adoption; Information technology; MD&A;
Investor underreaction; Market efficiency
JEL Classification: G41; G14; M41
1
Electronic copy available at: https://ssrn.com/abstract=4640519

1. Introduction
The implementation of the Electronic Data Gathering, Analysis, and Retrieval (EDGAR)
system by the SEC in the mid-1990s fundamentally changed the way market participants
access and analyze firm disclosures. This advancement in information technology allows
the dissemination of information from firms to the public at a rapid pace. A growing finance
and accounting literature exploits the staggered implementation of the SEC EDGAR
system as a shock to the dissemination of information to draw causal inference on how the
reduced cost of accessing corporate disclosures affects various outcomes.1 This literature,
however, implicitly assumes that the information content disclosed remains the same. In
this paper, we use unique, manually-compiled data to examine the implementation of
EDGAR as a potential exogenous shock not only to information acquisition costs, but more
importantly, to firm disclosure policy itself. In other words, do firms alter their disclosure
behavior around EDGAR adoption?
The sociolinguistics literature has well-established that the nature of the
information recipients affects the information sender’s language content as well as
linguistic style (Bell, 1984). In the corporate world, a recent study by Cao, Jiang, Yang,
and Zhang (2023) provides intriguing evidence that in the age of Artificial Intelligence,
firms realize that the target audience of their disclosures increasingly involves robots and
algorithms. In response to this change in audience, firms appear to prepare filings that are
receptive to machine parsing and processing and avoid words perceived as negative by
computational algorithms. Accounting literature has also documented that dissemination
1 E.g., Bird, Karolyi, Ruchti and Truong (2021), Gao and Huang (2020), Chang, Ljungqvist, and Tseng
(2023), Chang, Hsiao, Ljungqvist, and Tseng (2022), Guo, Lisic, Stuart, and Wang (2019), Gomez (2023),
Lai, Lin, and Ma (2023), Liu (2019), Ni, Wang, and Yin (2021), Shi (2021).
2
Electronic copy available at: https://ssrn.com/abstract=4640519

of information can be an effective disciplining mechanism for mangers (i.e., disciplining
via dissemination). For example, Dai, Parwada and Zhang (2015) show that media
coverage of insider trading behavior tends to reduce the profits of future trades. As EDGAR
changes the way market participants access information and may serve to further highlight
firm behavior, its implementation may introduce or accentuate incentives for firms to alter
disclosure.
The implementation of the SEC EDGAR system in the mid-1990s unambiguously
reduces investors’ cost of accessing and extracting information from corporate disclosures.
However, this shock to information dissemination technologies may very well alter the
content and linguistic features of the disclosures themselves. Prior to EDGAR adoption,
paper copies of each corporate filing were stored at three different SEC reference rooms
across the country. For each disclosure document, for each firm, only one reader could
access the document at a time. The adoption of the EDGAR system, which created a
centralized digital database of corporate filings, thus dramatically changed how, when and
where these disclosures could be accessed. In addition, this digital repository made these
filings much more permanent, as they could continually be accessed at the click of a mouse.
We hypothesize that in light of EDGAR implementation, managers may
strategically change their disclosure policies to fit the user base which now has on-line
access to financial filings at its fingertips, at virtually no cost. Thus, contrary to the prior
literature’s focus on lower costs of information acquisition, our analysis sheds light on how
regulatory changes and technological advances can affect the disclosure environment, from
both the information recipient and firm perspectives.
3
Electronic copy available at: https://ssrn.com/abstract=4640519

In addition, there are both potential benefits and costs from this dramatic shift in
disclosure environment. Broad dissemination of these disclosures could serve as a
marketing opportunity for the firm by lowering the cost of accessing information for
potential new capital providers. If EDGAR opens pathways to new capital sources, this
channel predicts that firms make timelier, more specific disclosures to improve the
information environment, thereby reducing uncertainty and cost of capital (Diamond and
Verrecchia, 1991; Hughes, Liu, and Liu, 2007).
Conversely, as more stakeholders gain ready access to information from corporate
disclosures, there is potential for increased shareholder litigation risk. In particular, prior
studies show that firms with unusually optimistic language in their disclosures, relative to
otherwise similar firms, experience a heightened risk of being sued by shareholders (e.g.,
Skinner 1994; Rogers, Van Buskirk and Zechman, 2011). This mechanism may incentivize
managers to be more cautious and vague about future operations in order to avoid providing
material which could be used in future lawsuits. Along a related dimension, particularly
specific disclosures may attract the attention of competitors and either invite new entrants
to the industry or provide useful information to competitors (Verrecchia, 1983; Darrough
and Stoughton, 1990). These increased disclosure costs predict that managers reduce
disclosure and “herd” toward other similar firms to avoid appearing unusual.2
Using manually-collected data from SEC documents and corporate filings from
Compact Disclosure from 1990 to 1999, we examine whether, and how, the
implementation of EDGAR affects the management discussion and analysis (MD&A)
2 Following EDGAR implementation, the cost of implementing this “herding” behavior also decreases
substantially as firms can easily access peer disclosures.
4
Electronic copy available at: https://ssrn.com/abstract=4640519

section of a firm’s 10-K. While most other 10-K sections mainly contain stale information
about past performance, the MD&A provides significant new information which aims to
level the informational playing field by providing both a historical and prospective analysis
(Morse 1980; SEC 1989). This section provides managers with an opportunity to convey
their future expectations and strategic plans. This forward-looking view allows for the
most managerial discretion and flexibility in choosing the breadth and depth of topics
discussed (Brown and Tucker, 2011). Consistent with this notion, Cohen, Malloy, and
Nguyen (2020) show that disclosure changes are concentrated in the MD&A section.
Our results suggest that the implementation of EDGAR significantly changed firm
disclosure behavior. Specifically, we find that firms make fewer changes to MD&A
disclosures in the post-EDGAR period. However, there is also significant heterogeneity.
The firms with the largest disclosure changes pre-EDGAR significantly reduce their
disclosure after EDGAR implementation. Conversely, the firms with the smallest
disclosure changes pre-EDGAR now make more substantial changes following EDGAR
adoption. These results suggest that both “low change” and “high change” groups
significantly alter their disclosure policy and converge toward the average level of
disclosure change once EDGAR is implemented. Moreover, firms’ MD&A disclosures
become more similar to their industry peers after filings are included on EDGAR.
Consistent with EDGAR implementation introducing heightened litigation
concerns, we find that firms update MD&A discussions by shifting toward significantly
more negative tone post-EDGAR. Furthermore, firms become more cautious when
discussing positive earnings trends. These two results together suggest that once financial
disclosures are easily accessible to all market participants, firms significantly alter
5
Electronic copy available at: https://ssrn.com/abstract=4640519

disclosure policy to help mitigate litigation risk. We also document that the more negative
sentiment displayed in MD&A sections post-EDGAR is entirely contained within
industries that have been identified to have the highest litigation risk (Francis, Philbrick
and Schipper 1994). Outside of these high litigation industries, there is a positive, albeit
statistically insignificant change in disclosure tone following EDGAR implementation.
We also investigate consequences of changes in disclosure policy after EDGAR
adoption. Specifically, we examine immediate and longer-term stock price reactions to
changes in MD&A disclosure, as well as subsequent operating performance over the next
year. We find that post-EDGAR changes to MD&A disclosure are negatively related to
both short-term (three-day) and longer-term (four- to six-month) stock returns, and also
negatively related to changes in operating performance over the following year. Our results
show that in the post-EDGAR period, changes in MD&A disclosure portend real economic
consequences for the firm. However, this information is not fully incorporated into stock
price when the disclosure is released. Rather, it is impounded into prices with a significant
delay. As before, we again document that these subsequent negative stock and operating
performance outcomes for post-EDGAR disclosure changes are centered within firms in
high litigation industries. These findings further support our claim that firms shift
disclosure behavior around EDGAR implementation, at least in part, due to heightened
concerns about shareholder litigation.
Our paper makes contributions to several strands of literature. First, it contributes
to the extensive literature on financial reporting and disclosure. An expanding literature
investigates the effect of information acquisition and dissemination using the technological
shock associated with staggered implementation of the SEC EDGAR system (e.g.,
6
Electronic copy available at: https://ssrn.com/abstract=4640519

Goldstein, Yang, and Zuo, 2023; Gao and Huang, 2020). Most of these studies use the
event as a natural experiment which exogenously lowers the cost of information acquisition
for investors. However, these studies treat the disclosure environment as fixed and imply
that any resulting firm or market implications stem from the broader dissemination of the
static disclosure behavior. Our paper adds to this literature by investigating managerial
disclosure strategies in response to information shocks which change the potential audience
and the cost of accessing information. Moreover, our results suggest that any observed
changes in corporate outcomes around EDGAR adoption may be attributable to both
changes in the dissemination of information as well as changes in firm disclosures.
Second, our paper adds to the literature assessing how information production and
dissemination affect asset prices. A recent paper by Cohen, Malloy, and Nguyen (2020)
shows that changes to financial reports most likely reflect negative information.
Furthermore, the negative effects are not immediately impounded into stock prices upon
the filing date, as these disclosure changes significantly predict future negative returns. Our
findings show that negative information contained in changes to MD&A and the associated
negative return predictability is only observed in the post-EDGAR period. These results
suggest that it is only after disclosures are widely disseminated via EDGAR, and
consequently firms perceive increased litigation risk, that managers become more cautious
and are more likely to convey negative news in MD&A disclosures. However, it appears
that the market does not seem to fully recognize this implication, resulting in significant
negative drift in stock price after substantial changes in MD&A disclosure. Our paper is
therefore related to both the literature on litigation costs and managerial disclosure choices
(Skinner, 1994; Kasznik and Lev, 1995; Rogers, Van Buskirk, and Zechman, 2011; Hanley
7
Electronic copy available at: https://ssrn.com/abstract=4640519

and Hoberg, 2012; Houston, Lin, and Wei, 2019; Cazier, Merkley, and Tseu, 2020) and
the literature on price underreaction to information disclosure (see the reviews of
Hirshleifer 2001; Tetlock 2014).
Finally, our study is related to the literature on textual analysis of MD&A
disclosures. In 1980, the SEC mandated MD&A disclosure, requiring a discussion of
liquidity, capital resources, changes in financial condition and results of operations.3 The
literature suggests that, indeed, the MD&A section is one of the most read and most
important components of the financial statements (e.g., Tavcar, 1998; Knutson, 1993;
Rogers and Grant, 1997). However, Brown and Tucker (2011) show that over time, while
MD&A disclosures have become longer, they have become less informative and more
similar to prior documents. Our results suggest that EDGAR implementation also
contributes to firm disclosure convergence. Post-EDGAR, firms appear to produce MD&A
disclosures that are more similar to previous years and also more similar to industry peer
disclosures. However, even though disclosure behavior converges, our results suggest that
EDGAR has not unequivocally made MD&A disclosure less informative. Even though
these important sections now contain a larger amount of more similar language, the unique
differences from one year to the next are more predictive of future results and also more
likely to contain negative news. Thus, for these particular deviations from prior disclosure,
MD&A content appears to be more informative, post-EDGAR.
2. Prior Literature
3 https://www.sec.gov/rules/interp/33-6835.htm#P24_2987
8
Electronic copy available at: https://ssrn.com/abstract=4640519

EDGAR adoption unambiguously lowered the cost of accessing firm financial
disclosures. The important consideration for our study is whether or not this cost reduction
appears to have shifted who is accessing these disclosures or how they are utilizing them.
Stated differently, if, post-EDGAR, the population of information receivers is identical to
pre-EDGAR, it is not clear that firm disclosure policy should change around this event.
This is the prevailing assumption underlying recent studies that utilize EDGAR
implementation as a pure shock to information dissemination (e.g., Goldstein, Yang, and
Zuo, 2023; Gao and Huang, 2020). Conversely, if disclosures are received by different
users or utilized in a different fashion post-EDGAR, firm disclosure policy should change
to fit this new audience or purpose.
Since our setting involves compelled disclosure, the choice variable for the firm is
the degree of specificity to provide in the MD&A section. As one intuitive and simple
measure of specificity, we utilize the change in disclosure for a given firm from one year
to the next (1 – cosine similarity from prior year to current year) as a proxy for the exactness
of a firm’s disclosure policy. A firm that adjusts disclosure more significantly from one
year to the next provides more precise and/or timely disclosure relative to a firm which
uses largely similar language from year to year and only provides minimal updates.
If firms view EDGAR implementation as significantly altering the disclosure
audience, their revised disclosure strategy could take two opposite forms. First, if the
broader and cheaper information access represents an opportunity for firms to attract new
capital providers, firms may try to display a more lucent information environment. Prior
disclosure theory suggests that more precise, specific disclosures can lower firms’ costs of
capital as the information environment becomes more transparent (Diamond and
9
Electronic copy available at: https://ssrn.com/abstract=4640519

Verrecchia, 1991; Hughes, Liu, and Liu, 2007). Thus, utilizing our measure of disclosure
change, annual differences in MD&A, we would expect changes in MD&A to increase
post-EDGAR if the firm endeavors to attract new capital providers who now have easier
access to the disclosure.
Second, the cheaper and easier access to information post-EDGAR could also
represent a significant cost of delivering more precise, timely disclosure. Given that
competitors can now more easily access information through EDGAR, more specific
MD&A disclosure may reveal sensitive proprietary information to rivals or invite new
entrants to the industry (Verrecchia, 1983; Darrough and Stoughton, 1990). As a result,
firms may reduce disclosure, causing the MD&A section to become more similar and less
informative from year to year after the EDGAR implementation.
Moreover, EDGAR implementation can increase the relevance of litigation risk due
to the easier access to financial disclosures by potentially litigious receivers of information.
Unlike many prior disclosure settings, where early voluntary disclosure is proposed as a
potential deterrent to subsequent litigation (e.g. Skinner 1994), here we assess changes in
mandatory disclosure from one year to the next. Thus, in our setting, it is not immediately
clear that there is a consistent, directional prediction between disclosure changes and
litigation risk across the entire cross-section of firms. For example, a firm that never
changes its MD&A section is likely failing to update shareholders on materially relevant
news and could be subject to litigation if a negative event were to occur. Conversely, a
firm that provides an excessive amount of variation in its MD&A section may provide
disclosures that are overly specific or substantively different from peers and subject to legal
scrutiny. Therefore, similar to the implications of Rogers, Van Buskirk and Zechman
10
Electronic copy available at: https://ssrn.com/abstract=4640519

(2011), it may be the firms that provide unusual disclosure (and especially unusually
optimistic disclosure) relative to their peers which invite heightened litigation risk.
If EDGAR implementation increases firms’ litigation risk, managers may attempt
to “herd” in their disclosure behavior in order to avoid appearing unusual. “Herding” in
disclosure also helps protect firms from revealing sensitive proprietary information to
industry competitors. This “herding” possibility is also much less costly post-EDGAR
since firms can easily access peer disclosures as well. To test the validity of these
propositions, we detail the institutional setting and data in the next section.
3. Institutional background, sample, variable construction, and summary statistics
3.1. Institutional setting
Since its inception in 1933, the SEC has created a regulatory environment based on
the premise that full disclosure of public companies’ business and financial status produces
the most efficient and fair financial markets. SEC filings were originally submitted on
paper and were available only by hard copy. Beginning in the 1970’s, an SEC contractor
started creating and distributing microfiche copies to three designated SEC public reference
rooms (in Washington DC, New York and Chicago). If individuals were interested in
viewing these disclosures, they had to request them directly from the company, purchase
the financial reports from an intermediary, or visit one of these three SEC reference rooms
(Asthana, Balsam, and Sankaraguruswamy, 2004).
In 1984, the SEC began the EDGAR pilot program. The purpose was to create an
electronically accessible database to provide a more efficient and cheaper method of
information dissemination. However, electronic filing was not mandated until 1993. On
11
Electronic copy available at: https://ssrn.com/abstract=4640519

February 23, 1993, the SEC issued release No. 33-6977 to provide a gradual phase-in
schedule which mandated that all firms file SEC documents electronically, thereby
requiring all public firms’ disclosures to be transmitted to EDGAR. The SEC created ten
groups of filers, each with a mandatory date by which they needed to transition to EDGAR.
The first group, CF-01, was scheduled to enter before April 26, 1993 and the last group
was scheduled to enter by May 1996. These rulings applied to a total of 10,414 firms,
representing all publicly-traded securities. Appendix A provides a timetable for the phase-
in schedules for these ten groups.
The implementation of EDGAR clearly changes the channel by which firms
disclose public information and, perhaps more importantly, the means by which investors
acquire information (Drake, Roulstone, and Thornock, 2015). After EDGAR, all investors,
as well as other market participants, can instantaneously access the financial disclosures
for any firm with little cost. Prior studies document that EDGAR adoption increases the
market reaction to the corporate filings, suggesting that access to information represented
a significant constraint to market participants prior to EDGAR implementation. Qi, Wu,
and Haw (2000), Asthana and Balsam (2001), and Griffin (2003) all find significant market
reactions to 10-K disclosure after the implementation of EDGAR, whereas there are no
significant market reactions to 10-K filings prior to the adoption of EDGAR. In addition,
using actual EDGAR website traffic from 2008 to 2011, Drake, Roulstone, and Thornock
(2015) observe 184 million unique requests, representing 9.8 million unique users. Of these
requests, Forms 10-K, 10-Q, and 8-K are the most highly accessed filing types. Gao and
Huang (2020) find evidence that trades by Internet-enabled individual investors become
more informative about future stock returns after EDGAR. They also provide evidence that
12
Electronic copy available at: https://ssrn.com/abstract=4640519

EDGAR implementation improves the amount and accuracy of information provided by
sell-side analysts.
All of the above findings suggest a dramatic impact of EDGAR implementation on
the ease and cost for investors to access information. However, to date, there has not been
clear evidence of whether or not EDGAR implementation had any impact on the
information that is disclosed by firms. In the next sub-section, we describe the empirical
setting we design to answer the important question of if, and how, EDGAR implementation
changed firm disclosure policy.
3.2. Sample and key variable construction
We manually collect data related to the EDGAR program from a set of photocopies
of SEC documents. Appendix B of SEC’s release No. 33-6977 (February 23, 1993)
provides the firm name, CIK and the assigned group number (from CF-01 to CF-10).4 The
list contains 11,386 unique firms with identifiable Central Index Key (CIK), company
names and group. We match the companies on the list to Compustat by historical CIK. We
are able to match 5,314 firms which are included on the phase-in schedule and also appear
in both CRSP and Compustat as of January 31, 1993, the month-end immediately before
the release.
In Table 1, Panel A we detail how we arrive at our final sample from this original
set of firms. We start with the total observations on Compustat and CRSP for years 1990
(three years before the EDGAR start date for the first group) through 1999 (three years
4 According to Gao and Huang (2020), SEC has no record on how the groups are determined. We run a
number of placebo tests to confirm that the possibility of non-random group assignment does not drive our
results.
13
Electronic copy available at: https://ssrn.com/abstract=4640519

after the EDGAR start date for the last group), which results in 77,035 firm-years. We then
match our list of 5,314 firms identified on the phase-in schedule to these Compustat and
CRSP observations which leaves 41,993 firm-year observations remaining. We eliminate
firm-year observations which are not covered by Compact Disclosure, do not have at least
one observation before and after EDGAR implementation, and those with missing variable
data, resulting in a sample of 27,180 observations. For most of our regression analysis, we
restrict our sample to observations three years before and three years after the mandatory
EDGAR adoption date for each group, resulting in 21,721 firm-year observations in most
analyses.5
Compact Disclosure allows us to obtain corporate filings before and after the
implementation of EDGAR filings. The Compact Disclosure database includes extracted
text and tables from 10-Ks and other filings starting in 1986. Each year, Compact
Disclosure issues one or two CD-ROMs which contain the most current information
available for each firm as well as several previous years of financials. To generate our
dataset of disclosures, we utilize all Compact Disclosure CDs from 1990 to 1999. We then
employ a Python software program to extract all MD&A text for each firm from each
Compact Disclosure CD. We are able to utilize CUSIP number from Compact Disclosure
to merge with our other necessary databases, Compustat and CRSP. For observations that
cannot be identified using CUSIP, we manually match them with CRSP/Compustat.6
5 In other words, firms can only appear in our regression data set for a maximum of seven years (three years
before EDGAR, the EDGAR adoption year, and three years after EDGAR)
6 While CUSIP is readily available for most observations on Compact Disclosure, there are some issues in
early years. We find that in certain Compact Disclosure CDs, the default empty cusip field is “0000000000”
and there are also occasional reversals or truncations of the last digit of CUSIP. We perform manual matches
in the few cases where we cannot match the first 8 digits of the CUSIP. This matching procedure is therefore
not perfect in all cases, but in the few observations with the potential for mismatches, any errors should
represent noise as opposed to bias in our data.
14
Electronic copy available at: https://ssrn.com/abstract=4640519

Our key variable of interest is the within-firm disclosure similarity of the MD&A
section of a 10-K from one year to the next. Our primary proxy is the cosine similarity
between the two documents (prior year and current year), which is a standard measure in
both the finance literature and accounting literature (e.g., Hanley and Hoberg, 2010;
Hoberg and Phillips, 2010).7 This cosine similarity value represents how similar the text
of a given firm’s MD&A section is to the text of the MD&A section for the same firm in
the prior year. Then, since we are mainly interested in disclosure changes from year to
year, we transform this value into a disclosure difference score, 1 – cosine similarity. These
two transposed metrics, disclosure similarity and difference, will allow us to test whether
EDGAR implementation affected individual firm disclosure behavior.
After testing whether EDGAR implementation changed firm disclosure policy, we
then utilize these same disclosure change measures to assess how the MD&A were
impacted by EDGAR implementation. Subsequently, we then examine if there are any
effects on stock returns or operating performance following the potential shift in disclosure.
These subsequent empirical tests allow us to test whether the disclosure changes were
associated with any real effect on the firm’s performance or market participants’ perception
of the firm.
3.3. Summary Statistics
Table 1 Panel B provides summary statistics for our disclosure difference score
(“Difference Score”) in addition to a host of various MD&A disclosure variables and a
7 As robustness tests, we also construct Jaccard similarity as in Cohen, Malloy, and Nguyen (2020), and a
revised similarity score as in Brown and Tucker (2011). All our results remain robust using these alternative
similarity measures.
15
Electronic copy available at: https://ssrn.com/abstract=4640519

number of controls. From Panel B of Table 1 it is clear that there is a relatively small
amount of change in MD&A sections from year to year, with only approximately 9.2%
difference, on average, across all firms. We list average number of words, Fog index,
Flesch index and Kincaid index values, representing metrics of MD&A section readability,
all of which are consistent with prior literature (e.g., Li (2008)). We also include three
measures of disclosure tone: Sentiment, Negative and Positive, stemming from the
Loughran and McDonald (2011) word lists. Overall, our MD&A disclosures appear to
have more negative tone as opposed to positive, reflected in average value of “Positive”
which is less than “Negative” and subsequently a negative mean value of “Sentiment.” The
remaining items listed in Panel B represent control variables for our empirical analysis.
All variables included in these summary statistics are defined in Appendix A.
4. Empirical Results
4.1. Does EDGAR implementation affect firm disclosure policy?
Having defined our main variable of interest, disclosure difference score, and
presented summary statistics, we next evaluate whether disclosure changes are influenced
by EDGAR adoption. We first examine this association visually, to assess the trend in
disclosure difference score around EDGAR adoption. In Figure 1 Panel A, we present the
average disclosure difference score in our sample relative to EDGAR event-time. In
particular, the X-axis plots annual values from three years prior to EDGAR adoption (-3)
to three years after EDGAR adoption (3), with year 0 representing the EDGAR adoption
year. Over this event-time window, it appears that disclosure changes drop significantly,
with an especially steep decline in disclosure changes in the years surrounding EDGAR
implementation, year 0 and year 1. Furthermore, in the subsequent years after adoption,
16
Electronic copy available at: https://ssrn.com/abstract=4640519

years 2 and 3, values appear to stabilize at the new lower level of average disclosure
difference.
The graph in Panel A of Figure 1 suggests that disclosure changes from year-to-
year decline around EDGAR implementation, on average. However, it is possible that
there are heterogeneities in disclosure changes depending on the pre-EDGAR level of
disclosure. In Panel B of Figure 1, we plot a similar graph, but with three separate lines,
representing terciles of the average disclosure difference score during the pre-EDGAR
period (year -3 and year -2). Strikingly, the “high change group” decreases its disclosure
difference score dramatically around EDGAR implementation, while the “low change
group” actually increases its disclosure difference score. Moreover, the remaining tercile
in the middle experiences virtually no change in disclosure score across the EDGAR event-
time window. Taken together, the results in Figure 1 suggest that there is a general pattern
of reduced disclosure changes around EDGAR adoption, but that significant cross-
sectional variation exists, depending on whether or not the firm previously deviated
significantly from the median level of disclosure changes (high change group or low
change group).
These visual depictions suggest further empirical analysis to evaluate the general
association between disclosure changes and EDGAR adoption as well as test for any cross-
sectional variation in the impact of EDGAR on disclosure. In Table 2, we regress
disclosure difference score on an indicator variable (“Edgar”) that takes a value of 1 when
the firm’s 10-K appears on EDGAR in the current year and zero otherwise. From Model
(1), where we include the Edgar indicator as the sole explanatory variable, we observe a
17
Electronic copy available at: https://ssrn.com/abstract=4640519

negative and significant coefficient of -0.013 (t-statistic -12.45)8. This association suggests
that once a firm’s disclosures are included on EDGAR, there is significantly less change in
the MD&A section from one year to the next. This finding offers the first initial evidence
that disclosure does change following EDGAR, in contrast to the prior studies which utilize
EDGAR solely as a shock to information dissemination.
In Models (2) and (3), we repeat the same basic regression, while adding a host of
empirically motivated control variables and industry fixed-effects, respectively. In both
cases, EDGAR adoption remains strongly associated with reduced changes in MD&A
disclosure. In addition, many of the control variable coefficients retain logical sign and
significance, given prior literature. For instance, smaller firms change more, consistent
with their more volatile operating environments. R&D firms change less, consistent with
a heightened possibility of proprietary costs associated with providing more descriptive
disclosure changes. Firms with higher acquisition costs also have more disclosure changes,
as expected with disclosure of new information regarding the takeover of the target firm.
In total, these results from Table 2 suggest that EDGAR implementation
significantly reduced the amount of disclosure change from one year to the next. This
evidence also counters prior research which implicitly assumes that the primary impact of
EDGAR is an increase in the dissemination of information and a decrease in the cost of
accessing that information. Our results suggest that any significant change in firm or
market outcomes related to the introduction of corporate disclosures being listed on
8 These t-statistics, as well as all future t-statistics listed in regression tables are based on standard errors
clustered by company.
18
Electronic copy available at: https://ssrn.com/abstract=4640519

EDGAR potentially stems from (at least) two distinct sources, both adjustments in
disclosure policy and changes to information dissemination.
In Table 2, we also find evidence suggesting that the implementation of EDGAR
results in firms being more cautious about disclosing too much information and either
allowing (potential) competitors to learn proprietary information or inviting potential
future litigation. The significantly negative effect of EDGAR implementation on disclosure
difference score, on average, is similar to the implications drawn from the visual depiction
in Figure 1 Panel A.
We also notice a slight decrease in the disclosure change just prior to EDGAR
implementation in Panel A of Figure 1. It is plausible that companies might alter their
disclosure practices upon becoming aware of the SEC’s phased introduction schedule, even
prior to the actual implementation of EDGAR (an announcement effect rather than an
implementation effect). In Appendix D, we conduct empirical tests to explore this
possibility and find a minor effect from the announcement. However, the primary impact
appears to stem from the actual adoption of the EDGAR system. For example, the
“implementation” coefficient appears to be roughly five to seven times larger in magnitude
than the “announcement” coefficient in regressions explaining disclosure changes,
depending on the model employed.
Our next analysis empirically examines the cross-sectional distribution of these
effects, similar to tercile plots depicted in Figure 1 Panel B. In Table 3, we utilize a similar
regression methodology to the prior table, but with indicator variables to explicitly identify
the “high change” and “low change” groups, which are again classified based on the top
and bottom tercile of pre-EDGAR (year -3 and year -2) disclosure changes, respectively.
19
Electronic copy available at: https://ssrn.com/abstract=4640519

We include both a “High Change Group” and “Low Change Group” indicator variable in
the regression as well as interaction terms with the EDGAR implementation dummy. From
Model (1) of Table 3, where we only include these EDGAR and high/low change group
variables as regressors, it appears that the average effect of Edgar has now become
insignificant (coefficient of 0.001, t-statistic of 0.69). Since we explicitly identify the high
and low terciles separately, the insignificance of this variable suggests that EDGAR
implementation does not impact the disclosure policy for the “middle” tercile of firms.
As expected, given the construction of the variables, the high change group appears
to contain higher disclosure difference scores while the low change group contains lower
disclosure difference scores. However, consistent with the pattern depicted in Figure 1
Panel B, these effects significantly reverse in both cases after EDGAR adoption (Edgar ×
High Change Group coefficient -0.060, t-statistic -25.12 and Edgar × Low Change Group
coefficient 0.019, t-statistic 9.87). These associations suggest that following the
implementation of EDGAR, firms that previously changed their disclosure significantly
from year to year, now change their MD&A sections much less from one year to the next.
Conversely, firms that formerly only changed disclosures marginally, now make more
significant changes in MD&A disclosures year over year, once these documents are
distributed electronically via EDGAR. In addition, the reason for the overall decline in
disclosure score for the whole sample is that the effect on the high change group is much
more substantial than the effect on the low change group, again consistent with the visual
evidence of these patterns in Figure 1 Panel B.
Moving to Models (2) and (3), we find very similar empirical results and identical
implications once we introduce a host of control variables in Model (2) and add industry
20
Electronic copy available at: https://ssrn.com/abstract=4640519

fixed-effects in Model (3). As in Table 2, many of the coefficients on the control variables
still retain their predicted sign and significance from prior literature. These subsequent
results in Models (2) and (3) suggest that the convergence pattern in disclosure difference
scores around EDGAR adoption is robust and not driven by previously documented
associations of corporate variables with disclosure or the unique impact of certain
industries. The findings in Table 3 also reinforce the visual trends suggested in Figure 1
Panel B. There appears to be an optimal level of disclosure change post-EDGAR, as both
low-disclosure-change firms and especially high-disclosure-change firms significantly
alter their disclosure policy and converge toward the average level of disclosure change
once EDGAR is implemented.
The disclosure patterns uncovered in Figure 1 Panel B and Table 3 also provide
evidence suggesting that firms prefer to converge toward the middle of the disclosure
distribution in order to prevent appearing unusual and perhaps inviting heightened
litigation concerns or increased competition. At this point, we also cannot rule out cross-
sectional differences which simultaneously support both a marketing appeal to a wider
audience of capital providers and also a litigation risk/proprietary cost explanation,
whereby low change firms increase disclosure to lower costs of capital while high change
firms decrease disclosure to avoid bearing enhanced litigation or proprietary costs. In our
subsequent analyses, we attempt to further distinguish these two mechanisms by examining
how MD&A sections change around EDGAR and the impact of these disclosure changes
on market and firm outcomes going forward.
We next examine whether firms are learning from, and converging toward, the
disclosure policy of their industry peers when EDGAR is implemented. For example, if
21
Electronic copy available at: https://ssrn.com/abstract=4640519

firms prefer to move toward the median disclosure firm, it might be sensible to look toward
other firms in the industry that are already required to use EDGAR in order to mimic their
disclosure policies. In Figure 2, we utilize the text-based network industry classification
(TNIC-3) of Hoberg and Phillips (2016) to identify industry peers. For each pair of firms
within the same industry, we then calculate how similar their MD&A disclosure scores are
in each calendar year. We plot changes in disclosure similarity among industry peers over
time. In the years leading up to EDGAR implementation, 1991 to 1995, disclosure
similarity between peers steadily increases within a relatively small range (positive values
of disclosure similarity change between 0.007 and 0.014) However, starting from 1996
and particularly in 1997, the first two years after all firms are required to transmit their
disclosures via EDGAR (the mandatory filing date for the last group of firms is May 6,
1996), the disclosure similarity between peer firms increases substantially (changes in
similarity of 0.015 and 0.019, respectively). Thus, it appears that once all firms provide
disclosures on EDGAR, there is a significant amount of learning, which is incrementally
larger than the prior positive trend, from rival disclosures and firms in the same industry
converge disclosure toward one another. This increase in peer disclosure similarity
continues to remain high in 1998 as well.
Having shown this visual increase in peer disclosure similarity post-EDGAR, we
next turn to regression analysis to provide a more rigorous empirical test of this association.
In Table 4, we regress cosine similarity score between two peer firms in the same TNIC-3
industry on EDGAR implementation. In Model (1), where EDGAR implementation
variables are the sole regressors, we find that if one of the pair firms is required to disclose
on EDGAR but not the other (Edgar one firm only = 1), there is no significant impact of
22
Electronic copy available at: https://ssrn.com/abstract=4640519

EDGAR implementation on peer disclosure similarity (coefficient 0.002, t-statistic 1.17).
However, once both firms are required to transmit their disclosures via EDGAR (Edgar
both firms = 1), there is a statistically significant increase in the similarity of the two peer
firms’ MD&A disclosures (coefficient 0.030, t-statistic 16.25).
In Models (2) and (3), we introduce control variables and pair fixed-effects,
respectively. Unlike previous tables, these control variables are now the absolute
differences in values between the two peer firms. By adding these controls, we hope to
mitigate the possibility that differences in some known corporate variable across the two
peer firms is driving disclosure similarity as opposed to EDGAR implementation. In both
Model (2) and (3), peer disclosure similarity is again significantly higher once both peer
firms are required to disclose on EDGAR. However, in the more robust empirical settings
of Models (2) and (3), we also find a significant impact on disclosure similarity even once
one firm is required to transmit its filings via EDGAR. This positive and significant
coefficient on Edgar one firm only suggests that firms begin to adjust their disclosures to
move toward industry peers that have already begun utilizing EDGAR even before the time
the focal firm is required to disclose on EDGAR. However, in both Models (2) and (3),
the impact of having both firms disclose on EDGAR is nearly twice as large as the impact
of only one firm being required to utilize EDGAR.
The implications of Figure 2 and Table 4 suggest that a firm begins to adjust its
disclosure behavior toward industry peers around, but especially after, EDGAR
implementation. These findings reinforce our earlier evidence that once all disclosures are
easily publicly available, firms seek to converge their disclosures toward the average firm
in order to avoid appearing unusual. In the next section, we examine how these disclosure
23
Electronic copy available at: https://ssrn.com/abstract=4640519

changes around EDGAR adoption are manifested in features of the actual text of the
MD&A disclosure.
4.2. How does EDGAR implementation change firm disclosure?
We next examine what types of changes firms make when MD&A disclosures are
updated and whether these changes are systematically different between the pre- and post-
EDGAR period. We utilize sentiment category identifiers and word lists (e.g., measures
of negative and positive words) from the Master Dictionary of Loughran and McDonald
(2011). We have three main dependent variables: change in negative tone (Δnegative),
change in positive tone (Δpositive), and change in sentiment (Δsentiment, positive tone
minus negative tone). We regress these three measures on the Edgar dummy, our
Disclosure Difference Score, and the interaction between the two. To ease the
interpretation of the standalone variable, we standardize the difference score to have mean
equal to zero and standard deviation equal to one.
Table 5 reports the results of these three regression models. In Model (1), where we
examine the impact of disclosure changes on differences in negative tone, we find that on
average, in the pre-EDGAR implementation period, changes in MD&A disclosure are more
reflective of bad news, evidenced by the significant positive coefficient on Disclosure
Difference Score (coefficient 0.015 and t-value 2.96). Moreover, these effects are even
stronger in the post-EDGAR period, as the coefficient on Edgar × Score is significantly
positive (coefficient 0.017 and t-value 2.09). In contrast to these increases in negative tone
for firms with more substantial disclosure changes around EDGAR implementation, in
Model (2), where we assess the impact on positive tone, we find an overall decrease in
positive tone (Edgar coefficient -0.013 and t-value -3.00). However, there does not appear
24
Electronic copy available at: https://ssrn.com/abstract=4640519

to be an incremental impact of disclosure differences as the coefficient on Edgar × Score
(-0.004 and t-value -0.73) is statistically indistinguishable from zero. Finally, in Model (3),
when we utilize Δsentiment as the dependent variable (positive – negative), the
implications mirror the findings from Model (1). We again observe that more substantial
disclosure changes are associated with lower net sentiment (Disclosure Difference Score
coefficient -0.014 and t-value -2.35) and that this effect is incrementally stronger post-
EDGAR (Edgar × Score coefficient -0.019 and t-value -1.98). Overall, these results in
Table 5 suggest two important conclusions. First, when firms adjust MD&A disclosures
to a larger degree from one year to the next, they shift toward using more negative tone.
And second, this association is significantly stronger after the implementation of EDGAR.
These findings appear to indicate that firms update disclosure to be more conscientious
about acknowledging bad news and that this motivation is especially strong once these
disclosures are easily publicly viewable following EDGAR adoption. These results
provide further evidence suggesting that firms perceive an increased risk of litigation once
disclosures are publicly available and in response, they are more forthcoming about
negative news.
Along this same line of inquiry, a recent paper by D’Augusta and DeAngelis (2020)
documents that disclosure tone can be used to downplay positive changes in earnings to
attenuate future growth expectations. In addition to litigation risk resulting in more
forthcoming disclosure of bad news, firms may also want to constrain positive expectations
to assure that market participants are not overly optimistic and therefore subsequently
disappointed. We investigate whether EDGAR implementation affects such behavior when
the firm experiences positive earnings growth. In Table 6, we regress the three tone
25
Electronic copy available at: https://ssrn.com/abstract=4640519

measures used in Table 5 on the Edgar implementation dummy, a Positive Earnings
Growth dummy, and the interaction between the two dummy variables. Positive Earnings
Growth dummy equals one if the firm’s reported earnings are higher than its previous year,
and is zero otherwise.
Consistent with our expectation, we find strong evidence suggesting that, in the
post-EDGAR implementation period, managers are significantly more cautious in
describing positive earnings news. For example, from the results of Model (1), where we
examine changes in negative tone, we find that there is less negative sentiment when
earnings growth is positive (Positive Earnings Growth coefficient -0.207 and t-value -
20.78). However, this effect is muted post-EDGAR as the Edgar × Positive Earnings
Growth coefficient is significantly positive (0.042 and t-value 3.14). We find the exact
opposite association for changes in positive tone in Model (2). Here, positive earnings
growth suggests more positive tone, but this effect is significantly dampened post-EDGAR.
Combining these two metrics to assess net changes in sentiment in Model (3), we find that
overall MD&A tone is 30.1% higher when there is a positive earnings growth (coefficient
0.301 and t-value 24.25), yet this effect decreases by 6.2% following EDGAR
implementation. The results of Table 6 suggest that although firms appear to adjust the
tone of their disclosures to match with trends in earnings, they are more cautious in doing
so after EDGAR adoption. In particular, in response to positive earnings growth, post-
EDGAR, firms remove less negative tone and also introduce less positive tone, compared
to the pre-EDGAR environment. This result is consistent with perceived increased
litigation costs affecting disclosure behavior post-EDGAR, as managers are more likely to
disclose negative news and are also more cautious about overstating positive news.
26
Electronic copy available at: https://ssrn.com/abstract=4640519

4.3. Changes in disclosure, stock returns, and operating performance
In the previous analyses, we demonstrated that EDGAR implementation appears to
alter firm disclosure policy. Specifically, we showed that the changes in MD&A in the
post-EDGAR period are systematically more likely to reflect negative information, both
due to firms’ desire to be more forthcoming about negative news but also less enthusiastic
about stating positive news. We now move to investigate whether these changes in firm
disclosure behavior appear to have subsequent implications for stock returns or operating
performance.
We first investigate the short-term market reaction to these changes in MD&A.
Brown and Tucker (2011) investigates the information content of MD&A changes by
regressing the absolute 3-day abnormal return (CARs) around 10-K filing date on changes
in MD&A disclosure. The implicit assumption is that the information content of these
changes in MD&A should be idiosyncratic, thus non-directional, which could reflect either
bad news or good news. We follow Brown and Tucker (2011) and test how changes in
MD&A are related to the absolute 3-day CARs in Table 7 Model (1). Consistent with
Brown and Tucker (2011), we find that changes in MD&A disclosure are significantly
associated with absolute 3-day CARs surrounding the 10-K filing date. In Model (2) of
Table 7, we extend Brown and Tucker’s design by including the EDGAR implementation
dummy and an interaction term of Edgar and Disclosure Difference Score. The coefficient
on the interaction term Edgar × Score is positive but insignificant, indicating that EDGAR
implementation does not seem to have a significant incremental effect on the
informativeness of MD&A disclosure changes.
27
Electronic copy available at: https://ssrn.com/abstract=4640519

However, unlike the Brown and Tucker (2011) setting, our earlier analysis suggests
a directional prediction of disclosure changes on market reactions, since more substantial
disclosure change appears to be associated with more negative news post-EDGAR. To
investigate whether changes in MD&A disclosure can reflect directional, rather than
absolute, information content, we conduct the same analysis as in Table 7 Model (2), but
using the signed CARs around the 10-K filing dates as the dependent variable. Model (3)
utilizes the same independent variables as Model (2) and industry fixed-effects are
introduced in Model (4).
The coefficients on the standalone variable, Disclosure Difference Score, are
positive but insignificant in both Models (3) and (4). This indicates that these changes in
MD&A do not provide directional information to the market, in general. In contrast, the
interaction term Edgar × Score is negative and significant at the 1% level (-0.003 and t-
value -3.14 in Model (3); -0.003 and t-value -3.08 in Model (4)), indicating that more
considerable changes in MD&A disclosure are associated with more negative price
reactions around filing date after EDGAR implementation. Overall, these results are
consistent with earlier findings in Table 5 and 6, that after EDGAR adoption, disclosure
changes are more likely to contain negative news.
In our next analysis, we further investigate whether the market fully incorporates
the negative information when MD&A disclosure is released, or if there is significant drift
in returns following these disclosure changes. In Panel A of Table 8 we utilize a similar
regression methodology to the prior table, but the dependent variables are instead CARs in
next 4-, 5- and 6-months post 10-K filing date in Models (1), (2), and (3), respectively.
The coefficients on the standalone variable, Disclosure Difference Score, are insignificant
28
Electronic copy available at: https://ssrn.com/abstract=4640519

in all three models, indicating changes in MD&A disclosure do not predict post-10-K
disclosure price drifts prior to EDGAR implementation. However, changes in MD&A
disclosure significantly predicts negative returns in the 4 to 6 months following the release
of 10-Ks after EDGAR implementation, reflected by the negative Edgar × Score
coefficients across all three models.
The magnitudes of these coefficients are also economically meaningful. For
example, after the EDGAR implementation, a one standard deviation increase in
Disclosure Difference Score is associated with -2.4% (-3.6%) abnormal returns during the
subsequent four (six) month period.9 These results are consistent with Cohen, Malloy, and
Nguyen (2020) in that the news suggested by document changes is eventually impounded
into future stock prices. However, investors appear to initially under-react to this
information, leading to subsequent return predictability. Moreover, we build on Cohen,
Malloy, and Nguyen (2020) by showing that this effect is a post-EDGAR phenomenon.
Our results suggest that it is only after the technological shock of EDGAR implementation
alters disclosure policy that investors fail to immediately digest the full impact of these
announcements. This distinct time-variation in the effect of disclosure on stock prices
highlights the important role of information technology in determining how investors
process firm disclosures.
In Panel B of Table 8, we repeat the same regression procedure, but with several
alternative return metrics as dependent variables. In particular, larger changes in disclosure
could signal negative news about the firm, or negative news about the industry, or some
combination of the two. To assess the viability of these possibilities, for the four-month
9 The -2.4% and -3.6% returns are calculated by adding the coefficient on Edgar and the interaction term
Edgar × Score in Model (1) and (3), respectively. Both numbers are statistically significant at the 1% level.
29
Electronic copy available at: https://ssrn.com/abstract=4640519

holding period after 10-K filing, we first utilize the firm-specific cumulative return (RAW)
as the dependent variable in Model 1. We then utilize an industry-adjusted cumulative
return (firm-specific return minus two-digit SIC code mean return, ADJ) in Model 2.
Finally, in Model 3, we use cumulative industry mean return at the two-digit SIC code level
(IND) as the dependent variable. This allows us to assess whether the total firm effects we
document (RAW) appear to be more strongly linked to firm news (contained in ADJ returns)
or industry-wide news (contained in IND returns). We repeat the use of these three
dependent variables on the subsequent holding periods for five and six months in Models
4-9. In all cases, the interaction term Edgar × Score is negative for both industry-adjusted
(ADJ) and industry-level (IND) returns, suggesting that the negative news contained in
disclosure changes post-EDGAR is relevant for both firm-specific and industry-wide news.
In addition, these negative effects are statistically significant in five of six cases.
We next attempt to link the impact of these disclosure changes to real economic
consequences for the firm. In Table 9, we examine whether a firm’s Disclosure Difference
Score is predictive of future operating performance; namely, future sales, profit margins,
and cash flows. All these future performance variables are measured as the difference
between next year’s performance and the current period performance (year for which the
Disclosure Difference Score is calculated). We also control for the level of current period
performance for each dependent variable in order to assure that any effect is capturing
changes in operating performance stemming from variation in disclosure rather than simply
a “levels” effect.
Results in Table 9 indicate that in the post-EDGAR adoption period, increases in
changes in MD&A not only predict future returns, but also real firm operating changes. A
30
Electronic copy available at: https://ssrn.com/abstract=4640519

one standard deviation increase in changes in MD&A disclosure is associated with a
decrease in sales growth of 1.7%, a decrease in EBIT margin of 1.3%, and a decrease in
operating cash flow of 0.3%.10 Furthermore, the Edgar × Score interaction terms are
statistically significant at the 1% level for sales growth (coefficient -0.010 and t-value -
2.85) and the 5% level for operating cash flow growth (coefficient -0.003 and t-value -
2.03). These results suggest that the more negative tone contained in disclosure changes
post-EDGAR actually portends more negative operating performance over the next year.
Having shown that EDGAR significantly changes disclosure behavior and that
changes in disclosure have real stock market and operating performance implications post-
EDGAR, we next turn to evaluating the possible mechanism for this effect. In particular,
we assess whether the reduced disclosure change, in general, and the shift toward more
negative disclosure tone appears consistent with litigation concerns.
4.4. Cross-sectional variation: Litigation Risk
As mentioned above, one particular mechanism by which EDGAR implementation
could affect disclosure is via an increase in concerns about shareholder litigation. For
instance, if the broad dissemination of financial disclosures via EDGAR causes firms to
re-evaluate disclosure policy due to heightened shareholder litigation concerns, we might
expect our results to be particularly prevalent in firms where litigation is most likely.
Francis, Philbrick and Schipper (1994) identify four particular industries which are
especially subject to litigation; namely, biotechnology (SIC 2822-2836), computers (SIC
10 The 1.7% decrease in sales growth, 1.3% decrease in profit margin, and 0.3% decrease in operating cash
flow are calculated by adding the coefficient on Edgar and the interaction term Edgar × Score in Model (1),
(2), and (3), respectively. The 1.7% is statistically significant at the 1% level, 1.3% is statistically significant
at the 5% level, and the 0.3% is not statistically significant at the conventional level (p-value = 0.13).
31
Electronic copy available at: https://ssrn.com/abstract=4640519

3570-3577 and 7370-7374), electronics (SIC 3600-3674) and retailing (SIC 5200-5961).
We identify firms in these same industries as “high litigation” and the remaining firms in
our sample as “low litigation”. As a first pass, we assess whether the tone of MD&A
disclosures is differentially impacted by EDGAR for these two sets of firms. In Table 10,
Panel A we first document the number of firm-year observations pre- and post-EDGAR
for our high litigation risk and low litigation risk groups. For both groups there is
approximately a similar number of observations before and after EDGAR implementation,
but there are considerably fewer high litigation firms in the sample in general.
In Panel B of Table 10, we display the average change in tone for our three
disclosure change measures (Δnegative, Δpositive, Δsentiment) for both pre- and post-
EDGAR for our high and low litigation risk groups. It appears that the low litigation firms
limit both the amount of negative tone changes and positive tone changes post-EDGAR.
This leads to overall changes in sentiment that are similar both pre- and post-EDGAR for
these low litigation risk firms (post – pre for Δsentiment is 0.0076 with t-stat (0.82)).
Conversely, it appears that high litigation firms make slightly more negative tone changes
but significantly fewer positive tone changes following EDGAR implementation. Thus,
Δsentiment is significantly more negative for high litigation risk firms following EDGAR
adoption (-0.0351**, t-stat (-2.16)). Therefore, it appears that, on average, the firms that
are significantly changing their disclosure tone to be more negative (and less positive)
operate in industries most susceptible to shareholder litigation. These univariate results
suggest that heightened concerns about litigation risk following EDGAR adoption is a
reasonable mechanism for the disclosure changes we observe.
32
Electronic copy available at: https://ssrn.com/abstract=4640519

We provide further evidence of this mechanism by reproducing our earlier Table 8
and 9 results with the sample partitioned by litigation risk. In Table 11, we assess whether
the negative post disclosure stock return drift we observed in Table 8 is more evident in
high litigation risk or low litigation risk firms. Across all three holding periods (four, five
and six months) the point estimate for the Edgar × Score coefficient is over twice as large
for high litigation risk firms compared to low litigation risk firms. More importantly, in
the four-month holding period (CAR 2, 84), the Edgar × Score coefficient is significantly
negative at the 5% level for high litigation risk firms and indistinguishable from zero for
low litigation risk firms. This evidence suggests that our result identified previously in
Table 8 is entirely driven by the performance of firms in high litigation risk industries. In
other words, it appears that only firms with the most apparent litigation risk experience
negative stock price drift following disclosure changes post-EDGAR.
In Table 12, we produce similar results regarding subsequent operating
performance following disclosure changes. We reproduce the regressions of Table 9,
partitioning the results by litigation risk. In Table 12, we again find that the significantly
more negative operating performance following disclosure changes is centered among
firms with more considerable litigation risk. In particular, for both changes in sales and
changes in cash flow, the Edgar × Score coefficient is only negative and statistically
significant among high litigation risk firms. These results reaffirm our earlier claims that
firms appear to adjust disclosure policy post-EDGAR in order to become more forthcoming
about negative news and that this incentive is especially apparent when litigation concerns
are highest.
33
Electronic copy available at: https://ssrn.com/abstract=4640519

Overall, our results indicate that EDGAR adoption had a remarkable impact on firm
disclosure policy. There is a general decline in MD&A disclosure changes, but also
significant cross-sectional variation related to pre-EDGAR disclosure levels once firms are
forced to begin utilizing EDGAR to distribute their financial disclosures. This significant
event also appears to cause changes in MD&A disclosure to systematically reflect more
negative information, leading to both negative contemporaneous and future stock returns
as well as negative operating performance. Prior research documents the important role of
EDGAR implementation in spurring information dissemination. However, our paper is the
first, that we are aware of, to uncover how this shock to information technology resulted in
a significant shift in firm disclosure behavior.
4.5. Robustness tests
In our main analysis, we use cosine similarity score proposed by Cohen, Malloy,
and Nguyen (2020) and Hanley and Hoberg (2010). As a robustness check, in this section,
we explore two alternative measures of textual similarity techniques. The first textual
similarity technique is referred as the Jaccard similarity. The Jaccard similarity calculates
the similarity between two text documents using the number of common words between
two documents divided by the number of total words in these two documents. The
difference between Jaccard similarity and cosine similarity is that Jaccard similarity does
not consider the frequency of each term.
To capture changes in disclosure, we construct Jaccard difference score, which
equals to one minus Jaccard similarity. In the first two columns of Panel A of Appendix C,
we replicate our main results from Tables 2 and 3 using Jaccard difference score and find
34
Electronic copy available at: https://ssrn.com/abstract=4640519

similar results. In Panel B of Appendix C, we also replicate our main results from Tables
5,7,8 and 9 and again find consistent results.
The second alternative measure is a modified version of cosine similarity following
Brown and Tucker (2011). The authors suggest that the document’s length could be an
important factor affecting the raw difference score between two documents. We follow
their procedures by regressing the raw difference score on the first five polynomials of the
length of the current year’s MD&A. The residual from this regression is referred as the
abnormal difference score. In the last two columns of Panel A of Appendix C, we replicate
our main results from Tables 2 and 3 using this abnormal difference score and obtain
similar results. In Panel C of Appendix C, we replicate our main results from Tables 5, 7,
8 and 9 using the abnormal difference score and find robust results.
5. Conclusion
We document that EDGAR adoption played a significant role in altering firm
disclosure behavior. In particular, after firms begin disseminating financial disclosures via
EDGAR, there are significantly fewer changes to MD&A sections of 10-K reports, on
average. However, we do find significant heterogeneity in these effects as both firms with
formerly “high disclosure changes” and those with formerly “low disclosure changes”
appear to moderate their disclosure behavior and converge toward the average firm
following EDGAR. In addition, we find that firms tend to disclose information more
similarly to their peers around the EDGAR implementation window, especially once both
the focal firm and the peer firm are required to utilize EDGAR. We attribute these
behaviors to firms’ desires to avoid appearing “unusual” once market participants have
easy access to all firm disclosures. The mechanism is consistent with the findings of
35
Electronic copy available at: https://ssrn.com/abstract=4640519

Rogers, Van Buskirk and Zechman (2011), which suggest that firms with unusual
disclosures relative to otherwise similar firms are more likely to invite subsequent litigation.
We also discover that firm disclosure changes exude significantly more negative
tone post-EDGAR, which is again consistent with EDGAR implementation representing a
sudden increase in the relevance of litigation concerns. Furthermore, firms also appear less
willing to fully embrace positive information after EDGAR adoption. These findings
further suggest that once financial disclosures are easily accessible to all participants, firms
are more forthcoming with negative news and more cautious about overselling positive
news, consistent with a heightened desire to mitigate litigation risk.
We document that these significant shifts in firm disclosure policy as a response to
the introduction of EDGAR are manifested in immediate stock price reactions, subsequent
stock price continuation for the following 4 to 6 months, and future operating performance
over the next year. In all cases, more significant post-EDGAR changes to MD&A
disclosure, which we find to be more negative, on average, are associated with more
negative market and firm outcomes. These last findings add to the recent literature showing
that investors are slow to digest negative information revealed in disclosures (Cohen,
Malloy, and Nguyen, 2020). However, we find that this phenomenon only exists post-
EDGAR, as pre-EDGAR disclosure changes do not appear to systematically reflect
negative news.
Finally, we show that our disclosure change results appear to portend subsequent
declines in market and operating performance only for firms in industries with high
litigation risk. These final results confirm the litigation risk channel as a likely mechanism
for why firms adjust disclosure policy around EDGAR adoption. Specifically, as firms are
36
Electronic copy available at: https://ssrn.com/abstract=4640519

required to disclose financial documentation on EDGAR, those with the most apparent
litigation risk appear to make the largest adjustments to disclosure tone and also experience
negative subsequent stock and operating performance, consistent with these firms having
the strongest incentive to be more forthcoming about upcoming negative news.
In sum, our results highlight the critical role that information technology shocks
can play in altering firm disclosure behavior. In addition, prior studies which imply that
EDGAR adoption represents an exogenous shock to information dissemination may also
need to consider the impact of EDGAR on changing the disclosure environment. We
document that these fundamental shifts in firm disclosure behavior post-EDGAR have
important implications for both firm and stock return outcomes and should not be
overlooked.
37
Electronic copy available at: https://ssrn.com/abstract=4640519

Reference
Asthana, S. and Balsam, S., 2001. The effect of EDGAR on the market reaction to 10-K
filings. Journal of Accounting and Public Policy, 20(4-5), pp.349-372.
Asthana, S., Balsam, S. and Sankaraguruswamy, S., 2004. Differential response of small
versus large investors to 10‐K filings on EDGAR. The Accounting Review, 79(3),
pp.571-589.
Bell, A., 1984. Language style as audience design. Language in society, 13(2), pp.145-204.
Bird, A., Karolyi, S.A., Ruchti, T.G. and Truong, P., 2021. More is less: Publicizing
information and market feedback. Review of Finance, 25(3), pp.745-775.
Brown, S.V. and Tucker, J.W., 2011. Large‐sample evidence on firms’ year‐over‐year
MD&A modifications. Journal of Accounting Research, 49(2), pp.309-346.
Cao, S., Jiang, W., Yang, B. and Zhang, A.L., 2023. How to talk when a machine is
listening: Corporate disclosure in the age of AI. The Review of Financial
Studies, 36(9), pp.3603-3642.
Cazier, R.A., Merkley, K.J. and Treu, J.S., 2020. When are firms sued for qualitative
disclosures? Implications of the safe harbor for forward-looking statements. The
Accounting Review, 95(1), pp.31-55.
Chang, Y. C., Hsiao, P. J., Ljungqvist, A., & Tseng, K. (2022). Testing disagreement
models. The Journal of Finance, 77(4), 2239-2285.
Chang, Y.C., Ljungqvist, A. and Tseng, K., 2023. Do corporate disclosures constrain
strategic analyst behavior?. The Review of Financial Studies, 36(8), pp.3163-3212.
Cohen, L., Malloy, C. and Nguyen, Q., 2020. Lazy prices. The Journal of Finance, 75(3),
pp.1371-1415.
D'Augusta, C. and DeAngelis, M.D., 2020. Does accounting conservatism discipline
qualitative disclosure? Evidence from tone management in the
MD&A. Contemporary Accounting Research, 37(4), pp.2287-2318.
Dai, L., Parwada, J.T., and Zhang, B., 2015. The governance effect of the media’s news
dissemination role: Evidence from insider trading. Journal of Accounting Research,
53(2), pp. 331-366.
Darrough, M.N. and Stoughton, N.M., 1990. Financial disclosure policy in an entry game.
Journal of Accounting and Economics, 12, pp.219-243.
Diamond, D.W. and Verrecchia, R.E., 1991. Disclosure, liquidity, and the cost of
capital. The Journal of Finance, 46(4), pp.1325-1359.
38
Electronic copy available at: https://ssrn.com/abstract=4640519

Drake, M.S., Roulstone, D.T. and Thornock, J.R., 2015. The determinants and
consequences of information acquisition via EDGAR. Contemporary Accounting
Research, 32(3), pp.1128-1161.
Francis, J., Philbrick, D. and Schipper, K., 1994. Shareholder litigation and corporate
disclosures. Journal of Accounting Research, 32(2), pp.137-164.
Hanley, K.W. and Hoberg, G., 2010. The information content of IPO prospectuses. The
Review of Financial Studies, 23(7), pp.2821-2864.
Hanley, K.W. and Hoberg, G., 2012. Litigation risk, strategic disclosure and the
underpricing of initial public offerings. Journal of Financial Economics, 103(2),
pp.235-254.
Hirshleifer, D. 2001. Investor psychology and asset pricing. Journal of Finance 56:1533–
97.
Hoberg, G. and Phillips, G., 2010. Product market synergies and competition in mergers
and acquisitions: A text-based analysis. The Review of Financial Studies, 23(10),
pp.3773-3811.
Hoberg, G. and Phillips, G., 2016. Text-based network industries and endogenous product
differentiation. Journal of Political Economy, 124(5), pp.1423-1465.
Houston, J.F., Lin, C., Liu, S. and Wei, L., 2019. Litigation risk and voluntary disclosure:
Evidence from legal changes. The Accounting Review, 94(5), pp.247-272.
Hughes, J.S., Liu, J. and Liu, J., 2007. Information asymmetry, diversification, and cost of
capital. The Accounting Review, 82(3), pp.705-729.
Gao, M. and Huang, J., 2020. Informing the market: The effect of modern information
technologies on information production. The Review of Financial Studies, 33(4),
pp.1367-1411.
Goldstein, I., Yang, S. and Zuo, L., 2023. The real effects of modern information
technologies: Evidence from the EDGAR implementation. Journal of Accounting
Research. Forthcoming.
Gomez, E.A., 2023. The Effect of Mandatory Disclosure Dissemination on Information
Asymmetry among Investors: Evidence from the Implementation of the EDGAR
System. The Accounting Review, pp.1-23.
Guo, F., Lisic, L.L., Stuart, M.D. and Wang, C., 2019. The impact of information
technology on stock price crash risk: Evidence from the EDGAR
implementation. Available at SSRN 3223521.
Griffin, P.A., 2003. Got information? Investor response to Form 10-K and Form 10-Q
EDGAR filings. Review of Accounting Studies, 8(4), pp.433-460.
39
Electronic copy available at: https://ssrn.com/abstract=4640519

Kasznik, R. and Lev, B., 1995. To warn or not to warn: Management disclosures in the
face of an earnings surprise. The Accounting Review, pp.113-134.
Knutson, P. 1993. Financial reporting in the 1990's and beyond. Charlottesville, VA.NY:
Association for Investment Management and Research.
Lai, S., Lin, C. and Ma, X., 2023. RegTech adoption and the cost of capital. Management
Science. Forthcoming.
Li, F., 2008. Annual report readability, current earnings, and earnings persistence. Journal
of Accounting and Economics, 45(2-3), pp.221-247.
Liu, Y., 2019. Information acquisition costs and misreporting: Evidence from the
implementation of EDGAR.
Morse, D. 1980. Asymmetrical information in securities markets and trading volume.
Journal of Financial and Quantitative Analysis 15 (5): 1129-48.
Ni, X., Wang, Y. and Yin, D., 2021. Does Modern Information Technology Attenuate
Managerial Information Hoarding? Evidence from the EDGAR
Implementation. Journal of Corporate Finance, 71, p.102100.
Loughran, T. and McDonald, B., 2011. When is a liability not a liability? Textual analysis,
dictionaries, and 10‐Ks. The Journal of Finance, 66(1), pp.35-65.
Qi, D., Wu, W. and Haw, I.M., 2000. The incremental information content of SEC 10-K
reports filed under the EDGAR system. Journal of Accounting, Auditing &
Finance, 15(1), pp.25-46.
Rogers, R.K. and Grant, J., 1997. Content analysis of information cited in reports of sell-
side financial analysts. Journal of Financial Statement Analysis, 3, pp.17-31.
Rogers, J.L., Van Buskirk, A. and Zechman, S.L., 2011. Disclosure tone and shareholder
litigation. The Accounting Review, 86(6), pp.2155-2183.
Shi, S., 2021. How Does Better Access to Public Firm Disclosures Affect Private Firm
Financing?. Available at SSRN 3978187.
Skinner, D.J., 1994. Why firms voluntarily disclose bad news. Journal of Accounting
Research, 32(1), pp.38-60.
Tavcar, L.R., 1998. Make the MD&A more readable. The CPA Journal, 68(1), p.10.
Tetlock, P. C. 2014. Information transmission in finance. Annual Review of Financial
Economics 6:365–84.
U.S. Securities and Exchange Commission. 1989. Securities Act Release No. 6835 (May
18).
40
Electronic copy available at: https://ssrn.com/abstract=4640519

Verrecchia, R.E., 1983. Discretionary disclosure. Journal of Accounting and Economics, 5,
pp.179-194.
41
Electronic copy available at: https://ssrn.com/abstract=4640519

Figure 1. Changes in the MD&A discussions around EDGAR Implementation
This figure plots how different a firm’s MD&A is relative to its previous year. Difference score measures
the extent to which two documents are different, with a higher score indicating more changes from year to
year. Panel A presents difference scores around EDGAR implementation for the full sample. Panel B
presents difference scores around EDGAR implementation for three subsamples based on firms’ pre-
EDGAR disclosure variation. The high change group includes firms with average difference score in year
-3 and year -2 in the top tercile. The low change group includes firms with average difference score in year
-3 and year -2 in the bottom tercile. The medium change group includes the rest of firms. We plot difference
scores from three years prior to a firm’s EDGAR adoption (year 0) to three years after.
Panel A. Difference Score: Full Sample
0.105
0.095
Disclosure
Difference
0.085
0.075
-3 -2 -1 0 1 2 3
Event Year (EDGAR Adoption = 0)
Panel B. Difference score by pre-EDGAR disclosure variation
0.19
0.17
e
r o0.15
c
s
e
c0.13
n
e
r
e
f f0.11
id
e
r u0.09
s
o
lc
s0.07
iD
0.05
0.03
-3 -2 -1 0 1 2 3
Event year (EDGAR Adoption = 0)
Low change group Medium change group High change group
42
Electronic copy available at: https://ssrn.com/abstract=4640519

Figure 2. Changes in MD&A disclosure similarity to industry peers over time
This figure plots changes disclosure similarity relative to industry peers. We use the text-based network
industry classification (TNIC-3) from Hoberg and Phillips (2016) to identify industry peer firms. For each
pair of firms in the same TNIC-3 industry and same calendar year, Similarity score measures the extent to
which the two firms’ MD&A disclosures in the same year are similar to each other. In each calendar year,
we compute all firm-pair similarity scores in the same TNIC for the same year, and then calculate the mean
value of all firm-pairs for each year. We plot changes in the mean overtime from 1991 to 1998.
0.021
s
r
e
e 0.019
p
g
n
o
m 0.017
a
y
t
ir a 0.015
lim
is
e 0.013
r
u
s
o
lc 0.011
s
iD
n
i s 0.009
e
g
n
a
h 0.007
C
0.005
1991 1992 1993 1994 1995 1996 1997 1998
43
Electronic copy available at: https://ssrn.com/abstract=4640519

Table 1. Sample Selection and Summary Statistics

This table presents the steps we take to form our sample (Panel A) and summary statistics (Panel B). Our
final sample contains 27,180 firm-year observations from 1990 to 1999. Definitions of all variables are
provided in Appendix A.

Panel A. Sample selection
| Steps  |     |     |     | Observations  |     |
| ------ | --- | --- | --- | ------------- | --- |
Observations from 1990 – 1999 at the intersection of Compustat and CRSP  77,035
Firms with common stocks that are on the phase-in schedule and have Financial
information available in Compustat and CRSP as of January 31, 1993  41,993
| MD&A is available on Compact Disclosure  |     |     |     |     | 36,752  |
| ---------------------------------------- | --- | --- | --- | --- | ------- |
At least one observation before and post EDGAR adoption  33,511
No missing variable of interests and control variables  27,180
| Final Sample   |     |     |     |     | 27,180  |
| -------------- | --- | --- | --- | --- | ------- |

Panel B. Summary statistics
| Variable          | Mean    | Std    | p25     | p50     | p75    |
| ----------------- | ------- | ------ | ------- | ------- | ------ |
| Difference Score  | 0.092   | 0.074  | 0.044   | 0.070   | 0.114  |
| Sentiment         | -0.435  | 0.794  | -0.926  | -0.408  | 0.079  |
| Negative          | 1.343   | 0.687  | 0.838   | 1.258   | 1.758  |
| Positive          | 0.907   | 0.461  | 0.585   | 0.820   | 1.136  |
| Size              | 4.877   | 2.136  | 3.281   | 4.730   | 6.373  |
| Log(Age)          | 2.531   | 0.757  | 2.079   | 2.565   | 3.135  |
| M/B               | 1.802   | 1.498  | 1.031   | 1.284   | 1.919  |
| Special Item      | -0.012  | 0.048  | -0.002  | 0.000   | 0.000  |
| Leverage          | 0.228   | 0.198  | 0.054   | 0.197   | 0.352  |
| R&D               | 0.035   | 0.077  | 0.000   | 0.000   | 0.031  |
| Acquisition       | 0.014   | 0.044  | 0.000   | 0.000   | 0.000  |
| Earnings          | 0.037   | 0.163  | 0.017   | 0.065   | 0.114  |
| Equity            | 0.120   | 0.324  | 0.000   | 0.000   | 0.000  |
| Debt              | 0.518   | 0.500  | 0.000   | 1.000   | 1.000  |
| Big N             | 0.811   | 0.392  | 1.000   | 1.000   | 1.000  |
| STD(Return)       | 0.133   | 0.085  | 0.075   | 0.112   | 0.167  |
| Bus Seg           | 0.855   | 0.407  | 0.693   | 0.693   | 1.099  |
| Geo Seg           | 1.042   | 0.356  | 1.099   | 1.099   | 1.099  |

|     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- |
44

Electronic copy available at: https://ssrn.com/abstract=4640519

Table 2. Edgar implementation and changes in the MD&A discussions

This table presents the regression results of changes in MD&A disclosures. The dependent variable,
Disclosure difference score, measures the extent to which a firm’s MD&A is different from its previous
year, with a higher score indicating more changes from year to year. The main independent variable, Edgar,
is an indicator variable that equals one if a firm’s filings are included on EDGAR, and zero otherwise. For
each firm in our sample, we include observations from three years prior to the firm’s EDGAR adoption to
three years after. Definitions of all variables are provided in Appendix A; t-statistics in parentheses are
based on standard errors clustered by company; and ***, **, and * denote statistical significance at the 1%,
5%, and 10% levels, respectively.

|             |     | (1)                          | (2)        | (3)        |
| ----------- | --- | ---------------------------- | ---------- | ---------- |
| Dep. Var.   |     | Disclosure difference score  |            |            |
|             |     |                              |            |            |
| Edgar       |     | -0.013***                    | -0.012***  | -0.012***  |
|             |     | (-12.45)                     | (-10.94)   | (-10.86)   |

| Size      |     |     | -0.004***  | -0.003***  |
| --------- | --- | --- | ---------- | ---------- |
|           |     |     | (-10.66)   | (-6.73)    |
|           |     |     |            |            |
| Log(Age)  |     |     | 0.009***   | 0.008***   |
|           |     |     | (8.43)     | (7.28)     |
|           |     |     |            |            |
| M/B       |     |     | 0.004***   | 0.003***   |

|               |     |     | (6.79)     | (4.76)     |
| ------------- | --- | --- | ---------- | ---------- |
| Special Item  |     |     | -0.081***  | -0.081***  |

|           |     |     | (-7.30)  | (-7.24)  |
| --------- | --- | --- | -------- | -------- |
| Leverage  |     |     | -0.004   | -0.005   |

|      |     |     | (-0.98)    | (-1.25)    |
| ---- | --- | --- | ---------- | ---------- |
| R&D  |     |     | -0.040***  | -0.060***  |

|              |     |     | (-3.75)    | (-5.08)    |
| ------------ | --- | --- | ---------- | ---------- |
| Acquisition  |     |     | 0.109***   | 0.095***   |
|              |     |     | (7.70)     | (6.62)     |
|              |     |     |            |            |
| Earnings     |     |     | -0.019***  | -0.026***  |
|              |     |     | (-4.04)    | (-5.10)    |
|              |     |     |            |            |
| Equity       |     |     | 0.009***   | 0.008***   |
|              |     |     | (5.17)     | (4.81)     |
| Debt         |     |     | 0.003**    | 0.002*     |

|        |     |     | (2.32)  | (1.87)     |
| ------ | --- | --- | ------- | ---------- |
| Big N  |     |     | -0.003  | -0.007***  |

|              |     |     | (-1.54)   | (-3.36)   |
| ------------ | --- | --- | --------- | --------- |
| STD(Return)  |     |     | 0.074***  | 0.070***  |

|            |     |           | (8.07)    | (7.62)    |
| ---------- | --- | --------- | --------- | --------- |
|            |     |           |           |           |
| Bus. Seg.  |     |           | -0.001    | -0.004**  |
|            |     |           | (-0.46)   | (-2.00)   |
|            |     |           |           |           |
| Geo. Seg.  |     |           | 0.016***  | -0.001    |
|            |     |           | (6.34)    | (-0.37)   |
|            |     |           |           |           |
| Constant   |     | 0.097***  | 0.063***  | 0.101***  |
|            |     | (104.10)  | (18.03)   | (9.10)    |

|                     |     |         |         |         |
| ------------------- | --- | ------- | ------- | ------- |
| Ind FE              |     | No      | No      | Yes     |
| Observations        |     | 21,721  | 21,721  | 21,721  |
| Adjusted R-squared  |     | 0.008   | 0.062   | 0.072   |
45

Electronic copy available at: https://ssrn.com/abstract=4640519

Table 3. Pre-Edgar disclosure variance and changes in the MD&A discussions
This table presents the differential effects of EDGAR implementation on changes in MD&A disclosures
based on firms’ pre-EDGAR disclosure variation. The dependent variable, Disclosure difference score,
measures the extent to which a firm’s MD&A is different from its previous year, with a higher score
indicating more changes from year to year. The main independent variables are Edgar, Edgar × High
Change Group, and Edgar × Low Change Group. Edgar is an indicator variable that equals one if a firm’s
filings are included on EDGAR, and zero otherwise. High (Low) Change Group is an indicator variable
that equals one if a firm’s average difference score in year -3 and year -2 is in the top (bottom) tercile, and
zero otherwise. The bench market group is the medium change group, which includes firms in the middle
four deciles. For each firm in our sample, we include observations from three years prior to the firm’s
EDGAR adoption to three years after. Definitions of all variables are provided in Appendix A; t-statistics
in parentheses are based on standard errors clustered by company; and ***, **, and * denote statistical
significance at the 1%, 5%, and 10% levels, respectively.
46
Electronic copy available at: https://ssrn.com/abstract=4640519

|             |     | (1)                          | (2)     | (3)     |
| ----------- | --- | ---------------------------- | ------- | ------- |
| Dep. Var.   |     | Disclosure difference score  |         |         |
|             |     |                              |         |         |
| Edgar       |     | 0.001                        | 0.001   | 0.001   |
|             |     | (0.69)                       | (1.10)  | (1.04)  |

| Edgar × High Change Group  |     | -0.060***  | -0.059***  | -0.059***  |
| -------------------------- | --- | ---------- | ---------- | ---------- |
|                            |     | (-25.12)   | (-24.78)   | (-24.65)   |

| Edgar × Low Change Group  |     | 0.019***  | 0.018***  | 0.018***  |
| ------------------------- | --- | --------- | --------- | --------- |
|                           |     | (9.87)    | (9.50)    | (9.56)    |

| High Change Group  |     | 0.071***   | 0.068***   | 0.068***   |
| ------------------ | --- | ---------- | ---------- | ---------- |
|                    |     | (41.00)    | (39.66)    | (39.77)    |
| Low Change Group   |     | -0.035***  | -0.031***  | -0.030***  |
|                    |     | (-38.18)   | (-32.23)   | (-30.25)   |
| Size               |     |            | -0.002***  | -0.001***  |

|           |     |     | (-6.00)   | (-3.34)   |
| --------- | --- | --- | --------- | --------- |
| Log(Age)  |     |     | 0.005***  | 0.005***  |

|      |     |     | (6.02)    | (5.42)    |
| ---- | --- | --- | --------- | --------- |
| M/B  |     |     | 0.003***  | 0.002***  |

|               |     |     | (5.09)     | (3.42)     |
| ------------- | --- | --- | ---------- | ---------- |
| Special Item  |     |     | -0.073***  | -0.072***  |

|           |     |     | (-7.27)  | (-7.13)  |
| --------- | --- | --- | -------- | -------- |
| Leverage  |     |     | -0.003   | -0.004   |

|      |     |     | (-1.02)    | (-1.11)    |
| ---- | --- | --- | ---------- | ---------- |
| R&D  |     |     | -0.027***  | -0.039***  |

|              |     |     | (-3.02)   | (-3.91)   |
| ------------ | --- | --- | --------- | --------- |
| Acquisition  |     |     | 0.086***  | 0.078***  |

|              |     |           | (6.53)    | (5.82)     |
| ------------ | --- | --------- | --------- | ---------- |
| Earnings     |     |           | -0.011**  | -0.014***  |
|              |     |           | (-2.55)   | (-3.17)    |
|              |     |           |           |            |
| Equity       |     |           | 0.005***  | 0.004***   |
|              |     |           | (3.05)    | (2.76)     |
|              |     |           |           |            |
| Debt         |     |           | 0.002     | 0.001      |
|              |     |           | (1.56)    | (1.27)     |
|              |     |           |           |            |
| Big N        |     |           | -0.004**  | -0.007***  |
|              |     |           | (-2.18)   | (-3.63)    |
|              |     |           |           |            |
| STD(Return)  |     |           | 0.056***  | 0.054***   |
|              |     |           | (7.11)    | (6.74)     |
|              |     |           |           |            |
| Bus Seg      |     |           | 0.001     | -0.001     |
|              |     |           | (0.40)    | (-0.69)    |
|              |     |           |           |            |
| Geo Seg      |     |           | 0.007***  | -0.003     |
|              |     |           | (3.53)    | (-1.16)    |
|              |     |           |           |            |
| Constant     |     | 0.085***  | 0.063***  | 0.083***   |
|              |     | (125.84)  | (21.61)   | (9.75)     |

|                     |     |         |         |         |
| ------------------- | --- | ------- | ------- | ------- |
| Ind FE              |     | No      | No      | Yes     |
| Observations        |     | 21,721  | 21,721  | 21,721  |
| Adjusted R-squared  |     | 0.204   | 0.224   | 0.228   |

47

Electronic copy available at: https://ssrn.com/abstract=4640519

Table 4. Edgar implementation and disclosure similarity among industry peers
This table presents regression results of EDGAR implementation on cosine similarity scores between the
focal firm’s MD&A and other firms in the same TNIC 3 industry network. The dependent variable, Cosine
similarity score, measures the extent to which a focal firm’s MD&A is similar to other firms in the same
TNIC3 industry network, with a higher score indicating more similarity between the focal firm and its
industry peers. The main independent variables are Edgar one firm only and Edgar both firms. Edgar one
firm only is an indicator variable that equals one if either the focal firm or the industry peer files on EDGAR
but not both, and zero otherwise. Edgar both firms is an indicator variable that equals one if both the focal
firm and the industry peer file on EDGAR, and zero otherwise. Definitions of all variables are provided in
Appendix A; t-statistics in parentheses are based on standard errors clustered by company; and ***, **, and
* denote statistical significance at the 1%, 5%, and 10% levels, respectively.
48
Electronic copy available at: https://ssrn.com/abstract=4640519

|                      |     | (1)                       | (2)       | (3)       |
| -------------------- | --- | ------------------------- | --------- | --------- |
| Dep. Var.            |     | Cosine similarity score   |           |           |
|                      |     |                           |           |           |
| Edgar one firm only  |     | 0.002                     | 0.018***  | 0.006***  |
|                      |     | (1.17)                    | (13.94)   | (5.18)    |

| Edgar both firms  |     | 0.030***  | 0.030***  | 0.011***  |
| ----------------- | --- | --------- | --------- | --------- |
|                   |     | (16.25)   | (20.00)   | (8.78)    |

| Abs(Diff Size)          |     |     | -0.009***  | -0.003***  |
| ----------------------- | --- | --- | ---------- | ---------- |
|                         |     |     | (-22.66)   | (-7.56)    |
|                         |     |     |            |            |
| Abs(Diff Log(Age))      |     |     | -0.011***  | -0.017***  |
|                         |     |     | (-12.74)   | (-11.53)   |
|                         |     |     |            |            |
| Abs(Diff M/B)           |     |     | -0.006***  | -0.001***  |
|                         |     |     | (-14.83)   | (-3.49)    |
|                         |     |     |            |            |
| Abs(Diff Special Item)  |     |     | -0.045***  | 0.008*     |

|                     |     |     | (-5.87)    | (1.75)     |
| ------------------- | --- | --- | ---------- | ---------- |
| Abs(Diff Leverage)  |     |     | -0.062***  | -0.015***  |

|                |     |     | (-14.59)  | (-5.96)  |
| -------------- | --- | --- | --------- | -------- |
| Abs(Diff R&D)  |     |     | 0.001     | -0.001   |

|                        |     |     | (0.06)     | (-0.26)  |
| ---------------------- | --- | --- | ---------- | -------- |
| Abs(Diff Acquisition)  |     |     | -0.127***  | 0.012**  |

|                     |     |     | (-10.92)   | (2.30)    |
| ------------------- | --- | --- | ---------- | --------- |
| Abs(Diff Earnings)  |     |     | -0.065***  | -0.005**  |

|                        |     |     | (-16.37)   | (-2.18)    |
| ---------------------- | --- | --- | ---------- | ---------- |
| Abs(Diff Equity)       |     |     | -0.008***  | 0.003***   |
|                        |     |     | (-7.44)    | (5.24)     |
|                        |     |     |            |            |
| Abs(Diff Debt)         |     |     | -0.014***  | -0.001*    |
|                        |     |     | (-13.96)   | (-1.72)    |
|                        |     |     |            |            |
| Abs(Diff Big N)        |     |     | -0.036***  | 0.001      |
|                        |     |     | (-24.29)   | (1.22)     |
|                        |     |     |            |            |
| Abs(Diff STD(Return))  |     |     | -0.126***  | -0.017***  |
|                        |     |     | (-14.51)   | (-3.85)    |
|                        |     |     |            |            |
| Abs(Diff Bus Seg)      |     |     | -0.054***  | 0.002      |
|                        |     |     | (-23.38)   | (1.62)     |
|                        |     |     |            |            |
| Abs(Diff Geo Seg)      |     |     | -0.051***  | -0.013***  |

|                     |     |            | (-19.23)   | (-6.66)    |
| ------------------- | --- | ---------- | ---------- | ---------- |
| Constant            |     | 0.603***   | 0.698***   | 0.646***   |
|                     |     | (324.97)   | (341.53)   | (347.34)   |
|                     |     |            |            |            |
| Pair FE             |     | No         | No         | Yes        |
| Observations        |     | 2,612,052  | 1,850,402  | 1,850,402  |
| Adjusted R-squared  |     | 0.009      | 0.288      | 0.743      |

|     |     |     |     |     |
| --- | --- | --- | --- | --- |
49

Electronic copy available at: https://ssrn.com/abstract=4640519

Table 5. Edgar implementation and disclosure sentiment
This table presents the regression results of changes in MD&A disclosures and changes in sentiment. In
Column (1), the dependent variable is the year to year change in negative tone of MD&A (Δnegative). In
Column (2), the dependent variable is the year to year change in positive tone of MD&A (Δpositive). In
Column (3), the dependent variable is the year to year change in sentiment (Δsentiment). The first main
independent variable, Disclosure difference score, measures the extent to which a firm’s MD&A is different
from its previous year, with a higher score indicating more changes from year to year. We standardize this
variable to have a mean of zero and a standard deviation of one for the ease of interpretation. The second
main independent variable, Edgar, is an indicator variable that equals one if a firm’s filings are included on
EDGAR, and zero otherwise. We also interact these two variables, Edgar × Score, to test for an incremental
change in the importance of innovations in disclosure post-EDGAR. For each firm in our sample, we
include observations from three years prior to the firm’s EDGAR adoption to three years after. Definitions
of all variables are provided in Appendix A; t-statistics in parentheses are based on standard errors clustered
by company; and ***, **, and * denote statistical significance at the 1%, 5%, and 10% levels, respectively.
50
Electronic copy available at: https://ssrn.com/abstract=4640519

|                              |     | (1)        | (2)        | (3)         |
| ---------------------------- | --- | ---------- | ---------- | ----------- |
| VARIABLES                    |     | Δnegative  | Δpositive  | Δsentiment  |
|                              |     |            |            |             |
| Edgar                        |     | -0.004     | -0.013***  | -0.010      |
|                              |     | (-0.53)    | (-3.00)    | (-1.24)     |
| Disclosure Difference Score  |     | 0.015***   | 0.001      | -0.014**    |
|                              |     | (2.96)     | (0.33)     | (-2.35)     |

| Edgar × Score  |     | 0.017**   | -0.004   | -0.019**   |
| -------------- | --- | --------- | -------- | ---------- |
|                |     | (2.09)    | (-0.73)  | (-1.98)    |
| Size           |     | 0.013***  | 0.003**  | -0.010***  |
|                |     | (7.02)    | (2.47)   | (-4.70)    |

| Log(Age)  |     | -0.046***  | -0.008***  | 0.039***  |
| --------- | --- | ---------- | ---------- | --------- |
|           |     | (-10.61)   | (-3.21)    | (7.46)    |
| M/B       |     | -0.024***  | 0.001      | 0.026***  |
|           |     | (-9.42)    | (0.88)     | (8.77)    |

| Special Item  |     | -1.338***  | 0.196***  | 1.539***  |
| ------------- | --- | ---------- | --------- | --------- |
|               |     | (-16.30)   | (4.38)    | (15.63)   |

| Leverage  |     | 0.007      | 0.010   | 0.002     |
| --------- | --- | ---------- | ------- | --------- |
|           |     | (0.40)     | (1.00)  | (0.12)    |
| R&D       |     | -0.206***  | 0.006   | 0.211***  |
|           |     | (-3.75)    | (0.18)  | (3.16)    |

| Acquisition  |     | -0.405***  | -0.245***  | 0.165*    |
| ------------ | --- | ---------- | ---------- | --------- |
|              |     | (-5.48)    | (-4.64)    | (1.75)    |
| Earnings     |     | -0.405***  | -0.008     | 0.401***  |
|              |     | (-15.15)   | (-0.57)    | (12.77)   |

| Equity  |     | -0.079***  | -0.000    | 0.080***  |
| ------- | --- | ---------- | --------- | --------- |
|         |     | (-7.84)    | (-0.02)   | (6.50)    |
| Debt    |     | -0.003     | -0.010**  | -0.009    |
|         |     | (-0.43)    | (-2.11)   | (-1.00)   |
| Big N   |     | -0.007     | 0.007     | 0.017     |
|         |     | (-0.82)    | (1.23)    | (1.57)    |

| STD(Return)  |     | -0.298***  | 0.076**  | 0.365***  |
| ------------ | --- | ---------- | -------- | --------- |
|              |     | (-5.82)    | (2.49)   | (5.94)    |
Bus Seg
|     |     | 0.002   | 0.003   | 0.000   |
| --- | --- | ------- | ------- | ------- |
|     |     | (0.23)  | (0.50)  | (0.04)  |

| Geo Seg   |     | 0.051***  | -0.000   | -0.052***  |
| --------- | --- | --------- | -------- | ---------- |
|           |     | (3.50)    | (-0.02)  | (-2.95)    |
| Constant  |     | 0.101*    | 0.018    | -0.093     |
|           |     | (1.94)    | (0.58)   | (-1.53)    |

|                     |     |         |         |         |
| ------------------- | --- | ------- | ------- | ------- |
| Ind FE              |     | Yes     | Yes     | Yes     |
| Observations        |     | 21,721  | 21,721  | 21,721  |
| Adjusted R-squared  |     | 0.047   | 0.001   | 0.033   |

51

Electronic copy available at: https://ssrn.com/abstract=4640519

Table 6. Edgar implementation, earnings performance, and managerial tone
This table presents the regression results of how changes in earnings are related to change in sentiment. The
dependent variables are the year-to-year change in negative tone of MD&A (Δnegative) in Column 1, year
to year change in positive tone of MD&A (Δpositive) in Column 2, and year to year change in sentiment
(Δsentiment) in Column 3. The first main independent variable, Positive Earnings Growth, is an indicator
variable that equals one if the firm’s reported earnings are higher than its previous year, and zero otherwise.
The second main independent variable, Edgar, is an indicator variable that equals one if a firm’s filings are
included on EDGAR, and zero otherwise. We also interact these two variables, Edgar × Positive Earnings
Growth, to test for an incremental change in the importance of positive earnings realizations post-EDGAR.
For each firm in our sample, we include observations from three years prior to the firm’s EDGAR adoption
to three years after. Definitions of all variables are provided in Appendix A; t-statistics in parentheses are
based on standard errors clustered by company; and ***, **, and * denote statistical significance at the 1%,
5%, and 10% levels, respectively.
52
Electronic copy available at: https://ssrn.com/abstract=4640519

|            |     | (1)        | (2)        | (3)         |
| ---------- | --- | ---------- | ---------- | ----------- |
| Dep. Var.  |     | Δnegative  | Δpositive  | Δsentiment  |
|            |     |            |            |             |
| Edgar      |     | -0.027**   | -0.004     | 0.023*      |
|            |     | (-2.46)    | (-0.60)    | (1.72)      |

| Positive Earnings Growth  |     | -0.207***  | 0.093***  | 0.301***  |
| ------------------------- | --- | ---------- | --------- | --------- |
|                           |     | (-20.78)   | (13.36)   | (24.25)   |

Edgar × Positive Earnings Growth  0.042***  -0.019**  -0.062***
|     |     | (3.14)  | (-2.18)  | (-3.85)  |
| --- | --- | ------- | -------- | -------- |

| Size  |     | 0.013***  | 0.003**  | -0.010***  |
| ----- | --- | --------- | -------- | ---------- |
|       |     | (6.97)    | (2.39)   | (-4.70)    |

| Log(Age)      |     | -0.042***  | -0.009***  | 0.035***  |
| ------------- | --- | ---------- | ---------- | --------- |
|               |     | (-10.05)   | (-3.50)    | (6.80)    |
| M/B           |     | -0.016***  | -0.002     | 0.015***  |
|               |     | (-6.48)    | (-1.37)    | (5.10)    |
| Special Item  |     | -0.910***  | -0.011     | 0.903***  |
|               |     | (-11.15)   | (-0.23)    | (9.31)    |
| Leverage      |     | 0.007      | 0.013      | 0.005     |
|               |     | (0.43)     | (1.25)     | (0.23)    |
| R&D           |     | -0.147***  | -0.027     | 0.120*    |
|               |     | (-2.77)    | (-0.83)    | (1.85)    |
| Acquisition   |     | -0.409***  | -0.233***  | 0.180*    |
|               |     | (-5.53)    | (-4.45)    | (1.94)    |

| Earnings  |     | -0.225***  | -0.090***  | 0.139***  |
| --------- | --- | ---------- | ---------- | --------- |
|           |     | (-8.51)    | (-5.96)    | (4.42)    |

| Equity  |     | -0.059***  | -0.007   | 0.053***  |
| ------- | --- | ---------- | -------- | --------- |
|         |     | (-5.91)    | (-1.13)  | (4.36)    |

| Debt  |     | -0.002   | -0.011**  | -0.011   |
| ----- | --- | -------- | --------- | -------- |
|       |     | (-0.26)  | (-2.30)   | (-1.27)  |

| Big N  |     | -0.008   | 0.005   | 0.016   |
| ------ | --- | -------- | ------- | ------- |
|        |     | (-0.91)  | (0.90)  | (1.48)  |

| STD(Return)         |     | -0.191***  | 0.036      | 0.218***   |
| ------------------- | --- | ---------- | ---------- | ---------- |
|                     |     | (-3.77)    | (1.19)     | (3.62)     |
| Bus Seg             |     | 0.002      | 0.004      | 0.002      |
|                     |     | (0.18)     | (0.65)     | (0.17)     |
| Geo Seg             |     | 0.052***   | -0.002     | -0.055***  |
|                     |     | (3.60)     | (-0.23)    | (-3.14)    |
| Constant            |     | 0.223***   | -0.037***  | -0.265***  |
|                     |     | (10.07)    | (-2.60)    | (-9.87)    |
| Ind FE              |     | Yes        | Yes        | Yes        |
| Observations        |     | 21,480     | 21,480     | 21,480     |
| Adjusted R-squared  |     | 0.076      | 0.015      | 0.073      |

53

Electronic copy available at: https://ssrn.com/abstract=4640519

Table 7. Edgar implementation, changes in MD&A disclosures, and short-term price
reactions around 10-K filing dates
This table presents the regression results of how changes in MD&A disclosures are related to stock returns
around the release of corporate 10-K filings. In Columns (1) and (2), the dependent variable is the absolute
value of the 3-day abnormal return (abs(CARs)) around the 10-K filing date. In Columns (3) and (4), the
dependent variable is the 3-day CAR around the 10-K filing date. The first main independent variable,
Disclosure difference score, measures the extent to which a firm’s MD&A is different from its previous
year, with a higher score indicating more changes from year to year. We standardize this variable to have a
mean of zero and a standard deviation of one for the ease of interpretation. The second main independent
variable, Edgar, is an indicator variable that equals one if a firm’s filings are included on EDGAR, and zero
otherwise. We also interact these two variables, Edgar × Score, to test for an incremental change in the
importance of innovations in disclosure post-EDGAR. For each firm in our sample, we include observations
from three years prior to the firm’s EDGAR adoption to three years after. Definitions of all variables are
provided in Appendix A; t-statistics in parentheses are based on standard errors clustered by company; and
***, **, and * denote statistical significance at the 1%, 5%, and 10% levels, respectively.

|     |     | (1)  | (2)  | (3)  | (4)  |
| --- | --- | ---- | ---- | ---- | ---- |
Dep. Var.  Abs(CAR[-1,1])  Abs(CAR[-1,1])  CAR[-1,1]  CAR[-1,1]
|                              |     |           |         |         |         |
| ---------------------------- | --- | --------- | ------- | ------- | ------- |
| Disclosure Difference Score  |     | 0.001***  | 0.001*  | 0.001   | 0.001   |
|                              |     | (3.38)    | (1.96)  | (1.39)  | (1.59)  |

| Edgar  |     |     | 0.002***  | 0.001  | 0.001  |
| ------ | --- | --- | --------- | ------ | ------ |

|                |     |     | (4.37)  | (1.34)     | (1.51)     |
| -------------- | --- | --- | ------- | ---------- | ---------- |
|                |     |     |         |            |            |
| Edgar × Score  |     |     | 0.001   | -0.003***  | -0.003***  |

|     |     |     | (1.25)  | (-3.14)  | (-3.08)  |
| --- | --- | --- | ------- | -------- | -------- |
Size
|     |     | -0.004***  | -0.005***  | -0.001***  | -0.001***  |
| --- | --- | ---------- | ---------- | ---------- | ---------- |
|     |     | (-27.76)   | (-27.94)   | (-3.03)    | (-3.23)    |
Newitems
|     |     | -0.000   | -0.000   | 0.000*  | 0.000***  |
| --- | --- | -------- | -------- | ------- | --------- |
|     |     | (-0.63)  | (-0.21)  | (1.68)  | (2.63)    |
File_late
|     |     | 0.003***  | 0.004***  | -0.001   | -0.001   |
| --- | --- | --------- | --------- | -------- | -------- |
|     |     | (4.35)    | (4.99)    | (-0.92)  | (-0.84)  |
Abs(EA Car)
|                     |     | 0.139***  | 0.139***  | 0.001   | 0.005     |
| ------------------- | --- | --------- | --------- | ------- | --------- |
|                     |     | (17.89)   | (17.89)   | (0.08)  | (0.43)    |
| Constant            |     | 0.052***  | 0.051***  | 0.001   | -0.017**  |
|                     |     | (30.46)   | (29.19)   | (0.54)  | (-2.19)   |
|                     |     |           |           |         |           |
| Ind FE              |     | No        | No        | No      | Yes       |
| Observations        |     | 18,113    | 18,113    | 18,113  | 18,113    |
| Adjusted R-squared  |     | 0.130     | 0.131     | 0.001   | 0.003     |

|     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- |
54

Electronic copy available at: https://ssrn.com/abstract=4640519

Table 8. Edgar implementation, changes in MD&A disclosures, and price drift post-10-K
filings
This table investigates price drift post-MD&A disclosures. The dependent variables are the cumulative
abnormal return from day 2 to 84 trading days after 10-K filing date in Column 1, the cumulative abnormal
return from day 2 to 105 trading days after 10-K filing date in Column 2, and the cumulative abnormal
return from day 2 to 126 trading days after 10-K filing date in Column 3. The first main independent variable,
Disclosure difference score, measures the extent to which a firm’s MD&A is different from its previous
year, with a higher score indicating more changes from year to year. We standardize this variable to have a
mean of zero and a standard deviation of one for the ease of interpretation. The second main independent
variable, Edgar, is an indicator variable that equals one if a firm’s filings are included on EDGAR, and zero
otherwise.  We also interact these two variables, Edgar × Score, to test for an incremental change in the
importance of innovations in disclosure post-EDGAR. For each firm in our sample, we include observations
from three years prior to the firm’s EDGAR adoption to three years after. Panel A presents results for
market adjusted cumulative abnormal returns (CAR) while panel B present results for firm-specific (RAW),
industry-adjusted (ADJ) and industry-level (IND) cumulative returns at the two-digit SIC code level.
Definitions of all variables are provided in Appendix A; t-statistics in parentheses are based on standard
errors clustered by company; and ***, **, and * denote statistical significance at the 1%, 5%, and 10%
levels, respectively.

Panel A: Market-adjusted cumulative abnormal returns (CAR)

|                              |     | (1)         | (2)          | (3)          |
| ---------------------------- | --- | ----------- | ------------ | ------------ |
| Dep. Var.                    |     | CAR[2, 84]  | CAR[2, 105]  | CAR[2, 126]  |
|                              |     |             |              |              |
| Disclosure Difference Score  |     | 0.003       | 0.005        | 0.004        |
|                              |     | (1.14)      | (1.64)       | (1.19)       |
| Edgar                        |     | -0.016***   | -0.022***    | -0.028***    |
|                              |     | (-4.30)     | (-5.28)      | (-5.95)      |
| Edgar × Score                |     | -0.007*     | -0.009**     | -0.008*      |
|                              |     | (-1.85)     | (-2.04)      | (-1.70)      |
| Size                         |     | -0.019***   | -0.022***    | -0.027***    |
|                              |     | (-15.37)    | (-15.60)     | (-16.87)     |

| Newitems  |     | 0.000   | 0.000   | -0.000   |
| --------- | --- | ------- | ------- | -------- |
|           |     | (1.20)  | (0.79)  | (-0.35)  |

| File_late  |     | 0.024***  | 0.027***  | 0.033***  |
| ---------- | --- | --------- | --------- | --------- |
|            |     | (5.07)    | (5.14)    | (5.57)    |

| Abs(EA Car)  |     | 0.158***  | 0.210***  | 0.249***  |
| ------------ | --- | --------- | --------- | --------- |
|              |     | (3.41)    | (4.04)    | (4.29)    |

| Constant  |     | 0.060   | 0.123*  | 0.173***  |
| --------- | --- | ------- | ------- | --------- |
|           |     | (1.19)  | (1.91)  | (2.92)    |

|                     |     |         |         |         |
| ------------------- | --- | ------- | ------- | ------- |
| Ind FE              |     | Yes     | Yes     | Yes     |
| Observations        |     | 18,113  | 18,113  | 18,113  |
| Adjusted R-squared  |     | 0.043   | 0.046   | 0.058   |

55

Electronic copy available at: https://ssrn.com/abstract=4640519

Panel B: Firm-specific (RAW), industry-adjusted (ADJ) and industry-level (IND) returns
(1) (2) (3) (2) (2) (3) (3) (3) (3)
RAW ADJ IND RAW ADJ IND RAW ADJ IND
Dep. Var. [2, 84] [2, 84] [2, 84] [2, 105] [2, 105] [2, 105] [2, 126] [2, 126] [2, 126]
Disclosure 0.002 0.003 -0.001 0.004 0.004 -0.000 0.003 0.002 0.001
Difference Score (0.90) (1.29) (-0.48) (1.26) (1.47) (-0.11) (0.88) (0.64) (0.93)
Edgar 0.019*** 0.020*** -0.001 0.016*** 0.024*** -0.008*** 0.019*** 0.033*** -0.014***
(5.00) (5.62) (-0.88) (3.75) (5.97) (-4.34) (4.04) (7.25) (-6.67)
Edgar × Score -0.010*** -0.008** -0.003* -0.011*** -0.009** -0.004** -0.011** -0.007 -0.005**
(-2.63) (-2.08) (-1.92) (-2.64) (-2.08) (-2.06) (-2.30) (-1.45) (-2.28)
Size -0.020*** -0.018*** -0.001*** -0.022*** -0.021*** -0.001 -0.027*** -0.027*** -0.000
(-15.28) (-14.91) (-3.16) (-15.27) (-15.42) (-1.57) (-16.64) (-17.10) (-0.52)
Newitems -0.000 0.000 -0.000*** -0.000 0.000 -0.000*** -0.000** -0.000 -0.000**
(-1.27) (0.74) (-5.45) (-1.09) (0.28) (-3.58) (-2.15) (-1.42) (-2.10)
File_late 0.027*** 0.012** 0.015*** 0.031*** 0.012** 0.018*** 0.031*** 0.020*** 0.012***
(5.61) (2.54) (7.98) (5.71) (2.40) (8.44) (5.21) (3.36) (4.87)
Abs(EA Car) 0.138*** 0.182*** -0.034** 0.179*** 0.242*** -0.055*** 0.211*** 0.285*** -0.068***
(2.92) (4.07) (-2.02) (3.40) (4.87) (-2.82) (3.59) (5.15) (-3.17)
Constant 0.147*** -0.018 0.131*** 0.217*** 0.057 0.151*** 0.278*** 0.104 0.165***
(2.76) (-0.26) (10.40) (3.37) (0.61) (9.14) (4.89) (1.15) (8.04)
Ind FE Yes Yes Yes Yes Yes Yes Yes Yes Yes
Observations 18,108 18,055 18,061 18,108 18,055 18,061 18,108 18,055 18,061
Adjusted R-squared 0.040 0.029 0.065 0.040 0.032 0.072 0.049 0.044 0.078
56
Electronic copy available at: https://ssrn.com/abstract=4640519

Table 9. Edgar implementation, changes in MD&A disclosures, and operating performance
This table presents the regression results of how changes in MD&A disclosures are related to future changes
in firms’ fundamentals. The dependent variables are change in Sale/AT (Column 1), calculated as a
difference in Sale/At in year t+1 minus Sale/At in year t, change in EBIT Margin (Column 2), calculated
as a difference in EBIT Margin in year t+1 minus EBIT Margin in year t, and change in operating cash flow
(Column 3), calculated as a difference in operating cash flow to total assets in year t+1 minus operating
cash flow to total assets in year t. The first main independent variable, difference score, measures the extent
to which a firm’s MD&A is different from its previous year, with a higher score indicating more changes
from year to year. We standardize this variable to have a mean of zero and a standard deviation of one for
the ease of interpretation. The second main independent variable, Edgar, is an indicator variable that equals
one if a firm’s filings are included on EDGAR, and zero otherwise. We also interact these two variables,
Edgar × Score, to test for an incremental change in the importance of innovations in disclosure post-
EDGAR. For each firm in our sample, we include observations from three years prior to the firm’s EDGAR
adoption to three years after. We control for the level of these dependent variables in year t (i.e., Sale/AT,
EBIT Margin, and Cash Flow) in corresponding regressions. Definitions of all variables are provided in
Appendix A; t-statistics in parentheses are based on standard errors clustered by company; and ***, **, and
* denote statistical significance at the 1%, 5%, and 10% levels, respectively.
57
Electronic copy available at: https://ssrn.com/abstract=4640519

|                              |     | (1)       | (2)           | (3)         |
| ---------------------------- | --- | --------- | ------------- | ----------- |
| Dep. Var.                    |     | ΔSale/AT  | ΔEBIT Margin  | ΔCash Flow  |
|                              |     |           |               |             |
| Disclosure Difference Score  |     | 0.009***  | 0.002         | -0.000      |
|                              |     | (3.58)    | (0.79)        | (-0.16)     |

| Edgar          |     | -0.007**   | -0.007*  | -0.000    |
| -------------- | --- | ---------- | -------- | --------- |
|                |     | (-2.18)    | (-1.78)  | (-0.15)   |
| Edgar × Score  |     | -0.010***  | -0.006   | -0.003**  |
|                |     | (-2.85)    | (-1.42)  | (-2.03)   |

| Sale/AT  |     | -0.070***  |     |     |
| -------- | --- | ---------- | --- | --- |
(-14.43)
|              |     |     |            |     |
| ------------ | --- | --- | ---------- | --- |
| EBIT Margin  |     |     | -0.104***  |     |
(-7.87)
|            |     |     |     |            |
| ---------- | --- | --- | --- | ---------- |
| Cash Flow  |     |     |     | -0.628***  |
(-44.28)
|       |     |         |           |           |
| ----- | --- | ------- | --------- | --------- |
| Size  |     | 0.000   | 0.005***  | 0.002***  |
|       |     | (0.27)  | (3.63)    | (3.64)    |

| Log(Age)  |     | 0.001   | 0.002   | 0.003**  |
| --------- | --- | ------- | ------- | -------- |
|           |     | (0.39)  | (0.46)  | (2.55)   |

| M/B           |     | -0.015***  | -0.005     | -0.005***  |
| ------------- | --- | ---------- | ---------- | ---------- |
|               |     | (-8.32)    | (-1.19)    | (-4.57)    |
| Special Item  |     | 0.109**    | -0.160**   | -0.094***  |
|               |     | (2.12)     | (-2.03)    | (-3.72)    |
| Leverage      |     | 0.049***   | 0.037**    | 0.019***   |
|               |     | (4.16)     | (2.26)     | (3.68)     |
| R&D           |     | -0.253***  | -0.276***  | -0.121***  |
|               |     | (-6.82)    | (-3.28)    | (-5.49)    |
| Acquisition   |     | 0.453***   | 0.061**    | -0.026*    |
|               |     | (9.32)     | (2.26)     | (-1.79)    |
| Earnings      |     | -0.234***  | -0.131***  | 0.292***   |
|               |     | (-11.54)   | (-3.06)    | (21.78)    |
| Equity        |     | 0.011*     | -0.018*    | -0.019***  |
|               |     | (1.79)     | (-1.79)    | (-6.65)    |
| Debt          |     | -0.005     | -0.007     | -0.002     |
|               |     | (-1.23)    | (-1.52)    | (-1.08)    |
| Big N         |     | 0.015***   | 0.008      | 0.004      |
|               |     | (2.77)     | (1.09)     | (1.57)     |
| STD(Return)   |     | -0.002     | -0.128***  | -0.050***  |
|               |     | (-0.05)    | (-2.61)    | (-3.36)    |

| Bus Seg  |     | -0.032***  | -0.015***  | -0.006***  |
| -------- | --- | ---------- | ---------- | ---------- |
|          |     | (-5.56)    | (-3.42)    | (-2.85)    |

| Geo Seg  |     | 0.021**  | 0.020*  | 0.006   |
| -------- | --- | -------- | ------- | ------- |
|          |     | (2.34)   | (1.76)  | (1.48)  |

| Constant  |     | 0.069**  | 0.005   | 0.006   |
| --------- | --- | -------- | ------- | ------- |
|           |     | (2.03)   | (0.21)  | (0.58)  |

| Ind FE                |     | Yes      | Yes     | Yes     |
| --------------------- | --- | -------- | ------- | ------- |
| Observations          |     | 20,884   | 19,702  | 19,473  |
| Adjusted R-squared    |     | 0.074    | 0.089   | 0.223   |
| Edgar+ Edgar × Score  |     | -0.017   | -0.013  | -0.003  |
| F-stat                |     | 10.9***  | 3.89**  | 2.29    |
|                       |     |          |         |         |
58

Electronic copy available at: https://ssrn.com/abstract=4640519

Table 10. Edgar implementation, litigation risk and disclosure sentiment
This table presents the univariate results of changes in MD&A disclosure sentiment across groups of low
and high litigation risk industries. We utilize three measures of MD&A tone change: year to year change
in negative tone of MD&A (Δnegative), year to year change in positive tone of MD&A (Δpositive) and year
to year change in sentiment (Δsentiment). High litigation risk firms are identified by industry following
Francis, Philbrick and Schipper (1994), including: biotechnology (SIC 2822-2836), computers (SIC
3570-3577 and 7370-7374), electronics (SIC 3600-3674) and retailing (SIC 5200-5961). Firms
outside of these industries are defined as low litigation risk. Edgar, is an indicator variable that equals one
if a firm’s filings are included on EDGAR, and zero otherwise. For each firm in our sample, we include
observations from three years prior to the firm’s EDGAR adoption to three years after. Panel A provides
the number of firm-year observations pre- and post-EDGAR for both high and low litigation firms. Panel
B provides the average value of each of the three disclosure tone measures for each litigation group pre-
and post-EDGAR, as well as statistical differences from pre- to post-EDGAR. Definitions of all variables
are provided in Appendix A and ***, **, and * denote statistical significance at the 1%, 5%, and 10% levels,
respectively.
Panel A: Firm-year observations by EDGAR Implementation and Litigation Risk
Low Litigation High Litigation
Pre-EDGAR 8,149 2,857
Post-EDGAR 8,127 2,588
Panel B: Disclosure Tone by EDGAR Implementation and Litigation Risk
Low Litigation High Litigation
Δnegative Δpositive Δsentiment Δnegative Δpositive Δsentiment
Pre-EDGAR 0.0324 0.0041 -0.0289 0.0580 0.0082 -0.0498
Post-EDGAR 0.0113 -0.0096 -0.0213 0.0655 -0.0191 -0.0849
Post - Pre -0.0211*** -0.0137*** 0.0076 0.0075 -0.0273*** -0.0351**
(t-stat) (2.88) (2.78) (0.82) (0.57) (-3.18) (2.16)
59
Electronic copy available at: https://ssrn.com/abstract=4640519

Table 11. Edgar implementation, changes in MD&A disclosures, and price drift post-10-K filings across litigation risk
This table presents regression results from prior Table 8, partitioned by litigation risk. The dependent variables are the cumulative abnormal return
from day 2 to 84 trading days after 10-K filing date in Column 1, the cumulative abnormal return from day 2 to 105 trading days after 10-K filing
date in Column 2, and the cumulative abnormal return from day 2 to 126 trading days after 10-K filing date in Column 3. The first main independent
variable, Disclosure difference score, measures the extent to which a firm’s MD&A is different from its previous year, with a higher score indicating
more changes from year to year. We standardize this variable to have a mean of zero and a standard deviation of one for the ease of interpretation.
The second main independent variable, Edgar, is an indicator variable that equals one if a firm’s filings are included on EDGAR, and zero otherwise.
We also interact these two variables, Edgar × Score, to test for an incremental change in the importance of innovations in disclosure post-EDGAR.
For each firm in our sample, we include observations from three years prior to the firm’s EDGAR adoption to three years after. Results presented
for market adjusted cumulative abnormal returns (CAR). Definitions of all variables are provided in Appendix A; t-statistics in parentheses are based
on standard errors clustered by company; and ***, **, and * denote statistical significance at the 1%, 5%, and 10% levels, respectively.

|     |     | (1)  | (1)  | (2)  | (2)  | (3)  | (3)  |
| --- | --- | ---- | ---- | ---- | ---- | ---- | ---- |
Dep. Var.   CAR[2, 84]  CAR[2, 84]  CAR[2, 105]  CAR[2, 105]  CAR[2, 126]  CAR[2, 126]
| Litigation Group  |     | High  | Low  | High  | Low  | High  | Low  |
| ----------------- | --- | ----- | ---- | ----- | ---- | ----- | ---- |
Disclosure Difference Score  0.011*  0.000  0.009  0.004  0.010  0.002
|     |     | (1.95)  | (0.12)  | (1.48)  | (1.08)  | (1.38)  | (0.54)  |
| --- | --- | ------- | ------- | ------- | ------- | ------- | ------- |
Edgar  -0.002  -0.021***  -0.016  -0.025***  -0.028***  -0.028***
|     |     | (-0.24)  | (-5.25)  | (-1.61)  | (-5.44)  | (-2.61)  | (-5.57)  |
| --- | --- | -------- | -------- | -------- | -------- | -------- | -------- |
Edgar × Score  -0.019**  -0.003  -0.016  -0.006  -0.013  -0.005
|     |     | (-2.14)  | (-0.67)  | (-1.55)  | (-1.32)  | (-1.16)  | (-1.15)  |
| --- | --- | -------- | -------- | -------- | -------- | -------- | -------- |
Size  -0.026***  -0.016***  -0.028***  -0.019***  -0.032***  -0.023***
|     |     | (-8.61)  | (-13.77)  | (-8.73)  | (-13.76)  | (-8.76)  | (-15.46)  |
| --- | --- | -------- | --------- | -------- | --------- | -------- | --------- |
Newitems  0.001**  -0.000***  0.001*  -0.000***  0.000  -0.001***
|     |     | (2.20)  | (-3.07)  | (1.96)  | (-3.69)  | (0.85)  | (-5.99)  |
| --- | --- | ------- | -------- | ------- | -------- | ------- | -------- |
File_late  0.029***  0.024***  0.031**  0.027***  0.031**  0.036***
|     |     | (2.70)  | (4.62)  | (2.56)  | (4.80)  | (2.43)  | (5.51)  |
| --- | --- | ------- | ------- | ------- | ------- | ------- | ------- |
Abs(EA Car)  0.110  0.220***  0.178*  0.268***  0.248**  0.293***
|     |     | (1.28)  | (4.03)  | (1.83)  | (4.41)  | (2.32)  | (4.25)  |
| --- | --- | ------- | ------- | ------- | ------- | ------- | ------- |

Constant  0.065*  0.145***  0.092**  0.171***  0.168***  0.229***
|     |     | (1.72)  | (12.88)  | (2.23)  | (13.43)  | (3.66)  | (16.48)  |
| --- | --- | ------- | -------- | ------- | -------- | ------- | -------- |

|               |     |        |         |        |         |        |         |
| ------------- | --- | ------ | ------- | ------ | ------- | ------ | ------- |
| Observations  |     | 4,636  | 13,477  | 4,636  | 13,477  | 4,636  | 13,477  |
Adjusted R-squared  0.031  0.040  0.033  0.043  0.040  0.055
60

Electronic copy available at: https://ssrn.com/abstract=4640519

Table 12. Edgar implementation, MD&A disclosure and operating performance across
Litigation Risk
This table presents regression results from prior tables 9, partitioned by litigation risk. High litigation risk
firms are identified by industry following Francis, Philbrick and Schipper (1994), including:
biotechnology (SIC 2822-2836), computers (SIC 3570-3577 and 7370-7374), electronics (SIC
3600-3674) and retailing (SIC 5200-5961). Firms outside of these industries are defined as low
litigation risk. The dependent variables are change in Sale/AT (Column 1), calculated as a difference in
Sale/At in year t+1 minus Sale/At in year t, change in EBIT Margin (Column 2), calculated as a difference
in EBIT Margin in year t+1 minus EBIT Margin in year t, and change in operating cash flow (Column 3),
calculated as a difference in operating cash flow to total assets in year t+1 minus operating cash flow to
total assets in year t. The first main independent variable, Disclosure difference score, measures the extent
to which a firm’s MD&A is different from its previous year, with a higher score indicating more changes
from year to year. We standardize this variable to have a mean of zero and a standard deviation of one for
the ease of interpretation. The second main independent variable, Edgar, is an indicator variable that equals
one if a firm’s filings are included on EDGAR, and zero otherwise. We also interact these two variables,
Edgar × Score, to test for an incremental change in the importance of innovations in disclosure post-
EDGAR. For each firm in our sample, we include observations from three years prior to the firm’s EDGAR
adoption to three years after. We control for the level of these dependent variables in year t (i.e., Sale/AT,
EBIT Margin, and Cash Flow) in corresponding regressions. Definitions of all variables are provided in
Appendix A; t-statistics in parentheses are based on standard errors clustered by company; and ***, **, and
* denote statistical significance at the 1%, 5%, and 10% levels, respectively.
61
Electronic copy available at: https://ssrn.com/abstract=4640519

|                   |     | (1)       | (1)       | (2)     | (2)     | (3)     | (3)     |
| ----------------- | --- | --------- | --------- | ------- | ------- | ------- | ------- |
|                   |     |           |           | ΔEBIT   | ΔEBIT   | ΔCash   | ΔCash   |
| Dep. Var.         |     | ΔSale/AT  | ΔSale/AT  | Margin  | Margin  | Flow    | Flow    |
| Litigation Group  |     | High      | Low       | High    | Low     | High    | Low     |
Disclosure  -0.020***  -0.002  -0.003  -0.007**  0.002  -0.000
Difference Score  (-2.67)  (-0.64)  (-0.25)  (-2.18)  (0.68)  (-0.24)
| Edgar  |     | 0.010*  | 0.009***  | -0.001   | 0.003   | -0.001   | -0.000   |
| ------ | --- | ------- | --------- | -------- | ------- | -------- | -------- |
|        |     | (1.77)  | (3.38)    | (-0.21)  | (0.85)  | (-0.30)  | (-0.12)  |
Edgar × Score  -0.024***  -0.006  -0.013  -0.004  -0.009**  -0.001
|     |     | (-3.04)  | (-1.53)  | (-1.13)  | (-0.89)  | (-1.99)  | (-0.77)  |
| --- | --- | -------- | -------- | -------- | -------- | -------- | -------- |

| Sale/AT      |     | -0.070***  | -0.042***  |            |            |            |            |
| ------------ | --- | ---------- | ---------- | ---------- | ---------- | ---------- | ---------- |
|              |     | (-10.60)   | (-9.38)    |            |            |            |            |
|              |     |            |            |            |            |            |            |
| EBIT Margin  |     |            |            | -0.086***  | -0.121***  |            |            |
|              |     |            |            | (-5.21)    | (-5.50)    |            |            |
|              |     |            |            |            |            |            |            |
| Cash Flow    |     |            |            |            |            | -0.574***  | -0.594***  |
|              |     |            |            |            |            | (-23.81)   | (-34.81)   |
|              |     |            |            |            |            |            |            |
| Size         |     | 0.006**    | -0.004***  | 0.004      | 0.007***   | 0.003***   | 0.001*     |
|              |     | (2.40)     | (-3.08)    | (1.21)     | (5.27)     | (2.68)     | (1.96)     |

| Log(Age)  |     | -0.005   | 0.006**  | 0.008   | -0.003   | -0.000   | 0.004***  |
| --------- | --- | -------- | -------- | ------- | -------- | -------- | --------- |
|           |     | (-0.86)  | (2.08)   | (1.05)  | (-0.78)  | (-0.12)  | (2.79)    |

M/B  -0.019***  -0.012***  -0.006  -0.006  -0.006***  -0.003**
|     |     | (-7.68)  | (-4.92)  | (-0.92)  | (-1.32)  | (-3.64)  | (-2.08)  |
| --- | --- | -------- | -------- | -------- | -------- | -------- | -------- |
Special Item  -0.041  0.208***  -0.282**  -0.036  -0.105**  -0.077**
|     |     | (-0.56)  | (2.88)  | (-2.26)  | (-0.36)  | (-2.57)  | (-2.40)  |
| --- | --- | -------- | ------- | -------- | -------- | -------- | -------- |
Leverage  0.045*  0.063***  0.040  0.036**  0.029***  0.016***
|     |     | (1.68)  | (5.45)  | (1.08)  | (2.33)  | (2.71)  | (2.94)  |
| --- | --- | ------- | ------- | ------- | ------- | ------- | ------- |
R&D  -0.376***  -0.125**  -0.187**  -0.014  -0.075***  -0.124***
|     |     | (-7.38)  | (-2.40)  | (-1.99)  | (-0.11)  | (-2.94)  | (-3.46)  |
| --- | --- | -------- | -------- | -------- | -------- | -------- | -------- |
Acquisition  0.411***  0.512***  0.087  0.066**  -0.003  -0.021
|     |     | (3.81)  | (9.52)  | (1.34)  | (2.42)  | (-0.08)  | (-1.50)  |
| --- | --- | ------- | ------- | ------- | ------- | -------- | -------- |
Earnings  -0.255***  -0.213***  -0.078  -0.135***  0.298***  0.247***
|     |     | (-8.35)  | (-8.27)  | (-1.11)  | (-2.61)  | (13.13)  | (15.96)  |
| --- | --- | -------- | -------- | -------- | -------- | -------- | -------- |
Equity  0.020*  0.004  -0.014  -0.018**  -0.028***  -0.013***
|        |     | (1.74)   | (0.53)    | (-0.53)  | (-2.04)   | (-4.28)  | (-4.30)   |
| ------ | --- | -------- | --------- | -------- | --------- | -------- | --------- |
| Debt   |     | -0.005   | -0.005    | -0.002   | -0.011**  | -0.004   | 0.001     |
|        |     | (-0.57)  | (-1.16)   | (-0.17)  | (-2.39)   | (-1.12)  | (0.58)    |
| Big N  |     | 0.029**  | 0.015***  | 0.003    | 0.006     | 0.001    | 0.009***  |
|        |     | (2.19)   | (2.61)    | (0.18)   | (0.89)    | (0.21)   | (3.18)    |

STD(Return)  0.011  0.001  -0.148  -0.126**  -0.013  -0.070***
|     |     | (0.17)  | (0.03)  | (-1.53)  | (-2.44)  | (-0.44)  | (-4.23)  |
| --- | --- | ------- | ------- | -------- | -------- | -------- | -------- |

Bus Seg  -0.059***  -0.021***  -0.022*  -0.015***  -0.009*  -0.006***
|     |     | (-4.06)  | (-3.90)  | (-1.84)  | (-3.32)  | (-1.86)  | (-2.91)  |
| --- | --- | -------- | -------- | -------- | -------- | -------- | -------- |

| Geo Seg  |     | 0.005   | 0.039***  | 0.011   | -0.001   | 0.014   | 0.007   |
| -------- | --- | ------- | --------- | ------- | -------- | ------- | ------- |
|          |     | (0.29)  | (5.73)    | (0.43)  | (-0.06)  | (1.54)  | (1.62)  |

| Constant  |     | 0.169***  | 0.027***  | -0.012   | 0.021*  | 0.005   | 0.007   |
| --------- | --- | --------- | --------- | -------- | ------- | ------- | ------- |
|           |     | (5.33)    | (2.83)    | (-0.31)  | (1.70)  | (0.35)  | (1.08)  |

| Observations  |     | 5,250  | 15,634  | 5,175  | 14,527  | 5,239  | 14,234  |
| ------------- | --- | ------ | ------- | ------ | ------- | ------ | ------- |
Adjusted R-squared  0.080  0.057  0.067  0.111  0.163  0.243
|     |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- |
62

Electronic copy available at: https://ssrn.com/abstract=4640519

APPENDIX A
Variable Definitions
Variable Definition Source
Acquisition The firm’s acquisition costs, defined in Compustat codes as “aqc/at.” COMPUSTAT
Age The firm’s age, defined as the time between year 𝑡 and the year on which the COMPUSTAT
firm is first recorded in the COMPUSTAT database.
Bus Seg The natural logarithm of (1+number business segments). COMPUSTAT
Segment
Cash Flow Operating cash flow (oancf) divided by total assets. COMPUSTAT
CAR[-1, X] The cumulative abnormal return -1 to X trading days around 10-K disclosure CRSP
filing date
Cosine similarity The cosine similarity measures the similarity between two documents. It is Compact
computed between two documents – D1 and D2 – as follows. Suppose these Disclosure
two documents has n unique words. Then the documents each could be
calculated as an n-dimension vector- v1 for D1 and v2 for D2:
v1= (w1,w2, … wn) and v2 = (t1, t2, … ,tn), where wi and ti are counts of
each word i belongs to 1 to n. The cosine similarity score defined as follows:
𝑣1.𝑣2
Cosine similarity =
||𝑣1||||𝑣2||
Debt An indicator variable equals to 1 if the client has a new issuance of debt COMPUSTAT
during the current fiscal year (i.e., nonzero Compustat item dltis)
Disclosure 1- Cosine similarity Compact
Difference Score Disclosure
Earnings Operating income after depreciation (oiadp) divided by total assets. COMPUSTAT
EBIT_margin EBIT scaled by sales COMPUSTAT
Edgar An indicator variable set equal to one for firm-years subsequent to the firm
becoming a mandatory EDGAR filer, and zero otherwise.
Equity An indicator variable equals to 1 if the client has a new issuance of equity COMPUSTAT
during the current fiscal year (the amount of Compustat item SSTK is over 5
percent of the firm’s market value of equity)
Flesch Index The Flesch Index (Li, 2008). Compact
Disclosure
Fog Index The Fog Index (Li, 2008). Compact
Disclosure
Geo Seg The natural logarithm of (1+number of geography segments). COMPUSTAT
Segment
Kincaid Index The Kincaid Index (Li, 2008). Compact
Disclosure
Leverage The firm’s financial leverage, defined in Compustat codes as “(dltt+dlc)/at.” COMPUSTAT
High litigation risk firms are those in industries more subject to shareholder COMPUSTAT
litigation as identified in Francis et al. (1994), biotechnology (SIC 2822-
Litigation risk 2836), computers (SIC 3570-3577 and 7370-7374), electronics (SIC 3600-
3674) and retailing (SIC 5200-5961), firms in other industries are low
litigation risk
M/B The firm’s market-to-book ratio, defined in Compustat codes as “(at- COMPUSTAT
ceq+prcc_f*csho)/at.”
Merger & An indicator variable that equals one if the “Acquisition–Sale contribution” COMPUSTAT
Acquisition (aqs) divided by sales is greater than 1% or if the value of acquisitions (aqc)
divided by total assets is greater than 2% and zero otherwise.
Negative The number of negative words based on Loughran-McDonald wordlist, scaled Compact
by the number of total words in a MD&A Disclosure
Positive The number of positive words based on Loughran-McDonald wordlist, scaled Compact
by the number of total words in a MD&A Disclosure
63
Electronic copy available at: https://ssrn.com/abstract=4640519

Positive An indicator variable equals to 1 if the difference between net income before COMPUSTAT
Earnings extraordinary items between this year and last year is positive
Growth
R&D The firm’s research and development expenses, defined in Compustat codes as COMPUSTAT
“xrd/at”. 0 if xrd is missing.
Sale/AT sales (sale) divided by total assets. COMPUSTAT
STD(Return) The volatility of monthly stock returns in year t. CRSP
ROA The firm’s net income scaled by its assets, defined in Compustat codes as COMPUSTAT
“ni/at.”
Sentiment (Positive-Negative)/(total number of words in MD&A), where Positive and Compact
Negative refer to the word count frequency based on the positive and negative Disclosure
words on the Loughran-McDonald wordlist, respectively
Size natural logarithm of market capitalization (prcc_f*csho) COMPUSTAT
Special Item The firm’s special item scaled by its assets, defined in Compustat codes as COMPUSTAT
“spi/at.”
64
Electronic copy available at: https://ssrn.com/abstract=4640519

Appendix B
Timetable for Implementation of EDGAR Division of Corporation Finance Filings
Preliminary Phase-in Preliminary Phase-in Online date
Group Date (SEC 33-6977) Date (SEC 33-7122)
Phase-in of Group CF-01 April 26, 1993 April 26, 1993 January 17, 1994
Phase-in of Group CF-02 July 19, 1993 July 19, 1993 January 17, 1994
Phase-in of Group CF-03 October 4, 1993 October 4, 1993 January 17, 1994
Phase-in of Group CF-04 December 6, 1993 December 6, 1993 January 17, 1994
Phase-in of Group CF-05 August, 1994 January 30, 1995 January 30, 1995
Phase-in of Group CF-06 November, 1994 March 6, 1995 March 6, 1995
Phase-in of Group CF-07 May, 1995 May 1, 1995 May 1, 1995
Phase-in of Group CF-08 August, 1995 August 7, 1995 August 7, 1995
November 6,
Phase-in of Group CF-09 November, 1995 November 6, 1995 1995
Phase-in of Group CF-10 May, 1996 May 6, 1996 May 6, 1996
65
Electronic copy available at: https://ssrn.com/abstract=4640519

Appendix C
Robustness Tests: Using Alternative Difference Score Measures
This table reports robustness tests of our main regressions using alternative measures of difference scores.
The first measure, Jaccard difference score, measures the extent to which a firm’s MD&A is different from
its previous year using Jaccard methodology, with a higher score indicating more changes from year to year.
The second measure, abnormal difference score, is a modified measure of difference score based on Brown
and Tucker (2011), with a higher score indicating more changes from year to year. Panel A presents the
effect of EDGAR implementation on changes in MD&A disclosures using alternative difference measures.
Panel B (C) presents the effect of post-EDGAR changes measured by the Jaccard difference score
(abnormal difference score) in MD&A disclosures on disclosure sentiment, operating performance, and
stock returns. For each firm in our sample, we include observations from three years prior to the firm’s
EDGAR adoption to three years after. Definitions of all variables are provided in Appendix A; t-statistics
in parentheses are based on standard errors clustered by company; and ***, **, and * denote statistical
significance at the 1%, 5%, and 10% levels, respectively.
Panel A: EDGAR implementation and changes in MD&A disclosures
|     |     | (1)  | (2)  | (3)  | (4)  |
| --- | --- | ---- | ---- | ---- | ---- |
Dep. Var.  Jaccard Diffe rence Score  Abnormal Difference Score
|        |     |            |            |            |          |
| ------ | --- | ---------- | ---------- | ---------- | -------- |
| EDGAR  |     | -0.022***  | -0.019***  | -0.005***  | 0.003**  |
|        |     | (-12.79)   | (-7.86)    | (-4.52)    | (2.42)   |

| EDGAR × High Change Group  |     |     | -0.054***  |     | -0.040***  |
| -------------------------- | --- | --- | ---------- | --- | ---------- |
|                            |     |     | (-14.83)   |     | (-16.68)   |
| EDGAR × Low Change Group   |     |     | 0.045***   |     | 0.014***   |
|                            |     |     | (12.31)    |     | (6.83)     |
| High Change Group          |     |     | 0.075***   |     | 0.048***   |

|                   |     |     | (28.02)    |     | (26.62)    |
| ----------------- | --- | --- | ---------- | --- | ---------- |
| Low Change Group  |     |     | -0.070***  |     | -0.022***  |

|                     |     |         | (-26.17)  |         | (-15.38)  |
| ------------------- | --- | ------- | --------- | ------- | --------- |
| Control             |     | Yes     | Yes       | Yes     | Yes       |
| Ind FE              |     | Yes     | Yes       | Yes     | Yes       |
| Observations        |     | 21,721  | 21,721    | 21,721  | 21,721    |
| Adjusted R-squared  |     | 0.091   | 0.218     | 0.060   | 0.150     |

66

Electronic copy available at: https://ssrn.com/abstract=4640519

Panel B: EDGAR implementation, changes in MD&A disclosures measured by the Jaccard difference
score, sentiment, and firm performance
|                           |     | (1)         | (2)        | (3)         | (4)       |
| ------------------------- | --- | ----------- | ---------- | ----------- | --------- |
| Dep. Var.                 |     | ΔSentiment  | CAR[-1,1]  | CAR[2, 84]  | ΔSale/AT  |
|                           |     |             |            |             |           |
| Jaccard Difference Score  |     | -0.025***   | 0.000      | 0.004       | 0.006***  |
|                           |     | (-4.55)     | (0.21)     | (1.52)      | (2.89)    |
| Edgar                     |     | -0.013      | 0.001      | -0.016***   | -0.007**  |
|                           |     | (-1.52)     | (1.53)     | (-4.33)     | (-2.28)   |
Edgar × Jaccard Difference Score  -0.016*  -0.001  -0.011***  -0.010***
|                     |     | (-1.96)  | (-1.15)  | (-3.06)  | (-3.06)  |
| ------------------- | --- | -------- | -------- | -------- | -------- |
| Control             |     | Yes      | Yes      | Yes      | Yes      |
| Ind FE              |     | Yes      | Yes      | Yes      | Yes      |
| Observations        |     | 21,721   | 18,113   | 18,113   | 20,884   |
| Adjusted R-squared  |     | 0.035    | 0.002    | 0.043    | 0.074    |

Panel C: EDGAR implementation, changes in MD&A disclosures measured by the abnormal difference
score, sentiment, and firm performance
|            |     | (1)         | (2)        | (3)         | (4)       |
| ---------- | --- | ----------- | ---------- | ----------- | --------- |
| Dep. Var.  |     | ΔSentiment  | CAR[-1,1]  | CAR[2, 84]  | ΔSale/AT  |
|            |     |             |            |             |           |
|            |     |             |            |             |           |
Abnormal Difference Score  -0.305***  0.010  0.037  0.101***
|     |     | (-3.49)  | (1.15)  | (0.94)  | (2.85)  |
| --- | --- | -------- | ------- | ------- | ------- |

| Edgar  |     | -0.010   | 0.001   | -0.017***  | -0.009***  |
| ------ | --- | -------- | ------- | ---------- | ---------- |
|        |     | (-1.20)  | (1.05)  | (-4.51)    | (-2.61)    |
Edgar × Abnormal Difference Score  -0.236*  -0.038***  -0.105*  -0.136***
|     |     | (-1.71)  | (-3.04)  | (-1.88)  | (-2.68)  |
| --- | --- | -------- | -------- | -------- | -------- |

| Control             |     | Yes     | Yes     | Yes     | Yes     |
| ------------------- | --- | ------- | ------- | ------- | ------- |
| Ind FE              |     | Yes     | Yes     | Yes     | Yes     |
| Observations        |     | 21,721  | 18,113  | 18,113  | 20,884  |
| Adjusted R-squared  |     | 0.034   | 0.003   | 0.043   | 0.074   |

67

Electronic copy available at: https://ssrn.com/abstract=4640519

Appendix D
Robustness Tests: Announcement Effect
This table presents the regression results of changes in MD&A disclosures. The dependent variable,
Disclosure difference score, measures the extent to which a firm’s MD&A is different from its previous
year, with a higher score indicating more changes from year to year. The main independent variable, Edgar,
is an indicator variable that equals one if a firm’s filings are included on EDGAR, and zero otherwise. A
related independent variable, Edgar Announce, is an indicator variable that equals one if a firm’s filings are
filed after the SEC announced the Preliminary Phase-in Schedule (SEC 33-6977) but before the actual SEC
EDGAR adoption , and zero otherwise. For each firm in our sample, we include observations from three
years prior to the firm’s EDGAR adoption to three years after. Definitions of all variables are provided in
Appendix A; t-statistics in parentheses are based on standard errors clustered by company; and ***, **, and
* denote statistical significance at the 1%, 5%, and 10% levels, respectively.

|                 |     | (1)                          | (2)      |
| --------------- | --- | ---------------------------- | -------- |
| VARIABLES       |     | Disclosure difference score  |          |
|                 |     |                              |          |
| Edgar Announce  |     | -0.003*                      | -0.002*  |
|                 |     | (-1.94)                      | (-1.68)  |
Edgar
|     |     | -0.014***  | -0.014***  |
| --- | --- | ---------- | ---------- |
|     |     | (-9.52)    | (-9.32)    |
Size
|     |     | -0.004***  | -0.003***  |
| --- | --- | ---------- | ---------- |
|     |     | (-10.84)   | (-6.86)    |
Log(Age)
|     |     | 0.009***  | 0.008***  |
| --- | --- | --------- | --------- |
|     |     | (8.25)    | (7.15)    |
M/B
|     |     | 0.004***  | 0.003***  |
| --- | --- | --------- | --------- |
|     |     | (6.88)    | (4.84)    |
Special Item
|     |     | -0.081***  | -0.081***  |
| --- | --- | ---------- | ---------- |
|     |     | (-7.31)    | (-7.25)    |
Leverage
|     |     | -0.004   | -0.005   |
| --- | --- | -------- | -------- |
|     |     | (-1.08)  | (-1.32)  |
R&D
|     |     | -0.040***  | -0.060***  |
| --- | --- | ---------- | ---------- |
|     |     | (-3.74)    | (-5.06)    |
Acquisition
|     |     | 0.110***  | 0.095***  |
| --- | --- | --------- | --------- |
|     |     | (7.75)    | (6.67)    |
Earnings
|     |     | -0.020***  | -0.026***  |
| --- | --- | ---------- | ---------- |
|     |     | (-4.08)    | (-5.13)    |
Equity
|     |     | 0.009***  | 0.008***  |
| --- | --- | --------- | --------- |
|     |     | (5.19)    | (4.83)    |
Debt
|     |     | 0.003**  | 0.003*  |
| --- | --- | -------- | ------- |
|     |     | (2.35)   | (1.90)  |
Big N
|     |     | -0.003   | -0.008***  |
| --- | --- | -------- | ---------- |
|     |     | (-1.61)  | (-3.41)    |
STD(Return)
|     |     | 0.072***  | 0.069***  |
| --- | --- | --------- | --------- |
|     |     | (7.90)    | (7.47)    |
68

Electronic copy available at: https://ssrn.com/abstract=4640519

| Bus. Seg.  |     |     | -0.001   | -0.005**  |
| ---------- | --- | --- | -------- | --------- |
|            |     |     | (-0.50)  | (-2.03)   |

| Geo. Seg.           |     |     | 0.016***  | -0.001    |
| ------------------- | --- | --- | --------- | --------- |
|                     |     |     | (6.35)    | (-0.35)   |
| Constant            |     |     | 0.066***  | 0.103***  |
|                     |     |     | (17.82)   | (9.29)    |
|                     |     |     |           |           |
| Ind FE              |     |     | No        | Yes       |
| Observations        |     |     | 21,721    | 21,721    |
| Adjusted R-squared  |     |     | 0.062     | 0.072     |

69

Electronic copy available at: https://ssrn.com/abstract=4640519