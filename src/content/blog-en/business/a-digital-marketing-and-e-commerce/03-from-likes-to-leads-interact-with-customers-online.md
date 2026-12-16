---
title: >-
  Do Likes Turn Into Sales? The Evidence on Social Media, Influencers, and
  Retargeting
type: article
tags:
  - article
  - business
  - social-media-marketing
  - influencer-marketing
  - retargeting
section: Business
folder: Business / A - Digital Marketing and E-commerce
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Kinh doanh/BV - 03 - From Likes to Leads -
  Interact with Customers Online (EN).md
url: /en/blog/from-likes-to-leads-interact-with-customers-online/
topic: business
updated: '2026-11-30'
date: '2026-11-30'
status: draft
order: 3
lang: en
translationUrl: /blog/from-likes-to-leads-interact-with-customers-online/
translationTitle: >-
  Like có ra đơn hàng không? Bằng chứng về social media, influencer và
  retargeting
description: >-
  Earned, owned, and paid media, influencers, and retargeting: what research
  says about social media and sales, and how to measure lift with holdouts.
isIndex: false
---
Social media marketing works through three kinds of media, earned, owned, and paid, and involves five main jobs: setting strategy, scheduling posts, listening and engaging, measuring, and running paid ads. Empirical research shows the three kinds of media don't work the same way: earned media moves sales (Stephen & Galak, 2012), while a brand's own posts raise awareness and satisfaction but not purchase intent (Colicev et al., 2018). Likes are usually a symptom of goodwill that already exists, not something that creates it (John et al., 2017). And ads that show people the exact product they just viewed perform worse, on average, than generic brand ads (Lambrecht & Tucker, 2013). This article is for social media managers and small business owners. It grades common advice on an A–F evidence scale and shows how to measure incremental impact with a control group.

<div class="callout callout-note">
<p class="callout-title">Quick summary</p>

- **Earned, owned, and paid** media serve different goals; owned content doesn't create purchase intent on its own.
- **Likes and followers** are intermediate signals; likes only show clear behavioral value when the business activates them with paid ads.
- **Influencers**: the "$5.78 for every $1" figure is earned media value, not revenue; a higher engagement rate on small accounts says nothing about cost.
- **Retargeting** can work when measured properly, but personalizing too early or for too long can backfire.
- **Measurement**: use a control group (holdout, ghost ads), not CTR or last-click, for big budget decisions.

</div>

## 1. What social media marketing is: three kinds of media and five pillars

Social media marketing means using social networks to build a brand, interact with customers, and sell. The content a brand has on social media usually falls into three buckets. **Owned media** are channels the business owns and controls: a Facebook page, an Instagram account, a YouTube channel, a blog. **Paid media** are placements the business buys: ads, boosted posts, paid influencers. **Earned media** is attention the business doesn't pay for directly: customers sharing, commenting, reviewing, press coverage. A big part of earned media is user-generated content (UGC) and electronic word of mouth (eWOM).

Earned media isn't necessarily positive. A one-star review or a wave of critical comments is earned media too, and its emotional direction (valence) also shapes how customers see the brand (Colicev et al., 2018). So the accurate definition is "unpaid attention," not "positive attention."

Social media work is usually split into five pillars: **strategy** (choosing goals, audiences, platforms), **planning and publishing** (scheduling and posting content), **listening and engagement** (tracking what people say and responding), **analytics and reporting** (measuring and reporting), and **paid social media** (paid ads). This is a to-do list. It isn't a theory of how customers make decisions. The diagram below maps the five jobs onto the familiar marketing funnel; as the [article on the marketing funnel](/en/blog/foundations-of-digital-marketing-and-e-commerce/) explains, the funnel is a descriptive model, not a law of psychology.

```mermaid
flowchart TB
    S["1. Strategy<br/>goals, audiences, platforms"] --> P["2. Planning & publishing<br/>schedule, formats"]
    S --> PD["5. Paid social"]
    P --> A["Awareness"]
    P --> E["3. Listening & engagement"]
    PD -.-> A
    A --> C["Consideration"]
    E -.-> C
    C --> V["Conversion"]
    PD -.-> V
    V --> L["Loyalty"]
    E -.-> L
    L --> M["4. Analytics & reporting"]
    M -.->|"adjust strategy"| S
```

Social media guides tend to explain *what to do* in great detail but say little about *how to tell whether it worked*. Lamberton and Stephen's (2016) review of 15 years of research on digital, social media, and mobile marketing points to a gap between the questions academics ask and the ones practitioners need answered; Appel et al. (2020) list many open research directions on the future of social media in marketing. So here, every piece of advice gets two questions: has any study tested it, and how strong was that study's design?

## 2. How to read marketing evidence: a six-level scale

Not every study can answer "does A cause B?" Table 1 is the six-level scale this article uses to grade each recommendation. It's an interpretive scale for reading this article, not an official standard.

**Table 1.** The six evidence levels used in this article

| Level | Design | What it can answer | Examples in this article |
| --- | --- | --- | --- |
| A | Randomized experiment (field or lab) with a control group | Causal effects within the experiment's setting | Mochon et al. (2017); Lambrecht and Tucker (2013); Johnson et al. (2017) |
| B | Time-series or panel data with a model that handles two-way relationships (VAR) | Dynamic effects over time, close to causal | Stephen and Galak (2012); Colicev et al. (2018) |
| C | Correlational observation on large datasets | Which features go with which outcomes | de Vries et al. (2012); Lee et al. (2018) |
| D | Self-report surveys | What people say they do, and why | Hennig-Thurau et al. (2004) |
| E | Industry figures, gray literature, practice-oriented papers | Market descriptions, experience | Influencer Marketing Hub (2020) |
| F | No citable source | Nothing | "Rule of seven" |

