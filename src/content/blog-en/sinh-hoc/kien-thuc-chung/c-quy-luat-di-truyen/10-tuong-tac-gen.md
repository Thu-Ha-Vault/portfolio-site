---
title: 'Gene Interaction: 9:7, 9:3:4, 15:1 Ratios and the Two Meanings of Epistasis'
type: article
tags:
  - article
  - biology
  - genetics
  - epistasis
  - quantitative-genetics
section: Sinh học
folder: Sinh học / Kiến thức chung / C - Quy luật di truyền
vaultPath: Projects/Portfolio Website/Bài viết/Sinh học/BV - 10 - Tương tác gen (EN).md
url: /en/blog/tuong-tac-gen/
topic: biology
updated: '2026-12-04'
date: '2026-12-04'
status: draft
order: 10
lang: en
translationUrl: /blog/tuong-tac-gen/
translationTitle: 'Tương tác gen: tỉ lệ 9 : 7, 9 : 3 : 4, 15 : 1 và hai nghĩa của epistasis'
description: >-
  Gene interaction ratios (9:7, 9:3:4, 12:3:1, 15:1) with testcross ratios,
  enzyme pathways, χ² code, and the two meanings of epistasis.
isIndex: false
---
Gene interaction is what happens when two or more non-allelic genes jointly determine one trait. In an AaBb × AaBb cross, the same 16 gamete combinations from Mendel's experiments still appear, but they are pooled into 9:7, 9:6:1, 9:3:4, 12:3:1, 13:3, 15:1 or 1:4:6:4:1 instead of 9:3:3:1. Each way of pooling is the footprint of a functional relationship between the two gene products: two enzymes acting in sequence, one gene masking the phenotype of the other (epistasis), two genes standing in for each other, or alleles adding up their effects. For example, a squash F2 of 91 disc : 59 spherical : 10 long fruits gives χ² = 0.028 against 9:6:1 but 50.5 against 9:3:4. This article is for advanced high-school biology students, undergraduates in introductory genetics, and teachers who want a Vietnamese–English terminology map, the biochemistry behind each ratio, and quantitative tools with code that runs.

<div class="callout callout-note">
<p class="callout-title">Quick summary</p>

- An F2 ratio that sums to 16 → the F1 is heterozygous for two independently assorting genes; the way the 16 cells are pooled tells you the type of interaction.
- **Complementary** (9:7), **recessive epistasis** (9:3:4), **dominant epistasis** (12:3:1), **duplicate genes** (15:1), **additive** (1:4:6:4:1).
- Additive inheritance with many genes gives a binomial distribution close to the normal curve, the bridge to quantitative genetics.
- "Epistasis" has two meanings: masking within one individual (Bateson) and deviation from an additive model in a population (Fisher).

</div>

## 1. What gene interaction is and why the ratios still "divide by 16"

