| No News | is Bad       | News:        | Strategic    |           | Disclosure | on  |
| ------- | ------------ | ------------ | ------------ | --------- | ---------- | --- |
|         | Online       | Interactive  |              | Platforms |            |     |
|         | Yuqin Huang* |              | Maobin       | Xu†       | Tong Li‡   |     |
|         |              | First draft: | January      | 2021      |            |     |
|         |              | Current      | draft: April | 2023      | §          |     |
*School of Finance, Central University of Finance and Economics. Email: huangyuqin@cufe.edu.cn.
HuangacknowledgesthefinancialsupportfromtheNationalNaturalScienceFoundationofChina(ProjectNo.
71673318) and the Major Program of National Fund of Philosophy and Social Science of China (Project No.
19ZDA098).
†Correspondingauthor. SchoolofManagementandEconomics,TheChineseUniversityofHongKong,Shen-
zhen. Email: maobinxu@link.cuhk.edu.cn. 2001LongxiangBoulevard, LonggangDistrict, Shenzhen, 518172,
China.
‡HKUBusinessSchool,TheUniversityofHongKong.
|     |     |     | Email: | litong17@hku.hk. |     |     |
| --- | --- | --- | ------ | ---------------- | --- | --- |
§WearegratefulforthevaluablecommentsandsuggestionsfromJingjingXia,YingWang,YingguangZhang,
andtheparticipantsatthe2022AsianFinanceAssociationAnnualConference.
Electronic copy available at: https://ssrn.com/abstract=4167782

| No News | is Bad | News:       | Strategic | Disclosure | on  |
| ------- | ------ | ----------- | --------- | ---------- | --- |
|         | Online | Interactive | Platform  |            |     |
Abstract
We investigate how firms disclose information on online interactive platforms with high
frequencyandalmostzeroinformationcostforinvestors. Byanalyzingover3millionques-
tionsfrominvestorsandtheirrepliesfromfirmsontwoplatformsestablishedbyChinese
stock exchanges, our machine learning algorithms reveal that firms provide a significant
number (16% on average) of non-answer responses — answers containing no clear, spe-
cific, or useful information. Consistent with strategic information hoarding, non-answers
are typically followed by unfavorable earning news. Moreover, firms with higher non-
answerratestendtohavelowerpriceefficiencyandhigherstockpricecrashrisk. Astrict
regulationpolicyonnon-answersispracticabletoprotectinvestors.
| JELClassification: | G38,G14,G12,G34 |     |     |     |     |
| ------------------ | --------------- | --- | --- | --- | --- |
Keywords: StrategicDisclosure;Non-Answer;MachineLearning;BadNews
Electronic copy available at: https://ssrn.com/abstract=4167782

1 Introduction
Theoretical frameworks have suggested that frequent disclosure promotes the acquisition
of private information and enhances the informativeness of prices (Banerjee and Breon-Drish,
2022). Furthermore, strict disclosure requirements can reduce the inefficiency of withhold-
ing unfavorable information due to the associated litigation risk (Marinovic and Varas, 2016).
Public-firm regulators have therefore invested significant resources and effort into improving
information transparency and equality. The prevailing belief is that as the availability of infor-
mationincreasesandthecostofobtainingitdecreases,thedisclosureenvironmentwillbecome
increasinglytransparentandtimely. However,asourresearchwilldemonstrate,evenifthecost
ofobtaininginformationisalmostnegligible,anddisclosurefrequencyishighandinreal-time,
firms’strategicdisclosurebehaviorwillpersistandevolve,makingitincreasinglychallenging
toidentifyinstancesofinformationconcealment.
Foralong time,investors havebeenpassive recipientsof informationdisclosedby firms,
relyingonfinancialreports,mandatoryandvoluntarydisclosures,newspapers,andevensocial
media. While there have been attempts to incentivize investors to become active questioners,
theseeffortshavenotbeenexplicitlydesignedforinvestors,orthecostofobtaininginformation
hasbeentoohigh. Inconferencecallsforanalysts,firmsmaykeepsilenttoanalysts’questions
(Hollanderetal.,2010)orprovidenon-answersthatdonotconveyanyclear,specific,oruseful
information (Gow et al., 2021). Even in disclosure mediums designed for investors, investors
still have participation restrictions. Such as that, the analyst/investor day (Kirk and Markov,
2016) only allows influential market participants to interact privately with managers. Given
the rapid emergence of non-answers, our research aims to verify the first-order question——
what information do non-answers contain? More importantly, we wonder whether firms hide
information in an ideal and perfect environment with low information cost, high frequency, no
timelimit,andhighinitiativeforinvestors. Iftherearestillnon-answers,whatshouldregulators
dotoavoidthatandprotectinvestors?
WefirstillustrateanexampleusingtheQ&AsofthefirmBeijing BainationPicturesCo.,
Ltd. (stockcode: 300291)inthefirstquarterof20221.
Wecapturedanon-answerfromareplyonMarch3,2022.
Q:WillyouissuedigitalcollectionsforfilmandTVdramas?
1SeeFigureB2fororiginaldetails.
1
Electronic copy available at: https://ssrn.com/abstract=4167782

A: Hello, you can pay attention to the company’s WeChat public account “Hualu
Baina” to learn about the project and business situation. Thank you for your at-
tention.
AnotherquestionwasrepliedtoinasimilarwayonMarch31,2022.
Q:MayIaskwhichmoviesandTVdramasthecompanyiscurrentlyshooting,and
whichwillbereleasedsoon!!!
A:Hello,pleasepayattentiontothecompany’sofficialwebsite(www.hualbn.com)
or the company’s WeChat public account “Hualu Baina” for the latest news and
projects. Thankyouforyourattentiontoourcompany.
Evenwhenoneinvestorisquestioningtheproductioncapacity,whichisthemainbusiness
andprofitsourceofthefirm,theychoosethesamereplyanddonotexplainanythingtoalleviate
investors’concernonMarch31,2022.
Q:Therehasbeennonewsonthecompany’sofficialwebsiteandWeChataccount
forseveralmonths. Isthecompany’scurrentreserveoffilmandTVdramasinshort
supply?
A:(Thesamereplyasbefore.)
Eventually,whenthefirmannounceditsfirstquarterreportonApril29,2022,thenetprofit
attributabletoshareholdersdecreasedby185.95%comparedwiththefirstquarterof2021! We
alsowitnessahugepricecrashaftertheannouncement.
In this study, we employ machine learning algorithms to examine more than 3 million
question-answerpairsspanningtheyears2010to2020. Ourresearchrevealsthataconsiderable
proportion of responses (16% on average) comprise what we refer to as “non-answer” replies,
that is, responses that fail to provide specific, valuable, or clear information. For instance, a
firm may respond to questions regarding its investment plans using meaningless phrases like
“Our company will conduct various management actions based on actual needs and strategic
planning.” Insomecases,firms’responsesmaybeastrivialas“Thankyouverymuchforyour
attentiontoourcompany.”
Giventhattheseplatformsareintendedtoenhancecorporatetransparency,onemayques-
tion why firms resort to non-answer replies when responding to investors. Our results prove
thatnon-answerrepliesreflectfirms’motivestowithholdnegativenews. Firstly,weshowthat
2
Electronic copy available at: https://ssrn.com/abstract=4167782

firms that provide more non-answer replies in a given quarter are more likely to experience
earningsloss. Secondly,non-answerratesarepositivelylinkedwiththeprobabilityofbreaking
stringsofconsecutiveearningsincreases. Thirdly,firmswithhighernon-answerratesareprone
to missing analysts’ forecasts in earning per share (EPS) by a larger margin. Therefore, firms
are strategically replying to investors’ questions with non-answers and temporarily hold bad
newsifinsidersknowthattheirfutureearninginformationispoorandunattractivetoinvestors.
Evidencefrommarketreactionsandaccountingbehaviorsfurthersupportsthehypothesis
of bad news hoarding. First, we document that a higher non-answer rate predicts higher future
stock price crash risk. One widely accepted theory hypothesizes that stock price crash risk
arises from the hidden bad information of companies (Jin and Myers, 2006). Managers cover
upbadnewsbydeliberatelyillustratingfinancialreportsopaqueandtriggercrashrisk(Hutton
et al., 2009; Kim and Zhang, 2014). The predictive power of non-answers to future crash risk
convinces the idea of negative information in non-answers. Second, the cross-sectional test
alsotells thatthe predictabilityof non-answers onnegative earningsnews is morepronounced
in firms with lower earning management, supporting the idea that non-answers reveal earning
information. Oncefirmsmanipulatetheirearninginformation,thepredictivepowerofthenon-
answer rate on future earning news declines. Our results consistently suggest that non-answer
repliesrepresentawayforfirmstoconcealnegativeinformationwhilerespondingtoinvestors
undertheregulatorypressureassociatedwithinteractiveplatforms.
Wepresentaseriesoffindingstoaddresspotentialalternativeexplanationstoourresults.
Firstly, we investigate the possibility of reverse causality. That is, we examine whether firms
usemorenon-answerresponsesattimetfollowingtheoccurrenceofbadnewsattimet−1. If
thiswerethecase,wewouldexpectanincreaseinnon-answerratesfollowingnegativeevents.
However,ourempiricalanalysisdoesnotsupportthisidea,therebyrulingoutreversecausality
as an alternative explanation. Secondly, we examine whether the use of non-answer responses
by corporate board secretaries is driven by a desire to save disclosure costs. However, in our
dataset, the average number of questions per month per firm is only 20, suggesting that cost-
savingconsiderationsareunlikelytocontributetoourbaselineresults. Costsavinghypothesis
predictsthatthepredictivepowerofnon-answersshouldbelowerinthegroupwithmoreques-
tions, as there is no information content in non-answers even when firms are questioned on
operation activities. The sub-sample results based on the number of questions contradict the
results. Thirdly, we consider the possibility that firms use non-answer responses due to uncer-
3
Electronic copy available at: https://ssrn.com/abstract=4167782

tainty surrounding their business operations. To address this, we decompose the non-answers
and find that the uncertainty type accounts for only a small proportion (10-20%) of the total
non-answers,comparedtoothertypeswherefirmsclaimthattheyalreadydisclosetheinforma-
tion(40-45%)orwherefirmsclaimthattheycannotproviderelevantinformationtoinvestors
(15-20%). This suggests that uncertainty is not the primary concern underlying non-answer
responses. Tofurtherruleouttheuncertaintyexplanation,wecontrolforfuturereturn-on-asset
(Roa) and EPS volatilities over the subsequent four quarters. Our results remain robust even
afteraccountingforthispotentialconfoundingfactor,strengtheningourfindingsthatfirmsuse
non-answerresponsestohoardbadnews.
We also conducted further analyses to corroborate our key findings. Specifically, we de-
compose non-answers by reply types to explore whether different non-answer types have dis-
tinct impacts on future earning news. Our results show that when companies claim to lack
relevant information, we do not observe any significant association between non-answer rates
and future earning news. However, when firms assert that information has been disclosed or
cannot be disclosed, we find a high likelihood of earning growth breaks and poor realization
ofexpectedEPS.Thissuggeststhattheprovisionofnon-answersisatacticemployedbyfirms
to maintain information opacity and divert investors’ attention from sensitive topics. Further-
more, we classify non-answer responses into seven groups based on the question types: oper-
ation, financing & investment, stock market, compliance, governance, disclosure, and others.
Surprisingly, non-answers are more informative than expected and not limited to certain types
ofquestions. Evenwhennon-answersarenotspecifictoquestionsofcorporateoperations,we
find that the decomposed non-answers by question types still possess the predictability of bad
news.
Regulatingnon-answersisnecessaryanduseful. Ourfindingshighlightseveraldetrimen-
tal effects of non-answer replies on the financial market. Consistent with the notion that non-
answershindertheincorporationofinformationintostockprices,wefindthatnon-answerrates
are negatively associated with stock price efficiency. After that, we show the effectiveness of
regulations. On May 24, 2019, the SZSE issued an inquiry letter to the DBN GROUP (stock
code: 002385)fornotansweringquestionsonplatforms. Weexploittheeventasashocktothe
degree of regulatory enforcement. Empirical results tell that the non-answer rate in the post-
policy period is lower. When firms still maintain a high non-answer rate, the predictive power
to bad earning news is stronger. The financial market can also fix the problem of disclosure
4
Electronic copy available at: https://ssrn.com/abstract=4167782

efficiency. We find that analysts can uncover the bad news behind non-answers. However,
newspaperscannotalleviatethehoardingbehaviorofcompanieswithbadearningnews.
The contribution of our paper is at least three-fold. First, our paper complements exist-
ing work on corporate strategic disclosure. Prior research has shown that firms strategically
withhold negative information in the context of financial reports (e.g., Kim and Zhang, 2014;
Ertugrul et al., 2017; Kim et al., 2019), conference calls (Hollander et al., 2010; Gow et al.,
2021), and social media (Jung et al., 2018). Distinct from these studies, we provide evidence
thatfirmsexhibitstrategicdisclosurebehavioreveninanenvironmentwithnearlyzeroinforma-
tioncost,nofrequencyrestrictionandtimelimit,andhighinitiativeforinvestors. Ourfindings
should motivate regulators to shift their regulation innovation from technology of fast disclo-
sure to careful content detection. We further document that firms with high non-answer rates
subsequentlyhavenegativenews,andnon-answershavesignificantassetpricingimplications.
Second, we add to the emerging literature on disclosure timing. If investors are unaware
ofwhetherorwhenthefirmisinformed,firmswilltimethemarketandreleasebadnewsuntil
the market news is bad (Acharya et al., 2011). Existing literature has found short-term timing
in information disclosure, such as intraday information timing that firms release good news
whenthesecuritymarketisopenandissuebadnewswhenthesecuritymarketisclosed(Patell
and Wolfson, 1982). We add to evidence that firms also time the disclosure for a quarter. The
predictabilityofnon-answersonearningnewsinthenextquartersupportsthelong-termtiming.
Gow et al. (2021) propose a limited measure for non-answers in conference calls. We hugely
expandthecategorybeyondtheir“reject”and“unable”andrevealthemajornon-answertypes
of“report”ininteractiveplatforms,whichhelpstoidentifymoreunderlyingtimingbehaviors.
Inparticular,werevealandconfirmtheinformationnatureofsuchstrategicdisclosure.
Last,weaddtotheemergingliteratureontheeffectivenessofregulationtechnology. New
technologies are revolutionizing how financial markets operate, and market participants are
regulated. Although undoubtedly important, the consequences of RegTech are currently un-
derexplored. A few recent studies focus on a RegTech event in the U.S.—adopting the SEC’s
EDGAR system in the 1990s. It has been documented that this technological innovation fa-
cilitates information production (Gao and Huang, 2020), lowers information acquisition cost
(Blankespooretal.,2020),reducesfirms’costofequity(Laietal.,2020),andaffectscorporate
investment policies (Goldstein et al., 2020). However, as our findings suggest, the adoption of
newtechnologydoesnotnecessarilyfulfillthepurposeofimprovinginformationtransparency
5
Electronic copy available at: https://ssrn.com/abstract=4167782

