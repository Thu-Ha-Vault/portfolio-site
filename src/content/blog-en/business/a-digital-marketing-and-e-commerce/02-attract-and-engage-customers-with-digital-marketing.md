---
title: >-
  SEO and Search Ads: How Google Ranks, Runs Ad Auctions, and What Ads Really
  Add
type: article
tags:
  - article
  - business
  - seo
  - paid-search
  - incrementality
section: Business
folder: Business / A - Digital Marketing and E-commerce
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Kinh doanh/BV - 02 - Attract and Engage
  Customers with Digital Marketing (EN).md
url: /en/blog/attract-and-engage-customers-with-digital-marketing/
topic: business
updated: '2026-11-29'
date: '2026-11-29'
status: draft
order: 2
lang: en
translationUrl: /blog/attract-and-engage-customers-with-digital-marketing/
translationTitle: 'SEO và quảng cáo tìm kiếm: Google xếp hạng, đấu giá và doanh số tăng thêm thật'
description: >-
  How Google ranks organic results and auctions ads, what Ad Rank is, and how
  much extra revenue search ads drive according to field experiments.
isIndex: false
---
Google Search puts pages on the results page through two separate mechanisms. Free (organic) results go through three stages, crawling, indexing and serving, and are ranked on hundreds of signals; ads are placed by an auction in which the bid is weighed against quality. Google states plainly that it does not accept payment to rank organic results higher, and that Quality Score (a 1–10 scale) is not an input to the auction. The harder question is how much the ads actually add: when eBay turned off ads for queries containing the word "eBay," about 99.5% of the lost clicks were recovered by the organic result sitting right below (Blake et al., 2014). This article is for marketers and small business owners running Google Ads. It explains both mechanisms with numerical examples you can run, then pulls together the evidence on how much revenue search ads really create.

<div class="callout callout-summary">
<p class="callout-title">Quick summary</p>

- **Organic**: crawl, index, then rank on five groups of factors; links have been a quality signal since PageRank (Brin & Page, 1998).
- **Paid**: every ad slot is an auction; Ad Rank has six factors, and the cost per click is usually below the maximum bid.
- **Incrementality**: revenue "attributed to ads" is not revenue caused by ads.
- **The big exception**: when a competitor bids on your name, not advertising can cost you 18–42% of clicks (Simonov et al., 2018).
- **What to do**: switch ads off by region and compare against a control group using difference-in-differences.

</div>

## 1. Two mechanisms on one results page

Search engine optimization (SEO) is getting your pages into the free results. Search engine marketing (SEM) usually means paying for your ads to show in the slots labeled "Sponsored." Both live on the same search engine results page (SERP), but they follow different logic. Organic results are ordered by relevance and estimated quality. Paid results are ordered by auction.

Take a local flower shop. When someone types the shop's name, its website already ranks first in the organic results, yet the shop still pays for ads on that exact name. The Google Ads report looks great: high click-through rate, lots of orders, cheap clicks. The question nobody asks is how many people would still click the organic result just below, and still buy, if the ad were switched off. Someone who types the shop's exact name has usually already decided to buy there. But if a large flower chain is bidding on the shop's name, pausing the ad could hand the top spot to that very competitor.

Section 2 explains how Google ranks organic results. Section 3 covers the ad auction. Section 4 reviews the experimental evidence on what ads actually add, and section 5 turns that evidence into a test you can run yourself. Section 6 traces the sources and scope of five frequently quoted numbers. The [article on the marketing funnel](/en/blog/foundations-of-digital-marketing-and-e-commerce/) covered the customer journey; this one zooms in on the moment a buyer types a query.

## 2. Organic search: from PageRank to today's ranking systems

### 2.1. Three stages: crawling, indexing, serving

There is no central registry of every web page. Google finds new URLs by revisiting pages it already knows, following their links, and reading the sitemaps site owners submit. Googlebot renders pages and runs JavaScript using a recent version of Chrome (Google Search Central, n.d.-a).

During indexing, Google analyzes a page's text, images and tags. Pages with similar content are grouped into clusters, and Google picks one representative page, called the canonical. Indexing is not guaranteed: a page that gets crawled may still never make it into the index. When a query comes in, Google looks up matching pages in the index and orders them by relevance, based on "hundreds of factors," including the user's location, language and device (Google Search Central, n.d.-a).

```mermaid
flowchart TB
    A[Crawling: find URLs via links, sitemaps] --> B[Indexing: analyze, pick canonical]
    B --> C[Serving: rank for the query]
    A -.-> X[Not crawled]
    B -.-> Y[Not indexed]
```

