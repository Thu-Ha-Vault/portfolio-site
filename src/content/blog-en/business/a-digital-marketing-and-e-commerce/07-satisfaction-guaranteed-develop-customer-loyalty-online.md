---
title: >-
  Loyalty Programs, NPS, and CLV: How to Measure Online Customer Loyalty
  Correctly
type: article
tags:
  - article
  - business
  - customer-loyalty
  - customer-lifetime-value
  - marketing-metrics
section: Business
folder: Business / A - Digital Marketing and E-commerce
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Kinh doanh/BV - 07 - Satisfaction
  Guaranteed - Develop Customer Loyalty Online (EN).md
url: /en/blog/satisfaction-guaranteed-develop-customer-loyalty-online/
topic: business
updated: '2026-12-02'
date: '2026-12-02'
status: draft
order: 7
lang: en
translationUrl: /blog/satisfaction-guaranteed-develop-customer-loyalty-online/
translationTitle: 'Loyalty program, NPS và CLV: đo lòng trung thành của khách online sao cho đúng'
description: >-
  Do loyalty programs and NPS really measure loyalty? A research review,
  profit-based discounted CLV, and BG/NBD code in Python.
isIndex: false
---
Customer lifetime value (CLV) is the present value of the **profit** you expect from a customer, not the total amount that customer has spent. Measured in revenue, a customer who buys three times for a total of $190, against a customer acquisition cost (CAC) of $75, looks profitable. At a 40% gross margin and a 10% annual discount rate, the same customer leaves the store about $6 in the red. This review puts the three most common tools for building and measuring e-commerce loyalty (loyalty programs, Net Promoter Score or NPS, and CLV) next to the research that has tested them. It is written for small online store owners and for marketers who run CRM and retention. You get formulas, a sensitivity table, Python BG/NBD code that runs on the CDNOW dataset, and a checklist to put it to work.

<div class="callout callout-note">
<p class="callout-title">Key takeaways</p>

- Loyalty programs work, mostly on purchase behavior (Belli et al., 2022), and most clearly for light and moderate buyers (Liu, 2007). Once you account for loyal customers choosing to join on their own, the effect is about seven times smaller than a naive comparison suggests (Leenheer et al., 2007).
- Retention is a major lever on firm value (Gupta et al., 2004), but long-time customers are not necessarily more profitable (Reinartz & Kumar, 2000).
- NPS does not predict growth or retention better than satisfaction measures (Keiningham, Cooil, Andreassen, et al., 2007; Morgan & Rego, 2006; de Haan et al., 2015).
- CLV has to be built from margin, the probability the customer is still active, and discounting. Comparing revenue-based "CLV" with CAC compares two different kinds of quantity.

</div>

## 1. Online customer loyalty: tools and metrics

Customer loyalty is the last stage of the marketing funnel. After the first purchase, a business wants the customer to buy again and to recommend it to others. Ways of building loyalty fall into three broad approaches: build trust, create a sense of community and belonging, and stay connected after delivery.

The most direct tool is a loyalty program (rewards program), which comes in four models: **points**, **spend-based** (for example, spend $100 and get a $10 voucher), **tier-based** (bronze, silver, gold), and **subscription**. Alongside these sit dynamic remarketing, post-purchase communication (thank-you emails, review requests, surveys, reorder reminders), and multichannel customer service.

The metrics fall into two groups. Feedback metrics include CSAT (customer satisfaction score), NPS, and usability surveys. Behavioral and financial metrics include CLV, CAC, cost per acquisition (CPA), and customer retention rate (CRR). This article asks two questions. Do these tools actually **create** or **predict** customer value? And if they do, under what conditions?

## 2. How loyalty programs work, and for whom

Most of the studies below use data from a single business: a coffee shop, a convenience store chain, an online grocer, Dutch supermarket chains. They reveal behavioral mechanisms. They don't hand you numbers that transfer directly to a small online store.

### 2.1. Points and the goal-gradient effect

Points programs rest on the goal-gradient hypothesis: effort increases as the goal gets closer. Kivetz, Urminsky, and Zheng (2006) tested this on a real coffee shop rewards program and found that customers **bought more frequently the closer they got to the reward**. A 12-stamp card that came with 2 stamps already filled in was completed faster than a blank 10-stamp card, even though both required exactly 10 purchases (illusionary goal progress). Customers who accelerated more also stayed with the program longer.

For a program like "1 point per $1, redeem 100 points for a gift," the design implications are to give starter points at sign-up, show a progress bar ("18 more points to go"), and set the reward within reach of a few purchases. A customer who spends $30 a quarter will see a 2,000-point reward as so far away that it stops motivating anything, and the goal-gradient effect never kicks in.

### 2.2. Tiered programs and perceived status

Drèze and Nunes (2009) showed that adding more people to the top tier **dilutes** the sense of status for those already in it, while adding a tier below **raises** it. The gold and silver labels on their own already signal a selective hierarchy.

Apply that to a structure of bronze under $50, silver at $50–100, and gold above $100. If the average order value is $40, a customer reaches gold after three orders. After a year, most of your regulars are gold. The top tier loses its status meaning, while the store still pays for perks for a large number of people. Set the top-tier threshold from your customers' actual spending distribution, and consider adding an easy-to-reach lower tier.

