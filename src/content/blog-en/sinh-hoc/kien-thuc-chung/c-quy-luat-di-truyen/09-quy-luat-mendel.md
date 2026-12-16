---
title: 'Mendel''s Laws: The Original Data, the Molecular Genes, and a χ² Test for 3 : 1'
type: article
tags:
  - article
  - biology
  - genetics
  - mendelian-inheritance
  - chi-square
section: Sinh học
folder: Sinh học / Kiến thức chung / C - Quy luật di truyền
vaultPath: Projects/Portfolio Website/Bài viết/Sinh học/BV - 09 - Quy luật Mendel (EN).md
url: /en/blog/quy-luat-mendel/
topic: biology
updated: '2026-12-04'
date: '2026-12-04'
status: draft
order: 9
lang: en
translationUrl: /blog/quy-luat-mendel/
translationTitle: 'Quy luật Mendel: số liệu gốc, gene phân tử và kiểm định χ² cho tỉ lệ 3 : 1'
description: >-
  Mendel's laws of segregation and independent assortment: the 1866 counts, the
  genes behind all seven pea traits, a χ² test for 3 : 1 with code, and Fisher.
isIndex: false
---
Mendel's law of segregation says that the two alleles of a gene separate into gametes in a 1 : 1 ratio; the 3 : 1 phenotypic ratio in the F2 shows up only when complete dominance and a few other conditions are added on top. In his 1866 paper, seven F2 crosses in the garden pea produced a total of 14,949 individuals with the dominant trait and 5,010 with the recessive trait, roughly 2.98 : 1 (Abbott & Fairbanks, 2016). A χ² test shows that every one of these experiments fits 3 : 1. But the seven χ² values add up to only 2.14, and the probability of getting a fit that good is only about 0.048. That is the same kind of argument behind the "too good to be true" suspicion Fisher raised in 1936. This article is for students and teachers who want to get from "hereditary factors" to molecular genes, and who want to read a statistical result correctly.

<div class="callout callout-note">
<p class="callout-title">Quick summary</p>

- **Law of segregation**: each gamete receives one of the two alleles, with probability 1/2. **Law of independent assortment**: allele pairs on different chromosome pairs segregate independently of each other.
- **Original data**: seven F2 experiments, N from 580 to 8,023, χ² from 0.015 to 0.607; the dihybrid cross gave 315 : 101 : 108 : 32, χ² = 0.47.
- **Molecular genes**: all seven traits Mendel studied have now been tied to specific genes; the last three were solved in 2025.
- **"Too good?"**: an unusually small total χ² is a signal to look again at the experimental design, not proof of fraud.
- **Conditions**: complete dominance and true-breeding parents are conditions for the *phenotypic ratio*, not for the *law*.

</div>

## 1. Mendel's two laws and the original experiments

### 1.1. Short definitions

**Law of segregation**: each trait is controlled by a pair of hereditary factors; inside the cell the two factors stay separate and do not blend, and when gametes form they segregate equally, so each gamete carries only one factor of the pair. In today's terms: a heterozygous individual *Aa* produces *A* and *a* gametes with equal probability, 1/2 each.

**Law of independent assortment**: the factor pairs controlling different traits segregate independently of each other during gamete formation. An *AaBb* individual therefore produces four kinds of gametes, *AB*, *Ab*, *aB* and *ab*, at equal frequencies of 1/4 each. As section 2 explains, this law holds only when the two genes sit on different chromosome pairs.

Those two sentences are the laws. The familiar numbers 3 : 1, 1 : 2 : 1 and 9 : 3 : 3 : 1 are **consequences** of the laws plus a few assumptions about dominance, viability and how individuals are counted. Keeping those two things apart is the thread running through this whole article.

### 1.2. Crossing and analyzing hybrids

Vietnam's grade 12 biology textbook sums up Mendel's method in four steps (Bộ Giáo dục và Đào tạo, n.d.):

1. Establish lines that breed true for each trait by self-pollinating them over several generations.
2. Cross true-breeding lines that differ in one or more traits, then analyze the results in the F1, F2 and F3.
3. Use probability to analyze the cross results and propose an explanatory hypothesis.
4. Run experiments to test the hypothesis.

The garden pea (*Pisum sativum*) suits this approach because it self-pollinates, which makes true-breeding lines easy to maintain, and because the traits Mendel chose come in two clearly contrasting forms that are easy to count.

### 1.3. The flower color experiment and the seven trait pairs

The classic textbook example is a cross between a true-breeding red-flowered plant and a true-breeding white-flowered plant: the F1 is all red, and the F2 has 705 red-flowered and 224 white-flowered plants. In the original paper this is the third experiment, and the trait Mendel describes is **seed coat color together with flower color**: plants with grayish-brown seed coats have violet-red flowers, and plants with white seed coats have white flowers. The ratio 705 : 224 is 3.15 : 1 (Mendel rounded it to 3.16 : 1) (Abbott & Fairbanks, 2016). "Red flowers" is therefore a simplification; this article calls them purple.

Table 1 lists all seven F2 experiments.

**Table 1.** Mendel's seven F2 experiments (counts from Abbott & Fairbanks, 2016; ratios recalculated)

| # | Trait | Dominant | Recessive | N | Dominant : recessive |
|---|---|---|---|---|---|
| 1 | Seed shape (round/wrinkled) | 5,474 | 1,850 | 7,324 | 2.96 : 1 |
| 2 | Cotyledon color (yellow/green) | 6,022 | 2,001 | 8,023 | 3.01 : 1 |
| 3 | Seed coat and flower color (grayish-brown, purple flowers/white) | 705 | 224 | 929 | 3.15 : 1 |
| 4 | Pod shape (inflated/constricted) | 882 | 299 | 1,181 | 2.95 : 1 |
| 5 | Unripe pod color (green/yellow) | 428 | 152 | 580 | 2.82 : 1 |
| 6 | Flower position (axial/terminal) | 651 | 207 | 858 | 3.14 : 1 |
| 7 | Stem length (tall/dwarf) | 787 | 277 | 1,064 | 2.84 : 1 |
| | **Total** | **14,949** | **5,010** | **19,959** | **2.98 : 1** |

