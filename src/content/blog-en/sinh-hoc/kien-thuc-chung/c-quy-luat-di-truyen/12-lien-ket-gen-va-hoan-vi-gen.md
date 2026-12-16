---
title: >-
  Genetic Linkage and Recombination: Proving the Formulas, Estimating f, Mapping
  Genes
type: article
tags:
  - article
  - biology
  - genetics
  - genetic-linkage
  - recombination-frequency
section: Sinh học
folder: Sinh học / Kiến thức chung / C - Quy luật di truyền
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Sinh học/BV - 12 - Liên kết gen và hoán vị
  gen (EN).md
url: /en/blog/lien-ket-gen-va-hoan-vi-gen/
topic: biology
updated: '2026-12-05'
date: '2026-12-05'
status: draft
order: 12
lang: en
translationUrl: /blog/lien-ket-gen-va-hoan-vi-gen/
translationTitle: >-
  Liên kết gen và hoán vị gen: chứng minh công thức, ước lượng f và bản đồ di
  truyền
description: >-
  Genetic linkage and recombination: prove A-B- = 0.5 + aabb, a 9:3:3:1
  counterexample, estimate f with CI and LOD, Haldane vs. Kosambi, Python code.
isIndex: false
---
Genetic linkage is the tendency of genes that sit close together on the same chromosome to be inherited together; recombination happens when crossing over during meiosis separates them, and the recombination frequency f never exceeds 50%. The familiar shortcut formulas A-B- = 0.5 + aabb and A-bb = aaB- = 0.25 − aabb can be proved in three lines with the inclusion–exclusion principle, and they hold for any linkage phase and any value of f, even when f differs between the two parents. For the *Drosophila* testcross counts 965 : 944 : 206 : 185 (N = 2,300), the estimated recombination frequency is 0.170, with a 95% confidence interval of about 0.155–0.186 and a LOD of about 237. This guide is for advanced high school biology students, first-year undergraduates, and teachers who want to understand why the formulas work instead of memorizing them; every number comes with Python code you can run.

<div class="callout callout-note">
<p class="callout-title">Quick summary</p>

- Linkage and recombination = Mendel's law of segregation at each locus + one parameter f (0 ≤ f ≤ 0.5).
- A-B- = 0.5 + aabb and A-bb = aaB- = 0.25 − aabb hold whenever both parents are double heterozygotes, dominance is complete, and all genotypes are equally viable. You don't need to know f, and the parents don't need to share a phase.
- A 9 : 3 : 3 : 1 ratio does not prove independent assortment: AB/ab (f = 0) × Ab/aB (f = 25%) also gives exactly 9 : 3 : 3 : 1.
- Estimating f from a testcross: $\hat f = R/N$, reported with a confidence interval and a LOD score. For 965 : 944 : 206 : 185, $\hat f$ = 0.170 (0.155–0.186).
- "1% = 1 cM" is only an approximation for small f. At f = 17%, Haldane gives 20.8 cM and Kosambi gives 17.7 cM.

</div>

## 1. What linkage and recombination are

Mendel's law of independent assortment (see [Mendel's laws](/en/blog/quy-luat-mendel/)) holds only when two genes sit on different chromosome pairs. A species has thousands of genes but only a handful of chromosome pairs, so most pairs of genes you could pick actually share a chromosome. Linkage is the normal situation. Independent assortment is the special case.

**Complete linkage** means no crossing over occurs between the two loci: an AB/ab heterozygote makes only two gamete types, AB and ab, at 50% each. **Incomplete linkage** (recombination) means that some of the gamete-producing cells have a crossover between the two loci, which adds two gamete types carrying new combinations, Ab and aB. The proportion of gametes carrying new combinations is the **recombination frequency** f.

This guide uses two symbols throughout:

- **f**: the recombination frequency, equal to the combined proportion of the two recombinant gamete types.
- **g = (1 − f)/2**: the frequency of each parental (non-recombinant) gamete type; each recombinant type has frequency f/2.

The way a genotype is written tells you its **linkage phase**. In **coupling** (cis), AB/ab, the two dominant alleles share a chromosome; the parental gametes are AB and ab, each at g. In **repulsion** (trans), Ab/aB, the parental gametes are Ab and aB, and the ab gamete is now a recombinant, with frequency f/2. Most calculation errors in linkage problems come from mixing up these two phases.

Genes on the same chromosome form a **linkage group**. A species has as many linkage groups as chromosomes in its haploid set n. In species with an XY pair, X and Y carry different genes, so counting them separately gives n + 1 groups (genes on the sex chromosomes are covered in [Sex-linked inheritance](/en/blog/di-truyen-lien-ket-voi-gioi-tinh/)).

Two limits on f come up again and again in this guide. Vietnam's national grade-12 biology textbook states that f ranges from 0 to 50% and never exceeds 50%, no matter how many crossovers occur between two genes (Bộ Giáo dục và Đào tạo [Bộ GD&ĐT], n.d.). f = 0 is complete linkage; f = 50% gives four equal gamete types, exactly like independent assortment. Section 7 explains where the 50% ceiling comes from and why map distances can still exceed 50 cM.

## 2. Method 1: proving the shortcut formulas

This section turns the shortcut formulas into theorems with clearly stated conditions. The proofs use only two things: the law of segregation at each locus, and the inclusion–exclusion principle $P(X \cup Y) = P(X) + P(Y) - P(X \cap Y)$ (see [Probability](/en/blog/probability-biology/)).

### Lemma: each locus still segregates 1 : 1

Look only at locus A in a double heterozygote. Whether or not crossing over happens, every gamete gets exactly one allele, A or a, and half the gametes carry a. Crossing over changes which allele travels **with** a, not how often a appears. So if both parents are Aa, P(aa) = ½ × ½ = ¼, regardless of what A is linked to, which phase it is in, or what f is. Likewise P(bb) = ¼.

