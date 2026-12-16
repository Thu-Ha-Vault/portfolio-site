---
title: >-
  Three-Point Estimating and PERT: Formulas, Assumptions, and Estimate
  Confidence
type: article
tags:
  - article
  - business
  - project-management
  - pert
  - estimation
section: Business
folder: Business / B - Project Management
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Kinh doanh/BV - 06 - Capstone - Applying
  Project Management in the Real World (EN).md
url: /en/blog/capstone-applying-project-management-in-the-real-world/
topic: business
updated: '2026-12-01'
date: '2026-12-01'
status: draft
order: 6
lang: en
translationUrl: /blog/capstone-applying-project-management-in-the-real-world/
translationTitle: 'Ước lượng ba điểm và PERT: công thức, giả định và độ tin cậy của ước lượng'
description: >-
  Three-point estimating and PERT: the (o+4m+p)/6 formula, beta assumptions, a
  worked example, Monte Carlo in Python, and hit rate as estimate confidence.
isIndex: false
---
Three-point estimating asks three numbers about each task: an optimistic $o$, a most likely $m$, and a pessimistic $p$. It then computes an expected value with either the triangular formula $(o + m + p)/3$ or the PERT formula $(o + 4m + p)/6$. The resulting $E$ is an expected value under an assumed distribution, not a safe deadline: with $o = 4$, $m = 6$, $p = 48$ hours, simulation shows only about a 58% chance that the task finishes by the PERT $E$. The sections below cover how to keep units straight, how to choose a formula based on evidence, how to run a Monte Carlo simulation so you can report P50 and P80, and how to measure estimate confidence with a hit rate instead of a gut feeling. It's written for project management students, new PMs, and people who work in software or data.

<div class="callout callout-note">
<p class="callout-title">Quick summary</p>

- $E = (o + 4m + p)/6$ and $\sigma \approx (p - o)/6$ are **approximations** for a fairly tightly constrained beta distribution (Grubbs, 1962), not "the most realistic estimate."
- Choosing PERT or triangular matters less than how you get $o$ and $p$: both formulas perform poorly next to percentile-based approximations (Keefer & Bodily, 1983).
- All three numbers must share a unit and measure the same thing: effort (person-hours) is not duration (calendar time).
- To combine tasks, simulate. Don't add up the $E$ values or the $m$ values. Report P50 and P80.
- Subjective estimate ranges tend to be too narrow (Soll & Klayman, 2004; Teigen & Jørgensen, 2005), so confidence should be a measured hit rate.

</div>

## 1. What three-point estimating is: o, m, p, and two formulas

### Three numbers and the shape of a distribution
A single-point estimate only answers "how long will it take?" A three-point estimate also answers "how sure are we?" The estimator gives $o$ (optimistic), the time if everything goes right; $p$ (pessimistic), the time if a lot goes wrong; and $m$ (most likely), the time that comes up most often. Statistically, $o$ and $p$ are the two bounds of a probability distribution. And $m$ is the **mode**, the most frequent value, not the median or the mean (Bruce & Bruce, 2017).

The distinction matters because task durations are usually **right-skewed**. A task can't finish faster than some minimum, but it can run very late. In a right-skewed distribution the usual order is mode < median < mean. The example in section 5 shows this clearly: with $o = 4$, $m = 6$, $p = 48$ hours under a PERT-beta assumption, the mode is 6 hours, the median is about 11.2 hours, and the mean is 12.67 hours. Anyone who reports "$m$" is reporting the smallest of the three measures of center.

The expected value is a probability-weighted average (Bruce & Bruce, 2017). Both formulas below compute or approximate that expected value, and each rests on an assumption about the shape of the distribution. For a refresher on distributions, see random variables and distributions.

### The triangular formula
If you treat task duration as following a **triangular distribution** with lower bound $o$, peak $m$, and upper bound $p$, then the expected value and standard deviation are:

$$E_{tri} = \frac{o + m + p}{3}, \qquad \sigma_{tri} = \sqrt{\frac{o^2 + m^2 + p^2 - om - op - mp}{18}}$$

These are exact formulas for the triangular distribution, not approximations. The standard deviation formula gets mentioned less often, but you'll need it whenever you want to know the spread.

### The PERT (beta) formula
The PERT formula assumes duration follows a **beta distribution** on the interval $[o, p]$ and uses two approximations:

$$E_{PERT} = \frac{o + 4m + p}{6}, \qquad \sigma_{PERT} \approx \frac{p - o}{6}$$

The weight of 4 on $m$ pulls the expected value toward the mode. So when $p$ sits far from $m$, $E_{PERT}$ comes out well below $E_{tri}$. One way to picture the $(p - o)/6$ rule is through the normal distribution, where nearly all the probability lies within ±3σ, so six standard deviations span the whole interval from $o$ to $p$.

