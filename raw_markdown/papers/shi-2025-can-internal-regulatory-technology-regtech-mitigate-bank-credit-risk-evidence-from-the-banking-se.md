ResearchinInternationalBusinessandFinance75(2025)102780
Contents lists available at ScienceDirect
Research in International Business and Finance
journal homepage: www.elsevier.com/locate/ribaf
Can internal regulatory technology (RegTech) mitigate bank
credit risk? Evidence from the banking sector in China
Zhengxu Shia, Yufei Xiaa,*, Lingyun Heb, Naili Suna, Qiong Zhenga
aBusiness School, Jiangsu Normal University, Xuzhou, Jiangsu 221116, PR China
bSchool of Economics and Management, China University of Mining and Technology, Xuzhou, Jiangsu 221116, PR China
A R T I C L E I N F O A B S T R A C T
JEL Classification: We empirically investigate the impact of internal RegTech on bank credit risk with panel data
G21 from 141 Chinese banks from 2011 to 2022. We initially constructed a bank-level RegTech index
G38 by mining banks’ annual reports. We reveal that internal RegTech can significantly mitigate bank
O33
credit risk. Concretely, a one-standard-deviation increase in internal RegTech level leads to a
Keywords: 7.39–11.90 % decrease in bank credit risk. Regulatory intensity, income diversification, and
Internal RegTech
charter value are identified as potential channels. The cross-sectional analysis demonstrates that
Credit risk
the credit risk mitigation effect of internal RegTech is more pronounced in non-listed and low
Financial regulation
Text mining administrative-expense banks. Our main conclusions remain robust after addressing potential
Panel data endogeneity issues, ruling out the potential effect of bank financial technology, alternative
proxies for the dependent variable, alternative sample periods, and clustering of standard errors.
In further analysis, we show the influential roles of the compliance application and technological
foundation in the internal RegTech subindices and reveal the de-branching effect of internal
RegTech.
1. Introduction
Credit risk refers to the possibility of loss because a debtor defaults on a certain credit line. Credit risk of banks not only erodes bank
liquidity and profitability (Abdelaziz et al., 2020; Berger and DeYoung, 1997) but also increases the banking sector’s vulnerability
(Salas and Saurina, 2002). Moreover, it may also trigger broader economic instability and financial recessions (Reinhart and Rogoff,
2011). Specifically, credit risk is even the reason behind the start of various economic crises, e.g., the 1997 Asian financial crisis, the
Global Financial Crisis (GFC), and the European debt crisis (Naili and Lahrichi, 2022). Financial regulators, therefore, have prioritized
the mitigation of credit risk as a key objective of bank regulation, among other regulatory goals such as consumer protection, financial
stability, and financial crime prevention.
The Basel Framework develops primary global standards for the prudential regulation of banks. The Basel III maintains the concept
of "three pillars": minimal capital requirements (pillar 1), supervisory review process (pillar 2), and disclosure requirements (pillar 3).
The three pillars currently apply to various domains, including credit, market, operational, and liquidity risks. Although pillar 1 is
designed for mitigating risk, some scholars, however, criticized the effectiveness of capital charges since (1) it may also incentive banks
to undertake excessive risks to make up for the costs resulting from capital charges (Gorton and Winton, 2017), (2) it may spur
* Corresponding author.
E-mail addresses: 2020220047@jsnu.edu.cn(Z. Shi), 6020180093@jsnu.edu.cn(Y. Xia), Lingyun_he@cumt.edu.cn(L. He), sunnaili@jsnu.edu.cn
(N. Sun), zhengqiong@cumt.edu.cn(Q. Zheng).
https://doi.org/10.1016/j.ribaf.2025.102780
Received 23 May 2024; Received in revised form 26 December 2024; Accepted 25 January 2025
Availableonline30January2025
0275-5319/©2025ElsevierB.V.Allrightsarereserved,includingthosefortextanddatamining,AItraining,andsimilartechnologies.

Z. Shi et al. R e s e a r c h i n I n t e r n a t i o n a l B u s i n e s s a n d F i n a n c e 75(2025)102780
financial innovation and regulatory arbitrage (e.g., securitization) (D. He et al., 2023a, 2023b; Lundtofte and Nielsen, 2019), and (3)
the procyclicality of capital requirements (Andersen, 2011).
The function of pillar 2 is twofold: assessing banks’ capital adequacy and reviewing such assessment by regulators. Once de-
ficiencies or weaknesses are identified in the supervisory review process, the regulators may require banks to correct their wrong
behaviors. As a final example, many countries may impose regulatory restrictions on banks to limit the entrance of non-lending
businesses (e.g., secularization or insurance underwriting) and, therefore, mitigate risk (Gonza´lez, 2005). There are two opposing
opinions on the influence of regulatory restrictions on financial stability, suggesting that strict restrictions on banks may lead to a
stable (Barakat and Hussainey, 2013; Bouteska et al., 2023; A. Zhang et al., 2020) or fragile (Cardillo et al., 2024; Danisman and
Demirel, 2019; Fiordelisi and Mare, 2014) banking system.
The market principle (pillar 3) requires the disclosure of capital and liquidity adequacy and risk management processes. Some
scholars have focused on the risk-mitigation effect of disclosure requirements (Bourgain et al., 2012; Elamer et al., 2020). Possible
channels can be summarized as (1) forcing the banks to produce more accurate financial reports and thus alleviating information
asymmetry, (2) boosting private monitoring (Barth et al., 2004), and (3) avoiding or correcting regulatory oversight (Chronopoulos
et al., 2024). Contrary views, however, still exist, providing two explanations of which disclosure requirements may undermine the
banking system’s stability. Information disclosure will inevitably entail compliance costs and incentive free-riding of monitoring
information (Bischof et al., 2022). Furthermore, the interbank linkage opens up a channel through disclosure and bank stability.
Specifically, when disclosure of one bank contains valuable information on another, deposits may overreact to negative information
and lead to credit risk contagion (Ko¨nig-Kersting et al., 2022).
The continuous debates on the role of the three pillars for credit risk mitigation highlight the necessity of strict implementation and
timely adjustment of the regulations. However, in traditional bank regulations, low-frequency data reporting and on-site inspection
may remain the information asymmetry among the regulators and financial institutions and impend the implementation of regulatory
standards. Moreover, traditional regulations can hardly cope with new technology-based products like cryptocurrencies. The emerging
regulatory technology (RegTech) seems to modify the landscape of bank regulations and contribute to implementing and adjusting the
regulations. The Financial Conduct Authority in the United Kingdom initially coined RegTech to describe ‘the application of cutting-
edge technology in facilitating financial regulation and compliance’ (Packin, 2018). RegTech is regarded as a sub-division of financial
technology (FinTech) (Anagnostopoulos, 2018). Notably, RegTech and FinTech are two related but distinct concepts. The primary
focus of the former lies in reducing compliance costs and improving regulatory capability, while the prime goal of FinTech is to boost
efficiency and financial innovation. The presence of RegTech is attributed to policy- and technology-driven factors: as technology
becomes increasingly integrated with finance and the scope and complexity of financial services expand, credit risk management in
banking sectors is encountering new challenges for both banks and regulators: (1) the massive post-GFC regulations impose heavy
compliance burden to banks on monitoring and reporting (Silva et al., 2017). Based on a survey conducted by Deloitte,1compliance
costs have been raised by over 60 % for retail and corporate banks since the GFC. The booming costs hinder banks’ profitability and
spur the economic incentives for banks to minimize them (Anagnostopoulos, 2018). Consequently, RegTech was initially proposed for
the banking industry to boost operational efficiency and lower compliance costs. (2) The complexities introduced by the evolution of
FinTech and the advent of innovative financial derivatives make it more difficult to identify and mitigate credit risks using traditional
supervision tools. Regulators and financial institutions, therefore, expect more granular and effective supervision tools to minimize the
risk of regulatory capture, respond to the digital nature of FinTech, and efficiently monitor the financial market participants (Arner
et al., 2016). Accordingly, RegTech has also been applied as regulatory tools to deal with the technology-driven FinTech products.
RegTech comprises three phases (Arner et al., 2016). In the stage of RegTech 1.0 (from the 1960s to 2008), RegTech was motivated
by big financial institutions and centered on internal processes. Since the GFC in 2008, RegTech 2.0 emerged and was characterized by
digitalization. Motivated by financial institutions and regulatory agencies, RegTech was developed mainly to tackle the issues of
compliance, reporting, and risk management. We now stand on the threshold of the RegTech 3.0 era, in which the market participants,
regulators, and RegTech companies collaborate solidly for real-time monitoring, reporting, and regulation. The RegTech in China’s
banking sector also experienced similar development stages, and the institutional background is introduced in the online Appendix A.
A clear expansion can be observed regarding the promoters of RegTech since its appearance. Therefore, RegTech can also be
categorized into internal RegTech and external RegTech, depending on whether financial institutions or external parties drive it.
Despite the internal-external separation, one should not ignore the interaction between internal RegTech and external one: driven by
executive order, strict regulatory requirements may spur the development of internal RegTech, e.g., advanced technology in
compliance, transaction monitoring, and risk management. As a piece of evidence, it is the massive post-GFC regulations that provoked
the rapid growth of internal RegTech in the RegTech 2.0 era. Conversely, internal RegTech is a reaction to and partial consequence of
external regulation. It can also improve regulatory capability via efficient data tracking and timely regulatory reporting
(Anagnostopoulos, 2018).
In this paper, we focus on the internal RegTech due to its pioneering and dominating role in the RegTech field at present and sound
data availability. Specifically, typical types of RegTech solutions, such as fraud detection, risk management, compliance, regulatory
reporting, data tracking and reconciliation, and identity management and control (Teichmann et al., 2023), are included in the internal
processes of banks and fall in the concept of internal RegTech. According to Financial Stability Board (2020), these solutions account
for the most popular RegTech tools. Furthermore, because of the trial-and-error rulemaking process in financial regulation (Kirchner,
1 https://www2.deloitte.com/us/en/pages/regulatory/articles/cost-of-compliance-regulatory-productivity.html
2

Z. Shi et al. R e s e a r c h i n I n t e r n a t i o n a l B u s i n e s s a n d F i n a n c e 75(2025)102780
2011), external RegTech driven by regulators may emerge ex-post. Information on external RegTech may also not be available to the
public due to the avoidance of regulatory arbitrage and protection of business secrets. On the contrary, financial institutions are willing
to disclose their progress in internal RegTech and show positive attitudes toward embracing regulation and digitalization. The
emerging internal RegTech and its interaction with financial regulation have spurred disruptive innovation in financial regulations,
enhanced the power of the ‘three pillars’, and shown great potential in controlling bank credit risk.
Therefore, we collect a novel dataset of 141 banks in China from 2011 to 2022. We then employ the text-mining approaches to
create a bank-level internal RegTech index based on the annual reports and policy documents. Subsequently, we use a two-way fixed-
effect panel regression model to examine the nexus between internal RegTech and bank credit risk. We reveal a negative relationship
between internal RegTech and bank credit risk. Concretely, a one-standard-deviation increase in internal RegTech level leads to a
7.39–11.90 % decrease in bank credit risk. Regulatory intensity, income diversification, and charter value are identified as potential
channels between internal RegTech and bank credit risk. We also uncover that the impacts of internal RegTech on bank credit risk are
more profound for non-listed and low administrative-expenses banks.
To handle the potential endogeneity issues in estimating the causal effect of internal RegTech on bank credit risk, we employ the
implementation of Examination and Analysis System Technology (EAST) as an exogenous shock to explore the causal effect of internal
RegTech on bank credit risk via a difference-in-difference (DID) method. Moreover, we utilize an instrumental variable (IV) approach
to tackle the potential endogeneity issue by constructing a ‘Bartik instrument.’ To confirm the robustness of our main findings, we rule
out the potential effect of bank FinTech and consider alternative proxies of dependent variables, sample period, and clustered standard
errors.
In further analysis, we focus on the role of internal RegTech in various application contexts and its facilitation of bank de-
branching. By exploring the potential of internal RegTech across different scenarios, we categorize its use into regulatory applica-
tion, technological foundation, and compliance application. Our findings indicate that internal RegTech is more effective in terms of
technological foundation and compliance application than regulatory application. Additionally, the application of internal RegTech
contributes to the de-branching of banks.
This paper departs from the current literature in three aspects. First, we provide some new knowledge to a bundle of studies that
prospects the real-world application of RegTech from a theoretical perspective (Anagnostopoulos, 2018; Buckley et al., 2020; Chao
et al., 2022; Kavassalis et al., 2018). While Siering (2022)and Xia et al. (2022)have discussed and applied RegTech approaches in
financial consumer protection and credit risk assessment, our paper is the first to empirically measure internal RegTech in the banking
industry and explore the credit-risk mitigation effects of internal RegTech. The empirical results suggest that internal RegTech can
significantly mitigate bank credit risk. Our work is different from existing studies on the nexus between FinTech and bank credit risk
(Cheng and Qu, 2020; R. Wang et al., 2021) because FinTech and RegTech are related but distinct concepts. Second, this paper
contributes to the long-debating regulation-risk nexus (Barth et al., 2004; Bouteska et al., 2023; Gonza´lez, 2005; Louhichi et al., 2020).
It is a widespread view that financial regulation is designed for risk mitigation, and competition links the regulation-risk nexus.
However, two contradictory hypotheses have been proposed for the competition-risk nexus, leading to differing perspectives on the
impact of financial regulation on bank risk. This paper enters into the debate on the regulation-risk nexus and provides evidence of the
negative correlation between financial supervision and bank credit risk under the application of advanced technologies and the
interaction between internal RegTech and financial regulation. Finally, we add some points on the mechanism of financial regulation
(or, more specifically, internal RegTech) on the bank’s credit risk. Our paper reveals how internal RegTech influences credit risk in
banks through the channels of regulatory intensity, income diversification, and charter value. These findings enrich the conceptual
understanding of the linkage between RegTech and bank credit risk and offer practical guidance for banking business management and
financial regulation.
The remaining parts of this paper are organized as follows. Section 2discusses the main literature and hypotheses. Section 3ex-
plains the sample and methodology. Section 4displays and discusses the main results, mechanism analysis, cross-sectional analysis,
robustness checks, and further analysis. Finally, conclusions and implications are presented in Section 5.
2. Literature review and hypothesis development
2.1. Literature review
2.1.1. The application of RegTech
The definition of RegTech is divided into narrow and broad interpretations. In its narrow sense, RegTech, also known as
’Compliance Technology,’ is a subset of the FinTech domain. It refers to the practice that financial institutions use new technologies to
meet regulatory compliance requirements efficiently (Anagnostopoulos, 2018), which falls under the concept of internal RegTech.
With the expanding application scope of RegTech, the Institute of International Finance in 2016 provided a broader definition: on the
one hand, RegTech involves the usage of emerging technologies to help financial institutions enhance compliance, and on the other
hand, RegTech helps regulatory authorities strengthen risk monitoring capabilities (Arner et al., 2016). Apparently, this definition
includes both internal and external RegTech. The application of RegTech has expanded to financial regulators, FinTech companies, and
other financial industry participants. RegTech significantly improves the accuracy of monitoring and reporting through automation
and data analysis, aiding regulatory bodies in better performing prudent supervision and regulating financial institutions
(Anagnostopoulos, 2018; Chao et al., 2022).
The use of RegTech is considered a complement to conventional compliance methods, significantly affecting banks (Butler and
O’Brien, 2019; Ko¨nigstorfer and Thalmann, 2020) and corporate governance (Clarke, 2019; Gu et al., 2022). RegTech relies on
3

