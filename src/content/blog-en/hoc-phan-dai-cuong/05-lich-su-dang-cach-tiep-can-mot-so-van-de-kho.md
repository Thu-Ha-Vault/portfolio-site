---
title: >-
  Why Vietnam's Đổi mới Became Official in 1986: Inflation, Fence-Breaking and
  the Record
type: article
tags:
  - article
  - university-courses
  - vietnamese-history
  - economic-history
  - doi-moi
section: Học phần đại cương
folder: Học phần đại cương
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Học phần đại cương/BV - 05 - Lịch sử Đảng
  - Cách tiếp cận một số vấn đề khó (EN).md
url: /en/blog/lich-su-dang-cong-san-viet-nam-cach-tiep-can-mot-so-van-de-kho/
topic: university-courses
updated: '2026-12-27'
date: '2026-12-27'
status: draft
order: 5
lang: en
translationUrl: /blog/lich-su-dang-cong-san-viet-nam-cach-tiep-can-mot-so-van-de-kho/
translationTitle: >-
  Vì sao đổi mới toàn diện bắt đầu ở Đại hội VI (1986): lạm phát, “phá rào” và
  văn kiện
description: >-
  Why did Vietnam adopt comprehensive Đổi mới at the Sixth Party Congress in
  December 1986? 1986 inflation by measure, fence-breaking 1979–1985, the
  official account.
isIndex: false
---
The Sixth National Congress of the Communist Party of Vietnam (December 15–18, 1986) formally adopted a policy of comprehensive Đổi mới ("Renovation"), after nearly a decade in which cooperatives, state enterprises and provinces had been "breaking the fence" of central planning on their own. Three forces converged in 1986: triple-digit inflation (average consumer prices rose 453.5% according to the IMF; the widely quoted 774.7% rarely comes with a stated measure), fence-breaking practices that had already shown results, and a changing international environment. This review sets Party documents, World Bank and IMF data, and economic-history research side by side to explain why comprehensive reform began at the Sixth Congress and not earlier. It is written for students taking the Vietnamese university course on the history of the Communist Party of Vietnam, and for anyone who wants to understand the subsidy era through data and documents.

<div class="callout callout-note">
<p class="callout-title">Quick summary</p>

- The Sixth Congress was a point of **formalization**: output contracting on farms and the three-part plan in state enterprises already existed in 1981.
- Inflation in 1986: 453.5% (average annual CPI, IMF), 398.1% (GDP deflator, World Bank), 587.2% (retail prices, from a memoir), 774.7% (measure not stated). Every figure has three digits.
- The 1985 price–wage–money adjustment deepened the crisis and pushed the decision into 1986.
- The Party documents stress the Party renewing its own thinking; many researchers stress pressure from below. The two views are not mutually exclusive.

</div>

## 1. The short answer: the Sixth Congress formalized a process already underway

"Comprehensive renovation" at the Sixth Congress had three parts: developing a multi-sector economy, reforming economic management, and a frank review of earlier mistakes under the motto "look straight at the truth, assess the truth correctly, state the truth clearly" (Cổng Thông tin điện tử Chính phủ, 2010). The word "comprehensive" sets it apart from the piecemeal reforms of 1979–1985, when each decision touched a single area: cooperatives, state enterprises, or prices and wages.

So the question "why did comprehensive reform start at the Sixth Congress" can be read two ways. If "start" means **begin**, the easy answer is wrong, because many changes came five or seven years earlier. If it means **become official party policy**, the question becomes: why did it take until late 1986? This article argues that three forces came together that year:

1. **The macroeconomic crisis peaked** after the 1985 price–wage–money adjustment (sections 2 and 5).
2. **Fence-breaking practices** had shown results and had backers inside the system (section 4).
3. **The international environment shifted**: the Soviet Union began restructuring, and aid and trade ties with Moscow were no longer what they had been (sections 3 and 6).

The article does not judge the political merit of these decisions; it compares explanations and evidence. Vietnamese data from the 1980s are of limited reliability (a dual price system, many competing measures, international series that are retrospective estimates), so every figure comes with its measure and source. How to evaluate a source before using it is covered in [Research methods](/en/blog/phuong-phap-nghien-cuu-khoa-hoc-quy-trinh-7-buoc-va-cau-truc-bai-bao/).

