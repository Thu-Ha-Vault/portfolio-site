---
title: 'Mitosis, Meiosis, and Gamete Problems: Proving the Formulas with Combinatorics'
type: article
tags:
  - article
  - biology
  - genetics
  - meiosis
  - combinatorics
section: Sinh học
folder: Sinh học / Kiến thức chung / B - Cơ chế di truyền và biến dị
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Sinh học/BV - 08 - Nguyên phân, giảm phân
  và bài tập giao tử (EN).md
url: /en/blog/nguyen-phan-giam-phan-va-bai-tap-giao-tu/
topic: biology
updated: '2026-12-16'
date: '2026-12-04'
status: draft
order: 8
lang: en
translationUrl: /blog/nguyen-phan-giam-phan-va-bai-tap-giao-tu/
translationTitle: >-
  Nguyên phân, giảm phân và bài tập giao tử: chứng minh công thức bằng toán tổ
  hợp
description: >-
  Prove the formulas for mitosis, meiosis, gamete types, recombination
  frequency, and aneuploidy with combinatorics, plus assumptions and Python
  checks.
isIndex: false
---
Every "gamete problem" formula in a mitosis and meiosis chapter can be derived from four counting rules (the product rule, the sum rule, combinations $C_n^m$, and counting unordered pairs) applied to a simple model of meiosis. For example, if 300 of 1,000 spermatocytes with genotype $\frac{AB}{ab}$ undergo a crossover, the recombination frequency is 15%, not 30%, because each cell with a crossover yields only half recombinant gametes. This article proves more than 15 formulas, from $a \cdot 2^k$, $a \cdot 2n(2^k-1)$, $C_n^m(1/2)^n$, $f = y/2x$, and $(n+1)\cdot 2^n$ to $3^{n-1}\cdot 2n$, shows the assumption behind each one, and checks them with Monte Carlo simulation. You need basic probability; the material fits students in specialized high-school biology programs and undergraduates taking genetics.

<div class="callout callout-note">
<p class="callout-title">Notation</p>

$C_n^m$ is the binomial coefficient, written $\binom{n}{m}$ in most English-language texts. It is kept here because Vietnamese textbooks and exam problems use it.

</div>

<div class="callout callout-summary">
<p class="callout-title">Quick summary</p>

- **Mitosis**: $a$ cells dividing $k$ times give $a \cdot 2^k$ cells, need $a(2^k-1)$ divisions and $a \cdot 2n(2^k-1)$ chromosomes from the environment; adding meiosis brings the total to $a \cdot 2n(2^{k+1}-1)$.
- **Independent assortment**: the proportion of gametes carrying $m$ dominant alleles out of $n$ heterozygous pairs follows the binomial distribution $C_n^m(1/2)^n$.
- **Recombination**: $f = y/(2x)$, and $f$ never exceeds 50% no matter how many crossovers occur; map distance, by contrast, can exceed 50 cM.
- **Aneuploidy**: the number of genotypes for monosomics, trisomics, nullisomics, and tetrasomics is $3^{n-1}$ times $2n$, $4n$, $n$, and $5n$.

</div>

## 1. Mitosis, meiosis, and the quantities you count

Gamete problems count only three quantities: chromosomes, centromeres, and chromatids. All three change from phase to phase. Mixing them up is the fastest way to misread a problem.

### 1.1. Unreplicated chromosomes, replicated chromosomes, and homologous pairs

![Unreplicated and replicated chromosomes and a homologous pair](/vault-assets/hinh-nst-kep-va-cap-nst-tuong-dong-55a7e6a3.svg)

An **unreplicated chromosome** is one double-stranded DNA molecule bound to protein, with one centromere. After replication in S phase it becomes a **replicated chromosome** made of two **sister chromatids** joined at the centromere, and it still counts as one chromosome because it has one centromere. A diploid (2n) cell has $n$ **homologous pairs**, each with one chromosome from the father and one from the mother, matching in shape and gene order. A gene's position on a chromosome is its **locus**; if both homologs carry the same allele (AA, aa) the individual is **homozygous** there, and if they carry different alleles (Aa) it is **heterozygous**.

### 1.2. Mitosis

![The stages of mitosis](/vault-assets/hinh-cac-ki-nguyen-phan-a2bc8eb5.svg)

According to the Vietnamese Grade 10 biology textbook, the cell cycle consists of interphase and mitosis, and chromosomes replicate during the S phase of interphase (Bộ Giáo dục và Đào tạo [Bộ GD&ĐT], n.d.-a). In animal cells the centrosome also duplicates during interphase, and the two centrosomes separate toward the poles only in **prophase**, building the spindle as they go; the nuclear envelope and nucleolus disappear. **Metaphase**: replicated chromosomes reach maximum condensation and line up in a single row on the equatorial plane. **Anaphase**: sister chromatids separate at the centromere into two unreplicated chromosomes that move to opposite poles. **Telophase**: the nuclear envelope re-forms and the cytoplasm divides (Bộ GD&ĐT, n.d.-a). The result is two 2n cells with identical chromosome sets. For more on the centrosome, see [Cytoplasm, organelles, and the nucleus](/en/blog/te-bao-chat-bao-quan-va-nhan-te-bao/).

### 1.3. Meiosis I and meiosis II

Meiosis consists of two successive divisions but only one round of chromosome replication, so one 2n cell gives four daughter cells with n chromosomes each (Bộ GD&ĐT, n.d.-a). In **prophase I**, the two replicated chromosomes of each homologous pair pair up (synapsis) along their length, and crossing over can occur between non-sister chromatids. **Metaphase I**: homologous pairs line up in two rows on the equatorial plane. **Anaphase I**: the two replicated chromosomes of each pair move to opposite poles, and this is where the chromosome number is halved. Petronczki et al. (2003) treat recombination between homologs and the co-segregation of sister chromatids to the same pole in the first division as core differences between meiosis and mitosis. **Meiosis II** looks like mitosis but is not preceded by chromosome replication.

From this model come three assumptions used throughout the article: (1) chromosomes replicate exactly once before each mitotic division and once before the whole of meiosis; (2) different chromosome pairs line up and segregate independently at metaphase I; (3) each crossover involves only 2 of the 4 chromatids of a homologous pair.