Z. Shi et al. R e s e a r c h i n I n t e r n a t i o n a l B u s i n e s s a n d F i n a n c e 75(2025)102780
technologies to automate compliance-related tasks for banks (Clarke, 2019), fraud monitoring (Xia et al., 2022), financial consumer
complaint assessment (Siering, 2022), anti-money laundering and Know-Your-Customer (KYC) (Arner et al., 2016), and risk man-
agement (Teichmann et al., 2023). However, RegTech encounters several challenges. To tackle the pressure imposed by numerous
regulations on the manual compliance processes of financial institutions (Martens et al., 2016), a vast of information must be
monitored and assessed. It is still unclear whether the benefits of RegTech outweigh the high costs of technological operation (Packin,
2018). Teichmann et al. (2023)and Campbell-Verduyn and Lenglet (2023)discussed the potential benefits and pitfalls of RegTech for
businesses and look beyond the future direction of RegTech.
Some empirical research on the economic consequence of firm-level RegTech emerged recently. For example, Lai et al. (2023)
examined the economic consequence of a significant RegTech event (i.e., implementation of the EDGAR system). They confirmed a
significant decline in the cost of capital after including the system. Similarly, Lan et al. (2023) employed the adoption of online
shareholder voting as a substantial RegTech event. They uncovered that the adoption of RegTech can decrease the costs of voting and
improve firm performance. Using a U.S. broker-dealer dataset, Charoenwong et al. (2024)found that compliance-driven technology
investments increased IT budgets and decreased profitability.
Despite some scholars exploring the potential and prospects of RegTech, there is a shortage of comprehensive empirical analysis of
its economic benefits for the banking industry. A recent study by Xia et al. (2024)discussed the effect of RegTech on bank liquidity risk,
but their work considered only the listed banks, and the research goal differs from ours. Therefore, we aim to examine the effects of
internal RegTech on banks’ credit risk from an empirical perspective, which is anticipated to offer some new perspectives on the theory
and practice of RegTech.
2.1.2. The influence of financial regulation on bank credit risk
Prior studies primarily highlight the impact of financial regulation on bank risk in two aspects: prudential regulation and
enforcement actions. Basel III emphasizes three pillars of prudential regulation to enhance financial stability and reduce bank risk.
Several scholars have studied the influence of the three pillars on bank risk (Danisman and Demirel, 2019; Dutra et al., 2023; Lee and
Chih, 2013).
As an important tool in bank regulation to induce prudent behavior, capital requirements can effectively reduce the probability of
crises (Lee and Chih, 2013). Stringent capital requirements not only enhance banks’ risk management capabilities and reduce their
motivation to pursue risky behavior (Danisman and Demirel, 2019) but also force bank shareholders to bear larger losses (Nguyen,
2021), thereby reducing bank risk. Moreover, such a channel has been verified during crises (Ashraf et al., 2020). Nevertheless, several
researchers suggest that capital requirements may lead banks to engage in regulatory arbitrage (D. He et al., 2023a, 2023b), thereby
increasing risk. Regulators, as effective external monitoring institutions and stakeholders, help reduce bank executives’ tendency to
hide risks (Barakat and Hussainey, 2013), reduce banks’ adventurous behavior (Mirzaei and Samet, 2022), and alleviate the adverse
effects of EPU on bank stability (Nguyen, 2021), thereby reducing bank risk (Bouteska et al., 2023; A. Zhang et al., 2020), and their
effect may be more effective ex-ante than capital regulation (Degryse et al., 2023). However, high regulatory burdens may also
encourage banks to pursue risky activities and, thus, increase risk-taking (Chortareas et al., 2012).
The influence of market discipline on bank risk remains a subject of debate in the academic community. Some argue that market
discipline may increase bank risk by increasing banks’ moral hazard and leading them to choose high-risk businesses (Dutra et al.,
2023). Furthermore, if banks violate regulations, regulatory authorities may impose corrective actions and penalties, increasing
non-compliance costs and effectively limiting banks’ adventurous behaviors (M. Delis et al., 2017; Ke et al., 2024). Additionally,
regulatory penalties urge banks to shift from risky to conservative investment portfolios, thus reducing portfolio risk (Berger et al.,
2022). Most current studies center on the role of ex-ante prudential regulation and ex-post regulatory penalties for risk mitigation.
Internal RegTech assists banks in adhering to legal and regulatory standards more effectively (Siering, 2022) and enhances the
effectiveness and efficiency of regulatory authorities’ enforcement activities through a powerful data collection and reporting system
(Cardillo et al., 2024). Internal RegTech is a result of the seamless integration of technology and regulation, offering new possibilities
for banks and regulatory bodies to better manage bank risk (Teichmann et al., 2023). Our work explores the empirical influence of
internal RegTech on banks’ credit risk, expanding the research field on the influence and mechanism of financial regulation on bank
risk.
2.2. Hypothesis development
In a broad sense, internal RegTech involves market participants adopting innovative technologies to meet regulatory and
compliance requirements with greater efficiency and effectiveness, ultimately aiming to reduce compliance costs and control financial
risks. Internal RegTech can affect the bank credit risk in the following ways, corresponding to the ‘three pillars.’ First, internal RegTech
can promote an accurate estimate of minimal capital charge. The booming machine learning (ML) or deep learning (DL) algorithms
integrated with cloud computing and big data techniques significantly improve the model performance of predicting key risk pa-
rameters. In the context of credit risk, there is abundant evidence that ML- or DL-based credit risk assessment models outperform the
conventional industry baseline ones (Xia et al., 2022; X. Zhang and Yu, 2024). These techniques can also help banks move from a
traditional focus on financial data analysis to relying on big data to comprehensively analyze the probability of default via preemptive
warnings and real-time, anti-procyclical screening (Bhat et al., 2019). Second, internal RegTech can ensure real-time monitoring of
imprudent behaviors or financial crimes. The Internet of Things, ML, and biometric identification offer opportunities for fraud,
electronic KYC, Anti-Money Laundering, and consumer protection (Kavassalis et al., 2018; Siering, 2022). Finally, internal RegTech
can help meet disclosure requirements with higher efficiency and lower costs. Powered by near real-time data collection, fast and
4

Z. Shi et al. R e s e a r c h i n I n t e r n a t i o n a l B u s i n e s s a n d F i n a n c e 75(2025)102780
timely AI algorithmic data processing, and large language models (LLM)-based automatic reporting approaches, the advanced
compliance reporting systems can be developed to alleviate the risks of miscommunications and compliance failure, with a limited
level of human interruption. The procedure of automatic digital reporting has led to a revolution in the internal RegTech industry in
Europe (Buckley et al., 2020). To sum up, we put forth the hypothesis below:
H1. Internal RegTech can reduce banks’ credit risk.
EPU is defined as the market’s difficulty in predicting the direction and impact of future government economic policies (Nagar
et al., 2019). Higher levels of EPU not only reduce bank credit expansion (Bordo et al., 2016) and affect banks’ business models (Tran
et al., 2021), but also exacerbate information asymmetry between banks and borrowers and increase the potential for irrational
decision-making of lending activities (Duan et al., 2022). According to the theory of information asymmetry, information asymmetry
can easily trigger adverse selection and moral hazard. Furthermore, imperfect information renders the ineffective pricing and risk
assessment models, leading to the market failure in periods of high EPU.
Internal RegTech is expected to enhance banks’ capabilities in collecting, processing, and analyzing information via advanced
information technologies. This advantage is particularly pronounced in environments characterized by high EPU, as internal RegTech
enables banks to undertake real-time monitoring of economic policy changes and respond swiftly to market dynamics. Consequently,
banks can dynamically manage risks and adjust lending strategies to mitigate credit risk. Regarding the regulators, internal RegTech
enhances the speed and accuracy of regulation via swift data reporting and risk monitoring (Teichmann et al., 2023), with which
regulatory agencies identify market dynamics and the evolution of risks and make rapid responses. The regulators can promptly adjust
regulatory policies and measures in response to policy changes or external shocks, ensuring banks implement sufficient risk mitigation
measures. Consequently, the marginal benefits of internal RegTech are higher in periods of high EPU. We therefore propose the
following hypothesis:
H2. In periods of high EPU, internal RegTech is more effective in reducing credit risk for banks.
3. Data and methodology
3.1. Data source
We construct a novel dataset of 141 commercial banks in China from 2011 to 2022. Banks with less than six years of annual reports
and those established or merged during the sample period were excluded, resulting in an unbalanced panel dataset comprising 1692
observations. The dataset included 6 state-owned banks, 12 national commercial banks, 110 city banks, and 13 listed rural banks,
collectively contributing to over 74 % of the total assets of the Chinese banking sector. The bank’s annual reports were sourced from
the banks’ official websites. Bank-level variables mainly came from the CSMAR and Wind databases, and the banks’ financial state-
ments are supplementary sources for some missing values. Administrative penalty data were manually collected from the websites of
the National Financial Regulatory Commission and its branches.
3.2. Variable construction
3.2.1. Internal RegTech
We aim to build a bank-level internal RegTech index to measure the internal RegTech in banks. To do so, we employ a text mining
approach to extract internal-RegTech-related information in banks’ annual reports, thereby measuring the level of internal RegTech
application. The textual part of annual reports contains richer information than the financial statement (Kloptchenko et al., 2004).
Some technology-oriented bank-level indices, such as FinTech (Cheng and Qu, 2020) and digital transformation (Xie and Wang, 2023),
are also measured via the text analysis approach.
Specifically, a thesaurus of internal RegTech keywords is first constructed. We first searched terms like "financial regulation" and
"RegTech" on PKULaw and selected 51 legal regulations and policy documents as the "internal-RegTech-related text library" and
manually screened and sorted out 227 keywords of internal RegTech. Given that banks and regulatory bodies differ in their termi-
nologies related to internal RegTech, an additional 689 internal RegTech keywords were manually extracted from 493 annual reports
of 44 listed banks in the sample, resulting in a total of 867 internal RegTech keywords.2After establishing the keyword library, the
paper used jieba, a popular Chinese word segmentation package in Python, for word segmentation. We then removed stopwords and
keywords with negative connotations and counted the above keywords’ total occurrences in the annual reports’ main body. A higher
frequency indicates a higher level of internal RegTech application by the bank. Additionally, to explore the efficacy of internal RegTech
2 Notably, some keywords, such as EAST and penetrative regulation, which are more indicative of external RegTech, are included in the keyword
library. We maintain these keywords to constitute indicators of internal RegTech for two reasons: first, the information is collected from the bank’s
annual reports, which are dominated by banks and fall in the scope of internal RegTech. In other words, internal RegTech not only refers to systems
independently developed by banks but also includes technological methods for adapting and integrating external regulatory tools and frameworks
into their internal risk management processes. Second, these keywords reflect the banks’ attitudes and adaptions to financial regulations, which is
also a subfield of internal RegTech due to the internal-external RegTech nexus. Driven by external policies and regulatory technologies, banks
actively leverage technological methods to strengthen internal RegTech. In turn, this process fosters the development of external RegTech, creating
an inseparable connection between the two.
5

Z. Shi et al. R e s e a r c h i n I n t e r n a t i o n a l B u s i n e s s a n d F i n a n c e 75(2025)102780
in different application scenarios, the keywords were further manually categorized into three dimensions: regulatory application,
compliance application, and technological foundation, as shown in the online Appendix B.
3.2.2. Credit risk
We consider three types of credit risk measures. Inspired by Cheng and Qu (2020), we utilize the non-performing loan ratio (NPL) as
a proxy for measuring credit risk. Generally, a higher NPL ratio indicates higher credit risk. In subsequent robustness tests, this paper,
inspired by Y. Zhang et al. (2023), employs the Z-score and the provision coverage ratio of non-performing loans (PCR) as alternative
credit risk measures. A higher PCR implies lower credit risk. The Z-score is calculated as (ROA+Equity/Assets)/SD(ROA), where ROA
represents return on assets, Equity/Assets is the bank’s capital to asset ratio, and SD(·)is the standard deviation of the variable. Z-score
reflects the bank’s ex-post risk and bankruptcy probability, with a higher Z-score indicating lower credit risk.
The Chinese banking sector has long employed a five-category loan classification system, which classifies the loans into pass,
special mention, substandard, doubtful, and loss. The final three categories are collectively known as non-performing loans. The Z-
score is a metric that evaluates the probability of bank failure by combining a set of financial ratios. The PCR indicates the extent of
bank preparations to cope with potential loan losses. These three ratios are crucial indicators for assessing a bank’s credit risk.
3.2.3. Control variables
Based on the research of Cheng and Qu (2020), Ni et al. (2023), and Huong et al. (2021), this paper selects liquidity ratio
(Liquidity), capital adequacy ratio (CAR), net interest margin (NIM), ROA, loan to deposit ratio (LDR), and administrative expense rate
(AEGOI) to exclude the possible impacts of other bank-level variables on bank credit risk.
Table 1defines and explains the computation of the variables. All the continuous variables have been winzorized at their first and
ninety-ninth percentiles.
3.3. Identification strategy
To examine whether internal RegTech can mitigate the bank credit risk, we estimate the following two-way fixed-effect panel
regression model, as suggested by Zhu and Yang (2016):
NPLit =β 0 +β 1 RegTech it +β 2 Controlit +Type i +Yeart +ε it , (1)
where subscripts i and t denote the bank and year, respectively. The dependent variable NPLit implies the NPL ratio of bank i in year t, a
proxy of the bank’s credit risk. The explanatory variable RegTech
it
reflects the level of internal RegTech of bank i in year t. Controlit
includes control variables illustrated in Subsection 3.2.3. We follow Zhu and Yang (2016) and Bian et al. (2022) to include the
bank-type- and year-fixed effects, denoted by Type i and Yeart, respectively.3ε it is the error term. Additionally, given the fact that the
regulation of banks may be time-varying due to some specific policies implemented by some province-level regulatory branches in
certain years, we follow the suggestion of Bai (2009)to control the interaction variable of the provincial location of bank headquarter
and year (Provincei ×Yeart). The modified specification is described as follows:
NPLit =β 0 +β 1 RegTech it +β 2 Controlit +Type i +Yeart +Provincei ×Yeart +ε it . (2)
To test whether EPU can moderate the connection between internal RegTech and bank credit risk, we draw upon An et al. (2023)to
add EPU and an interaction variable of internal RegTech and EPU on top of the baseline model and construct the following model：
NPLit =λ 0 +λ 1RegTechit +λ 2RegTechit ×EPUt +λ 3EPUt +λ 4Controlit +Type i +ε it , (3)
where EPUt represents China’s annual EPU index. In this paper, we consider two types of EPU indicators. The first one is Baker et al.
(2016), i.e., EPUBaker, which is based on the South China Morning Post. We transform the monthly EPU index into annual data through
the arithmetic averaging method. Moreover, this paper adopts the monthly EPU index of Davis et al. (2019), namely EPUSteven, to
transform it into an annual index as a robustness test. We include only the type-fixed effect in Eq. (3)because the year-fixed effect will
fully absorb the EPU index.
3.4. Descriptive statistics
Table 2displays the summary statistics. The average NPL is 1.457, with a standard deviation of 0.731, a minimum of 0.05, and a
maximum of 4.31, indicating significant differences in credit risk levels among banks. Fig. 1illustrates the dynamics of the average NPL
ratio among different bank types over the sample period. The different types of banks exhibit heterogeneous patterns in NPL ratios
3 We control the bank-type fixed effects rather than bank-fixed effect in the baseline regression because (1) the slow-moving nature of the variable
of interest, namely internal RegTech, over time, and (2) the considerable differences of internal RegTech among different types of banks. As shown
in Fig. 2, the index of internal RegTech increased by less than 30% over more than a decade for each bank type. As claimed in Griffin et al. (2021)
and Breuer and Dehaan (2024), the inclusion of a firm-fixed effect may intensify measurement error and cause biased estimation when the variable
of interest exhibits a slow-moving nature. On the contrary, the level of internal RegTech is quite distinct among the four types of banks. For example,
the average level of internal RegTech for state-owned banks in 2011 was 70% higher than that of city commercial banks..
6

