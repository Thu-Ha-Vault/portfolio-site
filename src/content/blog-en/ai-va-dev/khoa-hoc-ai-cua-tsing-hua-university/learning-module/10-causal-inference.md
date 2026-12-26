---
title: >-
  Causal Inference in Education: RCT, IV, DID, RD and PSM Through Classic
  Studies
type: article
tags:
  - article
  - ai-development
  - causal-inference
  - econometrics
  - economics-of-education
section: AI và DEV
folder: AI và DEV / Khoá học AI của Tsing Hua University / Learning Module
vaultPath: >-
  Projects/Portfolio Website/Bài viết/AI và DEV/BV - 10 - Causal Inference
  (EN).md
url: /en/blog/causal-inference/
topic: ai-development
updated: '2026-11-29'
date: '2026-11-29'
status: draft
order: 10
lang: en
translationUrl: /blog/causal-inference/
translationTitle: >-
  Suy luận nhân quả trong giáo dục: RCT, IV, DID, RD và PSM qua nghiên cứu kinh
  điển
description: >-
  Causal inference for education research: assumptions, diagnostics and pitfalls
  of RCT, IV, DID, RD and PSM in classic studies, with Python code.
isIndex: false
---
Causal inference is the set of research designs that separates the true effect of an education intervention from the gap created by selection, because for each student we only ever observe one of two potential outcomes. The five main families are randomized controlled trials (RCT), instrumental variables (IV), difference-in-differences (DID), regression discontinuity (RD), and methods that rely on observed covariates (stratification, PSM, IPW, AIPW); they differ in their source of exogenous variation and in the untestable assumption each one has to accept. Three numbers from the classic studies themselves show those limits: the schooling gap by quarter of birth in Angrist and Krueger's study is only about 0.1 years; Dynarski's DID estimate is 0.182 (SE 0.096), significant only at the 10% level; and the class-size effect from Maimonides' rule does not replicate in Israeli data from 2002–2011. This guide is for graduate students writing a quantitative thesis, education policy evaluators, and data analysts who already know OLS regression, and it comes with an assumptions table, simulations, and runnable Python code.

<div class="callout callout-note">
<p class="callout-title">Quick summary</p>

- Difference in group means = effect on the treated + selection bias; every causal design is an attempt to drive the second term to zero.
- No method is an absolute "gold standard": each design trades one untestable assumption for another.
- IV and RD usually estimate a local effect (LATE), not the average effect for the whole population.
- Required diagnostics: first-stage F, pre-treatment trends, running-variable density, covariate balance, sensitivity to unobserved confounders.
- The article ends with a 12-question checklist for vetting a study before you write the word "effect."

</div>

## 1. What causal inference is: why a difference in means is not yet an effect

Students at selective schools usually score higher than students at ordinary schools. The policy question is not "how big is the gap" but "how much of that gap is due to the school." Take a student from a rural area who gets into a good urban school. The data tell us her scores after three years at the new school, but we can never observe the scores of that same student had she stayed at her old one. That unobserved outcome is called the counterfactual. Holland (1986) called the impossibility of observing both outcomes for the same individual the fundamental problem of causal inference.

Because individual counterfactuals are missing, research has to compare averages across groups. Angrist and Pischke (2009) write this comparison as a simple identity:

$$E[Y_i \mid D_i=1] - E[Y_i \mid D_i=0] = \underbrace{E[Y_{1i} - Y_{0i} \mid D_i=1]}_{\text{ATT}} + \underbrace{E[Y_{0i} \mid D_i=1] - E[Y_{0i} \mid D_i=0]}_{\text{selection bias}}$$

The left side is what you can compute from data. The first term on the right is the average treatment effect on the treated (ATT). The second term is selection bias: the difference between the two groups *even if nobody had been treated*. In the school example, better-off families find it easier to get their children into good schools and also invest more in learning at home. Then $E[Y_{0i} \mid D_i=1] > E[Y_{0i} \mid D_i=0]$, selection bias is positive, and the raw gap overstates the school's effect.

In regression language, this is omitted variable bias (OVB). Suppose wages depend on schooling and ability, but ability isn't measured, so it ends up in the error term. The OLS coefficient on schooling then converges to $\beta + \text{Cov}(X, \varepsilon)/\text{Var}(X)$: the true effect plus a piece driven by the correlation between ability and schooling. The directed acyclic graph (DAG) below, in Pearl's (2000) notation, shows that structure: ability is a "backdoor path" linking schooling to wages.

```mermaid
flowchart TB
    A["Ability (unobserved)"] --> S["Schooling"]
    A --> W["Wages"]
    S --> W
```

Starting in the 1990s, applied economics shifted its focus from estimation technique to research design. Angrist and Pischke (2010) call this the "credibility revolution": an estimate is credible because its source of variation resembles an experiment, not because the model has lots of controls. There is one more line to draw, between prediction and intervention. A prediction problem, like the models used in [data mining](/en/blog/data-mining/), asks "what will happen"; a stable correlation is good enough. An intervention problem asks "what will happen if we change X"; answering it requires knowing which part of the variation in X is exogenous.

## 2. The common framework: potential outcomes, ATE/ATT/LATE, and the assumptions table

### 2.1. Potential outcomes

Rubin's (1974) potential outcomes framework assigns each individual $i$ two outcomes: $Y_{1i}$ if treated and $Y_{0i}$ if not. With $D_i \in \{0, 1\}$ as treatment status, the observed outcome is

$$Y_i = Y_{0i} + (Y_{1i} - Y_{0i})\,D_i .$$

The individual effect $Y_{1i} - Y_{0i}$ is never observed, so every method targets some average of it.

### 2.2. Three parameters: ATE, ATT, and LATE

- **ATE** (average treatment effect): $E[Y_{1i} - Y_{0i}]$ over the whole population.
- **ATT** (average treatment effect on the treated): the average among those who actually received treatment.
- **LATE** (local average treatment effect): the average among compliers, the people whose treatment status changes because of the instrument. Imbens and Angrist (1994) showed that IV estimates this parameter under an added monotonicity assumption: the instrument doesn't push anyone in the opposite direction.

The three coincide when the effect is the same for everyone, or in a perfect RCT with full compliance (then ATE = ATT). When effects vary across individuals, choosing a method also means choosing a parameter. An IV study can be fully correct in its identification and still speak only about compliers, a group that may look very different from the people a policy is meant to reach.

### 2.3. SUTVA and spillovers

The framework above quietly assumes SUTVA (stable unit treatment value assumption): a student's outcome depends only on her own treatment. In schools this assumption breaks easily. If students in the treatment group share learning software with classmates in the control group, the control group gets part of the treatment too, and the difference between groups understates the effect. The usual fix is to randomize at the class or school level instead of the student level, at the price of the cluster-design problems covered in section 3.

### 2.4. The assumptions table for the five methods

Table 1 is the backbone of this article. Each row is a family of methods; the "testable" column lists what the data let you check, and the "argued only" column holds the assumptions that have to rest on knowledge of the setting.

**Table 1. Five families of causal methods by source of variation and assumptions (compiled from Imbens & Wooldridge, 2009; Angrist & Pischke, 2009)**