### 1.4. Table of chromosome, centromere, and chromatid counts

How to read the table: the number of centromeres always equals the number of chromosomes; the number of chromatids is twice the number of replicated chromosomes and is set to 0 by convention when chromosomes are unreplicated. Telophase is counted per daughter cell.

**Table 1. Chromosomes, centromeres, and chromatids in one cell across phases (2n cell)**

| Stage | Phase | Chromosomes | Centromeres | Chromatids |
|---|---|---|---|---|
| Interphase | G1 | 2n unreplicated | 2n | 0 |
| | After S (G2) | 2n replicated | 2n | 4n |
| Mitosis | Prophase | 2n replicated | 2n | 4n |
| | Metaphase | 2n replicated | 2n | 4n |
| | Anaphase | 4n unreplicated | 4n | 0 |
| | Telophase (per daughter cell) | 2n unreplicated | 2n | 0 |
| Meiosis I | Prophase | 2n replicated | 2n | 4n |
| | Metaphase | 2n replicated | 2n | 4n |
| | Anaphase | 2n replicated | 2n | 4n |
| | Telophase (per daughter cell) | n replicated | n | 2n |
| Meiosis II | Prophase | n replicated | n | 2n |
| | Metaphase | n replicated | n | 2n |
| | Anaphase | 2n unreplicated | 2n | 0 |
| | Telophase (per daughter cell) | n unreplicated | n | 0 |

The two rows worth memorizing are mitotic anaphase (4n unreplicated, because the chromatids have separated) and anaphase I (still 2n replicated, because only the homologs separate while the chromatids stay together).

### 1.5. Gamete formation in animals

**Figure 1. The three zones of the gonad and the products of meiosis**

```mermaid
flowchart TB
    A["Multiplication zone<br/>2n primordial germ cells<br/>many rounds of mitosis"] --> B["Growth zone<br/>2n mature germ cells"]
    B -- meiosis --> C["Maturation zone"]
    C --> D["Spermatocyte<br/>→ 4 sperm (n)"]
    C --> E["Oocyte<br/>→ 1 egg (n) + 3 polar bodies (n)"]
```

Primordial germ cells divide by mitosis many times in the multiplication zone, grow into mature germ cells in the growth zone, then undergo meiosis in the maturation zone. In the standard model, one spermatocyte yields four sperm and one oocyte yields one egg and three polar bodies; the gamete-counting formulas in section 3 rest on this model. The number of products is not the only difference between the sexes. Hunt and Hassold (2002) showed that female meiosis is prolonged, interrupted, and less tightly checked for errors than male meiosis. That is one reason chromosome segregation errors in humans arise mainly in the oocyte (section 6).

## 2. Four counting tools for every problem type

**Product rule.** If a task has two independent steps, with $p$ ways for the first and $q$ for the second, there are $p \cdot q$ ways in total. Chromosome pairs segregate independently, so the number of gamete types for the whole chromosome set is the product of the number for each pair. Every power $2^n$, $4^k$, $3^{n-1}$ in this article comes from here.

**Sum rule.** If the cases are mutually exclusive, the number of ways is the sum over the cases. Example from section 5: "crossover in pair 1", …, "in pair n" are $n$ disjoint cases.

**Combinations and the binomial distribution.** The number of ways to choose $m$ items from $n$ is $C_n^m = \frac{n!}{m!(n-m)!}$. With $n$ independent trials, each a "success" with probability $p$, the probability of exactly $m$ successes is $C_n^m p^m (1-p)^{n-m}$ (Feller, 1968). The article [Probability](/en/blog/probability-biology/) covers basic probability in more depth.

**Counting unordered pairs.** A diploid genotype is an unordered pair of gametes (AB from the mother and ab from the father gives the same genotype as the reverse). From $G$ gamete types there are $G$ homozygous and $C_G^2$ heterozygous genotypes, $G(G+1)/2$ in total. The number of gamete combinations, counted as ordered pairs (male × female), is the product of the numbers of male and female gamete types.

Every counting problem works at one of three levels, and confusing the level is the most common mistake: **one cell** (one spermatocyte gives at most 4 gametes), **one individual** (very many cells, each with its own chromosome arrangement), and **one population** (every genotype the species could have).

## 3. Counting cells, chromosomes, and spindles

Take $a$ cells, each 2n, all dividing by mitosis $k$ times.

**Number of daughter cells: $a \cdot 2^k$.** Each round of mitosis doubles the cell count; induction from the starting $a$ cells gives $a \cdot 2^k$. Assumptions: every cell divides, synchronously, and none die. Early embryonic cleavage (see [Early embryonic development in birds](/en/blog/su-phat-trien-phoi-som-o-chim/)) comes close to these assumptions.

**Number of spindles: $a(2^k-1)$.** Draw the process as a binary tree: the starting cell is the root, and each division is a node with two children. A full binary tree with $2^k$ leaves has $1 + 2 + \dots + 2^{k-1} = 2^k - 1$ internal nodes. Each division needs one spindle, so $a$ trees need $a(2^k-1)$ spindles.

**Chromosomes supplied by the environment: $a \cdot 2n(2^k-1)$.** There are two proofs. First: the end state has $a \cdot 2^k$ cells with 2n chromosomes each, $a \cdot 2n \cdot 2^k$ in total; subtract the $a \cdot 2n$ chromosomes present at the start. Second: each division requires replicating 2n chromosomes, that is, drawing 2n new chromosomes from the environment, and there are $a(2^k-1)$ divisions.

**Number of gametes.** If all $a \cdot 2^k$ daughter cells become mature germ cells and undergo meiosis, the number of haploid products is $4 \cdot a \cdot 2^k$. In a male that means $4a \cdot 2^k$ sperm; in a female, $a \cdot 2^k$ eggs and $3a \cdot 2^k$ polar bodies.

**Total chromosomes from the environment for mitosis plus meiosis: $a \cdot 2n(2^{k+1}-1)$.** Meiosis replicates chromosomes only once, so $a \cdot 2^k$ mature germ cells need another $a \cdot 2^k \cdot 2n$ chromosomes. Adding the mitotic part: $a \cdot 2n(2^k - 1) + a \cdot 2n \cdot 2^k = a \cdot 2n(2^{k+1}-1)$.