Z. Shi et al.                                                                                                                                          R  e  s e  a r  c h   i n   I n  t e r n  a  t i o  n a  l  B  u  s i n  e s  s  a  n d   F  i n  a  n c  e  75(2025)102780
Table 1
Variable definitions.
| Type       | Variable Definition                                 |     |     |     |     |
| ---------- | --------------------------------------------------- | --- | --- | --- | --- |
| Dependent  | NPL The ratio of nonperforming loans to total loans |     |     |     |     |
variables Z-score ln(Returnon A s se t s + C a pi ta l A s setsRatio), where SD denotes the standard deviation
( )
SD R e t ur n o n A ss e ts
PCR ln(provisioncoverageratio), where provision coverage ratio implies the percentage of funds that a bank sets aside for losses
due to bad debts
Explanatory  RegTech ln(1+frequency), where frequency denotes the total frequency of keywords related to the internal RegTech
variables
| Control variables | Liquidity Current Assets / Current Liabilities ×100% |     |     |     |     |
| ----------------- | ---------------------------------------------------- | --- | --- | --- | --- |
CAR Total Capital / Total Assets at Risk ×100%
Net Interest Income / Average Earning Assets ×100%
NIM
ROA (Net profit/Total Assets) ×100%
LDR Total Loans / Total Deposits ×100%
AEGOI Administrative Expenses / Total Operating Income ×100%
China’s economic policy uncertainty index proposed by Baker et al. (2016)
| Mechanism  | EPUBaker |     |     |     |     |
| ---------- | -------- | --- | --- | --- | --- |
variables EPUSteven China’s economic policy uncertainty index proposed by Davis et al. (2019)
RI The administrative penalty amount incurred by a certain bank
NIIR The proportion of non-interest income to total operating income of a certain bank
CV The Lerner index of a certain bank
Table 2
Descriptive statistics.
Variable Observations Mean Standard deviation Minimum Maximum
| NPL       | 1645 | 1.457   | 0.731   | 0.050         | 4.310    |
| --------- | ---- | ------- | ------- | ------------- | -------- |
| Z-score   | 1638 | 5.365   | 1.324   | (cid:0) 0.068 | 9.511    |
| PCR       | 1614 | 5.480   | 0.509   | 3.478         | 6.441    |
| RegTech   | 1494 | 4.488   | 1.139   | 0.000         | 6.441    |
| Liquidity | 1505 | 60.610  | 19.492  | 29.570        | 126.480  |
| CAR       | 1642 | 13.343  | 2.109   | 9.900         | 23.070   |
| NIM       | 1562 | 2.568   | 0.920   | 0.511         | 5.334    |
| ROA       | 1644 | 0.839   | 0.385   | 0.030         | 2.013    |
| LDR       | 1649 | 67.143  | 13.901  | 31.630        | 103.373  |
| AEGOI     | 1525 | 33.208  | 8.683   | 9.691         | 63.982   |
| EPUBaker  | 1692 | 399.048 | 237.406 | 113.897       | 791.874  |
| EPUSteven | 1692 | 208.882 | 106.226 | 92.114        | 390.388  |
| RI        | 1692 | 205.947 | 615.629 | 0.000         | 4009.000 |
(cid:0)
| NIIR | 1625 | 21.652 | 17.974 | 3.169 | 85.825 |
| ---- | ---- | ------ | ------ | ----- | ------ |
| CV   | 1337 | 0.629  | 0.154  | 0.234 | 0.937  |
across the years. The other three types, except city commercial banks, show an inverted U-shape on the NPL ratio with a peak point
around 2016. Noticeably, the NPL ratio of city commercial banks shows an increasing trend and achieves the highest credit risk among
types of banks in most cases. Compared with developed economies, the NPL ratio in the Chinese banking sector is relatively low,
partially revealing the financial stability of the Chinese banking system.
The average value of the internal RegTech level is 4.488, with a standard deviation of 1.139, a minimum of 0, and a maximum of
6.441, showing significant variation in the application of internal RegTech among banks, which is meaningful for studying the effects
of internal RegTech application. Fig. 2illustrates the dynamics of internal RegTech among different bank types. There is an overall
upward but slow-moving trend of internal RegTech in all types of banks. Basically, the state-owned banks have the highest level of
internal RegTech in most situations. One potential reason is that state-owned banks have sufficient resources and are under stricter
regulation.
4. Empirical results
4.1. Baseline results
The regression results are shown in Table 3. The first two columns present the results without/with control variables. In Column
(3), we further control the interaction variable Provincei ×Yeart. In all three columns, the coefficient of internal RegTech is signifi-
cantly negative at the 1% level, with point estimates ranging from (cid:0) 0.047 to (cid:0) 0.076. These results provide preliminary evidence that
internal RegTech generally reduces bank credit risk. The effect is also economically significant. The estimation results suggest that
increasing the internal RegTech level by one standard deviation (SD, here 1.139) would decrease the bank credit risk by 0.054–0.087
points, or 7.39–11.90 percent of the SD of the dependent variable. Consequently, the H1 is confirmed in Table 3. The result aligns with
the study of Xia et al. (2024), who demonstrated the risk-mitigation effect of RegTech and again highlighted the role of
7

Z. Shi et al. R e s e a r c h i n I n t e r n a t i o n a l B u s i n e s s a n d F i n a n c e 75(2025)102780
Fig. 1. Non-performing loan ratios for different types of banks.
Fig. 2. The level of internal RegTech of different types of banks.
technology-driven regulatory and internal control tools in the banking sector.
The results of control variables suggest that higher bank profitability has a more pronounced influence on reducing bank credit risk,
as banks with higher profitability have more capital accumulation and resources for risk management and credit assessment. A higher
LDR increases bank credit risk, possibly due to banks loosening credit standards in pursuit of higher profits, leading to over-expansion
of credit business and increased risk of non-performing loans.
The results of the moderating effects are presented in Table 4. The estimations of internal RegTech remain significantly negative for
the two columns, and the coefficients of EPUBaker and EPUSteven are significantly positive at the 5% level. Notably, the interaction terms
in Table 4remain significantly negative at the 1% level, indicating that internal RegTech is more effective in reducing bank credit risk
during periods of higher EPU, supporting H2 developed in Section 2. Similar phenomena are also witnessed in the nexus between
FinTech and risk-taking behaviors of financial institutions (Liang et al., 2023) and encourage banks to emphasize technological
innovation to deal with current challenges of high uncertainty.
4.2. Potential channels
By far, we have revealed that the broad application of internal RegTech can decrease bank credit risk. In the following subsection,
we aim to examine the potential channels through which internal RegTech affects bank credit risk. A sum of three channels, namely
regulatory intensity, income diversifications, and charter value, are considered herein. We expect that internal RegTech may affect
these channels, thereby impacting banks’ credit risk.
4.2.1. Regulatory intensity
Traditional regulation has historically focused on post-risk penalties (Kirchner, 2011) and has not been well synchronized with the
open, rapidly changing, technology-driven environment (Ahern, 2021). However, the interaction between internal RegTech and
8

Z. Shi et al.                                                                                                                                          R  e  s e  a r  c h   i n   I n  t e r n  a  t i o  n a  l  B  u  s i n  e s  s  a  n d   F  i n  a  n c  e  75(2025)102780
Table 3
Baseline regressions of internal Regtech on bank credit risk.
|     |     | (1) |     | (2) |     | (3) |
| --- | --- | --- | --- | --- | --- | --- |
| ​   |     | NPL |     | NPL |     | NPL |
RegTech (cid:0) 0.07561*** (cid:0) 0.07284*** (cid:0) 0.04666***
​
|           |     | (0.01675) |     | (0.01696)          |     | (0.01709)          |
| --------- | --- | --------- | --- | ------------------ | --- | ------------------ |
| Liquidity |     | ​         |     | (cid:0) 0.00137    |     | (cid:0) 0.00192    |
| ​         |     | ​         |     | (0.00120)          |     | (0.00129)          |
| CAR       |     | ​         |     | (cid:0) 0.00999    |     | (cid:0) 0.02073    |
| ​         |     | ​         |     |                    |     |                    |
|           |     |           |     | (0.01217)          |     | (0.01400)          |
| NIM       |     | ​         |     | 0.02525            |     | 0.01882            |
| ​         |     | ​         |     | (0.02746)          |     | (0.02704)          |
|           |     | ​         |     | (cid:0) 0.87514*** |     | (cid:0) 0.69972*** |
ROA
| ​   |     | ​   |     | (0.09072)  |     | (0.09274)  |
| --- | --- | --- | --- | ---------- | --- | ---------- |
| LDR |     | ​   |     | 0.00813*** |     | 0.01573*** |
| ​   |     | ​   |     | (0.00164)  |     | (0.00227)  |
​
| AEGOI    |     |            |     | 0.00284    |     | 0.00412    |
| -------- | --- | ---------- | --- | ---------- | --- | ---------- |
| ​        |     | ​          |     | (0.00276)  |     | (0.00280)  |
| Constant |     | 1.79202*** |     | 2.01455*** |     | 1.38599*** |
​
|                             |     | (0.07758) |     | (0.25415) |     | (0.28204) |
| --------------------------- | --- | --------- | --- | --------- | --- | --------- |
| Type fixed effects          |     | Yes       |     | Yes       |     | Yes       |
| Year fixed effects          |     | Yes       |     | Yes       |     | Yes       |
| Province-Year fixed effects |     | No        |     | No        |     | Yes       |
| N                           |     | 1303      |     | 1303      |     | 1303      |
| Adjusted-R²                 |     | 0.2634    |     | 0.4135    |     | 0.5868    |
Note: ***, **, and * denote 1%, 5%, and 10% significance levels, respectively. Heteroskedasticity-robust standard errors are reported in pa-
rentheses. We remove observations with missing values in dependent, independent, or control variables to eliminate differences in regression results
due to sample variations.
Table 4
The results of the moderating effect of the economic policy uncertainty index on the nexus between
internal RegTech and bank credit risk.
|     |     |     | (1)                |     | (2)                |     |
| --- | --- | --- | ------------------ | --- | ------------------ | --- |
|     | ​   |     | NPL                |     | NPL                |     |
|     |     |     | (cid:0) 0.08761*** |     | (cid:0) 0.08696*** |     |
RegTech
|     | ​                |     | (0.01850)          |     | (0.01896) |     |
| --- | ---------------- | --- | ------------------ | --- | --------- | --- |
|     | RegTech×EPUBaker |     | (cid:0) 0.00030*** |     | ​         |     |
|     | ​                |     |                    |     | ​         |     |
(0.00007)
|     | EPUBaker          |     | 0.00034*** |     | ​                  |     |
| --- | ----------------- | --- | ---------- | --- | ------------------ | --- |
|     | ​                 |     | (0.00012)  |     | ​                  |     |
|     | RegTech×EPUSteven |     |            |     | (cid:0) 0.00066*** |     |
​
|     | ​   |     | ​   |     |     |     |
| --- | --- | --- | --- | --- | --- | --- |
(0.00016)
|     | EPUSteven |     | ​                  |     | 0.00065**          |     |
| --- | --------- | --- | ------------------ | --- | ------------------ | --- |
|     | ​         |     | ​                  |     | (0.00025)          |     |
|     |           |     | (cid:0)            |     | (cid:0)            |     |
|     | Liquidity |     | 0.00198*           |     | 0.00188*           |     |
|     | ​         |     | (0.00110)          |     | (0.00112)          |     |
|     | CAR       |     | (cid:0) 0.01040    |     | (cid:0) 0.01011    |     |
|     | ​         |     | (0.01309)          |     | (0.01318)          |     |
|     |           |     | (cid:0)            |     | (cid:0)            |     |
|     | NIM       |     | 0.00080            |     | 0.00418            |     |
|     | ​         |     | (0.02700)          |     | (0.02689)          |     |
|     | ROA       |     | (cid:0) 0.96710*** |     | (cid:0) 0.98044*** |     |
​
|     |                    |     | (0.08938)  |     | (0.08805)  |     |
| --- | ------------------ | --- | ---------- | --- | ---------- | --- |
|     | LDR                |     | 0.00768*** |     | 0.00788*** |     |
|     | ​                  |     | (0.00144)  |     | (0.00146)  |     |
|     | AEGOI              |     | 0.00089    |     | 0.00085    |     |
|     | ​                  |     | (0.00281)  |     | (0.00281)  |     |
|     | Constant           |     | 2.24427*** |     | 2.24150*** |     |
|     | ​                  |     | (0.23407)  |     | (0.23592)  |     |
|     | Type fixed effects |     | Yes        |     | Yes        |     |
|     | N                  |     | 1303       |     | 1303       |     |
|     | Adjusted-R²        |     | 0.3587     |     | 0.3574     |     |
Note: ***, **, and * denote 1%, 5%, and 10% significance levels, respectively. Heteroskedasticity-
robust standard errors are reported in parentheses. Columns (1) and (2) consider the economic
uncertainty policy index developed by Baker et al. (2016)and Davis et al. (2019), respectively.
9