### Theorem 1: double heterozygote × double heterozygote

Let aabb be the proportion of offspring showing both recessive traits. With complete dominance:

- A-bb = P(bb) − P(aabb) = 0.25 − aabb, because any bb individual is either A-bb or aabb.
- aaB- = P(aa) − P(aabb) = 0.25 − aabb.
- A-B- = 1 − P(aa or bb) = 1 − (0.25 + 0.25 − aabb) = 0.5 + aabb.

Those three lines are the whole proof. The conditions are: each parent is heterozygous at both loci; dominance is complete at both loci; all genotypes are equally viable. What you do **not** need: equal f in the two parents, the same phase in both, or any knowledge of f. So one formula covers independent assortment (aabb = 1/16 → 9 : 3 : 3 : 1), complete linkage, and every level of recombination in between.

<div class="callout callout-example">
<p class="callout-title">Worked example</p>

P: AB/ab (f = 30%) × Ab/aB (f = 10%). In the first parent, ab is a parental gamete, with frequency (1 − 0.3)/2 = 0.35; in the second, it is a recombinant gamete, with frequency 0.1/2 = 0.05. aabb = 0.35 × 0.05 = 0.0175. So A-B- = 0.5175 and A-bb = aaB- = 0.2325.

</div>

### Theorem 2: double heterozygote × single heterozygote

For AaBb (linked, either phase) × Aabb: P(aa) = ¼ by the lemma, while P(bb) = ½ because the Aabb parent always contributes b. The same argument gives:

- A-bb = 0.5 − aabb;
- aaB- = 0.25 − aabb;
- A-B- = 1 − (0.25 + 0.5 − aabb) = 0.25 + aabb.

The Aabb parent produces Ab and ab gametes, ½ each. If x is the frequency of ab gametes from the double heterozygote, then aabb = x/2. It also follows that AAbb = aaB- = 0.25 − aabb, since both equal (0.5 − x)/2: AAbb needs an Ab gamete from the double heterozygote, aaB- needs an aB gamete, and those two types share the frequency 0.5 − x.

### The inverse problem: from aabb to f

Theorem 1 shows that knowing aabb gives you all four phenotype classes. Many problems run the other way: given an observed aabb, find f. Let $x_1$ and $x_2$ be the ab gamete frequencies of the two parents, so aabb = $x_1 x_2$. **Only when f is the same in both parents and both parents share a phase** does aabb = $x^2$, and then:

- coupling: $x = (1-f)/2$, so $f = 1 - 2\sqrt{aabb}$;
- repulsion: $x = f/2$, so $f = 2\sqrt{aabb}$.

Example: a coupling-phase F1 that is selfed gives aabb = 16%. Then $\sqrt{0.16} = 0.4$ and f = 1 − 0.8 = 20%.

### Counterexample: 9 : 3 : 3 : 1 with linked genes

Take P: AB/ab with complete linkage ($x_1$ = 0.5) × Ab/aB with f = 25% ($x_2$ = 0.125). Then aabb = 0.5 × 0.125 = 0.0625 = 1/16, and by Theorem 1 the offspring come out 0.5625 : 0.1875 : 0.1875 : 0.0625, exactly 9 : 3 : 3 : 1. The two genes share a chromosome, yet the phenotype ratio is indistinguishable from independent assortment.

So aabb = 1/16 lets you conclude independent assortment (or f = 50%) **only if you already know** that f is the same in both parents and that both share a phase. F2 phenotype ratios alone cannot separate linkage from independent assortment; you need a testcross (Section 4) or information about each parent's phase.

### Ab/aB with complete linkage: always 1 : 2 : 1

If one parent is Ab/aB with complete linkage, that parent makes no ab gametes, so aabb = 0. By Theorem 1, A-B- = 0.5 and A-bb = aaB- = 0.25, a 1 : 2 : 1 phenotype ratio **regardless** of the other parent's phase or f.

### Linkage combined with gene interaction

When two linked loci jointly control one trait through gene interaction (see [Gene interaction](/en/blog/tuong-tac-gen/)), Theorem 1 still gives each class A-B-, A-bb, aaB-, aabb directly; you just pool classes according to the interaction type. With complementary interaction, 9 : 7 (A-B- gives one phenotype, the other three classes give the other), the first phenotype's share is 0.5 + aabb. If the two genes are completely linked in coupling in both parents, aabb = ¼ and the ratio is ¾ : ¼; the 9/16 share only appears when aabb = 1/16.

### Counting genotypes

With two loci carrying x and y alleles on the same chromosome, each chromosome carries one of xy allele combinations (haplotypes). A genotype is an unordered pair of haplotypes, so the number of genotypes is $xy + C^2_{xy} = xy(xy+1)/2$. With x = y = 2: 4 + 6 = 10 genotypes, and AB/ab and Ab/aB count as two different genotypes even though both are AaBb.

A cross between two recombining double heterozygotes gives 4 × 4 = 16 gamete combinations but only 10 genotypes; a recombining double heterozygote × Ab/ab gives 4 × 2 = 8 combinations and 7 genotypes.

```python
from itertools import product
from math import comb

def genotypes(gam1, gam2):
    """Set of genotypes (unordered chromosome pairs) from two gamete sets."""
    return {tuple(sorted((x, y))) for x, y in product(gam1, gam2)}

di = ["AB", "Ab", "aB", "ab"]              # recombining double heterozygote: 4 gamete types
print(len(genotypes(di, di)))               # 16 combinations -> 10 genotypes
print(len(genotypes(di, ["Ab", "ab"])))     # 8 combinations -> 7 genotypes
print(2 * 2 + comb(2 * 2, 2))               # formula xy + C(xy, 2) = 10
```