| Method | Source of variation | Assumption that can only be argued | Part testable with data | Parameter | Original study in this article |
|---|---|---|---|---|---|
| RCT | Lottery | No spillovers, no selective attrition | Covariate balance, compliance rate | ATE (ITT with noncompliance) | Krueger (1999); Angrist et al. (2009) |
| IV | Instrument shifts treatment | Exclusion restriction, monotonicity | First stage (F, partial R²), placebo | LATE | Angrist & Krueger (1991) |
| DID | Policy changes over time for one group | Parallel trends after treatment | Pre-treatment trends, event study | ATT | Dynarski (2003); Gruber (1994) |
| RD | Cutoff on a running variable | Nothing else changes at the cutoff | Running-variable density, covariate continuity | Local effect at the cutoff | Angrist & Lavy (1999) |
| Stratification, PSM, IPW, AIPW | Observed covariates | Unconfoundedness (no hidden confounders) | Overlap, balance after matching | ATE or ATT | Rosenbaum & Rubin (1983) |

<div class="callout callout-warning">
<p class="callout-title">Good controls and bad controls</p>

Only control for variables determined *before* treatment. A variable affected by treatment, such as occupation or job title when studying the effect of schooling on wages, is a "bad control." In the DAG, if occupation is affected by both schooling and ability, putting it in the regression conditions on a collider: it opens a spurious path between schooling and ability and creates bias even where there was none to begin with (Pearl, 2000). More controls are not always safer.

</div>

## 3. RCTs: the benchmark and its cracks in the field

### 3.1. Why a lottery works

When treatment is assigned at random, $D_i$ is independent of $(Y_{1i}, Y_{0i})$. The selection-bias term in the identity from section 1 equals zero, and the difference in means between the two groups correctly estimates the effect (Angrist & Pischke, 2009). Adding covariates measured before treatment to the regression doesn't change the expected value of the treatment coefficient, but it shrinks the residual variance, so the standard error falls. In education, the pretest score is usually the strongest covariate. Covariates measured *after* the lottery stay out, for the reason given in the "bad control" box above.

Tennessee STAR is the classic example. Starting in the 1985–1986 school year, about 11,600 kindergarten students and their teachers were randomly assigned to three class types: small classes, regular classes, and regular classes with a teacher's aide (Krueger, 1999). The field was messier than the design on paper: some students switched classes after assignment, so the analysis relies on the originally assigned class rather than the class a student actually sat in.

### 3.2. When participants don't comply: ITT and the Wald estimator

Most education experiments only *offer* participation. Some people who are offered never show up (no-shows), and some in the control group find a way in. Comparing by assigned group (intention-to-treat, ITT) keeps the benefit of the lottery, but it measures the effect of the *offer*, not of the program. Bloom (1984) proposed dividing the ITT by the difference in actual participation rates between the two groups:

$$\text{Wald} = \frac{E[Y \mid Z=1] - E[Y \mid Z=0]}{E[D \mid Z=1] - E[D \mid Z=0]},$$

where $Z$ is random assignment and $D$ is actual receipt of treatment. Angrist, Imbens, and Rubin (1996) showed that this is an IV estimator, with the lottery as the instrument, and that it measures the effect on compliers.

```mermaid
flowchart TB
    Z["Random assignment Z"] --> C["Compliers: take part when offered"]
    Z --> AT["Always-takers: always take part"]
    Z --> NT["Never-takers: never take part"]
    C --> E["Wald = ITT / difference in take-up = effect on compliers"]
```

The Student Achievement and Retention Project by Angrist, Lang, and Oreopoulos (2009) illustrates both layers of the problem. First-year students at a Canadian university were randomly assigned to a group offered academic support services, a group offered cash rewards for grades, a group offered both, or a control group. The combined package raised grades and academic standing for women but had no effect for men (Angrist et al., 2009). Because students were *offered* the services rather than required to use them, you have to keep the effect of the offer apart from the effect of actually taking part. Despite the easily confused acronym, this project is separate from the Tennessee STAR class-size experiment.

### 3.3. Cluster randomized trials

Education interventions are usually assigned by class or school. Students in the same class resemble each other more than students in different classes, which is measured by the intraclass correlation (ICC, written $\rho$). Ignore this structure and OLS understates the standard errors (Moulton, 1986). The variance inflation, called the design effect, for clusters of size $m$ is:

$$\text{DE} = 1 + (m - 1)\rho .$$

**Table 2. Design effect for classes of 30 students (arithmetic illustration, own calculation)**

| ICC ($\rho$) | Design effect | Standard error inflated by | 1,000 students are equivalent to |
|---|---|---|---|
| 0.05 | 2.45 | 1.57× | ≈ 408 independent observations |
| 0.10 | 3.90 | 1.97× | ≈ 256 independent observations |
| 0.20 | 6.80 | 2.61× | ≈ 147 independent observations |

The practical consequence: with an ICC of just 0.10, a thousand students in 33 classes carry the information of about 256 independent students. Raudenbush (1997) showed that the power of a cluster trial depends mainly on the number of clusters, so adding schools usually pays off more than adding students per school. For planning, take ICC values from empirical compilations such as Hedges and Hedberg (2007) for academic achievement rather than guessing.

The Success for All trial is a large cluster RCT. In the first year, 41 schools were randomized; the school-level effect was close to 1/4 of a standard deviation on the Word Attack test, with no difference on the other three reading measures (Borman et al., 2005). The final results, with a sample in 35 schools, showed effects of up to about 1/3 of a standard deviation (Borman et al., 2007).

### 3.4. Threats

Beyond noncompliance and clustering, education RCTs also face spillovers between groups; Hawthorne effects (the treatment group changes behavior because it knows it is being watched); John Henry effects (the control group tries harder so as "not to lose"); crossover (students switching groups); differential attrition between the two groups; ethical limits when an intervention could cause harm; and cost. These limits are why the methods in sections 4–7 exist. Anyone used to A/B testing in [marketing measurement](/en/blog/assess-for-success-marketing-analytics-and-measurement/) will recognize the same logic, except that in education the unit of randomization is usually a class or school rather than an individual user. EdTech trials, such as those of [intelligent tutoring](/en/blog/artificial-intelligence-in-education/) systems, should be read through the same questions: who was randomized, who actually used the product, and do the standard errors account for clustering?

## 4. Instrumental variables: Angrist & Krueger (1991) and the weak-instrument lesson

### 4.1. Two conditions for an instrument

An instrument $Z$ has to meet two conditions. First, relevance: $Z$ affects the endogenous variable $X$; you can check this with a first-stage regression. Second, the exclusion restriction: $Z$ affects the outcome $Y$ only through $X$ and is uncorrelated with the error term. When the number of instruments equals the number of endogenous variables, the second condition can't be tested; it can only be argued from knowledge of the setting and indirect checks.

### 4.2. The quarter-of-birth design

Angrist and Krueger (1991) exploited an administrative detail. In the United States, children enter first grade based on the calendar year of their birth, while compulsory schooling laws let students drop out once they reach a certain age. People born early in the year start school at an older age, so by the time they can legally leave they have completed slightly less schooling. Quarter of birth therefore shifts years of schooling, and if quarter of birth itself doesn't affect earnings through any other channel, it is an instrument for schooling.

**Table 3. Wald estimates by quarter of birth: people born in Q1 vs. Q2–4 (Angrist & Krueger, 1991, Table III)**

| Sample | Schooling difference (years) | Wald (return) | OLS | N |
|---|---|---|---|---|
| Men born 1920–1929, 1970 Census | −0.1256 (0.0155) | 0.0715 (0.0219) | 0.0801 (0.0004) | 247,199 |
| Men born 1930–1939, 1980 Census | −0.1088 (0.0132) | 0.1020 (0.0239) | 0.0709 (0.0003) | 327,509 |

