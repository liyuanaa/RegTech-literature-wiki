Journal of Financial Economics 138 (2020) 118–137
Contents lists available at ScienceDirect
Journal of Financial Economics
journal homepage: www.elsevier.com/locate/jfec
✩
IQ from IP: Simplifying search in portfolio choice
Huaizhi Chen a, Lauren Cohen b , ∗, Umit Gurun c, Dong Lou d, Christopher Malloy b
a University of Notre Dame, United States
b Harvard Business School and NBER, United States
c University of Texas at Dallas, United States
d London School of Economics and CEPR, United Kingdom
a r t i c l e i n f o a b s t r a c t
Article history: Using a novel database that tracks web traffic on the Security Exchange Commission’s
Received 18 June 2018 EDGAR server between 2004 and 2015, we show that institutional investors gather in-
Revised 19 April 2019 formation on a very particular subset of firms and insiders, and their surveillance is very
Accepted 22 May 2019
persistent over time. This tracking behavior has powerful implications for their portfolio
Available online 13 May 2020
choice and its information content. An institution that downloaded an insider trading fil-
JEL classification:
ing by a given firm last quarter increases its likelihood of downloading an insider trading
G11 filing on the same firm by more than 41.3 percentage points this quarter. Moreover, the
G14 average tracked stock that an institution buys generates annualized alphas of over 12% rel-
G23 ative to the purchase of an average non tracked stock. We find that institutional managers
tend to track top executives and to share educational and locational commonalities with
Keywords:
the specific insiders they choose to follow. Collectively, our results suggest that the in-
Tracked trades
Return predictability
formation in tracked trades is important for fundamental firm value and is only revealed
Institutional trading
following the information-rich dual trading by insiders and linked institutions.
Insider trading ©2020 Elsevier B.V. All rights reserved.
1. Introduction
✩ We would like to thank Anup Agrawal, Kenneth Ahern, Gurdip Bakshi,
There is a fundamental search problem inherent in
Gennaro Bernile, Bhagwan Chowdry, Eugene Fama, Fangjian Fu, William
Goetzmann, Zhiguo He, Petri Jylha, Tobias Moskowitz, Jun Pan, Christo
portfolio choice. Moreover, in light of the decreasing cost
Pirinsky, Andrew Weinstock, Russell Wermers, and seminar participants of creating, processing, and transmitting information, the
at the Chicago Booth School of Business, Chinese University of Hong Kong, proliferation of information signals has increased greatly in
King’s College London, Renmin University, Shanghai Advanced Institute for both quantity and dimensionality in recent decades. These
Finance, University of International Business and Economics, University of
Massachusetts at Amherst, Singapore Management University, University
forces create a classic signal-noise problem, in which an
of Southern California, Oppenheimer Funds, PanAgora Asset Management, agent must search ever larger matrices to decipher and to
Arrowstreet Capital, the 2017 University of Miami Behavioral Finance Con- create profitable signals. In a Grossman-Stiglitz world, an
ference, the 2018 American Finance Association Meetings in Philadelphia, agent will be happy to collect information up to their pri-
the 2018 UCLA Anderson Finance Conference, the 2018 QuantCon Con-
vate marginal value of expected return from that activity.
ference in New York City, the 6th Luxembourg Asset Management Sum-
mit, and the 2018 Taiwan Finance Association Meetings in Taipei. We are
However, with hundreds of thousands of information sig-
grateful for funding from the National Science Foundation and the Paul nals being produced in any given day, how does an in-
Woolley Center at the London School of Economics. vestor reduce the dimensionality of the investment prob-
∗ Corresponding author. lem sufficiently to know even which subset (or class) of
E-mail addresses: hchen11@nd.edu (H. Chen), lcohen@hbs.edu (L.
Cohen), umit.gurun@utdallas.edu (U. Gurun), d.lou@lse.ac.uk (D. Lou),
cmalloy@hbs.edu (C. Malloy).
https://doi.org/10.1016/j.jfineco.2020.04.014
0304-405X/©2020ElsevierB.V.Allrightsreserved.

H. Chen, L. Cohen and U. Gurun et al. / Journal of Financial Economics 138 (2020) 118–137 119
signals have the potential to be informative and provide ative advantage in interpreting this signal relative to other
this return in expectation? institutions.
Exactly how investors approach this foundational prob- However, contrast this with an insider trade within the
lem has remained largely a black box to researchers. We same firm. The trade itself is public information, a sell, for
view our paper as an important step in the direction of of- instance. However, following the publicly disclosed sell, an
fering a novel window into — as well as providing micro- institutional fund manager who owns the stock, and hence
level foundations with regard to —exactly what large port- has a connection to that firm could feasibly contact some-
folio managers do in the search process. We explore how it one at the firm, and inquire whether the sell was for per-
is conducted and what impact this has on their observable sonal liquidity reasons (for instance, to purchase a vaca-
portfolio choices. tion home.) Once determining that the sell was related to
In particular, using rich, proprietary data provided by personal liquidity needs — information that the insider is
the Securities and Exchange Commission (SEC) on every perfectly legally free to tell her connection (i.e., it is not
document downloaded from their online site — including considered material non-public information to speak about
the exact timing and IP address of the agent download- vacation home purchases) — the fund manager can more
ing — we provide new evidence on the search process in accurately interpret this public signal of the tracked stock
delegated portfolio management. In particular, we show and trade accordingly. Importantly, this is an advantage of
that fund managers follow, and download, information on a connected manager —in that her competitor funds with-
a very particular subset of firms and this set of firms stays out a connection to the given insider may have a more
highly constant over time. Further, their trades on these costly process in gathering the same private information.
“tracked” firms (i.e., firms where the fund manager down- To better understand our approach, consider the follow-
loads a key filing) are significantly more informative for ing example firm and investment manager tracking and
future operations and future firm performance, relative to trading. AOK Inc. is a large publicly traded firm on the
their other trades. NYSE, which in 2018 operated in all 50 states, with over
The key innovation in our paper is that we can explic- 10 0 0 stores throughout North America and Asia, shipping
itly link the monitoring behavior of individual institutional to over 80 countries worldwide. The firm was widely held
investors (through their download behavior on the SEC’s in large positions by a number of institutional investors.
website—which we can map to the IP addresses of insti- Moreover, the firm had a number of insiders. Two of these
tutional investment firms) to specific events on the stocks insiders, Mr. Sampson and Dr. Jenkins (both independent
in their own portfolios. No prior study has been able to board members), were actively trading over their times at
examine search behavior at the level of a specific institu- AOK Inc.
tional investor. In particular, we focus on how institutional In 2013, Mr. Sampson — who lived close to the firm’s
fund managers track the trades of corporate insiders in the headquarters — made an unusually large dump of AOK
stocks they own. Inc. stock. This trade was reported to the SEC, with the
We examine this laboratory for a number of reasons. trade showing up on the SEC’s site on July 30, 2013. The
First, compensation and hiring versus firing decisions of next day (July 31), mutual fund manager Mr. Thompkins
fund managers — in addition to external human capital — manager of a large active equity fund located close to
valuation such as possible hedge fund transitions —are of- Mr. Sampson — checked Mr. Sampson’s trade, download-
ten determined by managers’ performance relative to their ing the file from the SEC’s site. This was usual behavior for
peers. In fact, many of the industries’ highest profile rank- Mr. Thompkins, who had made a habit of keeping particu-
ings (e.g., Morningstar, Kiplinger, Barron’s, etc.) are relative larly close tabs on the trades of Mr. Sampson. Mr. Thomp-
rankings amongst fund managers competing within a man- kins followed this tracking the very next day (August 1)
date. Given this tournament setup, a natural argument in with an unusually large sale of his position in AOK that he
a fund manager’s maximization function would be to find held in his fund for three years. This turned out to be a
a signal (or set of signals) on which they have a compar- very savvy move. Following Mr. Sampson’s insider sale —
ative advantage relative to other managers. This begins to echoed by Mr. Thompkins dumping — AOK plummeted in
put some structure on the information acquisition problem the following months. It dropped 8% in the month follow-
that managers face. ing and burned down nearly 28% in the quarter following
Turning to insider trades, these are a potentially at- the trade. AOK was downgraded by two large banks cover-
tractive candidate for relative comparative advantage sig- ing the firm and then on its next earnings announcement
nals for mutual fund managers. First, insiders are, by missed on profits, revenues, and same store sales, along
definition, a class of agents with privileged access and pri- with guiding downward.
vate information regarding their firms. Second, of all the Now consider the trading of Dr. Jenkins. Dr. Jenkins was
factors of production — and all the information signals also an independent director at AOK, a few years follow-
produced on a firm — insider trades are likely amongst ing Mr. Sampson. In March of 2015, she made an untimely
the most valuable for unlocking a powerful (and legal) purchase of AOK on March 14. Quickly thereafter, a fund
comparative advantage for a given fund manager. For in- manager, Mr. Rothman, tracked this trade and made an
stance, if a firm announces a new product launch, out- outsized purchase in the same direction. Now, not only
side of the explicit transmission of material non-public in- were Mr. Rothman and Dr. Jenkins located closely to each
formation, it might be difficult (or prohibitively costly in other, but they also shared the same alma mater, Harvard
any scalable manner) for an institution to gain a compar- Business School. In the month following Dr. Jenkins trade,

120 H. Chen, L. Cohen and U. Gurun et al. / Journal of Financial Economics 138 (2020) 118–137
and the paired tracked buy by Mr. Rothman, AOK had a underperforms other institutional sales by a risk-adjusted
large number of positive return realizations. It marched four-factor alpha of 190 basis points per quarter ( t = 3.48),
up over 7% the first month and climbed over 41% in the or over 7% annualized abnormal return per year. These re-
quarter following the buys. Moreover, it upped guidance, turns are unaffected by known risk determinants or factor
picked up initiation by a new investment bank, and beat model adjustment chosen (i.e. four-factor and DGTW).
on both earnings and same store sales at its next earnings In addition, if the results we find reflect institutional
announcement. managers exhibiting a true comparative advantage in their
Had one taken the simple strategy of replicating Mr. tracked stocks, we might expect these managers to know
Rothman’s and Mr. Thompkins’ tracked trades (which we when not to “follow” the tracked insiders’ behavior. For
term as “tracked buys” and “tracked sells” throughout the example, if the institution can decipher that the given
paper), one would have made abnormal returns of over 7% trade was for liquidity reasons (as opposed to informa-
in the following month, in each case, and even larger re- tion based), the manager would not want to mimic that
turns accruing in the subsequent months. Moreover, these trade of the tracked insider. This implies that when we ob-
returns did not reverse within the following year, as — in serve institutions choosing not to follow the trades of their
sharp contrast to any overreaction pattern — they repre- tracked insiders, these insider trades should have less pre-
sented fundamental information that was revealed and in- dictive ability for future returns. We find exactly this pat-
corporated into prices (e.g., real quantities of same store tern in the data. Firms in which institutions buy along-
sales and profit margins). side tracked insider purchases tend to outperform those in
In this paper we demonstrate that the above example which tracked insiders buy but the institutions choose not
of AOK Inc., and its tracking fund managers, represents a to buy alongside the insiders; we find analogous results on
much more systematic pattern across the entire universe the sell side as well. A final counterfactual we explore is
of investment manager behavior and informed trade prof- the returns to following all insider buys and sells; we show
itability. We can systematically and predictably identify in- that the returns we document are not simply earned by
stitutional profitable trading on their tracked firms and in- following all insider buys (or sells) but rather that insti-
siders throughout our sample period (2004–2015) using tutions’ tracking behavior appears to allow them to engage
novel data from the SEC. Further, our classification scheme in valuable stock selection above and beyond mimicking all
can richly identify informed trading even out of seeming insider trades.
identical behavior (i.e., informed buying and selling versus There are a number of characteristics that have been
all other buying and selling). These abnormal returns exist shown in the literature to predict more profitable insider
through the present day and are even slightly stronger in trades. It could be that our results on tracked insider trades
point estimate in the most recent period. are simply repackaging these past results. To test against
To do this for the full sample, we first show that in- this, we split the universe of trades by these firm and in-
stitutional managers have a very specific set of firms (and sider characteristics. We show that institutions’ ability to
insiders) that they track. We then find that their track- outperform on their tracked insider trades holds across:
ing and monitoring activities, again measured using their large and small firms, value and growth firms, high and
downloading behavior, have powerful implications for their low past return firms, and high and low turnover firms.
portfolio choices and future returns. For instance, the fact We then turn to the trades of CEOs and other top officers
that an institution downloaded an insider trading filing by along with opportunistic insider trades — both of which
a given firm last quarter increases her likelihood of down- have been shown to be especially informative. We show
loading an insider trading filing from the same firm by that managers do have the ability to track and trade even
more than 41.3 percentage points ( t = 14.37) this quarter. within these especially profitable subsets of trades. In par-
For reference, the unconditional probability of an institu- ticular, they appear able to choose precisely which CEO,
tion downloading at least one insider trading filing in a CFO, top officer, and opportunistic trade are most prof-
quarter from any firm in her existing portfolio is 4.8%. In itable relative to all other CEO, CFO, top officer, and op-
other words, our persistence result — an eight-times in- portunistic trades.
crease in probability — is not only statistically significant, Importantly, we show that the outperformance that we
but also economically important. We find similarly strong document on these tracked trades persists. The abnormal
persistence at the individual insider-level tracking. For in- returns do not immediately reverse, suggesting the infor-
stance, we observe an 18.7 percentage point ( t = 9.20) in- mation in tracked trades is important for fundamental firm
crease in the probability of downloading, say, Jamie Di- value, and is only revealed following the information-rich
mon’s insider trading filing if the manager downloaded the dual trading by insider and linked institution.
same insider’s filing the prior quarter. Further, since our institutional holdings data is primar-
We show that these tracked insider trades have pre- ily quarterly in nature — as opposed to the SEC download
dictability for future firm operations and returns. In partic- files and insider transaction data which both contain pre-
ular, when an institution buys a stock following a tracked cise timestamps — we also use more granular data from
insider buy, this stock outperforms other institutional pur- ANcerno on the daily trades of institutional investors to
chases by a risk-adjusted four-factor alpha of 300 basis directly map the timing of institutional trades to the tim-
points per quarter, on average ( t = 2.10), or 12% annualized ing of insider transactions. We show that institutions that
abnormal return per year. Similarly, when an institution trade in the direction of recent insider transactions do so
sells a stock following a tracked insider sell, this portfolio relatively quickly, with a large proportion of these trades