Meta-analysis sits apart: it pools many studies, so its reliability depends on the quality of the studies inside it. Babić Rosario et al.'s (2016) meta-analysis of eWOM mostly pools observational data, so its conclusions are strong on breadth but still correlational.

<div class="callout callout-note">
<p class="callout-title">A control group in marketing works like one in the lab</p>

A biology experiment testing how drought affects plants keeps a group of normally watered plants as a control, and repeats the trial several times. Ad measurement follows the same logic: a randomly chosen group of users does **not** see the ad (a holdout), and the effect is the difference between the two groups. Ghost ads (Johnson et al., 2017) are a cheaper way to do this. See also [statistical hypothesis testing](/en/blog/kiem-dinh-gia-thiet-thong-ke-trong-nghien-cuu-sinh-hoc/).

</div>

<div class="callout callout-warning">
<p class="callout-title">Correlation is not causation</p>

"Posts with more likes sell better" is a correlation. Likes might raise sales, or people who already like the brand might both like and buy. John et al. (2017) show the second case is more common (Section 8).

</div>

The biggest problem with observational ad data is selection bias: platforms target ads at people who were already likely to buy, so comparing people who saw an ad with people who didn't inflates the effect. Gordon et al. (2019) compared the results of large field experiments at Facebook with common observational methods and found that the observational methods often failed to recover the effect measured by the experiments.

## 3. Strategy: earned, owned, and paid have different effects

The most common strategic advice is "use all three kinds of media, with organic as the foundation." The real question is which metric each one moves.

### 3.1. Earned media and sales

Stephen and Galak (2012) used 14 months of daily data from a microlending marketplace and a VAR model. Both traditional earned media (press) and social earned media (blogs, online communities) affected sales. Each press article had a bigger effect than each social media post, but social earned media showed up far more often, so after adjusting for frequency, its sales elasticity was larger. Social earned media also drew press coverage.

Trusov et al. (2009) studied a social networking site and found that word-of-mouth (WOM) referrals had a longer carryover and a substantially higher elasticity than traditional marketing. Note that the outcome there is new member sign-ups, not sales.

The meta-analysis by Babić Rosario et al. (2016) pools 96 studies, with 1,532 effect sizes across 40 platforms. The average correlation between eWOM and sales is positive but small (0.091). The volume of eWOM matters more than whether it's positive or negative (valence); negative eWOM isn't always harmful, but it is when opinions are highly dispersed.

### 3.2. Owned media and mindset metrics

Colicev et al. (2018) tracked 45 brands in 21 industries with daily data and a VAR model. Fan following improved all three metrics: awareness, purchase intent, and satisfaction. But looked at separately, owned social media (posts the brand publishes itself) raised awareness and satisfaction **without raising purchase intent**, except for some groups of brands (utilitarian, high-involvement, high-reputation brands). Earned social media volume affected awareness and purchase intent.

Kumar et al. (2016) measured firm-generated content and found it had a positive effect on spending, cross-buying, and customer profitability, after controlling for TV and email; owned content also worked synergistically with those two channels.

### 3.3. When UGC backfires

Encouraging customers to post product photos is a popular way to generate earned media. Across five experiments, Grewal et al. (2019) show that when consumers post about a product as a way of signaling identity, **the poster's own** intention to buy related products can drop. That's no reason to abandon UGC, but it is a reason not to treat the number of customer posts as your only yardstick.

**Table 2.** Which metrics each kind of media moves (based on the studies in this section)

| Media type | Awareness | Purchase intent | Satisfaction | Sales / growth |
| --- | --- | --- | --- | --- |
| Earned social | Up (Colicev et al., 2018) | Up (Colicev et al., 2018) | Shaped by valence (Colicev et al., 2018) | Up; large elasticity after frequency adjustment (Stephen & Galak, 2012) |
| Owned social | Up (Colicev et al., 2018) | No increase, except for some brand types (Colicev et al., 2018) | Up (Colicev et al., 2018) | Firm-generated content raises spending and profitability (Kumar et al., 2016) |
| WOM referral | – | – | – | More new sign-ups, long carryover (Trusov et al., 2009) |
| Paid | See Section 9 | See Section 9 | – | Depends on stage and measurement |

So "use all three kinds of media" has support, as long as each one gets its own KPI. Measure owned content by awareness and satisfaction. Measure earned media by volume. Purchase decisions need an extra push from paid or earned media.

## 4. Planning and publishing: posting time, placement, and frequency

### 4.1. The best time to post

"Golden hour" charts, early morning, lunchtime, after work, get shared widely but rarely come with a method. Kanuri et al. (2018) approach the question through the theory of circadian rhythms in information processing. Using 366 days of Facebook data from a top-50 US newspaper, they found that time of day, content type, and targeted content advertising all affected link clicks. Applying the authors' scheduling algorithm to a holdout sample could raise gross profit by at least 8%.

In other words, the "best time" changes with content type and audience. A more useful exercise is to see which of your own posts do well at which times, and with which content types. Generic timing charts sit at level E or F.