### When the formulas fail

- **Incomplete dominance**: P(aa) is still ¼, but Aa has its own phenotype, so "A-" is no longer a single phenotype class.
- **Lethal alleles**: if AA dies as an embryo, surviving offspring of Aa × Aa are 1/3 aa, not ¼.
- **Unequal viability** among genotypes: the lemma still holds for zygotes, but counts in adults are skewed.
- **One parent is not a double heterozygote**: use Theorem 2 or recompute P(aa) and P(bb).

| Formula | Conditions | Notes |
|---|---|---|
| A-B- = 0.5 + aabb; A-bb = aaB- = 0.25 − aabb | Both parents double heterozygous, complete dominance, equal viability | Holds for any phase, any f, unequal f between parents |
| A-B- = 0.25 + aabb; A-bb = 0.5 − aabb; aaB- = 0.25 − aabb | AaBb × Aabb | AAbb = aaB- |
| aabb = $x^2$, $f = 1 - 2\sqrt{aabb}$ or $2\sqrt{aabb}$ | Equal f, same phase in both parents | Wrong when one sex does not recombine (Section 8) |
| aabb = 1/16 → independent assortment | Only if f is known to be equal and the phase is shared | Counterexample: AB/ab (f = 0) × Ab/aB (f = 25%) |
| Ab/aB complete linkage × AaBb → 1 : 2 : 1 | One parent makes no ab gametes | Independent of the other parent |

*Table 1. Shortcut formulas and when they apply.*

### Solving a two-locus linkage problem

Putting these results together, most two-locus linkage problems follow five steps:

1. Identify each parent's genotype and **phase** (AB/ab or Ab/aB), and which sex recombines.
2. Write the ab gamete frequency for each parent: $x = (1-f)/2$ in coupling, $x = f/2$ in repulsion, and x = 0.5 or 0 if that parent is completely linked.
3. Compute aabb = $x_1 x_2$ (or $x_1/2$ if the other parent is Aabb).
4. Get the other three classes from Theorem 1 or Theorem 2.
5. For the inverse problem, take a square root only when the problem states that f is equal and the phase is shared.

```mermaid
flowchart TB
  A["Know each parent's phase and which sex recombines"] --> B["ab gamete frequencies: x1, x2"]
  B --> C["aabb = x1 · x2"]
  C --> D["Theorem 1: A-B- = 0.5 + aabb; A-bb = aaB- = 0.25 − aabb"]
  C --> E["Inverse problem: square root only if f is equal and phase is shared"]
```

<div class="callout callout-warning">
<p class="callout-title">Common mistakes</p>

- Using $x = (1-f)/2$ for an Ab/aB parent. In repulsion, ab is a **recombinant** gamete, with frequency f/2.
- Seeing aabb = 1/16 and immediately concluding independent assortment, when the counterexample above gives the same ratio.
- Taking the square root of aabb for an F1 × F1 cross in *Drosophila*, where males do not recombine (Section 8).
- Applying 0.5 + aabb to crosses with lethal alleles or incomplete dominance.

</div>

## 3. Method 2: checking with Monte Carlo simulation

The algebra gives the right answer. Simulation does a different job: it shows how much real counts wobble around that answer when the number of offspring is finite. The model is simple: each parent makes gametes at frequencies g and f/2, gametes pair at random, and you count phenotypes.

```python
import numpy as np
from itertools import product

def gametes(phase, f):
    """Frequencies of the 4 gamete types AB, Ab, aB, ab from a double heterozygote."""
    lk, hv = (1 - f) / 2, f / 2          # parental gamete, recombinant gamete
    if phase == "AB/ab":                  # coupling
        return {"AB": lk, "Ab": hv, "aB": hv, "ab": lk}
    return {"AB": hv, "Ab": lk, "aB": lk, "ab": hv}   # Ab/aB: repulsion

def phenotypes(g1, g2):
    """Proportions of the 4 phenotypes (complete dominance) under random union of gametes."""
    out = {"A-B-": 0, "A-bb": 0, "aaB-": 0, "aabb": 0}
    for (x, px), (y, py) in product(g1.items(), g2.items()):
        A = "A" in (x[0] + y[0]); B = "B" in (x[1] + y[1])
        out[("A-" if A else "aa") + ("B-" if B else "bb")] += px * py
    return out

def simulate(g1, g2, n, rng):
    """Simulate n offspring: each parent contributes one gamete drawn by frequency."""
    names = list(g1)
    a = rng.choice(names, size=n, p=list(g1.values()))
    b = rng.choice(names, size=n, p=list(g2.values()))
    hasA = np.array([("A" in x[0] + y[0]) for x, y in zip(a, b)])
    hasB = np.array([("B" in x[1] + y[1]) for x, y in zip(a, b)])
    return {"A-B-": np.mean(hasA & hasB), "A-bb": np.mean(hasA & ~hasB),
            "aaB-": np.mean(~hasA & hasB), "aabb": np.mean(~hasA & ~hasB)}

g1, g2 = gametes("AB/ab", 0.30), gametes("Ab/aB", 0.10)
th = phenotypes(g1, g2)
print({k: round(v, 4) for k, v in th.items()}, "0.5 + aabb =", round(0.5 + th["aabb"], 4))
sims = [simulate(g1, g2, 200_000, np.random.default_rng(s)) for s in range(1, 11)]
print("simulated A-B-:", round(np.mean([s["A-B-"] for s in sims]), 4),
      "± sd", round(np.std([s["A-B-"] for s in sims], ddof=1), 4))
```

