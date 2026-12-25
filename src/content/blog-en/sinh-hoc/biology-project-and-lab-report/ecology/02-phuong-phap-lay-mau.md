---
title: >-
  Random Sampling to Estimate Population Size: Sample Size, Confidence
  Intervals, Simulation
type: article
tags:
  - article
  - biology
  - ecology
  - population-ecology
  - sampling
section: Sinh học
folder: Sinh học / Biology Project and Lab Report / Ecology
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Sinh học/BV - 02 - Phương pháp lấy mẫu
  (EN).md
url: /en/blog/phuong-phap-lay-mau/
topic: biology
updated: '2026-12-25'
date: '2026-12-25'
status: draft
order: 2
lang: en
translationUrl: /blog/phuong-phap-lay-mau/
translationTitle: >-
  Lấy mẫu ngẫu nhiên ước lượng quần thể: công thức cỡ mẫu, khoảng tin cậy và mô
  phỏng
description: >-
  Estimate population size by random sampling: the sample-size formula, t
  intervals, finite population correction, index of dispersion, and Python code.
isIndex: false
---
Estimating population size by random sampling means counting individuals in a subset of sampling units and scaling up, P = x̄·T; the formula n₀ = 4s²/(D²x̄²) tells you how many units to count. In an experiment with 26 cups holding exactly 275 beetles, counting 10 cups gave an estimate of 317.2 beetles (+15.3%), and counting 8 cups gave 279.5 (+1.6%). Computed properly, with the t distribution and the finite population correction, the 95% confidence interval from the 10-cup sample misses the true mean, and a simulation shows the 8-cup sample lands closer to the answer than the 10-cup sample only 44% of the time. This guide is for ecology lab students and anyone surveying insects, benthic invertebrates, or vegetation plots, and it includes Python code that reproduces every number.

<div class="callout callout-note">
<p class="callout-title">Quick summary</p>

- Estimate the total as P = x̄·T, and always report a confidence interval with it.
- Small sample, small population: the 95% interval is x̄ ± t·SE·√(1 − n/T).
- Sample size: 4s²/(D²x̄²) if D is the half-width of the 95% interval as a fraction of x̄; s²/(D²x̄²) if D = SE/x̄.
- One round of sampling can't tell you which of two sample sizes is better; repeat it or simulate.

</div>

## 1. Estimating population size with sampling units

Population size is the total number of individuals in a population within a defined area and time ([individuals and populations](/en/blog/ca-the-va-quan-the-sinh-vat/)). In the field, almost nobody can count them all. Beetles in a grain store, snails on a mudflat, and seedlings under a forest canopy are all too numerous or too spread out. The standard approach is to divide the study area into sampling units, such as plots, traps, or cups, count a subset of them, and infer the total (Krebs, 1999; Southwood & Henderson, 2000). The estimate is only trustworthy if the counted units represent the uncounted ones. Random selection is the simplest way to get there.

A good sampling method has to meet three requirements, each tied to a statistical concept. A correct procedure gives an **unbiased** estimate: over many rounds of sampling, the average estimate equals the true value. A method suited to the organism gives a **precise** estimate: repeated rounds give similar results. And a sample that carries the most information for the time and money available is **efficient**. The sample-size formula in Section 2 turns that third requirement into a number.

The beetle-counting experiment is a scaled-down version of the field problem. There are 26 cups; a full count found 275 beetles, so the true mean is μ = 275/26 = 10.577… ≈ 10.58 beetles per cup. In the field you never know this number. Here you do, so every step of the calculation can be graded.

## 2. Procedure and formulas

### 2.1. Experimental design

In round 1, 10 of the 26 cups were drawn at random and counted. From those counts come the mean, variance, standard error, confidence interval, estimated total P, and required sample size. In round 2, 8 cups were drawn and the calculations repeated to compare the two sample sizes. The data are just 18 counts; there are no per-cup counts for all 26 cups, so the simulation in Section 3.5 uses hypothetical populations with the same total of 275 beetles. The beetle species was not identified, so this article covers method only.

```mermaid
flowchart TB
    A["Divide the area into T sampling units"] --> B["Draw n units at random and count"]
    B --> C["Compute x̄, s², SE"]
    C --> D["Confidence interval and P = x̄·T"]
    C --> E["Ratio s²/x̄: distribution pattern"]
    D --> F["Sample size for precision D"]
    E --> F
    F -->|"not enough: count more"| B
```