Mendel worked with traits that were each controlled by a single factor, so his two-trait crosses gave four phenotypic classes in a 9:3:3:1 ratio (see [Mendel's laws](/en/blog/quy-luat-mendel/)). Soon after his work was rediscovered in 1900, breeders ran into many F2 crosses whose ratios still summed to 16 but showed only two or three phenotypic classes (Indira Gandhi National Open University [IGNOU], n.d.).

Vietnam's national Grade 12 biology textbook, published by the Ministry of Education and Training, defines gene interaction as the mutual action of non-allelic genes during the formation of a phenotype. It stresses that genes do not act on each other directly: what interacts are their products, usually enzymes or regulatory proteins (Bộ Giáo dục và Đào tạo [Bộ GD&ĐT], n.d.-a).

The standard reasoning for an unfamiliar ratio takes three steps. First, add up the numbers: 9 + 7 = 16. Second, 16 combinations equal 4 kinds of male gametes times 4 kinds of female gametes, so each F1 parent makes 4 gamete types at equal frequency. Third, only a parent heterozygous at two independently assorting genes (AaBb) makes four such gametes, so the trait is controlled by two genes. The argument holds when the two genes sit on different chromosome pairs, every genotype is equally viable, and phenotypes are scored without error. When the genes are linked, gamete frequencies are no longer equal and the sum of 16 no longer holds; that case belongs to [linkage and crossing over](/en/blog/lien-ket-gen-va-hoan-vi-gen/).

## 2. A map of ratios, mechanisms and Vietnamese–English names

The table below lists eight outcomes of an AaBb × AaBb cross by how they pool the 16 cells. The "Testcross" column gives the phenotypic ratio of AaBb × aabb under the same mechanism. International names and examples follow IGNOU's *Concepts in Genetics* study material (IGNOU, n.d.); Vietnamese names follow the standard and advanced editions of the Grade 12 textbook (Bộ GD&ĐT, n.d.-a, n.d.-b). Each Vietnamese term is followed by a literal gloss.

| F2 | Testcross | Genotype classes pooled | Vietnamese term (gloss) | International name | Typical mechanism | Example |
|---|---|---|---|---|---|---|
| 9:3:3:1 | 1:1:1:1 | four separate classes | tương tác cho kiểu hình mới ("interaction giving new phenotypes") | interaction producing novel phenotypes | both genes act on the same structure | – |
| 9:6:1 | 1:2:1 | A–bb = aaB– | bổ sung ("complementary") | (name varies between textbooks) | each dominant gene contributes part; both together give the full effect | squash fruit shape |
| 9:7 | 1:3 | only A–B– differs | tương tác bổ sung ("complementary interaction") | complementary genes, duplicate recessive epistasis | two enzymes in sequence on one pathway | sweet pea flower color |
| 9:3:4 | 1:1:2 | aaB– = aabb | át chế lặn ("recessive suppression") | recessive epistasis, supplementary gene interaction | aa masks the phenotype of gene B | Labrador retriever coat color |
| 12:3:1 | 2:1:1 | A– masks B | át chế trội ("dominant suppression") | dominant epistasis | the dominant allele of one gene blocks expression of the other | foxglove (*Digitalis purpurea*) flower color |
| 13:3 | 3:1 | only one class differs | át chế, gen ức chế ("suppression, inhibitor gene") | dominant inhibitor gene (name varies) | dominant allele I inhibits color gene C | chicken plumage color |
| 15:1 | 3:1 | only aabb differs | gen trùng lặp ("duplicate genes") | duplicate dominant genes | two functionally redundant genes; one dominant allele is enough | shepherd's purse capsule shape |
| 1:4:6:4:1 | 1:2:1 | by number of dominant alleles | tương tác cộng gộp ("additive interaction") | additive, polygenic inheritance | each dominant allele adds the same amount | wheat kernel color |

*The 9:3:3:1 row has no example because none has been verified against a source.*

### How to read the table

Every row is a way of adding up the cells of the 4 × 4 Punnett square. Nine A–B– cells, three A–bb, three aaB– and one aabb form four basic "blocks." The 9:7 ratio merges the last three blocks into one (3 + 3 + 1 = 7). The 9:3:4 ratio merges aaB– with aabb (3 + 1 = 4). The 12:3:1 ratio merges A–B– with A–bb (9 + 3 = 12). The 15:1 ratio merges the first three blocks. Only 1:4:6:4:1 slices the Punnett square another way: by the number of dominant alleles (0, 1, 2, 3, 4), not by the four phenotypic blocks.

The testcross column follows the same logic. AaBb × aabb gives four genotypes, AaBb, Aabb, aaBb and aabb, at equal frequency, so you only need to pool these four classes by the same rule as in the F2. With 9:3:4, for instance, aaBb and aabb share a phenotype because aa masks gene B, so the testcross gives 1 AaBb : 1 Aabb : 2 (aaBb + aabb). With 12:3:1, AaBb and Aabb both carry dominant A and are pooled, giving 2:1:1.

### Where the two naming systems don't match

Vietnamese school terminology names interactions mostly by the shape of the ratio, while the international literature names them by mechanism. Three spots cause the most confusion.

First, "bổ sung" and *supplementary*. The standard Vietnamese textbook uses "tương tác bổ sung" for 9:7, which corresponds to *complementary* (Bộ GD&ĐT, n.d.-a). IGNOU uses *supplementary gene interaction* for 9:3:4, that is, recessive epistasis (IGNOU, n.d.). The two English words sound alike but refer to two different mechanisms. The advanced Vietnamese textbook groups both under the phrase "bổ sung hay át chế" ("complementary or suppressive") (Bộ GD&ĐT, n.d.-b).

Second, 15:1 is not additive. In a truly additive model, each dominant allele raises the phenotype by the same amount. With two loci, that model gives five classes, 1:4:6:4:1. A 15:1 ratio appears only when a single dominant allele at either locus is already enough for the dominant phenotype, meaning the two genes are functionally redundant (duplicate dominant genes). You can picture 15:1 as an additive model with a very low **threshold**: one dominant allele or more crosses it.

Third, 9:3:4 is recessive epistasis, not complementation. In Labrador retrievers, gene B determines black (B–) or chocolate brown (bb) coat, but ee dogs are yellow regardless of their genotype at the B locus (IGNOU, n.d.).

### Using the testcross to identify a ratio quickly

When an F2 has three classes, 9:6:1, 9:3:4 and 12:3:1 are all candidates. A testcross separates them more clearly: 1:2:1, 1:1:2 and 2:1:1. The two-class F2 ratios 9:7 and 15:1 also have different testcross ratios (1:3 and 3:1). On the other hand, 13:3 and 15:1 give the same testcross ratio of 3:1, so you need the F2 to tell them apart.

<div class="callout callout-warning">
<p class="callout-title">Common mistakes when solving problems</p>

- Seeing three classes and jumping to "epistasis": 9:6:1 also has three classes, but there the two genes both contribute.
- Forgetting to check the sum: 15:1 and 3:1 both have two classes, but a sum of 16 or 4 tells you whether one or two genes are involved.
- Reading the name before the ratio: one Vietnamese term can match two different mechanisms in English-language sources.

</div>

## 3. The biochemistry: why ratios reflect mechanisms

The table in section 2 shows *how* the cells are pooled; the biochemical pathway shows *why*. Suppose a pigment is made in two steps: enzyme A converts a colorless precursor X into Y, then enzyme B converts Y into pigment Z. Each enzyme is encoded by one gene, and the recessive alleles a and b produce nonfunctional enzymes (see [from gene to protein](/en/blog/nhan-doi-dna-phien-ma-va-dich-ma/) and [enzyme specificity](/en/blog/xac-dinh-mot-so-tinh-chat-cua-enzyme-tiep/)).

```mermaid
flowchart TB
    X["Precursor X (colorless)"] -->|"enzyme A (allele A)"| Y["Intermediate Y"]
    Y -->|"enzyme B (allele B)"| Z["Pigment Z (colored)"]
    Y -.->|"Y colorless → 9:7"| K1["aa or bb: white"]
    Y -.->|"Y has its own color → 9:3:4"| K2["aa: colorless; A–bb: color of Y"]
```

From this diagram, five variants give five different ratios:

1. **Two steps in sequence, Y colorless.** Only A–B– completes the pathway; any genotype missing an enzyme is white. The F2 is 9:7. This is the mechanism the advanced Vietnamese textbook uses to explain sweet pea flower color (Bộ GD&ĐT, n.d.-b).
2. **Two steps in sequence, Y has its own color.** aa stops at X (colorless) whatever B is; A–bb stops at Y (intermediate color); A–B– makes Z. The F2 is 9:3:4, recessive epistasis: aa masks gene B because gene B has no substrate to work on.
3. **A dominant allele that inhibits the whole pathway.** If allele I suppresses the color gene, only ii individuals can be colored, and only when they carry dominant C. The F2 is 13:3. If the dominant allele of the first gene produces a color that overrides the color made by the second gene, the F2 is 12:3:1.
4. **Two enzymes that substitute for each other at the same step.** One working copy of either gene is enough; only aabb lacks the product. The F2 is 15:1.
5. **Two parallel pathways feeding one product.** One of the two dominant genes gives an intermediate amount of product, both give the full amount, neither gives the lowest amount. The F2 is 9:6:1, as in squash fruit shape.

The anthocyanin pathway, which makes the main pigments of many flowers, is a real example of a multistep enzyme chain. Holton and Cornish (1995) reviewed its genetics and biochemistry. In the garden pea, the flower color gene Mendel studied has been identified at the molecular level: gene *A* encodes a bHLH transcription factor, and gene *A2* encodes a WD40 protein (Hellens et al., 2010). So a "gene" in an interaction can be a regulatory gene that switches a whole set of enzymes on or off, not only a gene encoding a single enzyme.

The enzyme-chain model has limits too. In Labrador retrievers, the dominant allele E encodes the melanocortin 1 receptor (MC1R). The yellow color of ee dogs does not come from a block early in the black or brown pigment pathway: ee acts downstream and prevents pigment from being deposited in the hair. Yellow dogs still carry B or b, which shows in the color of the nose and extremities (IGNOU, n.d.). Epistasis can therefore come from receptors, signaling or regulation, not necessarily from two consecutive steps of one pathway.

## 4. History: from sweet peas to the word "epistasis"

Most of the ratios in the table were found through real crosses in the decade after Mendel's work was rediscovered. The most classic evidence is the sweet pea (*Lathyrus odoratus*) cross made by William Bateson's group at Cambridge. Bateson, Saunders and Punnett (1906) published a preliminary report on inheritance in sweet peas and stocks. As textbooks retell it, the cross was between two true-breeding white varieties; it gave a colored F1 and an F2 of about 9 colored : 7 white (IGNOU, n.d.; Phillips, 2008). The standard Vietnamese textbook presents exactly this scheme as AAbb × aaBB (Bộ GD&ĐT, n.d.-a).

Why is a white × white cross more convincing than colored × white? If both white lines are broken in the same gene, the F1 is still white. The F1 is colored only if each line is broken in a different gene and each parent supplies the working copy the other lacks. This is the logic of the complementation test that molecular genetics still uses to ask whether two mutations lie in the same gene.

Bateson also coined the word "epistasis" to describe how the actual ratios of a dihybrid cross departed from predictions based on each gene acting alone. Under the original definition in *Mendel's Principles of Heredity* (Bateson, 1909), a mutation that "stands above" and blocks the effect of another was called epistatic, and the blocked one hypostatic (Phillips, 2008).

The second branch of the story concerns continuously varying traits such as height or yield. In the early 20th century, the biometric school held that such traits could not be explained by Mendelian factors. Fisher (1919; the paper is often cited as 1918) showed the opposite: if many small Mendelian factors contribute to a trait, the correlations between relatives come out just as the biometricians had measured. In that paper Fisher used the word "epistacy" for any statistical deviation from the sum of the separate effects of two loci (Phillips, 2008).

Wheat kernel color is the classic example of additive inheritance in the advanced Vietnamese textbook, with alleles A1 and A2 adding up red pigment (Bộ GD&ĐT, n.d.-b). Nearly a century later, the *R* gene for red kernel color in wheat was identified as a Myb-type transcription factor (Himi & Noda, 2005).

| Year | Event | Source |
|---|---|---|
| 1906 | Bateson, Saunders and Punnett's report on sweet peas and stocks | Bateson et al. (1906) |
| 1909 | *Mendel's Principles of Heredity*: epistatic and hypostatic | Bateson (1909); Phillips (2008) |
| 1911 | Bateson and Punnett on the inter-relations of genetic factors | Bateson & Punnett (1911) |
| 1918–1919 | Fisher: correlation between relatives, "epistacy" | Fisher (1919) |
| 2005, 2010 | Wheat *R* gene (Myb), pea *A* gene (bHLH) | Himi & Noda (2005); Hellens et al. (2010) |

## 5. Additive interaction, the binomial distribution and quantitative traits

### The ratio formula

Take k loci, each with a "dominant" allele that adds one unit to the phenotype. When both parents are heterozygous at all k loci, each offspring receives 2k alleles, each dominant with probability ½ and independent of the others. The number of dominant alleles m therefore follows a binomial distribution B(2k, ½), and the share of offspring with exactly m dominant alleles is

$$P(m) = \frac{C_{2k}^{m}}{2^{2k}}.$$

For k = 2, the coefficients are 1, 4, 6, 4, 1 out of 16. For k = 3, they are 1, 6, 15, 20, 15, 6, 1 out of 64. More generally, let n be the total number of heterozygous gene pairs counted across both parents; homozygous loci only add a constant. Take AaBb × Aabb: the mother has two heterozygous pairs, the father one (Aa), and bb always passes on b. So n = 3, and the classes with 0, 1, 2, 3 "variable" dominant alleles follow 1:3:3:1, plus the fixed number of dominant alleles (zero here).

### Mean, variance, and why the classes blur

B(2k, ½) has mean E(m) = k and variance Var(m) = k/2. The number of phenotypic classes is 2k + 1, growing linearly with k. But neighboring classes are always one unit apart, while the standard deviation is $\sqrt{k/2}$. The ratio of spacing to standard deviation is $\sqrt{2/k}$, shrinking as $1/\sqrt{k}$. This is the precise version of the remark that "the more genes, the smaller the differences between phenotypes."

By the central limit theorem, when k is large, B(2k, ½) approaches the normal distribution N(k, k/2). Add environmental noise and the originally discrete classes merge into continuous variation. The standard Vietnamese textbook reaches the same conclusion: as the number of additive genes grows, phenotypes form a continuous range of variation (Bộ GD&ĐT, n.d.-a). Figure 1 shows that process on simulated data.

![Top row: distribution of the number of dominant alleles B(2k, ½) for k = 1, 2, 3, 5, 10, overlaid with the normal curve N(k, k/2)](/vault-assets/bv-10-tuong-tac-gen-1-en-f0771ba2.webp)
*Figure 1. Top row: distribution of the number of dominant alleles B(2k, ½) for k = 1, 2, 3, 5, 10, overlaid with the normal curve N(k, k/2). Bottom row: the same distribution plus environmental noise with variance equal to the genetic variance (h² = 0.5), 20,000 simulated individuals per panel.*

### From Mendel to the infinitesimal model and heritability

Fisher (1919) used exactly this argument to reconcile Mendelian inheritance with the bell curves of biometry. Letting the number of loci M go to infinity gives the infinitesimal model. Barton, Etheridge and Véber (2017) proved that within each family, the genetic component of offspring is normally distributed around the parental mean, with a variance that does not depend on ancestral phenotypes and an error on the order of 1/M; the model can also be extended to include epistasis.

This leads to the concept of heritability. Narrow-sense heritability $h^2 = V_A/V_P$ is the share of phenotypic variance due to additive variance; broad-sense heritability $H^2 = V_G/V_P$ counts all genetic variance. Heritability is a parameter of a population in an environment, not a property of an individual, and it matters for predicting the response to selection (Visscher et al., 2008).

### Threshold models and the limits of "every allele counts the same"

Many traits have only two states yet are controlled by many genes, such as many multifactorial diseases. The threshold model treats them as a hidden continuous variable (liability) plus a threshold: cross it and the phenotype appears (Falconer & Mackay, 1996). The 15:1 ratio from section 2 is the simplest case: liability is the number of dominant alleles, and the threshold sits at 1.

The assumption that "every dominant allele plays the same role" is a modeling assumption. Human skin color, a familiar additive example in the Vietnamese textbook with three genes A, B and C (Bộ GD&ĐT, n.d.-a), actually involves more than a dozen known genes with unequal effects, epistasis and pleiotropy, and many variants still undiscovered (Quillen et al., 2019). Environmental effects on phenotype are covered in more depth in [extranuclear inheritance, environment and variation](/en/blog/di-truyen-ngoai-nhan-moi-truong-va-bien-di/); the binomial distribution is covered in [Probability](/en/blog/probability-biology/).

## 6. χ² tests and simulation: how well can the ratios be told apart?

### A χ² test on the squash data

The χ² goodness-of-fit test compares observed counts O with expected counts E under a hypothesized ratio: $\chi^2 = \sum (O-E)^2/E$, with degrees of freedom equal to the number of classes minus 1 (IGNOU, n.d.; see also [statistical hypothesis testing](/en/blog/kiem-dinh-gia-thiet-thong-ke-trong-nghien-cuu-sinh-hoc/)). The advanced Vietnamese textbook gives an F2 squash dataset of 91 disc, 59 spherical and 10 long fruits, 160 in total (Bộ GD&ĐT, n.d.-b).

| Model | Expected (disc : spherical : long) | χ² (df = 2) | p |
|---|---|---|---|
| 9:6:1 | 90 : 60 : 10 | 0.028 | 0.99 |
| 9:3:4 | 90 : 30 : 40 | 50.54 | 1.1 × 10⁻¹¹ |
| 12:3:1 | 120 : 30 : 10 | 35.04 | 2.5 × 10⁻⁸ |

```python
import numpy as np
from scipy import stats

observed = np.array([91, 59, 10])          # disc, spherical, long (squash F2)
models = {"9:6:1": [9, 6, 1], "9:3:4": [9, 3, 4], "12:3:1": [12, 3, 1]}

for name, ratio in models.items():
    expected = observed.sum() * np.array(ratio) / sum(ratio)
    chi2, p = stats.chisquare(observed, expected)   # df = 3 - 1 = 2
    print(f"{name:>7}: chi2 = {chi2:6.3f}, p = {p:.2g}")
```

The data fit 9:6:1 almost perfectly and reject the other two models very strongly. A large p does not prove that 9:6:1 is right; it only says the data do not contradict it. A χ² as small as 0.028 is not suspicious in a single test either. It becomes suspicious only when many experiments in a row all fit "too well," as in the debate over Mendel's own data.

### Simulation: how many individuals do you need?

With an F2 sample of a few dozen or a few hundred individuals, does χ² have enough power to tell the models apart? Simulation can answer that: draw many F2 samples from a "true" model, test each against another model, and count the share rejected at α = 0.05. That share is the power when the two models differ, and the type I error rate when they are the same.

```python
import numpy as np
from scipy import stats

def rejection_rate(true_model, tested_model, n, reps=10_000, seed=1):
    """Share of F2 samples of size n (drawn from true_model) that χ² rejects against tested_model."""
    rng = np.random.default_rng(seed)
    p_true = np.array(true_model) / sum(true_model)
    p_test = np.array(tested_model) / sum(tested_model)
    X = rng.multinomial(n, p_true, size=reps)       # reps x number of classes
    E = n * p_test
    chi2 = ((X - E) ** 2 / E).sum(axis=1)
    return (chi2 > stats.chi2.ppf(0.95, len(E) - 1)).mean()

print(rejection_rate([9, 7], [3, 1], n=50))          # power: true 9 : 7, tested 3 : 1
print(rejection_rate([12, 3, 1], [9, 6, 1], n=50))   # the hardest pair to tell apart
print(rejection_rate([9, 6, 1], [9, 6, 1], n=100))   # type I error, close to 0.05
```

The three lines print roughly 0.83, 0.76 and 0.046. Figure 2 summarizes the results for the three three-class models and three model pairs.

![Left: rejection rate at n = 100 (10,000 simulated samples per cell, α = 0.05)](/vault-assets/bv-10-tuong-tac-gen-2-en-5d2502f0.webp)
*Figure 2. Left: rejection rate at n = 100 (10,000 simulated samples per cell, α = 0.05); the diagonal is the type I error. Right: power by F2 sample size (4,000 samples per point).*

The simulation shows three things. First, 9:6:1 and 9:3:4 separate very easily: at n = 50, power is already about 0.98–0.99, because the middle classes of the two models differ twofold. Second, the hardest pair is 12:3:1 versus 9:6:1: at n = 50 power is only about 0.76–0.82, and it takes about 50–60 individuals to reach 80%. Third, 9:7 versus 3:1 needs about 50 individuals, while 9:7 and 15:1 separate with just a few dozen.

Two methodological notes. Only compare models with the same number of phenotypic classes directly; if the observer pools classes (say, not distinguishing spherical from long fruit), the model must be pooled the same way (9:7 against 9:(6 + 1)). And χ² is reliable only when every expected count is large enough, with ≥ 5 as the usual rule; for 15:1 and n = 10, the small class has an expected count of only 0.625, so results at very small sample sizes are illustrative only.

## 7. The two meanings of epistasis: functional and statistical

Phillips (2008) points out that Bateson's "epistasis" and Fisher's "epistacy" drifted into two different meanings. The first, functional epistasis, is when one gene masks or modifies the effect of another within an individual, as aa masks gene B in the 9:3:4 ratio. The second, statistical epistasis, is the deviation of genotypic values from the sum of the additive effects of each locus, measured in a population. Phillips also separates out compositional epistasis, which measures the effect of an allele substitution on a fixed genetic background, such as mutant lines made in the lab. Statistical epistasis measures it against the population's average genetic background, so it depends on genotype frequencies.

Cordell (2002) likewise notes that the literature has confused these definitions a great deal, and that statistical tests can probably shed less light on true biological interaction than was once thought.

This sets up a paradox. What is known about biochemical pathways and gene networks suggests functional epistasis is very common. Yet when Hill, Goddard and Visscher (2008) reviewed studies partitioning genetic variance, additive variance usually made up more than half, and often close to 100%, of the genetic variance. They explained this through the distribution of allele frequencies in populations: interaction at the gene level does not necessarily produce much interaction at the variance level. Mackay (2014) proposed that additivity may be an emergent property of interaction networks. Carlborg and Haley (2004) asked the opposite question: is epistasis too often neglected in complex trait studies?

A small calculation makes the paradox visible. Take the 9:7 model, where only A–B– has value 1 and everything else 0: this is "absolute" functional epistasis. In a random-mating population with dominant allele frequency p at both loci, the genetic variance can be split into additive $V_A$, dominance $V_D$ and epistatic $V_I$ components by regression weighted by genotype frequencies.

![Shares of V_A, V_D and V_I in the genetic variance of the 9:7 model by dominant allele frequency p, assuming Hardy–Weinberg and linkage equilibrium](/vault-assets/bv-10-tuong-tac-gen-3-en-77710182.webp)
*Figure 3. Shares of $V_A$, $V_D$ and $V_I$ in the genetic variance of the 9:7 model by dominant allele frequency p, assuming Hardy–Weinberg and linkage equilibrium.*

The result: when p is between about 0.23 and 0.63, $V_A$ accounts for at least half of $V_G$ even though the mechanism is pure epistasis. When the dominant allele is rare (p = 0.1), most of the variance is epistatic ($V_I$ ≈ 68%); when it is very common (p = 0.9), the trait behaves almost like a recessive one and $V_D$ makes up about 81%. One mechanism gives three very different variance pictures, purely because allele frequencies change. So you cannot read variance components straight off a mechanism, and you cannot work backward from a small $V_I$ to conclude that the genes don't interact.

## 8. What this means for breeding

Yield, grain weight and milk production are quantitative traits controlled by many genes and strongly affected by the environment (Bộ GD&ĐT, n.d.-a). For these traits, breeders care about the response to selection: how much the offspring mean rises when parents better than the population average are chosen. The breeder's equation $R = h^2 S$ shows that the response R is proportional to the selection differential S and to narrow-sense heritability (Falconer & Mackay, 1996).

Because $h^2$ contains only additive variance, section 7 explains why breeding models built on the additive component keep working even though functional epistasis is everywhere. In practice, when favorable alleles are scattered across different lines, crossing followed by several generations of selection can bring them together into combinations that no parental line had. Specific applications are covered in [applying genetics to plant and animal breeding](/en/blog/ung-dung-di-truyen-hoc-vao-chon-giong/).

## Conclusion

When you meet an unfamiliar F2 ratio, you can follow the order of this article: add up the total to confirm two gene pairs, check the table in section 2 to see how the 16 cells are pooled, sketch the biochemical pathway from section 3 to see why, then run a χ² test and compare the testcross before drawing a conclusion. When reading English-language sources, look terms up by ratio and mechanism, not by translation. And when you see the word epistasis in a quantitative genetics paper, first ask whether the authors mean the functional sense or the statistical one.

This whole article assumes the genes assort independently. The next one, [linkage and crossing over](/en/blog/lien-ket-gen-va-hoan-vi-gen/), looks at what happens when that assumption fails.

## Frequently asked questions

**What kind of interaction gives a 9:7 ratio?** Complementary gene interaction: only genotypes carrying both dominant A and dominant B show the dominant phenotype, and all other genotypes look alike. The usual explanation is two enzymes acting in sequence on one pathway, as in sweet pea flower color. The testcross gives 1:3.

**Is 15:1 additive inheritance?** No. 15:1 comes from duplicate genes: a single dominant allele at either locus is enough for the dominant phenotype. True additive inheritance with two loci gives five classes, 1:4:6:4:1.

**How do you tell 9:6:1 from 12:3:1?** Use a χ² test on the F2 and a testcross (1:2:1 versus 2:1:1). In the simulation in section 6, it takes about 50–60 F2 individuals for χ² to separate these two models with 80% power.

## References

Barton, N. H., Etheridge, A. M., & Véber, A. (2017). The infinitesimal model: Definition, derivation, and implications. *Theoretical Population Biology, 118*, 50–73. https://doi.org/10.1016/j.tpb.2017.06.001

Bateson, W. (1909). *Mendel's principles of heredity*. Cambridge University Press. https://doi.org/10.5962/bhl.title.44575

Bateson, W., & Punnett, R. C. (1911). On the inter-relations of genetic factors. *Proceedings of the Royal Society of London. Series B, 84*(568), 3–8. https://doi.org/10.1098/rspb.1911.0039

Bateson, W., Saunders, E. R., & Punnett, R. C. (1906). Further experiments on inheritance in sweet peas and stocks: Preliminary account. *Proceedings of the Royal Society of London. Series B, 77*(517), 236–238. https://doi.org/10.1098/rspb.1906.0013

Bộ Giáo dục và Đào tạo. (n.d.-a). *Sinh học 12* [Biology 12] (Bài 10: Tương tác gen và tác động đa hiệu của gen [Lesson 10: Gene interaction and pleiotropy]). NXB Giáo dục Việt Nam.

Bộ Giáo dục và Đào tạo. (n.d.-b). *Sinh học 12 nâng cao* [Biology 12, advanced] (Bài 13: Sự tác động của nhiều gen và tính đa hiệu của gen [Lesson 13: The action of multiple genes and pleiotropy]). NXB Giáo dục Việt Nam.

Carlborg, Ö., & Haley, C. S. (2004). Epistasis: Too often neglected in complex trait studies? *Nature Reviews Genetics, 5*(8), 618–625. https://doi.org/10.1038/nrg1407

Cordell, H. J. (2002). Epistasis: What it means, what it doesn't mean, and statistical methods to detect it in humans. *Human Molecular Genetics, 11*(20), 2463–2468. https://doi.org/10.1093/hmg/11.20.2463

Falconer, D. S., & Mackay, T. F. C. (1996). *Introduction to quantitative genetics* (4th ed.). Prentice Hall.

Fisher, R. A. (1919). The correlation between relatives on the supposition of Mendelian inheritance. *Transactions of the Royal Society of Edinburgh, 52*(2), 399–433. https://doi.org/10.1017/S0080456800012163

Hellens, R. P., Moreau, C., Lin-Wang, K., Schwinn, K. E., Thomson, S. J., Fiers, M. W. E. J., et al. (2010). Identification of Mendel's white flower character. *PLoS ONE, 5*(10), e13230. https://doi.org/10.1371/journal.pone.0013230

Hill, W. G., Goddard, M. E., & Visscher, P. M. (2008). Data and theory point to mainly additive genetic variance for complex traits. *PLoS Genetics, 4*(2), e1000008. https://doi.org/10.1371/journal.pgen.1000008

Himi, E., & Noda, K. (2005). Red grain colour gene (R) of wheat is a Myb-type transcription factor. *Euphytica, 143*(3), 239–242. https://doi.org/10.1007/s10681-005-7854-4

Holton, T. A., & Cornish, E. C. (1995). Genetics and biochemistry of anthocyanin biosynthesis. *The Plant Cell, 7*(7), 1071–1083. https://doi.org/10.1105/tpc.7.7.1071

Indira Gandhi National Open University. (n.d.). *BBCCT-121 Concepts in genetics, Block 1: Mendelism* (Unit 2: Applications of Mendel's principles and chromosomal basis of inheritance; Unit 3: Extensions of Mendelism). IGNOU. https://www.egyankosh.ac.in/bitstream/123456789/88445/3/Block-1.pdf

Mackay, T. F. C. (2014). Epistasis and quantitative traits: Using model organisms to study gene–gene interactions. *Nature Reviews Genetics, 15*(1), 22–33. https://doi.org/10.1038/nrg3627

Phillips, P. C. (2008). Epistasis—the essential role of gene interactions in the structure and evolution of genetic systems. *Nature Reviews Genetics, 9*(11), 855–867. https://doi.org/10.1038/nrg2452

Quillen, E. E., Norton, H. L., Parra, E. J., Lona-Durazo, F., Ang, K. C., Illiescu, F. M., et al. (2019). Shades of complexity: New perspectives on the evolution and genetic architecture of human skin. *American Journal of Physical Anthropology, 168*(S67), 4–26. https://doi.org/10.1002/ajpa.23737

Visscher, P. M., Hill, W. G., & Wray, N. R. (2008). Heritability in the genomics era—concepts and misconceptions. *Nature Reviews Genetics, 9*(4), 255–266. https://doi.org/10.1038/nrg2322
