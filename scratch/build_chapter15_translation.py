# -*- coding: utf-8 -*-
import json

rows = [
    {
        "type": "title",
        "en": "# CHAPTER 15. STAY OR RELOCATE: THE ROLES OF NETWORKS AFTER THE GREAT EAST JAPAN EARTHQUAKE*",
        "ko": "# 제15장: 잔류할 것인가 이주할 것인가: 동일본 대지진 이후 네트워크의 역할*"
    },
    {
        "type": "meta",
        "en": "**Young-Jun Lee**<sup>1</sup>, **Hiroaki Sugiura**<sup>2</sup>, **Ingrida Gečienė**<sup>3</sup>  \n<sup>1</sup> *Hirosaki University, Hirosaki, Aomori, Japan*  \n<sup>2</sup> *Aichi University, Nagoya, Japan*  \n<sup>3</sup> *Lithuanian Social Research Centre, Institute of Social Innovations, Vilnius, Lithuania*",
        "ko": "**이영준(Young-Jun Lee)**<sup>1</sup>, **스기우라 히로아키(Hiroaki Sugiura)**<sup>2</sup>, **잉그리다 게치에네(Ingrida Gečienė)**<sup>3</sup>  \n<sup>1</sup> *히로사키 대학교(Hirosaki University), 아오모리현 히로사키, 일본*  \n<sup>2</sup> *아이치 대학교(Aichi University), 나고야, 일본*  \n<sup>3</sup> *리투아니아 사회연구센터 사회혁신연구소(Lithuanian Social Research Centre, Institute of Social Innovations), 빌뉴스, 리투아니아*"
    },
    {
        "type": "meta",
        "en": "*Social Network Analysis of Disaster Response, Recovery, and Adaptation.* http://dx.doi.org/10.1016/B978-0-12-805196-2.00015-7  \nCopyright © 2017 Elsevier Inc. All rights reserved.",
        "ko": "*Social Network Analysis of Disaster Response, Recovery, and Adaptation.* http://dx.doi.org/10.1016/B978-0-12-805196-2.00015-7  \nCopyright © 2017 Elsevier Inc. All rights reserved."
    },
    {
        "type": "meta",
        "en": "*\\*This chapter is a modified and extended version of Lee and Sugiura (2014) in association with Ingrida Gečienė.*",
        "ko": "*\\*본 장은 잉그리다 게치에네(Ingrida Gečienė)와의 공동 작업을 통해 Lee와 Sugiura(2014)의 연구를 수정 및 확장한 버전이다.*"
    },
    {
        "type": "h2",
        "en": "## CHAPTER OUTLINE",
        "ko": "## CHAPTER OUTLINE (장 목차)"
    },
    {
        "type": "p",
        "en": "- **Introduction**\n- **Theoretical Framework**\n  - Migration Decisions Under Normal Circumstances\n  - Decisions in Disaster-Induced Displacement\n  - Social Networks and Disaster-Induced Migration\n  - Social Networks in Japan\n- **A Model of Local-Specific Capital in Disaster-Induced Migration**\n- **Site and Sample**\n- **Results**\n- **Conclusions**",
        "ko": "- **서론 (Introduction)**\n- **이론적 프레임워크 (Theoretical Framework)**\n  - 평상시 이주 의사결정 (Migration Decisions Under Normal Circumstances)\n  - 재난 유발 실향에서의 의사결정 (Decisions in Disaster-Induced Displacement)\n  - 사회연결망과 재난 유발 이주 (Social Networks and Disaster-Induced Migration)\n  - 일본의 사회연결망 (Social Networks in Japan)\n- **재난 유발 이주에서의 장소특수적 자본 모형 (A Model of Local-Specific Capital in Disaster-Induced Migration)**\n- **조사 지역 및 표본 (Site and Sample)**\n- **실증 분석 결과 (Results)**\n- **결론 (Conclusions)**"
    },
    {
        "type": "h2",
        "en": "## INTRODUCTION",
        "ko": "## INTRODUCTION (서론)"
    },
    {
        "type": "p",
        "en": "The March 2011 Great East Japan earthquake took 15,883 lives in Japan and left 2671 people still reported missing (Reconstruction Agency, June 2013). In the three most-stricken prefectures of Iwate, Miyagi, and Fukushima, more than 131,000 persons have relocated to other prefectures within one year following the disaster. Nearly 10% of the population were displaced from coastal areas of these prefectures since the disaster. See Fig. 15.1 for the map of Japan.",
        "ko": "2011년 3월 발생한 동일본 대지진은 일본에서 15,883명의 목숨을 앗아갔으며, 2,671명이 여전히 실종 상태로 보고되었다(일본 부흥청[Reconstruction Agency], 2013년 6월). 가장 큰 피해를 입은 이와테, 미야기, 후쿠시마 3개 현에서는 재난 발생 후 1년 이내에 131,000명 이상이 다른 현으로 이주하였다. 재난 이후 이들 현의 해안 지역 인구의 거의 10%가 거주지를 떠나 실향(displaced)하였다. 일본 지도는 그림 15.1(Fig. 15.1)을 참조하라."
    },
    {
        "type": "figure",
        "en": "![FIGURE 15.1: The maps of Japan and Noda village, Iwate prefecture](image-46.png)",
        "ko": "![그림 15.1: 일본 지도 및 이와테현 노다촌(Noda village) 위치 지도](image-46.png)"
    },
    {
        "type": "p",
        "en": "The main concern of this chapter is population migration associated with the disaster and the role of networks therein, but our original concern was prior continuous population outflow from rural areas. Because the Great East Japan earthquake struck depopulating rural areas, population decrease was accelerated and became a matter of the highest urgency in rural areas. The Great Earthquake revealed the inconsistencies in economies between urban and rural areas and may widen interregional economic gaps.",
        "ko": "본 장의 주된 관심사는 재난과 관련된 인구 이동 및 그 안에서의 네트워크의 역할이지만, 우리의 본래 문제의식은 이전부터 지속되어 온 농어촌 지역의 인구 유출이었다. 동일본 대지진이 이미 인구가 감소하고 있던 농어촌 지역을 강타함에 따라 인구 감소가 가속화되었고 이는 농어촌 지역에서 가장 시급한 현안이 되었다. 대지진은 도시와 농어촌 지역 간의 경제적 불일치(inconsistencies)를 드러냈으며, 지역 간 경제 격차를 더욱 확대시킬 수 있다."
    },
    {
        "type": "p",
        "en": "Fig. 15.2 shows the net out-migration from Noda village, Iwate prefecture, as a percentage of the village population of 2014[^1] (see Fig. 15.1 for the location of Noda village). As we introduce later, Noda is a typical costal village in northern Japan. The population in Noda began to decrease in the 1970s and is consistently declining at a rate of approximately 0.9%. When the Great Earthquake hit the village in 2011, a net total of 2.3% of the population migrated out of the village. Although some migrants returned to the village within one or two years following the earthquake, the net population outflow has not stopped.[^2]",
        "ko": "그림 15.2(Fig. 15.2)는 2014년 마을 인구 대비 비율(%)로 나타낸 이와테현 노다촌(Noda village)의 순전출(net out-migration) 추이를 보여준다[^1](노다촌의 위치는 그림 15.1 참조). 뒤에서 소개하겠지만, 노다는 일본 북부의 전형적인 해안 촌락(coastal village)이다. 노다의 인구는 1970년대에 감소하기 시작하여 약 0.9%의 비율로 꾸준히 줄어들고 있다. 2011년 대지진이 마을을 강타했을 때 전체 인구의 순계 2.3%가 마을 밖으로 이주하였다. 지진 후 1~2년 이내에 일부 이주자들이 마을로 돌아오기도 했으나, 순인구 유출은 멈추지 않았다.[^2]"
    },
    {
        "type": "p",
        "en": "Population in rural Japan has been declining since the growth era of the 1960s. Substantial numbers have migrated to metropolitan areas to fill demands for labor in manufacturing. Not surprisingly, consumption, production, and birth rates in rural areas decline following out-migration of the younger population. Deprived of their economic force, many rural areas are becoming economically unsustainable. Making matters worse, persons younger than 29 years of age account for 55% of the net migration out of the three prefectures most stricken by the 2011 earthquake, according to the Report on Internal Migration in Japan in 2013 (Statistics Bureau). Population outflow is impeding authorities’ efforts to restore sustainable areas through reconstruction.",
        "ko": "일본 농촌 지역의 인구는 1960년대 고도성장기 이후 계속 감소해 왔다. 상당수의 인구가 제조업의 노동 수요를 채우기 위해 대도시권으로 이주하였다. 당연히 젊은 인구의 유출에 따라 농촌 지역의 소비, 생산 및 출산율이 하락한다. 경제적 원동력을 상실한 많은 농촌 지역은 경제적으로 지속 불가능한 상태가 되어가고 있다. 설상가상으로, 2013년 일본 주민기본대장 인구이동보고(총무성 통계국)에 따르면 2011년 지진으로 가장 큰 피해를 입은 3개 현에서 순유출된 인구의 55%를 29세 이하 청년층이 차지하고 있다. 이러한 인구 유출은 재건을 통해 지속 가능한 지역을 복원하려는 당국의 노력을 저해하고 있다."
    },
    {
        "type": "p",
        "en": "Income differences that motivate people to move between regions still persist. Shioji (2001) examined whether the composition effect—i.e., migrants possess greater human capital than those who remain—accounts for interregional income differences in Japan. He finds that when this effect exists, migration from low- to high-income regions does not contribute to a convergence—contrary to a simple theoretical model. He showed that this effect demonstrated slow convergence, but its magnitude was small.",
        "ko": "사람들이 지역 간 이동을 하도록 동기를 부여하는 소득 격차는 여전히 지속되고 있다. 시오지(Shioji, 2001)는 '구성효과(composition effect)'—즉, 이주자가 잔류자보다 더 큰 인적자본을 보유한다는 점—가 일본의 지역 간 소득 격차를 설명하는지 검토하였다. 그는 이러한 효과가 존재할 경우 저소득 지역에서 고소득 지역으로의 이주가 단순한 이론 모형과는 반대로 소득 수렴(convergence)에 기여하지 않음을 발견하였다. 그는 이 효과가 느린 수렴을 나타내기는 하나 그 규모가 작음을 보여주었다."
    },
    {
        "type": "p",
        "en": "With regard to regional characteristics of Japan’s youth labor market, Ohta (2005) found that youth unemployment is higher in regions with few vacancies for the less educated, and workers commonly migrate elsewhere. He stressed the need for labor market policies to consider regional, economic, and social characteristics because interregional differences lead to differences in younger workers’ attitudes towards work. Abe and Tamada (2007) investigated regional patterns in employment of less-educated Japanese men and find that the employment–population ratio declined from 1990 to 2007. Interregional wage growth displayed a distinctive pattern during this period: wage growth was high in low-wage areas during the 1990s, but high in high-wage areas during the 2000s.",
        "ko": "일본 청년 노동시장의 지역적 특성과 관련하여, 오타(Ohta, 2005)는 저학력자를 위한 일자리가 적은 지역에서 청년 실업률이 더 높으며 노동자들이 흔히 타 지역으로 이주함을 발견하였다. 그는 지역 간 차이가 일에 대한 젊은 노동자들의 태도 차이로 이어지기 때문에 노동시장 정책이 지역적·경제적·사회적 특성을 고려할 필요가 있음을 강조하였다. 아베와 타마다(Abe & Tamada, 2007)는 저학력 일본 남성의 고용에서 나타나는 지역적 패턴을 조사하여 1990년부터 2007년까지 고용률(employment–population ratio)이 하락했음을 밝혀냈다. 이 기간 동안 지역 간 임금 상승률은 뚜렷한 패턴을 보였는데, 1990년대에는 저임금 지역에서 임금 상승이 높았던 반면, 2000년대에는 고임금 지역에서 임금 상승이 높게 나타났다."
    },
    {
        "type": "p",
        "en": "Drawing on the authors’ survey of Noda village in northern Japan’s Iwate Prefecture, this study clarifies factors determining respondents’ intention to relocate following the Great East Japan earthquake and highlights the role of social relationships and social networks. In this context, “intention to relocate” refers to the nature and extent of villagers’ motives to remain in or leave the village after the disaster. Focusing on characteristics of questionnaire respondents and people in their personal networks, we examine which population groups intended to remain in or leave the village.[^3]",
        "ko": "일본 북부 이와테현 노다촌에서 저자들이 직접 수행한 설문조사를 바탕으로, 본 연구는 동일본 대지진 이후 응답자의 이주 의향(intention to relocate)을 결정하는 요인을 규명하고 사회적 관계와 사회연결망의 역할을 조명한다. 이러한 맥락에서 '이주 의향'이란 재난 이후 마을에 남거나 떠나려는 주민들의 동기의 성격과 정도를 지칭한다. 설문 응답자의 특성과 그들의 개인적 네트워크 내 사람들의 특성에 초점을 맞추어, 우리는 어떠한 인구 집단이 마을에 남고자 했는지 또는 떠나고자 했는지를 검토한다.[^3]"
    },
    {
        "type": "figure",
        "en": "![FIGURE 15.2: The net out-migration from Noda village, Iwate prefecture (Source: Iwate Prefecture Report on Internal Migration)](image-47.png)",
        "ko": "![그림 15.2: 이와테현 노다촌의 순전출률 추이 (출처: 이와테현 인구이동보고서)](image-47.png)"
    },
    {
        "type": "h2",
        "en": "## THEORETICAL FRAMEWORK",
        "ko": "## THEORETICAL FRAMEWORK (이론적 프레임워크)"
    },
    {
        "type": "h3",
        "en": "### Migration Decisions Under Normal Circumstances",
        "ko": "### 평상시 이주 의사결정 (Migration Decisions Under Normal Circumstances)"
    },
    {
        "type": "p",
        "en": "Much of the early work on migration was influenced by two theoretical approaches: (1) neoclassical theory with its basic assumption that migration is triggered primarily by economic comparisons of relative benefits and costs, including financial and psychological (De Haas, 2010) and, (2) modernization theory that contrasted sending and receiving areas and proposed push factors of out-migration and pull factors of in-migration (Brettell, 2008).",
        "ko": "이주에 관한 초기 연구의 상당 부분은 두 가지 이론적 접근의 영향을 받았다: (1) 재정적·심리적 측면을 포함한 상대적 편익과 비용의 경제적 비교에 의해 이주가 주로 촉발된다고 기본 가정하는 신고전파 이론(neoclassical theory)(De Haas, 2010), 그리고 (2) 송출 지역과 유입 지역을 대비시키고 전출의 배출 요인(push factors)과 전입의 흡인 요인(pull factors)을 제시한 근대화 이론(modernization theory)(Brettell, 2008)이다."
    },
    {
        "type": "p",
        "en": "The basic model of neoclassical theory highlights that migration results from interregional wage differentials, distance between origin and destination, and labor market conditions such as the unemployment rate as factors determining migration. The seminal work of Sjaastad (1962) provides a theoretical framework for examining households’ decisions to relocate from a geographical area, defining the issue as their desire to maximize their net economic return on human capital. The compensating wage hypothesis (Harris & Todaro, 1970) assumes that the expected income is equalized across regions by internal migration. High-wage areas attract more workers than the available jobs until the wage rate falls to the level of surrounding lower-wage areas and internal migration ceases.",
        "ko": "신고전파 이론의 기본 모형은 이주를 결정하는 요인으로서 지역 간 임금 격차, 출발지와 목적지 간의 거리, 그리고 실업률과 같은 노동시장 조건으로부터 이주가 발생한다는 점을 부각한다. 스자스타드(Sjaastad, 1962)의 선구적 연구는 특정 지리적 영역에서 이주하려는 가구의 결정을 검토하기 위한 이론적 틀을 제공하며, 이 문제를 인적자본에 대한 순경제적 수익을 극대화하려는 욕구로 정의한다. 보상임금가설(compensating wage hypothesis)(Harris & Todaro, 1970)은 기대소득이 국내 이주를 통해 지역 간에 균등화된다고 가정한다. 고임금 지역은 가용 일자리보다 더 많은 노동자를 끌어들이고, 결국 임금률이 주변 저임금 지역 수준으로 하락하여 국내 이주가 중단될 때까지 이러한 과정이 지속된다."
    },
    {
        "type": "p",
        "en": "Roback (1982) analyzed how wages and land rents are determined in an equilibrium that various quantities of local amenities are given. This formulation of household migration follows the compensating differentials model of Rosen (1974) in which interregional wage differentials can persist and reflect the value of location-specific amenities. Location-specific amenities include natural attributes valued by households such as temperature, rainfall, and clean air. Clark and Cosgrave (1991) found evidence for persistence of interregional wage differentials, supporting the human capital model of Sjaastad (1962) and the hedonic model of Roback (1982). Local amenities are likely to affect wages significantly and negatively.",
        "ko": "로백(Roback, 1982)은 다양한 양의 지역 어메니티(local amenities)가 주어진 균형 상태에서 임금과 지대(land rents)가 어떻게 결정되는지 분석하였다. 가구 이주에 대한 이러한 정식화는 지역 간 임금 격차가 지속될 수 있으며 입지특수적 어메니티(location-specific amenities)의 가치를 반영한다는 로젠(Rosen, 1974)의 보상격차 모형(compensating differentials model)을 따른다. 입지특수적 어메니티에는 기온, 강수량, 청정한 공기 등 가구가 가치를 부여하는 자연적 속성이 포함된다. 클라크와 코스그레이브(Clark & Cosgrave, 1991)는 지역 간 임금 격차의 지속성에 대한 증거를 발견하여 스자스타드(1962)의 인적자본 모형과 로백(1982)의 헤도닉 모형(hedonic model)을 뒷받침하였다. 지역 어메니티는 임금에 유의미하고 부정적인(음의) 영향을 미치는 경향이 있다."
    },
    {
        "type": "p",
        "en": "However, this neoclassical approach has been subjected to criticism as it has been “viewed as mechanically reducing migration determinants, ignoring market imperfections, homogenizing migrants and migrant societies and being ahistorical and static” (Kurekova, 2011, p. 7). Also, it tends to view “migrants as atomistic, utility maximizing individuals, and tends to disregard other migration motives as well as migrants’ belonging to social groups such as households, families and communities” (De Haas, 2010). Further, it appeared that the linear relationship in the wages-migration tandem does not explain the facts that neither do the poorest individuals migrate nor do the poorest countries send the most labor (Faist, 2000).",
        "ko": "그러나 이러한 신고전파 접근법은 “이주 결정요인을 기계적으로 환원하고, 시장의 불완전성을 무시하며, 이주자와 이주 사회를 동질화하고, 비역사적이며 정태적인 것으로 간주된다”(Kurekova, 2011, p. 7)는 비판을 받아 왔다. 또한 이 접근법은 “이주자를 원자적이며 효용을 극대화하는 개인으로만 보는 경향이 있으며, 다른 이주 동기들뿐만 아니라 가구, 가족, 공동체와 같은 사회 집단에 대한 이주자의 소속감을 간과하는 경향이 있다”(De Haas, 2010). 나아가 임금-이주 연동의 선형 관계는 가장 가난한 개인이 이주하지도 않으며 최빈국이 가장 많은 노동력을 송출하지도 않는다는 사실을 설명하지 못하는 것으로 드러났다(Faist, 2000)."
    },
    {
        "type": "p",
        "en": "The other major theoretical approach explaining migration decision is modernization theory, which, according to Brettel, emerged from the rural-urban continuum model originally formulated by Redfield (1941), a model that opposed city and countryside and contrasted two distinct ways of life, one traditional and one modern (Brettell, 2008, p. 118). In comparison to the neoclassical approach, this theoretical framework proposes more factors for migration decision making—the so-called push and pull factors. Push factors include extraordinary natural phenomena, poor living standards, mechanized farming, unemployment, conflict, and war. Pull factors usually mirror push factors, and include higher incomes, better education, well-organized health care, urban facilities, and protection from conflicts or disasters. The modernization approach to migration was also criticized because of its inability to determine dominant factors (De Haas, 2010) and of the shortcomings of the equilibrium model of linear development with which modernization theory has been associated (Brettel, 2008).",
        "ko": "이주 결정을 설명하는 또 다른 주요 이론적 접근은 근대화 이론(modernization theory)인데, 브레텔(Brettell)에 따르면 이는 본래 레드필드(Redfield, 1941)가 정립한 농촌-도시 연속체 모형(rural-urban continuum model)에서 비롯되었으며, 이 모형은 도시와 농촌을 대립시키고 전통적 방식과 근대적 방식이라는 두 가지 구별되는 삶의 방식을 대비시켰다(Brettell, 2008, p. 118). 신고전파 접근법과 비교하여, 이 이론적 프레임워크는 이주 의사결정에 대해 더 많은 요인—이른바 배출 요인(push factors)과 흡인 요인(pull factors)—을 제시한다. 배출 요인에는 이례적인 자연현상, 열악한 생활 수준, 기계화된 농업, 실업, 분쟁 및 전쟁이 포함된다. 흡인 요인은 대개 배출 요인의 거울상으로서, 더 높은 소득, 더 나은 교육, 잘 조직된 의료 서비스, 도시 편의시설, 그리고 분쟁이나 재난으로부터의 보호를 포함한다. 이주에 대한 근대화 접근법 역시 지배적인 요인을 가려내지 못한다는 점(De Haas, 2010)과 근대화 이론이 결부되어 온 선형적 발전 균형 모형의 결함(Brettell, 2008) 때문에 비판을 받았다."
    },
    {
        "type": "p",
        "en": "Despite the critiques of both neoclassical and modernization theories, these approaches still prevail to frame discussions of why people migrate. The migration networks theoretical framework has responded to these criticisms to help explain how migration continues even when wage differentials or recruitment policies cease to exist due to changes in economic and public policies that serve to constrain or halt migration streams (Brettell, 2008; Kurekova, 2011).",
        "ko": "신고전파 이론과 근대화 이론 모두에 대한 비판에도 불구하고, 이러한 접근법들은 사람들이 왜 이주하는지에 관한 논의를 구성하는 데 여전히 지배적으로 쓰이고 있다. 이주 네트워크 이론 프레임워크(migration networks theoretical framework)는 이러한 비판에 응답하여, 이주 흐름을 제약하거나 중단시키는 경제 및 공공 정책의 변화로 인해 임금 격차나 인력 모집 정책이 더 이상 존재하지 않을 때조차도 이주가 어떻게 지속되는지를 설명하는 데 기여해 왔다(Brettell, 2008; Kurekova, 2011)."
    },
    {
        "type": "p",
        "en": "Migration networks theoretical framework, or as Wilson (1994) has labeled “network mediated migration theory,” reveals that networks can become self-perpetuating for migration because “each act of migration itself creates the social structure needed to sustain it” by reducing the costs for migrating family and friends (Wilson, 1994, p. 275). Therefore, migration networks must be perceived as facilitating rather than encapsulating, and as expanding and fluid rather than rigid and bounded (Brettell, 2008, p. 124).",
        "ko": "이주 네트워크 이론 프레임워크, 즉 윌슨(Wilson, 1994)이 '네트워크 매개 이주 이론(network mediated migration theory)'이라 명명한 이론은, 이주하는 가족과 친구들의 비용을 낮춤으로써 “각각의 이주 행위 자체가 이를 지탱하는 데 필요한 사회구조를 스스로 생성한다”는 점에서 네트워크가 이주에 대해 자기영속적(self-perpetuating)이 될 수 있음을 밝혀낸다(Wilson, 1994, p. 275). 따라서 이주 네트워크는 가두고 고립시키는 것이 아니라 촉진하는 것으로, 그리고 경직되고 경계가 고정된 것이 아니라 확장되고 유동적인 것으로 인식되어야 한다(Brettell, 2008, p. 124)."
    },
    {
        "type": "p",
        "en": "In general, migrant networks are defined as interpersonal ties that connect family, relatives, friends, and community members in the places of origin and destination. However, many migrants have ties to various organizations—governmental, higher education, private employment, diaspora organizations, companies, clubs, religious groups, and other cultural institutions—that can help with the migration, finding work, or adjusting to their new life (Poros, 2011).",
        "ko": "일반적으로 이주자 네트워크(migrant networks)는 출발지와 목적지에서 가족, 친척, 친구 및 지역사회 구성원들을 연결하는 대인 관계 유대(interpersonal ties)로 정의된다. 그러나 많은 이주자들은 이주 과정, 일자리 찾기 또는 새로운 삶에 적응하는 데 도움을 줄 수 있는 다양한 조직들—정부 기관, 고등교육 기관, 민간 고용 기관, 디아스포라 조직, 기업, 동호회, 종교 단체 및 기타 문화 기관—과도 연계를 맺고 있다(Poros, 2011)."
    },
    {
        "type": "p",
        "en": "Migrant networks provide a variety of benefits, including kinds of connections and information needed to make migration possible, plus funds needed to cover the cost of migration (Dolfin & Genicot, 2010). Also, migrant networks help to find a job and housing, open up a business, and access health care and other services. Moreover, migrant networks “determine whether and to what extent immigrants integrate into their host countries while also maintaining a connection to their home countries” (Poros, 2011, p. 2).",
        "ko": "이주자 네트워크는 이주를 가능하게 하는 데 필요한 인맥과 정보뿐만 아니라 이주 비용을 충당하는 데 필요한 자금까지 포함하여 다양한 편익을 제공한다(Dolfin & Genicot, 2010). 또한 이주자 네트워크는 일자리와 주택을 구하고, 사업을 시작하며, 의료 및 기타 서비스에 접근하는 것을 돕는다. 나아가 이주자 네트워크는 “이민자들이 모국과의 연결을 동시에 유지하면서 수용국(host countries)에 통합되는지 여부와 어느 정도로 통합되는지를 결정한다”(Poros, 2011, p. 2)."
    },
    {
        "type": "p",
        "en": "Finally, network-mediated migration shifts the unit of migrant analysis more from individual to household. According to Brettell (2008, p. 125), households and social networks mediate relationships between the individual and the world system and this approach “not only brings the migrant-as-decision-maker back to focus, but also reintroduces the social and cultural variables that must be considered in conjunction with economic variables.” This theory allows to analyze why some local communities become extensively involved in migration and others do not. Inequalities are also explained by this framework, as networks do not offer equal opportunities and resources to all of its members; “many studies have shown that transactions within migrant network ties can often include tensions, conflict, resistance, and capitulation as a result of wrongdoing or broken promises” (Poros, 2011, p. 3).",
        "ko": "마지막으로, 네트워크 매개 이주 이론은 이주 분석의 단위를 개인에서 가구(household) 쪽으로 더욱 이동시킨다. 브레텔(Brettell, 2008, p. 125)에 따르면, 가구와 사회연결망은 개인과 세계 체제 사이의 관계를 매개하며, 이러한 접근법은 “의사결정자로서의 이주자를 다시 초점으로 되돌려 놓을 뿐만 아니라, 경제적 변수와 결합하여 반드시 고려되어야 하는 사회적·문화적 변수들을 재도입한다.” 이 이론은 왜 어떤 지역 공동체는 이주에 광범위하게 관여하는 반면 다른 공동체는 그렇지 않은지를 분석할 수 있게 해 준다. 또한 네트워크가 모든 구성원에게 동등한 기회와 자원을 제공하지 않기 때문에 불평등 역시 이 프레임워크에 의해 설명된다; “많은 연구들이 이주자 네트워크 유대 내부의 거래가 부당 행위나 깨진 약속의 결과로서 종종 긴장, 갈등, 저항 및 굴복을 포함할 수 있음을 보여주었다”(Poros, 2011, p. 3)."
    },
    {
        "type": "h3",
        "en": "### Decisions in Disaster-Induced Displacement",
        "ko": "### 재난 유발 실향에서의 의사결정 (Decisions in Disaster-Induced Displacement)"
    },
    {
        "type": "p",
        "en": "Most migration theorizations deal with voluntary migration, but since the end of the Cold War, forced migration has gained some attention (Castles, 2003, p. 13). Forced migration often causes major social changes. It can destroy intangible local resources such as traditions and communities and thus become a factor in underdevelopment because it “reduces the capacity of communities and societies to achieve positive change” (Castles, 2003, p. 18).",
        "ko": "대부분의 이주 이론화는 자발적 이주(voluntary migration)를 다루지만, 냉전 종식 이후 강제 이주(forced migration) 역시 상당한 주목을 받게 되었다(Castles, 2003, p. 13). 강제 이주는 종종 중대한 사회 변화를 야기한다. 그것은 전통과 공동체 같은 무형의 지역 자원을 파괴할 수 있으며, “공동체와 사회가 긍정적 변화를 성취할 수 있는 역량을 감소시키기” 때문에 저발전(underdevelopment)의 요인이 될 수 있다(Castles, 2003, p. 18)."
    },
    {
        "type": "p",
        "en": "While refugees and asylum seekers as cross-border forced migration have provoked considerable political debates in many countries, the United Nations Development Programme (2009) emphasizes that the overwhelming majority of movers relocate inside their own country. They have crossed no frontiers but may face special difficulties caused by conflict or natural disasters in a place away from home. Therefore we might miss a large impact on human development if we pay exclusive attention to international migration networks.",
        "ko": "국경을 넘는 강제 이주로서의 난민과 망명 신청자들이 많은 국가에서 상당한 정치적 논쟁을 촉발해 왔지만, 유엔개발계획(UNDP, 2009)은 이동자의 압도적 다수가 자국 내에서(inside their own country) 이주한다는 점을 강조한다. 이들은 국경을 넘지 않았으나 고향에서 떨어진 곳에서 분쟁이나 자연재해로 인한 특수한 어려움에 직면할 수 있다. 그러므로 우리가 국제 이주 네트워크에만 배타적으로 주의를 기울인다면 인간 개발에 미치는 막대한 영향을 놓칠 수 있다."
    },
    {
        "type": "p",
        "en": "Some studies distinguish internal displacement and internal migration: internal displacement tends to emphasize push factors to leave and migration emphasizes pull factors at the intended destination, while in practice each is a mixture of both (Internal Displacement Monitoring Centre, 2015, p. 14). Displacement sits within a continuum including “(predominantly) forced displacement” and “(predominantly) voluntary migration,” as well as “(voluntary or forced) planned relocation” (Kaelin, 2015).",
        "ko": "일부 연구에서는 국내 실향(internal displacement)과 국내 이주(internal migration)를 구분한다: 국내 실향은 떠나게 만드는 배출 요인을 강조하는 경향이 있고, 이주는 의도된 목적지에서의 흡인 요인을 강조하지만, 실제로는 각각이 양자의 혼합체이다(Internal Displacement Monitoring Centre, 2015, p. 14). 실향은 “(주로) 강제된 실향”과 “(주로) 자발적인 이주”, 그리고 “(자발적 또는 강제적) 계획된 이주(planned relocation)”를 포함하는 연속선상에 위치한다(Kaelin, 2015)."
    },
    {
        "type": "p",
        "en": "Internal displacement can be caused by several reasons: natural disasters, drought or famine, war, and conflicts. In this chapter, we will pay more attention to natural disasters or hazards such as drought, earthquakes, tsunamis, hurricanes, and floods. In rapidly growing hazards, people are forced to flee their homes with little notice of the immediate threat. Gradual and long-lasting hazards allow people more time to take steps to avoid, mitigate, and adapt to the impacts on their homes, livelihoods, and communities (Internal Displacement Monitoring Centre, 2015, p. 14). These two different processes of evolving disasters can result in different decisions to migrate and return.",
        "ko": "국내 실향은 자연재해, 가뭄이나 기근, 전쟁 및 분쟁 등 여러 원인에 의해 발생할 수 있다. 본 장에서 우리는 가뭄, 지진, 쓰나미, 허리케인, 홍수와 같은 자연재해 또는 위험(hazards)에 더 큰 주의를 기울일 것이다. 급속히 전개되는 재난에서는 사람들이 임박한 위협에 대한 사전 예고가 거의 없이 집을 떠나 피난해야 한다. 반면 점진적이고 장기적인 재난은 사람들에게 주택, 생계 및 공동체에 미치는 영향을 회피하고 완화하며 적응하기 위한 조치를 취할 더 많은 시간을 허용한다(Internal Displacement Monitoring Centre, 2015, p. 14). 이렇게 다르게 전개되는 재난의 두 과정은 서로 다른 이주 및 귀환 결정으로 귀결될 수 있다."
    },
    {
        "type": "p",
        "en": "Many recent studies about hazard-caused internal displacement cover the case of Hurricane Katrina in the United States (Groen & Polivka, 2010; Landry, Bin, Hindsley, Whitehead, & Wilson, 2007; Paxson & Rouse, 2008). Our study will add new facets about internal displacement caused by multiple types of hazards in the case of the Fukushima Daiichi nuclear power plant reactor meltdown and radiation leak in the aftermath of the 2011 Tohoku earthquake and tsunami.",
        "ko": "재난으로 인한 국내 실향에 관한 최근의 많은 연구들은 미국의 허리케인 카트리나 사례를 다루고 있다(Groen & Polivka, 2010; Landry, Bin, Hindsley, Whitehead, & Wilson, 2007; Paxson & Rouse, 2008). 우리의 연구는 2011년 도호쿠 지진과 쓰나미의 여파 속에서 발생한 후쿠시마 제1원자력발전소 원자로 노심 용융 및 방사능 누출이라는 다중 유형 재난에 의해 야기된 국내 실향에 관한 새로운 국면을 추가할 것이다."
    },
    {
        "type": "p",
        "en": "Christina Paxson and Cecilia Elena Rouse (2008) examined the decisions of residents displaced by Hurricane Katrina to return to their previous locations. They assumed that individuals’ utility is a function of their incomes and of location-specific capital. Location-specific capital includes homes, communities, and networks of friends that are difficult to replace elsewhere.",
        "ko": "크리스티나 팩슨과 세실리아 엘레나 루스(Christina Paxson & Cecilia Elena Rouse, 2008)는 허리케인 카트리나로 인해 실향된 주민들이 이전 거주지로 귀환하는 결정을 검토하였다. 그들은 개인의 효용이 소득과 '장소특수적 자본(location-specific capital)'의 함수라고 가정하였다. 장소특수적 자본에는 다른 곳에서 대체하기 어려운 주택, 공동체, 그리고 친구 네트워크가 포함된다."
    },
    {
        "type": "p",
        "en": "Craig Landry et al. (2007) used classic variables and approaches discussed in the previous section to examine the evacuation-migration decisions of Hurricane Katrina survivors. Their results indicate that decisions to return after relocating are affected by age, education, household income, employment, marital status, and home ownership. They assess the effect of “connection to place” or “sense of place” by asking whether people were born where they lived before the hurricane. Contrary to their expectations, they found a negative correlation between birthplace and the decision to return and interpreted that persons with longstanding connections to a locale might have been more highly traumatized by the disaster.",
        "ko": "크레이그 랜드리 등(Craig Landry et al., 2007)은 앞 절에서 논의한 고전적인 변수들과 접근법들을 사용하여 허리케인 카트리나 생존자들의 대피-이주 결정을 분석하였다. 그들의 결과는 이주 후 귀환 결정이 연령, 교육 수준, 가구소득, 고용 상태, 혼인 상태, 그리고 주택 소유 여부의 영향을 받는다는 점을 보여준다. 그들은 허리케인 이전에 살던 곳에서 태어났는지를 물음으로써 '장소와의 연결(connection to place)' 또는 '장소감(sense of place)'의 효과를 평가하였다. 예상과 달리, 그들은 출생지와 귀환 결정 사이에 음(-)의 상관관계가 있음을 발견하였고, 한 지역에 오랜 유대 관계를 맺어 온 사람일수록 재난에 의해 더 큰 심리적 트라우마를 겪었을 수 있다고 해석하였다."
    },
    {
        "type": "p",
        "en": "There are some differences between evacuation and migration from the disaster. First, evacuation is basically a temporal phenomenon. Whether evacuees return to the home or not is of considerable interest to scholars in part because many evacuees have the intention to return home. In this respect, there are similarities between return migration after hurricanes and migration from the earthquake stricken areas. As Brian C. Thiede and David L. Brown (2013) suggest, although migration is distinct from evacuation, social networks influence disaster-related mobility decisions through cost-reducing functions. We think that the expected utility theory can be applied to both evacuation and migration.",
        "ko": "재난으로부터의 대피(evacuation)와 이주(migration) 사이에는 몇 가지 차이점이 존재한다. 첫째, 대피는 기본적으로 일시적(temporal) 현상이다. 대피자들이 집으로 돌아가는지 여부는 많은 대피자들이 귀향 의사를 가지고 있다는 점에서 학자들에게 상당한 관심사이다. 이러한 측면에서 허리케인 이후의 귀환 이주와 지진 피해 지역에서의 이주 사이에는 유사성이 존재한다. 브라이언 C. 티데와 데이비드 L. 브라운(Brian C. Thiede & David L. Brown, 2013)이 제시하듯이, 이주는 대피와 구별되지만 사회연결망은 비용 절감 기능을 통해 재난 관련 이동성(mobility) 결정에 영향을 미친다. 우리는 기대효용 이론(expected utility theory)이 대피와 이주 모두에 적용될 수 있다고 생각한다."
    },
    {
        "type": "h3",
        "en": "### Social Networks and Disaster-Induced Migration",
        "ko": "### 사회연결망과 재난 유발 이주 (Social Networks and Disaster-Induced Migration)"
    },
    {
        "type": "p",
        "en": "In the light of the network-mediated migration theory assumptions, forced migration also needs to be “analysed as social process in which human agency and social networks play a major part” (Castles, 2003, p. 13). First, when hazards cause increased morbidity and mortality, survivors experience narrowing, disruption, or destruction of social and economic support networks. This can cause psychological trauma and the decision to emigrate. Loss of family and the prospect of rebuilding in a zone of devastation is a strong push (Hasegawa, 2013).",
        "ko": "네트워크 매개 이주 이론의 가정에 비추어 볼 때, 강제 이주 역시 “인간 행위주체성(human agency)과 사회연결망이 주요한 역할을 수행하는 사회적 과정으로서 분석”될 필요가 있다(Castles, 2003, p. 13). 첫째, 재난이 질병률과 사망률의 증가를 초래할 때, 생존자들은 사회·경제적 지지망의 축소, 교란 또는 파괴를 경험한다. 이는 심리적 트라우마와 이주 결정을 유발할 수 있다. 가족의 상실과 폐허가 된 지대에서의 재건 전망은 강력한 배출 요인(push)이다(Hasegawa, 2013)."
    },
    {
        "type": "p",
        "en": "Second, evacuees frequently need to move a number of times during displacement time, especially in case of protracted displacement characterized as “a long-lasting situation in which progress towards durable solutions … is slow or stalled” (Internal Displacement Monitoring Centre, 2015, p. 48). For example, four years after the Tohoku earthquake in Japan, around 230,000 people are still displaced and unable to achieve durable solutions (Internal Displacement Monitoring Centre, 2015, p. 137). Many of these people had to move a number of times in the first six months after the disaster, which has also contributed to the splitting up of household members (Internal Displacement Monitoring Centre, 2015, p. 67). Therefore internal displacement commonly causes loss of social/community support networks (Brun, 2005; Esnar & Sapat, 2014).",
        "ko": "둘째, 대피자들은 실향 기간 동안, 특히 “항구적 해결책을 향한 진전이 더디거나 정체된 장기 지속 상황”으로 규정되는 장기 실향(protracted displacement)의 경우 여러 차례 거처를 옮겨야 할 필요가 빈번하게 발생한다(Internal Displacement Monitoring Centre, 2015, p. 48). 예를 들어, 일본 도호쿠 지진 발생 4년 후에도 약 230,000명의 사람들이 여전히 실향 상태에 머물며 항구적인 해결책을 찾지 못하고 있었다(Internal Displacement Monitoring Centre, 2015, p. 137). 이들 중 많은 수가 재난 후 첫 6개월 동안 여러 번 이동해야 했으며, 이는 가구 구성원의 분리(splitting up)에도 일조하였다(Internal Displacement Monitoring Centre, 2015, p. 67). 따라서 국내 실향은 흔히 사회적/지역사회 지지망의 상실을 초래한다(Brun, 2005; Esnar & Sapat, 2014)."
    },
    {
        "type": "p",
        "en": "Third, following their initial displacement, people’s trajectories are influenced by the extent of their social networks. As was stated earlier, the social networks can offer assistance in migration. As Elizabeth Fussell (2006) explains in the case of Hurricane Katrina, alongside the inequality in education and income, residential segregation, and discrimination, social networks also shaped people’s strategies to leave New Orleans or not.",
        "ko": "셋째, 초기 실향 이후 사람들의 이동 궤적(trajectories)은 그들이 보유한 사회연결망의 범위에 의해 영향을 받는다. 앞서 언급했듯이, 사회연결망은 이주에 있어 실질적인 도움을 제공할 수 있다. 엘리자베스 퍼셀(Elizabeth Fussell, 2006)이 허리케인 카트리나 사례에서 설명하듯이, 교육과 소득에서의 불평등, 주거 분리 및 차별과 더불어 사회연결망 역시 사람들이 뉴올리언스를 떠날지 말지에 대한 전략을 형성하였다."
    },
    {
        "type": "p",
        "en": "Fourth, social networks play a key role in how internally displaced people are rebuilding their lives in a hazard’s aftermath. According to Fussell, people with weaker or disrupted social networks tended to stay longer in provided shelters because they are not able to return to their communities or relocate (Brun, 2005; Fussell, 2006).",
        "ko": "넷째, 사회연결망은 재난 여파 속에서 국내 실향민들이 삶을 재건하는 방식에 핵심적인 역할을 한다. 퍼셀에 따르면, 더 약하거나 붕괴된 사회연결망을 가진 사람들은 자신의 공동체로 복귀하거나 다른 곳으로 이주할 수 없기 때문에 제공된 대피소(shelters)에 더 오래 머무르는 경향이 있었다(Brun, 2005; Fussell, 2006)."
    },
    {
        "type": "p",
        "en": "Fifth, existing structures, such as members of their family, village, community, or other social networks of internally displaced people, help maintain cultural continuity and resilience. As Brun points out, such cultural continuity and the continuance of everyday practices is often noted as a coping strategy and a starting point for life in a new place, especially where displacement is protracted. New “linkages are necessarily established in the place of refuge—both with internally displaced from other villages with and members of the host population—while those with their original home are simultaneously maintained” (Brun, 2005, p. 18). Therefore, migration, in turn, reproduces and extends personal networks.",
        "ko": "다섯째, 국내 실향민들의 가족, 마을, 공동체 또는 기타 사회연결망의 구성원들과 같은 기존 구조는 문화적 연속성과 회복력(resilience)을 유지하는 데 도움을 준다. 브룬(Brun)이 지적하듯이, 그러한 문화적 연속성과 일상적 관행의 지속은 특히 실향이 장기화될 때 하나의 대처 전략이자 새로운 곳에서의 삶을 위한 출발점으로 자주 언급된다. 피난처에서는 “원래 고향과의 연계가 동시에 유지되는 한편으로, 다른 마을에서 온 국내 실향민들 및 수용 지역 주민(host population) 구성원들 모두와의 새로운 연계가 필연적으로 확립된다”(Brun, 2005, p. 18). 따라서 이주는 결과적으로 개인적 네트워크를 재생산하고 확장시킨다."
    },
    {
        "type": "p",
        "en": "Summing up, the scope and quality of social/community support networks plays a crucial role during hazards-caused displacement and aftermath. Despite migrant networks now being widely recognized as very influential in migration decisions, as Sarah Dolfin and Garance Genicot (2010) observe, there remain questions about how migrant networks function and what is “the actual mechanism by which networks affect the migration decisions of their members.” Therefore, we aim to reveal some new roles of networks in migration decision-making.",
        "ko": "요약하면, 사회적/지역사회 지지망의 범위와 질은 재난으로 야기된 실향과 그 여파 속에서 결정적인 역할을 수행한다. 오늘날 이주자 네트워크가 이주 결정에 매우 큰 영향력을 행사한다는 점이 널리 인식되고 있음에도 불구하고, 사라 돌핀과 가랑스 제니코(Sarah Dolfin & Garance Genicot, 2010)가 관찰한 바와 같이, 이주자 네트워크가 어떻게 기능하는지 그리고 “네트워크가 구성원들의 이주 결정에 영향을 미치는 실제 메커니즘”이 무엇인지에 대해서는 여전히 의문이 남아 있다. 그러므로 본 연구는 이주 의사결정에서 네트워크가 수행하는 몇 가지 새로운 역할을 규명하고자 한다."
    },
    {
        "type": "h3",
        "en": "### Social Networks in Japan",
        "ko": "### 일본의 사회연결망 (Social Networks in Japan)"
    },
    {
        "type": "p",
        "en": "Social networks and their operations in Japan have origins in centuries-old agricultural life centered on rice cultivation. To grow rice from planting to cropping, much of the labor was temporally required, but family members alone could not satisfy such a demand. Thus, relatives with blood relations plus local associates were precious sources of labor supply.",
        "ko": "일본에서의 사회연결망과 그 작동 방식은 수 세기에 걸친 벼농사 중심의 농경 생활에 기원을 두고 있다. 모내기부터 수확에 이르기까지 벼를 재배하는 데는 일시적으로 막대한 노동력이 요구되었으나, 가족 구성원만으로는 그러한 수요를 충족할 수 없었다. 따라서 혈연관계에 있는 친척들과 지역 지인들(local associates)은 귀중한 노동력 공급원이었다."
    },
    {
        "type": "p",
        "en": "Ties for helping each other become the relationships where the rewards for labor are not paid by money but by another person’s labor.[^4] Such relations were not created in the short term, but rather these Japanese social networks have roots in the trust relationships that are built over the long term.",
        "ko": "서로 돕기 위한 유대는 노동에 대한 보답이 금전이 아니라 타인의 노동으로 지급되는 관계로 발전하였다.[^4] 이러한 관계는 단기간에 만들어진 것이 아니라, 일본의 사회연결망은 오랜 기간에 걸쳐 구축된 신뢰 관계에 뿌리를 두고 있다."
    },
    {
        "type": "p",
        "en": "Such social networks play an essential role in serving the requirements of labor and financial transactions, not only for agricultural activities but also for ceremonial occasions such as marriages and funerals. The long-term trust relationships also play an important role in daily information exchange and livelihood support—from food exchange to financial transactions. Such relations seem to have built stronger social networks in rural communities than they have built in urban areas.",
        "ko": "이러한 사회연결망은 농업 활동뿐만 아니라 혼례나 장례와 같은 관혼상제(ceremonial occasions)에서도 노동력과 금융 거래의 필요를 충족하는 데 필수적인 역할을 한다. 장기적인 신뢰 관계는 또한 식료품 교환에서 금융 거래에 이르기까지 일상적인 정보 교환과 생계 지원에서도 중요한 역할을 수행한다. 이러한 관계들은 도시 지역보다 농촌 공동체에서 훨씬 더 견고한 사회연결망을 구축해 온 것으로 보인다."
    },
    {
        "type": "p",
        "en": "Social networks built through these processes play an important role in a time of disaster, such as a huge earthquake. In the Great Hanshin-Awaji earthquake of 1995, among survivors who were buried alive or confined to building, 34.9% were rescued by themselves, 31.9% rescued by family, and 28.1% rescued by friends or neighbors (The Japan Association for Fire Science and Engineering, 1996). This fact suggests local relationships and broader social networks play vital roles in the stricken areas.[^5]",
        "ko": "이러한 과정을 통해 구축된 사회연결망은 거대한 지진과 같은 재난 시에도 중요한 역할을 한다. 1995년 한신·아와지 대지진 당시, 생매장되거나 건물에 갇혔던 생존자 중 34.9%는 자력으로 탈출하였고, 31.9%는 가족에 의해, 그리고 28.1%는 친구 또는 이웃에 의해 구조되었다(일본화재학회[The Japan Association for Fire Science and Engineering], 1996). 이 사실은 피해 지역에서 지역적 관계와 더 넓은 사회연결망이 사활적인 역할을 수행함을 시사한다.[^5]"
    },
    {
        "type": "p",
        "en": "Social networks in Japan play an important role as social infrastructure not only in everyday life but also in case of emergency, as is mentioned earlier. Daniel Aldrich and Yasuyuki Sawada (2015) suggest that the level of social capital affected mortality rates in the tsunami of the 2011 Great East Japan earthquake.[^6] Social networks affect individual feelings of relief, satisfaction, and happiness and can produce positive effects for individual health. Networks are also essential in economic activities such as finding employment opportunities and supporting business.",
        "ko": "앞서 언급했듯이 일본에서 사회연결망은 일상생활뿐만 아니라 비상시에도 사회적 인프라(social infrastructure)로서 중요한 역할을 수행한다. 다니엘 알드리치와 사와다 야스유키(Daniel Aldrich & Yasuyuki Sawada, 2015)는 사회자본 수준이 2011년 동일본 대지진 쓰나미 당시 사망률에 영향을 미쳤음을 제시하였다.[^6] 사회연결망은 개인의 안도감, 만족감, 행복감에 영향을 미치며 개인의 건강에도 긍정적인 효과를 산출할 수 있다. 네트워크는 또한 고용 기회를 찾고 사업을 지원하는 것과 같은 경제 활동에서도 필수적이다."
    },
    {
        "type": "h2",
        "en": "## A MODEL OF LOCAL-SPECIFIC CAPITAL IN DISASTER-INDUCED MIGRATION",
        "ko": "## 재난 유발 이주에서의 장소특수적 자본 모형 (A MODEL OF LOCAL-SPECIFIC CAPITAL IN DISASTER-INDUCED MIGRATION)"
    },
    {
        "type": "p",
        "en": "Our analysis is based on the economic model of Paxson and Rouse (2008). The reason we adopt their model is that it introduces local-specific capital to assess the effect of a natural disaster. Our research focuses not only on economic aspects of local-specific capital but particularly covers the damage to social networks. From this viewpoint, Paxson and Rouse’s (2008) framework is appropriate to estimate losses in nonfinancial assets.",
        "ko": "우리의 분석은 팩슨과 루스(Paxson & Rouse, 2008)의 경제 모형에 기반하고 있다. 우리가 그들의 모형을 채택한 이유는 자연재해의 영향을 평가하기 위해 '장소특수적 자본(local-specific capital)'을 도입했기 때문이다. 본 연구는 장소특수적 자본의 경제적 측면뿐만 아니라 특히 사회연결망에 대한 피해를 중점적으로 다룬다. 이러한 관점에서 볼 때 팩슨과 루스(2008)의 프레임워크는 비금융 자산의 손실을 추정하는 데 적합하다."
    },
    {
        "type": "p",
        "en": "Individuals’ utility is assumed to be a function of their income (*Y*) and their stock of location-specific capital (*C*). Location-specific capital is defined as home ownership, human networks, and location-specific jobs such as agriculture and fisheries—i.e., attributes not easily obtained elsewhere.[^7]",
        "ko": "개인의 효용은 소득(*Y*)과 장소특수적 자본(*C*) 스톡의 함수로 가정된다. 장소특수적 자본은 주택 소유, 인적 네트워크, 그리고 농업 및 어업과 같은 장소특수적 일자리—즉, 다른 곳에서는 쉽게 얻을 수 없는 속성들—로 정의된다.[^7]"
    },
    {
        "type": "p",
        "en": "An individual who lives in a village receives income *Y*<sup>S</sup> and has a location-specific capital *C*. If the individual decides to leave, he/she would receive income *Y*<sup>O</sup> and have a location-specific capital of zero. However, the individual would decide to stay if the utility of staying in the village exceeds that of relocating. That is,",
        "ko": "마을에 거주하는 개인은 소득 *Y*<sup>S</sup>를 얻고 장소특수적 자본 *C*를 보유한다. 만약 그 개인이 떠나기로 결정한다면, 그는 소득 *Y*<sup>O</sup>를 받게 되며 장소특수적 자본은 0이 된다. 그러나 마을에 머무는 것의 효용이 이주하는 것의 효용을 초과한다면 개인은 잔류하기로 결정할 것이다. 즉,"
    },
    {
        "type": "image",
        "en": "![Equation: Utility of staying vs relocating](image-48.png)",
        "ko": "![수식: 잔류와 이주의 효용 비교 조건 U(Y^S, (1-λ)C) ≥ U(Y^O, 0)](image-48.png)"
    },
    {
        "type": "p",
        "en": "where λ denotes the fraction of location-specific capital that is destroyed.",
        "ko": "여기서 λ는 파괴된 장소특수적 자본의 비율을 나타낸다."
    },
    {
        "type": "p",
        "en": "Several comparative statics results emerge straightforwardly from the model. First, the likelihood of relocating decreases with income received (*Y*<sup>S</sup>) in the current location and increases with income obtainable elsewhere (*Y*<sup>O</sup>), conditional on the level of location-specific capital *C*. Our results endorse the compensating wage hypothesis (Harris & Todaro, 1970). Second, the probability of relocating increases with the level of destruction of location-specific capital (λ), holding the predisaster level of location-specific capital (*C*) fixed. Third, the probability of relocating decreases with *C*, holding the fraction of damage (λ) fixed. Our formulation allows interactions between the magnitude of damage (λ) and location-specific capital (*C*).",
        "ko": "모형으로부터 몇 가지 비교정태(comparative statics) 결과가 직관적으로 도출된다. 첫째, 장소특수적 자본 *C*의 수준이 주어졌을 때, 이주 가능성은 현재 거주지에서 받는 소득(*Y*<sup>S</sup>)이 증가할수록 감소하고 다른 곳에서 얻을 수 있는 소득(*Y*<sup>O</sup>)이 증가할수록 높아진다. 우리의 결과는 보상임금가설(Harris & Todaro, 1970)을 지지한다. 둘째, 재난 전 장소특수적 자본 수준(*C*)이 고정되어 있을 때, 이주 확률은 장소특수적 자본의 파괴 수준(λ)이 높아질수록 증가한다. 셋째, 피해 비율(λ)이 고정되어 있을 때, 이주 확률은 *C*가 클수록 감소한다. 우리의 정식화는 피해 규모(λ)와 장소특수적 자본(*C*) 간의 상호작용을 허용한다."
    },
    {
        "type": "p",
        "en": "Location-specific capital is measured by four variables in our analysis. The first is an indicator of whether a respondent was born in the village. This variable is included because it directly represents an attachment to hometown. Landry et al. (2007) call it “connection to place” or “sense of place.” The second variable is a dummy indicating whether respondents owned their residences before the disaster. Home ownership has been included in the previous studies because it can have a costly effect on the migration decision.",
        "ko": "우리의 분석에서 장소특수적 자본은 네 가지 변수로 측정된다. 첫 번째는 응답자가 그 마을에서 태어났는지 여부를 나타내는 지표이다. 이 변수는 고향에 대한 애착을 직접적으로 대변하기 때문에 포함되었다. 랜드리 등(Landry et al., 2007)은 이를 '장소와의 연결(connection to place)' 또는 '장소감(sense of place)'이라 부른다. 두 번째 변수는 응답자가 재난 전에 자신의 주택을 소유하고 있었는지 여부를 나타내는 더미 변수이다. 주택 소유는 이주 결정에 비용 측면의 영향을 미칠 수 있으므로 선행 연구들에서도 포함되어 왔다."
    },
    {
        "type": "p",
        "en": "The third variable captures the number of people in social networks, which were subjectively measured numbers of people sorted into three categories: family and relatives, local associates, and workplace colleagues. It was obtained by asking the question, “How many (a) family members and relatives, (b) local associates, and (c) workplace colleagues are living within the walking distance now?[^8] And how many were they before the earthquake, respectively?” We treat decreases in number from pre- to postdisaster as the damage to social networks, which are also measured in three categories.",
        "ko": "세 번째 변수는 사회연결망 내 사람들의 수를 포착하며, 이는 가족 및 친척, 지역 지인, 직장 동료라는 세 가지 범주로 분류하여 주관적으로 측정된 인원수이다. 이는 다음과 같은 질문을 통해 수집되었다: “현재 도보 거리 내에 (a) 가족 구성원 및 친척, (b) 지역 지인, (c) 직장 동료가 몇 명이나 살고 있습니까?[^8] 그리고 지진 발생 전에는 각각 몇 명이었습니까?” 우리는 재난 전에서 재난 후로의 인원 감소를 사회연결망에 대한 피해로 간주하며, 이 역시 세 가지 범주로 측정된다."
    },
    {
        "type": "p",
        "en": "Family and relatives are connected by blood relationship and they generally include relatives within the fourth degree of kinship (for example, cousins, including mother’s brother’s children) in Japan. Local associates stand for the relationship within the area of living place, not with blood relationship. For example, fire company and neighborhood association are organized locally as civic activities in Japan. Business colleagues are formed in the workplace but do not generally live so close, because the workplace is remote from the home.",
        "ko": "가족과 친척은 혈연관계로 연결되어 있으며, 일본에서는 일반적으로 4촌 이내의 친척(예: 외삼촌의 자녀 등을 포함한 사촌)을 포괄한다. 지역 지인(local associates)은 혈연관계가 아닌 거주지 영역 내에서의 관계를 의미한다. 예를 들어, 일본에서는 지역 소방단(fire company)과 자치회(neighborhood association)가 시민 활동으로서 지역 단위로 조직되어 있다. 직장 동료(business colleagues)는 일터에서 형성되지만 직장이 집과 멀리 떨어져 있기 때문에 일반적으로 아주 가까이 거주하지는 않는다."
    },
    {
        "type": "p",
        "en": "The fourth variable indicates agriculture and fishing industries because those industries are location specific. Furthermore, fishing licenses granted to respondents are valid only for a specific region.",
        "ko": "네 번째 변수는 농업 및 어업 산업을 가리키는데, 이들 산업은 장소특수적이기 때문이다. 더욱이 응답자들에게 부여된 어업 면허(fishing licenses)는 특정 지역에서만 유효하다."
    },
    {
        "type": "p",
        "en": "Our study measures individual utility using levels of income and location-specific capital. Income is based on the February 2013 survey, which took the whole household income into account. Income is divided into nine categories from zero to 10 million yen (approximately $111,000 as of February 2013).",
        "ko": "본 연구는 소득 수준과 장소특수적 자본을 사용하여 개인의 효용을 측정한다. 소득은 2013년 2월 설문조사에 기초하며 가구 전체 소득을 고려하였다. 소득은 0에서 1,000만 엔(2013년 2월 기준 약 111,000달러)까지 아홉 개 구간으로 구분하였다."
    },
    {
        "type": "h2",
        "en": "## SITE AND SAMPLE",
        "ko": "## SITE AND SAMPLE (조사 지역 및 표본)"
    },
    {
        "type": "p",
        "en": "Our data are from the survey of resident’s sentiment and current situation conducted by the authors in Noda village, Iwate prefecture, one of the stricken areas, from February to March 2013. Noda’s population was 4835 when the disaster occurred, according to the 2010 national census. The center of the village was hit by a tsunami 37.2 m high, killing 37 persons and obliterating or badly damaging 810 buildings and houses. Damage was concentrated on the village center, causing extensive losses to the village and basic industries such as fishery and agriculture. In this survey, excluding the nonrespondents, 36% (402) people are confirmed to have been injured.",
        "ko": "우리의 데이터는 저자들이 2013년 2월부터 3월까지 피해 지역 중 하나인 이와테현 노다촌에서 수행한 주민 의식 및 현황 조사에서 수집되었다. 2010년 국세조사에 따르면 재난 발생 당시 노다촌의 인구는 4,835명이었다. 마을 중심부는 높이 37.2m의 쓰나미에 직격당해 37명이 사망하고 810동의 건물과 주택이 전파되거나 심하게 파손되었다. 피해는 마을 중심부에 집중되어 마을과 어업 및 농업 같은 기반 산업에 광범위한 손실을 입혔다. 본 조사에서 무응답자를 제외하고 36%(402명)가 부상을 입은 것으로 확인되었다."
    },
    {
        "type": "p",
        "en": "Our sample encompassed all 2853 inhabitants aged 18 to 69 in Noda village in February 2013. The survey was conducted by mail. Respondents were not rewarded and spent 20 min on average to answer the questionnaire. The authors received 1142 responses, a 40.2% response rate. Our analyses are based on 971 residents (excluding nonrespondents): 53.2% were women and 46.8% were people who suffered heavy damage from the disaster.",
        "ko": "우리의 표본은 2013년 2월 기준 노다촌에 거주하는 만 18세에서 69세까지의 전체 주민 2,853명을 대상으로 하였다. 조사는 우편으로 실시되었다. 응답자에게는 별도의 보상이 주어지지 않았으며 설문지에 응답하는 데 평균 20분이 소요되었다. 저자들은 1,142부의 응답을 회수하여 40.2%의 응답률을 기록하였다. 본 분석은 (무응답/결측치를 제외한) 971명의 주민에 기반하고 있으며, 이 중 53.2%는 여성이었고 46.8%는 재난으로 중대한 피해를 입은 사람들이었다."
    },
    {
        "type": "p",
        "en": "The questionnaire design used for the research is based on previous interviews conducted in tandem with the support activity immediately following the disaster. This questionnaire survey was conducted in collaboration with the village office to establish the economic condition of the victims, damage to social capital, intention to migrate, and sense of life restoration. Our samples are drawn from people who remained within the stricken areas, not from evacuees, as in previous studies. There will be a sampling bias by excluding samples that have already relocated. However, this problem is left to be addressed in future studies.",
        "ko": "본 연구에 사용된 설문지 설계는 재난 직후 지원 활동과 병행하여 수행된 사전 인터뷰에 기초하였다. 본 설문조사는 피해 주민들의 경제적 상태, 사회자본 피해, 이주 의향, 그리고 생활 복구감을 파악하기 위해 노다촌 사무소와의 협력하에 진행되었다. 우리의 표본은 선행 연구들과 달리 타지 대피자가 아니라 피해 지역 내에 머물러 있던 사람들을 대상으로 추출되었다. 이미 이주해 버린 표본을 제외함으로써 발생하는 표본 선택 편향(sampling bias)이 있을 것이다. 그러나 이 문제는 향후 연구에서 다루어져야 할 과제로 남겨 둔다."
    },
    {
        "type": "p",
        "en": "Noda village is representative of stricken coastal areas. There are three villages and four towns along the coast in Iwate prefecture. These areas have similar geographic and economic characteristics and share the same challenges such as depopulation and aging. According to the 2010 national census, population density of Noda village is 57.3 persons per square kilometer, while the average of these areas is 49.0. The proportion of the residents aged 65 or more is 30.0%, while the average for these areas is 32.6%. The share of people engaged in primary industry in Noda village is 17.7%, while the average for these areas is 20.0%.",
        "ko": "노다촌은 피해를 입은 해안 지역들을 대표한다. 이와테현 해안을 따라 3개의 촌(village)과 4개의 정(town)이 위치해 있다. 이 지역들은 유사한 지리적·경제적 특성을 지니고 있으며 인구 감소 및 고령화와 같은 동일한 과제들을 공유하고 있다. 2010년 국세조사에 따르면, 노다촌의 인구밀도는 제곱킬로미터당 57.3명인 반면 이 지역들의 평균은 49.0명이다. 65세 이상 주민 비율은 30.0%인 반면 이 지역들의 평균은 32.6%이다. 노다촌의 1차 산업 종사자 비중은 17.7%인 반면 이 지역들의 평균은 20.0%이다."
    },
    {
        "type": "h2",
        "en": "## RESULTS",
        "ko": "## RESULTS (실증 분석 결과)"
    },
    {
        "type": "p",
        "en": "Table 15.1 shows sample means and standard deviations arranged according to whether respondents wished to remain in Noda or to relocate. The intention to relocate was subjectively measured by asking the question, “From now onwards, are you planning to live in Noda village?” with three choices; (a) “want to keep living in Noda village,” (b) “want to live outside the village,” and (c) “probably live outside the village once, but want to come back sometime.” In all, 83.0% indicated they wanted to remain in Noda, 11.1% indicated they wanted to live elsewhere, and 5.9% said they probably would live elsewhere for a time but would return eventually. In the following analysis, we disregard the last group of respondents because the number of observations is insufficient to estimate separately.",
        "ko": "표 15.1(Table 15.1)은 응답자가 노다에 남기를 원하는지 아니면 이주하기를 원하는지에 따라 정리된 표본 평균과 표준편차를 보여준다. 이주 의향은 “앞으로 노다촌에서 계속 살 계획이십니까?”라는 질문에 (a) “노다촌에서 계속 살고 싶다”, (b) “마을 밖에서 살고 싶다”, (c) “아마 일단 마을 밖에서 살겠지만 언젠가는 돌아오고 싶다”라는 세 가지 선택지를 제시하여 주관적으로 측정하였다. 전체 응답자 중 83.0%가 노다에 남기를 원한다고 응답했고, 11.1%는 다른 곳에서 살기를 원한다고 답했으며, 5.9%는 당분간 다른 곳에 살겠지만 결국 돌아올 것이라고 응답하였다. 이어지는 분석에서는 관측치 수가 별도로 추정하기에 불충분하므로 마지막 집단의 응답자들은 제외하였다."
    },
    {
        "type": "p",
        "en": "From Table 15.1 we observe that primarily women and relatively young people tend to have a desire to relocate. Respondents who are married or have children were comparatively more interested in remaining in the village. Analyzing the average values for each group in Table 15.1, it is clear that incomes of respondents willing to remain in Noda were high, whereas incomes among groups wishing to relocate were low.",
        "ko": "표 15.1로부터 우리는 주로 여성과 상대적으로 젊은 사람들이 이주 욕구를 갖는 경향이 있음을 관찰할 수 있다. 기혼자이거나 자녀가 있는 응답자들은 비교적 마을에 남는 데 더 큰 관심을 보였다. 표 15.1의 각 집단별 평균값을 분석해 보면, 노다에 남고자 하는 응답자들의 소득은 높았던 반면 이주하기를 희망하는 집단들의 소득은 낮았음이 분명하다."
    },
    {
        "type": "p",
        "en": "Table 15.2 shows the results of logistic regressions to determine factors behind respondents’ intentions to relocate. The dependent variable is an indicator for hoping to live outside the village. We used logistic regression incorporating the idea of local-specific capital into Landry et al.’s (2007) evacuation-migration decision model. The merit of this model is that it allows both numerical and categorical independent variables to estimate a binary choice. The drawback of this model is that the parameter estimates are not intuitive, unlike the linear regression model, because they are interpreted as the rate of change in the logarithmic odds of intentions to relocate while the characteristics are changing.",
        "ko": "표 15.2(Table 15.2)는 응답자들의 이주 의향 이면에 있는 결정요인을 규명하기 위한 로지스틱 회귀분석(logistic regressions) 결과를 보여준다. 종속변수는 마을 밖에서 살기를 희망하는지 여부를 나타내는 지표이다. 우리는 랜드리 등(Landry et al., 2007)의 대피-이주 의사결정 모형에 장소특수적 자본 개념을 통합한 로지스틱 회귀분석을 사용하였다. 이 모형의 장점은 이분형 선택(binary choice)을 추정하는 데 수치형 독립변수와 범주형 독립변수를 모두 허용한다는 점이다. 반면 이 모형의 단점은 특성이 변화할 때 이주 의향의 로그 오즈(logarithmic odds) 변화율로 해석되기 때문에 선형 회귀모형과 달리 모수 추정치가 직관적이지 않다는 점이다."
    },
    {
        "type": "image",
        "en": "![Table 15.1: Descriptive Statistics](image-49.png)",
        "ko": "![표 15.1: 기술통계량 (Descriptive Statistics)](image-49.png)"
    },
    {
        "type": "h3",
        "en": "### Table 15.1 Descriptive Statistics",
        "ko": "### 표 15.1 기술통계량 (Table 15.1 Descriptive Statistics)"
    },
    {
        "type": "table",
        "en": "| Variable | Remain | Relocate |\n| :--- | :---: | :---: |\n| Male (1 = male, zero otherwise.) | 0.5 (0.5) | 0.31 (0.47)* |\n| Age (= years at last birthday) | 53 (12) | 41 (15)* |\n| Married (1 = married, zero otherwise) | 0.81 (0.4) | 0.62 (0.5)* |\n| Child (1 = child(ren), zero otherwise) | 0.8 (0.4) | 0.58 (0.50)* |\n| Household income (= real annual income, 10,000 yen) | 351 (234) | 308 (228) |\n| Hometown (1 = Noda, zero otherwise) | 0.77 (0.42) | 0.59 (0.49)* |\n| House ownership (1 = yes, zero otherwise) | 0.88 (0.33) | 0.64 (0.48)* |\n| Family and relatives network (= number of family and relatives) | 9.8 (9.53) | 9.2 (31.11)* |\n| Local human network (= number of friends in Noda, not include family and relatives) | 10.8 (20.33) | 7.4 (30.11)* |\n| Agriculture (1 = farms, zero otherwise) | 0.09 (0.29) | 0.02 (0.15)* |\n| Fishery (1 = fishes, zero otherwise) | 0.54 (0.23) | 0.03 (0.18) |\n| Damage to residence (1 = suffered damage beyond a specified extent, zero otherwise) | 0.36 (0.48) | 0.34 (0.48) |\n| Damage to household income (1 = real income declined, zero otherwise) | −0.34 (0.62) | −0.30 (0.66) |\n| Damage to job (1 = lost job due to the disaster, zero otherwise) | 0.05 (0.21) | 0.04 (0.19) |\n| Damage to family and relatives network (= number of predisaster family and relatives minus postdisaster) | 0.5 (3.6) | −1.7 (24.9) |\n| Damage to local human network (= number of predisaster friends minus postdisaster) | 1.4 (5.7) | −1.8 (26.3) |",
        "ko": "| 변수 (Variable) | 잔류 (Remain) | 이주 (Relocate) |\n| :--- | :---: | :---: |\n| 남성 (1 = 남성, 그 외 0) | 0.5 (0.5) | 0.31 (0.47)* |\n| 연령 (만 나이) | 53 (12) | 41 (15)* |\n| 기혼 여부 (1 = 기혼, 그 외 0) | 0.81 (0.4) | 0.62 (0.5)* |\n| 자녀 유무 (1 = 자녀 있음, 그 외 0) | 0.8 (0.4) | 0.58 (0.50)* |\n| 가구소득 (실질 연소득, 만 엔) | 351 (234) | 308 (228) |\n| 고향 여부 (1 = 노다촌 출생, 그 외 0) | 0.77 (0.42) | 0.59 (0.49)* |\n| 주택 소유 여부 (1 = 자가 소유, 그 외 0) | 0.88 (0.33) | 0.64 (0.48)* |\n| 가족·친척 네트워크 (가족 및 친척 수) | 9.8 (9.53) | 9.2 (31.11)* |\n| 지역 인적 네트워크 (가족·친척 제외 노다 내 친구 수) | 10.8 (20.33) | 7.4 (30.11)* |\n| 농업 (1 = 농업 종사, 그 외 0) | 0.09 (0.29) | 0.02 (0.15)* |\n| 어업 (1 = 어업 종사, 그 외 0) | 0.54 (0.23) | 0.03 (0.18) |\n| 주거 피해 (1 = 일정 수준 이상 피해, 그 외 0) | 0.36 (0.48) | 0.34 (0.48) |\n| 가구소득 피해 (1 = 실질 소득 감소, 그 외 0) | −0.34 (0.62) | −0.30 (0.66) |\n| 직업 피해 (1 = 재난으로 실직, 그 외 0) | 0.05 (0.21) | 0.04 (0.19) |\n| 가족·친척 네트워크 피해 (재난 전 가족·친척 수 − 재난 후) | 0.5 (3.6) | −1.7 (24.9) |\n| 지역 인적 네트워크 피해 (재난 전 친구 수 − 재난 후) | 1.4 (5.7) | −1.8 (26.3) |"
    },
    {
        "type": "p",
        "en": "*Notes: Standard errors are provided in parentheses. The sample contains 971 respondents of whom 846 indicated a desire to remain in the village and 146 indicated a desire to relocate. Asterisk means that values for those wishing to remain and to relocate differ at the 5% level of significance.*",
        "ko": "*주: 괄호 안에는 표준오차가 제시되어 있다. 표본은 총 971명의 응답자를 포함하며 이 중 846명은 마을 잔류 희망을, 146명은 이주 희망을 표시하였다(원문 주석 표기 기준). 별표(\*)는 잔류를 희망하는 집단과 이주를 희망하는 집단 간의 값이 5% 유의수준에서 차이가 있음을 의미한다.*"
    },
    {
        "type": "p",
        "en": "Model 1 indicates the estimated results of how individuals’ characteristics affect the intentions to relocate. The coefficients of male, age, and marriage were negative in the model 1. Men, the elderly, and married respondents indicated strong willingness to remain in Noda. We added the household income as one of the variables of model 2. The variables that indicate individuals’ characteristics in model 1 and 2 are equally significant.",
        "ko": "모형 1(Model 1)은 개인의 특성이 이주 의향에 어떤 영향을 미치는지에 대한 추정 결과를 나타낸다. 모형 1에서 남성, 연령 및 혼인 여부의 계수는 음(-)의 값을 보였다. 남성, 고령층 및 기혼 응답자는 노다에 남고자 하는 강한 의지를 나타내었다. 우리는 모형 2(Model 2)의 변수 중 하나로 가구소득을 추가하였다. 모형 1과 모형 2에서 개인 특성을 나타내는 변수들은 동일하게 유의하였다."
    },
    {
        "type": "p",
        "en": "Though there are natural differences between hurricanes and earthquakes,[^9] we find some similarities between the determinants of returning to the home after Hurricane Katrina and those of staying at the home after the Great East Japan earthquake. Jeffrey Groen and Anne Polivka (2010) found that male and older evacuees were more likely to return than female and younger evacuees.",
        "ko": "허리케인과 지진 사이에는 자연적 차이가 존재하지만,[^9] 우리는 허리케인 카트리나 이후 고향으로 귀환하는 결정요인과 동일본 대지진 이후 고향에 머무르는 결정요인 사이에 몇 가지 유사점이 있음을 발견하였다. 제프리 그로엔과 앤 폴리브카(Jeffrey Groen & Anne Polivka, 2010)는 남성 및 고령의 대피자가 여성 및 젊은 대피자보다 귀환할 가능성이 더 높다는 사실을 밝혀냈다."
    },
    {
        "type": "p",
        "en": "Our study also suggests that male and elderly people tend to stay in the home town.[^10] The expected gains from staying is so high for men because men tend to have more opportunities to work than women. Traditionally, men are expected to inherit family businesses or family estates, which is a kind of local-specific capital. Elderly people find it difficult to prepare sufficient money for moving or to build a new human network after relocating.",
        "ko": "본 연구 역시 남성 및 고령자가 고향에 머무르는 경향이 있음을 시사한다.[^10] 남성은 여성보다 일할 기회가 더 많은 경향이 있기 때문에 잔류로부터 얻는 기대 이득이 매우 높다. 전통적으로 남성은 일종의 장소특수적 자본에 해당하는 가업이나 가산(family estates)을 승계할 것으로 기대된다. 고령자들은 이주를 위한 충분한 자금을 마련하거나 이주 후 새로운 인적 네트워크를 구축하는 데 어려움을 겪는다."
    },
    {
        "type": "image",
        "en": "![Table 15.2: Factors Contributing to Intentions to Relocate](image-50.png)",
        "ko": "![표 15.2: 이주 의향에 기여하는 요인 (Factors Contributing to Intentions to Relocate)](image-50.png)"
    },
    {
        "type": "h3",
        "en": "### Table 15.2 Factors Contributing to Intentions to Relocate",
        "ko": "### 표 15.2 이주 의향 결정요인 (Table 15.2 Factors Contributing to Intentions to Relocate)"
    },
    {
        "type": "table",
        "en": "| Variable | Model 1 | Model 2 | Model 3 |\n| :--- | :---: | :---: | :---: |\n| Male | −0.85<sup>***</sup> (−0.22) | −0.75<sup>***</sup> (−0.23) | −0.55<sup>*</sup> (0.28) |\n| Age | −0.06<sup>***</sup> (−0.09) | −0.06<sup>***</sup> (−0.01) | −0.06<sup>***</sup> (0.01) |\n| Married | −0.72<sup>**</sup> (−0.29) | −0.59<sup>*</sup> (−0.31) | −0.89<sup>**</sup> (0.38) |\n| Child | 0.10 (−0.32) | 0.14 (−0.33) | −0.01 (0.39) |\n| Household income | | −0.001<sup>*</sup> (0.001) | −0.001 (0.001) |\n| Hometown | | | −1.10<sup>***</sup> (0.30) |\n| House ownership | | | −0.67<sup>**</sup> (0.30) |\n| Family and relatives network | | | 0.01 (0.01) |\n| Local human network | | | −0.01 (0.01) |\n| Agriculture | | | −0.52 (0.75) |\n| Fishery | | | −0.14 (0.59) |\n| Number of observations | 971 | 912 | 710 |\n| Pseudo R<sup>2</sup> | 0.14 | 0.13 | 0.18 |\n| Log L | −321.55 | −294.01 | −213.74 |",
        "ko": "| 변수 (Variable) | 모형 1 (Model 1) | 모형 2 (Model 2) | 모형 3 (Model 3) |\n| :--- | :---: | :---: | :---: |\n| 남성 (Male) | −0.85<sup>***</sup> (−0.22) | −0.75<sup>***</sup> (−0.23) | −0.55<sup>*</sup> (0.28) |\n| 연령 (Age) | −0.06<sup>***</sup> (−0.09) | −0.06<sup>***</sup> (−0.01) | −0.06<sup>***</sup> (0.01) |\n| 기혼 (Married) | −0.72<sup>**</sup> (−0.29) | −0.59<sup>*</sup> (−0.31) | −0.89<sup>**</sup> (0.38) |\n| 자녀 (Child) | 0.10 (−0.32) | 0.14 (−0.33) | −0.01 (0.39) |\n| 가구소득 (Household income) | | −0.001<sup>*</sup> (0.001) | −0.001 (0.001) |\n| 고향 (Hometown) | | | −1.10<sup>***</sup> (0.30) |\n| 주택 소유 (House ownership) | | | −0.67<sup>**</sup> (0.30) |\n| 가족·친척 네트워크 | | | 0.01 (0.01) |\n| 지역 인적 네트워크 | | | −0.01 (0.01) |\n| 농업 (Agriculture) | | | −0.52 (0.75) |\n| 어업 (Fishery) | | | −0.14 (0.59) |\n| 관측치 수 (Observations) | 971 | 912 | 710 |\n| Pseudo R<sup>2</sup> | 0.14 | 0.13 | 0.18 |\n| Log L | −321.55 | −294.01 | −213.74 |"
    },
    {
        "type": "p",
        "en": "*Notes: The dependent variable is an indicator for hoping to live outside the village. Standard errors are provided in parentheses. \\*\\*\\*, \\*\\* and \\* denote significance at 1%, 5%, and 10%, respectively.*",
        "ko": "*주: 종속변수는 마을 밖에서 살기를 희망하는지 여부를 나타내는 지표이다. 괄호 안에는 표준오차가 제시되어 있다. \*\*\*, \*\* 및 \*는 각각 1%, 5%, 10% 수준에서의 통계적 유의성을 나타낸다.*"
    },
    {
        "type": "p",
        "en": "As Groen and Polivka found, our results show that respondents from low-income families indicated a reduced likelihood of remaining, which accords with the compensating wage hypothesis. Moreover, the variables of location-specific capitals are included in model 3. Our results suggest that the effect of “connection to place” or “sense of place” have a negative effect on propensity to relocate, because the sign of hometown dummy is negative. It accords with Landry et al.’s (2007) original conjecture, though they obtained an opposite result.",
        "ko": "그로엔과 폴리브카가 발견한 바와 같이, 우리의 결과 역시 저소득 가구 출신 응답자들이 잔류할 가능성이 낮음을 보여주며 이는 보상임금가설과 부합한다. 더욱이 모형 3에는 장소특수적 자본 변수들이 포함되었다. 고향 더미(hometown dummy)의 부호가 음(-)이므로, 우리의 결과는 '장소와의 연결' 또는 '장소감'의 효과가 이주 성향에 부정적(감소시키는) 영향을 미침을 시사한다. 이는 랜드리 등(Landry et al., 2007)이 비록 상반된 실증 결과를 얻기는 했으나 본래 세웠던 추측과 일치한다."
    },
    {
        "type": "p",
        "en": "Landry et al. hypothesized that sense of place would be stronger among people who had roots in a certain region that Hurricane Katrina hit, and thus the likelihood of return after evacuation would be greater, but their data did not support this contention. To give a possible explanation for it, they suggested that the extent of damage tends to cause more distress to people with deep roots in a particular environment, which is called “solastalgia” (Albrecht, 2006). In other words, people with deeper connections to place might be more highly traumatized and less likely to return. Solastalgia is the distress that is produced by environmental change impacting on people, while they are directly connected to their home environment (Albrecht et al., 2007).",
        "ko": "랜드리 등은 허리케인 카트리나가 강타한 특정 지역에 뿌리를 둔 사람들 사이에서 장소감이 더 강할 것이며, 따라서 대피 후 귀환 가능성이 더 클 것이라는 가설을 세웠으나 그들의 데이터는 이러한 주장을 뒷받침하지 않았다. 이에 대한 가능한 설명을 제시하기 위해, 그들은 피해 정도가 특정 환경에 깊은 뿌리를 둔 사람들에게 더 큰 고통을 초래하는 경향이 있으며 이를 '솔라스탈지아(solastalgia)'라고 부른다고 제안하였다(Albrecht, 2006). 다시 말해, 장소와 더 깊은 연계를 맺고 있는 사람들은 더 큰 트라우마를 입어 귀환할 가능성이 더 낮을 수 있다는 것이다. 솔라스탈지아란 사람들이 자신의 고향 환경에 직접 연결되어 있는 상태에서 환경 변화가 그들에게 충격을 가할 때 발생하는 심리적 고통을 뜻한다(Albrecht et al., 2007)."
    },
    {
        "type": "p",
        "en": "The home ownership dummy also displays a negative effect on respondents’ desire to relocate. However, the negative effect is smaller than we had expected, as the absolute value of coefficient of home ownership is less than that of hometown. In Japan, home ownership is a very important factor to determine the place of residence, because the liquidity of residential house is low while the house prices are high. However, in the coastal area that is stricken by the Great East Japan earthquake, home ownership can be thought as less important to determine the place of residence because the home prices are relatively low compared to the urban areas. On the other hand, hometown is an essential factor to determine where to live because hometown is the base of blood relationship and connection to place.",
        "ko": "주택 소유 더미 역시 응답자의 이주 욕구에 음(-)의 영향을 미친다. 그러나 주택 소유 계수의 절대값이 고향 계수의 절대값보다 작기 때문에 그 음의 효과는 우리가 예상했던 것보다 작다. 일본에서 주택 소유는 주택 가격이 높은 반면 주거용 주택의 유동성이 낮기 때문에 거주지를 결정하는 데 매우 중요한 요인이다. 그러나 동일본 대지진 피해를 입은 해안 지역에서는 도시 지역에 비해 주택 가격이 상대적으로 낮기 때문에 주택 소유가 거주지를 결정하는 데 덜 중요한 요인으로 간주될 수 있다. 반면, 고향은 혈연관계와 장소와의 연결의 기반이기 때문에 어디서 살지를 결정하는 데 필수적인 요인이다."
    },
    {
        "type": "p",
        "en": "It is commonly thought that the intention to stay is stronger among persons who have a network of family and relatives. However, the presence of family and relatives did not display the expected results in the model 3. Furthermore, we could not obtain statistically sound results from dummies for location-specific industries.",
        "ko": "일반적으로 가족 및 친척 네트워크를 가진 사람들 사이에서 잔류 의향이 더 강할 것이라고 생각된다. 그러나 모형 3에서 가족과 친척의 존재는 기대했던 결과를 보이지 않았다. 게다가 장소특수적 산업에 대한 더미 변수들로부터도 통계적으로 유의미한 결과를 얻지 못하였다."
    },
    {
        "type": "p",
        "en": "We examine how the disaster influenced respondents’ intentions to relocate. Using the logit model shown in Table 15.3, we regressed the effect of the 2011 disaster by employing five variables. The first variable describes whether a respondent’s residence suffered damage beyond a specified extent. The second variable indicates whether respondents’ real income declined, remained unchanged, or increased. The third variable is a dummy indicating whether respondents lost their jobs due to the disaster. We asked how many family members, relatives, and local associates the respondent could communicate with compared to the predisaster period and calculated the numerical difference between post- and predisaster. The fourth and fifth variables are concerning family and relatives and local associates, respectively.",
        "ko": "우리는 재난이 응답자의 이주 의향에 어떠한 영향을 미쳤는지 검토한다. 표 15.3(Table 15.3)에 제시된 로짓 모형을 사용하여, 우리는 다섯 가지 변수를 투입해 2011년 재난의 효과를 회귀분석하였다. 첫 번째 변수는 응답자의 주택이 특정 수준 이상의 피해를 입었는지 여부를 나타낸다. 두 번째 변수는 응답자의 실질 소득이 감소했는지, 변함없는지, 또는 증가했는지를 나타낸다. 세 번째 변수는 응답자가 재난으로 인해 일자리를 잃었는지 여부를 나타내는 더미 변수이다. 우리는 응답자에게 재난 전 기간과 비교해 얼마나 많은 가족, 친척 및 지역 지인과 소통할 수 있는지 질문하고 재난 후와 재난 전 사이의 수치 차이를 계산하였다. 네 번째와 다섯 번째 변수는 각각 가족 및 친척, 그리고 지역 지인에 관한 것이다."
    },
    {
        "type": "p",
        "en": "Results were not significant for variables except changes in the number of local associates (variable Damage to Local Human Network). Although depopulation is a concern in the stricken area, our results indicate that the occurrence of the disaster was not the main factor strengthening respondents’ intentions to relocate. As Table 15.3 indicates, loss of local human networks was more likely to drive respondents’ intention to relocate in the village. Note that loss of local human networks is captured by a negative value in “Damage to Local Human Networks.” The results of Table 15.3 mean that loss of human networks tends to raise the propensity to relocate. When local human network is lost, support for living cannot be expected. This is similar to Thiede and Brown’s (2013) findings that local ties served as a “binding” force to lower respondents’ propensity or ability to evacuate when Hurricane Katrina approached.",
        "ko": "지역 지인 수의 변화('지역 인적 네트워크 피해[Damage to Local Human Network]' 변수)를 제외한 다른 변수들의 결과는 유의하지 않았다. 피해 지역에서 인구 감소가 우려되고 있음에도 불구하고, 우리의 결과는 재난의 발생 자체는 응답자들의 이주 의향을 강화한 주된 요인이 아니었음을 시사한다. 표 15.3이 보여주듯이, 지역 인적 네트워크의 상실이 마을 내 응답자들의 이주 의향을 추동할 가능성이 더 높았다. 지역 인적 네트워크의 상실이 '지역 인적 네트워크 피해'에서 음(-)의 값으로 포착된다는 점에 유의하라. 표 15.3의 결과는 인적 네트워크의 상실이 이주 성향을 높이는 경향이 있음을 의미한다. 지역 인적 네트워크를 잃게 되면 생활에 대한 지원을 기대할 수 없게 된다. 이는 허리케인 카트리나가 접근했을 때 지역 유대가 응답자들의 대피 성향이나 능력을 낮추는 '결속력(binding force)'으로 작용했다는 티데와 브라운(Thiede & Brown, 2013)의 발견과 유사하다."
    },
    {
        "type": "image",
        "en": "![Table 15.3: Effects of the 2011 Disaster on Intentions to Relocate](image-51.png)",
        "ko": "![표 15.3: 2011년 재난이 이주 의향에 미친 영향 (Effects of the 2011 Disaster on Intentions to Relocate)](image-51.png)"
    },
    {
        "type": "h3",
        "en": "### Table 15.3 Effects of the 2011 Disaster on Intentions to Relocate",
        "ko": "### 표 15.3 2011년 재난이 이주 의향에 미친 영향 (Table 15.3 Effects of the 2011 Disaster on Intentions to Relocate)"
    },
    {
        "type": "table",
        "en": "| Variable | |\n| :--- | :---: |\n| Damage to residence | 0.25 (0.25) |\n| Damage to household income | 0.04 (0.20) |\n| Damage to job | −0.15 (0.63) |\n| Damage to family and relatives network | 0.03 (0.03) |\n| Damage to local human network | −0.05<sup>**</sup> (0.02) |\n| Number of observations | 669 |\n| Pseudo R<sup>2</sup> | 0.018 |\n| Log L | −238.56 |",
        "ko": "| 변수 (Variable) | |\n| :--- | :---: |\n| 주거 피해 (Damage to residence) | 0.25 (0.25) |\n| 가구소득 피해 (Damage to household income) | 0.04 (0.20) |\n| 직업 피해 (Damage to job) | −0.15 (0.63) |\n| 가족·친척 네트워크 피해 | 0.03 (0.03) |\n| 지역 인적 네트워크 피해 | −0.05<sup>**</sup> (0.02) |\n| 관측치 수 (Observations) | 669 |\n| Pseudo R<sup>2</sup> | 0.018 |\n| Log L | −238.56 |"
    },
    {
        "type": "p",
        "en": "*Notes: The dependent variable is an indicator for hoping to live outside the village. Standard errors are provided in parentheses. \\*\\* denotes significance at 5%.*",
        "ko": "*주: 종속변수는 마을 밖에서 살기를 희망하는지 여부를 나타내는 지표이다. 괄호 안에는 표준오차가 제시되어 있다. \*\*는 5% 수준에서의 유의성을 나타낸다.*"
    },
    {
        "type": "p",
        "en": "The Great East Japan earthquake created massive physical damage and altered the socioeconomic environment of daily life. Table 15.4 shows the results of estimation that clarify how intentions to relocate varied between two groups—those who suffered damage to residence from the 2011 disaster and those who did not. Among both groups, only age presents statistically stable results. Older respondents in both groups showed a strong intention to remain in place.",
        "ko": "동일본 대지진은 막대한 물리적 피해를 초래하고 일상생활의 사회경제적 환경을 변화시켰다. 표 15.4(Table 15.4)는 2011년 재난으로 인해 주택 피해를 입은 집단과 입지 않은 집단이라는 두 집단 사이에서 이주 의향이 어떻게 달라졌는지를 규명한 추정 결과를 보여준다. 두 집단 모두에서 오직 연령(age)만이 통계적으로 안정적인 결과를 나타냈다. 두 집단의 고령 응답자들은 모두 그 자리에 머무르려는 강한 의향을 보였다."
    },
    {
        "type": "p",
        "en": "The coefficient for the hometown dummy is statistically negative for both groups. It suggests that there is a strong effect of “connection to place” or “sense of place” because hometown dummy has a negative effect on intention to relocate, irrespective of the severity of damage to residence. The coefficient for home ownership is significantly negative for the group that suffered no damage from the disaster, while home ownership does not strengthen the model for people who suffered damage from the disaster. As Paxson and Rouse (2008) and Groen and Polivka (2010) suggest, the predisaster stock of location-specific capital may not influence the migration decision for people who experienced high levels of damage. It is noteworthy that this contrasts with the hometown effect mentioned earlier.",
        "ko": "고향 더미(hometown dummy)의 계수는 두 집단 모두에서 통계적으로 유의한 음(-)의 값을 가진다. 이는 주택 피해의 심각도와 무관하게 고향 더미가 이주 의향에 음의 효과를 미치므로, '장소와의 연결' 또는 '장소감'의 강력한 효과가 존재함을 시사한다. 주택 소유(home ownership) 계수는 재난으로부터 아무런 피해를 입지 않은 집단에서는 유의하게 음(-)의 값을 나타낸 반면, 재난으로 피해를 입은 사람들의 경우에는 주택 소유가 모형을 강화하지 못하였다. 팩슨과 루스(2008) 및 그로엔과 폴리브카(2010)가 제시하듯이, 높은 수준의 피해를 경험한 사람들에게는 재난 전 장소특수적 자본 스톡이 이주 결정에 영향을 미치지 못할 수 있다. 이것이 앞서 언급한 고향 효과와 대조를 이룬다는 점은 주목할 만하다."
    },
    {
        "type": "image",
        "en": "![Table 15.4: Extent of Damage Suffered and its Effect on Intentions to Relocate](image-52.png)",
        "ko": "![표 15.4: 피해 정도와 이주 의향에 미친 영향 (Extent of Damage Suffered and its Effect on Intentions to Relocate)](image-52.png)"
    },
    {
        "type": "h3",
        "en": "### Table 15.4 Extent of Damage Suffered and its Effect on Intentions to Relocate",
        "ko": "### 표 15.4 피해 정도와 이주 의향에 미친 영향 (Table 15.4 Extent of Damage Suffered and its Effect on Intentions to Relocate)"
    },
    {
        "type": "table",
        "en": "| Variable | Damaged | Nondamaged |\n| :--- | :---: | :---: |\n| Male | −0.42 (0.44) | −0.81<sup>**</sup> (0.39) |\n| Age | −0.06<sup>***</sup> (0.02) | −0.05<sup>***</sup> (0.02) |\n| Married | −0.94 (0.64) | −0.92<sup>*</sup> (0.49) |\n| Child | 0.75 (0.64) | −0.25 (0.53) |\n| Household income | −0.001 (0.001) | −0.001 (0.001) |\n| Hometown | −1.08<sup>**</sup> (0.49) | −0.93<sup>**</sup> (0.39) |\n| House ownership | 0.28 (0.48) | −1.10<sup>***</sup> (0.42) |\n| Family and relatives network | −0.13<sup>**</sup> (0.05) | 0.02 (0.02) |\n| Local human network | −0.03 (0.05) | −0.01 (0.02) |\n| Agriculture | −14.96 (1809) | −0.66 (1.06) |\n| Fishery | −16.19 (1626) | 0.65 (0.62) |\n| Number of observations | 266 | 440 |\n| Pseudo R<sup>2</sup> | 0.253 | 0.215 |\n| Log L | −78.79 | −120.63 |",
        "ko": "| 변수 (Variable) | 피해 집단 (Damaged) | 비피해 집단 (Nondamaged) |\n| :--- | :---: | :---: |\n| 남성 (Male) | −0.42 (0.44) | −0.81<sup>**</sup> (0.39) |\n| 연령 (Age) | −0.06<sup>***</sup> (0.02) | −0.05<sup>***</sup> (0.02) |\n| 기혼 (Married) | −0.94 (0.64) | −0.92<sup>*</sup> (0.49) |\n| 자녀 (Child) | 0.75 (0.64) | −0.25 (0.53) |\n| 가구소득 (Household income) | −0.001 (0.001) | −0.001 (0.001) |\n| 고향 (Hometown) | −1.08<sup>**</sup> (0.49) | −0.93<sup>**</sup> (0.39) |\n| 주택 소유 (House ownership) | 0.28 (0.48) | −1.10<sup>***</sup> (0.42) |\n| 가족·친척 네트워크 | −0.13<sup>**</sup> (0.05) | 0.02 (0.02) |\n| 지역 인적 네트워크 | −0.03 (0.05) | −0.01 (0.02) |\n| 농업 (Agriculture) | −14.96 (1809) | −0.66 (1.06) |\n| 어업 (Fishery) | −16.19 (1626) | 0.65 (0.62) |\n| 관측치 수 (Observations) | 266 | 440 |\n| Pseudo R<sup>2</sup> | 0.253 | 0.215 |\n| Log L | −78.79 | −120.63 |"
    },
    {
        "type": "p",
        "en": "*Notes: The dependent variable is an indicator for hoping to live outside the village. Standard errors are provided in parentheses. \\*\\*\\*, \\*\\* and \\* denote significance at 1%, 5%, and 10%, respectively.*",
        "ko": "*주: 종속변수는 마을 밖에서 살기를 희망하는지 여부를 나타내는 지표이다. 괄호 안에는 표준오차가 제시되어 있다. \*\*\*, \*\* 및 \*는 각각 1%, 5%, 10% 수준에서의 유의성을 나타낸다.*"
    },
    {
        "type": "p",
        "en": "Furthermore, the effect of losing their network of family and relatives on intentions to remain was profoundly negative and significant among the group that suffered damage. Respondents who lost much of material assets value nonmaterial assets like human networks especially with family and relatives. Our results do not find a significant local network effect, contrary to the results of Thiede and Brown (2013). This is partly because we differentiate networks of local associates from that of family and relatives, though local associates live near respondents’ residences.",
        "ko": "나아가 피해를 입은 집단에서는 가족 및 친척 네트워크를 보유하는 것(및 상실)이 잔류 의향에 미치는 효과가 매우 유의하였다(즉, 가족·친척 네트워크가 클수록 이주 의향이 유의하게 감소). 물질적 자산을 많이 상실한 응답자들은 특히 가족 및 친척과의 인적 네트워크와 같은 비물질적 자산에 큰 가치를 둔다. 우리의 결과는 티데와 브라운(Thiede & Brown, 2013)의 결과와 달리 유의미한 지역 지인 네트워크 효과를 발견하지 못하였다. 이는 비록 지역 지인들이 응답자의 거주지 근처에 살고 있더라도 우리가 지역 지인 네트워크를 가족 및 친척 네트워크와 구분하여 측정했기 때문이기도 하다."
    },
    {
        "type": "p",
        "en": "It is because of the specificity of social network in Japan why family and relatives are significant, while local associates are not. In general, loan transactions are rarely carried out with local associates, while it is possible to make a loan transaction with family and relatives. Transactions of land and house with relatives are also observed in rural areas. We think that such differences between relatives and local associates are reflected in our results.",
        "ko": "지역 지인은 유의하지 않은 반면 가족과 친척이 유의하게 나타난 이유는 일본 사회연결망의 특수성 때문이다. 일반적으로 지역 지인과는 금전 대차 거래가 거의 이루어지지 않는 반면, 가족 및 친척과는 대출 거래를 하는 것이 가능하다. 농촌 지역에서는 친척과의 토지 및 주택 거래 역시 관찰된다. 우리는 친척과 지역 지인 사이의 그러한 차이가 우리의 연구 결과에 반영되었다고 생각한다."
    },
    {
        "type": "p",
        "en": "Jacob Vigdor (2008) argues whether the destructed city of New Orleans should be fully rebuilt after Hurricane Katrina’s attack, by comparing with other recovered cities from disaster or war and examining Katrina’s impacts on the population, housing and labor markets of New Orleans. He states that many of the cities that have recovered successfully have regained somewhat through economic booms. On the other hand, New Orleans has lost its original economic rationale and been declining for quite a long time. As Vigdor pointed out, whether the city will come back is fundamentally an economic problem. However, we think that it is important to evaluate the value of local-specific capital to make cost-benefit comparison for rebuilding. If people do not come back, the city also does not come back.",
        "ko": "제이콥 빅도르(Jacob Vigdor, 2008)는 재난이나 전쟁으로부터 회복한 다른 도시들과 비교하고 카트리나가 뉴올리언스의 인구, 주택 및 노동시장에 미친 영향을 검토함으로써, 허리케인 카트리나의 강타 이후 파괴된 뉴올리언스 시를 완전히 재건해야 하는지 여부를 논하였다. 그는 성공적으로 회복한 많은 도시들이 어느 정도 경제 호황을 통해 되살아났다고 진술한다. 반면 뉴올리언스는 본래의 경제적 근거를 상실했으며 상당히 오랜 기간 동안 쇠퇴해 오고 있었다. 빅도르가 지적했듯이 도시가 되살아날 것인지 여부는 근본적으로 경제적 문제이다. 그러나 우리는 재건에 대한 비용-편익 비교를 수행하기 위해 장소특수적 자본의 가치를 평가하는 것이 중요하다고 생각한다. 사람들이 돌아오지 않으면 도시 역시 돌아오지 않는다."
    },
    {
        "type": "p",
        "en": "We think that human networks are important to think about when considering reconstruction from the disaster. Rebuilding human networks raises the villager’s utility of staying, leads to prevention of out-migration, and contributes to reconstruction of the village. Our findings echo Cathrine Brun’s insight that networks help to maintain cultural continuity and everyday practices, thus developing “translocal” connections. Migrants can rely on these connections both during and after displacement as they can act as “a coping strategy and starting point for life in a new place” (Brun, 2005, p. 18).",
        "ko": "우리는 재난으로부터의 재건을 고려할 때 인적 네트워크가 중요하게 사고되어야 한다고 생각한다. 인적 네트워크를 재건하는 것은 주민의 잔류 효용을 높이고, 인구 유출 방지로 이어지며, 마을의 재건에 기여한다. 우리의 발견은 네트워크가 문화적 연속성과 일상적 관행을 유지하도록 도와 '초지역적(translocal)' 연결을 발전시킨다는 캐서린 브룬(Cathrine Brun)의 통찰과 공명한다. 이주자들은 이러한 연결이 “대처 전략이자 새로운 곳에서의 삶을 위한 출발점”(Brun, 2005, p. 18)으로 작용할 수 있기 때문에 실향 중과 실향 이후 모두 이 연결에 의지할 수 있다."
    },
    {
        "type": "h2",
        "en": "## CONCLUSIONS",
        "ko": "## CONCLUSIONS (결론)"
    },
    {
        "type": "p",
        "en": "Theories that emphasize purely economic factors fail to capture the broader social framework in which decisions to migrate are taken. This chapter has clarified several factors affecting the intention to relocate among the people of Noda village in northern Japan following the Great East Japan earthquake. Our survey results show that young, female, and unmarried respondents expressed greater intentions to relocate and that respondents from high-income families indicated greater likelihood of remaining, a finding that accords with the compensating wage hypothesis.[^11] The home ownership and hometown dummy variables display significant and strong effects.",
        "ko": "순수하게 경제적 요인만을 강조하는 이론들은 이주 결정이 이루어지는 더 광범위한 사회적 틀을 포착하지 못한다. 본 장은 동일본 대지진 이후 일본 북부 노다촌 주민들의 이주 의향에 영향을 미치는 여러 요인을 규명하였다. 우리의 설문조사 결과는 젊은 층, 여성, 그리고 미혼 응답자들이 더 큰 이주 의향을 표명했으며, 고소득 가구 출신 응답자들이 잔류할 가능성이 더 높았음을 보여주는데 이는 보상임금가설과 일치하는 발견이다.[^11] 주택 소유 및 고향 더미 변수는 유의하고 강력한 효과를 나타낸다."
    },
    {
        "type": "p",
        "en": "Direct damage to residence, job, or income did not significantly affect respondents’ intentions to relocate. Unlike the case of Hurricane Katrina, residential damage did not exert a presiding influence on Noda residents’ decisions to relocate. One reason is that they developed strong ties by helping each other overcome difficulties following the earthquake and in doing so formed location-specific capital. Another reason is that, as the compensating wage hypothesis suggests, the expected benefit from relocating is so small that people tend to remain in the village.",
        "ko": "주거, 직업 또는 소득에 대한 직접적인 피해는 응답자들의 이주 의향에 유의한 영향을 미치지 않았다. 허리케인 카트리나 사례와 달리, 주거 피해는 노다 주민들의 이주 결정에 지배적인 영향력을 행사하지 않았다. 한 가지 이유는 그들이 지진 이후 어려움을 극복하기 위해 서로 도우면서 강한 유대를 발전시켰고, 그렇게 함으로써 장소특수적 자본을 형성했기 때문이다. 또 다른 이유는 보상임금가설이 시사하듯이 이주로부터 얻는 기대 편익이 매우 작아 사람들이 마을에 머무르는 경향이 있기 때문이다."
    },
    {
        "type": "p",
        "en": "However, those who suffered greater devastation to personal networks expressed stronger intentions to leave the village. We analyzed how the disaster affected respondents’ intentions to relocate. We found that home ownership was negatively correlated to the decision to relocate among respondents whose homes were not damaged. However, among the group harmed by the 2011 disaster, loss of personal networks had a negative and significant effect on intentions to remain in the area. In other words, the loss of their network of family and relatives rather than material capital stands out as a main motivation to leave the area.",
        "ko": "그러나 개인적 네트워크에 더 큰 파괴를 겪은 사람들은 마을을 떠나려는 더 강한 의향을 표명하였다. 우리는 재난이 응답자들의 이주 의향에 어떻게 영향을 미쳤는지 분석하였다. 우리는 주택이 파손되지 않은 응답자들 사이에서는 주택 소유가 이주 결정과 음(-)의 상관관계가 있음을 발견하였다. 그러나 2011년 재난으로 피해를 입은 집단에서는 개인적 네트워크의 상실이 그 지역에 남으려는 의향에 부정적이고 유의미한 영향을 미쳤다. 즉, 물질적 자본보다는 가족과 친척 네트워크의 상실이 그 지역을 떠나는 주된 동기로 두드러진다."
    },
    {
        "type": "p",
        "en": "Our results suggest an important message for authorities who create and implement reconstruction policy following natural disasters—that is, it is highly important to make initiatives based on residential ownership as location-specific capital. Also, for residents suffering from disaster, reconstructing the network of family and relatives is more essential than residence rebuilding. As one of the reconstruction processes of the Great East Japan earthquake, residential districts are being transferred to new places. This study shows that reconstruction authorities must consider residential reconstruction and reconstruction of human networks simultaneously.",
        "ko": "우리의 연구 결과는 자연재해 이후 재건 정책을 수립하고 실행하는 당국자들에게 중요한 메시지를 시사한다—즉, 장소특수적 자본으로서의 주거 소유에 기반한 시책을 마련하는 것이 매우 중요하다는 것이다. 또한, 재난으로 고통받는 주민들에게는 주택을 재건하는 것보다 가족과 친척의 네트워크를 재건하는 것이 더욱 본질적이다. 동일본 대지진의 재건 과정 중 하나로서, 주거 지구들이 새로운 장소로 이전되고 있다. 본 연구는 재건 당국이 주거지의 재건과 인적 네트워크의 재건을 반드시 동시에 고려해야 함을 보여준다."
    },
    {
        "type": "p",
        "en": "In creating recovery policies that consider population mobility, it is crucial for policy makers to understand what drives peoples’ intention to relocate following a natural disaster. In examining relocation following the 2011 earthquake and tsunami, we clarify how extensively loss of economic activity such as employment or of human networks affects Noda villagers’ intentions to relocate. Policies intended to financially bolster locales devastated by disasters can perhaps restore economic activity, but they cannot necessarily restore human networks.",
        "ko": "인구 이동성을 고려한 복구 정책을 수립함에 있어, 정책 입안자들이 자연재해 이후 사람들의 이주 의향을 추동하는 원인이 무엇인지를 이해하는 것은 결정적이다. 2011년 지진 및 쓰나미 이후의 이주를 검토함으로써, 우리는 고용과 같은 경제 활동의 상실이나 인적 네트워크의 상실이 노다 마을 주민들의 이주 의향에 얼마나 광범위하게 영향을 미치는지를 규명하였다. 재난으로 피폐해진 지역을 재정적으로 부양하려는 정책들은 어쩌면 경제 활동을 회복시킬 수는 있을지 몰라도, 인적 네트워크까지 반드시 복원해 줄 수 있는 것은 아니다."
    },
    {
        "type": "h3",
        "en": "### FOOTNOTES",
        "ko": "### 각주 (FOOTNOTES)"
    },
    {
        "type": "p",
        "en": "[^1]: The population for Noda was 5285 in 1990, while it becomes 4494 in 2014.",
        "ko": "[^1]: 노다촌의 인구는 1990년에 5,285명이었으나, 2014년에는 4,494명이 되었다."
    },
    {
        "type": "p",
        "en": "[^2]: According to Population Census (Statistics Bureau), the rural area of Japan has lost its population, irrespective of the earthquake. The rural part of Iwate prefecture that was stricken has decreased its population by 7.4% from 2010 (pre disaster) to 2015 (post disaster), while the rural part of Akita prefecture that was not stricken has decreased by 9.0% in the same period.",
        "ko": "[^2]: 일본 국세조사(통계국)에 따르면, 일본의 농촌 지역은 지진과 무관하게 인구가 감소해 왔다. 피해를 입은 이와테현 농촌 지역의 인구는 2010년(재난 전)에서 2015년(재난 후)까지 7.4% 감소한 반면, 피해를 입지 않은 아키타현 농촌 지역은 같은 기간 동안 9.0% 감소하였다."
    },
    {
        "type": "p",
        "en": "[^3]: We can no longer conduct any follow-up survey, such as to what extent intention to relocate is correlated with actual relocation. Because the personal information protection law did not permit individual identifications from our survey, we cannot connect between expected intention and actual behavior.",
        "ko": "[^3]: 이주 의향이 실제 이주와 어느 정도로 상관관계가 있는지와 같은 후속 조사는 더 이상 수행할 수 없다. 개인정보보호법상 우리의 설문조사에서 개인 식별이 허용되지 않았기 때문에, 예상된 의향과 실제 행동 간을 연결할 수 없다."
    },
    {
        "type": "p",
        "en": "[^4]: Japanese call it *Otagai-sama*, which means cancelling each other, and value it.",
        "ko": "[^4]: 일본인들은 이를 서로 상쇄한다는 의미의 *오타가이사마(Otagai-sama)*라고 부르며 소중한 가치로 여긴다."
    },
    {
        "type": "p",
        "en": "[^5]: Spatial proximity does not simply mean social connection. The social networks that had already been built before the disaster play vital roles after the disaster.",
        "ko": "[^5]: 공간적 근접성이 단순히 사회적 연결을 의미하지는 않는다. 재난 이전에 이미 구축되어 있던 사회연결망이 재난 이후 사활적인 역할을 수행한다."
    },
    {
        "type": "p",
        "en": "[^6]: Aldrich and Sawada (2015) selected crimes per 1000 residents as social capital proxies, while our study measured the level of social capital using the number of social network members.",
        "ko": "[^6]: 알드리치와 사와다(Aldrich & Sawada, 2015)는 주민 1,000명당 범죄 건수를 사회자본의 대리변수로 선택한 반면, 본 연구는 사회연결망 구성원 수를 사용하여 사회자본의 수준을 측정하였다."
    },
    {
        "type": "p",
        "en": "[^7]: Location-specific capital also includes noneconomic attachments, like the attachment to place. In other words, it is used as both economic and noneconomic capital.",
        "ko": "[^7]: 장소특수적 자본에는 장소에 대한 애착과 같은 비경제적 애착도 포함된다. 다시 말해, 이는 경제적 자본과 비경제적 자본 모두로 사용된다."
    },
    {
        "type": "p",
        "en": "[^8]: This survey was conducted in February 2013, which was almost two years after the earthquake.",
        "ko": "[^8]: 본 설문조사는 지진 발생으로부터 거의 2년이 지난 2013년 2월에 실시되었다."
    },
    {
        "type": "p",
        "en": "[^9]: Concerning about migration associated with the disaster, we cannot evacuate prior to earthquake, though evacuation prior to hurricane is possible.",
        "ko": "[^9]: 재난과 관련된 이주에 있어, 허리케인 이전에는 사전 대피가 가능하지만 지진 이전에는 사전 대피가 불가능하다."
    },
    {
        "type": "p",
        "en": "[^10]: The variables such as age, sex, and marital status are control variables to identify the effect of human networks in the regression analysis. So we hesitate to interpret the results by connecting such variables with the role of social networks. The meanings of the results can be explained by the economic reasons.",
        "ko": "[^10]: 연령, 성별 및 혼인 상태와 같은 변수들은 회귀분석에서 인적 네트워크의 효과를 식별하기 위한 통제변수이다. 따라서 이러한 변수들을 사회연결망의 역할과 결부시켜 결과를 해석하는 데에는 신중을 기한다. 그 결과의 의미는 경제적 이유들로 설명될 수 있다."
    },
    {
        "type": "p",
        "en": "[^11]: The variables such as age, sex, and marital status are control variables to identify the effect of human networks in the regression analysis. We think that it is not appropriate to interpret the results by connecting such variables with the role of social networks.",
        "ko": "[^11]: 연령, 성별 및 혼인 상태와 같은 변수들은 회귀분석에서 인적 네트워크의 효과를 식별하기 위한 통제변수이다. 이러한 변수들을 사회연결망의 역할과 연결 지어 결과를 해석하는 것은 적절하지 않다고 본다."
    }
]