**Figure 1.** Simple random sampling workflow for estimating population size. A sample size computed from a pilot sample is itself only an estimate; if it falls short, count more.

### 2.2. Sample statistics

The sample mean is x̄ = Σx/n. The sample variance can be written two equivalent ways:

$$s^2 = \frac{\sum x_i^2 - \left(\sum x_i\right)^2/n}{n-1} = \frac{\sum (x_i - \bar{x})^2}{n-1}$$

The first form is handy for hand calculation but much more error-prone (Section 3.2). The n − 1 denominator applies at every sample size whenever s² estimates the population variance; there is no cutoff at 30 or 50 where you switch to dividing by n ([sample statistics](/en/blog/3-dac-trung-thong-ke-cua-mot-mau-va-uoc-luong-tham-so-cua-tong-the/)). The standard error is SE = √(s²/n). The estimated total is P = Q·T, where Q = x̄ and T is the total number of units. Because the true total is known, you can compute the relative error RE = (P − 275)/275 × 100%.

### 2.3. The sample-size formula and two definitions of D

The sample-size formula comes straight from the confidence interval. If you want the half-width of the 95% interval to be no more than a fraction D of the mean:

$$1.96 \cdot \frac{s}{\sqrt{n}} \le D\,\bar{x} \;\Rightarrow\; n \ge \frac{1.96^2\, s^2}{D^2\, \bar{x}^2} \approx \frac{4\, s^2}{D^2\, \bar{x}^2}$$

This article calls the right-hand side n₀, the sample size for an infinite population. The 4 is 1.96² = 3.84, rounded. With D = 0.4, 4/0.16 = 25, so n₀ = 25s²/x̄². That means accepting a 95% interval of ±40% around the mean: with x̄ = 12 beetles, the interval could run from 7 to 17.

The insect-sampling literature often defines precision differently: D = SE/x̄ (Soto-Rojas et al., 2021), in which case n = s²/(D²x̄²), with no factor of 4. Since the half-width is roughly 2·SE, D = 0.4 as a half-width corresponds to about D = 0.2 as SE/x̄. Whenever you see a value of D, the first thing to check is which definition it uses.

### 2.4. The t distribution and the finite population correction

The value 1.96 is correct when the population variance is known or n is large. When the variance is estimated from a small sample, use the t quantile with n − 1 degrees of freedom: 2.262 for n = 10 and 2.365 for n = 8. The t interval is therefore 15–20% wider than the z interval.

The formula SE = √(s²/n) assumes an infinite population. When you sample without replacement from T units, the variance of x̄ is smaller, and SE gets multiplied by the finite population correction (FPC), √(1 − n/T) (Cochran, 1977). Some textbooks write √((T − n)/(T − 1)); for small n/T the two forms are nearly identical. For 10/26 the factor is 0.784; for 8/26 it is 0.832. A common rule of thumb is to apply the FPC when you sample more than 5% of the population (Holmes et al., 2023). Here the sample is 31–38% of the population, so leaving out the FPC widens the interval by 20–28%. At the design stage, the corrected sample size is n = n₀/(1 + n₀/T), where n₀ is computed for an infinite population (Cochran, 1977).

### 2.5. Index of dispersion

Sample size depends on s², and s² depends on how individuals are spread across units. If each beetle ends up in a cup independently and at random, the counts follow a Poisson distribution and the variance roughly equals the mean. The ratio I = s²/x̄ (index of dispersion) near 1 suggests a random distribution, below 1 suggests a uniform one, and above 1 suggests clumping (Elliott, 1977; Green, 1966). To test it, the statistic (n − 1)s²/x̄ is compared against a χ² distribution with n − 1 degrees of freedom, two-sided (NIST/SEMATECH, n.d.); for how to read the p-value, see [statistical hypothesis testing](/en/blog/kiem-dinh-gia-thiet-thong-ke-trong-nghien-cuu-sinh-hoc/).

**Table 1.** Formulas used in this article

| Quantity | Formula | Use when |
| --- | --- | --- |
| Variance | Σ(x − x̄)²/(n − 1) | any n |
| z interval | x̄ ± 1.96·SE | large n |
| t interval | x̄ ± t·SE | small n |
| Finite population correction | SE·√(1 − n/T) | n/T > 5% |
| Sample size, D as half-width | n₀ = 4s²/(D²x̄²) | design |
| Sample size, D = SE/x̄ | s²/(D²x̄²) | design |
| Sample size with FPC | n₀/(1 + n₀/T) | small T |
| Index of dispersion | (n − 1)s²/x̄ vs. χ²(n − 1) | distribution pattern |