### 2.3. Whose behavior actually changes

Liu (2007) followed longitudinal data from the rewards program of a franchised convenience store chain. Customers who bought heavily from the start received the most rewards but **did not change their behavior**. Light and moderate buyers gradually increased their purchases and became more loyal; for light buyers, the program even extended the relationship into other parts of the company's business.

Lewis (2004) used a dynamic choice model (dynamic programming, discrete choice) on data from an online retailer selling groceries and drugstore products, and estimated that the loyalty program increased annual purchasing for a substantial share of customers. The model was also used to run simulations comparing the program with e-mail coupons, order fill rates, and shipping fees.

The financial implication: rewards paid to customers who already buy a lot are mostly **cost with no added revenue**. A program earns its keep when it moves light buyers up to moderate.

### 2.4. Why measuring loyalty program impact goes wrong so easily

The most common approach is to compare members' spending with non-members'. But the customers who sign up are the ones who were already loyal, so the gap between the two groups mixes the program's effect with what those customers were like to begin with. This is self-selection bias, a causal inference problem covered in [Causal Inference](/en/blog/causal-inference/).

Leenheer, van Heerde, Bijmolt, and Smidts (2007) measured how big this bias is, using a panel of a representative sample of Dutch households that recorded membership in seven supermarket loyalty programs and spending at each chain. Treating membership as endogenous and using instrumental variables, they found that membership has a **positive, small but statistically significant** effect on share-of-wallet, and that this effect is **about seven times smaller** than in a model that ignores self-selection.

At the aggregate level, the meta-analysis by Belli et al. (2022), covering 429 effect sizes from studies published between 1990 and 2020, gives strong evidence that loyalty programs increase loyalty, most clearly **behavioral** loyalty; shifting **attitudinal** loyalty is harder. Effectiveness varies with program structure, the type of reward and how it is delivered, and industry.

The two findings don't contradict each other. Programs work, but the effect is smaller than claims like "members spend twice as much as everyone else." The most direct way to measure it is to keep a randomized holdout group, the same logic applied to advertising in the [article on marketing measurement](/en/blog/assess-for-success-marketing-analytics-and-measurement/):

```mermaid
flowchart TB
    A["List of eligible customers"] --> B["Random split"]
    B --> C["Group invited to the program"]
    B --> D["Holdout group: not invited"]
    C --> E["Compare gross profit per customer<br/>after 6–12 months"]
    D --> E
    E --> F["Incremental impact<br/>minus reward costs"]
```

Compare the groups as **assigned**, not as **enrolled**. Customers who were invited but didn't join still count in the invited group, which is what keeps the comparison random.

### 2.5. Subscriptions and dynamic remarketing

For subscriptions, the usual practical advice is to let customers choose their delivery frequency, make canceling easy, and never auto-enroll customers in a paid plan. This review did not find empirical research on subscriptions in e-commerce, so treat these as sensible principles to test for yourself.

Dynamic remarketing was analyzed in the [article on selling through an online store](/en/blog/make-the-sale-build-launch-and-manage-e-commerce-stores/). One result bears repeating: in Lambrecht and Tucker's (2013) field experiment, retargeted ads showing the exact product a customer had viewed were, on average, **less effective** than generic ads, unless the customer's preferences were already specific.

**Table 1.** Four reward models, their mechanisms, and design notes

| Model | Mechanism | Evidence | Design note |
| --- | --- | --- | --- |
| Points | Goal gradient, illusionary progress | Kivetz et al. (2006) | Starter points, progress bar |
| Spend-based | Short-term goal, close to a promotion | Lewis (2004) | Measure with a holdout |
| Tier-based | Perceived status | Drèze & Nunes (2009) | Top tier must be scarce |
| Subscription | Convenience | Not covered here | Easy to cancel, customer-chosen frequency |
| All models | Effects differ by customer group | Liu (2007); Leenheer et al. (2007) | Target light and moderate buyers |

## 3. Is keeping customers always cheaper and more profitable?

"Keeping an existing customer is cheaper than finding a new one" appears in almost every introductory CRM text, usually alongside figures whose original source has not been traced (see Table 5 in section 7). The question behind it, though, can be tested: how much does retention contribute to firm value, and is every retained customer profitable?

### 3.1. Retention is a big value lever

Gupta, Lehmann, and Stuart (2004) defined customer value as the sum of discounted future profits and used it to value firms. Using public data from 5 companies, they found that a 1% improvement in retention raised firm value by about **5%**, a 1% improvement in margin raised it by about **1%**, and a 1% improvement in acquisition cost raised it by only about **0.1%**.

### 3.2. But long-time customers aren't necessarily profitable

Reinartz and Kumar (2000) used three years of daily-level data from a large catalog retailer. That is a noncontractual setting very close to e-commerce: customers can stop buying at any moment without the business knowing. The results challenged four familiar propositions: that relationship length is strongly tied to profit; that profit from a customer grows over time; that long-time customers cost less to serve; and that long-time customers will pay higher prices. So long-time customers are **not necessarily** profitable customers.