Each stage fails in its own way. A new product page with no internal links and no sitemap entry may never be found. Three URLs for the same product get folded into one cluster, and the URL Google picks as canonical may not be the one you want. So "why isn't my page ranking?" is really three questions: has Google found the page, has it indexed it, and is the page the best answer to the query?

One sentence is worth remembering if you work in marketing. Google writes that it does not accept payment to crawl a site more often or rank it higher (Google Search Central, n.d.-a). That is the line between organic and paid. Money buys a place in the ad block. It does not buy rank in the results below it.

### 2.2. Links as votes: the idea behind PageRank

In 1998, Brin and Page published the architecture of the Google prototype along with the PageRank algorithm. The core idea is compact: a page is important if many important pages point to it. Each page splits its "score" evenly among the pages it links to. The model imagines a random surfer who keeps clicking random links and now and then jumps to an arbitrary page. A page's PageRank is the probability that the surfer is on that page. The damping factor $d$ is the probability of continuing to click; Brin and Page typically set $d = 0.85$ (Brin & Page, 1998).

The commonly used normalized form, with $N$ pages and $C(T)$ the number of outbound links on page $T$:

$$PR(A) = \frac{1-d}{N} + d \sum_{T \to A} \frac{PR(T)}{C(T)}$$

The original paper writes the first term as $1-d$, without dividing by $N$; the two versions differ only by a constant factor. The code below computes PageRank for a hypothetical four-page graph.

```python
links = {"A": ["B", "C"], "B": ["C"], "C": ["A"], "D": ["C"]}
pages = sorted(links)
N, d = len(pages), 0.85
pr = {p: 1 / N for p in pages}          # round 0: equal split
for _ in range(30):
    new = {p: (1 - d) / N for p in pages}
    for src, outs in links.items():
        for dst in outs:
            new[dst] += d * pr[src] / len(outs)
    pr = new
print({p: round(v, 3) for p, v in pr.items()})
# {'A': 0.373, 'B': 0.196, 'C': 0.394, 'D': 0.038}
```

![PageRank across iterations on a hypothetical four-page graph (illustration, own calculation)](/vault-assets/bv-02-attract-and-engage-customers-with-dig-1-en-cc8a99d9.webp)
*Figure 1. PageRank across iterations on a hypothetical four-page graph (illustration, own calculation).*

C receives links from three pages, so it scores highest. A gets only one link, but that link comes from C, the most important page, so A comes second. Nobody links to D, so it keeps only the baseline $(1-d)/N$. That is why PageRank is not the same as counting links. One link from an important page outweighs many links from obscure ones, and the more links a page sends out, the less score each one carries.

Google still lists PageRank among its core ranking systems, with the caveat that how it works has changed a lot since it was introduced (Google Search Central, n.d.-b). Google's page on how results are generated treats other prominent sites linking to or referring to a piece of content as a sign that it is trustworthy (Google, n.d.). How much weight links carry in ranking today, no public source says.

### 2.3. Five factor groups, page experience, and never-seen-before queries

Google lists five groups of factors that determine results: meaning of your query, relevance, quality, usability, and context and settings. Feedback from its search quality evaluation process is used to improve how the systems assess quality (Google, n.d.). For a query like "same-day birthday flowers," the last group often settles everything: a shop in another city cannot deliver today, however good its page is.

Page experience is often treated as a single ranking factor. Google now writes that there is no single page experience signal. Its core ranking systems look at a range of related signals; Core Web Vitals are used in ranking, but good scores do not guarantee high rankings (Google Search Central, n.d.-c). The helpful content system has also been folded into the core systems since March 2024 (Google Search Central, n.d.-b). "Write for people first" is now built into how ranking works in general, not a standalone update.

In 2018, Google's Ben Gomes wrote that 15% of the queries seen every day are ones Google has never seen before (Gomes, 2018). No fixed keyword lookup table can rank those; the system has to understand the intent behind the words. This is a 2018 figure that Google published about itself, and its effects carry over into advertising too (section 3.4).

## 3. Paid search: how slot auctions work

### 3.1. From "highest bid wins" to the generalized second-price auction

Each query has a few ad slots, and higher slots get more clicks. Advertisers are ranked by bid multiplied by quality. Each one pays only the minimum needed to hold their slot, and that minimum is set by whoever ranks just below. This mechanism is called the generalized second-price auction (GSP) (Edelman et al., 2007; Varian, 2007).

