---
title: 'Propylene glycol toxicity in zebrafish embryos: re-reading an FET dataset'
type: article
tags:
  - article
  - biology
  - developmental-biology
  - toxicology
  - zebrafish
section: Sinh học
folder: Sinh học / Biology Project and Lab Report / Developmental Biology
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Sinh học/BV - 02 - Độc tính Propylene
  Glycol trên phôi cá ngựa vằn (EN).md
url: >-
  /en/blog/danh-gia-tac-dong-cua-propylene-glycol-pg-len-su-phat-trien-phoi-ca-ngua-van/
topic: biology
updated: '2026-12-25'
date: '2026-12-25'
status: draft
order: 2
lang: en
translationUrl: >-
  /blog/danh-gia-tac-dong-cua-propylene-glycol-pg-len-su-phat-trien-phoi-ca-ngua-van/
translationTitle: 'Độc tính propylene glycol trên phôi cá ngựa vằn: đọc lại một bộ dữ liệu FET'
description: >-
  Re-analysis of a propylene glycol FET dataset, 0–500 mg/L, in zebrafish
  embryos: probit LC50, confidence intervals, OECD TG 236 criteria, literature
  check.
isIndex: false
---
The fish embryo acute toxicity (FET) test under OECD TG 236 usually gets reported as a single number: the LC50, the concentration that kills half the embryos. This article re-analyzes an FET dataset for propylene glycol (PG) with six nominal concentrations from 0 to 500 mg/L, 15 embryos per concentration, scored at 24, 48, 72 and 96 hours. A binomial probit model puts the LC50 near 77 mg/L at 24 hours and near 72 mg/L from 48 hours on, with 95% profile confidence intervals of 54–107 and 51–99 mg/L, while published studies only see PG effects at 1.25–2.5% (12,500–25,900 mg/L). It is written for students running embryo toxicology labs and for anyone who wants a worked example of reading dose–response data before publishing a number.

<div class="callout callout-summary">
<p class="callout-title">Quick summary</p>

- Mortality counts are binomial data: analyze them with a binomial GLM (probit or logit) on log concentration, not with ANOVA on percentages.
- With n = 15 embryos, the confidence interval around a 6.7% rate runs from 0.2% to 31.9%, so one dead embryo is not an effect.
- With only one concentration giving a partial response, the LC50 still comes out, but its precision is an illusion: a single dead embryo sets the entire slope.
- The LC50 from this dataset sits roughly 150–350 times below the published effect threshold for PG, so the first question to ask is about the stock solution and the dilution water.

</div>

## 1. Propylene glycol, zebrafish embryos and the FET test

### 1.1. What propylene glycol is

Propylene glycol (propane-1,2-diol, CAS 57-55-6, molar mass 76.09 g/mol) is a diol that mixes with water in any proportion. It serves as a solvent, humectant and carrier in food, pharmaceuticals and cosmetics, and it is the main component of e-cigarette liquids; in the European Union it carries the additive number E 1520.

In 2018 the EFSA ANS Panel re-evaluated E 1520 and kept the acceptable daily intake (ADI) of 25 mg/kg body weight per day that the SCF had set back in 1996 (EFSA ANS Panel, 2018). The toxicological review by Fowles et al. (2013) found no evidence that propylene glycol is carcinogenic, mutagenic or toxic to reproduction and development in humans.

Data are still thin for the early embryo and for sublethal endpoints: growth, hatching time, locomotor behavior, eye development. That is the gap the zebrafish embryo model is meant to fill.

### 1.2. Why *Danio rerio* embryos

Zebrafish embryos develop outside the mother, stay transparent, are small enough to culture in multiwell plates, and finish organogenesis within a few days. The standard staging table of Kimmel et al. (1995) ties each observation point to a named stage: pharyngula around 24–48 hours post-fertilization, hatching around 48–72 hours, early larva from about 72 hours. Roughly 70% of human genes have at least one zebrafish orthologue (Howe et al., 2013), so many developmental pathways in the two species can be compared directly.