H. Chen, L. Cohen and U. Gurun et al. / Journal of Financial Economics 138 (2020) 118–137 121
(almost 50%) occurring within 30 days after the insider The area of the mutual fund literature most closely re-
trade; far less occurs before the insider trades or after this lated to our paper is the collection of work examining
30-day window. Moreover, a sizable percentage of the re- whether mutual fund managers possess stock-picking abil-
turn occurs in the few days/weeks following the tracked ity. This remains an open question because while many pa-
trade, underscoring the importance of real-time tracking in pers ( Jensen, 1968 ; Malkiel, 1995 ; Gruber, 1996 ; Carhart
this linked relation between the institution and a given in- 1997 ) find that active managers fail to outperform pas-
sider. 1 sive benchmark portfolios (even before expenses), several
We explore the mechanism at work behind our re- others ( Grinblatt and Titman 1989 , 1993 ; Grinblatt et al.,
sults in a variety of ways. First we show that institutional 1995 ; Daniel et al., 1997 ; Wermers, 1997 ) find that ac-
managers tend to track members of the top management tive managers do exhibit stock-picking ability. In terms of
teams of firms (CEOs, CFOs, presidents, and board chairs) specific characteristics known to correlate with superior
and accountants and shy away from tracking outside di- performance, Chevalier and Ellison (1999) use biographi-
rectors and insiders with PhDs. Next we take our institu- cal data on managers to show that fund managers from
tional holdings data and isolate the fund managers within undergraduate institutions with higher average SAT scores
each institutional investment firm whose holdings corre- earn abnormal returns. 2 Other evidence shows that fund
late most with the insider trades tracked by their fund managers tend to overweight nearby companies ( Coval and
company, and explore these “cherry–picking” fund man- Moskowitz, 1999 ), and earn higher returns on their local
agers in greater depth. We find that these cherry–picking holdings ( Coval and Moskowitz, 2001 ). Closest to this pa-
fund managers are more likely to have an educational per is Cohen et al. (2008) , who find that fund managers
or location-based link to the insider in question. These place bigger bets on firms they are connected to through
findings are consistent with the idea that fund managers their education network and perform significantly better
choose to track and mimic the trades of the specific in- on these holdings relative to their non connected hold-
siders who not only possess the most valuable information ings. Hong et al. (2005) also show word-of-mouth effects
but also those with whom they have lower-cost channels between same-city mutual fund managers with respect to
for obtaining private information. their portfolio choices. We add to this list by exploring to
Our finding of strong outperformance by both tracked what extent mutual funds actively investigate the insider
insider buys and insider sales relates to the larger litera- trades on stocks within their own portfolios. Our approach
ture on insider trading. The literature has found a few sys- highlights another channel through which fund managers
tematic empirical facts regarding insider trading profitabil- earn abnormal returns.
ity. Insider buys are followed by, on average, systematic Our paper is also closely related to a large literature ex-
positive abnormal returns of roughly 50–100 basis points amining the behavior of corporate insiders. Many of these
in the following month [this literature dates back to Lorie papers study the cross-sectional return forecasting abil-
and Niederhoffer, 1968 and Jaffe, 1974 ]. However, the lit- ity of insider trades aggregated at the firm level. Numer-
erature has generally found little predictability associated ous papers (see, for example, Lorie and Niederhoffer, 1968 ;
with the average insider sale ( Jeng et al., 2003 ; Lakonishok Jaffe, 1974 ; Seyhun, 1986 , 1998; Rozeff and Zaman, 1988 ;
and Lee, 2001 ). Reasons for this result include potential Lin and Howe, 1990 ; Bettis et al., 20 0 0 ; Lakonishok and
liquidity, diversification, and other motives that could the Lee, 2001 ; Marin and Olivier, 2008 ) focus on the abnormal
information content of insider selling behavior. The reason returns to firms in relation to various metrics of firm-level
this dynamic is critical is that insider sales — with their insider trading. Seyhun (1998) summarizes this evidence
average statistically zero return — make up over 80% of and reports that several different trading rules lead to ab-
all insider trades ( Seyhun, 1988 and Cohen et al., 2012 ). normal returns. In addition, Jeng et al., 2003 show that in-
Thus, in only finding robust predictability of insider buys, sider purchases earn abnormal returns of more than 6% per
this comprises less than 20% of all insider trading activity. year, while insider sales fail to earn significant abnormal
Importantly, given that we find evidence in the paper of returns.
profitable tracking and trading of both insider buying and Several papers take a more granular approach and
insider selling, it suggests that fund managers appear able examine individual insider-level data to identify which
to exploit the rich information in the entirety of insider insiders are truly informed. For example, Cohen et al.
trading (and not solely the less than 20% linked to buys). (2012) show that the past trading records of insiders can
be used to identify which insiders are likely to be trading
on information and which are not. In addition, Piotroski
2. Literature review
and Roulstone (2005) demonstrate that insider trades re-
flect both contrarian beliefs as well as private informa-
Our work relates to several strands of the literature, in-
tion about future cash flows, and Ke et al. (2003) demon-
cluding papers analyzing the investment performance of
strate that insiders trade before significant accounting
mutual fund managers, articles exploring the characteris-
disclosures. Kahle (20 0 0) shows that long-run stock re-
tics and profitability of insider trading, and a slew of stud-
turns associated with seasoned equity offerings (SEOs) are
ies documenting gradual information diffusion and limited
significantly related to measures of insider trading, and
attention in the stock market.
2 Massa and Simonov (2011) also document a relation between the
1 We also explore alternate, more conservative, timing conventions to portfolio choices of individual investors and their past educational back-
show the robustness to these alternative conventions. grounds.

122 H. Chen, L. Cohen and U. Gurun et al. / Journal of Financial Economics 138 (2020) 118–137
Clarke et al. (2001) provide evidence consistent with insid- premium associated with high attention for EDGAR filings.
ers exploiting windows of opportunity by trying to issue While all of these papers explore the SEC logfile data in
overvalued stock. Finally, Jagolinzer (2009) presents more various ways, none of them explicitly link the users of the
evidence of strategic trading by insiders by focusing on data to individual institutional investors (i.e., the 13F filers
a subset of insiders who publicly disclose 10b5-1 plans, that feature in our analysis) to explore the investment im-
showing that insiders initiate sales plans before negative plications of SEC searches in a direct and granular way.
returns and terminate sales plans before positive returns.
Our paper can also be situated within the large and 3. Data and setting
growing literature on limited attention and the slow dif-
fusion of information in the stock market. Many of these We combine data from a variety of sources to exe-
papers argue that if investors have limited resources and cute the empirical tests in this paper. We use CRSP to ob-
capacity to collect, interpret, and finally trade on value- tain stock related information, the Thompson Reuters In-
relevant information, we should expect stock prices to in- siders database to obtain insider transactions, and Thomp-
corporate information only gradually. For instance, because son Reuters Ownership data to obtain stock holdings of
of gradual information diffusion (Hong and Stein, 2007 fund families. We also construct three unique and novel
and/or gradual diffusion of slow moving capital ( Duffie, data sets using various sources. In this section, we describe
2010 )), this information may be impounded into stock in detail how we construct these three data sets, which
prices slowly. Meanwhile, there is a substantial literature entail (1) matching IP addresses to 13-F organizations, (2)
studying investors’ limited attention to information. The- matching 13-F organization names to daily trades reported
oretical papers such as Merton (1987) , Hong and Stein in the ANcerno database (described further below), and
(1999) , and Hirshleifer and Teoh (2003) argue that with (3) collecting biographical background information both for
investors subject to binding attention and resource con- corporate insiders and mutual fund managers.
straints, delayed information flows can lead to expected
returns that are not explained by traditional asset pricing 3.1. Matching IP addresses to 13-F organizations
models. Numerous empirical studies find supporting evi-
dence for these models. For example, Huberman and Regev To match IP address to 13-F organizations, we follow a
(2001) , Barber and Odean (2008) , DellaVigna and Pollet four-step procedure. First, we obtain the data on SEC filings
(20 06) , Hou (20 07) , Hong et al. (2007) , Cohen and Frazzini and the IP addresses of their viewers from the SEC at the
(2008) , and Cohen and Lou (2012) find that investors re- log file website. The log files are available from 2003 on-
spond quickly to salient, eye-catching information but tend wards and are posted by the SEC on a quarterly basis with
to ignore information that is less obvious yet nonetheless a six-month delay. We use mainly the data logs from 2004
essential to firm value. to 2015 due to the limitation of the IP geolocation data.
Since our work uses the log file from the SEC EDGAR The IP addresses in the data set are partially
database, our paper is also related to a few recent papers anonymized using a static cipher. We follow the proce-
that use this data to explore different, but related, issues in dure outlined in Online Appendix A5 to de-anonymize
corporate finance and asset pricing. For example, Loughran these ciphers and to match the data to the 13-F organi-
and McDonald (2017) provide a descriptive analysis of this zation/portfolio level. In Table 1 , we illustrate the cipher
data set and show that — after sifting out robot requests table that was the result of this de-anonymization process.
— the average publicly traded firm has their annual re- In the second step, we hand-match names of the 13-
port requested only 28.4 total times by investors imme- F organizations to the list of potential organizations from
diately after the 10 K-filing; they conclude that the “lack MaxMind by research assistants. We start off with 20 0 0
of annual report requests suggests that investors generally 13-F organizations with the largest average AUM between
are not doing fundamental research on stocks.” Lee et al. Q1 2004 and Q4 2015. Since IPs are non-static and the
(2015) apply a “co-search” algorithm to the SEC log file to MaxMind data also changes from period to period, cer-
identify economically related peer firms; they show that tain institutions appear more frequently and longer than
firms appearing in chronologically adjacent searches by the others.
same individual are fundamentally similar on multiple di- In the third step, we identify the link between each 13-
mensions. Finally, Drake et al. (2015) show that EDGAR ac- F filings institution and their IP addresses and focus on
tivity is positively related with corporate events (partic- the documents accessed in the EDGAR system. We use the
ularly restatements, earnings announcements, and acqui- Wharton Research Data Services accession filing database
sition announcements), poor stock performance, and the to link each IP viewing to a specific filing. This specific ac-
strength of a firm’s information environment; EDGAR ac- cessing filing contains a mapping of each EDGAR document
tivity is also related to, but distinct from, other proxies to a Compustat firm. After this step, we can construct a
of investor interest such as trading volume, business press sample for 779 unique 13-F filing institutions and the fil-
articles, and Google searches. Bozanic et al. (2017) focus ings they track in the EDGAR.
on IRS use of the EDGAR data; Gibbons et al. (2018) ex- In the final step, we scrape the insider trading filings
plore sells-side analysts’ downloading activity; Iliev et al. from the SEC website to obtain the datacodes recorded in
(2018) examine mutual fund family downloads of proxy fil- each form. This datacode in each insider form allow us to
ings and the governance implications of this type of mon- obtain the accession numbers necessary to match to the
itoring; Holzman et al. (2019) study how the SEC tracks Thompson Insider database. For example, an insider trade
its own filings; and Li and Sun (2018) study the return Form 4 (0 0 0 0891020-04-0 0 0,160) represents Tim Cook’s