For (AB/ab, f = 0.3) × (Ab/aB, f = 0.1), the expected ratio is 0.5175 : 0.2325 : 0.2325 : 0.0175. The mean of 10 simulation runs (seeds 1–10, 200,000 offspring each) gives A-B- = 0.5174, with a standard deviation across runs of 0.0014. The counterexample scenario, AB/ab (f = 0) × Ab/aB (f = 0.25), averages 0.5625 : 0.1872 : 0.1877 : 0.0626, matching 9 : 3 : 3 : 1 within Monte Carlo error.

![Theorem 1 predictions versus simulation for 40 crosses with randomly chosen phases and f values (2,000 offspring per cross, seed 2026)](/vault-assets/bv-12-lien-ket-gen-va-hoan-vi-gen-2-en-3e3148a5.webp)
*Figure 1. Theorem 1 predictions versus simulation for 40 crosses with randomly chosen phases and f values (2,000 offspring per cross, seed 2026). The points cluster around the diagonal; the scatter is sampling error.*

Simulation also answers a practical question: how many offspring do you need before an observed ratio means something? Repeating the counterexample scenario 2,000 times with 50 offspring each, 95% of the observed aabb values fall between 0 and 0.14, even though the true value is 0.0625. With 1,000 offspring, that range narrows to 0.047–0.078. For a 50-offspring testcross with f around 0.25, the SE of $\hat f$ is about $\sqrt{0.25 \times 0.75/50} \approx 0.061$, so the confidence interval spans roughly ±0.12: a 50-offspring experiment cannot tell f = 20% from f = 30%.

## 4. Method 3: estimating f by maximum likelihood

In a testcross, each offspring gets one gamete from the heterozygous parent and an ab gamete from the homozygous recessive parent, so the offspring phenotype reads off the gamete type directly. The number of recombinants R follows a Binomial(N, f) distribution. The maximum likelihood (ML) estimate of f is

$$\hat f = \frac{R}{N}, \qquad SE(\hat f) = \sqrt{\frac{\hat f(1-\hat f)}{N}}.$$

Haldane (1919) was already discussing the error of linkage values in the early years of genetics. Here you only need the basics of estimating a proportion from [Parameter estimation](/en/blog/3-dac-trung-thong-ke-cua-mot-mau-va-uoc-luong-tham-so-cua-tong-the/).

### The *Drosophila* data

Vietnam's grade-12 biology textbook presents a testcross of F1 *Drosophila* females with gray bodies and long wings (double heterozygotes in coupling) against black-bodied males with vestigial wings, attributed to Morgan's experiments (Bộ GD&ĐT, n.d.).

| Offspring phenotype | Class | Count |
|---|---|---|
| Gray, long | Parental | 965 |
| Black, vestigial | Parental | 944 |
| Gray, vestigial | Recombinant | 206 |
| Black, long | Recombinant | 185 |
| Total | | 2300 |

*Table 2. Testcross results for F1 females, from Vietnam's grade-12 biology textbook (Bộ GD&ĐT, n.d.).*

```python
import numpy as np
from scipy import stats
from scipy.stats import binomtest

counts = {"gray-long": 965, "black-vestigial": 944, "gray-vestigial": 206, "black-long": 185}
N = sum(counts.values())
R = counts["gray-vestigial"] + counts["black-long"]   # number of recombinants
f = R / N
se = np.sqrt(f * (1 - f) / N)
z = stats.norm.ppf(0.975)
print(f"f = {f:.3f}, SE = {se:.4f}")
print("Wald:", round(f - z * se, 3), round(f + z * se, 3))
print("Wilson:", binomtest(R, N).proportion_ci(method="wilson"))
print("Clopper-Pearson:", binomtest(R, N).proportion_ci(method="exact"))
print("1:1:1:1:", stats.chisquare(list(counts.values())))
print("965 vs 944:", stats.chisquare([965, 944]))
print("206 vs 185:", stats.chisquare([206, 185]))
loglik10 = lambda p: R * np.log10(p) + (N - R) * np.log10(1 - p)
print("LOD =", round(loglik10(f) - loglik10(0.5), 1))
```

R = 206 + 185 = 391 and N = 2,300, so $\hat f$ = 0.170 and SE ≈ 0.0078.

**95% confidence interval.** With N this large, three methods give nearly identical results: Wald 0.155–0.185; Wilson 0.155–0.186 (Wilson, 1927); Clopper–Pearson 0.155–0.186 (Clopper & Pearson, 1934). With small N or f near 0, the Wald interval tends to be too narrow; Agresti and Coull (1998) showed that approximate intervals such as Wilson's often have better coverage than the conservative "exact" Clopper–Pearson interval.

**Testing 1 : 1 : 1 : 1.** If the two genes assorted independently, the four classes would be roughly equal. χ² ≈ 1003 with df = 3 and a tiny p-value, so independent assortment is rejected (see [Hypothesis testing](/en/blog/kiem-dinh-gia-thiet-thong-ke-trong-nghien-cuu-sinh-hoc/)).

**Symmetry check.** Under the standard model, the two parental classes should be equal, and so should the two recombinant classes. 965 versus 944 gives χ² ≈ 0.23 (p ≈ 0.63); 206 versus 185 gives χ² ≈ 1.13 (p ≈ 0.29). There is no evidence of viability differences among phenotypes, so using $\hat f = R/N$ is reasonable.

**LOD score.** The LOD score (logarithm of the odds) compares the likelihood at $\hat f$ with the likelihood under no linkage (f = 0.5): LOD = log₁₀[L($\hat f$)/L(0.5)] ≈ 237. Morton (1955) proposed a threshold of LOD ≥ 3, a likelihood ratio of 1,000 : 1, as the standard for declaring linkage in human pedigree analysis. The *Drosophila* data clear that bar by a wide margin.