The two findings complement each other. On average, retention matters for firm value. But some retained customers still lose you money, and some retention spending never pays back.

### 3.3. Whom to keep: churn risk is not the same as responsiveness

The intuitive approach is to send offers to the customers with the highest churn risk. Ascarza (2018) tested this with two field experiments combined with machine learning and found that the highest-risk customers are **not necessarily** the best targets. Some high-risk customers won't change their minds whatever you offer, while some moderate-risk customers respond strongly. Target by **sensitivity to the intervention** (uplift), meaning the difference in the probability of staying with and without the offer, estimated from experimental data.

### 3.4. What this means for a small store

Retention is worth investing in, but measure it by **profit per customer**, not by the number of customers who come back. The observation that "returning customers convert better and have bigger baskets than new ones" is a correlation. It doesn't prove that email or remarketing produced the difference. Every retention program should keep a small holdout group.

## 4. Is NPS enough to measure loyalty?

### 4.1. What NPS is and how to calculate it

Net Promoter Score was introduced by Frederick Reichheld in "The one number you need to grow" in the December 2003 issue of *Harvard Business Review* (Reichheld, 2003), an article written for managers rather than peer-reviewed research. According to Bain & Company (n.d.), customers are asked how likely they are to recommend the company or product to a friend or colleague on a **0–10** scale. Those who answer 9–10 are promoters, 7–8 are passives, and 0–6 are detractors:

$$\text{NPS} = \%\,\text{promoters} - \%\,\text{detractors}$$

Three things are easy to get wrong:

- NPS is a **score** from −100 to +100, not a percentage. With 60% promoters and 15% detractors, NPS is **+45**.
- The scale starts at **0**. Dropping the 0 changes the share of detractors, and the result is no longer comparable with other NPS figures.
- The question measures **intent to recommend**. It doesn't directly ask about loyalty or satisfaction. How closely that intent tracks loyalty is an empirical question (section 4.3).

Net Promoter® and NPS® are registered trademarks of Bain & Company, NICE Systems, and Fred Reichheld (Bain & Company, n.d.). Calculating NPS with pandas:

```python
import pandas as pd

scores = pd.Series([10, 9, 9, 10, 8, 7, 9, 6, 10, 3, 9, 8, 10, 9, 5, 9, 10, 7, 9, 10])
promoters = (scores >= 9).mean()
detractors = (scores <= 6).mean()
nps = round((promoters - detractors) * 100)
print(f"n = {len(scores)}, promoter = {promoters:.0%}, detractor = {detractors:.0%}, NPS = {nps:+d}")
# n = 20, promoter = 65%, detractor = 15%, NPS = +50
print(scores.value_counts().sort_index().to_dict())   # always report the distribution too
# {3: 1, 5: 1, 6: 1, 7: 2, 8: 2, 9: 7, 10: 6}
```

### 4.2. One number hides the distribution

Collapsing 11 score levels into three groups throws information away. Figure 1 builds two hypothetical distributions with the same NPS of +45. Store A has 60% promoters, 25% passives, and 15% detractors. Store B has 45% promoters, 55% passives, and no detractors.

![Two constructed 0–10 score distributions with the same NPS of +45](/vault-assets/bv-07-satisfaction-guaranteed-develop-custo-1-en-084b5298.webp)
*Figure 1. Two constructed 0–10 score distributions with the same NPS of +45. Red: detractors (0–6); gray: passives (7–8); green: promoters (9–10).*

Store A needs to find out why 15% of its customers are unhappy. Store B needs to find out why more than half its customers think it's merely "fine." The +45 doesn't tell you which situation you're in.

Small samples make this worse. Treat each answer as a variable that takes the value +1 (promoter), 0 (passive), or −1 (detractor); NPS divided by 100 is the mean of that variable. For Store A's distribution, the variance of a single answer is $0.75 - 0.45^2 = 0.5475$, so the standard deviation is about 0.74. With 50 responses, the standard error is about $0.74/\sqrt{50} \approx 0.105$, or roughly 10 NPS points, and the 95% confidence interval is roughly ±20 points. An NPS that "dropped from +45 to +30" between two months, with 50 responses each month, could be pure random noise. This is a normal approximation meant to show the order of magnitude; for very small samples, use the bootstrap.

### 4.3. Independent evidence

The original NPS claim is that intent to recommend predicts growth better than other questions. Table 2 summarizes four independent studies that tested that claim.

**Table 2.** Studies testing the predictive power of NPS

| Study | Data | Main conclusion |
| --- | --- | --- |
| Keiningham, Cooil, Andreassen, et al. (2007) | 21 companies, more than 15,500 interviews (Norwegian Customer Satisfaction Barometer), checked against ACSI | Could not replicate the claim that NPS is superior for predicting revenue growth |
| Keiningham, Cooil, Aksoy, et al. (2007) | Two-year panel, more than 8,000 U.S. customers, three industries | Intent to recommend alone is not enough to predict loyalty behavior; multi-indicator models do better |
| Morgan & Rego (2006) | ACSI merged with COMPUSTAT and CRSP, 1994–2000 | Average satisfaction best predicts business performance, Top 2 Box also does well; net promoters have almost no predictive value |
| de Haan, Verhoef, & Wiesel (2015) | Customers of 93 companies, 18 industries; multilevel probit controlling for self-selection | Top-2-box satisfaction best predicts retention; the best metric varies by industry; combining metrics works better |