H. Chen, L. Cohen and U. Gurun et al. / Journal of Financial Economics 138 (2020) 118–137 123
Table 1
Cipher mapping.
This table reports the mapping of IP addresses’ hidden octets on the SEC server to actual octets. The procedure we follow to identify these mappings is
described in Online Appendix Table A5.
Mapping between hidden octet and actual octet
ghf 0 fhi 32 igh 64 jie 96 cej 128 hgj 160 aab 192 aed 224
jbj 1 jbf 33 hhj 65 aef 97 aie 129 bcj 161 bdf 193 djb 225
jdd 2 fdh 34 gjj 66 abb 98 bbb 130 fib 162 fdf 194 cjj 226
ggf 3 jdf 35 cfi 67 jgj 99 haf 131 ahf 163 bbi 195 ahb 227
ech 4 dgd 36 bhj 68 aah 100 ejd 132 ged 164 hgh 196 def 228
eja 5 hjf 37 gai 69 eda 101 jad 133 eih 165 aaa 197 cef 229
gjc 6 gcd 38 fef 70 jfd 102 idd 134 bdc 166 bhf 198 fec 230
ahg 7 ecg 39 aej 71 jig 103 dff 135 cib 167 dfh 199 aji 231
ceb 8 fhf 40 fjc 72 fih 104 eij 136 jje 168 efb 200 jid 232
aba 9 fca 41 efi 73 hji 105 aea 137 gii 169 gge 201 cih 233
jde 10 fgi 42 hhg 74 gfj 106 dcg 138 abj 170 caa 202 bic 234
jcf 11 fjb 43 geh 75 ede 107 jeh 139 cca 171 djc 203 bhg 235
haa 12 fha 44 caf 76 gfa 108 egd 140 efj 172 afh 204 fad 236
jdj 13 beg 45 bah 77 gch 109 gbi 141 jea 173 bjg 205 cci 237
jhd 14 ach 46 jga 78 abc 110 iee 142 hee 174 hbh 206 cah 238
igj 15 efh 47 cic 79 bfc 111 eef 143 bif 175 eaj 207 ebc 239
eag 16 aha 48 fbd 80 gee 112 hec 144 jca 176 jbd 208 hgb 240
ide 17 ahd 49 igg 81 eci 113 bgj 145 hhi 177 jjh 209 hce 241
bji 18 iei 50 ecb 82 ebi 114 aca 146 dad 178 ijh 210 bid 242
fab 19 agj 51 fgd 83 ffb 115 bge 147 jhf 179 chj 211 baj 243
fed 20 ced 52 bhe 84 cdg 116 bgd 148 iae 180 eff 212 bjh 244
fcg 21 ajg 53 fcf 85 eca 117 gha 149 abh 181 aag 213 ebg 245
edd 22 cac 54 adj 86 hfe 118 jcd 150 hah 182 cga 214 fdb 246
jda 23 acc 55 edc 87 ifh 119 icd 151 dii 183 bdh 215 ddh 247
jij 24 ajc 56 bij 88 fhg 120 jhi 152 beh 184 bcf 216 ihh 248
ehg 25 cha 57 dci 89 gjh 121 hbf 153 dda 185 jag 217 jii 249
fjf 26 iah 58 cje 90 efc 122 iji 154 jic 186 gig 218 ccg 250
djf 27 hdj 59 dbe 91 aje 123 ihf 155 bfb 187 bgg 219 ihd 251
abf 28 edf 60 cgg 92 hbc 124 fbb 156 fdi 188 fhc 220 ehd 252
hjh 29 dfg 61 dea 93 jeb 125 fgg 157 hie 189 ghe 221 jja 253
bch 30 gae 62 idh 94 gif 126 bff 158 eib 190 dif 222 jfc 254
fie 31 jfg 63 cjb 95 aig 127 jbh 159 dce 191 jdi 223 ghg 255
unloading of shares. After following these steps, we can ager for each of its client portfolios. Using this information,
observe which of the identified IP addresses of 13-F orga- we can manually match the trading by institutions from
nizations accessed which particular insider trading forms the ANcerno database to the available institutions gathered
on the EDGAR server from Q1 2004 to Q4 2015. from EDGAR’s SEC data. As a result of this procedure, we
can identify 91 of the 779 mgrnos from the 13-F data in
ANcerno.
3.2. Matching 13-F organizations to daily trades reported in
ANcerno
In this section we describe how we match the institu- 3.3. Collecting biographical information for corporate insiders
tion identifier from the ANcerno database (managercode) and fund managers
to the 13-F institution identifier (mgrno), which we use
to aggregate the tracking of insiders by individual IP ad- To collect biographical information on corporate insid-
dresses. The primary data source consists of detailed in- ers, we use the BoardEx database, which collects informa-
stitutional stock transactions from ANcerno (formerly Abel tion about individuals who have been on the board of or
Noser), a leading consulting firm that works with institu- assumed an executive manager role at a publicly traded
tional investors to monitor and optimize their equity trad- firm or a major private firm. The set of personal infor-
ing costs. ANcerno’s clients include major pension plan mation includes academic qualifications, current and past
sponsors such as United Airlines; mutual fund families job positions, and memberships in professional and other
(i.e., money managers), such as Fidelity Investments and groups. To collect the biographical backgrounds of mutual
Putman Investments; and a small number of brokerage fund managers, we use the Morningstar database, which
firms. This data set is also used in other studies, such as contains fund-level performance measures as well as man-
Goldstein et al. (2009) , Puckett and Yan (2011) , Hu et al. ager profiles. We manually parse through the education in-
(2013) , and Cohen et al. (2016) . formation of fund managers after searching for each fund
Our sample period for the ANcerno data is Q1 2004 name in the database and pay special attention to make
to Q3 2011. In this period, we start off with 11,649 sure that we capture the fund manager who is in charge
“managercode-year-quarter” observations in the ANcerno of the fund at the time of the trade. In total, we collected
database. This reports the name of the institutional man- biographical information on 53,744 corporate insiders and

124 H. Chen, L. Cohen and U. Gurun et al. / Journal of Financial Economics 138 (2020) 118–137
Table 2
Summary statistics.
This table reports summary statistics of our sample. In Panel A, we report summary statistics of the forms downloaded by institutions, along with
the proportions of forms in the EDGAR database. The first three columns report the most accessed forms, their respective numbers of downloads by all
matched institutions, and the relative frequencies of these downloads. The next three columns remove IP addresses that access more than 30 0 0 filings
per day and report the same three statistics. The last three columns report the most filed forms, their respective numbers of filings, and their relative
frequencies in the EDGAR database. Panel B reports the correlations between firms checked by institutions through tracking 10-K, 8-K, and insider trading
forms (3, 4, 5, and their amendments). Finally, Panel C reports the distribution of the number of matched institutions as well as their search behavior in
each quarter.
Panel A. Summary statistics on the download frequency by form type
EDGAR downloads by institutions After removing mass downloads All EDGAR forms
Form #Downloads Frequency Form #Downloads Frequency Form # of Forms Frequency
4 291 ,592,283 55 .6% 8-K 19 ,871,337 17 .8% 4 6006 ,779 36 .6%
8-K 68 ,471,817 13 .0% 10-K 19 ,523,529 17 .5% 8-K 1413 ,387 8 .6%
10-Q 29 ,551,127 5 .6% 10-Q 19 ,468,598 17 .4% SC 13 G/A 591 ,842 3 .6%
10-K 24 ,935,559 4 .8% 4 8043 ,938 7 .2% 3 552 ,843 3 .4%
13F-HR 13 ,889,856 2 .6% 6-K 2563 ,774 2 .3% 10-Q 536 ,219 3 .3%
4/A 9268 ,341 1 .8% DEF 14A 2120 ,153 1 .9% 497 375 ,547 2 .3%
8-K/A 7874 ,539 1 .5% 424B2 2073 ,561 1 .9% SC 13G 347 ,617 2 .1%
SC 13G 6357 ,204 1 .2% 424B5 1943 ,211 1 .7% 6-K 336 ,734 2 .1%
SC 13 G/A 5706 ,116 1 .1% S-1/A 1891 ,509 1 .7% 424B3 258 ,821 1 .6%
6-K 3984 ,856 0 .8% 424B3 1862 ,154 1 .7% SC 13D/A 206 ,492 1 .3%
DEF 14A 2847 ,715 0 .5% 13F-HR 1832 ,043 1 .6% 13F-HR 202 ,615 1 .2%
Panel B. 8K-10 K correlation
10K 8K Insiders
10K 1.00
8K 0.28 1.00
Insiders 0.11 0.17 1.00
Panel C. Number of matched institutions per quarter
Mean Std Min Q1 Median Q3 Max
Number of IPs per qtr 208.47 47.65 95 177 209 246 280
Number of institutions per qtr 69.70 12.21 41 63 70 77 92
Weight of checked Stocks per mgrno/qtr 8.98% 17.50% 0.00% 0.35% 2.00% 7.47% 100.00%
225 mutual fund managers associated with our sample of amendments). This panel shows that there is a positive
insiders and institutional portfolios. correlation between an institution’s tendency to check the
Table 2 reports the summary statistics of the forms insider filings along with the 10-K and 8-K forms. In Panel
downloaded by matched financial institutions and the fre- C of Table 2 , we report summary statistics on the number
quency of these forms in the EDGAR database. The first of IPs, institutions, and the percent of their portfolio rep-
three columns report the top accessed forms, their re- resented by the stocks they track each quarter.
spective number of downloads by all matched institutional Table 3 lists the top 30 active institutions (in terms of
IP addresses, and the relative frequency of these down- total value of the active portfolio last observed) that we
loads. The next three columns remove mass download IP can link to an IP address. Many of the largest fundamental
addresses, IP addresses that access more than, 30 0 0 fil- stock–picking investment firms are represented in this list.
ings per day, and report the same three statistics. The last
three columns are the top most filed forms, their respec-
tive number of filings, and the relative frequency of these 4. Empirical results
forms in the EDGAR database.
There were over 400 million form files requested by in- 4.1. Persistence in tracking behavior
stitutional IPs over the sample period. The two most re-
quested filing types were corporate 8-Ks and insider trad- The main thesis of our paper is that investors, consid-
ing filings (Form 4 s); 8-Ks are required to be filed by firms ering their resource constraints, should optimally choose to
to notify shareholders of material events transpiring at the focus their information–gathering efforts on a subset of the
firm. After removing mass downloads, Form 4 downloads firms and a subset of the signals where they have a com-
still represent over 7% of the total downloads. Form 4 s parative advantage in terms of collecting and interpreting
also represent over 36% of all forms filed in the EDGAR the information. To illustrate, if investor A has a compar-
database. ative edge in interpreting information from the healthcare
Panel B of Table 2 reports the correlation between the industry (due to, for example, her prior work experience),
holding firm checked by institutions through 10-K forms, we expect the investor to focus her research activity, and
8-K forms, and insider trading forms (3, 4, 5, and their consequently her portfolio holdings, in this industry.

H. Chen, L. Cohen and U. Gurun et al. / Journal of Financial Economics 138 (2020) 118–137  125
Table 3
Top 30 linked institutions.
This table reports the top 30 institutions (largest in terms of portfolio value) in our matched sample. To match IP address to 13-F organizations, we
follow a two-step procedure. First, we obtain the data on SEC filings and the IP addresses of their viewers from the SEC at the log file website. The IP
addresses in the data set are partially anonymized using a static cipher. We follow the procedure outlined in Online Appendix A5 to de-anonymize these
ciphers. In the second step, we hand-match names of the 13-F organizations to the list of potential organizations from MaxMind. Since IPs are non-static
and the MaxMind data also changes from period to period, certain institutions appear more frequently and longer than others.
|     | Mgrno    | Institution name               | Portfolio value   |
| --- | -------- | ------------------------------ | ----------------- |
| 1   | 12 ,740  | CAPITAL RESEARCH & MGMT        | $644,502,498,763  |
| 2   | 27 ,800  | FIDELITY MGMT & RESEARCH (US)  | $623,465,559,994  |
| 3   | 55 ,390  | MELLON BANK NA                 | $479,115,002,653  |
4  71 ,110  T. ROWE PRICE ASSOCIATES, INC.  $435,541,810,456
| 5   | 62 ,890  | BANK OF AMERICA CORPORATION  | $377,795,325,262  |
| --- | -------- | ---------------------------- | ----------------- |
| 6   | 91 ,910  | WELLINGTON MGMT CO, L.L.P.   | $357,154,732,394  |
| 7   | 11 ,836  | CAPITAL WORLD INVESTORS      | $352,914,042,331  |
| 8   | 25 ,610  | AXA FINANCIAL, INC.          | $352,084,782,849  |
| 9   | 90 ,457  | VANGUARD GROUP, INC.         | $351,551,062,880  |
| 10  | 58 ,950  | MSDW & COMPANY               | $316,603,792,017  |
| 11  | 58 ,835  | JPMORGAN CHASE & COMPANY     | $316,062,544,205  |
| 12  | 65 ,260  | NORTHERN TRUST GLOBAL INVTS  | $305,692,675,586  |
13  11 ,835  CAPITAL RESEARCH GBL INVESTORS  $299,354,230,407
| 14  | 72 ,400  | PUTNAM INVESTMENT MGMT, LLC     | $285,307,501,875  |
| --- | -------- | ------------------------------- | ----------------- |
| 15  | 41 ,260  | GOLDMAN SACHS & COMPANY         | $245,836,983,966  |
| 16  | 10 ,586  | AMVESCAP PLC LONDON             | $237,493,511,896  |
| 17  | 7800     | DEUTSCHE BK AKTIENGESELLSCHAFT  | $226,994,949,895  |
| 18  | 48 ,170  | JANUS CAPITAL MANAGEMENT LLC    | $225,037,238,864  |
| 19  | 50 ,160  | LEGG MASON INC                  | $215,319,086,243  |
| 20  | 84 ,900  | CITIGROUP INVESTMENTS INC.      | $200,525,553,607  |
| 21  | 39 ,300  | FRANKLIN RESOURCES, INC.        | $196,253,825,506  |
| 22  | 11 ,371  | NORGES BK INVT MGMT (NBIM)      | $188,412,117,446  |
23  54 ,600  MASSACHUSETTS FINL SERVICES CO  $179,313,992,099
| 24  | 10 ,039  | GEODE CAPITAL MGMT, L.L.C.  | $169,824,996,700  |
| --- | -------- | --------------------------- | ----------------- |
| 25  | 8350     | BERKSHIRE HATHAWAY          | $153,892,447,818  |
| 26  | 18 ,265  | COLLEGE RETIRE EQUITIES     | $145,381,192,291  |
27  45 ,639  COLUMBIA MGMT INV ADVISERS LLC  $145,135,260,505
| 28  | 37 ,700  | WACHOVIA CORPORATION  | $141,242,468,650  |
| --- | -------- | --------------------- | ----------------- |
29  56 ,780  MERRILL LYNCH CAPITAL MARKETS  $139,563,896,834
| 30  | 23 ,270  | DODGE & COX, INC.  | $135,031,475,226  |
| --- | -------- | ------------------ | ----------------- |
Moreover, since comparative advantages in information  portfolio is 4.8%. In other words, our persistence result
processing are accumulated (developed) through years of  is not only statistically significant but also economically
| experience and interactions with other economic agents,  |     | important.  |     |
| -------------------------------------------------------- | --- | ----------- | --- |
and are thus unlikely to change rapidly over time, we ex-  In Columns 2 and 3, we further include a host of fixed
pect persistent patterns in investors’ information-gathering  effects including portfolio fixed effects and year-stock fixed
activity. We start our empirical analysis by examining the  effects. Our results remain economically large. For exam-
following question: conditional on investor A searching for  ple, in Column 3 (with the full set of year-stock and port-
regulatory filings by company X in one period, do we see  folio fixed effects), the coefficient on lagged search dummy
searches by the same investor on the same firm in the next  is 0.255 ( t = 11.86)) (i.e., an institution that downloaded
period?  insider filings of a given firm in the prior quarter has a
Table 4 reports the persistence in institutions’ search  25.5% higher chance of downloading insider filings by the
behavior for insider trading filings (Forms 3, 4, and 5)  same firm again in the following quarter.)
on the EDGAR server. We conduct a panel OLS regression  In the next three columns of Table 4 , we narrow in on
where the dependent variable is a dummy that equals one  the specific insiders. In other words, we track not only in-
if an institution downloads at least one insider trading  stitutions’ searching for insider filings by Apple but also
filing by a given firm in quarter t . The main independent  the specific filings by Tim Cook. The results are consistent
variable of interest is a similar dummy defined in quarter  with those shown in the first three columns. As can be
t -1. As can be seen from Column 1 of Panel A, there is  seen from Column 4, an institution that downloaded an in-
substantial persistence in institutions’ search behavior.  sider trading filing by a given executive in a quarter has an
The fact that an institution downloaded an insider trading  18.7 percentage point ( t = 9.20) higher likelihood of down-
filing by a given firm in quarter t -1 increases her likeli-  loading an insider trading filing by the same executive in
hood of downloading an insider trading filing from the  the following quarter. Again, including portfolio and year-
same firm by more than 41.3 percentage points ( t = 14.37)
insider fixed effects has little impact on our results. For ex-
the next period. For reference, the unconditional proba-  ample, in Column 6, the fully specified regression, the co-
bility of an institution downloading at least one insider  efficient on lagged search behavior drops only slightly to
trading filing in a quarter from any firm in her existing  13.3% ( t = 6.31).