Here's a practical way to do it with a small account. Export a few months of post data (posting time, content type, reach, clicks), group by "time slot × content type" rather than by time slot alone, and compare clicks per thousand reach. A common mistake is comparing total likes across time slots: whichever slot has more posts, or carries content types that naturally attract more interaction, will win without telling you anything about timing. To be more confident, rotate posting times for the same content type over a few weeks, so the posting time is the only thing that changes. Even then, the result only holds for your channel at that moment, because platform distribution algorithms change all the time.

### 4.2. Post placement

de Vries et al. (2012) found that posts pinned to the top of a fan page were more popular. The result reflects Facebook in 2012; the way platforms distribute posts has changed a lot since then.

### 4.3. Frequency and the "rule of seven"

The "rule of seven" says customers need to see a message about seven times before they act. It's widely repeated, but there's no original study to cite, so it gets an F. The question of how many exposures are enough has been debated in academia for a long time: in 1972 Krugman published "Why three exposures may be enough" in the *Journal of Advertising Research*, and by 2015 there was a whole meta-analysis devoted to effective frequency (Schmidt & Eisend, 2015). If one number worked for every case, nobody would have needed a meta-analysis. Repetition effects are real, but they saturate at some point, and where that point is depends on the conditions.

### 4.4. Real-time marketing

For real-time marketing (jumping on trends, reacting to events), the search behind this article didn't turn up any peer-reviewed study strong enough to rely on. For now, treat it as industry experience.

## 5. Engagement: what content gets likes, comments, and shares?

Engagement means the ways users interact with a post: likes, comments, shares, saves, clicks. Three large studies show which content features go with higher engagement.

de Vries et al. (2012) analyzed 355 posts from 11 international brands across 6 product categories. **Vivid** posts (with images or video) and **interactive** posts (with questions or polls) got more likes; question posts got more comments. A higher share of positive comments went with more likes, and likes and comments had different drivers.

Lee et al. (2018) analyzed 106,316 Facebook messages from 782 companies, coding content with Amazon Mechanical Turk workers and natural language processing, and correcting for the fact that Facebook doesn't distribute posts randomly. Content that expresses **brand personality** (humor, emotion) went with higher engagement. Purely informational content (prices, promotions) on its own went with lower engagement, but higher engagement when combined with brand personality; deals and promotions drove click-through.

Berger and Milkman (2012) looked at every *New York Times* article over three months. Positive content was shared more than negative content, but the stronger factor was emotional arousal: awe, anger, and anxiety spread more than sadness. The authors added experiments to test the causal link.

Why do consumers create eWOM? Hennig-Thurau et al.'s (2004) survey of about 2,000 users of opinion platforms found these motives: a desire for social interaction, economic incentives, concern for other consumers, and self-enhancement. eWOM creators can be grouped by motive.

**Table 3.** Content features and types of engagement

| Feature | Likes | Comments | Shares | Clicks |
| --- | --- | --- | --- | --- |
| Images, video (vivid) | Up (de Vries et al., 2012) | – | – | – |
| Questions, polls (interactive) | – | Up (de Vries et al., 2012) | – | – |
| Brand personality: humor, emotion | Up (Lee et al., 2018) | Up | Up | – |
| Price or deal on its own | Down | Down | Down | Up (Lee et al., 2018) |
| High arousal (awe, anger, anxiety) | – | – | Up (Berger & Milkman, 2012) | – |

Three things you can act on right away. Pair promotional posts with entertaining or emotional content instead of running them alone. If you want comments, ask a question. If you want shares, you need strong emotion.

<div class="callout callout-example">
<p class="callout-title">Applying this to an online pottery shop</p>

A standalone post saying "20% off bowl sets this week" is purely informational content: according to Lee et al. (2018), posts like this tend to get clicks but few likes and shares. Put the same deal in a short video showing a firing that failed three times before one good batch came out, with the question "Celadon glaze or brown glaze?", and you've combined brand personality, emotion, and interactivity. Nothing guarantees the second post sells more; these studies measured engagement, not sales. The way to find out is to compare both post types on the same bottom-line metric (orders using a discount code unique to each post).

</div>

Keep two limits in mind when reading these three studies. First, they're level C: they show which features go with engagement, not necessarily which features cause it, except for Berger and Milkman's (2012) follow-up experiments. Second, engagement isn't sales; Section 8 shows how wide that gap is. The eWOM motives from Hennig-Thurau et al. (2004) also suggest something practical: people share because they want to help others or to present themselves well, so content that's useful, or that makes the sharer "look knowledgeable," has a reason to spread. Economic incentives (referral codes, gifts) are a separate motive; you can use them, but measure them separately.

## 6. Influencer marketing: are small accounts better than big ones?

### 6.1. The "$5.78 for every $1" figure