In experiment 6, the English translation prints a total of 868, while 651 + 207 = 858; this article uses the sum of the two counts. The average ratio of 2.98 : 1 matches the figure Mendel gave himself.

### 1.4. The F3 test: from 3 : 1 to 1 : 2 : 1

A 3 : 1 ratio is not enough to tell competing hypotheses apart. Mendel let the F2 plants with the dominant trait self-pollinate and looked at their offspring. About one third of them produced uniform (true-breeding) offspring, and the other two thirds produced offspring that segregated 3 : 1 (heterozygotes). So the "dominant" group in the F2 actually consists of two kinds of plants in a 1 : 2 ratio, and the F2 has the structure 1 *AA* : 2 *Aa* : 1 *aa*.

The actual counts (Abbott & Fairbanks, 2016): of 565 round-seeded plants, 193 produced only round seeds and 372 produced both round and wrinkled seeds; of 519 plants with yellow cotyledons, 166 bred true and 353 segregated. For experiments 3 to 7, Mendel picked 100 plants per experiment and sowed 10 seeds from each; the true-breeding : segregating ratios were 36 : 64, 29 : 71, 40 : 60, 33 : 67 and 28 : 72. That "10 seeds" detail comes back in section 5.

Why go one generation further? A 3 : 1 ratio in the F2 can be explained by several models. A 1 : 2 ratio inside the dominant group fits only the model of two factors segregating equally. A common mistake for beginners is to read "3 dominant : 1 recessive" as "3 *AA* : 1 *aa*" and forget that most dominant F2 plants are heterozygous. The F3 test splits the dominant group in two and shows exactly that.

```mermaid
flowchart TB
    P["P: AA (round) × aa (wrinkled)"] --> F1["F1: 100% Aa (round)"]
    F1 -->|self-pollination| F2["F2: 1 AA : 2 Aa : 1 aa<br/>phenotype 3 round : 1 wrinkled"]
    F2 --> A["AA selfed → all round<br/>(≈ 1/3 of round plants)"]
    F2 --> B["Aa selfed → 3 round : 1 wrinkled<br/>(≈ 2/3 of round plants)"]
    F2 --> C["aa selfed → all wrinkled"]
```

### 1.5. The words Mendel used

Mendel presented his work to the Natural Science Society in Brünn at two meetings, on February 8 and March 8, 1865, and the paper was printed in 1866 (Abbott & Fairbanks, 2016). He did not use the words "gene," "allele" or "chromosome," because those concepts came after 1900. Mendel wrote about "elements" (Elemente), usually rendered as "hereditary factors," and labeled them with letters. Much of what textbooks call "Mendel's explanation" is the paper reread in the language of the 20th century.

## 2. From "factors" to chromosomes: the cellular basis

### 2.1. The factor hypothesis

Mendel's hypothesis has three parts: factors exist in pairs in the organism, they do not blend in the heterozygote, and they segregate equally into gametes. The second part went against the common view of the time that parental traits "blend" in the offspring. The strongest evidence that factors do not blend is that the recessive trait reappears intact in the F2 after "disappearing" in the F1.

Mendel did not know where in the cell the factors were. In 1866 meiosis had not yet been fully described.

### 2.2. Sutton, Boveri and the chromosome hypothesis

After Mendel's laws were rediscovered in 1900, Walter Sutton (1903) pointed out that chromosome behavior in meiosis parallels the behavior of Mendel's factors: chromosomes come in homologous pairs, each gamete gets one member of each pair, and different pairs line up independently of each other. Theodor Boveri (1904) reached a similar conclusion from experiments on sea urchin embryos. Crow and Crow (2002) treat Sutton's 1903 paper as a milestone of the chromosome theory of heredity.

The name "Sutton–Boveri hypothesis" is standard in textbooks, but it does not quite match the history: Martins (1999) asks directly whether Sutton and Boveri really proposed what was later called the Sutton–Boveri chromosome hypothesis. For this article, it is enough to remember that the chromosomal basis of Mendelian inheritance was built by many people between about 1902 and 1915.

### 2.3. Two laws, two different cellular bases

The cellular bases of the two laws often get mixed up.

- **The law of segregation** rests on the separation of **the two chromosomes of one homologous pair** in anaphase of meiosis I. Gene *A* sits on one homolog, and allele *a* sits at the same position (locus) on the other; when the pair separates, each gamete gets one homolog, and therefore gets *A* or *a*. No second chromosome pair is needed.
- **The law of independent assortment** rests on the **independent segregation of different homologous pairs**. In metaphase of meiosis I, the way the pair carrying *A/a* lines up does not depend on the way the pair carrying *B/b* lines up, so the four gamete combinations are equally likely.

The idea that "genes are on different chromosomes" therefore belongs to the second law. For details on meiosis, see [Mitosis, meiosis and gamete problems](/en/blog/nguyen-phan-giam-phan-va-bai-tap-giao-tu/).

The two schematic diagrams below summarize the two mechanisms. The first needs only one chromosome pair:

```mermaid
flowchart TB
    S["Gamete-forming cell Aa<br/>A on one chromosome, a on its homolog"] --> K["Anaphase of meiosis I:<br/>the two homologs separate"]
    K --> G1["Gamete carrying A (1/2)"]
    K --> G2["Gamete carrying a (1/2)"]
```

The second needs two different chromosome pairs, and the two possible arrangements in metaphase I are equally likely:

```mermaid
flowchart TB
    F["F1: AaBb<br/>A/a and B/b on two different chromosome pairs"] --> C1["Metaphase I, arrangement 1 (1/2):<br/>A on the same side as B, a with b"]
    F --> C2["Metaphase I, arrangement 2 (1/2):<br/>A on the same side as b, a with B"]
    C1 --> G1["Gametes AB and ab"]
    C2 --> G2["Gametes Ab and aB"]
    G1 --> T["Total: 1/4 AB : 1/4 Ab : 1/4 aB : 1/4 ab"]
    G2 --> T
```

## 3. What are Mendel's genes? The seven traits at the molecular level

By 2025, all seven traits Mendel studied had been tied to specific genes. The first four loci were identified between roughly 1990 and 2010; Ellis et al. (2011) reviewed that path for the 150th anniversary of Mendel's paper. Table 2 summarizes the results.

**Table 2.** Mendel's seven loci and the corresponding molecular genes

