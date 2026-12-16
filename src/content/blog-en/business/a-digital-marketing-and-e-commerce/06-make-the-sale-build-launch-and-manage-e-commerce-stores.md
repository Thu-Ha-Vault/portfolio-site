---
title: >-
  Cart Abandonment, Reviews, and Marginal ROAS: What Actually Makes an Online
  Store Sell
type: article
tags:
  - article
  - business
  - e-commerce
  - conversion-optimization
  - advertising-economics
section: Business
folder: Business / A - Digital Marketing and E-commerce
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Kinh doanh/BV - 06 - Make the Sale -
  Build, Launch, and Manage E-commerce Stores (EN).md
url: /en/blog/make-the-sale-build-launch-and-manage-e-commerce-stores/
topic: business
updated: '2026-12-02'
date: '2026-12-02'
status: draft
order: 6
lang: en
translationUrl: /blog/make-the-sale-build-launch-and-manage-e-commerce-stores/
translationTitle: >-
  Bỏ giỏ hàng, review và ROAS biên: điều gì thật sự giúp shop online bán được
  hàng
description: >-
  What the 70% cart abandonment rate measures, why shoppers leave, how much
  reviews and remarketing help, and how to set ad budgets by marginal ROAS.
isIndex: false
---
The average cart abandonment rate is about 70%: Baymard Institute puts it at 70.22% across 50 industry studies, and the most common reason shoppers give for abandoning an order is extra costs, chosen by 40% of respondents. Most of what a store can fix sits in checkout. Reviews and remarketing do help, but the research shows average effects that are smaller and far more context-dependent than vendors tend to promise. For ad budgets, the number that matters is marginal ROAS, not average ROAS: spending more only pays when marginal ROAS is at least 1 ÷ gross margin, which means at least 2 if your gross margin is 50%. This article is for small online store owners, marketers running Google Shopping or Performance Max, and anyone learning digital marketing, and it includes Python code so you can rerun the numbers yourself.

<div class="callout callout-note">
<p class="callout-title">Key takeaways</p>

- "70% abandon their carts" is an unweighted average of 50 studies (2006–2025) that range from 55% to 84%. It does not mean 70% of revenue is lost (Baymard Institute, 2026).
- Reviews raise sales, but the average correlation between eWOM and sales is only 0.091 (Babić Rosario et al., 2016).
- On average, dynamic retargeting ads do worse than generic ads unless the shopper already has a specific preference (Lambrecht & Tucker, 2013).
- Set budgets by marginal ROAS and gross margin: an average ROAS of 1.6 can still come with a loss.

</div>

## 1. What cart abandonment is, and what the 70% figure measures

Cart abandonment happens when a shopper adds a product to the cart, or starts checking out, and then leaves without completing the order. The rate is usually calculated as 1 minus the ratio of completed orders to carts created. A store with 1,000 carts and 300 orders over the same period has a 70% abandonment rate. The diagram below separates the two places where shoppers drop off, because the causes and the fixes differ.

```mermaid
flowchart TB
    A[Visits] --> B[Product page]
    B --> C[Add to cart]
    C --> D[Checkout]
    C -.-> X[Leave: just browsing, comparing prices, saving items]
    D --> E[Completed order]
    D -.-> Y[Leave: extra costs, forced account creation, long forms, security worries]
```

The "about 70%" figure comes from Baymard Institute, a user experience research organization focused on e-commerce. Baymard's statistics page (updated October 28, 2026) lists an average abandonment rate of 70.22%. That is an **unweighted average** of 50 industry studies published between 2006 and 2025, with individual results ranging from 55% to 84% (Baymard Institute, 2026). Unweighted means a study of a few thousand shopping sessions counts the same as a study of millions.

The number does not mean 70% of potential revenue is lost. The pooled studies don't share one definition: some count from add-to-cart, others from the start of checkout. Many people who abandon a cart never meant to buy right away; Baymard also reports that 42% of US online shoppers say they were "just browsing, not ready to buy." And shoppers use carts as wish lists, price comparison tools, or a way to check shipping costs. An abandoned cart is not necessarily a lost order.

<div class="callout callout-warning">
<p class="callout-title">Three kinds of evidence in this article</p>

The article draws on three kinds of sources with different levels of reliability: **peer-reviewed academic research** (field experiments, meta-analyses), **industry surveys and compilations** (Baymard Institute, Spiegel Research Center), and **figures published by ad platforms** about their own products (Google). The third kind tells you what the platform claims. It is not independent evidence.

</div>

## 2. Why shoppers abandon carts and how to reduce checkout friction

### 2.1. Abandonment reasons from Baymard's survey