<div class="callout callout-warning">
<p class="callout-title">"Entirely new chromosomes" is not the same as "chromosomes supplied by the environment"</p>

DNA replicates semiconservatively (see [DNA replication, transcription, and translation](/en/blog/nhan-doi-dna-phien-ma-va-dich-ma/)). The $a \cdot 2n$ starting chromosomes contain $2 \cdot a \cdot 2n$ old DNA strands in total, and those strands end up spread across exactly $2 \cdot a \cdot 2n$ chromosomes in the final generation. So the number of chromosomes built entirely from new material is $a \cdot 2n \cdot 2^k - 2 \cdot a \cdot 2n = a \cdot 2n(2^k - 2)$, for $k \ge 1$.

</div>

The code below simulates the division tree. With a death probability of 0, the result matches the formula; once cells can die, the formula is only an upper bound.

```python
import numpy as np

def division_tree(a, k, chrom_2n, p_death=0.0, rng=None):
    """a cells divide k times; in each round, each cell dies with probability p_death."""
    rng = rng or np.random.default_rng()
    n_cells, n_divisions = a, 0
    for _ in range(k):
        survivors = rng.binomial(n_cells, 1 - p_death)
        n_divisions += survivors              # each division needs one spindle
        n_cells = 2 * survivors
    chrom_from_env = n_cells * chrom_2n - a * chrom_2n
    return n_cells, n_divisions, chrom_from_env

rng = np.random.default_rng(2026)
print(division_tree(3, 4, 8, rng=rng))                     # compare with 3·2^4, 3(2^4−1), 3·8(2^4−1)
sims = [division_tree(3, 4, 8, p_death=0.1, rng=rng)[0] for _ in range(10_000)]
print(np.mean(sims), max(sims))
```

With $a = 3$, $k = 4$, and $2n = 8$, the code prints `(48, 45, 360)`, exactly $3 \cdot 2^4$, $3(2^4-1)$, and $3 \cdot 8(2^4-1)$. When each cell has a 10% chance of dying in each round, the average over 10,000 runs drops to about 31.6 cells, and no run exceeds 48.

## 4. Gametes when genes assort independently

### 4.1. Number of gamete types at three levels

Take an individual heterozygous for $n$ genes on $n$ different chromosome pairs, with no crossing over. **One spermatocyte** gives exactly 2 gamete types, however large $n$ is: at metaphase I it settles on one arrangement, and its four sperm form two identical pairs. **One individual** has many spermatocytes, each of which can line up differently, so the product rule gives at most $2^n$ gamete types. **At the population level**, if each gene has $k$ alleles, the species can have $k^n$ gamete types.

Corollary: at least $2^{n-1}$ spermatocytes are needed to produce all $2^n$ gamete types.

### 4.2. Proportion of gametes carrying $m$ dominant alleles

Each Aa pair produces a gamete carrying the dominant allele with probability 1/2. With $n$ independently assorting pairs, the number of dominant alleles in a gamete is the sum of $n$ independent trials, each a success with probability 1/2. By the binomial distribution, the proportion of gametes with exactly $m$ dominant alleles is

$$P(m) = C_n^m \left(\tfrac{1}{2}\right)^m \left(\tfrac{1}{2}\right)^{n-m} = \frac{C_n^m}{2^n}.$$

Everything rests on the condition that "the genes are on different chromosome pairs." If two genes are linked, the two trials are no longer independent and the binomial distribution is wrong. That deviation is what led Morgan (1911) to the idea of linkage (section 5).

```python
import math
import numpy as np
from scipy import stats

rng = np.random.default_rng(2026)
n, N = 5, 200_000
# each heterozygous pair passes on the dominant allele with probability 1/2, independently across pairs
n_dominant = rng.integers(0, 2, size=(N, n)).sum(axis=1)
observed = np.bincount(n_dominant, minlength=n + 1)
theory = np.array([math.comb(n, m) / 2**n for m in range(n + 1)])
print((observed / N).round(4))
print(theory.round(4))
print(stats.chisquare(observed, theory * N))
```

![Proportion of gametes with m dominant alleles for n = 5: bars show 200,000 simulated gametes (seed 2026), red dots show C_5^m/2^5](/vault-assets/bv-08-nguyen-phan-giam-phan-va-bai-tap-giao-1-en-6fea25d6.webp)

*Figure 2. Proportion of gametes with $m$ dominant alleles for $n = 5$: bars show 200,000 simulated gametes (seed 2026), red dots show $C_5^m/2^5$.*

With 200,000 gametes, the simulated proportions differ from theory by at most about 0.001; a chi-square test gives $\chi^2 \approx 2.67$, $p \approx 0.75$, so there is no evidence that the simulation departs from theory.

### 4.3. Gamete ratios by chromosome arrangement at metaphase I

Take $x$ AaBb spermatocytes, with the two genes on different chromosome pairs. At metaphase I each cell has two possible arrangements: A on the same side as B (giving 2 AB + 2 ab) or A on the same side as b (giving 2 Ab + 2 aB). If $y$ cells use the second arrangement, then

$$AB : ab : Ab : aB = 2(x-y) : 2(x-y) : 2y : 2y.$$

For example, 5 cells of which 2 use the second arrangement give 6 AB : 6 ab : 4 Ab : 4 aB, that is, 3 : 3 : 2 : 2. When $x$ is large and arrangement is random, $y/x \to 1/2$ and the ratio approaches 1 : 1 : 1 : 1. A single cell gives only 1 : 1 : 0 : 0 or 0 : 0 : 1 : 1.

### 4.4. Proportion of offspring with $k$ dominant alleles

Cross a mother heterozygous at $n_1$ loci with a father heterozygous at $n_2$ loci (all genes assorting independently). At every locus where a parent is homozygous, the allele that parent passes on is fixed, so it contributes a constant number of dominant alleles. Only the $n_1 + n_2$ "trials" from heterozygous loci are random. Therefore:

1. Count the fixed dominant alleles that every offspring carries; call this $t$.
2. Set $m = n_1 + n_2$.
3. The proportion of offspring with $K$ dominant alleles in total is $\dfrac{C_m^{K-t}}{2^{n_1} \cdot 2^{n_2}} = \dfrac{C_m^{K-t}}{2^m}$.

A common mistake is to compute $m$ as "the offspring's total alleles minus the fixed dominant alleles." That works only if you subtract **every** fixed allele, dominant and recessive. Example: AaBb × Aabb gives $n_1 = 2$, $n_2 = 1$, $m = 3$. Offspring carry 4 alleles, of which the b from the father is fixed; subtracting only fixed dominant alleles (there are none) gives $m = 4$, which is wrong.

```python
import itertools, math
from collections import Counter

mother = [("A", "a"), ("B", "b")]     # AaBb: n1 = 2 heterozygous pairs
father = [("A", "a"), ("b", "b")]     # Aabb: n2 = 1 heterozygous pair
counts = Counter()
for gm in itertools.product(*mother):
    for gf in itertools.product(*father):
        counts[sum(allele.isupper() for allele in gm + gf)] += 1
total = sum(counts.values())
print({k: f"{v}/{total}" for k, v in sorted(counts.items())})
print([f"{math.comb(3, k)}/8" for k in range(4)])          # m = n1 + n2 = 3
```

Enumerating all 16 gamete combinations gives offspring with 0, 1, 2, and 3 dominant alleles in proportions 2/16, 6/16, 6/16, 2/16, that is, 1/8, 3/8, 3/8, 1/8, matching $C_3^K/2^3$. The formula with $m = 4$ makes the proportions sum to 2, an easy red flag.

## 5. Linkage and recombination

Section 4 assumed each gene sits on its own chromosome pair. Two genes on the same chromosome tend to travel together and are separated only by crossing over. Every crossover formula rests on one picture: a replicated homologous pair has four chromatids, and each crossover joins two of those four.

### 5.1. The four-chromatid model

![Crossing over between homologous chromatids produces recombinant gametes](/vault-assets/hinh-trao-doi-cheo-tao-giao-tu-hoan-vi-27bf41b0.svg)

Take one $\frac{AB}{ab}$ spermatocyte. After S phase, the homologous pair has two AB chromatids and two ab chromatids. With no crossover between the two loci, the four sperm are 2 AB + 2 ab, all **parental (non-recombinant) gametes**. With exactly one crossover, it joins one AB chromatid to one ab chromatid, producing Ab and aB; the other two chromatids are unchanged. The four sperm are 1 AB : 1 ab : 1 Ab : 1 aB, 25% each, and Ab and aB are the **recombinant gametes**.

This picture has cytological evidence behind it. Creighton and McClintock (1931) used a maize chromosome carrying markers visible under the microscope and showed that genetic recombinants go together with a visible exchange of chromosome segments.

### 5.2. Recombination frequency from cell counts: $f = y/(2x)$

Let $x$ spermatocytes $\frac{AB}{ab}$ undergo meiosis, $y$ of which have one crossover between A and B. The $x - y$ cells without a crossover give $4(x-y)$ parental gametes; the $y$ cells with a crossover give $2y$ parental and $2y$ recombinant gametes. Hence

$$AB = ab = 2(x-y) + y = 2x - y, \qquad Ab = aB = y,$$

$$f = \frac{Ab + aB}{4x} = \frac{2y}{4x} = \frac{y}{2x}.$$

That solves the opening puzzle: $x = 1000$, $y = 300$ gives $f = 300/2000 = 15\%$. Put another way: if $p\%$ of cells have a crossover between the two loci, then $f = p/2\ \%$. The formula assumes that each cell with a crossover has **exactly one** crossover between the two loci. With double crossovers, some chromatids switch sides twice, return to the parental configuration, and the formula breaks.

### 5.3. Why recombination frequency never exceeds 50%

The Vietnamese Grade 12 biology textbook states that recombination frequency lies between 0 and 50% (Bộ GD&ĐT, n.d.-b). For a single crossover the reason is clear from section 5.2: even if every cell has a crossover ($y = x$), $f = x/2x = 50\%$. Multiple crossovers are the harder case.

Take two crossovers between the two loci, each picking one chromatid of each homolog at random. There are three types: both involve the same two chromatids (two-strand, probability 1/4), giving 0 recombinant gametes; they share exactly one chromatid (three-strand, probability 1/2), giving 2 of 4; they use four different chromatids (four-strand, probability 1/4), giving 4 of 4. The average: $\frac14 \cdot 0 + \frac12 \cdot \frac12 + \frac14 \cdot 1 = \frac12$.

The general argument is even shorter. Follow any one chromatid: it is recombinant when the number of crossovers involving it is odd. Each crossover involves it with probability 1/2, independently across crossovers, so for $j \ge 1$ crossovers the probability that the count is odd is exactly 1/2. Therefore

$$r = \tfrac12 \cdot P(\text{at least one crossover between the two loci}) \le \tfrac12.$$

The hidden assumption is no chromatid interference: which chromatids a later crossover uses does not depend on earlier ones.

### 5.4. Maximum number of gamete types: $2^k$, $4^k$, $6^k$, $8^k$

Take an individual with $k$ chromosome pairs, each heterozygous at the loci around the crossover point. For one chromosome pair, count the chromosome types that can enter a gamete, then multiply across the $k$ pairs.

| Case (per chromosome pair) | Chromosome types for one pair | Gamete types ($k$ pairs) |
|---|---|---|
| No crossover | 2 parental | $2^k$ |
| Crossover at 1 point | 2 parental + 2 recombinant | $4^k$ |
| Crossover at 2 points, never in the same cell | 2 + 2 (point 1) + 2 (point 2) | $6^k$ |
| Crossover at 2 points, double crossovers included | 2 + 2 + 2 + 2 (double) | $8^k$ |