| Trait | Locus | Gene / product | What the recessive allele carries | Source |
|---|---|---|---|---|
| Seed shape | *R/r* | starch-branching enzyme I (SBEI) | 0.8 kb insertion resembling the Ac/Ds transposon | Bhattacharyya et al. (1990) |
| Flower and seed coat color | *A/a* | bHLH transcription factor regulating anthocyanin | G → A mutation at a splice donor site | Hellens et al. (2010) |
| Stem length | *Le/le* | gibberellin 3β-hydroxylase | alanine → threonine substitution, sharply reduced activity | Lester et al. (1997) |
| Cotyledon color | *I/i* | stay-green gene (chlorophyll breakdown) | allele that slows chlorophyll breakdown | Armstead et al. (2007) |
| Unripe pod color | *Gp/gp* | region upstream of Chlorophyll synthase (ChlG) | deletion of about 100 kb | Feng et al. (2025) |
| Pod shape | *V/v*, *P/p* | MYB gene; gene encoding a CLE peptide | Ogre element inserted upstream of MYB; premature stop codon in CLE | Feng et al. (2025) |
| Flower position | *Fa/fa* | CIK-like co-receptor kinase | 5 bp deletion, plus a modifier locus | Feng et al. (2025) |

### 3.1. Wrinkled seeds: a transposon in a starch gene

Bhattacharyya et al. (1990) cloned the *r* (rugosus) locus. Wrinkled *rr* seeds lack one isoform of starch-branching enzyme (SBEI), the enzyme that makes the branches in amylopectin. In *rr* lines the SBEI gene is interrupted by a 0.8 kb insertion that closely resembles the Ac/Ds transposon family known from maize, and *rr* embryos produce an abnormal transcript. A polymorphism in the SBEI gene cosegregated 100% with the *r* locus in near-isogenic lines, which is the evidence that SBEI is the *R* gene. The authors stress that the loss of SBEI has complex consequences for starch, lipid and protein synthesis in the seed.

Textbooks usually tell a causal chain: less amylopectin, more free sugar, the seed takes up a lot of water while developing and then shrinks as it dries. The abstract of the original paper only speaks of "complex metabolic consequences," so this chain is a simplified teaching model, not the whole mechanism.

```mermaid
flowchart TB
    R["Allele R: intact SBEI gene"] --> E["SBEI enzyme present"]
    E --> T["Normally branched starch → round seed"]
    r["Allele r: 0.8 kb insertion in SBEI"] --> N["No SBEI"]
    N --> W["Altered starch, lipid, protein → wrinkled seed"]
```

### 3.2. Flower color, stem length and cotyledon color

Hellens et al. (2010) identified gene *A* as encoding a bHLH transcription factor needed to switch on the anthocyanin biosynthesis genes. The white-flower allele Mendel most likely used carries a G → A mutation at a splice donor site, so the mRNA is spliced incorrectly and has a premature stop codon. Because *A* controls pigment in both flowers and seed coats, it makes sense that Mendel treated flower color and seed coat color as one trait.

Lester et al. (1997) showed that the *Le* gene encodes gibberellin 3β-hydroxylase, the enzyme that converts GA20 into GA1, the form of gibberellin that makes stems elongate. The *le* allele carries an alanine → threonine substitution near the active site, which leaves the enzyme much weaker. *lele* plants have little GA1, so their internodes are short.

Armstead et al. (2007) found the *I* locus by comparing pea, *Arabidopsis* and the grass *Festuca pratensis*. It is a stay-green gene involved in breaking down chlorophyll as leaves and cotyledons senesce. In the mutant, chlorophyll is not fully broken down, so the cotyledons stay green (the *ii* phenotype), and on the pea genetic map this gene cosegregates with the *I/i* trait pair.

### 3.3. The last three traits (2025)

The remaining three traits had to wait more than a century and a half. Feng et al. (2025) sequenced and analyzed a large collection of pea lines. Yellow unripe pods (*gp*) turned out to come from a deletion of about 100 kb upstream of the Chlorophyll synthase gene (*ChlG*). Constricted pods involve two loci: a MYB gene with an Ogre element inserted upstream (explaining *v*), and a gene encoding a CLE peptide that carries an in-frame premature stop codon (explaining *p*). Terminal flowers (*fa*) are linked to a 5 bp deletion in a CIK-like co-receptor kinase gene, plus a modifier locus. Jayakodi et al. (2025) described this work as a genomic retelling of pea genetics.

### 3.4. "Dominant" is a relationship, not a property of the allele

Looking at Table 2, most of Mendel's recessive alleles are **loss-of-function alleles**: an enzyme is not made (*r*), a transcription factor is truncated (*a*), an enzyme is weakened (*le*). In a heterozygote, one working copy is usually enough to produce the normal phenotype; that is the common explanation for why the functional allele looks dominant. In other words, "dominant" and "recessive" describe the relationship between genotype and phenotype at a given level of observation, not a fixed property written into the DNA. Section 6 uses this idea to explain incomplete dominance.

## 4. Tutorial: χ² tests for 3 : 1 and 9 : 3 : 3 : 1 on the original data

### 4.1. Formula and hypotheses

The χ² goodness-of-fit test proposed by Pearson (1900) compares the observed counts $O$ with the expected counts $E$ under a theoretical ratio:

$$\chi^2 = \sum_{i=1}^{k} \frac{(O_i - E_i)^2}{E_i}$$

where $k$ is the number of phenotypic classes. When the theoretical ratio is fixed in advance (not estimated from the data), the degrees of freedom are $df = k - 1$.

The null hypothesis $H_0$ is "the true ratio in the offspring population is 3 : 1." If the $p$-value is below the significance level $\alpha$ (usually 0.05), we reject $H_0$. If not, we **fail to reject** $H_0$, and that does not mean the 3 : 1 ratio has been proven: the data simply do not contradict it. IGNOU's genetics course material (IGNOU is India's national open university) also stresses that χ² does not prove a hypothesis (Indira Gandhi National Open University [IGNOU], n.d.). For background on hypothesis testing, see [Statistical hypothesis testing](/en/blog/kiem-dinh-gia-thiet-thong-ke-trong-nghien-cuu-sinh-hoc/).

### 4.2. One experiment by hand

