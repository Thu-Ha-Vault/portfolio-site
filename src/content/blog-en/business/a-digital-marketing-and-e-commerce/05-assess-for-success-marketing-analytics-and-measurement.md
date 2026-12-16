---
title: 'Marketing Measurement: A/B Tests, Attribution, MMM, and the ROAS Trap'
type: article
tags:
  - article
  - business
  - marketing-analytics
  - ab-testing
  - attribution
section: Business
folder: Business / A - Digital Marketing and E-commerce
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Kinh doanh/BV - 05 - Assess for Success -
  Marketing Analytics and Measurement (EN).md
url: /en/blog/assess-for-success-marketing-analytics-and-measurement/
topic: business
updated: '2026-12-01'
date: '2026-12-01'
status: draft
order: 5
lang: en
translationUrl: /blog/assess-for-success-marketing-analytics-and-measurement/
translationTitle: 'Đo lường marketing: A/B test, attribution, MMM và cái bẫy ROAS'
description: >-
  Attributed vs. incremental sales: A/B test sample size and power, peeking,
  attribution models, MMM, and break-even ROAS, with runnable code.
isIndex: false
---
Marketing measurement covers three different jobs: reporting what happened, assigning credit to each channel (attribution), and estimating how much of your sales marketing actually caused. Only experiments with a control group, such as A/B tests, holdouts, and geo experiments, answer that last question directly. The attribution and ROAS figures in Google Ads and GA4 answer the second one. With a 3% conversion rate, detecting a 10% relative lift takes about 53,211 users per group, and checking results 20 times and stopping the moment something looks "significant" pushes the false positive rate from 5% to about 25%. Break-even ROAS is simply 1 divided by your gross margin. This article is for marketers, online store owners, and anyone learning data analysis, and it includes Python and SQL code that runs.

<div class="callout callout-note">
<p class="callout-title">Key takeaways</p>

- Attribution answers "which channel gets the credit," not "which channel caused the sale."
- An A/B test is trustworthy only if you fix the primary metric in advance, size the sample for power, check for sample ratio mismatch, and don't stop early.
- Studies that benchmark against large experiments find that observational methods often misestimate ad effects, frequently by overstating them.
- ROAS is a revenue ratio, not profit: at a 30% gross margin, you need a ROAS above 3.33 to make money.
- Google removed four rule-based attribution models in 2023, and Google Optimize shut down on September 30, 2023.

</div>

## 1. Three measurement questions: reporting, attribution, and causation

Three channels with ROAS of 3, 4, and 2 cannot add up to a blended ROAS of 5. Blended ROAS is total revenue divided by total spend, so it always falls between the lowest and highest channel values, here between 2 and 4 (section 6.2). That small calculation points to a bigger issue. In marketing reports, many numbers look alike but answer different questions.

The first question is **reporting**: what happened? Impressions, click-through rate (CTR), conversions, and revenue in GA4 or Google Ads belong here. They describe; they don't explain.

The second question is **attribution**: when a customer touches display, email, and search before buying, how much of the order does each channel get credit for? An attribution model is the rule or statistical model that splits that credit. The ROAS an ad platform reports is **attributed** ROAS: the revenue the attribution model assigns to a campaign, divided by the campaign's cost.

The third question is **causation**: what would sales have been without the campaign? The difference is **incremental** sales. In principle, only experiments with a randomized control group, or quasi-experimental designs with explicit assumptions, can answer this. Kohavi et al. (2009) call the controlled experiment the best scientific design for establishing a causal relationship between a change and user behavior. The full framework is in [the article on causal inference](/en/blog/causal-inference/).

These three questions give you a ladder of evidence for measurement methods:

```mermaid
flowchart TB
  A["Randomized experiments<br/>A/B tests, holdouts, geo experiments"] --> B["Quasi-experiments and MMM<br/>calibrated with experiments"]
  B --> C["Attribution on observational data<br/>rule-based, data-driven"]
  C --> D["Descriptive reporting<br/>impressions, CTR, conversions"]
```

The higher you go, the stronger the causal evidence and the higher the cost. The lower you go, the more available and granular the data, and the easier it becomes to mistake correlation for causation. Hanssens and Pauwels (2016) point to another difficulty: marketing's attitudinal, behavioral, and financial metrics don't correlate highly with one another, and response models are rarely combined with experiments. The rest of this article works down the ladder from the top, then comes back to the financial metrics.

## 2. A statistically sound A/B test

An A/B test randomly splits users into a control group and a treatment group, then compares a metric between them. Because assignment is random, any systematic difference between the groups can only come from the change being tested, plus random noise that statistics can quantify. The principle is simple. The hard part is the small details that can wreck the result.

### 2.1. Hypothesis and the overall evaluation criterion (OEC)

A good hypothesis states four things: the insight behind the idea, the specific change, the metric you'll measure, and the expected direction of the effect. For example: "Mobile email readers rarely scroll to the bottom; moving the product link to the top of the email will increase the click-to-open rate."

The step people skip is choosing **one** primary metric in advance, usually called the Overall Evaluation Criterion (OEC). An experiment that tracks twenty metrics will almost certainly show a few "significant" ones by chance. If you pick the metric after seeing the results, you're looking for a story to fit the data. Kohavi et al. (2012) put the OEC first among the issues behind puzzling experiment results at large companies. Alongside the OEC, track a few guardrail metrics, such as email unsubscribe rate or page load time, to make sure the change doesn't break something else.

### 2.2. Randomization, sample ratio mismatch, and A/A tests

The unit of randomization can be a user, a cookie, a session, or a search query. Randomizing by user or cookie keeps each person in the same variant. Randomizing by query builds up the sample faster, but one person may see both variants.