The results are fairly consistent. No independent study found NPS to be as superior as originally claimed. Satisfaction questions, especially those focused on the very satisfied (top-2-box), predict at least as well. de Haan et al. (2015) add a useful detail: no single metric is best in every industry, and combining several metrics predicts better than any one alone.

### 4.4. Recommendations for using NPS and surveys

NPS is still useful for tracking over time. The trouble starts when it becomes the **only** metric. A compact measurement set for a small store includes NPS together with its **0–10 distribution and sample size**; CSAT after every order, tracking the top-2-box share; the actual repurchase rate over 90 days or 12 months; and one open question ("What made you give that score?"). When writing a survey, avoid leading questions such as "How much do you love our fast delivery service?" and avoid overlapping ranges such as "18–25" and "25–35."

## 5. CLV done right: profit, the probability of still being a customer, and discounting

### 5.1. Two common readings of CLV that fall short

In practice, CLV is often used to mean the total a customer **has spent**, or the **average revenue** per customer in a period. Both are workable descriptive metrics, but neither is CLV in the research sense. Gupta et al. (2004) and the review by Gupta et al. (2006) define CLV as the present value of the expected **future profits** from a customer, accounting for the chance that the customer leaves. That's three differences: revenue → margin (a $60 order at a 40% margin contributes only $24); past → future; certain → probabilistic and discounted.

### 5.2. The basic formula

Written as a formula, with $m_t$ as the expected margin in period $t$, $r_t$ as the probability the customer is still a customer in period $t$, $i$ as the discount rate per period, and $AC$ as the acquisition cost:

$$\text{CLV} = \sum_{t=0}^{T} \frac{m_t \, r_t}{(1+i)^t} - AC$$

When $m$ and the retention rate $r$ are constant ($r_t = r^t$) and the horizon is infinite, the part from period 1 onward is a geometric series: $\sum_{t=1}^{\infty} m\,(r/(1+i))^t = m\,r/(1+i-r)$. With $m$ = $20/year and $i$ = 10%, $r$ = 60% gives $24 and $r$ = 70% gives $35, an increase of almost 46% from 10 points of retention alone.

The familiar formula "average order value × purchase frequency × customer lifespan" is a special case of the one above. It quietly assumes a 100% margin, no discounting, and a customer who is certain to stay. Few stores meet all three assumptions at once.

### 5.3. A worked example: a $190 customer with a $75 CAC

Take a common illustrative example. A store spends $75 to acquire a customer, who buys three times for $60, $60, and $70, a total of $190, which looks like a $115 profit. Add three illustrative assumptions, to be replaced with your own store's numbers: a 40% gross margin; purchases one year apart (years 0, 1, and 2); and a 10% annual discount rate.

- Margin per purchase: $24, $24, $28; $76 in total without discounting.
- Present value: $24 + 24/1.1 + 28/1.1^2 \approx 24 + 21.82 + 23.14 = 68.96$ USD.
- Minus CAC: $68.96 - 75 \approx -6.04$ USD.

The "$115 profit" customer actually leaves the store about $6 in the red (Figure 2).

![From 190 in revenue to profit after CAC: subtracting cost of goods (40% margin), discounting at 10% per year, and subtracting the 75 CAC](/vault-assets/bv-07-satisfaction-guaranteed-develop-custo-2-en-6fd9ad0a.webp)
*Figure 2. From $190 in revenue to profit after CAC: subtracting cost of goods (40% margin), discounting at 10% per year, and subtracting the $75 CAC. Illustrative numbers.*

```python
import pandas as pd

purchases = [60, 60, 70]          # revenue in years t = 0, 1, 2
cac = 75

def clv_after_cac(margin, rate):
    pv = sum(p * margin / (1 + rate) ** t for t, p in enumerate(purchases))
    return round(pv - cac, 2)

print(clv_after_cac(0.40, 0.10))  # -6.04

table = pd.DataFrame(
    {f"{r:.0%}": [clv_after_cac(m, r) for m in [0.30, 0.40, 0.50, 0.60]]
     for r in [0.00, 0.05, 0.10, 0.15]},
    index=["30%", "40%", "50%", "60%"])
print(table)
```

**Table 3.** Profit after CAC (USD) by gross margin (rows) and annual discount rate (columns)

| Gross margin | 0% | 5% | 10% | 15% |
| --- | --- | --- | --- | --- |
| 30% | −18.00 | −20.81 | −23.28 | −25.47 |
| 40% | 1.00 | −2.75 | −6.04 | −8.96 |
| 50% | 20.00 | 15.32 | 11.20 | 7.55 |
| 60% | 39.00 | 33.38 | 28.44 | 24.06 |