126 H. Chen, L. Cohen and U. Gurun et al. / Journal of Financial Economics 138 (2020) 118–137
Table 4
Persistence of insider tracking by institutions.
This table examines the persistence in insider tracking behavior of institutions. In Panel A, the dependent variable in Columns 1–3 is a dummy variable
(CheckedFirm at t + 1) that equals one if an institution tracks insider filings from a particular firm in quarter t + 1. The main independent variable of
interest is CheckedFirm at t that equals one if the same institution tracks insider filings from the same firm in quarter t . In Columns 4–6, the dependent
variable is a dummy (CheckedInsider at t + 1) that equals one if an institution tracks filings by a particular insider in quarter t + 1. The main independent
variable of interest is CheckedInsider at t that equals one if the same institution tracks the same insider’s filings in quarter t . We further control for
portfolio, year x stock, and year x stock x insider fixed effects. Panel B reports the unconditional probabilities of an institution downloading insider filings
from a given firm or by a given insider. T -statistics, reported in parenthesis, are based on standard errors double clustered by quarter and firm. ∗∗∗, ∗∗, and
∗denote statistical significance at the 1%, 5%, and 10% levels, respectively.
Panel A. Persistence of tracking behavior
Checked firm at t + 1 Checked insider at t + 1
Checked firm at t 0.413 ∗∗∗ 0.259 ∗∗∗ 0.255 ∗∗∗
(14.37) (12.20) (11.86)
Checked insider at t 0.187 ∗∗∗ 0.142 ∗∗∗ 0.133 ∗∗∗
(9.20) (6.58) (6.31)
Portfolio FE No Yes Yes No Yes Yes
Year x Stock FE No No Yes
Year x Stock x Insider FE No No Yes
Adj. R 2 0.1947 0.2696 0.2833 0.0387 0.0842 0.0958
No. 1338,919 1338,919 1338,919 11,190,087 11,190,087 11,190,087
Panel B. Unconditional tracking
Checked firm Checked insider
Unconditional Probability 4.80% 1.13%
4.2. Contemporaneous trading of fund managers and in net during the quarter. By construction, UncheckedIn-
corporate insiders siderDirection = UncheckedInsiderBuy –UncheckedInsider-
Sell. The panel is weighted by the inverse of the number of
After establishing that institutions’ search behavior on positions in each portfolio (so that a portfolio with many
EDGAR is highly persistent (that is, each institution tends positions does not dominate the regression. 4
to follow the same group of firms and insiders over time), As shown in the first row of Table 5 , our institu-
we next turn to institutions’ trading decisions and exam- tions’ trading behavior is highly correlated with the trad-
ine whether institutions trade in the same direction as the ing of the insiders they actively track. The coefficient on
insiders that they follow. CheckedInsiderDirection is large and positive ( = 0.077, t-
In Table 5 we report the results of panel regressions stat = 4.43) on the direction of trades for existing posi-
of the direction of contemporaneous trading by institu- tions. This coefficient is derived on a bidirectional basis,
tions on the direction of trading by the insiders checked and implies that if the checked insider buys the stock, the
by these institutions. We regress the direction of net quar- probability that an institution buys this stock increases by
terly trades by 13-F institutions on the direction of trades 15% of the unconditional likelihood ( = 51% to 59%); addi-
by insiders. 3 The dependent variable, FundDirection, is tionally, if the checked insider sells the stock, the probabil-
equal to −1 if the institution sells the stock, 1 if the ity that an institution sells this stock increases by 16% of
institution buys the stock, and 0 otherwise. CheckedInsid- the unconditional likelihood ( = 47 to 55%). From Columns
erDirection is set equal to −1 if the insiders that were 2 and 3, we see trading responses of fund managers to
checked by the institution sold in net and 1 if the in- tracked insider buys and tracked insider sales separately
siders bought in net. Similarly, the variable CheckedIn- from EDGAR. We control for period and fund fixed effects
siderBuy is equal to one if the insiders checked bought in these regressions. Moreover, in Columns 4–6 we control
in net, and CheckedInsiderSell is equal to one if the in- for the overall trading of the fund per quarter with quar-
siders checked sold in net, and zero otherwise. By con- ter x institution fixed effects. The tracked insider trades re-
struction, CheckedInsiderDirection = CheckedInsiderBuy – main large and significant predictors of fund manager be-
CheckedInsiderSell. Meanwhile UncheckedInsiderDirection havior even controlling for these fixed effects. Lastly we
is set to −1 if the unchecked insiders from the firm sold show that the coefficients on CheckedInsiderDirection are
in net during the quarter and 1 if all the insiders from significantly different from those on UncheckedInsiderDi-
the firm bought in net. Again, UncheckedInsiderBuy is rection in most of our specifications. These results high-
set equal to one if the unchecked insiders from the firm light the particularly important information that appears
bought in net during the quarter, and UncheckedInsiderSell to be embedded in tracked insider trades for institutional
is set to one if the unchecked insiders from the firm sold trading behavior.
3 We use directions to focus on the informational content of both in-
sider and institutional trades. Variables that focus on magnitudes show
that institutions help clear the market against insider trades, as in Sias 4 Our results are robust to equal weighting all the observations in the
and Whidbee (2010) . regression.

H. Chen, L. Cohen and U. Gurun et al. / Journal of Financial Economics 138 (2020) 118–137  127
Table 5
Contemporaneous trading.
This table reports panel regressions of the direction of contemporaneous trading by an institution on the direction of trading by the insiders tracked by
the institution. The dependent variable, FundDirection, is equal to minus one if the institution sells the stock, one if the institution buys the stock, and
zero otherwise. The main independent variable of interest is CheckedInsiderDirection, which equals minus one if the insiders checked by the institution
sell in aggregate, one if the insiders buy in aggregate, and zero otherwise. CheckedInsiderBuy is equal to one if the insiders checked by the institution
buy in aggregate and zero otherwise. CheckedInsiderSell is equal to one if the insiders checked by the institution sell in aggregate and zero otherwise.
UncheckedInsiderDirection is equal to minus one if unchecked insiders of the firm sell the stock in aggregate, one if all insiders buy in aggregate, and zero
otherwise. UncheckedInsiderBuy is equal to one if the unchecked insiders of the firm buy in aggregate and zero otherwise. UncheckedInsiderSell is equal
to one if all the insiders of the firm sell in aggregate and zero otherwise. Observations are weighted by the inverse of the number of positions held by
each institution (so that a portfolio with many positions do not dominate the analysis). T -statistics, reported below the coefficients, are based on standard
errors double clustered by quarter and firm. ∗∗∗, ∗∗, and ∗ denote statistical significance at the 1%, 5%, and 10% levels, respectively. We also report the
p-value of the Wald-test comparing equality of the coefficients on Checked- versus Unchecked-InsiderDirection.
FundDirection ( −1 for sell, 1 for buy)
| CheckedInsiderDirection    | 0.087 ∗∗∗ |           |            | 0.079 ∗∗∗ |           |            |
| -------------------------- | --------- | --------- | ---------- | --------- | --------- | ---------- |
|                            | (4.75)    |           |            | (4.22)    |           |            |
| CheckedInsiderBuy          |           | 0.170 ∗∗∗ |            |           | 0.163 ∗∗∗ |            |
|                            |           | (6.60)    |            |           | (5.91)    |            |
| CheckedInsiderSell         |           |           | −0.095 ∗∗∗ |           |           | −0.082 ∗∗∗ |
|                            |           |           | ( −3.77)   |           |           | ( −3.37)   |
| UncheckedInsiderDirection  | 0.014 ∗∗∗ |           |            | 0.015 ∗∗∗ |           |            |
|                            | (3.44)    |           |            | (3.75)    |           |            |
|                            |           | 0.023 ∗∗∗ |            |           | 0.026 ∗∗∗ |            |
UncheckedInsiderBuy
|                        |      | (3.38)  |            |      | (3.59)  |            |
| ---------------------- | ---- | ------- | ---------- | ---- | ------- | ---------- |
| UncheckedInsiderSell   |      |         | −0.037 ∗∗∗ |      |         | −0.040 ∗∗∗ |
|                        |      |         | ( −4.03)   |      |         | ( −4.39)   |
| Time FE                | Yes  | Yes     | Yes        | No   | No      | No         |
| Institution FE         | Yes  | Yes     | Yes        | No   | No      | No         |
| Time x Institution FE  | No   | No      | No         | Yes  | Yes     | Yes        |
Wald test: (prob > F )  0.001  0.001  0.037  0.002  0.001  0.119
| Adj. R 2  | 0.0264  | 0.0265  | 0.0264  | 0.908  | 0.909  | 0.907  |
| --------- | ------- | ------- | ------- | ------ | ------ | ------ |
No. obs.  2469,803  2469,803  2469,803  2469,792  2469,792  2469,792
4.3. Portfolio returns to active insider tracking  our results are driven by investors trading before the in-
sider trades and before they download the SEC file. How-
Given that institutions tend to trade in the same di-  ever, to further allay this concern we also employ an al-
rection as the subset of managers they follow, a natu-  ternate timing convention in Online Appendix Table A1
ral question to ask is whether institutions earn abnormal  where we force the insider trade and download dates to
returns from these trades. If institutions correctly choose  occur in the quarter prior to any subsequent trades by the
which firms/managers’ insider trades to follow based on  fund manager, and then explore returns in the quarter fol-
their comparative advantages to process/interpret informa-  lowing those fund manager trades. Given that the insider
tion, we should expect these trades to generate positive  trading literature has shown that the returns to follow-
abnormal returns.  ing insider trades primarily accrue in the 30 days immedi-
To test this idea, we form equal-weighted calendar-time  ately after the reported trade dates (a fact we replicate in
portfolios over our 135-month sample period using various  our sample), the idea of forcing our portfolio tests to wait
sorting criteria and compute the return differentials across  three full months after the insider trade to measure any
these portfolios. 5
The timing and the construction of these  return benefits of insider following seems overly conserva-
tests is as follows: a) in quarter t- 1 we observe the trading  tive. However, as shown in the Online Appendix Table A1,
behavior of institutions at the quarterly frequency (note  even when using this conservative timing convention we
that later in the paper we explore daily trading records for  still find evidence of abnormal returns for fund managers
a subset of our sample to pinpoint the timing even more  who trade in the same direction as their tracked insider
| directly) as well as the exact insider trading date and cor-  |     |     | trades.  |     |     |     |
| ------------------------------------------------------------- | --- | --- | -------- | --- | --- | --- |
responding download date by these institutional investors,  In Table 6 , Panel A we report the raw, DGTW-, and
and b) in quarter t we compute the returns to the separate  four-factor-adjusted returns of portfolios relating to insid-
parts of these investors’ portfolios weighed by their total  ers who bought stocks followed through the EDGAR sys-
net assets in quarter t -1. We illustrate this timing using a  tem. We begin by computing the average stock returns
hypothetical example in Fig. 1 .  held in the institution portfolios weighed by their total net
In the daily trading tests that we present later in the  assets (TNA). As shown in the first row of Table 6 , during
paper, we demonstrate that the vast majority of fund man-  our sample period, the average stock held within an insti-
ager trades that appear around insider trades occur af-  tutional portfolio earns an economically small four-factor
ter the reported insider trade date, so we do not believe  adjusted return of 34 basis points (bps) ( t = 2.16) per quar-
ter.
We next construct a variety of counterfactuals and
5  We discuss various weighting schemes, including value- and trade-  benchmark portfolios to isolate the information content
weighting, below.