For example, an individual $\frac{AB}{ab}\frac{DE}{de}$ with a crossover at one point in both pairs gives at most $4^2 = 16$ gamete types: 4 fully parental, 8 recombinant in one pair, and 4 recombinant in both pairs. Three conditions are easy to overlook. This is the maximum for **the whole individual**, not for one cell. "Never in the same cell" means no cell has crossovers at both points. And there must be enough heterozygous loci: one crossover point needs at least two heterozygous loci flanking it, two points need at least three.

### 5.5. When each cell crosses over in only one pair: $(n+1)\cdot 2^n$

A 2n individual has $n$ chromosome pairs, recombination can occur in any pair, but each cell has a crossover in exactly one pair, at one point. Fully parental gametes come in $2^n$ types. Gametes with a recombinant chromosome from pair $i$: pair $i$ contributes 2 recombinant types and each of the other $n-1$ pairs contributes 2 types, so there are $2 \cdot 2^{n-1} = 2^n$ types. The cases "pair 1", …, "pair n" are mutually exclusive, so by the sum rule:

$$2^n + n \cdot 2^n = (n+1)\cdot 2^n.$$

If instead the problem specifies single crossovers in $x$ given pairs and allows several pairs to cross over in the same cell, the product rule gives $4^x \cdot 2^{n-x}$ types. For $n = 4$: "one pair per cell, any pair" gives $5 \cdot 16 = 80$ types; "2 given pairs, possibly at once" gives $4^2 \cdot 2^2 = 64$ types. Two problems, two models, two answers.

```python
import itertools

def gametes_one_pair_per_cell(n):
    """Each chromosome pair has 2 parental chromosomes (P0, P1); a crossover in pair i adds 2 recombinant types (R0, R1)."""
    types = set(itertools.product(["P0", "P1"], repeat=n))
    for i in range(n):
        for parental in itertools.product(["P0", "P1"], repeat=n):
            for r in ["R0", "R1"]:
                g = list(parental); g[i] = r; types.add(tuple(g))
    return len(types)

def aneuploid_genotypes(n, c):
    """n chromosome pairs, each with 1 gene and 2 alleles; one pair has c copies, the others 2 copies.
    The genotype of a pair is determined by its number of A alleles."""
    genotypes = set()
    for i in range(n):
        choices = [range(3)] * n
        choices[i] = range(c + 1)
        genotypes |= {(i,) + t for t in itertools.product(*choices)}
    return len(genotypes)

for n in range(1, 6):
    print(n, gametes_one_pair_per_cell(n), (n + 1) * 2**n,
          [aneuploid_genotypes(n, c) for c in (1, 3, 0, 4)],
          [3**(n - 1) * h for h in (2 * n, 4 * n, n, 5 * n)])
```

Full enumeration for $n = 1$ to 5 gives 4, 12, 32, 80, and 192 gamete types, matching $(n+1)\cdot 2^n$. The second function is used in section 6.

### 5.6. Several genes on one chromosome pair

Put $n$ genes on one chromosome pair, each with two alleles. At the population level, each chromosome is a combination of alleles (a haplotype), and there are $2^n$ of them. There are $2^n$ homozygous genotypes (two identical chromosomes). The number of genotypes heterozygous at exactly $m$ loci ($m \ge 1$): choose the $m$ differing loci ($C_n^m$ ways), choose the shared allele at the other $n - m$ loci ($2^{n-m}$ ways), choose the first chromosome's alleles at the $m$ differing loci ($2^m$ ways), which fixes the second chromosome; divide by 2 because the pair is unordered. The result:

$$C_n^m \cdot 2^{n-m} \cdot 2^{m-1} = C_n^m \cdot 2^{n-1}.$$

The total number of genotypes $= 2^n + 2^{n-1}(2^n - 1) = 2^{n-1}(2^n+1)$, which equals $G(G+1)/2$ with $G = 2^n$. Enumeration for $n = 1$ to 5 gives 3, 10, 36, 136, and 528 genotypes.

### 5.7. Complete linkage combined with gene interaction

A familiar problem type: P is self-fertilized, the first trait is controlled by Aa, and the second by interacting genes Bb and Dd. If the A-B-D- phenotype makes up 9/16 of F1, then P is $\frac{AB}{ab}$Dd (or $\frac{AD}{ad}$Bb); if A-B-D- makes up 3/8, then P is $\frac{Ab}{aB}$Dd (or $\frac{Ad}{aD}$Bb). These two numbers hold only under **complete linkage** ($f = 0$).

Proof: for two linked genes, the proportion of A-B- among offspring of a selfed double heterozygote always equals $1/2 +$ the proportion of aabb. If recombination occurs in both sexes at frequency $f$, the ab gamete makes up $(1-f)/2$ when P is in coupling and $f/2$ when P is in repulsion. Multiply by the D- proportion of 3/4:

$$\text{A-B-D-}_{\text{coupling}} = \left[\tfrac12 + \left(\tfrac{1-f}{2}\right)^2\right]\cdot\tfrac34, \qquad \text{A-B-D-}_{\text{repulsion}} = \left[\tfrac12 + \left(\tfrac{f}{2}\right)^2\right]\cdot\tfrac34.$$

At $f = 0$: 9/16 and 3/8. At $f = 0.2$: 0.495 and 0.3825. As $f \to 0.5$, both curves meet at $(1/2 + 1/16)\cdot 3/4 = 27/64$, the independent-assortment case.

![Proportion of A-B-D- in F1 as a function of recombination frequency f](/vault-assets/bv-08-nguyen-phan-giam-phan-va-bai-tap-giao-2-en-269878ff.webp)

*Figure 3. Proportion of A-B-D- in F1 as a function of recombination frequency $f$; dotted lines mark 9/16 and 3/8.*

See also [Gene interaction](/en/blog/tuong-tac-gen/) and [Linkage and recombination](/en/blog/lien-ket-gen-va-hoan-vi-gen/).

### 5.8. From recombination frequency to map distance

Morgan (1911) proposed that genes travel together in crosses because they lie close together on one chromosome. Sturtevant (1913) used recombination frequencies among six X-linked genes in *Drosophila* to arrange them in a line, the first genetic map. The map unit is the centimorgan (cM): 1 cM corresponds to 1% recombination when two loci are close enough (Indira Gandhi National Open University [IGNOU], n.d.).

