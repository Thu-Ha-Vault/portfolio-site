---
title: >-
  Hardy–Weinberg Equilibrium, Selfing and Inbreeding: From Formulas to
  Statistical Tests
type: article
tags:
  - article
  - biology
  - population-genetics
  - hardy-weinberg
  - inbreeding
section: Sinh học
folder: Sinh học / Kiến thức chung / D - Di truyền học quần thể và người
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Sinh học/BV - 14 - Di truyền học quần thể
  (EN).md
url: /en/blog/di-truyen-hoc-quan-the/
topic: biology
updated: '2026-12-05'
date: '2026-12-05'
status: draft
order: 14
lang: en
translationUrl: /blog/di-truyen-hoc-quan-the/
translationTitle: >-
  Định luật Hardy–Weinberg, tự phối và cận huyết: từ công thức đến kiểm định
  thống kê
description: >-
  Hardy–Weinberg equilibrium: proofs, chi-square and exact tests in Python,
  selfing formulas, the inbreeding coefficient F, and recessive lethal alleles.
isIndex: false
---
The Hardy–Weinberg law (Hardy, 1908) states that in a large, randomly mating population with no mutation, selection or migration, allele frequencies stay constant from one generation to the next, and genotype frequencies reach the proportions $p^2 : 2pq : q^2$ after a single generation of random mating. With a real sample, you don't check that identity by eye; you test it: a chi-square test with 1 degree of freedom, or an exact test (Wigginton et al., 2005) when an allele is rare. A sample of 1 AA : 0 Aa : 99 aa gives a chi-square $P \approx 1.5 \times 10^{-23}$, but the exact test gives only $P \approx 0.005$. In quality control of SNP data, markers with $P < 10^{-5}$ in controls are commonly removed (Anderson et al., 2010). This tutorial is written for advanced high school biology students, undergraduates in biology, medicine and pharmacy, and newcomers to bioinformatics. It covers the proofs, the inbreeding coefficient $F$, and Python code run on 216 MN blood-group samples and 2,537 people from the 1000 Genomes Project.

<div class="callout callout-note">
<p class="callout-title">Quick summary</p>

- Allele frequencies are computed over **allele copies** ($2N$ in a diploid): $p = d + h/2$.
- One generation of random mating brings an autosomal locus to $p^2 : 2pq : q^2$; $d \cdot r = (h/2)^2$ holds for the population, while a sample needs a test.
- The chi-square test for biallelic HWE has **1 degree of freedom**; when any expected count is below 5, use the exact test.
- Selfing and inbreeding **do not change allele frequencies**, they only increase homozygosity; continuous selfing gives $F_n = 1 - (1/2)^n$.
- A recessive lethal allele declines as $q_n = q_0/(1 + nq_0)$: halving it takes about $1/q_0$ generations.

</div>

## 1. The gene pool: counting alleles and counting genotypes

The gene pool is the set of all alleles at all loci in a population at a given time. Population genetics describes it with two kinds of frequency. Mixing them up easily leads to wrong answers.

**Genotype frequency** is the proportion of individuals carrying a given genotype. For a locus with two alleles, A and a, the frequencies of AA, Aa and aa are written $d$, $h$ and $r$, with $d + h + r = 1$.

**Allele frequency** is the proportion of copies of one allele among all copies of that locus. A diploid carries two copies of each autosomal locus, so $N$ individuals hold $2N$ copies: an AA individual contributes two copies of A, an Aa individual one, and an aa individual none. Dividing by $2N$:

$$p = \frac{2n_{AA} + n_{Aa}}{2N} = d + \frac{h}{2}, \qquad q = r + \frac{h}{2} = 1 - p.$$