128 H. Chen, L. Cohen and U. Gurun et al. / Journal of Financial Economics 138 (2020) 118–137
Fig. 1. This figure illustrates the timing of our portfolio return test with a hypothetical example. The timing and the construction of these portfolio returns
tests is as follows: a) in quarter t -1 we observe the trading behavior of institutions as well as the exact insider trading date and corresponding download
date by these institutional investors, and b) in quarter t we compute the returns to the separate parts of these investors’ portfolios weighed by their total
net assets in quarter t -1.
of fund managers’ purchases following insider trades that short portfolio again earns 3% alpha in the following quar-
they actively follow. For instance —4, we divide each insti- ter ( t = 2.10). The results here indicate that these tracked
tution’s entire portfolio into several sub-components: the insider purchases contain information beyond the content
first sub-portfolio — shown in row 2 — includes all insti- of institutional purchases alone.
tution’s positions except for firms whose checked insiders In rows 6 and 7 of Table 6 Panel A, we construct an al-
bought. Row 3 then computes a long-short portfolio, which ternate benchmark that consists of all stocks where a fund
is held for one quarter, where the long portfolio consists manager downloads the filing after an insider purchase but
of stocks where a fund manager downloads an insider pur- chooses not to buy the stock in that quarter. As noted ear-
chase filing, and the short portfolio consists of the portfo- lier, if our results truly reflect institutional managers ex-
lio in row 2. This long-short portfolio, while non-trivial in hibiting a comparative advantage in information process-
magnitude (around 1.87% per quarter), is nonetheless in- ing, we expect these managers to know when not to follow
significantly different from zero. It is worth noting, how- the tracked insiders’ trades. For example, if the institution
ever, that this portfolio mixes both stocks that are down- can decipher that the given trade was for personal reasons
loaded and bought by the manager, and stocks that are (as opposed to information-based), the manager would not
simply downloaded. want to follow that trade of the tracked insider. Indeed,
However, in row 4 we now construct a long-short port- we find that these insider trades have less predictive abil-
folio where we solely long stocks where an investment ity for future returns. This shown in row 6, when we use
manager checks the insiders’ buy transaction and also pur- this counterfactual as our short portfolio and use the same
chases, while keeping the same short portfolio in row 2. long portfolio as in rows 4 and 5, the long-short spread
This long-short portfolio earns an economically significant of 3.25% per quarter is economically large (and statistically
alpha of 3% in the following quarter ( t = 2.08). Columns 4– significant at the 90% confidence). In row 7, if we further
7 then break down this l -S portfolio into its L and S legs, restrict the long portfolio to only situations where the fund
as well as give information regarding the size of both legs. manager makes a large increase in the stock position from
Throughout Table 6 , it is clear from Columns 4–7 that the a zero or insignificant initial position (less than 20 basis
bulk of the alpha from the l -S portfolio is coming from the points of total portfolio weight), the long-short spread in-
“tracked-trade”leg oftheportfolio (L),basedon theactive creases to 3.93% alpha per quarter.
tracking and trading by the institutional manager. Our final counterfactual/benchmark portfolio involves
Next, in row 5 we change the benchmark and com- examining the returns to all stocks that are not checked
pare the returns of a portfolio for which the fund man- by an institution but where both the insiders and the in-
ager checks an insider purchase and also buys the stock stitution purchased shares. This benchmark portfolio al-
(the long portfolio) to the returns to all other stocks that lows us to compare the coordinated trading by institu-
fund managers also buy in that same quarter (the short tions and their checked insiders against the potentially co-
portfolio). Note that here the benchmark consists of all incidental simultaneous trading of unchecked insiders and
other stock purchases by active fund managers. This long- institutions. The portfolio of tracked insider buys with a

H. Chen, L. Cohen and U. Gurun et al. / Journal of Financial Economics 138 (2020) 118–137 129
Table 6
Portfolio returns.
This table reports calendar-time portfolio returns constructed from various types of institutional holdings and trading. Panel A corresponds to tracked
insider buys, and Panel B corresponds to tracked insider sells. In terms of timing, we require that institutions both view the insider trading record and
trade the underlying stock in quarter t . We then analyze the equal-weighted returns to those trades in quarter t + 1. Row 1 shows the returns of the
average stock held within an institutional portfolio. Row 2 includes all holdings where the institution does not check/download a Form 4 filing. Row
3 then computes a long-short portfolio, where the long portfolio consists of stocks of which a fund manager downloads an insider trading filing, and
the short portfolio consists of the portfolio in row 2. Row 4 computes a long-short portfolio where the long portfolio consists of all stocks of which a
fund manager checks the insiders’ transaction and also trade shares in the same direction during the same quarter while keeping the same short portfolio
represented in row 2. Row 5 constructs a long-short portfolio, where the long portfolio includes all stocks of which the fund manager checks insider trades
and also trade in the same direction as the insider; the short portfolio includes all other stocks that the fund manager buys/sells in the same quarter. In
rows 6 and 7, we construct an alternate benchmark that consists of all stocks where a fund manager downloads the filing after an insider trades but
chooses not to trade in the same direction in that quarter. In row 8, the benchmark portfolio includes all stocks that are not checked by a fund manager
but are traded by insiders in the same direction as the fund manager. Reported below are the quarterly excess, DGTW, and four-factor adjusted returns of
these portfolios (as well as the long and short sides). T -statistics, reported in parenthesis, are based on Newey-West standard errors with up to 12 lags.
Panel A: Tracked Insider Buys Excess returns DGTW 4-factor alpha L% of assets L 4F alpha S% of assets S 4F alpha
1) All positions 2 .78% 0 .22% 0 .34% 100%
(1 .92) (2 .02) (2 .16)
2) All positions except checked insider buying 2 .76% 0 .22% 0 .33% 98 .7%
(1 .93) (1 .93) (2 .14)
3) Checked insider buying vs 2) 1 .87% 2 .02% 1 .77% 1 .28% 2 .10% 98 .7% 0 .33%
(1 .56) (1 .84) (1 .57) (1 .84) (2 .14)
4) Checked insider buying and bought vs 2) 2 .96% 2 .90% 3 .00% 0 .68% 3 .33% 98 .7% 0 .33%
(2 .02) (2 .12) (2 .08) (2 .30) (2 .14)
5) Checked insider buying and bought vs. 2 .97% 2 .90% 3 .00% 0 .68% 3 .33% 49 .8% 0 .33%
rest bought (2 .03) (2 .13) (2 .10) (2 .30) (1 .93)
6) Checked insider buying and bought vs. 3 .68% 2 .55% 3 .25% 0 .68% 3 .33% 0 .61% 0 .08%
checked and not bought (2 .13) (1 .63) (1 .91) (2 .30) (0 .08)
7) Checked insider buying and bought vs. 4 .28% 2 .90% 3 .93% 0 .15% 3 .80% 0 .15% −0 .14%
checked and not bought (zero initial positions) (2 .39) (1 .79) (2 .23) (2 .46) (−0 .13)
8) Checked insider buying and bought vs. 3 .02% 2 .97% 2 .97% 0 .68% 3 .33% 2 .65% 0 .35%
not checked insider buying and bought (2 .17) (2 .22) (2 .09) (2 .30) (0 .95)
Panel B: Tracked insider sales Excess returns DGTW 4-factor alpha L% of assets L 4F alpha S% of assets S 4F alpha
1) All positions 2 .77% 0 .23% 0 .34% 100%
(1 .93) (2 .22) (2 .25)
2) All positions except checked insider selling 2 .78% 0 .24% 0 .36% 91 .9%
(1 .93) (2 .36) (2 .32)
3) Checked insider selling vs 2) −1 .09% −1 .12% −1 .14% 8 .01% −0 .78% 91 .9% 0 .36%
(−2 .56) (−2 .64) (−2 .71) (−1 .85) (2 .32)
4) Checked insider selling and sold vs 2) −1 .83% −1 .62% −1 .89% 4 .46% −1 .54% 91 .9% 0 .36%
(−3 .40) (−3 .07) (−3 .50) (−2 .83) (2 .32)
5) Checked insider selling and sold vs. −1 .85% −1 .63% −1 .90% 4 .46% −1 .54% 48 .0% 0 .36%
rest sold (−3 .42) (−3 .07) (−3 .48) (−2 .83) (2 .41)
6) Checked insider selling and sold vs. −1 .06% −1 .12% −1 .49% 4 .46% −1 .54% 3 .55% −0 .05%
checked and not sold (−1 .51) (−1 .78) (−2 .15) (−2 .83) (−0 .12)
7) Checked insider selling and sold vs. −1 .64% −1 .71% −2 .10% 0 .79% −1 .77% 0 .70% 0 .34%
checked and not sold (small initial positions) (−1 .95) (−2 .23) (−2 .53) (−2 .71) (0 .65)
8) Checked insider selling and sold vs. −1 .78% −1 .62% −1 .83% 4 .46% −1 .54% 45 .3% 0 .29%
not checked insider selling and sold (−3 .41) (−3 .07) (−3 .41) (−2 .83) (1 .98)
corresponding fund manager purchase again outperforms and where the benchmark portfolio includes all holdings
this benchmark of all other insider purchases by up to that are sold by the institution but not by tracked insiders;
2.97% alpha per quarter ( t = 2.09). Collectively, our find- in this specification tracked-sales underperform the bench-
ings point to large and significant return predictability that mark by 190 bps ( t = 3.48) in the following quarter. In row
stems from fund managers’ active tracking of select insid- 6, we define the benchmark as including all holdings that
ers, beyond just the interaction of insider and institutional are not sold by the institution but are sold by tracked in-
trades. siders. Similar to the result in Panel A, the return differen-
Table 6 , Panel B presents the analogous results around tial for the tracked stocks that are sold relative to tracked
insider sales, as opposed to insider purchases. The results stocks that institutions choose not to sell is economically
are remarkably consistent with the purchase results shown and statistically significant. Finally, in row 8, if the coun-
in Panel A, albeit at somewhat smaller magnitudes for the terfactual benchmark portfolio is instead defined as the set
L/S portfolios in rows 5 through 8—more in the 6% to 8.5% of insider sells that are not downloaded by the institution,
annualized range, as opposed to the 9% to 13% annual- the L/S spread is again significant at 183 bps ( t = 3.41).
ized range for the purchase results. For instance, consider Collectively, the results in Table 6 indicate that institu-
row 5 where the long side requires both the institution tions can identify the most informative trades by closely
and its tracked insiders to sell the security in question tracking the trades of specific corporate insiders.