Like the [chicken embryo](/en/blog/su-phat-trien-phoi-som-o-chim/), the zebrafish embryo comes from a yolk-rich egg with discoidal cleavage. The difference is that the fish embryo is transparent and grows in 5 mL of medium, so each individual can be scored without opening a shell.

### 1.3. FET and the quantities to report

FET scores four lethality endpoints every 24 hours: coagulation of the egg, failure to form somites, failure of the tail to detach from the yolk, and absence of a heartbeat. Lammer et al. (2009) compared 143 substances and found that FET results correlate well with acute toxicity tests in adult fish; the OECD interlaboratory validation study on 20 substances showed repeatability good enough to standardize the assay (Busquet et al., 2014), and TG 236 was adopted in 2013 (OECD, 2013). The limits have been summarized as well: large molecules cross the chorion poorly, and substances that need metabolic activation tend to be underestimated (Braunbeck et al., 2015).

Three quantities come up constantly: the **LC50**, the concentration lethal to 50% of individuals; the **EC50**, the concentration that causes malformation in 50% of individuals; and the teratogenic index $TI = LC_{50}/EC_{50}$. That index can only be computed when at least one concentration causes malformation without causing death.

## 2. The dataset and how it was re-analyzed

### 2.1. Experimental design

The dataset re-analyzed here comes from an FET experiment run in 2023 at the Animal Cell Technology Laboratory, Faculty of Biology, VNU University of Science, Hanoi. Embryos collected right after spawning were rinsed, screened under a stereomicroscope (from 20×) to remove dead, unfertilized and abnormal ones, then assigned at random to 6-well plates with 15 embryos and 5 mL of solution per well. Exposure started at early cleavage, roughly 1–2.5 hours post-fertilization (Kimmel et al., 1995). The nominal concentrations were 0, 10, 50, 150, 350 and 500 mg/L, prepared from a stock labeled 500 mg/L using distilled water; survival and malformation were scored at 24, 48, 72 and 96 hours.

Two design choices decide how the rest should be read: the diluent was distilled water, and each concentration had a single well, meaning there was no biological replication.

**Table 1.** Cumulative dead embryos out of 15 per concentration

| Time point | 0 mg/L | 10 mg/L | 50 mg/L | 150 mg/L | 350 mg/L | 500 mg/L |
| --- | --- | --- | --- | --- | --- | --- |
| 24 hours | 1 | 1 | 0 | 14 | 15 | 15 |
| 48 hours | 1 | 1 | 0 | 15 | 15 | 15 |
| 72 hours | 1 | 1 | 0 | 15 | 15 | 15 |
| 96 hours | 3 | 1 | 0 | 15 | 15 | 15 |

### 2.2. Analysis steps

```mermaid
flowchart TB
    A["Cumulative deaths / 15<br/>by concentration and time"] --> B["Mortality + Clopper–Pearson CI"]
    A --> C["Fisher exact test<br/>each concentration vs control"]
    A --> D["Binomial GLM, probit and logit<br/>on log10 concentration"]
    D --> E["LC50 + delta CI<br/>and profile likelihood CI"]
    D --> F["Sensitivity analysis:<br/>Abbott, Spearman–Kärber"]
```

Every cell in Table 1 is a binomial variable: k deaths out of n = 15. The exact confidence interval for a binomial proportion is the Clopper–Pearson interval (Clopper & Pearson, 1934), built from the beta distribution:

```python
from scipy import stats

def clopper_pearson(k, n, alpha=0.05):
    """Exact confidence interval for a binomial proportion."""
    lo = 0.0 if k == 0 else stats.beta.ppf(alpha / 2, k, n - k + 1)
    hi = 1.0 if k == n else stats.beta.ppf(1 - alpha / 2, k + 1, n - k)
    return lo * 100, hi * 100

for k in (0, 1, 3, 14, 15):
    print(k, "/15 ->", [round(v, 1) for v in clopper_pearson(k, 15)])
```

To estimate the LC50, use the standard dose–response form: the probability of death is the cumulative distribution function of the normal (probit) or logistic (logit) distribution in log10 concentration,

$$P(\text{death} \mid c) = \Phi\!\big(\beta\,(\log_{10} c - \mu)\big),$$