GSP looks like the Vickrey–Clarke–Groves (VCG) mechanism, where bidding your true value is the best strategy, but it behaves very differently. Edelman et al. (2007) showed that GSP generally has no dominant-strategy equilibrium and that truthful bidding is not an equilibrium. The corresponding "generalized English auction" has a unique equilibrium, with payoffs matching VCG. Varian (2007) independently modeled the same problem using symmetric Nash equilibrium. His model accounts for Google ranking ads by the product of quality and bid, and he compared it with prices observed on Google.

The example below uses three advertisers, two slots and made-up quality scores. It is an illustration, not Google's official formula.

```python
import pandas as pd
ads = pd.DataFrame({
    "advertiser": ["A", "B", "C"],
    "bid": [4.00, 2.50, 3.00],      # max bid (USD/click)
    "quality": [0.5, 0.9, 0.6],     # assumed quality score
})
ads["score"] = ads["bid"] * ads["quality"]
ads = ads.sort_values("score", ascending=False).reset_index(drop=True)
slots = 2
cpc = []
for i in range(len(ads)):
    if i >= slots:
        cpc.append(None)            # no slot
    else:
        nxt = ads.loc[i + 1, "score"] if i + 1 < len(ads) else 0
        cpc.append(round(nxt / ads.loc[i, "quality"] + 0.01, 2))
ads["position"] = pd.array([i + 1 if i < slots else None for i in range(len(ads))], dtype="Int64")
ads["cpc"] = cpc
print(ads)
```

| Advertiser | Bid (USD) | Quality | Score = bid × quality | Position | CPC paid (USD) |
| --- | --- | --- | --- | --- | --- |
| B | 2.50 | 0.9 | 2.25 | 1 | 2.23 |
| A | 4.00 | 0.5 | 2.00 | 2 | 3.61 |
| C | 3.00 | 0.6 | 1.80 | none | – |

*Table 1. A quality-weighted second-price auction example (own calculation, illustration).*

A bids the most but only places second, and pays 3.61 USD per click, more than B pays in the top slot (2.23 USD). B's price equals A's score divided by B's quality, plus one cent. There are two lessons. What you pay depends on the advertiser just below you. And quality can stand in for part of the bid: if A keeps its 4.00 USD bid but raises quality to 0.6, its score becomes 2.40, A moves to the top slot and pays 2.25 / 0.6 + 0.01 = 3.76 USD, still below its 4.00 USD bid.

Why isn't truthful bidding the best strategy? Say an advertiser makes a gross profit of 4 USD per click. Slot 1 brings 100 clicks at 3.50 USD, for a profit of 100 × (4 − 3.50) = 50 USD. Slot 2 brings 60 clicks at 2.00 USD, for a profit of 60 × (4 − 2.00) = 120 USD. This advertiser does better by bidding below true value and dropping to slot 2. The models in both papers are still simplifications. Google's real auction has thresholds, runs separately for each slot, and prices are usually set by machines (Google Ads Help, n.d.-a, n.d.-c).

### 3.2. Ad Rank and Quality Score as Google describes them today

Google runs separate auctions for each slot: the ad in the top position is chosen by a different auction from the ads below it. Ad Rank decides whether an ad shows and where. It has six factors: the bid; the quality of the ad and landing page; Ad Rank thresholds; the competitiveness of the auction; the context of the search; and the expected impact of ad assets and other formats (Google Ads Help, n.d.-a). The actual cost per click is usually lower than the maximum bid, consistent with GSP logic.

| Ad Rank | Above threshold 0? | Above threshold 40? | Result |
| --- | --- | --- | --- |
| 80, 50 | yes | yes | top position |
| 30, 10 | yes | no | lower position |
| −10, −30, −35 | no | no | not shown |

*Table 2. Example of Google's Ad Rank thresholds: display threshold 0, top-position threshold 40 (redrawn from Google Ads Help, n.d.-a).*

Table 2 shows two things the GSP model leaves out. An ad has to clear a threshold to show at all. The threshold for the top position is higher, so an ad with an Ad Rank of 30 qualifies to show but cannot reach the top of the page, even with only two ads above it. Ad Rank also factors in the expected impact of ad assets (the current name for ad extensions), such as a phone number or sitelinks.

