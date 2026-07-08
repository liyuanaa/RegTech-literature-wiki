JournalofCorporateFinance76(2022)102276
Contents lists available at ScienceDirect
Journal of Corporate Finance
journal homepage: www.elsevier.com/locate/jcorpfin
Too much to learn? The (un)intended consequences of RegTech
development on mergers and acquisitions
Ming Gu, Dongxu Li*, Xiaoran Ni*
Department of Finance, School of Economics & Wang Yanan Institute for Studies in Economics (WISE), Xiamen University, Fujian 361005, China
A R T I C L E I N F O A B S T R A C T
Editor: Dr H Almeida Regulatory and technological (RegTech) developments have been changing the nature of financial
markets in recent decades. This paper documents the real effects of RegTech in the market of
JEL code: corporate control. Exploiting the staggered implementation of the EDGAR system from 1993 to
G34 1996 as quasi-exogenous RegTech shocks, we find that RegTech developments reduce firm
G31
acquisitiveness, especially for growth firms, solo-bidder deals, and stock-based acquisitions. Our
G18
main findings still hold when employing the stack-cohort approach to address concerns regarding
Keywords: biased staggered DiD estimators. In addition, EDGAR implementation discourages informed
Regulation technology (RegTech) trading and lowers the acquirers’ announcement returns. Overall, our deal-level analyses show
EDGAR
Mergers and acquisitions (M&As) how RegTech development matters for firm investment decisions with more granularities. Our
Firm acquisitiveness paper differs from but complements recent empirical evidence that EDGAR implementation in-
Price efficiency creases the level of overall investment, suggesting that dampened managerial learning induces
firms to switch from highly risky and uncertain projects (M&As) to routine projects with less
uncertainty (capital expenditures).
“One RegTech item that has been in the news in the past year is the Commission’s very own EDGAR system. I like to think of EDGAR as
part of the Commission’s hipster culture: quaint, retro, and RegTech before it was cool…By making filings truly accessible to the whole
Internet-wired world, EDGAR greatly enhanced and democratized the power of our disclosure-based regulatory system.”1
Michael S. Piwowar, CommissionerU.S. Securities and Exchange Commission (SEC)
1. Introduction
Regulatory and technological developments have been changing the nature of financial markets in recent decades. With the rise of
FinTech innovation through big data techniques, the investing public can now obtain a considerable amount of data at relatively low
costs (Goldstein et al., 2019). Accompanied with the evolution and development of FinTech, RegTech—the use of modern information
technology in the context of regulatory monitoring—has received increasing attention (Arner et al., 2016). In this paper, we aim to
shed light on how RegTech development matters for mergers and acquisitions (M&As). This issue is important, as the market for
corporate control matters for corporate governance and the efficiency of the real economy, and it attracts much attention from
* Corresponding authors.
E-mail addresses: guming@xmu.edu.cn (M. Gu), lidongxu@xmu.edu.cn (D. Li), nxr@xmu.edu.cn (X. Ni).
1 Source: “Remarks at the 2018 RegTech Data Summit - Old Fields, New Corn: Innovation in Technology and Law”, https://www.sec.gov/news/speech/
piwowar-old-fields-new-corn-innovation-technology-law.
https://doi.org/10.1016/j.jcorpfin.2022.102276
Received 28 April 2022; Received in revised form 24 July 2022; Accepted 22 August 2022
Availableonline31August2022
0929-1199/©2022ElsevierB.V.Allrightsreserved.

M. Gu et al. J o u r n a l o f C o r p o r a t e F i n a n c e 76(2022)102276
government regulators (e.g., antitrust enforcers).2
In particular, we focus on whether RegTech development affects firm acquisitiveness and the associated wealth effects. M&As are
typically large and difficult-to-reverse investments, often involving much uncertainty.3 Typically, whether to initiate an acquisition
depends on many factors more than the acquirer’s financial information. It also can rely on unobservable factors of which the acquirer
may be less than fully informed. Existing studies indicate that managers can learn from stock prices to make decisions.4 Due to the large
scale and high uncertainty of merger deals, acquisition decisions require the acquirer managers’ discretionary judgments. Therefore,
managerial learning is particularly pertinent for the acquirer. Bond et al. (2012) argue that making M&A decisions requires learning
new information from secondary market prices and using this information to guide real decisions.5
The effect of RegTech development on firm acquisitiveness can be theoretically ambiguous. On the one hand, RegTech develop-
ment represented by the digitization of financial reporting and compliance processes can mitigate information asymmetries among
investors and therefore lower the cost of equity capital as well as improve stock price efficiency (Diamond and Verrecchia, 1991; Gao
and Huang, 2020; Lai et al., 2020). In this case, RegTech development may increase firm acquisitiveness by facilitating either external
financing or managerial learning.
On the other hand, RegTech development can reduce firm acquisitiveness for at least two reasons. First, the attempt to ease access
to value-relevant public information through RegTech development may discourage informed trading and crowd out private infor-
mation, resulting in stock prices revealing less information that is relevant to managerial decisions (Verrecchia, 1982; Diamond, 1985;
Edmans et al., 2017; Jayaraman and Wu, 2019). In particular, data abundance associated with RegTech development can intensify
competition among speculators (Dugast and Foucault, 2022). The crowd-in of speculators may discourage informed trading and crowd
out private information, which may compromise the stock price’s capability to reveal information that matters for managerial de-
cisions. In this vein, acquirers may forgo profitable acquisitions due to dampened managerial learning.
Second, by increasing information disclosure, RegTech development can help reduce information asymmetries between focal firms
and outsiders, and incentivize investors to acquire and trade on value-relevant information (Drake et al., 2015; Gao and Huang, 2020),
resulting in stock prices that better reflect fundamental values. If managers exploit mispricing through stock-based acquisitions when
RegTech is under-developed (Shleifer and Vishny, 2003; Rhodes-Kropf and Viswanathan, 2004; Ben-David et al., 2015), then it would
not be surprising if firms conduct fewer acquisitions once a more developed RegTech system that curtails stock mispricing is in place.
To assess the net effect of RegTech development on firm acquisitiveness, we build our empirical setting on the staggered imple-
mentation of the Electronic Data Gathering, Analysis, and Retrieval (EDGAR) system, a pioneer in RegTech. Before the implementation
of EDGAR in 1993, the U.S. Securities and Exchange Commission (SEC) required all public firms to submit paper copies of corporate
filings to the SEC, the large volume of which makes it extremely difficult for investors to gain access to corporate filings.6 On February
23, 1993, the SEC began implementing a phase-in schedule that gradually required all public domestic firms to submit their filings
online into the EDGAR system. This requirement makes corporate filings freely accessible online and significantly improves the in-
formation transparency of firms that used to face high information asymmetry in the market (e.g., Gao and Huang, 2020).
Exploiting the staggered implementation of EDGAR as quasi-exogenous RegTech shocks, we provide evidence that RegTech
development adoption leads to a significant decrease in firm acquisitiveness. On average, the implementation of EDGAR leads to a 2.5-
percentage-point reduction in the acquisition probability of an average firm, which is economically important given the sample’s
unconditional acquisition probability of 11.6%. When conducting the above difference-in-differences estimation, a key assumption is
that in the absence of the EDGAR implementation, the trends in acquisition likelihood of the treatment and control groups are
indifferent. To evaluate the validity of this assumption, we conduct a dynamic test on the EDGAR firms’ acquisition likelihood around
the implementation of the EDGAR system. We show that treatment and control firms exhibit a similar trend in acquisition likelihood
during periods before the implementation. The negative and significant effect of EDGAR on acquisition likelihood emerges only after
the implementation, and it is not short-lived.
We then investigate cross-sectional differences among firms to distinguish between potential channels. Presumably, if the EDGAR
filers become less acquisitive due to reduced managerial learning, we should expect that the effect of EDGAR implementation is likely
to be more pronounced for growth firms than for value firms because investors’ information advantage lies in evaluating growth
opportunities rather than the assets in place. Consistent with this argument, we find that institutional ownership and the probability of
2 See Nicholls (2021) for a discussion on how to apply RegTech techniques to antitrust enforcement. Also, see Eckbo (2014) for a review on M&A
literature.
3 Regarding M&A uncertainties, prior literature mainly discusses risk management (Garfinkel and Hankins, 2011), cyclicality (Maksimovic and
Phillips, 2001), misvaluation (Shleifer and Vishny, 2003; Rhodes-Kropf and Viswanathan, 2004; Rhodes-Kropf, Rhodes-Kropf et al., 2005; Dong
et al., 2006), asset compatibility (Hoberg and Phillips, 2010; Bena and Li, 2014; Li and Wang, 2021), industry shocks (Harford, 1999, 2005; Duchin
and Schmidt, 2013), firm liquidity (Almeida et al., 2011), and CEO characteristics (Goel and Thakor, 2010; Yim, 2013; Ferris et al., 2013; Jenter and
Lewellen, 2015).
4 This line of research includes but is not limited to Diamond (1985); Rock (1986); Benveniste and Spindt (1989); Chen et al. (2007); Edmans et al.
(2017); Jayaraman and Wu (2019).
5 The information that managers can learn from stock prices includes (but is not limit to): the stand-alone value of the target, the potential
synergies between the acquirer and the target, and the future prospects of the industry (Bond et al., 2012).
6 As indicated by Michael S. Piwowar in his speech, “Those of you old enough to recall the pre-EDGAR days may remember trips to the Com-
mission’s ‘Reading Room’ to review paper filings or to your local law library to review microfilm or microfiche images.”Source: “Remarks at the 2018
RegTech Data Summit - Old Fields, New Corn: Innovation in Technology and Law”, https://www.sec.gov/news/speech/piwowar-old-fields-new-corn-
innovation-technology-law.
2

