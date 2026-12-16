---
title: >-
  Does Email Marketing Really Return $42 per $1? Personalization, Frequency,
  Metrics
type: article
tags:
  - article
  - business
  - email-marketing
  - marketing-metrics
  - personalization
section: Business
folder: Business / A - Digital Marketing and E-commerce
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Kinh doanh/BV - 04 - Think Outside the
  Inbox - Email Marketing (EN).md
url: /en/blog/think-outside-the-inbox-email-marketing/
topic: business
updated: '2026-12-01'
date: '2026-12-01'
status: draft
order: 4
lang: en
translationUrl: /blog/think-outside-the-inbox-email-marketing/
translationTitle: 'Email marketing có thật lời $42 cho mỗi $1? Cá nhân hoá, tần suất và chỉ số đo'
description: >-
  Where email marketing's $42-per-$1 ROI comes from, how much personalization
  helps, open rates after Apple MPP, A/B test sample sizes, and opt-in rules.
isIndex: false
---
The claim that "email marketing returns $42 for every $1" traces back to the *Marketer email tracker 2019* from the UK's Data & Marketing Association (DMA): £42.24 per £1, a self-reported average from 197 marketers, not the result of an experiment (DMA, 2019). Randomized experiments paint a more modest picture: adding the recipient's name to the subject line lifted the open rate from 9.05% to 10.80% (Sahni et al., 2018). Since 2021, Apple Mail Privacy Protection has hidden whether a user opened a message, so the open rate is no longer a reliable KPI (Apple, 2021). This article is for online store owners and marketers who send newsletters. It covers how to read industry figures, how to measure incremental impact with a holdout group, how to size an A/B test, and the opt-in and opt-out rules in the US, the EU, and Vietnam.

<div class="callout callout-note">
<p class="callout-title">Quick summary</p>

- "$42 per $1" is £42.24 per £1, a self-reported average from 197 UK marketers (January 2019), not a causal estimate.
- Personalization has a measurable but small effect: +1.75 percentage points in open rate from adding a name to the subject line. Making the use of personal data too obvious can backfire.
- Apple MPP distorts open rates. Use clicks, conversions, incremental revenue, unsubscribes, and spam rate as KPIs.
- To learn what email is worth to your business, keep a random holdout group and calculate the sample size before you test.

</div>

## 1. What email marketing is, and why it is easier to measure than you might think

Email marketing means a business sends email to a list of recipients (a mailing list) to introduce products, retain customers, or prompt a specific action such as a purchase, a sign-up, or a return visit to the website. Common formats include welcome emails, newsletters, promotional emails, and triggered emails sent in response to behavior, such as an abandoned-cart reminder.

The channel reaches more than half the world's population. The Radicati Group (2021) estimated 4,147 million email users in 2021 and roughly 319.6 billion emails sent and received per day. Hartemo (2016) systematically reviewed 41 studies on email marketing and 54 on consumer empowerment published between 1998 and 2014, which shows email has been a subject of academic research since the late 1990s.

One feature sets email apart from display ads and social media: the business has **full control** over who receives a message. To find out how much revenue a campaign adds, you only need to split the list at random into a group that gets the email and a group that doesn't (the holdout), then compare the two. The holdout costs almost nothing. The large experimental studies of email, such as the 70 experiments in Sahni, Zou, and Chintagunta (2017) or the viewed-product reminder experiment in Goic et al. (2021), all rely on this kind of random split, and Kohavi et al. (2020) present it as the foundation of online controlled experiments. The same holdout approach is the main measurement tool in the [article on social media and retargeting](/en/blog/from-likes-to-leads-interact-with-customers-online/).

Yet the most widely quoted numbers about email don't come from experiments. They come from surveys and press releases put out by service providers. The sections below look at what the most famous ROI figure actually measures, how much personalization helps, and whether email metrics measure what they claim to. After that come sending frequency and the legal rules, and the article closes with a measurement checklist.

## 2. Where does "$42 for every $1" come from?

### 2.1. Tracing the source: a survey of 197 UK marketers

The *Marketer email tracker 2019* was produced by the DMA (UK) together with dotdigital, a company that sells an email-sending platform. In its "ROI and lifetime value" section, the report says email's ROI is "just over £42" for every pound spent, and the chart shows £42.24 (DMA, 2019). The currency is **pounds sterling**, not dollars.