130 H. Chen, L. Cohen and U. Gurun et al. / Journal of Financial Economics 138 (2020) 118–137
4.4. Portfolio returns across firm and insider characteristics To test this, similar to above, we measure different
types of insider trades and split the universe of measured
While the results in Table 6 provide evidence that in- trades into f) routine versus opportunistic trades and g)
stitutions can identify, track, and trade on especially infor- trades by top executives (e.g., CEO, chairman) versus trades
mative insider trades, the rich literature on insider trading of other insiders and again run independent tests of man-
has also established a number of characteristics that have agers’ ability to outperform on their tracked trades within
been shown to also predict more profitable insider trades. each of these universes. Here, we focus particularly on the
For instance, Lakonishok and Lee (2001) show that insid- relevance of information production by the fund managers
ers’ trades appear to be more profitable in smaller firms in these cases and consequently examine the performance
(versus larger firms). It could be that our results on tracked of l -S return spread of (buying-selling of tracked insider
insider trades are simply repackaging these past results. trades) – (buying-selling of all other non tracked trades
To test against this, we split the trading universe of in- that coincide with untracked insiders).
stitutions by various stock characteristics and explore the Panel B of Table 7 displays our results. It is clear that
ability of the institutions — with their tracking of insider managers do have the ability to track and act on the es-
trades — to generate outperformance within each of these pecially profitable trades of top executives and opportunis-
subsamples. We test fund managers’ ability to profitably tic trades. Importantly, the fund managers appear able to
track trades across a) large and small firms, b) value and choose precisely which CEO, CFO, top officer, and oppor-
growth firms, c) high and low past return firms, d) high tunistic trades are most profitable relative to all other CEO,
and low turnover firms, and e.) high and low institutional CFO, top officer, and opportunistic trades.
ownership firms.
The results are shown in Table 7 . Each panel repre-
sents independent double-sorts with the respective firm
characteristic being considered, with the cross-section of
5. Mechanism
stocks first split upon the median of each characteristic per
quarter. In particular, they show the l -S return spread of
In this section we explore the mechanism behind our
(buying-selling of tracked insider trades) – (buying-selling
key results in greater depth. We examine the characteris-
of all other non tracked trades) by the same managers in
tics of the insiders who are tracked, the characteristics of
the given subset of the universe (similar to row 5 in Table
the fund manager doing the tracking, and the characteris-
6 ). In this way, the results aim to identify solely the track-
tics of the matched insider-institution pairs, to investigate
ing premium among the given subset of firms (e.g., large
the drivers of the return predictability we show above.
firms separately from small firms).
The results in Table 7 , Panels A show that fund man-
agers’ ability to outperform on their tracked insider trades
broadly holds across: large and small firms, value and
growth firms, high and low past return firms, high and 5.1. Characteristics of insiders who are tracked by institutions
low turnover firms. 6 The slight exception is that of institu-
tional ownership (IO) —where the profits from tracked in- First, we examine the profiles of the specific insiders
sider trades, though positive in both, seem to be somewhat who are being searched in our sample. The first column
larger in low IO firms — though this tendency is only sta- of Table 8 contains the names of the characteristics asso-
tistically significant when the Fama-French four-factor ad- ciated with the firm insiders. The second column reports
justment is taken into account. Stepping back, the results the percentage of each type of profile across all BoardEx
across all five sorts bolster the idea that institutions’ ability reported insiders. The third column reports the percentage
to profit on tracked insider trades broadly extends across of each type for profiles that are actively checked by in-
firm characteristics. stitutional investors and computes differences between the
We next move on to explore fund managers’ outperfor- percentage of checked insiders relative to all insider pro-
mance on tracked insider trades within and across char- files.
acteristics of the insiders themselves. In particular, Ravina Table 8 indicates that institutional managers tend to
and Sapienza (2010) find evidence of stronger outperfor- track members of the top management teams of firms
mance by top executives (e.g., CEOs, as opposed to other (CEOs, CFOs, presidents, and board chairs) and accountants
insider), while Cohen et al. (2012) show that much of the and shy away from tracking outside directors and insid-
outperformance by insider trading is concentrated among ers with PhDs. For instance, CEO-related insider trade re-
opportunistic insider trades (as opposed to routine trades). ports account for 28.7% of the total downloads by institu-
We thus examine whether tracked insider trades can still tions even though they make up only 9.8% of all insider
outperform non tracked insider trades within each of these transactions, a difference of 18.8%. We find similarly large
subsets. differences for presidents, board chairs, and CFOs, suggest-
ing that institutional managers perceive these filings to be
more value relevant than ordinary director filings (which
6 The t -stats in these double-sorted subset universes are slightly
they download at a significantly lower rate than their over-
weaker than what we have in the original full-sample test, largely driven
all incidence in the population of filings).
by the reduced sample size of each smaller sub sample.

H. Chen, L. Cohen and U. Gurun et al. / Journal of Financial Economics 138 (2020) 118–137  131
Table 7
Portfolio returns across firm and insider characteristics.
This table reports calendar-time portfolio returns constructed from various types of institutional holdings and trading using different subsamp les. Panel
A classifies all stocks into two halves based on whether they are above or below the median lagged market value, book-to-market ratio, past one-year
return, share turnover, and institutional ownership, respectively. We report the long-short spread, which is (buying minus selling of tracked insider trades)
–(buying minusselling ofall othernon-tracked trades)byinstitutions (i.e., row5of PanelA minusrow 5of PanelB ofTable 6 ). Panel B classifiesall
insider trades into routine versus opportunistic (nonroutine) trades (following Cohen et al., 2012 ) and into trades by top executives (e.g., CEO, chairman)
versus trades by other insiders. We report (buying minus selling of tracked insider trades) –(buying minus selling of all other non-tracked trades that
coincide with untracked insiders of the same insider group) by institutions (i.e., row 8 of Panel A minus row 8 of Panel B of Table 6 ). Reported below are
the quarterly excess, DGTW, and four-factor adjusted returns of these l -S spreads. T -statistics, reported in parenthesis, are based on Newey-West standard
errors with up to 12 lags.
Panel A. Portfolio returns across firm characteristics
a) Small vs. large firm size (buying minus selling)
|             | Excess returns  | DGTW      | 4-factor alpha  |
| ----------- | --------------- | --------- | --------------- |
| Large size  | 3 .14           | 2 .76     | 2 .82           |
|             | (2 .01)         | (1 .98)   | (1 .96)         |
| Small size  | 3 .26           | 3 .45     | 3 .42           |
|             | (1 .31)         | (1 .48)   | (1 .39)         |
| Difference  | −0 .12          | −0 .69    | −1 .40          |
|             | (−0 .04)        | (−0 .26)  | (−0 .21)        |
b) Low vs. high BM (buying minus selling)
|             | Excess returns  | DGTW      | 4-factor alpha  |
| ----------- | --------------- | --------- | --------------- |
| High BM     | 3 .10           | 2 .99     | 3 .28           |
|             | (2 .03)         | (2 .11)   | (2 .31)         |
| Low BM      | 4 .88           | 4 .38     | 4 .85           |
|             | (2 .06)         | (1 .96)   | (2 .13)         |
| Difference  | −1 .78          | −1 .39    | −1 .57          |
|             | (−0 .69)        | (−0 .57)  | (−0 .60)        |
c) Low vs. high past returns (buying minus selling)
|             | Excess returns  | DGTW     | 4-factor alpha  |
| ----------- | --------------- | -------- | --------------- |
| High MOM    | 3 .93           | 4 .01    | 3 .68           |
|             | (2 .08)         | (2 .24)  | (1 .91)         |
| Low MOM     | 4 .21           | 3 .26    | 4 .47           |
|             | (1 .94)         | (1 .59)  | (2 .24)         |
| Difference  | −0 .28          | 0 .75    | −0 .79          |
|             | (−0 .10)        | (0 .27)  | (−0 .27)        |
d) Low vs. high turnover (buying minus selling)
|                | Excess returns  | DGTW     | 4-factor alpha  |
| -------------- | --------------- | -------- | --------------- |
| High turnover  | 4 .65           | 4 .17    | 4 .72           |
|                | (2 .66)         | (2 .60)  | (2 .69)         |
| Low turnover   | 2 .89           | 2 .60    | 2 .58           |
|                | (1 .12)         | (1 .14)  | (1 .13)         |
| Difference     | 1 .76           | 1 .57    | 2 .14           |
|                | (0 .58)         | (0 .55)  | (0 .72)         |
e) Low vs. high institutional ownership (buying minus selling)
|               | Excess returns  | DGTW      | 4-factor alpha  |
| ------------- | --------------- | --------- | --------------- |
| High instown  | 1 .41           | 1 .64     | 0 .74           |
|               | (0 .77)         | (0 .98)   | (0 .44)         |
| Low instown   | 4 .65           | 4 .30     | 4 .88           |
|               | (2 .32)         | (2 .27)   | (2 .56)         |
| Difference    | −3 .24          | −2 .66    | −4 .14          |
|               | (−1 .29)        | (−1 .08)  | (−1 .63)        |

132  H. Chen, L. Cohen and U. Gurun et al. / Journal of Financial Economics 138 (2020) 118–137
Table 7
(Continued).
Panel B. Portfolio returns across trading and insider characteristics
f) Routine versus nonroutine (buying minus selling)
|                | Excess returns  | DGTW      | 4-factor alpha  |
| -------------- | --------------- | --------- | --------------- |
| Routine        | 3 .46           | 3 .89     | 4 .19           |
|                | (1 .09)         | (1 .45)   | (1 .40)         |
| Opportunistic  | 4 .54           | 4 .55     | 4 .56           |
|                | (2 .90)         | (3 .03)   | (2 .84)         |
| Difference     | −1 .08          | −0 .66    | −0 .37          |
|                | (−0 .32)        | (−0 .30)  | (−0 .45)        |
g) Insiders types (buying minus selling)
|                       | Excess returns  | DGTW     | 4-factor alpha  |
| --------------------- | --------------- | -------- | --------------- |
| All top officers      | 3 .96           | 4 .09    | 4 .10           |
|                       | (2 .84)         | (3 .21)  | (2 .97)         |
| CEO & chairman        | 3 .14           | 3 .31    | 3 .33           |
|                       | (1 .64)         | (1 .79)  | (1 .71)         |
| Rest of top officers  | 3 .52           | 2 .75    | 3 .63           |
|                       | (2 .55)         | (2 .02)  | (2 .66)         |
| Rest of insiders      | 2 .05           | 1 .56    | 1 .83           |
|                       | (1 .21)         | (0 .95)  | (1 .07)         |
| Difference            | 1 .91           | 2 .53    | 2 .27           |
|                       | (0 .93)         | (1 .28)  | (1 .07)         |
Table 8
Characteristics of checked insider profiles.
This table reports the characteristics of the insiders being tracked in our sample. These characteristics include the insider’s highest education degree
(MBA, PhD, MD), position in the firm (accountant, director, CEO, president, chairman, CFO), and graduating institution (Yale, Harvard, Princeton). The first
column reports the percentage of each type of insiders for the entire BoardEx sample. The second column reports the percentage of each type of insiders
being checked by at least one institution. The differences between the checked sample and the BoardEx sample are reported in the third column. ∗∗∗, ∗∗,
and ∗denote statistical significance at the 1%, 5%, and 10% levels, respectively.
|             | All profile  | Checked profile  | difference   |
| ----------- | ------------ | ---------------- | ------------ |
| Accountant  | 11 .25%      | 15 .55%          | 4 .30% ∗∗∗   |
| MBA         | 34 .53%      | 34 .57%          | 0 .04%       |
| PhD         | 7 .19%       | 6 .46%           | −0 .73% ∗∗∗  |
| MD          | 2 .13%       | 1 .92%           | −0 .21% ∗∗∗  |
| Director    | 70 .23%      | 54 .58%          | −15 .65% ∗∗∗ |
| CEO         | 9 .83%       | 28 .71%          | 18 .88% ∗∗∗  |
| President   | 19 .91%      | 33 .69%          | 13 .78% ∗∗∗  |
| Chairman    | 9 .49%       | 27 .28%          | 17 .80% ∗∗∗  |
| CFO         | 9 .95%       | 16 .18%          | 6 .24% ∗∗∗   |
| Harvard     | 9 .92%       | 11 .65%          | 1 .73% ∗∗∗   |
| Princeton   | 1 .53%       | 1 .91%           | 0 .38% ∗∗∗   |
| Yale        | 1 .80%       | 2 .01%           | 0 .21%       |
5.2. Characteristics of fund managers who track and mimic  firm i observed by the 13-F family k had in net sold
| insider trades  |     | shares at t.  |     |
| --------------- | --- | ------------- | --- |
• If  β
j, t is significant at the 10% level, we call the fund j
Next, we take our institutional holdings data and at-  at t a cherry picker.
tempt to isolate the fund managers within each institu-
tional investment firm whose holdings correlate most with  We then examine the geographic and educational char-
the insider trades tracked/downloaded by their institution.  acteristics of these fund managers in Table 9 . Panel A of
We label these highly correlated fund managers as cherry– Table 9 reports the distribution of top locations (by state)
picking fund managers. Specifically, for each portfolio j in  of all matched mutual fund managers, specifically the fund
the 13-F family k , we run the following regression:  managers we dub to be cherry pickers. Panel A shows that
cherry pickers are more likely to reside in Massachusetts,
α β (cid:4)
F und Direction   j,i,t  =  j,t  +  j,t  ·Insid erDirection   k,i,t  +  j,i,t  .  which has a high concentration of fundamental stock pick-
ers in the Boston area (e.g., Fidelity, Wellington, etc.) and
• FundDirection  j, i, t is in the set ( −1, 0, 1) that indicates  also Maryland (where T. Rowe Price and many other in-
the direction of the trading by the portfolio j on stock i  stitutional stock selection houses are located). Panel B
in quarter t.  then records the distribution of education backgrounds of
• InsiderDirection  k, i , t is in the set ( −1, 0, 1) that indicates
matched mutual fund managers relative to the cherry pick-
the direction of an indicator for whether the insiders at  ers. The universities with the highest absolute differences