Z. Shi et al.                                                                                                                                          R  e  s e  a r  c h   i n   I n  t e r n  a  t i o  n a  l  B  u  s i n  e s  s  a  n d   F  i n  a  n c  e  75(2025)102780
external regulation makes the regulatory intensity a possible channel. Specifically, internal RegTech, which utilizes advanced data
analytics, AI, and ML technologies, assists regulators in timely collecting and processing a large amount of banking operational data,
enhancing the immediacy and transparency of regulation. Via efficient data tracking and timely regulatory reporting systems, the
information asymmetry between the regulators and banks is alleviated, and therefore, regulatory capability can be improved
(Anagnostopoulos, 2018). This means the regulatory bodies can proactively identify risky behaviors and potential issues of banks,
which may result in regulatory penalties for banks. As the intensity of regulation brought about by internal RegTech continues to
increase, risks that were previously difficult to detect are gradually being uncovered.
However, the influence of regulatory intensity on bank credit risk could be complex. When financial institutions are subject to
relaxed regulation, they may still have an incentive to engage in regulatory arbitrage and continue to engage in high-risk lending
activities. However, as regulatory intensity increases to a high threshold level, banks tend to reduce illegal activities and restrict the
expansion of high-risk loan activities to minimize direct costs arising from compliance issues, such as fines and confiscation of illegal
gains (Berger et al., 2022; Ke et al., 2024). Banks may adopt cautious credit risk management strategies to avoid penalties and severe
consequences, such as strengthening loan review processes, raising credit standards, intensifying efforts to recover non-performing
loans, improving credit risk management, and maintaining market competitiveness.
We employ the step-by-step mediation analysis to uncover the potential mediation effect of regulatory intensity, the results of
which are illustrated in the first column of Table 5. We follow M. D. Delis and Staikouras (2011)to use the administrative penalty
amount incurred by banks as a proxy for regulatory intensity, denoted as RI. Besides the baseline regression, the specific model for
checking the mediation effect of regulatory intensity within the nexus between internal RegTech and bank credit risk is described as
follows:
| =γ +γ              | +γ          | +Type +Yeart +Provincei | ×Yeart | +ε  |      |
| ------------------ | ----------- | ----------------------- | ------ | --- | ---- |
| RIit 0 1 RegTechit | 2 Controlit | i                       |        | it  | (4)  |
In Column (1), the estimate of RegTech is positive and statistically significant, suggesting that the application of internal RegTech
strengthens the regulatory intensity. The above results are consistent with our expectations and indicate that RI plays a mediation
effect between internal RegTech and bank credit risk.
4.2.2. Income diversifications
The recent financial innovation offers banks many opportunities for income diversification (Corsi et al., 2016), making regulatory
arbitrage feasible for banks (Boyson et al., 2016). As a result, banks are increasingly focusing on diversifying their income and
engaging in non-traditional activities (Duho et al., 2020). Although the diversification of bank income is typically regarded as a risk
diversification strategy, non-traditional activities may involve more credit risks (Calm`es and Th´eoret, 2014; Mehmood and De Luca,
2023). The subsequent issue lies in whether internal RegTech influences the bank’s income diversifications. Internal RegTech may
affect diversification from the perspectives of banks and regulators: on the one hand, an advanced risk management system will
provide banks with a deep understanding of the risky but unprofitable activities in non-traditional business (Papantoniou, 2022),
which steers the banks to insist on traditional lending activities. Moreover, internal RegTech improves credit risk scoring models
through ML and big data analytics, helping banks to more accurately identify and evaluate the probability of default of individual
Table 5
The results of the mechanism test.
|     |     | Regulatory intensity |     | Income diversifications | Charter value      |
| --- | --- | -------------------- | --- | ----------------------- | ------------------ |
| ​   |     | (1)                  |     | (2)                     | (3)                |
| ​   |     | RI                   |     | NIIR                    | CV                 |
|     |     | 29.53319***          |     | (cid:0) 2.30679***      | (cid:0) 0.02549*** |
RegTech
| ​         |     | (11.28016) |     | (0.53446)       | (0.00521)       |
| --------- | --- | ---------- | --- | --------------- | --------------- |
| Liquidity |     | 0.08294    |     | (cid:0) 0.00121 | (cid:0) 0.00023 |
​
|     |     | (0.65606)          |     | (0.03718)           | (0.00030)  |
| --- | --- | ------------------ | --- | ------------------- | ---------- |
| CAR |     | 16.13796**         |     | 0.45874             | 0.00729*** |
| ​   |     | (6.83671)          |     | (0.30823)           | (0.00239)  |
| NIM |     | (cid:0) 31.65973** |     | (cid:0) 14.82784*** | 0.00112    |
​
|                             |     | (15.11692)         |     | (0.82505)   | (0.00566)          |
| --------------------------- | --- | ------------------ | --- | ----------- | ------------------ |
| ROA                         |     | (cid:0) 17.11423   |     | 14.58791*** | 0.12241***         |
| ​                           |     | (43.05655)         |     | (2.41145)   | (0.01806)          |
|                             |     | 7.03587***         |     | 0.17414***  | (cid:0)            |
| LDR                         |     |                    |     |             | 0.00089            |
| ​                           |     | (1.98759)          |     | (0.05031)   | (0.00056)          |
| AEGOI                       |     | (cid:0) 9.19121*** |     | 0.12458     | (cid:0) 0.00212*** |
| ​                           |     | (2.53081)          |     | (0.07812)   | (0.00071)          |
|                             |     | (cid:0)            |     | 35.84001*** | 0.68025***         |
| Constant                    |     | 207.87930          |     |             |                    |
| ​                           |     | (159.41011)        |     | (7.01114)   | (0.06742)          |
| Type fixed effects          |     | Yes                |     | Yes         | Yes                |
| Year fixed effects          |     | Yes                |     | Yes         | Yes                |
| Province-Year fixed effects |     | Yes                |     | Yes         | Yes                |
| N                           |     | 1211               |     | 1208        | 1051               |
| Adjusted-R2                 |     | 0.5958             |     | 0.4050      | 0.5356             |
Note: ***, **, and * denote 1%, 5%, and 10% significance levels, respectively. Heteroskedasticity-robust standard errors are reported in
parentheses.
10

Z. Shi et al.                                                                                                                                          R  e  s e  a r  c h   i n   I n  t e r n  a  t i o  n a  l  B  u  s i n  e s  s  a  n d   F  i n  a  n c  e  75(2025)102780
borrowers or traditional loan products, thereby reducing the probability of default and improving credit quality (Xia et al., 2024). With
the efficient credit risk management tool, banks may find it more beneficial to focus on their traditional core business rather than
pursue riskier, non-lending business, thereby reducing income diversification. On the other hand, efficient internal RegTech alleviates
the information asymmetry between banks and regulators, partially eliminating non-traditional businesses’ excess return from reg-
ulatory arbitrage or regulatory avoidance (Buckley et al., 2020).
An upward non-interest income reflects the shift in the banking business from traditional loan income to diversified income
streams. Inspired by the approach of Najam et al. (2022), we employ the non-interest income ratio (NIIR) as a proxy of bank income
diversification. NIIR is represented as the proportion of non-interest income to total operating income. A higher NIIR indicates a more
diversified bank’s income. Given that the direct effect of internal RegTech on bank credit risk has been confirmed, the specific model
for checking the mediation effect of income diversification in the nexus between internal RegTech and bank credit risk is described as
follows:
NIIRit =δ +δ 1RegTechit +δ 2Controlit +Type +Yeart +Provincei ×Yeart +ε (5)
|     | 0   |     | i   | it  |     |
| --- | --- | --- | --- | --- | --- |
The step-by-step mediation analysis of NIIR is shown in Columns (2) Table 5. The negative coefficient of RegTech statistically
significant at a 1% level suggests that internal RegTech can eliminate the opportunities for income diversification. The results confirm
our expectation that internal RegTech decreases income diversification, thereby guiding banks to insist on traditional lending activities
and mitigate credit risk.
4.2.3. Charter value
The charter value is related to the competition–fragility hypothesis. Theoretically, banks can hardly gain excess profits in
competitive markets, which retain lower charter value and profitability. Consequently, bank managers may seek risky but profitable
businesses to compensate for the eroded gains (Louhichi et al., 2020). It is widely recognized that charter value self-disciplines bank’s
risk-taking behaviors, referred to as the charter value hypothesis (Bakkar et al., 2020). The traditional view, however, has been
challenged by Arping (2019), who proposed a competition-prudence hypothesis. Building on an economic model, Arping (2019)
revealed that as competition intensified and charter value decreased, banks faced grave threats of failure, to which the banks may
respond with lower risk-taking.
The regulation, however, is believed to affect the charter value in a negative direction. Stringent capital requirements may un-
dermine the monitoring incentives of the insiders, but this is not the case for outsiders in an imperfect information market (Danisman
and Demirel, 2019). Gonz´alez (2005)provided solid evidence of the negative influence of regulation on bank charter value. Internal
RegTech can decrease banks’ charter value for the following reasons: the development of internal RegTech contributes to market
competition in the banking sector and, thus, lowers banks’ charter value. Besides the original motivations of internal RegTech, such as
improving operational efficiency and complying with regulatory requirements, internal RegTech is becoming a solution to achieve
competitive advantages by enhancing the customer experience and offering new products (Campbell-Verduyn and Lenglet, 2023).
Moreover, the interaction between internal RegTech and external financial regulation opens up a new channel: internal RegTech
enhances regulatory efficiency via timely reporting tools and penetration testing. With the inclusion of ML and DL techniques, internal
Table 6
The results of cross-sectional analysis.
|     |     | （1） | （2） |     |     |
| --- | --- | --- | --- | --- | --- |
|     |     |     |     | (3) | (4) |
Listed Non-listed High administrative expenses Low administrative expenses
RegTech 0.13115*** (cid:0) 0.06709*** 0.01223 (cid:0) 0.07544*
​
|           |     | (0.04190)          | (0.02228)          | (0.02748)          | (0.03820)          |
| --------- | --- | ------------------ | ------------------ | ------------------ | ------------------ |
| Liquidity |     | 0.00196            | (cid:0) 0.00239    | 0.00066            | (cid:0) 0.00210    |
| ​         |     | (0.00168)          | (0.00169)          | (0.00146)          | (0.00268)          |
|           |     |                    | (cid:0)            |                    | (cid:0)            |
| CAR       |     | 0.01573            | 0.02777*           | 0.01006            | 0.02914            |
| ​         |     | (0.01932)          | (0.01651)          | (0.02461)          | (0.02255)          |
| NIM       |     | 0.07495            | 0.01689            | 0.08020*           | (cid:0) 0.02277    |
| ​         |     | (0.07919)          | (0.02958)          | (0.04665)          | (0.05481)          |
|           |     | (cid:0) 0.84031*** | (cid:0) 0.64658*** | (cid:0) 0.69731*** | (cid:0) 0.71671*** |
ROA
| ​   |     | (0.14835)  | (0.10590)  | (0.13183)  | (0.20525)  |
| --- | --- | ---------- | ---------- | ---------- | ---------- |
| LDR |     | 0.01744*** | 0.01708*** | 0.01450*** | 0.01864*** |
​
|          |     | (0.00232)       | (0.00336)  | (0.00395) | (0.00461)  |
| -------- | --- | --------------- | ---------- | --------- | ---------- |
| AEGOI    |     | (cid:0) 0.00373 | 0.00758**  | 0.00132   | 0.00700    |
| ​        |     | (0.00275)       | (0.00358)  | (0.00612) | (0.00585)  |
| Constant |     | (cid:0) 0.29824 | 1.44725*** | 0.39024   | 1.62332*** |
​
|                             |     | (0.29645) | (0.34188) | (0.50887) | (0.55668) |
| --------------------------- | --- | --------- | --------- | --------- | --------- |
| Type fixed effects          |     | Yes       | Yes       | Yes       | Yes       |
| Year fixed effects          |     | Yes       | Yes       | Yes       | Yes       |
| Province-year fixed effects |     | Yes       | Yes       | Yes       | Yes       |
| N                           |     | 384       | 735       | 584       | 521       |
| Adjusted-R2                 |     | 0.4935    | 0.5908    | 0.5622    | 0.5456    |
| Empirical p-values          |     | 0.000***  |           | 0.000***  |           |
Note: ***, **, and * denote 1%, 5%, and 10% significance levels, respectively. Heteroskedasticity-robust standard errors are reported in paren-
theses. The row of Empirical p-values reports the Fisher’s permutation test results under 500 times bootstrapping procedure.
11

Z. Shi et al. R e s e a r c h i n I n t e r n a t i o n a l B u s i n e s s a n d F i n a n c e 75(2025)102780
RegTech is expected to promote an accurate estimate of the capital requirement, preemptive warnings, and real-time and
anti-procyclical screening (Bhat et al., 2019). In this paper, we follow Jia (2024)to use the Lerner index as the proxy of charter value,
denoted as CV. Higher Lerner index indicate higher charter value of banks. The specific models are described as follows:
CVit =δ 0 +δ 1RegTechit +δ 2Controlit +Type i +Yeart +Provincei ×Yeart +ε it (6)
The Column (3) of Table 5reports the regression results. The negative coefficient of RegTech indicates that internal RegTech can
significantly reduce bank charter value, which aligns with our expectations and confirms that charter value is a potential mediator
between internal RegTech and bank credit risk. The negative relationship between internal RegTech and bank charter value revealed in
this paper is consistent with Jia (2024), who found that the penetration of FinTech influenced bank risk-taking by diminishing the
charter value.
4.3. Cross-sectional analysis
4.3.1. The role of the listed bank
Listed and non-listed banks exhibit significant differences in their positions in capital markets, information disclosure re-
quirements, and governance structures. Listed banks directly exposed to the capital markets face strict market discipline (Jiang et al.,
2013) and adhere to more stringent information disclosure and compliance requirements (Guo and Wu, 2024). Moreover, listed banks
typically have well-established governance structures and comprehensive risk management tools. Non-listed banks, however, are often
smaller in scale and face relatively less market or regulatory pressure. Investigating the heterogeneous effects of internal RegTech in
(non-)listed banks is essential for understanding its role across banks with different ownership and optimizing banking regulatory
frameworks. The results presented in the first two columns of Table 6indicate a heterogeneous effect of internal RegTech on bank
credit risk in listed and non-listed banks. To further examine whether the differences in coefficients of RegTech are statistically sig-
nificant between the listed and non-listed groups, we perform Fisher’s permutation test under 500 times bootstrapping procedures and
report the empirical p-values. As shown at the bottom of Columns (1) and (2), the empirical p-values are 0.000, supporting the sig-
nificant differences in estimated coefficients between the listed and non-listed groups. The regression results can be interpreted as
follows: in listed banks, the effect of internal RegTech in mitigating credit risk is lower and may even increase credit risk. In contrast,
for non-listed banks, the effectiveness of internal RegTech in reducing credit risk is evident.
One possible reason for the less significant credit risk mitigation effect of internal RegTech in listed banks is the diminishing
marginal effect due to their well-established corporate governance structures, which lead to modest improvement in credit risk
management (Cheng and Qu, 2020), thereby reducing the marginal effects of internal RegTech. Conversely, the interpretation for the
regression results of non-listed banks could be that these banks can enhance their intelligent risk control levels and improve infor-
mation discernment capabilities through the application of internal RegTech, thus attracting more long-tailed customers (Y. Zhang
et al., 2023) and meanwhile reducing credit risk. Furthermore, the implementation of internal RegTech in non-listed banks facilitates
the enhancement of more standardized, non-manipulable, and non-penetrable internal control processes, which, in turn, improves the
bank’s compliance, financial reporting accuracy and asset protection (M. He et al., 2023a, 2023b), and finally mitigate credit risks.
4.3.2. The role of administrative expense
Administrative expenses typically include costs related to administrative overhead and employee compensation, which largely
reflect a bank’s reliance on human resources and traditional operational models. Banks with high administrative expenses suggest
greater investment in labor and a preference for traditional management and operational approaches. Internal RegTech, as a tech-
nological application, starkly contrasts with labor-intensive operational patterns. In this context, banks with higher administrative
expenses might be less proactive in integrating and applying internal RegTech, as their resources and attention are more focused on
traditional, labor-intensive operations. This reliance on traditional operational methods may limit their ability to leverage internal
RegTech to optimize risk management processes.
To examine the impact of internal RegTech on bank credit risk at different levels of administrative expenses, we divide banks into
two groups based on their administrative expenses: banks with above-median administrative expenses are classified as high admin-
istrative expense banks, and those with below-median expenses as low administrative expense banks. As displayed in Table 6, Column
(3) shows the sub-group regression analysis for high administrative expense banks. It reveals that internal RegTech exhibits a positive
but insignificant impact on the bank credit risk. Nevertheless, Column (4) of Table 6 displays the sub-group regression for low
administrative expense banks and shows a significantly negative coefficient for RegTech. The empirical p-values at the bottom of
Columns (3) and (4) are 0.000, implying that the coefficients of internal RegTech are significantly different for high- and low-
administrative-expenses groups. Columns (3) and (4) indicate that the higher a bank’s administrative expenses, the lower internal
RegTech’s effectiveness in reducing credit risk. One possible reason is that banks with high administrative expenses may overinvest in
non-core activities like administrative management and marketing, leading to insufficient resources for risk management and tech-
nological innovation, thereby limiting the application of internal RegTech. Additionally, high administrative expenses are often
associated with low operational efficiency, making it difficult for banks to integrate and utilize internal RegTech to optimize internal
management effectively.
12

Z. Shi et al. R e s e a r c h i n I n t e r n a t i o n a l B u s i n e s s a n d F i n a n c e 75(2025)102780
4.4. Robustness check
4.4.1. Addressing the endogeneity concerns
It is possible that internal RegTech and bank credit risk are not exogenous, implying that the baseline regression may be biased by
endogeneity. For instance, banks with high credit risk will likely employ internal RegTech approaches to manage the risk. Bank
characteristics, macroeconomic variables, or other unobserved factors can drive internal RegTech and bank credit risk. Therefore, we
alleviate the endogeneity issues using a DID estimation and an IV approach.
In this subsection, we initially use the banks’ inclusion into regulation by the EAST, designed and promoted by the former CBIRC, as
a policy shock to explore the causal effect of internal RegTech and bank credit risk. EAST, a system for inspecting bank data, has been
operational since 2012 and has evolved to version 5.0. It includes multiple functional modules and is regarded as a typical RegTech
application. In December 2014, the former CBIRC issued the "Supervision Data Standardization Specification (for Small and Medium
Banks and Rural Financial Institutions) 2.0". In 2016, the former CBIRC released the "Commercial Bank Supervisory Data Standard-
ization Specification," expanding the scope of regulation to include five national banks, two joint-stock banks, and the Postal Savings
Bank.4 In 2017, the former CBIRC further promulgated the "Banking Regulatory Data Standardization Specification of the China
Banking Regulatory Commission," bringing all legally established banking institutions within China under its purview. One may doubt
that the EAST, driven by the former CBIRC, belongs to the external RegTech. Nevertheless, the promotion of EAST will inevitably spur
data governance, frequent reporting systems, risk management, compliance, and internal control processes within banks, which are
included in the concept of internal RegTech. Therefore, we regard the timing of EAST’s inclusion of different banks in its regulatory
scope as a policy shock to the application of internal RegTech in banks. Considering the time lag, 2015, 2016, and 2017 are selected as
the policy shock points, and a staggered DID is used to alleviate potential endogeneity bias. The model formulation is as follows:
NPLit =α 0 +α 1Treatit +α 2Controlit +Banki +Yeart +ε it , (7)
where the coefficient α 1 of Treatit reflects the effectiveness of the system’s application in managing bank credit risk. Treatit is a dummy
variable; it is one if the bank has been included in the EAST regulatory scope and zero otherwise. Controlit includes control variables
and remains the same as the previous baseline regression models. Banki and Yeart are fixed effects for the bank and year, respectively,
and ε it is the error term.
The results of staggered DID are shown in Table 7, in which Columns (1) and (2) report the results without/with control variables.
The estimates of Treat are significantly negative in both cases, indicating that internal RegTech effectively mitigates bank credit risk.
The finding aligns with those revealed in Subsection 4.1 and again confirms hypothesis H1.
A parallel trend assumption test is necessary to ensure robust DID analysis. The parallel trend assumption test is described in the
following model specification:
∑k≤7
NPLit =α 0 + αk 1 Treatk it +α 2Controlit +Banki +Yeart +ε it . (8)
k≥(cid:0)4,k=∕(cid:0)1
The results of the parallel trend assumption test are displayed in Fig. 3. The x-axis indicates the year, and the y-axis represents the
coefficient of Treat in Eq. (8). The year before the inclusion of the ESAT system (i.e., year=(cid:0) 1 in Fig. 3) is determined as the baseline
year. The estimated coefficients and their 95% confidence intervals are plotted. As shown in Fig. 3, the estimated coefficients of Treat
before the implementation of EAST fluctuate around 0. On the contrary, the significantly negative coefficients after the imple-
mentation suggest that the inclusion of EAST decreases the bank credit risk. Fig. 3illustrates that the parallel trend assumption of DID
analysis holds, and the DID analysis can provide robust estimations of the effect of internal RegTech on bank credit risk.
We further employ two placebo tests to check the validity of the DID analysis. Regarding the first type of placebo test, we arbitrarily
assign the inclusion of EAST to create a false Treat. We subsequently perform the DID analysis using the fake event variable and record
the estimated coefficient of Treat. The procedure repeats 500 times, and Fig. 4displays the distribution of the estimated coefficients for
Treat. It is clear that the empirical distribution of coefficients center around 0, and the estimated coefficient of Treat in baseline DID
analysis exhibits far from the distribution (i.e., the vertical dashed line), which suggests that the DID analysis is not likely to be affected
by the omitted variable issue.
Regarding the second type of placebo test, we presume two fake policy shocks, namely two or three years before the real policy
shock, and perform the DID analysis following the fake shocks. We believe the placebo test can partially rule out the potential
anticipation effect. Columns (3) to (6) of Table 7display the second type of placebo test. Concretely, Columns (3) and (4) represent the
placebo test under fake policy shock shifting forward two years but differ in the inclusion of control variables. Similarly, Columns (5)
and (6) imply the fake policy shock shifting forward three years. The estimated coefficients of Treat are insignificant, as shown in these
columns, suggesting that the fake policy shocks do not have a mitigation effect on credit risk. In summary, our DID analysis employs the
inclusion of EAST as an exogenous shock and reveals that the tightened internal RegTech mitigates the banks’ credit risk.
Lastly, we employ an IV approach to address the endogeneity issue. We follow Yuan et al. (2023)and Luo et al. (2022)to construct a
‘Bartik instrument’ (or Bartik IV), which is the product of the lagged first-order internal RegTech index RegTech i,t(cid:0)1 and the first-order
time difference of internal RegTech, ΔRegTech t,t(cid:0)1 . The ‘Bartik instrument’ can also be interpreted as the calendar year estimates
4 The five national banks are ICBC, CCB, BOC, ABC, and BOC. Two joint-stock banks are China Merchants Bank and Minsheng Bank.
13

Z. Shi et al.                                                                                                                                          R  e  s e  a r  c h   i n   I n  t e r n  a  t i o  n a  l  B  u  s i n  e s  s  a  n d   F  i n  a  n c  e  75(2025)102780
Table 7
Effects of internal Regtech on bank credit risk: the DID approach.
|               | (1)               | (2)                | (3)       | (4)        | (5)             | (6)        |
| ------------- | ----------------- | ------------------ | --------- | ---------- | --------------- | ---------- |
| Treat         | (cid:0) 0.13215** | (cid:0) 0.15011*** | ​         | ​          | ​               | ​          |
| ​             | (0.06301)         | (0.05529)          | ​         | ​          | ​               | ​          |
|               | ​                 | ​                  |           |            | ​               | ​          |
| Treat(cid:0)2 |                   |                    | 0.01898   | 0.07498    |                 |            |
| ​             | ​                 | ​                  | (0.06824) | (0.05670)  | ​               | ​          |
| Treat(cid:0)3 | ​                 | ​                  | ​         | ​          | (cid:0) 0.01179 | 0.08185    |
| ​             | ​                 | ​                  | ​         | ​          | (0.07220)       | (0.06904)  |
|               | ​                 | 0.00362***         | ​         | 0.00367*** | ​               | 0.00364*** |
Liquidity
| ​   | ​   | (0.00107) | ​   | (0.00108) | ​   | (0.00108) |
| --- | --- | --------- | --- | --------- | --- | --------- |
CAR ​ (cid:0) 0.02823*** ​ (cid:0) 0.02883*** ​ (cid:0) 0.02901***
| ​     | ​   |            | ​   |            | ​   |            |
| ----- | --- | ---------- | --- | ---------- | --- | ---------- |
|       |     | (0.00975)  |     | (0.00978)  |     | (0.00982)  |
| NIM   | ​   | 0.04069    | ​   | 0.03987    | ​   | 0.03974    |
| ​     | ​   | (0.03010)  | ​   | (0.03009)  | ​   | (0.03023)  |
|       |     | 0.87566*** |     | 0.88004*** |     | 0.88166*** |
| ROA   | ​   | (cid:0)    | ​   | (cid:0)    | ​   | (cid:0)    |
| ​     | ​   |            | ​   |            | ​   |            |
|       |     | (0.09638)  |     | (0.09637)  |     | (0.09651)  |
| LDR   | ​   | 0.01271*** | ​   | 0.01243*** | ​   | 0.01244*** |
| ​     | ​   | (0.00192)  | ​   | (0.00193)  | ​   | (0.00192)  |
|       | ​   |            | ​   |            | ​   |            |
| AEGOI |     | 0.00398    |     | 0.00381    |     | 0.00375    |
| ​     | ​   | (0.00317)  | ​   | (0.00317)  | ​   | (0.00316)  |
Constant 1.52924*** 1.34470*** 1.42521*** 1.21697*** 1.45179*** 1.21176***
​ (0.04446) (0.21791) (0.05752) (0.21932) (0.06737) (0.21823)
| Bank fixed effects | Yes    | Yes    | Yes    | Yes    | Yes    | Yes    |
| ------------------ | ------ | ------ | ------ | ------ | ------ | ------ |
| Year fixed effects | Yes    | Yes    | Yes    | Yes    | Yes    | Yes    |
| N                  | 1366   | 1366   | 1366   | 1366   | 1366   | 1366   |
| Adjusted-R²        | 0.5615 | 0.6659 | 0.5610 | 0.6653 | 0.5610 | 0.6654 |
Note: ***, **, and * denote 1%, 5%, and 10% significance levels, respectively. Heteroskedasticity-robust standard errors are reported in
parentheses.
Fig. 3. An illustration of parallel trend assumption test.
simulated using the initial share (exogenous variable) and the aggregate growth rate (common shock). The rationale behind the Bartik
IV is twofold. First, Bartik IV is uncorrelated with the residuals affecting the credit risk after controlling the year-fixed effect because
the initial share and common shock are regarded as exogenous variables that are not driven by the current bank’s decision-making.
Second, the Bartik IV is apparently highly correlated with the actual internal RegTech level. Therefore, we believe the Bartik IV
14

Z. Shi et al.                                                                                                                                          R  e  s e  a r  c h   i n   I n  t e r n  a  t i o  n a  l  B  u  s i n  e s  s  a  n d   F  i n  a  n c  e  75(2025)102780
Fig. 4. An illustration of the placebo test.
can partially handle the endogeneity issues in this paper.
The two-stage least squares (2SLS) regression results based on the IV method in Table 8demonstrate that the instrument has a
significantly positive relationship with internal RegTech in the first stage. The F-test statistic shows that the independent variable is
possibly endogenous and should be handled by the IV approach. As the Kleibergen-Paap rk LM statistic reveals, the null hypothesis of
the underidentification test is rejected at a 1% level. Furthermore, Bartik IV is not a weak IV, as shown in the rows of Cragg-Donald
Wald F, Kleibergen-Paap rk Wald F, and Stock-Wright LM S statistics that the null hypotheses of these tests are rejected at the 1%
significant level. The second-stage regression reveals a significantly negative impact of RegTech on credit risk at the 5% level, which
aligns with the findings in the baseline regression.
4.4.2. Ruling out the potential effect of bank FinTech
One may be concerned that the keywords of the internal RegTech partially overlap with those of bank FinTech, which makes it
challenging to distinguish whether bank FinTech or internal RegTech contributes to credit risk alleviation. To alleviate the concern, we
measure bank FinTech via two approaches and examine its role in mitigating bank credit risk. Regarding the first approach, we follow
Wu et al. (2023)to employ a text-mining method to construct a bank FinTech index (BF_TEXT) by counting the word frequency of
Table 8
The results of two-stage least squares regression based on the instrumental variable approach.
|     | First-stage regression | Second-stage regression |
| --- | ---------------------- | ----------------------- |
| ​   | RegTech                | NPL                     |
|     | 0.00029***             | ​                       |
Bartik IV
| ​                                   | (0.00002) | ​                 |
| ----------------------------------- | --------- | ----------------- |
| RegTech                             | ​         | (cid:0) 0.07858** |
| ​                                   | ​         | (0.03265)         |
| Controls                            | Yes       | Yes               |
| Type fixed effects                  | Yes       | Yes               |
| Year fixed effects                  | Yes       | Yes               |
| Province-year fixed effects         | Yes       | Yes               |
| N                                   | 1069      | 1069              |
| F-statistic of excluded instruments | 186.21*** |                   |
| Kleibergen-Paap rk LM statistic     | 171.63*** |                   |
304.23***
Cragg-Donald Wald F statistic
| Kleibergen-Paap rk Wald F statistic | 186.21*** |     |
| ----------------------------------- | --------- | --- |
| Stock-Wright LM S statistic         | 7.69***   |     |
Note: ***, **, and * denote 1%, 5%, and 10% significance levels, respectively. Heteroskedasticity-robust standard errors are reported
in parentheses. The f-statistic of excluded instruments denotes the statistic of the exogenous test. Cragg-Donald Wald F statistic,
Kleibergen-Paap rk Wald F statistic, and Stock-Wright LM S statistic are related to the weak instrumental variables tests. Kleibergen-
Paap rk LM statistic is the underidentification test.
15

Z. Shi et al. R e s e a r c h i n I n t e r n a t i o n a l B u s i n e s s a n d F i n a n c e 75(2025)102780
keywords related to bank FinTech in annual reports of commercial banks. In terms of the second approach, we employ the bank-year
FinTech patent applications as a proxy of bank FinTech (BF_PA), inspired by Tan et al. (2023).
The first two columns of Table 9report the results for the cases of employing BF_TEXT and BF_PA as the explanatory variables,
respectively. Both columns show that the coefficients of bank FinTech are positive but insignificant, implying that bank FinTech may
even increase bank credit risk. The finding aligns with those revealed in Wu et al. (2023)and provides direct evidence that internal
RegTech, rather than bank FinTech, contributes to credit risk mitigation effects for commercial banks. Possible explanations are as
follows: although bank FinTech has been applied to internal control, internal RegTech covers more comprehensive risk management
keywords and thus exhibits a significant credit risk reduction effect.
4.4.3. Further robustness check
In this subsection, the paper will perform additional tests to examine the reliability of our main conclusion.
First, our findings are robust to alternative dependent variables. Specifically, we draw on the research of Y. Zhang et al. (2023)to
employ the Z-score and PCR as alternative measures of credit risk. As shown in Column (3) of Table 9, using Z-score as the dependent
variable, the results show that the coefficient of RegTech is significantly positive at the 1% level. Column (4) employs PCR as an
alternative dependet variable and reveals that the coefficient of RegTech is significantly positive at the 1% level. These two columns of
results jointly support the effect of internal RegTech in reducing alternative proxies of bank credit risk. Our main findings are
confirmed again, and the robustness check indicates that the measurements of bank credit risk do not change the main findings.
Second, our findings are robust to alternative sample periods. Because the COVID-19 pandemic poses great shocks to the Chinese
banking sector, the paper excludes samples after 2019 to eliminate the noise brought by the pandemic, which may ensure a more
accurate estimation of the influence of internal RegTech on bank credit risk. The results in Column (5) of Table 9suggest that internal
RegTech poses significantly negative impacts on banks’ credit risk at the 5% level, further confirming the conclusion that internal
RegTech reduces bank credit risk. This indicates that the findings of this paper are not driven by the extreme period such as the COVID-
19 pandemic.
Third, our findings are robust to alternative clustered standard errors. In particular, we expanded the heteroskedasticity-robust
standard errors to ones clustered at three different levels: the city where the bank’s headquarters is located, the province where the
bank’s headquarters is located, and the type of bank. This modification allows us to consider the effects of different regional policy
environments and bank types on the nexus between internal RegTech and bank credit risk. Columns (6) to (8) of Table 9demonstrate
that, regardless of the level of clustering (city, province, or bank type), the point estimate of internal RegTech remains significantly
Table 9
The results of the robustness check.
Effect of bank FinTech Alternative dependent Alternative sample Alternative clustered standard errors
variables periods
​ (1) (2) (3) (4) (5) (6) (7) (8)
​ NPL NPL Z-score PCR Before 2020 NPL NPL NPL
BF_TEXT 0.02405 ​ ​ ​ ​ ​ ​ ​
​ (0.50594) ​ ​ ​ ​ ​ ​ ​
BF_PA ​ 0.00016 ​ ​ ​ ​ ​ ​
​ ​ (0.00010) ​ ​ ​ ​ ​ ​
RegTech ​ ​ 0.11836*** 0.03687*** (cid:0) 0.04389** (cid:0) 0.04666** (cid:0) 0.04666** (cid:0) 0.04666**
​ ​ ​ (0.03573) (0.01192) (0.01768) (0.02326) (0.01887) (0.01321)
Liquidity (cid:0) 0.00110 (cid:0) 0.00067 (cid:0) 0.00242 (cid:0) 0.00096 (cid:0) 0.00271* (cid:0) 0.00192 (cid:0) 0.00192 (cid:0) 0.00192**
​ (0.00123) (0.00117) (0.00233) (0.00072) (0.00159) (0.00174) (0.00152) (0.00056)
CAR (cid:0) 0.00728 (cid:0) 0.00921 0.08279*** 0.01345* (cid:0) 0.03042** (cid:0) 0.02073 (cid:0) 0.02073 (cid:0) 0.02073
​ (0.01244) (0.01159) (0.01966) (0.00751) (0.01514) (0.01766) (0.01697) (0.01481)
NIM 0.03889 0.03529 (cid:0) 0.00599 0.03566 0.01474 0.01882 0.01882 0.01882*
​ (0.02767) (0.02631) (0.04746) (0.02186) (0.02854) (0.04181) (0.04074) (0.00647)
ROA (cid:0) 0.88977*** (cid:0) 0.89456*** (cid:0) 0.15815 0.44362*** (cid:0) 0.68493*** (cid:0) 0.69972*** (cid:0) 0.69972*** (cid:0) 0.69972***
​ (0.09128) (0.08712) (0.15357) (0.05842) (0.09377) (0.12563) (0.15830) (0.07404)
LDR 0.00765*** 0.00849*** (cid:0) 0.00402 (cid:0) 0.01147*** 0.01890*** 0.01573*** 0.01573*** 0.01573**
​ (0.00164) (0.00157) (0.00336) (0.00137) (0.00232) (0.00310) (0.00247) (0.00274)
AEGOI 0.00372 0.00333 0.00146 (cid:0) 0.00207 0.00269 0.00412 0.00412 0.00412
​ (0.00277) (0.00266) (0.00491) (0.00174) (0.00283) (0.00416) (0.00453) (0.00323)
Constant 1.61723*** 1.58277*** 4.32531*** 5.57316*** 1.41122*** 1.38599*** 1.38599*** 1.38599**
​ (0.22976) (0.21315) (0.46813) (0.17487) (0.28068) (0.39210) (0.28694) (0.38229)
Type fixed effects Yes Yes Yes Yes Yes Yes Yes Yes
Year fixed effects Yes Yes Yes Yes Yes Yes Yes Yes
Province-Year fixed No No Yes Yes Yes Yes Yes Yes
effects
N 1303 1367 1211 1196 925 1303 1303 1303
Clustered standard - - - - - City Province Type
errors
Adjusted-R² 0.4038 0.4169 0.3903 0.5256 0.5565 0.5868 0.5816 0.5864
Note: ***, **, and * denote 1%, 5%, and 10% significance levels, respectively. Heteroskedasticity-robust standard errors are reported in Columns (1)
to (5). Robust standard errors clustered at city-, province-, and bank-type-level are reported in Columns (6), (7), and (8), respectively.
16

Z. Shi et al. R e s e a r c h i n I n t e r n a t i o n a l B u s i n e s s a n d F i n a n c e 75(2025)102780
negative at a 5% level, thereby reinforcing our conclusion that internal RegTech effectively reduces the credit risk of banks.
4.5. Further analysis
4.5.1. The role of different aspects of RegTech
Internal RegTech plays diverse roles and impacts in different application scenarios within the banking industry. To deeply un-
derstand the specific mechanisms of how internal RegTech reduces credit risk through different applications, this subsection divides
the internal RegTech keyword into three main dimensions: regulatory application, technological foundation, and compliance appli-
cation. In terms of regulatory application, internal RegTech enables regulatory bodies to monitor innovative products and complex
financial transactions more closely and swiftly, which is expected to enhance risk identification and monitoring capabilities, improve
regulatory processes, and increase regulatory efficiency. The technological foundation of internal RegTech underpins and empowers
the functionality and advantages of internal RegTech. Regarding compliance applications, internal RegTech provides solutions for
banks to reduce compliance costs, improve compliance efficiency, and boost compliance levels. As displayed in Columns (1) to (3) of
Table 10, the coefficients of RegTech are statistically negative at the 5% level for the compliance application and technological
foundations. At the same time, the estimate of internal RegTech is negative but insignificant for the regulatory application. These
results demonstrate that internal RegTech reduces risk across various application scenarios, but it is particularly effective in reducing
bank credit risk in compliance applications and technological foundations. These findings are quite reasonable since the technological
foundations may have been well-established from the RegTech 1.0 era, and the internal RegTech was designed for compliance
application for the RegTech 2.0 era. The relatively high maturity of the technological foundations and compliance application are the
main possible explanations for the more profound risk-mitigation effect. However, the emerging regulatory application is still
underexplored, which may diminish the power of internal RegTech in regulatory applications.
4.5.2. De-branching of banks
This subsection discusses the role of internal RegTech on bank branches, which serve as proxies for lending relationships, infor-
mation asymmetries, loan portfolio distributions, and exposure to deposit flows (Keil and Ongena, 2024). Branches, through direct
contact with customers, can access more comprehensive information about borrowers than public records provide (Liberti and
Petersen, 2019), thereby reducing information asymmetry, enhancing credit risk management, and increasing the availability of credit
in risk-exposed areas (Degryse et al., 2011). However, bank branches also face numerous challenges and negative impacts. Adverse
external environments can render some regional branches unprofitable or sustain high maintenance costs (Morgan et al., 2016).
Furthermore, the widespread adoption of Fintech and the customers’ declining offline financial requirements have largely rendered
bank branches superfluous (Buchak et al., 2018). In an effort to secure a greater share of the local market, branches may adopt more
lenient lending standards and offer higher interest rates on deposits, intensifying competition and increasing the credit risk faced by
regional banking sectors (C. Wang et al., 2023).
Yuan et al. (2023)confirmed that FinTech expansion exhibited a significant de-branching effect for banks, especially for the highly
overlapped products. The favor of social distancing and the FinTech giant’s market competition are possible explanations in their
studies. However, as a related but distinct concept, internal RegTech may also have a de-branching effect, but the explanations can be
quite different. Concretely, internal RegTech allows ML-based risk management, remote inspections, and digitalized monitoring,
which can partially replace the roles of branches in information collection and on-site inspection (McCarthy, 2022). In practice,
RegTech also gained much attention during the remote working period in 2020 (Financial Stability Board, 2020).
Inspired by Sun et al. (2023), and given the concentration of resources in Chinese banks, where larger banks have a significantly
greater number of branches than smaller ones, we utilize the ratio of the number of branches to the bank’s asset as a proxy variable for
the bank branches. Columns (4) and (5) of Table 10indicate that the coefficients of internal RegTech are significantly negative at the
1% level across the two columns. This suggests that internal RegTech may be critical in promoting banks’ de-branching. One possible
explanation is that, in contrast to the sensitivity of branches to environmental factors and the limitations of traditional credit
assessment methods in specific circumstances, internal RegTech provides banks with robust data analytics and real-time monitoring
tools, automating compliance tasks and loan monitoring. This reduces the demand for human resources and the necessity for estab-
lishing branches, which can be considered an internal technology-driven de-branching process (Keil and Ongena, 2024). Moreover,
internal RegTech enables regulatory agencies to conduct more comprehensive and frequent stress tests on banks, evaluating their
resilience in the face of diverse macroeconomic circumstances. To fulfill regulatory requirements and enhance capital efficiency, banks
are more selective about establishing new branches and closing costly and risky ones.
5. Conclusion and policy implications
Credit risk not only erodes bank liquidity and profitability but also increases the vulnerability of the banking sector. Therefore,
financial regulators have prioritized mitigating credit risk as a key objective of bank regulation. Driven by policy- and technology-
related factors, the emerging RegTech is modifying the landscape of bank regulations, while there is insufficient research on the ef-
fects of RegTech, especially the internal one, on the banking sector. To this end, we empirically examine the effect of internal RegTech
on bank credit risk in this paper. Utilizing panel data from 141 Chinese banks from 2011 to 2022, we are the first to construct a bank-
level internal RegTech index by analyzing the frequency of internal RegTech-related keywords in bank annual reports using text
mining methods. We then investigate the impact of internal RegTech on bank credit risk using a two-way fixed effects model. Empirical
results suggest that internal RegTech can significantly mitigate bank credit risk. Concretely, a one-standard-deviation increase in
17

Z. Shi et al.                                                                                                                                          R  e  s e  a r  c h   i n   I n  t e r n  a  t i o  n a  l  B  u  s i n  e s  s  a  n d   F  i n  a  n c  e  75(2025)102780
Table 10
The results of further analysis.
|                        | (1)             | (2) | (3) | (4)           | (5)           |
| ---------------------- | --------------- | --- | --- | ------------- | ------------- |
| ​                      | NPL             | NPL | NPL | Bank branches | Bank branches |
| Regulatory Application | (cid:0) 0.00243 | ​   | ​   | ​             | ​             |
| ​                      |                 | ​   | ​   | ​             | ​             |
(0.00165)
| Technological Foundation | ​   | (cid:0) 0.00057** | ​   | ​   | ​   |
| ------------------------ | --- | ----------------- | --- | --- | --- |
| ​                        | ​   | (0.00027)         | ​   | ​   | ​   |
0.00087**
| Compliance Application | ​   | ​   | (cid:0) | ​   | ​   |
| ---------------------- | --- | --- | ------- | --- | --- |
| ​                      | ​   | ​   |         | ​   | ​   |
(0.00036)
| RegTech   | ​         | ​         | ​         | (cid:0) 0.15991*** | (cid:0) 0.15546*** |
| --------- | --------- | --------- | --------- | ------------------ | ------------------ |
| ​         | ​         | ​         | ​         | (0.01424)          | (0.01839)          |
|           | (cid:0)   | (cid:0)   | (cid:0)   | ​                  | (cid:0) 0.00266*** |
| Liquidity | 0.00168   | 0.00177   | 0.00178   |                    |                    |
| ​         | (0.00128) | (0.00130) | (0.00127) | ​                  | (0.00070)          |
CAR (cid:0) 0.01996 (cid:0) 0.01933 (cid:0) 0.02022 ​ (cid:0) 0.02087***
| ​   | (0.01414) | (0.01436) | (0.01408) | ​   | (0.00788)  |
| --- | --------- | --------- | --------- | --- | ---------- |
|     |           |           |           | ​   | 0.07319*** |
| NIM | 0.02337   | 0.02169   | 0.02136   |     |            |
| ​   | (0.02711) | (0.02718) | (0.02711) | ​   | (0.02038)  |
ROA (cid:0) 0.70643*** (cid:0) 0.70250*** (cid:0) 0.71427*** ​ 0.27355***
| ​   |            |            |            | ​   |           |
| --- | ---------- | ---------- | ---------- | --- | --------- |
|     | (0.09262)  | (0.09315)  | (0.09208)  |     | (0.06741) |
| LDR | 0.01579*** | 0.01585*** | 0.01562*** | ​   | 0.00160   |
| ​   | (0.00227)  | (0.00226)  | (0.00227)  | ​   | (0.00160) |
0.01304***
| AEGOI | 0.00445   | 0.00422   | 0.00407   | ​   |           |
| ----- | --------- | --------- | --------- | --- | --------- |
| ​     |           |           |           | ​   |           |
|       | (0.00281) | (0.00281) | (0.00279) |     | (0.00225) |
Constant 1.16625*** 1.16573*** 1.23503*** 1.47929*** 0.93834***
| ​                           | (0.26155) | (0.26022) | (0.26153) | (0.06790) | (0.22067) |
| --------------------------- | --------- | --------- | --------- | --------- | --------- |
| Type fixed effects          | Yes       | Yes       | Yes       | Yes       | Yes       |
| Year fixed effects          | Yes       | Yes       | Yes       | Yes       | Yes       |
| Province-Year fixed effects | Yes       | Yes       | Yes       | Yes       | Yes       |
| N                           | 1303      | 1303      | 1303      | 1308      | 1055      |
| Adjusted-R²                 | 0.5843    | 0.5845    | 0.5861    | 0.3383    | 0.5087    |
Note: ***, **, and * denote 1%, 5%, and 10% significance levels, respectively. Heteroskedasticity-robust standard errors are reported in
parentheses.
internal RegTech level leads to a 7.39–11.90% decrease in bank credit risk. Regulatory intensity, income diversification, and charter
value are identified as potential channels. Regulatory intensity, income diversification, and charter value are identified as potential
channels through which internal RegTech reduces credit risk in banks. Additionally, we find that the credit risk mitigation effect of
internal RegTech is more pronounced in non-listed and low administrative-expense banks. We also address potential endogeneity
issues using the staggered DID approach and the IV techniques. To further ensure the robustness of our results, the potential effect of
bank FinTech, alternative proxies for the dependent variable, sample periods, and clustering of standard errors are considered, and our
main conclusions remain robust. In further analysis, we decompose the internal RegTech index into three subindices and find that
internal RegTech primarily exerts its effective role in the technological foundation and compliance application. The application of
internal RegTech also facilitates the de-branching of banks.
This paper posits that internal RegTech plays a pivotal role in reducing bank credit risk by enhancing prudential supervision and
improving banks’ compliance management levels. To this end, it is imperative to deepen the integration of internal RegTech with
banking operations and financial regulation, as this will serve to prevent systemic risks and ensure the stable development of the
economy. Based on our main findings, we can propose the following policy implications.
First, banks should place greater emphasis on utilizing internal RegTech for risk management. The enhancement of the application
of internal RegTech, particularly in data analysis and real-time risk monitoring, enables banks to more accurately manage and predict
potential risks. Therefore, banks should invest in advanced risk assessment tools and data processing systems, explore collaborations
with fintech companies to gain additional technology and support, and further enhance their competitiveness in the market.
Second, there should be a continued focus on the compliance applications of internal RegTech, enhancing the integration of in-
ternal RegTech with external ones. Banks should further increase the use of internal RegTech in compliance processes, adopting more
advanced compliance monitoring systems and strengthening their compliance data analysis capabilities to improve risk identification
and management efficiency. Regulatory bodies should enhance the prudential supervision of banks using external RegTech, employing
advanced real-time data analysis tools to monitor banks’ risk exposures and automating systems to track bank market behaviors and
credit risks. In addition, regulatory bodies should consider collaborating with FinTech giants to apply the latest technological solu-
tions, thereby enhancing analytical capabilities based on cloud computing and big data technologies.
This paper may have some limitations. First, although we attempt to collect a dataset consisting of banks that account for more than
74% of the total assets of the Chinese banking sector, a large number of city or rural banks is still missing. It would be interesting to
include more city and rural banks further. Second, though internal RegTech is initially measured in this paper, the word frequency
counting may be criticized as too simple and can hardly extract much information concerning RegTech from the annual reports.
Further research can consider other sophisticated but powerful techniques to extract internal RegTech-related information. Third, one
can further investigate the role of RegTech on regulatory actions (e.g., more accurate or frequent regulations) once micro-level reg-
ulatory data are available. Finally, given the solid nexus between internal RegTech and external RegTech, future studies can build a
18

Z. Shi et al. R e s e a r c h i n I n t e r n a t i o n a l B u s i n e s s a n d F i n a n c e 75(2025)102780
comprehensive RegTech index that includes both internal and external RegTech.
CRediT authorship contribution statement
Sun Naili: Visualization, Data curation. Zheng Qiong: Writing – original draft, Conceptualization. Shi Zhengxu: Writing – original
draft, Software, Methodology, Formal analysis, Data curation. Xia Yufei: Writing – original draft, Software, Project administration,
Methodology, Formal analysis, Data curation, Conceptualization. He Lingyun: Methodology, Formal analysis, Conceptualization.
Declaration of Competing Interest
The authors declare that they have no known competing financial interests or personal relationships that could have appeared to
influence the work reported in this paper.
Acknowledgements
This work was supported by the National Natural Science Foundation of China (Grant Nos. 72103082 and 72102091), the Post-
graduate Research & Practice Innovation Program of Jiangsu Province (Grant No. KYCX24_3052), and the Humanities and Social
Science Fund of the Ministry of Education of China (Grant No. 23YJA910004).
Appendix A. Supporting information
Supplementary data associated with this article can be found in the online version at doi:10.1016/j.ribaf.2025.102780.
Data availability
Data will be made available on request.
References
Abdelaziz, H., Rim, B., Helmi, H., 2020. The interactional relationships between credit risk, liquidity risk and bank profitability in MENA Region. Glob. Bus. Rev. 23
(3), 561–583. https://doi.org/10.1177/0972150919879304.
Ahern, D., 2021. Regulatory lag, regulatory friction and regulatory transition as FinTech disenablers: calibrating an EU response to the regulatory sandbox
phenomenon. Eur. Bus. Organ. Law Rev. 22 (3), 395–432. https://doi.org/10.1007/s40804-021-00217-z.
An, X., Ding, Y., Wang, Y., 2023. Green credit and bank risk: does corporate social responsibility matter? Financ. Res. Lett. 58. https://doi.org/10.1016/j.
frl.2023.104349.
Anagnostopoulos, I., 2018. Fintech and regtech: impact on regulators and banks. J. Econ. Bus. 100, 7–25. https://doi.org/10.1016/j.jeconbus.2018.07.003.
Andersen, H., 2011. Procyclical implications of Basel II: can the cyclicality of capital requirements be contained? J. Financ. Stab. 7 (3), 138–154. https://doi.org/
10.1016/j.jfs.2010.05.001.
Arner, D.W., Barberis, J., Buckey, R.P., 2016. FinTech, RegTech, and the reconceptualization of financial regulation. Northwest. J. Int. Law Bus. 37, 371. 〈https://
scholarlycommons.law.northwestern.edu/njilb/vol37/iss3/2〉.
Arping, S., 2019. Competition and risk taking in banking: the charter value hypothesis revisited. J. Bank. Financ. 107, 105609. https://doi.org/10.1016/j.
jbankfin.2019.105609.
Ashraf, B.N., Zheng, C., Jiang, C., Qian, N., 2020. Capital regulation, deposit insurance and bank risk: international evidence from normal and crisis periods. Res. Int.
Bus. Financ. 52. https://doi.org/10.1016/j.ribaf.2020.101188.
Bai, J., 2009. Panel data models with interactive fixed effects. Econometrica 77 (4), 1229–1279. https://doi.org/10.3982/ECTA6135.
Baker, S.R., Bloom, N., Davis, S.J., 2016. Measuring economic policy uncertainty. Q. J. Econ. 131 (4), 1593–1636. https://doi.org/10.1093/qje/qjw024.
Bakkar, Y., Rugemintwari, C., Tarazi, A., 2020. Charter value, risk-taking and systemic risk in banking before and after the global financial crisis of 2007-2008. Appl.
Econ. 52 (36), 3898–3918. https://doi.org/10.1080/00036846.2020.1725234.
Barakat, A., Hussainey, K., 2013. Bank governance, regulation, supervision, and risk reporting: evidence from operational risk disclosures in European banks. Int. Rev.
Financ. Anal. 30, 254–273. https://doi.org/10.1016/j.irfa.2013.07.002.
Barth, J.R., Caprio Jr, G., Levine, R., 2004. Bank regulation and supervision: what works best? J. Financ. Inter. 13 (2), 205–248. https://doi.org/10.1016/j.
jfi.2003.06.002.
Berger, A.N., Cai, J., Roman, R.A., Sedunov, J., 2022. Supervisory enforcement actions against banks and systemic risk. J. Bank. Financ. 140. https://doi.org/
10.1016/j.jbankfin.2021.106222.
Berger, A.N., DeYoung, R., 1997. Problem loans and cost efficiency in commercial banks. J. Bank. Financ. 21 (6), 849–870. https://doi.org/10.1016/S0378-4266(97)
00003-4.
Bhat, G., Ryan, S.G., Vyas, D., 2019. The implications of credit risk modeling for banks’ loan loss provisions and loan-origination procyclicality. Manag. Sci. 65 (5),
2116–2141. https://doi.org/10.1287/mnsc.2018.3041.
Bian, W., Ren, Y., Zhang, H., 2022. Do multiple large shareholders matter in financial firms? Evidence from China. Pac. Basin Financ. J. 74. https://doi.org/10.1016/j.
pacfin.2022.101805.
Bischof, J., Daske, H., Elfers, F., Hail, L., 2022. A tale of two supervisors: compliance with risk disclosure regulation in the banking sector. Contemp. Account. Res. 39
(1), 498–536. https://doi.org/10.1111/1911-3846.12715.
Bordo, M.D., Duca, J.V., Koch, C., 2016. Economic policy uncertainty and the credit channel: aggregate and bank level US evidence over several decades. J. Financ.
Stab. 26, 90–106. https://doi.org/10.1016/j.jfs.2016.07.002.
Bourgain, A., Pieretti, P., Zanaj, S., 2012. Financial openness, disclosure and bank risk-taking in MENA countries. Emerg. Mark. Rev. 13 (3), 283–300. https://doi.org/
10.1016/j.ememar.2012.01.002.
Bouteska, A., Büyükog˘lu, B., Eks¸i, I.H., 2023. How effective are banking regulations on banking performance and risk? Evidence from selected European countries.
Financ. Res. Lett. 53. https://doi.org/10.1016/j.frl.2022.103604.
19

Z. Shi et al. R e s e a r c h i n I n t e r n a t i o n a l B u s i n e s s a n d F i n a n c e 75(2025)102780
Boyson, N.M., Fahlenbrach, R., Stulz, R.M., 2016. Why don’t all banks practice regulatory arbitrage? Evidence from usage of trust-preferred securities. Rev. Financ.
Stud. 29 (7), 1821–1859. https://doi.org/10.1093/rfs/hhw007.
Breuer, M., Dehaan, E.D., 2024. Using and interpreting fixed effects models. J. Account. Res. 62 (4), 1183–1226. https://doi.org/10.1111/1475-679X.12559.
Buchak, G., Matvos, G., Piskorski, T., Seru, A., 2018. Fintech, regulatory arbitrage, and the rise of shadow banks. J. Financ. Econ. 130 (3), 453–483. https://doi.org/
10.1016/j.jfineco.2018.03.011.
Buckley, R.P., Arner, D.W., Zetzsche, D.A., Weber, R.H., 2020. The road to RegTech: the (astonishing) example of the European Union. J. Bank. Regul. 21, 26–36.
https://doi.org/10.1057/s41261-019-00104-1.
Butler, T., O’Brien, L., 2019. Understanding RegTech for digital regulatory compliance. Disrupting Financ.: FinTech Strategy 21st Century 85–102. https://doi.org/
10.1007/978-3-030-02330-0_6.
Calm`es, C., Th´eoret, R., 2014. Bank systemic risk and macroeconomic shocks: Canadian and U.S. evidence. J. Bank. Financ. 40, 388–402. https://doi.org/10.1016/j.
jbankfin.2013.11.039.
Campbell-Verduyn, M., Lenglet, M., 2023. Imaginary failure: RegTech in finance. N. Political Econ. 28 (3), 468–482. https://doi.org/10.1080/
13563467.2022.2140795.
Cardillo, G., Cotugno, M., Perdichizzi, S., Torluccio, G., 2024. Bank market power and supervisory enforcement actions. Int. Rev. Financ. Anal. 91. https://doi.org/
10.1016/j.irfa.2023.103014.
Chao, X., Ran, Q., Chen, J., Li, T., Qian, Q., Ergu, D., 2022. Regulatory technology (Reg-Tech) in financial stability supervision: taxonomy, key methods, applications
and future directions. Int. Rev. Financ. Anal. 80, 102023. https://doi.org/10.1016/j.irfa.2022.102023.
Charoenwong, B., Kowaleski, Z.T., Kwan, A., Sutherland, A.G., 2024. RegTech: technology-driven compliance and its effects on profitability, operations, and market
structure. J. Financ. Econ. 154. https://doi.org/10.1016/j.jfineco.2024.103792.
Cheng, M., Qu, Y., 2020. Does bank FinTech reduce credit risk? Evidence from China. Pac. Basin Financ. J. 63. https://doi.org/10.1016/j.pacfin.2020.101398.
Chortareas, G.E., Girardone, C., Ventouri, A., 2012. Bank supervision, regulation, and efficiency: evidence from the European Union. J. Financ. Stab. 8 (4), 292–302.
https://doi.org/10.1016/j.jfs.2011.12.001.
Chronopoulos, D.K., Rempoutsika, L.M., Wilson, J.O., 2024. Audit committee oversight and bank financial reporting quality. J. Bus. Financ. Account. 51 (1-2),
657–687. https://doi.org/10.1111/jbfa.12738.
Clarke, R., 2019. Regulatory alternatives for AI. Comput. Law Secur. Rev. 35 (4), 398–409. https://doi.org/10.1016/j.clsr.2019.04.008.
Corsi, F., Marmi, S., Lillo, F., 2016. When micro prudence increases macro risk: the destabilizing effects of financial innovation, leverage, and diversification. Oper.
Res. 64 (5), 1073–1088. https://doi.org/10.1287/opre.2015.1464.
Danisman, G.O., Demirel, P., 2019. Bank risk-taking in developed countries: the influence of market power and bank regulations. J. Int. Financ. Mark., Inst. Money 59,
202–217. https://doi.org/10.1016/j.intfin.2018.12.007.
Davis, S., Liu, D., & Sheng, X. 2019. Economic policy uncertainty since China: The view from Mainland newspapers. Paper presented at the SITE conference on the
“Macroeconomics of Uncertainty and Volatility”, August.
Degryse, H., Mariathasan, M., Tang, H.T., 2023. GSIB status and corporate lending. J. Corp. Financ. 80. https://doi.org/10.1016/j.jcorpfin.2023.102362.
Degryse, H., Masschelein, N., Mitchell, J., 2011. Staying, dropping, or switching: the impacts of bank mergers on small firms. Rev. Financ. Stud. 24 (4), 1102–1140.
https://doi.org/10.1093/rfs/hhp126.
Delis, M.D., Staikouras, P.K., 2011. Supervisory effectiveness and bank risk. Rev. Financ. 15 (3), 511–543. https://doi.org/10.1093/rof/rfq035.
Delis, M., Staikouras, P., Tsoumas, C., 2017. Formal enforcement actions and bank behavior. Manag. Sci. 63 (4), 959–987. https://doi.org/10.1287/mnsc.2015.2343.
Duan, Y., Fan, X., Wang, Y., 2022. Economic policy uncertainty and bank systemic risk: a cross-country analysis. Pac. Basin Financ. J. 75, 101828. https://doi.org/
10.1016/j.pacfin.2022.101828.
Duho, K.C.T., Onumah, J.M., Owodo, R.A., 2020. Bank diversification and performance in an emerging market. Int. J. Manag. Financ. 16 (1), 120–138. https://doi.
org/10.1108/IJMF-04-2019-0137.
Dutra, T.M., Teixeira, J.C.A., Dias, J.C., 2023. Banking regulation and banks’ risk-taking behavior: the role of investors’ protection. Q. Rev. Econ. Financ. 90, 124–148.
https://doi.org/10.1016/j.qref.2023.06.002.
Elamer, A.A., Ntim, C.G., Abdou, H.A., Owusu, A., Elmagrhi, M., Ibrahim, A.E.A., 2020. Are bank risk disclosures informative? Evidence from debt markets. Int. J.
Financ. Econ. 26 (1), 1270–1298. https://doi.org/10.1002/ijfe.1849.
Financial Stability Board, 2020. The use of supervisory and regulatory technology by authorities and regulated institutions: Market developments and financial
stability implications. Financial Stability Board, Basel, Switzerland https://www. fsb. org/wp-content/uploads P, 91020.
Fiordelisi, F., Mare, D.S., 2014. Competition and financial stability in European cooperative banks. J. Int. Money Financ. 45, 1–16. https://doi.org/10.1016/j.
jimonfin.2014.02.008.
Gonz´alez, F., 2005. Bank regulation and risk-taking incentives: an international comparison of bank risk. J. Bank. Financ. 29 (5), 1153–1184. https://doi.org/
10.1016/j.jbankfin.2004.05.029.
Gorton, G., Winton, A., 2017. Liquidity provision, bank capital, and the macroeconomy. J. Money, Credit Bank. 49 (1), 5–37. https://doi.org/10.1111/jmcb.12367.
Griffin, D., Li, K., Xu, T., 2021. Board gender diversity and corporate innovation: international evidence. J. Financ. Quant. Anal. 56 (1), 123–154. https://doi.org/
10.1017/S002210901900098X.
Gu, M., Li, D., Ni, X., 2022. Too much to learn? The (un)intended consequences of RegTech development on mergers and acquisitions. J. Corp. Financ. 76. https://doi.
org/10.1016/j.jcorpfin.2022.102276.
Guo, J., Wu, D., 2024. Capital market openness and bank credit risk: evidence from listed commercial banks. Financ. Res. Lett. 63. https://doi.org/10.1016/j.
frl.2024.105282.
He, M., Song, G., Chen, Q., 2023b. Fintech adoption, internal control quality and bank risk taking: evidence from Chinese listed banks. Financ. Res. Lett. 57. https://
doi.org/10.1016/j.frl.2023.104235.
He, D., Wu, Y., Wang, Y., Xing, X., 2023a. Prudential regulation and bank performance: evidence from China. Pac. -Basin Financ. J. 82. https://doi.org/10.1016/j.
pacfin.2023.102181.
Huong, T.T.X., Nga, T.T.T., Oanh, T.T.K., 2021. Liquidity risk and bank performance in Southeast Asian countries: a dynamic panel approach. Quant. Financ. Econ. 5
(1), 111–133. https://doi.org/10.3934/qfe.2021006.
Jia, X., 2024. FinTech penetration, charter value, and bank risk-taking. J. Bank. Financ. 161. https://doi.org/10.1016/j.jbankfin.2024.107111.
Jiang, C., Yao, S., Feng, G., 2013. Bank ownership, privatization, and performance: Evidence from a transition country. J. Bank. Financ. 37 (9), 3364–3372. https://
doi.org/10.1016/j.jbankfin.2013.05.009.
Kavassalis, P., Stieber, H., Breymann, W., Saxton, K., Gross, F.J., 2018. An innovative RegTech approach to financial risk monitoring and supervisory reporting. J. Risk
Financ. 19 (1), 39–55. https://doi.org/10.1108/JRF-07-2017-0111.
Ke, K., Xu, W., He, Y., 2024. Do regulatory penalties reduce risk-taking of banks? North Am. J. Econ. Financ. 70. https://doi.org/10.1016/j.najef.2023.102073.
Keil, J., Ongena, S., 2024. The demise of branch banking–technology, consolidation, bank fragility. J. Bank. Financ. 158, 107038. https://doi.org/10.1016/j.
jbankfin.2023.107038.
Kirchner, C., 2011. Evolution of law: Interplay between private and public rule-making-a new institutional economics-analysis. Erasmus L. Rev. 4, 161.
Kloptchenko, A., Eklund, T., Karlsson, J., Back, B., Vanharanta, H., Visa, A., 2004. Combining data and text mining techniques for analysing financial reports. Intell.
Syst. Account. Financ. Manag.: Int. J. 12 (1), 29–41. https://doi.org/10.1002/isaf.239.
Ko¨nig-Kersting, C., Trautmann, S.T., Vlahu, R., 2022. Bank instability: interbank linkages and the role of disclosure. J. Bank. Financ. 134. https://doi.org/10.1016/j.
jbankfin.2021.106353.
Ko¨nigstorfer, F., Thalmann, S., 2020. Applications of Artificial Intelligence in commercial banks – a research agenda for behavioral finance. J. Behav. Exp. Financ. 27.
https://doi.org/10.1016/j.jbef.2020.100352.
Lai, S., Lin, C., Ma, X., 2023. RegTech adoption and the cost of capital. Manag. Sci. 70 (1), 309–331. https://doi.org/10.1287/mnsc.2022.4660.
20

Z. Shi et al. R e s e a r c h i n I n t e r n a t i o n a l B u s i n e s s a n d F i n a n c e 75(2025)102780
Lan, G., Li, D., Yang, S., 2023. Costs of voting and firm performance: evidence from RegTech adoption in Chinese listed firms. Res. Int. Bus. Financ. 64. https://doi.
org/10.1016/j.ribaf.2022.101868.
Lee, T.-H., Chih, S.-H., 2013. Does financial regulation affect the profit efficiency and risk of banks? Evidence from China’s commercial banks. North Am. J. Econ.
Financ. 26, 705–724. https://doi.org/10.1016/j.najef.2013.05.005.
Liang, F., Zhao, P., Huang, Z., 2023. Financial technology, macroeconomic uncertainty, and commercial banks’ proactive risk-taking in China. China Econ. Q. Int. 3
(2), 77–87. https://doi.org/10.1016/j.ceqi.2023.04.001.
Liberti, J.M., Petersen, M.A., 2019. Information: hard and soft. Rev. Corp. Financ. Stud. 8 (1), 1–41. https://doi.org/10.1093/rcfs/cfy009.
Louhichi, A., Louati, S., Boujelbene, Y., 2020. The regulations–risk taking nexus under competitive pressure: what about the Islamic banking system? Res. Int. Bus.
Financ. 51. https://doi.org/10.1016/j.ribaf.2019.101074.
Lundtofte, F., Nielsen, C.Y., 2019. The effect of stricter capital regulation on banks’ risk-taking: theory and evidence. Eur. Financ. Manag. 25 (5), 1229–1248. https://
doi.org/10.1111/eufm.12205.
Luo, S., Sun, Y., Yang, F., Zhou, G., 2022. Does fintech innovation promote enterprise transformation? Evidence from China. Technol. Soc. 68, 101821. https://doi.
org/10.1016/j.techsoc.2021.101821.
Martens, D., Provost, F., Clark, J., de Fortuny, E.J., 2016. Mining massive fine-grained behavior data to improve predictive analytics. MIS Q. 40 (4), 869–888. 〈https://
www.jstor.org/stable/26629680〉.
McCarthy, J., 2022. The regulation of RegTech and SupTech in finance: ensuring consistency in principle and in practice. J. Financ. Regul. Compliance 31 (2),
186–199. https://doi.org/10.1108/jfrc-01-2022-0004.
Mehmood, A., De Luca, F., 2023. How does non-interest income affect bank credit risk? Evidence before and during the COVID-19 pandemic. Financ. Res. Lett. 53,
103657. https://doi.org/10.1016/j.frl.2023.103657.
Mirzaei, A., Samet, A., 2022. Effectiveness of macroprudential policies: do stringent bank regulation and supervision matter? Int. Rev. Econ. Financ. 80, 342–360.
https://doi.org/10.1016/j.iref.2022.02.037.
Morgan, D.P., Pinkovskiy, M.L., Yang, B., 2016. Retrieved from. Bank. Deserts, Branch Closings, soft Inf.
Nagar, V., Schoenfeld, J., Wellman, L., 2019. The effect of economic policy uncertainty on investor information asymmetry and management disclosures. J. Account.
Econ. 67 (1), 36–57. https://doi.org/10.1016/j.jacceco.2018.08.011.
Naili, M., Lahrichi, Y., 2022. The determinants of banks’ credit risk: review of the literature and future research agenda. Int. J. Financ. Econ. 27 (1), 334–360. https://
doi.org/10.1002/ijfe.2156.
´
Najam, H., Abbas, J., Alvarez-Otero, S., Dogan, E., Sial, M.S., 2022. Towards green recovery: can banks achieve financial sustainability through income diversification
in ASEAN countries? Econ. Anal. Policy 76, 522–533. https://doi.org/10.1016/j.eap.2022.09.004.
Nguyen, T.C., 2021. Economic policy uncertainty and bank stability: does bank regulation and supervision matter in major European economies? J. Int. Financ. Mark.,
Inst. Money 74. https://doi.org/10.1016/j.intfin.2021.101387.
Ni, Q., Zhang, L., Wu, C., 2023. Fintech and commercial bank risks–the moderating effect of financial regulation. Financ. Res. Lett. 58. https://doi.org/10.1016/j.
frl.2023.104536.
Packin, N.G., 2018. RegTech, compliance and technology judgment rule. Chi. -Kent. L. Rev. 93, 193.
Papantoniou, A.A., 2022. Regtech: steering the regulatory spaceship in the right direction? J. Bank. Financ. Technol. 6 (1), 1–16. https://doi.org/10.1007/s42786-
022-00038-9.
Reinhart, C.M., Rogoff, K.S., 2011. From financial crash to debt crisis. Am. Econ. Rev. 101 (5), 1676–1706. https://doi.org/10.1257/aer.101.5.1676.
Salas, V., Saurina, J., 2002. Credit risk in two institutional regimes: spanish commercial and savings banks. J. Financ. Serv. Res. 22 (3), 203–224. https://doi.org/
10.1023/A:1019781109676.
Siering, M., 2022. Explainability and fairness of RegTech for regulatory enforcement: automated monitoring of consumer complaints. Decis. Support Syst. 158,
113782. https://doi.org/10.1016/j.dss.2022.113782.
Silva, W., Kimura, H., Sobreiro, V.A., 2017. An analysis of the literature on systemic financial risk: a survey. J. Financ. Stab. 28, 91–114. https://doi.org/10.1016/j.
jfs.2016.12.004.
Sun, R., Zhou, N., Zhang, B., 2023. Can bank branch establishment help SMEs survive? Evidence from China. Int. Rev. Financ. Anal. 88, 102694. https://doi.org/
10.1016/j.irfa.2023.102694.
Tan, Z., Wang, H., Hong, Y., 2023. Does bank FinTech improve corporate innovation? Financ. Res. Lett. 55, 103830. https://doi.org/10.1016/j.frl.2023.103830.
Teichmann, F., Boticiu, S., Sergi, B.S., 2023. RegTech – potential benefits and challenges for businesses. Technol. Soc. 72. https://doi.org/10.1016/j.
techsoc.2022.102150.
Tran, D.V., Hoang, K., Nguyen, C., 2021. How does economic policy uncertainty affect bank business models? Financ. Res. Lett. 39, 101639. https://doi.org/10.1016/
j.frl.2020.101639.
Wang, C., Dong, Y., Ge, R., 2023. Bank branching deregulation and the credit risk of the regional banking sector: evidence from city commercial banks in China.
Emerg. Mark. Rev. 55. https://doi.org/10.1016/j.ememar.2022.100969.
Wang, R., Liu, J., Luo, H., 2021. Fintech development and bank risk taking in China. Eur. J. Financ. 27 (4-5), 397–418. https://doi.org/10.1080/
1351847X.2020.1805782.
Wu, X., Jin, T., Yang, K., Qi, H., 2023. The impact of bank FinTech on commercial banks’ risk-taking in China. Int. Rev. Financ. Anal. 90, 102944. https://doi.org/
10.1016/j.irfa.2023.102944.
Xia, Y., Guo, X., Li, Y., He, L., Chen, X., 2022. Deep learning meets decision trees: an application of a heterogeneous deep forest approach in credit scoring for online
consumer lending. J. Forecast. 41 (8), 1669–1690. https://doi.org/10.1002/for.2891.
Xia, Y., Liao, Z., Xu, J., Li, Y., 2022. From credit scoring to regulatory scoring: comparing credit scoring models from a regulatory perspective, 1954–1990-1954–1990
Technol. Econ. Dev. Econ. 28 (6). https://doi.org/10.3846/tede.2022.17045.
Xia, Y., Lu, X., Hao, Z., Shi, H., 2024. Internal regulatory technology (RegTech) and bank liquidity risk: evidence from Chinese listed banks. Appl. Econ. Lett. 1–6.
https://doi.org/10.1080/13504851.2024.2400310.
Xia, Y., Shi, Z., Du, X., Zheng, Q., 2024. Extracting narrative data via large language models for loan default prediction: when talk isn’t cheap. Appl. Econ. Lett. 1–6.
https://doi.org/10.1080/13504851.2023.2275647.
Xie, X., Wang, S., 2023. Digital transformation of commercial banks in China: measurement, progress and impact. China Econ. Q. Int. 3 (1), 35–45. https://doi.org/
10.1016/j.ceqi.2023.03.002.
Yuan, K., Li, W., Zhang, W., 2023. Your next bank is not necessarily a bank: FinTech expansion and bank branch closures. Econ. Lett. 222, 110948. https://doi.org/
10.1016/j.econlet.2022.110948.
Zhang, A., Wang, S., Liu, B., Fu, J., 2020. How government regulation of interbank financing impacts risk for Chinese commercial banks. J. Asian Econ. 66. https://
doi.org/10.1016/j.asieco.2019.101148.
Zhang, Y., Ye, S., Liu, J., Du, L., 2023. Impact of the development of FinTech by commercial banks on bank credit risk. Financ. Res. Lett., 103857 https://doi.org/
10.1016/j.frl.2023.103857.
Zhang, X., Yu, L., 2024. Consumer credit risk assessment: a review from the state-of-the-art classification algorithms, data traits, and learning methods. Expert Syst.
Appl. 237, 121484. https://doi.org/10.1016/j.eswa.2023.121484.
Zhu, W., Yang, J., 2016. State ownership, cross-border acquisition, and risk-taking: evidence from China’s banking industry. J. Bank. Financ. 71, 133–153. https://
doi.org/10.1016/j.jbankfin.2016.05.004.
21