The Methodology section describes the method: an online survey in January 2019, 197 respondents, up to 30 questions; 29% worked in B2B, 29% in B2C, and 42% in both. The ROI question asked respondents to estimate the **approximate** return for every pound spent on email by picking from preset ranges. The average was calculated by multiplying the midpoint of each range by the number of people who chose it (DMA, 2019).

A close reading of the report shows the figure is shakier than it looks. Only 62% of respondents said they measure ROI at all (71% in B2C, 48% in B2B), so many of the answers are guesses. B2C respondents reported close to £48 and B2B respondents under £36, and the "overall average" hides that gap. The report itself also mentions email's indirect effects, for example consumers saying an email prompted them to visit a website, and calls this an attribution problem. In other words, each respondent may have understood "return" in a different way.

When £42 becomes $42 and is presented as "the average ROI of email," the figure loses its currency, its scope (one country, one year, a small self-selected sample), and its nature (a self-reported estimate picked from ranges). Averaging range midpoints has a weakness of its own: the top range is usually open-ended (for example, "more than" some amount), and whatever value is assigned to it pulls the average strongly. On top of that, the report was co-produced by a company that sells an email platform. That does not make the data wrong, but it is context you should know when you quote it.

If you still need to quote the figure, you could write: "In a 2019 DMA survey, 197 UK marketers estimated that email returned about £42 on average for every £1 spent; only 62% of them said they measure ROI." That sentence is longer than "$42 for every $1." In exchange, readers know what kind of evidence they are looking at.

### 2.2. Revenue attributed to email is not incremental revenue

The revenue an email platform reports is usually revenue **attributed** to email: the recipient clicks a link and buys within a set time window. The real business question is about **incremental** revenue: if you hadn't sent the email, would that order still have happened?

Most email recipients are existing customers, who were already more likely to buy than people outside the list. Comparing "people who opened the email" with "people who didn't" compares two groups that differed before the email arrived, a form of selection bias discussed in detail in [Causal Inference](/en/blog/causal-inference/). Take a loyal customer who was planning to buy coffee on Friday anyway. On Thursday they get the newsletter, click the link, and buy. The email platform credits the order to email, even though it would have happened regardless. Regression with control variables reduces the bias but can't remove differences you didn't measure, as explained in [statistics and regression](/en/blog/statistic-and-regression/). Random assignment can.

Even randomized experiments struggle to measure the return on advertising precisely. Lewis and Rao (2015) analyzed 25 large field experiments with US retailers and brokerage firms, with total digital ad spend of about $2.8 million. The median confidence interval for ROI was wider than 100 percentage points, because individual sales vary enormously (a coefficient of variation of about 10); measuring precisely could take more than 10 million person-weeks. If large experiments are that noisy, a self-reported estimate picked from ranges can't tell you how much extra profit email produces.

In the other direction, Sahni et al. (2017) showed that revenue counting can also **miss** effects. In 70 randomized experiments with discount emails on an online ticket resale platform, average spending in the group that received the email rose by $3.03 (37.2%) during the promotion; 90% of the increase did not come from redeeming the discount code; and spending rose by another $1.55 in the week after the code expired. Counting revenue through coupon codes would miss most of the effect, while crediting all of the recipients' revenue to email would overstate it. To get the right number, you have to compare against a holdout group.

### 2.3. Three ways to calculate "ROI" on the same campaign

ROI (return on investment), strictly defined, is net profit divided by cost:

$$\text{ROI} = \frac{\text{Profit} - \text{Cost}}{\text{Cost}} \times 100\%$$

Revenue over cost, $\frac{\text{Revenue}}{\text{Cost}} \times 100\%$, is a different metric, close to the ROAS (return on ad spend) covered in [article 05](/en/blog/assess-for-success-marketing-analytics-and-measurement/). Table 1 applies all three calculations to the same example.

**Table 1.** Three ways to calculate "ROI" for a campaign with $800 in revenue and $200 in cost (illustrative figures)

| Method | Formula | Result |
| --- | --- | --- |
| Revenue / cost (close to ROAS) | 800 / 200 × 100% | 400% |
| ROI as revenue minus email cost | (800 − 200) / 200 × 100% | 300% |
| Incremental ROI, with holdout and cost of goods | holdout group buys $500 on its own → $300 incremental; 50% gross margin → $150 incremental gross profit; (150 − 200) / 200 | −25% |