Baymard asked US online shoppers why they abandoned an order during checkout, after excluding the "just browsing" group. Table 1 ranks the reasons by share of respondents. People could pick more than one reason, so the total exceeds 100%.

**Table 1.** Reasons for abandoning an order during checkout ("just browsing" excluded). Source: Baymard Institute (2026), accessed November 11, 2026.

| Reason | Share |
|---|---|
| Extra costs too high (shipping, tax, fees) | 40% |
| Delivery was too slow | 20% |
| Didn't trust the site with credit card information | 19% |
| Site required creating an account | 18% |
| Checkout too long or complicated | 17% |
| Website errors or crashes | 17% |
| Unsatisfactory return policy | 13% |
| Couldn't see or calculate total order cost up front | 12% |
| Credit card was declined | 10% |
| Not enough payment methods | 9% |

Money is the biggest reason. About 4 in 10 people abandon over extra costs, twice as many as the second reason. Six of the ten reasons are entirely within the store's control: late-revealed fees, forced accounts, long forms, site errors, return policies, and too few payment methods.

These are self-reported data: respondents pick the reason that sounds plausible, which may not be the real one. The published page doesn't give the sample size or survey year, so the article cites it with an access date.

### 2.2. What academic research says

Rajamma, Paswan, and Hossain (2009) ran a self-administered online survey of people who had bought online at least once in the previous year, looking for what drives the tendency to abandon carts at the **transaction completion stage**. Perceived transaction inconvenience was the main predictor, and perceived risk also raised the tendency to abandon. Perceived waiting time was a predictor too, but it was **negatively** related to abandonment. That result runs against intuition and the abstract doesn't explain the mechanism, so don't conclude that a slow checkout is fine. The other two findings line up with Baymard's survey.

Another line of research asks what carts are used for besides buying. Close and Kukar-Kinney (2010) pose exactly that question in "Beyond buying: Motivations behind consumers' online shopping cart use." If carts work as wish lists and price comparison tools, abandonment can't, and shouldn't, be driven to zero.

### 2.3. What to fix first

For a small store, start with the cheapest changes that target the biggest reasons:

1. **Show the total cost (shipping, tax, fees) as early as possible**, ideally on the product page or in the cart, with a shipping estimator based on the address.
2. **Allow guest checkout.**
3. **Shorten the checkout form**: drop fields you don't need for delivery, autofill addresses, and break the process into clear steps.
4. **Add trust signals** at the payment step: familiar payment gateways and real contact information.
5. **State delivery times and the return policy** before shoppers enter payment details.

Measure each change by the checkout completion rate, ideally with an A/B test.

## 3. How much reviews affect sales

After checkout, the lever people mention most is reviews, or more broadly electronic word of mouth (eWOM). The useful question is how big the effect is and under what conditions.

### 3.1. The classic evidence: books on Amazon and Barnes & Noble

The most cited study on reviews is Chevalier and Mayzlin (2006). The authors compared the relative sales of **the same book** on Amazon and Barnes & Noble over time. The approach is close to difference-in-differences. A book's quality, popularity, and promotions are the same on both sites, so the remaining difference between sites can be attributed to differences in reviews.

Reviews on both sites were mostly positive, and Amazon had more reviews and longer ones. When a book's reviews improved on one site, its relative sales on that site went up. In most of the sample, a one-star review had a bigger effect than a five-star review: bad news weighs more than good news. Data on review length also suggest that shoppers read the text, not just the star rating.

Books are cheap items with lots of reviews. The results don't automatically carry over to a small store selling products with few reviews.

### 3.2. Meta-analyses: how big is the average effect?

You, Vadakkepatt, and Joshi (2015) pooled 51 studies, covering 339 elasticities for **volume** (number of reviews) and 271 for **valence** (average rating, how positive reviews are). The mean volume elasticity was 0.236 and the mean valence elasticity was 0.417. Elasticities were higher for privately consumed products, for products that are hard to try before buying, in less competitive industries, and when reviews appeared on independent review sites rather than on the seller's own site.

Babić Rosario and colleagues (2016) pooled 1,532 effect sizes from 96 studies across 40 platforms and 26 product categories. The average correlation between eWOM and sales was 0.091: positive, but small. Volume mattered more than valence. Negative reviews didn't always hurt sales. What did hurt was high **dispersion**, meaning reviews that sharply contradict one another.

<div class="callout callout-note">
<p class="callout-title">Elasticity vs. correlation</p>

Elasticity answers the question: if variable A rises 1%, by what percentage do sales rise? A volume elasticity of 0.236 means a 10% increase in the number of reviews goes with roughly a 2.4% increase in sales. Correlation measures how closely two variables move together, from −1 to 1, and has no units. A correlation of 0.091 says reviews and sales do move together, but most of the variation in sales comes from other factors. The two meta-analyses use different measures, so you can't say which one found the "stronger" effect.