## 3. Results from the 26 beetle cups

### 3.1. Data and sample statistics

**Table 2.** Beetle counts in the sampled cups

| Round | Counts x_i | n | Σx | Σx² |
| --- | --- | --- | --- | --- |
| 1 | 11, 13, 15, 9, 16, 12, 10, 11, 16, 9 | 10 | 122 | 1554 |
| 2 | 12, 7, 10, 11, 9, 13, 11, 13 | 8 | 86 | 954 |

Round 1: x̄ = 12.2; s² = (1554 − 122²/10)/9 = (1554 − 1488.4)/9 = 7.29; SE = 0.854; P = 12.2 × 26 = 317.2 beetles, 15.3% above the true total. Round 2: x̄ = 10.75; s² = (954 − 924.5)/7 = 4.21; SE = 0.726; P = 279.5 beetles, 1.6% above. Judging by the point estimates alone, round 2 looks clearly better. The next sections put that impression to the test.

### 3.2. How sensitive the variance is to an addition error

In the shortcut formula, the numerator of s² is the difference between two large, similar numbers: 1554 − 1488.4 = 65.6, only 4% of Σx². So a 1% error in Σx² (about 15.5 units) inflates the numerator by 24%. Table 3 traces where that error goes.

**Table 3.** Sensitivity of round 1 results to an error in summing Σx² (x̄ = 12.2)

| Σx² | s² | n₀ (D = 0.4) | I = s²/x̄ | 95% z interval |
| --- | --- | --- | --- | --- |
| 1554 (correct) | 7.29 | 1.22 | 0.60 | (10.53, 13.87) |
| +1% | 9.02 | 1.51 | 0.74 | (10.34, 14.06) |
| +5% | 15.92 | 2.67 | 1.31 | (9.73, 14.67) |
| +10% | 24.56 | 4.12 | 2.01 | (9.13, 15.27) |
| +20% | 41.82 | 7.02 | 3.43 | (8.19, 16.21) |

A single addition error has three knock-on effects. n₀ scales with s², so a 20% error in Σx² multiplies s² by 5.7 and pushes the "required" sample size from about 1 cup to 7. The index of dispersion crosses 1 at a 5% error, leading to the false conclusion that the beetles are clumped. The confidence interval also widens, the true value sits comfortably inside it, and the method looks like it worked. The fix is to compute s² with the deviation formula, or by software, and compare against the hand result. Here Σ(x − x̄)² = 65.6, which matches 1554 − 1488.4.

### 3.3. Four ways to compute the confidence interval

**Table 4.** 95% intervals for μ by four methods (true μ = 10.58)

| Method | Round 1 (n = 10) | Contains μ? | Round 2 (n = 8) | Contains μ? |
| --- | --- | --- | --- | --- |
| z | (10.53, 13.87) | yes, barely | (9.33, 12.17) | yes |
| t | (10.27, 14.13) | yes | (9.03, 12.47) | yes |
| z + FPC | (10.89, 13.51) | no | (9.57, 11.93) | yes |
| t + FPC | (10.68, 13.72) | no | (9.32, 12.18) | yes |

Round 2 contains μ under all four methods. For round 1, the verdict depends on the method. The z interval clears the lower edge by just 0.05 beetles per cup; the t interval is wider and contains μ more comfortably. But with t + FPC, the most appropriate method once 38% of the population has been counted, the interval (10.68, 13.72) **does not contain** μ = 10.58. In terms of total beetles, that interval is 278–357, which excludes 275.

A 95% interval that misses the true value doesn't mean the math is wrong: in theory, 5% of intervals will miss. It is a signal, though, that this 10-cup sample produced an unusually high mean. And because the true value sits right at the edge, rounding can decide the outcome: 275/26 = 10.5769…, which rounds correctly to 10.58.

### 3.4. Distribution pattern: the variance-to-mean ratio and Taylor's power law

I = 0.60 in round 1 and 0.39 in round 2. Both lean toward a uniform distribution, but the test doesn't provide enough evidence. Round 1: (n − 1)I = 5.38 with 9 degrees of freedom, a 95% acceptance region of (2.70, 19.02), and a lower-tail cumulative probability of 0.20 (two-sided p ≈ 0.40). Round 2: 2.74 with 7 degrees of freedom, a lower-tail cumulative probability of 0.09 (two-sided p ≈ 0.18). Neither rejects a random distribution at the 5% level. With 8–10 units, the test has low power. The honest conclusion is "consistent with a random distribution," not "the beetles are uniformly distributed."