The third row uses assumed numbers to make a point: the same campaign can be reported as "400%" while losing money once you count only the incremental part and the cost of goods. The second row still isn't true profit, because $800 is revenue before the cost of goods sold; at a 50% gross margin, gross profit is only $400 and ROI is 100%. To compare email with other channels, use the same formula for every channel and state that formula next to the number. In the same way, "$42 for every $1" equals 4,200% only if $42 is revenue and you use revenue over cost; if $42 is the amount returned and you calculate net profit, it is 4,100%. The original report does not say whether "return" means revenue or profit (DMA, 2019).

## 3. Personalization and segmentation: how much do they help?

Section 2 showed that email's overall ROI figure is hard to trust. The next question is narrower and easier to test: do specific changes inside the email, such as inserting a name or choosing content for each person, make a difference? Two terms that are often used interchangeably need to be separated first. Segmentation means splitting the list into groups by characteristics (region, purchase history, engagement level) and sending different content to each group. Personalization means inserting each person's own data into the email, from a name via a merge tag to product recommendations based on purchase history.

### 3.1. Experimental evidence: adding a name to the subject line

Sahni et al. (2018) ran randomized field experiments with three companies, sending email to millions of people. In the main experiment, adding the recipient's name to the subject line raised the open rate from 9.05% to 10.80%, raised the sales lead rate from 0.39% to 0.51%, and cut the unsubscribe rate from 1.2% to 1.0%. Experiments with the other companies showed the effect extends from acquiring new customers to retaining existing ones. The mechanism the authors propose: a detail that carries no information about the product (the recipient's name) makes people put more effort into processing the rest of the message.

![Results of the subject-line name experiment in Sahni et al](/vault-assets/bv-04-think-outside-the-inbox-email-marketi-1-en-f9927159.webp)
*Figure 1. Results of the subject-line name experiment in Sahni et al. (2018), read as relative change (left) and absolute change (right).*

Figure 1 shows the same result read two ways. The open rate rose 19.3% in relative terms but only 1.75 percentage points in absolute terms. Leads rose 30.8% in relative terms, or 0.12 percentage points: roughly 12 more leads for every 10,000 emails. The next time you see a figure like "+46% open rate," ask: is that a relative or an absolute change, compared with which group, and were the two groups assigned at random?

### 3.2. The downside: when personalization exposes the use of data

Wattal et al. (2012) analyzed more than 10 million promotional emails sent to more than 600,000 customers, using a two-stage hierarchical Bayesian model on observational data. Personalization based on product preferences, which does not openly signal that the company used personal data, drew a positive response. Greetings that used the customer's name, which make the use of identifying information obvious, drew a negative response; the negative effect was smaller among customers who already knew the company well.

This finding seems to contradict Sahni et al. (2018). Several differences might explain it (this is inference; no study has tested it directly): where the name appears (subject line versus greeting in the body), how familiar recipients are with the brand, when the data were collected, and the study design (randomized experiment versus observational data). The practical lesson is to use personally identifiable information (PII) for a reason, and to test rather than assume that more personalization is always better.

### 3.3. Content customization and triggered email

Ansari and Mela (2003) built a statistical model and an optimization algorithm to choose email content for each person, estimated on clickstream data from a website ranked among the top 10 by traffic. The model predicted that this content selection could raise expected click-throughs by 62%. That is a model forecast, not the result of a randomized experiment.

Goic et al. (2021) provide experimental evidence for triggered email. At a multichannel retailer, about half of the customers who viewed a product without buying received a reminder email (browse abandonment), and the other half did not. The email raised online revenue, especially in the product category it mentioned, and reminders based on a longer browsing history went with higher conversion rates. This type of email ties directly to cart abandonment in [running an e-commerce store](/en/blog/make-the-sale-build-launch-and-manage-e-commerce-stores/).

### 3.4. Personalization figures that keep getting repeated

Figures such as "personalization lifts open rates by 46% and CTR by 27%" or "47% of recipients open an email based on the subject line alone" circulate widely online. This article could not find an original report with a stated method for either figure, and the "47%" is attributed to many different sources. The closest figure with a source is an Experian Marketing Services (2014) press release about its *2013 Email Market Study*: personalized promotional emails had 29% higher unique open rates and 41% higher unique click rates. The press release doesn't describe its method, so read it as vendor data.

Length rules such as "subject lines of 6–10 words" or "preview text of 35–50 characters" are also practical heuristics, not research findings. They are a reasonable starting point for testing, not laws.

## 4. Do email metrics measure what they claim to?

### 4.1. Open rate after Apple Mail Privacy Protection