For the simulations, this article uses the following parameterization, called PERT-beta for short: $\alpha = 1 + 4(m - o)/(p - o)$ and $\beta = 1 + 4(p - m)/(p - o)$. With these parameters the beta's mean equals $E_{PERT}$ exactly, but its standard deviation usually differs from $(p - o)/6$. This is a modeling choice, not the one true definition of a "PERT distribution."

## 2. Step-by-step calculation: a staff training example

### A hypothetical scenario
A restaurant chain is piloting ordering tablets at two locations. Before the trial run, staff need a training session. This is a hypothetical scenario built to illustrate the method, not data from a real project. The training lead estimates:

- Optimistic: 4 hours (2 hours of training, 1 hour of prep, 1 hour of wrap-up), held on the planned day.
- Most likely: about 6 hours, and the training day may slip 2–3 days because of shift schedules.
- Pessimistic: the session itself still takes about 6 hours, but it could slip by up to a week (about 6 working days, or 7 calendar days).

Copied into a spreadsheet, this easily becomes a row reading "o = 4 hours, m = 6 hours, p = 6 days." Plug those three numbers straight into a formula and the result is meaningless.

### Two common mistakes: units and quantities
The first mistake is **mixing units**: $o$ and $m$ are in hours, $p$ is in days. The second is deeper, and it's **mixing quantities**. $o$ and $m$ measure **effort**, the number of person-hours needed to get the work done. But $p$ measures **schedule delay**, how long the training date gets pushed back. Effort and duration (calendar time from start to finish) answer two different questions. By the training lead's own account, pessimistic effort is still 6 hours; the big uncertainty is in the schedule.

### Four readings and their results
The table below recomputes the numbers under four readings. Readings B and C are two common ways of "fixing the units," taking p = 6 working days and converting it to hours. Readings A and D separate effort from the schedule. Reading D measures the delay in calendar days, so its upper bound is 7 days (one week).

| Reading | o | m | p | Triangular E | PERT E | σ = (p − o)/6 | Beta σ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| A. Effort (p still 6 hours) | 4 hours | 6 hours | 6 hours | 5.33 hours | 5.67 hours | 0.33 hours | 0.28 hours |
| B. p = 6 days × 8 working hours | 4 hours | 6 hours | 48 hours | 19.33 hours | 12.67 hours | 7.33 hours | 6.61 hours |
| C. p = 6 calendar days × 24 hours | 4 hours | 6 hours | 144 hours | 51.33 hours | 28.67 hours | 23.33 hours | 20.16 hours |
| D. Separate: schedule delay | 0 days | 2.5 days | 7 days | 3.17 days | 2.83 days | 1.17 days | 1.30 days |

Code for the table (plain Python, runs as is):

```python
import math

def three_point(o, m, p):
    """Return triangular E, PERT E, σ by the (p − o)/6 rule, and σ of the matching beta."""
    e_tri = (o + m + p) / 3
    e_pert = (o + 4 * m + p) / 6
    sd_rule = (p - o) / 6
    a = 1 + 4 * (m - o) / (p - o)          # beta parameter α
    b = 1 + 4 * (p - m) / (p - o)          # beta parameter β
    sd_beta = (p - o) * math.sqrt(a * b / ((a + b) ** 2 * (a + b + 1)))
    return round(e_tri, 2), round(e_pert, 2), round(sd_rule, 2), round(sd_beta, 2)

readings = {
    "A. effort, p = 6 hours": (4, 6, 6),
    "B. p = 6 days × 8 hours": (4, 6, 48),
    "C. p = 6 days × 24 hours": (4, 6, 144),
    "D. schedule delay (days)": (0, 2.5, 7),
}
for name, (o, m, p) in readings.items():
    print(name, three_point(o, m, p))
# B. p = 6 days × 8 hours (19.33, 12.67, 7.33, 6.61)
```

### Reading the results
When the distribution is strongly skewed, the two formulas diverge a lot. Under reading B, triangular gives 19.33 hours and PERT gives 12.67 hours. Both use exactly the same three numbers, so the gap comes from the assumed shape of the distribution, not from the data.

The $(p - o)/6$ rule can miss the beta's standard deviation in either direction: it's larger under reading B (7.33 vs. 6.61) and smaller under reading D (1.17 vs. 1.30). That's a numerical illustration of the critiques by Grubbs (1962) and by MacCrimmon and Ryavec (1964) covered in section 3.

The most sensible reading is to **split the estimate in two**. Effort is about 4–6 hours, with little uncertainty (reading A). Schedule delay is 0–7 days, with a lot of uncertainty (reading D). A PM needs both: effort to budget person-hours and cost, schedule delay to set the trial-run date.

Readings B and C show that "converting units" isn't enough. Take the same phrase, "slips by up to six working days." Convert by working hours and $E_{PERT}$ is 12.67 hours; convert by calendar hours and it becomes 28.67 hours, more than double. Neither conversion is right. Six days of schedule slip aren't six days of training: for most of that time, staff are serving customers as usual. When changing units makes the result jump twofold, the number is probably measuring a different quantity.