Quality Score is a 1–10 rating at the keyword level with three components: expected click-through rate (expected CTR), ad relevance, and landing page experience. Each component is benchmarked against other advertisers whose ads showed for the same query over the past 90 days. Google writes: "Quality Score is not an input in the ad auction" (Google Ads Help, n.d.-b). Two things that often get lumped together should be kept apart. Quality estimated at auction time is an input to Ad Rank. Quality Score is a diagnostic, like a warning light on a car dashboard: it tells you which keywords have weak ads or landing pages, but fiddling with the light won't make the car go faster.

### 3.3. Smart Bidding and AI Max: who sets the bid?

Smart Bidding is a family of strategies that use Google AI to optimize for conversions or conversion value in each auction ("auction-time bidding"). There are four strategies: Target CPA, Target ROAS, Maximize conversions and Maximize conversion value. Input signals include device, location, time of day, remarketing lists, browser, operating system and the actual query. Starting in June 2026, "Maximize conversions with a Target CPA" is relabeled "Target CPA," and Target ROAS likewise; the bidding itself does not change (Google Ads Help, n.d.-c).

AI Max for Search campaigns bundles three things: broader query matching, customized headlines and descriptions, and final URL expansion. It is built on broad match and keywordless technology. According to Google's own figures, advertisers who turn on AI Max typically see 14% more conversions at a similar CPA or ROAS; the number comes from internal 2025 data and excludes retail (Google Ads Help, n.d.-d).

The part worth thinking hard about is the optimization target. The system optimizes for conversions attributed to ads, meaning conversions that follow a click. And the people most likely to convert after a click are usually the ones who were going to buy anyway. That leads to a hypothesis worth testing: the system may pour budget into exactly the group that the eBay experiment in section 4.2 found ads barely affect (Blake et al., 2015). No public study has measured this directly for Smart Bidding. For your own account, only a control group (section 5) can answer it.

### 3.4. Keywords, match types and close variants

Broad, phrase and exact match, along with negative keywords, are still the basic tools. The lines between them keep getting blurrier, partly because so many queries are new (Gomes, 2018) and partly because systems like AI Max need a wider query space (Google Ads Help, n.d.-d). That makes the search terms report as important as your keyword list: it shows which queries your ads actually appeared for.

## 4. How much does paid search really add? A review of the evidence

### 4.1. Revenue attributed to ads is not revenue caused by ads

The Google Ads report counts a conversion when a user clicks an ad and then buys. That number answers "how many orders came through ads." It does not answer "how many orders would be lost without ads."

The reason is that ad clicks and purchases move together. People who already intend to buy both search more and buy more, so non-experimental estimates overstate the returns to paid search (Blake et al., 2015). Measuring it correctly is also statistically hard. Lewis and Rao (2015) analyzed 25 large experiments with US retailers and brokerages, with total spend of 2.8 million USD. The median confidence interval on ROI was wider than 100 percentage points, because individual sales swing wildly relative to the ad spend per person. A sufficiently informative experiment could require more than 10 million person-weeks.

The definition used here and in later articles in the series: the incremental effect is the difference in outcomes with and without ads, measured against a control group that does not see the ads. Designs for building a control group, such as difference-in-differences or regression discontinuity, are covered in more depth in [Causal Inference](/en/blog/causal-inference/).

### 4.2. The eBay experiment (Blake, Nosko and Tadelis, 2015)

Blake, Nosko and Tadelis ran two large field experiments with eBay. The first targeted brand keywords. eBay stopped advertising on queries containing "eBay" on Yahoo! and MSN while continuing to advertise on Google as a control. A difference-in-differences estimate across platforms showed that about 99.5% of the lost clicks were recovered through organic results. A follow-up test on Google and another in Germany produced similar results (Blake et al., 2014). The Econometrica paper sums it up: brand keyword advertising has "no measurable short-term benefits" (Blake et al., 2015).

The second experiment targeted non-brand keywords. eBay paused all non-brand advertising in 68 US designated market areas (DMAs), about 30% of all DMAs, for 60 days, and compared them with 65 control DMAs matched on historical trends. Because the regions were not assigned fully at random, the authors used difference-in-differences: they compared the before-and-after change in sales in the paused regions with the change in the control regions (Blake et al., 2014).

```mermaid
flowchart TB
    E[eBay] --> B1[Brand: paused on Yahoo! and MSN]
    E --> N1[Non-brand: paused in 68 DMAs]
    B1 --> B2[Google kept running as control]
    N1 --> N2[65 control DMAs, 60 days]
    B2 --> R1[~99.5% of clicks recovered by organic]
    N2 --> R2[Estimated ROI −63%]
```