![Log-likelihood as a function of f (maximum subtracted)](/vault-assets/bv-12-lien-ket-gen-va-hoan-vi-gen-3-en-1ef9e883.webp)
*Figure 2. Log-likelihood as a function of f (maximum subtracted). The shaded band is the likelihood-based 95% confidence interval (log-likelihood within 1.92 of the maximum), about 0.155–0.186.*

| Quantity | Value |
|---|---|
| $\hat f$ | 0.170 |
| SE | 0.0078 |
| 95% CI Wald / Wilson / Clopper–Pearson | 0.155–0.185 / 0.155–0.186 / 0.155–0.186 |
| χ² (1 : 1 : 1 : 1), df = 3 | ≈ 1003 |
| Symmetry of parental / recombinant classes (p) | 0.63 / 0.29 |
| LOD | ≈ 237 |

*Table 3. Estimates and tests from the data in Table 2.*

### Report counts, not just proportions

Gamete diagrams in textbooks usually show 0.415 : 0.415 : 0.085 : 0.085, which are proportions rounded from f = 17% (0.17/2 = 0.085). Those proportions are fine for solving problems, but you cannot get a confidence interval from them: 17% out of 100 offspring and 17% out of 2,300 offspring carry very different precision. When you report an experiment, give the count for each class.

### Estimates from an F2 are less precise

When all you have is an F2 from two heterozygotes, f has to be estimated indirectly through aabb. Fisher and Balmukand (1928) developed a method for estimating linkage from the offspring of selfed heterozygotes, and Allard (1956) published tables for quick calculation. Working out the Fisher information for the F2 model (using all four phenotype classes, with equal f in both parents) shows that, at f = 0.17 and N = 2,300:

- testcross: SE ≈ 0.0078;
- coupling F2 using all four classes: SE ≈ 0.0087, so you need about 25% more individuals for the same precision;
- repulsion F2: SE ≈ 0.020, needing about 6.6 times as many individuals;
- coupling F2 using only the aabb proportion (the formula $f = 1 - 2\sqrt{aabb}$): SE ≈ 0.019.

If you get to choose the design, choose a testcross. If all you have is an F2, use all four phenotype classes; keeping only aabb raises the SE from 0.0087 to 0.019, about 2.2 times.

## 5. Morgan, Sturtevant, and the first genetic map

By the early 20th century, geneticists had noticed that some trait combinations traveled together more often than expected. Morgan (1911) proposed explaining this "coupling" by the physical positions of hereditary factors on chromosomes: the closer two factors sit, the less often they get separated. A year later, Morgan (1912) reported complete linkage of genes on chromosome 2 in male *Drosophila*.

![Key milestones in linkage theory and genetic mapping cited in this guide](/vault-assets/bv-12-lien-ket-gen-va-hoan-vi-gen-1-en-aa2569b5.webp)
*Figure 3. Key milestones in linkage theory and genetic mapping cited in this guide.*

The classic experiment as presented in the textbook has two testcrosses. Crossing F1 males (gray body, long wings) with black-bodied, vestigial-winged females gives 1 gray, long : 1 black, vestigial, which is complete linkage. Crossing F1 females with black-bodied, vestigial-winged males gives the four classes in Table 2 (Bộ GD&ĐT, n.d.). The difference between the two crosses is no accident: male *Drosophila* have no crossing over (Section 8).

The next step came from Sturtevant (1913), then a student in Morgan's lab. He used the recombination frequency between each pair of genes as a "distance" and arranged six X-linked genes along a line. The key point is that distances **add up**: if A is 10 units from B and B is 20 units from C, then A is about 30 or 10 units from C, depending on whether B lies between them or outside. The map unit was later named the centiMorgan (cM) in Morgan's honor.

### Three-point crosses

A testcross of an individual heterozygous for three linked genes (for example ABC/abc × abc/abc) gives up to eight phenotype classes, grouped into four symmetric pairs:

- two parental (non-crossover) classes, the most common;
- two pairs of single-crossover classes, one pair for each interval;
- two double-crossover (DCO) classes, the rarest.

The DCO classes reveal gene order: compared with the parental classes, only the **middle gene** is swapped. If the parental classes are ABC and abc and the rarest are AbC and aBc, gene B is in the middle. From there you compute f for each interval: f(A–B) = (single crossovers in A–B + DCOs)/N, and the same for B–C. Three-point crosses matter because they detect double crossovers, which a two-point cross cannot see.

<div class="callout callout-example">
<p class="callout-title">Three-point cross example (hypothetical data)</p>

A testcross of ABC/abc with 1,000 offspring, with f(A–B) = 10%, f(B–C) = 20%, and a coefficient of coincidence c = 0.5 (Section 7). Expected: 10 DCOs (AbC + aBc), 90 single crossovers in A–B (Abc + aBC), 190 single crossovers in B–C (ABc + abC), and 710 parentals (ABC + abc). Check: f(A–B) = (90 + 10)/1,000 = 10%; f(B–C) = (190 + 10)/1,000 = 20%. The rarest classes (AbC, aBc) differ from the most common ones only at B, so B is in the middle.

</div>

| Phenotype class | Type | Offspring |
|---|---|---|
| ABC + abc | Parental | 710 |
| ABc + abC | Single crossover B–C | 190 |
| Abc + aBC | Single crossover A–B | 90 |
| AbC + aBc | Double crossover | 10 |

*Table 4. Expected results of a hypothetical three-point cross (not experimental data).*

## 6. The cytological basis: from chiasmata to Creighton–McClintock