In the field, the distribution pattern drives most of the cost of sampling. Taylor (1961) observed that in many populations the variance rises as a power of the mean, s² = a·x̄^b, and treated b as an index of how aggregated a species is. Plugging this into the formula with D = SE/x̄ gives n = a·x̄^(b−2)/D². With b = 1 (as in a Poisson distribution), the required sample size drops quickly as density rises; with b = 2, it stays constant across densities. In many insect populations b is greater than 1, meaning some degree of clumping (Taylor, 1984). Figure 2 only illustrates the formula; it is not measured data. To estimate a and b, you need many (x̄, s²) pairs at different densities.

![Number of sampling units needed versus mean density when s² = a·x̄^b](/vault-assets/bv-02-phuong-phap-lay-mau-3-en-ecc2d020.webp)

**Figure 2.** Number of sampling units needed versus mean density when s² = a·x̄^b. Theoretical curves with a = 1, D = SE/x̄ = 0.25; log-scale y-axis.

### 3.5. Repeated-sampling simulation: is the 8-cup sample really "better," or just lucky?

One round of sampling gives you a single point. To know how good a sample size is, you need the distribution of the estimate across many rounds. Using a computer to resample and see the sampling distribution is the core idea behind resampling and the bootstrap (Efron, 1979; Efron & Tibshirani, 1993). Unlike the bootstrap, the simulation here doesn't resample the observed data; it samples from hypothetical populations built for the purpose, so the right answer is known in advance.

Each iteration builds a new population of one of two kinds. Population A (random): 275 beetles assigned to 26 cups by a multinomial distribution with equal probabilities, equivalent to Poisson conditioned on the total. Population B (clumped): each cup's probability is drawn from a Dirichlet distribution with parameter 2, equivalent to a negative binomial conditioned on the total, with a mean index of dispersion of 6.1. From each population, 10 cups and, independently, 8 cups are drawn without replacement; 20,000 iterations, seed 2026.

![Distribution of P = x̄·26 for samples of 10 and 8 cups, 20,000 simulation runs on population A (hypothetical, random)](/vault-assets/bv-02-phuong-phap-lay-mau-1-en-9f85d379.webp)

**Figure 3.** Distribution of P = x̄·26 for samples of 10 and 8 cups, 20,000 simulation runs on population A (hypothetical, random). Solid line: true total of 275; dashed lines: the two actual estimates.

The two distributions almost completely overlap. On population A, the probability that the 8-cup sample gives a mean closer to μ than the 10-cup sample is 0.44. In other words, about 44% of the time the smaller sample "wins" by pure chance. One round can't prove that 8 cups is better; in expectation, a 10-cup sample is always more precise than an 8-cup sample from the same population. The 279.5 estimate sits in the middle of the distribution, while 317.2 sits in the right tail. A 10-cup mean of 12.2 or higher occurs in only 2.7% of runs on population A, but in 21.5% of runs on the clumped population B.

![Share of 95% intervals containing μ (coverage) by sample size, four methods, 10,000 simulation runs per sample size](/vault-assets/bv-02-phuong-phap-lay-mau-2-en-fe6230aa.webp)

**Figure 4.** Share of 95% intervals containing μ (coverage) by sample size, four methods, 10,000 simulation runs per sample size. Panel A: hypothetical random population; panel B: hypothetical clumped population. Horizontal line: the 95% level.

On the random population at n = 10 (a separate run of 20,000 iterations), coverage is 0.965 for z, 0.982 for t, 0.918 for z + FPC, and 0.950 for t + FPC. Only t + FPC stays near 95% at every n from 3 to 20. The t interval without the FPC is wider than it needs to be, more so as n/T grows; at n = 20 nearly every interval contains μ. The z interval is too narrow at small n (about 82% at n = 3) and is only "right" around n = 8 because two errors cancel out. On the clumped population B, every method does worse at small n; t + FPC gives 0.93 at n = 10, below nominal but still the closest. For a small population and a small sample, use t + FPC. And keep in mind that when the population is clumped, a nominal 95% may really be 92–93%.

### 3.6. Sample size for a target precision