Open rate is measured with a tracking pixel, a tiny invisible image inside the email. When the message is displayed, the email app loads the image from the sender's server, and the server records an "open." On June 7, 2021, Apple announced Mail Privacy Protection (MPP), a feature that stops senders from using invisible pixels to collect information, hides whether the user opened a message, and masks the IP address (Apple, 2021).

As a result, open rates for Apple Mail users with MPP turned on no longer reflect reading behavior. How much the numbers are distorted depends on the share of Apple Mail users on the list; the estimates available come mostly from email vendors, and no independent study with a clear method exists yet. In practice, open rates can rise or fall for technical reasons that have nothing to do with the subject line. Click-to-open rate, which uses opens as its denominator, gets dragged down artificially when opens are inflated. And a subject-line A/B test scored on open rate is less reliable than it used to be. The Sahni et al. (2018) experiment was published before MPP, so its open rates were still measured fairly cleanly.

Here is a concrete case: a newsletter's open rate sits at 25% and suddenly drops to 18% after a change in subject-line style. Before 2021, that was a fairly clear signal to go back to the old style. Today, before drawing a conclusion, you need to check whether the share of Apple Mail users on the list has changed, whether your email platform changed how it filters machine-generated opens, and whether the click rate fell too. If the click rate held steady, the subject line probably wasn't the cause.

What to do: treat open rate as a diagnostic metric (for example, to spot messages landing in spam when open rates drop sharply across every mailbox provider), and make clicks, conversions, incremental revenue, unsubscribes, and spam rate your KPIs.

### 4.2. Definitions and denominators: state them before you report

The same metric name can produce very different numbers depending on the denominator. Table 2 proposes a consistent set of definitions.

**Table 2.** Email metrics, suggested formulas, and common mistakes

| Metric | Suggested formula | Common mistake |
| --- | --- | --- |
| Delivery rate | emails received / emails sent | forgetting to subtract bounces in later metrics |
| Open rate | unique opens / emails received (delivered) | distorted by MPP; dividing by "sent" instead of "delivered" |
| Click-through rate (CTR) | unique clicks / delivered | using total clicks |
| Click-to-open rate (CTOR) | unique clicks / unique opens | using total clicks, which can exceed 100% |
| Conversion rate | conversions / delivered, or conversions / unique clicks (state which) | mixing both denominators in the same report |
| Unsubscribe rate | unsubscribes / delivered | defining it as "after opening" but dividing by delivered |
| Complaint (spam) rate | spam reports / delivered | confusing 0.01% with 0.1% |
| List growth rate | (new sign-ups − unsubscribes − spam reports − removed addresses) / list size at start of period | forgetting to subtract bounces and cleaned addresses |
| ROI | (incremental profit − cost) / cost | using revenue / cost |

The two conversion-rate denominators answer two different questions: dividing by delivered measures the whole campaign, while dividing by clicks measures the landing page. With 10,000 delivered emails, 300 clicks, and 15 orders, the conversion rate is 0.15% the first way and 5% the second way.

### 4.3. Complaint rate: 0.1% is one in a thousand

One in 1,000 emails is 0.1%; 0.01% is one in 10,000. Gmail's sender rules, in effect since February 1, 2024, require senders to keep the spam rate reported in Postmaster Tools below 0.10% and to avoid ever reaching 0.30% or higher (Google, n.d.). The practical threshold to remember is 0.1%, or no more than one complaint per thousand emails. Google advises against reaching 0.30%; at that level, delivery to Gmail may be affected.

### 4.4. From metrics to experiments: how many people does an A/B test need?

A split test (A/B test) randomly divides recipients into two groups, sends each group one version, and compares a metric. The question that often gets skipped is how many people you need to detect a real difference. For a two-proportion test at a two-sided significance level of α = 0.05 and 80% power, the sample size per group is:

$$n = \frac{\left(z_{1-\alpha/2}\sqrt{2\bar p(1-\bar p)} + z_{1-\beta}\sqrt{p_1(1-p_1)+p_2(1-p_2)}\right)^2}{(p_1-p_2)^2}$$

where $\bar p = (p_1+p_2)/2$. The code below runs the calculation for the three results from Sahni et al. (2018).