M. Gu et al. J o u r n a l o f C o r p o r a t e F i n a n c e 76(2022)102276
informed trading (PIN) significantly decrease following the EDGAR implementation, especially for growth firms. Then, we find that
growth firms experience a larger decrease in acquisitiveness than value firms, suggesting that EDGAR implementation reduces firm
acquisitiveness by discouraging managerial learning.
One advantage of studying M&As to examine managers’ investment decisions is that we can exploit deal-level characteristics to
evaluate the investment quality on a more granular level. First, when there are multiple bidders for a deal, we expect that managers can
better infer decision-relevant information from the bidders and counteract the effect of reduced managerial learning. Consistent with
this idea, we find that the negative effect of EDGAR implementation on firm acquisitiveness is more pronounced when there is only one
bidder in a deal. Second, a firm’s recent stock valuation positively predicts the firm’s likelihood of making acquisitions paid with stock,
i.e., stock-based, rather than with cash, i.e., cash-based (Shleifer and Vishny, 2003; Rhodes-Kropf and Viswanathan, 2004). We find
that EDGAR implementation discourages acquirers from conducting stock-based acquisitions, suggesting that as EDGAR introduces the
crowd-in of uninformed investors, corporate managers are less able to learn about the firm’s intrinsic value and tell whether the firm is
mispriced. As a result, they may tend to substitute stock-based acquisitions for cash-based acquisitions.
We further examine mispricing as an alternative channel. Ideally, stock mispricing tends to decline subsequent to EDGAR
implementation because increased disclosure reduces information asymmetry, leading to stock prices that better reflect fundamental
values. We extract the mispricing component from a firm’s market-to-book ratio by employing the empirical methodology developed
by Rhodes-Kropf et al. (2005). There is little evidence that EDGAR implementation significantly mitigates stock mispricing. After
EDGAR implementation, the decrease in firm acquisitiveness concentrates among firms with high fundamental components but not
those with high mispricing.
Based on our findings that EDGAR implementation discourages firms’ acquisitiveness, it remains unclear whether it is beneficial or
detrimental to acquirers’ shareholders when an actual deal takes place. If EDGAR implementation facilitates external monitoring,
acquirers may be more able to filter out unprofitable merger deals and only undertake those that produce better expected outcomes.
Then, the relation between EDGAR implementation and firm acquisitiveness would still be negative, except that in this case, the wealth
effect of acquisitions in the post-EDGAR period would be higher than before. However, we find that the acquirers’ 3-day announce-
ment returns become even lower after EDGAR implementation. This effect is more pronounced among the growth firms, which is
inconsistent with the conjecture about external monitoring but is consistent with the argument about reduced managerial learning.
EDGAR implementation crowds out informed investors, discouraging managers from learning stock prices to determine a transaction
price. Consequently, market investors would react more negatively to the M&A announcement.
Lastly, we conduct additional tests regarding the model specification and the robustness of our results. Following prior studies (e.g.,
Gormley and Matsa, 2011, 2016), we redo our baseline tests following a stack-cohort approach. This approach not only allows the firm-
and year-fixed effects to vary by cohort, which is more conservative than including simple fixed effects, but also helps address the
weighting and bias issues inherent in the traditional staggered DiD estimation (Barrios, 2021; Baker et al., 2022). Furthermore, the
stack-cohort approach allows us to construct a propensity-score-matched sample based on pre-EDGAR firm characteristics. We confirm
that our main results hold in various alternative model specifications.
Our paper mainly contributes to two strands of literature. First, our paper belongs to the literature examining the effect of RegTech
development, particularly EDGAR. In this line of research, recent studies focus on how EDGAR implementation affects information
production by corporate outsiders (Gao and Huang, 2020), cost of capital (Lai et al., 2020), and financial reporting issues (Liu, 2019; Ni
et al., 2021). To the best of our knowledge, we are the first to explore how EDGAR implementation affects mergers and acquisitions.
Our paper complements two concurrent studies which reveal that EDGAR implementation reduces firms’ investment-to-price
sensitivity (Bird et al., 2021; Goldstein et al., 2022). Our findings are consistent with their notion that EDGAR implementation dis-
courages managerial learning. In this paper, we exploit the setting of M&As, which are distinct from capital expenditures and, in
contrast, provide the empirical advantage of directly observing the investment: the target firm (Bonaime et al., 2018). M&As’ deal and
target characteristics allow us to exploit corporate investment more granularly than the firm-level general capital expenditures
analysis. More specifically, since we can observe the investment, the wealth effect, the payment method, and competing bids involved
in an M&A deal, we can infer how efficiently a firm’s stock prices vary to guide the managers making investment decisions. The
revelatory price efficiency of investment in our paper provides more direct evidence of the managerial learning argument. In a broader
sense, our paper adds to the growing literature on how financial market efficiency is associated with real efficiency (Dow and Gorton,
1997; Bakke and Whited, 2010; Edmans et al., 2017; Zhu, 2019; Bennett et al., 2020).
In particular, Goldstein et al. (2022) find that EDGAR implementation results in firms’ higher general investment but lower in-
vestment efficiency. Our finding shows that EDGAR firms make fewer acquisitions, and the acquirers’ announcement returns become
lower than the pre-EDGAR acquisitions. The results in both studies are consistent with the idea that EDGAR implementation reduces
managerial learning. Thus firms choose to switch from highly risky and uncertain projects (M&As) to routine projects with less un-
certainty, such as capital expenditures.
Second, our paper contributes to the line of research on corporate acquisition decisions of acquirers. To the best of our knowledge,
we are the first to link RegTech development with M&A decisions. Edmans et al. (2012) argue that financial markets can affect firms’
M&A decisions. Luo (2005) documents that when a manager announces acquisitions and the market responds negatively, the manager
may learn from this response and cancel the deal. Bond et al. (2012) argue that when a manager announces an acquisition bid for
another firm, the decision is made with an in-depth analysis of financial markets based on assumptions with a high degree of un-
certainty. In this paper, we exploit a regulatory change in RegTech development (i.e., the EDGAR implementation), and we document
that this regulatory reform in financial markets discourages corporate acquisitiveness. In this sense, the results in our paper contribute
to an emerging literature on how regulatory reforms affect firm acquisitiveness and shareholder wealth (John et al., 2015; Gormley
and Matsa, 2016; Nguyen and Phan, 2017).
3

M. Gu et al. J o u r n a l o f C o r p o r a t e F i n a n c e 76(2022)102276
The rest of this paper is organized as follows. Section 2 provides hypothesis development; Section 3 describes our sample and
variables construction; Section 4 presents the main results; Section 5 conducts further analysis. Section 6 concludes.
2. Hypothesis development
Prior to the implementation of EDGAR in 1993, it was very difficult for outside investors to access corporate filings, which are paper
copies submitted by listed firms and stored by the SEC. Starting on February 23, 1993, the SEC launched a phase-in schedule gradually
requiring all publicly traded domestic firms to submit their filings online to the EDGAR system. In a nutshell, EDGAR implementation
has substantially eased investors’ access to corporate filings and lowered information processing costs by making corporate disclosure
searchable and retrievable (Ni et al., 2021).
We hypothesize that EDGAR implementation can affect firm acquisitiveness through different channels, yielding the overall effect
theoretically ambiguous. Prior studies indicate that the implementation of EDGAR can help mitigate information asymmetries among
investors, which can lower the cost of equity capital and improve stock price efficiency (Diamond and Verrecchia, 1991; Gao and
Huang, 2020; Lai et al., 2020). As a result, firms can initiate acquisitions due to decreased external financing costs and improved price
efficiency. Therefore, we can propose the following hypothesis:
H1a. EDGAR implementation increases firm acquisitiveness.
Alternatively, we hypothesize that EDGAR implementation may reduce firm acquisitiveness for at least two reasons. First, the
arguments above crucially assume that EDGAR implementation improves price efficiency, which may naturally indicate real efficiency
improvement. However, the attempt to ease access to value-relevant public information may discourage informed trading and crowd
out private information when investors view them as substitutes.7 The crowd-out effect may result in stock prices revealing less in-
formation that is relevant to managerial decisions (Verrecchia, 1982; Diamond, 1985; Edmans et al., 2017; Jayaraman and Wu, 2019;
Bird et al., 2021; Goldstein et al., 2022). In the context of RegTech development, as new sources of information become broadly
available and outside investors can now obtain a huge amount of data at relatively low costs (Goldstein et al., 2019), such data
abundance can intensify competition among speculators (Dugast and Foucault, 2022). The crowd-in of speculators may discourage
informed trading and crowd out private information, which may compromise the stock price’s capability to reveal information that
matters for managerial decisions. As a result, acquirers may forgo profitable acquisitions due to dampened managerial learning. In
addition, when crowding out private information, the crowd-in of public information due to EDGAR implementation can increase
investors’ reliance on firm disclosures and increase the weight that investors place on earnings in valuing the firm (Samuels et al.,
2021). That is, EDGAR implementation can increase the valuation benefits of boosting short-term earnings and may incentivize
managers to choose safer investments that are easier to justify. What’s more, given that firm-level uncertainty can increase managerial
risk aversion (Panousi and Papanikolaou, 2012), faced with increased uncertainties regarding prospects of risky investments due to
dampened managerial learning, managers may cut back on M&A deals that are typically large and difficult-to-reverse, and they may
switch to routine projects with less uncertainty, such as capital expenditures. Therefore, we hypothesize that EDGAR implementation
can reduce firm acquisitiveness due to reduced revelatory price efficiency and dampened managerial learning. This effect is com-
plemented by managers’ incentives to choose safer investments with the crowd-in of public information.
Second, EDGAR implementation can reduce firm acquisitiveness by mitigating stock mispricing. Stock prices do not adjust to
fundamental value instantly by fiat. That is, price convergence toward fundamental value is costly and requires investors’ time and
effort (Lee, 2001). EDGAR implementation may allow stock prices to reflect more of the information contained in the disclosures. It
may cause investors to acquire and trade on information about the firm’s other fundamentals, which may help move prices closer to the
fundamental value (Drake et al., 2015; Goldstein and Yang, 2015; Gao and Huang, 2020; Li and Sun, 2022). It is well established that
misvaluation leads to a firm’s decision to acquire another firm (Shleifer and Vishny, 2003; Rhodes-Kropf and Viswanathan, 2004; Ben-
David et al., 2015). Therefore, if managers exploit mispricing through stock-based acquisitions before EDGAR implementation, such a
regulatory change can discourage firms from acquisitions by curtailing stock mispricing.
Based on the arguments above, we propose the following competing hypothesis:
H1b. EDGAR implementation reduces firm acquisitiveness.
3. Sample and variable construction
To construct the sample for our analysis, we first obtain a list of firms in one of the ten groups from SEC Release No.33–6977. The
7 In the theoretical framework of Dow and Gorton (1997), there are two equilibria: (1) Speculators produce information and incorporate it in
prices through trading, and then managers base their investment decisions on prices; (2) Speculators do not produce information, and managers do
not make any investments (because their unconditional NPV is negative). In the second equilibrium, prices are efficient since they fully reflect the
fact that investment is not going to occur. However, real efficiency is low, given that the market does not provide information to guide real in-
vestment decisions. Hence, price efficiency does not necessarily imply real efficiency. More recently, studies have distinguished between forecasting
price efficiency (FPE) and revelatory price efficiency (RPE): the former refers to the extent to which the price of a given security traded in a secondary
market accurately predicts the future value of that security; the latter refers to the extent to which prices reveal the information necessary for real
efficiency (Bond et al., 2012; Edmans et al., 2017). In other words, stock prices could be efficient in the forecasting sense, but not in the revelatory
sense.
4

M. Gu et al. J o u r n a l o f C o r p o r a t e F i n a n c e 76(2022)102276
list contains the firm name, the Central Index Key (CIK), and the phase-in group number (from 1 through 10). The first group is
required to move to EDGAR filing in April 1993, and the last group must commence mandated electronic filing through EDGAR in May
1996.
The transaction data about mergers and acquisitions are obtained from Thompson Financial Securities Data Company (SDC). Our
deal selection procedure follows the previous literature (e.g., Moeller et al., 2004; Masulis et al., 2007). We only include deals with a
value of at least $1 million, for which the acquirer owns <50% of the target’s shares before the announcement and obtains >50% of the
target’s shares after the deal completions. We exclude the deals where the acquirer shares the same gvkey identifier with the target
firm. We also exclude M&A deals involving government agencies, stock repurchases, spin-offs, and deals not completed by the end of
December 1999.
Our sample includes the completed acquisitions of EDGAR filers that are announced from the second quarter of 1990 (1990Q2,
three years before the implementation date of the first phase-in group) to the second quarter of 1999 (1999Q2, three years subsequent
to the implementation date of the last phase-in group). Using firms’ CIK identifier, we match firms in these ten groups to Compustat
and CRSP to obtain their financial and stock return data. As we focus on changes in firm acquisitiveness before and after EDGAR
implementation and include firm-fixed effects in the model, to be included in our sample, we require that the EDGAR filer must
complete at least one acquisition during the sample period from 1990Q2 to 1999Q2. Our final sample with the full set of control
variables includes 35,915 firm-year-quarter observations. We provide detailed implementation dates and summaries of the number of
firms affected for each of the ten groups in Appendix A1. For each group, Column (4) reports the number of acquiring firms that
implement EDGAR during the sample period. Column (5) indicates the total number of acquisitions announced and completed by the
EDGAR filers in Column (4).
Table 1 presents the summary statistics for the main variables in our sample. Specifically, Prob(Become Acquirer) is defined as an
indicator that equals one if a firm makes at least one acquisition announcement in a given year-quarter and zero otherwise. EDGAR is
an indicator variable that equals one if a firm has implemented the EDGAR system and zero otherwise. In our firm-year-quarter panel
sample, the mean value of Prob(Become Acquirer) and EDGAR are 0.116 and 0.511.8 Appendix A2 provides detailed information
regarding variable definitions.
4. Main results
4.1. The effect of EDGAR implementation on the likelihood of becoming an acquirer
To estimate the causal impact of the EDGAR implementation on the likelihood of becoming an acquirer, we estimate the following
difference-in-differences OLS regression:
Prob(BecomeAcquirer) i,t+1 =β 0 +β 1 EDGAR i,t +γCONTROL i,t +τ t +μ i +ε i,t+1 (1)
where Prob(Become Acquirer)i,t+1 is an indicator that equals one if firm i makes at least one acquisition announcement in year-
quarter t +1, and zero otherwise. The explanatory variable, EDGARi,t, is an indicator variable that equals one if the firm i is sub-
ject to the mandatory filing on EDGAR in year-quarter t. We control a set of variables, including Firm Size, Tobin’s Q, ROA, Cash Flow,
Sales Growth, Book Leverage, Ln(PP&E), Ln(Employee), Cash Holdings, Stock Repurchase, and Dividend. The detailed variable definitions
are available in Appendix A2. The regression specifications include firm fixed effects and year-quarter fixed effects. We cluster the
standard errors at the firm and year-quarter levels.
We report our main results about the effect of EDGAR implementation on the likelihood of becoming an acquirer in Table 2. Column
(1) presents the univariate test results, and the regression coefficient of EDGAR is (cid:0) 0.022 (t-statistic =(cid:0) 3.372), significant at the 1%
level.9 The significantly negative coefficient of EDGAR suggests that the adoption of EDGAR leads to a significant decrease in firm
acquisitiveness. When we include a set of control variables, the regression coefficient of EDGAR remains significantly negative in
Column (2). Specifically, the regression coefficient of EDGAR is (cid:0) 0.025 (t-statistic =(cid:0) 3.611). On average, the implementation of
EDGAR leads to a 2.5-percentage-point decrease in the likelihood of making acquisitions, which is 21.6% (=0.025/0.116) relative to
the average likelihood of acquisition. Control variables carry expected signs. For example, Firm Size and Tobin’s Q are positively
associated with a firm’s acquisition probability.
In summary, employing the staggered implementation of EDGAR as quasi-exogenous shocks, we find that the internet dissemi-
nation of corporate disclosures, one typical form of RegTech development, results in a significant decrease in firm acquisitiveness
based on the difference-in-differences analysis.
4.2. Dynamic timing test
We next investigate the validity of our difference-in-differences design by examining whether there are any pre-treatment trends in
the likelihood of becoming an acquirer between the treatment and control groups. If the implementation of EDGAR and the selection
into phrase-in groups are truly exogenous, there should be no significant changes in the level of Prob(Become Acquirer) between the
treatment and control firms in the years before the implementation of EDGAR. To test the parallel trend assumption, we follow
8 The average firm acquisitiveness is similar to that reported in Huang et al. (2014); Erel et al. (2021).
9 The results are similar when we conduct the baseline regressions using probit and logit specifications.
5