and protecting investors since firms could strategically respond to the changes. Our results in-
dicatethatfirmstendtotakestrategicactionsinresponsetoregulatorychangesassociatedwith
new technologies, and such behavior could hamper the effectiveness of regulation technology.
Our results imply that policymakers must consider firms’ potential reactions to stringent re-
quirementswhendesigningregulationstobetterexploitthetechnology.
2 Background and Hypothesis
2.1 Institutional Background
Following the requirement of the China Securities Regulatory Commission (CSRC), the
twostockexchangesinmainlandChina,ShenzhenStockExchange(SZSE)andShanghaiStock
Exchange (SSE), launched Internet-based interactive investor relations services in 2010 and
2013, respectively.2 Investors can access two real-time platforms to ask questions about listed
firmsanytime,allowinginvestorstoinquireaboutdailyoperations,financialperformance,and
otherissues. Questionsarealsoinstantlypostedonthewebsite. Withonlyamobilephoneand
Internetconnection,investorscangainaccesstovaluableinformationatalowcost. Bothplat-
formsaimtofacilitatedisclosurecommunicationandreducetheinformationgapbetweenlisted
companies and investors. Compared to firms’ periodic reports, the interactive platforms pro-
vide more timely, frequent, and cost-effective information disclosure, making them a valuable
supplementtothestatutoryinformationdisclosureoflistedfirms.
In principle, listed companies are required to answer these questions to the best of their
ability within two business days. The stock exchanges will officially warn firms that refuse to
answer or ignore the questions. As an example, on May 24, 2019, DBN GROUP (Stock code:
002385)receivedaconcernletterfromtheManagementDepartmentoftheSmallandMedium
Enterprises (SME) Board of the SZSE for failing to answer a large number of investors’ ques-
tions on the Easy IR platform. Companies are not allowed to provide misleading answers or
informationthatconflictswithotherdisclosures. Theonlineplatformwillbecloselymonitored
whenstockpricesfluctuateabnormally.
Information on the platforms is gaining increasing weight in retail investors’ information
profiles. The platforms provide investors with an efficient way to communicate with firms.
Unlike communications on Twitter or other social media, regulators officially supervise inter-
2The“EasyIR”platform(http://irm.cninfo.com.cn)wasintroducedbySZSEonJanuary1,2010,and
the “E-interaction” platform (http://sns.sseinfo.com) was established by SSE on July 5, 2013. Figure B1
illustratesscreenshotsofthetwoonlineplatforms.
6
Electronic copy available at: https://ssrn.com/abstract=4167782

actions between companies and investors on the two platforms. These interactions are usually
widelydisseminated. Iffirmsreplytothesequestions,manystocktradingapplicationscontinu-
ouslyupdaterepliesfromtheplatformsinordertoprovideinvestorswithreal-timeinformation.
Then investors have quick visibility of these replies in real-time. Financial media also repost
thequestionsandanswers. Therefore,informationrevealedontheplatformshasattractedmuch
attentionfrominvestors. Barthetal.(2022)alsodocumentthestockreturnandvolatilitychange
afternon-answers.
2.2 Hypothesis Development
Webeginouranalysisbyexploringwhyfirmsprovidenon-answerresponsestoinvestors’
questions on the platforms. Replies on interactive platforms are public disclosure in nature,
and existing literature on corporate disclosure suggests that firms are motivated to withhold
unfavorable information when making public disclosure (e.g., Bertomeu et al., 2020) or delay
the release of bad news (Kothari et al., 2009). Once bad news becomes public, negative price
reactions to new information tend to drift (Frank and Sanati, 2018). In order to hide adverse
information,firmsmaystrategicallywriteopaqueandcomplexfinancialreports(e.g.,Kimand
Zhang, 2014; Ertugrul et al., 2017; Kim et al., 2019), selectively disseminate financial infor-
mation on social media (Jung et al., 2018), or refuse to answer financial analysts’ questions
eitherexplicitly orimplicitly inconference calls(Hollanderet al.,2010;Gowet al.,2021). As
withotherpublicdisclosures,firmsareincentivizedtowithholdnegativeinformationwhenre-
sponding to investors’ questions on the platforms, especially for the earning news viewed as
fundamental to corporate valuation. Under regulatory pressure to communicate with investors
andavoidignoringinvestors’questions,firmsthenproviderepliescontainingnoclear,specific,
orusefulinformationasawaytohideunfavorablenews. Hence,ourfirsthypothesisis:
H1: Non-answersareassociatedwithbadnewsinthefuture.
Prior studies have established the relation between bad news hoarding and firms’ stock
pricecrashrisk(e.g.,JinandMyers,2006). Hoardingofnegativeinformationleadstoanaccu-
mulation of adverse news. When bad news is released, the accumulated risks are realized, and
the stock price crashes (e.g., Hutton et al., 2009; Kim and Zhang, 2014). Moreover, due to the
hugedivergenceofinvestoropinions,subtlenegativeinformationcouldbeamplified,creating
a higher risk of stock price crash (Hong and Stein, 2003). Therefore, we propose the second
hypothesistosupportthehypothesisofbadnewshoarding:
7
Electronic copy available at: https://ssrn.com/abstract=4167782

H2: Non-answersareassociatedwithalargestockpricecrashrisk.
3 Data and Measures
3.1 Data and Sample
The data on questions and answers on the online platforms come from the Chinese Re-
searchDataServicesPlatform(CNRDS).Ourinitialsampleincludes3,697,020pairsofquestion-
answerobservationsfrom2010to2020. ThestatisticsinTable1showthatinvestorshavebeen
active on the two platforms for many years. For example, on an average day in 2020, users
askedaround1,376questionsaboutmorethan759listedfirms.
[InsertTable1here]
We obtain firms’ data on financial information and stock trading from the China Stock
Market and Accounting Research Database (CSMAR). The sample only includes firms in the
Chinese A-share markets. We also exclude companies that receive no questions in a given
year-quarter. Ourfinalsamplecontains96,922firm-year-quarterobservations.
3.2 Detecting Non-Answers
Weapplyanaturallanguageprocessingapproachtodetectnon-answersinresponsesposted
by firms. First, we vectorize the text. The details are as follows. After removing the punctua-
tion,wesplitthetextualcontentofquestionsandanswerswithJieba,themostpopularpackage
of word segmentation for Chinese text. We then exclude stop words and obtain the word list
of each question or answer.3. Next, we transform the word lists into bag-of-word encoding
that measures the frequency of each word in the list. For example, the sentence “I love ap-
ple. He hates apple” is transferred into {“I”: 1, “love”: 1, “He”: 1, “hates”: 1, “apple”: 2}.
One drawback of one-hot encoding is that it treats all words equally and ignores the impor-
tance of essential words. To take into account the importance of each word, we adopt the term
frequency-inverse document frequency (TF-IDF) method. For each word i in document j, the
TF-IDFvalueiscalculatedas:
TF-IDF = TF ×IDF
i,j i,j i
3Stopwordsdeliverafewcoremeaningsoftexts,suchas“hello”,“can”and“will”. Theremovalofstopwords
helpstoreducenoiseinthetext. ThestopwordsusedinouranalysiscomefromBaidu, atechnologyfirmthat
operatesthelargestChinesesearchengineinChina.
8
Electronic copy available at: https://ssrn.com/abstract=4167782

where TF = Frequencyofwordiindocumentj and IDF = log Totalnumberofdocuments .
i,j Totalnumberofwordsindocumentj i Totalnumberofdocumentscontainingwordi+1
ThewordfrequencyisadjustedbyTF-IDFweights.
The second step of our supervised algorithm is to label data. We randomly select 3,000
observations from the population. After that, we manually classify the selected pairs as non-
answers and other answers, where non-answers refer to responses that provide no clear, spe-
cific, or valuable information to investors. 80% of the labeled data is used as the training set
(in-sampleset),andtheremainingisusedasthetestset(out-of-sampleset).
Thethirdstepistotrainandselectthemodelfortextclassification. Weexperimentedwith
variousmainstreammachinelearningalgorithms,suchastheBayesianmodel,thedecisiontree
model,andthesupportvectormachine(SVM).Answersinthetrainingsetareusedasinputsfor
themodeltraining. Weobtainthepredictedclassificationforthesampleinthetestsetbasedon
the trained model. The prediction is then compared with the manually-assigned label to deter-
minethepredictionperformancethatismeasuredbyaccuracyandprecision. Theaccuracy(pre-
cision)istheportionofcorrectlyidentifiednon-answersamongallanswers(allidentifiednon-
answers). Amongallthealgorithms,SVMhasthebestpredictionperformance. Thein-sample
andout-of-sampleaccuracy(precision)oftheSVMis94.18%(94.69%)and80.66%(68.29%),
respectively. 4 Thisperformanceiscomparabletoorevenbetterthanthoseinexistingstudies.5
Finally, we apply the trained model to our full sample and identify the non-answers. We
adjustthosepredictedclassificationresultscontainingwordslike“建议”(suggestion)inques-
tionasinformativeratherthannon-answers. Table2showsthatcompanies,onaverage,provide
non-answerresponsesto16%ofinvestors’questions. Figure1depictstheannualaveragenum-
berofquestionsraised,theratioofquestionsthatarerepliedtowithnon-answers,andtheratio
of questions that receive no replies for firms in our sample from 2010 to 2020. While the no-
reply rate fluctuates across time, it is clear that the non-answer rate has experienced a sharp
increaseduringthesampleperiod.
[InsertTable2here]
[InsertFigure1here]
4We additionally run 10-folder tests for the performance of our SVM algorithm. Specifically, the labeled
sampleisrandomlysplitintotenequal-sizesubsamples. Eachsubsampleisusedasthetestset,andtheothersare
usedasthetrainingset. Theaverageofthetenout-of-sampleaccuracy(precision)ratesis82.10%(75.48%).
5Forexample,whendetectingwordpatterns,Gowetal.(2021)adoptanalgorithmwithanin-sampleaccuracy
(precision) of 90.90% (68.13%) and out-of-sample accuracy (precision) of 89.20% (58.95%). The precision
measureisbetterthantheaccuracyincapturingthealgorithmperformance. Becausenon-answersaregenerally
asmallpartoftotalanswers,theaccuracycouldbeveryhighbypredictingallrepliesasnormalandnoreplyas
anon-answer. However,suchanalgorithmperformstheoreticallypoorlysinceitidentifiesnonon-answer.
9
Electronic copy available at: https://ssrn.com/abstract=4167782

3.3 Non-Answer Classifications
Non-answersconveynospecificinformationtoinvestors. However,theremaybevarious
ways in which firms communicate non-answer responses. To better understand the patterns in
non-answers, we follow and extend the method of Gow et al. (2021) to classify non-answer
replies into different categories. Specifically, we randomly select 3,000 non-answer responses
andmanuallycategorizethembasedonkeytextualpatterns. Thenon-answersareclassifiedinto
five groups and nine categories. The key patterns for each category are presented in Appendix
TableB1. Thesetextualpatternsarethenemployedtoclassifynon-answersinourfullsample.
Thefirstgroup ofnon-answers isNotAvailable,inwhich companiesprovide non-answer
responses by claiming that the requested information is “Unknown”. One example in this cat-
egoryis“Asofnow,weareunabletoobtainrelevantinformation.”
The second group of non-answers is Not Sure, which includes two categories: “Ambigu-
ous”and“Uncertain”. Whileanswersinthe“Ambiguous”categoryarevagueintone,responses
in the “Uncertain” category discuss the uncertainty regarding businesses, events, and so on.
“Our company will conduct various management actions based on actual needs and strategic
planning”and“Weareintheprocessofrestructuring,andtherelatedmattersarestilluncertain”
areexamplesofthetwocategories,respectively.
Thethirdgroupofnon-answersisCannotDisclose. Itconsistsofthreecategories: “Refuse”,
“Secret”, and “Irrelevant”. Answers in the “Refuse” category contain a direct refusal to pro-
vide detailed information. A typical example of this category is “It is inconvenient to disclose
the relevant information. We apologize for that”. The “Secret” category refers to answers in
which the firm expresses concerns about the confidentiality of business secrets. For example,
theymayreplywith“Weareunabletoansweryourquestionbecauseitinvolvessensitivebusi-
nessinformationofourcompany”. Companiesmayalsomakeanoff-topicresponse,andthese
answers are regarded as “Irrelevant”. One example of irrelevant answers is “Thank you very
muchforyourattentiontoourcompany”regardlessofquestions.
Anothergroupofnon-answersisAlreadyDisclosed,whichcontainsthecategoriesof“Re-
peat” and “Report”. In the “Repeat” category, companies simply refer investors to replies to
others’ inquiries. For example, firms may respond using “Please see the answers to similar
questions.” In addition, some firms ask investors to obtain the information they are looking
forinfinancialreportsandotherpublicannouncements. Thiscategoryofnon-answers,labeled
as “Report”, may be illustrated by “Please refer to the company announcement for relevant
10
Electronic copy available at: https://ssrn.com/abstract=4167782

information.”
Other non-answers are classified as Other. The percentage of non-answer responses in
each of the nine categories from 2010 to 2020 is displayed in Figure B1. It demonstrates that
the majority of non-answers are in the category of “Report”, followed by “Refuse”. The non-
answersintheonlineinteractiveplatformsaredifferentfromwhatpreviouslygotfromconfer-
encecalls(Gowetal.,2021).
3.4 Empirical Setting
Weconjecturethatmanagerspostnon-answersoninteractiveonlineplatformsduetobad-
news-hoarding motives. To test this hypothesis, we examine the relationship between non-
answer rates and negative corporate news. We consider three proxies for negative news. First,
we define an indicator for earnings loss. Loss is a dummy variable that equals one if a firm
hasnegativeearningsinagivenquarterandzerootherwise. Second,wefollowKeandPetroni
(2004) and construct the earnings string break. Break equals one if a firm’s earnings decrease
after growing in two consecutive quarters and zero otherwise. Third, we measure bad news
based on the expectations of financial analysts. NegEps is the negative difference between the
actualearningpershare(EPS)andanalysts’medianforecastofEPS.Weestimatethefollowing
modeltoinvestigatetherelationbetweennon-answerratesandsubsequentbadnews:
BadNews = α+βNon–Answer +γX +η +δ +ε (1)
i,t+1 i,t i,t i t i,t+1
where BadNews is one of the proxies for negative information of firm i in year-quarter
i,t+1
t+1, i.e., Loss, Break, and NegEps; Non–Answer is the non-answer rate of firm i in year-
i,t
quarter t; X represents a vector of control variables; η and δ denote firm and year-quarter
i,t i t
fixedeffects,respectively.
Thecontrolvariablesincludeasetoffirmcharacteristics. Firmsize(Size)isthelogarithm
of total assets. Firm age (Age) is the logarithm of one plus the number of quarters since the
firmbecamepublic. Bookleverage(Leverage)iscalculatedastotalliabilitiesovertotalassets.
Returnonassets(Roa)iscomputedasnetprofitsovertotalassets. Market-to-bookratio(Mtb)
istheratioofthemarketvalueofassetstothebookvalueofassets. StateHold andInstHold are
the percentages of shares owned by the state and institutional investors, respectively. Analyst
coverage(Analyst)isthelogarithmofoneplusthenumberofanalystscoveringafirm.
Wealsocontrolforseveralcharacteristicsofquestionsandanswers. Theyincludetimeto
11
Electronic copy available at: https://ssrn.com/abstract=4167782

reply (ReplyTime), question amount (Question), user amount (User), question tone (Tone-Q),
answer tone (Tone-A), and no-reply rate (No-Reply). Specifically, ReplyTime refers to the av-
erage number of days it takes for a firm to respond to investors’ questions in a given quarter;
Question is the logarithm of one plus the number of questions asked about a given firm in a
quarter; User is defined as the logarithm of one plus the number of question-raising investors
inagivenquarterforeachfirm;Tone-QandTone-Aarethetonesentimentofquestionsandan-
swers, respectively;6 No-Reply is the fraction of questions that are not answered for each firm
in a given quarter. Summary statistics of control variables and correlation matrix are provided
inTables2andA2,respectively.
4 Determinants of Non-Answers
We first show preliminary results on the determinants of non-answers in Table 3. Panel
A includes only characteristics on Q&A. Panel B considers only firm characteristics. Panel C
combines those variables. Our study suggests that non-answers are a critical area that requires
detailed research, as the no-reply rate is negatively associated with the non-answer rate. This
negative association implies that the motivation or information content between no-reply and
non-answerisdifferent.
The determinant pattern of non-answers reveals the role of bad news. Firms with higher
Roa also lower non-answers. The tone of both questions and replies also negatively correlates
with non-answers, indicating that the board secretaries who type down non-answers perceive
them as unfavorable news for investors. Moreover, highly leveraged firms tend to have higher
non-answerratesduetothehigherfinancialriskstheyface.
However, non-answers do not seem to be the driving factor of disclosure costs. Although
longer days to reply are related to a higher non-answer rate, the economic magnitude seems
small. An interesting finding is that more questions lead to fewer non-answers. Therefore,
firmsthatprovidenon-answerstoinvestorsdonottakesavingcostsintoaccount.
Thedeterminationofnon-answersemphasizestheroleofanalystsinreducingnon-answers.
Analystshaveamonitoringrole,andtheycanrevealtheinformationhiddenbyfirms. Analysts
will dig out the bad news even if firms reply more with non-answers. Then firms with higher
analystcoveragewillnotprovidethoselessinformativeanswerstoinvestorsduetothepressure
fromtransparency.
6Thetonesentimentforeachquestionoransweriscalculatedas: Tone = #ofPositiveWords−#ofNegativeWords. A
#ofTotalWords
largervaluesuggestsamorepositivetone.
12
Electronic copy available at: https://ssrn.com/abstract=4167782

[InsertTable3here]
| 5   | Non-Answers |         | and  | Bad | News | Hoarding |     |     |     |     |
| --- | ----------- | ------- | ---- | --- | ---- | -------- | --- | --- | --- | --- |
| 5.1 | Bad         | Earning | News |     |      |          |     |     |     |     |
Table4presentstherelationbetweennon-answerratesandmeasuresofbadnews. InCol-
umn (1), the estimated coefficient on Non-Answer is 0.014, which is significant at the 10%
level (t = 1.91). The result indicates that if a firm replies to investors’ questions with more
non-answers in a given quarter, the firm is more likely to experience an earnings loss (about
10% compared with the mean of Loss). The coefficient on Non-Answer in Column (2) is also
significantlypositive,suggestingthathighernon-answerratesareassociatedwithahigherlike-
lihood of breaks in earnings strings. Column (3) shows that the non-answer rate is positively
related to the negative difference between a firm’s actual EPS and analysts’ consensus EPS.
In other words, firms with high non-answer rates tend to underperform compared to analysts’
expectations. Overall, our results are consistent with the idea that firms provide non-answer
repliestohideunfavorableinformation.
[InsertTable4here]
| 5.2 | Stock | Price | Crash | Risk |     |     |     |     |     |     |
| --- | ----- | ----- | ----- | ---- | --- | --- | --- | --- | --- | --- |
Theimpactofbadnewsgoesbeyondbeingjustanumberonpaper;italsohasasignificant
effectonthe market,particularlyontheriskofastockpricecrash. Thisriskisoftenattributed
to the practice of bad news hoarding, where companies intentionally withhold negative infor-
mation from investors. We construct three measures for stock price crash risk following prior
studies (e.g., Kim et al., 2011; Piotroski et al., 2015; Chang et al., 2017). The first measure is
the negative skewness of firm-specific weekly returns over the fiscal-year-quarter period. We
firstestimatethefollowingregressiontoobtaintheweeklymarket-adjustedreturn:
|     | R   | = α | +β R      | +β  | R       | +β R | +β R        | +β R    | +ε  | (2) |
| --- | --- | --- | --------- | --- | ------- | ---- | ----------- | ------- | --- | --- |
|     | i,w | i   | 1,i m,w−2 |     | 2 m,w−1 | 3    | m,w 4 m,w+1 | 5 m,w+1 | i,w |     |
whereR istheweeklyreturnoffirmiinweekw,andR istheweeklyreturnoftheChinese
|     | i,w |     |     |     |     |     | m,w |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
A-sharemarketinweekw. Weobtaintheresidualtermε andcalculatefirm-specificweekly
i,w
| returnsr |     | as: |     |     |     |     |     |     |     |     |
| -------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
i,w
|     |     |     |     |     | r   | = ln(1+ε | )   |     |     | (3) |
| --- | --- | --- | --- | --- | --- | -------- | --- | --- | --- | --- |
|     |     |     |     |     | i,w |          | i,w |     |     |     |
13
Electronic copy available at: https://ssrn.com/abstract=4167782

Then,wecalculatethenegativeskewnessforfirmiinquartertasfollows:
∑
n(n−1) 3
|        |            | 2   | r3   |     |
| ------ | ---------- | --- | ---- | --- |
|        | −          |     | i,w  |     |
| Ncskew | =          |     | (∑ ) | (4) |
|        | i,t        |     | 3    |     |
|        | (n−1)(n−2) |     | r2 2 |     |
i,w
where n is the number of weekly observations in quarter t. A larger value of Ncskew indicates
ahigherstockpricecrashrisk.
The second measure is the down-to-up volatility (Kim et al., 2011), which refers to the
logarithm of standard deviation in down weeks to that in up weeks. The down-to-up volatility
offirmiinquartertiscalculatedasfollows:
∑
−1)
|       | (n     |       | r2  |     |
| ----- | ------ | ----- | --- | --- |
|       | Up     | D∑OWN | i,w |     |
| Duvol | = ln   |       |     | (5) |
|       | i,t (n | −1)   | r2  |     |
Down
|     |     |     | UP i,w |     |
| --- | --- | --- | ------ | --- |
where n is the number of up weeks of firm i’s firm-specific returns in quarter t. A higher
Up
valueofDuvol meansahigherstockpricecrashrisk.
The third measure we use is the crash frequency (Fraction). Following Piotroski et al.
(2015), the crash frequency is defined as the percentage of calendar weeks during which a
firm’sfirm-specificweeklyreturnislowerthanitsmeanvalueminus1.96standarddeviations,
orthefirm’sstockpricedeclinesbymorethan20%.
Followingpriorstudies(e.g.,Kimetal.,2011;Ertugruletal.,2017),weincludetheaverage
firm-specific weekly returns over a quarter (Ret) and the standard deviation of firm-specific
weekly returns over a quarter (Sigma) as additional control variables in the regressions. Table
5 reports the results from regressions of stock price crash risk on the non-answer rate. The
estimated coefficient on non-answer in Column (1) is positive and significant, suggesting that
a large portion of non-answer is related to great stock price crash risk denoted by Ncskew in
thefuture. WhenapplyingDuvol andFractionasthecrashriskmeasures,coefficientsonnon-
answer in Columns (2) and (3) are both positive and significant. These results reveal that the
non-answerrateispositivelyassociatedwithstockpricecrashrisk.
[InsertTable5here]
5.3 Earning Management
Weaimtoprovidefurtherevidenceontheinformationcontentofnon-answersbyconduct-
ing a cross-sectional test to examine whether the association between non-answers and future
14
Electronic copy available at: https://ssrn.com/abstract=4167782

bad earnings news varies with earning-related activities. Specifically, we focus on the earn-
ing management behavior of firms and explore whether any manipulation in accrual earnings
will reduce the predictability of non-answers. We measure earning management based on per-
formance matched Jones model (Kothari et al., 2005), denoted as EM. If the predictive power
of non-answers on bad earning news varies with earning management, then the information
contentisinherentlyrelatedtoearnings.
Table6presentstheresultsofouranalysisoftheroleofearningmanagement. Ourfindings
showthattheinteractiontermofnon-answerrateandEM inColumns(1)and(3)arenegatively
significant, indicating that the predictive power of non-answer will be offset by manipulation
ofaccrualearnings. Theimpactofearningmanagementismorepronouncedonsalientearning
news,suchasearninglossorunderperformedEPScomparedtoanalystexpectations. However,
there is no significant interaction between non-answers and earning management in COlumn
(2). Firms managing their earning information seem to ignore the earning break, as that news
ishardtonoticetoinvestors.
[InsertTable6here]
5.4 Robustness Checks
5.4.1 PlaceboTests
Wearguethatnon-answersrepresentastrategyforfirmstohideadverseinformation,and
such bad-news-hoarding behavior exerts detrimental impacts on various market outcomes. If
the effects are truly due to non-answers, we expect the results documented above to disappear
amongrandomly-assignedquestion-answerpairs. Therefore,weconductplaceboteststoverify
thisconjectureinthissubsection. Wegeneratefictitiousnon-answerratesusingtwoapproaches.
First, we consider a placebo test with question-and-answer-level randomizations. Specifically,
answer dates are randomized among questions to generate the fictitious non-answer rate with
a given quarter. In addition to Q&A level randomizations, the second test is cross-sectional
randomization in the firm panel, where non-answer rates for different firms are randomized
withinagivenperiod.
For each procedure described above, we generate five hundred randomized samples. We
then reestimate our main results with non-answer rates from these randomized samples. Ap-
pendix Table C1 summarizes the coefficient estimates on fictive non-answer rate from regres-
sionsofeachoutcomevariable. Themeanvaluesofestimatedcoefficientsareallclosetozero.
15
Electronic copy available at: https://ssrn.com/abstract=4167782

Thet-testforthemeanshowsthattheaveragecoefficientestimatesarenotstatisticallydifferent
fromzero. Theevidencesuggeststhatourmainfindingsareunlikelytobedrivenbychance.
5.4.2 HeckmanSelectionModel
Our baseline results are based on the sample that excludes firms receiving no questions
from investors in a given quarter. The sample selection criterion may introduce bias if firms
receiving questions are systematically different from firms with no questions raised. We esti-
mate the Heckman two-step model with the full sample to correct the potential selection bias.
Inthe first-stageregression, we runa probit regression. The dependentvariable isan indicator
thatequalsoneifafirmisaskedanyquestionbyinvestorsandanswersatleastonequestionin
a given quarter and zero otherwise. We obtain the inverse Mills ratio (IMR) and control it in
second-stageregressions.
Appendix Table C2 reports the regression results of the Heckman selection model. The
first-stageregressionresultisshowninthefirstcolumn,andthesecond-stageregressionresults
are presented in Columns (2) through (7). Consistent with our baseline findings, the second-
stageregressionsrevealthathighnon-answerratestendtobefollowedbybadnewsandhigher
stock price crash risk. The evidence suggests that our main conclusions do not suffer from a
severeselectionbiasproblem.
5.4.3 AlternativeSpecifications
In this section, we apply alternative specifications to test the robustness of our primary
result. Specifically, we use alternative fixed effects, consider an alternative proxy for the non-
answeringbehavior,andincorporateadditionalcontrolvariables.
First,wereplacetheyear-quarterfixedeffectsinourbaselinespecificationwithindustry-
year-quarterfixedeffectstoaccountforimpactsofunobservabletime-varyingindustry-specific
characteristics. The results are reported in Appendix Table C3. All coefficients on the non-
answer rate are similar to those in our baseline results. The evidence suggests that our main
findingsarenotdrivenbytime-varyingindustry-levelfactors.
Second,weconsideranalternativemeasureofthenon-answerrate. TheSZSE(alsoSSE)
annually evaluates the annual information disclosure work of listed companies from multiple
angles. The final result is issued and marked as “Excellent” (A), “Good” (B), “Qualified” (C),
or “Unqualified” (D) from 2003 (2016) to 2019. The exchanges judge from careful consider-
ation, such as the timeliness and clearness of disclosure, protection of the rights and interests
16
Electronic copy available at: https://ssrn.com/abstract=4167782

oflisted company investors, corporate governance, rewards and punishments, and cooperation
with securities regulatory agencies. The rank incorporates many aspects of firms’ disclosure
quality. The timeliness and clearness of firms’ answers posted on the two platforms are con-
sidered in the rank. We expect that this rank is positively correlated with our measure of the
non-answer rate. We collect the rank data and transfer them into 4, 3, 2, and 1, respectively. A
highrank,labeledasNon-Answer2,indicatesabetterinformationdisclosureenvironment. The
resultsinAppendixTableC3showthatourmainfindingsholdwiththealternativemeasureof
non-answerrates.
Finally,wecontrolforadditionalfirm-levelcharacteristicsinAppendixTableC3. Several
variables are included to account for the effect of corporate governance. Specifically, we add
ManagerHold, which is the ratio of shares held by directors, supervisors, and senior manage-
ment. Wealsointroduceanindicator(Dual)forwhethertheCEOisthechairmanoftheboard
tocontroltheCEO’spower(AlMamunetal.,2020). Wefurtheraddthenumberofindependent
directors(IndepManager)andtheratioofthetopthreeexecutives’salariestothemanagement
team’s total salary (ManagerSalary). The results show that the estimated coefficients on the
non-answer rate are statistically significant with the same sign as in our main results. There-
fore, we conclude that our baseline findings are robust to the inclusion of additional control
variables.
6 Competing Explanations
6.1 Reverse Causality
Given the unique setting where investors start the conversation, endogeneity becomes a
possible concern. For example, investors may be more likely to ask firms with bad earning
news. Stocks with no news stories tend to reverse their prices in the subsequent month (Chan,
2003). So it is possible that after a release of bad news, firms will choose to be silent and hold
back any further disclosure. We will discuss that issue by answering a simple question and
conclude that such a scenario will not likely drive our main results. If bad news happened at
timet−1,dofirmsusemorenon-answerresponsesattimet? Ifanendogeneityproblemexists,
weexpectanincreaseafterbadnewsaboutafirm.
Table 4 presents the simple regression. The coefficients of Loss and NegEps are both
insignificant, highlighting that bad news from the previous quarter does not increase the non-
answerrateofthenextquarter. Break inColumn(2)hasanegativeandsignificantcoefficient.
17
Electronic copy available at: https://ssrn.com/abstract=4167782

Non-answers decrease if the earning news of a firm is reverse. If bad news is released to the
market,firmsarenotmotivatedtohideunfavorableinformation,andthus,non-answersbecome
unnecessary. Therefore,badnewsdoesnottriggerthesurgeofnon-answers.
[InsertTable7here]
6.2 Disclosure Cost Saving
With the increasing requirements of the public on corporate information disclosure, our
readersmayconcernabouttheroleofthehighcostthatfirmshavetodevotetodisclosureissues.
Secretariesoflistedfirmswouldlacksufficienttimeandenergytoreplytoeveryquestionthat
arisesfromtelephonecalls,socialmedia,newspapers,etc. Thentheincreaseinthenon-answer
ratecouldbeblamedforintolerablecostsinreplyingtothesequestions.
We address this concern by providing three reasons. First, firms are required to reply
to questions on the interactive platforms. Even if the cost is high, firms are not allowed to
avoid their input in disclosure, just like the expenditure on financial reports from accounting
institutions, which is unavoidable by law. Second, a notable factor is that the cost is actually
not suffering as expected. Only 20 questions per month for a firm on average, according to
the mean value of Question from the summary Table 2. Replying to 20 questions per month
has never become a painful task. Therefore, we think that replying with non-answers to save
disclosurecostsisnotthemainreasonfortheirsurgeinrecentyears.
Third,wealsoexaminethecost-savinghypothesis,whichpositsthatnon-answersarepro-
vided to investors to save disclosure costs. This hypothesis predicts that the predictive power
of non-answers should be lower in the group with more questions, as there is no information
contentinnon-answersevenwhenfirmsarequestionedonoperationactivities. Totestthishy-
pothesis,wedivideoursampleannuallyintotwopartsbythemedianvalueofquestionnumbers
and report the sub-sample results in Table 8. Contrary to the prediction, our empirical results
showthattheregressioncoefficientsofthenon-answerratesarehigherinthegroupwithmore
questions. Moreover, the association between non-answer rate and earning loss disappears in
the group with fewer questions. These findings contradict the cost-saving hypothesis and sug-
gestthatfirmsprovidingnon-answerstoinvestorsdonotconsidersavingcosts.
[InsertTable8here]
18
Electronic copy available at: https://ssrn.com/abstract=4167782

6.3 Business Uncertainty
Another issue is whether firms choose to provide no-answer responses because they are
unsure of the business environment, operation, or other information related to business. These
business-related uncertainties could directly affect firms’ disclosure behaviors by choosing to
besilentbutnotnecessarilytobestrategic,e.g.,badnewshoarding,asfirmsarenotsureabout
thecorrespondinginformation.
Weadmittheexistenceofsuchascenariobutarguethatbusinessuncertaintyisnotthemain
reason. Firstly, if firms are uncertain about the details investors are interested in, an honest
response would be to inform investors that they are unsure as well. In this case, we would
expect non-answers related to uncertainty to comprise the majority of responses if business
uncertainty dominates the predictive power. However, the fraction of non-answers related to
uncertaintyaccountsforonlyabout10%to20%oftotalnon-answers,whichissignificantlyless
than the major category of Report, which accounts for about 40% 7. Therefore, while business
uncertainty is a factor in non-answers, it is not the dominant motivation for providing such
responses.
Secondly,wecontrolfortheroleofbusinessuncertaintybyaddingtwovariables,Eps_SD
and Roa_SD, which measure the standard deviation of EPS and ROA values over the next
four quarters, respectively. These volatilities capture the level of business uncertainty at the
firm-level. The results, presented in Table 9, show that even after controlling for business
uncertainty, non-answers still have predictive power for future bad news. Therefore, while
business uncertainty may contribute to non-answers, bad news hoarding remains an essential
factorinexplainingtheirproductivity.
[InsertTable9here]
7 Regulating Non-Answers
We first demonstrate the necessity of regulating non-answers by presenting the negative
impactofnon-answersonpriceefficiency. Subsequently,weexaminetheefficacyofregulatory
measures and identify the market agents who can uncover the hidden information behind non-
answers.
7SeeAppendixFigureB1forthedecomposition.
19
Electronic copy available at: https://ssrn.com/abstract=4167782

| 7.1 | The Detrimental | Effect | on Market |     | Price Efficiency |     |     |
| --- | --------------- | ------ | --------- | --- | ---------------- | --- | --- |
Public disclosure and dissemination of information facilitate the incorporation of infor-
mation into stock prices. The presence of non-answers prevents investors from pricing stocks
based on value-relevant information. Increased uncertainty caused by public disclosure dam-
ages price efficiency (Amador and Weill, 2010). Hence, firms with a high non-answer rate are
likelytocreateanopaqueinformationenvironment,adverselyaffectingstockpriceefficiency.
FollowingMech(1993);HouandMoskowitz(2005);SaffiandSigurdsson(2011);Busch
and Obernberger (2017), we use three proxies of stock price informativeness to quantify the
price efficiency of each firm. We run the market model in Equation (6a) and the extended
marketmodelinEquation(6b)foreachfirmduringeachyear-quarterperiod:
|     |     | Ret = | α +β Rmkt | +ε      |     |     | (6a) |
| --- | --- | ----- | --------- | ------- | --- | --- | ---- |
|     |     | i,d   | i 0       | i,d i,d |     |     |      |
∑5
|     |     |       | Rmkt |     | Rmkt    |     |      |
| --- | --- | ----- | ---- | --- | ------- | --- | ---- |
|     |     | Ret = | α +β | +   | β i,d−k | +ε  | (6b) |
|     |     | i,d   | i 0  | i,d | k       | i,d |      |
k=1
where Ret is the stock return of firm i on day d. Rmkt is the market return on day d. Then,
i,d
i,d
weconstructthefollowingthreemeasures:
R2
|     |     |        |     | 1− Market |     |     |      |
| --- | --- | ------ | --- | --------- | --- | --- | ---- |
|     |     | Delay1 | =   |           |     |     | (7a) |
|     |     |        | i,t | R2        |     |     |      |
∑Extended
|     |     |        |     | 5     | n×|β   | |   |      |
| --- | --- | ------ | --- | ----- | ------ | --- | ---- |
|     |     |        |     | k∑=1  | k      |     |      |
|     |     | Delay2 | =   |       |        |     | (7b) |
|     |     |        | i,t | |β |+ | 5 n×|β | |   |      |
|     |     |        |     | ∑0    |        | k   |      |
k=1
|β |
|     |     |        |     | 5 n×   | k      |     |      |
| --- | --- | ------ | --- | ------ | ------ | --- | ---- |
|     |     | Delay3 | =   | k=1    | Se(β k | )   | (7c) |
|     |     |        | i,t |        | ∑      |     |      |
|     |     |        |     | |β0 |  | 5 n×|β | |   |      |
|     |     |        |     | +      | k=1    | k   |      |
|     |     |        |     | Se(β0) | Se(β ) |     |      |
k
where R2 is the R2 of Equation (6a); R2 is the R2 of Equation (6b); Se(β ) is
|     | Market |     |     | Extended |     |     | 0   |
| --- | ------ | --- | --- | -------- | --- | --- | --- |
the standard error of β . If the stock price is more efficient, the coefficient β will be larger
0 0
and incorporate more information; the lagged coefficients β will be smaller and contain less
k
information; R2 and R2 will be close to each other. Therefore, when the extended
|     | Market | Extended |     |     |     |     |     |
| --- | ------ | -------- | --- | --- | --- | --- | --- |
market model has more delayed information, Delay1 and Delay2 will be larger, and the
|     |     |     |     |     | i,t | i,t |     |
| --- | --- | --- | --- | --- | --- | --- | --- |
priceefficiencywillbelower. Delay3 isadjustedDelay2 usingstandarderrors.
|     |     |     | i,t |     |     | i,t |     |
| --- | --- | --- | --- | --- | --- | --- | --- |
Table 10 reports the relation between non-answers and firm-specific price efficiency. For
all three measures of price efficiency, the estimated coefficients on the non-answer rate are
positive and significant. The results indicate that more non-answers are related to a greater
20
Electronic copy available at: https://ssrn.com/abstract=4167782

delay of information incorporation in stock returns. In other words, stock prices become less
efficient because of non-answers. Therefore, non-answers exacerbate price efficiency because
theyhideinformationsothattheinformationcannotbequicklyreflectedinstockprices.
[InsertTable10here]
7.2 Regulatory Enforcement
In this subsection, we consider the variations in the enforcement of regulations. On May
24, 2019, the SZSE issued an inquiry letter to the DBN GROUP (stock code: 002385), stating
that “recently the SZSE has received complaints that the company has not responded to ques-
tionsfrominvestorsontheinteractiveplatformforalongtime,andhasaccumulatedmorethan
300unansweredquestions”8. Financialmediawidelycoveredthiseventsinceitwasconsidered
asignalforstricterenforcementofregulationsregardingfirms’responsesonplatforms. Weex-
ploittheeventasashocktothedegreeofregulatoryenforcement. Facingstricterregulatoryre-
quirements,publiccompaniesmaypaymoreattentiontothequalityofresponsesoninteractive
platformsandtrytoavoidnon-answerresponses. Informationreceivers’actionsandbeliefsare
insufficientlyskepticalaboutnon-disclosedinformationintheabsenceofrepeatedfeedback(Jin
etal.,2021). Asaresult,firmsstillprovidingnon-answersaftertheeventaresupposedtohave
strongerincentivestohidenegativeinformation. We,therefore,expectamorepronouncedrela-
tionshipbetweenthenon-answerrateandbad-news-hoardingmeasuresaftertheevent. Totest
our conjecture, we incorporate the interaction term between the non-answer rate and a dummy
variable,Policy,whichisequaltooneaftertheissuanceoftheinquiryletter,andzerootherwise.
Table 11 presents the results of the impact of this policy shock. We restrict the sample
period to years 2018 and 2019 to avoid incorporating unnecessary information around the an-
nouncement of the inquiry. First, we test the effectiveness and market impact of this shock.
Specifically, we examine whether non-answers change with this regulatory inquiry. Column
(1)showsanegativeandsignificantcoefficientofthepolicyvariable,suggestingthatthenon-
answerrateinthepost-policyperiodislower. Therefore,policysupervisionworksinregulating
firms’disclosurebehaviorsandpreventingnon-answersfromgrowing.
Wethenestimatethefollowingregressiontoexaminefirms’responsestotheinquiryissue:
BadNews =α+β Non-Answer +β Non-Answer ∗Policy+γX +η+δ+ε . (8)
i,t+1 1 i,t 2 i,t i,t i t i,t+1
8From2014to2018,57,59,12,39,and95ofinvestors’questionswerenotresponded,respectively,totaling
262.
21
Electronic copy available at: https://ssrn.com/abstract=4167782

The results are presented in Columns (2) to (4). The positive coefficient estimates on the
interactiontermareconsistentwithourexpectations. Specifically,firmswithahighnon-answer
ratetrytohidemoreseverebadnewswhenregulationsaremoreeffectivelyenforced.
[InsertTable11here]
7.3 Information Production against Non-Answers
Given the known negative impact of non-answers on investors and regulators alike, an
important question arises: how can we extract meaningful information from non-answers? In
exploring potential sources of such information, we focus on two possible producers: news-
papers and analysts. Newspapers play a significant role in disseminating information and can
pressure firms to maintain transparency and avoid misconduct. As such, we include a mea-
sureofnewspaperreportingcalledPlatformNews,whichisadummyvariablethatequalsoneif
anyfirm-specificnewsfromonlineinteractiveplatformsisreportedbyofficialnewspapersand
zero otherwise. Meanwhile, analysts possess the necessary expertise and resources to analyze
financial information effectively and tend to have a long-term interest in specific firms. Thus,
we also include a measure of analyst coverage, Analyst, which is the logarithm of one plus the
numberofanalystscoveringafirm.
The results of our analysis, as presented in Table12, indicate that the interaction term be-
tween non-answer rate and news reporting is not significant. This suggests that newspapers
do not necessarily reveal bad earning information hidden in non-answers. In contrast, analysts
appearmoreeffectiveinextractinginformationfromnon-answers,asindicatedbythenegative
and significant coefficient on the interaction term between non-answer rate and analyst cov-
erage. Therefore, greater analyst coverage is associated with decreased predictability of bad
earning news, suggesting that analysts play a mitigating role in the market. However, analysts
arealsoincapableofidentifyingearningnewsbreaks. Ourfindingssuggestthatregulatorscon-
cerned with the rise of non-answers should focus their attention on analysts rather than news-
papers. The former are better equipped to extract meaningful information from non-answers,
whichcanhelpreducethenegativeimpactofnon-answersonthemarket.
[InsertTable12here]
22
Electronic copy available at: https://ssrn.com/abstract=4167782

8 Further Analyses
8.1 Reply Types
Afterdetectingnon-answersinfirms’responsestoinvestors’queries,wecategorizethem
based on information and motivation. The first step involves determining whether the firms
possesstheinformationtheinvestorsseek. Thesecondstepistoidentifywhythefirmschoose
not to provide direct and precise responses. As explained in Section 13, non-answers fall into
five distinct groups based on textual patterns: No Information where firms claim that they do
nothavetherequiredinformation,Disclosedwherefirmsmayclaimthattheyhavetherequired
information but have disclosed it yet, Cannot Disclose where firms claim that they have the
requiredinformationbutcannotdisclosethat,NotSure,andOther. Thesumofthefivevariables
equalsNon-Answer.
Table 13 reports the regression results of various outcome variables on the percentage
of non-answers in different groups. The decomposition of non-answers leads to interesting
findings. When companies claim that they do not have the relevant information that investors
areinterestedin,wefindnosignificantresults. However,whenfirmsassertthattheinformation
has been disclosed or can not be disclosed, we observe a high probability of earning growth
break and poor realization of expected EPS. The provision of non-answers by firms indicates
anattempttokeepinformationopaqueandshiftinvestors’attentionawayfromsensitivetopics.
Earning loss is predicted by non-answers in which firms claim that they are not sure about the
required information. Both business uncertainty and bad news hoarding seem to contribute to
thepredictivepowerofnon-answers.
[InsertTable13here]
8.2 Question Types
Although non-answer replies have been found to predict bad earning news in the next
quarter, it should be noted that non-answers are actually conditional on the questions asked.
To investigate this further, we categorize the questions asked in the Q&A pairs and examine
which types of questions are informative in predicting bad earning news. We start by divid-
ing the questions into seven groups based on the basic activities of corporations: Financing &
Investment, Operation, Stock Market, Governance, Compliance, Disclosure, and Others. The
classificationpatternisshowninAppendixTableB2. Wefirstplotthedecompositionofques-
tiontypesthatreceivenon-answers. AppendixFigureB2presentsthepercentageofeachgroup.
23
Electronic copy available at: https://ssrn.com/abstract=4167782

The major questions that receive non-answers are about corporate operation, financing and in-
vestment,andcorporategovernance. Thissuggeststhatnon-answerstothesetypesofquestions
may reveal fundamental operation information, which could be why they can predict earning
news.
We construct seven new measures of the number of non-answers in each group scaled by
the total number of questions. Therefore, the sum of the seven components equals the non-
answer rate in the baseline setting. Table 14 shows the decomposed results. The global pre-
dictivepowerofthesevendecomposedmeasuresremains,andinterestingly,nearlyalltypesof
non-answer rates can predict future bad news. Earning loss seems to be mainly due to failure
infinanceandinvestment. Non-answerstoothertypesofquestionsremainpredictiveinnearly
all groups. Modern enterprises operate as a whole, and without the support of investment and
financing, the day-to-day operation of the enterprise would be unsustainable. Furthermore,
withoutfeedbackfromthewisdomofthecrowdfromthestockmarket,businessescanmissout
on useful information about how to operate to satisfy consumer demands. Therefore, it is not
difficulttounderstandthatthenon-answerratesinvariouscategoriescanallpredictenterprises’
earningnews. Thisempiricalevidencealsoconvincestherobustnessofthepredictabilityofthe
constructednon-answermeasure.
[InsertTable14here]
9 Conclusion
Chinesestockexchangeshaveimplementedinteractiveonlineplatformstoenhancetrans-
parency and investor protection. However, our study finds that listed companies strategically
respond to this regulatory technology innovation by providing non-answers, which are replies
that lack specific or useful information. High rates of non-answers are associated with subse-
quent negative news, such as earnings loss and underperformance relative to analysts’ expec-
tations,indicatingstrategicinformationhoarding. Wedismissalternativeexplanations,suchas
reverse causality, information cost-saving, and business uncertainty. Furthermore, the predic-
tive power of non-answers on negative earnings news is more prominent in firms with lower
earningmanagement,providingadditionalsupportthatnon-answersareinformativeofearning
information. Moreimportantly,wedocumentseveralharmfulimpactsofnon-answers,includ-
inglowfirm-specificpriceefficiencyandhighstockpricecrashrisk.
Our findings suggest that firms’ information hoarding behavior is adapting to regulatory
changes,andInternet-basedinteractiveplatformsareinsufficientinfullyachievingthegoalof
24
Electronic copy available at: https://ssrn.com/abstract=4167782

enhancing investor protection. Thus, we draw regulators’ attention to the importance of con-
sidering listed firms’ dynamic responses to regulatory changes, specifically their non-answer
responses on interactive platforms, and the implications of these responses for investors. To
betterleverageinformationtechnologies,regulatorsneedtostrengthentheenforcementofreg-
ulationsinlightoffirms’strategicresponses.
25
Electronic copy available at: https://ssrn.com/abstract=4167782

References
Acharya, V. V., DeMarzo, P., and Kremer, I. (2011). Endogenous information flows and the
clusteringofannouncements. AmericanEconomicReview,101(7):2955–2979.
Al Mamun, M., Balachandran, B., and Duong, H. N. (2020). Powerful CEOs and stock price
crashrisk. JournalofCorporateFinance,62:101582.
Amador,M.andWeill,P.-O.(2010). Learningfromprices: Publiccommunicationandwelfare.
JournalofPoliticalEconomy,118(5):866–907.
Banerjee, S. and Breon-Drish, B. (2022). Dynamics of research and strategic trading. The
ReviewofFinancialStudies,35(2):908–961.
Barth, A., Mansouri, S., and Wöbbeking, F. (2022). “Let me get back to you”—A machine
learningapproachtomeasuringNonAnswers. ManagementScience,forthcoming.
Bertomeu,J.,Ma,P.,andMarinovic,I.(2020). Howoftendomanagerswithholdinformation?
TheAccountingReview,95(4):73–102.
Blankespoor,E.,deHaan,E.,andMarinovic,I.(2020). Disclosureprocessingcosts,investors’
information choice, and equity market outcomes: A review. Journal of Accounting and
Economics,70(2):101344.
Busch, P. and Obernberger, S. (2017). Actual share repurchases, price efficiency, and the in-
formationcontentofstockprices. TheReviewofFinancialStudies,30(1):324–362.
Chan,W.S.(2003).Stockpricereactiontonewsandno-news: Driftandreversalafterheadlines.
JournalofFinancialEconomics,70(2):223–260.
Chang,X.,Chen,Y.,andZolotoy,L.(2017). Stockliquidityandstockpricecrashrisk. Journal
ofFinancialandQuantitativeAnalysis,52(4):1605–1637.
Ertugrul, M., Lei, J., Qiu, J., and Wan, C. (2017). Annual report readability, tone ambiguity,
andthecostofborrowing. JournalofFinancialandQuantitativeAnalysis,52(2):811–836.
Frank, M. Z. and Sanati, A. (2018). How does the stock market absorb shocks? Journal of
FinancialEconomics,129(1):136–153.
Gao, M. and Huang, J. (2020). Informing the market: The effect of modern information tech-
nologiesoninformationproduction. ReviewofFinancialStudies,33(4):1367–1411.
Goldstein,I.,Yang,S.,andZuo,L.(2020).Therealeffectsofmoderninformationtechnologies.
NBERWorkingPaper.
Gow, I. D., Larcker, D. F., and Zakolyukina, A. A. (2021). Non-Answers during conference
calls. JournalofAccountingResearch,59(4):1349–1384.
26
Electronic copy available at: https://ssrn.com/abstract=4167782

Hollander,S.,Pronk,M.,andRoelofsen,E.(2010). Doessilencespeak? Anempiricalanalysis
of disclosure choices during conference calls. Journal of Accounting Research, 48(3):531–
563.
Hong, H. and Stein, J. C. (2003). Differences of opinion, short-sales constraints, and market
crashes. ReviewofFinancialStudies,16(2):487–525.
Hou, K. and Moskowitz, T. J. (2005). Market frictions, price delay, and the cross-section of
expectedreturns. TheReviewofFinancialStudies,18(3):981–1020.
Hutton,A.P.,Marcus,A.J.,andTehranian,H.(2009). Opaquefinancialreports,R2,andcrash
risk. JournalofFinancialEconomics,94(1):67–86.
Jin,G.Z.,Luca,M.,andMartin,D.(2021).Isnonews(perceivedas)badnews? Anexperimen-
tal investigation of information disclosure. American Economic Journal: Microeconomics,
13(2):141–173.
Jin, L. and Myers, S. C. (2006). R2 around the world: New theory and new tests. Journal of
FinancialEconomics,79(2):257–292.
Jung, M. J., Naughton, J. P., Tahoun, A., and Wang, C. (2018). Do firms strategically dissemi-
nate? Evidencefromcorporateuseofsocialmedia. TheAccountingReview,93(4):225–252.
Ke, B. and Petroni, K. (2004). How informed are actively trading institutional investors? Evi-
dencefromtheirtradingbehaviorbeforeabreakinastringofconsecutiveearningsincreases.
JournalofAccountingResearch,42(5):895–927.
Kim,C.F.,Wang,K.,andZhang,L.(2019). Readabilityof10-Kreportsandstockpricecrash
risk. ContemporaryAccountingResearch,36(2):1184–1216.
Kim, J.-B., Li, Y., and Zhang, L. (2011). CFOs versus CEOs: Equity incentives and crashes.
JournalofFinancialEconomics,101(3):713–730.
Kim,J.-B.andZhang,L.(2014). Financialreportingopacityandexpectedcrashrisk: Evidence
fromimpliedvolatilitysmirks. ContemporaryAccountingResearch,31(3):851–875.
Kirk, M. P. and Markov, S. (2016). Come on over: Analyst/investor days as a disclosure
medium. TheAccountingReview,91(6):1725–1750.
Kothari, S. P., Leone, A. J., and Wasley, C. E. (2005). Performance matched discretionary
accrualmeasures. JournalofAccountingandEconomics,39(1):163–197.
Kothari, S. P., Shu, S., and Wysocki, P. D. (2009). Do managers withhold bad news? Journal
ofAccountingResearch,47(1):241–276.
Lai, S., Lin, C., and Ma, X. (2020). Regtech adoption and the cost of capital. Working Paper,
27
Electronic copy available at: https://ssrn.com/abstract=4167782

TheUniversityofHongKong.
Marinovic, I. and Varas, F. (2016). No news is good news: Voluntary disclosure in the face of
litigation. TheRANDJournalofEconomics,47(4):822–856.
Mech, T. S. (1993). Portfolio return autocorrelation. Journal of Financial Economics,
34(3):307–344.
Patell, J. M. and Wolfson, M. A. (1982). Good news, bad news, and theintraday timing of
corporatedisclosures. TheAccountingReview,57(3):509–527.
Piotroski,J.D.,Wong,T.J.,andZhang,T.(2015). Politicalincentivestosuppressnegativein-
formation: EvidencefromChineselistedfirms. JournalofAccountingResearch,53(2):405–
459.
Saffi, P. A. C. and Sigurdsson, K. (2011). Price efficiency and short selling. The Review of
FinancialStudies,24(3):821–852.
28
Electronic copy available at: https://ssrn.com/abstract=4167782

Figure1: QuestionsRaised,No-RepliesandNon-Answers
Thisfigureillustratesthetimeseriesoftheannualaveragenumberofquestionsraisedbyinvestors,no-
reply rate, and non-answer rate from 2010 to 2020. The no-reply rate is calculated as the number of
questions receiving no reply divided by the total number of questions raised. The non-answer rate is
calculatedasthenumberofquestionswithnon-answerrepliesdividedbythetotalnumberofquestions
raised.
29
Electronic copy available at: https://ssrn.com/abstract=4167782

Table1: DescriptiveStatisticsofPlatformDetails
This table reports the descriptive statistics of the questions, involved companies, and users on online
interactiveplatforms.
|      | #ofAskedFirms |           | #ofQuestions | #ofUsers  |
| ---- | ------------- | --------- | ------------ | --------- |
|      | (1)           | (2)       | (3)          | (4)       |
|      | AnnualCount   | DailyMean | DailyMean    | DailyMean |
| 2010 | 929           | 32.01     | 52.44        | 44.66     |
| 2011 | 1346          | 104.24    | 168.80       | 136.70    |
| 2012 | 1521          | 216.38    | 401.22       | 301.43    |
| 2013 | 2285          | 420.25    | 954.65       | 829.78    |
| 2014 | 2556          | 584.75    | 1406.31      | 1225.86   |
| 2015 | 2810          | 667.92    | 1535.52      | 1305.32   |
| 2016 | 3057          | 611.75    | 1238.06      | 973.37    |
| 2017 | 3486          | 630.68    | 1175.99      | 761.77    |
| 2018 | 3589          | 560.82    | 966.57       | 445.28    |
| 2019 | 3566          | 498.47    | 839.10       | 456.27    |
| 2020 | 4116          | 758.93    | 1376.41      | 738.65    |
30
Electronic copy available at: https://ssrn.com/abstract=4167782

|     | Table2: | SummaryStatisticsofVariables |     |     |     |
| --- | ------- | ---------------------------- | --- | --- | --- |
Thistablereportsthesummarystatisticsofthemainvariables. Detailedvariabledefinitionsareprovided
inTableA1intheAppendix.
|            | Mean S.D.    | Q5 Q25        | Median | Q75 Q95       | N      |
| ---------- | ------------ | ------------- | ------ | ------------- | ------ |
| Non-Answer | 0.166 0.187  | 0.000 0.023   | 0.118  | 0.235 0.500   | 96,922 |
| Size       | 22.018 1.281 | 20.275 21.098 | 21.848 | 22.737 24.463 | 96,625 |
| Age        | 3.249 1.086  | 1.099 2.565   | 3.466  | 4.174 4.533   | 96,588 |
| Leverage   | 0.405 0.216  | 0.090 0.228   | 0.388  | 0.560 0.784   | 96,625 |
| Roa        | 0.025 0.040  | -0.022 0.006  | 0.019  | 0.043 0.096   | 96,624 |
| Mtb        | 0.599 0.245  | 0.202 0.414   | 0.595  | 0.780 1.006   | 96,602 |
| Ret        | 0.005 0.041  | -0.025 -0.009 | 0.000  | 0.013 0.043   | 94,979 |
| Sigma      | 0.065 0.060  | 0.026 0.040   | 0.054  | 0.075 0.139   | 94,552 |
| DTurn      | -0.002 0.073 | -0.085 -0.015 | -0.001 | 0.011 0.080   | 92,110 |
| StateHold  | 0.029 0.103  | 0.000 0.000   | 0.000  | 0.000 0.220   | 96,579 |
| InstHold   | 0.052 0.059  | 0.000 0.007   | 0.031  | 0.076 0.175   | 96,626 |
| Analyst    | 1.421 1.181  | 0.000 0.000   | 1.386  | 2.398 3.367   | 96,922 |
ReplyTime 14.488 34.206 0.763 1.889 3.818 9.818 68.500 95,523
| Question    | 2.945 1.167  | 1.099 2.079   | 2.996  | 3.761 4.868 | 96,922 |
| ----------- | ------------ | ------------- | ------ | ----------- | ------ |
| User        | 2.599 1.097  | 0.693 1.792   | 2.565  | 3.296 4.575 | 96,922 |
| Tone-A      | 0.366 0.275  | 0.000 0.179   | 0.356  | 0.532 0.877 | 96,900 |
| Tone-Q      | 0.189 0.254  | -0.200 0.033  | 0.189  | 0.332 0.581 | 96,920 |
| No-Reply    | 0.058 0.158  | 0.000 0.000   | 0.000  | 0.000 0.444 | 96,922 |
| Loss        | 0.134 0.340  | 0.000 0.000   | 0.000  | 0.000 1.000 | 96,922 |
| Break       | 0.204 0.403  | 0.000 0.000   | 0.000  | 0.000 1.000 | 96,922 |
| NegEps      | 0.470 0.612  | -0.012 0.163  | 0.347  | 0.627 1.360 | 93,684 |
| Ncskew      | -0.282 1.258 | -2.423 -1.072 | -0.281 | 0.561 1.763 | 89,187 |
| Duvol       | -0.111 0.835 | -1.436 -0.681 | -0.153 | 0.419 1.368 | 92,289 |
| Fraction    | 0.038 0.085  | 0.000 0.000   | 0.000  | 0.077 0.167 | 95,081 |
| ManagerHold | 0.117 0.178  | 0.000 0.000   | 0.003  | 0.204 0.516 | 96,579 |
| Dual        | 0.303 0.459  | 0.000 0.000   | 0.000  | 1.000 1.000 | 96,922 |
IndepManager 0.380 0.058 0.308 0.333 0.368 0.429 0.500 96,584
ManagerSalary 0.431 0.126 0.258 0.341 0.412 0.502 0.673 96,446
31
Electronic copy available at: https://ssrn.com/abstract=4167782

Table3: DeterminantsofNon-Answers
Thistablereports thedeterminants ofnon-answers. Detailed variabledefinitions areprovided inTable
A1inAppendix. Allregressionsincludeyear-quarterandfirmfixedeffects. Thesampleperiodisfrom
2010 to 2020. Robust t-statistics clustered at the firm level are reported in parentheses. ***, **, and *
denotesignificanceatthe1%,5%,and10%levels,respectively.
|           | (1)        | (2)        | (3)        |
| --------- | ---------- | ---------- | ---------- |
|           | Non-Answer | Non-Answer | Non-Answer |
|           | ∗∗∗        |            | ∗∗∗        |
| ReplyTime | 0.000      |            | 0.000      |
|           | (5.25)     |            | (5.24)     |
| Question  | -0.014 ∗∗∗ |            | -0.013 ∗∗∗ |
|           | (-6.84)    |            | (-6.52)    |
| User      | 0.003      |            | 0.002      |
|           | (1.30)     |            | (1.07)     |
|           | ∗∗∗        |            | ∗∗∗        |
| Tone-A    | -0.062     |            | -0.060     |
|           | (-15.43)   |            | (-14.87)   |
| Tone-Q    | -0.026 ∗∗∗ |            | -0.026 ∗∗∗ |
|           | (-7.13)    |            | (-7.19)    |
|           | ∗∗∗        |            | ∗∗∗        |
| No-Reply  | -0.212     |            | -0.212     |
|           | (-42.07)   |            | (-42.01)   |
| Size      |            | -0.014 ∗∗∗ | -0.007 ∗∗  |
|           |            | (-4.73)    | (-2.38)    |
|           |            | ∗∗∗        | ∗∗∗        |
| Age       |            | -0.011     | -0.016     |
|           |            | (-4.71)    | (-6.57)    |
|           |            | ∗∗∗        | ∗∗∗        |
| Leverage  |            | 0.036      | 0.029      |
|           |            | (3.46)     | (2.97)     |
∗∗
| Roa       |     | -0.058    | -0.037    |
| --------- | --- | --------- | --------- |
|           |     | (-2.39)   | (-1.62)   |
|           |     | ∗∗∗       | ∗∗∗       |
| Mtb       |     | -0.046    | -0.057    |
|           |     | (-6.09)   | (-7.77)   |
| StateHold |     | 0.042 ∗∗∗ | 0.039 ∗∗∗ |
|           |     | (3.23)    | (3.12)    |
∗
| InstHold       |        | 0.036      | 0.003      |
| -------------- | ------ | ---------- | ---------- |
|                |        | (1.88)     | (0.15)     |
| Analyst        |        | -0.007 ∗∗∗ | -0.007 ∗∗∗ |
|                |        | (-5.59)    | (-5.47)    |
| FirmFE         | Y      | Y          | Y          |
| Year-QuarterFE | Y      | Y          | Y          |
| Obs.           | 95,393 | 96,414     | 95,218     |
| AdjustedR2     | 0.20   | 0.18       | 0.21       |
32
Electronic copy available at: https://ssrn.com/abstract=4167782

Table4: Non-AnswerandBadNewsHoarding
|     |     | t + 1 | t.  |
| --- | --- | ----- | --- |
This table reports the regressions of bad news at time on non-answer rates at time Loss is a
dummy variable that equals one if a firm has negative earnings in a given quarter and zero otherwise.
Break equals one if a firm’s earnings decrease after increasing for two consecutive quarters, and zero
otherwise. NegEps is the negative difference between the actual earning per share (EPS) and analysts’
median forecast of EPS. Detailed variable definitions are provided in Table A1 in Appendix. All re-
gressionsincludeyear-quarterandfirmfixedeffects. Thequarterlyfirm-timepanelspansfrom2010to
2020. Robust t-statistics clustered at the firm level are reported in parentheses. ***, **, and * denote
significanceatthe1%,5%,and10%levels,respectively.
|            | (1)        | (2)       | (3)        |
| ---------- | ---------- | --------- | ---------- |
|            | Loss       | Break     | NegEps     |
|            | ∗          | ∗∗        | ∗∗∗        |
| Non-Answer | 0.014      | 0.015     | 0.047      |
|            | (1.91)     | (2.57)    | (3.54)     |
|            | ∗∗∗        |           | ∗∗∗        |
| Size       | -0.036     | -0.003    | 0.076      |
|            | (-6.15)    | (-1.02)   | (5.76)     |
| Age        | 0.012 ∗∗∗  | 0.007 ∗∗∗ | -0.136 ∗∗∗ |
|            | (3.06)     | (3.28)    | (-12.55)   |
|            | ∗∗∗        | ∗∗∗       |            |
| Leverage   | 0.220      | 0.073     | 0.003      |
|            | (10.58)    | (7.62)    | (0.07)     |
| Roa        | -2.307 ∗∗∗ | 3.262 ∗∗∗ | -1.367 ∗∗∗ |
|            | (-36.57)   | (58.19)   | (-9.98)    |
|            | ∗∗∗        | ∗∗∗       | ∗∗∗        |
| Mtb        | 0.066      | 0.117     | -0.109     |
|            | (4.47)     | (15.50)   | (-2.68)    |
∗∗∗
| StateHold      | -0.071    | -0.015    | -0.040    |
| -------------- | --------- | --------- | --------- |
|                | (-2.99)   | (-1.56)   | (-0.97)   |
| InstHold       | 0.001     | 0.114 ∗∗∗ | 0.667 ∗∗∗ |
|                | (0.04)    | (5.92)    | (10.17)   |
|                | ∗∗∗       | ∗∗∗       |           |
| Analyst        | -0.039    | -0.016    | -0.004    |
|                | (-16.02)  | (-13.19)  | (-0.81)   |
| ReplyTime      | 0.000 ∗∗∗ | -0.000    | 0.000     |
|                | (3.10)    | (-0.54)   | (1.11)    |
|                | ∗∗        |           | ∗         |
| Question       | 0.008     | -0.003    | 0.011     |
|                | (2.06)    | (-1.24)   | (1.75)    |
| User           | -0.002    | -0.001    | 0.010     |
|                | (-0.35)   | (-0.18)   | (1.29)    |
|                | ∗∗        | ∗         |           |
| Tone-A         | -0.011    | 0.008     | 0.006     |
|                | (-2.12)   | (1.93)    | (0.69)    |
|                | ∗∗∗       |           | ∗∗∗       |
| Tone-Q         | -0.017    | 0.006     | -0.022    |
|                | (-3.58)   | (1.59)    | (-3.26)   |
| No-Reply       | 0.009     | 0.011     | 0.012     |
|                | (0.80)    | (1.44)    | (0.37)    |
| FirmFE         | Y         | Y         | Y         |
| Year-QuarterFE | Y         | Y         | Y         |
| Obs.           | 87,105    | 87,105    | 84,937    |
| AdjustedR2     | 0.35      | 0.57      | 0.44      |
33
Electronic copy available at: https://ssrn.com/abstract=4167782

Table5: Non-AnswerandStockPriceCrashRisk
Thistablereportstheresultsfromregressionsofstockpricecrashriskattimet+1onnon-answerratesat
timet. Nsckewisthenegativeskewnessofweeklyreturnsinaspecificquarter(Kimetal.,2011). Duvol
is the logarithm of standard deviation in down weeks to that in up weeks (Kim et al., 2011). Fraction
isthepercentageofcalendarweeksduringwhichweeklyreturnadjustedbymarketreturnislowerthan
the mean value minus 1.96 standard deviations, or the price declines more than 20% (Piotroski et al.,
2015). DetailedvariabledefinitionsareprovidedinTableA1inAppendix. Allregressionsincludeyear-
quarterandfirmfixedeffects. Thequarterlyfirm-timepanelspansfrom2010to2020. Robustt-statistics
clusteredatthefirmlevelarereportedinparentheses. ***,**,and*denotesignificanceatthe1%,5%,
and10%levels,respectively.
|            | (1)        | (2)        | (3)        |
| ---------- | ---------- | ---------- | ---------- |
|            | Ncskew     | Duvol      | Fraction   |
|            | ∗∗∗        | ∗∗∗        | ∗∗∗        |
| Non-Answer | 0.107      | 0.063      | 0.005      |
|            | (3.50)     | (3.27)     | (3.67)     |
|            | ∗∗∗        | ∗∗∗        | ∗∗∗        |
| Ret        | -5.092     | -3.900     | 0.230      |
|            | (-15.75)   | (-18.55)   | (9.56)     |
|            | ∗∗∗        | ∗∗         | ∗∗∗        |
| Sigma      | -1.771     | -0.360     | -0.137     |
|            | (-7.39)    | (-2.42)    | (-11.18)   |
|            | ∗∗∗        | ∗∗∗        |            |
| DTurn      | -0.546     | -0.435     | -0.006     |
|            | (-8.46)    | (-10.85)   | (-1.46)    |
|            | ∗∗∗        | ∗∗∗        | ∗∗∗        |
| Size       | 0.305      | 0.211      | -0.002     |
|            | (12.18)    | (12.67)    | (-2.70)    |
| Age        | -0.462 ∗∗∗ | -0.362 ∗∗∗ | -0.004 ∗∗∗ |
|            | (-15.81)   | (-18.34)   | (-5.43)    |
| Leverage   | -0.147 ∗   | -0.060     | 0.007 ∗∗   |
|            | (-1.83)    | (-1.13)    | (2.53)     |
| Roa        | -0.093     | 0.082      | -0.053 ∗∗∗ |
|            | (-0.49)    | (0.67)     | (-5.60)    |
|            | ∗∗∗        | ∗∗∗        | ∗∗∗        |
| Mtb        | -1.946     | -1.338     | -0.015     |
|            | (-27.08)   | (-28.13)   | (-6.05)    |
|            | ∗∗         |            | ∗          |
| StateHold  | 0.237      | 0.104      | 0.006      |
|            | (2.13)     | (1.44)     | (1.91)     |
|            | ∗∗∗        | ∗∗∗        | ∗∗∗        |
| InstHold   | 1.533      | 0.940      | 0.053      |
|            | (9.19)     | (8.71)     | (8.67)     |
|            | ∗∗∗        | ∗∗∗        | ∗∗∗        |
| Analyst    | -0.044     | -0.036     | -0.001     |
|            | (-4.04)    | (-5.24)    | (-3.36)    |
| ReplyTime  | 0.000      | 0.000      | -0.000     |
|            | (0.69)     | (0.19)     | (-0.73)    |
| Question   | 0.031 ∗    | 0.018 ∗    | -0.001 ∗∗  |
|            | (1.77)     | (1.69)     | (-2.25)    |
| User       | 0.008      | 0.008      | 0.001 ∗    |
|            | (0.40)     | (0.67)     | (1.89)     |
| Tone-A     | -0.041 ∗   | -0.023     | 0.000      |
|            | (-1.90)    | (-1.60)    | (0.43)     |
|            | ∗∗∗        | ∗∗∗        |            |
| Tone-Q     | -0.087     | -0.045     | -0.001     |
|            | (-4.39)    | (-3.57)    | (-0.66)    |
∗∗
| No-Reply       | 0.071  | 0.026  | 0.004  |
| -------------- | ------ | ------ | ------ |
|                | (1.46) | (0.84) | (2.11) |
| FirmFE         | Y      | Y      | Y      |
| Year-QuarterFE | Y      | Y      | Y      |
| Obs.           | 80,502 | 81,618 | 81,998 |
AdjustedR2
|     | 0.21 | 0.24 | 0.13 |
| --- | ---- | ---- | ---- |
34
Electronic copy available at: https://ssrn.com/abstract=4167782

Table6: EarningManagementandNon-AnswerEffect
Thistablereportstheroleofearningmanagementintheassociationbetweennon-answersandbadearn-
ing news. EM is the earning management based on performance matched Jones model (Kothari et al.,
2005). DetailedvariabledefinitionsareprovidedinTableA1inAppendix. Allregressionsincludeyear-
quarterandfirmfixedeffects. Thequarterlyfirm-timepanelspansfrom2010to2020. Robustt-statistics
clusteredatthefirmlevelarereportedinparentheses. ***,**,and*denotesignificanceatthe1%,5%,
and10%levels,respectively.
|                | (1)        | (2)     | (3)     |
| -------------- | ---------- | ------- | ------- |
|                | Loss       | Break   | NegEps  |
|                | ∗∗         | ∗∗      | ∗∗∗     |
| Non-Answer     | 0.015      | 0.012   | 0.042   |
|                | (2.03)     | (2.03)  | (3.10)  |
|                | ∗∗∗        |         | ∗∗      |
| Non-Answer×EM  | -0.225     | 0.006   | -0.424  |
|                | (-2.58)    | (0.09)  | (-2.29) |
| EM             | -0.098 ∗∗∗ | -0.013  | -0.064  |
|                | (-3.96)    | (-0.93) | (-1.30) |
| Controls       | Y          | Y       | Y       |
| FirmFE         | Y          | Y       | Y       |
| Year-QuarterFE | Y          | Y       | Y       |
| Obs.           | 84,035     | 84,035  | 82,249  |
| AdjustedR2     | 0.35       | 0.55    | 0.44    |
35
Electronic copy available at: https://ssrn.com/abstract=4167782

| Table7: | AlternativeExplanation: | ReverseCausality |     |
| ------- | ----------------------- | ---------------- | --- |
Thistableteststhepossibilityofreversalcausalityandreportstheimpactofbadearningnewsattimet
onnon-answerratesattimet+1. DetailedvariabledefinitionsareprovidedinTableA1inAppendix.
All regressions include year-quarter and firm fixed effects. The quarterly firm-time panel spans from
2010 to 2020. Robust t-statistics clustered at the firm level are reported in parentheses. ***, **, and *
denotesignificanceatthe1%,5%,and10%levels,respectively.
|      | (1)        | (2)        | (3)        |
| ---- | ---------- | ---------- | ---------- |
|      | Non-Answer | Non-Answer | Non-Answer |
| Loss | 0.006      |            |            |
(1.66)
| Break |     | -0.005 ∗∗ |     |
| ----- | --- | --------- | --- |
(-2.54)
| NegEps |     |     | -0.000 |
| ------ | --- | --- | ------ |
(-0.17)
| Size           | -0.011 ∗  | -0.011 ∗∗∗ | -0.011 ∗∗∗ |
| -------------- | --------- | ---------- | ---------- |
|                | (-2.41)   | (-3.82)    | (-3.74)    |
|                | ∗∗        | ∗∗∗        | ∗∗∗        |
| Age            | -0.015    | -0.016     | -0.016     |
|                | (-4.23)   | (-6.49)    | (-6.68)    |
|                | ∗         | ∗∗∗        | ∗∗∗        |
| Leverage       | 0.033     | 0.033      | 0.039      |
|                | (2.38)    | (3.38)     | (4.01)     |
|                | ∗         | ∗∗∗        | ∗∗∗        |
| Roa            | -0.064    | -0.101     | -0.094     |
|                | (-2.42)   | (-3.96)    | (-3.48)    |
|                | ∗∗∗       | ∗∗∗        | ∗∗∗        |
| Mtb            | -0.047    | -0.048     | -0.050     |
|                | (-9.23)   | (-6.50)    | (-6.66)    |
| StateHold      | 0.030     | 0.030 ∗∗   | 0.032 ∗∗   |
|                | (1.95)    | (2.38)     | (2.55)     |
| InstHold       | 0.019     | 0.018      | 0.020      |
|                | (1.32)    | (0.99)     | (1.07)     |
| Analyst        | -0.005 ∗∗ | -0.005 ∗∗∗ | -0.006 ∗∗∗ |
|                | (-3.59)   | (-4.40)    | (-4.69)    |
|                |           | ∗∗         | ∗∗         |
| ReplyTime      | 0.000     | 0.000      | 0.000      |
|                | (1.76)    | (2.54)     | (2.29)     |
| Question       | -0.003    | -0.003     | -0.002     |
|                | (-1.48)   | (-1.26)    | (-1.06)    |
| User           | -0.004    | -0.004 ∗   | -0.004 ∗   |
|                | (-1.78)   | (-1.76)    | (-1.85)    |
|                |           | ∗∗∗        | ∗∗∗        |
| Tone-A         | -0.012    | -0.012     | -0.011     |
|                | (-2.22)   | (-3.30)    | (-3.01)    |
| Tone-Q         | -0.007    | -0.007 ∗∗  | -0.008 ∗∗  |
|                | (-1.86)   | (-2.14)    | (-2.32)    |
|                | ∗∗∗       | ∗∗∗        | ∗∗∗        |
| No-Reply       | -0.085    | -0.085     | -0.084     |
|                | (-11.22)  | (-15.29)   | (-14.89)   |
| FirmFE         | Y         | Y          | Y          |
| Year-QuarterFE | Y         | Y          | Y          |
| Obs.           | 87,105    | 87,105     | 84,770     |
AdjustedR2
|     | 0.20 | 0.20 | 0.20 |
| --- | ---- | ---- | ---- |
36
Electronic copy available at: https://ssrn.com/abstract=4167782

|     | Table8: | AlternativeExplanation: |     | DisclosureCostSaving |     |     |
| --- | ------- | ----------------------- | --- | -------------------- | --- | --- |
This table reports the sub-sample regressions of bad earning news on non-answer rates. We divide the
full sample by the number of questions. A firm is classified into a group with more questions if the
question number exceeds the annual median. Detailed variable definitions are provided in TableA1 in
Appendix. All regressions include year-quarter and firm fixed effects. The quarterly firm-time panel
spansfrom2010to2020. Robustt-statisticsclusteredatthefirmlevelarereportedinparentheses. ***,
**,and*denotesignificanceatthe1%,5%,and10%levels,respectively.
|     | GroupwithLessQuestions |       |        | GroupwithMoreQuestions |       |        |
| --- | ---------------------- | ----- | ------ | ---------------------- | ----- | ------ |
|     | (1)                    | (2)   | (3)    | (4)                    | (5)   | (6)    |
|     | Loss                   | Break | NegEps | Loss                   | Break | NegEps |
Non-Answer 0.007 0.017 ∗∗ 0.052 ∗∗∗ 0.040 ∗∗ 0.057 ∗∗∗ 0.057 ∗
|      | (0.93)  | (2.56)  | (4.08) | (2.26)  | (3.25) | (1.81) |
| ---- | ------- | ------- | ------ | ------- | ------ | ------ |
|      | ∗∗∗     |         | ∗∗∗    | ∗∗∗     |        | ∗∗∗    |
| Size | -0.046  | -0.003  | 0.054  | -0.031  | 0.001  | 0.077  |
|      | (-5.67) | (-0.66) | (4.25) | (-4.20) | (0.18) | (3.75) |
Age 0.015 ∗∗∗ 0.004 -0.086 ∗∗∗ 0.031 ∗∗∗ 0.094 ∗∗∗ -0.154 ∗∗∗
|           | (2.90)   | (1.31)  | (-7.31) | (5.72)   | (17.88) | (-10.24) |
| --------- | -------- | ------- | ------- | -------- | ------- | -------- |
|           | ∗∗∗      | ∗∗∗     |         | ∗∗∗      | ∗∗∗     |          |
| Leverage  | 0.238    | 0.082   | 0.045   | 0.249    | 0.270   | 0.041    |
|           | (8.41)   | (5.04)  | (0.99)  | (9.31)   | (12.24) | (0.72)   |
|           | ∗∗∗      | ∗∗∗     | ∗∗∗     | ∗∗∗      | ∗∗∗     | ∗∗∗      |
| Roa       | -2.403   | 3.533   | -1.444  | -1.499   | 5.526   | -0.968   |
|           | (-26.26) | (43.01) | (-9.03) | (-20.52) | (53.02) | (-6.38)  |
|           | ∗∗∗      | ∗∗∗     |         | ∗∗∗      | ∗∗∗     |          |
| Mtb       | 0.080    | 0.097   | -0.012  | 0.114    | 0.357   | -0.043   |
|           | (3.89)   | (7.69)  | (-0.29) | (6.42)   | (21.95) | (-0.95)  |
|           | ∗∗∗      |         |         | ∗∗∗      | ∗∗      | ∗        |
| StateHold | -0.085   | -0.023  | -0.013  | -0.092   | -0.057  | -0.093   |
|           | (-2.82)  | (-1.58) | (-0.25) | (-2.90)  | (-2.32) | (-1.77)  |
InstHold -0.020 0.165 ∗∗∗ 0.545 ∗∗∗ 0.094 ∗∗ 0.465 ∗∗∗ 0.879 ∗∗∗
|           | (-0.39)   | (4.93)  | (7.45)  | (2.13)   | (11.27)    | (9.60)  |
| --------- | --------- | ------- | ------- | -------- | ---------- | ------- |
|           | ∗∗∗       | ∗∗∗     |         | ∗∗∗      | ∗∗∗        | ∗∗      |
| Analyst   | -0.034    | -0.014  | 0.006   | -0.047   | -0.035     | -0.015  |
|           | (-10.04)  | (-7.07) | (1.19)  | (-15.12) | (-13.39)   | (-2.28) |
| ReplyTime | 0.000 ∗∗∗ | 0.000   | 0.000   | 0.000    | -0.000 ∗∗∗ | 0.000 ∗ |
|           | (2.70)    | (0.23)  | (0.26)  | (1.40)   | (-4.44)    | (1.89)  |
|           |           |         |         | ∗∗∗      | ∗∗∗        | ∗∗∗     |
| Question  | -0.001    | -0.001  | 0.010   | 0.018    | 0.024      | 0.045   |
|           | (-0.18)   | (-0.23) | (1.14)  | (3.07)   | (4.16)     | (4.37)  |
|           |           |         |         |          | ∗∗∗        | ∗∗      |
| User      | 0.006     | -0.005  | -0.004  | -0.009   | -0.053     | -0.022  |
|           | (0.83)    | (-0.80) | (-0.33) | (-1.48)  | (-8.92)    | (-2.21) |
| Tone-A    | -0.007    | 0.009 ∗ | -0.004  | -0.021 ∗ | -0.004     | 0.031   |
|           | (-1.21)   | (1.70)  | (-0.54) | (-1.95)  | (-0.31)    | (1.52)  |
|           |           |         |         | ∗∗∗      | ∗∗∗        | ∗∗∗     |
| Tone-Q    | -0.007    | 0.005   | 0.002   | -0.041   | 0.073      | -0.053  |
|           | (-1.38)   | (1.00)  | (0.25)  | (-3.60)  | (5.79)     | (-3.08) |
| No-Reply  | -0.002    | 0.020 ∗ | -0.020  | 0.019    | -0.007     | 0.032   |
|           | (-0.12)   | (1.88)  | (-0.99) | (1.07)   | (-0.42)    | (0.69)  |
| Obs.      | 41,428    | 41,428  | 40,162  | 45,199   | 45,199     | 44,328  |
AdjustedR2
|     | 0.36 | 0.56 | 0.51 | 0.33 | 0.19 | 0.41 |
| --- | ---- | ---- | ---- | ---- | ---- | ---- |
37
Electronic copy available at: https://ssrn.com/abstract=4167782

| Table9: | AlternativeExplanation: | BusinessUncertainty |     |
| ------- | ----------------------- | ------------------- | --- |
This table reports the results of regressions of bad earning news on non-answer rates when controlling
variablesofbusinessuncertainty. Eps_SDandRos_SDarethestandarddeviationofvaluesofEPSand
Roa during the next four quarters, respectively. Detailed variable definitions are provided in Table A1
inAppendix. Allregressionsincludeyear-quarterandfirmfixedeffects. Thequarterlyfirm-timepanel
spansfrom2010to2020. Robustt-statisticsclusteredatthefirmlevelarereportedinparentheses. ***,
**,and*denotesignificanceatthe1%,5%,and10%levels,respectively.
|                | (1)       | (2)       | (3)       |
| -------------- | --------- | --------- | --------- |
|                | Loss      | Break     | NegEps    |
|                | ∗         | ∗∗        | ∗∗        |
| Non-Answer     | 0.011     | 0.015     | 0.030     |
|                | (1.79)    | (2.57)    | (2.43)    |
|                | ∗∗∗       | ∗∗∗       | ∗∗∗       |
| Eps_SD         | 0.068     | -0.062    | 0.533     |
|                | (6.21)    | (-7.06)   | (9.74)    |
| Roa_SD         | 2.115 ∗∗∗ | 0.438 ∗∗∗ | 0.868 ∗∗∗ |
|                | (26.45)   | (6.85)    | (2.91)    |
| Controls       | Y         | Y         | Y         |
| FirmFE         | Y         | Y         | Y         |
| Year-QuarterFE | Y         | Y         | Y         |
| Obs.           | 87,096    | 87,096    | 84,937    |
| AdjustedR2     | 0.35      | 0.57      | 0.47      |
38
Electronic copy available at: https://ssrn.com/abstract=4167782

Table10: Non-AnswerandPriceInefficiency
Thistablereportstheresultsfromregressionsofpriceefficiencyonnon-answers. Delay1,Delay2,and
Delay3 are price efficiency measures (Mech, 1993; Hou and Moskowitz, 2005; Saffi and Sigurdsson,
2011;BuschandObernberger,2017). HigherDelay1,Delay2,andDelay3indicatepoorpriceefficiency.
DetailedvariabledefinitionsareprovidedinTableA1inAppendix. Allregressionsincludeyear-quarter
and firm fixed effects. The quarterly firm-time panel spans from 2010 to 2020. Robust t-statistics
clustered at the firm level are reported in parentheses. ***, **, and * denote significance at the 1%,
5%,and10%levels,respectively.
|            | (1)        | (2)        | (3)        |
| ---------- | ---------- | ---------- | ---------- |
|            | Delay1     | Delay2     | Delay3     |
|            | ∗          | ∗∗∗        | ∗∗∗        |
| Non-Answer | 0.011      | 0.036      | 0.037      |
|            | (1.89)     | (3.19)     | (3.33)     |
|            | ∗∗∗        | ∗∗∗        | ∗∗∗        |
| Size       | -0.021     | -0.061     | -0.058     |
|            | (-5.27)    | (-8.31)    | (-7.92)    |
|            | ∗∗∗        | ∗∗∗        | ∗∗∗        |
| Age        | -0.024     | -0.075     | -0.071     |
|            | (-7.09)    | (-12.39)   | (-11.91)   |
| Leverage   | 0.060 ∗∗∗  | 0.105 ∗∗∗  | 0.095 ∗∗∗  |
|            | (4.67)     | (4.48)     | (4.09)     |
|            | ∗∗∗        | ∗∗∗        | ∗∗∗        |
| Roa        | -0.110     | -0.228     | -0.239     |
|            | (-3.05)    | (-3.23)    | (-3.45)    |
| Mtb        | -0.062 ∗∗∗ | -0.132 ∗∗∗ | -0.138 ∗∗∗ |
|            | (-5.92)    | (-6.41)    | (-6.71)    |
|            | ∗          | ∗∗∗        | ∗∗∗        |
| StateHold  | 0.024      | 0.076      | 0.080      |
|            | (1.66)     | (2.58)     | (2.67)     |
|            | ∗∗∗        | ∗∗∗        | ∗∗∗        |
| InstHold   | 0.290      | 0.678      | 0.657      |
|            | (11.23)    | (13.64)    | (13.26)    |
| Analyst    | -0.002     | 0.000      | 0.002      |
|            | (-0.93)    | (0.14)     | (0.62)     |
| ReplyTime  | -0.000     | -0.000     | -0.000     |
|            | (-1.16)    | (-0.88)    | (-0.99)    |
| Question   | 0.000      | -0.010 ∗   | -0.012 ∗∗  |
|            | (0.14)     | (-1.72)    | (-2.02)    |
∗∗∗
| User   | -0.010    | -0.010  | -0.008  |
| ------ | --------- | ------- | ------- |
|        | (-2.74)   | (-1.57) | (-1.25) |
| Tone-A | -0.010 ∗∗ | -0.011  | -0.012  |
|        | (-2.27)   | (-1.36) | (-1.50) |
∗
| Tone-Q         | -0.008  | -0.007  | -0.007  |
| -------------- | ------- | ------- | ------- |
|                | (-1.73) | (-0.95) | (-0.84) |
| No-Reply       | 0.004   | 0.010   | 0.010   |
|                | (0.46)  | (0.60)  | (0.60)  |
| FirmFE         | Y       | Y       | Y       |
| Year-QuarterFE | Y       | Y       | Y       |
| Obs.           | 80,125  | 80,125  | 80,125  |
AdjustedR2
|     | 0.14 | 0.23 | 0.22 |
| --- | ---- | ---- | ---- |
39
Electronic copy available at: https://ssrn.com/abstract=4167782

|     | Table11: | Non-AnswerPolicy |     |     |
| --- | -------- | ---------------- | --- | --- |
Thistablereportstheresultsfromregressionsofmeasuresofbadnewsonnon-answerratesandchosen
policy. Policy is equal to one after the issue of a specific inquiry letter to the DBN GROUP on May
24, 2019, and otherwise zero. Detailed variable definitions are provided in TableA1 in Appendix. All
regressionsincludeyear-quarterandfirmfixedeffects. Sincetheeventisclosetotheendofoursample,
werestrictthesampleperiodtoavoidincorporatingunnecessaryinformationaroundtheannouncement
oftheinquiryletter. Thequarterlyfirm-timepanelspansfrom2018to2019. Robustt-statisticsclustered
atthefirmlevelarereportedinparentheses. ***,**,and*denotesignificanceatthe1%,5%,and10%
levels,respectively.
|                   | (1)        | (2)     | (3)     | (4)    |
| ----------------- | ---------- | ------- | ------- | ------ |
|                   | Non-Answer | Loss    | Break   | AbnEps |
| Non-Answer        |            | -0.012  | -0.018  | 0.004  |
|                   |            | (-0.70) | (-0.95) | (0.16) |
| Non-Answer×Policy |            | ∗∗      | ∗∗∗     | ∗∗     |
|                   |            | 0.051   | 0.196   | 0.115  |
|                   |            | (2.03)  | (7.41)  | (2.41) |
∗∗∗
| Policy | -0.029 |     |     |     |
| ------ | ------ | --- | --- | --- |
(-5.93)
| Controls       | Y      | Y      | Y      | Y      |
| -------------- | ------ | ------ | ------ | ------ |
| FirmFE         | Y      | Y      | Y      | Y      |
| Year-QuarterFE | N      | Y      | Y      | Y      |
| YearFE         | Y      | N      | N      | N      |
| QuarterFE      | Y      | N      | N      | N      |
| Obs.           | 24,125 | 23,629 | 23,629 | 22,729 |
| AdjustedR2     | 0.29   | 0.40   | 0.16   | 0.57   |
40
Electronic copy available at: https://ssrn.com/abstract=4167782

Table12: InformationProductionagainstNon-Answers
This table reports the role of information production in the association between bad earning news and
non-answer rates. Analyst is the logarithm of one plus the number of analysts covering a firm. Plat-
formNewsisadummythatequalsoneifanyfirm-specificnewsfromtheonlineinteractiveplatformsis
reportedbyofficialnewspapersandotherwisezero. DetailedvariabledefinitionsareprovidedinTable
A1 in Appendix. All regressions include year-quarter and firm fixed effects. The quarterly firm-time
panelspansfrom2010to2020. Robustt-statisticsclusteredatthefirmlevelarereportedinparentheses.
***,**,and*denotesignificanceatthe1%,5%,and10%levels,respectively.
|                        | (1)        | (2)        | (3)     |
| ---------------------- | ---------- | ---------- | ------- |
|                        | Loss       | Break      | NegEps  |
|                        | ∗∗∗        | ∗∗∗        | ∗∗∗     |
| Non-Answer             | 0.036      | 0.040      | 0.076   |
|                        | (3.03)     | (3.68)     | (3.66)  |
| No-Answer×PlatformNews | 0.006      | -0.012     | 0.051   |
|                        | (0.17)     | (-0.31)    | (0.85)  |
| PlatformNews           | 0.006      | -0.003     | -0.004  |
|                        | (1.01)     | (-0.35)    | (-0.29) |
|                        | ∗∗∗        |            | ∗∗      |
| No-Answer×Analyst      | -0.019     | 0.001      | -0.026  |
|                        | (-3.38)    | (0.21)     | (-2.46) |
| Analyst                | -0.036 ∗∗∗ | -0.034 ∗∗∗ | 0.000   |
|                        | (-13.75)   | (-16.31)   | (0.07)  |
| Controls               | Y          | Y          | Y       |
| FirmFE                 | Y          | Y          | Y       |
| Year-QuarterFE         | Y          | Y          | Y       |
| Obs.                   | 87,105     | 87,105     | 84,937  |
| AdjustedR2             | 0.35       | 0.19       | 0.44    |
41
Electronic copy available at: https://ssrn.com/abstract=4167782

Table13: Non-AnswersbyReplyTypes
This table reports the results of decomposed non-answer rates. Not Available is the percentage of non-
answersthatfallintotheNotAvailablegroup. CannotDisclose,NotSure,AlreadyDisclosed,andOther
are defined analogously. Details of groups are provided in Table B1 in Appendix. The sum of the five
variablesequalsNon-Answer. Detailed variabledefinitions are provided inTableA1inAppendix. All
regressionsincludeyear-quarterandfirmfixedeffects. Thequarterlyfirm-timepanelspansfrom2010
to2020. Robustt-statisticsclusteredatthefirmlevelarereportedinparentheses. ***,**,and*denote
significanceatthe1%,5%,and10%levels,respectively.
|               | (1)    | (2)     | (3)    |
| ------------- | ------ | ------- | ------ |
|               | Loss   | Break   | NegEps |
| NoInformation | 0.001  | -0.026  | 0.037  |
|               | (0.02) | (-0.51) | (0.76) |
∗∗
| NotSure        | 0.042  | 0.007    | 0.026    |
| -------------- | ------ | -------- | -------- |
|                | (2.16) | (0.48)   | (0.96)   |
| CannotDisclose | 0.013  | 0.021 ∗∗ | 0.038 ∗∗ |
|                | (1.09) | (2.41)   | (2.25)   |
|                |        | ∗        | ∗∗∗      |
| Disclosed      | 0.008  | 0.015    | 0.063    |
|                | (0.80) | (1.80)   | (3.31)   |
| Others         | 0.013  | -0.012   | -0.016   |
|                | (0.41) | (-0.47)  | (-0.26)  |
| Controls       | Y      | Y        | Y        |
| FirmFE         | Y      | Y        | Y        |
| Year-QuarterFE | Y      | Y        | Y        |
| Obs.           | 87,105 | 87,105   | 84,937   |
AdjustedR2
|     | 0.35 | 0.57 | 0.44 |
| --- | ---- | ---- | ---- |
42
Electronic copy available at: https://ssrn.com/abstract=4167782

Table14: Non-AnswersbyQuestionTypes
Thistablereportstheresultsfromregressionsofmeasuresofbadnewsondecomposednon-answerrates
byquestiontypes. Financing&Investmentisthepercentageofnon-answersthatfallintotheFinancing
& Investment group. Operation, Stock Market, Governance, Compliance, Disclosure, and Other are
defined analogously. Details of groups are provided in Table B2 in Appendix. The sum of the seven
variablesequalsNon-Answer. Detailed variabledefinitions are provided inTableA1inAppendix. All
regressionsincludeyear-quarterandfirmfixedeffects. Thequarterlyfirm-timepanelspansfrom2010
to2020. Robustt-statisticsclusteredatthefirmlevelarereportedinparentheses. ***,**,and*denote
significanceatthe1%,5%,and10%levels,respectively.
|                      | (1)     | (2)     | (3)      |
| -------------------- | ------- | ------- | -------- |
|                      | Loss    | Break   | AbnEps   |
|                      | ∗∗      |         | ∗        |
| Financing&Investment | 0.030   | 0.009   | 0.031    |
|                      | (2.02)  | (0.70)  | (1.68)   |
| Operation            | -0.005  | -0.017  | 0.053 ∗∗ |
|                      | (-0.31) | (-1.27) | (2.05)   |
∗∗∗
| StockMarket | 0.022   | 0.066   | -0.018   |
| ----------- | ------- | ------- | -------- |
|             | (0.94)  | (3.41)  | (-0.58)  |
| Governance  | -0.005  | 0.020 ∗ | 0.047 ∗∗ |
|             | (-0.41) | (1.80)  | (2.09)   |
|             |         | ∗       | ∗∗∗      |
| Compliance  | 0.042   | 0.048   | 0.144    |
|             | (1.34)  | (1.77)  | (3.42)   |
∗
| Disclusure     | 0.006  | -0.006  | 0.060  |
| -------------- | ------ | ------- | ------ |
|                | (0.23) | (-0.25) | (1.66) |
|                | ∗      |         | ∗      |
| Others         | 0.035  | 0.018   | 0.067  |
|                | (1.69) | (1.03)  | (1.65) |
| Controls       | Y      | Y       | Y      |
| FirmFE         | Y      | Y       | Y      |
| Year-QuarterFE | Y      | Y       | Y      |
| Obs.           | 87,105 | 87,105  | 84,937 |
| AdjustedR2     | 0.35   | 0.57    | 0.44   |
43
Electronic copy available at: https://ssrn.com/abstract=4167782

Appendix
A Variable Definitions
TableA1: VariableDefinitions
Variables Definitions
Non-Answers
Non-Answer Non-answerratiodetectedfromclassificationalgorithm
Non-Answer2 Theinformationdisclosurequality(from1to4)issuedbythetwoexchangesinChina
BadNews
Loss Adummyvariablethatequalsoneifafirmhasanegativeearninginaspecificquarterandzerootherwise
Break Adummyvariablethatequalsoneiftheearningdecreasesaftertwoquarters’growthandzerootherwise
NegEps Thenegativedifferencebetweentheactualearningpershare(EPS)andanalysts’medianforecastofEPS
CrashRisk
Ncskew Negativeconditionalskewnessofweeklyreturnsinaspecificquarter(Kimetal.,2011)
Duvol Thelogarithmofstandarddeviationindownweekstothatinupweeks(Kimetal.,2011)
Fraction Thepercentageofcalendarweeksduringwhichnegativeweeklyreturnadjustedbymarketreturnislowerthanthe
meanvalueminus1.96standarddeviations,orthepricedeclinemorethan20%(Piotroskietal.,2015)
OtherVariables
Delay1 OneminusR2ofthemarketmodeloverR2oftheextendedmarketmodel
Delay2 AmeasureofstockpriceinformativenesscalculatedasinEquation(7b)
Delay3 AmeasureofstockpriceinformativenesscalculatedasinEquation(7c)
EM EarningmanagementbasedonperformancematchedJonesmodel(Kotharietal.,2005)
Policy AdummythatequalstooneaftertheissueofaspecificinquirylettertotheDBNGROUPonMay24,2019,and
otherwisezero
PlatformNews Adummythatequalsoneifanyfirm-specificnewsfromtheonlineinteractiveplatformsisreportedbyofficial
newspapersandotherwisezero
QuarterlyControlVariables
Size Thelogarithmoftotalassetsofafirm
Age Thelogarithmofoneplusthenumberofquarterssincethefirmbecamepublic
Leverage Bookleverage,definedastotalliabilitiesovertotalassets
Roa Returnonassets,definedasnetprofitovertotalassets
Mtb Market-to-bookratio,definedasthemarketvalueofassetstobookvalueofassets
DTurn Thechangeinthequarterlyturnoverrate
StateHold Percentageofsharesownedbythestate
InstHold Percentageofsharesownedbyinstitutionalinvestors
Analyst Thelogarithmofoneplusthenumberofanalystscoveringafirm
Ret Theaverageoffirm-specificweeklyreturnsoveraquarter
Sigma Thestandarddeviationoffirm-specificweeklyreturnsoveraquarter
ReplyTime Theaveragenumberofdaysittakesforafirmtorespondtoinvestors’questions
Question Thelogarithmofoneplusthenumberofquestionsraisedbyinvestors
User Thelogarithmofoneplusthenumberofquestion-raisinginvestors
Tone-A Averagetonesentimentofanswers
Tone-Q Averagetonesentimentofquestions
No-Reply Theratioofquestionsthatarenotreplied
ManagerHold Percentageofsharesownedbydirectors,supervisors,andseniormanagement
Dual AdummyvariablethattakesoneiftheCEOisalsothechairmanoftheboardandzerootherwise
IndepManager Thepercentageofindependentdirectors
ManagerSalary Theratioofthetotalsalaryofthetopthreeexecutivesamongthemanagement
Eps_SD ThestandarddeviationofvaluesofEPSduringthenextfourquarters
Roa_SD ThestandarddeviationofvaluesofRoaduringthenextfourquarters
44
Electronic copy available at: https://ssrn.com/abstract=4167782

|     |     |     | TableA2: | PearsonCorrelationMatrix |     |     |     |     |
| --- | --- | --- | -------- | ------------------------ | --- | --- | --- | --- |
ThistablereportsthePearsoncorrelationmatrixofthemainvariablesusedinthispaper. DetailedvariabledefinitionsareprovidedinTableA1intheAppendix.
|     | Non-Answer | Loss |     | Break | NegEps | Ncskew | Duvol | Fraction |
| --- | ---------- | ---- | --- | ----- | ------ | ------ | ----- | -------- |
Electronic copy available at: https://ssrn.com/abstract=4167782
| Non-Answer | 1.00 |     |     |     |     |     |     |     |
| ---------- | ---- | --- | --- | --- | --- | --- | --- | --- |
0.06∗∗∗
| Loss     |         | 1.00     |     |         |         |         |         |      |
| -------- | ------- | -------- | --- | ------- | ------- | ------- | ------- | ---- |
|          | 0.01∗∗  | -0.02∗∗∗ |     |         |         |         |         |      |
| Break    |         |          |     | 1.00    |         |         |         |      |
| NegEps   | -0.01∗  | 0.11∗∗∗  |     | 0.17∗∗∗ | 1.00    |         |         |      |
|          | 0.01∗∗∗ | -0.01∗∗∗ |     |         | 0.08∗∗∗ |         |         |      |
| Ncskew   |         |          |     | 0.00    |         | 1.00    |         |      |
| Duvol    | 0.01∗∗  | -0.01∗∗∗ |     | 0.01∗∗∗ | 0.07∗∗∗ | 0.92∗∗∗ | 1.00    |      |
|          | 0.03∗∗∗ | 0.02∗∗∗  |     | 0.01∗   | 0.03∗∗∗ | 0.02∗∗∗ | 0.02∗∗∗ |      |
| Fraction |         |          |     |         |         |         |         | 1.00 |
Non-Answer Size Age Leverage Roa Mtb StateHold InstHold Analyst
| Non-Answer | 1.00 |     |     |     |     |     |     |     |
| ---------- | ---- | --- | --- | --- | --- | --- | --- | --- |
-0.06∗∗∗
| 45 Size   |          | 1.00    |          |          |          |         |      |     |
| --------- | -------- | ------- | -------- | -------- | -------- | ------- | ---- | --- |
| Age       | 0.02∗∗∗  | 0.42∗∗∗ | 1.00     |          |          |         |      |     |
|           | 0.04∗∗∗  | 0.49∗∗∗ | 0.41∗∗∗  |          |          |         |      |     |
| Leverage  |          |         |          | 1.00     |          |         |      |     |
| Roa       | -0.07∗∗∗ | -0.01∗∗ | -0.22∗∗∗ | -0.34∗∗∗ | 1.00     |         |      |     |
|           | -0.07∗∗∗ | 0.57∗∗∗ | 0.10∗∗∗  | 0.33∗∗∗  | -0.15∗∗∗ |         |      |     |
| Mtb       |          |         |          |          |          | 1.00    |      |     |
|           |          | 0.14∗∗∗ | 0.01∗∗∗  | 0.08∗∗∗  |          | 0.13∗∗∗ |      |     |
| StateHold | -0.00    |         |          |          | 0.00     |         | 1.00 |     |
InstHold -0.03∗∗∗ 0.23∗∗∗ 0.13∗∗∗ 0.05∗∗∗ 0.15∗∗∗ -0.13∗∗∗ -0.01∗∗ 1.00
-0.11∗∗∗ 0.31∗∗∗ -0.13∗∗∗ -0.07∗∗∗ 0.35∗∗∗ -0.08∗∗∗ 0.02∗∗∗ 0.46∗∗∗
| Analyst    |            |           |     |          |         |         |        | 1.00     |
| ---------- | ---------- | --------- | --- | -------- | ------- | ------- | ------ | -------- |
|            | Non-Answer | ReplyTime |     | Question | User    | Tone-A  | Tone-Q | No-Reply |
| Non-Answer | 1.00       |           |     |          |         |         |        |          |
| ReplyTime  | 0.06∗∗∗    | 1.00      |     |          |         |         |        |          |
|            | -0.09∗∗∗   | -0.23∗∗∗  |     |          |         |         |        |          |
| Question   |            |           |     | 1.00     |         |         |        |          |
| User       | -0.07∗∗∗   | -0.22∗∗∗  |     | 0.94∗∗∗  | 1.00    |         |        |          |
|            | -0.07∗∗∗   | -0.05∗∗∗  |     | 0.03∗∗∗  | 0.03∗∗∗ |         |        |          |
| Tone-A     |            |           |     |          |         | 1.00    |        |          |
|            | -0.07∗∗∗   | -0.01∗∗∗  |     | 0.03∗∗∗  | 0.01∗∗∗ | 0.27∗∗∗ |        |          |
Tone-Q 1.00
No-Reply -0.14∗∗∗ 0.06∗∗∗ -0.02∗∗∗ -0.02∗∗∗ -0.25∗∗∗ -0.03∗∗∗ 1.00

B Details of Non-Answers
(a) “EasyIR”Platform
(b) “E-interaction”Platform
FigureB1: TwoInteractiveOnlinePlatforms
This figure shows the screenshots of the two interactive online platforms in China. The “Easy IR”
platform is launched by the Shenzhen Stock Exchange. The “E-interaction” platform is launched by
theShanghaiStockExchange.
46
Electronic copy available at: https://ssrn.com/abstract=4167782

(a) Q&AOne
(b) Q&ATwo
(c) Q&AThree
(d) StockPrices(yuan)
FigureB2: AnExampleofNon-Answer
This is an example of non-answers and stock responses of the firm Beijing Baination Pictures
Co.,Ltd(stockcode: 300291).
47
Electronic copy available at: https://ssrn.com/abstract=4167782

TableB1: KeyPatternstoCategorizeNon-Answers
Groups Subtypes TextualPatterns(Chinese) TextualPatterns(English,brief)
(|尚|暂|暂时|目前|还).*(不能|无法|没法).*(回答|回复|作答|披露|预估|
notknown/decided
NotAvailable Unknown 预判|预计|估计|核算|判断|获得|获知|确定|明确|知晓|得到|清楚) cannotpredict/know/get
(|尚|暂|暂时|目前|还).*(没有|不知|未知|无).*(数据|具体|相关|有关) nodata/detail/information
Electronic copy available at: https://ssrn.com/abstract=4167782
(根据|视|结合).*(市场|公司|实际|客户|具体|自身).*(情况|需求|规划|业 dependonsituation/demand/plan/change
|     |     | 务|变化) | stillinprogress |
| --- | --- | ----- | --------------- |
Ambiguous
(正在|尚在|加紧|积极|持续).*(推进|进行|建设|落实|关注)
doasearlyaspossible
(尽快|适时推出)
NotSure
|     |     | (存在|有).*不确定性 | uncertain/Maybe             |
| --- | --- | ------------ | --------------------------- |
|     |     | 不排除.*可能性     | cannotruleoutthepossibility |
Uncertain
|     |     | 以.*(公告|指定|官网).*为准    | seefutureannouncements |
| --- | --- | -------------------- | ---------------------- |
|     |     | (需要|有待|待).*(审议|确认|定) | needtobeconfirmed      |
(不便|不属于|不在|不予).*(披露|透露|回复|回答|评价|公开信息|公告).*(| notindisclosurerequirements
范围|范畴|内容)
48 Refuse
(按|按照|根据|遵守).*(证监会|上交所|深交所|规定|法律|法规|要求).*(回 onlyissueaccordingtoregulations
答|回复|作答|披露|公告)
|     |     | (保密|机密|不可描述|敏感信息) | secret/Sensitiveinformation |
| --- | --- | ----------------- | --------------------------- |
Secret
| CannotDisclose |     | (不可|不允许)(回答|回复|作答|披露) | notallowedtotell |
| -------------- | --- | --------------------- | ---------------- |
(|非常|十分)(感谢|多谢|谢谢|欢迎)(|您|你).*(|对)(|公司|企业)(|的).*(意见 thanks for your opin-
Irrelevant
|     |     | |建议|批评|关注|支持|理解)                        | ion/understanding/support |
| --- | --- | --------------------------------------- | ------------------------- |
|     |     | (多次|较多|之前|以前|前述|前面|同类|相关|刚有|重复|类似|上一条|上 | frequentlyasked           |
|     |     | 条|此前).*(问题|提问|回复|回答|答复)                 | alreadyanswered           |
Repeat
|     |     | 已(|经)(回复|回答|作答|答复) | thesameasotherreplies |
| --- | --- | ------------------ | --------------------- |
回复同上
AlreadyDisclosed
|     |        | (公告|年报|年度报告|季报|季度报|季度报告|半年报|预告|定期报告|指 | annual/seasonalreport       |
| --- | ------ | ------------------------------------- | --------------------------- |
|     | Report | 定.*媒体|指定.*平台)                         | announcements/advancenotice |
specifiedmedia/platform
| Others | Others | Non-answerrepliesthatarenotincludedinthecategoriesabove |     |
| ------ | ------ | ------------------------------------------------------- | --- |

FigureB1: Non-AnswersbyReplyTypes
Thisfigurepresentstheproportionofninecategoriesofnon-answerrepliesbyyearfrom2010to2020.
Non-answerrepliesaredetectedaccordingtoouralgorithmintroducedinSection3.2. Detaileddescrip-
tionsofeachcategoryareprovidedinAppendixTableB1.
49
Electronic copy available at: https://ssrn.com/abstract=4167782

TableB2: KeyPatternstoCategorizeQuestions
Groups Subtypes TextualPatterns(Chinese) TextualPatterns(English,brief)
M&A (并购|收购|兼并|重组) M&A,acquisition,merger,restructuring
Financing&Investment Financing (融资|再融资|增发|定增|定向|上市|质押|募集|可转债|配股) financing,refinancing,(private)additionalissuance,IPO,pledge,raisingcapital,convertiblebonds,allottedshares
Investment (投资|入股|参股) investment,investinshares,participateinshares
Cash (现金|现金流|资金|钱) cash,cashflow,fund,money
Bank (银行|贷款|利息) bank,loan,interestrate
R&D (研发|科技|核心|创新|自主|独立|专利|技术|高新) R&D,technology,core,innovation,independent,patent,high-tech
Production (生产|产品|业务|产能|设备|投产|停产|制造|采购) production,product,business,capacity,equipment,commissioning,discontinued,manufacturing,procurement
Operation Operation (经营|营业|运营|业绩|订单|主营|主业|主营业务) operation,performance,order,mainbusiness
Cooperation (合作|产业链|合作伙伴|供应|对手|龙头|同行业) cooperation,industrychain,partner,supply,competitor,leader,peer
Customer (用户|顾客|客户|消费|投诉) user,customer,consumption,complaint
Cost (费用|成本) expense,cost
Revenue (电商|销售|销量|营收|盈利|利润|净利润|毛利率|毛利|亏损) e-commerce,sales,revenue,(net,gross)profit,grossmargin,loss
Competition (竞争力|优势|效益|市场占有率) competitiveness,advantage,efficiency,marketshare
Trade (停牌|复牌|解禁|退市|复盘|ST) suspension,resumption,lifting,delisting,ST
StockMarket Stock (股价|市值|股票|估值|回报|收益) stockprice,marketvalue,stock,payoff,return
Management (增持|减持|回购|转股|送股|高送转|员工持股|股权激励) shareholdingincrease/decrease,repurchase,swapshares,bonusshares,highbonustransfers,employeeshareholding,equityincentives
Market (大盘|牛市|熊市) index,bull,bear
Manager (高管|管理层|高层|总经理|董事长) executive,management,senior/generalmanager,chairman
Governance Employee (员工|人员|团队) employee,personnel,team
Shareholder (股东|投资者|散户|小股民|股东大会) shareholders,investors,retail/smallinvestors，shareholders’meeting
Governance (利益输送|圈钱|套现) tunneling,misappropriation,cashout
Ownership (控股|股权|持股)”) holding,equity,shareholding
Procedure (保荐|审批|中标|批文) sponsor,winningthebid,approval
Compliance Supervision (证监会|监管|调研|深交所|上交所|合规) CSRC,regulation,research,SZSE,SSE,compliance
Breach (违约|官司|法律)”) breachofcontract,Lawsuit,law
Infraction (欺骗|虚假|隐瞒|违规|违法|泄密) deception,false,concealment,violation,illegal,divulge
Announcement (报告|年报|年度报告|季报|季度报|季度报告|半年报|中报|预告|定期报告) announcement,annual/semi-annual/quarterlyreport,forecast,periodicreport
Disclosure
Disclosure (披露|报告|公开|内幕) disclosure,report,public,insiderinformation
Others Others Otherquestionsthatareoutoftheabovegroups
Electronic
copy
available
at:
https://ssrn.com/abstract=4167782
50