The break-even line sits around a 40–45% margin. Without discounting, you need a margin of about 39.5% ($75 / $190$) to break even; at a 10% discount rate, about 43.5%. Even this table is optimistic, because it assumes the customer is **certain** to make all three purchases. If the chance of coming back is only 50%, the expected value is much lower. The problem isn't that "a $75 CAC is high." CAC is a cost, so what you compare it with has to be profit. The LTV:CAC ratio only means something when LTV is discounted gross profit, as defined in the [article on marketing measurement](/en/blog/assess-for-success-marketing-analytics-and-measurement/).

### 5.4. Noncontractual e-commerce: when has a customer "left"?

The formula in 5.2 needs $r_t$. With a subscription, a customer who cancels has left. In e-commerce, a customer who hasn't bought in 4 months might have moved to another store, or might simply not need anything yet. The moment a customer "leaves" is never observed.

Schmittlein, Morrison, and Colombo (1987) solved this with the Pareto/NBD model: while active, each customer buys at their own rate, and they can stop at some unobserved point. Fader, Hardie, and Lee (2005a) proposed BG/NBD, a variant that is much easier to estimate (it can even be done in Excel) and gives results very close to Pareto/NBD in many settings. The input is just three numbers per customer: **frequency** (the number of repeat purchases, not counting the first), **recency** (the time of the last repeat purchase, measured from the first purchase), and **T** (the time from the first purchase to the end of the observation period). The output is the expected number of transactions and the probability that the customer is still active, P(alive).

Fader, Hardie, and Lee (2005b) linked RFM (recency, frequency, monetary value) to CLV through iso-value curves, using Pareto/NBD for the transaction stream and a gamma-gamma model for the value of each transaction, and validated the approach on a holdout period, using a cohort of new customers at CDNOW, an online music retailer. RFM segmentation is covered in more depth in [Data Mining](/en/blog/data-mining/).

<div class="callout callout-note">
<p class="callout-title">The link to survival analysis</p>

This problem is close to survival analysis. Customers who haven't left by the end of the observation period are right-censored data, the probability of still being "alive" over time is the survival function, and the risk of leaving at each point in time is the hazard. When the time of leaving is observed, as with a subscription cancellation, Kaplan–Meier and the Cox model can be used directly. In noncontractual e-commerce, the "leaving" event is never observed, so you need a latent-variable model such as BG/NBD. When you have clear churn labels and many explanatory variables, logistic regression is the simple option; see [Statistic and Regression](/en/blog/statistic-and-regression/).

</div>

### 5.5. Python example: BG/NBD and gamma-gamma on CDNOW data

The `lifetimes` library (Davidson-Pilon, n.d.; version 0.11.3, MIT license) ships with a summary CDNOW dataset of 2,357 customers, with time measured in weeks. The data module in version 0.11.3 uses `pkg_resources`, which is no longer included in setuptools 84.2.1, so on Python 3.12 you need to install an older setuptools alongside it: `pip install lifetimes==0.11.3 "setuptools<81"` (tested with setuptools 80.10.2). A Bayesian alternative is `pymc-marketing` (PyMC Labs, n.d.; version 1.4.0, Apache 2.0 license). The pandas basics are covered in [Data Science: Python](/en/blog/introduction-to-data-analysis-using-python/).

```python
from lifetimes import BetaGeoFitter, GammaGammaFitter
from lifetimes.datasets import load_cdnow_summary_data_with_monetary_value

# 1) One row per customer: frequency, recency, T (weeks), monetary_value (USD per repeat transaction)
summary = load_cdnow_summary_data_with_monetary_value()

# 2) BG/NBD: expected number of transactions and probability of still being active
bgf = BetaGeoFitter(penalizer_coef=0.0).fit(summary["frequency"], summary["recency"], summary["T"])
print(bgf.params_.round(3))       # r 0.243, alpha 4.414, a 0.793, b 2.426
summary["p_alive"] = bgf.conditional_probability_alive(
    summary["frequency"], summary["recency"], summary["T"])

# 3) Gamma-gamma only uses customers with at least one repeat purchase
rep = summary[summary["frequency"] > 0]
ggf = GammaGammaFitter(penalizer_coef=0.0).fit(rep["frequency"], rep["monetary_value"])

# 4) 12-month CLV as discounted revenue (1%/month); freq="W" because the data is in weeks
clv_rev = ggf.customer_lifetime_value(
    bgf, rep["frequency"], rep["recency"], rep["T"], rep["monetary_value"],
    time=12, discount_rate=0.01, freq="W")

# 5) Multiply by an assumed margin before comparing with CAC
clv_margin = clv_rev * 0.40
print(clv_margin.describe().round(2))   # 946 customers; median 11.57, mean 24.50
```

The code was run on Python 3.12 with `lifetimes` 0.11.3, setuptools 80.10.2, and pandas 3.1.2. Three things are easy to get wrong. The `freq` parameter has to match the time unit of the data (weekly data left at the default daily setting produces completely wrong CLV). `discount_rate` is a **monthly** rate, and 0.01 per month works out to about 12.7% per year. And the output of `customer_lifetime_value` is discounted **revenue**, which you must multiply by margin before comparing it with CAC.