where $\mu = \log_{10} LC_{50}$ and $\beta$ is the slope. The control group stays out of the model because $\log_{10} 0$ is undefined; background mortality is handled separately through Abbott's correction (Abbott, 1925) as a sensitivity analysis. Two further cross-checks: the trimmed Spearman–Kärber estimate (Hamilton et al., 1977) and a Fisher exact test on each 2 × 2 table against the control. The `drc` package in R makes these models easier to fit (Ritz & Streibig, 2005); the code below writes the likelihood out directly so that each step stays visible.

```python
import numpy as np
from scipy import stats, optimize

N = 15
conc = np.array([10, 50, 150, 350, 500], float)      # control group excluded
x = np.log10(conc)
k24 = np.array([1, 0, 14, 15, 15], float)            # deaths at 24 hours

def neg_loglik(par, k):
    mu, beta = par                                   # mu = log10(LC50)
    p = np.clip(stats.norm.cdf(beta * (x - mu)), 1e-12, 1 - 1e-12)
    return -np.sum(k * np.log(p) + (N - k) * np.log(1 - p))

fit = optimize.minimize(neg_loglik, [2.0, 3.0], args=(k24,), method="Nelder-Mead")
mu, beta = fit.x
print(f"LC50 at 24 hours = {10 ** mu:.1f} mg/L, slope = {beta:.2f}")
```

### 2.3. Why a table of proportions should not go into ANOVA

The familiar move with a 4 × 6 table like Table 1 is to convert it to percentages and run a two-way ANOVA without replication. Doing that here gives F = 1,211.70 for concentration (p close to zero) and F = 1.34 for time (p = 0.299). Three problems keep those numbers from meaning what a reader assumes:

1. **The response is a proportion bounded at both ends.** The variance of a binomial proportion depends on its own expected value, so the assumption of homogeneous variance fails from the start; an arcsine transform does not rescue it, and logistic regression is the right tool (Warton & Hui, 2011).
2. **The four time points are repeated measures on the same 15 embryos.** Cumulative mortality at 48 hours already contains the deaths counted at 24 hours, so the rows are not independent.
3. **Each cell has a single well.** With no real replication, the residual is not experimental error but a concentration × time interaction.

There is also a deeper problem: the conclusion that time has no effect is something ANOVA cannot test. Time has to enter the model as a cumulative process, not as a blocking factor. The conditions for applying ANOVA are set out in [statistical hypothesis testing](/en/blog/kiem-dinh-gia-thiet-thong-ke-trong-nghien-cuu-sinh-hoc/), and what a small p-value actually means is covered in hypothesis testing and p-values.

## 3. Results of the re-analysis

### 3.1. The control group developed on schedule

Before reading any mortality figure, you need to know whether the control group developed normally. According to the observation records for this dataset, control embryos at 24 hours showed spontaneous movement, visible eyes and otoliths, and a tail detached from the yolk; at 48 hours there was a heartbeat, blood flow along the body axis and pigment in the eyes and along the trunk; by 96 hours the larvae had hatched, were swimming freely, and had visible pectoral fins. That sequence matches pharyngula → hatching → early larva in the standard staging table (Kimmel et al., 1995): morphologically, the control group was on schedule. Its problem lies elsewhere: how many embryos were still alive at 96 hours.

### 3.2. Mortality and its uncertainty

**Table 2.** Mortality (%) with 95% Clopper–Pearson confidence intervals, n = 15

| Concentration | 24 hours | 48 and 72 hours | 96 hours |
| --- | --- | --- | --- |
| 0 mg/L | 6.7 (0.2–31.9) | 6.7 (0.2–31.9) | 20.0 (4.3–48.1) |
| 10 mg/L | 6.7 (0.2–31.9) | 6.7 (0.2–31.9) | 6.7 (0.2–31.9) |
| 50 mg/L | 0 (0–21.8) | 0 (0–21.8) | 0 (0–21.8) |
| 150 mg/L | 93.3 (68.1–99.8) | 100 (78.2–100) | 100 (78.2–100) |
| 350 mg/L | 100 (78.2–100) | 100 (78.2–100) | 100 (78.2–100) |
| 500 mg/L | 100 (78.2–100) | 100 (78.2–100) | 100 (78.2–100) |