Over long distances, recombination frequencies do not add up. By section 5.3, $r$ cannot exceed 50%, while the average number of crossovers between two loci can be arbitrarily large. That is why the maximum recombination frequency is 50% but the map of a chromosome can be longer than 50 cM (IGNOU, n.d.). A **map function** converts $r$ into a distance $d$ (in morgans, 1 M = 100 cM). Haldane (1919/2022) assumed crossovers occur randomly and independently following a Poisson distribution, with no interference:

$$r = \tfrac12\left(1 - e^{-2d}\right), \qquad d = -\tfrac12 \ln(1 - 2r).$$

This formula is the argument of section 5.3: if the number of crossovers in the whole chromosome pair between the two loci is Poisson with mean $\lambda$, the probability of at least one crossover is $1 - e^{-\lambda}$, so $r = \frac12(1 - e^{-\lambda})$; each chromatid takes part in $\lambda/2$ crossovers on average, so $d = \lambda/2$.

In reality, one crossover usually lowers the chance of a second one nearby. This is **crossover interference**, discovered in *Drosophila* early in the 20th century (Berchowitz & Copenhaver, 2010; Muller, 1916), and measured with the **coefficient of coincidence**: observed double crossovers divided by the number expected if crossovers were independent; interference equals 1 minus this coefficient (IGNOU, n.d.; Otto & Payseur, 2019). In most species studied, each homologous pair gets at least one crossover per meiosis, known as the obligate crossover (Jones & Franklin, 2006; Otto & Payseur, 2019). Kosambi (1943) proposed a map function that accounts for interference:

$$d = \tfrac14 \ln\frac{1 + 2r}{1 - 2r}.$$

The code below simulates $\frac{AB}{ab}$ spermatocytes with a Poisson($\lambda$) number of crossovers, choosing chromatids at random each time.

```python
import math
import numpy as np

def recombination_frequency(lam, N, rng):
    """AB/ab spermatocyte: chromatids 0,1 carry AB; 2,3 carry ab.
    Number of crossovers between the two loci ~ Poisson(lam); each one picks
    1 random chromatid from each homolog. A chromatid that switched sides an odd number of times = recombinant gamete."""
    recombinant = 0
    for _ in range(N):
        parity = np.zeros(4, dtype=int)
        for _ in range(rng.poisson(lam)):
            parity[rng.integers(0, 2)] ^= 1
            parity[rng.integers(2, 4)] ^= 1
        recombinant += parity.sum()
    return recombinant / (4 * N)

rng = np.random.default_rng(2026)
for lam in (0.2, 0.5, 1, 2, 4):
    print(lam, round(recombination_frequency(lam, 20_000, rng), 4),
          round(0.5 * (1 - math.exp(-lam)), 4))
```

For $\lambda$ from 0.2 to 4, the simulated frequency stays within 0.003 of the Haldane curve; at $\lambda = 4$ the simulation gives 0.489 and Haldane gives 0.491, both still below 50%.

![Recombination frequency versus map distance: Haldane and Kosambi curves and simulation (20,000 cells per point)](/vault-assets/bv-08-nguyen-phan-giam-phan-va-bai-tap-giao-3-en-4f6e476a.webp)

*Figure 4. Recombination frequency versus map distance: Haldane and Kosambi curves and simulation (20,000 cells per point); with interference, each crossover after the first is blocked with probability 0.8.*

The interference model in Figure 4 is for illustration only and is not Kosambi's model. The trend is right, though: when double crossovers are blocked, $r$ follows the line $r = d$ for longer before saturating at 50%. That is why maps are built from pairs of nearby loci, where $r \approx d$, and the distances are then added up.

## 6. Aneuploidy and structural chromosome mutations

Aneuploidy arises when one or more chromosome pairs fail to separate in meiosis or mitosis; nondisjunction in mitosis in somatic cells produces mosaics (Bộ GD&ĐT, n.d.-b). The mechanism for a single chromosome pair and the human syndromes are covered in [Chromosomal mutations](/en/blog/dot-bien-nhiem-sac-the/); this section deals only with the combinatorics across many pairs. In humans, aneuploidy is the most common chromosome abnormality, present in at least 5% of clinically recognized pregnancies (Hassold & Hunt, 2001); the errors arise mostly in the oocyte and increase with maternal age (Nagaoka et al., 2012).

### 6.1. Number of aneuploid genotypes

Suppose a species has $2n$ chromosomes and each chromosome pair carries one gene with two alleles, A and a. A normal pair has 3 genotypes (AA, Aa, aa). A pair with $c$ copies has its genotype determined by the number of A alleles, from 0 to $c$, so it has $c + 1$ genotypes. For single aneuploidy: choose which of the $n$ pairs is aneuploid ($n$ ways); that pair has $c + 1$ genotypes, and each of the other $n - 1$ pairs has 3:

$$\text{number of genotypes} = n(c+1)\cdot 3^{n-1}.$$

Monosomic ($c = 1$, 2n − 1): $2n \cdot 3^{n-1}$. Trisomic ($c = 3$, 2n + 1): $4n \cdot 3^{n-1}$. Nullisomic ($c = 0$, 2n − 2): $n \cdot 3^{n-1}$. Tetrasomic ($c = 4$, 2n + 2): $5n \cdot 3^{n-1}$. The function `aneuploid_genotypes` in section 5.5 enumerates every case for $n = 1$ to 5 and reproduces these values; for example, $n = 3$ gives 54, 108, 27, and 135.

Assumptions: only one pair is aneuploid, the chromosomes are autosomes, each pair carries exactly one gene with two alleles, and every genotype is viable. Genes with multiple alleles or lethal nullisomics change the numbers.

### 6.2. Structural mutations in several chromosome pairs

An individual has $m$ chromosome pairs, each with one chromosome carrying a structural mutation (deletion, inversion, …), and meiosis is otherwise normal. In each pair, a gamete receives the normal chromosome with probability 1/2. By the product rule:

- gametes with no mutation: $(1/2)^m$;
- gametes carrying a mutation (at least one mutant chromosome): $1 - (1/2)^m$;
- gametes carrying mutations on exactly $x$ chromosomes: $C_m^x (1/2)^m$.