H. Chen, L. Cohen and U. Gurun et al. / Journal of Financial Economics 138 (2020) 118–137  133
Table 9
Characteristics of cherry pickers.
This table reports the characteristics of fund managers within the matched 13-F mutual fund families. Cherry pickers are mutual fund managers whose
trades correlate positively with the insider trades tracked by the 13-F mutual fund family at or above the 90% significance level. Panel A reports the
geographic distribution of all mutual fund managers, and that of the cherry pickers, as well as the difference between the two. Panel B reports the
education background distribution of all mutual fund managers, and that of the cherry pickers, as well as the difference between the two. The last column
shows the differences between the sample of all fund managers and the sample of cherry pickers. ∗∗∗, ∗∗, and ∗ denote statistical significance at the 1%,
5%, and 10% levels, respectively.
Panel A. Geographic distribution of cherry pickers
State  Distribution of managers  Distribution of cherry pickers  Difference
| AZ  | 0 .89%   | 1 .48%   | 0 .59%      |
| --- | -------- | -------- | ----------- |
| CA  | 8 .67%   | 5 .90%   | −2 .77% ∗   |
| CO  | 0 .53%   | 0 .37%   | −0 .16%     |
| CT  | 2 .30%   | 0 .37%   | −1 .93% ∗∗  |
| FL  | 0 .53%   | 0 .37%   | −0 .16%     |
| GA  | 1 .06%   | 0 .74%   | −0 .32%     |
| IL  | 3 .89%   | 4 .43%   | 0 .53%      |
| KS  | 1 .24%   | 0 .74%   | −0 .50%     |
| MA  | 22 .66%  | 30 .63%  | 7 .97% ∗∗   |
| MD  | 7 .43%   | 11 .44%  | 4 .01% ∗    |
| MO  | 3 .19%   | 2 .58%   | −0 .60%     |
| NC  | 2 .66%   | 1 .11%   | −1 .55%     |
| NJ  | 3 .36%   | 4 .06%   | 0 .70%      |
| NY  | 20 .89%  | 21 .03%  | 0 .15%      |
| OH  | 5 .66%   | 3 .69%   | −1 .97%     |
| OK  | 0 .18%   | 0 .37%   | 0 .19%      |
| PA  | 6 .37%   | 7 .38%   | 1 .01%      |
| TX  | 6 .20%   | 1 .85%   | −4 .35% ∗∗∗ |
| WA  | 0 .18%   | 0 .00%   | −0 .18%     |
| WI  | 2 .12%   | 1 .48%   | −0 .65%     |
Panel B. Education background distribution of cherry pickers
School  Distribution of managers  Distribution of cherry pickers  Difference
| University of Wisconsin      | 5 .79%  | 7 .27%  | 1 .48% ∗∗  |
| ---------------------------- | ------- | ------- | ---------- |
| SUNY                         | 2 .79%  | 3 .50%  | 0 .71% ∗∗  |
| Harvard University           | 5 .07%  | 5 .39%  | 0 .32%     |
| University of Virginia       | 1 .60%  | 1 .75%  | 0 .15%     |
| Brown University             | 1 .09%  | 1 .23%  | 0 .15%     |
| Princeton University         | 1 .14%  | 1 .23%  | 0 .10%     |
| Yale University              | 1 .29%  | 1 .36%  | 0 .07%     |
| University of Michigan       | 1 .03%  | 1 .10%  | 0 .07%     |
| California State University  | 3 .10%  | 3 .11%  | 0 .01%     |
| Stanford University          | 2 .28%  | 2 .27%  | 0 .00%     |
| New York University          | 3 .52%  | 3 .50%  | −0 .01%    |
| Columbia University          | 3 .15%  | 3 .11%  | −0 .04%    |
| Boston College               | 1 .76%  | 1 .69%  | −0 .07%    |
| Northwestern University      | 1 .24%  | 1 .17%  | −0 .07%    |
| University of Minnesota      | 1 .24%  | 1 .17%  | −0 .07%    |
| University of Pennsylvania   | 5 .48%  | 5 .39%  | −0 .09%    |
| Dartmouth College            | 1 .81%  | 1 .56%  | −0 .25%    |
| University of Illinois       | 2 .28%  | 1 .95%  | −0 .33% ∗  |
| University of Chicago        | 5 .02%  | 4 .67%  | −0 .34%    |
| University of California     | 9 .31%  | 7 .14%  | −2 .17% ∗∗ |
between manager and cherry picker distributions are re-  cational backgrounds. Again, we define cherry–pickers as
ported.  fund managers whose trades each quarter correlate with
net checked insider trading at or above the 90% signifi-
5.3. Exploring the source of fund manager insider links  cance level cut-off. Match indicator is a dummy variable
for whether the cherry picker had searched for the in-
In Table 10 we try to pinpoint the mechanism more  sider within his portfolio. The sample includes all po-
cleanly by focusing on the manager-insider links that we  tential insiders linked by each fund manager’s portfolio
observe in the data. Specifically, we try to better under-  holdings.
stand why certain fund managers choose to follow certain  Table 10 shows that while there is still much unex-
corporate insiders. To do so, we explore the connection
plained variation in the match between institutions and
links between a cherry–picking mutual fund manager and
tracked insiders, educational background and location are
an insider, based on commonalities in location and edu-  significant predictors of this likelihood of a tracking match,