The response is close to all or nothing. At 50 mg/L no embryo died; at 150 mg/L, 14 of 15 embryos died within the first 24 hours and all 15 were dead from 48 hours on. After the 48-hour mark, mortality barely moved in any well.

The confidence interval column is the part worth reading. A rate of 6.7% (1/15) carries an interval of 0.2–31.9%, and even 100% (15/15) tells you only that true mortality is at least 78.2%. The gap between 0% at 50 mg/L and 6.7% at 10 mg/L is therefore not a signal. Fisher exact tests confirm it: 10 and 50 mg/L do not differ from the control at any time point (p = 1.000 at 24–72 hours; p = 0.598 and p = 0.224 at 96 hours), while 150–500 mg/L differ from the control at p < 0.001.

![Cumulative mortality against log10 concentration at 24 and 96 hours: error bars are 95% Clopper–Pearson confidence intervals (n = 15), solid lines are probit…](/vault-assets/bv-02-oc-tinh-propylene-glycol-tren-phoi-ca-1-en-ed484443.webp)
*Figure 1. Cumulative mortality against log10 concentration at 24 and 96 hours: error bars are 95% Clopper–Pearson confidence intervals (n = 15), solid lines are probit models fitted to the data, and the dotted vertical lines mark the estimated LC50. Points are jittered horizontally so they do not overlap.*

### 3.3. LC50 and its confidence interval

**Table 3.** LC50 (mg/L) estimated three ways, with 95% confidence intervals

| Method | 24 hours | 48–96 hours |
| --- | --- | --- |
| Binomial GLM, probit link | 77.2 (delta 54.6–109.0; profile 53.6–107.0) | 71.6 (delta 50.9–100.6; profile 50.5–99.3) |
| Binomial GLM, logit link | 85.3 (delta 62.7–115.9) | 78.9 (delta 58.7–106.0) |
| Trimmed Spearman–Kärber | 79.6 | 74.6 |

All three methods land between 72 and 85 mg/L. The gap between probit and logit is about 10%: the choice of link function alone shifts the answer more than two decimal places would suggest.

The confidence interval says more than the point estimate. The profile likelihood interval at 24 hours runs from 53.6 to 107.0 mg/L, with an upper bound twice the lower one. And it is **conditional on the binomial assumption within a single well**: it describes variation among the 15 embryos in that well, not variation between embryo batches. With one well per concentration, the second component cannot be estimated at all.

![Profile likelihood curve for the LC50: the increase in deviance when the LC50 is fixed at each value and the slope re-optimized](/vault-assets/bv-02-oc-tinh-propylene-glycol-tren-phoi-ca-2-en-8a90daa8.webp)
*Figure 2. Profile likelihood curve for the LC50: the increase in deviance when the LC50 is fixed at each value and the slope re-optimized; the crossings with the χ²(1) = 3.84 threshold give the 95% confidence interval.*

### 3.4. Where the precision comes from

The probit slope is 3.2 at 24 hours (profile confidence interval 2.2–4.6) and 3.4 from 48 hours on (2.3–4.9). No concentration in the test range falls between 50 and 150 mg/L, so the slope is not set by the transition region of the curve. It is set almost entirely by one detail: exactly one dead embryo in the 10 mg/L well.

Drop that embryo, treating it as background mortality: at 48 hours the remaining data are 0/15 at both 10 and 50 mg/L and 15/15 from 150 mg/L up. This is **complete separation**, a threshold that splits the data into a part where nothing died and a part where everything died, with no concentration straddling it. The steeper the curve, the better the fit, so the maximum likelihood is never reached at a finite value. The slope runs off to infinity, every LC50 between 50 and 150 mg/L fits the data equally well, and the profile confidence interval at 48 hours stretches across almost all of 50–149 mg/L. Software usually raises no error when this happens.