<div class="callout callout-example">
<p class="callout-title">Asking again to split the two estimates</p>

"Just the training session, including prep and wrap-up: how many hours if it goes fast, how many usually, how many if it drags?" → effort 4 / 6 / 6 hours.
"Counting from the planned date, how many days does the session usually slip, and how long in a bad case?" → delay 0 / 2.5 / 7 days.

</div>

## 3. Statistical assumptions and comparative evidence

### When PERT holds
Grubbs (1962) showed that using the PERT mean and variance requires the beta distribution to meet constraints he called "rather restrictive," and that those constraints narrow where the method applies. He also stressed how subjective the estimation problem itself is. MacCrimmon and Ryavec (1964) split activity-level error into three sources: the beta assumption, the assumptions about the standard deviation together with the mean approximation formula, and the inaccuracy of the time estimates themselves. Golenko-Ginzburg (1988) analyzed those assumptions and proposed better ways to estimate the mean and variance.

### Ask for percentiles, not extremes
Moder and Rodgers (1968) found that using the 5th and 95th percentiles works better than the 0% and 100% bounds of classic PERT. The estimates hold up better when the distribution's shape changes, and there's empirical evidence that people estimate these percentiles from experience more accurately. The same study found that a single CPM-style estimate of the mean was slightly biased, while three PERT-style estimates gave an unbiased mean. That's evidence in favor of asking for three points.

### Is triangular or PERT more accurate?
Keefer and Bodily (1983) compared many approximations for estimating the mean and variance of a set of beta distributions. The common ones, PERT and triangular included, performed poorly. An extended Pearson–Tukey three-point approximation, which uses percentiles, did far better. Keefer and Verdini (1993) proposed a new approximation that is orders of magnitude more accurate than the PERT formula when inputs are assessed accurately, and that uses probability points people can assess more reliably. Johnson (1997) argued that the triangular distribution can stand in for the beta in risk analysis, since the difference between the two distribution functions is rarely significant; he proposed estimating triangular parameters from two extreme percentiles and the median.

What this means for practitioners: choosing triangular or PERT matters less than two other questions. Are $o$ and $p$ absolute extremes or percentiles, and are they calibrated against real outcomes? P10 is the level the task beats only about 10% of the time; P90 is the level it exceeds only about 10% of the time. "As fast as possible" has no clear limit, while "1 time in 10" is something an experienced person can picture.

### How real task durations are distributed
Beta and triangular are both convenient assumptions. Trietsch and colleagues (2012) proposed modeling activity times with a Parkinson distribution with a lognormal core, and included validation. This article only points to that proposal and doesn't cite its validation results. One thing to watch: both beta and triangular put a hard upper bound at $p$, while a real task can run past anything anyone imagined. If your log shows actual outcomes regularly exceeding $p$, try a distribution with a longer tail, such as the lognormal.

**Table 1.** Three approximations compared

| Method | Expected value | Standard deviation | What you ask for | Pros | Cons |
| --- | --- | --- | --- | --- | --- |
| Triangular | (o + m + p)/3 | exact formula | absolute bounds, mode | simple, exact under the triangular assumption | mean gets pulled hard by the tail |
| PERT-beta | (o + 4m + p)/6 | ≈ (p − o)/6 | absolute bounds, mode | widely used, weights the mode | restrictive beta assumption; σ can be off |
| Percentile | percentile-weighted formula | from percentiles | P5/P95 or P10/P90, median | more accurate, more reliable answers | requires understanding percentiles |

## 4. Where PERT came from: the Polaris program
PERT was created in the late 1950s for the Polaris Fleet Ballistic Missile program of the U.S. Navy's Special Projects Office (Malcolm et al., 1959). The research project was called the Program Evaluation Research Task. The research and development program was modeled as a network of events. Activity times came from the engineers in charge and were expressed in probabilistic terms.

Clark (1962) later wrote a letter to the journal explaining where the 1959 paper's statements about the distribution of an activity time came from. This history shows two things. The three numbers were created to express engineers' judgment in probabilistic form, so from the start they were subjective estimates, not measurements. And the distributional assumptions needed further explanation right after publication, then came under close analysis over the next few years (Grubbs, 1962; MacCrimmon & Ryavec, 1964).

Around the same time, the critical path method (CPM) was developed independently. The core difference: CPM treats each task's duration as deterministic, while PERT treats it as random. Critical path calculation is covered in [the article on the planning fallacy and the critical path](/en/blog/project-planning-putting-it-all-together/).

## 5. Monte Carlo simulation: E is not a safe deadline

