CENTRALIZED ELECTRONIC DISCLOSURE SYSTEM

AND FINANCIAL STATEMENT COMPARABILITY

by

Yang Zhang

APPROVED BY SUPERVISORY COMMITTEE:

___________________________________________
Ningzhong Li, Co-Chair

___________________________________________
Jieying Zhang, Co-Chair

___________________________________________
William M. Cready

___________________________________________
Stanimir Markov

___________________________________________
Suresh Radhakrishnan

Copyright 2025

Yang Zhang

All Rights Reserved

To my family

CENTRALIZED ELECTRONIC DISCLOSURE SYSTEM

AND FINANCIAL STATEMENT COMPARABILITY

by

YANG ZHANG, BEng, BEcon

DISSERTATION

Presented to the Faculty of

The University of Texas at Dallas

in Partial Fulfillment

of the Requirements

for the Degree of

DOCTOR OF PHILOSOPHY IN

MANAGEMENT SCIENCE

THE UNIVERSITY OF TEXAS AT DALLAS

May 2025

ACKNOWLEDGMENTS

I am very grateful for the thoughtful guidance and continuous support of my dissertation committee:

Ningzhong  Li  (Co-Chair),  Jieying  Zhang  (Co-Chair),  Bill  Cready,  Stan  Markov,  and  Suresh

Radhakrishnan. This dissertation would not have been possible without their invaluable insights

and  encouragement.  I  would  like  to  thank  many  other  faculty  and  visiting  scholars  for  their

teaching, mentorship, and inspiration: Ashiq Ali, Rafael Copat, Zhonglan Dai, Umit Gurun, Ying

Huang,  June  Huang,  Surya  Janakiraman,  Ryan  Kim,  Botir  Kobilov,  Maria  Loumioti,  Ram

Natarajan, Jedson Pinto, Federico Siano, Kirti Sinha, Guochao Yang, Yuan Zhang, and Yibin Zhou.

Special thanks to Gil Sadka and Bugra Ozel  for their efforts as PhD coordinators and Rebecca

Files for her guidance on teaching. I am grateful to Jianming Ye for introducing me to the academic

profession and Zhenlong Zheng for his continued support. I would also like to acknowledge the

friendship of the PhD group and visiting students: Lanru Ai, Hangu Chen, Grace Gu, Shan Guo,

Jongha Kim, Jiapeng He, Liping Huang, Gavin Liu, Sunil Parupati, MV Shivaani, Cong Tao, Berk

Yayvak, Ye Zhang, and Junfei Zhou. Naming everyone who supported me along this journey is

nearly impossible. With the risk of omitting some, I would like to express my thanks to: Wangxin

He, Zhenqi Hu, Wenwei Lin, Qiang Liu, Yangxiao Lu, Benda Yin, Zhan Zhang; my friends from

Alien Alliance, Zhifeng, 204, QQ Group, 1512, and the RFA program. I thank the participants at

the Lone Star Accounting Conference and the AAA/Deloitte Foundation/J. Michael Cook Doctoral

Consortium  for  their  helpful  feedback  and  suggestions.  Finally,  I  am  incredibly  grateful  to  my

family and Adina for their love and unwavering support. I could not have done this without them.

April 2025

v

CENTRALIZED ELECTRONIC DISCLOSURE SYSTEM

AND FINANCIAL STATEMENT COMPARABILITY

Yang Zhang, PhD
The University of Texas at Dallas, 2025

ABSTRACT

Supervising Professors:  Ningzhong Li, Co-Chair
Jieying Zhang, Co-Chair

Prior  studies  focus  on  the  role  of  accounting  standards  and  economic  agents  (e.g.,  auditors  or

institutional  investors)  in  shaping  financial  statement  comparability.  In  this  study,  I  examine

whether  information  dissemination  technology,  such  as  the  adoptions  of  centralized  electronic

disclosure  systems  (CEDS),  improves  financial  statement  comparability.  Using  the  staggered

adoption  of  CEDS  around  the  world,  I  find  that  financial  statement  comparability  increases

significantly after the implementation of CEDS. Moreover, the improvement in comparability is

stronger  in  highly  competitive  industries  and  more  financially  dependent  industries,  consistent

with that learning from peers and competing for investor attention are two potential mechanisms

through  which  CEDS  adoptions  increase  comparability.  Cross-sectional  tests  show  that  the

increases in comparability are more pronounced when enforcements are stronger (i.e., in markets

where  the  CEDS  is  operated  by  regulators,  regulatory  environments  are  better),  pre-existing

financial  markets  are  more  efficient,  and  information  infrastructure  is  more  prepared  (i.e.,  pre-

vi

existing Internet usages are higher). My study is the first to document that the worldwide adoption