The Morgan–Sturtevant model needed a physical mechanism. In 1909, Janssens described the chiasma, the point where two chromatids of homologous chromosomes cross over each other in prophase I of meiosis, and proposed that chiasmata are the trace of a segment exchange (Koszul et al., 2012). The chiasmatype theory explained how linked genes could still come apart, but direct evidence took more than twenty years to arrive.

Creighton and McClintock (1931) used a maize line in which one chromosome 9 carried two markers visible under the microscope: a heterochromatic knob at one end and a translocated segment at the other. Its homolog had neither marker. They showed that plants with recombinant phenotypes for the marker genes always carried a chromosome that was recombinant for the two cytological markers. In other words, genetic recombination goes hand in hand with a real physical exchange of chromosome segments.

```mermaid
flowchart TB
  A["Heterozygous plant: one chromosome 9 has knob and translocation, the other has neither"] --> B["Meiosis: crossover between the homologs"]
  B --> C["Offspring with recombinant phenotype"]
  B --> D["Offspring with parental phenotype"]
  C --> E["Chromosomes show a new knob–translocation combination"]
  D --> F["Chromosomes look like the parental ones"]
```

### From a single cell to the frequency f

In prophase I, each homologous pair consists of four chromatids. A crossover involves two non-sister chromatids, so only two of the four meiotic products carry the new combination. If, within a population of gamete-producing cells, each cell has at most one crossover between the two loci in question, then

$$f = \tfrac{1}{2} \times \text{proportion of cells with a crossover between the two loci}.$$

For example, if 40% of spermatocytes have a crossover between A and B, then f = 20%. Even if every cell has a crossover between the two loci, f only reaches 50% (Bộ GD&ĐT, n.d.). Problems about how many gamete types one cell can make (see [Mitosis, meiosis, and gamete problems](/en/blog/nguyen-phan-giam-phan-va-bai-tap-giao-tu/)) rest on the same reasoning: one double-heterozygous spermatocyte with a crossover between the two loci gives four gamete types, ¼ each. An oocyte, by contrast, yields just one egg, so it gives only one gamete type.

## 7. Limits: f ≤ 50%, "1% = 1 cM", mapping functions, and interference

### Why f never exceeds 50%

When two loci are far apart, two, three, or more crossovers can occur between them. Follow a single chromatid. If it takes part in two crossovers between the two loci, the second one swaps the alleles back, so that chromatid still carries the parental combination. In general, a chromatid with an even number of crossover points between two loci does not show up as recombinant; only an odd number does. That does not mean double crossovers never produce recombinant gametes: when the two crossovers involve three or four different chromatids, some of the four products still carry new combinations. Mather (1938) summarized the argument that, without chromatid interference (that is, with the chromatids in each crossover chosen at random), the probability of recombination approaches ½ as the number of crossovers grows but never exceeds ½.

### Map distance and recombination frequency are different quantities

Map distance d (in cM) is defined as the average number of crossovers between two loci on a single chromatid, times 100. It is additive and can exceed 50 cM; a long chromosome can be hundreds of cM long. Recombination frequency r (written f in earlier sections) is not additive and is capped at 50% (Indira Gandhi National Open University [IGNOU], n.d.).

A mapping function links the two. Haldane's function assumes crossovers occur independently of each other (no interference):

$$d = -\tfrac12 \ln(1 - 2r), \qquad r = \tfrac12\left(1 - e^{-2d}\right)$$

(Haldane, 1919/2022), in his paper on combining linkage values. Kosambi's function (1943) allows for interference, meaning one crossover lowers the chance of another nearby:

$$d = \tfrac14 \ln\frac{1 + 2r}{1 - 2r}, \qquad r = \tfrac12 \tanh(2d).$$

| r | Haldane (cM) | Kosambi (cM) |
|---|---|---|
| 0.01 | 1.0 | 1.0 |
| 0.05 | 5.3 | 5.0 |
| 0.10 | 11.2 | 10.1 |
| 0.17 | 20.8 | 17.7 |
| 0.20 | 25.5 | 21.2 |
| 0.30 | 45.8 | 34.7 |
| 0.40 | 80.5 | 54.9 |
| 0.45 | 115.1 | 73.6 |

*Table 5. Converting recombination frequency r to map distance with the two functions.*

![Recombination frequency r as a function of map distance d](/vault-assets/bv-12-lien-ket-gen-va-hoan-vi-gen-4-en-977c6ded.webp)
*Figure 4. Recombination frequency r as a function of map distance d. The dotted line r = d matches the two curves only near the origin; both functions level off at 0.5.*

Below roughly r = 10%, both functions give d ≈ r, so the "1% recombination = 1 cM" rule is a good approximation for short distances. At r = 17% (the *Drosophila* data), Haldane gives 20.8 cM and Kosambi gives 17.7 cM. From r = 30% up, the gap gets large, and directly measured recombination frequency is always **smaller** than the true distance because it misses even numbers of crossovers.

```python
import numpy as np
for r in [0.01, 0.05, 0.10, 0.17, 0.20, 0.30, 0.40, 0.45]:
    haldane = -0.5 * np.log(1 - 2 * r) * 100
    kosambi = 0.25 * np.log((1 + 2 * r) / (1 - 2 * r)) * 100
    print(f"r = {r:.2f}: Haldane {haldane:.1f} cM, Kosambi {kosambi:.1f} cM")
```

### Interference and the coefficient of coincidence

Muller (1916) described how one crossover hinders another from occurring nearby on the same chromosome pair, a phenomenon called interference. In a three-point cross, if the two intervals crossed over independently, the expected DCO frequency would equal the product of the two f values. The **coefficient of coincidence** is c = observed DCOs / expected DCOs, and **interference** is I = 1 − c (IGNOU, n.d.).