### Method
Monte Carlo simulation draws a large number of random samples from an assumed distribution and counts frequencies. Van Slyke (1963) applied Monte Carlo to PERT networks under less restrictive assumptions and defined the criticality index, the probability that an activity lies on the critical path. Here we draw 100,000 samples from PERT-beta and triangular for reading B, with seed 2026. See also simulation methods.

```python
import numpy as np

rng = np.random.default_rng(2026)
N = 100_000
o, m, p = 4, 6, 48                                   # hours, reading B
a = 1 + 4 * (m - o) / (p - o)
b = 1 + 4 * (p - m) / (p - o)
pert = o + (p - o) * rng.beta(a, b, N)               # PERT-beta
tri = rng.triangular(o, m, p, N)                     # triangular
E = (o + 4 * m + p) / 6
sd = (p - o) / 6

for name, x in (("PERT-beta", pert), ("Triangular", tri)):
    p10, p50, p80, p90 = np.percentile(x, [10, 50, 80, 90])
    print(f"{name}: mean {x.mean():.2f}, P10 {p10:.1f}, P50 {p50:.1f}, "
          f"P80 {p80:.1f}, P90 {p90:.1f}; P(≤m) {np.mean(x <= m):.0%}, "
          f"P(≤E) {np.mean(x <= E):.0%}, P(≤E+σ) {np.mean(x <= E + sd):.0%}")

serial = (o + (p - o) * rng.beta(a, b, (N, 10))).sum(axis=1)
merge = (o + (p - o) * rng.beta(a, b, (N, 3))).max(axis=1)
print(f"10 tasks in sequence: mean {serial.mean():.1f}, min {serial.min():.1f}, "
      f"P(≤60) {np.mean(serial <= 60):.0%}")
print(f"3 tasks merging: mean {merge.mean():.1f}, P(all 3 ≤ E) {np.mean(merge <= E):.0%}")
```

### Results for a single task

| Distribution | Mean | P10 | P50 | P80 | P90 | P(≤ m = 6) | P(≤ PERT E = 12.67) | P(≤ E + σ = 20) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| PERT-beta | 12.67 | 5.5 | 11.2 | 18.0 | 22.1 | 14% | 58% | 86% |
| Triangular | 19.30 | 7.2 | 17.5 | 28.7 | 34.4 | 5% | 33% | 58% |

![PERT-beta and triangular densities for o = 4, m = 6, p = 48 hours (simulated, seed 2026)](/vault-assets/bv-06-capstone-applying-project-management-1-en-5a4fc819.webp)
*Figure 1. PERT-beta and triangular densities for o = 4, m = 6, p = 48 hours (simulated, seed 2026).*

![S-curve (CDF): probability of finishing by m, E, and E + σ](/vault-assets/bv-06-capstone-applying-project-management-2-en-3e2c473c.webp)
*Figure 2. S-curve (CDF): probability of finishing by m, E, and E + σ.*

Reporting "6 hours" (the mode) to your manager corresponds to roughly a 14% chance of finishing on time. Reporting the PERT $E$ corresponds to about 58%. A better report speaks in percentiles: "P50 is about 11 hours, P80 about 18 hours, if we accept the PERT-beta assumption."

The choice of distribution has its biggest effect in the tail. The two models' medians differ by about 6 hours (11.2 vs. 17.5), but their P90s differ by more than 12 hours (22.1 vs. 34.4). If the project is penalized heavily for running late, the tail is what deserves your attention, and running both models is a cheap way to see how sensitive the conclusion is to the assumption. The rule "$E + \sigma$ is safe" depends on the assumption too: the 20-hour mark gives about an 86% probability under PERT-beta but only about 58% under triangular.

### From one task to a whole project
Take ten independent tasks in sequence, each like reading B. The sum of the modes is 60 hours, while the mean total is about 126.6 hours. In 100,000 runs, not a single total came in at ≤ 60 hours (the minimum was about 61 hours). When distributions are right-skewed, adding up the $m$ values always produces an overly optimistic schedule.

With three parallel tasks that merge, the next task has to wait for all three. The average wait is about 18.5 hours, compared with 12.67 hours for one task's $E$; the probability that all three finish by 12.67 hours is only about 20%. This is called merge bias. Fulkerson (1962) proved that his lower-bound approximation for estimating project duration is usually much better than, and never worse than, replacing each random time with its expected value. MacCrimmon and Ryavec (1964) analyzed the error at the network level.

![Top: total of 10 tasks in sequence vs](/vault-assets/bv-06-capstone-applying-project-management-3-en-9c87e61a.webp)
*Figure 3. Top: total of 10 tasks in sequence vs. the sum of the modes. Bottom: waiting time at the merge point of 3 parallel tasks.*

These two results put numbers on what [the critical path article](/en/blog/project-planning-putting-it-all-together/) says in words: a deterministic schedule is always optimistic at merge points.