## 2. Measuring the crisis: what was inflation in 1986?

The most common figure is 774.7%. VnExpress writes that by the end of 1986 "prices rose to a record 774.7%," nearly eight times the previous year (Hồng Phúc & Vũ Tuân, 2026). Tạp chí Công Thương, the Ministry of Industry and Trade's magazine, gives 774.5% (Đào Mạnh Đức, 2023b); an essay by Cao Sỹ Kiêm, a member of the 12th and 13th National Assembly, gives 774% (Cao Sỹ Kiêm, 2017). None of these sources says whether the figure measures retail or consumer prices, or whether it is an annual average or December over December.

**Table 1.** Inflation figures for 1986

| Figure | Measure | Source | Notes |
| --- | --- | --- | --- |
| 774.7% | not stated | Hồng Phúc & Vũ Tuân (2026) | press; glossed as "nearly 8 times" |
| 774.5% | not stated | Đào Mạnh Đức (2023b) | same article gives 73% for 1985 |
| 587.2% | retail price index for goods on the social market | Cao Sỹ Kiêm (2017) | memoir, no statistical table cited |
| 453.5% | average annual CPI | International Monetary Fund (2026) | 91.6% (1985), 360.4% (1987), 374.4% (1988) |
| 398.1% | GDP deflator | World Bank (2026) | 362.6% (1987), 411.0% (1988); no 1985 value |

The figures differ because they measure different things. A retail price index tracks the prices of goods sold on the market; the consumer price index (CPI) tracks the price of a basket that households buy; the GDP deflator tracks the price level of everything produced in the country. An annual average compares the whole year's mean price with the previous year's, while an end-of-period figure compares December with December. When prices accelerate through the year, the end-of-period number is usually higher than the average.

There is a subtler trap. "Prices rose 774.7%" and "the price index stood at 774.7% of the previous year" are two different statements. Let $\pi_t$ be the price increase (%) in year $t$ over the year before:

$$\frac{P_t}{P_{t-1}} = 1 + \frac{\pi_t}{100}.$$

```python
# Turn "a π% rise" into "prices multiplied by X" and compound across years
imf_cpi = {1986: 453.5, 1987: 360.4, 1988: 374.4}   # IMF WEO, average annual CPI inflation (%)

def factor(pi):
    """A π% rise over the previous year -> next year's prices are (1 + π/100) times higher."""
    return 1 + pi / 100

cumulative = 1.0
for year, pi in imf_cpi.items():
    cumulative *= factor(pi)
    print(f"{year}: up {pi}% -> x{factor(pi):.2f}; cumulative since 1985: x{cumulative:.0f}")

# One number, two readings
print(f"'Up 774.7%'          -> x{factor(774.7):.2f}")
print(f"'Index = 774.7%'     -> x{774.7 / 100:.2f}")
```

On the IMF series, the average price level in 1986 was about 5.5 times that of 1985, and by 1988 it was about 121 times the 1985 level. As for 774.7%: read as "a 774.7% rise," prices multiplied by 8.75; read as "an index of 774.7%," they multiplied by 7.75, which matches the "nearly 8 times" gloss. The same article also gives "price indexes" of 448% and 759% for 1982 and 1984, while the IMF records increases of 95.4% and 64.9%; those two numbers are most likely indexes against some other base year, but the article does not name it.