of CEDS improves financial statement comparability.

vii

TABLE OF CONTENTS

ACKNOWLEDGMENTS .............................................................................................................. v

ABSTRACT .................................................................................................................................. vi

LIST OF FIGURES ........................................................................................................................ x

LIST OF TABLES ........................................................................................................................ xi

CHAPTER 1  INTRODUCTION .................................................................................................. 1

CHAPTER 2  MOTIVATION AND HYPOTHESIS DEVELOPMENT ..................................... 6

2.1

2.2

2.3

Institutional Background ......................................................................................... 6

Prior Literature and Motivation .............................................................................. 9

Hypothesis Development ...................................................................................... 12

CHAPTER 3  RESEARCH DESIGN .......................................................................................... 15

3.1  Measuring Comparability ..................................................................................... 15

3.2

Regression Specification ....................................................................................... 16

CHAPTER 4  DATA ................................................................................................................... 19

4.1

4.2

4.3

CEDS Adoption Dates .......................................................................................... 19

Sample Selection ................................................................................................... 19

Summary Statistics ................................................................................................ 19

CHAPTER 5  EMPIRICAL RESULTS ....................................................................................... 23

5.1

5.2

CEDS Adoptions and Financial Statement Comparability ................................... 23

Cross-sectional Analyses ...................................................................................... 26

5.2.1  Platform Characteristics ............................................................................ 26

5.2.2  Regulatory Environment ........................................................................... 28

5.2.3  Pre-Existing Market and Technology Developments ............................... 29

5.3  Mechanism Analysis ............................................................................................. 33

5.3.1  Learning from Peers .................................................................................. 33

5.3.2  Competing for Investor Attention ............................................................. 34

5.3.3  2×2 Subsample Analysis .......................................................................... 35

viii

5.4

5.5

Stacked Regression ............................................................................................... 38

Robustness Tests ................................................................................................... 38

5.5.1

Including the U.S. and Canada .................................................................. 38

5.5.2  Dropping Observations with Constant Treatment Status .......................... 38

5.5.3  Entropy Balanced Sample ......................................................................... 41

5.5.4  Placebo Adoption Dates ............................................................................ 43

5.5.5  Specification Curve Analysis .................................................................... 44

5.5.6  Alternative Measure of Comparability ...................................................... 45

CHAPTER 6  CONCLUSION ..................................................................................................... 49

APPENDIX    VARIABLE DEFINITIONS ................................................................................. 50

REFERENCES ............................................................................................................................. 52

BIOGRAPHICAL SKETCH ........................................................................................................ 56

CURRICULUM VITAE

ix

LIST OF FIGURES

Figure 1. Firm Disclosures On CEDS (Hong Kong CEDS) ........................................................... 9

Figure 2. Firm Disclosures On Firm’s Website (Tencent) ........................................................... 10

Figure 3. Effects Of CEDS Adoptions On Financial Statement Comparability Over Time ........ 25

Figure 4. Falsification Test Using Randomly Assigned CEDS Adoption Dates .......................... 45

Figure 5. Robustness Tests Using Specification Curve Analysis ................................................. 46

x

LIST OF TABLES

Table 1. Sample Composition, Adoption Dates, And Operator Type .......................................... 21

Table 2. Summary Statistics ......................................................................................................... 22

Table 3. Centralized Electronic Filing System And Financial Statement Comparability ............ 24

Table 4. Cross-sectional Analysis: Platform Characteristics ........................................................ 27

Table 5. Cross-sectional Analysis: Regulatory Environment ....................................................... 30

Table 6. Cross-sectional Analysis: Pre-Existing Market And Technology Developments .......... 32

Table 7. Mechanism Analysis ....................................................................................................... 36

Table 8. Stacked Regression Results ............................................................................................ 39

Table 9. Including U.S. And Canada ............................................................................................ 40

Table 10. Robustness Tests ........................................................................................................... 42

Table 11. Alternative Measure of Comparability ......................................................................... 48

xi

CHAPTER 1

INTRODUCTION

Financial statement comparability is essential to the usefulness of accounting information

(Financial Accounting Standards Board, 2010). Despite its importance, relatively little is known

about  the  factors  that shape financial statement  comparability. Prior studies  that examine these

factors  mainly  focus  on  the  role  of  accounting  standards,  such  as  the  adoption  of  IFRS,  and

economic  agents,  including  auditors  or  institutional  investors  (e.g.,  Lang,  Maffett,  and  Owens,

2010; Barth, Landsman, Lang, and Williams, 2012; Francis, Pinnuck, and Watanabe, 2014; Fang,

Maffett,  and  Zhang,  2015).  In  this  study,  I  investigate  the  role  of  information  dissemination