*Figure 2. Design of eBay's two experiments, redrawn from the descriptions in Blake et al. (2014, 2015).*

For non-brand keywords, ads had a positive effect on new and infrequent users. For frequent buyers, the group that accounts for most ad spend, there was no measurable effect (Blake et al., 2015). Taken together, the average return on non-brand advertising was negative: the working paper estimates an ROI of −63%, with a 95% confidence interval from −124% to −3%. On the same data, a standard OLS regression of sales on ad spend gives an ROI above 1,400% (Blake et al., 2014). The gap between those two numbers is the overstatement described in section 4.1, measured in dollars.

The results have clear limits. eBay is extremely well known, and the experiment measured only short-term effects. It does not prove that search ads are useless. What it shows is narrower: for a brand that already ranks first organically and faces no competitor bidding on its name, ads on its own brand name mostly buy back clicks it would have gotten anyway.

### 4.3. Contrary evidence and boundary conditions

Simonov, Nosko and Rao (2018) broadened the question with large experiments on Bing covering thousands of brands, and added a variable the eBay experiment lacked: competitors. When no competitor bids on the brand name, brand ads raise clicks by 1–4%, a statistically significant effect that shrinks as brands get bigger. That makes the cost per incremental click considerably higher than for other keywords. The picture changes completely once competitors appear. If the brand keeps advertising, competitors in positions 2–4 capture only 1–5% of clicks. If the brand does not advertise, competitors capture 18–42% of clicks. That is why the ROI of defensive advertising on your own brand name is clearly positive. The flower shop from section 1, if a big chain bids on its name, falls right into this case.

Dai, Kim and Luca (2023) asked which businesses benefit. In an experiment with Yelp covering 18,294 restaurants, 7,209 randomly selected restaurants received the standard ad package free for 3 months. Purchase intentions rose by 7–19% on average, and reviews rose by about 5%. The gains were larger for independent restaurants, those with high ratings, many reviews and a lot of organic traffic before the experiment. That runs against the intuition that "if you're strong in organic, ads are useless," though keep in mind this is Yelp, not Google Search.

Chan, Yuan, Koehler and Kumar (2011), a team of Google statisticians, reported the opposite number. Across more than 400 Search Ads Pause Studies, on average 89% of ad clicks were not replaced by organic clicks when ads were paused. Read this number in context: it comes from a model estimated on accounts that paused on their own, not at random; it measures clicks rather than sales; and the authors work for the company selling the ads. The result does not necessarily contradict eBay. Most advertisers in the sample may simply lack eBay's organic position, but the public summary does not give enough detail to say for sure.

### 4.4. Observational evidence: position, organic and generic keywords

On ad position, three studies give three answers. Ghose and Yang (2009), using a six-month panel from one retailer, found conversion rates highest at the top of the page. Agarwal, Hosanagar and Smith (2011), in a field experiment, found that CTR falls with position while conversion rates rise, so the top slot is not necessarily the most profitable. Narayanan and Kalyanam (2015) used regression discontinuity and found the causal effect of position to be much smaller than simple averages suggest, and stronger for small advertisers. The reason: simple averages mix up the effect of the position with the effect of who happens to be in it (see [Statistic and Regression](/en/blog/statistic-and-regression/) on selection bias).

Yang and Ghose (2010) found that organic and paid clicks complement each other, and that the effect of organic on paid is 3.5 times stronger than the reverse. The main result comes from a hierarchical Bayesian model on data from a retail chain. An accompanying field experiment showed higher total CTR, conversion rate and revenue when both were present. Unlike eBay, this was a retailer with an ordinary brand.

Rutz and Bucklin (2011), using data from a hotel chain, found that generic searches lead to more branded searches later, but not the other way around. Judging generic keywords only by their direct conversions will therefore undervalue them.

### 4.5. Putting it together: when paid search is likely to add revenue

Table 3 groups the results by situation. The second column is a relative level and won't transfer as-is to every account.

| Situation | Incremental effect | Source | Design |
| --- | --- | --- | --- |
| Brand, no competitor, already top organic | very low (~99.5% of clicks recovered; +1–4% clicks) | Blake et al. (2014, 2015); Simonov et al. (2018) | experiment, DiD |
| Brand, competitor bidding | high: not advertising loses 18–42% of clicks | Simonov et al. (2018) | experiment |
| Non-brand, new or infrequent customers | positive | Blake et al. (2015) | regional DiD |
| Non-brand, regular customers | close to zero | Blake et al. (2015) | regional DiD |
| Independent restaurants with many good reviews (Yelp) | positive, larger than other groups | Dai et al. (2023) | RCT |
| Pages with no organic ranking yet | most clicks not replaced | Chan et al. (2011) | model, non-random |