134 H. Chen, L. Cohen and U. Gurun et al. / Journal of Financial Economics 138 (2020) 118–137
Table 10
Match of insiders and cherry pickers.
This table explores potential links between cherry-picking fund managers and the insiders they track. We examine common links through locations and
education backgrounds. Cherry pickers are fund managers whose trades correlate positively with the insider trades tracked by the 13-F institution at or
above the 90% significance level. The dependent variable is a match indicator that equals one if the cherry picker searches for a given insider and zero
otherwise. The main independent variables include an education-link dummy that equals one if the cherry picker and the insider graduate from the same
school and a location-link dummy that equals one if the cherry picker and the insider are based in the state. The sample includes all potential insiders-
fund manager pairs based on fund holdings. We also control for quarter, insider-education, manager-education, insider-location, and manager-location fixed
effects. T -statistics, reported below the coefficients, are based on standard errors clustered by quarter. ∗∗∗, ∗∗, and ∗denote statistical significance at the 1%,
5%, and 10% levels, respectively.
Match indicator
Education link 0.328% ∗∗ 0.349% ∗∗∗ 0.325% ∗∗∗ 0.370% ∗∗∗ 0.668% ∗∗∗ 0.391% ∗∗∗
(2.64) (2.76) (2.75) (3.85) (6.20) (3.91)
Location link 1.42% ∗∗∗ 1.40% ∗∗∗ 1.31% ∗∗∗ 0.955% ∗∗∗ 0.501% ∗∗ 0.502% ∗∗
(4.84) (4.98) (4.77) (3.92) (2.15) (2.20)
Lag match indicator 21.9% ∗∗∗ 18.9% ∗∗∗ 20.04% ∗∗∗ 17.91% ∗∗∗
(12.32) (11.86) (11.39) (11.26)
Quarter FE No Yes Yes Yes Yes Yes
Insider education FE No No No Yes No Yes
Manager education FE No No No Yes No Yes
Insider location FE No No No No Yes Yes
Manager location FE No No No No Yes Yes
Adj-R 2 0.0005 0.0141 0.0303 0.0533 0.0455 0.0618
No. obs. 1748,892 1748,892 1748,892 1748,892 1705,546 1705,546
even controlling for past matching, as well as time fixed ef- institutions following these tracked insider trades relative
fects, education fixed effects, and geography fixed effects. to their initial values) in Online Appendix Table A3. The
Collectively, the findings in Tables 9 and 10 are consis- results reported in Online Appendix Tables A2 and A3 are
tent with the idea that fund managers choose to track and broadly consistent with the evidence we presented in Table
mimic the trades of the specific insiders who not only pos- 6. 7
sess the most valuable information but also those with To further motivate the timing convention used in Table
whom they have lower-cost channels for obtaining private 6 , we collect an alternate source of institutional holdings
information. at the daily level from the ANcerno database described
earlier. This data contains daily stock-level holdings and
6. Alternate timing conventions, daily trading records, trades at the institution level for a subset of our overall
and robustness sample (the description of our matching of this institu-
tional data to the precise fund-manager level is contained
We also explore a variety of alternate timing conven- in Section 3 ). Using this data, we can granularly test how
tions, as well as novel data on the daily trading behavior quickly institutions trade following their tracking of insider
of institutions to verify the robustness of our findings, and trades. Fig. 2 tabulates the proportion of gross purchases
solidify the interpretation of our results. of stock by institutions over a number of trading days af-
First, in Online Appendix Table 1, we re-run the return ter checking that insiders had purchased a stock in net.
predictability analysis from Table 6 but impose a longer lag Fig. 3 presents the analogous results for sales of stocks, as
structure in the return tests. In Table A1 we require the opposed to purchases. Both Figs. 2 and 3 paint a similar
insider trade and download dates to occur in the quarter picture: most institutional trading that follows in the di-
prior to any subsequent trades by the fund manager and rection of insider trading happens quickly, within 30 days,
then explore returns in the quarter following those fund and far less happens right before or right after that 30-day
manager trades. We note that this builds in a minimum of window post-insider trade. 8 These results suggest that our
90 days from the insider trade date to the beginning of the return predictability results in Table 6 are highly unlikely
measured future return period. As noted earlier, given that to be an artifact of institutions trading before the insider
the insider trading literature has shown that the returns trade filing that they subsequently download.
to following insider trades primarily accrue in the 30 days Moreover, we use the ANcerno sample to explore the
immediately after the reported insider trade dates, the idea return results of tracked trades in a setting where we
of forcing our portfolio tests to wait a minimum of three can measure the tracking and precise trade timing of in-
full months after the insider trade dates to measure any stitutional managers. In particular, we see the exact date
return benefits of insider following is a conservative ap-
proach. 7 In Online Appendix Table A4 we exclude the last two years of our
Online Appendix Tables A2 and A3 show two alterna- sample (post-2013) to address the concern that there is staleness in the
tive weighting schemes to the equal weighting we include Thomson reported holdings data. The portfolio results remain very similar
in the main analysis. In particular, we show the results (large and significant).
8 From Figs. 2 and 3 , we run formal chi-square tests of homogeneity of
using value weighting (using the holding weights of the
distributions across the bins of institutional trading following the insider
tracked insider positions) in Online Appendix Table A2 and trade we reject the null of equality of distributions ( p < 0.001) for the case
trade weighting (putting larger weights on larger trades by of both buys ( Fig. 2 ) and sells ( Fig. 3 ).

H. Chen, L. Cohen and U. Gurun et al. / Journal of Financial Economics 138 (2020) 118–137 135
Fig. 2. This figure shows the proportion of gross buying of a stock by institutions over the N (ranging from 1 to 150) trading days after the institution
checks insider-trading filings of the firm. By construction, the bars in the [0, 150] window sum up to 100% of all buys by institutions. For reference, we
also show institutional buys in the 30 days before checking the insider buy.
Fig. 3. This figure shows the proportion of gross selling of a stock by institutions over the N (ranging from 1 to 150) trading days after the institution
checks insider-trading filings of the firm. By construction, the bars in the [0, 150] window sum up to 100% of all sells by institutions. For reference, we
also show institutional sells in the 30 days before checking the insider sell.
on which the trade is executed by the manager following mance that we show on these tracked trades continues
the tracking of the insider trade. Although this is a much for a number of months following the tracked insider and
smaller sample — both in the cross-section and time se- institution trading in the same direction. Importantly, the
ries — and so the power is lower, we still see patterns of cumulative returns do not immediately reverse, suggest-
future returns for these tracked trades that are consistent ing that the information in tracked trades is important for
with the evidence we show using the 13-F filings. If an AN- fundamental firm value, and is only revealed following the
cerno institution downloads an insider form and trades in information-rich dual trading by insider and linked institu-
the same direction as this insider over the next 15 trad- tion.
ing days, we classify these trades as following the insider.
We plot the subsequent cumulative DGTW returns of these 7. Conclusion
following trades in Fig. 4 .
In Online Appendix Fig. A1 we also investigate the long- With the proliferation of information signals in both
run returns to tracked insider trades by fund managers. quantity and dimensionality in recent decades, investors
Specifically, we show in this figure that the outperfor- face an increasingly complex portfolio choice problem.

136 H. Chen, L. Cohen and U. Gurun et al. / Journal of Financial Economics 138 (2020) 118–137
Fig. 4. We plot the subsequent cumulative DGTW-adjusted returns (along with the 95% confidence interval) of tracked insider trades. Specifically, if an
ANcerno institution downloads an insider form and trades in the same direction as the insider over the next 15 trading days, we classify these trades as
tracked insider trades, and report the average DGTW-adjusted returns of these trades.
How does an investor reduce the dimensionality of the Stepping back, as the costs of producing, disseminat-
investment problem sufficiently to know which signals to ing, collecting, and processing information continue to fall,
track and collect? In this paper, we provide novel evidence signal proliferation will only accelerate. This will make di-
to shed light on this investment process, giving micro- mensionality reduction a growing problem facing investors
foundations for the information collection and utilization for the foreseeable future. We believe that our study —us-
process of large delegated portfolio managers. Specifically, ing novel, rich, detailed data on fund manager tracking and
using web traffic on the SEC’s EDGAR server between 2004 trading behavior — is a first step to micro-founding and
and 2015, we find that mutual fund managers track a very understanding successful attempts to do precisely this. Fu-
particular subset of firms and insiders. In addition, fund ture research should push ahead even further to establish
manager tracking activity not only remains persistent over alternate ways that investors can solve this problem and
time, but also has powerful implications for their portfolio engage as important information collectors and price set-
choice. ters in modern capital markets.
Moreover, managers seem able to know precisely which
References
of their tracked insiders’ trades (e.g., Jamie Dimon’s trades)
to follow and which not to, as the trades they track
Barber, B. , Odean, T. , 2008. All that glitters: the effect of attention and
and choose to act upon significantly outperform those
news on the buying behavior of individual and institutional investors.
that they track and choose not to trade along with. This Rev. Financ. Stud. 21, 785–818 .
tracked-trade outperformance holds broadly across firm Bettis, C. , Coles, J. , Lemmon, M. , 20 0 0. Corporate policies restricting trad-
ing by insiders. J. Financ. Econ. 57, 191–220 .
characteristics (e.g., small and large firms, value and
Bozanic, Z. , Hoopes, J.L. , Thornock, J.R. , Williams, B.M. , 2017. IRS attention.
growth firms, high and low past return firms); additionally, J. Account. Res. 55, 79–114 .
it holds even considering only the most information-rich Carhart, M. , 1997. On persistence in mutual fund performance. J. Financ.
52, 57–82 .
subsets of insider trades (e.g., opportunistic insider trades
Chevalier, J. , Ellison, G. , 1999. Are some mutual fund managers better than
and trades by top executives). Last, the abnormal returns others? Cross-sectional patterns in behavior and performance. J. Fi-
that following these tracked trades continue to accrue for nanc. 54, 875–899 .
Clarke, J. , Dunbar, C. , Kahle, K.M. , 2001. Long-run performance and in-
the quarters following the trades and do not reverse, sug-
sider trading in completed and canceled seasoned equity offerings. J.
gesting that the information contained in the trades is im- Financ. Quant. Anal. 36, 415–430 .
portant for fundamental firm value, and is revealed and in- Cohen, L. , Lou, D. , 2012. Complicated firms. J. Financ. Econ. 83, 383–
corporated into firm value only following the information- 400 .
Cohen, L. , Lou, D. , Malloy, C. , 2016. Cloaked trading. J. Invest. Consult. 17,
rich tracked trades. While a number of factors likely deter- 207–248 .
mine the precise choice of such information flow, we pro- Cohen, L. , Frazzini, A. , 2008. Economic links and predictable returns. J. Fi-
pose and verify two significant predictors: close proximi- nanc. 63, 1977–2011 .
Cohen, L. , Frazzini, A. , Malloy, C. , 2008. The small world of investing:
ties and alumni-network connections between fund man-
board connections and mutual fund returns. J. Political Economy 116,
agers and firm insiders. 951–979 .

H. Chen, L. Cohen and U. Gurun et al. / Journal of Financial Economics 138 (2020) 118–137 137
Cohen, L. , Malloy, C. , Pomorski, L. , 2012. Decoding inside information. J. Jagolinzer, A. , 2009. SEC Rule 10b5-1 and insiders’ strategic trade. Manage
Financ. 67, 1009–1043 . Sci. 55, 224–239 .
Coval, J. , Moskowitz, T. , 1999. Home bias at home: local equity preference Jeng, L. , Metrick, A. , Zeckhauser, R. , 2003. Estimating the returns to in-
in domestic portfolios. J. Financ. 54, 2045–2074 . sider trading: a performance-evaluation perspective. Rev. Econ. Stat.
Coval, J. , Moskowitz, T. , 2001. The geography of investment: informed 85, 453–471 .
trading and asset prices. J. Political Economy 109, 811–841 . Jensen, M.C. , 1968. The performance of mutual funds in the period
Daniel, K. , Grinblatt, M. , Titman, S. , Wermers, R. , 1997. Measuring mutual 1945–1964. J. Financ. 23, 389–416 .
fund performance with characteristic-based benchmarks. J. Financ. 52, Kahle, K. , 20 0 0. Insider trading and the long-run performance of new se-
394–415 . curity issues. J.Corpor. Financ. 6, 25–53 .
DellaVigna, S. , Pollet, J. , 2006. Investor inattention, firm reaction, and Fri- Ke, B. , Huddard, S. , Petroni, K. , 2003. What insiders know about future
day earnings announcements. J. Financ. 64, 709–749 . earnings and how they use it: evidence from insider trades. J. Ac-
Drake, M.S. , Roulstone, D.T. , Thornock, J.R. , 2015. The determinants and count. Econ. 35, 315–346 .
consequences of information acquisition via EDGAR. Contemp. Ac- Lakonishok, J. , Lee, I. , 2001. Are insiders’ trades more informative? Rev.
count. Res. 32, 1128–1161 . Financ. Stud. 14, 79–111 .
Duffie, D. , 2010. Asset price dynamics with slow-moving capital. J. Financ. Lee, C.M.C. , Ma, P. , Wang, C. , 2015. Search-based peer firms: aggregating
65, 1237–1267 . investor perception through internet co-searches. J. Financ. Econ. 116,
Gibbons, B., Iliev, P., Kalodimos, J., Analyst Information Acquisition Via 410–431 .
EDGAR. Unpublished working paper, Penn State University. Li, F.W. , Sun, C. , 2018. Information Acquisition and Expected returns: Ev-
Goldstein, M.A. , Irvine, P. , Kandel, E. , Wiener, Z. , 2009. Brokerage com- idence from EDGAR Search Traffic. Singapore Management University
missions and institutional trading patterns. Rev. Financ. Stud. 22, Unpublished working paper .
5175–5212 . Lin, J.C. , Howe, J. , 1990. Insider trading in the OTC market. J. Financ. 45,
Grinblatt, M. , Sheridan, T. , 1989. Mutual fund performance: an analysis of 1273–1284 .
quarterly portfolio holdings. J. Bus. 62, 394–415 . Lorie, J. , Niederhoffer, V. , 1968. Predictive and statistical properties of in-
Grinblatt, M. , Sheridan, T. , 1993. Performance measurement without sider trading. J. Law Econom. 11, 35–53 .
benchmarks: an examination of mutual fund returns. J. Bus. 66, Loughran, T. , McDonald, B. , 2017. The Use of EDGAR filings by investors. J.
47–68 . Behav. Financ. 18, 231–248 .
Grinblatt, M. , Sheridan, T. , Wermers, R. , 1995. Momentum investment Malkiel, B.G. , 1995. Returns from investing in equity mutual funds
strategies, portfolio performance, and herding: a study of mutual fund 1971-1991. J. Financ. 50, 549–572 .
behavior. Am. Econ. Rev. 85, 1088–1105 . Marin, J. , Olivier, J. , 2008. The dog that did not bark: insider trading and
Gruber, M.J. , 1996. Another puzzle: the growth in actively managed mu- crashes. J. Financ. 63, 2429–2476 .
tual funds. J. Financ. 51, 783–810 . Massa, M. , Simonov, A. , 2011. Is college a focal point of investor life? Rev
Hirshleifer, D. , Teoh, S.H. , 2003. Limited attention, information disclosure, Financ 15, 757–797 .
and financial reporting. J. Account. Econom. 36, 337–386 . Merton, R. , 1987. A simple model of capital market equilibrium with in-
Holzman, E. , Marshall, N.T. , Schmidt, B. , 2019. Who’s On the Hot Seat For complete information. J. Financ. 42, 483–510 .
an SEC Investigation and How Do They respond?. Ohio State Univer- Piotroski, J. , Roulstone, D. , 2005. Do insider trades reflect contrarian be-
sity Unpublished working paper . liefs and superior knowledge about cash flow realizations? J. Account.
Hong, H. , Stein, J. , 1999. A unified theory of underreaction, momentum Econom. 39, 55–81 .
trading, and overreaction in asset markets. J. Financ. 54, 2143–2184 . Puckett, A. , Yan, X. , 2011. The interim trading skills of institutional in-
Hong, H. , Tourus, W. , Valkanov, R. , 2007. Do industries lead the stock mar- vestors. J. Financ. 66, 601–633 .
ket? J. Financ. Econ. 83, 367–396 . Rozeff, M. , Zaman, M. , 1988. Market efficiency and insider trading: new
Hong, H. , Kubik, J.D. , Stein, J.C. , 2005. Thy neighbor’s portfolio: word-of– evidence. J. Bus. 61, 25–44 .
mouth effects in the holdings and trades of money managers. J. Fi- Ravina, E. , Sapienza, P. , 2010. What do independent directors know? Rev.
nanc. 60, 2801–2824 . Financ. Stud. 23, 962–1003 .
Hou, K. , 2007. Industry information diffusion and the lead-lag effect in Seyhun, H.N. , 1986. Insiders’ profits, costs of trading, and market effi-
stock returns. Rev. Financ. Stud. 20, 1113–1138 . ciency. J. Financ. Econ. 16, 189–212 .
Hu, G. , McLean, R.D. , Pontiff, J. , Wang, Q. ,2013. The year-end trading activ- Seyhun, H.N. , 1988. The information content of aggregate insider trading.
ities of institutional investors: evidence from daily trades. Rev. Financ. J. Bus. 61, 1–24 .
Stud. 27, 1593–1614 . Sias, R.W. , Whidbee, D.A. , 2010. Insider trades and demand by institu-
Huberman, G. , Regev, T. , 2001. Contagious speculation and a cure for can- tional and individual investors. Rev. Financ. Stud. 23, 1544–1595 .
cer: a nonevent that made stock prices soar. J. Financ. 56, 387–396 . Wermers, R. , 1997. Momentum Investment Strategies of Mutual funds,
Iliev, P. , Kalodimos, J. , Lowry, M. , 2018. Investors’ Attention to Corporate Performance persistence, and Survivorship Bias. University of Col-
Governance. Penn State University Unpublished working paper . orado Unpublished working paper .
Jaffe, J. , 1974. Special information and insider trading. J. Bus. 47, 410–
428 .