Seed shape experiment: $N = 7324$, expected round $E_1 = 0.75 \times 7324 = 5493$, wrinkled $E_2 = 1831$.

$$\chi^2 = \frac{(5474-5493)^2}{5493} + \frac{(1850-1831)^2}{1831} = \frac{361}{5493} + \frac{361}{1831} \approx 0.066 + 0.197 = 0.263$$

With 1 degree of freedom, the critical value at $\alpha = 0.05$ is 3.84; $0.263$ is far below it, $p \approx 0.61$. We do not reject 3 : 1.

To practice with small numbers, IGNOU uses an example of 295 : 105 against 3 : 1, giving χ² = 0.33, and a 9 : 3 : 3 : 1 example with N = 1,590 giving χ² = 2.136 (IGNOU, n.d.).

### 4.3. All seven experiments

**Table 3.** χ² tests against 3 : 1 for the seven F2 experiments (recalculated from the counts in Table 1)

| # | Trait | N | $E$ dominant | $E$ recessive | χ² | $p$ |
|---|---|---|---|---|---|---|
| 1 | Seed shape | 7,324 | 5,493.0 | 1,831.0 | 0.263 | 0.61 |
| 2 | Cotyledon color | 8,023 | 6,017.25 | 2,005.75 | 0.015 | 0.90 |
| 3 | Seed coat/flower color | 929 | 696.75 | 232.25 | 0.391 | 0.53 |
| 4 | Pod shape | 1,181 | 885.75 | 295.25 | 0.064 | 0.80 |
| 5 | Unripe pod color | 580 | 435.0 | 145.0 | 0.451 | 0.50 |
| 6 | Flower position | 858 | 643.5 | 214.5 | 0.350 | 0.55 |
| 7 | Stem length | 1,064 | 798.0 | 266.0 | 0.607 | 0.44 |
| | **Total χ²** (df = 7) | | | | **2.139** | $P(\chi^2_7 \le 2.139) \approx 0.048$ |

None of the experiments rejects 3 : 1. The total row at the bottom is what deserves a second look, and section 5 comes back to it.

The code below reproduces Table 3 and the dihybrid cross in Python (`scipy`):

```python
from scipy import stats

# Mendel's F2 counts (dominant, recessive), from Abbott & Fairbanks (2016)
f2 = {
    "Seed shape": (5474, 1850), "Cotyledon color": (6022, 2001),
    "Seed coat/flower": (705, 224), "Pod shape": (882, 299),
    "Unripe pod color": (428, 152), "Flower position": (651, 207),
    "Stem length": (787, 277),
}
total = 0
for name, (dom, rec) in f2.items():
    n = dom + rec
    res = stats.chisquare([dom, rec], f_exp=[0.75 * n, 0.25 * n])
    total += res.statistic
    print(f"{name:16s} N={n:5d}  chi2={res.statistic:.3f}  p={res.pvalue:.3f}")

# Sum of 7 independent chi2 values ~ chi2 with 7 degrees of freedom
print(f"Total chi2 = {total:.3f}; P(chi2_7 <= total) = {stats.chi2.cdf(total, 7):.3f}")

# Dihybrid cross: round-yellow, wrinkled-yellow, round-green, wrinkled-green
res2 = stats.chisquare([315, 101, 108, 32], f_exp=[556 * k / 16 for k in (9, 3, 3, 1)])
print(f"9:3:3:1  chi2={res2.statistic:.2f}  p={res2.pvalue:.2f}")
```

In R, one line per experiment is enough:

```r
# Seed shape experiment: 5474 round, 1850 wrinkled; H0 is 3 : 1
chisq.test(c(5474, 1850), p = c(3, 1) / 4)
# Progeny test, experiment 1: 193 uniform, 372 segregating; H0 is 1 : 2
chisq.test(c(193, 372), p = c(1, 2) / 3)
```

R returns X-squared = 0.26288, df = 1, p-value = 0.6081 for the first line and X-squared = 0.17345, p-value = 0.6771 for the second.

<div class="callout callout-warning">
<p class="callout-title">Three common mistakes when running χ² on genetics problems</p>

1. **Plugging percentages or ratios into the formula instead of counts.** χ² depends on sample size: 75% : 25% in 40 plants and in 4,000 plants lead to very different conclusions. Always compute $E$ in numbers of individuals.
2. **Getting the degrees of freedom wrong.** The degrees of freedom are the number of phenotypic classes minus 1 when the theoretical ratio is given: 1 for 3 : 1, 2 for 1 : 2 : 1, 3 for 9 : 3 : 3 : 1. If you also have to estimate a parameter from the data (an allele frequency, for example), subtract one more for each parameter.
3. **Writing "χ² proves the 3 : 1 ratio."** The correct wording is "the data do not contradict a 3 : 1 ratio at the 0.05 significance level."

</div>

### 4.4. The dihybrid cross and a test of independence

Crossing a plant with round, yellow seeds with one with wrinkled, green seeds, Mendel obtained in the F2 315 round yellow, 101 wrinkled yellow, 108 round green and 32 wrinkled green seeds, 556 in total (Abbott & Fairbanks, 2016). The expected counts under 9 : 3 : 3 : 1 are 312.75 : 104.25 : 104.25 : 34.75. χ² = 0.47 with 3 degrees of freedom, $p \approx 0.93$.

Watch the order of the two middle classes: in the original paper, 101 is wrinkled yellow and 108 is round green. These two numbers are easy to swap when copying; χ² does not change because the two classes have the same expected count, but the independence test below needs each number in the right cell.

Independent assortment can be tested more directly with a 2 × 2 table (shape × color): 423 round seeds (315 yellow, 108 green) and 133 wrinkled seeds (101 yellow, 32 green). If the two traits are independent, the proportion of yellow among round seeds should equal the proportion of yellow among wrinkled seeds: 315/423 = 0.745 versus 101/133 = 0.759. A χ² test of independence gives χ² = 0.116, $p \approx 0.73$. Each trait on its own: shape 423 : 133 (χ² = 0.345 against 3 : 1), color 416 : 140 (χ² = 0.010). This is the product rule of probability: the proportion of a double phenotype equals the product of the proportions for each trait, $\tfrac{3}{4}\times\tfrac{3}{4} = \tfrac{9}{16}$ (→ [Probability](/en/blog/probability-biology/)).