FigureB2: Non-AnswersbyQuestionTypes
Thisfigurepresentstheproportionofsevencategoriesofnon-answerrepliesbyquestiontypesforeach
yearfrom2010to2020. DetaileddescriptionsofeachcategoryareprovidedinAppendixTableB2.
51
Electronic copy available at: https://ssrn.com/abstract=4167782

| C Robustness | Checks |     |     |
| ------------ | ------ | --- | --- |
TableC1: PlaceboTests
This table reports the results from placebo tests. In the first placebo test in Panel A, Q&A pairs are
randomized within a given day to generate the fictitious non-answer rate. In the second placebo test
in Panel B, non-answer rates for different firms are randomized within a given period (year-quarter)
across firms. For each placebo test, we reestimate the results from Tables 4 to 5 with the randomized
samples. Theaveragevalueofcoefficientestimatesonthenon-answerratefrom500trials,togetherwith
t-statisticsandp-valuesfromthet-testforthemeanarepresentedforeachoutcomevariable. Detailed
variable definitions are provided in Table A1 in Appendix. The quarterly firm-time panel spans from
2010to2020. ***,**,and*denotesignificanceatthe1%,5%,and10%levels,respectively.
PanelA:RandomNon-AnswerDatewithinPeriodattheQ&ALevel
|          | Mean   | t-stat | p-value |
| -------- | ------ | ------ | ------- |
| Loss     | 0.000  | 0.874  | 0.382   |
| Break    | -0.000 | -1.179 | 0.239   |
| NegEps   | 0.000  | 0.577  | 0.564   |
| Ncskew   | 0.001  | 0.895  | 0.371   |
| Duvol    | 0.001  | 1.395  | 0.164   |
| Fraction | 0.000  | 0.441  | 0.660   |
PanelB:RandomNon-AnswerCompanywithinPeriodattheFirm-TimeLevel
|          | Mean   | t-stat | p-value |
| -------- | ------ | ------ | ------- |
| Loss     | -0.000 | -0.037 | 0.970   |
| Break    | -0.000 | -0.885 | 0.377   |
| NegEps   | -0.001 | -1.426 | 0.154   |
| Ncskew   | 0.001  | 1.261  | 0.208   |
| Duvol    | 0.001  | 1.340  | 0.181   |
| Fraction | 0.000  | 0.331  | 0.740   |
52
Electronic copy available at: https://ssrn.com/abstract=4167782

