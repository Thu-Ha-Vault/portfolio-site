---
title: 'Natural Selection in Darwin''s Finches: Reanalyzing the 1977 Drought Data'
type: article
tags:
  - article
  - biology
  - evolutionary-biology
  - natural-selection
  - biostatistics
section: Sinh học
folder: Sinh học / Biology Project and Lab Report / Evolutionary Biology
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Sinh học/BV - 03 - Chọn lọc tự nhiên ở
  chim sẻ Darwin (EN).md
url: /en/blog/chon-loc-tu-nhien-va-tien-hoa-loai-chim-se-darwin/
topic: biology
updated: '2026-12-25'
date: '2026-12-25'
status: draft
order: 3
lang: en
translationUrl: /blog/chon-loc-tu-nhien-va-tien-hoa-loai-chim-se-darwin/
translationTitle: 'Chọn lọc tự nhiên ở chim sẻ Darwin: phân tích lại dữ liệu hạn hán 1977'
description: >-
  Reanalyzing 100 Geospiza fortis from the 1977 drought with Welch's t-test,
  effect sizes, and selection gradients: selection targeted body size.
isIndex: false
---
The 1977 drought on Daphne Major in the Galápagos is the textbook case of directional natural selection. According to HHMI BioInteractive's teaching materials, the drought lasted 18 months and killed more than 80% of the roughly 1,200 medium ground finches (*Geospiza fortis*) on the island, and large birds with big beaks survived better (Boag & Grant, 1981; HHMI BioInteractive, 2021). This article reanalyzes the 100-bird classroom dataset HHMI uses (50 that died, 50 that survived) with Welch's t-test, effect sizes, Holm correction, and the selection gradients of Lande and Arnold (1983). Body mass, wing length, and beak depth differ clearly between the groups (Hedges' g from 0.65 to 0.81), but once all four traits enter one model, only body mass keeps a gradient near significance (β = 0.31; p = 0.058). It is written for biology students, teachers using the HHMI data, and anyone learning biostatistics, and it comes with Python code you can rerun.

<div class="callout callout-note">
<p class="callout-title">Quick summary</p>

- Data: 100 *G. fortis* hatched in 1973–1976; 50 died in 1977 and 50 were still alive in 1978; four morphological traits.
- Univariate: body mass, wing length, and beak depth differ significantly, and the result holds under Welch, Holm, and Mann–Whitney; tarsus length lacks sufficient evidence (p = 0.072).
- Multivariate: most of the selection on beak and wing is indirect and travels with body size; only body mass retains a direct signal.
- Takeaway: 100 birds are enough to see that "bigger birds survived better," not enough to isolate the beak's own role.

</div>

## 1. Introduction: why the 1977 drought is still worth reanalyzing

### 1.1. Darwin's finches as a model of adaptive evolution

Darwin's finches live on the Galápagos Islands and Cocos Island and are a classic model for studying speciation and adaptive evolution (Lamichhaney et al., 2015). The species differ most visibly in their beaks: large, deep beaks crack hard seeds, while slender ones catch insects or probe flowers for nectar. Genome sequencing of 120 individuals covering every Darwin's finch species showed that the phylogeny departs considerably from the morphology-based taxonomy, that genes flow between species, and that a haplotype around the ALX1 gene is associated with beak shape both across species and within *G. fortis* (Lamichhaney et al., 2015). In the developing embryo, expression of the Bmp4 gene is also linked to deep, broad beaks (Abzhanov et al., 2004; section 4.5).

The beak determines which seeds a finch can eat, and its genetic basis is partly known. That makes a drought that changes the seed supply a natural experiment in selection.

### 1.2. Daphne Major and the 1977 drought

Peter and Rosemary Grant have followed *G. fortis* on the small island of Daphne Major since the early 1970s, measuring the body mass, wing length, tarsus length, and beak dimensions of hundreds of birds every year (HHMI BioInteractive, 2021). In 1977 the small, soft seeds of *Chamaesyce amplexicaulis*, the preferred food, became scarce; what remained was mostly caltrop (*Tribulus cistoides*), whose seeds are large, hard, and spiny (HHMI BioInteractive, 2021). According to HHMI, the drought lasted 18 months and killed more than 80% of the roughly 1,200 birds on the island (see also [individuals and populations](/en/blog/ca-the-va-quan-the-sinh-vat/)).

Boag and Grant (1981) showed that survival was not random: large birds, especially large-beaked males, survived best because they could crack the big, hard seeds that dominated during the drought. Measured by O'Donald's method, the intensity of selection was the highest recorded in any vertebrate population up to that time. Price and colleagues (1984) analyzed several episodes of selection, including 1980 and 1982, and found the pattern recurring. When the traits were considered together, beak depth and body weight were directly selected to increase, while beak width was selected to decrease.

This is **directional selection**: individuals at one end of the phenotypic distribution (here the "large" end) survive and reproduce more, so the population mean shifts toward that end.

### 1.3. From selection within a generation to evolution

Selection turns into evolution only when the selected trait is heritable. Beak size in *G. fortis* is highly heritable (Grant & Grant, 2006), so selection during one drought can shift the mean of the next generation. Grant and Grant (1995) measured the offspring of the selected group itself on Daphne Major and demonstrated the microevolutionary consequences of selection. But the direction of selection is not fixed. Between 1972 and 2001 selection occurred frequently, sometimes in one direction and sometimes oscillating, and the population's phenotypic state at the end of the period could not have been predicted from the start (Grant & Grant, 2002).

### 1.4. The gap and the questions

HHMI's 100-bird dataset is widely used in classrooms with descriptive statistics, error bars, and t-tests (HHMI BioInteractive, 2021). That approach answers "do the two groups differ?" but not "which trait was the direct target of selection?" Morphological traits are correlated: big birds tend to have long wings and deep beaks. If selection acted only on body size, the beak would still "come along" and differ between the groups. The framework of Lande and Arnold (1983) separates direct from indirect selection, and this article applies it to the classroom dataset with five questions:

1. Do the conclusions change with Welch's t-test, Holm correction, and Mann–Whitney?
2. What do effect sizes and 95% CIs of the mean difference reveal that p-values do not, especially for tarsus length?
3. Controlling for correlations among traits, what is the selection gradient of each trait?
4. Does the beak depth–wing length relationship differ between the groups?
5. How far can these data go in estimating the evolutionary response with the breeder's equation?

## 2. Data and methods

### 2.1. Data source

The data cover 100 *G. fortis* hatched in 1973–1976 on Daphne Major: 50 that died during 1977 and 50 still alive in 1978 (HHMI BioInteractive, 2021). HHMI describes them as a small random sample from the Grants' data. Yet a 50:50 split when more than 80% of the population died shows that the number in each group was fixed in advance: the sample resembles a case-control design (selected on outcome) more than a random draw from the whole population. Comparisons between the groups are unaffected. The magnitude of selection is not (section 4.3). The four traits are body mass (g), wing length, tarsus length (the leg segment between the ankle and knee joints), and beak depth, all in mm. The same dataset is the `ev-finch` protocol in the [Virtual Lab](/projects/virtual-lab/) project.

### 2.2. Descriptive statistics

Each group gets a mean, SD, SEM = SD/√n, and a 95% CI for the mean:

$$\bar{x} \pm t_{0.975;\,n-1} \cdot \frac{s}{\sqrt{n}}$$

With n = 50, $t_{0.975;\,49} = 2.01$, slightly larger than the normal distribution's 1.96; using 1.96 makes the CI about 2.5% narrower than it should be (see [sample statistics and parameter estimation](/en/blog/3-dac-trung-thong-ke-cua-mot-mau-va-uoc-luong-tham-so-cua-tong-the/)).

<div class="callout callout-warning">
<p class="callout-title">Reading a 95% CI correctly</p>

A 95% CI does not mean "there is a 95% chance the population mean lies in this interval." The correct reading: if sampling were repeated many times, about 95% of the intervals computed the same way would contain the true mean.

</div>

### 2.3. Checking assumptions

Normality within each group was checked with Shapiro–Wilk (Shapiro & Wilk, 1965), and equal variances with Brown–Forsythe, that is, Levene's test using the median instead of the mean (Brown & Forsythe, 1974). Both tests are descriptive only; they are not used to choose the test. The procedure "run an F-test first and use Student's t if the variances don't differ" distorts the type I error of the whole procedure, because the outcome of the preliminary test decides the next one. Welch's t-test controls type I error well whether variances are equal or not, and loses very little power when they are equal, so it is the default here (Ruxton, 2006; Delacre et al., 2017).

### 2.4. Comparing the two groups

Welch's t-test (Welch, 1947) does not assume equal variances:

$$t = \frac{\bar{x}_S - \bar{x}_D}{\sqrt{s_S^2/n_S + s_D^2/n_D}}$$

where S is the survivor group and D the group that died, with degrees of freedom from the Welch–Satterthwaite formula. Student's t-test is reported alongside for comparison. Mann–Whitney U serves as a sensitivity analysis. The mean difference (survived − died) comes with a Welch 95% CI. Effect sizes are Cohen's d (the difference divided by the pooled SD) and Hedges' g = d × (1 − 3/(4N − 9)), which corrects the small upward bias of d in small samples (Nakagawa & Cuthill, 2007). By the usual convention, d around 0.2 is small, 0.5 medium, and 0.8 large. Background on hypothesis testing is in [statistical hypothesis testing](/en/blog/kiem-dinh-gia-thiet-thong-ke-trong-nghien-cuu-sinh-hoc/) and hypothesis testing and p-values.

### 2.5. Multiple testing

Four traits mean four tests, so the chance of at least one false positive exceeds 5%. The Holm procedure (Holm, 1979) sorts the p-values in ascending order, multiplies the smallest by 4, the next by 3, then 2, then 1, and never lets an adjusted p fall below the one before it. Holm controls the familywise type I error like Bonferroni but is always more powerful.

### 2.6. Selection on correlated traits

Each trait was standardized to a z-score across all 100 birds. An individual's relative fitness is w = (survived = 1, died = 0) divided by the sample's mean survival rate (0.5). Following Lande and Arnold (1983):

- The **standardized selection differential** $s' = \mathrm{cov}(w, z)$ measures total selection on a trait, including both the direct part and the part coming from correlations with other traits.
- The **selection gradient** $\beta = P^{-1}s'$, where P is the correlation matrix of the traits, measures direct selection: the change in relative fitness when one trait rises by 1 SD and the others are held constant. β is estimated by multiple regression of w on z₁…z₄.

Because fitness here is binary, a logistic regression of survival ~ z₁…z₄ was run alongside; logit coefficients can be converted into selection gradients (Janzen & Stern, 1998). The 50:50 sample is a case-control design; in logistic regression this design biases the intercept but leaves the slope coefficients correctly estimated (Prentice & Pyke, 1979). PCA on the correlation matrix gives an overall size index (PC1), and the VIF (variance inflation factor) measures multicollinearity. Regression background is in [correlation and regression](/en/blog/tuong-quan-va-hoi-quy/) and linear and logistic regression.

### 2.7. Extension: beak depth versus wing length

A linear regression of beak depth ~ wing length was fitted for each group and for the pooled sample, reporting the slope and r² (the share of variation in beak depth explained by wing length). To test whether the two slopes really differ, an ANCOVA model depth ~ wing × group tests the interaction term.

### 2.8. Power simulation

To see whether a 50:50 sample can detect direct selection on the beak, the analysis simulates a large population with four traits following the observed correlation matrix (Table 3). Survival probability follows an assumed logistic model: the logit rises by 0.8 per SD of body mass and 0.4 per SD of beak depth, wing length and tarsus length have no direct effect, and overall survival is about 22%. From this population, 50, 150, and 500 birds per group were drawn, a four-variable logistic model was fitted, and the share of runs with p < 0.05 was counted, with 500 repetitions per sample size; a second scenario sets the beak depth effect to 0 to check type I error. These are simulated data, used only to understand the limits of the design.

The analysis was run in Python (numpy, pandas, scipy); the core code is in the Appendix.

```mermaid
flowchart TB
    A["100 birds: 50 died, 50 survived"] --> B["Descriptives and t-based 95% CI"]
    B --> C["Welch, Hedges' g, Holm, Mann–Whitney"]
    C --> D["Correlations, PCA, VIF"]
    D --> E["s′ and β, logistic regression"]
    E --> F["Power simulation"]
```

## 3. Results

### 3.1. Descriptive statistics

All four traits have a higher mean in survivors than in birds that died (Table 1, Figure 1). Survivors were on average 1.28 g heavier, about 8% of the mass of the birds that died.

**Table 1.** Descriptive statistics (n = 50 per group; 95% CI = t₀.₉₇₅;₄₉ × SEM)

| Group | Trait | Mean | SD | SEM | 95% CI (±) |
|---|---|---|---|---|---|
| Died | Body mass (g) | 15.713 | 1.357 | 0.192 | 0.386 |
| | Wing length (mm) | 67.789 | 2.276 | 0.322 | 0.647 |
| | Tarsus length (mm) | 19.039 | 0.837 | 0.118 | 0.238 |
| | Beak depth (mm) | 9.111 | 0.880 | 0.124 | 0.250 |
| Survived | Body mass (g) | 16.994 | 1.757 | 0.248 | 0.499 |
| | Wing length (mm) | 69.297 | 2.334 | 0.330 | 0.663 |
| | Tarsus length (mm) | 19.347 | 0.858 | 0.121 | 0.244 |
| | Beak depth (mm) | 9.674 | 0.842 | 0.119 | 0.239 |

![Individual values, means, and 95% CIs of the four traits in birds that died and birds that survived](/vault-assets/bv-03-chon-loc-tu-nhien-o-chim-se-darwin-1-en-4f078391.webp)

**Figure 1.** Individual values, means, and 95% CIs of the four traits in birds that died and birds that survived. Unlike a bar chart, this plot shows how much the groups overlap: many small birds survived and many large birds died.

### 3.2. Assumptions

Shapiro–Wilk gave p > 0.05 in 7 of 8 groups; only survivor body mass had p = 0.047, a slight skew from a few very heavy birds (over 20 g, Figure 1). Brown–Forsythe gave p = 0.12 (body mass), 0.75 (wing length), 0.94 (tarsus length), and 0.85 (beak depth). Body mass variance was larger in survivors (SD 1.76 versus 1.36 g), exactly the kind of situation Welch handles better than Student.

### 3.3. Comparing the two groups

**Table 2.** Survivors compared with birds that died

| Trait | Difference (survived − died) | 95% CI (Welch) | Welch t (df) | p | Holm p | Hedges' g (95% CI) | Mann–Whitney p |
|---|---|---|---|---|---|---|---|
| Body mass (g) | 1.28 | 0.66 to 1.91 | 4.08 (92.1) | 0.0001 | 0.0004 | 0.81 (0.40 to 1.22) | 0.0002 |
| Wing length (mm) | 1.51 | 0.59 to 2.42 | 3.27 (97.9) | 0.0015 | 0.0045 | 0.65 (0.25 to 1.05) | 0.0012 |
| Tarsus length (mm) | 0.31 | −0.03 to 0.64 | 1.82 (97.9) | 0.072 | 0.072 | 0.36 (−0.03 to 0.76) | 0.11 |
| Beak depth (mm) | 0.56 | 0.22 to 0.90 | 3.27 (97.8) | 0.0015 | 0.0045 | 0.65 (0.25 to 1.05) | 0.0021 |

Welch gives the same t as Student because the two groups have equal sample sizes; only the degrees of freedom differ (92.1 instead of 98 for body mass). Three traits are significant, and they stay significant after Holm and under Mann–Whitney. Effect sizes range from medium (0.65) to large (0.81).

For tarsus length, the CI of the difference includes 0 but leans clearly positive, and g = 0.36 is a small-to-medium effect: the data are consistent with both "no difference" and "about 0.6 mm longer."

<div class="callout callout-warning">
<p class="callout-title">Failing to reject H0 does not mean H0 is true</p>

For tarsus length, p = 0.072 only says the data are not enough to reject the null hypothesis. "Tarsus length does not affect survival" and "the difference is due to chance" both overstate it. The accurate statement: insufficient evidence (p = 0.072; g = 0.36; 95% CI of the difference −0.03 to 0.64 mm).

</div>

### 3.4. Correlations among traits

**Table 3.** Pearson correlation coefficients (n = 100), VIF, and PC1 loadings

| | Body mass | Wing length | Tarsus length | Beak depth | VIF | PC1 loading |
|---|---|---|---|---|---|---|
| Body mass | 1 | 0.70 | 0.55 | 0.74 | 3.00 | 0.54 |
| Wing length | | 1 | 0.46 | 0.64 | 2.13 | 0.51 |
| Tarsus length | | | 1 | 0.47 | 1.47 | 0.43 |
| Beak depth | | | | 1 | 2.41 | 0.52 |

The traits are all positively correlated, with r from 0.46 to 0.74; the strongest pair is body mass and beak depth. PC1 explains 70% of the total variance and loads almost evenly on all four traits (0.43 to 0.54), so PC1 can be read as an overall size index. The highest VIF is 3.00. That is moderate multicollinearity, but enough to widen the standard error of each coefficient.

### 3.5. Selection differentials and selection gradients

**Table 4.** Total and direct selection (standardized traits)

| Trait | s′ (SE) | β (SE) | p for β | Multivariate logit (p) | Univariate logit (p) |
|---|---|---|---|---|---|
| Body mass | 0.38 (0.09) | 0.31 (0.16) | 0.058 | 0.80 (0.051) | 0.92 (0.0004) |
| Wing length | 0.31 (0.10) | 0.09 (0.14) | 0.53 | 0.16 (0.60) | 0.68 (0.0025) |
| Tarsus length | 0.18 (0.10) | −0.06 (0.12) | 0.63 | −0.14 (0.59) | 0.37 (0.074) |
| Beak depth | 0.31 (0.10) | 0.05 (0.15) | 0.74 | 0.11 (0.75) | 0.68 (0.0026) |

![Selection differential s′ (total selection, gray) and selection gradient β (direct selection, blue) with 95% CIs](/vault-assets/bv-03-chon-loc-tu-nhien-o-chim-se-darwin-2-en-eb8913a5.webp)

**Figure 2.** Selection differential s′ (total selection, gray) and selection gradient β (direct selection, blue) with 95% CIs. When the traits are considered together, the intervals for wing length and beak depth cross 0.

Wing length and beak depth share the same s′ = 0.31, but their β drops to 0.09 and 0.05. Most of the selection on these two traits is indirect, routed through their correlation with body mass. Body mass keeps β = 0.31 (95% CI −0.01 to 0.64; p = 0.058), right at the edge of significance. Converting the multivariate logit coefficient with the Janzen and Stern (1998) method gives a body mass gradient of about 0.34, close to the linear regression estimate.

Model comparisons tell the same story. The four-variable logistic model differs clearly from the null model (χ² = 16.6; df = 4; p = 0.002) but is no better than a model with body mass alone (χ² = 0.69; df = 3; p = 0.88). Adding beak depth to a model that already has body mass improves nothing (χ² = 0.17; p = 0.68), whereas adding body mass to a model that already has beak depth improves it clearly (χ² = 5.85; p = 0.016). A logistic model on PC1 gives an odds ratio of 2.25 per SD of overall size (p = 0.0006). In this sample, the signal is "bigger," not "deeper beak relative to the body."

### 3.6. Beak depth versus wing length

![Beak depth versus wing length in birds that died and birds that survived, with a regression line for each group](/vault-assets/bv-03-chon-loc-tu-nhien-o-chim-se-darwin-3-en-30940854.webp)

**Figure 3.** Beak depth versus wing length in birds that died and birds that survived, with a regression line for each group.

Beak depth rises 0.25 mm per mm of wing length in survivors (SE 0.04; r² = 0.46) and 0.21 mm in birds that died (SE 0.05; r² = 0.28). In the pooled sample, r = 0.64 and r² = 0.42 (p < 10⁻¹²), meaning wing length explains about 42% of the variation in beak depth. The wing × group interaction is not significant (p = 0.51), so there is no evidence the slopes differ; the higher r² in survivors is not enough to claim that selection tightened the relationship. Correlation is not causation: both traits reflect body size.

### 3.7. Power

**Table 5.** Simulated power (500 runs per sample size; true model: logit 0.8 per SD of body mass, 0.4 per SD of beak depth)

| Birds per group | Power for body mass | Power for beak depth | Type I error for beak depth when the true effect is 0 |
|---|---|---|---|
| 50 | 51% | 20% | 3.8% |
| 150 | 94% | 53% | 3.4% |
| 500 | 100% | 95% | 5.8% |

With 50 birds per group, if beak depth truly had a direct effect half the size of body mass, the four-variable model would detect it only about 1 time in 5. The body mass effect, twice as large, is detected only about half the time. Type I error stays near its nominal level (3–6%), and the average estimated coefficient is close to the true value (0.42–0.44 for beak depth), consistent with how logistic regression behaves in a case-control design (section 2.6).

## 4. Discussion

### 4.1. Where the results match the original studies, and where they don't

The direction of selection in the 100-bird sample matches Boag and Grant (1981) and Price and colleagues (1984): positive on body size and beak size. The magnitude is another matter. Price and colleagues (1984) found direct selection on both beak depth and body weight, while the 100-bird sample retains only body mass. There are three reasons.

The first is sample size. With about 20% power (Table 5), missing a beak depth effect is the expected outcome, not evidence that the effect is absent. The second is the 0.74 correlation between body mass and beak depth: the data struggle to "split the credit" between two variables that move together so tightly. The third is the missing beak width. Price and colleagues (1984) found that beak width was selected to decrease when the other traits were held constant. If beak width and beak depth are positively correlated but selected in opposite directions, dropping one variable can make the two effects partly cancel in the remaining model; a gradient model is only trustworthy when it includes all the relevant traits.

So the conclusion "deep beaks helped finches survive the 1977 drought" still stands at the level of the original research, but it should be cited from the literature (Boag & Grant, 1981; Price et al., 1984), not inferred directly from this 100-bird set.

### 4.2. Ecological mechanism

*Tribulus* seeds are large, hard, and spiny. Boag and Grant (1981) explained the advantage of large, big-beaked birds by their ability to crack the seeds that dominated during the drought. A reasonable interpretation is that body size and beak size both contribute to handling hard seeds, and because the two traits travel together, it is hard to say how much belongs to the beak and how much to the body. The 100-bird data cannot separate the two, but both lead to the same direction of selection: birds at the "large" end of the distribution have the edge when food is scarce. An overview of evolutionary mechanisms is in [evidence and mechanisms of evolution](/en/blog/bang-chung-va-co-che-tien-hoa/).

### 4.3. From selection to response: the breeder's equation

The breeder's equation predicts the evolutionary response over one generation:

$$R = h^2 S$$

where R is the change in mean in the offspring generation, h² is narrow-sense heritability, and S is the selection differential: the survivor mean minus the mean of the population before selection. If the survival rate is π, the pre-selection mean equals $\pi \bar{x}_S + (1-\pi)\bar{x}_D$, so

$$S = (1-\pi)(\bar{x}_S - \bar{x}_D)$$

The 50:50 sample forces π = 0.5, so the raw S for beak depth computed on the sample is 0.5 × 0.56 = 0.28 mm. That number is **not** the population S. If the survivors and non-survivors in the sample represent their counterparts in the population and true survival was about 20% (that is, more than 80% died), the population S would be close to 0.8 × 0.56 ≈ 0.45 mm. The calculation rests on assumptions, but it shows how the sampling scheme can bias S by nearly a factor of two.

The actual R cannot be computed because there are no measurements of the 1978 offspring. Beak size in *G. fortis* is highly heritable (Grant & Grant, 2006), but this article does not assign a specific h². Purely to illustrate the arithmetic: with an assumed h² of 0.5, R = 0.5 × 0.45 ≈ 0.23 mm. Testing such a prediction requires measurements of parents and offspring in the same population, the kind of data the Grants collected (Grant & Grant, 1995).

An example of prediction matching observation is **character displacement** on Daphne Major itself. *G. fortis* diverged in beak size from its competitor *G. magnirostris* 22 years after that species arrived on the island, when the two species together depleted the food supply. The observed evolutionary response was the strongest in 33 years of study and close to the value predicted from the high heritability of beak size (Grant & Grant, 2006). This time the direction of selection was the reverse of 1977: genotypes associated with large beaks were at a disadvantage, meaning smaller beaks were favored (Lamichhaney et al., 2016; section 4.5).

### 4.4. Oscillating selection and unpredictability

Two droughts, two opposite directions of selection. The 1977 event was therefore not a long-term trend. Over 30 years of monitoring (1972–2001), body size and two beak traits in *G. fortis* changed many times; selection occurred frequently, from directional to oscillating, and the final state could not have been predicted from the start (Grant & Grant, 2002). Grant and Grant (2002) also argue that evolution is predictable in the short term if selection and inheritance are known, but hard to predict in the long term because the environment, which sets the direction and strength of selection, fluctuates unpredictably. The four-decade record from Daphne Major is synthesized in Grant and Grant (2014). A single episode of selection is just one slice of that record.

### 4.5. Genetic basis

The haplotype around ALX1 is associated with beak shape across species and within *G. fortis* (Lamichhaney et al., 2015). A genomic region containing HMGA2 varies systematically with beak size across species; during the drought that produced the character displacement described above, genotypes associated with large beaks suffered strong selection in *G. fortis*, with a selection coefficient of s = 0.59 (Lamichhaney et al., 2016). Developmentally, the level of Bmp4 expression in the upper-beak mesenchyme correlates with deep, broad beaks, and ectopic Bmp4 expression in chick embryos shifts beak morphology toward a *G. magnirostris*-like shape (Abzhanov et al., 2004). Still, there are no genotype data for the 1977 selection episode itself, so it is not possible to say which alleles rose in frequency that year.

### 4.6. Methodological lessons

<div class="callout callout-example">
<p class="callout-title">Four habits for analyzing selection data</p>

1. **Don't read error-bar overlap as a test.** Two 95% CIs that partly overlap can still correspond to a significant difference; overlap is a conservative criterion (Cumming & Finch, 2005; Schenker & Gentleman, 2001). Compute the CI of the difference directly, as in the 95% CI column of Table 2.
2. **Use Welch by default**, and drop the F-test gatekeeping step (Ruxton, 2006; Delacre et al., 2017).
3. **Report effect sizes and CIs**, not just p (Nakagawa & Cuthill, 2007). For tarsus length, g = 0.36 and the CI of the difference say more than "not significant."
4. **A univariate difference is not the same as direct selection.** When traits are correlated, use selection gradients or multivariate logistic regression (Lande & Arnold, 1983; Janzen & Stern, 1998).

</div>

In this dataset, the first three habits don't change the conclusion; the fourth changes the story from "three traits matter for survival" to "body size is the main signal, and beak and wing come along with it."

### 4.7. Limitations

The 50:50 sample was selected on outcome, so quantities that depend on the survival rate (S, the intercept, predicted survival probabilities) don't apply to the population; only group comparisons and slope coefficients can be interpreted. The data have no age, territory, or breeding status, and sex was not recorded for every individual, so it was left out of the models. The four traits do not include beak length and beak width, two traits the original studies used. The power simulation depends on the assumed effects and only indicates the order of magnitude of the problem.

## 5. Conclusion

In HHMI's sample of 100 *G. fortis*, body mass, wing length, and beak depth differed significantly between birds that died and birds that survived the 1977 drought. The result holds under Welch's t-test, Holm correction, and Mann–Whitney, with medium to large effect sizes (g 0.65–0.81). Tarsus length shows insufficient evidence, which is not the same as "no difference."

When the traits are considered together, the signal is mainly body size: body mass keeps a gradient of β = 0.31 (p = 0.058), while the gradients for beak depth and wing length are near zero. This does not contradict the original research. Fifty birds per group lack the power to isolate the beak's own role, which Price and colleagues (1984) managed with fuller data covering several episodes of selection and including beak width.

If you teach or learn with this dataset, you can add three steps to the lab: compute the CI of the difference and Hedges' g, use Welch instead of an F-test followed by Student's t, and fit a multivariate logistic model.

## Frequently asked questions

**How many finches did the 1977 drought kill on Daphne Major?** According to HHMI BioInteractive (2021), more than 80% of the roughly 1,200 *G. fortis* on the island.

**How do the selection differential and the selection gradient differ?** The selection differential measures total selection on a trait, including the part that "comes along" with correlated traits. The selection gradient measures direct selection with the other traits held constant (Lande & Arnold, 1983). Here beak depth has a differential of 0.31 but a gradient of only 0.05.

**When should you use Welch's t-test instead of Student's?** Almost always for two independent groups: Welch is correct when variances differ and nearly identical to Student when they are equal (Ruxton, 2006; Delacre et al., 2017).

**If two 95% CI error bars overlap, does that mean the groups don't differ?** Not necessarily. Two partly overlapping intervals can still correspond to a significant difference, because judging by overlap is conservative (Cumming & Finch, 2005; Schenker & Gentleman, 2001). A safer approach is to compute the 95% CI of the mean difference itself, as in the third column of Table 2.

## Appendix: Python code

The code below runs on the first 8 birds of each group so you can try it quickly. Swap in the full 100-bird data frame (columns `mass`, `wing`, `tarsus`, `depth`, `surv`) and the code reproduces Table 2 and the s′ and β columns of Table 4.

```python
import numpy as np
import pandas as pd
from scipy import stats

# First 8 birds of each group in the 100-bird set (for a quick test only);
# with the real data, read all 100 rows with pd.read_csv(...)
cols = ["mass", "wing", "tarsus", "depth"]
dead = [[14.5, 67.0, 18.0, 8.3], [13.5, 66.0, 18.3, 7.5], [16.44, 64.19, 18.47, 8.0],
        [18.54, 67.19, 19.27, 10.6], [17.44, 70.19, 19.27, 11.2], [16.34, 71.19, 20.27, 9.1],
        [15.74, 67.19, 17.57, 9.5], [16.84, 68.19, 18.17, 10.5]]
surv = [[18.0, 71.0, 20.2, 9.8], [14.0, 67.0, 19.1, 8.5], [18.0, 70.0, 20.2, 10.3],
        [17.5, 68.0, 20.7, 9.9], [15.0, 67.0, 19.0, 8.8], [18.0, 72.0, 19.0, 10.1],
        [14.5, 67.0, 18.0, 8.2], [15.0, 65.0, 18.6, 8.0]]
df = pd.concat([pd.DataFrame(dead, columns=cols).assign(surv=0),
                pd.DataFrame(surv, columns=cols).assign(surv=1)], ignore_index=True)

def compare(a, b):
    """Welch t-test, mean difference (a - b) with 95% CI, and Hedges' g."""
    va, vb, na, nb = a.var(ddof=1), b.var(ddof=1), len(a), len(b)
    se = np.sqrt(va / na + vb / nb)
    df_w = se**4 / ((va / na)**2 / (na - 1) + (vb / nb)**2 / (nb - 1))
    diff = a.mean() - b.mean()
    q = stats.t.ppf(0.975, df_w)
    sp = np.sqrt(((na - 1) * va + (nb - 1) * vb) / (na + nb - 2))
    g = diff / sp * (1 - 3 / (4 * (na + nb) - 9))
    p = stats.ttest_ind(a, b, equal_var=False).pvalue
    return diff, diff - q * se, diff + q * se, df_w, p, g

def holm(p):
    """Holm correction for a sequence of p-values."""
    p = np.asarray(p); order = np.argsort(p); m = len(p)
    adj = np.empty(m); running = 0.0
    for k, i in enumerate(order):
        running = max(running, min(1.0, (m - k) * p[i]))
        adj[i] = running
    return adj

rows = [compare(df.loc[df.surv == 1, c], df.loc[df.surv == 0, c]) for c in cols]
res = pd.DataFrame(rows, index=cols, columns=["diff", "lo", "hi", "df", "p", "g"])
res["p_holm"] = holm(res.p)
print(res.round(3))

# Selection differential s' and selection gradient beta (Lande & Arnold, 1983)
z = (df[cols] - df[cols].mean()) / df[cols].std(ddof=1)
w = df.surv / df.surv.mean()                      # relative fitness
s_prime = np.array([np.cov(w, z[c])[0, 1] for c in cols])
P = np.corrcoef(z.values.T)                      # correlation matrix = P of z
beta = np.linalg.solve(P, s_prime)               # beta = P^-1 s'
print(pd.DataFrame({"s_prime": s_prime, "beta": beta}, index=cols).round(3))
```

With 16 birds, no trait is significant and β flips sign erratically (beak depth −0.28, tarsus length 0.49): the lesson of section 3.7 in miniature. Run on all 100 birds, the code gives exactly the numbers in Table 2 and Table 4.

## References

- Abzhanov, A., Protas, M., Grant, B. R., Grant, P. R., & Tabin, C. J. (2004). *Bmp4* and morphological variation of beaks in Darwin's finches. *Science, 305*(5689), 1462–1465. https://doi.org/10.1126/science.1098095
- Boag, P. T., & Grant, P. R. (1981). Intense natural selection in a population of Darwin's finches (Geospizinae) in the Galápagos. *Science, 214*(4516), 82–85. https://doi.org/10.1126/science.214.4516.82
- Brown, M. B., & Forsythe, A. B. (1974). Robust tests for the equality of variances. *Journal of the American Statistical Association, 69*(346), 364–367. https://doi.org/10.1080/01621459.1974.10482955
- Cumming, G., & Finch, S. (2005). Inference by eye: Confidence intervals and how to read pictures of data. *American Psychologist, 60*(2), 170–180. https://doi.org/10.1037/0003-066X.60.2.170
- Delacre, M., Lakens, D., & Leys, C. (2017). Why psychologists should by default use Welch's t-test instead of Student's t-test. *International Review of Social Psychology, 30*(1), 92–101. https://doi.org/10.5334/irsp.82
- Grant, P. R., & Grant, B. R. (1995). Predicting microevolutionary responses to directional selection on heritable variation. *Evolution, 49*(2), 241–251. https://doi.org/10.1111/j.1558-5646.1995.tb02236.x
- Grant, P. R., & Grant, B. R. (2002). Unpredictable evolution in a 30-year study of Darwin's finches. *Science, 296*(5568), 707–711. https://doi.org/10.1126/science.1070315
- Grant, P. R., & Grant, B. R. (2006). Evolution of character displacement in Darwin's finches. *Science, 313*(5784), 224–226. https://doi.org/10.1126/science.1128374
- Grant, P. R., & Grant, B. R. (2014). *40 years of evolution: Darwin's finches on Daphne Major Island*. Princeton University Press. https://doi.org/10.1515/9781400851300
- HHMI BioInteractive. (2021). *Evolution in action: Data analysis* [Student handout, version 2, and educator materials]. Howard Hughes Medical Institute. https://www.biointeractive.org/classroom-resources/evolution-action-data-analysis
- Holm, S. (1979). A simple sequentially rejective multiple test procedure. *Scandinavian Journal of Statistics, 6*(2), 65–70. https://www.jstor.org/stable/4615733
- Janzen, F. J., & Stern, H. S. (1998). Logistic regression for empirical studies of multivariate selection. *Evolution, 52*(6), 1564–1571. https://doi.org/10.1111/j.1558-5646.1998.tb02237.x
- Lamichhaney, S., Berglund, J., Almén, M. S., Maqbool, K., Grabherr, M., Martinez-Barrio, A., Promerová, M., Rubin, C.-J., Wang, C., Zamani, N., Grant, B. R., Grant, P. R., Webster, M. T., & Andersson, L. (2015). Evolution of Darwin's finches and their beaks revealed by genome sequencing. *Nature, 518*(7539), 371–375. https://doi.org/10.1038/nature14181
- Lamichhaney, S., Han, F., Berglund, J., Wang, C., Almén, M. S., Webster, M. T., Grant, B. R., Grant, P. R., & Andersson, L. (2016). A beak size locus in Darwin's finches facilitated character displacement during a drought. *Science, 352*(6284), 470–474. https://doi.org/10.1126/science.aad8786
- Lande, R., & Arnold, S. J. (1983). The measurement of selection on correlated characters. *Evolution, 37*(6), 1210–1226. https://doi.org/10.1111/j.1558-5646.1983.tb00236.x
- Nakagawa, S., & Cuthill, I. C. (2007). Effect size, confidence interval and statistical significance: A practical guide for biologists. *Biological Reviews, 82*(4), 591–605. https://doi.org/10.1111/j.1469-185X.2007.00027.x
- Prentice, R. L., & Pyke, R. (1979). Logistic disease incidence models and case-control studies. *Biometrika, 66*(3), 403–411. https://doi.org/10.1093/biomet/66.3.403
- Price, T. D., Grant, P. R., Gibbs, H. L., & Boag, P. T. (1984). Recurrent patterns of natural selection in a population of Darwin's finches. *Nature, 309*(5971), 787–789. https://doi.org/10.1038/309787a0
- Ruxton, G. D. (2006). The unequal variance t-test is an underused alternative to Student's t-test and the Mann–Whitney U test. *Behavioral Ecology, 17*(4), 688–690. https://doi.org/10.1093/beheco/ark016
- Schenker, N., & Gentleman, J. F. (2001). On judging the significance of differences by examining the overlap between confidence intervals. *The American Statistician, 55*(3), 182–186. https://doi.org/10.1198/000313001317097960
- Shapiro, S. S., & Wilk, M. B. (1965). An analysis of variance test for normality (complete samples). *Biometrika, 52*(3–4), 591–611. https://doi.org/10.1093/biomet/52.3-4.591
- Welch, B. L. (1947). The generalization of 'Student's' problem when several different population variances are involved. *Biometrika, 34*(1–2), 28–35. https://doi.org/10.1093/biomet/34.1-2.28