</div>

### 3.3. The Spiegel Research Center report

Figures like "reviews multiply conversion" usually trace back to a report by the Spiegel Research Center (2017) at Medill, Northwestern University. The report says that a product with 5 reviews is 270% more likely to be purchased than one with no reviews; displaying reviews increases conversion by 190% for lower-priced products and 380% for higher-priced ones; and purchase likelihood peaks at an average rating of 4.0–4.7 stars, then declines as the rating approaches 5.0.

This is a report from a university research center, not peer-reviewed, and the published page doesn't describe its data source or method. Figures like "+270%" also compare products with and without reviews, so they run into the same problem noted in section 3.1: products that sell well naturally collect more reviews.

Even so, two practical takeaways from the report agree with the meta-analyses and are fairly safe to use. The first few reviews matter most, because they move a product from "no reviews" to "has reviews," which fits the finding that volume has a strong effect. And a perfect 5.0 can be less believable than a 4.5, because shoppers suspect the reviews have been curated.

## 4. Remarketing to cart abandoners: when it works

Remarketing (or retargeting) means showing ads to people who have already visited your site. Dynamic remarketing shows the exact products a shopper viewed or left in the cart. It sounds sensible, but field experiments tell a more complicated story. If you've read about [retargeting on social media](/en/blog/from-likes-to-leads-interact-with-customers-online/), this section adds the experimental evidence.

### 4.1. On average, dynamic retargeting does worse than generic ads

Lambrecht and Tucker (2013) ran a field experiment with an online travel company, comparing dynamic retargeting ads (showing the exact product a shopper viewed) with the brand's generic ads. On average, dynamic retargeting was **less effective** than generic ads. When shoppers had already shown a specific preference, for example by visiting a review site to compare options, dynamic retargeting was no longer worse. The authors explain this through how specific a shopper's preferences are. Early in their search, shoppers think about products in broad terms and respond better to broad information. Once their preferences have narrowed, an ad showing the exact product starts to work.

### 4.2. Timing and placement

Bleier and Eisenbeiss (2015) ran two large field experiments and two lab experiments on personalized banners. Highly personalized banners (showing the exact product) worked best **right after** a store visit and then lost effectiveness quickly; moderately personalized banners held up better over time. For view-through effectiveness, meaning a shopper sees a banner and later visits the site on their own, personalization only helped on websites that matched the shopper's browsing goal at that moment. On sites that didn't match, it reduced effectiveness.

Taken together, the two studies show that dynamic remarketing helps when the shopper already has a specific preference, when the ad appears soon after the visit, and when the placement fits the context.

### 4.3. Triggered emails for browse abandoners

Behavior-triggered emails have clearer experimental evidence. Goic, Rojas, and Saavedra (2021) studied browse abandonment, where a shopper views products and then leaves, at an omnichannel retailer. About half the sample was randomly assigned to receive emails and the other half received none. Because assignment was random, the difference between the groups can be read as the causal effect of the email. The email group generated more revenue in the online channel and in the featured category. Retargeting based on a longer browsing history was associated with larger conversion gains, so the more an email draws on what the retailer knows about the shopper, the better it works.

Small stores can use this design right away: instead of sending a cart reminder to everyone, keep a random group that gets no email so you know how much revenue the email actually adds. Email sequence design is covered in more depth in the article on [email marketing](/en/blog/think-outside-the-inbox-email-marketing/).

### 4.4. Why remarketing reports aren't causal evidence

People in a remarketing audience have already visited the site and added items to the cart, so they already have high purchase intent. Comparing "people who saw the ad" with "people who didn't" therefore suffers from selection bias: many of them would have come back and bought without any ad. The problem is explained in detail in the [causal inference](/en/blog/causal-inference/) framework.

Measuring it properly is hard and expensive. Lewis and Rao (2015) analyzed 25 large online advertising field experiments and found that the confidence interval for median ROI was more than 100 percentage points wide. Even large experiments struggle to tell a profitable campaign from a losing one. Johnson, Lewis, and Nubbemeyer (2017) proposed ghost ads: recording which people in the control group would have seen the ad, which makes measurement cheaper and more precise. For a small store, the most practical option is a random holdout group. Randomly withhold ads from part of the remarketing list and compare revenue between the two groups; how big the holdout should be depends on sample size and noise. Holdouts and iROAS are covered in the article on [marketing measurement](/en/blog/assess-for-success-marketing-analytics-and-measurement/).

## 5. Ad budgets: diminishing returns, marginal ROAS, and cost of goods

### 5.1. ROAS, marginal ROAS, and the point of diminishing returns