*Table 3. When search ads are likely to add revenue (own synthesis).*

The rows share one pattern. Ads add the most when they reach people who weren't already planning to buy from you, or when someone else is ready to take your place if you step back.

## 5. In practice: how a small business can test incrementality

The logic of the eBay experiment works at small scale too, as long as you sell in several regions.

1. **Answer two questions first.** Does your site already rank first organically for your brand name? Does the Auction Insights report in Google Ads show competitors bidding on your name? If so, turning off brand ads is risky (Simonov et al., 2018); test non-brand first.
2. **Split regions into two groups.** Pair regions of similar size and trend, then randomly pick one region in each pair to pause ads (a geo holdout). Alternating weekly pauses also work, but they are weaker.
3. **Record a few weeks before pausing**, then estimate with **difference-in-differences**: the change in the paused group minus the change in the control group.
4. **Track organic clicks** on your brand name in Search Console's Performance report; the increase is the part that got replaced.
5. **Separate new and returning customers** if you have CRM data (Blake et al., 2015).

The code below simulates this experiment: 20 regions, 16 weeks, with 10 regions pausing ads from week 9. The true effect of ads is set at +3% of sales. The "attributed to ads" report, meanwhile, shows 25%, because it also counts people who would have bought anyway.

```python
import numpy as np
import pandas as pd

rng = np.random.default_rng(7)
regions, weeks, pause_week = 20, 16, 9          # weeks 9–16: test group pauses ads
rows = []
for r in range(regions):
    group = "test" if r < 10 else "control"
    base = rng.uniform(800, 1200)                # baseline weekly sales (USD)
    for w in range(1, weeks + 1):
        ads_on = not (group == "test" and w >= pause_week)
        sales = base * (1 + 0.01 * w)            # shared trend: +1%/week
        sales *= 1.03 if ads_on else 1.0         # true ad effect: +3%
        sales *= rng.normal(1, 0.05)             # noise
        attributed = 0.25 * sales if ads_on else 0   # sales "attributed" to ads
        rows.append((r, group, w, ads_on, sales, attributed))
df = pd.DataFrame(rows, columns=["region", "group", "week", "ads_on", "sales", "attributed"])

# Difference-in-differences: (test after − test before) − (control after − control before)
df["post"] = df["week"] >= pause_week
m = df.groupby(["group", "post"])["sales"].mean().unstack()
did = (m.loc["test", True] - m.loc["test", False]) - (m.loc["control", True] - m.loc["control", False])
counterfactual = m.loc["test", True] - did   # test-group sales had ads stayed on
print("DiD (USD/region/week):", round(did, 1))                      # -33.1
print("Relative effect:", round(-did / counterfactual * 100, 1), "%")  # 3.0 %
print("Share of sales attributed to ads:",
      round(df.loc[df.ads_on, "attributed"].sum() / df.loc[df.ads_on, "sales"].sum() * 100, 1), "%")  # 25.0 %
```

![Geo holdout simulation: average sales per region in the paused group and the control group (simulated data)](/vault-assets/bv-02-attract-and-engage-customers-with-dig-2-en-e7526b16.webp)
*Figure 3. Geo holdout simulation: average sales per region in the paused group and the control group (simulated data).*

Difference-in-differences estimates that the paused group loses about 33.1 USD per region per week, or about 3.0% of sales, matching the true effect built into the simulation. The "attributed to ads" report still shows 25%, more than eight times higher. Note also that the test group was already selling less before the ads were paused, so only the changes can be compared, not the absolute levels.

This simulation is much easier than real life: the noise is only 5% and the effect is known in advance. With real sales, the swings dwarf the effect of advertising, so small experiments often lack the power to detect it (Lewis & Rao, 2015). "No statistically significant difference" may simply mean the experiment was too small. Attribution, marketing mix modeling and conversion lift are discussed in the article on [marketing measurement](/en/blog/assess-for-success-marketing-analytics-and-measurement/); Gordon et al. (2019) set these methods against the results of large experiments at Facebook.

## 6. Some search marketing numbers: sources and scope

Writing about search marketing tends to repeat a handful of numbers that few people trace back to a source. Table 4 lists the source and scope of five of them.