### 4.5. The F3 test and the conditions for χ²

For the progeny test in experiment 1, $H_0$ is that the true-breeding : segregating ratio is 1 : 2. The counts 193 : 372 give χ² = 0.173 ($p \approx 0.68$); experiment 2 (166 : 353) gives χ² = 0.425 ($p \approx 0.52$).

χ² is an approximate test, based on a normal approximation of the counts. Two conditions need checking:

1. **Expected counts large enough.** A common rule of thumb is that every $E_i$ should be about 5 or more; recommendations of this kind are usually traced back to Cochran (1954). In Mendel's data the smallest $E$ is 34.75, which is very safe.
2. **Independent observations.** Each seed should be an independent "draw." For seeds from the same pod or the same plant, this assumption may not hold perfectly, and that is a limitation when applying χ² to seed counts.

![Top: the χ² distribution with 1 degree of freedom and the seven observed values (vertical position only spreads out the labels)](/vault-assets/bv-09-quy-luat-mendel-1-en-47230ed1.webp)
*Figure 1. Top: the χ² distribution with 1 degree of freedom and the seven observed values (vertical position only spreads out the labels); the dashed line is the 3.84 critical value. Bottom: the χ² distribution with 7 degrees of freedom; the shaded area is the probability of a total less than or equal to 2.14. Calculated from the data in Abbott & Fairbanks (2016).*

## 5. "Too good to be true?": Fisher 1936 and the rebuttals

### 5.1. First argument: the total χ² is too small

If the experiments are independent and $H_0$ is true, each 1-degree-of-freedom χ² value has an expected value of 1. Seven values added together should land somewhere around 7. The actual total is 2.139. The probability that seven random experiments give a total this small or smaller is $P(\chi^2_7 \le 2.139) \approx 0.048$.

Put another way, if you repeated all seven experiments many times, only about 1 time in 20 would the data fit 3 : 1 as well as the counts Mendel reported. The sum in Table 3 is this article's own calculation, on the seven F2 experiments only. Fisher (1936) examined Mendel's series of experiments and also concluded that the data fit expectations too closely (Hartl & Fairbanks, 2007).

### 5.2. Second argument: the 10-seed test

This argument is subtler. In experiments 3–7 of the F3 test, each dominant F2 plant was judged from 10 seeds (or 10 seedlings). A heterozygous *Aa* plant can, by chance, give 10 offspring that all show the dominant trait, and it is then misclassified as true-breeding. The probability of that is

$$0.75^{10} \approx 0.056.$$

So the proportion of plants *identified* as segregating is not 2/3 but

$$\tfrac{2}{3}\left(1 - 0.75^{10}\right) \approx 0.6291,$$

and the expected segregating : true-breeding ratio is 0.6291 : 0.3709, about 1.7 : 1 instead of 2 : 1. Hartl and Fairbanks (2007) confirm that this is Fisher's expectation for the 10-seed test: 0.6291 : 0.3709 (segregating : true-breeding), or 1.7 : 1.

The actual counts for experiments 3–7 combined are 166 true-breeding : 334 segregating out of 500 plants. Against 1 : 2, χ² = 0.004 ($p \approx 0.95$), an almost perfect fit. Against the corrected expectation (0.3709 : 0.6291), χ² = 3.24 ($p \approx 0.07$). Here the data fit the "ideal" ratio better than the ratio the experimental design itself would produce.

The 3.24 figure is computed on the 500 plants of experiments 3–7 (Figure 2). Fisher and Hartl & Fairbanks use 600 plants, counting one repeat of an experiment, which gives 399 segregating : 201 true-breeding and χ² = 3.31. The "fits too well" conclusion here also rests on one assumption: that each plant really was tested with only 10 offspring. Section 5.3 takes up exactly that point.

![Segregating plants out of 100 in experiments 3–7 of the progeny test (Abbott & Fairbanks, 2016), compared with the 2 : 1 expectation (66.7) and the expectation…](/vault-assets/bv-09-quy-luat-mendel-3-en-c4ee09c0.webp)
*Figure 2. Segregating plants out of 100 in experiments 3–7 of the progeny test (Abbott & Fairbanks, 2016), compared with the 2 : 1 expectation (66.7) and the expectation corrected for the 10-seed test (62.9).*

### 5.3. The rebuttals

The debate over the goodness of fit started very early. In 1902, Weldon published an analysis of Mendel's laws in peas in *Biometrika* (Weldon, 1902). After Fisher, Edwards (1986) asked the question again: are Mendel's results really too close?

Hartl and Fairbanks (2007) first lay out the tests that support Fisher's suspicion. For the progeny test in the trihybrid data, Mendel reported 321 segregating : 152 true-breeding plants, while the expectation corrected for 10 seeds is 297.6 : 175.4; χ² = 4.97 ($p = 0.026$). For the 600 plants of the single-trait experiments, 399 : 201 against an expected 377.5 : 222.5 gives χ² = 3.31 ($p = 0.069$). Both times, the data deviate from the corrected expectation in the direction of the 2 : 1 ratio.

Then they make their main counterargument. In their view, in experiment 3 (seed coat and flower color) and experiment 7 (stem length) the trait can be recognized in seedlings, so Mendel most likely scored more than 10 seedlings per plant. If so, the 0.6291 expectation does not apply to those two experiments. Leaving them out, the four remaining trials give 263 segregating : 137 true-breeding against a corrected expectation of 251.6 : 148.4, and $P = 0.24$, nothing unusual. Their overall conclusion is that Fisher was careless in suggesting deliberate falsification, and that there is no factual basis for the charge that the data were falsified.

Franklin et al. (2008) collected the main papers of the debate in a book titled *Ending the Mendel–Fisher controversy*. Pires and Branco (2010) proposed a statistical model to explain the controversy. Radick (2015) suggested looking beyond the "Mendel–Fisher" frame to understand the historical context of the work.

This article does not judge whether Mendel selected his data. What can be calculated has been shown above; the rest belongs to the history of science.

### 5.4. Lessons for method

An unusually small χ² is a signal too, just like a large one. It can point to a counting design that was not accounted for (the 10-seed test), to how borderline individuals were classified, or to reporting only the "nice" experiments. One experiment fitting well is nothing special; when many experiments all fit well, it is worth adding up their χ² values to see.