Put differently, 71.6 mg/L is not a computational mistake, but the real information in the dataset amounts to this: **the LC50 lies somewhere between 50 and 150 mg/L under the conditions used**. Narrowing it down requires testing more concentrations inside that gap.

### 3.5. Background mortality correction and the monotonicity trap

When the control group has deaths, standard practice is Abbott's correction: separate observed mortality into a background part and a part caused by the test substance. With the probit model, a 6.67% background at 24 hours pushes the LC50 from 77.2 up to 125.0 mg/L, and a 20% background at 96 hours gives a corrected LC50 of 83.6 mg/L.

Two lessons follow. When only one concentration gives a partial response, a small correction to the background moves the LC50 by more than 60%. And because cumulative mortality never falls, the 96-hour curve has to lie to the left of the 24-hour curve or on top of it, which means **the LC50 must not increase over time**. A table of LC50 values where 96 hours exceeds 48 hours is a sign of the calculation, not of biology: usually a background correction applied to only some time points, or linear interpolation on the concentration scale instead of the log scale. This is the cheapest internal check there is.

### 3.6. No malformation means no EC50

At 10 and 50 mg/L the surviving larvae developed normally through 96 hours, with no malformation on any scored endpoint (necrosis, yolk sac edema, pericardial edema, hemorrhage, spinal or tail curvature, brain edema, eye edema, loss of pigmentation). From 150 mg/L up, nothing was alive to score.

So the EC50 cannot be estimated, and neither can the TI. That follows from the concentration range rather than from any property of PG: between 50 mg/L with no effect and 150 mg/L with near-total death there is no intermediate step, so a malformation-without-death window, if it exists, falls entirely inside that gap. The absence of sublethal malformation also suggests that the effect, if there is one, does not sit in the steps that fix cell fate described in [cell commitment](/en/blog/cell-commitment-and-differential-gene-expression/).

## 4. Comparison with the propylene glycol literature

An LC50 estimate only means something next to what is already known about the substance. The literature on PG in zebrafish embryos is fairly consistent, and it all works at percent-level concentrations.

Massarsky et al. (2017) exposed zebrafish embryos to 1.25% and 2.5% 1,2-propanediol from 6 to 72 hours post-fertilization and found no significant difference in mortality; hatching was lower in the 2.5% group at 48 hours, but the difference was gone by 72 hours; exposed larvae grew less, had more pericardial and yolk sac edema, and 1.25% produced hyperactivity. Shen et al. (2022) tested all three forms, R-, S- and RS-PG: none affected the basic developmental endpoints (embryo movement, hatching, mortality, malformation, heart rate, body length), and only high doses changed eye diameter and locomotor activity. Luo et al. (2024) used 2% PG as a solvent control and still recorded reduced hatching along with morphological changes. Maes et al. (2012) placed PG among the relatively well tolerated solvents in a survey of 14 solvents and carriers; Bhattacharya et al. (2021) showed that PG and vegetable glycerin do not disturb vascular, cartilage or bone development.

Converting to common units: 1.25% is 12,500 mg/L (w/v) or 12,950 mg/L (v/v, density 1.036 g/mL); 2% is 20,000–20,720 mg/L; 2.5% is 25,000–25,900 mg/L. The papers do not state whether they mean w/v or v/v, but the 3.6% difference between the two readings changes none of the conclusions here.

The highest concentration in this dataset is 500 mg/L, that is 0.05% w/v or 6.57 mM, which is 25–50 times below the concentration that Massarsky et al. (2017) report as **not** increasing mortality. The estimated LC50 of 72–85 mg/L sits roughly 150–350 times below the published effect threshold (12,500/85 ≈ 147; 25,000/72 ≈ 347).

![Logarithmic concentration scale: the range covered by this dataset (10–500 mg/L), the estimated LC50, and the PG concentrations published in the zebrafish…](/vault-assets/bv-02-oc-tinh-propylene-glycol-tren-phoi-ca-3-en-1d7bafe0.webp)
*Figure 3. Logarithmic concentration scale: the range covered by this dataset (10–500 mg/L), the estimated LC50, and the PG concentrations published in the zebrafish embryo literature.*