| Topic | Source | What the source says |
| --- | --- | --- |
| Page load speed and conversion | Akamai/SOASTA, April 2017, about 10 billion visits in one month (Akamai Technologies, 2017), via Taylor (2017) | A 100 ms delay: conversions drop by up to 7%; a 1-second delay: down by up to about 22%; a correlation, not a fixed rate per second |
| New queries each day | Gomes (2018) | 15% of daily queries are ones never seen before, a 2018 figure |
| Display Network "over 2 million websites, reaching over 90% of internet users" | Google Ads Help (n.d.-e), citing Comscore | Self-reported, with no method or measurement year given |
| Search market share in China | StatCounter Global Stats (2026) | October 2026: Baidu about 49%, Bing about 21.7% |
| Yahoo! and Bing | Microsoft (2009) | A 10-year agreement announced July 29, 2009, then still pending regulatory review |

*Table 4. Sources and scope of five search marketing numbers.*

On page speed, "up to 7%" and "up to about 22%" are maximums in an observed correlation, not averages (Taylor, 2017) (see also the article on [e-commerce stores](/en/blog/make-the-sale-build-launch-and-manage-e-commerce-stores/)). StatCounter measures page views on sites that run its tracking code, so its market shares can differ from sources that count queries.

When working out how conversion rate affects revenue, percentage change is always calculated from the starting point. With 1,000 visits and an order value of 500,000 VND (Vietnamese dong), a 2% conversion rate gives 20 orders (10 million VND) and 3% gives 30 orders (15 million VND). Going from 2% to 3% raises revenue by 50%, assuming traffic and order value stay the same. Going back from 15 to 10 million is a one-third drop.

## 7. Conclusion and checklist

Organic and paid search share one results page but run on different logic. Organic has no secret formula: write for people first, make pages easy to crawl and index, and earn real links (Google Search Central, n.d.-a, n.d.-c). In paid search, quality is part of the price, and Quality Score is a warning light, not an auction input (Google Ads Help, n.d.-a, n.d.-b).

The part most worth taking away is section 4. Search ads buy positions, not customers. How many customers they actually add depends on three things: whether the searcher already meant to buy from you, whether a competitor is waiting to take your spot, and whether your page already ranks first organically (Blake et al., 2015; Simonov et al., 2018). ROAS in Google Ads cannot answer that question. A control group can. Before your next budget increase, run through the six questions below.

<div class="callout callout-note">
<p class="callout-title">Six questions to ask before raising your search ad budget</p>

1. Is this keyword your brand name or a generic term?
2. Does your page already rank first organically for this keyword?
3. Does Auction Insights show competitors bidding on your name?
4. Are most of the people clicking new customers or returning ones?
5. Is the number you're looking at revenue attributed to ads, or incremental revenue measured against a control group?
6. Can you pause ads in a group of regions for a few weeks to measure, and is the experiment big enough?

</div>

## References

Agarwal, A., Hosanagar, K., & Smith, M. D. (2011). Location, location, location: An analysis of profitability of position in online advertising markets. *Journal of Marketing Research, 48*(6), 1057–1073. https://doi.org/10.1509/jmr.08.0468

Akamai Technologies. (2017). *The state of online retail performance: Spring 2017* [Report]. https://www.igds.org/fileadmin/uploads/igds/Documents/Research_Reports/2017/akamai-state-of-online-retail-performance-spring-2017.pdf

Blake, T., Nosko, C., & Tadelis, S. (2014). *Consumer heterogeneity and paid search effectiveness: A large scale field experiment* (NBER Working Paper No. 20171). National Bureau of Economic Research. https://doi.org/10.3386/w20171

Blake, T., Nosko, C., & Tadelis, S. (2015). Consumer heterogeneity and paid search effectiveness: A large-scale field experiment. *Econometrica, 83*(1), 155–174. https://doi.org/10.3982/ECTA12423

Brin, S., & Page, L. (1998). The anatomy of a large-scale hypertextual Web search engine. *Computer Networks and ISDN Systems, 30*(1–7), 107–117. https://doi.org/10.1016/S0169-7552(98)00110-X

Chan, D. X., Yuan, Y., Koehler, J., & Kumar, D. (2011). Incremental clicks: The impact of search advertising. *Journal of Advertising Research, 51*(4), 643–647. https://doi.org/10.2501/JAR-51-4-643-647

Dai, W., Kim, H., & Luca, M. (2023). Frontiers: Which firms gain from digital advertising? Evidence from a field experiment. *Marketing Science, 42*(3), 429–439. https://doi.org/10.1287/mksc.2023.1436