|     |     | TableC2: | HeckmanSelectionModel |     |     |     |     |
| --- | --- | -------- | --------------------- | --- | --- | --- | --- |
This table reports the results from the Hackman selection model. IfAnswered is a dummy variable that
equalsone if thefirm is askedand answers anyquestion in a givenquarter and zerootherwise. IMRis
the inverse Mills ratio estimated in the first stage. Detailed variable definitions are provided in Table
A1 in Appendix. The full sample is used to estimate the two-stage Heckman selection model. All
regressionsincludeyear-quarterandfirmfixedeffects. Thequarterlyfirm-timepanelspansfrom2010
to2020. Robustt-statisticsclusteredatthefirmlevelarereportedinparentheses. ***,**,and*denote
significanceatthe1%,5%,and10%levels,respectively.
|     | FirstStep  |      | BadNews |        | StockPriceCrashRisk |       |          |
| --- | ---------- | ---- | ------- | ------ | ------------------- | ----- | -------- |
|     | (1)        | (2)  | (3)     | (4)    | (5)                 | (6)   | (7)      |
|     | IfAnswered | Loss | Break   | AbnEps | Ncskew              | Duvol | Fraction |
Non-Answer 0.014∗ 0.015∗∗ 0.047∗∗∗ 0.107∗∗∗ 0.063∗∗∗ 0.005∗∗∗
|     |     | (1.91) | (2.57) | (3.54) | (3.50) | (3.27) | (3.67) |
| --- | --- | ------ | ------ | ------ | ------ | ------ | ------ |
Size -0.184∗∗∗ -0.038∗∗∗ -0.002 0.073∗∗∗ 0.303∗∗∗ 0.210∗∗∗ -0.002∗∗∗
|     | (-5.87) | (-6.32) | (-0.82) | (5.47) | (12.01) | (12.47) | (-2.69) |
| --- | ------- | ------- | ------- | ------ | ------- | ------- | ------- |
-0.091∗∗∗ 0.012∗∗∗ 0.007∗∗∗ -0.136∗∗∗ -0.462∗∗∗ -0.362∗∗∗ -0.004∗∗∗
Age
|          | (-3.57)  | (3.03)    | (3.31)   | (-12.59)  | (-15.81) | (-18.34) | (-5.43)   |
| -------- | -------- | --------- | -------- | --------- | -------- | -------- | --------- |
|          |          | 0.219∗∗∗  | 0.074∗∗∗ |           | -0.148∗  |          | 0.007∗∗   |
| Leverage | -0.190   |           |          | 0.000     |          | -0.061   |           |
|          | (-1.55)  | (10.52)   | (7.66)   | (0.00)    | (-1.85)  | (-1.16)  | (2.53)    |
|          | 2.115∗∗∗ | -2.297∗∗∗ | 3.257∗∗∗ | -1.341∗∗∗ |          |          | -0.053∗∗∗ |
| Roa      |          |           |          |           | -0.082   | 0.093    |           |
|          | (4.83)   | (-36.29)  | (58.08)  | (-9.67)   | (-0.43)  | (0.75)   | (-5.55)   |
Mtb 0.711∗∗∗ 0.070∗∗∗ 0.115∗∗∗ -0.098∗∗ -1.942∗∗∗ -1.334∗∗∗ -0.014∗∗∗
|           | (5.24)  | (4.74)    | (15.16)   | (-2.40)  | (-26.76)  | (-27.73)  | (-5.97)   |
| --------- | ------- | --------- | --------- | -------- | --------- | --------- | --------- |
| StateHold | 0.044   | -0.070∗∗∗ | -0.015    | -0.039   | 0.238∗∗   | 0.104     | 0.006∗    |
|           | (0.27)  | (-2.98)   | (-1.58)   | (-0.95)  | (2.13)    | (1.44)    | (1.92)    |
|           |         |           | 0.113∗∗∗  | 0.675∗∗∗ | 1.536∗∗∗  | 0.943∗∗∗  | 0.053∗∗∗  |
| InstHold  | -0.035  | 0.004     |           |          |           |           |           |
|           | (-0.10) | (0.12)    | (5.84)    | (10.23)  | (9.19)    | (8.73)    | (8.67)    |
|           |         | -0.038∗∗∗ | -0.016∗∗∗ |          | -0.044∗∗∗ | -0.036∗∗∗ | -0.001∗∗∗ |
| Analyst   | 0.026   |           |           | -0.003   |           |           |           |
|           | (1.10)  | (-15.97)  | (-13.26)  | (-0.74)  | (-4.04)   | (-5.22)   | (-3.36)   |
0.000∗∗∗
| ReplyTime |     |        | -0.000  | 0.000  | 0.000  | 0.000  | -0.000  |
| --------- | --- | ------ | ------- | ------ | ------ | ------ | ------- |
|           |     | (3.00) | (-0.46) | (0.97) | (0.66) | (0.15) | (-0.74) |
Question 0.518∗∗∗ 0.011∗∗ -0.005∗ 0.019∗∗ 0.034∗ 0.021∗ -0.001∗∗
|                | (14.41)  | (2.56)    | (-1.76) | (2.54)    | (1.81)    | (1.84)    | (-2.06) |
| -------------- | -------- | --------- | ------- | --------- | --------- | --------- | ------- |
| User           | 0.203∗∗∗ | -0.001    | -0.001  | 0.012     | 0.009     | 0.009     | 0.001∗  |
|                | (4.93)   | (-0.24)   | (-0.28) | (1.48)    | (0.43)    | (0.72)    | (1.90)  |
|                |          | -0.011∗∗  | 0.008∗∗ |           | -0.041∗   |           |         |
| Tone-A         |          |           |         | 0.005     |           | -0.023    | 0.000   |
|                |          | (-2.18)   | (1.97)  | (0.60)    | (-1.91)   | (-1.62)   | (0.42)  |
|                | 0.134∗∗∗ | -0.016∗∗∗ |         | -0.018∗∗∗ | -0.086∗∗∗ | -0.044∗∗∗ |         |
| Tone-Q         |          |           | 0.006   |           |           |           | -0.001  |
|                | (5.40)   | (-3.30)   | (1.42)  | (-2.78)   | (-4.30)   | (-3.44)   | (-0.64) |
| No-Reply       |          | 0.010     | 0.010   | 0.016     | 0.072     | 0.027     | 0.004∗∗ |
|                |          | (0.92)    | (1.33)  | (0.50)    | (1.48)    | (0.89)    | (2.11)  |
| IMR            |          | 0.042∗∗   | -0.024∗ | 0.113∗∗∗  | 0.045     | 0.048     | 0.001   |
|                |          | (1.97)    | (-1.66) | (2.77)    | (0.48)    | (0.79)    | (0.15)  |
| FirmFE         | N        | Y         | Y       | Y         | Y         | Y         | Y       |
| Year-QuarterFE | N        | Y         | Y       | Y         | Y         | Y         | Y       |
| Obs.           | 101,610  | 87,105    | 87,105  | 84,937    | 80,502    | 81,618    | 81,998  |
| AdjustedR2     |          | 0.35      | 0.57    | 0.44      | 0.21      | 0.24      | 0.13    |
53
Electronic copy available at: https://ssrn.com/abstract=4167782