A gap of two to three orders of magnitude is far too large to blame on fish strain, embryo batch or husbandry conditions. For a substance with a specific toxic mechanism, a few-fold difference between laboratories is routine; PG acts as a nonspecific solvent, so a discrepancy this size has no biological explanation.

## 5. Five hypotheses and how to test them

When a result sits two orders of magnitude away from the literature, the job is to list hypotheses with predictions that separate them, not to settle on one explanation right away.

**Table 4.** Hypotheses for the gap with the literature, ordered by plausibility

| # | Hypothesis | Testable prediction | How to check |
| --- | --- | --- | --- |
| H1 | The stock was more concentrated than its label (for example computed in g/L or as percent by volume) | The wells labeled 150–500 mg/L actually held a few percent PG, right in the known lethal range | Review how the stock was prepared; measure the density of any retained solution |
| H2 | Distilled water as diluent raised background mortality | High background in every well, control included | Repeat with reconstituted dilution water and compare control survival |
| H3 | Contaminants in the stock solution or the glassware | Effect scales with the volume of stock added, matching the observed gradient | Chemical analysis of the stock; run a blank with solvent only |
| H4 | Differences in embryo batch, temperature or embryo density | Swings of a few tens of percent between replicates | Three independent replicates with a temperature log |
| H5 | PG really is more toxic under these conditions | Repeats give an LC50 of the same magnitude once concentrations are verified | Repeat with measured concentrations; if it reproduces, report it as an exception |

H2 explains the background but not the gradient, since the distilled water was the same in every well. On the osmotic side, PG at 150 mg/L is only 1.97 mM (about 2 mOsm/kg), far too little to create differences between wells. Only H1 and H3 produce the kind of gradient actually observed, and H1 is the cheapest to check.

## 6. Test validity and how to redesign the experiment

### 6.1. Checking against the TG 236 criteria

TG 236 calls for 20 embryos per concentration, one embryo per well, at least five concentrations plus a control, along with validity criteria the test must meet before its results can be used (OECD, 2013). The parameters in the table below were cross-checked against OECD summary documents and against Pinto et al. (2025), not against the full text of TG 236.

**Table 5.** TG 236 criteria and the status of this dataset

| Criterion | Requirement | This dataset |
| --- | --- | --- |
| Embryos per concentration | 20 embryos, one per well | 15 embryos sharing one well — not met |
| Number of concentrations | at least 5 concentrations plus a control | 5 concentrations plus control — met |
| Control survival | ≥ 90% | 80% at 96 hours — not met |
| Positive control | 3,4-dichloroaniline, mortality ≥ 30% | none — batch sensitivity unknown |
| Dilution water | reconstituted dilution water per standard FET practice | distilled water — departs from the standard |
| Measured concentrations | should be confirmed analytically | none; all concentrations are nominal |
| Fertilization rate, temperature, pH, dissolved oxygen | ≥ 70%; 26 ± 1 °C; recorded throughout the test | not recorded |

Control survival of 80% at 96 hours is by itself enough to call the dataset invalid: once 20% of control embryos die, the deaths caused by the test substance cannot be separated from those caused by the culture conditions.

### 6.2. Redesigning the experiment

Five changes, ordered by how much they matter:

1. **Concentrations evenly spaced on a log scale** with a factor of roughly 1.8–2.2, covering the 50–150 mg/L window, or covering 0.5–5% if you follow the literature. At least two or three concentrations need to give partial mortality.
2. **Enough embryos and enough replication**: 20 embryos per concentration and at least three independent replicates on different embryo batches, so the confidence interval reflects between-batch variation.
3. **A 3,4-dichloroaniline positive control** in every run, to show whether the embryo batch has normal sensitivity.
4. **Reconstituted dilution water**, a log of temperature, pH and dissolved oxygen, and analytical confirmation of concentration at least at both ends of the range.
5. **Sublethal endpoints added**: hatching time, heart rate, body length, locomotion — the endpoints that pick up PG effects while mortality stays flat (Massarsky et al., 2017; Shen et al., 2022).