![Probability that a customer is still active under BG/NBD on CDNOW data, T = 38.9 weeks](/vault-assets/bv-07-satisfaction-guaranteed-develop-custo-3-en-e5e55898.webp)
*Figure 3. Probability that a customer is still active under BG/NBD on CDNOW data, T = 38.9 weeks. The bottom row is customers with no repeat purchases.*

Figure 3 shows how the model "thinks." A customer with 10 repeat purchases, the last one in week 37, has a P(alive) of about 0.90. A customer who also bought 10 times but last bought in week 10, then went quiet for nearly 29 weeks, has a P(alive) close to 0: with such a frequent buying rhythm, a long silence is a strong sign the customer has left. A customer with a single repeat purchase in week 5 has a P(alive) of about 0.32. The same silence means different things depending on the earlier buying rhythm, and a rigid rule like "no purchase in 6 months means the customer is lost" misses this. The figure also shows one limitation of BG/NBD: customers with no repeat purchases always have P(alive) = 1, because the model only lets a customer become inactive right after a repeat purchase.

![Distribution of 12-month CLV (gross profit, assumed 40% margin, 1% monthly discount rate) for the 946 CDNOW customers with repeat purchases](/vault-assets/bv-07-satisfaction-guaranteed-develop-custo-4-en-5a13ccd1.webp)
*Figure 4. Distribution of 12-month CLV (gross profit, assumed 40% margin, 1% monthly discount rate) for the 946 CDNOW customers with repeat purchases. Dashed line: assumed CAC of $20.*

The CLV distribution is heavily right-skewed: the median is about $11.57 and the mean $24.50, roughly 2.1 times higher. The top 10% of customers by CLV account for about 46.8% of the group's total predicted CLV. With an assumed CAC of $20, about 32.7% of repeat customers have a 12-month CLV above CAC. This is late-1990s music retail data with an assumed margin, not a benchmark for your store. What carries over is the shape of the distribution: setting an acquisition budget from average CLV will overstate what a typical customer is worth.

Before you use the forecasts to make decisions, test them on your own store's data. Split the transaction history into a calibration period and a holdout period, fit the model on the first, and compare predicted transactions with actual ones in the second, as Fader et al. (2005b) did with CDNOW. The `calibration_and_holdout_data` function in `lifetimes.utils` builds this table from a transaction table with customer IDs and purchase dates.

## 6. E-commerce metric formulas at a glance

Table 4 lists the formulas, recalculated examples (illustrative numbers), and common mistakes for the metrics that usually appear alongside loyalty reports.

**Table 4.** Metric formulas and common mistakes

| Metric | Formula | Example | Common mistake |
| --- | --- | --- | --- |
| CRR | (E − N) / S × 100; S: customers at start, N: new customers, E: customers at end | S = 5,000, N = 500, 300 leave → E = 5,200; CRR = 94%; churn = 6% | Reading CRR as satisfaction |
| CPA | Cost / number of conversions | $10,000 / 400 email sign-ups = $25 | Not stating which action counts as a conversion |
| CAC | Total sales and marketing cost / number of new paying customers | ($10,000 + $2,000) / 100 = $120 | Counting only ad spend |
| Product conversion rate | Buyers / page viewers × 100 | 40 buyers of 50 units / 1,000 viewers = 4% | Using units sold as the numerator |
| Return rate | Units returned / units sold × 100 | 5 / 50 = 10% | Treating returns as always bad |
| ROAS | Revenue from ads / ad spend | 50 × $100 selling price / $1,250 = 4 (4:1) | Multiplying by cost of goods; writing "$4" |
| QoQ | (This Q − last Q) / last Q × 100 | 87 / 101 = 86.14% → down 13.86% | Confusing the ratio with the change |
| NPS | % promoters − % detractors | 60% − 15% = +45 | Writing "45%" |
| Net profit margin | Net profit / revenue × 100 | $1,500 / $5,000 = 30% | Confusing it with gross margin |
| AOV | Total order value / number of orders | $12,000 / 300 = $40 | Using AOV in place of CLV |

Three rows need more explanation. For **CRR**, e-commerce has no "cancel" event, so the store has to define an active customer itself (for example, at least one order in 12 months) and keep that definition fixed across periods; retention measures behavior, not satisfaction. For **return rate**, Petersen and Kumar (2009) showed that returns aren't necessarily bad for the customer relationship, so read return rate together with revenue and profit per customer. For **ROAS**, revenue is units times **selling price**, and ROAS is a unitless ratio; the [article on selling through an online store](/en/blog/make-the-sale-build-launch-and-manage-e-commerce-stores/) discusses why a high average ROAS can still come with a loss.

## 7. Commonly quoted loyalty statistics: which ones have a source

Articles about customer service and loyalty often open with an eye-catching number. Table 5 records the source status of the most common ones at the time of writing.

**Table 5.** Source status of commonly quoted statistics