```python
from math import sqrt, ceil
from statistics import NormalDist

def n_per_group(p1, p2, alpha=0.05, power=0.80):
    """Sample size per group for a two-sided two-proportion test."""
    z_a = NormalDist().inv_cdf(1 - alpha / 2)
    z_b = NormalDist().inv_cdf(power)
    p_bar = (p1 + p2) / 2
    num = (z_a * sqrt(2 * p_bar * (1 - p_bar))
           + z_b * sqrt(p1 * (1 - p1) + p2 * (1 - p2))) ** 2
    return ceil(num / (p1 - p2) ** 2)

for name, p1, p2 in [("open", 0.0905, 0.1080),
                     ("lead", 0.0039, 0.0051),
                     ("unsubscribe", 0.012, 0.010)]:
    print(name, n_per_group(p1, p2))
# open 4582 | lead 48834 | unsubscribe 42693
```

Detecting the open-rate difference of 9.05% versus 10.80% takes 4,582 people per group; the lead difference of 0.39% versus 0.51% takes 48,834 per group; and the unsubscribe difference of 1.2% versus 1.0% takes 42,693 per group. A business with fewer than 10,000 addresses can test high-frequency metrics such as clicks, but it almost never has enough data to test leads or revenue in a single send. This is a small-scale version of the Lewis and Rao (2015) argument.

![Sample size per group needed to detect a difference in open rate, baseline 9.05%, two-sided α = 0.05, 80% power](/vault-assets/bv-04-think-outside-the-inbox-email-marketi-2-en-ffd26620.webp)
*Figure 2. Sample size per group needed to detect a difference in open rate, baseline 9.05%, two-sided α = 0.05, 80% power.*

Popular online sample-size calculators usually ask for population size, confidence level, and margin of error. They calculate the sample needed to **estimate one proportion**, not to **compare two groups**. Using the wrong kind of calculator gives you a number that is too small.

After the test, a χ² test on the 2×2 table (group × opened/not opened) tells you whether the difference is statistically significant, as covered in [Statistical hypothesis testing](/en/blog/kiem-dinh-gia-thiet-thong-ke-trong-nghien-cuu-sinh-hoc/). The example below uses simulated data and needs the `scipy` library (`pip install scipy`).

```python
import pandas as pd
from scipy.stats import chi2_contingency

# Simulated data: 5,000 people per group
ab = pd.DataFrame({"opened": [455, 540], "not_opened": [4545, 4460]},
                  index=["A_no_name", "B_with_name"])
chi2, p, df, expected = chi2_contingency(ab, correction=False)
print(f"chi2 = {chi2:.2f}, df = {df}, p = {p:.4f}")
# chi2 = 8.06, df = 1, p = 0.0045
```

Bonfrer and Drèze (2009) proposed a split-hazard model for forecasting email campaign results in real time: across 25 campaigns, its forecasts of opens and clicks after 1 hour 15 minutes were more accurate than the "doubling time" method after 14 hours.

## 5. Sending frequency: rule of thumb or evidence?

Many guides offer a frequency table by list size, for example once a month for lists under 500 people, once a week for 500–10,000, and twice a week above 10,000. This article could not find any study that uses list size as the deciding variable for frequency, so tables like these should be treated as heuristics. List size doesn't change how much email any one recipient will tolerate; a bigger list just gives you more data to experiment with.

Research on frequency focuses on individual customers instead. Zhang et al. (2017) used data from a US home improvement retailer and a hidden Markov model combined with a copula. Customers who are active openers are not necessarily active buyers, and vice versa; the number of emails sent has a nonlinear effect on short- and long-term profit. In that setting, sending 4 or 10 emails instead of the optimum of 7 emails identified by the study's model cut customer lifetime profit by 32% or 16%, respectively. The abstract doesn't say what time period those 7 emails cover, so don't read it as "7 emails a week" or "a month." The figure of 7 is specific to one retailer, not a general rule.

Drèze and Bonfrer (2008) studied permission-based email marketing in the entertainment industry: the interval between sends strongly affected churn and response, and the effect was asymmetric, with sending too often doing more harm than sending too rarely. Kumar et al. (2014) jointly modeled opt-in timing, opt-out timing, and transaction value, and showed that marketing intensity affects when customers opt in and opt out.

These studies share a limitation: each one is based on a single company or industry, and none gives a frequency number that applies to every list. What they agree on is the shape of the problem. Raising frequency helps up to a point and then starts to hurt, and that point varies across customer groups.

Instead of following a fixed table, run a frequency test with a holdout on your own list, and measure unsubscribes, spam rate, and incremental revenue. Let recipients choose their own frequency in the subscription preferences page. A simple design is to split the list at random into three groups that get one, two, and four emails a month for three months, then compare revenue per person, unsubscribe rate, and spam-report rate across the three groups. If a list is losing about 3% of recipients after every send while growing only 1% a month, frequency is the first suspect to check, before you invest in a referral program to bring in more subscribers.