This number is often quoted as the ROI of influencer marketing. It comes from *The State of Influencer Marketing 2020* by Influencer Marketing Hub (2020), which surveyed about 4,000 people. The report describes it as the average **earned media value** per $1 spent on influencers, for 2019, up from $5.20. Earned media value is an estimated media value (usually converting impressions and interactions into what you'd hypothetically have paid for the same exposure in ads), not revenue or profit. Calling it ROI misreads the metric.

### 6.2. Engagement rate by account size

Engagement rate is usually total interactions divided by follower count. The Influencer Marketing Hub (2020) report puts Instagram engagement at 7.2% for nano-influencers (under 1,000 followers) and 1.1% for mega-influencers (over 100,000 followers). Another pair of numbers often cited is 3.86% for micro and 1.21% for mega, but this article couldn't trace the original report behind that pair; the sites that repeat it attribute it to different sources with different follower thresholds.

Whichever numbers are right, a higher engagement rate on small accounts doesn't mean they're more effective. As the denominator (followers) grows, the rate naturally falls, and the metric ignores cost.

### 6.3. The evidence once cost is included

Leung et al. (2022) evaluate influencer effectiveness with cost taken into account, framed as engagement elasticity and built on a sender–receiver–message model of communication. Content originality, **follower count**, and sponsor salience increase effectiveness; posts announcing new products decrease it. The influencer's activity level, follower–brand fit, and post positivity have inverted-U effects: they help up to a point and then hurt.

Hughes et al. (2019) used data from real sponsored blogging campaigns and found that the effects of blogger expertise, hedonic content, and incentives depend on the platform (blog or Facebook) and the campaign goal (awareness or trial). Incentives increased engagement on blogs but decreased it on Facebook.

For TikTok, Haenlein et al. (2020) describe how Instagram and TikTok work and offer management advice. It's a practice-oriented paper, not causal evidence.

**Table 4.** Commonly cited influencer numbers and what they actually measure

| Number | Source | What it really is |
| --- | --- | --- |
| $5.78 for every $1 | Influencer Marketing Hub (2020), for 2019 | Estimated earned media value, not revenue |
| Nano 7.2% vs. mega 1.1% (Instagram) | Influencer Marketing Hub (2020) | Interactions / followers; ignores cost |
| Micro 3.86% vs. mega 1.21% | Original report not traced | Thresholds and method unknown |
| Market of about $9.7 billion (2020) | Influencer Marketing Hub (2020) | Industry report estimate |

A common mistake in influencer campaign reports is to add up the earned media value of the posts, divide by the cost, and call the result "5x ROI." That number only tells you how much the campaign's exposure would have cost as ads, using a conversion table the measurer picked. It doesn't answer the question the boss is really asking: how much extra did the campaign sell? To answer that, each influencer needs a unique discount code or link, and ideally a group of markets where the campaign doesn't run, for comparison.

So "pick small influencers for engagement, big ones for reach" oversimplifies. Choose by fit, originality, platform, and goal, then measure cost per incremental result.

## 7. Social listening and accessibility

### 7.1. Social listening

Social listening means tracking and analyzing what people say about a brand, its competitors, and its industry on social media. Netzer et al. (2012) combined text mining with semantic network analysis to turn user-generated content into market-structure maps, tested it in two industries (sedans and diabetes drugs), and compared the results with sales data and traditional surveys. That's the academic basis for social listening's goal of "understanding competitors."

Schweidel and Moe (2014) jointly model sentiment and venue format (blogs, forums, microblogs). Measured sentiment depends on where you listen: listening to only one channel, or pooling channels while ignoring their differences, can produce a biased metric. The authors' adjusted measure led movements in stock prices and brand-tracking results. To compare sentiment over time, you need to hold the channel mix constant.

An example: last month, 70% of brand mentions came from a review forum; this month, a viral video means 60% of mentions come from short TikTok comments. A drop in overall sentiment doesn't necessarily mean customers are more disappointed; it may just be that people writing short comments sound different from people writing long reviews. The fix: report sentiment separately for each channel group, and only pool them with fixed weights.

Listening data feeds straight back into the content work in Section 5, because it tells you what customers say, which words they use, and when. There's one more thing content teams often overlook: can people actually read what you post?

### 7.2. Color contrast under WCAG 2.2

Images and graphics on social media need to be readable for people with low vision. WCAG 2.2 (World Wide Web Consortium [W3C], 2024) defines the contrast ratio as $(L_1 + 0.05) / (L_2 + 0.05)$, where $L_1$ is the relative luminance of the lighter color and $L_2$ that of the darker one; ratios range from 1:1 to 21:1. Level AA requires 4.5:1 for normal text and 3:1 for large text (18 pt and up, or 14 pt bold); logos and decorative text are exempt. The threshold is hard: 4.499:1 still fails. Why 4.5? 3:1 is the minimum for normal vision, multiplied by 1.5 to compensate for the contrast loss equivalent to roughly 20/40 vision.

```python
def relative_luminance(hex_color):
    """WCAG 2.2 relative luminance for an sRGB color given as '#RRGGBB'."""
    hex_color = hex_color.lstrip("#")
    channels = [int(hex_color[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    linear = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
              for c in channels]
    r, g, b = linear
    return 0.2126 * r + 0.7152 * g + 0.0722 * b

def contrast_ratio(fg, bg="#FFFFFF"):
    l1, l2 = sorted([relative_luminance(fg), relative_luminance(bg)], reverse=True)
    return (l1 + 0.05) / (l2 + 0.05)

for name, color in [("Red", "#FF0000"), ("Green", "#00FF00"),
                    ("Blue", "#0000FF"), ("Black", "#000000")]:
    r = contrast_ratio(color)
    print(f"{name:6s} {color}  {r:5.2f}:1  "
          f"normal text AA: {'pass' if r >= 4.5 else 'fail'}  "
          f"large text AA: {'pass' if r >= 3 else 'fail'}")
# Red    #FF0000   4.00:1  normal text AA: fail  large text AA: pass
# Green  #00FF00   1.37:1  normal text AA: fail  large text AA: fail
# Blue   #0000FF   8.59:1  normal text AA: pass  large text AA: pass
# Black  #000000  21.00:1  normal text AA: pass  large text AA: pass
```

![Contrast ratios of four pure sRGB colors on a white background, computed with the WCAG 2.2 formula](/vault-assets/bv-03-from-likes-to-leads-interact-with-cus-1-en-7ad4721b.webp)
*Figure 1. Contrast ratios of four pure sRGB colors on a white background, computed with the WCAG 2.2 formula.*

Pure red on white fails 4.5:1 for normal text but passes 3:1 for large text. Beyond contrast, other accessibility practices still apply: alt text for images, captions for video, capitalizing the first letter of each word in hashtags (#SocialMediaTips) so screen readers read them correctly, and going easy on emoji.

## 8. Analytics: what do likes, followers, and NPS measure?

### 8.1. Do likes create goodwill?

Across five experiments and two meta-analyses (total N > 14,000), John et al. (2017) found that attitudes and purchase behavior are predicted by **preexisting** goodwill toward the brand; likes are a symptom, not a cause. Seeing that friends liked a brand even lowered purchase intent compared with learning that those friends genuinely liked the brand.

### 8.2. Are likes worth anything?

Mochon et al. (2017) ran a field experiment with page likes. Likes had a positive causal effect on offline behavior, but only when the business paid to push posts to the people who had liked the page; with organic reach alone, no effect showed up. So followers are more like an audience channel waiting to be activated. The follower count by itself doesn't tell you a campaign succeeded.

### 8.3. NPS

Net Promoter Score (NPS) asks customers "How likely are you to recommend us to a friend?" on a **0–10** scale. People who answer 9–10 are promoters, 7–8 are passives, and 0–6 are detractors; NPS is the percentage of promoters minus the percentage of detractors (Bain & Company, n.d.). Reichheld (2003) introduced the metric in *Harvard Business Review*.

```python
import pandas as pd

scores = pd.Series([10, 9, 9, 8, 7, 7, 6, 5, 10, 3, 9, 8])  # 12 sample responses
promoters = (scores >= 9).mean()
detractors = (scores <= 6).mean()
nps = round((promoters - detractors) * 100)
print(f"Promoters {promoters:.0%}, detractors {detractors:.0%}, NPS = {nps}")
# Promoters 42%, detractors 25%, NPS = 17
```

NPS measures willingness to recommend, which is close to loyalty. Keiningham et al. (2007) used longitudinal data from 21 companies with more than 15,500 interviews and could not replicate the claim that NPS beats other metrics at predicting revenue growth. A deeper look belongs in the [article on loyalty](/en/blog/satisfaction-guaranteed-develop-customer-loyalty-online/).

### 8.4. Social testing

A/B tests and multivariate tests are the right way to compare two versions of an ad or post. The problem is sample size. Lewis and Rao (2015) analyzed 25 advertising field experiments: the median confidence interval for ROI was wider than 100 percentage points; because sales per person vary so much (a coefficient of variation around 10), an informative experiment can need more than 10 million person-weeks.

You can see why with the sample-size formula for comparing two means. Write the coefficient of variation as $CV = \sigma/\mu$ and the lift you want to detect as $\delta$ (as a share of the mean); the number of people per group is roughly $n = 2\,(z_{1-\alpha/2} + z_{1-\beta})^2\,(CV/\delta)^2$.

```python
from scipy.stats import norm

def n_per_group(cv, lift, alpha=0.05, power=0.8):
    """People needed per group to detect a lift (as a share of the mean)
    when individual spending has coefficient of variation cv (SD / mean)."""
    z = norm.ppf(1 - alpha / 2) + norm.ppf(power)
    return 2 * (z * cv / lift) ** 2

for lift in [0.10, 0.05, 0.02, 0.01]:
    print(f"lift {lift:>4.0%}: {n_per_group(cv=10, lift=lift):>12,.0f} per group")
# lift  10%:      156,978 per group
# lift   5%:      627,910 per group
# lift   2%:    3,924,440 per group
# lift   1%:   15,697,759 per group
```

![Sample size per group by the lift to be detected, for three coefficients of variation (illustrative calculation, not real data)](/vault-assets/bv-03-from-likes-to-leads-interact-with-cus-2-en-db617964.webp)
*Figure 2. Sample size per group by the lift to be detected, for three coefficients of variation (illustrative calculation, not real data).*

**Table 5.** Metrics by funnel stage and how they relate to business results

| Stage | Metric | What it measures | Evidence linking it to results |
| --- | --- | --- | --- |
| Awareness | Impressions, reach | How often, and how many people, saw it | Indirect; owned media raises awareness (Colicev et al., 2018) |
| Consideration | Likes, comments, shares, applause rate | Reactions to content | Likes are a symptom (John et al., 2017) |
| Conversion | Clicks, leads, conversions | Actions | Needs a control group to isolate the incremental part (Gordon et al., 2019) |
| Loyalty | NPS, repeat customers | Willingness to recommend, repurchase | NPS doesn't outperform (Keiningham et al., 2007) |

Social media reports usually come in three types: operational (day-to-day running), insight (what we learned), and informative (updates for stakeholders). In insight reports, add the evidence level next to each conclusion.

## 9. Paid social and retargeting: personalization doesn't always win

Retargeting (remarketing) means showing ads to people who have already visited a website or app. Dynamic retargeting shows them the exact product they looked at.

Lambrecht and Tucker (2013) ran a field experiment with an online travel firm. On average, dynamic retargeting was **less effective** than generic brand ads. Once users had visited a review site, meaning their preferences had become specific, dynamic retargeting was no longer worse. The authors explain this with construal level theory: early in the journey, preferences are still abstract, so a very specific ad doesn't fit.

Bleier and Eisenbeiss (2015) ran two large field experiments and two lab experiments. Personalization raised click-through, especially in the early research phase. Highly personalized banners worked best right after a store visit and then declined quickly (overpersonalization); moderately personalized banners held up longer. For view-through, personalization only helped when the ad appeared on a website that matched the viewer's motivation.

Johnson et al. (2017) developed the ghost ads method: logging the people in the control group who *would have* seen the ad. For an online retailer's display retargeting campaign, the ads increased website visits by 17.2% and purchases by 10.5%. Retargeting can work when measured correctly, and measuring with ghost ads costs at least an order of magnitude less than using public service announcement (PSA) ads for the control group.

Li and Kannan (2014) built an individual-level attribution model and tested it in a field study; for some touchpoint patterns, retargeting can **lower** the probability of conversion.

**Table 6.** Retargeting best practices and the evidence

| Advice | Evidence | Verdict |
| --- | --- | --- |
| Personalize as much as possible | Lambrecht and Tucker (2013); Bleier and Eisenbeiss (2015) | Wrong as a blanket rule; depends on stage |
| Cap ad frequency | Overpersonalization (Bleier & Eisenbeiss, 2015) | Sound |
| Exclude past buyers from the list | Logic of avoiding waste; consistent with overpersonalization | Sound |
| Measure with CTR or last-click | Gordon et al. (2019); Johnson et al. (2017) | Not enough; use a holdout |
| Lookalike audiences | No peer-reviewed study found | Level F, test it yourself |
| "Best format by objective" charts | No source yet | Level F |

Technically, retargeting relies on a pixel (a snippet of code that records website visitors) or a customer list (emails or phone numbers hashed before upload). Both involve personal data, so you need to follow the privacy rules wherever you sell. On pricing, CPC (cost per click) is the price per click, CPM (cost per mille) is the price per thousand impressions, and CPA (cost per acquisition, also called cost per action) is the price per target action, usually a purchase or sign-up. Dynamic remarketing in e-commerce is covered further in the [article on selling online](/en/blog/make-the-sale-build-launch-and-manage-e-commerce-stores/).

## 10. The numbers everyone quotes: where they come from and their limits

**Table 7.** A quick check of popular rules and numbers

| Claim | Source | Level | How to read it |
| --- | --- | --- | --- |
| Rule of seven | No citable source | F | Repetition effects are real, but there's no universal number (Krugman, 1972; Schmidt & Eisend, 2015) |
| Acquiring a new customer costs 5 times more than keeping one | Gallo (2014) says "5 to 25 times," without naming an original study | E | A rule of thumb; Reinartz and Kumar (2000) show long-term customers aren't always more profitable |
| Best time to post | Charts from social media management tools | E–F | Depends on content and audience (Kanuri et al., 2018) |
| Influencers return $5.78 for every $1 | Influencer Marketing Hub (2020) | E | Earned media value for 2019, not ROI |
| Micro 3.86% vs. mega 1.21% | Not traced | F | The IMH 2020 report gives 7.2% vs. 1.1% with different thresholds |
| NPS | Bain & Company (n.d.) | Definition | 0–10 scale |
| 4.5:1 contrast | W3C (2024) | Standard | Correct for normal text at level AA; large text is 3:1 |

## 11. Discussion: an evidence map for the five pillars

![Number of sources or recommendations this article places at each evidence level, by pillar](/vault-assets/bv-03-from-likes-to-leads-interact-with-cus-3-en-01a0ac07.webp)
*Figure 3. Number of sources or recommendations this article places at each evidence level, by pillar.*

The strongest evidence (A–B) clusters in strategy, analytics, and paid social: earned media moves sales, owned and earned media have different effects, likes don't create goodwill on their own, the value of a like depends on paid ads, retargeting depends on stage and degree of personalization, and measuring ads is much harder than most people think. Moderate evidence (C–D) sits in engagement and listening. Weak or missing evidence (E–F) clusters in planning: generic posting times, the rule of seven, real-time marketing.

Big gaps remain: TikTok and short video have only practice-oriented papers so far (Haenlein et al., 2020); none of the studies on this list covers the Vietnamese market; and small businesses lack the scale for experiments with millions of people (Lewis & Rao, 2015).

For small businesses: use engagement as a content signal; for big budget decisions, use a simple holdout, such as turning ads off in one region or for one week and comparing with a control region or week. A minimal process has four steps:

1. Pick a bottom-line metric you can measure daily (orders, sign-ups), not likes.
2. Split the market into comparable groups (provinces, cities, or alternating weeks) and randomly choose which group has ads turned off.
3. Write down before you start: the test period, the smallest lift worth caring about, and how you'll compute the difference.
4. Compare the difference between the two groups before and during the test (difference-in-differences), as described in the [article on search ads](/en/blog/attract-and-engage-customers-with-digital-marketing/).

A small-scale holdout will have a wide confidence interval (Figure 2), so it's good for catching ads that do almost nothing and less good for telling a 2% lift from a 4% one. Experimental design and attribution are covered in more depth in the [article on marketing measurement](/en/blog/assess-for-success-marketing-analytics-and-measurement/).

This article has its own limits. It's a narrative review, not a systematic review: sources were chosen for relevance and journal standing, so it may lean toward US and European research and toward the period when Facebook was the dominant platform. Many studies rely on a single company or setting (one microlending marketplace, one online travel firm, one newspaper), so they shouldn't be generalized into rules for TikTok or for other markets. Some conclusions rely on the published abstracts of the papers; for detailed effect sizes, read the full text. The A–F grading in Figure 3 is this article's own classification, meant as a guide, not an official assessment.

## 12. Conclusion and checklist

1. Use earned, owned, and paid media, but set a separate KPI for each (Colicev et al., 2018).
2. Write content with brand personality; pair price information with emotion (Lee et al., 2018).
3. Choose influencers by fit, originality, and platform, not just follower count (Leung et al., 2022; Hughes et al., 2019).
4. Don't report earned media value as ROI (Influencer Marketing Hub, 2020).
5. Retargeting: cap frequency, dial personalization down over time, measure with a holdout (Lambrecht & Tucker, 2013; Bleier & Eisenbeiss, 2015; Johnson et al., 2017).
6. Check contrast with the WCAG formula (W3C, 2024).
7. Note the evidence level for every "best practice" before it goes into a report.

## Frequently asked questions

**How do earned, owned, and paid media differ?** Owned media are channels you own and control (a page, a channel, a blog), paid media are placements you buy (ads, boosted posts, paid influencers), and earned media is attention you don't pay for directly (shares, reviews, press), even when it's negative. The three move different metrics (Table 2).

**Are micro-influencers more effective?** Small accounts usually have higher engagement rates, partly because the denominator is small. Once cost is included, Leung et al. (2022) find that follower count increases effectiveness, while brand fit has an inverted-U effect. There's no general answer; compare cost per incremental result.

**Does retargeting work?** It can: measured with ghost ads, one retargeting campaign raised purchases by 10.5% (Johnson et al., 2017). But personalizing too early can do worse than generic brand ads (Lambrecht & Tucker, 2013), and highly personalized ads lose effectiveness quickly after a store visit (Bleier & Eisenbeiss, 2015).

**What's the best time to post on Facebook or TikTok?** There's no evidence-backed universal time. The right time depends on content type and audience (Kanuri et al., 2018); find it in your own channel's data using the approach in Section 4.1.

## References

Appel, G., Grewal, L., Hadi, R., & Stephen, A. T. (2020). The future of social media in marketing. *Journal of the Academy of Marketing Science, 48*(1), 79–95. https://doi.org/10.1007/s11747-019-00695-1

Babić Rosario, A., Sotgiu, F., De Valck, K., & Bijmolt, T. H. A. (2016). The effect of electronic word of mouth on sales: A meta-analytic review of platform, product, and metric factors. *Journal of Marketing Research, 53*(3), 297–318. https://doi.org/10.1509/jmr.14.0380

Bain & Company. (n.d.). *Measuring your Net Promoter Score*. Net Promoter System. Retrieved November 11, 2026, from https://www.netpromotersystem.com/about/measuring-your-net-promoter-score/

Berger, J., & Milkman, K. L. (2012). What makes online content viral? *Journal of Marketing Research, 49*(2), 192–205. https://doi.org/10.1509/jmr.10.0353

Bleier, A., & Eisenbeiss, M. (2015). Personalized online advertising effectiveness: The interplay of what, when, and where. *Marketing Science, 34*(5), 669–688. https://doi.org/10.1287/mksc.2015.0930

Colicev, A., Malshe, A., Pauwels, K., & O'Connor, P. (2018). Improving consumer mindset metrics and shareholder value through social media: The different roles of owned and earned media. *Journal of Marketing, 82*(1), 37–56. https://doi.org/10.1509/jm.16.0055

de Vries, L., Gensler, S., & Leeflang, P. S. H. (2012). Popularity of brand posts on brand fan pages: An investigation of the effects of social media marketing. *Journal of Interactive Marketing, 26*(2), 83–91. https://doi.org/10.1016/j.intmar.2012.01.003

Gallo, A. (2014, October 29). The value of keeping the right customers. *Harvard Business Review*. https://hbr.org/2014/10/the-value-of-keeping-the-right-customers

Gordon, B. R., Zettelmeyer, F., Bhargava, N., & Chapsky, D. (2019). A comparison of approaches to advertising measurement: Evidence from big field experiments at Facebook. *Marketing Science, 38*(2), 193–225. https://doi.org/10.1287/mksc.2018.1135

Grewal, L., Stephen, A. T., & Coleman, N. V. (2019). When posting about products on social media backfires: The negative effects of consumer identity signaling on product interest. *Journal of Marketing Research, 56*(2), 197–210. https://doi.org/10.1177/0022243718821960

Haenlein, M., Anadol, E., Farnsworth, T., Hugo, H., Hunichen, J., & Welte, D. (2020). Navigating the new era of influencer marketing: How to be successful on Instagram, TikTok, & Co. *California Management Review, 63*(1), 5–25. https://doi.org/10.1177/0008125620958166

Hennig-Thurau, T., Gwinner, K. P., Walsh, G., & Gremler, D. D. (2004). Electronic word-of-mouth via consumer-opinion platforms: What motivates consumers to articulate themselves on the Internet? *Journal of Interactive Marketing, 18*(1), 38–52. https://doi.org/10.1002/dir.10073

Hughes, C., Swaminathan, V., & Brooks, G. (2019). Driving brand engagement through online social influencers: An empirical investigation of sponsored blogging campaigns. *Journal of Marketing, 83*(5), 78–96. https://doi.org/10.1177/0022242919854374

Influencer Marketing Hub. (2020). *The state of influencer marketing 2020: Benchmark report*. Retrieved November 11, 2026, from https://influencermarketinghub.com/influencer-marketing-benchmark-report-2020/

John, L. K., Emrich, O., Gupta, S., & Norton, M. I. (2017). Does "liking" lead to loving? The impact of joining a brand's social network on marketing outcomes. *Journal of Marketing Research, 54*(1), 144–155. https://doi.org/10.1509/jmr.14.0237

Johnson, G. A., Lewis, R. A., & Nubbemeyer, E. I. (2017). Ghost ads: Improving the economics of measuring online ad effectiveness. *Journal of Marketing Research, 54*(6), 867–884. https://doi.org/10.1509/jmr.15.0297

Kanuri, V. K., Chen, Y., & Sridhar, S. (2018). Scheduling content on social media: Theory, evidence, and application. *Journal of Marketing, 82*(6), 89–108. https://doi.org/10.1177/0022242918805411

Keiningham, T. L., Cooil, B., Andreassen, T. W., & Aksoy, L. (2007). A longitudinal examination of net promoter and firm revenue growth. *Journal of Marketing, 71*(3), 39–51. https://doi.org/10.1509/jmkg.71.3.039

Krugman, H. E. (1972). Why three exposures may be enough. *Journal of Advertising Research, 12*(6), 11–14. https://doi.org/10.1080/00218499.1972.12519370

Kumar, A., Bezawada, R., Rishika, R., Janakiraman, R., & Kannan, P. K. (2016). From social to sale: The effects of firm-generated content in social media on customer behavior. *Journal of Marketing, 80*(1), 7–25. https://doi.org/10.1509/jm.14.0249

Lamberton, C., & Stephen, A. T. (2016). A thematic exploration of digital, social media, and mobile marketing: Research evolution from 2000 to 2015 and an agenda for future inquiry. *Journal of Marketing, 80*(6), 146–172. https://doi.org/10.1509/jm.15.0415

Lambrecht, A., & Tucker, C. (2013). When does retargeting work? Information specificity in online advertising. *Journal of Marketing Research, 50*(5), 561–576. https://doi.org/10.1509/jmr.11.0503

Lee, D., Hosanagar, K., & Nair, H. S. (2018). Advertising content and consumer engagement on social media: Evidence from Facebook. *Management Science, 64*(11), 5105–5131. https://doi.org/10.1287/mnsc.2017.2902

Leung, F. F., Gu, F. F., Li, Y., Zhang, J. Z., & Palmatier, R. W. (2022). Influencer marketing effectiveness. *Journal of Marketing, 86*(6), 93–115. https://doi.org/10.1177/00222429221102889

Lewis, R. A., & Rao, J. M. (2015). The unfavorable economics of measuring the returns to advertising. *The Quarterly Journal of Economics, 130*(4), 1941–1973. https://doi.org/10.1093/qje/qjv023

Li, H. A., & Kannan, P. K. (2014). Attributing conversions in a multichannel online marketing environment: An empirical model and a field experiment. *Journal of Marketing Research, 51*(1), 40–56. https://doi.org/10.1509/jmr.13.0050

Mochon, D., Johnson, K., Schwartz, J., & Ariely, D. (2017). What are likes worth? A Facebook page field experiment. *Journal of Marketing Research, 54*(2), 306–317. https://doi.org/10.1509/jmr.15.0409

Netzer, O., Feldman, R., Goldenberg, J., & Fresko, M. (2012). Mine your own business: Market-structure surveillance through text mining. *Marketing Science, 31*(3), 521–543. https://doi.org/10.1287/mksc.1120.0713

Reichheld, F. F. (2003). The one number you need to grow. *Harvard Business Review, 81*(12). https://hbr.org/2003/12/the-one-number-you-need-to-grow

Reinartz, W. J., & Kumar, V. (2000). On the profitability of long-life customers in a noncontractual setting: An empirical investigation and implications for marketing. *Journal of Marketing, 64*(4), 17–35. https://doi.org/10.1509/jmkg.64.4.17.18077

Schmidt, S., & Eisend, M. (2015). Advertising repetition: A meta-analysis on effective frequency in advertising. *Journal of Advertising, 44*(4), 415–428. https://doi.org/10.1080/00913367.2015.1018460

Schweidel, D. A., & Moe, W. W. (2014). Listening in on social media: A joint model of sentiment and venue format choice. *Journal of Marketing Research, 51*(4), 387–402. https://doi.org/10.1509/jmr.12.0424

Stephen, A. T., & Galak, J. (2012). The effects of traditional and social earned media on sales: A study of a microlending marketplace. *Journal of Marketing Research, 49*(5), 624–639. https://doi.org/10.1509/jmr.09.0401

Trusov, M., Bucklin, R. E., & Pauwels, K. (2009). Effects of word-of-mouth versus traditional marketing: Findings from an internet social networking site. *Journal of Marketing, 73*(5), 90–102. https://doi.org/10.1509/jmkg.73.5.90

World Wide Web Consortium. (2024). *Web Content Accessibility Guidelines (WCAG) 2.2* (W3C Recommendation, December 12, 2024). https://www.w3.org/TR/WCAG22/ ; *Understanding SC 1.4.3: Contrast (Minimum)*. https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html