The simulation here assumes tasks are independent. In practice, many tasks depend on the same team, the same supplier, or the same peak season, so when one runs late, others tend to follow. Positive correlation makes the variance of the total larger, because the variance of a sum adds the covariances. Treat the P80 and P90 above as optimistic bounds; if you have data, add a shared multiplier for the whole batch to see how much the tail thickens.

## 6. Estimate confidence: from gut feeling to hit rate

### Three common ways to rate confidence
Once they have three points, many teams also tag the estimate with a confidence level rating: high, medium, or low. Three rating methods show up often in practice:

1. Any estimate that used three points is rated "high," since it accounts for the bad case.
2. Each team member says how confident they are as a percentage, and the team averages the answers: around 90% is high, around 60% is medium.
3. Ratings follow how many times the team has done similar work, from never, to once, to a few times, to many times.

### The evidence: subjective ranges are usually too narrow
All three methods are easy to use, but do they predict which estimates will hit? A range is **well calibrated** when an "80%" range contains the actual outcome about 80% of the time. Research on subjective ranges shows fairly consistently that this isn't what happens.

Soll and Klayman (2004) asked participants for ranges they were "X% sure" of. The share of correct answers falling inside those ranges was far below X%. The main cause was that the ranges were too narrow: in some cases subjective ranges were only about 40% as wide as they needed to be for good calibration. The degree of overconfidence also shifted sharply with how the question was framed, which means question framing is a lever you can actually use.

Teigen and Jørgensen (2005) named their paper after the main finding: a "90%" range may be believed at only about 50% or less by the very person who gave it, and the actual hit rate is lower still. Range width barely changed whether people were asked for 50%, 75%, or 90% confidence. Ranges widened only when the question switched to an **exclusion** format, asking which values above and below were "unlikely," or asking separately "more than what?" and "less than what?"

The evidence closest to task estimation comes from software. Connolly and Dean (1997) had advanced programming students estimate the effort for their own programming assignments. The ranges were so tight that nearly half the actual outcomes fell into the 1% tails of the estimated distributions. Breaking the work down, changing the question format, changing question order, and practice all failed to fix this. Only a procedure asking for "generous" upper and lower limits reduced it substantially. Among practitioners, Jørgensen and colleagues (2004) studied effort prediction intervals given by software professionals, in a paper whose title names the overconfidence problem directly; this article doesn't cite specific figures from that study.

### How the three methods hold up
"We used three points, so confidence is high" confuses **process** with **accuracy**. Asking for three numbers doesn't make the range wide enough on its own. Connolly and Dean (1997) showed that even when estimators supply a full distribution, the range is still too tight.

"Average percentage confidence" measures feelings, not outcomes. Teigen and Jørgensen (2005) showed that the percentage people assign and how much they actually believe it can be far apart. Jørgensen (2005), in a set of evidence-based guidelines for assessing software cost uncertainty, recommends combining several people's judgments through **group discussion** rather than mechanical averaging.

"Number of times we've done similar work" points in the most useful direction. It's close to the **outside view**, looking at outcomes for tasks of the same kind instead of only at the task in front of you, a strategy Jørgensen (2005) also recommends. The upgraded version records how long those past tasks actually took compared with their estimates, instead of just counting them. The behavioral bias behind the outside view is covered in [the article on the planning fallacy](/en/blog/project-planning-putting-it-all-together/).

### A four-step calibration process
The goal: the confidence you report should be a measured number.

1. **Ask for percentiles, and ask about each end separately.** Instead of "what's the fastest and slowest?", ask "only about 1 time in 10, this task finishes faster than what?" and, as a separate question, "only about 1 time in 10, this task takes longer than what?" The answers are P10 and P90. Asking separately and in the exclusion format widens the range (Teigen & Jørgensen, 2005); using percentiles instead of extremes makes estimates more stable (Moder & Rodgers, 1968; Keefer & Verdini, 1993).
2. **Log every range and every outcome.** One row per task: P10, P50, P90, unit, estimator, estimate date, actual time. Log unfinished tasks too.
3. **Compute the hit rate and a widening factor.** The hit rate is the share of tasks whose actual outcome lands inside the P10–P90 range. If you're well calibrated, it should be around 80%. If it's much lower, widen the range by a factor taken from your own data, for example by multiplying P90 by the typical "actual / P90" ratio among the overruns.
4. **Report confidence as a hit rate.** "The team's P10–P90 range for this kind of task hit 7 of the last 10 times" says much more than "the team is 90% confident."

The code below computes the hit rate on a hypothetical estimate log of ten tasks, one of them unfinished:

```python
import pandas as pd

# Hypothetical estimate log: P10–P90 range and actual time (hours)
log = pd.DataFrame({
    "task":   ["T1", "T2", "T3", "T4", "T5", "T6", "T7", "T8", "T9", "T10"],
    "p10":    [3, 5, 2, 8, 4, 6, 1, 10, 3, 5],
    "p90":    [6, 9, 4, 14, 7, 10, 3, 18, 6, 8],
    "actual": [5, 12, 3.5, 20, 6, 9, 4, 17, 9, None],   # T10 not finished
})
done = log.dropna(subset=["actual"])
hit = done["actual"].between(done["p10"], done["p90"])
print(f"Hit rate: {hit.mean():.0%} over {len(done)} finished tasks (target 80%)")
print(done.loc[~hit, ["task", "p10", "p90", "actual"]])
# Widening factor: actual / P90 for tasks that overran the upper bound
over = (done["actual"] / done["p90"]).where(done["actual"] > done["p90"])
print("Actual / P90 for overruns:", over.dropna().round(2).tolist())
# Hit rate: 56% over 9 finished tasks (target 80%)
# Actual / P90 for overruns: [1.33, 1.43, 1.33, 1.5]
```

If the log lives in a database, here's the same calculation in SQL (runs on SQLite):

```sql
SELECT ROUND(AVG(actual BETWEEN p10 AND p90), 2) AS hit_rate,
       COUNT(*) AS n_tasks
FROM log
WHERE actual IS NOT NULL;
```

In this hypothetical data the hit rate is 56%, well below 80%. All four misses fall on the high side, with actual outcomes at 1.33–1.5 times P90. Those two signals say the ranges are both too narrow and skewed toward optimism. A simple fix for the next round is to widen P90 by about 1.4 times and measure again. Nine tasks are too few for a firm conclusion; the widening factor only becomes trustworthy once the log is long enough.

<div class="callout callout-warning">
<p class="callout-title">Unfinished tasks are data too</p>

If you only count finished tasks, the hit rate and the "finished early" rate look better than reality, because the most delayed tasks are often exactly the ones still in progress. This is called censoring. A task that has already passed its P90, even if it isn't done, has definitely missed its range; log it as a miss instead of dropping it from the table.

</div>

### Don't confuse this with a statistical confidence interval
"Confidence" has two very different meanings. A statistical confidence interval for a population mean, such as $\bar{x} \pm t_{n-1,\alpha/2}\, s/\sqrt{n}$ where $s$ is the sample standard deviation, is a procedure computed from sample data: if you repeated the sampling many times, about 95% of the intervals would contain the true mean. That topic is covered in [the note on parameter estimation](/en/blog/3-dac-trung-thong-ke-cua-mot-mau-va-uoc-luong-tham-so-cua-tong-the/). The confidence of a project estimate is about a range a person gives for one specific task. The hit rate pulls the second meaning closer to the first: it measures how often you hit instead of trusting a feeling.

## 7. Negotiating estimates without losing objectivity

### Four techniques and where they come from
When a PM and a task expert disagree on an estimate, four techniques are commonly recommended: saying "no" without saying the word (offering conditions under which you could agree); focusing on interests, not positions; inventing options for mutual gain; and relying on objective criteria. The last three closely match the principles of **principled negotiation** in Fisher and Ury's *Getting to Yes* (1991). That framework has one more principle: separate the people from the problem, meaning handle emotions and relationships apart from the substance under discussion.

The purpose of negotiating here needs to be stated plainly: both sides are looking for a **shared objective estimate**, not trying to win the other side over.

### Objective criteria are the bridge to data
Of the four techniques, objective criteria fit best with the goal of estimating accurately. For duration estimates, that means the logged actual times of similar tasks, the hit rate of the person or team doing the estimating, and the widening factor from section 6. A line like "last time a similar task took 9 hours while our range was 3–6 hours" is far less emotional than "5 hours should be plenty."

### Shorten the estimate or cut the scope?
During negotiation people often ask, "What are you willing to drop so we can go faster?" It's a fair question, but its result is a **scope change**, not a corrected estimate. If the training session in section 2 drops the wrap-up to go from 6 hours to 5, it's a different session with a different scope. This article's argument, not a finding from a specific study, is that the change should be recorded as a scope decision, along with a new estimate for the new scope. Otherwise the squeezed number becomes a target and loses its predictive value, and the log from section 6 will record a "missed range" that was really a scope change.

Pressure on the estimator also calls for care. Jørgensen (2005) recommends using motivational mechanisms only when extra effort actually improves the assessment.

### Buffers and empathy
Ask whether the person doing the work has added buffer for holidays, sick days, or interruptions. That's the same effort-versus-duration question from section 2. Negotiating with empathy means understanding why the person gave that number, not accepting any number they give, because the people doing the work also tend to give ranges that are too narrow (section 6).

## 8. A one-page checklist
The process below ties the sections above into one loop.

```mermaid
flowchart TB
    A[Separate effort from duration, note units] --> B[Ask for P10, P50, P90 in exclusion format]
    B --> C[Choose a distribution, state assumptions]
    C --> D[Run Monte Carlo when combining tasks]
    D --> E[Report P50 and P80]
    E --> F[Log actual times, including unfinished tasks]
    F --> G[Compute hit rate and widening factor]
    G --> B
```