The expected model also has to reflect how the data were collected. 1 : 2 is a genotypic ratio, while the ratio you *observe* depends on how individuals are classified. As section 5.3 shows, learning how many offspring each plant was scored on is enough to change the conclusion.

## 6. Revisiting the conditions: conditions for the law, or for the ratio?

The conditions for Mendel's laws are usually listed together: true-breeding parents, complete dominance, large numbers of individuals, equal viability of gametes and zygotes. In fact they fall into two different kinds. Table 4 separates them.

**Table 4.** Each condition, whether it affects the law or the ratio, and an example of what happens when it is violated

| Condition | Affects | When violated | Outcome when violated (example) |
|---|---|---|---|
| True-breeding parents | uniform F1, predictable F2 ratio | heterozygous parent | Aa × aa gives 1 : 1 (segregation still holds) |
| Complete dominance | phenotypic ratio | incomplete dominance | 1 : 2 : 1 |
| Equal viability | phenotypic ratio | allele lethal when homozygous | 2 : 1 |
| 100% penetrance | phenotypic ratio | some individuals do not express the trait | departs from 3 : 1 |
| Large sample size | ability to detect the ratio | small N | hard to tell 3 : 1 from 2 : 1 |
| Genes on different chromosome pairs | law of independent assortment | linked genes | departs from 9 : 3 : 3 : 1 |

### 6.1. True-breeding parents

True-breeding parents are needed for a uniform F1 and a simple F2 ratio. They are not needed for alleles to segregate 1 : 1. The cross *Aa* × *aa* gives offspring in a ratio of 1 *Aa* : 1 *aa*, which is itself evidence of segregation in the heterozygote.

### 6.2. Complete and incomplete dominance

Complete dominance only determines the 3 : 1 phenotypic ratio. With incomplete dominance, the heterozygote has an intermediate phenotype; the classic example is red × white flowers giving pink F1 flowers and an F2 of 1 red : 2 pink : 1 white (IGNOU, n.d.). This case is not an exception to the law of segregation but the **most direct evidence** for it: the 1 : 2 : 1 genotypic ratio is visible right in the phenotypes, with no F3 test needed.

### 6.3. Lethal alleles

Yellow mice carrying the *A^y* allele are the classic example. Homozygous *A^y/A^y* animals die as embryos (Michaud et al., 1993), so crossing two heterozygous yellow mice gives 2 yellow : 1 non-yellow instead of 3 : 1 (IGNOU, n.d.). Segregation still works perfectly; one genotypic class simply does not survive to be counted.

### 6.4. Penetrance and expressivity

Penetrance is the percentage of individuals with a given genotype that show the corresponding phenotype; expressivity is the degree to which the phenotype is expressed in those individuals (IGNOU, n.d.; Zlotogora, 2003). If penetrance is below 100%, some *AA* or *Aa* individuals look like *aa*, and the phenotypic ratio departs from 3 : 1 even though the alleles still segregate correctly.

### 6.5. Large samples: putting a number on it with power

"A large number of individuals" can be quantified with **power**, the probability that the test rejects $H_0$ when $H_0$ is false. For a 1-degree-of-freedom χ² test with $\alpha = 0.05$, $H_0$ of 3 : 1 and a true ratio of 2 : 1, power is about 0.14 at N = 20, 0.49 at N = 100, 0.78 at N = 200 and 0.99 at N = 500 (calculated with the noncentral χ² distribution and checked by a 20,000-run simulation for N = 100: 0.486). To tell 7 : 3 apart from 3 : 1, you need N of about 1,000 to reach power ≈ 0.96.

Mendel's F2 experiments had N from 580 to 8,023, enough to rule out ratios that are far off, such as 2 : 1.

![Power of the χ² test (1 df, α = 0.05, H0 of 3 : 1) by sample size when the true ratio is 2 : 1, 7 : 3 or 2.7 : 1](/vault-assets/bv-09-quy-luat-mendel-2-en-fb814a22.webp)
*Figure 3. Power of the χ² test (1 df, α = 0.05, H0 of 3 : 1) by sample size when the true ratio is 2 : 1, 7 : 3 or 2.7 : 1. The gray band is the sample size range of the seven F2 experiments. Calculated with the noncentral χ² distribution.*

### 6.6. The test cross

A test cross crosses an individual with the dominant trait, whose genotype you want to determine, with a homozygous recessive individual. The offspring are called Fa. If the Fa is uniform (all dominant), the tested individual is homozygous *AA*; if the Fa segregates 1 dominant : 1 recessive, it is heterozygous *Aa*.

"Uniform" or "segregating" describes the **Fa**, not the P or F1. The test cross shares the weakness of the 10-seed test: with only a few Fa offspring, an *Aa* plant can still produce all dominant offspring. The probability that all $k$ offspring of an *Aa* × *aa* cross show the dominant phenotype is $0.5^k$: about 0.031 with 5 offspring and about 0.001 with 10. To conclude "homozygous" with an error below 1%, you need at least 7 Fa offspring ($0.5^7 \approx 0.008$).

### 6.7. The extra condition for independent assortment

Independent assortment needs one more condition: the genes sit on different homologous chromosome pairs (or very far apart on the same chromosome). Linked genes give ratios that depart from 9 : 3 : 3 : 1; that topic belongs to [Gene linkage and crossing over](/en/blog/lien-ket-gen-va-hoan-vi-gen/).

## 7. Checking the combinatorial formulas by enumeration

Every combinatorial formula in genetics problems can be checked by listing all the cases. The results below were run in Python.

### 7.1. One locus, n alleles

With n alleles on an autosome, the number of genotypes is $n(n+1)/2$, of which $n$ are homozygous and $C_n^2$ heterozygous. Enumeration for n = 1 to 6 confirms this.

### 7.2. Selfing an individual heterozygous for n genes

An individual heterozygous for n genes, with independent assortment and complete dominance, selfed: $2^n$ gamete types, $4^n$ combinations, $3^n$ genotypes, $2^n$ phenotypes. The class dominant for all n traits makes up $(3/4)^n$: 9/16, 27/64, 81/256. This holds for n = 1 to 4.