If you treat each individual as contributing two gametes that stand for its two copies, "counting gametes" gives the same answer. Still, the right unit is the allele copy, because that is what gets passed on when gametes form under the law of segregation ([Mendel's laws](/en/blog/quy-luat-mendel/)).

| Genotype | Individuals | Genotype frequency | Copies of A | Copies of a |
|---|---|---|---|---|
| AA | 500 | $d = 0.5$ | 1,000 | 0 |
| Aa | 200 | $h = 0.2$ | 200 | 200 |
| aa | 300 | $r = 0.3$ | 0 | 600 |
| Total | 1,000 | 1 | 1,200 | 800 |

The pea population in the table has $p = 1{,}200/2{,}000 = 0.6$; the formula gives the same, $0.5 + 0.2/2 = 0.6$.

The same counting extends naturally. For the ABO blood group, with three alleles $I^A, I^B, I^O$ at frequencies $p, q, r$, each allele's frequency equals the frequency of its homozygote plus half the frequencies of the heterozygotes that carry it. For an X-linked gene, an XX individual contributes two copies and an XY individual only one, so the total number of copies is $2N_{\text{female}} + N_{\text{male}}$, and allele frequencies in the XY sex equal the corresponding phenotype frequencies ([sex-linked inheritance](/en/blog/di-truyen-lien-ket-voi-gioi-tinh/)).

## 2. The Hardy–Weinberg law: proof and five assumptions

### 2.1. Proof

Random mating between individuals is equivalent to drawing two gametes at random from the population's gamete pool. If each gamete carries A with probability $p$ and a with probability $q$, and the two gametes are independent, the multiplication rule for independent events ([probability](/en/blog/probability-biology/)) gives:

$$P(AA) = p^2, \qquad P(Aa) = 2pq, \qquad P(aa) = q^2.$$

The factor 2 comes from the two ways to form a heterozygote: A from the father and a from the mother, or the other way around. The frequency of A in the offspring generation is

$$p' = p^2 + \frac{2pq}{2} = p(p+q) = p.$$

The allele frequency is unchanged, and the result does not depend on the starting structure $d : h : r$. The pea population in section 1 starts at 0.5 : 0.2 : 0.3, far from equilibrium; after one generation of random mating, the offspring are at $0.36 : 0.48 : 0.16$ and stay there. For an autosomal gene with equal allele frequencies in the two sexes, **one generation** of random mating is enough.

The equilibrium structure implies the identity $d \cdot r = p^2 q^2 = (h/2)^2$. The identity holds exactly for an infinite population at equilibrium. In a sample of 100 or 1,000 individuals, $d \cdot r$ almost never equals $(h/2)^2$ exactly, even when the population really is at equilibrium, because samples always fluctuate. The right question is whether the deviation is larger than random fluctuation would produce. That is the job of the tests in section 3.

<div class="callout callout-example">
<p class="callout-title">Unequal frequencies in the two sexes, and X-linked genes</p>

If the frequency of A in males ($p_m$) differs from that in females ($p_f$), the offspring have $AA = p_m p_f$, not yet $p^2$; but the offspring allele frequency, shared by both sexes, is $(p_m + p_f)/2$, so equilibrium takes **two** generations. For an X-linked gene, sons receive their X from their mother, so $p_m' = p_f$, while daughters receive one X from each parent, so $p_f' = (p_m + p_f)/2$. The difference $p_f - p_m$ flips sign and halves every generation: the population approaches equilibrium in damped oscillations. Testing HWE for X-chromosome markers needs dedicated methods that account for males carrying a single copy (Graffelman & Weir, 2016).

</div>

### 2.2. Five assumptions and the traces left when they fail

The proof above relies on several assumptions, usually grouped into five conditions (Hartl & Clark, 2007; Indira Gandhi National Open University [IGNOU], n.d.-a). Each violated condition is an evolutionary force, covered in detail in the article on [mechanisms of evolution](/en/blog/bang-chung-va-co-che-tien-hoa/). For anyone analyzing data, what matters is the trace each violation leaves.

| Assumption | When violated | What shows up in the data |
|---|---|---|
| Very large population | Genetic drift | Allele frequencies fluctuate at random; alleles may be lost or fixed |
| Random mating | Selfing, inbreeding, assortative mating | Allele frequencies unchanged but a **heterozygote deficit** ($\hat F > 0$) |
| No mutation | New alleles appear | Very slow, hard to see within one generation |
| No selection | Directional change in allele frequencies | HWE deviation in adults if genotypes differ in viability |
| No migration, no population structure | Pooling populations with different frequencies | **Spurious heterozygote deficit** (Wahlund effect) |

The last row is easy to get wrong in data analysis, so it is worth working through with numbers. Take two populations of equal size, each in perfect equilibrium, with $p_1 = 0.2$ and $p_2 = 0.8$. Each has a heterozygote fraction of $2 \times 0.2 \times 0.8 = 0.32$. Pool them, and the observed heterozygote fraction is still 0.32, but the overall allele frequency is 0.5, so the expected fraction is 0.5. The pooled sample seems to have a severe heterozygote deficit, $\hat F = 1 - 0.32/0.5 = 0.36$, even though nobody inbred. Section 3.4 meets the same effect again in real ABO data.

### 2.3. A quick application: carrier frequency for a recessive disease

A familiar use of HWE in medical genetics is estimating carrier frequency from disease frequency. If albinism affects 1 in 10,000 people, then $q^2 = 0.0001$, $q = 0.01$, and the heterozygote frequency is $2pq = 2 \times 0.99 \times 0.01 = 0.0198$, close to 1 in 50: for every affected person there are about 200 carriers. The calculation is only trustworthy when the assumptions in the table above roughly hold, random mating in particular; the topic continues in the article on [medical genetics](/en/blog/di-truyen-hoc-nguoi-va-di-truyen-y-hoc/).

### 2.4. Background: the question of 1908

When Mendelian inheritance had just been rediscovered, some argued that a dominant trait should gradually spread to a 3 : 1 ratio in the population. The mathematician G. H. Hardy replied in *Science* that in a large, randomly mating population, the proportions $p^2 : 2pq : q^2$ are maintained (Hardy, 1908). The same year, the German physician Wilhelm Weinberg reached a similar result independently. Crow (1999) explains why this German-language contribution was long overlooked by English speakers, and Stern's (1943) paper introduced Weinberg's result to English-speaking readers.

## 3. Methods tutorial: testing HWE with chi-square and the exact test

This section turns the question "is the population in equilibrium?" into a statistical test within the null hypothesis and $P$-value framework (hypothesis testing). The null hypothesis ($H_0$): the sample was drawn from a population in Hardy–Weinberg equilibrium.

### 3.1. Three steps

**Step 1: estimate the allele frequency.** $\hat p = (2n_{AA} + n_{Aa})/2N$, $\hat q = 1 - \hat p$.

**Step 2: chi-square (goodness of fit).** The expected counts under $H_0$ are $N\hat p^2$, $2N\hat p \hat q$ and $N\hat q^2$. The statistic $\chi^2 = \sum (O - E)^2/E$ is compared with a chi-square distribution with **1 degree of freedom**: 3 genotype classes, minus 1 because the total is fixed at $N$, minus 1 more because $\hat p$ is estimated from the same data. To see the direction of the deviation, compute $\hat F = 1 - H_{\text{observed}}/H_{\text{expected}}$, where $H$ is the heterozygote fraction: $\hat F > 0$ means a heterozygote deficit, $\hat F < 0$ an excess.

**Step 3: the exact test.** Chi-square relies on a large-sample approximation and loses accuracy when any cell has a small expected count, which always happens when an allele is rare. The exact test uses no approximation. Holding the sample size $N$ and the number of rare-allele copies fixed, it computes the exact probability of every possible heterozygote count under $H_0$, then sums the probabilities of all configurations as likely as or less likely than the observed one. Comparisons of HWE tests have long discussed how accurate chi-square is when alleles are rare (Emigh, 1980), and Guo and Thompson (1992) extended the exact test to multiallelic loci. Wigginton et al. (2005) gave a fast recursive algorithm and showed that chi-square can inflate the type I error even with samples of about 1,000 people, while the exact test keeps it under control. The recursion links two adjacent heterozygote counts of the same parity:

$$P(n_{Aa} - 2) = P(n_{Aa}) \cdot \frac{n_{Aa}(n_{Aa} - 1)}{4\,(n_{AA} + 1)(n_{aa} + 1)}.$$

The Python functions below implement that algorithm along with chi-square, using only numpy and scipy.

```python
import numpy as np
from scipy.stats import chi2

def hwe_exact(n_AA, n_Aa, n_aa):
    """Biallelic HWE exact test using the recursion of Wigginton et al. (2005)."""
    n = n_AA + n_Aa + n_aa
    n_rare = min(2 * n_AA + n_Aa, 2 * n_aa + n_Aa)   # copies of the rarer allele
    probs = np.zeros(n_rare + 1)
    # start near the expected heterozygote count, same parity as n_rare
    mid = int(n_rare * (2 * n - n_rare) / (2 * n))
    if (n_rare - mid) % 2:
        mid += 1
    probs[mid] = 1.0
    het, hom_r = mid, (n_rare - mid) // 2
    hom_c = n - het - hom_r
    while het >= 2:                       # walk down
        probs[het - 2] = probs[het] * het * (het - 1) / (4.0 * (hom_r + 1) * (hom_c + 1))
        het, hom_r, hom_c = het - 2, hom_r + 1, hom_c + 1
    het, hom_r = mid, (n_rare - mid) // 2
    hom_c = n - het - hom_r
    while het <= n_rare - 2:              # walk up
        probs[het + 2] = probs[het] * 4.0 * hom_r * hom_c / ((het + 2.0) * (het + 1.0))
        het, hom_r, hom_c = het + 2, hom_r - 1, hom_c - 1
    probs /= probs.sum()
    p_obs = probs[n_Aa]
    return min(1.0, probs[probs <= p_obs * (1 + 1e-7)].sum())

def hwe_chisq(n_AA, n_Aa, n_aa):
    n = n_AA + n_Aa + n_aa
    p = (2 * n_AA + n_Aa) / (2 * n)
    q = 1 - p
    obs = np.array([n_AA, n_Aa, n_aa])
    exp = np.array([n * p * p, 2 * n * p * q, n * q * q])
    x2 = ((obs - exp) ** 2 / exp).sum()
    f_hat = 1 - n_Aa / (2 * n * p * q)     # > 0: heterozygote deficit
    return p, x2, chi2.sf(x2, df=1), f_hat

for g in [(120, 400, 680), (1, 0, 99), (1, 0, 49)]:
    p, x2, p_chi, f = hwe_chisq(*g)
    print(g, f"p={p:.3f} chi2={x2:.2f} P_chi={p_chi:.2g} P_exact={hwe_exact(*g):.2g} F={f:.3f}")
```

<div class="callout callout-warning">
<p class="callout-title">Three common mistakes</p>

- **Using 2 degrees of freedom.** Forgetting to subtract the estimated parameter $\hat p$ makes the $P$-value larger than it should be, so the test becomes overly conservative.
- **Concluding "equilibrium" when $P > 0.05$.** Failing to reject $H_0$ does not prove the population is in equilibrium, especially with small samples, where the test has low power.
- **Pooling several populations before testing.** Groups with different allele frequencies, once pooled, show a spurious heterozygote deficit (the Wahlund effect, section 2.2). Test each population separately (example 4).

</div>

### 3.2. Examples 1 and 2: a classic exercise and a trap

A familiar exercise in Vietnam's grade 12 biology textbook gives a population of 120 AA : 400 Aa : 680 aa and asks whether it is in equilibrium (Bộ Giáo dục và Đào tạo, n.d.). The estimate is $\hat p = (240 + 400)/2{,}400 = 0.267$; the expected counts are 85.3 : 469.3 : 645.3, so there are about 69 fewer heterozygotes than expected. Running the functions above:

| Sample (AA : Aa : aa) | $\hat p$ | $\chi^2$ | Chi-square $P$ | Exact $P$ | $\hat F$ |
|---|---|---|---|---|---|
| 120 : 400 : 680 | 0.267 | 26.19 | $3.1 \times 10^{-7}$ | $6.5 \times 10^{-7}$ | 0.148 |
| 1 : 0 : 99 | 0.010 | 100.0 | $1.5 \times 10^{-23}$ | 0.005 | 1.000 |
| 1 : 0 : 49 | 0.020 | 50.0 | $1.5 \times 10^{-12}$ | 0.010 | 1.000 |

For the first sample, both tests agree: the population has a heterozygote deficit, $\hat F \approx 0.15$.

The other two samples are a trap. Among 100 individuals there are only two copies of the rare allele, and both sit in a single AA individual. The expected AA count is $100 \times 0.01^2 = 0.01$; chi-square divides the squared deviation by 0.01, so the statistic balloons to 100 and $P$ drops to $10^{-23}$. The exact test asks the right question: with 100 individuals and exactly two copies of the rare allele, how likely is it that both land in the same individual? About 0.5%: notable, but far from overwhelming evidence. The working rule: when any cell has an expected count below 5, use the exact test.

### 3.3. Example 3: MN blood groups in 216 populations

The MN blood-group locus is a good example because the two alleles, M and N, are codominant, so serological typing distinguishes all three genotypes. The `Mourant` dataset in the R package HardyWeinberg (Graffelman, 2015, 2025) holds MM, MN and NN counts for 216 human samples, taken from table 2.5 of the monograph by Mourant et al. (1976); sample sizes range from 479 to 31,564 people, with a median of 1,000. Running both functions on all 216 samples:

- At $\alpha = 0.05$, chi-square rejects HWE in 53 samples and the exact test in 52; the two tests differ in only 1 sample, because the samples are large and the alleles are not rare.
- With 216 tests, about 11 samples would be rejected at 0.05 by chance alone, even if every population were in equilibrium. After Bonferroni correction ($\alpha = 0.05/216 \approx 2.3 \times 10^{-4}$), 21 samples remain under chi-square and 19 under the exact test.
- $\hat F$ has a median of −0.003, and most samples sit close to equilibrium, but it ranges from −0.53 to +0.35.

![Each point is one MN sample on a de Finetti triangle: the distances to the three sides represent the MM, MN and NN frequencies](/vault-assets/bv-14-di-truyen-hoc-quan-the-1-en-c4aa92fb.webp)
*Figure 1. Each point is one MN sample on a de Finetti triangle: the distances to the three sides represent the MM, MN and NN frequencies; the curve marks where populations in HW equilibrium fall. Colors follow the Bonferroni-corrected exact test. Data: Mourant et al. (1976) via the HardyWeinberg package 1.7.9.*

Of the 19 samples rejected after correction, 13 show a heterozygote excess and 6 a deficit. A deficit has many biological explanations, such as inbreeding or pooled populations; a strong excess is much harder to explain biologically. The first sample in the dataset, from Russia, has 1,743 MM, 3,222 MN and 763 NN, with $\hat F = -0.16$ and $P \approx 10^{-33}$. A US sample of 90 MM, 473 MN and 56 NN has $\hat F = -0.53$: 76% of the people are heterozygous, while HWE at the sample's allele frequency predicts only about 50%. For points like these, the first hypothesis to check is a transcription error, misaligned rows or a typing error; pinning down the cause requires tracing each number back to its source.

By contrast, a Greenland sample of 475 MM, 89 MN and 5 NN has a fairly rare N allele ($\hat q \approx 0.09$) yet fits HWE (exact $P \approx 0.60$). A rare allele does not imply a departure from equilibrium; it only calls for the right test.

### 3.4. Example 4: the multiallelic ABO gene in 1000 Genomes

The `ABO1KG` dataset in the same package contains ABO genotypes predicted from 5 SNPs for 3,202 people in the expanded 1000 Genomes cohort, sequenced genome-wide at high coverage (Byrska-Bishop et al., 2022; Graffelman, 2025).

Two design decisions come before any test. First, the dataset includes parent–parent–child trios, and children and parents are not independent observations, so only the 2,594 people with no recorded parents are kept, 2,537 of whom have a genotype. Second, the sample spans five continental regions (Africa AFR, the Americas AMR, East Asia EAS, Europe EUR, South Asia SAS) with different allele frequencies, so each region must be tested separately. Three alleles give six genotypes; chi-square has $6 - 1 - 2 = 3$ degrees of freedom because two allele frequencies are estimated. The permutation $P$-value comes from shuffling the $2N$ alleles at random 2,000 times, which approximates the exact test for multiple alleles.

| Region | $N$ | $\hat p$ (A) | $\hat q$ (B) | $\hat r$ (O) | Chi-square $P$ | Permutation $P$ |
|---|---|---|---|---|---|---|
| AFR | 532 | 0.140 | 0.149 | 0.711 | 0.22 | 0.20 |
| AMR | 489 | 0.172 | 0.076 | 0.753 | 0.043 | 0.043 |
| EAS | 512 | 0.190 | 0.194 | 0.616 | 0.73 | 0.74 |
| EUR | 497 | 0.293 | 0.090 | 0.618 | 0.29 | 0.29 |
| SAS | 507 | 0.168 | 0.237 | 0.596 | 0.23 | 0.23 |

Four regions fit HWE; AMR has $P \approx 0.04$, but after correcting for five tests ($0.05/5 = 0.01$) it is no longer significant. Pooling all 2,537 people (AA 105, AO 624, BB 78, BO 467, AB 138, OO 1,125), chi-square gives $P \approx 0.005$ and $\hat F = 0.045$: the pooled sample "deviates from equilibrium" while none of its parts does. That is the Wahlund effect from section 2.2, driven here by the B allele frequency ranging from 0.076 to 0.237 across regions.

The same data show the limits of the multiallelic formula. Suppose you only know the A, B, AB and O phenotypes, as in routine blood typing: group A lumps AA with AO, and group B lumps BB with BO. You can't count alleles directly, but you can estimate $p, q, r$ with the EM (expectation–maximization) algorithm: guess $p, q, r$; use HWE to split group A into AA and AO in the ratio $p^2 : 2pr$, and likewise for group B; count alleles on the predicted genotypes; repeat until convergence. On the European data, EM from phenotypes gives $\hat p = 0.292$, $\hat q = 0.087$, $\hat r = 0.621$, very close to the genotype-based estimates (0.293; 0.090; 0.618). But EM *assumed* HWE to separate AA from AO, so the phenotype data carry almost no information left for testing HWE itself. Expanding $(p + q + r)^2$ works for estimation; testing equilibrium at the ABO locus requires genotype data.

### 3.5. Example 5: when genotypes are inferred from phenotypes

A common lab exercise tests the ability to taste phenylthiocarbamide (PTC) and then applies the Hardy–Weinberg law. One lab manual gives a hypothetical dataset of 150 TT : 96 Tt : 225 tt ($N = 471$), in which fast tasters are classified as TT and slow tasters as Tt (IGNOU, n.d.-b). Running the functions above gives $\chi^2 \approx 159$ and $\hat F = 0.58$, a heterozygote deficit larger than in the offspring of full siblings ($F = 0.25$, section 4.3). The conclusion "the population is not in equilibrium" is not credible here: the genotypes are inferred from phenotypes, and taste sensitivity depends on many other factors, as the manual itself notes. Misclassifying some heterozygotes as homozygotes is enough to produce that deficit. HWE can only be tested when the measurement distinguishes homozygotes from heterozygotes.

### 3.6. HWE in quality control of SNP data

Examples 3 and 5 lead straight to a common use of HWE testing today: filtering genotyping data. In genome-wide association studies (GWAS) with hundreds of thousands to millions of SNPs, a systematic genotyping error at one SNP, such as a caller misreading heterozygotes as homozygotes, often distorts the genotype proportions. The quality control protocol of Anderson et al. (2010) removes SNPs with an HWE $P$ below $10^{-5}$ and stresses testing in **controls** only, because in cases a deviation from HWE may be a real signal of a disease-associated locus. The authors also note that published thresholds range from 0.001 to $5.7 \times 10^{-7}$.

PLINK (Purcell et al., 2007) tests HWE for every SNP; the R package HardyWeinberg (Graffelman, 2015) provides `HWExact`, `HWChisq` and `HWPerm.mult` for multiple alleles, plus `HWTernaryPlot` and `HWQqplot` for plots. Full QC includes other steps as well, such as filtering on missingness and minor allele frequency (Anderson et al., 2010; Turner et al., 2011).

## 4. Selfing and inbreeding: deriving the formulas and the coefficient F

### 4.1. Deriving the selfing formula

In each generation of self-fertilization, AA individuals produce only AA, aa only aa, and Aa produces $\tfrac14$ AA : $\tfrac12$ Aa : $\tfrac14$ aa. Starting from $d : h : r$, after one generation the heterozygote fraction drops to $h/2$, and the lost half is split evenly between the two homozygotes. Repeating $n$ times:

$$H_n = \frac{h}{2^n}, \qquad d_n = d + \frac{h - h/2^n}{2}, \qquad r_n = r + \frac{h - h/2^n}{2}.$$

The allele frequency after $n$ generations is $p_n = d_n + H_n/2 = d + h/2 = p$: **unchanged**. Selfing neither creates nor removes alleles; it only converts heterozygotes into homozygotes. The code below checks the formula with exact fractions:

```python
from fractions import Fraction as Fr

d0, h0, r0 = Fr(3, 10), Fr(1, 2), Fr(1, 5)     # any starting structure
d, h, r = d0, h0, r0
for n in range(1, 6):
    d, h, r = d + h / 4, h / 2, r + h / 4        # one generation of selfing
    assert h == h0 / 2**n
    assert d == d0 + (h0 - h0 / 2**n) / 2
    assert d + h / 2 == d0 + h0 / 2              # allele frequency unchanged
print("Selfing formulas hold for n = 1..5")
```

After many generations, the population consists of homozygous pure lines, which breeders exploit by producing inbred lines before crossing them for hybrid vigor ([genetics in plant and animal breeding](/en/blog/ung-dung-di-truyen-hoc-vao-chon-giong/)).

### 4.2. Wright's inbreeding coefficient F

Wright (1922) introduced a single measure for every form of mating between relatives: the **inbreeding coefficient** $F$ is the probability that the two alleles at a locus in an individual are **identical by descent** (IBD), that is, both copies of one allele in a common ancestor. With probability $F$, the two alleles are one ancestral allele duplicated, so the individual is certainly homozygous: AA with probability $p$, aa with probability $q$. With probability $1 - F$, the two alleles are independent, as under random mating. Adding the two cases:

$$AA = p^2 + pqF, \qquad Aa = 2pq(1 - F), \qquad aa = q^2 + pqF.$$

This is the general form (Hartl & Clark, 2007; Wright, 1922). $F = 0$ recovers the Hardy–Weinberg structure, and $F = 1$ gives a fully homozygous population. The middle line gives $F = 1 - H_{\text{observed}}/2pq$, which is exactly $\hat F$ from section 3: a heterozygote deficit in a sample is measured on the same scale as inbreeding.

Under continuous selfing from a population with $F_0 = 0$, heterozygosity halves each generation, so $1 - F_n = (1/2)^n$, that is, $F_n = 1 - (1/2)^n$: 0.5, 0.75, 0.875, 0.9375 and 0.96875 for $n = 1$ to 5. The formula $H_n = h/2^n$ above is the special case that starts from $h = 2pq$.

![Continuous selfing: the heterozygote fraction (bars) halves every generation, and the inbreeding coefficient F_n (line) approaches 1](/vault-assets/bv-14-di-truyen-hoc-quan-the-2-en-1e6cc309.webp)
*Figure 2. Continuous selfing: the heterozygote fraction (bars) halves every generation, and the inbreeding coefficient $F_n$ (line) approaches 1. Computed from the formula.*

### 4.3. Inbreeding: same direction, slower pace

Inbreeding between relatives increases homozygosity in the same direction as selfing, but much more slowly. The offspring's $F$ is computed with Wright's (1922) path-counting method: for each common ancestor, count the generations $n_1$ from the father up to the ancestor and $n_2$ from the mother up to the ancestor, then add a contribution of $(1/2)^{n_1 + n_2 + 1}$, multiplied by $1 + F_A$ if that ancestor is itself inbred.

```mermaid
flowchart TB
    G["Shared grandparents (2 people)"] --> P1["First child of the grandparents"]
    G --> P2["Second child of the grandparents"]
    P1 --> C1["Father of X"]
    P2 --> C2["Mother of X"]
    C1 --> X["Individual X"]
    C2 --> X
```

The father and mother of X in the diagram are first cousins. For each grandparent, $n_1 = n_2 = 2$, contributing $(1/2)^5 = 1/32$; there are two common ancestors, so $F = 2/32 = 1/16$. The same method gives:

| Parents' relationship | Common ancestors | $n_1 + n_2 + 1$ | Offspring $F$ |
|---|---|---|---|
| Selfing | the individual itself | 1 | 1/2 |
| Full siblings | father and mother | 3 | 1/4 |
| First cousins | 2 grandparents | 5 | 1/16 ≈ 0.0625 |
| Second cousins | 2 great-grandparents | 7 | 1/64 ≈ 0.0156 |

The value 0.0156 matches the threshold Bittles and Black (2010) use to define a consanguineous marriage ($F \ge 0.0156$, that is, second cousins or closer).

## 5. Inbreeding depression: the dominance and overdominance hypotheses

### 5.1. Definition

If selfing and inbreeding leave allele frequencies unchanged, where does the harm come from? Inbreeding depression is the reduction in survival and fertility among offspring of related individuals compared with offspring of randomly mating individuals (Charlesworth & Willis, 2009). Severe birth defects are only the extreme end, not a required sign.

### 5.2. Two hypotheses

Under the **dominance hypothesis** (more precisely, partial dominance), populations always carry many harmful alleles at low frequency, mostly recessive or nearly so, which are largely masked in heterozygotes. Inbreeding adds $pqF$ to each homozygote class and exposes these alleles. Under the **overdominance hypothesis**, heterozygotes at some loci are fitter than both homozygotes; inbreeding removes heterozygotes and so lowers fitness, even without any "bad" allele. The review by Charlesworth and Willis (2009) concludes that inbreeding depression and hybrid vigor are mainly caused by harmful recessive mutations, which favors dominance.

| | Dominance | Overdominance |
|---|---|---|
| Cause | Harmful recessive alleles exposed in homozygotes | Loss of heterozygote advantage |
| Harmful alleles | Present, at low frequency | May be absent |
| Selection within inbred lines | Can gradually remove harmful alleles (purging), so depression declines | Cannot remove it, because the harm comes from homozygosity itself |

### 5.3. Evidence from wild populations and from humans

Keller and Waller (2002) synthesized pedigree and molecular studies on the effects of inbreeding in wild populations, a topic closely tied to conserving small populations, where mating between relatives is hard to avoid.

In humans, consanguineous marriage raises the risk that children inherit autosomal recessive disorders, with the size of the effect depending on the relationship and the population. Bittles and Black (2010) report that mortality among the offspring of first cousins is about 3.5% higher than among the offspring of unrelated couples. The National Society of Genetic Counselors recommends genetic counseling and screening for couples who are second cousins or closer (Bennett et al., 2002), and Hamamy (2012) gives guidance on building this counseling into preconception primary care.

## 6. Recessive lethal alleles: proof and simulation

### 6.1. Proof

Assumptions: random mating, aa individuals die before reproducing, AA and Aa are equally viable, no mutation. At the zygote stage, genotypes follow $p^2 : 2pq : q^2$. After selection only AA and Aa remain, with total frequency $p^2 + 2pq$, and allele a survives only in Aa:

$$q_{n+1} = \frac{pq}{p^2 + 2pq} = \frac{q}{p + 2q} = \frac{q_n}{1 + q_n}.$$

Take reciprocals: $1/q_{n+1} = 1/q_n + 1$. Each generation $1/q$ grows by exactly 1, so $1/q_n = 1/q_0 + n$, that is,

$$q_n = \frac{q_0}{1 + n q_0}.$$

The formula (Hartl & Clark, 2007) was checked by exact fractional recursion with $q_0 = 1/100$ and $n = 1$ to 20.

### 6.2. What it means: selection slows down

For $q$ to fall from $q_0$ to $q_0/2$ requires $1/q_n = 2/q_0$, that is, $n = 1/q_0$ generations. An allele with $q_0 = 0.5$ needs only 2 generations to fall to 0.25; an allele with $q_0 = 0.01$ needs 100 generations to fall to 0.005, about 2,500 years if a human generation is 25 years.

The reason is that a rare allele sits almost entirely in heterozygotes. The fraction of a copies found in Aa individuals is $2pq/(2pq + 2q^2) = p$; with $q = 0.01$, 99% of copies of the lethal allele are in healthy carriers, where selection cannot "see" them.

### 6.3. A Wright–Fisher simulation

The formula above assumes an infinite population. The Wright–Fisher model adds randomness: each generation, after selection, a population of $N$ individuals is formed by drawing $2N$ gametes with an a-allele frequency of $q/(1+q)$. Running 400 replicates with $q_0 = 0.5$ gives these results after 10 generations: a mean of 0.0836 with $N = 500$, close to the analytic value of 0.0833; with $N = 50$, a mean of 0.0751, and the allele already lost in 5% of replicates. After 30 generations, the allele is lost in 77.5% of replicates with $N = 50$, but only 0.75% with $N = 500$.

![Frequency of a recessive lethal allele: the analytic solution (black) and the mean of 400 Wright–Fisher simulations with N = 500 and N = 50](/vault-assets/bv-14-di-truyen-hoc-quan-the-3-en-80c3067e.webp)
*Figure 3. Frequency of a recessive lethal allele: the analytic solution (black) and the mean of 400 Wright–Fisher simulations with $N = 500$ and $N = 50$; shaded bands contain 95% of replicates. Simulated data.*

The large population tracks the solution closely; the small one fluctuates widely because drift is layered on top of selection, just as the assumptions table in section 2.2 predicts. When mutation regenerates allele a, the population reaches a mutation–selection balance, the subject of the article on [mechanisms of evolution](/en/blog/bang-chung-va-co-che-tien-hoa/).

```python
import numpy as np

rng = np.random.default_rng(2026)
q0, G, R = 0.5, 30, 400                      # starting frequency, generations, replicates
for N in (500, 50):
    Q = np.empty((R, G + 1)); Q[:, 0] = q0
    for t in range(G):
        q_sel = Q[:, t] / (1 + Q[:, t])          # after aa individuals die
        Q[:, t + 1] = rng.binomial(2 * N, q_sel) / (2 * N)   # draw 2N gametes
    print(N, "mean q10:", Q[:, 10].mean().round(4),
          "fraction lost after 30 generations:", (Q[:, 30] == 0).mean())
print("analytic q10:", q0 / (1 + 10 * q0))
```

## 7. Inbreeding in humans and Vietnam's marriage law

Vietnam's 2014 Law on Marriage and Family prohibits marriage between people who are related "within three generations" (Article 5, clause 2, point d; Quốc hội, 2014). As defined in clause 18 of Article 3, these are people born of the same root: the parents are the first generation; siblings with both parents in common, or only the father or only the mother in common, are the second generation; and children of a parent's siblings (in Vietnamese kinship terms, children of paternal and maternal uncles and aunts) are the third generation. The range covers the first, second and third generations.

This way of counting is easy to confuse with genetic terminology. The law counts the founding generation (the shared parents) as the first, whereas the term "cousin" starts counting at the grandchildren's generation. So the law's "third generation" is exactly **first cousins**, whose children have $F = 1/16$ according to the table in section 4.3. "Within three generations" includes full siblings (offspring $F$ of 1/4) and first cousins (offspring $F$ of 1/16), but not second cousins (offspring $F$ of 1/64), a group the genetic counseling recommendation in section 5.3 still covers.

## 8. Conclusion

The Hardy–Weinberg law is a null model: it describes what a population would look like if no evolutionary force were acting, and its value lies in measuring departures from that model. To measure them properly, you need a test rather than the identity $d \cdot r = (h/2)^2$: chi-square for large samples, the exact test when a cell has a small expected count, plus a correction when running many tests. Selfing and inbreeding, for their part, leave allele frequencies unchanged and push genotypes toward homozygosity, as measured by the coefficient $F$.

If you have genotype counts for a locus, you can start right away: compute $\hat p$ and $\hat F$, run `hwe_exact` from section 3.1, and check whether the sample pools several groups or infers genotypes from phenotypes before drawing conclusions. The next article in the series, [human and medical genetics](/en/blog/di-truyen-hoc-nguoi-va-di-truyen-y-hoc/), applies these tools to pedigrees and genetic counseling.

## Frequently asked questions

**How many degrees of freedom does the chi-square test for Hardy–Weinberg equilibrium have?** For a biallelic gene, 1 degree of freedom (3 classes − 1 − 1 estimated parameter). For a three-allele gene such as ABO, 3 degrees of freedom (6 classes − 1 − 2 parameters).

**What is the inbreeding coefficient of a child of cousins?** A child of first cousins has $F = 1/16$; a child of second cousins has $F = 1/64$.

**Why does Vietnamese law prohibit marriage within three generations?** The range includes full siblings and first cousins. A child of first cousins has $F = 1/16$: at each locus, there is a 6.25% chance that the two alleles are copies of the same ancestral allele, so harmful recessive alleles are more likely to end up homozygous. Bittles and Black (2010) report that mortality among the offspring of such couples is about 3.5% higher than among the offspring of unrelated couples.

**What are the formulas for selfing and for a lethal allele?** Continuous selfing from a population with $F_0 = 0$ gives $F_n = 1 - (1/2)^n$: the heterozygote fraction halves every generation while the allele frequency stays the same. A recessive lethal allele declines as $q_n = q_0/(1 + nq_0)$; with $q_0 = 0.01$, it takes 100 generations to reach 0.005.

## References

Anderson, C. A., Pettersson, F. H., Clarke, G. M., Cardon, L. R., Morris, A. P., & Zondervan, K. T. (2010). Data quality control in genetic case-control association studies. *Nature Protocols, 5*(9), 1564–1573. https://doi.org/10.1038/nprot.2010.116

Bennett, R. L., Motulsky, A. G., Bittles, A., Hudgins, L., Uhrich, S., Doyle, D. L., Silvey, K., Scott, C. R., Cheng, E., McGillivray, B., Steiner, R. D., & Olson, D. (2002). Genetic counseling and screening of consanguineous couples and their offspring: Recommendations of the National Society of Genetic Counselors. *Journal of Genetic Counseling, 11*(2), 97–119. https://doi.org/10.1023/A:1014593404915

Bittles, A. H., & Black, M. L. (2010). Consanguinity, human evolution, and complex diseases. *Proceedings of the National Academy of Sciences, 107*(Suppl. 1), 1779–1786. https://doi.org/10.1073/pnas.0906079106

Bộ Giáo dục và Đào tạo. (n.d.). *Sinh học 12* (chương trình cơ bản) [Biology 12, standard program]. Nhà xuất bản Giáo dục.

Byrska-Bishop, M., Evani, U. S., Zhao, X., Basile, A. O., Abel, H. J., Regier, A. A., Corvelo, A., Clarke, W. E., Musunuri, R., Nagulapalli, K., Fairley, S., Runnels, A., Winterkorn, L., Lowy, E., Eichler, E. E., Korbel, J. O., Lee, C., Marschall, T., Devine, S. E., … Zody, M. C. (2022). High-coverage whole-genome sequencing of the expanded 1000 Genomes Project cohort including 602 trios. *Cell, 185*(18), 3426–3440.e19. https://doi.org/10.1016/j.cell.2022.08.004

Charlesworth, D., & Willis, J. H. (2009). The genetics of inbreeding depression. *Nature Reviews Genetics, 10*(11), 783–796. https://doi.org/10.1038/nrg2664

Crow, J. F. (1999). Hardy, Weinberg and language impediments. *Genetics, 152*(3), 821–825. https://doi.org/10.1093/genetics/152.3.821

Emigh, T. H. (1980). A comparison of tests for Hardy-Weinberg equilibrium. *Biometrics, 36*(4), 627–642. https://doi.org/10.2307/2556115

Graffelman, J. (2015). Exploring diallelic genetic markers: The HardyWeinberg package. *Journal of Statistical Software, 64*(3), 1–23. https://doi.org/10.18637/jss.v064.i03

Graffelman, J. (2025). *HardyWeinberg: Statistical tests and graphics for Hardy-Weinberg equilibrium* (R package version 1.7.9) [Computer software]. CRAN. https://doi.org/10.32614/CRAN.package.HardyWeinberg

Graffelman, J., & Weir, B. S. (2016). Testing for Hardy–Weinberg equilibrium at biallelic genetic markers on the X chromosome. *Heredity, 116*(6), 558–568. https://doi.org/10.1038/hdy.2016.20

Guo, S. W., & Thompson, E. A. (1992). Performing the exact test of Hardy-Weinberg proportion for multiple alleles. *Biometrics, 48*(2), 361–372. https://doi.org/10.2307/2532296

Hamamy, H. (2012). Consanguineous marriages: Preconception consultation in primary health care settings. *Journal of Community Genetics, 3*(3), 185–192. https://doi.org/10.1007/s12687-011-0072-y

Hardy, G. H. (1908). Mendelian proportions in a mixed population. *Science, 28*(706), 49–50. https://doi.org/10.1126/science.28.706.49

Hartl, D. L., & Clark, A. G. (2007). *Principles of population genetics* (4th ed.). Sinauer Associates.

Indira Gandhi National Open University. (n.d.-a). *BBCCT-121 Concepts in genetics, Block 4: Genetic basis of evolution*. IGNOU.

Indira Gandhi National Open University. (n.d.-b). *BBCCL-122 Concepts in genetics: Laboratory*. IGNOU.

Keller, L. F., & Waller, D. M. (2002). Inbreeding effects in wild populations. *Trends in Ecology & Evolution, 17*(5), 230–241. https://doi.org/10.1016/S0169-5347(02)02489-8

Mourant, A. E., Kopeć, A. C., & Domaniewska-Sobczak, K. (1976). *The distribution of the human blood groups and other polymorphisms* (2nd ed.). Oxford University Press.

Purcell, S., Neale, B., Todd-Brown, K., Thomas, L., Ferreira, M. A. R., Bender, D., Maller, J., Sklar, P., de Bakker, P. I. W., Daly, M. J., & Sham, P. C. (2007). PLINK: A tool set for whole-genome association and population-based linkage analyses. *American Journal of Human Genetics, 81*(3), 559–575. https://doi.org/10.1086/519795

Quốc hội. (2014). *Luật Hôn nhân và gia đình* (Luật số 52/2014/QH13) [Law on Marriage and Family]. Cơ sở dữ liệu quốc gia về pháp luật. https://vbpl.vn/van-ban/chi-tiet/luat-hon-nhan-va-gia-dinh-so-52-2014-qh13--36870

Stern, C. (1943). The Hardy-Weinberg law. *Science, 97*(2510), 137–138. https://doi.org/10.1126/science.97.2510.137

Turner, S., Armstrong, L. L., Bradford, Y., Carlson, C. S., Crawford, D. C., Crenshaw, A. T., de Andrade, M., Doheny, K. F., Haines, J. L., Hayes, G., Jarvik, G., Jiang, L., Kullo, I. J., Li, R., Ling, H., Manolio, T. A., Matsumoto, M., McCarty, C. A., McDavid, A. N., … Ritchie, M. D. (2011). Quality control procedures for genome-wide association studies. *Current Protocols in Human Genetics, 68*(1), Unit 1.19. https://doi.org/10.1002/0471142905.hg0119s68

Wigginton, J. E., Cutler, D. J., & Abecasis, G. R. (2005). A note on exact tests of Hardy-Weinberg equilibrium. *American Journal of Human Genetics, 76*(5), 887–893. https://doi.org/10.1086/429864

Wright, S. (1922). Coefficients of inbreeding and relationship. *The American Naturalist, 56*(645), 330–338. https://doi.org/10.1086/279872