TableC3: AlternativeSpecifications
Thistablereportstherobustresultsofthemainfindingsunderalternativespecifications. PanelAreports
the results from tests with the industry by time (year-quarter) fixed effects. Panel B reports the tests
basedonanalternativenon-answermeasure. Non-Answer2istherankofinformationdisclosurequality
issuedbythetwoexchangesinChina. Ahigherrankindicatesbetterqualityofinformationdisclosure.
PanelCreportsthetestsaftercontrollingadditionalvariablesoncorporategovernance. Controlvariables
in the baseline tests are included. Detailed variable definitions are provided in Table A1 in Appendix.
Coefficients on control variables are not reported for the sake of brevity. All regressions include year-
quarterandfirmfixedeffects. Thequarterlyfirm-timepanelspansfrom2010to2020. Robustt-statistics
clusteredatthefirmlevelarereportedinparentheses. ***,**,and*denotesignificanceatthe1%,5%,
and10%levels,respectively.
PanelA:AlternativeFixedEffects
|     |      | BadNews |        | StockPriceCrashRisk |       |          |
| --- | ---- | ------- | ------ | ------------------- | ----- | -------- |
|     | (1)  | (2)     | (3)    | (4)                 | (5)   | (6)      |
|     | Loss | Break   | NegEps | Ncskew              | Duvol | Fraction |
Non-Answer 0.015∗∗ 0.013∗∗ 0.048∗∗∗ 0.104∗∗∗ 0.058∗∗∗ 0.006∗∗∗
|                 | (1.98) | (2.35) | (3.48) | (3.41) | (3.02) | (3.96) |
| --------------- | ------ | ------ | ------ | ------ | ------ | ------ |
| Controls        | Y      | Y      | Y      | Y      | Y      | Y      |
| FirmFE          | Y      | Y      | Y      | Y      | Y      | Y      |
| Industry-TimeFE | Y      | Y      | Y      | Y      | Y      | Y      |
| Obs.            | 87,084 | 87,084 | 84,915 | 80,477 | 81,594 | 81,974 |
AdjustedR2
|     | 0.35 | 0.58 | 0.45 | 0.22 | 0.26 | 0.14 |
| --- | ---- | ---- | ---- | ---- | ---- | ---- |
PanelB:AlternativeNon-AnswerMeasure
|     |           | BadNews   |           | StockPriceCrashRisk |           |           |
| --- | --------- | --------- | --------- | ------------------- | --------- | --------- |
|     | (1)       | (2)       | (3)       | (4)                 | (5)       | (6)       |
|     | Loss      | Break     | NegEps    | Ncskew              | Duvol     | Fraction  |
|     | -0.060∗∗∗ | -0.008∗∗∗ | -0.053∗∗∗ | -0.095∗∗∗           | -0.060∗∗∗ | -0.004∗∗∗ |
Non-Answer2
|                | (-16.60) | (-5.15) | (-7.44) | (-5.98) | (-5.75) | (-8.39) |
| -------------- | -------- | ------- | ------- | ------- | ------- | ------- |
| Controls       | Y        | Y       | Y       | Y       | Y       | Y       |
| FirmFE         | Y        | Y       | Y       | Y       | Y       | Y       |
| Year-QuarterFE | Y        | Y       | Y       | Y       | Y       | Y       |
| Obs.           | 72,649   | 72,649  | 70,910  | 66,663  | 67,664  | 68,032  |
| AdjustedR2     | 0.36     | 0.59    | 0.44    | 0.23    | 0.26    | 0.13    |
PanelC:AdditionalControlVariables
|     |      | BadNews |        | StockPriceCrashRisk |       |          |
| --- | ---- | ------- | ------ | ------------------- | ----- | -------- |
|     | (1)  | (2)     | (3)    | (4)                 | (5)   | (6)      |
|     | Loss | Break   | NegEps | Ncskew              | Duvol | Fraction |
Non-Answer 0.014∗ 0.014∗∗ 0.046∗∗∗ 0.108∗∗∗ 0.064∗∗∗ 0.005∗∗∗
|             | (1.92)    | (2.49)  | (3.48)  | (3.54)   | (3.32)   | (3.70) |
| ----------- | --------- | ------- | ------- | -------- | -------- | ------ |
| ManagerHold | -0.055∗∗∗ | -0.006  | 0.118∗∗ | 0.277∗∗∗ | 0.219∗∗∗ | 0.002  |
|             | (-2.63)   | (-0.63) | (2.57)  | (2.58)   | (3.15)   | (0.89) |
| Dual        | 0.005     | -0.002  | 0.007   | -0.032   | -0.016   | 0.000  |
|             | (0.81)    | (-0.72) | (0.60)  | (-1.26)  | (-0.95)  | (0.55) |
0.182∗∗
| IndepManager   | -0.023  | 0.016  |         | -0.132  | -0.053  | 0.007  |
| -------------- | ------- | ------ | ------- | ------- | ------- | ------ |
|                | (-0.61) | (0.90) | (2.46)  | (-0.78) | (-0.48) | (1.22) |
| ManagerSalary  | 0.030   | 0.003  | 0.098∗∗ | 0.032   | 0.003   | 0.000  |
|                | (1.24)  | (0.32) | (2.15)  | (0.32)  | (0.05)  | (0.11) |
| Controls       | Y       | Y      | Y       | Y       | Y       | Y      |
| FirmFE         | Y       | Y      | Y       | Y       | Y       | Y      |
| Year-QuarterFE | Y       | Y      | Y       | Y       | Y       | Y      |
| Obs.           | 86,996  | 86,996 | 84,832  | 80,399  | 81,515  | 81,893 |
| AdjustedR2     | 0.35    | 0.57   | 0.44    | 0.21    | 0.24    | 0.13   |
54
Electronic copy available at: https://ssrn.com/abstract=4167782