Table 5 computes sample size from the round 1 data, with D defined as the half-width of the 95% interval as a fraction of x̄. The last column is the smallest integer n satisfying t(0.975; n − 1)·SE·√(1 − n/T) ≤ D·x̄, which uses the actual t value instead of 2.

**Table 5.** Sample size by D (s² = 7.29; x̄ = 12.2; T = 26)

| D (half-width) | ≈ D = SE/x̄ | n₀ | With FPC | t + FPC |
| --- | --- | --- | --- | --- |
| 0.4 | 0.2 | 1.22 | 1.17 | 4 |
| 0.2 | 0.1 | 4.90 | 4.12 | 7 |
| 0.1 | 0.05 | 19.59 | 11.17 | 13 |

Table 5 shows two things. First, the factor-of-4 formula underestimates sample size when n is very small, because t with 1–3 degrees of freedom is much larger than 2 (t(0.975; 1) = 12.7; t(0.975; 3) = 3.18). With D = 0.4 the formula gives 1.22 cups, but getting a t + FPC interval that is genuinely narrower than ±40% takes 4 cups.

Second, D = 0.4 is a very loose target, equivalent to D = SE/x̄ of about 0.2. Insect sampling plans typically set D = SE/x̄ between 0.10 and 0.25. Soto-Rojas et al. (2021) cite Southwood as stating that D = 0.25 has given plans with acceptable precision in many arthropod population studies. If you want the 95% interval to be only ±10% wide, you have to count 13 of the 26 cups, half the population. That is the price of precision.

## 4. Discussion

### 4.1. Seven common mistakes in sample-size calculations

1. **Summing Σx² by hand and using the shortcut formula.** A 1% error in Σx² inflates s² by 24% (Table 3). Use the deviation formula or software.
2. **Using 1.96 at small n.** At n = 10, t = 2.262; the z interval at n = 3 covers only about 82% of the time (Figure 4).
3. **Forgetting the finite population correction.** Counting 10 of 26 cups is 38% of the population; dropping the FPC widens the interval by 28% (n = 10) and pushes coverage to 98%.
4. **Misreading D.** D = 0.4 as a half-width ≈ D = 0.2 as SE/x̄. State the definition when you report it.
5. **Trusting the approximate formula when it returns a tiny sample size.** n₀ = 1.22 does not mean 1–2 cups is enough; with t + FPC you need 4. Always round up and check with t.
6. **Drawing conclusions from a single round.** The 8-cup sample beat the 10-cup sample in 44% of simulation runs.
7. **Picking units that "look full."** Draw them with random numbers, not by eye.

One more caveat: the s² used to compute sample size is itself an estimate from a pilot sample, and it varies a lot at n = 10. The computed sample size is therefore a minimum.

### 4.2. Why did the 10-cup sample give such a high mean?

A result like round 1 happens only about 2.7% of the time if the beetles are randomly distributed and the cups are truly drawn at random. There are three possible explanations, and the available data can't tell them apart. One is selection bias: picking cups by hand tends to favor cups where beetles are visible, or cups that are closer. Two is that the beetles are not evenly spread; on a clumped population this result occurs 21.5% of the time, even though the index of dispersion of the round 1 sample itself is below 1. Three is chance: an event with 2.7% probability still happens.

Two habits help rule out some of these. Number the cups 1 to 26, draw them with a random number generator (for example, `random.sample(range(1, 27), 10)` in Python), and record the cup numbers. Also record whether the next round draws from all 26 cups or only from the uncounted ones: if it draws from the remainder, the two samples are not independent.

### 4.3. Distribution pattern drives sampling cost

In the cup experiment, s² is smaller than x̄, so a few cups are enough. Nature is different: insects, benthic invertebrates, and seedlings are usually clumped, s² is many times larger than x̄, and the number of units you need to count rises with it (Elliott, 1977; Taylor, 1984). Panel B of Figure 4 adds another cost: with a clumped population, even a correctly computed confidence interval under-covers at small sample sizes. Kuno (1969) proposed sequential sampling: count one unit at a time and stop once a fixed level of precision is reached. This method also rests on a variance–mean relationship, but one derived from the regression of mean crowding on mean density, not from Taylor's power law.

### 4.4. From beetle cups to field quadrats