| Statistic | Traceable source | Assessment |
| --- | --- | --- |
| 61% of consumers consider customer service "very important" in choosing and staying loyal to a brand | Microsoft report (2016) | Software vendor report; the report page does not state the sample size |
| 77% of consumers buy from brands that share their values | Havas *Meaningful Brands 2019*, via an industry news item (MediaNews4U, 2019): 1,800 brands, 31 countries, 350,000 respondents | Secondary source; the figure appears in a statement by a Havas representative |
| Customer service has overtaken price and product as the key differentiator | Not traced | Not used as fact |
| More than 50% of online shoppers have regretted a purchase | No matching source found | Not used as fact |
| Keeping customers is 5 times cheaper; +5% retention → +25–95% profit | Usually attributed to Reichheld and Bain; not checked against the original | Not used as fact; see section 3 |

Another common kind of evidence is the case study along the lines of "we sent an apology email with a discount code after a delivery problem, and most customers came back." Without a control group, you can't tell how many customers would have come back anyway. If 45% of customers normally return within 3 months, then 50% of email recipients returning only shows the email added about 5 percentage points, before subtracting the cost of the discount codes.

## 8. Loyalty checklist for a small store

1. **Define an active customer**, and calculate CRR and the 90-day repurchase rate with that same definition every month.
2. **Calculate CLV as discounted gross profit** (Gupta et al., 2006), and compare LTV:CAC with the same definition in every report; if you don't yet have enough data for BG/NBD, start with a sensitivity table like Table 3.
3. **Points programs**: starter points, a progress bar, a reward reachable within a few purchases (Kivetz et al., 2006).
4. **Tiered programs**: keep the top tier scarce, with thresholds set from the actual spending distribution (Drèze & Nunes, 2009).
5. **Design rewards to move light and moderate buyers**, not just to reward customers who already buy a lot (Liu, 2007).
6. **Measure impact with a randomized holdout**, not by comparing members with non-members (Leenheer et al., 2007).
7. **Target retention offers by responsiveness to the intervention**, starting with a small test that has a control group (Ascarza, 2018).
8. **Report NPS with its 0–10 distribution, sample size, CSAT, and repurchase rate**, and read the open-ended answers every month (Morgan & Rego, 2006; de Haan et al., 2015).

Thank-you emails, review requests, and reorder reminders are covered in the [article on email marketing](/en/blog/think-outside-the-inbox-email-marketing/), including how to keep a holdout for email. AI tools can group hundreds of open-ended answers into themes. Before drawing conclusions, a person still needs to read a sample of the original answers.

## 9. Frequently asked questions

**What counts as a good NPS?** There is no research-based universal threshold. NPS varies across industries, and with 50 responses the margin of error is about ±20 points (section 4.2). Comparing your store's NPS with itself over time, using the same question and survey channel, is more useful than comparing it with an "industry benchmark."

**Is NPS a percentage?** No. NPS is the difference between two proportions, a score from −100 to +100: write +45, not 45%.

**How is CLV different from AOV?** AOV is the average value of one order. CLV is the present value of the profit from every order a customer will place, accounting for the chance that the customer leaves. Two stores with the same $40 AOV can have very different CLVs.

**Should a small store run a loyalty program?** It can, if the program reaches light and moderate buyers, reward costs are already built into the margin, and there is a holdout to measure it. A program that only rewards customers who would buy anyway cuts into profit.

## 10. Conclusion

The popular loyalty tools do create or predict customer value, but less of it, and with more conditions attached, than they are usually presented. Loyalty programs **can** create value, mainly through the purchasing behavior of light and moderate buyers, with a true effect much smaller than a member-versus-non-member comparison suggests. NPS is a useful tracking metric but not enough as the only one. CLV only predicts value when it is built from profit, the probability that the customer is still active, and discounting; for noncontractual e-commerce, BG/NBD and gamma-gamma are a starting point you can run in a few lines of Python.

Something you can do this month: pull 12 months of orders, recalculate CLV for a few customer groups as discounted gross profit, the way Table 3 does, and set it next to CAC. If you run a loyalty program, split off a randomized holdout group before the next round of invitations.

Across the series on evidence-based digital marketing and e-commerce, which runs from the marketing funnel in the [first article](/en/blog/foundations-of-digital-marketing-and-e-commerce/) to customer value, the common thread stays the same: separate **correlation** from **incremental impact**, and measure in profit rather than revenue.

## References

Ascarza, E. (2018). Retention futility: Targeting high-risk customers might be ineffective. *Journal of Marketing Research, 55*(1), 80–98. https://doi.org/10.1509/jmr.16.0163

Bain & Company. (n.d.). *Measuring your Net Promoter Score*. Net Promoter System. Retrieved November 11, 2026, from https://www.netpromotersystem.com/about/measuring-your-net-promoter-score/

Belli, A., O'Rourke, A.-M., Carrillat, F. A., Pupovac, L., Melnyk, V., & Napolova, E. (2022). 40 years of loyalty programs: How effective are they? Generalizations from a meta-analysis. *Journal of the Academy of Marketing Science, 50*(1), 147–173. https://doi.org/10.1007/s11747-021-00804-z

Davidson-Pilon, C. (n.d.). *Lifetimes* (Version 0.11.3) [Python package]. PyPI. https://pypi.org/project/lifetimes/