On the analysis side, fit a dose–response model from the outset (Ritz & Streibig, 2005) and report the LC50 together with its confidence interval, the estimation method and the link function. An LC50 reported without its method is one nobody can check.

## 7. What FET data can say about PG safety

A single FET dataset cannot answer a human safety question, least of all one that fails the validity criteria. A common move is to put human PG intake next to the concentration that kills fish embryos and conclude that the substance is safe. Those two numbers are not directly comparable: intake is measured in mg/kg body weight per day, concentration in the well in mg/L of medium, and the bridge between them runs through internal dose, the concentration in blood or tissue. An embryo bathed in solution for 96 hours is also not equivalent to a person who eats a quantity of a substance, metabolizes it and excretes it.

The right reference point is the regulatory assessment: an ADI of 25 mg/kg body weight per day, a highest P95 exposure of 23.3 mg/kg body weight per day in children aged 3–9, with no population group exceeding the ADI (EFSA ANS Panel, 2018), together with a review that found no evidence of reproductive or developmental toxicity in humans (Fowles et al., 2013). The value of FET data lies elsewhere: relative comparison between substances within one test system, and catching effects at a developmental stage that adult testing misses.

## 8. Conclusion

This dataset supports one statement: under the conditions used there was a very sharp boundary between 50 and 150 mg/L, and that boundary tracked concentration rather than chance. It does not support attaching an LC50 to the name propylene glycol, for three reasons taken together: no concentration fell in the transition region, the control group failed the validity criteria, and the result departs from the literature by 150–350 times in a direction biology cannot explain.

Three habits carry over to any dose–response test, and none of them costs an extra embryo. Set the concentration range on a log scale so that at least two points give a partial response. Choose the model from the data type, not from spreadsheet habit. Before reporting, check monotonicity over time, the width of the confidence interval, and the distance from the published literature.

## References

Abbott, W. S. (1925). A method of computing the effectiveness of an insecticide. *Journal of Economic Entomology, 18*(2), 265–267. https://doi.org/10.1093/jee/18.2.265a

Bhattacharya, B., Narain, V., & Bondesson, M. (2021). E-cigarette vaping liquids and the flavoring chemical cinnamaldehyde perturb bone, cartilage and vascular development in zebrafish embryos. *Aquatic Toxicology, 240*, 105995. https://doi.org/10.1016/j.aquatox.2021.105995

Braunbeck, T., Kais, B., Lammer, E., Otte, J., Schneider, K., Stengel, D., & Strecker, R. (2015). The fish embryo test (FET): Origin, applications, and future. *Environmental Science and Pollution Research, 22*(21), 16247–16261. https://doi.org/10.1007/s11356-014-3814-7

Busquet, F., Strecker, R., Rawlings, J. M., Belanger, S. E., Braunbeck, T., Carr, G. J., Cenijn, P., Fochtman, P., Gourmelon, A., Hübler, N., Kleensang, A., Knöbel, M., Kussatz, C., Legler, J., Lillicrap, A., Martínez-Jerónimo, F., Polleichtner, C., Rzodeczko, H., Salinas, E., … Halder, M. (2014). OECD validation study to assess intra- and inter-laboratory reproducibility of the zebrafish embryo toxicity test for acute aquatic toxicity testing. *Regulatory Toxicology and Pharmacology, 69*(3), 496–511. https://doi.org/10.1016/j.yrtph.2014.05.018

Clopper, C. J., & Pearson, E. S. (1934). The use of confidence or fiducial limits illustrated in the case of the binomial. *Biometrika, 26*(4), 404–413. https://doi.org/10.1093/biomet/26.4.404

EFSA Panel on Food Additives and Nutrient Sources added to Food (ANS). (2018). Re-evaluation of propane-1,2-diol (E 1520) as a food additive. *EFSA Journal, 16*(4), e05235. https://doi.org/10.2903/j.efsa.2018.5235

Fowles, J. R., Banton, M. I., & Pottenger, L. H. (2013). A toxicological review of the propylene glycols. *Critical Reviews in Toxicology, 43*(4), 363–390. https://doi.org/10.3109/10408444.2013.792328