*Note: standard errors in parentheses. Wald = difference in log weekly wages divided by difference in years of schooling.*

Three things in this table deserve a close read. First, the first stage is tiny: people born in Q1 have only about 0.1 fewer years of schooling, less than two months of school. Second, the price of IV is precision: the standard error of the Wald estimate is roughly 55–80 times that of OLS, even with samples of more than two hundred thousand people. Third, IV is not always larger than OLS: for the 1930–1939 cohort the Wald estimate exceeds OLS, but for the 1920–1929 cohort it is smaller. There is no general rule that "2SLS ≥ OLS"; the direction of the gap depends on the structure of the bias and on who the compliers are.

### 4.3. An indirect check of the exclusion restriction

The exclusion restriction can't be tested directly, but you can test one of its implications. College graduates are not bound by compulsory schooling laws. If quarter of birth affects earnings only through compulsory schooling, then within this group quarter of birth should be unrelated to earnings. Angrist and Krueger (1991) found no relationship between season of birth and earnings among college graduates. This is a textbook placebo check: find a group where the channel is "switched off," then see whether the instrument still correlates with the outcome.

### 4.4. Whose effect does IV estimate?

Under the LATE framework (Imbens & Angrist, 1994; Angrist et al., 1996), the quarter-of-birth IV measures the return to schooling for people *whom the law kept in school a little longer*, that is, those who intended to leave early. It is not the return for every worker, nor for people who go to college. When comparing it with OLS, keep in mind that the two numbers describe two different populations. The theory of returns to education (human capital vs. signaling) is covered in the article on [the economics of education](/en/blog/economics-of-education/); here quarter of birth is just a technical case.

### 4.5. Weak instruments and how diagnostics evolved

Bound, Jaeger, and Baker (1993, 1995) pointed out a serious problem: when an instrument explains very little of the variation in the endogenous variable, even a slight correlation between the instrument and the error is enough to make IV inconsistent; in finite samples, the IV estimate is biased toward OLS. So quarter of birth is both a clever design and the classic example of a weak instrument. The authors applied this critique to the quarter-of-birth study itself, especially the specifications with dozens of quarter-of-birth × year-of-birth interactions, and recommended always reporting the partial R² and F of the first stage.