### 7.3. n genes, m of them homozygous

The number of genotypes with exactly m homozygous gene pairs is $C_n^m \cdot 2^m$. This holds for n = 1 to 5.

### 7.4. Random mating among dominant F2 plants

If the purple-flowered F2 plants (1 *AA* : 2 *Aa*) mate at random, the gametes are 2 *A* : 1 *a* and the offspring are 4 *AA* : 4 *Aa* : 1 *aa*, that is 8 purple : 1 white. This is the first step into population genetics (Hardy, 1908) (→ [Population genetics](/en/blog/di-truyen-hoc-quan-the/)).

### 7.5. Polyploids

The tetraploid *AAaa* produces diploid gametes in the ratio 1 *AA* : 4 *Aa* : 1 *aa*; the hexaploid *AAAAaa* produces triploid gametes 4 *AAA* : 12 *AAa* : 4 *Aaa* (= 1 : 3 : 1). Assumptions: each gamete receives a random half of the chromosomes, with no double reduction (→ [Chromosomal mutations](/en/blog/dot-bien-nhiem-sac-the/)).

Working it out by hand for the tetraploid: label the four chromosomes *A₁*, *A₂*, *a₁*, *a₂*; choosing 2 out of 4 gives $C_4^2 = 6$ ways. Only one way gives *AA* (*A₁A₂*), one gives *aa* (*a₁a₂*), and the other four give *Aa*. For the hexaploid, choosing 3 out of 6 gives $C_6^3 = 20$ ways: *AAA* has $C_4^3 = 4$ ways, *Aaa* has $C_4^1 \cdot C_2^2 = 4$ ways, *AAa* has $C_4^2 \cdot C_2^1 = 12$ ways.

### 7.6. The assumptions behind the formulas

The formulas above share the assumptions from section 6, plus the assumption of no new mutations. Drop one assumption and the formula changes: with incomplete dominance, n heterozygous gene pairs selfed give $3^n$ phenotypes, not $2^n$. So when you face a genetics problem, check the assumptions first and only then pick a formula.

```python
import itertools, math
from collections import Counter

# n alleles, 1 locus: number of genotypes = n(n+1)/2
for n in range(1, 7):
    alleles = range(n)
    genotypes = {tuple(sorted(p)) for p in itertools.product(alleles, repeat=2)}
    assert len(genotypes) == n * (n + 1) // 2

# n heterozygous pairs selfed: 2^n gametes, 4^n combinations, 3^n genotypes, 2^n phenotypes
for n in range(1, 5):
    gametes = list(itertools.product(*[("A", "a")] * n))
    zygotes = list(itertools.product(gametes, gametes))
    gt = {tuple("".join(sorted(x + y)) for x, y in zip(g1, g2)) for g1, g2 in zygotes}
    pt = Counter(tuple("A" in x + y for x, y in zip(g1, g2)) for g1, g2 in zygotes)
    assert (len(gametes), len(zygotes), len(gt), len(pt)) == (2**n, 4**n, 3**n, 2**n)
    assert math.isclose(pt[(True,) * n] / len(zygotes), 0.75**n)

# Tetraploid AAaa and hexaploid AAAAaa: a random half of the chromosomes
for chroms, k in [("AAaa", 2), ("AAAAaa", 3)]:
    print(chroms, Counter("".join(sorted(c)) for c in itertools.combinations(chroms, k)))
```

## 8. Conclusion and series map

More than 160 years on, the core of Mendel's work still stands, now with cellular, molecular and statistical support behind it. Two alleles segregate 1 : 1 into gametes. Genes on different chromosome pairs assort independently. And his method still works: count thousands of individuals, state a hypothesis in terms of probability, then test it with the next generation. All seven of his "factors" now have DNA addresses, from the 0.8 kb insertion in the SBEI gene to the 100 kb deletion upstream of *ChlG* (Bhattacharyya et al., 1990; Feng et al., 2025).

If you keep only one idea, keep this one: 3 : 1 is a consequence, not a law. The ratios 1 : 2 : 1, 2 : 1 and 1 : 1 all come from the same segregation, differing only in dominance, viability and how individuals are counted.

"One gene controls one trait" is therefore a starting point, not a general law. The next articles in the series relax one assumption at a time: several genes controlling one trait ([Gene interaction](/en/blog/tuong-tac-gen/)), genes on the sex chromosomes ([Sex-linked inheritance](/en/blog/di-truyen-lien-ket-voi-gioi-tinh/)), genes close together on the same chromosome ([Gene linkage and crossing over](/en/blog/lien-ket-gen-va-hoan-vi-gen/)), and genes outside the nucleus or influenced by the environment ([Extranuclear inheritance, environment and variation](/en/blog/di-truyen-ngoai-nhan-moi-truong-va-bien-di/)).

```mermaid
flowchart TB
    M["Mendel's laws<br/>segregation and independent assortment"] --> T["Gene interaction<br/>several genes → one trait"]
    M --> G["Sex-linked inheritance<br/>genes on X, Y"]
    M ---> L["Gene linkage and crossing over<br/>genes on the same chromosome"]
    M ---> N["Extranuclear inheritance<br/>and environmental effects"]
```

To practice on your own, take the counts from any cross in a problem book, rerun the code in section 4 with the matching theoretical ratio, and write the conclusion in the form "does not contradict … at the 0.05 significance level."

## Frequently asked questions

**How is the law of segregation different from the 3 : 1 ratio?** The law of segregation is about gametes: each gamete receives one of the two alleles with probability 1/2. The 3 : 1 ratio is about phenotypes in the F2, and it only appears when complete dominance, equal viability and full penetrance are added.

**Did Fisher say Mendel cheated?** Fisher (1936) argued that the data fit expectations too closely. Hartl and Fairbanks (2007) concluded that there is no factual basis for the charge that the data were falsified. Later analyses treat the debate mainly as a lesson in experimental design and in reading statistics.

**Why didn't Mendel discover linkage?** The 1866 paper does not discuss it. In theory, linkage only shows up when two genes are close together on the same chromosome; for trait pairs whose crosses fit 9 : 3 : 3 : 1, such as seed shape and cotyledon color in section 4.4, there is no sign of linkage.