## 6. Legal rules: opt-out, opt-in, and mailbox requirements

### 6.1. United States: CAN-SPAM

According to the Federal Trade Commission's compliance guide (FTC, 2023), CAN-SPAM prohibits false or misleading header information and deceptive subject lines, and requires you to identify the message as an ad, include a valid physical postal address, explain how to opt out, honor opt-out requests within 10 business days, and keep the opt-out mechanism working for at least 30 days after sending. Hiring a third party to send your email doesn't remove your responsibility. Penalties can reach $53,088 for each violating email. CAN-SPAM follows an opt-out model: it does not require prior consent for commercial email in general.

### 6.2. European Union: ePrivacy and GDPR

Article 13(1) of Directive 2002/58/EC requires the recipient's prior consent for direct marketing email. Article 13(2) makes an exception for existing customers: a business that obtained an email address in the course of a sale may market its own similar products, provided it offers a free opt-out both at collection and in every message (Directive 2002/58/EC, 2002).

The GDPR defines consent as freely given, specific, informed, unambiguous, and expressed through a clear affirmative action (Article 4(11)); the controller must be able to demonstrate consent (Article 7(1)); withdrawing consent must be as easy as giving it (Article 7(3)); and people have the right to object to direct marketing at any time, after which their data may no longer be processed for that purpose (Article 21(2)–(3)) (Regulation (EU) 2016/679, 2016).

### 6.3. Gmail: the mailbox's own rules

Since February 1, 2024, Gmail has required all senders to authenticate with SPF or DKIM. Senders of more than 5,000 messages a day to Gmail must have SPF, DKIM, and DMARC, support one-click unsubscribe for marketing email, and keep their spam rate below the thresholds in section 4.3 (Google, n.d.). These aren't government laws, but they decide whether your email reaches the inbox.

### 6.4. Vietnam: Decree 91/2020/ND-CP

Decree 91/2020/ND-CP on fighting spam text messages, spam email, and spam calls, Vietnam's main government regulation on the subject, was signed on August 14, 2020, took effect on October 1, 2020, and replaced Decrees 90/2008/ND-CP and 77/2012/ND-CP (Chính phủ, 2020). Article 3(4) classifies advertising email sent without the recipient's prior consent as spam. Article 11 allows advertising email only when the user has given prior consent and requires the advertiser to have a way to verify that consent. Articles 17–18 require the subject line to match the content and to carry the label [QC] or [AD] at the very start. Articles 19–20 require advertiser information placed before the opt-out section at the end of the message and allow opting out via a website or social media, via email, and via phone; on receiving a request, the sender must confirm it and stop sending.

The decree now has a draft replacement. From September 8 to 18, 2026, Vietnam's Ministry of Public Security collected comments on a draft decree on fighting spam text messages, spam email, and spam calls, written to replace Decree 91/2020 (Bộ Công an, 2026). As of early December 2026, the new decree had not been issued. Before you rely on these rules, check the regulation currently in force on the Vietnamese Government's official web portal.

**Table 3.** Comparison of the main requirements

| Criterion | CAN-SPAM (US) | ePrivacy + GDPR (EU) | Gmail (since 2/2024) | Decree 91/2020 (Vietnam) |
| --- | --- | --- | --- | --- |
| Model | opt-out | opt-in, existing-customer exception | no consent rule; spam rate is assessed | opt-in |
| Identifying the message | must be identified as an ad | – | – | [QC]/[AD] label at start of subject line |
| Opting out | honored within 10 business days | withdrawing as easy as consenting | one-click unsubscribe (> 5,000 emails/day) | 3 channels; stop sending on request |
| Enforcement | up to $53,088 per email | under national law and the GDPR | spam filtering, rejected mail | under administrative penalty rules |

This article is not legal advice; it only summarizes the original texts.

## 7. Fact-check box: commonly quoted email figures

**Table 4.** Quick lookup of where the numbers come from