M. Gu et al.                                                                                                                                                                   J o  u  r n  a  l  o f  C   o r  p o  r a  t e   F i n  a  n  c e  76(2022)102276
Table 1
Summary Statistics.
| Variable               | Obs.    | Mean   | Std    | P25  | Median  | P75  |
| ---------------------- | ------- | ------ | ------ | ---- | ------- | ---- |
| Prob(Become Acquirer)  | 35,915  | 0.116  | 0.320  | 0    | 0       | 0    |
| EDGAR                  | 35,915  | 0.511  | 0.500  | 0    | 1       | 1    |
Ln(Total Assets)  35,915  19.299  1.773  18.013  19.123  20.417
| Tobin’s Q  | 35,915  | 1.625  | 0.741  | 1.134  | 1.414  | 1.898  |
| ---------- | ------- | ------ | ------ | ------ | ------ | ------ |
| ROA        | 35,915  | 0.028  | 0.136  | 0.009  | 0.047  | 0.084  |
Cash Flow  35,915  0.007  0.079  (cid:0) 0.013  0.001  0.022
| Sales Growth   | 35,915  | 0.162   | 0.468  | 0.006   | 0.089   | 0.212   |
| -------------- | ------- | ------- | ------ | ------- | ------- | ------- |
| Book Leverage  | 35,915  | 0.561   | 0.235  | 0.402   | 0.575   | 0.722   |
| Ln(PP&E)       | 35,915  | 18.008  | 2.134  | 16.565  | 17.901  | 19.342  |
Ln(# of Employee)  35,915  14.453  1.902  13.288  14.454  15.637
| Cash Holdings      | 35,915  | 0.113  | 0.144  | 0.016  | 0.052  | 0.155  |
| ------------------ | ------- | ------ | ------ | ------ | ------ | ------ |
| Stock repurchases  | 35,915  | 0.011  | 0.029  | 0      | 0      | 0.005  |
| Dividend           | 35,915  | 0.527  | 0.499  | 0      | 1      | 1      |
This table describes the summary statistics of variables of the firm-year-quarter sample that implemented EDGAR. Our sample includes the completed
acquisitions of EDGAR filers from the second quarter of 1990(1990Q2, three years before the implementation date of the first phase-in group) to the
second quarter of 1999(1999Q2, three years after the implementation date of the last phase-in group). The table provides the obs, mean, std., P25,
median, and P75 of variables in the full sample.
Table 2
EDGAR implementation and acquisition likelihood.
Prob (Become Acquirer)
|     |             |     | (1)               | (2)                |     |     |
| --- | ----------- | --- | ----------------- | ------------------ | --- | --- |
|     | EDGAR       |     | (cid:0) 0.022***  | (cid:0) 0.025***   |     |     |
|     |             |     | ((cid:0)          | ((cid:0)           |     |     |
|     |             |     | 3.372)            | 3.611)             |     |     |
|     | Firm Size   |     |                   | 0.086***           |     |     |
(6.775)
|     | Tobin’s Q   |     |     | 0.024***    |     |     |
| --- | ----------- | --- | --- | ----------- | --- | --- |
(4.444)
|     | ROA   |     |     | (cid:0) 0.025    |     |     |
| --- | ----- | --- | --- | ---------------- | --- | --- |
|     |       |     |     | ((cid:0) 0.905)  |     |     |
(cid:0)
|     | Cash Flow      |     |     | 0.074**          |     |     |
| --- | -------------- | --- | --- | ---------------- | --- | --- |
|     |                |     |     | ((cid:0) 2.425)  |     |     |
|     | Sales Growth   |     |     | 0.014***         |     |     |
(2.803)
(cid:0)
|     | Book Leverage   |     |     | 0.067**             |     |     |
| --- | --------------- | --- | --- | ------------------- | --- | --- |
|     |                 |     |     | ((cid:0) 2.410)     |     |     |
|     | Ln(PP&E)        |     |     | (cid:0) 0.027***    |     |     |
((cid:0)
2.864)
|     | Ln(Employee)   |     |     | 0.019*    |     |     |
| --- | -------------- | --- | --- | --------- | --- | --- |
(2.026)
|     | Cash Holdings   |     |     | 0.014    |     |     |
| --- | --------------- | --- | --- | -------- | --- | --- |
(0.359)
|     | Stock Repurchase   |     |     | 0.115    |     |     |
| --- | ------------------ | --- | --- | -------- | --- | --- |
(1.025)
|     | Dividend   |     |     | 0.010    |     |     |
| --- | ---------- | --- | --- | -------- | --- | --- |
(0.899)
|     | Firm FE          |     | YES     | YES     |     |     |
| --- | ---------------- | --- | ------- | ------- | --- | --- |
|     | Year-Quarter FE  |     | YES     | YES     |     |     |
|     | Observations     |     | 35,915  | 35,915  |     |     |
|     | Adj. R2          |     | 0.321   | 0.326   |     |     |
This table presents estimates of the effect of EDGAR implementation on firms’ likelihood of
making acquisitions. Prob(Become Acquirer) is an indicator of one if the firm makes at least one
acquisition in year-quarter t +1. EDGAR is an indicator that equals one if a firm has imple-
mented the EDGAR system and zero otherwise. Column (1) presents the univariate test result,
and Column (2) reports the estimation results by including control variables. The detailed
variable definitions are available in Appendix A2. The regression specifications include firm
fixed effects and year-quarter fixed effects. Standard errors are two-way clustered by firm and
year-quarter, and the t-statistics of coefficient estimates are in parentheses. Coefficients with
*, **, and *** are significant at 10%, 5%, and 1%, respectively.
Bertrand and Mullainathan (2003) and allow the effects of EDGAR to vary over time by including a series of indicator variables, so that
we can decompose the effect of EDGAR into year-quarters relative to the event time of actual implementation. Empirically, we estimate
our main difference-in-differences specification but replace EDGAR with a series of nine year-quarter dummies, from the fourth quarter
6

M. Gu et al. J o u r n a l o f C o r p o r a t e F i n a n c e 76(2022)102276
ahead of the EDGAR implementation to the year-quarters after the EDGAR implementation. EDGARt-4, EDGARt-3, EDGARt-2, and
EDGARt-1 are indicators that equal one if a firm will become a mandatory EDGAR filer (1) in four quarters, (2) in three quarters, (3) in
two quarters, and (4) in one quarter, and zero otherwise. EDGARt is an indicator that equals one if a firm becomes a mandatory EDGAR
filer in the current quarter t and zero otherwise. EDGARt+1, EDGARt+2, and EDGARt+3 are indicators that equal one if a firm became a
mandatory EDGAR filer (1) one quarter ago, (2) two quarters ago, and (3) three quarters ago, and zero otherwise. EDGAR≥t+4 is an
indicator that equals one if a firm became a mandatory EDGAR filer four or more quarters ago, and zero otherwise.
Table 3 presents the estimation results of the dynamic timing tests. The coefficient estimates on EDGARt-4, EDGARt-3, EDGARt-2,
EDGARt-1, and EDGARt are mostly negative but statistically insignificant, suggesting no significant differences in firm-level acquisi-
tiveness up to four quarters before or upon the adoption of EDGAR. The coefficient estimates become significantly negative in the first
quarter after EDGAR implementation (i.e., EDGARt+1), indicating that firms that have implemented EDGAR experience a significant
decrease in the likelihood of acquisition. Coefficient estimates on EDGARt+2, EDGARt+3, and EDGAR≥t+4 remain significantly negative,
statistically as well as economically, suggesting that the impact of EDGAR on firm-level acquisitiveness appears long-lasting.
To further illustrate the dynamic relationship between EDGAR implementation and the likelihood of becoming an acquirer, we
present a graphical analysis in Fig. 1. Fig. 1 shows that the likelihood of acquisition is not statistically different between the treatment
and control groups in the four quarters before the EDGAR implementation. The estimates in this figure provide support for the parallel-
trends assumption. Moreover, the treatment effect is persistent and does not exhibit any reversal in the quarters after the EDGAR shock.
Overall, the evidence from the dynamic timing tests provides further support for the findings that our difference-in-differences
specification likely satisfies the parallel trend assumption. Both baseline regressions and dynamic timing tests indicate that
RegTech development may significantly decrease firm acquisitiveness.
4.3. Stack-cohort approach
In the typical staggered DiD setting, using a two-way fixed effects (TWFE) regression with indicators for group effects and time
effects is a common practice. Recent studies point out that the TWFE estimator from staggered DiD is not easily interpretable because it
is a weighted average of all possible two-group/two-period DiD estimators, which may be biased downward or have a different sign
(Goodman-Bacon, 2021). To address the weighting and bias issues inherent in the traditional staggered DiD estimation (Barrios, 2021;
Baker et al., 2022), we follow Angrist and Pischke (2009) and employ a stack-cohort approach.10
In particular, we create a cohort specifically for each treatment. The treated group (Treat) includes firms that switch from non-
EDGAR to EDGAR filers in a given month m. The control group includes firms that have not yet become EDGAR firms. Then we
stack the ten cohorts of “treated+control” firms and run logistic regressions to predict whether a firm becomes treated. We further
match each treated firm with three control firms (with replacement). Out of the total 4485 firms, we find matched samples for 3089
firms. In Appendix A3, we ensure that the treatment and control firms do not differ in matching characteristics or propensity scores.
Post is an indicator of one when the treated group enters EDGAR. The model for the propensity-score matched sample is as follows11:
Prob(BecomeAcquirer)
c,i,t
=α+βTreat c,i ×Post c,t +γCONTROL c,i,t +μ c,i +τ t +ε c,i,t (2)
where c indicates the cohort group, i denotes the firm i in cohort c, and t indicates the year-quarter. We include firm ×cohort fixed
effects and the year-quarter fixed effects. We cluster the standard errors at the cohort-firm level.
The estimates are reported in Table 4. In Column (1), the regression coefficient of Treat ×Post is significantly negative. Also, the
economic magnitude is similar to that reported in the baseline model. Column (2) shows the dynamics of the likelihood of making
acquisitions around the time of EDGAR implementation. Specifically, we observe that the coefficients associated with Treat×Postt-4,
Treat×Postt-3, Treat×Postt-2, Treat×Postt-1, and Treat×Postt are not statistically different from zero and that the coefficients associated
with Treat×Postt+1, Treat×Postt+2, Treat×Postt+3, and Treat×Post≥t+4 are significantly negative. These findings suggest no significant
differences in firm-level acquisitiveness up to four quarters before the adoption of EDGAR, consistent with the parallel trend
assumption being satisfied. Overall, the evidence above suggests that our results are not driven by omitted variables related to the
covariates. The impact of EDGAR implementation on the firms’ likelihood of becoming an acquirer remains significantly negative.
4.4. Robustness checks
In Table 5, we conduct a battery of tests regarding the robustness of our results. In Column (1), we re-estimate the baseline
regression by excluding firms assigned to Group CF-01, which contains “transitional” filers that volunteered to file electronically
before the mandatory phase-in of the EDGAR system in April 1993. In Column (2), considering that for the first four groups of
companies, there is an interim period in which filings are electronically filed but available at a cost, potentially limiting the acces-
sibility of these filings. We exclude the firms assigned to the first four groups from the sample and then re-estimate the baseline
10 Similar studies that apply the stack-cohort approach can be found in Gormley and Matsa (2011, 2016), Gao and Huang (2020).
11 We do not include the variable, Treat, since the model includes Firm×Cohort fixed effects, meaning that there would not be variation for the
dummy of Treat after Firm×Cohort FEs are controlled.
7

M. Gu et al.                                                                                                                                                                   J o  u  r n  a  l  o f  C   o r  p o  r a  t e   F i n  a  n  c e  76(2022)102276
Table 3
Dynamic test of the acquisition likelihood.
Prob (Become Acquirer)
|           | (1)    | (2)             |
| --------- | ------ | --------------- |
| EDGARt-4  | 0.004  | (cid:0) 0.002   |
((cid:0)
|                  | (0.438)           | 0.205)             |
| ---------------- | ----------------- | ------------------ |
| EDGARt-3         | (cid:0) 0.005     | (cid:0) 0.012      |
|                  | ((cid:0) 0.587)   | ((cid:0) 0.958)    |
|                  | (cid:0)           | (cid:0)            |
| EDGARt-2         | 0.001             | 0.010              |
|                  | ((cid:0) 0.051)   | ((cid:0) 0.688)    |
| EDGARt-1         | (cid:0) 0.010     | (cid:0) 0.021      |
|                  | ((cid:0) 0.887)   | ((cid:0) 1.628)    |
|                  | (cid:0)           | (cid:0)            |
| EDGARt           | 0.009             | 0.022              |
|                  | ((cid:0) 1.277)   | ((cid:0) 1.598)    |
| EDGARt+1         | (cid:0) 0.041***  | (cid:0) 0.038**    |
|                  | ((cid:0)          | ((cid:0)           |
|                  | 2.692)            | 2.187)             |
| EDGARt+2         | (cid:0) 0.022*    | (cid:0) 0.019**    |
|                  | ((cid:0) 1.944)   | ((cid:0) 1.983)    |
| EDGARt+3         | (cid:0) 0.031***  | (cid:0) 0.029***   |
|                  | ((cid:0)          | ((cid:0)           |
|                  | 2.871)            | 2.867)             |
| EDGAR≥t+4        | (cid:0) 0.040***  | (cid:0) 0.035***   |
|                  | ((cid:0) 3.834)   | ((cid:0) 3.690)    |
| Controls         | NO                | YES                |
| Firm FE          | YES               | YES                |
| Year-Quarter FE  | YES               | YES                |
| Observations     | 35,915            | 35,915             |
Adj. R2
|     | 0.142  | 0.171  |
| --- | ------ | ------ |
This table conducts the dynamic timing test and presents the estimates about the effects of
EDGAR implementation on firms’ likelihood of making acquisitions. The regression model
follows a similar specification as in Table 2, and controls are the same, except that we replace
the indicator EDGAR with a series of nine year-quarter dummies from the fourth quarter
ahead of the EDGAR implementation to the year-quarters after the EDGAR implementation.
The detailed variable definitions are available in Appendix A2. Standard errors are two-way
clustered by firm and year-quarter, and the t-statistics of coefficient estimates are displayed
in parentheses. Coefficients marked with *, **, and *** are significant at 10%, 5%, and 1%,
respectively.
Fig. 1. Dynamic test of edgar adoptions and M&A likelihood.
Prob (Become Acquirer).
8

M. Gu et al.                                                                                                                                                                   J o  u  r n  a  l  o f  C   o r  p o  r a  t e   F i n  a  n  c e  76(2022)102276
Table 4
Difference-in-differences: the stack-cohort approach.
Prob(Become Acquirer)
|     |              | (1)                 | (2)  |     |
| --- | ------------ | ------------------- | ---- | --- |
|     | Treat ×Post  | (cid:0) 0.016***    |      |     |
((cid:0)
4.280)
|     | Treat ×Post t-4   |     | (cid:0) 0.003    |     |
| --- | ----------------- | --- | ---------------- | --- |
((cid:0) 0.287)
Treat ×Post t-3
0.002
(0.211)
|     | Treat ×Post t-2   |     | (cid:0) 0.018    |     |
| --- | ----------------- | --- | ---------------- | --- |
((cid:0) 1.367)
|     | Treat ×Post t-1   |     | (cid:0) |     |
| --- | ----------------- | --- | ------- | --- |
0.006
((cid:0) 0.544)
|     | Treat ×Post t   |     | (cid:0) 0.011    |     |
| --- | --------------- | --- | ---------------- | --- |
((cid:0)
1.041)
|     | Treat ×Post t+1   |     | (cid:0) 0.020*    |     |
| --- | ----------------- | --- | ----------------- | --- |
((cid:0) 1.898)
|     | Treat ×Post t+2   |     | (cid:0) 0.025**    |     |
| --- | ----------------- | --- | ------------------ | --- |
((cid:0)
2.173)
|     | Treat ×Post t+3   |     | (cid:0) 0.021*    |     |
| --- | ----------------- | --- | ----------------- | --- |
((cid:0) 1.824)
|     | Treat ×Post ≥t+4   |     | (cid:0) |     |
| --- | ------------------ | --- | ------- | --- |
0.018***
((cid:0) 3.254)
|     | Year-Quarter FE    | YES      | YES      |     |
| --- | ------------------ | -------- | -------- | --- |
|     | Firm-by-Cohort FE  | YES      | YES      |     |
|     | Observations       | 207,200  | 207,200  |     |
|     | Adj. R2            | 0.123    | 0.123    |     |
This table estimates the effect of EDGAR implementation on firms’ likelihood of acquiring
other firms using difference-in-differences regressions. Pr (Become Acquirer) is an indicator of
one if a firm makes acquisitions in year-quarter t +1. Treat ×Post is an indicator variable that
equals one if a firm in the treated group has implemented the EDGAR system and zero
otherwise. Both columns include year-quarter and firm-by-cohort fixed effects. The detailed
variable definitions are available in Appendix A2. Standard errors are two-way clustered by
firm and by year-quarter. The t-statistics of coefficient estimates are displayed in parentheses.
Coefficients marked with *, **, and *** are significant at 10%, 5%, and 1%, respectively.
Table 5
Robustness checks.
Prob(Become Acquirer)
| Exclude sample:  | CF1       | CF1-CF4  | IPO >1992  | Merger Waves   |
| ---------------- | --------- | -------- | ---------- | -------------- |
|                  | (1)       | (2)      | (3)        | (4)            |
|                  | (cid:0)   | (cid:0)  | (cid:0)    | (cid:0)        |
| EDGAR            | 0.023***  | 0.017**  | 0.025***   | 0.025***       |
((cid:0) 3.162)  ((cid:0) 1.983)  ((cid:0) 2.954)  ((cid:0) 2.976)
| Controls         | YES     | YES     | YES     | YES     |
| ---------------- | ------- | ------- | ------- | ------- |
| Firm FE          | YES     | YES     | YES     | YES     |
| Year-Quarter FE  | YES     | YES     | YES     | YES     |
| Observations     | 32,357  | 18,066  | 33,517  | 33,034  |
| Adj. R2          | 0.332   | 0.189   | 0.325   | 0.325   |
This table presents the results of robustness tests on the effects of the EDGAR implementation on firms’ likelihood of making acquisitions. Column (1)
excludes firms that adopt EDGAR in CF1. Column (2) excludes firms that implement EDGAR in CF1-CF4. Column (3) excludes firms going public after
1992. Column (4) excludes firm-year-quarters that are exposed to merger waves. The regression model follows a similar specification as in Table 2,
and controls are the same. Detailed variable definitions are reported in Appendix A2. Standard errors are two-way clustered by firm and year-quarter,
and the t-statistics of coefficient estimates are displayed in parentheses. Coefficients marked with *, **, and *** are significant at 10%, 5%, and 1%,
respectively.
regression. In Column (3), we exclude the firms going public after 1992 to eliminate the possibility that the timing of IPOs could be
endogenous to EDGAR implementation (Gao and Huang, 2020). Column (4) excludes firm-year-quarters that are exposed to merger
waves documented in Harford (2005) and Duchin and Schmidt (2013). Overall, our main findings that the implementation of EDGAR
reduces the firms’ likelihood of acquiring other firms remain robust to all these specifications.
9

M. Gu et al. J o u r n a l o f C o r p o r a t e F i n a n c e 76(2022)102276
5. Further analysis
5.1. Managerial learning channel
We argue that RegTech development may reduce firm acquisitiveness because easier access to value-relevant public information
may discourage informed trading and crowd out private information. Thus, stock prices would reveal less information relevant to
managerial decisions. With less valuable information, acquirers may forgo profitable acquisitions due to dampened managerial
learning.
To test the conjectures above, in this section, we begin by providing direct evidence on EDGAR implementation crowding out
informed trading. We then explore heterogeneity between growth firms and value firms on the main effects. We further explore deal-
level differences regarding the number of bidders and payment methods.
5.1.1. Institutional ownership and privately informed trading
In this subsection, we first try to verify the existence of the managerial learning channel. Gao and Huang (2020) suggest that if a
firm is included in the EDGAR system. Then its stock will become relatively more attractive to retail investors than institutional in-
vestors who tend to trade on information actively. To the extent that institutional investors are better informed than retail investors,
the crowd-in of retail investors may render the prices less able to reveal the stock’s intrinsic value. Although there is no direct measure
for revelatory price efficiency, Bond et al. (2012) suggest that the probability of informed trading (PIN) is likely to positively correlate
with revelatory price efficiency. This study extracts the institutional ownership data from 13-F Thomson Reuters and employs PIN
based on the generalized PIN model developed by Duarte et al. (2020).12 To validate the crowd-out of institutional information, we
expect that EDGAR should be negatively related to these two dependent variables in the following equation:
Y i,t+1 =β 0 +β 1 EDGAR i,t +γCONTROL i,t +τ t +μ i +ε i,t (3)
where Yi, t+1 includes institutional ownership and the probability of informed trading (PIN) of firm i in year-quarter t +1. The explanatory
variable, EDGARi,t, is an indicator variable that equals one if the firm i is subject to the mandatory filing on EDGAR in year-quarter t.
Control variables are the same as Eq. (1). The regression specifications include firm fixed effects and year-quarter fixed effects. We
cluster the standard errors at the firm and year-quarter levels.
Columns (1) and (3) of Table 6 report the estimates about the effect of EDGAR on institutional ownership and the probability of
informed trading (PIN), respectively. The regression coefficients of EDGAR are significantly negative in both columns.13 This result is
consistent with the argument that the EDGAR system improves information acquisition for retail investors. Still, this RegTech
development may discourage institutional investors’ private information acquisition.
Goldstein et al. (2022) further argue that EDGAR implementation is likely to reduce managerial learning to a greater extent for
growth firms than for value firms because investors’ information advantage lies in evaluating growth opportunities rather than the
assets in place. Thus, we expect EDGAR inclusion to reduce managerial learning to a greater extent for growth firms than value firms.
Following Goldstein et al. (2022), we classify sample firms into growth and value firms based on their market-to-book ratio in 1992,
the year before EDGAR implementation. Growth1992 is an indicator variable that equals one if a firm has a market-to-book ratio above
the median. Columns (2) and (4) of Table 4 include an additional interaction term EDGAR×Growth1992.14 The coefficients on the
interaction term, EDGAR×Growth1992, are significantly negative at the 1% level in both columns. The results in Columns (2) and (4)
show that the negative effects of EDGAR on institutional ownership and PIN are concentrated in growth firms. These results support
our argument that the reduced managerial learning channel should have a stronger effect among growth firms.
5.1.2. Growth firms vs
5.1.2.1. Value firms. In this subsection, we investigate the heterogeneity between growth and value firms on the effects of the EDGAR
implementation on the likelihood of firms’ acquisitions. In Table 7, the sample firms are assigned into two groups by the median based
on their market-to-book ratios in 1992. We repeat the regression as specified in Eq. (1) by adding the interaction term EDGAR×-
Growth1992. The dummy variable, Growth1992, is omitted in these specifications due to firm fixed effects. In both columns of table 7, the
coefficients on the interaction term, EDGAR×Growth1992, are significantly negative at the 5% level. The results indicate that the
decrease in firm acquisitiveness after the EDGAR adoption is concentrated in growth firms, where managerial learning is expected to
be more important.
The negative estimated effect of EDGAR implementation on firms’ acquisitiveness is interesting because the Internet dissemination
of corporate filings may reduce firms’ information asymmetry with the market. With easier access to equity financing, one may have
expected that firms should have increased acquisitiveness. The related studies to this argument include Lai et al. (2020) and Goldstein
12 We thank Edwin Hu for sharing PIN measure on the website. Please refer to https://edwinhu.github.io/pin/.
13 The sample size is reduced for PIN because the measure construction requires intraday transaction data from the NYSE Trade and Quote (TAQ)
database.
14 The dummy variable Growth1992 is omitted in the specifications due to firm fixed effects. In an alternative definition, we utilize the average
market-to-book ratio eight quarters prior to the EDGAR shock to determine whether it’s a growth firm or a value firm. The results remain similar.
10

M. Gu et al.                                                                                                                                                                   J o  u  r n  a  l  o f  C   o r  p o  r a  t e   F i n  a  n  c e  76(2022)102276
Table 6
Managerial learning channel.
|     |     | Institutional Ownership  |      | PIN   |      |
| --- | --- | ------------------------ | ---- | ----- | ---- |
|     |     | (1)                      | (2)  | (3)   | (4)  |
EDGAR  (cid:0) 0.006*  (cid:0) 0.001  (cid:0) 0.011***  (cid:0) 0.005*
|                     |     | ((cid:0) | ((cid:0)           | ((cid:0) | ((cid:0)            |
| ------------------- | --- | -------- | ------------------ | -------- | ------------------- |
|                     |     | 1.732)   | 0.319)             | 3.287)   | 1.959)              |
| EDGAR ×Growth1992   |     |          | (cid:0) 0.008***   |          | (cid:0) 0.010***    |
|                     |     |          | ((cid:0) 8.065)    |          | ((cid:0) 3.490)     |
| Controls            |     | YES      | YES                | YES      | YES                 |
| Firm FE             |     | YES      | YES                | YES      | YES                 |
| Year-Quarter FE     |     | YES      | YES                | YES      | YES                 |
| Observations        |     | 35,915   | 35,915             | 17,782   | 17,782              |
Adj. R2
|     |     | 0.853  | 0.853  | 0.523  | 0.525  |
| --- | --- | ------ | ------ | ------ | ------ |
This table presents the estimates of the effects of EDGAR implementation on the capability of the managerial learning channel. The dependent
variables include institutional ownership and the probability of informed trading (PIN) of firm i in year-quarter t +1. Columns (1) and (2) report the
effects on firms’ institutional ownership. Columns (3) and (4) report the effects on firms’ PIN. EDGAR is an indicator that equals one if a firm has
implemented the EDGAR system and zero otherwise. The sample firms are assigned into two groups by the median based on their market-to-book
ratios in 1992, the year before EDGAR implementation. Growth1992 is an indicator of one if a firm’s market-to-book ratio is above the median and
zero otherwise. Controls are the same as in Table 2. The detailed variable definitions are available in Appendix A2. Standard errors are two-way
clustered by firm and year-quarter, and the t-statistics of coefficient estimates are displayed in parentheses. Coefficients marked with *, **, and
*** are significant at 10%, 5%, and 1%, respectively.
Table 7
Likelihood of becoming acquirers: growth firms vs. value firms.
Prob (Become Acquirer)
|     |                    |     | (1)              | (2)              |     |
| --- | ------------------ | --- | ---------------- | ---------------- | --- |
|     | EDGAR              |     | (cid:0) 0.024**  | (cid:0) 0.008    |     |
|     |                    |     | ((cid:0) 3.991)  | ((cid:0) 0.850)  |     |
|     | EDGAR ×Growth1992  |     | (cid:0)          | (cid:0)          |     |
|     |                    |     | 0.015**          | 0.019**          |     |
|     |                    |     | ((cid:0) 2.224)  | ((cid:0) 2.409)  |     |
|     | Controls           |     | YES              | YES              |     |
|     | Firm FE            |     | NO               | YES              |     |
|     | Year-Quarter FE    |     | YES              | YES              |     |
|     | Observations       |     | 35,915           | 35,915           |     |
|     | Adj. R2            |     | 0.026            | 0.143            |     |
This table presents the estimates about the heterogeneity between value firms and growth firms
on the effects of the EDGAR implementation on the likelihood of firms’ making acquisitions.
Prob(Become Acquirer) is an indicator of one if the firm makes at least one acquisition in year-
quarter t +1. EDGAR is an indicator that equals one if a firm has implemented the EDGAR
system and zero otherwise. The sample firms are assigned into two groups by the median based
on their market-to-book ratios in 1992. Growth1992 is an indicator of one if a firm’s market-to-
book ratio is above the median and zero otherwise. The regression model follows a similar
specification as in Table 2, and controls are the same. The detailed variable definitions are
available in Appendix A2. Standard errors are two-way clustered by firm and year-quarter, and
the t-statistics of coefficient estimates are displayed in parentheses. Coefficients marked with *,
**, and *** are significant at 10%, 5%, and 1%, respectively.
et al. (2022), which show that the adoption of EDGAR indeed leads to an increase in firms’ equity financing. Also, they document that
the positive effect of EDGAR on corporate financing is concentrated among value firms. However, Table 7 shows that the effect of
EDGAR on firm acquisitiveness is more pronounced among growth firms. Our evidence suggests that the crowd-out effect of EDGAR
implementation on managerial learning is less prevalent among value firms than among growth firms. Therefore, increased equity
financing is unlikely to explain the negative effect of EDGAR implementation on firm acquisitiveness.
Overall, we find that growth firms experience a larger decrease in acquisitiveness. This result is consistent with the argument that
EDGAR implementation discourages managerial learning and thus reduces firm acquisitiveness.
5.1.3. Solo bidder vs. multiple bidders
In this subsection, we investigate whether the number of bidders for an acquisition deal would affect the sensitivity between
EDGAR implementation and firm acquisitiveness. When there are multiple bidders, managers can infer decision-relevant information
from competitors, so it is reasonable to believe that such scenarios would result in less information crowd-out. Thus, we expect that the
declines in firm acquisitiveness following EDGAR implementation should be more pronounced in the deals with fewer bidders.
In Table 8, Columns (1) and (2) examine the likelihood of an acquisition where the deal has only one bidder (i.e., Solo), and
Columns (3) and (4) test the likelihood of an acquisition where the deal has at least two bidders (i.e., Multiple). We re-estimate the same
11

M. Gu et al. J o u r n a l o f C o r p o r a t e F i n a n c e 76(2022)102276
Table 8
Likelihood of becoming acquirers: solo bidder vs. multiple bidders.
Prob(Become Acquirer)
Solo Bidder Multiple Bidders
(1) (2) (3) (4)
EDGAR (cid:0) 0.013*** (cid:0) 0.013*** 0.000 (cid:0) 0.000
((cid:0) 4.487) ((cid:0) 3.073) (0.241) ((cid:0) 0.086)
EDGAR ×Growth1992 (cid:0) 0.016*** 0.002
((cid:0) 2.612) (1.046)
Controls YES YES YES YES
Firm FE YES YES YES YES
Year-Quarter FE YES YES YES YES
Observations 35,915 35,915 35,915 35,915
Adj. R2 0.097 0.097 0.059 0.059
This table investigates whether the number of bidders for an acquisition deal would affect the sensitivity between EDGAR implementation and firm
acquisitiveness. Prob(Become Acquirer) is an indicator of one if the firm makes at least one acquisition in year-quarter t +1. EDGAR is an indicator that
equals one if a firm has implemented the EDGAR system and zero otherwise. The sample firms are assigned into two groups by the median based on
their market-to-book ratios in 1992. Growth1992 is an indicator of one if a firm’s market-to-book ratio is above the median and zero otherwise. The
regression model follows a similar specification as in Table 2, and controls are the same. The detailed variable definitions are available in
Appendix A2. Standard errors are two-way clustered by firm and year-quarter, and the t-statistics of coefficient estimates are displayed in parentheses.
Coefficients marked with *, **, and *** are significant at 10%, 5%, and 1%, respectively.
specifications in Table 2 and Table 7. The regression coefficient of EDGAR is significantly negative at the 1% level in Column (1) and
insignificant in Column (3), suggesting that our baseline result is mainly driven by the solo-bidder subsample. More importantly, the
significantly negative regression coefficient of EDGAR×Growth1992 is only observed in Column (2). The results of table 8 show that
after EDGAR implementation, a firm’s acquisitiveness declines more if the deal only has one bidder, consistent with the idea that
managers learn less when there are few other bidders. Hence, the managers tend to acquire less.
5.1.4. Sensitivity to recent stock valuation
In this subsection, we analyze the incremental effect of firms’ recent stock valuation on the acquisition likelihood. Shleifer and
Vishny (2003) and Rhodes-Kropf and Viswanathan (2004) propose the market timing argument that when a firm’s stock is overvalued,
the firm is more likely to use its own stocks to purchase the equity shares of target firms. Thus, the firm’s recent stock valuation may
positively predict the firm’s likelihood of making acquisitions, especially the acquisitions paid with stock rather than with cash. To the
extent that the stock price is sufficiently informative for the acquisition decision, we should expect that managers can learn from the
stock price to make acquisition decisions. However, under the crowd-out effect of EDGAR implementation, if any, we should expect
that the prediction power of recent stock price on the likelihood of stock-based acquisitions would be mitigated after EDGAR
implementation.
In Table 9, the regression model follows the similar specification as in Table 2, except that we add recent stock valuation and the
interaction term of recent stock valuation×EDGAR, where we measure recent stock valuation as the firm’s most recent three-month
cumulative returns. Column (1) includes all types of acquisitions. The decrease in firm acquisitiveness after the EDGAR adoption
holds after controlling additional variables. Columns (2) and (3) examine the likelihood of making acquisitions that are 100% paid
with stock and with cash, respectively. After EDGAR implementation, as shown in Column (2), the tendency of using stock to make
acquisitions is canceled out (0.020–0.019 =0.001, which is indistinguishable from zero). This result is consistent with the argument
that EDGAR introduces the crowd-in of uninformed investors, making firm managers unable to learn from the stock price about the
firm’s intrinsic value. Since the manager cannot tell whether the firm is mispriced, the manager may prefer not to make stock-paid
acquisitions but switch to acquisitions paid with cash, as shown in Column (3). Overall, the heterogeneity tests in Tables 8 and 9
further validate that the reductions in firm acquisitiveness arise from managers’ inability to learn from the stock price.
5.2. The mispricing channel
In this subsection, we examine an alternative mispricing channel. Ideally, stock mispricing tends to decline following EDGAR
implementation because increased disclosure reduces information asymmetry, leading to stock prices that better reflect a firm’s
fundamental values. If managers tend to exploit mispricing through stock-based acquisitions before EDGAR implementation, it would
not be a surprise if firms conduct fewer acquisitions once the EDGAR system is in place, making information asymmetry drop and stock
prices more efficient. The mispricing channel could also explain the results of heterogeneity tests in the previous section. Nevertheless,
we admit that it is difficult to fully disentangle the managerial learning channel from the mispricing channel.15
As our best attempt to see whether curtailed mispricing is the main driver of our empirical results, we decompose the market-to-
book ratio into the mispricing and fundamental components using the empirical methodology developed by Rhodes-Kropf et al.
15 We sincerely thank the anonymous referee for raising this valuable comment.
12

M. Gu et al.                                                                                                                                                                   J o  u  r n  a  l  o f  C   o r  p o  r a  t e   F i n  a  n  c e  76(2022)102276
Table 9
Likelihood of becoming acquirers: sensitivity to recent stock valuation.
Prob (Become Acquirer)
|                         | All      | Stock    | Cash     |
| ----------------------- | -------- | -------- | -------- |
|                         | (1)      | (2)      | (3)      |
| Recent Stock Valuation  | 0.038**  | 0.020**  | 0.000    |
|                         | (2.542)  | (2.516)  | (0.103)  |
Recent Stock Valuation×EDGAR  0.007  (cid:0) 0.019***  0.012**
((cid:0)
|                  | (0.340)           | 3.635)            | (2.011)  |
| ---------------- | ----------------- | ----------------- | -------- |
| EDGAR            | (cid:0) 0.016***  | (cid:0) 0.005***  | 0.000    |
|                  | ((cid:0) 2.582)   | ((cid:0) 3.496)   | (0.133)  |
| Controls         | YES               | YES               | YES      |
| Firm FE          | YES               | YES               | YES      |
| Year-Quarter FE  | YES               | YES               | YES      |
| Observations     | 33,365            | 33,365            | 33,365   |
Adj. R2
|     | 0.142  | 0.142  | 0.142  |
| --- | ------ | ------ | ------ |
This table presents the incremental effect of firms’ recent stock valuation on the acquisition likelihood. Prob(Become Acquirer) is an indicator
of one if the firm makes at least one acquisition in year-quarter t +1. EDGAR is an indicator that equals one if a firm has implemented the
EDGAR system and zero otherwise. We measure recent stock valuation as the firm’s previous three-month cumulative returns. Column (1)
examines the likelihood of making any type of acquisition. Columns (2) and (3) examine the likelihood of making acquisitions that are 100%
paid with stock and cash, respectively. The regression model follows a similar specification as in Table 2, and controls are the same. The
detailed variable definitions are available in Appendix A2. Standard errors are two-way clustered by firm and year-quarter, and the t-statistics
of coefficient estimates are displayed in parentheses. Coefficients marked with *, **, and *** are significant at 10%, 5%, and 1%, respectively.
(2005). The decomposition procedure generates three components: firm-level mispricing component, sector mispricing component,
and fundamental component. Accordingly, we construct three mispricing measures: firm-level mispricing, sector mispricing, and
overall mispricing (the sum of firm-level and sector mispricing components). Then we re-estimate Eq. (3) and employ these three
mispricing measures as the dependent variables in Table 10. Columns (1), (3), and (5) of Panel A report the estimates about the effect of
EDGAR on mispricing measures. Importantly, the regression coefficients of EDGAR are significantly positive in Column (1), which is
inconsistent with our conjecture that mispricing might decline around EDGAR’s implementation because increased disclosure reduces
information asymmetry. The regression coefficients of EDGAR are negative but insignificant in Columns (3) and (5), which cannot
support the mispricing channel either.
The heterogeneity tests in the previous section show that the decrease in firm acquisitiveness after the EDGAR adoption is
concentrated among growth firms, in which managerial learning is expected to be more important. We further investigate whether the
fundamental or mispricing component of market-to-book ratio plays a major role in the above results. Specifically, the sample firms are
assigned into two groups by the median based on their various components of market-to-book ratios in 1992. D_Fundamental is an
indicator that equals one if a firm’s fundamental component is above the median and zero otherwise. D_Firm_mispricing, D_Sector_-
mispricing, and D_Overall_mispricing are constructed in a similar way. We repeat the regression as specified in Eq. (1) by adding the
interaction term of EDGAR and the dummy variable. In Column (1) of Panel B, the coefficient on the interaction term, EDG-
AR×D_Fundamental, is significantly negative at the 5% level. In contrast, the interaction terms of EDGAR and the three mispricing
dummy variables in Columns (2) to (4) are insignificant. The results indicate that the decrease in firm acquisitiveness after the EDGAR
adoption is concentrated among the firms with high fundamental components but not those with high mispricing components.
5.3. Is the reduced acquisitiveness driven by mean-reversion?
An additional concern regarding the main result is that the adoption of EDGAR leading to a significant decrease in firm acquisi-
tiveness might be driven by mean-reversion. That is, if a firm happens to make many acquisitions in the period before it enters EDGAR,
this firm may decrease acquisitions by coincidence after EDGAR implementation. In this subsection, we argue that our main results are
less likely to be subject to the above mechanic issue. First, we follow Fuller et al. (2002) and define the “serial acquirer” as acquirers
that make at least five acquisitions in the three years before they are involved with EDGAR implementation. The main results hold
when we drop these serial acquirers from the sample and re-estimate the baseline regression. Second, in Appendix A1, Column (4)
reports the number of EDGAR firms, and Column (5) reports the total number of acquisitions initiated by the EDGAR filers. For each
group, when dividing the number in Column (5) by the number in Column (4), we obtain the average number of acquisitions per firm.
Among the ten groups, CF-01 and CF-02 have the highest average number of acquisitions per firm, indicating that CF-01 and CF-02
may include more serial acquirers. Then we exclude firms assigned to these first two groups from the sample and re-estimate the
baseline regression. The main results still hold, further mitigating our concern that the reversal of serial acquisitions drives our results.
Third, given that we have controlled the year-quarter fixed effects for each specification throughout the paper, it is quite uncommon
that a firm may make a series of acquisitions within one quarter. Therefore, the three considerations above can help us relieve the
mean-reversion concern and validate our argument that EDGAR implementation reduces firm acquisitiveness.
13

M. Gu et al.                                                                                                                                                                   J o  u  r n  a  l  o f  C   o r  p o  r a  t e   F i n  a  n  c e  76(2022)102276
Table 10
Mispricing channel.
Panel A Edgar Implementation and M/B Decomposition
Firm-level Mispricing  Sector Mispricing  Overall Mispricing
|        |     | (1)     | (2)     | (3)     | (4)     |     | (5)     | (6)     |
| ------ | --- | ------- | ------- | ------- | ------- | --- | ------- | ------- |
|        |     |         |         | (cid:0) | (cid:0) |     | (cid:0) | (cid:0) |
| EDGAR  |     | 0.069*  | 0.091*  | 0.547   | 0.496   |     | 0.478   | 0.405   |
(1.829)  (1.721)  ((cid:0) 1.260)  ((cid:0) 1.304)  ((cid:0) 1.097)  ((cid:0) 1.057)
EDGAR ×Growth1992   (cid:0) 0.062   (cid:0) 0.144   (cid:0) 0.206
|                  |     |      | ((cid:0) |      | ((cid:0) |     |      | ((cid:0) |
| ---------------- | --- | ---- | -------- | ---- | -------- | --- | ---- | -------- |
|                  |     |      | 1.140)   |      | 0.421)   |     |      | 0.601)   |
| Controls         |     | YES  | YES      | YES  | YES      |     | YES  | YES      |
| Firm FE          |     | YES  | YES      | YES  | YES      |     | YES  | YES      |
| Year-Quarter FE  |     | YES  | YES      | YES  | YES      |     | YES  | YES      |
Observations  34,178  34,178  34,178  34,178  34,178  34,178
| Adj. R2  |     | 0.137  | 0.137  | 0.114  | 0.114  |     | 0.115  | 0.115    |
| -------- | --- | ------ | ------ | ------ | ------ | --- | ------ | -------- |
Panel B Market-to-Book Decomposition and Acquisitiveness
Prob (Become Acquirer)
|     |     |     | (1)  | (2)  |     | (3)  |     | (4)  |
| --- | --- | --- | ---- | ---- | --- | ---- | --- | ---- |
EDGAR  (cid:0) 0.015***  (cid:0) 0.020***  (cid:0) 0.017***  (cid:0) 0.016*
((cid:0) 3.274)  ((cid:0) 3.702)  ((cid:0) 3.552)  ((cid:0) 1.935)
| EDGAR×D_Fundamental  |     |     | (cid:0) 0.011**      |     |     |     |     |     |
| -------------------- | --- | --- | -------------------- | --- | --- | --- | --- | --- |
((cid:0)
2.370)
| EDGAR ×D_Firm_mispricing   |     |     |     | 0.005      |     |     |     |     |
| -------------------------- | --- | --- | --- | ---------- | --- | --- | --- | --- |
(0.718)
| EDGAR ×D_Sector_mispricing    |     |     |     |     |     | (cid:0) |     |     |
| ----------------------------- | --- | --- | --- | --- | --- | ------- | --- | --- |
0.011
|                                |     |     |     |     |     | ((cid:0) 0.698)   |     |                    |
| ------------------------------ | --- | --- | --- | --- | --- | ----------------- | --- | ------------------ |
| EDGAR×D_Overall_mispricing     |     |     |     |     |     |                   |     | (cid:0) 0.006      |
((cid:0) 0.754)
| Controls         |     |     | YES     | YES     |     | YES     |     | YES     |
| ---------------- | --- | --- | ------- | ------- | --- | ------- | --- | ------- |
| Firm FE          |     |     | YES     | YES     |     | YES     |     | YES     |
| Year-Quarter FE  |     |     | YES     | YES     |     | YES     |     | YES     |
| Observations     |     |     | 34,178  | 34,178  |     | 34,178  |     | 34,178  |
| Adj. R2          |     |     | 0.147   | 0.147   |     | 0.147   |     | 0.147   |
This table presents the estimates of the effects of EDGAR implementation on the capability of the mispricing channel. Prob(Become Acquirer) is an
indicator of one if the firm makes at least one acquisition in year-quarter t +1. EDGAR is an indicator that equals one if a firm has implemented the
EDGAR system and zero otherwise. The market-to-book ratio is decomposed using the empirical methodology developed by Rhodes-Kropf et al.
(2005). Panel A reports the effects of EDGAR on various mispricing components of market-to-book ratio, including firm-level mispricing, sector
mispricing, and overall mispricing (the sum of firm-level and sector mispricing). Growth1992 is an indicator of one if a firm’s market-to-book ratio in
1992 is above the median and zero otherwise. Panel B presents the estimates about the heterogeneity between various components of market-to-book
ratio on the effects of the EDGAR implementation on the likelihood of firms’ making acquisitions. The sample firms are assigned into two groups by
the median based on their various components of market-to-book ratios in 1992. D_fundamental is an indicator that equals one if a firm’s fundamental
component is above the median and zero otherwise. D_Firm_mispricing, D_Sector_mispricing, and D_Overall_mispricing are constructed in a similar way.
Standard errors are two-way clustered by firm and year-quarter, and the t-statistics of coefficient estimates are displayed in parentheses. Coefficients
marked with *, **, and *** are significant at 10%, 5%, and 1%, respectively.
Acquirers’ cumulative abnormal returns around deal announcements
5.4.
One alternative explanation is that mergers and acquisitions may be driven by managers’ self-serving motives. The acquirer’s
management may want to “empire build” and expropriate the outside investors (Jensen and Ruback, 1983; Andrade et al., 2001; Chen
et al., 2015). RegTech development can enhance external monitoring by reducing the costs of information processing and encouraging
the timely release of information, which can improve managers’ incentives to invest and divest efficiently (Roosenboom et al., 2014;
Zhu, 2019). Accordingly, firm acquisitiveness may decrease as managers curtail inefficient acquisitions. Indeed, if EDGAR imple-
mentation facilitates external monitoring, acquirers may filter out unprofitable merger deals and only undertake those that can
generate better outcomes. In this case, we expect a negative relationship between EDGAR implementation and the acquisition like-
lihood. However, it is worth noting that the monitoring effect of EDGAR implementation on acquirers’ firm value could be positive.
Table 11 presents the estimates about the effect of the EDGAR implementation on the announcement returns of firms that make
acquisitions. We run the regression based on the following equation:
| AcquirerCAR[(cid:0) | 1,+1]=β | +β  | +γCONTROL   | +τ +μ +ε    |     |     |     |       |
| ------------------- | ------- | --- | ----------- | ----------- | --- | --- | --- | ----- |
|                     |         | 0   | 1 EDGAR i,t | i,t t k i,t |     |     |     | (4)   |
where Acquirer CAR [(cid:0) 1, +1] indicates the 3-day announcement returns of acquiring firms, and the market model is used to calculate
the cumulative abnormal returns. Control variables are similar to those in Eq. (1). Besides, we include an additional variable Public
Target, which is an indicator that equals one if the target of acquisition is publicly listed. The regression specifications include industry
14

M. Gu et al.                                                                                                                                                                   J o  u  r n  a  l  o f  C   o r  p o  r a  t e   F i n  a  n  c e  76(2022)102276
Table 11
EDGAR implementation and acquirers’ announcement returns.
Acquirer CAR [(cid:0) 1, +1]
|        | (1)              | (2)     |
| ------ | ---------------- | ------- |
| EDGAR  | (cid:0) 0.011**  | 0.000   |
((cid:0)
|                     | 2.304)  | (0.087)             |
| ------------------- | ------- | ------------------- |
| EDGAR ×Growth1992   |         | (cid:0) 0.011***    |
((cid:0) 3.319)
| Growth1992   |     | 0.001    |
| ------------ | --- | -------- |
(0.238)
| Public Target  | (cid:0) 0.013**  | (cid:0) 0.013***   |
| -------------- | ---------------- | ------------------ |
|                | ((cid:0) 4.415)  | ((cid:0) 5.132)    |
(cid:0)
| Firm Size         | 0.000            | 0.003              |
| ----------------- | ---------------- | ------------------ |
|                   | ((cid:0) 0.155)  | (1.151)            |
| Tobin’s Q         | (cid:0) 0.004    | (cid:0) 0.006*     |
|                   | ((cid:0)         | ((cid:0)           |
|                   | 1.732)           | 1.851)             |
| ROA               | 0.003            | (cid:0) 0.006      |
|                   | (0.183)          | ((cid:0) 0.830)    |
| Cash Flow         | 0.003            | 0.001              |
|                   | (0.111)          | (0.056)            |
| Sales Growth      | 0.005            | 0.003              |
|                   | (0.672)          | (0.870)            |
| Book Leverage     | 0.004            | 0.003              |
|                   | (0.324)          | (0.247)            |
| Ln(PP&E)          | (cid:0) 0.002    | (cid:0) 0.002      |
|                   | ((cid:0) 0.601)  | ((cid:0) 1.678)    |
|                   | (cid:0)          | (cid:0)            |
| Ln(Employees)     | 0.001            | 0.003              |
|                   | ((cid:0) 0.502)  | ((cid:0) 1.284)    |
| Cash Holdings     | (cid:0) 0.030    | (cid:0) 0.027      |
|                   | ((cid:0)         | ((cid:0)           |
|                   | 1.063)           | 1.258)             |
| Stock Repurchase  | 0.013            | 0.012              |
|                   | (0.139)          | (0.261)            |
| Dividend          | (cid:0) 0.011*   | (cid:0) 0.009***   |
|                   | ((cid:0)         | ((cid:0)           |
|                   | 2.467)           | 3.446)             |
| Industry FE       | YES              | YES                |
| Year-Quarter FE   | YES              | YES                |
| Observations      | 3348             | 3348               |
| Adj. R2           | 0.231            | 0.232              |
This table presents the estimates about the effect of the EDGAR implementation on the
announcement returns of firms that make acquisitions (the acquiring firms). Acquirer CAR [(cid:0) 1,
+1] indicates the 3-day announcement returns of acquiring firms. The market model is used to
calculate the cumulative abnormal returns. Column (1) includes the overall effect of EDGAR
implementation on acquirers’ 3-day announcement returns. In Column (2), the sample firms are
assigned into two groups by the median based on their market-to-book ratios in 1992. Growth1992
is an indicator of one if a firm’s market-to-book ratio is above the median and zero otherwise. The
detailed variable definitions are available in Appendix A2. Standard errors are clustered at the
firm level. The t-statistics of coefficients are shown in parentheses. Coefficients marked with *, **,
and *** are significant at 10%, 5%, and 1%, respectively.
fixed effects and year-quarter fixed effects. We cluster the standard errors at the firm level.
Column (1) shows that, for the full sample, the acquirers’ 3-day cumulative abnormal returns (CARs) centered on the deal
announcement day become lower after the implementation of EDGAR. Column (2) shows that the decrease in the acquirers’ 3-day
cumulative abnormal returns around the deal announcement day is even more pronounced for growth firms. The regression coeffi-
cient of EDGAR×Growth1992 is (cid:0) 0.010 (t-statistic =(cid:0) 2.880), significant at the 1% level. The regression coefficient of Public Target is
significantly negative, consistent with Fuller et al. (2002) and Jiang et al. (2019) that acquirers’ announcement returns are lower when
the target is a public firm.16
In summary, Table 11 suggests that EDGAR implementation reduces firm acquisitiveness and makes managers less likely to select
the most valuable targets. Consequently, the post-EDGAR acquisitions may be value-destroying for the acquirers’ shareholders. The
lower announcement returns rule out the possibility of the enhanced external monitoring hypothesis. Mitchell et al. (2004) argue that
the excess demand of uninformed investors would incur downward price pressure on the acquirers’ stock price. Our results provide
information crowd-out as an alternative perspective that exacerbates the acquiring firms’ negative announcement returns.
16 The estimates hold robust when we alternatively control for industry-year fixed effects and firm fixed effects in the regression analysis.
15

M. Gu et al.                                                                                                                                                                   J o  u  r n  a  l  o f  C   o r  p o  r a  t e   F i n  a  n  c e  76(2022)102276
6. Conclusion
Exploiting the staggered implementation of the EDGAR system, a pioneer in RegTech, from 1993 to 1996 as quasi-exogenous
shocks, we find evidence that RegTech developments reduce firm acquisitiveness. This effect is more pronounced for growth firms
than for value firms. In addition, EDGAR implementation discourages stock-based acquisitions and results in lower announcement
returns, especially for growth firms. We argue that becoming an EDGAR filer improves a firm’s price efficiency, but it may introduce
uninformed investors while crowding out managerial learning.
Our paper is the first to establish a direct link between RegTech development and M&As. In particular, by exploring the empirical
advantages of M&As, we can provide detailed evidence that EDGAR implementation discourages managerial learning through
dampening revelatory price efficiency, yielding inefficient managerial decisions. These findings reveal possibly unintended conse-
quences of RegTech development, which may also have important implications for policy makers.
Data availability
Data will be made available on request.
Acknowledgements
We thank Zhiyao Chen, Vivian Fang, Itay Goldstein, Jiekun Huang, Yiming Qian, Yuan Ren, Terry Walter, Chi Zhang, Yinggang
Zhou, and participants in 2022 Asian Finance Association Annual Meeting and seminars in Nankai University, Tianjin University,
University of Massachusetts Lowell, University of Wollongong, and Xiamen University for their valuable comments. We especially
thank the anonymous referee for insightful comments that help us significantly improve the paper. Ming Gu acknowledges financial
support from the National Natural Science Foundation of China (72273115) and the Humanities and Social Science Youth Foundation
of Ministry of Education of China (21YJC790038). Dongxu Li acknowledges financial support from the National Natural Science
Foundation of China (72102202) and Central Universities Research Fund (2072021122). Xiaoran Ni acknowledges financial support
from the National Natural Science Foundation of China (72272126; 71802170), the Fundamental Scientific Center for Econometric
Modeling and Economic Policy Studies, National Science Foundation of China (71988101), and the Key Laboratory of Econometrics
(Xiamen University), Ministry of Education. All errors are our responsibility.
Appendix 1. Sample distribution for each phase of the EDGAR implementation
This table describes the sample distribution of the full sample that implemented EDGAR. To be included in our sample, the EDGAR
filer must complete at least one acquisition during the sample period, from 1990Q2 to 1999Q2. Column (3) reports the number of firms
that adopted EDGAR in each phase-in schedule (SEC Release No.33–6977 and No. 33–7122). Column (4) reports the number of EDGAR
firms that make at least one acquisition during the sample period. The # of acquisitions in Column (5) indicates the total number of
acquisitions initiated by the EDGAR filers in Column (4) during the sample period.
Group  Implementation Date  # of EDGAR Firms  # of EDGAR Acquirers  # of Acquisitions
| CF-01                              | April 26, 1993    | 139  | 49   | 227   |
| ---------------------------------- | ----------------- | ---- | ---- | ----- |
| CF-02                              | July 19, 1993     | 512  | 207  | 1013  |
| CF-03                              | October 4, 1993   | 460  | 210  | 788   |
| CF-04                              | December 6, 1993  | 598  | 284  | 1012  |
| CF-05                              | January 30, 1995  | 791  | 342  | 962   |
| CF-06                              | March 6, 1995     | 649  | 243  | 592   |
| CF-07                              | May 1, 1995       | 691  | 138  | 213   |
| CF-08                              | August 7, 1995    | 502  | 73   | 114   |
| CF-09                              | November 6, 1995  | 184  | 27   | 73    |
| CF-10                              | May 6, 1996       | 719  | 214  | 681   |
| Appendix 2. Variable definitions   |                   |      |      |       |
| Variable Names                     | Definition        |      |      |       |
Prob(Become  An indicator equals one if a firm makes at least one acquisition announcement in a given year-quarter, and zero otherwise.
Acquirer)
EDGAR  An indicator variable equals one if a firm has implemented the EDGAR system, and zero otherwise.
Acquirer CAR  The 3-day cumulative abnormal returns of the acquiring firm. t =0 means the announcement date of acquisition. Abnormal returns are
[(cid:0) 1,+1]  calculated from the market model estimated from day (cid:0) 250 to day (cid:0) 21 with at least 30 days of returns available.
| Firm Size  | The natural log of total assets (AT).  |     |     |     |
| ---------- | -------------------------------------- | --- | --- | --- |
(continued on next page)
16

M. Gu et al.                                                                                                                                                                   J o  u  r n  a  l  o f  C   o r  p o  r a  t e   F i n  a  n  c e  76(2022)102276
(continued)
Variable Names  Definition
Tobin’s Q  The market value of assets (AT+CSHO*PRCC_F-CEQ-TXDB) divided by total assets.
ROA  Return on assets, the ratio of net income (NI) to total assets (AT).
Cash Flow  The sum of cash flows from operating activities (OANCF), investment activities (IVNCF), and financing activities (FINCF), divided by a
firm’s total assets.
Sales Growth  The annual growth rate of total sales (SALE).
Book Leverage  Total liabilities (DLC +DLTT) divided by total assets.
Ln(PP&E)  The natural log of net property, plant, and equipment (PPENT).
Ln(Employee)  The natural log of the number of employees (EMP).
Cash Holdings  The sum of cash reserves and cash equivalent (CHE), divided by one-year lagged total assets (AT).
Stock Repurchase  The ratio of purchase of common and preferred stock (PRSTKC) over one year lagged total assets.
Dividend  An indicator variable equals one if a firm pays positive cash dividends (DVC +DVP), and zero otherwise.
Institutional  Percentage of equity shares held by institutional investors at the quarter end. The data is from 13-F Thomson Reuters.
Ownership
PIN  The quarterly average of the conditional probability of private information arrivals estimated in the Generalized PIN model.
Growth1992  An indicator equals one if a firm’s market-to-book ratio in 1992 is above the sample median and zero otherwise.
Firm’s previous three-month cumulative returns
Recent Stock
Valuation
Public Target  An indicator that equals one if the target of acquisition is publicly listed.
Treat  We utilize the stack-cohort approach to construct treated and control groups. Our matching procedure follows Gao and Huang (2020). The
treated group includes firms that “switch” from non-EDGAR to EDGAR filers in a given month m, while the control group includes firms
that “retain” the filing status, either as an EDGAR firm or a non-EDGAR firm from month m-18 to m +18.
Post  An indicator that equals one in the years after EDGAR implementation to a particular cohort, and zero otherwise.
Appendix 3. Statistics of propensity score matching
This table presents statistics of propensity score matching. Panel A presents parameter estimates from the logistic model used to
estimate propensity scores for firms in the treatment and control groups. Panel B presents the sample average of firm characteristics of
the treated group, the control group, the mean difference in firm characteristics between two groups, and the associated p-value of
mean-difference test, respectively. The detailed variable definitions are available in Appendix A2. Robust standard errors are clustered
at the industry level, and the t-statistics of coefficient estimates are displayed in parentheses. Coefficients marked with *, **, and ***
are significant at 10%, 5%, and 1%, respectively.
Panel A: Pre-match and post-match diagnostic regressions
|            | Pre-match        | Post-match       |
| ---------- | ---------------- | ---------------- |
|            | (1)              | (2)              |
| Firm Size  | 0.002***         | 0.013            |
|            | (3.409)          | (0.420)          |
| Tobin’s Q  | (cid:0) 0.000    | (cid:0) 0.001    |
|            | ((cid:0) 1.475)  | ((cid:0) 0.602)  |
|            | (cid:0)          | (cid:0)          |
| ROA        | 0.003            | 0.038            |
|            | ((cid:0) 1.359)  | ((cid:0) 0.776)  |
| Cash Flow  | 0.003            | (cid:0) 0.011    |
((cid:0)
|                    | (0.743)           | 0.269)           |
| ------------------ | ----------------- | ---------------- |
| Sales Growth       | 0.001**           | (cid:0) 0.003    |
|                    | (2.230)           | ((cid:0) 0.248)  |
| Book Leverage      | (cid:0) 0.001     | (cid:0) 0.031    |
|                    | ((cid:0)          | ((cid:0)         |
|                    | 0.470)            | 1.229)           |
| Ln(PP&E)           | (cid:0) 0.001*    | (cid:0) 0.003    |
|                    | ((cid:0) 1.792)   | ((cid:0) 0.460)  |
|                    | (cid:0)           | (cid:0)          |
| Ln(# of Employee)  | 0.001             | 0.006            |
|                    | ((cid:0) 1.479)   | ((cid:0) 0.490)  |
| Cash Holdings      | (cid:0) 0.001     | (cid:0) 0.038    |
|                    | ((cid:0) 0.238)   | ((cid:0) 1.314)  |
|                    | (cid:0)           | (cid:0)          |
| Stock Repurchase   | 0.002             | 0.130            |
|                    | ((cid:0) 0.143)   | ((cid:0) 0.674)  |
| Dividend           | (cid:0) 0.006***  | 0.008            |
((cid:0)
|               | 5.474)  | (0.336)  |
| ------------- | ------- | -------- |
| Cohort FE     | YES     | YES      |
| Industry FE   | YES     | YES      |
| Observations  | 48,605  | 10,323   |
Pseudo R2
0.871
(continued on next page)
17

M. Gu et al.                                                                                                                                                                   J o  u  r n  a  l  o f  C   o r  p o  r a  t e   F i n  a  n  c e  76(2022)102276
(continued)
Panel A: Pre-match and post-match diagnostic regressions
|     | Pre-match  | Post-match   |     |
| --- | ---------- | ------------ | --- |
|     | (1)        | (2)          |     |
0.090
Panel B: Post-match differences
|            | Treated  Control  | Differences  | P-value  |
| ---------- | ----------------- | ------------ | -------- |
| Firm Size  | 18.785  18.665    | 0.120        | 0.410    |
Tobin’s Q
|                     | 2.674  2.294          | 0.381          | 0.242   |
| ------------------- | --------------------- | -------------- | ------- |
| ROA                 | (cid:0) 0.004  0.003  | (cid:0) 0.007  | 0.631   |
| Cash Flow           | 0.005  0.005          | 0.001          | 0.946   |
| Sales Growth        | 0.214  0.148          | 0.065          | 0.235   |
| Book Leverage       | 0.667  0.620          | 0.047          | 0.886   |
| Ln (PP&E)           | 16.844  16.908        | (cid:0) 0.064  | 0.800   |
| Ln (# of Employee)  | 13.472  13.387        | 0.085          | 0.676   |
| Cash Holdings       | 0.137  0.132          | 0.005          | 0.702   |
| Stock Repurchase    | 0.008  0.006          | 0.002          | 0.516   |
| Dividend            | 0.458  0.489          | (cid:0) 0.031  | 0.404   |
References
Almeida, H., Campello, M., Hackbarth, D., 2011. Liquidity mergers. J. Financ. Econ. 102, 526–558.
Andrade, G., Mitchell, M., Stafford, E., 2001. New evidence and perspectives on mergers. J. Econ. Perspect. 15, 103–120.
Angrist, J.D., Pischke, J.-S., 2009. Mostly Harmless Econometrics. Princeton University Press, Princeton, NJ.
Arner, D.W., Barberis, J., Buckey, R.P., 2016. FinTech, RegTech, and the reconceptualization of financial regulation. Northwest. J. Int. Law Bus. 37, 371.
Baker, A.C., Larcker, D.F., Wang, C.C., 2022. How much should we trust staggered difference-in-differences estimates? J. Financ. Econ. 144, 370–395.
Bakke, T.E., Whited, T.M., 2010. Which firms follow the market? An analysis of corporate investment decisions. Rev. Financ. Stud. 23, 1941–1980.
Barrios, J.M., 2021. Staggeringly Problematic: A Primer on Staggered DiD for Accounting Researchers. Working Paper.
Bena, J., Li, K., 2014. Corporate innovations and mergers and acquisitions. J. Financ. 69, 1923–1960.
Ben-David, I., Drake, M.S., Roulstone, D.T., 2015. Acquirer valuation and acquisition decisions: identifying mispricing using short interest. J. Financ. Quant. Anal. 50,
1–32.
Bennett, B., Stulz, R., Wang, Z., 2020. Does the stock market make firms more productive? J. Financ. Econ. 136, 281–306.
Benveniste, L.M., Spindt, P.A., 1989. How investment bankers determine the offer price and allocation of new issues. J. Financ. Econ. 24, 343–361.
Bertrand, M., Mullainathan, S., 2003. Enjoying the quiet life? Corporate governance and managerial preferences. J. Polit. Econ. 111, 1043–1075.
Bird, A., Karolyi, S.A., Ruchti, T.G., Truong, P., 2021. More is less: publicizing information and market feedback. Rev. Fin. 25, 745–775.
Bonaime, A., Gulen, H., Ion, M., 2018. Does policy uncertainty affect mergers and acquisitions? J. Financ. Econ. 129, 531–558.
Bond, P., Edmans, A., Goldstein, I., 2012. The real effects of financial markets. Ann. Rev. Fin. Econ. 4, 339–360.
Chen, Q., Goldstein, I., Jiang, W., 2007. Price informativeness and investment sensitivity to stock price. Rev. Financ. Stud. 20, 619–650.
Chen, T., Harford, J., Lin, C., 2015. Do analysts matter for governance? Evidence from natural experiments. J. Financ. Econ. 115, 383–410.
Diamond, D.W., 1985. Optimal release of information by firms. J. Financ. 40, 1071–1094.
Diamond, D.W., Verrecchia, R.E., 1991. Disclosure, liquidity, and the cost of capital. J. Financ. 46, 1325–1359.
Dong, M., Hirshleifer, D., Richardson, S., Teoh, S.H., 2006. Does investor misvaluation drive the takeover market? J. Financ. 61, 725–762.
Dow, J., Gorton, G., 1997. Stock market efficiency and economic efficiency: is there a connection? J. Financ. 52, 1087–1129.
Drake, M.S., Roulstone, D.T., Thornock, J.R., 2015. The determinants and consequences of information acquisition via EDGAR. Contemp. Account. Res. 32,
1128–1161.
Duarte, J., Hu, E., Young, L., 2020. A comparison of some structural models of private information arrival. J. Financ. Econ. 135, 795–815.
Duchin, Ran, Schmidt, Breno, 2013. Riding the merger wave: uncertainty, reduced monitoring, and bad acquisitions. J. Financ. Econ. 107, 69–88.
Dugast, J., Foucault, T., 2022. Equilibrium Data Mining and Data Abundance. Working Paper.
Eckbo, B.E., 2014. Corporate takeovers and economic efficiency. Ann. Rev. Fin. Econ. 6, 51–74.
Edmans, A., Goldstein, I., Jiang, W., 2012. The real effects of financial markets: the impact of prices on takeovers. J. Financ. 67, 933–971.
Edmans, A., Jayaraman, S., Schneemeier, J., 2017. The source of information in prices and investment-price sensitivity. J. Financ. Econ. 126, 74–96.
Erel, I., Jang, Y., Minton, B.A., Weisbach, M.S., 2021. Corporate liquidity, acquisitions, and macroeconomic conditions. J. Financ. Quant. Anal. 56, 443–474.
Ferris, S.P., Jayaraman, N., Sabherwal, S., 2013. CEO overconfidence and international merger and acquisition activity. J. Financ. Quant. Anal. 48, 137–164.
Fuller, Kathleen, Netter, Jeffry, Stegemoller, Mike, 2002. What do returns to acquiring firms tell us? Evidence from firms that make many acquisitions. J. Financ. 57,
1763–1793.
Gao, M., Huang, J., 2020. Informing the market: the effect of modern information technologies on information production. Rev. Financ. Stud. 33, 1367–1411.
Garfinkel, J.A., Hankins, K.W., 2011. The role of risk management in mergers and merger waves. J. Financ. Econ. 101, 515–532.
Goel, A.M., Thakor, A.V., 2010. Do envious CEOs cause merger waves? Rev. Financ. Stud. 23, 487–517.
Goldstein, I., Yang, L., 2015. Information diversity and complementarities in trading and information acquisition. J. Financ. 70, 1723–1765.
Goldstein, I., Jiang, W., Karolyi, G.A., 2019. To FinTech and beyond. Rev. Financ. Stud. 32, 1647–1661.
Goldstein, I., Yang, S., Zuo, L., 2022. The Real Effects of Modern Information Technologies: Evidence from the EDGAR Implementation (NBER Working Paper).
Goodman-Bacon, A., 2021. Difference-in-differences with variation in treatment timing. J. Econ. 225, 254–277.
Gormley, T.A., Matsa, D.A., 2011. Growing out of trouble? Corporate responses to liability risk. Rev. Financ. Stud. 24, 2781–2821.
Gormley, T.A., Matsa, D.A., 2016. Playing it safe? Managerial preferences, risk, and agency conflicts. J. Financ. Econ. 122, 431–455.
Harford, J., 1999. Corporate cash reserves and acquisitions. J. Financ. 54, 1969–1997.
Harford, J., 2005. What drives merger waves? J. Financ. Econ. 77, 529–560.
Hoberg, G., Phillips, G., 2010. Product market synergies and competition in mergers and acquisitions: a text-based analysis. Rev. Financ. Stud. 23, 3773–3811.
Huang, Q., Jiang, F., Lie, E., Yang, K., 2014. The role of investment banker directors in M&a. J. Financ. Econ. 112, 269–286.
Jayaraman, S., Wu, J.S., 2019. Is silence golden? Real effects of mandatory disclosure. Rev. Financ. Stud. 32, 2225–2259.
18

M. Gu et al. J o u r n a l o f C o r p o r a t e F i n a n c e 76(2022)102276
Jensen, M.C., Ruback, R.S., 1983. The market for corporate control: the scientific evidence. J. Financ. Econ. 11, 5–50.
Jenter, D., Lewellen, K., 2015. CEO preferences and acquisitions. J. Financ. 70, 2813–2852.
Jiang, F., Qian, Y., Yonker, S., 2019. Hometown biased acquisitions. J. Financ. Quant. Anal. 54, 2017–2051.
John, K., Knyazeva, A., Knyazeva, D., 2015. Employee rights and acquisitions. J. Financ. Econ. 118, 49–69.
Lai, S., Lin, C., Ma, X., 2020. RegTech adoption and the cost of capital. In: Working Paper.
Lee, C.M., 2001. Market efficiency and accounting research: a discussion of ‘capital market research in accounting’ by SP Kothari. J. Account. Econ. 31, 233–253.
Li, F.W., Sun, C., 2022. Information acquisition and expected returns: evidence from EDGAR search traffic. J. Econ. Dyn. Control. 104384.
Li, K., Wang, J., 2021. Inter-firm inventor collaboration and path-breaking innovation: evidence from inventor teams post-merger. J. Financ. Quant. Anal. 1–74.
Forthcoming.
Liu, Y., 2019. Information Acquisition Costs and Misreporting: Evidence from the Implementation of EDGAR. Working Paper.
Luo, Y., 2005. Do insiders learn from outsiders? Evidence from mergers and acquisitions. J. Financ. 60, 1951–1982.
Maksimovic, V., Phillips, G., 2001. The market for corporate assets: who engages in mergers and asset sales and are there efficiency gains? J. Financ. 56, 2019–2065.
Masulis, R., Wang, C., Xie, F., 2007. Corporate governance and acquirer returns. J. Financ. 62, 1851–1889.
Mitchell, M., Pulvino, T., Stafford, E., 2004. Price pressure around mergers. J. Financ. 59, 31–63.
Moeller, S., Schlingemann, F., Stulz, R., 2004. Firm size and the gains from acquisitions. J. Financ. Econ. 73, 201–228.
Nguyen, N.H., Phan, H.V., 2017. Policy uncertainty and mergers and acquisitions. J. Financ. Quant. Anal. 52, 613–644.
Ni, X., Wang, Y., Yin, D., 2021. Does modern information technology attenuate managerial information hoarding? Evidence from the EDGAR implementation. J. Corp.
Finan. 71, 102100.
Nicholls, R., 2021. Regtech as an antitrust enforcement tool. J. Antitrust Enforc. 9, 135–151.
Panousi, V., Papanikolaou, D., 2012. Investment, idiosyncratic risk, and ownership. J. Financ. 67, 1113–1148.
Rhodes-Kropf, M., Viswanathan, S., 2004. Market valuation and merger waves. J. Financ. 59, 2685–2718.
Rhodes-Kropf, M., Robinson, D.T., Viswanathan, S., 2005. Valuation waves and merger activity: the empirical evidence. J. Financ. Econ. 77, 561–603.
Rock, K., 1986. Why new issues are underpriced. J. Financ. Econ. 15, 187–212.
Roosenboom, P., Schlingemann, F.P., Vasconcelos, M., 2014. Does stock liquidity affect incentives to monitor? Evidence from corporate takeovers. Rev. Financ. Stud.
27, 2392–2433.
Samuels, D., Taylor, D.J., Verrecchia, R.E., 2021. The economics of misreporting and the role of public scrutiny. J. Account. Econ. 71, 101340.
Shleifer, A., Vishny, R.W., 2003. Stock market driven acquisitions. J. Financ. Econ. 70, 295–311.
Verrecchia, R.E., 1982. The use of mathematical models in financial reporting. J. Account. Res. 20 (Supplement), 1–42.
Yim, S., 2013. The acquisitiveness of youth: CEO age and acquisition behavior. J. Financ. Econ. 108, 250–273.
Zhu, C., 2019. Big data as a governance mechanism. Rev. Financ. Stud. 32, 2021–2061.
19