ROAS (return on ad spend) is ad-driven revenue divided by ad spend. Revenue here is measured at **selling price** (see the suit example in section 5.2). ROAS doesn't subtract the cost of goods, so a ROAS above 1 doesn't mean you're making money.

Marginal ROAS is the additional revenue divided by the additional spend when you raise the budget by one step: ΔR ÷ ΔS. The law of diminishing returns in advertising says that, all else equal, each extra dollar usually brings in less revenue than the one before. For decision-making, the **point of diminishing returns** is the spend level at which marginal ROAS falls to the break-even threshold. Before accounting for cost of goods, that threshold is 1, and that is where revenue minus ad spend peaks. It is not where average ROAS peaks; average ROAS is usually highest at the very first level of spend.

**Table 2.** Illustrative table (hypothetical data): average ROAS, marginal ROAS, and contribution profit by gross margin. In USD.

| Ad spend | Revenue | Avg. ROAS | Marginal ROAS | Profit, 100% gross margin | 60% | 50% | 30% |
|---|---|---|---|---|---|---|---|
| 0 | 0 | – | – | 0 | 0 | 0 | 0 |
| 5,000 | 10,000 | 2.00 | 2.0 | 5,000 | 1,000 | 0 | −2,000 |
| 10,000 | 19,000 | 1.90 | 1.8 | 9,000 | **1,400** | −500 | −4,300 |
| 15,000 | 27,000 | 1.80 | 1.6 | 12,000 | 1,200 | −1,500 | −6,900 |
| 20,000 | 34,000 | 1.70 | 1.4 | 14,000 | 400 | −3,000 | −9,800 |
| 25,000 | 40,000 | 1.60 | 1.2 | **15,000** | −1,000 | −5,000 | −13,000 |
| 30,000 | 44,000 | 1.47 | 0.8 | 14,000 | −3,600 | −8,000 | −16,800 |
| 35,000 | 46,000 | 1.31 | 0.4 | 11,000 | −7,400 | −12,000 | −21,200 |
| 40,000 | 47,000 | 1.18 | 0.2 | 7,000 | −11,800 | −16,500 | −25,900 |

Look at the two ROAS columns. Average ROAS falls slowly, from 2.0 to 1.18, and always stays above 1. If that's all you look at, every spend level seems "profitable." Marginal ROAS falls much faster, from 2.0 to 0.2. The step from $25,000 to $30,000 has a marginal ROAS of 0.8: the extra $5,000 brings in only $4,000 of revenue, even if the goods cost nothing at all.

![Average and marginal ROAS by ad spend in the illustrative table (hypothetical data)](/vault-assets/bv-06-make-the-sale-build-launch-and-manage-1-en-03ba2560.webp)
*Figure 1. Average and marginal ROAS by ad spend in the illustrative table (hypothetical data).*

If "profit" is just revenue minus ad spend (the 100% gross margin column), the best level is $25,000, with a profit of $15,000. That column quietly assumes the goods have no cost, which no retailer ever gets.

### 5.2. Adding cost of goods: when advertising actually pays

Let m be the gross margin, the share of revenue left after subtracting the cost of goods sold. The contribution profit from advertising is:

$$\pi(S) = m \cdot R(S) - S$$

One more step of spend pays off when the added gross profit exceeds the added cost, that is, $m \cdot \Delta R \geq \Delta S$, or:

$$\text{Marginal ROAS} \geq \frac{1}{m}$$

$1 \div m$ is the **break-even ROAS**. At a 60% gross margin, break-even ROAS is 1.67; at 50% it's 2; at 30% it's 3.33. Applied to Table 2:

- **100% gross margin** (no cost of goods): the optimum is $25,000, with a profit of $15,000.
- **60% gross margin**: the optimum is $10,000, with a profit of only $1,400. From $25,000 up, every spend level loses money, even though average ROAS there is still 1.6.
- **50% gross margin**: the first step has a marginal ROAS of exactly 2.0 = 1 ÷ 0.5, so profit at $5,000 is 0, the same as spending nothing. Every higher level loses money.
- **30–40% gross margin**: every spend level in the table loses money.

With the same revenue curve, the optimal spend moves from $25,000 to 0 just because the gross margin changes. The code below (run with pandas) recomputes Table 2 and the optimum for each gross margin.

```python
import pandas as pd

# Illustrative table (hypothetical data), in USD
df = pd.DataFrame({
    "spend":   [0, 5000, 10000, 15000, 20000, 25000, 30000, 35000, 40000],
    "revenue": [0, 10000, 19000, 27000, 34000, 40000, 44000, 46000, 47000],
})
df["roas_avg"] = df.revenue / df.spend.where(df.spend > 0)      # average ROAS
df["roas_marginal"] = df.revenue.diff() / df.spend.diff()       # marginal ROAS per step

for m in [1.0, 0.6, 0.5, 0.3]:                                   # gross margin
    profit = m * df.revenue - df.spend                           # contribution profit
    i = profit.idxmax()
    print(f"gross margin {m:.0%}: break-even ROAS {1/m:.2f}, "
          f"optimal spend {df.spend[i]:,} USD, profit {profit[i]:,.0f} USD")
print(df.round(3).to_string(index=False))
```