| Circulating figure | Verifiable source | How to use it |
| --- | --- | --- |
| "Email returns $42 for every $1" (4,200%) | £42.24 per £1, survey of 197 UK marketers, January 2019 (DMA, 2019) | state the currency, year, and method |
| "Over 4 billion email users," "nearly 320 billion emails a day" | 4,147 million users; 319.6 billion emails a day, 2021 (The Radicati Group, 2021) | use it, with the year |
| "Personalization: +46% opens, +27% CTR" | no original source found; Experian (2014): +29% opens, +41% clicks, method not described | don't treat as fact |
| "47% open emails because of the subject line" | no original source found | don't use |
| "Standard complaint rate 0.01% (1/1,000)" | 1/1,000 = 0.1%; Gmail: below 0.10%, avoid 0.30% | use the Gmail thresholds |
| "ROI 400%" on $800 revenue and $200 cost | 300% on a profit basis; lower still once you count cost of goods and a holdout | state the formula |

## 8. Checklist for measuring email correctly at a small business

1. Keep a random holdout group (for example 5–10% of the list, a level this article suggests) that receives no email for a period of time, and compare revenue between the two groups to get incremental revenue.
2. Report ROI on incremental profit, and state the denominator of every metric.
3. Treat open rate as a diagnostic metric; your KPIs are clicks, conversions, incremental revenue, unsubscribes, and spam rate.
4. Calculate the sample size before an A/B test; with a small list, test high-frequency metrics and repeat.
5. Compliance: prior consent (EU, Vietnam), [QC]/[AD] label (Vietnam), one-click unsubscribe and SPF, DKIM, and DMARC authentication (Gmail).

```mermaid
flowchart TB
    A[Email list] --> B[Random split]
    B --> C[Group that gets email]
    B --> D[Holdout group]
    C --> E[Compare revenue and profit]
    D --> E
    E --> F[Incremental ROI]
```

With a list of a few thousand people, a 5–10% holdout holds only a few hundred, so one month's revenue difference usually won't be statistically significant. The practical approach is to keep the same holdout group across many campaigns and pool the results by quarter, accepting that the number is only an estimate with a wide confidence interval. An estimate with a wide confidence interval still beats a falsely precise number from an attribution report.

## 9. Frequently asked questions

**How many times a week should you send marketing email?** There is no general, research-backed number. The evidence shows that sending too often does more harm than sending too rarely (Drèze & Bonfrer, 2008) and that the optimal level depends on the business (Zhang et al., 2017). Start at whatever pace you have content worth sending for, then test frequency as described in section 5.

**What is a good open rate?** After Apple MPP, comparing open rates across companies or across years means little. Track the open-rate trend for your own list to spot delivery problems, and judge campaigns by clicks, conversions, and incremental revenue.

**What do you need to send marketing email in Vietnam?** Under Decree 91/2020/ND-CP: the recipient's prior consent, a [QC] or [AD] label at the start of the subject line, advertiser information and an opt-out section at the end of the message, and stopping sends once you receive an opt-out request (Chính phủ, 2020). The replacement decree is still a draft (Bộ Công an, 2026), so check the regulation in force before you send.

## 10. Conclusion

"$42 for every $1" is a real figure, but it is a self-reported £42.24 from a small UK survey in 2019. Personalization has a measurable effect in experiments, but it is smaller than the numbers that circulate, and it has a downside. Apple MPP distorts open rates, and the other metrics need consistent denominators. Email is still worth doing. How much it is worth to your business is something you have to measure on your own list. The first step is to split off a random 5–10% of your list as a holdout before your next campaign, keep that group across several sends, and compare revenue after a quarter. [Article 05](/en/blog/assess-for-success-marketing-analytics-and-measurement/) extends this to attribution, marketing mix modeling, and ROAS.

## References

Ansari, A., & Mela, C. F. (2003). E-customization. *Journal of Marketing Research, 40*(2), 131–145. https://doi.org/10.1509/jmkr.40.2.131.19224

Apple. (2021, June 7). *Apple advances its privacy leadership with iOS 15, iPadOS 15, macOS Monterey, and watchOS 8* [Press release]. https://www.apple.com/newsroom/2021/06/apple-advances-its-privacy-leadership-with-ios-15-ipados-15-macos-monterey-and-watchos-8/

Bộ Công an. (2026). *Hồ sơ dự thảo Nghị định chống tin nhắn rác, thư điện tử rác, cuộc gọi rác* [Draft decree on fighting spam text messages, spam email, and spam calls; Ministry of Public Security of Vietnam]. https://mps.gov.vn/chinh-sach-phap-luat/lay-y-kien-du-thao/ho-so-du-thao-nghi-dinh-chong-tin-nhan-rac-thu-dien-tu-rac-cuoc-goi-rac-1788835270