Quadrats in mangroves or on tidal flats follow exactly the same logic: count within the quadrat, take the mean, and multiply by the total area divided by the quadrat area ([quadrats in the Phù Long mangroves](/en/blog/co-so-sinh-thai-hoc-o-tieu-chuan-va-chi-so-da-dang/), [field practicum on Cát Bà Island](/en/blog/tong-quan-thuc-tap-thien-nhien-cat-ba-2023/)). There are three differences. First, in the field the answer is unknown, so the confidence interval is the only thing that tells you how far to trust the estimate. Second, the number of possible quadrat positions is usually huge relative to the number counted, so the FPC is close to 1; the correction matters mainly for small, closed populations like a row of cups or a small pond. Third, quadrat size directly affects s². Quadrats that are too small relative to clump size produce many zeros and send s² soaring.

### 4.5. Reporting the result

Reporting just "317 beetles" isn't enough. A better report reads: P = 317 beetles (95% interval: 278–357; t + FPC; n = 10 of 26 cups). Cumming et al. (2007) stress that error bars and confidence intervals must state what they show (standard deviation, standard error, or confidence interval) and the sample size. For a sampling study, also state how the sample was drawn, whether the FPC was used, and how D was defined.

This analysis has limits. There are only 18 counts, so the simulation rests on hypothetical populations and depends on those assumptions. The beetle species is unidentified. A distribution test with 8–10 units is illustrative only.

## 5. Conclusion

The two estimates, 317.2 beetles (+15.3%) and 279.5 beetles (+1.6%), both fall within the normal random variation of sampling. One round isn't enough to say that 8 cups beats 10; the simulation shows the smaller sample "wins" 44% of the time on luck alone. With the variance computed correctly, D = 0.4 calls for about 1–2 cups by the approximate formula but 4 cups with t and the FPC; for a 95% interval only ±10% wide, you need to count 13 of the 26 cups. The t + FPC interval for the 10-cup sample does not contain the true mean. That suggests this sample ran high because of chance, the way cups were picked, or uneven beetle distribution.

The next time you run a count-based survey, do three things: compute s² by software or with the deviation formula; use t and the FPC when the sample and the population are small; and repeat or simulate before drawing conclusions about sample size.

## Frequently asked questions

**Should sample variance divide by n or n − 1?** Divide by n − 1 whenever s² estimates the population variance, at any sample size. Divide by n only when the data are the entire population.

**If the formula gives a sample size below 2, how many units should you take?** At least 2, so the variance can be computed, and then check with t: with the data here, D = 0.4 requires 4 cups.

**When can you skip the finite population correction?** When n/T is below about 5%, the factor is close to 1 (Holmes et al., 2023).

## 6. Appendix: reproducible code

The code below recomputes Tables 2–5 from the 18 counts, runs the simulation on a hypothetical random population with a fixed seed, and exports a summary table to a CSV file you can open in Excel. It needs Python 3 with numpy, pandas, and scipy. Change `round1`, `round2`, `T`, and `TOTAL` to use your own data; if you don't know the true total, drop the lines that compute `RE_%` and the comparisons with μ.

```python
import numpy as np
import pandas as pd
from scipy import stats

T, TOTAL = 26, 275                      # number of cups, true number of beetles
mu = TOTAL / T
round1 = [11, 13, 15, 9, 16, 12, 10, 11, 16, 9]
round2 = [12, 7, 10, 11, 9, 13, 11, 13]

def summarize(x):
    x = np.array(x); n = len(x)
    m, s2 = x.mean(), x.var(ddof=1)     # ddof=1: divide by n - 1
    se, f = np.sqrt(s2 / n), np.sqrt(1 - n / T)
    t = stats.t.ppf(0.975, n - 1)
    return {"n": n, "sum_x": x.sum(), "sum_x2": (x**2).sum(), "mean": m,
            "s2": s2, "SE": se, "P": m * T, "RE_%": (m * T - TOTAL) / TOTAL * 100,
            "z_lo": m - 1.96*se, "z_hi": m + 1.96*se,
            "t_lo": m - t*se, "t_hi": m + t*se,
            "tFPC_lo": m - t*se*f, "tFPC_hi": m + t*se*f,
            "I": s2 / m, "chi2": (n - 1) * s2 / m,
            "p_lower": stats.chi2.cdf((n - 1) * s2 / m, n - 1)}

table = pd.DataFrame([summarize(round1), summarize(round2)], index=["round1", "round2"])
print(table.round(3).T)

# Sample size by D (D = half-width of the 95% interval divided by the mean)
m, s2 = table.loc["round1", "mean"], table.loc["round1", "s2"]
for D in [0.4, 0.2, 0.1]:
    n0 = 4 * s2 / (D * m) ** 2
    n_fpc = n0 / (1 + n0 / T)
    n_t = next(k for k in range(2, T + 1)
               if stats.t.ppf(0.975, k - 1) * np.sqrt(s2 / k * (1 - k / T)) <= D * m)
    print(f"D={D}: n0={n0:.2f}  with FPC={n_fpc:.2f}  t + FPC (integer)={n_t}")

# Simulation: hypothetical population, 275 beetles placed at random in 26 cups
rng = np.random.default_rng(2026)
closer, high = 0, 0
for _ in range(20000):
    pop = rng.multinomial(TOTAL, np.full(T, 1 / T))
    a = rng.choice(pop, 10, replace=False).mean()
    b = rng.choice(pop, 8, replace=False).mean()
    closer += abs(b - mu) < abs(a - mu)
    high += a >= 12.2
print("P(8-cup sample closer to μ than 10-cup sample) =", closer / 20000)
print("P(mean of 10 cups ≥ 12.2) =", high / 20000)
table.to_csv("beetle_sampling.csv")    # open in Excel
```