**Do I need to memorize the $2^n$, $3^n$, $4^n$ formulas?** No. Each formula is the product of single-locus results, thanks to independent assortment; when an assumption is violated, enumerating again is safer.

## References

Abbott, S., & Fairbanks, D. J. (2016). Experiments on plant hybrids by Gregor Mendel. *Genetics, 204*(2), 407–422. https://doi.org/10.1534/genetics.116.195198

Armstead, I., Donnison, I., Aubry, S., Harper, J., Hörtensteiner, S., James, C., et al. (2007). Cross-species identification of Mendel's *I* locus. *Science, 315*(5808), 73. https://doi.org/10.1126/science.1132912

Bhattacharyya, M. K., Smith, A. M., Ellis, T. H. N., Hedley, C., & Martin, C. (1990). The wrinkled-seed character of pea described by Mendel is caused by a transposon-like insertion in a gene encoding starch-branching enzyme. *Cell, 60*(1), 115–122. https://doi.org/10.1016/0092-8674(90)90721-p

Boveri, T. (1904). *Ergebnisse über die Konstitution der chromatischen Substanz des Zellkerns*. G. Fischer. https://doi.org/10.5962/bhl.title.28064

Bộ Giáo dục và Đào tạo. (n.d.). *Sinh học 12* [Biology 12] (Bài 8: Quy luật Menđen: quy luật phân li; Bài 9: Quy luật Menđen: quy luật phân li độc lập). NXB Giáo dục Việt Nam.

Cochran, W. G. (1954). Some methods for strengthening the common χ² tests. *Biometrics, 10*(4), 417. https://doi.org/10.2307/3001616

Crow, E. W., & Crow, J. F. (2002). 100 years ago: Walter Sutton and the chromosome theory of heredity. *Genetics, 160*(1), 1–4. https://doi.org/10.1093/genetics/160.1.1

Edwards, A. W. F. (1986). Are Mendel's results really too close? *Biological Reviews, 61*(4), 295–312. https://doi.org/10.1111/j.1469-185X.1986.tb00656.x

Ellis, T. H. N., Hofer, J. M. I., Timmerman-Vaughan, G. M., Coyne, C. J., & Hellens, R. P. (2011). Mendel, 150 years on. *Trends in Plant Science, 16*(11), 590–596. https://doi.org/10.1016/j.tplants.2011.06.006

Feng, C., Chen, B., Hofer, J., Shi, Y., Jiang, M., Song, B., et al. (2025). Genomic and genetic insights into Mendel's pea genes. *Nature, 642*(8069), 980–989. https://doi.org/10.1038/s41586-025-08891-6

Fisher, R. A. (1936). Has Mendel's work been rediscovered? *Annals of Science, 1*(2), 115–137. https://doi.org/10.1080/00033793600200111

Franklin, A., Edwards, A. W. F., Fairbanks, D. J., Hartl, D. L., & Seidenfeld, T. (2008). *Ending the Mendel–Fisher controversy*. University of Pittsburgh Press. https://doi.org/10.2307/j.ctv10tq47g

Hardy, G. H. (1908). Mendelian proportions in a mixed population. *Science, 28*(706), 49–50. https://doi.org/10.1126/science.28.706.49

Hartl, D. L., & Fairbanks, D. J. (2007). Mud sticks: On the alleged falsification of Mendel's data. *Genetics, 175*(3), 975–979. https://doi.org/10.1093/genetics/175.3.975

Hellens, R. P., Moreau, C., Lin-Wang, K., Schwinn, K. E., Thomson, S. J., Fiers, M. W. E. J., et al. (2010). Identification of Mendel's white flower character. *PLoS ONE, 5*(10), e13230. https://doi.org/10.1371/journal.pone.0013230

Indira Gandhi National Open University. (n.d.). *BBCCT-121 Concepts in genetics, Block 1: Mendelism* (Unit 2: Applications of Mendel's principles and chromosomal basis of inheritance; Unit 3: Extensions of Mendelism). IGNOU.

Jayakodi, M., Purushotham, P., & Stein, N. (2025). Unraveling Mendel's final mysteries: A genomic retelling of pea genetics. *Cell, 188*(12), 3099–3101. https://doi.org/10.1016/j.cell.2025.04.029

Lester, D. R., Ross, J. J., Davies, P. J., & Reid, J. B. (1997). Mendel's stem length gene (*Le*) encodes a gibberellin 3β-hydroxylase. *The Plant Cell, 9*(8), 1435–1443. https://doi.org/10.1105/tpc.9.8.1435

Martins, L. A.-C. P. (1999). Did Sutton and Boveri propose the so-called Sutton-Boveri chromosome hypothesis? *Genetics and Molecular Biology, 22*(2), 261–272. https://doi.org/10.1590/S1415-47571999000200022

Michaud, E. J., Bultman, S. J., Stubbs, L. J., & Woychik, R. P. (1993). The embryonic lethality of homozygous lethal yellow mice (*A^y/A^y*) is associated with the disruption of a novel RNA-binding protein. *Genes & Development, 7*(7a), 1203–1213. https://doi.org/10.1101/gad.7.7a.1203

Pearson, K. (1900). On the criterion that a given system of deviations from the probable in the case of a correlated system of variables is such that it can be reasonably supposed to have arisen from random sampling. *The London, Edinburgh, and Dublin Philosophical Magazine and Journal of Science, 50*(302), 157–175. https://doi.org/10.1080/14786440009463897

Pires, A. M., & Branco, J. A. (2010). A statistical model to explain the Mendel–Fisher controversy. *Statistical Science, 25*(4), 545–565. https://doi.org/10.1214/10-STS342

Radick, G. (2015). Beyond the "Mendel-Fisher controversy". *Science, 350*(6257), 159–160. https://doi.org/10.1126/science.aab3846

Sutton, W. S. (1903). The chromosomes in heredity. *The Biological Bulletin, 4*(5), 231–250. https://doi.org/10.2307/1535741

Weldon, W. F. R. (1902). Mendel's laws of alternative inheritance in peas. *Biometrika, 1*(2), 228–233. https://doi.org/10.1093/biomet/1.2.228

Zlotogora, J. (2003). Penetrance and expressivity in the molecular age. *Genetics in Medicine, 5*(5), 347–352. https://doi.org/10.1097/01.GIM.0000086478.87623.69