### 6.3. Zygotes when both parents carry mutations

If **both parents** have one mutant chromosome in each of $m$ pairs, a zygote is normal for a given pair when it receives the normal chromosome from both sides, with probability $1/2 \cdot 1/2 = 1/4$. So zygotes with no mutation: $(1/4)^m$; zygotes carrying a mutation: $1 - (1/4)^m$; mutant in exactly $x$ pairs: $C_m^x (3/4)^x (1/4)^{m-x}$. If only one parent carries the mutations, the proportion of mutant zygotes equals that parent's proportion of mutant gametes, $C_m^x(1/2)^m$. Gametes or zygotes carrying structural mutations can have reduced viability, so real data often depart from the formula.

## 7. Checking by simulation

The Monte Carlo method estimates a quantity through repeated random sampling (Metropolis & Ulam, 1949). Problems that **count types** (maximum gamete types, number of genotypes) are checked by full enumeration; problems about **proportions** are checked by Monte Carlo. The code in this article uses NumPy (Harris et al., 2020) with fixed seeds, so reruns give the same results.

### 7.1. Monte Carlo error

If you count $X$ "successes" in $N$ independent trials with probability $p$, then $X$ is binomial, $\hat p = X/N$ has variance $p(1-p)/N$, and the standard error is $\sqrt{p(1-p)/N}$ (Feller, 1968). Cutting the error by a factor of 10 takes 100 times more $N$. For $f \approx 0.15$ measured on independent offspring, a standard error below 0.001 requires $N > 0.15 \cdot 0.85 / 0.001^2 \approx 127{,}500$. The four gametes of one cell are not independent, though: simulating by cell gives $\hat f = y/(2N)$ with $y \sim B(N; 0.3)$ and a standard error of $\sqrt{0.3 \cdot 0.7/N}/2$, larger than if the $4N$ gametes were treated as independent.