<div class="callout callout-example">
<p class="callout-title">Example: a suit with a ROAS of 8</p>

A store sells custom-tailored suits at $800. It spends $45,000 on ads over six months and brings in $360,000 from ad-driven customers, a ROAS of 8. Assume the product line has a 50% gross margin. Break-even ROAS is then 1 ÷ 0.5 = 2, and an average ROAS of 8 is well above it. The question for the next period is a different one: if the budget goes up one more step, will the extra revenue still be at least twice the extra spend? An average ROAS of 8 can't answer that.

</div>

A high average ROAS hides a low marginal ROAS. That's the "ROAS trap": a campaign with an average ROAS of 4 can still be burning money on the last 20% of its budget.

### 5.3. Target bid, bid increase, and Maximize conversion value

**Revenue per click** is the average revenue from each paid ad click. The usual formula is:

$$\text{Target bid} = \frac{\text{revenue per click}}{\text{target ROAS}}$$

With revenue per click of $2 and a target ROAS of 160% (1.6), the target bid is 2 ÷ 1.6 = $1.25. This formula keeps the keyword's **average** ROAS at the target. So the hard part is choosing the target ROAS. Following section 5.2, the target should start from your margin (break-even ROAS = 1 ÷ gross margin, plus the profit you want), not just from the last few weeks of performance. Setting a target ROAS of 1.6 on products with a 50% gross margin means accepting a loss on every ad-driven order.

For holidays, when revenue per click is expected to rise, the bid increase is:

$$\text{Bid increase} = \frac{\text{forecast revenue per click} - \text{average revenue per click}}{\text{average revenue per click}} \times 100\%$$

For example, (5 − 2) ÷ 2 × 100% = 150%. Forecast revenue per click is an estimate, so the resulting bid carries error too.

The **Maximize conversion value** automated bidding strategy maximizes total conversion value within your budget; when you also set a target ROAS, it behaves like Target ROAS. Without a target ROAS, it will try to spend your full average daily budget (Google, n.d.). With this strategy, the budget you enter is in effect a decision about marginal ROAS. Set it too high and the system moves down into the tail of the response curve, where marginal ROAS is low.

### 5.4. Fitting a response curve in Python

To estimate marginal ROAS between the steps in Table 2, you can fit a continuous response curve and take its derivative. Two common concave, saturating forms are:

- **Michaelis–Menten**: $R(S) = \dfrac{V \cdot S}{K + S}$, where V is the maximum (asymptotic) revenue and K is the spend that yields half of V.
- **Exponential saturation**: $R(S) = a\,(1 - e^{-bS})$, where a is the asymptote and b is the saturation rate.

Biologists fit dose–response curves the same way. Ritz and Streibig (2005) use nonlinear least squares to fit saturating models, including a self-defined Michaelis–Menten model for Puromycin enzyme data, and then compute standard errors for derived quantities (such as effective doses) with the **delta method**. Here the derived quantity is the optimal spend. For Michaelis–Menten, the derivative is $R'(S) = VK/(K+S)^2$; setting $R'(S) = 1/m$ gives:

$$S^* = \sqrt{m \cdot V \cdot K} - K$$

Because $S^*$ is a function of the parameters V and K, its standard error comes from the delta method: $\mathrm{SE}(S^*) \approx \sqrt{g^\top \Sigma g}$, where g is the gradient of $S^*$ with respect to the parameters and Σ is the parameter covariance matrix. Background on nonlinear regression and derivatives is in [statistics and regression](/en/blog/statistic-and-regression/). The code below was run with scipy 1.17:

```python
import numpy as np
from scipy.optimize import curve_fit

S = np.arange(0, 45000, 5000.0)
R = np.array([0, 10000, 19000, 27000, 34000, 40000, 44000, 46000, 47000.0])

def mm(s, V, K):                 # Michaelis–Menten: R = V·S / (K + S)
    return V * s / (K + s)

theta, cov = curve_fit(mm, S, R, p0=[90000, 30000])
V, K = theta
print("V =", round(V), "SE", round(np.sqrt(cov[0, 0])))
print("K =", round(K), "SE", round(np.sqrt(cov[1, 1])))

def s_opt(th, m):                # marginal ROAS R'(S) = V·K/(K+S)² = 1/m
    V, K = th
    return np.sqrt(m * V * K) - K

def delta_se(th, cov, m, h=1e-6):    # delta method: SE = sqrt(gᵀ·Σ·g)
    g = np.array([(s_opt(th + h * t * e, m) - s_opt(th - h * t * e, m)) / (2 * h * t)
                  for t, e in zip(th, np.eye(2))])
    return np.sqrt(g @ cov @ g)

for m in [1.0, 0.6, 0.5]:
    print(f"gross margin {m:.0%}: S* = {s_opt(theta, m):,.0f} USD, "
          f"SE = {delta_se(theta, cov, m):,.0f} USD")
```