The rule "double f = product of single f values" therefore holds only when c = 1. In most organisms, crossover interference is positive (c < 1): crossovers tend to be spaced apart along the chromosome (Berchowitz & Copenhaver, 2010). The molecular mechanism and evolutionary significance of interference are still being worked out (Otto & Payseur, 2019).

<div class="callout callout-example">
<p class="callout-title">Practice problem</p>

Three genes in the order A–B–C, f(A–B) = 10%, f(B–C) = 20%. Without interference, expected DCOs = 0.1 × 0.2 = 2%. If c = 0.5, observed DCOs = 1%, or 10 out of 1,000 testcross offspring instead of 20. The directly measured recombination frequency between A and C is 0.1 + 0.2 − 2 × 0.01 = 0.28, less than the sum of 0.30 because DCOs look non-recombinant when you only score A and C.

</div>

## 8. No recombination in male flies, and sex differences in recombination

In *Drosophila melanogaster*, male meiosis skips both recombination and synapsis of homologous chromosomes; instead, a protein complex including SNM and MNM holds the homologs together during meiosis I so they segregate correctly (McKee et al., 2012). With no crossing over, all genes on the same chromosome are completely linked in males, just as Morgan (1912) observed. That is why a testcross of F1 males gives 1 : 1 while a testcross of F1 females gives four classes.

Sex differences in recombination (heterochiasmy) are not unique to fruit flies. Lenormand and Dutheil (2005) found different recombination rates between the sexes in most species surveyed and proposed haploid selection as one explanation. Sardell and Kirkpatrick (2020) reviewed many hypotheses and concluded that none yet explains every case. In humans, the high-resolution recombination map of Kong et al. (2002) showed that maternally and paternally derived chromosomes have recombination peaks in different places, and that recombination on maternal chromosomes varies from mother to mother. Which sex recombines more varies by species, so there is no general rule.

### Consequences for the inverse problem

If one sex does not recombine, its ab gamete frequency is 0.5 (coupling) or 0 (repulsion), so:

| Case | aabb | Solving for f |
|---|---|---|
| Both sexes recombine, equal f, coupling | $\left(\frac{1-f}{2}\right)^2$ | $f = 1 - 2\sqrt{aabb}$ |
| Both sexes recombine, equal f, repulsion | $\left(\frac{f}{2}\right)^2$ | $f = 2\sqrt{aabb}$ |
| One sex recombines; non-recombining parent in coupling | $0.5 \times x$ | $x = 2 \cdot aabb$ |
| One sex recombines; non-recombining parent in repulsion | 0 | cannot be inferred from aabb |

*Table 6. The aabb proportion by number of recombining sexes (x is the ab gamete frequency of the recombining parent).*

In *Drosophila*, the assumption of "equal f in both sexes" is false, so the $x^2$ formula does not apply to an F1 × F1 cross. Before using the $x^2$ approach, find out whether the species recombines in both sexes.

## 9. Applications, further reading, and takeaways

In plant and animal breeding, linkage helps keep valuable trait combinations together, but it also drags along unfavorable genes that sit near a desired one; recombination creates new combinations to select from (see [Applying genetics to breeding](/en/blog/ung-dung-di-truyen-hoc-vao-chon-giong/)). The textbook notes that genetic maps help predict how often new gene combinations will appear in a cross, which is valuable for breeding and research (Bộ GD&ĐT, n.d.).

In humans, controlled crosses are impossible, so linkage is detected through pedigrees: Morton's (1955) LOD score was developed for exactly this problem, accumulating evidence across many families. The high-resolution recombination map of Kong et al. (2002) shows how far recombination counting has been extended, to thousands of molecular markers. Further topics such as linkage disequilibrium in populations, QTL mapping, and GWAS all build on the same idea: genes that sit close together are rarely separated by recombination.

Next time you face a two-locus linkage problem, work in this order: write each parent's phase, compute each parent's ab gamete frequency, multiply them to get aabb, then derive the other three classes with Theorem 1. If you see 9 : 3 : 3 : 1, don't jump to independent assortment. When you run an experiment or read a paper, look for the count in each class, not just the proportions, and run the code in Section 4 to get $\hat f$, a confidence interval, and the LOD. And when converting f to cM, use Table 5 rather than the 1% = 1 cM rule once f goes above about 10%. The next article in this series moves on to [extranuclear inheritance](/en/blog/di-truyen-ngoai-nhan-moi-truong-va-bien-di/), where the rules based on nuclear chromosomes no longer apply.

## Frequently asked questions

**What is the maximum recombination frequency?** 50%. A chromatid with an even number of crossover points between two loci still carries the parental combination of alleles, so no matter how far apart two genes are, recombinant gametes never exceed half of the total (Bộ GD&ĐT, n.d.; Mather, 1938). Map distance in cM, on the other hand, can exceed 50.

**Does a 9 : 3 : 3 : 1 ratio guarantee independent assortment?** No. The ratio only tells you that aabb = 1/16. The cross AB/ab (complete linkage) × Ab/aB (f = 25%) also gives aabb = 1/16. To draw a conclusion, you need a testcross, or you need to know that f is equal and the phase is shared in both parents.

**Why did Morgan's experiment testcross F1 males?** Male *Drosophila* have no crossing over during meiosis (McKee et al., 2012), so a testcross of males shows complete linkage, while a testcross of females shows recombination.

**Is 1% recombination exactly 1 cM?** Only approximately, when recombination frequency is small, below about 10%. At f = 17%, Haldane's function gives 20.8 cM and Kosambi's gives 17.7 cM.