![Vietnam's inflation, 1980–1993, as average annual CPI (IMF WEO) and the GDP deflator (World Bank WDI](/vault-assets/bv-05-lich-su-ang-cach-tiep-can-mot-so-van-1-en-fae803a2.webp)
*Figure 1. Vietnam's inflation, 1980–1993, as average annual CPI (IMF WEO) and the GDP deflator (World Bank WDI; that series starts in 1986), log scale. The two vertical lines mark the currency change of September 1985 and the Sixth Congress in December 1986.*

Figure 1 shows that inflation was already in the high double digits in the early 1980s (69.6% in 1981, 95.4% in 1982) but jumped to three digits only in 1986, right after the 1985 adjustment, and stayed there through 1988 on both measures. Whichever figure in Table 1 you choose, 1986 inflation still has three digits. Other World Bank (2026) indicators point the same way: real GDP growth of 3.8% (1985), 2.8% (1986), 3.6% (1987), 5.1% (1988) and 7.4% (1989), with the low in 1986, and a deficit on goods and services of 8.8–11.1% of GDP every year from 1986 to 1989.

<div class="callout callout-warning">
<p class="callout-title">A caution about the data</p>

World Bank and IMF figures for the 1980s are retrospective estimates. The IMF's end-of-period CPI series only starts in 1987 and shows −34.6% for that year (International Monetary Fund, 2026), which is hard to believe when every other measure has three digits, so this article does not use it. If you need official numbers, use the price-index tables in Vietnam's statistical yearbooks and record the table number, the measure and the base year; see also [how to judge the reliability of a data source](/en/blog/prepare-data-for-exploration/).

</div>

## 3. Background, 1975–1985: what was the "fence"?

Bureaucratic, centralized, subsidized planning ran on a few rules. The state handed output targets to enterprises and cooperatives, supplied inputs at state-set prices, procured farm produce through compulsory quotas, and held a monopoly on foreign trade. The same good carried a low state price for the planned share and a much higher market price. Cooperative members worked for work points, so their income was not tied to the final output; according to Lê Bá Tâm (2026), the situation where "working more or working less earns the same" was widespread. Those rules were the "fence."

The model took shape in the North before 1975. Fforde and Paine (1987/2021) argue that wartime aid masked the model's imbalances, and that after reunification its structural problems led to the crisis of the late 1970s. Vo Nhan Tri (1990) describes how the North's development strategy was imposed on the South and how the whole country fell into crisis in the final years of the 1976–1980 five-year plan. Beresford and Đặng Phong (2000) add an external factor: Soviet aid both sustained and undermined the planned economy, and when aid was cut back after 1975, individuals and enterprises had an incentive to divert resources to local use. That was the seed of fence-breaking. When the plan could not deliver enough inputs, people had to find them outside the plan.

![Vietnam's cereal production, 1976–1992 (World Bank WDI)](/vault-assets/bv-05-lich-su-ang-cach-tiep-can-mot-so-van-2-en-ebaf6e2d.webp)
*Figure 2. Vietnam's cereal production, 1976–1992 (World Bank WDI). Gray bars mark the period before Directive 100.*

Cereal output shows the crisis more clearly than any price figure: 12.2 million tonnes in 1976, down to 10.2 million tonnes in 1978, and only back to 12.1 million tonnes in 1980 (World Bank, 2026). This is the international definition of "cereals," which does not match "food grain in paddy equivalent" in Vietnamese statistics, so read it for the trend only.

## 4. Fence-breaking: piecemeal reform before the Sixth Congress

"Fence-breaking" (*phá rào*, also *xé rào*, "tearing down the fence") is the name for things cooperatives, enterprises and provinces did in breach of, or beyond, the rules of the planning system in order to keep producing; some of those practices were later endorsed by the center. Đặng Phong (2009) devoted a monograph of more than 500 pages to the phenomenon. The process can be traced along four threads.

### 4.1. The opening move: letting production "break loose" (1979)

The Sixth Plenum of the Fourth Central Committee met in August 1979. Its report on consumer goods and local industry raised, for the first time, the idea of widening the autonomy of sectors, provinces and production units so that production could "break loose" (Đào Mạnh Đức, 2023a). The center began to accept that the system had to be loosened to save production, even though nobody yet called it "renovation."

### 4.2. Agriculture: from under-the-table contracting to Directive 100

Before any document allowed it, some places in Hải Phòng and Vĩnh Phúc had already assigned fields to cooperative members, a practice known as *khoán chui*, "under-the-table contracting." Kim Ngọc, Party Secretary of Vĩnh Phú province, who let farmers contract land by household, had to submit a self-criticism (Võ Văn Thành & Hoàng Phương, 2016). According to Lê Bá Tâm (2026), before 1981 many cooperatives had spontaneously contracted output to groups or individuals with good results, but because this lacked a legal basis it was treated as a deviation.

The Ninth Plenum of the Fourth Central Committee (December 1980) decided to expand output contracting. On January 13, 1981, the Party Secretariat issued **Directive 100-CT/TW** on improving contracting, which extended output contracts to work groups and individual workers in agricultural cooperatives (Lê Bá Tâm, 2026). The directive legalized forms of contracting that already existed on the ground and set the principle of tying workers' interests to final output, while cooperatives kept their management role. It is the clearest example of the "grassroots first, center legalizes later" pattern. Cereal output rose from 12.1 million tonnes (1980) to 16.5 million tonnes (1985), about 36% (World Bank, 2026; Figure 2). Not all of that gain can be credited to Directive 100, but it handed reform supporters evidence that anyone could see.

### 4.3. Industry: the three-part plan

On January 21, 1981, the Council of Government issued **Decision 25-CP**, which widened state enterprises' autonomy in production and business and their financial self-management, while still preserving unified central state management. An enterprise's plan now had three parts: the state-assigned part with guaranteed inputs, the part the enterprise arranged itself, and secondary production (Hội đồng Chính phủ, 1981). On the same day, **Decision 26-CP** expanded piece-rate pay, output-based wages and bonuses (Đào Mạnh Đức, 2023a). The "three-part plan" acknowledged that part of an enterprise's activity lay outside the state plan; Tạp chí Công Thương calls it "a combination of plan and market" (Đào Mạnh Đức, 2023a).

### 4.4. Taking stock at the center (1982–1986)

From late November 1982, Trường Chinh set up research groups and organized field surveys during 1983–1985. From July 12 to 19, 1983, in Đà Lạt, Nguyễn Văn Linh, Party Secretary of Ho Chi Minh City, arranged for several entrepreneurial enterprise directors to present their methods to central leaders. At the Sixth Plenum of the Fifth Central Committee (July 1984), Trường Chinh said that provinces and enterprises had "torn down the fence on their own" to improve workers' lives (Võ Văn Thành & Hoàng Phương, 2016). The same article quotes Đặng Phong's view that before the Sixth Congress, Trường Chinh was the one who "held the key" to reform; that is a historian's interpretation, not a fact.

```mermaid
flowchart TB
    A["Aug 1979 · 6th Plenum, 4th Central Committee<br/>let production break loose"] --> B["Dec 1980 · 9th Plenum, 4th Central Committee<br/>expand output contracting"]
    B --> C["Jan 13, 1981 · Directive 100-CT/TW<br/>Jan 21, 1981 · Decisions 25-CP, 26-CP"]
    C --> D["Jul 1983 · Đà Lạt meeting<br/>Jul 1984 · 6th Plenum, 5th Central Committee"]
    D --> E["Sep 1985 · Price–wage–money overhaul<br/>currency change on Sep 14"]
    E --> F["Dec 1986 · Sixth Congress<br/>comprehensive renovation"]
    F --> G["1988 · Resolution 10"]
```
*Figure 3. Timeline of piecemeal reform and formalization, 1979–1988 (compiled from Đào Mạnh Đức, 2023a, 2023b; Lê Bá Tâm, 2026; Võ Văn Thành & Hoàng Phương, 2016).*

### 4.5. Two readings of fence-breaking

According to the book's description, Kerkvliet (2005) draws on National Archives material and rural fieldwork in the Red River Delta to argue that peasants' everyday political behavior can have a large effect on national policy: decollectivization started in the villages, and policy followed. The publisher's description of Fforde and de Vylder (1996) likewise holds that Vietnam's transition happened largely from below and took long enough for the political economy to adapt.

Riedel and Turley (1999) emphasize unevenness: reform began in 1979, advanced and retreated until 1986, then accelerated in 1989–1991. When crisis caused a serious drop in economic performance, leaders accepted reform to shore up their legitimacy; when conditions improved, they disagreed again about the risks. This "advance and retreat" model explains why the steps of 1979–1981 did not lead to comprehensive reform on their own. Another shock was needed, and it arrived in 1985.

## 5. 1985: the price–wage–money reform and the peak of the crisis

Under the resolution of the Eighth Plenum of the Fifth Central Committee, the state launched a general adjustment of prices, wages and money in September 1985, aimed at ending subsidies delivered through prices and wages (Đào Mạnh Đức, 2023b). The currency was changed on September 14, 1985, under Decision 02-HĐBT/TĐ of September 13, 1985: 10 old đồng became 1 new đồng, and each household could exchange at most 2,000 new đồng right away. Nominal amounts of money shrank tenfold, yet the prices of some inputs were set at roughly 10 times their old level; those prices later had to be cut by about 70% (Đào Mạnh Đức, 2023b). According to the recollection of Cao Sỹ Kiêm (2017), the original plan was a 20% wage increase, but ministries and provinces considered it far too low, and the government had to accept 100%. To pay the new prices and wages and to cover the budget, far more money was issued than planned; by the end of 1985 currency in circulation was 150% higher than at the end of 1984 (Đào Mạnh Đức, 2023b).

The causal chain is fairly clear: prices and wages rose together, the budget went into deficit, more money was printed, and prices rose again. Average CPI rose 91.6% in 1985 and then 453.5% in 1986 (International Monetary Fund, 2026). Vo Nhan Tri (1990) considers the September 1985 currency reform ill-conceived, pushing the economy into a deeper crisis just before the Sixth Congress. After that shock, it was very hard to defend the path of piecemeal reform, inching forward within the old framework.

A few years later the situation reversed. Wood's (1989) article title sums it up: inflation slowing down while price reform sped up, which the title calls Vietnam's "remarkable" recent experience. The IMF CPI series shows the turn as well: 374.4% in 1988, down to 95.8% in 1989 (International Monetary Fund, 2026).

Most of the detail in this section comes from press articles and memoirs, not from the original legal texts; the 20% and 100% figures are recollections. If you need more precision, look for the original 1985 documents on wages and on the currency change.

## 6. How the Sixth Congress explained itself

The Sixth Congress met in Hanoi from December 15 to 18, 1986 (Bộ Công Thương, 2026). Its documents were prepared in a hurry: in late September 1986, General Secretary Trường Chinh convened the drafting team and decided to rewrite the documents entirely (Hồng Phúc & Vũ Tuân, 2026).

The official explanation has four parts. First, the Party reviewed itself in the spirit of "looking straight at the truth" (Cổng Thông tin điện tử Chính phủ, 2010). Second, the documents call earlier mistakes "serious and prolonged in major guidelines and policies" (Bộ Công Thương, 2026) and identify their root cause as "subjective voluntarism, backwardness in theoretical understanding." Third, the new line covered a multi-sector economy, reformed economic management, and three economic programs: food and foodstuffs, consumer goods, and export goods. Fourth came the lessons, among them that the Party "must always start from reality, respect and act according to objective laws." The Congress elected Nguyễn Văn Linh as General Secretary (Bộ Công Thương, 2026). The quotations in this paragraph come via a Vietnam News Agency (VNA) report republished on the Ministry of Industry and Trade's website and have not been checked against the printed Sixth Congress documents.

A common way of presenting the causes splits them into two groups. The objective group includes the reform trend in socialist countries (Soviet restructuring, China's opening), the success of Asia's newly industrialized economies, and scientific and technological progress. The subjective group includes the socioeconomic crisis caused by the old system (sections 2 and 5) and the search for piecemeal reform (section 4). The VNA report itself says only, in general terms, that the international and domestic setting "had basic advantages but also many complex difficulties," while the causes it lists focus on subjective failings (Bộ Công Thương, 2026). The two-group scheme is therefore a way of organizing the material for study; each item in it needs a date and a source. Dates make the scheme tighter: Gorbachev came to power in 1985 and in February 1986 called for perestroika (restructuring) and glasnost (openness) at the Congress of the Communist Party of the Soviet Union (HISTORY.com Editors, 2025), about ten months before Vietnam's Sixth Congress. For Vietnam, the Soviet Union was not just a model but also its main source of aid (Beresford & Đặng Phong, 2000).

Later congresses reassessed the turn. The political report to the Seventh Congress (1991) found that renovation "had achieved very important initial results" and that inflation "had been partly curbed," but that the country "had still not emerged from the socioeconomic crisis" (Đảng Cộng sản Việt Nam, 1991/2026). The resolution of the Twelfth Congress (2016) stated that 30 years of achievements showed "our Party's renovation line is correct and creative" (Đảng Cộng sản Việt Nam, 2016). The Party's own documents, then, treat the Sixth Congress as the start of a long process.

## 7. Other scholarly explanations

Scholarly research does not deny the role of the Sixth Congress but puts the emphasis elsewhere (Table 2).

**Table 2.** Comparing explanations of the 1986 turn

| Explanation | Main actor | Mechanism | Sources |
| --- | --- | --- | --- |
| Official | the Party reviewing practice | renewing its own thinking, correcting subjective voluntarism | Cổng Thông tin điện tử Chính phủ (2010); Bộ Công Thương (2026) |
| Bottom-up | peasants, cooperatives, enterprises | under-the-table contracting, fence-breaking; policy follows | Kerkvliet (2005); Fforde & de Vylder (1996) |
| Crisis-driven | leaders under economic pressure | advance and retreat; deep crisis brings acceptance of reform | Riedel & Turley (1999); Vo Nhan Tri (1990) |
| External economy | aid and trade with the Soviet Union | falling aid pushes resources outside the plan | Beresford & Đặng Phong (2000) |
| "Conservative" transition | endogenous forces, social networks | rent-switching from plan to market | Fforde (2010) |
| Political economy | ruling party alongside the market | "market-Leninism" | London (2009) |

The last two rows need a word of explanation. Fforde (2010) calls Vietnam's transition "conservative" because it took place under an unchanged political regime, driven by endogenous forces. Along the way, social networks formed to engage in "rent-switching": moving resources earmarked for the plan into more profitable activity, which later turned into privileged access to resources in the market economy. The effect could be positive during the transition but negative afterward. London (2009) uses "market-Leninism" for a regime in which markets drive growth and living standards within the Party's framework of democratic centralism.

These explanations complement each other more than they compete. Fence-breaking needed the tolerance, even the patronage, of some leaders, such as Trường Chinh and Nguyễn Văn Linh in section 4.4. The 1986 documents legalized what already existed, but that took the 1985 crisis to overcome the cautious voices. The real disagreement is over who the main actor was: the documents cast the Party as initiator, while Kerkvliet puts the peasants out in front. It also helps to know the limits of each source: Beresford's (2008) review mostly covers the period after 1986 (state enterprises, the goal of an "equitable, civilized" society), so it is better suited to judging outcomes than to explaining 1986.

## 8. Conclusion: "beginning" or "formalization"?

Piecemeal reform was already under way in 1979–1984, on a grassroots-first, center-legalizes-later pattern. The 1985 price–wage–money adjustment turned a smoldering crisis into hyperinflation: every measure shows triple-digit inflation in 1986–1988, growth bottomed out in 1986, and the external deficit ran at about a tenth of GDP.

So it is more accurate to say the Sixth Congress **formalized** Đổi mới than to say it "began" it. It could do so in 1986 because three forces arrived at once: the crisis peaked, the evidence from fence-breaking was in, and the international environment had shifted. If you are studying for an exam, the objective–subjective framework still works. Your answer will be more convincing if you state the measure whenever you quote an inflation figure (for example, "average CPI rose 453.5% in 1986 according to the IMF," rather than a bare 774.7%) and cite the three dates 1979, 1981 and 1985.

## Frequently asked questions

**What does "fence-breaking" mean in Vietnam's economy?** It refers to cooperatives, enterprises or provinces acting against or beyond the rules of the planning system in order to keep producing, such as contracting land to households before this was allowed. Many such practices were later endorsed by the center (section 4).

**What is the difference between Contract 100 and Contract 10?** Contract 100 is Directive 100-CT/TW (January 13, 1981), which extended output contracts to groups and individual workers within the cooperative framework. Contract 10 is Resolution 10-NQ/TW of 1988; according to Lê Bá Tâm (2026), it gave households broader autonomy over production.

**Was inflation in 1986 really 774.7%?** The figure is widely quoted but comes without a stated measure. The figures with a stated measure are 453.5% (average annual CPI, IMF) and 398.1% (GDP deflator, World Bank); all of them have three digits (section 2).

**Who initiated Đổi mới?** The Party documents present the Party as initiator and leader; Kerkvliet (2005) and Fforde and de Vylder (1996) stress the leading role of peasants, cooperatives and enterprises. The two views differ in emphasis (section 7).

## References

Beresford, M. (2008). *Doi Moi* in review: The challenges of building market socialism in Vietnam. *Journal of Contemporary Asia, 38*(2), 221–243. https://doi.org/10.1080/00472330701822314

Beresford, M., & Đặng Phong. (2000). *Economic transition in Vietnam: Trade and aid in the demise of a centrally planned economy*. Edward Elgar. https://doi.org/10.4337/9781782541516

Bộ Công Thương. (2026, January 11). *Đại hội VI của Đảng: Khởi xướng và lãnh đạo sự nghiệp đổi mới đất nước* [The Party's Sixth Congress: Initiating and leading national renovation; from VNA/Vietnam+]. https://moit.gov.vn/tin-tuc/dai-hoi-vi-cua-dang-khoi-xuong-va-lanh-dao-su-nghiep-doi-moi-dat-nuoc.html

Cao Sỹ Kiêm. (2017, January 7). Bài học từ cuộc cải cách giá – lương – tiền [Lessons from the price–wage–money reform] (Hoàng Ngọc, Recorder). *Báo Đại biểu Nhân dân*. https://daibieunhandan.vn/bai-hoc-tu-cuoc-cai-cach-gia-luong-tien-10198804.html

Cổng Thông tin điện tử Chính phủ. (2010, August 28). *Mười tám năm đổi mới (1986–2003)* [Eighteen years of renovation (1986–2003)]. https://chinhphu.vn/giai-doan-1986-2003-muoi-tam-nam-su-nghiep-doi-moi/muoi-tam-nam-doi-moi-1986-2003-2957

Đảng Cộng sản Việt Nam. (2016, January 30). Nghị quyết Đại hội đại biểu toàn quốc lần thứ XII của Đảng [Resolution of the Party's Twelfth National Congress]. *Báo Sài Gòn Giải Phóng*. https://www.sggp.org.vn/nghi-quyet-dai-hoi-dai-bieu-toan-quoc-lan-thu-xii-post292386.html

Đảng Cộng sản Việt Nam. (2026, January 9). Báo cáo chính trị của Ban Chấp hành Trung ương khoá VI trình tại Đại hội đại biểu toàn quốc lần thứ VII của Đảng [Political report of the Sixth Central Committee to the Party's Seventh National Congress; 1991 document, republished]. *Báo Nhân Dân*. https://nhandan.vn/ocop/bao-cao-chinh-tri-cua-ban-chap-hanh-trung-uong-khoa-vi-trinh-tai-dai-hoi-dai-bieu-toan-quoc-lan-thu-vii-cua-dang-post935534.html

Đào Mạnh Đức. (2023a, August 25). Các quyết sách đầu tiên với doanh nghiệp nhà nước [The first policy decisions on state enterprises]. *Tạp chí Công Thương*. https://tapchicongthuong.vn/bai-viet/cac-quyet-sach-dau-tien-voi-doanh-nghiep-nha-nuoc-109697.htm

Đào Mạnh Đức. (2023b, October 3). Cuộc tổng điều chỉnh giá – lương – tiền năm 1985 [The general price–wage–money adjustment of 1985]. *Tạp chí Công Thương*. https://tapchicongthuong.vn/cuoc-tong-dieu-chinh-gia-luong-tien-nam-1985-111705.htm

Đặng Phong. (2009). *“Phá rào” trong kinh tế vào đêm trước đổi mới* ["Fence-breaking" in the economy on the eve of renovation]. Nxb Tri thức. https://openlibrary.org/works/OL33310225W

Fforde, A. (2010). Rethinking the political economy of conservative transition: The case of Vietnam. *Journal of Communist Studies and Transition Politics, 26*(1), 126–146. https://doi.org/10.1080/13523270903511855

Fforde, A., & de Vylder, S. (1996). *From plan to market: The economic transition in Vietnam*. Westview Press. https://doi.org/10.4324/9780429039966

Fforde, A., & Paine, S. H. (2021). *The limits of national liberation: Problems of economic management in the Democratic Republic of Vietnam, with a statistical appendix*. Routledge. (Original work published 1987, Croom Helm). https://doi.org/10.4324/9781003243717

HISTORY.com Editors. (2025, May 28). *Perestroika and glasnost* (originally published April 14, 2010). A&E Television Networks. https://www.history.com/articles/perestroika-and-glasnost

Hội đồng Chính phủ. (1981). *Quyết định 25-CP ngày 21/1/1981 về chủ trương và biện pháp nhằm phát huy quyền chủ động sản xuất kinh doanh và quyền tự chủ về tài chính của các xí nghiệp quốc doanh* [Decision 25-CP of January 21, 1981, on policies and measures to promote the production and business autonomy and financial self-management of state enterprises]. https://caselaw.vn/van-ban-phap-luat/245603-quyet-dinh-25-cp-nam-1981-ve-chu-truong-va-bien-phap-nham-phat-huy-quyen-chu-dong-san-xuat-kinh-doanh-va-quyen-tu-chu-ve-tai-chinh-cua-cac-xi-nghiep-quoc-doanh-do-hoi-dong-chinh-phu-ban-hanh

Hồng Phúc, & Vũ Tuân. (2026, December 18). Cuộc giằng co trên bàn giấy [The tug-of-war on paper]. *VnExpress*. https://vnexpress.net/cuoc-giang-co-tren-ban-giay-5154695.html

International Monetary Fund. (2026). *World Economic Outlook DataMapper: Inflation, average consumer prices (PCPIPCH) and end of period consumer prices (PCPIEPCH), Vietnam* [Data set; accessed December 27, 2026]. https://www.imf.org/external/datamapper/PCPIPCH@WEO/VNM

Kerkvliet, B. J. T. (2005). *The power of everyday politics: How Vietnamese peasants transformed national policy*. Cornell University Press. https://doi.org/10.7591/9781501722011

Lê Bá Tâm. (2026). Chỉ thị số 100-CT/TW (năm 1981) và bài học kinh nghiệm về đổi mới chính sách nông nghiệp [Directive 100-CT/TW (1981) and lessons for agricultural policy reform]. *Tạp chí Thông tin khoa học lý luận chính trị*, 4(129). https://vjol.info.vn/khllct/article/view/143071

London, J. D. (2009). Viet Nam and the making of market-Leninism. *The Pacific Review, 22*(3), 375–399. https://doi.org/10.1080/09512740903068404

Riedel, J., & Turley, W. S. (1999). *The politics and economics of transition to an open market economy in Viet Nam* (OECD Development Centre Working Papers, No. 152). OECD Publishing. https://doi.org/10.1787/634117557525

Vo Nhan Tri. (1990). *Vietnam's economic policy since 1975*. Institute of Southeast Asian Studies. https://doi.org/10.1355/9789814379328

Võ Văn Thành, & Hoàng Phương. (2016, December 20). Người nắm giữ “chìa khoá” Đổi mới [The man who held the "key" to Đổi mới]. *VnExpress*. https://vnexpress.net/nguoi-nam-giu-chia-khoa-doi-moi-3512086.html

Wood, A. (1989). Deceleration of inflation with acceleration of price reform: Vietnam's remarkable recent experience. *Cambridge Journal of Economics, 13*(4), 563–571. https://doi.org/10.1093/oxfordjournals.cje.a035112

World Bank. (2026). *World Development Indicators: Viet Nam* (NY.GDP.DEFL.KD.ZG, NY.GDP.MKTP.KD.ZG, AG.PRD.CREL.MT, NE.RSB.GNFS.ZS) [Data set; updated December 16, 2026; accessed December 27, 2026]. https://api.worldbank.org/v2/country/VNM/indicator/NY.GDP.DEFL.KD.ZG