print(f"Total rows for Chapter 15: {len(rows)}")

md_content = """# Chapter 15 대역본 (Original & Korean 1:1 Parallel Translation) - 100% 완전 전수 완역본

> **서지정보:** Lee, Y.-J., Sugiura, H., & Gečienė, I. (2017). Chapter 15: Stay or Relocate: The Roles of Networks After the Great East Japan Earthquake. In *Social Network Analysis of Disaster Response, Recovery, and Adaptation* (pp. 223–238). Elsevier.

---
"""

for idx, r in enumerate(rows, 1):
    r_type = r["type"].upper()
    md_content += f"\n### [단락 {idx}] {r_type}\n\n"
    md_content += f"**[EN]**\n{r['en']}\n\n"
    md_content += f"**[KO]**\n{r['ko']}\n\n---\n"

with open('/Users/sg/Project/SNA/translation/chapter15_대역.md', 'w', encoding='utf-8') as f:
    f.write(md_content)

print("Generated translation/chapter15_대역.md")

js_obj = {
    "chapterNumber": 15,
    "titleEn": "Chapter 15: Stay or Relocate: The Roles of Networks After the Great East Japan Earthquake",
    "titleKo": "제15장: 잔류할 것인가 이주할 것인가: 동일본 대지진 이후 네트워크의 역할",
    "rows": rows
}

js_content = "window.CHAPTER_DATA = window.CHAPTER_DATA || {};\n"
js_content += "window.CHAPTER_DATA[15] = " + json.dumps(js_obj, ensure_ascii=False, indent=2) + ";\n"

with open('/Users/sg/Project/SNA/translation/data/chapter15_data.js', 'w', encoding='utf-8') as f:
    f.write(js_content)

print("Generated translation/data/chapter15_data.js")