Bonfrer, A., & Drèze, X. (2009). Real-time evaluation of e-mail campaign performance. *Marketing Science, 28*(2), 251–263. https://doi.org/10.1287/mksc.1080.0393

Chính phủ. (2020). *Nghị định số 91/2020/NĐ-CP ngày 14 tháng 8 năm 2020 về chống tin nhắn rác, thư điện tử rác, cuộc gọi rác* [Decree No. 91/2020/ND-CP of August 14, 2020, on fighting spam text messages, spam email, and spam calls; Government of Vietnam]. https://www.qtsc.com.vn/uploads/files/2020/09/07/91_2020_ND-CP.pdf

Data & Marketing Association. (2019). *Marketer email tracker 2019* [Report, in partnership with dotdigital]. Archived at http://web.archive.org/web/20260109175558/https://dma.org.uk/uploads/misc/marketers-email-tracker-2019.pdf

Directive 2002/58/EC of the European Parliament and of the Council of 12 July 2002 concerning the processing of personal data and the protection of privacy in the electronic communications sector. (2002). *Official Journal of the European Communities, L 201*, 37–47. https://eur-lex.europa.eu/eli/dir/2002/58/oj

Drèze, X., & Bonfrer, A. (2008). An empirical investigation of the impact of communication timing on customer equity. *Journal of Interactive Marketing, 22*(1), 36–50. https://doi.org/10.1002/dir.20103

Experian Marketing Services. (2014, February 5). *Experian Marketing Services study finds personalized emails generate six times higher transaction rates* [Press release]. https://www.experianplc.com/media/latest-news/2014/experian-marketing-services-study-finds-personalized-emails-generate-six/

Federal Trade Commission. (2023). *CAN-SPAM Act: A compliance guide for business*. https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business

Goic, M., Rojas, A., & Saavedra, I. (2021). The effectiveness of triggered email marketing in addressing browse abandonments. *Journal of Interactive Marketing, 55*(1), 118–145. https://doi.org/10.1016/j.intmar.2021.02.002

Google. (n.d.). *Email sender guidelines*. Google Workspace Admin Help. Retrieved November 11, 2026, from https://support.google.com/a/answer/81126

Hartemo, M. (2016). Email marketing in the era of the empowered consumer. *Journal of Research in Interactive Marketing, 10*(3), 212–230. https://doi.org/10.1108/JRIM-06-2015-0040

Kohavi, R., Tang, D., & Xu, Y. (2020). *Trustworthy online controlled experiments: A practical guide to A/B testing*. Cambridge University Press. https://doi.org/10.1017/9781108653985

Kumar, V., Zhang, X., & Luo, A. (2014). Modeling customer opt-in and opt-out in a permission-based marketing context. *Journal of Marketing Research, 51*(4), 403–419. https://doi.org/10.1509/jmr.13.0169

Lewis, R. A., & Rao, J. M. (2015). The unfavorable economics of measuring the returns to advertising. *The Quarterly Journal of Economics, 130*(4), 1941–1973. https://doi.org/10.1093/qje/qjv023

Regulation (EU) 2016/679 of the European Parliament and of the Council of 27 April 2016 (General Data Protection Regulation). (2016). *Official Journal of the European Union, L 119*, 1–88. https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32016R0679

Sahni, N. S., Wheeler, S. C., & Chintagunta, P. (2018). Personalization in email marketing: The role of noninformative advertising content. *Marketing Science, 37*(2), 236–258. https://doi.org/10.1287/mksc.2017.1066

Sahni, N. S., Zou, D., & Chintagunta, P. K. (2017). Do targeted discount offers serve as advertising? Evidence from 70 field experiments. *Management Science, 63*(8), 2688–2705. https://doi.org/10.1287/mnsc.2016.2450

The Radicati Group. (2021). *Email statistics report, 2021–2025: Executive summary*. Archived at http://web.archive.org/web/20260420034607/https://www.radicati.com/wp/wp-content/uploads/2020/12/Email-Statistics-Report-2021-2025-Executive-Summary.pdf

Wattal, S., Telang, R., Mukhopadhyay, T., & Boatwright, P. (2012). What's in a "name"? Impact of use of customer information in e-mail advertisements. *Information Systems Research, 23*(3, Part 1), 679–697. https://doi.org/10.1287/isre.1110.0384

Zhang, X., Kumar, V., & Cosguner, K. (2017). Dynamically managing a profitable email marketing program. *Journal of Marketing Research, 54*(6), 851–866. https://doi.org/10.1509/jmr.16.0210