Key output:

```text
D=0.4: n0=1.22  with FPC=1.17  t + FPC (integer)=4
D=0.2: n0=4.90  with FPC=4.12  t + FPC (integer)=7
D=0.1: n0=19.59  with FPC=11.17  t + FPC (integer)=13
P(8-cup sample closer to μ than 10-cup sample) = 0.4391
P(mean of 10 cups ≥ 12.2) = 0.02715
```

To simulate a clumped population like panel B of Figure 4, replace the line that builds `pop` with `rng.multinomial(TOTAL, rng.dirichlet(np.full(T, 2.0)))`. The smaller that parameter (2 here), the more clumped the beetles.

## References

- Cochran, W. G. (1977). *Sampling techniques* (3rd ed.). Wiley.
- Cumming, G., Fidler, F., & Vaux, D. L. (2007). Error bars in experimental biology. *The Journal of Cell Biology, 177*(1), 7–11. https://doi.org/10.1083/jcb.200611141
- Efron, B. (1979). Bootstrap methods: Another look at the jackknife. *The Annals of Statistics, 7*(1), 1–26. https://doi.org/10.1214/aos/1176344552
- Efron, B., & Tibshirani, R. J. (1993). *An introduction to the bootstrap*. Chapman & Hall.
- Elliott, J. M. (1977). *Some methods for the statistical analysis of samples of benthic invertebrates* (2nd ed.). Freshwater Biological Association.
- Green, R. H. (1966). Measurement of non-randomness in spatial distributions. *Researches on Population Ecology, 8*(1), 1–7. https://doi.org/10.1007/BF02524740
- Holmes, A., Illowsky, B., & Dean, S. (2023). *Introductory business statistics* (2nd ed.). OpenStax. https://openstax.org/books/introductory-business-statistics-2e/pages/7-4-finite-population-correction-factor
- Krebs, C. J. (1999). *Ecological methodology* (2nd ed.). Benjamin/Cummings.
- Kuno, E. (1969). A new method of sequential sampling to obtain the population estimates with a fixed level of precision. *Researches on Population Ecology, 11*(2), 127–136. https://doi.org/10.1007/BF02936264
- NIST/SEMATECH. (n.d.). Poisson dispersion test. In *Dataplot reference manual*. National Institute of Standards and Technology. https://itl.nist.gov/div898/software/dataplot/refman1/auxillar/poisdisp.htm
- Soto-Rojas, L., Rodríguez-Leyva, E., Bautista-Martínez, N., Ruíz-Galván, I., & García-Palacios, D. (2021). Sequential and binomial sampling plans to estimate *Thrips tabaci* population density on onion. *Insects, 12*(4), 331. https://doi.org/10.3390/insects12040331
- Southwood, T. R. E., & Henderson, P. A. (2000). *Ecological methods* (3rd ed.). Blackwell Science.
- Taylor, L. R. (1961). Aggregation, variance and the mean. *Nature, 189*(4766), 732–735. https://doi.org/10.1038/189732a0
- Taylor, L. R. (1984). Assessing and interpreting the spatial distributions of insect populations. *Annual Review of Entomology, 29*, 321–357. https://doi.org/10.1146/annurev.en.29.010184.001541