Results: V ≈ $93,726 (SE 8,442) and K ≈ $36,288 (SE 5,714). The spend at which marginal ROAS equals the break-even threshold is about $22,031 at a 100% gross margin (delta-method SE $1,528), $8,886 at 60% (SE $352), and $4,950 at 50% (SE $697). Fitting the exponential form gives a ≈ $60,915 and very similar optima: $22,272, $9,533, and $4,986. To check the delta method, you can bootstrap the residuals: add resampled residuals back onto the fitted curve and refit 2,000 times. The 95% interval for the optimum at a 100% gross margin is $19,631–$25,219 with Michaelis–Menten and $20,681–$24,416 with the exponential form.

![Michaelis–Menten response curve (95% delta-method band) and exponential saturation curve fitted to the 9 points of the illustrative table (hypothetical data)](/vault-assets/bv-06-make-the-sale-build-launch-and-manage-2-en-bd130b80.webp)
*Figure 2. Michaelis–Menten response curve (95% delta-method band) and exponential saturation curve fitted to the 9 points of the illustrative table (hypothetical data); diamonds mark the optimal spend at gross margins of 100%, 60%, and 50%. The gray area is extrapolation.*

The curve puts the marginal-ROAS-equals-1 point at about $22,000, while the discrete grid in Table 2 picks $25,000. The two results don't conflict. The table only has $5,000 steps, and the points at $25,000 and $30,000 sit above the fitted curve; the bootstrap interval of $19,631–$25,219 contains both values. Extrapolation is the bigger worry. Within the range of the data the two curves almost overlap, but their asymptotes are $93,726 and $60,915, and at $80,000 of spend the two models predict $64,479 and $58,451. Data between $0 and $40,000 can't tell you which form holds beyond that range, so "what if we double the budget?" is the hardest question to answer. The nine hypothetical points are also almost noise-free, so the standard errors above only illustrate the method.

### 5.5. Evidence on the shape and noise of response curves

The illustrative table assumes a response curve that is concave from the first dollar and measured precisely. Both assumptions can be wrong.

On size, Sethuraman, Tellis, and Briesch (2011) pooled 751 short-term and 402 long-term brand advertising elasticities from 56 studies (1960–2008). The mean short-term elasticity was 0.12 and the long-term one was 0.24: a 10% increase in ad spend goes with roughly a 1.2% increase in sales in the short run. The marginal return on advertising is therefore usually low.

On shape, Vakratsas, Feinberg, Bass, and Kalyanaram (2004) built a dynamic probabilistic threshold model and found evidence of a **threshold effect** in auto industry data (SUVs, minivans): below a certain level of spend, advertising has almost no effect. The response curve is then S-shaped rather than concave everywhere. With an S-curve, spending too little is also wasteful, and the "marginal ROAS falls" rule only holds past the inflection point.

On noise, in addition to Lewis and Rao (2015) in section 4.4, Blake, Nosko, and Tadelis (2015) ran a series of large field experiments on paid search at eBay. Because ad clicks and purchase intent go together, the returns measured experimentally were only a small fraction of non-experimental estimates. Ads on brand keywords had no measurable short-term benefit. On non-brand keywords, new and infrequent customers responded positively. But frequent buyers, who would have bought without seeing an ad, accounted for most of the spending, which made average returns negative. See also [search advertising](/en/blog/attract-and-engage-customers-with-digital-marketing/).

A store's real response curve can only be estimated through controlled budget experiments, and it always comes with large error; Figure 2 is a tool for reasoning, nothing more.

## 6. Google Ads updates: Smart Shopping, Discovery, and Maximize conversion value

Smart Shopping and Discovery campaigns have both been replaced. On January 27, 2022, Google announced that Smart Shopping and Local campaigns would move to **Performance Max**. Automatic upgrades ran from July to September 2022, and once an old campaign was upgraded, you could no longer create new campaigns of the old type (Google, 2022). On the same page, Google reports that upgraded advertisers saw an average 12% increase in conversion value at the same or better ROAS, based on internal data from September–October 2021. That's Google reporting on its own product, not an independent evaluation.