Figure 1 reproduces the phenomenon with a simulation (simulated data, not the original paper's data). The true return is set at 0.10; unobserved ability biases OLS upward to about 0.23. With a strong instrument, 2SLS centers on the true value. With one weak instrument, the 2SLS distribution is very wide (about 90% of replications fall between −2.3 and 3.0). With 30 weak instruments, 29 of them pure noise, the median 2SLS estimate is 0.226, almost identical to OLS.

![2,000 simulation replications, n = 2,000 each: distribution of OLS and 2SLS with a strong instrument, one weak instrument, and 30 weak instruments (simulated…](/vault-assets/bv-10-causal-inference-1-en-c052c675.webp)
*Figure 1. 2,000 simulation replications, n = 2,000 each: distribution of OLS and 2SLS with a strong instrument, one weak instrument, and 30 weak instruments (simulated data, seed 2026).*

Diagnostic practice has gone through three stages. Staiger and Stock (1997) proposed the rule of thumb F > 10 for the first stage. Stock and Yogo (2005) built critical-value tables based on the tolerable bias or test-size distortion. Andrews, Stock, and Sun (2019) reviewed modern practice and recommended weak-IV-robust inference, such as Anderson–Rubin confidence intervals, instead of screening on F alone. Lee and colleagues (2022) showed that the usual 2SLS t-test is distorted even when F exceeds 10 and proposed an adjustment based on the first-stage F (the tF procedure); applied to 61 papers published in the *American Economic Review*, for a quarter of the specifications the adjusted standard errors were at least 49% larger than conventional 2SLS standard errors at the 5% level and at least 136% larger at the 1% level.

A minimal IV report today includes: the first-stage coefficient and effective F; the 2SLS estimate with a weak-IV-robust confidence interval; and a comparison with LIML when there are many instruments.

### 4.6. Multiple instruments, overidentification tests, and endogeneity tests

Dee (2004) studied the civic returns to education using two sources of variation: the availability of junior/community colleges and changes in child labor laws, and found that schooling has a large, significant effect on voting. When there are more instruments than endogenous variables, you can run a Hansen J test. But read it correctly: rejecting the null tells you only that *at least one* instrument is invalid, not which one; failing to reject doesn't prove all instruments are valid either, since they may all be biased in the same direction.

The Durbin–Wu–Hausman endogeneity test compares OLS with IV. The hypothesis is stated in terms of parameters: $H_0: \text{plim}\,\hat\beta_{OLS} = \text{plim}\,\hat\beta_{IV}$, not in terms of the two estimates. Failing to reject $H_0$ does not mean $X$ is exogenous; with weak instruments, this test has low power.

<div class="callout callout-warning">
<p class="callout-title">The manual 2SLS trap</p>

Running two OLS regressions by hand (regress $X$ on $Z$, take $\hat X$, then regress $Y$ on $\hat X$) gives the right coefficient but the wrong standard errors, because the second-stage residuals are computed with $\hat X$ instead of $X$ (Angrist & Pischke, 2009). Use a dedicated command instead: `ivregress 2sls` in Stata, `fixest::feols()` or `ivreg::ivreg()` in R, or the 2SLS function in section 8.

</div>

## 5. Difference-in-differences: from Dynarski's 2×2 table to staggered DID

### 5.1. The 2×2 table

In 1982, the U.S. Congress eliminated the Social Security Student Benefit (SSSB), a payment for college-going children of Social Security beneficiaries who had died, retired, or become disabled. Dynarski used having a deceased father as a proxy for benefit eligibility and compared outcomes before and after the program ended.

**Table 4. Share attending college by age 23 (Dynarski, 2001, Tables 1–2)**

| Group | High school seniors 1979–1981 (benefit available) | 1982–1983 (benefit eliminated) | Difference |
|---|---|---|---|
| Father deceased | 0.560 | 0.352 | −0.208 |
| Father not deceased | 0.502 | 0.476 | −0.026 |
| **Difference-in-differences** | | | **−0.182** |

The DID estimate of the benefit's effect is 0.182 with a standard error of 0.096 (N = 3,986, with NLSY sample weights); adding covariates gives 0.219 (SE 0.102) (Dynarski, 2001). With t ≈ 1.9, the main result is significant only at the 10% level. That is still valuable evidence, but it should be described with the right level of confidence.

```python
# Dynarski (2001) 2x2 table: share attending college by age 23
table = {("father_dead", "before"): 0.560, ("father_dead", "after"): 0.352,
         ("father_alive", "before"): 0.502, ("father_alive", "after"): 0.476}
did = (table[("father_dead", "after")] - table[("father_dead", "before")]) \
    - (table[("father_alive", "after")] - table[("father_alive", "before")])
print(f"DID = {did:.3f}")            # -0.182: losing the benefit lowers college attendance
print(f"t ≈ {0.182 / 0.096:.2f}")     # SE = 0.096 -> significant only at the 10% level

# Gruber (1994) DDD, log hourly wage
dd_treated, dd_control = -0.062, -0.008
print(f"DDD = {dd_treated - dd_control:.3f}")   # -0.054

# Design effect for a cluster design: m students per class, ICC = rho
def design_effect(m, rho):
    return 1 + (m - 1) * rho
for rho in (0.05, 0.10, 0.20):
    de = design_effect(30, rho)
    print(f"rho={rho:.2f}: DE={de:.2f}, SE inflated {de ** 0.5:.2f}x, "
          f"1,000 students ≈ {1000 / de:.0f} independent observations")
```

In policy units, the 2001 working paper (in 2000 dollars) gives about 3.6 percentage points in the probability of attending college per $1,000 of aid; the average benefit for children of deceased parents was $6,700 in 1980 (Dynarski, 2001). The version published in the *American Economic Review* (in 1998 dollars) reports about 4 percentage points in college attendance and 0.16 additional years of schooling per $1,000 (Dynarski, 2003). The 0.16 here is *years of schooling*, not the DID coefficient. When you cite these figures, say which version and which units you are using.

### 5.2. Assumptions and three ways to check them

DID rests on three assumptions: the policy shock is exogenous to the outcome; no other shock happens at the same time and hits only one group; and parallel trends, meaning that without the policy the two groups would have changed in the same way. The last assumption concerns the counterfactual *after* treatment, so it can't be tested directly. There are three indirect checks: plot the two groups' trends over several pre-treatment periods; run an event study with lags and leads to see whether the pre-treatment coefficients are close to zero; and run placebo tests on outcomes the policy could not have affected.

Event studies are especially useful when a policy takes effect at different times. Autor (2003) studied how U.S. state courts, one after another, recognized exceptions to the employment-at-will doctrine, and how much this change contributed to the growth of employment outsourcing. The staggered adoption across states makes it possible to plot the effect year by year before and after the exceptions took effect.

On standard errors, Bertrand, Duflo, and Mullainathan (2004) showed that most DID studies use long time series with serially correlated outcomes but ignore the resulting bias in conventional standard errors, which leads to rejecting the null far too often. The minimum fix is to cluster standard errors at the level where the policy is assigned (state, province, school).

### 5.3. Staggered DID: when TWFE can no longer be read as an effect

For years, standard practice was to estimate a two-way fixed effects (TWFE) model: $Y_{it} = \alpha_i + \lambda_t + \delta D_{it} + \varepsilon_{it}$. Goodman-Bacon (2021) showed that when treatment timing is staggered, $\hat\delta$ is a weighted average of every 2×2 comparison in the data, including comparisons that use *already* treated units as controls. Reading $\hat\delta$ as a causal effect requires both parallel trends and effects that are constant over time. When effects grow over time, the "already treated as control" comparisons can pull the estimate far off, even flipping its sign.

Figure 2 illustrates this with a simulation. Two groups of units start treatment in period 3 and period 7, and the effect grows by 0.5 each period. The true average ATT is 1.92, but static TWFE gives −0.14. Group-time estimates that use only *not-yet*-treated units as controls, in the spirit of Callaway and Sant'Anna (2021), track the true effect path closely.

![Simulation with 400 units, 10 periods, two groups treated in period 3 and period 7, no never-treated group (seed 7)](/vault-assets/bv-10-causal-inference-2-en-c3b8edbd.webp)
*Figure 2. Simulation with 400 units, 10 periods, two groups treated in period 3 and period 7, no never-treated group (seed 7). Static TWFE gets the sign wrong even though every true effect is positive.*

Alternative estimators are already available in software: Callaway and Sant'Anna (2021) compute group-time effects and then aggregate them; Sun and Abraham (2021) correct event studies when effects differ across groups; de Chaisemartin and D'Haultfœuille (2020) propose an estimator built on changes in treatment status. Roth and colleagues (2023) synthesize this whole literature, and Rambachan and Roth (2023) propose a sensitivity analysis for when parallel trends hold only approximately.

### 5.4. DDD: adding one more comparison

Gruber (1994) studied who bears the cost when states require health insurance to fully cover maternity. The treatment group is married women aged 20–40; the control groups are people over 40 and single men aged 20–40. The comparison takes the DID between adopting and non-adopting states, before and after, for each group, and then subtracts one from the other to get a triple difference (DDD). The outcome is the log hourly wage.

**Table 5. Gruber's (1994) DDD, log hourly wage (Table 3, p. 632)**

| Component | Estimate (SE) |
|---|---|
| DD for the treatment group (married women 20–40) | −0.062 (0.022) |
| DD for the control group | −0.008 (0.014) |
| **DDD** | **−0.054 (0.026)** |

Gruber (1994) concluded that the cost of the mandate was largely shifted to the wages of the target group, while the effect on total labor input was small. The paper's Table 4 backs this up: for married women aged 20–40, the log hourly wage fell by 0.043 (0.023), log weekly hours rose by 0.049 (0.022), and the employment coefficient of −0.047 (0.048) was not statistically significant.

<div class="callout callout-example">
<p class="callout-title">Synthetic control: when only one unit is treated</p>

When only one region is hit by a shock, you can build a "synthetic region" as a weighted combination of other regions that matches the treated region before the shock. Abadie and Gardeazabal (2003) did this for the Basque Country: after terrorism broke out in the late 1960s, the region's per capita GDP fell by about 10 percentage points relative to a synthetic region without terrorism. Statistical inference uses permutation placebos: pretend, one at a time, that each control region was the treated one, then see whether the real gap stands out (Abadie et al., 2010).

</div>

## 6. Regression discontinuity: Maimonides' rule and its re-examination

### 6.1. The idea

When treatment is decided by a cutoff on a running variable, such as a test score, age, or enrollment count, units just on either side of the cutoff are nearly identical and differ only in treatment status. The identifying assumption is that potential outcomes change continuously at the cutoff; the jump in the outcome there is therefore the treatment effect (Lee & Lemieux, 2010). In a sharp RD, everyone above the cutoff is treated. In a fuzzy RD, the cutoff only makes the probability of treatment jump; the effect is estimated as the ratio of the jump in the outcome to the jump in the probability of treatment, which is an IV estimate at the cutoff:

$$\tau_{FRD} = \frac{\lim_{x \downarrow c} E[Y \mid X=x] - \lim_{x \uparrow c} E[Y \mid X=x]}{\lim_{x \downarrow c} E[D \mid X=x] - \lim_{x \uparrow c} E[D \mid X=x]} .$$

As with IV, this parameter is local twice over: it holds only at the cutoff $c$, and only for people whose treatment status the cutoff actually changes. A scholarship awarded at a score of 8.0 tells you the effect for students around 8.0, not for students at 6.5.

### 6.2. Maimonides' rule

In Israel, the maximum class size is 40. A grade with 40 students has one class of 40; a grade with 41 students must split into two classes of about 20–21. Angrist and Lavy (1999) used this rule to build an instrument for class size: the relationship between grade enrollment and predicted class size has a sawtooth shape that is nonlinear and non-monotonic. The running variable here is **grade enrollment**, not class size. The result: smaller classes significantly raised scores in 4th and 5th grade, but not in 3rd grade (Angrist & Lavy, 1999). The authors themselves treat this as an application of RD, and because the rule isn't followed perfectly, it is a fuzzy design.

### 6.3. The 2019 re-examination

Two decades later, Angrist, Lavy, Leder-Luis, and Shany (2019) returned to the question with Israeli data from 2002–2011. They found no effect of class size on test scores. They also found that reported enrollment was manipulated near the cutoffs: there were signs that schools pushed enrollment just past a cutoff to get an extra class. When they used birth dates to reconstruct enrollment, a quantity harder to manipulate, the estimates were still close to zero and precise. This re-examination doesn't make the 1999 study "wrong"; it shows that a causal estimate is tied to a particular context, period, and assignment mechanism. Two lessons follow. A clean RD design can still break when the people involved know the cutoff and have reason to game it. And a classic result, however often it is cited, still needs to be checked against new data.

### 6.4. Estimation and diagnostics

High-order polynomials over the full range of the data easily produce spurious jumps. Current practice favors local linear regression with a triangular kernel around the cutoff. The bandwidth is chosen by a mean squared error (MSE) criterion, as in the procedure of Imbens and Kalyanaraman (2012). Calonico, Cattaneo, and Titiunik (2014) showed that conventional confidence intervals with an MSE-optimal bandwidth are off because of smoothing bias, and they proposed robust bias-corrected confidence intervals, available in the `rdrobust` package.

Three diagnostics should be reported: a density test of the running variable at the cutoff to detect manipulation (McCrary, 2008); continuity of predetermined covariates at the cutoff; and placebo cutoffs, where there should be no jump. On top of that, include a table or figure showing sensitivity to bandwidth, for example at half, exactly, and twice the optimal bandwidth.

![Top: a simulated sharp RD (n = 1,000, true jump = 2, seed 11) with a local linear fit using a triangular kernel](/vault-assets/bv-10-causal-inference-3-en-66e725a7.webp)
*Figure 3. Top: a simulated sharp RD (n = 1,000, true jump = 2, seed 11) with a local linear fit using a triangular kernel. Bottom: estimates and 95% confidence intervals by bandwidth.*

In Figure 3, the estimates range from 1.96 to 2.15 as the bandwidth goes from 0.25 to 2; the confidence intervals are wider at narrow bandwidths (fewer observations) and tighten at wider ones (more observations, but more risk of functional-form bias). A result that holds steady across a reasonable range of bandwidths is more credible than a single number.

RD also has a well-known application outside education: Lee (2008) compared candidates who narrowly won and narrowly lost U.S. House elections to estimate the incumbency advantage, treating close elections as nearly a coin flip.

## 7. When only observed covariates are available: stratification, PSM, IPW, and AIPW

### 7.1. The propensity score

Without an experiment, an instrument, or a cutoff, the researcher can only adjust for observed covariates. Two assumptions are required. Unconfoundedness: for the same covariate values $X$, treatment is independent of the potential outcomes. Overlap: for every value of $X$, the probability of treatment lies strictly between 0 and 1. Rosenbaum and Rubin (1983) proved that the propensity score $e(X) = P(D=1 \mid X)$ is a balancing score: at the same propensity score, the distribution of observed covariates is the same in both groups (Austin, 2011). So instead of matching on many variables, you can match on a single number.

The propensity score is usually estimated with a logit or probit, which is a parametric model. PSM is therefore not "nonparametric" in the sense of making no functional-form assumptions. The bigger limitation lies elsewhere: none of the methods in this section can deal with unobserved confounders.

### 7.2. Stratification

The simplest approach is to split the sample into a few strata by a confounder (or by the propensity score), compute the difference within each stratum, and take a weighted average. Weighting by each stratum's share of the full sample gives the ATE; weighting by the number of treated units in each stratum gives the ATT. A made-up numerical example: three income strata have score differences of 2, 3, and 4; the number of treated units is 300, 150, and 50; the total stratum sizes are 1,000, 500, and 500. Then ATT = (300×2 + 150×3 + 50×4)/500 = 2.5, while ATE = (1,000×2 + 500×3 + 500×4)/2,000 = 2.75. The two numbers differ because the treated are concentrated in the stratum with the smallest effect.

### 7.3. Propensity score matching (PSM)

PSM matches each treated unit with one or more control units with the closest propensity score (nearest neighbor), optionally with a maximum distance (caliper), or uses kernel weights. After matching, check balance using the standardized mean difference of each covariate; a threshold of 0.1 is common in practice (Austin, 2011). Two technical points are often overlooked: standard errors have to account for the fact that the propensity score is itself estimated (Abadie & Imbens, 2016); and King and Nielsen (2019) showed that PSM can increase imbalance, inefficiency, and model dependence, because it tries to approximate a completely randomized experiment rather than a blocked one.

### 7.4. RA, IPW, and AIPW

Regression adjustment (RA) estimates an outcome model for each group and then averages the difference in predictions. Inverse probability weighting (IPW) reweights the sample: treated units with a low propensity score, those that are "rare" in the treated group, get large weights. AIPW (augmented IPW) combines the two and is doubly robust: the estimate is consistent if *at least one* of the two models (outcome or propensity score) is correct. Doubly robust doesn't mean unbiased; if both models are wrong, AIPW is wrong too.

Table 6 runs four methods on Stata's example dataset `cattaneo2`, an extract from the data in Cattaneo (2010): 4,642 births, including 864 mothers who smoked during pregnancy; the outcome is birth weight (grams). The same covariates are used for both the outcome model and the propensity score: mother married, mother's age and its square, first baby, mother's years of education, and a prenatal visit in the first trimester.

**Table 6. Average treatment effect (ATE) of maternal smoking on birth weight, `cattaneo2` data (own computation, bootstrap standard errors with 300 replications)**

| Method | ATE (grams) | Bootstrap SE |
|---|---|---|
| Raw difference | −275.3 | 20.1 |
| Regression adjustment (RA) | −234.6 | 24.5 |
| IPW | −233.0 | 24.3 |
| 1:1 PSM with replacement | −196.0 | 43.1 |
| AIPW | −233.0 | 25.4 |

RA, IPW, and AIPW nearly coincide at about −233 g; adjusting for covariates shrinks the gap by about 40 g compared with the raw difference. PSM gives a smaller number and a standard error almost twice as large, just as the critique of one-to-one matching's inefficiency predicts. Figure 4 shows covariate balance: before adjustment, the standardized differences for marital status and mother's education reach 0.60 and 0.55; after IPW weighting, mother's education is still at 0.14, above the 0.1 threshold.

![Absolute standardized differences for six covariates before adjustment, after IPW weighting, and after 1:1 propensity score matching, cattaneo2 data (own…](/vault-assets/bv-10-causal-inference-4-en-7e34f7ff.webp)
*Figure 4. Absolute standardized differences for six covariates before adjustment, after IPW weighting, and after 1:1 propensity score matching, `cattaneo2` data (own computation).*

### 7.5. Sensitivity to unobserved confounders

Unconfoundedness can't be tested, but you can ask "how strong would a hidden confounder have to be to wipe out the result?" Altonji, Elder, and Taber (2005) used the degree of selection on observables as a yardstick for selection on unobservables when evaluating Catholic schools in the United States. Oster (2019) developed this idea and showed that you need to look at movements in both the coefficient and the R² when controls are added. Cinelli and Hazlett (2020) introduced the "robustness value": the minimum strength of association a hidden confounder would need with both treatment and outcome to change the conclusion.

Two other variants are common. Clotfelter, Ladd, and Vigdor (2010) used student fixed effects, comparing the same student across subjects taught by different teachers, to estimate the effect of high school teacher credentials; every fixed characteristic of the student drops out of the comparison. Heckman-style selection models (1979), `etregress` in Stata, are credible only with a genuine exclusion variable (one that affects treatment but not the outcome); without it, identification rests entirely on the normality assumption.

## 8. Replication box: rerunning Angrist & Krueger (1991)

MIT's Angrist Data Archive publishes the data and code for the quarter-of-birth paper, including the NEW7080 file, the original ASCII files, and do-files with logs for Tables IV, V, and VI. The same page also hosts the Maimonides data (final4, final5) and the data from the Student Achievement and Retention Project, so you can reuse the same workflow for sections 3 and 6.

**Step 1. Filter the sample and compute the Wald estimate by hand.** Select men born 1930–1939 in the 1980 Census. Create an indicator for being born in Q1. Compute the mean log weekly wage and years of schooling for the Q1 group and the Q2–4 group, then take the ratio of the two differences.

**Step 2. 2SLS and diagnostics.** Run 2SLS with a single instrument, then with quarter-of-birth × year-of-birth interactions as in the later tables of the original paper. Report the first-stage F, partial R², 2SLS versus LIML, and the Anderson–Rubin confidence interval.

**Step 3. Simulate random instruments.** In the spirit of Bound and colleagues (1995), replace the real quarter of birth with a randomly assigned one, repeat many times, and watch 2SLS with many instruments drift toward OLS.

**Table 7. Targets for step 1 (Angrist & Krueger, 1991, Table III, Panel B)**

| Quantity | Original value |
|---|---|
| Sample size | 327,509 |
| Difference in years of schooling (Q1 − Q2–4) | −0.1088 (0.0132) |
| Wald | 0.1020 (0.0239) |
| OLS | 0.0709 (0.0003) |

The code below assumes you have loaded the data into a DataFrame with the columns `qob`, `educ`, `lwklywge` (named after the do-files that come with the data). The code was tested on simulated data with the same structure; with the real data, your results should match Table 7.

```python
import numpy as np
import pandas as pd

def wald_qob(df):
    """Wald estimate: Q1 vs. Q2–Q4 (as in Table III of Angrist & Krueger, 1991)."""
    q1 = df["qob"] == 1
    dy = df.loc[q1, "lwklywge"].mean() - df.loc[~q1, "lwklywge"].mean()
    ds = df.loc[q1, "educ"].mean() - df.loc[~q1, "educ"].mean()
    return dy, ds, dy / ds

def two_sls(y, x, z):
    """Just-identified 2SLS with a constant; SEs use residuals from the actual x."""
    Z = np.column_stack([np.ones_like(z), z]); X = np.column_stack([np.ones_like(x), x])
    b = np.linalg.solve(Z.T @ X, Z.T @ y)
    u = y - X @ b                                    # residuals use x, not x-hat
    ZX_inv = np.linalg.inv(Z.T @ X)
    V = ZX_inv @ (Z.T * u**2) @ Z @ ZX_inv.T          # heteroskedasticity-robust SE
    return b[1], np.sqrt(V[1, 1])

# Small simulated dataset with the same column names, only to test the code
rng = np.random.default_rng(1)
n = 50_000
df = pd.DataFrame({"qob": rng.integers(1, 5, n)})
ability = rng.normal(size=n)
df["educ"] = 12.8 - 0.11 * (df["qob"] == 1) + ability + rng.normal(size=n)
df["lwklywge"] = 5.0 + 0.10 * df["educ"] + 0.2 * ability + rng.normal(scale=0.6, size=n)

dy, ds, wald = wald_qob(df)
b, se = two_sls(df["lwklywge"].to_numpy(), df["educ"].to_numpy(),
                (df["qob"] == 1).astype(float).to_numpy())
print(f"Δlog wage = {dy:.4f}; Δschooling = {ds:.4f}; Wald = {wald:.4f}")
print(f"2SLS = {b:.4f} (SE {se:.4f})")
# First stage: F statistic for the instrument
z = (df["qob"] == 1).astype(float); Zc = np.column_stack([np.ones(n), z])
g, res, *_ = np.linalg.lstsq(Zc, df["educ"], rcond=None)
e = df["educ"] - Zc @ g; se_g = np.sqrt(e.var(ddof=2) / (z.var() * n))
print(f"First stage: {g[1]:.4f} (SE {se_g:.4f}), F ≈ {(g[1] / se_g) ** 2:.1f}")
```

With 50,000 simulated people and seed 1, the code prints a first stage of −0.0928 (SE 0.0146, F ≈ 40.5), and both the Wald and 2SLS estimates come out at −0.0016 (SE 0.0751). A number near zero, and negative, does not mean the code is broken: the true return is set at 0.10, but the 95% confidence interval, from about −0.15 to 0.15, covers both 0 and 0.10. Rerun it with 200 other seeds and the median 2SLS estimate is 0.11, with 90% of runs between 0.01 and 0.19. An F of about 40 is well past the threshold of 10, and still the standard error is nearly as large as the coefficient you are trying to estimate. That is why the original paper needed more than 300,000 observations.

In Stata, the equivalent command is `ivregress 2sls` followed by `estat firststage`; in R, use `fixest::feols()` with an IV formula, or the `ivreg` package. The do-files on the Angrist Data Archive come with logs, so you can check every number you compute against the original log. Record the software version, the simulation seed, and the full commands in a README file.

Three common replication mistakes: filtering the wrong cohort (Panel A is men born 1920–1929 in the 1970 Census, Panel B is 1930–1939 in the 1980 Census); defining the instrument differently from the original paper (Table III compares Q1 with the other three quarters, not the first half of the year with the second); and forgetting that the later tables use many interacted instruments, so their results can't be compared directly with the Wald estimate in Table III.

## 9. Application: what does a correlational study need to move closer to causation?

Consider a design common in theses: using household survey data to estimate the "wage penalty" of having more education than a job requires (overeducation). This topic has been studied for university graduates in China (Jones et al., 2025). Regressing log wages on an overeducation indicator and controls gives a negative coefficient. What is that coefficient?

Apply the identity from section 1, and it is the effect plus selection bias. Ability, occupational preferences, family resources, employer characteristics, and workers' own choice of jobs can all affect both the chance of being overeducated and wages. If information on job requirements is missing for a sizable part of the sample, and the missing group differs from the rest, the analysis sample is a selected sample. If the survey uses cluster sampling (districts, villages), conventional or HC3 standard errors don't handle within-cluster dependence (Moulton, 1986); standard errors need to be clustered at the sampling level. These survey data quality issues are discussed in more depth in the article on [statistics and regression](/en/blog/statistic-and-regression/).

The toolkit in this article points in three directions. First, with panel data, individual fixed effects remove every time-invariant characteristic such as innate ability; the price is that only people whose status changes contribute. Second, a sensitivity analysis following Oster (2019) or Cinelli and Hazlett (2020) tells you how strong a hidden confounder would have to be to wipe out the coefficient. Third, look for IV or DID only when there is a real policy shock, such as a university enrollment expansion in some regions at a specific time; don't "invent" instruments from variables already in the data. An honest report calls the coefficient an "association," states the expected direction of bias, and presents the sensitivity results.

## 10. Reporting checklist and conclusion

Before you write the word "effect" in a report, answer all 12 of these questions:

1. Is the target parameter the ATE, ATT, or LATE, and which group of people does it describe?
2. What is the source of exogenous variation: a lottery, an instrument, a policy over time, a cutoff, or only observed covariates?
3. Have the untestable assumptions been argued from knowledge of the setting?
4. For IV: first-stage F, a weak-IV-robust confidence interval, a comparison with LIML?
5. For DID: a plot of pre-treatment trends or an event study?
6. Is treatment timing staggered; if so, has TWFE been replaced with a suitable estimator?
7. Are standard errors clustered at the level of treatment assignment or sampling?
8. For RD: bandwidth, sensitivity to bandwidth, a density test of the running variable?
9. For PSM and IPW: overlap and covariate balance after adjustment?
10. Has sensitivity to unobserved confounders been analyzed?
11. Are the data and code public so others can rerun them?
12. Do the conclusions go beyond what the design allows?

Every causal design is an argument, not a software command. The quarter-of-birth instrument is a clever idea with a very thin first stage; Dynarski's DID is valuable evidence that reaches only the 10% significance level; and Maimonides' rule, one of the most cited RD designs in the economics of education, does not hold up in new data. A good next step: download the quarter-of-birth data from the Angrist Data Archive, reproduce Table 7 following section 8, and then put your own study through the 12 questions above before you write the word "effect."

## Frequently asked questions

**Can PSM replace an RCT?** No. PSM balances only observed covariates; if there is an unmeasured confounder, no amount of good matching removes the bias. An RCT balances both observed and unobserved variables, at least in expectation. PSM should come with a sensitivity analysis for hidden confounders.

**Is F > 10 still enough to conclude an instrument isn't weak?** Not anymore. Staiger and Stock's (1997) rule is still useful as a screening threshold, but current practice recommends reporting weak-IV-robust confidence intervals such as Anderson–Rubin, or adjusting standard errors based on F as in Lee and colleagues (2022).

**Should TWFE still be used for DID?** With two groups and two periods, or when all units are treated at the same time, TWFE is still fine. When treatment timing is staggered and effects may change over time, use the estimators of Callaway and Sant'Anna (2021), Sun and Abraham (2021), or de Chaisemartin and D'Haultfœuille (2020), and show the Goodman-Bacon decomposition to see which comparisons TWFE relies on.

**Which method should I choose for a thesis?** Start from the source of variation you actually have, not from the method that's in fashion. If there was a lottery, analyze it as an RCT; if a policy was adopted in some places at a particular time, think DID; if there is a clear admission cutoff, think RD; if all you have is observed covariates, use IPW or AIPW with a sensitivity analysis, and frame your conclusion as an "association."

## References

Abadie, A., Diamond, A., & Hainmueller, J. (2010). Synthetic control methods for comparative case studies: Estimating the effect of California's tobacco control program. *Journal of the American Statistical Association, 105*(490), 493–505. https://doi.org/10.1198/jasa.2009.ap08746

Abadie, A., & Gardeazabal, J. (2003). The economic costs of conflict: A case study of the Basque Country. *American Economic Review, 93*(1), 113–132. https://doi.org/10.1257/000282803321455188

Abadie, A., & Imbens, G. W. (2016). Matching on the estimated propensity score. *Econometrica, 84*(2), 781–807. https://doi.org/10.3982/ECTA11293

Altonji, J. G., Elder, T. E., & Taber, C. R. (2005). Selection on observed and unobserved variables: Assessing the effectiveness of Catholic schools. *Journal of Political Economy, 113*(1), 151–184. https://doi.org/10.1086/426036

Andrews, I., Stock, J. H., & Sun, L. (2019). Weak instruments in instrumental variables regression: Theory and practice. *Annual Review of Economics, 11*(1), 727–753. https://doi.org/10.1146/annurev-economics-080218-025643

Angrist, J. D., Imbens, G. W., & Rubin, D. B. (1996). Identification of causal effects using instrumental variables. *Journal of the American Statistical Association, 91*(434), 444–455. https://doi.org/10.1080/01621459.1996.10476902

Angrist, J. D., & Krueger, A. B. (1991). Does compulsory school attendance affect schooling and earnings? *The Quarterly Journal of Economics, 106*(4), 979–1014. https://doi.org/10.2307/2937954

Angrist, J., Lang, D., & Oreopoulos, P. (2009). Incentives and services for college achievement: Evidence from a randomized trial. *American Economic Journal: Applied Economics, 1*(1), 136–163. https://doi.org/10.1257/app.1.1.136

Angrist, J. D., & Lavy, V. (1999). Using Maimonides' rule to estimate the effect of class size on scholastic achievement. *The Quarterly Journal of Economics, 114*(2), 533–575. https://doi.org/10.1162/003355399556061

Angrist, J. D., Lavy, V., Leder-Luis, J., & Shany, A. (2019). Maimonides' rule redux. *American Economic Review: Insights, 1*(3), 309–324. https://doi.org/10.1257/aeri.20180120

Angrist, J. D., & Pischke, J.-S. (2009). *Mostly harmless econometrics: An empiricist's companion*. Princeton University Press.

Angrist, J. D., & Pischke, J.-S. (2010). The credibility revolution in empirical economics: How better research design is taking the con out of econometrics. *Journal of Economic Perspectives, 24*(2), 3–30. https://doi.org/10.1257/jep.24.2.3

Austin, P. C. (2011). An introduction to propensity score methods for reducing the effects of confounding in observational studies. *Multivariate Behavioral Research, 46*(3), 399–424. https://doi.org/10.1080/00273171.2011.568786

Autor, D. H. (2003). Outsourcing at will: The contribution of unjust dismissal doctrine to the growth of employment outsourcing. *Journal of Labor Economics, 21*(1), 1–42. https://doi.org/10.1086/344122

Bertrand, M., Duflo, E., & Mullainathan, S. (2004). How much should we trust differences-in-differences estimates? *The Quarterly Journal of Economics, 119*(1), 249–275. https://doi.org/10.1162/003355304772839588

Bloom, H. S. (1984). Accounting for no-shows in experimental evaluation designs. *Evaluation Review, 8*(2), 225–246. https://doi.org/10.1177/0193841X8400800205

Borman, G. D., Slavin, R. E., Cheung, A., Chamberlain, A. M., Madden, N. A., & Chambers, B. (2005). Success for All: First-year results from the national randomized field trial. *Educational Evaluation and Policy Analysis, 27*(1), 1–22. https://doi.org/10.3102/01623737027001001

Borman, G. D., Slavin, R. E., Cheung, A. C. K., Chamberlain, A. M., Madden, N. A., & Chambers, B. (2007). Final reading outcomes of the national randomized field trial of Success for All. *American Educational Research Journal, 44*(3), 701–731. https://doi.org/10.3102/0002831207306743

Bound, J., Jaeger, D. A., & Baker, R. (1993). *The cure can be worse than the disease: A cautionary tale regarding instrumental variables* (NBER Technical Working Paper No. 137). National Bureau of Economic Research. https://doi.org/10.3386/t0137

Bound, J., Jaeger, D. A., & Baker, R. M. (1995). Problems with instrumental variables estimation when the correlation between the instruments and the endogenous explanatory variable is weak. *Journal of the American Statistical Association, 90*(430), 443–450. https://doi.org/10.1080/01621459.1995.10476536

Callaway, B., & Sant'Anna, P. H. C. (2021). Difference-in-differences with multiple time periods. *Journal of Econometrics, 225*(2), 200–230. https://doi.org/10.1016/j.jeconom.2020.12.001

Calonico, S., Cattaneo, M. D., & Titiunik, R. (2014). Robust nonparametric confidence intervals for regression-discontinuity designs. *Econometrica, 82*(6), 2295–2326. https://doi.org/10.3982/ECTA11757

Cattaneo, M. D. (2010). Efficient semiparametric estimation of multi-valued treatment effects under ignorability. *Journal of Econometrics, 155*(2), 138–154. https://doi.org/10.1016/j.jeconom.2009.09.023

Cinelli, C., & Hazlett, C. (2020). Making sense of sensitivity: Extending omitted variable bias. *Journal of the Royal Statistical Society Series B: Statistical Methodology, 82*(1), 39–67. https://doi.org/10.1111/rssb.12348

Clotfelter, C. T., Ladd, H. F., & Vigdor, J. L. (2010). Teacher credentials and student achievement in high school: A cross-subject analysis with student fixed effects. *Journal of Human Resources, 45*(3), 655–681. https://doi.org/10.3368/jhr.45.3.655

de Chaisemartin, C., & D'Haultfœuille, X. (2020). Two-way fixed effects estimators with heterogeneous treatment effects. *American Economic Review, 110*(9), 2964–2996. https://doi.org/10.1257/aer.20181169

Dee, T. S. (2004). Are there civic returns to education? *Journal of Public Economics, 88*(9–10), 1697–1720. https://doi.org/10.1016/j.jpubeco.2003.11.002

Dynarski, S. (2001). *Does aid matter? Measuring the effect of student aid on college attendance and completion* (KSG Faculty Research Working Paper No. RWP01-034). John F. Kennedy School of Government, Harvard University. https://www.hks.harvard.edu/publications/does-aid-matter-measuring-effect-student-aid-college-attendance-and-completion

Dynarski, S. M. (2003). Does aid matter? Measuring the effect of student aid on college attendance and completion. *American Economic Review, 93*(1), 279–288. https://doi.org/10.1257/000282803321455287

Goodman-Bacon, A. (2021). Difference-in-differences with variation in treatment timing. *Journal of Econometrics, 225*(2), 254–277. https://doi.org/10.1016/j.jeconom.2021.03.014

Gruber, J. (1994). The incidence of mandated maternity benefits. *American Economic Review, 84*(3), 622–641. https://ideas.repec.org/a/aea/aecrev/v84y1994i3p622-41.html

Heckman, J. J. (1979). Sample selection bias as a specification error. *Econometrica, 47*(1), 153–161. https://doi.org/10.2307/1912352

Hedges, L. V., & Hedberg, E. C. (2007). Intraclass correlation values for planning group-randomized trials in education. *Educational Evaluation and Policy Analysis, 29*(1), 60–87. https://doi.org/10.3102/0162373707299706

Holland, P. W. (1986). Statistics and causal inference. *Journal of the American Statistical Association, 81*(396), 945–960. https://doi.org/10.1080/01621459.1986.10478354

Imbens, G. W., & Angrist, J. D. (1994). Identification and estimation of local average treatment effects. *Econometrica, 62*(2), 467–475. https://doi.org/10.2307/2951620

Imbens, G., & Kalyanaraman, K. (2012). Optimal bandwidth choice for the regression discontinuity estimator. *The Review of Economic Studies, 79*(3), 933–959. https://doi.org/10.1093/restud/rdr043

Imbens, G. W., & Wooldridge, J. M. (2009). Recent developments in the econometrics of program evaluation. *Journal of Economic Literature, 47*(1), 5–86. https://doi.org/10.1257/jel.47.1.5

Jones, M., Kaya, E., & Nan, J. (2025). Overeducation, earnings and job satisfaction among graduates in China. *China Economic Review, 93*, Article 102448. https://doi.org/10.1016/j.chieco.2025.102448

King, G., & Nielsen, R. (2019). Why propensity scores should not be used for matching. *Political Analysis, 27*(4), 435–454. https://doi.org/10.1017/pan.2019.11

Krueger, A. B. (1999). Experimental estimates of education production functions. *The Quarterly Journal of Economics, 114*(2), 497–532. https://doi.org/10.1162/003355399556052

Lee, D. S. (2008). Randomized experiments from non-random selection in U.S. House elections. *Journal of Econometrics, 142*(2), 675–697. https://doi.org/10.1016/j.jeconom.2007.05.004

Lee, D. S., & Lemieux, T. (2010). Regression discontinuity designs in economics. *Journal of Economic Literature, 48*(2), 281–355. https://doi.org/10.1257/jel.48.2.281

Lee, D. S., McCrary, J., Moreira, M. J., & Porter, J. (2022). Valid *t*-ratio inference for IV. *American Economic Review, 112*(10), 3260–3290. https://doi.org/10.1257/aer.20211063

McCrary, J. (2008). Manipulation of the running variable in the regression discontinuity design: A density test. *Journal of Econometrics, 142*(2), 698–714. https://doi.org/10.1016/j.jeconom.2007.05.005

Moulton, B. R. (1986). Random group effects and the precision of regression estimates. *Journal of Econometrics, 32*(3), 385–397. https://doi.org/10.1016/0304-4076(86)90021-7

Oster, E. (2019). Unobservable selection and coefficient stability: Theory and evidence. *Journal of Business & Economic Statistics, 37*(2), 187–204. https://doi.org/10.1080/07350015.2016.1227711

Pearl, J. (2000). *Causality: Models, reasoning, and inference*. Cambridge University Press.

Rambachan, A., & Roth, J. (2023). A more credible approach to parallel trends. *Review of Economic Studies, 90*(5), 2555–2591. https://doi.org/10.1093/restud/rdad018

Raudenbush, S. W. (1997). Statistical analysis and optimal design for cluster randomized trials. *Psychological Methods, 2*(2), 173–185. https://doi.org/10.1037/1082-989X.2.2.173

Rosenbaum, P. R., & Rubin, D. B. (1983). The central role of the propensity score in observational studies for causal effects. *Biometrika, 70*(1), 41–55. https://doi.org/10.1093/biomet/70.1.41

Roth, J., Sant'Anna, P. H. C., Bilinski, A., & Poe, J. (2023). What's trending in difference-in-differences? A synthesis of the recent econometrics literature. *Journal of Econometrics, 235*(2), 2218–2244. https://doi.org/10.1016/j.jeconom.2023.03.008

Rubin, D. B. (1974). Estimating causal effects of treatments in randomized and nonrandomized studies. *Journal of Educational Psychology, 66*(5), 688–701. https://doi.org/10.1037/h0037350

Staiger, D., & Stock, J. H. (1997). Instrumental variables regression with weak instruments. *Econometrica, 65*(3), 557–586. https://doi.org/10.2307/2171753

Stock, J. H., & Yogo, M. (2005). Testing for weak instruments in linear IV regression. In D. W. K. Andrews & J. H. Stock (Eds.), *Identification and inference for econometric models: Essays in honor of Thomas Rothenberg* (pp. 80–108). Cambridge University Press. https://doi.org/10.1017/CBO9780511614491.006

Sun, L., & Abraham, S. (2021). Estimating dynamic treatment effects in event studies with heterogeneous treatment effects. *Journal of Econometrics, 225*(2), 175–199. https://doi.org/10.1016/j.jeconom.2020.09.006

**Data**

Angrist, J. D. (n.d.). *Angrist Data Archive* [Data sets]. MIT Department of Economics. https://economics.mit.edu/people/faculty/josh-angrist/angrist-data-archive

StataCorp. (n.d.). *cattaneo2.dta* [Data set; excerpt from Cattaneo (2010)]. Stata Press. https://www.stata-press.com/data/r18/cattaneo2.dta