1. **Note the unit** and separate effort (person-hours) from duration (calendar time).
2. **Ask for percentiles**, P10 and P90 or P5 and P95, asking about the lower and upper bounds separately in the exclusion format.
3. **PERT or triangular both work**, as long as you state the assumption; with a long tail, try both.
4. **Report P50 and P80**, not just $E$, and certainly not just $m$.
5. **Combine tasks by simulation**, not by adding $E$ or $m$ values; watch the merge points.
6. **Log actual outcomes**, including unfinished tasks; use the hit rate as your confidence level.
7. **Negotiate with data**; if scope shrinks, record it as a scope cut, with a new estimate.

**Table 2.** Common estimating advice, assessed against the evidence

| Common advice | Assessment | Basis |
| --- | --- | --- |
| Ask for three points instead of one | keep | three estimates give an unbiased mean (Moder & Rodgers, 1968) |
| PERT is more accurate than triangular in most cases | revise: both perform poorly next to percentile-based approximations | Keefer & Bodily (1983); Johnson (1997) |
| $E$ is the final, most realistic estimate | revise: $E$ is an expected value; report P50, P80 | simulation in section 5 |
| Break work down and add up the estimates | keep for catching missed tasks; not enough to make ranges wide enough | Connolly & Dean (1997) |
| Using three points means high confidence | drop: replace with hit rate | Soll & Klayman (2004); Teigen & Jørgensen (2005) |
| Average the team's percentage confidence | revise: combine through discussion, check with hit rate | Jørgensen (2005) |
| Rate by number of times similar work was done | keep, upgrade to historical data | Jørgensen (2005) |
| Negotiate on objective criteria | keep | Fisher & Ury (1991) |

## 9. Limitations and conclusion
Three-point estimating does real good. It forces estimators to talk about uncertainty, and there's evidence that three estimates give a less biased mean than a single estimate (Moder & Rodgers, 1968). But the statistical value of $E$ depends on the distributional assumption and on the quality of $o$ and $p$, and those two are usually the weakest links.

This article has a few limitations. First, the restaurant example is a hypothetical scenario; its numbers only illustrate the method. Second, the simulation uses assumed distributions (PERT-beta and triangular) and assumes independent tasks; the results show the consequences of the assumptions, not a test of them. Third, most of the evidence on overconfidence comes from software estimation and general-knowledge questions, so extending it to operational work like training restaurant staff calls for caution. Finally, this is a methods tutorial, not a systematic review.