**Discovery campaigns** became **Demand Gen**. Demand Gen opened to all advertisers in October 2023, and the remaining Discovery campaigns were upgraded automatically between January and March 2024 (Google, 2023).

On bidding, Maximize conversion value maximizes **total conversion value** within your budget and needs conversion values recorded for each transaction (Google, n.d.). Everything in section 5 applies to Performance Max unchanged: automation changes how bids are set, not the economics of cost of goods.

## 7. Often-repeated numbers: which ones can be traced to a source

Plenty of numbers about online selling get copied from one article to the next online, rarely with their origin. Table 3 collects a few of these widely shared figures and the sources that can be traced. "Not traced" means no original study or report with a stated method was found. The number may be right, but it shouldn't be cited as fact.

**Table 3.** Common figures about online selling and the status of their sources (accessed November 2026).

| Common figure | Traceable source | How to use it |
|---|---|---|
| About half abandon carts over extra costs | Baymard (2026): 40% | Use 40% |
| 89% of consumers read reviews before buying | Not traced | Don't |
| Conversion is 3.5 times higher with reviews | Not traced; closest is Spiegel (2017) | Use Spiegel's figures, noting they're not peer-reviewed |
| Smart Shopping raises conversion value by 20% | No original Google document traced | Don't; see the +12% Performance Max figure in section 6 |
| About 11% of cart reminder email recipients click and buy | Not traced | Don't; measure it yourself with a holdout |
| 90% leave slow sites; a 1-second delay cuts conversion by 20% | Not traced | Don't |
| 71% of disabled people leave hard-to-use sites | Click-Away Surveys Ltd. (2016) | Only within the survey's scope (see below) |

The Click-Away Pound Survey 2016 reports that 71% of people with access needs in the UK would leave a website they found hard to use, and estimates the cost to businesses at about £11.75 billion (Click-Away Surveys Ltd., 2016). That is self-reported intent from one group in one country, with no stated sample size or method. A sounder approach is to test your site against WCAG 2.2, the W3C Recommendation dated December 12, 2024 (World Wide Web Consortium, 2024).

## 8. Checklist for small stores

The six steps below are ordered by rising cost; the evidence behind each one also gets weaker down the list:

1. **Show the total cost before checkout and turn on guest checkout.** Industry surveys and academic research both point to these two reasons for abandonment (Baymard Institute, 2026; Rajamma et al., 2009).
2. **Get the first few reviews for each product** before chasing a 5.0 rating. Volume matters more than valence, and a 4.0–4.7 rating is trusted more than a perfect score (Babić Rosario et al., 2016; Spiegel Research Center, 2017).
3. **Run remarketing with a random holdout group**, and test generic ads against dynamic ads instead of defaulting to dynamic (Lambrecht & Tucker, 2013; Johnson et al., 2017). For cart or browse reminder emails, also keep a group that receives nothing (Goic et al., 2021).
4. **Calculate break-even ROAS = 1 ÷ gross margin** for each product group, and use it as the floor when setting a target ROAS.
5. **Track marginal ROAS for each budget step**, not just average ROAS. Raise budgets one step at a time and compare the added revenue with the added spend; don't extrapolate far beyond the spend range you've tested.
6. **Audit accessibility against WCAG 2.2** (World Wide Web Consortium, 2024).

## 9. Conclusion

The findings in this article are not equally solid. The checkout evidence is the strongest: industry surveys and academic research both point to extra costs, inconvenience, and risk. Reviews and remarketing work, but their effects are smaller and more context-dependent than the marketing around them suggests, and a platform's remarketing report is not causal evidence. On budgets, the first thing to do is compute break-even ROAS from the gross margin of each product group, then raise the budget only while the marginal ROAS of the next step stays above that line.

The article on [customer retention](/en/blog/satisfaction-guaranteed-develop-customer-loyalty-online/) extends the math in section 5: once you account for customer lifetime value, the break-even ROAS for a first purchase can be lower than 1 ÷ gross margin, provided customers really do come back.

## FAQ

**What ROAS do you need to be profitable?**
Break-even ROAS equals 1 ÷ gross margin: 2 at a 50% gross margin, 3.33 at 30%. When deciding whether to spend more, compare the marginal ROAS of the next budget step against this threshold, not the average ROAS.

**How many reviews are enough, and is 5 stars best?**
There's no universal number. The Spiegel Research Center (2017) reports that purchase likelihood rises sharply as a product goes from no reviews to 5 reviews and peaks at 4.0–4.7 stars. The report isn't peer-reviewed, but it points the same way as the meta-analyses.

## References

Babić Rosario, A., Sotgiu, F., De Valck, K., & Bijmolt, T. H. A. (2016). The effect of electronic word of mouth on sales: A meta-analytic review of platform, product, and metric factors. *Journal of Marketing Research, 53*(3), 297–318. https://doi.org/10.1509/jmr.14.0380