After the split, check for **sample ratio mismatch (SRM)**: does the actual ratio of users between groups match the planned ratio? A 50/50 design that ends up with 10,000 versus 9,700 sounds acceptable. Yet a chi-square goodness-of-fit test gives p ≈ 0.033. With tens of thousands of users, a 3% imbalance like that is unlikely to be chance. Fabijan et al. (2019) compare SRM to a fever: it's a symptom of many different data problems (bots filtered unevenly, redirects that lose users, logging bugs), and ignoring it before you know the cause can lead to the wrong decision.

```python
import math

def srm_p_value(n_a, n_b, share_a=0.5):
    """Chi-square goodness-of-fit, 1 degree of freedom: do the actual counts match the planned split?"""
    total = n_a + n_b
    e_a, e_b = total * share_a, total * (1 - share_a)
    chi2 = (n_a - e_a) ** 2 / e_a + (n_b - e_b) ** 2 / e_b
    return chi2, math.erfc(math.sqrt(chi2 / 2))   # p-value for chi-square with 1 degree of freedom

chi2, p = srm_p_value(10_000, 9_700)
print(f"chi2 = {chi2:.2f}, p = {p:.4f}")   # p < 0.05: stop and find the assignment bug before reading results
```

Another check is the **A/A test**: split users into two groups but show both the same version. A healthy system flags a "significant" difference in about 5% of A/A tests at the 0.05 threshold. Many more than that means something is wrong with the assignment, the logging, or the variance calculation (Kohavi et al., 2009).

### 2.3. Sample size from statistical power and MDE

"How many users does an A/B test need?" takes four inputs: the current conversion rate (baseline), the smallest change you want to detect (minimum detectable effect, MDE), the significance level α (usually 0.05), and **statistical power**, the probability that the experiment detects an effect when the effect really exists (usually 80%). Without enough power, an experiment can "find no difference" just because it's too small.

For a two-sided z-test comparing two proportions $p_1$ and $p_2$, the sample size per group is approximately:

$$n = \frac{\left(z_{1-\alpha/2}\sqrt{2\bar p(1-\bar p)} + z_{1-\beta}\sqrt{p_1(1-p_1)+p_2(1-p_2)}\right)^2}{(p_2-p_1)^2}, \quad \bar p = \frac{p_1+p_2}{2}$$

```python
from statistics import NormalDist
import math

def n_per_group(p1, p2, alpha=0.05, power=0.80):
    """Sample size per group for a two-sided z-test of two proportions."""
    z_a = NormalDist().inv_cdf(1 - alpha / 2)
    z_b = NormalDist().inv_cdf(power)
    p_bar = (p1 + p2) / 2
    num = z_a * math.sqrt(2 * p_bar * (1 - p_bar)) + z_b * math.sqrt(p1 * (1 - p1) + p2 * (1 - p2))
    return math.ceil(num ** 2 / (p2 - p1) ** 2)

for mde in (0.05, 0.10, 0.20):
    print(f"MDE {mde:.0%}: {n_per_group(0.03, 0.03 * (1 + mde)):,} users per group")

# For comparison: survey sample size to estimate ONE proportion within ±5%
z = NormalDist().inv_cdf(0.975)
print("Survey 95%/±5%:", math.ceil(z ** 2 * 0.25 / 0.05 ** 2))
```

With a 3% baseline, two-sided α = 0.05, and 80% power, you need 207,938 users per group to detect a 5% relative lift (3.0% to 3.15%), 53,211 for 10% (to 3.3%), and 13,914 for 20% (to 3.6%). Halve the lift you want to detect and the sample size grows about fourfold. Figure 1 plots power against sample size for three MDE levels.

![Statistical power by users per group, 3% baseline, two-sided α = 0.05](/vault-assets/bv-05-assess-for-success-marketing-analytic-1-en-c00e9fb2.webp)
*Figure 1. Statistical power by users per group, 3% baseline, two-sided α = 0.05. The dashed line marks 80% power. Computed with the normal approximation.*

Many online sample size calculators solve a different problem: estimating **one** proportion in a survey with a given margin of error, using $n = z^2 p(1-p)/E^2$. At 95% confidence, a ±5% margin, and p = 0.5, that formula gives 385 people; at 99%, 664. Those numbers are right for a survey, but for an A/B test on a 3% conversion rate they leave you more than a hundred times short. The "30 or more is enough" rule doesn't apply either: at a rate as low as 3%, thirty people often produce zero conversions (see [the article on data cleaning and the n ≥ 30 rule](/en/blog/process-data-from-dirty-to-clean/)).

With low traffic, you have two ways out. One is to accept that you can only detect large changes. The other is to reduce variance: CUPED uses each user's pre-experiment data as a covariate, so the same number of users yields a more sensitive experiment (Deng et al., 2013).

### 2.4. Reading results: confidence intervals, p-values, and statistical significance

Say the control group has 600 conversions out of 20,000 users (3.00%) and the treatment group has 690 out of 20,000 (3.45%). The difference is 0.45 percentage points, a 15% relative lift. The 95% confidence interval for the difference runs from about 0.10 to 0.80 percentage points, z ≈ 2.55, p ≈ 0.011.

A 95% confidence level does **not** mean "run it 100 times and get the same result 95 times," and it doesn't mean "there's a 95% chance the true value is in this interval." The correct reading is about the procedure: if you repeated the sampling and built the interval many times, about 95% of those intervals would contain the true value.

P-values are just as easy to misread. The American Statistical Association (ASA) statement says a p-value does not measure the probability that the hypothesis under study is true, and that a p-value or statistical significance does not measure the size or importance of a result (Wasserstein & Lazar, 2016). A 0.05-percentage-point lift can be "statistically significant" with a few million users and still not be worth shipping. Conversely, a large lift can miss the threshold because the experiment was too small. So read the confidence interval before the p-value, because the interval tells you both the direction and the plausible size of the effect.