**How many offspring do you need to estimate f?** It depends on the precision you want: SE = $\sqrt{f(1-f)/N}$. With f around 0.17, 100 offspring give SE ≈ 0.038, while 2,300 give SE ≈ 0.0078. The simulation in Section 3 shows that 50 offspring cannot distinguish f = 20% from f = 30%.

## References

Agresti, A., & Coull, B. A. (1998). Approximate is better than "exact" for interval estimation of binomial proportions. *The American Statistician, 52*(2), 119–126. https://doi.org/10.1080/00031305.1998.10480550

Allard, R. W. (1956). Formulas and tables to facilitate the calculation of recombination values in heredity. *Hilgardia, 24*(10), 235–278. https://doi.org/10.3733/hilg.v24n10p235

Berchowitz, L. E., & Copenhaver, G. P. (2010). Genetic interference: Don't stand so close to me. *Current Genomics, 11*(2), 91–102. https://doi.org/10.2174/138920210790886835

Bộ Giáo dục và Đào tạo. (n.d.). *Sinh học 12* [Biology 12] (Bài 11: Liên kết gen và hoán vị gen [Lesson 11: Gene linkage and recombination]). NXB Giáo dục Việt Nam.

Clopper, C. J., & Pearson, E. S. (1934). The use of confidence or fiducial limits illustrated in the case of the binomial. *Biometrika, 26*(4), 404–413. https://doi.org/10.1093/biomet/26.4.404

Creighton, H. B., & McClintock, B. (1931). A correlation of cytological and genetical crossing-over in *Zea mays*. *Proceedings of the National Academy of Sciences, 17*(8), 492–497. https://doi.org/10.1073/pnas.17.8.492

Fisher, R. A., & Balmukand, B. (1928). The estimation of linkage from the offspring of selfed heterozygotes. *Journal of Genetics, 20*(1), 79–92. https://doi.org/10.1007/BF02983317

Haldane, J. B. S. (1919). The probable errors of calculated linkage values, and the most accurate method of determining gametic from certain zygotic series. *Journal of Genetics, 8*(4), 291–297. https://doi.org/10.1007/BF02983270

Haldane, J. B. S. (2022). The combination of linkage values, and the calculation of distances between the loci of linked factors. In *Selected genetic papers of J.B.S. Haldane* (pp. 385–395). Routledge. https://doi.org/10.4324/9781315768694-37 (Original work published 1919)

Indira Gandhi National Open University. (n.d.). *BBCCT-121 Concepts in genetics, Block 2: Gene mapping* (Unit 6: Linkage, crossing over and mapping techniques). IGNOU. https://egyankosh.ac.in/bitstream/123456789/88455/3/Block-2.pdf

Kong, A., Gudbjartsson, D. F., Sainz, J., Jonsdottir, G. M., Gudjonsson, S. A., Richardsson, B., Sigurdardottir, S., Barnard, J., Hallbeck, B., Masson, G., Shlien, A., Palsson, S. T., Frigge, M. L., Thorgeirsson, T. E., Gulcher, J. R., & Stefansson, K. (2002). A high-resolution recombination map of the human genome. *Nature Genetics, 31*(3), 241–247. https://doi.org/10.1038/ng917

Kosambi, D. D. (1943). The estimation of map distances from recombination values. *Annals of Eugenics, 12*(1), 172–175. https://doi.org/10.1111/j.1469-1809.1943.tb02321.x

Koszul, R., Meselson, M., Van Doninck, K., Vandenhaute, J., & Zickler, D. (2012). The centenary of Janssens's chiasmatype theory. *Genetics, 191*(2), 309–317. https://doi.org/10.1534/genetics.112.139733

Lenormand, T., & Dutheil, J. (2005). Recombination difference between sexes: A role for haploid selection. *PLoS Biology, 3*(3), e63. https://doi.org/10.1371/journal.pbio.0030063

Mather, K. (1938). Crossing-over. *Biological Reviews, 13*(3), 252–292. https://doi.org/10.1111/j.1469-185X.1938.tb00516.x

McKee, B. D., Yan, R., & Tsai, J.-H. (2012). Meiosis in male *Drosophila*. *Spermatogenesis, 2*(3), 167–184. https://doi.org/10.4161/spmg.21800

Morgan, T. H. (1911). Random segregation versus coupling in Mendelian inheritance. *Science, 34*(873), 384. https://doi.org/10.1126/science.34.873.384

Morgan, T. H. (1912). Complete linkage in the second chromosome of the male of *Drosophila*. *Science, 36*(934), 719–720. https://doi.org/10.1126/science.36.934.719

Morton, N. E. (1955). Sequential tests for the detection of linkage. *American Journal of Human Genetics, 7*(3), 277–318. https://pmc.ncbi.nlm.nih.gov/articles/PMC1716611/

Muller, H. J. (1916). The mechanism of crossing-over. *The American Naturalist, 50*(592), 193–221. https://doi.org/10.1086/279534

Otto, S. P., & Payseur, B. A. (2019). Crossover interference: Shedding light on the evolution of recombination. *Annual Review of Genetics, 53*, 19–44. https://doi.org/10.1146/annurev-genet-040119-093957

Sardell, J. M., & Kirkpatrick, M. (2020). Sex differences in the recombination landscape. *The American Naturalist, 195*(2), 361–379. https://doi.org/10.1086/704943

Sturtevant, A. H. (1913). The linear arrangement of six sex-linked factors in *Drosophila*, as shown by their mode of association. *Journal of Experimental Zoology, 14*(1), 43–59. https://doi.org/10.1002/jez.1400140104

Wilson, E. B. (1927). Probable inference, the law of succession, and statistical inference. *Journal of the American Statistical Association, 22*(158), 209–212. https://doi.org/10.1080/01621459.1927.10502953