One open question remains: does generative AI help people estimate better? There are experiments on how generative AI affects knowledge-worker productivity in general (Noy & Zhang, 2023; Dell'Acqua et al., 2023; Brynjolfsson et al., 2025), but this article hasn't found empirical evidence specific to project schedule estimation. Numbers suggested by AI still need to go through the same calibration loop.

What you can do on your next project: ask for P10 and P90 instead of "fastest and slowest," and start a log so that after ten tasks you have your first hit rate. The number worth reporting is a probability; the confidence worth trusting is a measured hit rate. Earlier articles in this series cover other pieces of the same picture: [project management foundations](/en/blog/foundations-of-project-management/), [project initiation](/en/blog/project-initiation-starting-a-successful-project/), [planning and the planning fallacy](/en/blog/project-planning-putting-it-all-together/), [execution and tracking plan vs. actual](/en/blog/project-execution-running-the-project/) (where calibration data gets collected), and [Agile project management](/en/blog/agile-project-management/).

## Frequently asked questions

**What does the PERT formula (o + 4m + p)/6 mean?**
It approximates the expected duration of a task, assuming the duration follows a beta distribution on the interval from $o$ to $p$, with $m$ as the mode. The weight of 4 pulls the expected value toward the most frequent value. It isn't a safe deadline: in the example with o = 4, m = 6, p = 48 hours, the probability of finishing by $E$ is only about 58%.

**Should I use the triangular or the PERT formula?**
The evidence doesn't show PERT to be more accurate in most cases; both perform poorly next to percentile-based approximations (Keefer & Bodily, 1983), and the triangular distribution can stand in for the beta in risk analysis (Johnson, 1997). What matters more is asking for $o$ and $p$ as percentiles and calibrating them against data.

**How is PERT different from CPM?**
The two methods were developed independently around the same time. CPM treats each task's duration as a fixed number, while PERT treats it as a random variable described by three points. The critical path is found the same way in both; see [the critical path article](/en/blog/project-planning-putting-it-all-together/).

**How do I calculate the probability of finishing a project?**
For a single task, use the cumulative distribution function of the distribution you chose. For several tasks, especially with merge points, run a Monte Carlo simulation as in section 5 and read the percentiles of the total duration.

## References
Bruce, P., & Bruce, A. (2017). *Practical statistics for data scientists: 50 essential concepts* (1st ed.). O'Reilly Media.

Brynjolfsson, E., Li, D., & Raymond, L. (2025). Generative AI at work. *The Quarterly Journal of Economics, 140*(2), 889–942. https://doi.org/10.1093/qje/qjae044

Clark, C. E. (1962). Letter to the editor—The PERT model for the distribution of an activity time. *Operations Research, 10*(3), 405–406. https://doi.org/10.1287/opre.10.3.405

Connolly, T., & Dean, D. (1997). Decomposed versus holistic estimates of effort required for software writing tasks. *Management Science, 43*(7), 1029–1045. https://doi.org/10.1287/mnsc.43.7.1029

Dell'Acqua, F., McFowland, E., III, Mollick, E. R., Lifshitz-Assaf, H., Kellogg, K., Rajendran, S., Krayer, L., Candelon, F., & Lakhani, K. R. (2023). *Navigating the jagged technological frontier: Field experimental evidence of the effects of artificial intelligence on knowledge worker productivity and quality* (SSRN Working Paper). https://doi.org/10.2139/ssrn.4573321

Fisher, R., & Ury, W. (1991). *Getting to yes: Negotiating agreement without giving in* (B. Patton, Ed.; 2nd ed.). Penguin Books.

Fulkerson, D. R. (1962). Expected critical path lengths in PERT networks. *Operations Research, 10*(6), 808–817. https://doi.org/10.1287/opre.10.6.808

Golenko-Ginzburg, D. (1988). On the distribution of activity time in PERT. *Journal of the Operational Research Society, 39*(8), 767–771. https://doi.org/10.1057/jors.1988.132

Grubbs, F. E. (1962). Letter to the editor—Attempts to validate certain PERT statistics or "picking on PERT". *Operations Research, 10*(6), 912–915. https://doi.org/10.1287/opre.10.6.912

Johnson, D. (1997). The triangular distribution as a proxy for the beta distribution in risk analysis. *Journal of the Royal Statistical Society: Series D (The Statistician), 46*(3), 387–398. https://doi.org/10.1111/1467-9884.00091

Jørgensen, M. (2005). Evidence-based guidelines for assessment of software development cost uncertainty. *IEEE Transactions on Software Engineering, 31*(11), 942–954. https://doi.org/10.1109/TSE.2005.128

Jørgensen, M., Teigen, K. H., & Moløkken, K. (2004). Better sure than safe? Over-confidence in judgement based software development effort prediction intervals. *Journal of Systems and Software, 70*(1–2), 79–93. https://doi.org/10.1016/S0164-1212(02)00160-7

Keefer, D. L., & Bodily, S. E. (1983). Three-point approximations for continuous random variables. *Management Science, 29*(5), 595–609. https://doi.org/10.1287/mnsc.29.5.595

Keefer, D. L., & Verdini, W. A. (1993). Better estimation of PERT activity time parameters. *Management Science, 39*(9), 1086–1091. https://doi.org/10.1287/mnsc.39.9.1086

MacCrimmon, K. R., & Ryavec, C. A. (1964). An analytical study of the PERT assumptions. *Operations Research, 12*(1), 16–37. https://doi.org/10.1287/opre.12.1.16

Malcolm, D. G., Roseboom, J. H., Clark, C. E., & Fazar, W. (1959). Application of a technique for research and development program evaluation. *Operations Research, 7*(5), 646–669. https://doi.org/10.1287/opre.7.5.646

Moder, J. J., & Rodgers, E. G. (1968). Judgment estimates of the moments of PERT type distributions. *Management Science, 15*(2), B76–B83. https://doi.org/10.1287/mnsc.15.2.B76

Noy, S., & Zhang, W. (2023). Experimental evidence on the productivity effects of generative artificial intelligence. *Science, 381*(6654), 187–192. https://doi.org/10.1126/science.adh2586

Soll, J. B., & Klayman, J. (2004). Overconfidence in interval estimates. *Journal of Experimental Psychology: Learning, Memory, and Cognition, 30*(2), 299–314. https://doi.org/10.1037/0278-7393.30.2.299

Teigen, K. H., & Jørgensen, M. (2005). When 90% confidence intervals are 50% certain: On the credibility of credible intervals. *Applied Cognitive Psychology, 19*(4), 455–475. https://doi.org/10.1002/acp.1085

Trietsch, D., Mazmanyan, L., Gevorgyan, L., & Baker, K. R. (2012). Modeling activity times by the Parkinson distribution with a lognormal core: Theory and validation. *European Journal of Operational Research, 216*(2), 386–396. https://doi.org/10.1016/j.ejor.2011.07.054

Van Slyke, R. M. (1963). Letter to the editor—Monte Carlo methods and the PERT problem. *Operations Research, 11*(5), 839–860. https://doi.org/10.1287/opre.11.5.839