technologies in enhancing financial statement comparability. Specifically, I examine whether the

adoption  of  centralized  electronic  disclosure  systems  (CEDS)  improves  financial  statement

comparability.

The centralized electronic disclosure systems, such as the SEC’s EDGAR (i.e., Electronic

Data Gathering, Analysis, and Retrieval system), gather documents from public companies into a

central  database,  which  allows  users  to  retrieve  and  analyze  these  companies’  disclosures

conveniently.  By disseminating  firms’ financial disclosures from  a centralized digital database,

CEDS reduce the costs to search and obtain firms’ financial disclosures (Sran, Tuijn, and Vollon,

2024). The introduction of CEDS is likely to increase financial statement comparability for several

reasons. First, CEDS lower firms’ costs in collecting and analyzing peers’ financial information

and  allow  firms  to  benchmark  against  peers  more  timely  and  efficiently.  Since  firms  have

incentives to learn from and mimic peers (e.g., Manski, 1993; De Franco, Hou, and Ma, 2023),

CEDS are likely to increase firms’ capabilities in mimicking peers’ reporting and thus become

1

more  comparable  to  peers  (McClure,  Shi,  and  Watts  2021).  Second,  CEDS  lower  investors’

information  processing  costs  and  allows  investors  to  analyze  firms  (e.g.,  industry  peers,  firms

along the supply chains) more timely and efficiently (Sran et al., 2024). This increases investors’

investment opportunity set and in turn increases firms’ pressure to compete for financing. Because

a firm with low accounting comparability is difficult to value, CEDS are likely to increase firms’

incentives to have more comparable reporting with peers to facilitate external financing. Therefore,

I expect the financial statement comparability of public firms to increase following the adoption

and implementation of CEDS.

To  examine  whether  CEDS  increases  financial  statement  comparability,  I  exploit  a

relatively new setting, i.e., the staggered adoption of CEDS platforms around the world. Since the

adoption dates vary significantly across countries/regions, the international setting allows me to

use a difference-in-difference design to examine the accounting comparability before and after a

country adopts CEDS, using countries that have not adopted CEDS as the control group.

My sample consists of 28 countries/regions starting from 1992 to 2017, three years before

the first CEDS adoption in Taiwan and three years after the last CEDS adoption in Singapore. I

obtain  the  adoption  dates  of  CEDS  from  McClure  et  al.  (2021).  My  final  sample  consists  of

259,775 firm-years, representing 25,362 unique firms. I do not include the U.S. and Canada in my

main  sample  because  their  large  number  of  firms  will  likely  dominate  the  finding.  However,  I

include the U.S. and Canada in additional analyses.

Following Francis et al. (2014), my main measure of financial statement comparability is

the closeness of accruals. Using a difference-in-difference approach, I find robust evidence that

financial statement comparability increases significantly after the implementation of CEDS. The

2

magnitude of the estimated effect suggests that the result is economically significant. Based on my

accrual distance measure, the increase in comparability after CEDS adoptions is over 20% of the

sample mean.

Next, I examine the heterogenous effects of CEDS adoption across country/region. I expect

the effects of the CEDS to vary with regulatory environment and pre-existing infrastructure (e.g.,

Daske, Hail, Leuz, and Verdi, 2008; Christensen, Hail, and Leuz, 2016). I find that the effects of

CEDS adoption on comparability are more pronounced in countries/regions where the CEDS is

operated by regulators as opposed to by third parties, in countries/regions with better regulatory

environments, and in countries/regions with higher initial financial markets efficiency and higher

initial Internet usage.

Next,  I  explore  two  potential  mechanisms  that  might  drive  the  effect  of  CEDS  on

comparability.  First,  I  argue  that  the  adoption  of  CEDS  allow  firms  to  learn  from  peers,  thus

increasing comparability. I expect a firm’s incentive to learn from its industry peers to increase

with industry competition. Consistent with learning being a potential channel through which CEDS

affect comparability, I find that the effects of CEDS adoptions on financial statement comparability

are more pronounced for firms in highly competitive industries. Second, I also argue that CEDS

could increase firms’ incentives to be more comparable to peers to facilitate external financing.

Thus, I examine whether the estimated effects are more pronounced for firms in industries that are

financially dependent. Consistent with the need for external financing being a potential mechanism

through which CEDS affects comparability, I find that the effects of CEDS on comparability are

more pronounced for firms in financially dependent industries.

3

Reproduced with permission of copyright owner. Further reproduction prohibited without permission.