In Google Ads experiments, the default confidence interval is **80%**, and you can choose other levels such as 95%; statistically significant results are marked with a blue asterisk (Google Ads Help, n.d.). At 80%, the interval in the example above narrows to 0.22 to 0.68 percentage points, and about two out of every ten experiments with no real effect will still show a "difference." If you want to decide at the 95% standard, change this setting before you look at the results.

### 2.5. Test duration, weekly cycles, and novelty effects

Duration should come from the required sample size divided by daily traffic, then rounded up to whole weeks. Shopping behavior differs between weekdays and weekends; stopping a test on a Wednesday after ten days gives Monday and Tuesday double weight. No fixed "at least four weeks" rule is right for every case.

Two effects distort results over time: the novelty effect (users click on something new just because it's new) and the primacy effect (returning users need time to get used to a new interface). Promotions, holidays, or technical incidents that overlap with the test also make the results harder to generalize.

### 2.6. Peeking: looking early and stopping early

A/B testing software updates results continuously, so people tend to check daily and stop when they see the "significant" badge. Johari et al. (2017) show that traditional p-values and confidence intervals become unreliable under that kind of continuous monitoring.

The simulation below shows how big the problem is. It runs 10,000 A/A tests with 20,000 users per group, and both groups have a true conversion rate of 3%, so there is no effect at all. Each test is split into 20 equal batches; at every look, if |z| > 1.96, the test stops and declares a winner.

```python
import numpy as np

rng = np.random.default_rng(2026)
R, N, B, p = 10_000, 20_000, 20, 0.03      # simulations, users per group, batches, conversion rate
a = rng.binomial(N // B, p, size=(R, B)).cumsum(axis=1)   # A/A: two identical groups
b = rng.binomial(N // B, p, size=(R, B)).cumsum(axis=1)
n = np.arange(1, B + 1) * (N // B)
p_pooled = (a + b) / (2 * n)
z = (b / n - a / n) / np.sqrt(p_pooled * (1 - p_pooled) * 2 / n)

for k in (1, 5, 10, 20):                    # number of evenly spaced looks
    looks = [B * j // k - 1 for j in range(1, k + 1)]
    fp = (np.abs(z[:, looks]) > 1.96).any(axis=1).mean()
    print(f"{k:>2} looks: {fp:.1%} false positives")
```

Looking once at the end gives 5.3% false positives, close to the nominal 5%. Looking 5 times gives 14.8%, 10 times gives 19.9%, and 20 times gives 25.2%: one in every four useless experiments gets declared a winner.

![False positive rate in 10,000 simulated A/A tests (3% conversion rate, 20,000 users per group) when stopping at the first z > 1.96, by number of looks at the…](/vault-assets/bv-05-assess-for-success-marketing-analytic-2-en-86a90619.webp)
*Figure 2. False positive rate in 10,000 simulated A/A tests (3% conversion rate, 20,000 users per group) when stopping at the first |z| > 1.96, by number of looks at the results.*

There are two fixes. The simplest is to fix the sample size in advance and read the results once, when the sample is complete. The second is a sequential test. Johari et al. (2022) propose "always-valid" p-values and confidence intervals that allow continuous monitoring while still controlling false positives, and the method has been deployed on the Optimizely platform.

### 2.7. A/B test checklist

**Table 1.** A/B test checklist

| Step | What to do | Why |
| --- | --- | --- |
| 1 | Write a hypothesis: insight, change, metric, direction | Avoid testing on a whim |
| 2 | Pick one OEC and a few guardrail metrics | Avoid choosing the metric after seeing results |
| 3 | Choose the randomization unit | One person sees one variant |
| 4 | Size the sample from baseline, MDE, α, power | Avoid underpowered tests |
| 5 | Convert the sample size into whole weeks | Avoid day-of-week skew |
| 6 | Run an A/A test on any new system | Check the system |
| 7 | Check SRM at the start and at the end | Catch data problems |
| 8 | Don't stop early, or use a sequential test | Keep false positives at the chosen level |
| 9 | Read the confidence interval, then the p-value | Know the size of the effect |
| 10 | Record the results, including "losing" tests | Learn from every experiment |

## 3. Attribution: who gets the credit

### 3.1. Five rule-based models on the same journey

Take a made-up journey: a customer clicks a display ad 10 days before buying, clicks an email 3 days before buying, then clicks a search ad and places a $100 order the same day.

**Table 2.** Credit under five rule-based models for the same Display → Email → Search journey, $100 order

| Model | Rule | Display | Email | Search |
| --- | --- | --- | --- | --- |
| Last click | All credit to the last touchpoint | $0 | $0 | $100 |
| First click | All credit to the first touchpoint | $100 | $0 | $0 |
| Linear | Split evenly | $33.3 | $33.3 | $33.3 |
| Position-based | 40% first, 40% last, 20% split across the middle | $40 | $20 | $40 |
| Time decay (7-day half-life) | Weight $2^{-t/7}$, t = days before purchase | $17.6 | $35.1 | $47.3 |

Under time decay, display gets a weight of $2^{-10/7} ≈ 0.371$, email $2^{-3/7} ≈ 0.743$, and search $2^0 = 1$; normalized to 100%, that's 17.6%, 35.1%, and 47.3%. A 7-day half-life means a click 8 days before purchase gets half the weight of a click 1 day before.

For the same order, display gets anywhere from $0 to $100 depending on the model. None of these models is learned from data. They are conventions, and picking a convention largely decides in advance which channel looks effective.

### 3.2. Data-driven attribution

Data-driven attribution (DDA) learns how to split credit from data on many journeys, including those that do and don't end in a conversion. Shao and Li (2011) proposed a simple probabilistic model to quantify each channel's contribution, along with a bagged logistic regression model for more stable estimates. Dalessandro et al. (2012) argue that attribution should rest on causal reasoning: a channel's contribution is the difference in conversion probability with and without that channel; when the causal assumptions don't hold, the results should be read as variable importance, not as effects. Li and Kannan (2014) model carryover and spillover effects across channels and test their model with a field experiment. Anderl et al. (2016) use a graph-based model to represent customer journeys.

Berman (2018) uses game theory to analyze attribution policies. Last-touch encourages advertisers to pay for too many impressions; Shapley value attribution, which averages each channel's marginal contribution over every possible order of appearance, raises advertiser profit compared with last-touch.

Google made DDA the default model for all **new** conversion actions in Google Ads, rolling out from October 2021 (Srinivasan, 2021). In GA4, the remaining models to choose from are data-driven, paid and organic last click, and Google paid channels last click (Google Analytics Help, n.d.-a). Google doesn't fully disclose how its algorithm works. One point is worth keeping in mind: DDA still learns from observational data. It compares journeys with and without a touchpoint, but the people who had that touchpoint may have been different to begin with (section 4).

### 3.3. Interactions between channels

Display ads can make people search for the brand more often, after which they click a search ad and buy. Kireyev et al. (2016) show that metrics like CTR and CPA are affected by the attribution problem, ignore synergy and lagged effects between channels, and can lead to overspending on one channel and underspending on another.

The simulation below shows the mechanism. 200,000 users are randomly split: half are eligible to see display, half are not. Display doesn't create orders directly, but it raises the probability of searching from 10% to 15%; searchers buy with probability 20%, non-searchers with probability 0.5%; and 30% of users who see display click and get recorded. Because there's a control group, we know display truly adds about 940 conversions. The simulation code below reproduces the four numbers in Figure 3.

```python
import numpy as np

rng = np.random.default_rng(7)
U = 200_000
D = rng.random(U) < 0.5                        # group eligible to see display (randomized)
d_click = D & (rng.random(U) < 0.30)           # recorded display clicks
S = rng.random(U) < np.where(D, 0.15, 0.10)    # display increases brand searches
conv = np.where(S, rng.random(U) < 0.20, rng.random(U) < 0.005)

last = (conv & d_click & ~S).sum()             # display is the last touch only when there's no search
first = (conv & d_click).sum()
linear = (conv & d_click & S).sum() / 2 + (conv & d_click & ~S).sum()
incremental = (conv[D].mean() - conv[~D].mean()) * D.sum()
print(f"Last {last}, First {first}, Linear {linear:.0f}, Experiment {incremental:.0f}")
```

![Conversions credited to display under three attribution models, compared with incremental conversions measured by the experiment](/vault-assets/bv-05-assess-for-success-marketing-analytic-3-en-9e7ed49c.webp)
*Figure 3. Conversions credited to display under three attribution models, compared with incremental conversions measured by the experiment. Simulated data (200,000 users, seed 7).*

Last click credits display with only 144 conversions, because nearly every order ends with search. First click credits 1,056, more than the true figure, because it also counts people who would have searched and bought anyway. Linear credits 600. None of the models is right. Which way each one misses depends on behavioral structure the model can't see. Comparing first click with last click shows that display tends to start journeys, but that's still observational analysis, not evidence that display caused the orders.

### 3.4. 2023 update: rule-based models were removed

On April 6, 2023, Google announced it was removing first click, linear, time decay, and position-based from Google Ads and GA4. In Google Ads, these models could no longer be selected from June 2023, and conversion actions using them were switched to data-driven starting in September 2023; according to the announcement, fewer than 3% of web conversions in Google Ads used these models (Rasson, 2023). The GA4 help page lists the four models as "no longer available as of November 2023" (Google Analytics Help, n.d.-a). Table 2 is therefore a tool for understanding the logic of credit assignment, and a way to compute it yourself on exported data (section 7), rather than an option in Google's interface.

## 4. Why observational attribution is often biased

### 4.1. Selection bias and activity bias

The people who see an ad are not a random sample. Retargeting ads target people who just viewed a product; branded search ads show up for people who already typed the brand name. These people were more likely to buy in the first place. Comparing people who saw an ad with people who didn't therefore mixes two things: the ad's real effect and the preexisting difference between the groups. In the decomposition from [the causal inference article](/en/blog/causal-inference/), the observed difference equals the average treatment effect on the treated (ATT) plus selection bias.

Lewis, Rao, and Reiley (2011) describe another form of bias they call activity bias: online behaviors are correlated over time. Someone who is very active online in a given week both sees more ads and searches and shops more, even if the ads didn't cause the purchases. Using three controlled experiments, they show that observational data often misestimate advertising effects, in some cases overstating them by a large margin.

### 4.2. Side by side with experimental results

Gordon et al. (2019) used large-scale randomized experiments at Facebook as a benchmark, then applied common observational methods to the same data. Their conclusion: observational methods often fail to recover the effect the experiments measured.

At eBay, Blake, Nosko, and Tadelis (2015) ran a series of field experiments on paid search ads. Because search clicks and purchase intent are correlated, the true return on paid search was only a fraction of the non-experimental estimates. Ads on brand keywords had no measurable short-term benefit. For non-brand keywords, ads had a positive effect on new and infrequent users, but most of the spend went to frequent buyers who weren't influenced by the ads, so the average return was negative. More on paid search in [the article on search advertising](/en/blog/attract-and-engage-customers-with-digital-marketing/).

### 4.3. The economics of measurement

If experiments are that good, why doesn't everyone run them? Lewis and Rao (2015) analyzed 25 field experiments with a combined $2.8 million in ad spend. Individual sales are extremely volatile relative to the effect of a single campaign, with a coefficient of variation of about 10. As a result, the median confidence interval for ROI is more than 100 percentage points wide, and an experiment may need more than 10 million person-weeks to measure ROI precisely enough.

The takeaway for a small store: a user-level experiment almost never measures ROI precisely, so don't wait for a blue asterisk on every campaign. A small experiment is still useful for spotting a campaign that does almost nothing, but it will struggle to tell a 2% lift from a 4% one.

### 4.4. Ghost ads, holdouts, and iROAS

Traditional ad experiments create a control group in one of two ways. The first shows the control group a public service announcement (PSA), which means paying for ad space. The second compares the entire assigned groups (intent-to-treat), but many people in the treatment group never see the ad, so the signal gets diluted. Johnson, Lewis, and Nubbemeyer (2017) proposed ghost ads: the system logs which people in the control group **would have** seen the ad, then compares exactly those people with the ones who saw it in the treatment group. Compared with PSA and intent-to-treat, ghost ads lower the cost of the experiment and improve precision. In their retargeting example, the ads increased website visits by 17.2% and purchases by 10.5%.

In practice, this kind of experiment usually goes by the name conversion lift or holdout test on ad platforms. Its results let you compute **iROAS** (incremental ROAS) = incremental revenue ÷ ad spend. iROAS is usually lower than attributed ROAS, because the revenue you would have gotten anyway has been subtracted. For email, the equivalent is to keep a holdout group that receives no email (see [the article on email marketing](/en/blog/think-outside-the-inbox-email-marketing/)).

## 5. Marketing mix modeling

Marketing mix modeling (MMM) is a time-series regression of sales on spend by channel, usually weekly, which can include offline channels such as TV and billboards, along with outside variables like seasonality, price, and promotions. MMM doesn't need user-level data, so it isn't affected as third-party cookies fade away.

Jin et al. (2017) describe a Bayesian MMM with two main components. **Carryover** (adstock) captures ad effects that spill into later weeks; **shape** captures diminishing returns, meaning each extra dollar of spend brings in less than the one before. The authors are also clear about the limits: with the amount of data typically available in practice, the prior dominates the posterior and can introduce bias, and the optimal budget allocation derived from the model has large variance due to parameter uncertainty. In other words, MMM gives you the big picture, but a figure like "channel X has an ROI of 2.7" from an MMM should come with an uncertainty range.

Because MMM is a regression on observational data, it runs into the same problems as [regression](/en/blog/statistic-and-regression/): if every channel ramps up spend during peak season, the model struggles to separate a channel's effect from the season's. The way to reduce this problem is to calibrate the MMM with experiments. Meridian, Google's open-source MMM, lets you use experiment results as priors, and Meridian GeoX uses geo experiments to calibrate the model (Google for Developers, n.d.-b).

A sensible order for a small or midsize business: run experiments on the channels with the biggest spend, use MMM to view the whole budget over time, and treat attribution as a day-to-day optimization tool within each channel.

## 6. ROI, ROAS, iROAS, LTV, and the ROAS trap

### 6.1. Definitions

**Table 3.** Financial metrics in marketing measurement

| Metric | Formula | Unit | Question it answers |
| --- | --- | --- | --- |
| ROAS | Revenue attributed to ads ÷ ad spend | Ratio (4; 4:1; 400%) | How much attributed revenue comes with each ad dollar |
| iROAS | Incremental revenue (measured by experiment) ÷ spend | Ratio | How much revenue each ad dollar **adds** |
| Marketing ROI | (Incremental gross profit − marketing cost) ÷ marketing cost | Ratio or % | Is it profitable, and how much per dollar |
| CPA | Spend ÷ conversions | Currency | Average cost per conversion |
| LTV (CLV) | Expected total gross profit from a customer, discounted | Currency | What a customer is worth |

Revenue in ROAS is units sold times the **selling price**, not times the cost of goods. ROAS is a unitless ratio: selling 50 products at $100 with $1,250 in ad spend gives ROAS = 5,000 ÷ 1,250 = 4, written as 4, 4:1, or 400%, not "$4." The statement "a ROAS of 3.75 means every $1 in ads brings in $3.75" is correct only if you read $3.75 as attributed revenue, before cost of goods, shipping, or the $1 of ad spend itself.

ROI and ROAS differ in two ways: ROI uses profit instead of revenue, and ROI subtracts the cost in the numerator. Break-even ROI is **ROI = 0**, not 1. An ROI of 1 means incremental gross profit is twice the cost. If you compute "ROI" as incremental revenue ÷ cost, that's really ROAS, and you should call it by its name so no one mistakes it for profit.

Gupta et al. (2006) review models of customer lifetime value (CLV). The basic form sums the expected gross profit for each period, multiplies by the probability the customer is still around, discounts to present value, then subtracts acquisition cost. The formula "average order value × purchase frequency" is just gross revenue, without margin, retention, or discounting. Example: a customer spends $200 a year, gross margin is 40%, retention is 70%, and the discount rate is 10%. Five years of gross revenue is $1,000, but profit-based LTV is only about $197 (the first year is counted at present value, undiscounted, and retention applies from year two).

### 6.2. Blended ROAS is a weighted average

Let $C_i$ and $R_i$ be the spend and ROAS of channel i. Blended ROAS is:

$$\text{ROAS}_{blended} = \frac{\sum_i R_i C_i}{\sum_i C_i}$$

This is the average of the $R_i$ weighted by spend, so it always falls between the lowest and highest ROAS. With three channels, search at 3, display at 4, and social at 2, an even split gives a blended ROAS of 3.0; allocating 30% to search, 60% to display, and 10% to social gives 0.3 × 3 + 0.6 × 4 + 0.1 × 2 = 3.5. No allocation produces 5. For blended ROAS to reach 5, at least one channel has to be above 5.

Working backward from a revenue target needs care too. To add $50,000 in incremental revenue at a ROAS of 4, you need $50,000 ÷ 4 = $12,500 in ads, but only if 4 is the iROAS and holds up as spend increases. If 4 is attributed ROAS, it already includes revenue you would have earned anyway, and $12,500 won't bring in the full $50,000.

### 6.3. Break-even ROAS

Let m be the gross margin (revenue minus cost of goods and variable costs, divided by revenue). Each ad dollar comes with ROAS dollars of revenue, or ROAS × m dollars of gross profit. You break even when ROAS × m = 1, so:

$$\text{ROAS}_{break\text{-}even} = \frac{1}{m}$$

A 20% gross margin needs a ROAS of 5.0; 30% needs 3.33; 40% needs 2.5; 50% needs 2.0. A ROAS of 3.75 loses money if your gross margin is below about 26.7%. And the formula applies to iROAS: if all you have is attributed ROAS, the real break-even point is even higher.

### 6.4. "Profit" has to subtract the cost of goods

The table below uses a hypothetical revenue curve with diminishing returns, R = 150,000 × (1 − e^(−s/15,000)), where s is ad spend.

| Ad spend | Revenue | Revenue − ad spend | Gross profit − ad spend (40% margin) |
| --- | --- | --- | --- |
| $10,000 | $72,987 | $62,987 | $19,195 |
| $20,000 | $110,460 | $90,460 | $24,184 |
| $30,000 | $129,700 | $99,700 | $21,880 |
| $40,000 | $139,577 | $99,577 | $15,831 |

If you call "revenue − ad spend" profit, the best spend level is about $34,500. Subtract the cost of goods at a 40% margin and the best spend level is only about $20,800. Forget the cost of goods and you'll spend nearly one and a half times the optimum. Diminishing-returns tables in [the notes on e-commerce sales](/en/blog/make-the-sale-build-launch-and-manage-e-commerce-stores/) should be read the same way.

<div class="callout callout-warning">
<p class="callout-title">Common ROAS and ROI mistakes</p>

- Writing ROAS with a currency sign ("$4"): ROAS is a ratio.
- Computing revenue as cost of goods times units: revenue uses the selling price.
- Adding up channel ROAS to get total ROAS: divide total revenue by total spend.
- Treating ROI = 1 as break-even: break-even is ROI = 0.
- Using attributed ROAS to plan growth budgets: you need iROAS.

</div>

### 6.5. Many metrics, not moving together

Hanssens and Pauwels (2016) show that attitudinal metrics (awareness, liking), behavioral metrics (clicks, sign-ups), and financial metrics (revenue, profit) don't correlate highly with one another. A campaign can raise email opens without raising revenue, or a chatbot can lighten the customer service load without changing the purchase rate. Before a campaign, decide which metric is the goal and which are guardrails, the same way you'd choose an OEC in section 2.1.

## 7. Hands-on with public GA4 data

Google publishes a sample BigQuery dataset from the Google Merchandise Store, `bigquery-public-data.ga4_obfuscated_sample_ecommerce.events_*`, covering November 1, 2020, to January 31, 2021. The data are obfuscated, contain placeholder values such as `<Other>`, NULL, or empty strings, have limited internal consistency, and can't be compared with the Demo Account (Google for Developers, n.d.-a). The dataset contains no experiments, so use it only to practice the calculations, not to draw conclusions about channel performance.

To compute first touch and last touch yourself, first flatten the event data into two tables: `touches(user_id, ts, medium)` from session-start events, taking `medium` from `event_params`; and `purchases(order_id, user_id, ts, revenue)` from `purchase` events. The query below credits revenue to the first and last touchpoints within the 30 days before each order. It was run on SQLite with a small sample dataset; on BigQuery the window function syntax is identical. Note that `event_timestamp` in the GA4 export is in microseconds, so divide by 1,000,000 when flattening, or change the window to `30 * 86400 * 1000000`.

```sql
-- For each order: find the first and last touchpoints in the prior 30 days, then credit by medium
WITH journeys AS (
  SELECT p.order_id, p.revenue, t.medium,
         ROW_NUMBER() OVER (PARTITION BY p.order_id ORDER BY t.ts ASC)  AS first_rank,
         ROW_NUMBER() OVER (PARTITION BY p.order_id ORDER BY t.ts DESC) AS last_rank
  FROM purchases p
  JOIN touches t
    ON t.user_id = p.user_id
   AND t.ts <= p.ts
   AND t.ts >= p.ts - 30 * 86400          -- 30-day window, in seconds
)
SELECT medium,
       SUM(CASE WHEN first_rank = 1 THEN revenue ELSE 0 END) AS first_touch_revenue,
       SUM(CASE WHEN last_rank  = 1 THEN revenue ELSE 0 END) AS last_touch_revenue
FROM journeys
GROUP BY medium
ORDER BY medium;
```

The query returns two revenue columns by medium. A large gap between them, for example `cpm` (display) high on first touch but low on last touch, tells you that channel tends to open journeys. As section 3.3 showed, that describes the journey; it doesn't measure impact.

The Python code for Figures 1 and 2 is in sections 2.3 and 2.6, and the code for Figure 3 is in section 3.3. The Python basics needed to run them are in [the introduction to data analysis with Python](/en/blog/introduction-to-data-analysis-using-python/).

## 8. Tool updates, 2021–2026

**Table 4.** Changes to Google's measurement tools

| Tool | Change | When | Source |
| --- | --- | --- | --- |
| Universal Analytics | Standard properties stopped processing data; UA 360 got an extension | July 1, 2023; July 1, 2024 | Google Analytics Help (n.d.-b) |
| Google Optimize, Optimize 360 | Shut down | September 30, 2023 | Google Analytics Help (n.d.-c) |
| Data-driven attribution | Default for new conversion actions in Google Ads | From October 2021 | Srinivasan (2021) |
| First click, linear, time decay, position-based | Removed from Google Ads and GA4 | June–September 2023 (Ads); November 2023 (GA4) | Rasson (2023); Google Analytics Help (n.d.-a) |
| FLoC → Topics API | Topics replaced the FLoC proposal | January 25, 2022 | Goel (2022) |
| Topics, Attribution Reporting API | Google retired many Privacy Sandbox technologies | October 17, 2025 | Chavez (2025) |
| Looker Studio → Data Studio | Returned to the Data Studio name | April 2026 | Zinsmeister & Skene (2026) |
| Google Ads experiments | Default 80% confidence interval | Current | Google Ads Help (n.d.) |

For anyone running website A/B tests, the most significant change is that Google Optimize is gone. You need another tool, or you can split the groups and analyze the results yourself as described in section 2.

## 9. Conclusion and checklist

Three questions need three tools. Reporting tells you what happened. Attribution tells you which channel gets credit under some convention or model. Experiments, and MMM calibrated with experiments, tell you how much marketing actually added.

A checklist for a small store:

1. Work out your gross margin before you look at ROAS.
2. Compute break-even ROAS = 1 ÷ gross margin.
3. Size A/B tests from baseline, MDE, α, and power.
4. Don't stop a test early before the sample is complete.
5. Check SRM before you read the results.
6. Use holdouts or conversion lift when the platform supports them.
7. Treat attribution as a hypothesis, not a conclusion.
8. Check the tool's official page before following an old tutorial.

The definitions of ROAS, iROAS, and LTV in section 6 also apply to [the notes on e-commerce sales](/en/blog/make-the-sale-build-launch-and-manage-e-commerce-stores/) and [the notes on customer loyalty](/en/blog/satisfaction-guaranteed-develop-customer-loyalty-online/).

## Frequently asked questions

**What's a good ROAS?** There's no universal number. Your minimum ROAS is the break-even point, 1 ÷ your own gross margin: a store with a 50% margin breaks even at a ROAS of 2, and a store with a 20% margin needs 5. Above that, whether a ROAS is good depends on how much of the revenue is truly incremental.

**What LTV:CAC ratio is enough?** A 3:1 ratio is often cited as a rule of thumb, but there's no research basis that holds across all industries. What matters more is that LTV is calculated from gross profit, with retention and discounting (section 6.1).

**Do I still need A/B tests if I have data-driven attribution?** Yes, if the question is whether the ads create additional sales. DDA splits credit using observational data; experiments measure impact.

**Is A/B testing worth it with low traffic?** Yes, but only for big changes. Size the sample first; if you'd need more than a few months of traffic, test a bolder change or use a campaign-level holdout.

**Can MMM replace attribution?** Not entirely. MMM looks at the total budget by week and by channel, while attribution optimizes the details within each channel. The two complement each other, and the results of both should be checked against experiments.

## References

Anderl, E., Becker, I., von Wangenheim, F., & Schumann, J. H. (2016). Mapping the customer journey: Lessons learned from graph-based online attribution modeling. *International Journal of Research in Marketing, 33*(3), 457–474. https://doi.org/10.1016/j.ijresmar.2016.03.001

Berman, R. (2018). Beyond the last touch: Attribution in online advertising. *Marketing Science, 37*(5), 771–792. https://doi.org/10.1287/mksc.2018.1104

Blake, T., Nosko, C., & Tadelis, S. (2015). Consumer heterogeneity and paid search effectiveness: A large-scale field experiment. *Econometrica, 83*(1), 155–174. https://doi.org/10.3982/ECTA12423

Chavez, A. (2025, October 17). *Update on plans for Privacy Sandbox technologies*. Privacy Sandbox. https://privacysandbox.google.com/blog/update-on-plans-for-privacy-sandbox-technologies

Dalessandro, B., Perlich, C., Stitelman, O., & Provost, F. (2012). Causally motivated attribution for online advertising. In *Proceedings of the Sixth International Workshop on Data Mining for Online Advertising and Internet Economy* (pp. 1–9). ACM. https://doi.org/10.1145/2351356.2351363

Deng, A., Xu, Y., Kohavi, R., & Walker, T. (2013). Improving the sensitivity of online controlled experiments by utilizing pre-experiment data. In *Proceedings of the Sixth ACM International Conference on Web Search and Data Mining* (pp. 123–132). ACM. https://doi.org/10.1145/2433396.2433413

Fabijan, A., Gupchup, J., Gupta, S., Omhover, J., Qin, W., Vermeer, L., & Dmitriev, P. (2019). Diagnosing sample ratio mismatch in online controlled experiments: A taxonomy and rules of thumb for practitioners. In *Proceedings of the 25th ACM SIGKDD International Conference on Knowledge Discovery & Data Mining* (pp. 2156–2164). ACM. https://doi.org/10.1145/3292500.3330722

Goel, V. (2022, January 25). *Get to know the new Topics API for Privacy Sandbox*. Google The Keyword. https://blog.google/products-and-platforms/products/chrome/get-know-new-topics-api-privacy-sandbox/

Google Ads Help. (n.d.). *Monitor your experiments*. Retrieved November 11, 2026, from https://support.google.com/google-ads/answer/6318747

Google Analytics Help. (n.d.-a). *Get started with attribution*. Retrieved November 11, 2026, from https://support.google.com/analytics/answer/10596866

Google Analytics Help. (n.d.-b). *Google Analytics 4 has replaced Universal Analytics*. Retrieved November 11, 2026, from https://support.google.com/analytics/answer/11583528

Google Analytics Help. (n.d.-c). *[Sunset September 2023] Google Optimize*. Retrieved November 11, 2026, from https://support.google.com/analytics/answer/12979939

Google for Developers. (n.d.-a). *BigQuery sample dataset for Google Analytics ecommerce web implementation*. Retrieved November 11, 2026, from https://developers.google.com/analytics/bigquery/web-ecommerce-demo-dataset

Google for Developers. (n.d.-b). *Meridian*. Retrieved November 11, 2026, from https://developers.google.com/meridian

Gordon, B. R., Zettelmeyer, F., Bhargava, N., & Chapsky, D. (2019). A comparison of approaches to advertising measurement: Evidence from big field experiments at Facebook. *Marketing Science, 38*(2), 193–225. https://doi.org/10.1287/mksc.2018.1135

Gupta, S., Hanssens, D., Hardie, B., Kahn, W., Kumar, V., Lin, N., Ravishanker, N., & Sriram, S. (2006). Modeling customer lifetime value. *Journal of Service Research, 9*(2), 139–155. https://doi.org/10.1177/1094670506293810

Hanssens, D. M., & Pauwels, K. H. (2016). Demonstrating the value of marketing. *Journal of Marketing, 80*(6), 173–190. https://doi.org/10.1509/jm.15.0417

Jin, Y., Wang, Y., Sun, Y., Chan, D., & Koehler, J. (2017). *Bayesian methods for media mix modeling with carryover and shape effects* [Technical report]. Google. https://research.google/pubs/bayesian-methods-for-media-mix-modeling-with-carryover-and-shape-effects/

Johari, R., Koomen, P., Pekelis, L., & Walsh, D. (2017). Peeking at A/B tests: Why it matters, and what to do about it. In *Proceedings of the 23rd ACM SIGKDD International Conference on Knowledge Discovery and Data Mining* (pp. 1517–1525). ACM. https://doi.org/10.1145/3097983.3097992

Johari, R., Koomen, P., Pekelis, L., & Walsh, D. (2022). Always valid inference: Continuous monitoring of A/B tests. *Operations Research, 70*(3), 1806–1821. https://doi.org/10.1287/opre.2021.2135

Johnson, G. A., Lewis, R. A., & Nubbemeyer, E. I. (2017). Ghost ads: Improving the economics of measuring online ad effectiveness. *Journal of Marketing Research, 54*(6), 867–884. https://doi.org/10.1509/jmr.15.0297

Kireyev, P., Pauwels, K., & Gupta, S. (2016). Do display ads influence search? Attribution and dynamics in online advertising. *International Journal of Research in Marketing, 33*(3), 475–490. https://doi.org/10.1016/j.ijresmar.2015.09.007

Kohavi, R., Deng, A., Frasca, B., Longbotham, R., Walker, T., & Xu, Y. (2012). Trustworthy online controlled experiments: Five puzzling outcomes explained. In *Proceedings of the 18th ACM SIGKDD International Conference on Knowledge Discovery and Data Mining* (pp. 786–794). ACM. https://doi.org/10.1145/2339530.2339653

Kohavi, R., Longbotham, R., Sommerfield, D., & Henne, R. M. (2009). Controlled experiments on the web: Survey and practical guide. *Data Mining and Knowledge Discovery, 18*(1), 140–181. https://doi.org/10.1007/s10618-008-0114-1

Lewis, R. A., & Rao, J. M. (2015). The unfavorable economics of measuring the returns to advertising. *The Quarterly Journal of Economics, 130*(4), 1941–1973. https://doi.org/10.1093/qje/qjv023

Lewis, R. A., Rao, J. M., & Reiley, D. H. (2011). Here, there, and everywhere: Correlated online behaviors can lead to overestimates of the effects of advertising. In *Proceedings of the 20th International Conference on World Wide Web* (pp. 157–166). ACM. https://doi.org/10.1145/1963405.1963431

Li, H. (A.), & Kannan, P. K. (2014). Attributing conversions in a multichannel online marketing environment: An empirical model and a field experiment. *Journal of Marketing Research, 51*(1), 40–56. https://doi.org/10.1509/jmr.13.0050

Rasson, S. (2023, April 6). *First click, linear, time decay, and position-based attribution models are going away*. Google Ads Help. https://support.google.com/google-ads/answer/13427716

Shao, X., & Li, L. (2011). Data-driven multi-touch attribution models. In *Proceedings of the 17th ACM SIGKDD International Conference on Knowledge Discovery and Data Mining* (pp. 258–264). ACM. https://doi.org/10.1145/2020408.2020453

Srinivasan, V. (2021, September 27). *The future of attribution is data-driven*. Google The Keyword. https://blog.google/products/ads-commerce/data-driven-attribution-new-default/

Wasserstein, R. L., & Lazar, N. A. (2016). The ASA statement on p-values: Context, process, and purpose. *The American Statistician, 70*(2), 129–133. https://doi.org/10.1080/00031305.2016.1154108

Zinsmeister, S., & Skene, J. (2026, April 11). *Data Studio returns as new home for Data Cloud assets*. Google Cloud Blog. https://cloud.google.com/blog/products/data-analytics/looker-studio-is-data-studio