Edelman, B., Ostrovsky, M., & Schwarz, M. (2007). Internet advertising and the generalized second-price auction: Selling billions of dollars worth of keywords. *American Economic Review, 97*(1), 242–259. https://doi.org/10.1257/aer.97.1.242

Ghose, A., & Yang, S. (2009). An empirical analysis of search engine advertising: Sponsored search in electronic markets. *Management Science, 55*(10), 1605–1622. https://doi.org/10.1287/mnsc.1090.1054

Gomes, B. (2018, September 24). *Improving Search for the next 20 years*. The Keyword. https://blog.google/products-and-platforms/products/search/improving-search-next-20-years/

Google. (n.d.). *How results are automatically generated*. Retrieved November 11, 2026, from https://www.google.com/search/howsearchworks/how-search-works/ranking-results/

Google Ads Help. (n.d.-a). *About Ad Rank*. Retrieved November 11, 2026, from https://support.google.com/google-ads/answer/1722122

Google Ads Help. (n.d.-b). *About Quality Score for Search campaigns*. Retrieved November 11, 2026, from https://support.google.com/google-ads/answer/6167118

Google Ads Help. (n.d.-c). *About Smart Bidding*. Retrieved November 11, 2026, from https://support.google.com/google-ads/answer/7065882

Google Ads Help. (n.d.-d). *About AI Max for Search campaigns*. Retrieved November 11, 2026, from https://support.google.com/google-ads/answer/15910366

Google Ads Help. (n.d.-e). *Display Network: Definition*. Retrieved November 11, 2026, from https://support.google.com/google-ads/answer/117120

Google Search Central. (n.d.-a). *In-depth guide to how Google Search works*. Retrieved November 11, 2026, from https://developers.google.com/search/docs/fundamentals/how-search-works

Google Search Central. (n.d.-b). *A guide to Google Search ranking systems*. Retrieved November 11, 2026, from https://developers.google.com/search/docs/appearance/ranking-systems-guide

Google Search Central. (n.d.-c). *Understanding page experience in Google Search results*. Retrieved November 11, 2026, from https://developers.google.com/search/docs/appearance/page-experience

Gordon, B. R., Zettelmeyer, F., Bhargava, N., & Chapsky, D. (2019). A comparison of approaches to advertising measurement: Evidence from big field experiments at Facebook. *Marketing Science, 38*(2), 193–225. https://doi.org/10.1287/mksc.2018.1135

Lewis, R. A., & Rao, J. M. (2015). The unfavorable economics of measuring the returns to advertising. *The Quarterly Journal of Economics, 130*(4), 1941–1973. https://doi.org/10.1093/qje/qjv023

Microsoft. (2009, July 29). *Microsoft, Yahoo! change search landscape* [Press release]. https://news.microsoft.com/source/2009/07/29/microsoft-yahoo-change-search-landscape/

Narayanan, S., & Kalyanam, K. (2015). Position effects in search advertising and their moderators: A regression discontinuity approach. *Marketing Science, 34*(3), 388–407. https://doi.org/10.1287/mksc.2014.0893

Rutz, O. J., & Bucklin, R. E. (2011). From generic to branded: A model of spillover in paid search advertising. *Journal of Marketing Research, 48*(1), 87–102. https://doi.org/10.1509/jmkr.48.1.87

Simonov, A., Nosko, C., & Rao, J. M. (2018). Competition and crowd-out for brand keywords in sponsored search. *Marketing Science, 37*(2), 200–215. https://doi.org/10.1287/mksc.2017.1065

StatCounter Global Stats. (2026). *Search engine market share China, October 2026* [Dataset]. Retrieved November 11, 2026, from https://gs.statcounter.com/search-engine-market-share/all/china

Taylor, G. (2017, May 1). *Milliseconds matter: A 0.1 second delay can hurt conversions 7%*. Retail TouchPoints. https://www.retailtouchpoints.com/topics/digital-commerce/milliseconds-matter-a-0-1-second-delay-can-hurt-conversions-7

Varian, H. R. (2007). Position auctions. *International Journal of Industrial Organization, 25*(6), 1163–1178. https://doi.org/10.1016/j.ijindorg.2006.10.002

Yang, S., & Ghose, A. (2010). Analyzing the relationship between organic and sponsored search advertising: Positive, negative, or zero interdependence? *Marketing Science, 29*(4), 602–623. https://doi.org/10.1287/mksc.1090.0552