Baymard Institute. (2026, October 28). *Cart abandonment rate statistics*. Retrieved November 11, 2026, from https://baymard.com/lists/cart-abandonment-rate

Blake, T., Nosko, C., & Tadelis, S. (2015). Consumer heterogeneity and paid search effectiveness: A large-scale field experiment. *Econometrica, 83*(1), 155–174. https://doi.org/10.3982/ECTA12423

Bleier, A., & Eisenbeiss, M. (2015). Personalized online advertising effectiveness: The interplay of what, when, and where. *Marketing Science, 34*(5), 669–688. https://doi.org/10.1287/mksc.2015.0930

Chevalier, J. A., & Mayzlin, D. (2006). The effect of word of mouth on sales: Online book reviews. *Journal of Marketing Research, 43*(3), 345–354. https://doi.org/10.1509/jmkr.43.3.345

Click-Away Surveys Ltd. (2016). *Click-Away Pound Survey 2016: Final report*. https://clickawaypound.com/cap16finalreport.html

Close, A. G., & Kukar-Kinney, M. (2010). Beyond buying: Motivations behind consumers' online shopping cart use. *Journal of Business Research, 63*(9–10), 986–992. https://doi.org/10.1016/j.jbusres.2009.01.022

Goic, M., Rojas, A., & Saavedra, I. (2021). The effectiveness of triggered email marketing in addressing browse abandonments. *Journal of Interactive Marketing, 55*(1), 118–145. https://doi.org/10.1016/j.intmar.2021.02.002

Google. (n.d.). *About Maximize conversion value bidding*. Google Ads Help. Retrieved November 11, 2026, from https://support.google.com/google-ads/answer/7684216

Google. (2022, January 27). *Learn more about Smart Shopping and Local campaign upgrades to Performance Max*. Google Ads Help. Retrieved November 11, 2026, from https://support.google.com/google-ads/answer/11576060

Google. (2023, August 15). *Get ready to upgrade your Discovery ads to Demand Gen*. Google Ads Help. Retrieved November 11, 2026, from https://support.google.com/google-ads/answer/13859703

Johnson, G. A., Lewis, R. A., & Nubbemeyer, E. I. (2017). Ghost ads: Improving the economics of measuring online ad effectiveness. *Journal of Marketing Research, 54*(6), 867–884. https://doi.org/10.1509/jmr.15.0297

Lambrecht, A., & Tucker, C. (2013). When does retargeting work? Information specificity in online advertising. *Journal of Marketing Research, 50*(5), 561–576. https://doi.org/10.1509/jmr.11.0503

Lewis, R. A., & Rao, J. M. (2015). The unfavorable economics of measuring the returns to advertising. *The Quarterly Journal of Economics, 130*(4), 1941–1973. https://doi.org/10.1093/qje/qjv023

Rajamma, R. K., Paswan, A. K., & Hossain, M. M. (2009). Why do shoppers abandon shopping cart? Perceived waiting time, risk, and transaction inconvenience. *Journal of Product & Brand Management, 18*(3), 188–197. https://doi.org/10.1108/10610420910957816

Ritz, C., & Streibig, J. C. (2005). Bioassay analysis using R. *Journal of Statistical Software, 12*(5). https://doi.org/10.18637/jss.v012.i05

Sethuraman, R., Tellis, G. J., & Briesch, R. A. (2011). How well does advertising work? Generalizations from meta-analysis of brand advertising elasticities. *Journal of Marketing Research, 48*(3), 457–471. https://doi.org/10.1509/jmkr.48.3.457

Spiegel Research Center. (2017). *How online reviews influence sales: Evidence of the power of online reviews to shape customer behavior*. Medill, Northwestern University. https://spiegel.medill.northwestern.edu/how-online-reviews-influence-sales/

Vakratsas, D., Feinberg, F. M., Bass, F. M., & Kalyanaram, G. (2004). The shape of advertising response functions revisited: A model of dynamic probabilistic thresholds. *Marketing Science, 23*(1), 109–119. https://doi.org/10.1287/mksc.1030.0035

World Wide Web Consortium. (2024, December 12). *Web Content Accessibility Guidelines (WCAG) 2.2* (A. Campbell, C. Adams, R. Bradley Montgomery, M. Cooper, & A. Kirkpatrick, Eds.). W3C Recommendation. https://www.w3.org/TR/2024/REC-WCAG22-20241212/

You, Y., Vadakkepatt, G. G., & Joshi, A. M. (2015). A meta-analysis of electronic word-of-mouth elasticity. *Journal of Marketing, 79*(2), 19–39. https://doi.org/10.1509/jm.14.0169