Hamilton, M. A., Russo, R. C., & Thurston, R. V. (1977). Trimmed Spearman–Karber method for estimating median lethal concentrations in toxicity bioassays. *Environmental Science & Technology, 11*(7), 714–719. https://doi.org/10.1021/es60130a004

Howe, K., Clark, M. D., Torroja, C. F., Torrance, J., Berthelot, C., Muffato, M., Collins, J. E., Humphray, S., McLaren, K., Matthews, L., McLaren, S., Sealy, I., Caccamo, M., Churcher, C., Scott, C., Barrett, J. C., Koch, R., Rauch, G.-J., White, S., … Stemple, D. L. (2013). The zebrafish reference genome sequence and its relationship to the human genome. *Nature, 496*(7446), 498–503. https://doi.org/10.1038/nature12111

Kimmel, C. B., Ballard, W. W., Kimmel, S. R., Ullmann, B., & Schilling, T. F. (1995). Stages of embryonic development of the zebrafish. *Developmental Dynamics, 203*(3), 253–310. https://doi.org/10.1002/aja.1002030302

Lammer, E., Carr, G. J., Wendler, K., Rawlings, J. M., Belanger, S. E., & Braunbeck, T. (2009). Is the fish embryo toxicity test (FET) with the zebrafish (*Danio rerio*) a potential alternative for the fish acute toxicity test? *Comparative Biochemistry and Physiology Part C: Toxicology & Pharmacology, 149*(2), 196–209. https://doi.org/10.1016/j.cbpc.2008.11.006

Luo, R., He, C., He, J., Li, Z., Wang, Y., Hou, M., Li, P., Yu, W., Cheng, S., & Song, Z. (2024). Acute toxicology on *Danio rerio* embryo and adult from Chinese traditional medicine preparation Danggui Shaoyao san. *Journal of Ethnopharmacology, 321*, 117528. https://doi.org/10.1016/j.jep.2023.117528

Maes, J., Verlooy, L., Buenafe, O. E., de Witte, P. A. M., Esguerra, C. V., & Crawford, A. D. (2012). Evaluation of 14 organic solvents and carriers for screening applications in zebrafish embryos and larvae. *PLoS ONE, 7*(10), e43850. https://doi.org/10.1371/journal.pone.0043850

Massarsky, A., Abdel, A., Glazer, L., Levin, E. D., & Di Giulio, R. T. (2017). Exposure to 1,2-propanediol impacts early development of zebrafish (*Danio rerio*) and induces hyperactivity. *Zebrafish, 14*(3), 216–222. https://doi.org/10.1089/zeb.2016.1400

OECD. (2013). *Test No. 236: Fish embryo acute toxicity (FET) test*. OECD Guidelines for the Testing of Chemicals, Section 2. OECD Publishing. https://doi.org/10.1787/9789264203709-en

Pinto, J. N., Pereira, A., Silva, A. R. R., Cardoso, D. N., Mostafaie, A., Campos, F., Rehan, I., Moreira, O., Lopes, I. G., Murta, D., Afonso, A., Oliveira, M., Silvério, K. S., Santos, M. T., Carvalho, F., Almeida, A., & Loureiro, S. (2025). A comprehensive ecotoxicological evaluation of a treated olive mill wastewater and obtained sludge. *Toxics, 13*(8), 648. https://doi.org/10.3390/toxics13080648

Ritz, C., & Streibig, J. C. (2005). Bioassay analysis using R. *Journal of Statistical Software, 12*(5), 1–22. https://doi.org/10.18637/jss.v012.i05

Shen, C., Zhao, X., He, C., & Zuo, Z. (2022). Developmental toxicity and neurotoxicity assessment of R-, S-, and RS-propylene glycol enantiomers in zebrafish (*Danio rerio*) larvae. *Environmental Science and Pollution Research, 29*(20), 30537–30547. https://doi.org/10.1007/s11356-021-17538-8

Warton, D. I., & Hui, F. K. C. (2011). The arcsine is asinine: The analysis of proportions in ecology. *Ecology, 92*(1), 3–10. https://doi.org/10.1890/10-0340.1