![Estimate hat f versus the number of simulated spermatocytes N (30% of cells have one crossover, true f = 0.15](/vault-assets/bv-08-nguyen-phan-giam-phan-va-bai-tap-giao-4-en-36f1c2ba.webp)

*Figure 5. Estimate $\hat f$ versus the number of simulated spermatocytes $N$ (30% of cells have one crossover, true $f$ = 0.15; seed 7). The green band is ± 2 standard errors computed per cell.*

### 7.2. Chi-square test on a testcross dataset

A chi-square goodness-of-fit test compares observed frequencies with those expected under a hypothesis; how to read the p-value is covered in [Statistical hypothesis testing](/en/blog/kiem-dinh-gia-thiet-thong-ke-trong-nghien-cuu-sinh-hoc/). The Vietnamese Grade 12 biology textbook gives a *Drosophila* testcross dataset with four phenotype classes, 965 : 944 : 206 : 185, of which the last two are recombinant (Bộ GD&ĐT, n.d.-b). That gives $f = 391/2300 = 17\%$.

```python
import numpy as np
from scipy import stats

observed = np.array([965, 944, 206, 185])     # two parental classes, two recombinant classes
f = observed[2:].sum() / observed.sum()
print(round(f, 3))
print(stats.chisquare(observed))                                   # H0: 1:1:1:1
expected = observed.sum() * np.array([(1 - f) / 2, (1 - f) / 2, f / 2, f / 2])
print(stats.chisquare(observed, expected, ddof=1))                 # H0: linkage, f estimated from the data
```

Against the 1 : 1 : 1 : 1 ratio of independent assortment, $\chi^2 \approx 1003$ with 3 degrees of freedom, $p \approx 5 \times 10^{-217}$: independent assortment is rejected. Against a linkage model with $f = 0.17$ estimated from the same data, $\chi^2 \approx 1.36$ with 2 degrees of freedom, $p \approx 0.51$: the data fit.

### 7.3. The same tests in R

```r
set.seed(2026)
n <- 5; N <- 200000
m <- rbinom(N, size = n, prob = 0.5)          # number of dominant alleles in each gamete
obs <- table(factor(m, levels = 0:n))
round(obs / N, 4)
chisq.test(obs, p = dbinom(0:n, n, 0.5))
testcross <- c(965, 944, 206, 185)
chisq.test(testcross, p = rep(1/4, 4))$p.value
```

In R 4.4.3 (R Core Team, 2025), the code gives $p \approx 0.37$ for the simulated data (different from the Python version because the random number generators differ) and $p \approx 5 \times 10^{-217}$ for the testcross data; the conclusions are the same.

## 8. Common traps and a table of assumptions

Mistakes in gamete problems usually fall into four groups: counting at the wrong level, using independent-assortment formulas for linked genes, taking the proportion of cells with a crossover as $f$, and forgetting conditions such as "both parents" or "complete linkage." Table 2 collects the assumptions so you can check them before plugging in numbers.

**Table 2. Formulas, what they count, and their assumptions**

| Formula | What it counts | Assumption | When it fails |
|---|---|---|---|
| $a \cdot 2^k$, $a \cdot 2n(2^k-1)$ | cells and chromosomes after $k$ mitoses | every cell divides, none die | some cells die or stop dividing |
| $C_n^m(1/2)^n$ | proportion of gametes with $m$ dominant alleles | $n$ genes on $n$ chromosome pairs, normal meiosis | linked genes |
| $f = y/(2x)$ | recombination frequency from cell counts | each cell has at most one crossover between the two loci | double crossovers |
| $2^k$, $4^k$, $6^k$, $8^k$ | maximum gamete types in an individual | enough heterozygous loci around the crossover points | the problem asks about one cell |
| $(n+1)\cdot 2^n$ | maximum gamete types | each cell crosses over in exactly one pair | crossovers in several pairs at once |
| 9/16, 3/8 | A-B-D- in F1 | complete linkage | $f > 0$ |
| $n(c+1)3^{n-1}$ | aneuploid genotypes | single aneuploidy, one two-allele gene per pair | multiple alleles, lethal genotypes |
| $C_m^x(3/4)^x(1/4)^{m-x}$ | zygotes mutant in $x$ pairs | both parents carry mutations in $m$ pairs | only one parent carries them |

## 9. Conclusion

Every formula in this article comes from one model: chromosomes replicate once before each division (once for the whole of meiosis), chromosome pairs segregate independently, and each crossover joins two of the four chromatids. The four counting rules applied to that model are enough. When you meet an unfamiliar problem, ask two questions before plugging in numbers: is it counting at the level of a cell, an individual, or a population, and which assumption from Table 2 is in play? When an assumption breaks, the formula breaks with it, and a few dozen lines of code tell you by how much. These tools come back in the series on [Mendel's laws](/en/blog/quy-luat-mendel/), gene interaction, and linkage.

## Frequently asked questions

**How do mitosis and meiosis differ?** Mitosis is one division that turns a 2n cell into two identical 2n cells. Meiosis is two divisions after a single round of chromosome replication, producing four n cells, with synapsis and crossing over in prophase I (section 1).

**In which phase does crossing over happen?** In prophase of meiosis I, when homologous chromosomes pair up (Bộ GD&ĐT, n.d.-a).

**What is a centimorgan?** The unit of distance on a genetic map: 1 cM corresponds to 1% recombination between two loci that are close enough (IGNOU, n.d.). Over larger distances you need a map function to convert (section 5.8).

**Why can't recombination frequency exceed 50%?** Each crossover involves only two of the four chromatids, and for any number of crossovers, each chromatid is recombinant with probability exactly 1/2 whenever there is at least one crossover (section 5.3).

## References

Berchowitz, L. E., & Copenhaver, G. P. (2010). Genetic interference: Don't stand so close to me. *Current Genomics, 11*(2), 91–102. https://doi.org/10.2174/138920210790886835

Bộ Giáo dục và Đào tạo [Ministry of Education and Training]. (n.d.-a). *Sinh học 10* [Biology 10] (N. T. Đạt, Ed.-in-Chief; P. V. Lập, Ed.; 8th reprint; Lesson 18: The cell cycle and mitosis; Lesson 19: Meiosis). Vietnam Education Publishing House.

Bộ Giáo dục và Đào tạo [Ministry of Education and Training]. (n.d.-b). *Sinh học 12* [Biology 12] (N. T. Đạt, Ed.-in-Chief; P. V. Lập, Ed.; 6th reprint; Lesson 6: Numerical chromosome mutations; Lesson 11: Linkage and recombination). Vietnam Education Publishing House.

Creighton, H. B., & McClintock, B. (1931). A correlation of cytological and genetical crossing-over in *Zea mays*. *Proceedings of the National Academy of Sciences, 17*(8), 492–497. https://doi.org/10.1073/pnas.17.8.492

Feller, W. (1968). *An introduction to probability theory and its applications* (Vol. 1). Wiley.

Haldane, J. B. S. (2022). The combination of linkage values, and the calculation of distances between the loci of linked factors. In *Selected genetic papers of J.B.S. Haldane* (pp. 385–395). Routledge. https://doi.org/10.4324/9781315768694-37 (Original work published 1919)

Harris, C. R., Millman, K. J., van der Walt, S. J., Gommers, R., Virtanen, P., Cournapeau, D., Wieser, E., Taylor, J., Berg, S., Smith, N. J., Kern, R., Picus, M., Hoyer, S., van Kerkwijk, M. H., Brett, M., Haldane, A., Fernández del Río, J., Wiebe, M., Peterson, P., … Oliphant, T. E. (2020). Array programming with NumPy. *Nature, 585*(7825), 357–362. https://doi.org/10.1038/s41586-020-2649-2

Hassold, T., & Hunt, P. (2001). To err (meiotically) is human: The genesis of human aneuploidy. *Nature Reviews Genetics, 2*(4), 280–291. https://doi.org/10.1038/35066065

Hunt, P. A., & Hassold, T. J. (2002). Sex matters in meiosis. *Science, 296*(5576), 2181–2183. https://doi.org/10.1126/science.1071907

Indira Gandhi National Open University. (n.d.). *BBCCT-121: Concepts in genetics* (Block 2: Gene mapping; Unit 6: Linkage, crossing over and mapping techniques).

Jones, G. H., & Franklin, F. C. H. (2006). Meiotic crossing-over: Obligation and interference. *Cell, 126*(2), 246–248. https://doi.org/10.1016/j.cell.2006.07.010

Kosambi, D. D. (1943). The estimation of map distances from recombination values. *Annals of Eugenics, 12*(1), 172–175. https://doi.org/10.1111/j.1469-1809.1943.tb02321.x

Metropolis, N., & Ulam, S. (1949). The Monte Carlo method. *Journal of the American Statistical Association, 44*(247), 335–341. https://doi.org/10.1080/01621459.1949.10483310

Morgan, T. H. (1911). Random segregation versus coupling in Mendelian inheritance. *Science, 34*(873), 384. https://doi.org/10.1126/science.34.873.384

Muller, H. J. (1916). The mechanism of crossing-over. *The American Naturalist, 50*(592), 193–221. https://doi.org/10.1086/279534

Nagaoka, S. I., Hassold, T. J., & Hunt, P. A. (2012). Human aneuploidy: Mechanisms and new insights into an age-old problem. *Nature Reviews Genetics, 13*(7), 493–504. https://doi.org/10.1038/nrg3245

Otto, S. P., & Payseur, B. A. (2019). Crossover interference: Shedding light on the evolution of recombination. *Annual Review of Genetics, 53*, 19–44. https://doi.org/10.1146/annurev-genet-040119-093957

Petronczki, M., Siomos, M. F., & Nasmyth, K. (2003). Un ménage à quatre: The molecular biology of chromosome segregation in meiosis. *Cell, 112*(4), 423–440. https://doi.org/10.1016/S0092-8674(03)00083-7

R Core Team. (2025). *R: A language and environment for statistical computing* (Version 4.4.3). R Foundation for Statistical Computing. https://www.R-project.org/

Sturtevant, A. H. (1913). The linear arrangement of six sex-linked factors in *Drosophila*, as shown by their mode of association. *Journal of Experimental Zoology, 14*(1), 43–59. https://doi.org/10.1002/jez.1400140104