de Haan, E., Verhoef, P. C., & Wiesel, T. (2015). The predictive ability of different customer feedback metrics for retention. *International Journal of Research in Marketing, 32*(2), 195–206. https://doi.org/10.1016/j.ijresmar.2015.02.004

Drèze, X., & Nunes, J. C. (2009). Feeling superior: The impact of loyalty program structure on consumers' perceptions of status. *Journal of Consumer Research, 35*(6), 890–905. https://doi.org/10.1086/593946

Fader, P. S., Hardie, B. G. S., & Lee, K. L. (2005a). "Counting your customers" the easy way: An alternative to the Pareto/NBD model. *Marketing Science, 24*(2), 275–284. https://doi.org/10.1287/mksc.1040.0098

Fader, P. S., Hardie, B. G. S., & Lee, K. L. (2005b). RFM and CLV: Using iso-value curves for customer base analysis. *Journal of Marketing Research, 42*(4), 415–430. https://doi.org/10.1509/jmkr.2005.42.4.415

Gupta, S., Hanssens, D., Hardie, B., Kahn, W., Kumar, V., Lin, N., Ravishanker, N., & Sriram, S. (2006). Modeling customer lifetime value. *Journal of Service Research, 9*(2), 139–155. https://doi.org/10.1177/1094670506293810

Gupta, S., Lehmann, D. R., & Stuart, J. A. (2004). Valuing customers. *Journal of Marketing Research, 41*(1), 7–18. https://doi.org/10.1509/jmkr.41.1.7.25084

Keiningham, T. L., Cooil, B., Aksoy, L., Andreassen, T. W., & Weiner, J. (2007). The value of different customer satisfaction and loyalty metrics in predicting customer retention, recommendation, and share-of-wallet. *Managing Service Quality: An International Journal, 17*(4), 361–384. https://doi.org/10.1108/09604520710760526

Keiningham, T. L., Cooil, B., Andreassen, T. W., & Aksoy, L. (2007). A longitudinal examination of Net Promoter and firm revenue growth. *Journal of Marketing, 71*(3), 39–51. https://doi.org/10.1509/jmkg.71.3.039

Kivetz, R., Urminsky, O., & Zheng, Y. (2006). The goal-gradient hypothesis resurrected: Purchase acceleration, illusionary goal progress, and customer retention. *Journal of Marketing Research, 43*(1), 39–58. https://doi.org/10.1509/jmkr.43.1.39

Lambrecht, A., & Tucker, C. (2013). When does retargeting work? Information specificity in online advertising. *Journal of Marketing Research, 50*(5), 561–576. https://doi.org/10.1509/jmr.11.0503

Leenheer, J., van Heerde, H. J., Bijmolt, T. H. A., & Smidts, A. (2007). Do loyalty programs really enhance behavioral loyalty? An empirical analysis accounting for self-selecting members. *International Journal of Research in Marketing, 24*(1), 31–47. https://doi.org/10.1016/j.ijresmar.2006.10.005

Lewis, M. (2004). The influence of loyalty programs and short-term promotions on customer retention. *Journal of Marketing Research, 41*(3), 281–292. https://doi.org/10.1509/jmkr.41.3.281.35986

Liu, Y. (2007). The long-term impact of loyalty programs on consumer purchase behavior and loyalty. *Journal of Marketing, 71*(4), 19–35. https://doi.org/10.1509/jmkg.71.4.019

MediaNews4U. (2019, February 21). *77% of consumers buy brands who share their values: Havas Meaningful Brands® 2019*. Retrieved November 11, 2026, from https://www.medianews4u.com/77-of-consumers-buy-brands-who-share-their-values-havas-meaningful-brands-2019/

Microsoft. (2016). *2016 State of Global Customer Service Report*. destinationCRM. Retrieved November 11, 2026, from https://www.destinationcrm.com/BestPractices/6636-2016-STATE-OF-GLOBAL-CUSTOMER-SERVICE-REPORT.htm

Morgan, N. A., & Rego, L. L. (2006). The value of different customer satisfaction and loyalty metrics in predicting business performance. *Marketing Science, 25*(5), 426–439. https://doi.org/10.1287/mksc.1050.0180

Petersen, J. A., & Kumar, V. (2009). Are product returns a necessary evil? Antecedents and consequences. *Journal of Marketing, 73*(3), 35–51. https://doi.org/10.1509/jmkg.73.3.035

PyMC Labs. (n.d.). *pymc-marketing* (Version 1.4.0) [Python package]. PyPI. https://pypi.org/project/pymc-marketing/

Reichheld, F. F. (2003). The one number you need to grow. *Harvard Business Review, 81*(12), 46–54, 124. https://hbr.org/2003/12/the-one-number-you-need-to-grow

Reinartz, W. J., & Kumar, V. (2000). On the profitability of long-life customers in a noncontractual setting: An empirical investigation and implications for marketing. *Journal of Marketing, 64*(4), 17–35. https://doi.org/10.1509/jmkg.64.4.17.18077

Schmittlein, D. C., Morrison, D. G., & Colombo, R. (1987). Counting your customers: Who are they and what will they do next? *Management Science, 33*(1), 1–24. https://doi.org/10.1287/mnsc.33.1.1
