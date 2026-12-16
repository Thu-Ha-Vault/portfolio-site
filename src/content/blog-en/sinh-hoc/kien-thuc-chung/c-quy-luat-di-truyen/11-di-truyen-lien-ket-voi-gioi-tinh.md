---
title: 'Sex-linked inheritance: white-eyed flies, XY and ZW, and real Y-linked genes'
type: article
tags:
  - article
  - biology
  - genetics
  - sex-linkage
  - sex-determination
section: Sinh học
folder: Sinh học / Kiến thức chung / C - Quy luật di truyền
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Sinh học/BV - 11 - Di truyền liên kết với
  giới tính (EN).md
url: /en/blog/di-truyen-lien-ket-voi-gioi-tinh/
topic: biology
updated: '2026-12-05'
date: '2026-12-05'
status: draft
order: 11
lang: en
translationUrl: /blog/di-truyen-lien-ket-voi-gioi-tinh/
translationTitle: 'Di truyền liên kết với giới tính: ruồi mắt trắng, XY và ZW, gen trên Y'
description: >-
  Sex-linked inheritance explained: Morgan's white-eyed flies, XY, ZW, X0 and
  temperature systems, real Y-linked genes, chick and silkworm sexing, with
  code.
isIndex: false
---
Sex linkage is what happens when a trait is inherited differently in the two sexes because the gene behind it sits on a sex chromosome: X and Y in humans and fruit flies, Z and W in birds and butterflies. The easiest sign to spot is that a cross and its reciprocal give different results. When Thomas Hunt Morgan crossed red-eyed females with a white-eyed male in 1910, the F2 had 2,459 red-eyed females, 1,011 red-eyed males, 782 white-eyed males and not a single white-eyed female (Morgan, 1910). In humans, a recessive gene on the X passes "crisscross" from a maternal grandfather through his daughter to her son, while a gene in the male-specific part of the Y passes straight from father to son. The textbook example of "hairy ears" as a Y-linked trait was ruled out by molecular evidence in 2004 (Lee et al., 2004). This article is written for advanced high-school biology students, students preparing for Vietnam's national high-school graduation exam, teachers and first-year undergraduates. It covers a sourced table of sex-determination systems, how sex linkage is used to sex chicks and silkworms, and proofs with code for the genotype-counting formulas.

<div class="callout callout-note">
<p class="callout-title">Quick summary</p>

- Reciprocal crosses give different results and the trait is unevenly split between the sexes → think of a gene on a sex chromosome.
- Genes on the X: crisscross inheritance, expressed more often in the sex with only one X. Genes in the male-specific region of the Y: father-to-son inheritance, found only in the XY sex.
- "Male XY, female XX" is only one of many systems: there are also XX/X0, ZW/ZZ, Z0/ZZ, haplodiploidy and temperature-dependent sex determination.
- A better example than "hairy ears": SRY and the other genes in the male-specific region of the Y.
- Number of genotypes with k alleles: k(k+3)/2 if the gene is only on X, k + 1 if only on Y, k(3k+1)/2 if it is in the X–Y homologous region.

</div>

## 1. Sex chromosomes, homologous and non-homologous regions

Sex chromosomes are the chromosomes that carry the genes that determine sex. They also carry plenty of other genes: the X holds many genes for ordinary traits, such as blood clotting and color vision (Ministry of Education and Training of Vietnam [Bộ GD&ĐT], n.d.). So "sex-linked" does not mean the trait is a sexual characteristic. It only means the gene sits on the same chromosome as the sex-determining gene and travels with that chromosome into the gametes.

In species with sex chromosomes, the diploid set 2n consists of (n − 1) pairs of autosomes plus one pair of sex chromosomes. Humans have 2n = 46: 22 pairs of autosomes plus an XX pair in females or an XY pair in males. The two X chromosomes of a woman match in shape and gene order, while the X and Y of a man differ sharply in size and content.

The Vietnamese grade-12 biology textbook divides the XY pair into a homologous region, where genes exist as allele pairs on both X and Y, and a non-homologous region, where genes are found only on the X or only on the Y (Bộ GD&ĐT, n.d.). Modern genetics names the two homologous stretches at the chromosome tips the pseudoautosomal regions (PAR), PAR1 and PAR2. Here X and Y pair and cross over during meiosis, so genes in the PARs are not strictly sex-linked and can "move" between X and Y (Mangs & Morris, 2007; Indira Gandhi National Open University [IGNOU], n.d.). The rest of the Y is the male-specific region of the Y (MSY), about 95% of its length. Skaletsky et al. (2003) found that the MSY contains 78 protein-coding genes, which together encode 27 distinct proteins.

![Regions of the human X and Y chromosomes, not to scale](/vault-assets/bv-11-di-truyen-lien-ket-voi-gioi-tinh-1-en-63e270e9.webp)
*Figure 1. Regions of the human X and Y chromosomes, not to scale. PAR1 and PAR2 are the homologous regions; the X-specific region and the MSY are non-homologous. Drawn from the descriptions in Skaletsky et al. (2003) and Mangs and Morris (2007).*

Not every species has sex chromosomes. Bees and ants determine sex by the number of chromosome sets; crocodilians and most turtles determine it by egg incubation temperature (IGNOU, n.d.). Among flowering plants, most species have bisexual flowers or carry both male and female flowers on one plant. Only about 15,600 species, or 5–6% of flowering plants, are dioecious, with separate male and female plants (Renner, 2014). A pair of sex chromosomes is shared by mammals and birds, then, but not by all living things.

## 2. Morgan's white-eyed fly experiment (1910)

### Background

In 1910, in a line of fruit flies (*Drosophila*) kept for many generations in Morgan's laboratory at Columbia University in New York, a white-eyed male turned up among the wild-type red-eyed flies. Morgan mated this male with red-eyed females and published the results in *Science* under the title "Sex limited inheritance in *Drosophila*" (Morgan, 1910). "Sex limited" was used loosely at the time; today the pattern he described is called X-linked inheritance.

### The cross and the reciprocal cross

In the first cross, the white-eyed male was mated with red-eyed females from the same line, his sisters. The F1 had 1,237 red-eyed flies, plus three white-eyed males. When the F1 were mated with each other, the F2 had 2,459 red-eyed females, 1,011 red-eyed males and 782 white-eyed males (Morgan, 1910). The red-to-white ratio is close to Mendel's 3 : 1. But every white-eyed fly was male.

White eyes are not tied to maleness, though. Morgan crossed the original white-eyed male with some of his F1 daughters and got 129 red-eyed females, 132 red-eyed males, 88 white-eyed females and 86 white-eyed males (Morgan, 1910). This is a white ♂ × F1 ♀ cross, not the reciprocal cross described below, but it shows that females can certainly have white eyes.

The reciprocal cross swaps the roles of the sexes: white-eyed females mated with red-eyed males. This time every F1 female had red eyes and every F1 male had white eyes. When the F1 were mated, the F2 fell into four classes in a 1 : 1 : 1 : 1 ratio: red-eyed females, white-eyed females, red-eyed males, white-eyed males (Bộ GD&ĐT, n.d.).

| | Cross: red ♀ × white ♂ | Reciprocal: white ♀ × red ♂ |
|---|---|---|
| Parental genotypes | $X^WX^W \times X^wY$ | $X^wX^w \times X^WY$ |
| F1 | 100% red-eyed ($X^WX^w$, $X^WY$) | ♀ 100% red ($X^WX^w$); ♂ 100% white ($X^wY$) |
| F2 | ♀: 100% red; ♂: 1/2 red, 1/2 white | ♀: 1/2 red, 1/2 white; ♂: 1/2 red, 1/2 white |
| Overall F2 ratio | 3 red : 1 white (white only in ♂) | 1 : 1 : 1 : 1 |

The table uses $X^W$ for the dominant red-eye allele and $X^w$ for the recessive white-eye allele; the Y does not carry this gene. To check the F2 of the reciprocal cross yourself, a 2 × 2 Punnett square is enough. The F1 female $X^WX^w$ makes two kinds of eggs, $X^W$ and $X^w$; the F1 male $X^wY$ makes two kinds of sperm, $X^w$ and Y. The four cells are $X^WX^w$ (red female), $X^wX^w$ (white female), $X^WY$ (red male) and $X^wY$ (white male), exactly 1 : 1 : 1 : 1.

<div class="callout callout-tip">
<p class="callout-title">Record ratios by sex</p>

The F1 of the reciprocal cross is all red-eyed females and all white-eyed males. For a sex-linked trait, always split the ratios by sex: the information about where the gene sits is in the difference between the sexes.

</div>

### Why the results put the gene on the X

Reciprocal crosses are a tool for telling hypotheses apart. For an autosomal gene, like the pea traits Mendel studied, swapping the parents' roles does not change the outcome (see [Mendel's laws](/en/blog/quy-luat-mendel/)). For a gene outside the nucleus, offspring resemble the mother regardless of the father (see [Extranuclear inheritance](/en/blog/di-truyen-ngoai-nhan-moi-truong-va-bien-di/)). Morgan's results fit neither. The offspring differed depending on the direction of the cross, but not simply along the maternal line, because in the reciprocal cross the F1 females had red eyes like their father.

The only hypothesis that explains every class is that the eye-color gene lies on the X and the Y has no matching allele. A male has only one X, so he has only one allele of this gene, a state called hemizygous. A recessive allele on a male's X is always expressed, because no dominant allele masks it. A female needs two recessive alleles to have white eyes.

### Where the real data depart from expectation

Under the X-linkage hypothesis, the F2 of the first cross should be 2 red females : 1 red male : 1 white male : 0 white females. The code below compares Morgan's counts with that expectation using a χ² test:

```python
import pandas as pd

# F2 of red-eyed ♀ × white-eyed ♂ (Morgan, 1910)
observed = pd.Series({"red-eyed ♀": 2459, "red-eyed ♂": 1011, "white-eyed ♂": 782, "white-eyed ♀": 0})
n = observed.sum()

# X-linkage hypothesis: F2 = 1/2 red ♀ : 1/4 red ♂ : 1/4 white ♂ : 0 white ♀
ratio = pd.Series({"red-eyed ♀": 0.5, "red-eyed ♂": 0.25, "white-eyed ♂": 0.25, "white-eyed ♀": 0.0})
expected = ratio * n

# χ² uses only the classes with expected count > 0
has_expected = expected > 0
chi2 = (((observed - expected) ** 2) / expected)[has_expected].sum()
print(pd.DataFrame({"observed": observed, "expected": expected.round(1)}))
print("n =", n, "| χ² =", round(chi2, 1), "| df = 2")
# Overall red : white ratio, ignoring sex
print("red : white =", round((2459 + 1011) / 782, 2), ": 1")
```

Result: n = 4,252, χ² = 129.0 with 2 degrees of freedom, and a red-to-white ratio of 4.44 : 1 rather than 3 : 1. In terms of numbers, the data depart clearly from expectation, mostly because of a shortage of white-eyed males (782 against 1,063 expected). Qualitatively, the hypothesis's most important prediction holds: not one white-eyed female among 4,252 flies. The shortfall in the mutant class is usually explained by the lower viability of mutant flies; that is a plausible explanation, not something the 1910 paper demonstrated.

![Observed F2 counts (Morgan, 1910) against the 2 : 1 : 1 : 0 expectation of the X-linkage hypothesis](/vault-assets/bv-11-di-truyen-lien-ket-voi-gioi-tinh-2-en-258d4c5c.webp)
*Figure 2. Observed F2 counts (Morgan, 1910) against the 2 : 1 : 1 : 0 expectation of the X-linkage hypothesis.*

### Crisscross inheritance in humans

A son gets his X from his mother and his Y from his father, while a daughter gets one X from each parent. A recessive allele on the X therefore follows a "crisscross" path: father to daughter, mother to son. In a pedigree, an X-linked recessive disorder such as hemophilia typically shows up in a maternal grandfather, "hides" in his heterozygous daughter, who looks unaffected, and reappears in her son (IGNOU, n.d.). An affected father does not pass the disorder to his sons. Pedigrees and human genetic disease are covered in more depth in [Human genetics](/en/blog/di-truyen-hoc-nguoi-va-di-truyen-y-hoc/).

The same logic answers the question "why are boys more prone to some disorders than girls?" A male needs to inherit only one recessive allele on his X to be affected; a female has to inherit two, one from each parent. If the frequency of the disease allele in the population is q, the frequency of affected males is roughly q and the frequency of affected females roughly $q^2$, which is far smaller when q is small.

When solving a problem or reading a pedigree, you can locate the gene with these steps:

1. Split the phenotype ratios by sex. If both sexes show the same ratios in every cross, the gene is most likely autosomal.
2. Compare the cross and its reciprocal. Different results that do not simply follow the mother point to a gene on a sex chromosome.
3. A trait found only in the XY sex and passed from a father to all his sons: think of a gene in the male-specific region of the Y.
4. A recessive trait seen mostly in the XY sex, where an affected father has carrier daughters and affected grandsons: think of a recessive gene on the X.
5. In birds, butterflies and silkworms, swap the roles of the sexes: the ZW female is the sex with "only one copy."

### Bridges and the "exceptional" flies

The reciprocal cross occasionally produced flies that broke the rule: white-eyed females and red-eyed males in the F1. Calvin Bridges, Morgan's student, explained these exceptions by non-disjunction, the failure of the female's two X chromosomes to separate during meiosis. An egg carrying both X's ($X^wX^w$) fertilized by a Y sperm gives a white-eyed XXY female; an egg with no X fertilized by an $X^W$ sperm gives a red-eyed X0 male. Bridges predicted these abnormal chromosome sets and checked them under the microscope. The match between the genetic prediction and the cytological observation is why his 1916 paper was titled "Non-disjunction as proof of the chromosome theory of heredity" (Bridges, 1916).

```mermaid
flowchart TB
    A["Cross white-eyed ♀ × red-eyed ♂"] --> B["Rare: white ♀ and red ♂ in F1"]
    B --> C["Hypothesis: the mother's two X's fail to separate"]
    C --> D["Prediction: ♀ is XXY, ♂ is X0"]
    D --> E["Examine chromosomes under the microscope"]
    E --> F["Prediction confirmed: the eye-color gene is on the X"]
```

The result also showed that in fruit flies the Y does not determine maleness: an X0 fly is still male and an XXY fly is still female. Sex in *Drosophila* is set by the ratio of X chromosomes to sets of autosomes (X : A) (IGNOU, n.d.). Humans differ: an XXY person is male and an X0 person is female, because the Y carries the gene that triggers testis development. These aneuploidies are discussed in [Chromosomal mutations](/en/blog/dot-bien-nhiem-sac-the/).

## 3. How many ways are there to become male or female?

Fruit flies and humans both have an XX/XY pair, yet they determine sex by different mechanisms. These two species are just two of many. Introductory textbooks often sum up sex determination in two lines: "male XY, female XX" and "female XY, male XX." The summary is easy to remember but hides most of the diversity. The Tree of Sex database, published in 2014, compiles sex-determination data for thousands of species, including 173 amphibians, 593 non-avian reptiles and 195 birds (Tree of Sex Consortium, 2014). The table below groups the main systems.

| System | Heterogametic sex | Groups, examples | Source |
|---|---|---|---|
| XX/XY | male (XY) | mammals, including humans; fruit flies; many amphibians; some lizards; some fish | IGNOU (n.d.); Hillis and Green (1990) |
| XX/X0 | male (one X) | grasshoppers | IGNOU (n.d.); Bộ GD&ĐT (n.d.) |
| ZW/ZZ | female (ZW) | birds; most butterflies and moths, including the silkworm; snakes; some lizards; some amphibians; some wild strawberries | Sahara et al. (2012); Tennessen et al. (2018) |
| Z0/ZZ | female (one Z) | some groups of butterflies and moths | Sahara et al. (2012) |
| Haplodiploidy | no sex chromosomes | bees, ants: males haploid, females diploid | IGNOU (n.d.) |
| Temperature-dependent (TSD) | no sex chromosomes | all crocodilians, most turtles, some lizards | IGNOU (n.d.); Bull (1980) |

### ZW is not "XY reversed"

In birds, butterflies and silkworms the female is the heterogametic sex, but calling this system "♀XY, ♂XX" is misleading. The Z and W of birds are not homologous to the X and Y of mammals; they evolved from different pairs of autosomes. The ZW/ZZ notation makes that clear.

In butterflies and moths (order Lepidoptera), most species have a WZ/ZZ system, but in some groups the female carries a single Z (Z0/ZZ) (Sahara et al., 2012). The domestic silkworm *Bombyx mori* belongs to the ZW group: sex is determined by the W chromosome (Sahara et al., 2012), and Kiuchi et al. (2014) found that the main trigger is a female-specific piRNA called Fem, produced from the W. So the silkworm is ZW, not Z0/ZZ: the female has a W, and the W is what makes her female.

### Amphibians: both XY and ZW in one class

The amphibians cannot be filed under a single system. Hillis and Green (1990) reconstructed the evolutionary history of heterogametic sex in amphibians and concluded that the ancestral state was most likely female heterogamety (ZW), with XY systems arising independently at least seven times. The clearest example is the Japanese frog *Rana rugosa*, which has populations with XY and populations with ZW within the same species (Nakamura, 2009).

### Reptiles: the most varied group

Reptiles have all three types: snakes are ZW; lizards include XY, ZW and TSD species; all crocodilians and most turtles determine sex by incubation temperature (IGNOU, n.d.; Bull, 1980). In TSD species, embryos have no differing sex chromosomes. The temperature during a sensitive period of incubation decides whether the embryo develops as male or female.

Textbooks distinguish three response patterns. Pattern Ia: low temperatures produce males, high temperatures produce females, as in many turtles. Pattern Ib: the reverse, cool for females and warm for males. Pattern II: females at both temperature extremes, males in between (IGNOU, n.d.).

![The three patterns of temperature-dependent sex determination, drawn from the description in IGNOU (n.d.)](/vault-assets/bv-11-di-truyen-lien-ket-voi-gioi-tinh-3-en-b2d200e7.webp)
*Figure 3. The three patterns of temperature-dependent sex determination, drawn from the description in IGNOU (n.d.); the curves are schematic, not measurements from any particular species.*

### Plants: the case of wild strawberries

Among the few dioecious plants, the strawberry genus *Fragaria* is one example. In some North American wild octoploid strawberries, sex follows a female-heterogametic (ZW) pattern, but the sex-determining region sits on three different chromosomes in different taxa, because a gene cassette has moved by repeated translocation (Tennessen et al., 2018). *Fragaria virginiana* is subdioecious: its populations contain female, male and hermaphrodite plants, and its sex chromosomes have been described as the earliest form of sex chromosome, with both female heterogamety and hermaphrodite heterogamety (Spigler et al., 2008). In strawberries, the sex-determining region does not even stay put on one chromosome.

### Why so many ways?

Bachtrog et al. (2014) concluded from their review that sex-determination mechanisms switch frequently over evolutionary time, even between closely related species. Sex chromosomes evolve from a pair of autosomes: once a gene on that pair becomes the sex-determining gene and the region around it stops crossing over, the chromosome found in only one sex (Y or W) gradually loses genes and degenerates (IGNOU, n.d.). The human Y, whose MSY has only 78 protein-coding genes left (Skaletsky et al., 2003), is the product of that process.

## 4. Genes on the Y and father-to-son inheritance: which examples hold up?

The evolutionary history of the Y in the previous section explains why Y-linked genes are rare: only a few dozen protein-coding genes remain, most of them tied to maleness. That is why every claim of "an ordinary trait caused by a gene on the Y" needs solid evidence.

### The principle

Genes in the non-homologous region of the Y exist only in the XY sex. A father passes his Y to all his sons and to none of his daughters, so a trait controlled by such a gene appears in every son of a carrier father, generation after generation, never skipping a generation and never appearing in females (IGNOU, n.d.; Bộ GD&ĐT, n.d.). This is holandric inheritance, the opposite of the crisscross pattern of X-linked genes.

### The "hairy ears" example has been ruled out

<div class="callout callout-warning">
<p class="callout-title">An example to replace</p>

Hairy ears (hairy pinnae) have long been given in textbooks as a trait caused by a gene on the Y (Bộ GD&ĐT, n.d.). Molecular evidence from 2004 shows the trait is not Y-linked (Lee et al., 2004).

</div>

The trait was once considered the only Y-linked trait in humans (Lee et al., 2004). As early as the mid-20th century, Curt Stern re-examined the question of complete Y-linkage in humans (Stern, 1957), and later he and his colleagues published new data specifically on hairy pinnae (Stern et al., 1964).

Lee et al. (2004) settled the question another way: instead of reading pedigrees, they read the Y chromosome itself. Every Y chromosome belongs to a branch (haplogroup) of the Y family tree, defined by point mutations that almost never reverse. If hairy ears were caused by a mutation on the Y, every man with the trait would have to carry a Y from the same branch. The result was the opposite: men with hairy ears in South India carried Y chromosomes from many different branches, and their haplogroup distribution did not differ from that of a control group from the same region without the trait. The authors concluded that the trait cannot be Y-linked in South Indians and is most likely not Y-linked in any population.

### Examples backed by evidence

The best example of a gene on the Y is SRY. Sinclair et al. (1990) found this gene in the sex-determining region of the human Y; its protein has a DNA-binding motif resembling the HMG protein family, and they proposed SRY as a candidate for the testis-determining factor (TDF). Current textbooks describe SRY as the gene that triggers testis differentiation in the embryo (IGNOU, n.d.).

Besides SRY, the MSY contains many genes needed for sperm production; mutations or deletions in these genes affect male fertility (IGNOU, n.d.). The figure of 78 protein-coding genes in the MSY comes from the sequencing study published in 2003 (Skaletsky et al., 2003).

## 5. Applications: early sexing of farm animals

The rules from sections 2 and 3 have direct uses in animal breeding. When a gene is known to sit on the Z or the W, breeders can tell the sex of young animals from their phenotype, without examining the gonads.

### The principle

When an easily visible trait is controlled by a gene on a sex chromosome, breeders can design a cross so that the trait differs between males and females right at hatching, or even at the egg stage (Bộ GD&ĐT, n.d.). The goal is early sorting so that each sex can be raised separately.

### Chickens: slow feathering and barring

Chickens use the ZW system: hens are ZW, roosters ZZ. The K locus on the Z controls the rate of feathering: the K allele is partially dominant over the k+ allele and makes the wing feathers grow slowly at hatch. Because the locus is on the Z, it is used to sex chicks at hatch (Elferink et al., 2008).

The cross follows directly from Z-linked inheritance: a fast-feathering rooster ($Z^{k+}Z^{k+}$) × a slow-feathering hen ($Z^KW$). Male chicks receive a Z from the father and a Z from the mother, so they are $Z^KZ^{k+}$ and feather slowly. Female chicks receive a Z from the father and the W from the mother, so they are $Z^{k+}W$ and feather quickly. This is Morgan's reciprocal cross with the roles of the sexes reversed.

Elferink et al. (2008) identified the molecular basis of the K allele: a 176,324 bp tandem duplication that partially duplicates two genes, PRLR (the prolactin receptor) and SPEF2. From the junction of the duplication they developed a quantitative PCR test that tells homozygous from heterozygous slow-feathering roosters; the test classified 85.3% of birds correctly, left 14.7% unclassified and misclassified none.

A second trait is sex-linked barring, controlled by the CDKN2A/B locus on the Z (Hellström et al., 2010). Crossing a non-barred rooster with a barred hen gives barred male chicks and non-barred female chicks, by the same logic as above.

### Silkworms: sex-limited strains

In silkworms, breeders use sex-limited strains in which male and female eggs differ in color, so sex can be told apart at the embryo stage (Sakai et al., 2016). Some strains separate the sexes by cocoon color, which helps sort male and female pupae when producing seed eggs; the main drawback of these strains is low fecundity (Kasa et al., 2023). In principle, a marker that appears only in the ZW sex suggests that the corresponding gene sits on the W or travels with it. The economic reason usually given in the Vietnamese textbook is that male silkworms yield more silk (Bộ GD&ĐT, n.d.).

### Limits

These methods do not "adjust the sex ratio at will." They sort individuals after sex has already been decided at fertilization, then raise them separately or cull the unwanted sex. In egg-laying chickens, culling newly hatched male chicks is a major ethical issue for the industry, and methods for determining sex inside the egg (in ovo sexing) are being researched as a replacement (Gautron et al., 2021).

## 6. Counting genotypes: proofs and checks

Sex-linkage problems often ask "what is the maximum number of genotypes in the population?" The three formulas below answer that question; the most common mistake is forgetting that the two sexes must be counted separately.

### A gene only on the X

Suppose a gene has k alleles and sits in the non-homologous region of the X. The XX sex behaves like an autosomal gene: k homozygotes plus $C^2_k$ heterozygotes, for a total of $k(k+1)/2$. The XY sex has only one allele, so it has k genotypes. The total number of genotypes:

$$\frac{k(k+1)}{2} + k = \frac{k(k+3)}{2}$$

With k = 2: 3 genotypes in XX ($X^AX^A$, $X^AX^a$, $X^aX^a$) and 2 in XY, 5 in total (Trần, 2012).

### A gene only on the Y

The XY sex has k genotypes; the XX sex does not carry the gene and counts as one genotype. The total is $k + 1$.

### A gene in the X–Y homologous region

The XX sex still has $k(k+1)/2$ genotypes. The XY sex is different: the allele on the X and the allele on the Y occupy two distinct positions, so $X^AY^a$ and $X^aY^A$ are two different genotypes. The number of XY genotypes is the number of ordered pairs, $k^2$. Total:

$$\frac{k(k+1)}{2} + k^2 = \frac{k(3k+1)}{2}$$

If the X has k alleles and the Y has y alleles, the total is $k(k+1)/2 + ky$. The PARs cross over, so an allele can move between X and Y (Mangs & Morris, 2007), but the formula still holds because it counts possible genotypes, not their frequencies.

### Several genes on the X

When several genes sit on the X, let G be the number of distinct X chromosome types (the product of the allele counts of the genes). The XX sex has $G + C^2_G$ genotypes and the XY sex has G, for a total of $2G + C^2_G$ (Trần, 2012). Two genes with two alleles each: G = 4, total 8 + 6 = 14.

### Checking by enumeration

The code in the appendix enumerates every genotype for k = 1 to 5 and compares the counts with the formulas:

| k | X only: enumerated | k(k+3)/2 | Y only | k+1 | Homologous: enumerated | k(3k+1)/2 |
|---|---|---|---|---|---|---|
| 1 | 2 | 2 | 2 | 2 | 2 | 2 |
| 2 | 5 | 5 | 3 | 3 | 7 | 7 |
| 3 | 9 | 9 | 4 | 4 | 15 | 15 |
| 4 | 14 | 14 | 5 | 5 | 26 | 26 |
| 5 | 20 | 20 | 6 | 6 | 40 | 40 |

The same code checks the triploid formula $r(r+1)(r+2)/6$ and the tetraploid formula $r(r+1)(r+2)(r+3)/24$, which also match. Genotype frequencies in a randomly mating population are left to [Population genetics](/en/blog/di-truyen-hoc-quan-the/); recombination between genes on the X is left to [Linkage and recombination](/en/blog/lien-ket-gen-va-hoan-vi-gen/).

## Conclusion

The core of the topic is solid. A cross and its reciprocal give different results when the gene sits on a sex chromosome; a recessive gene on the X follows the crisscross path, and a gene in the male-specific region of the Y goes straight from father to son. Morgan's 1910 data are still the clearest example: 4,252 F2 flies and not one white-eyed female.

When you need examples, pick cases with modern evidence behind them. For birds, butterflies and silkworms, use the ZW/ZZ notation. For amphibians and reptiles, name the specific group, because a single class can contain XY, ZW and temperature-dependent systems. For genes on the Y, use SRY and the MSY genes. In animal breeding, the application is sorting young animals by sex after sex has been set at fertilization.

If you are studying for an exam, draw the 2 × 2 Punnett square for the reciprocal cross yourself, then run the appendix code with k = 3 and watch the three genotype-counting formulas match the enumeration.

The next article in the series moves from the fruit-fly X to genetic maps: Sturtevant (1913) used six sex-linked genes in *Drosophila* to arrange them along a line.

## Frequently asked questions

**How is sex-linked inheritance different from a sexual characteristic?** A sex-linked trait is controlled by a gene on a sex chromosome, like hemophilia or eye color in fruit flies; it occurs in both sexes, only with different frequencies and transmission patterns. The trait itself is not a male or female characteristic.

**Why doesn't a father with hemophilia pass it to his sons?** A son receives the Y from his father and the X from his mother. The disease allele on the father's X goes only to his daughters.

**Is hairy ears caused by a gene on the Y?** No. Y-chromosome haplogroup analysis showed that men with the trait carry Y chromosomes from many different branches, no different from a control group (Lee et al., 2004).

**Do chickens and other birds have X and Y chromosomes?** No. Birds use the ZW/ZZ system: hens are ZW, roosters ZZ. Crisscross inheritance still applies, but the roles of the sexes are reversed compared with humans.

## Appendix: genotype enumeration code

The code uses `itertools` to enumerate genotypes and `pandas` to print the table. The XX sex is counted with combinations with replacement (unordered pairs), and the XY sex in the homologous region with a Cartesian product (ordered pairs). Run with Python 3 and pandas; the output matches the table in section 6.

```python
from itertools import combinations_with_replacement, product
import pandas as pd

def count_genotypes(k):
    alleles = range(k)
    # XX sex: unordered pairs (A1A2 = A2A1), same as an autosomal gene
    xx = len(list(combinations_with_replacement(alleles, 2)))
    # X-only gene: the XY sex carries 1 allele
    x_only = xx + k
    # Y-only gene: XX carries no copy (1 genotype), XY has k genotypes
    y_only = 1 + k
    # Homologous region: XY is an ORDERED pair (allele on X, allele on Y)
    xy_homologous = len(list(product(alleles, alleles)))
    homologous = xx + xy_homologous
    # Triploid, tetraploid: combinations with replacement of size 3 and 4
    triploid = len(list(combinations_with_replacement(alleles, 3)))
    tetraploid = len(list(combinations_with_replacement(alleles, 4)))
    return x_only, y_only, homologous, triploid, tetraploid

rows = []
for k in range(1, 6):
    cx, cy, hom, t3, t4 = count_genotypes(k)
    rows.append({
        "k": k,
        "X only (enumerated)": cx, "k(k+3)/2": k * (k + 3) // 2,
        "Y only (enumerated)": cy, "k+1": k + 1,
        "homologous (enumerated)": hom, "k(3k+1)/2": k * (3 * k + 1) // 2,
        "triploid": t3, "r(r+1)(r+2)/6": k * (k + 1) * (k + 2) // 6,
        "tetraploid": t4, "r(r+1)(r+2)(r+3)/24": k * (k + 1) * (k + 2) * (k + 3) // 24,
    })
table = pd.DataFrame(rows)
print(table.to_string(index=False))
```

## References

Bachtrog, D., Mank, J. E., Peichel, C. L., Kirkpatrick, M., Otto, S. P., Ashman, T.-L., Hahn, M. W., Kitano, J., Mayrose, I., Ming, R., Perrin, N., Ross, L., Valenzuela, N., Vamosi, J. C., & The Tree of Sex Consortium. (2014). Sex determination: Why so many ways of doing it? *PLoS Biology, 12*(7), e1001899. https://doi.org/10.1371/journal.pbio.1001899

Bộ Giáo dục và Đào tạo. (n.d.). *Sinh học 12* [Biology 12] (Bài 12: Di truyền liên kết với giới tính và di truyền ngoài nhân [Lesson 12: Sex-linked and extranuclear inheritance]). NXB Giáo dục Việt Nam.

Bridges, C. B. (1916). Non-disjunction as proof of the chromosome theory of heredity. *Genetics, 1*(1), 1–52. https://doi.org/10.1093/genetics/1.1.1

Bull, J. J. (1980). Sex determination in reptiles. *The Quarterly Review of Biology, 55*(1), 3–21. https://doi.org/10.1086/411613

Elferink, M. G., Vallée, A. A. A., Jungerius, A. P., Crooijmans, R. P. M. A., & Groenen, M. A. M. (2008). Partial duplication of the PRLR and SPEF2 genes at the late feathering locus in chicken. *BMC Genomics, 9*, 391. https://doi.org/10.1186/1471-2164-9-391

Gautron, J., Réhault-Godbert, S., Van de Braak, T. G. H., & Dunn, I. C. (2021). Review: What are the challenges facing the table egg industry in the next decades and what can be done to address them? *Animal, 15*(Suppl. 1), 100282. https://doi.org/10.1016/j.animal.2021.100282

Hellström, A. R., Sundström, E., Gunnarsson, U., Bed'Hom, B., Tixier-Boichard, M., Honaker, C. F., Sahlqvist, A.-S., Jensen, P., Kämpe, O., Siegel, P. B., Kerje, S., & Andersson, L. (2010). Sex-linked barring in chickens is controlled by the CDKN2A/B tumour suppressor locus. *Pigment Cell & Melanoma Research, 23*(4), 521–530. https://doi.org/10.1111/j.1755-148X.2010.00700.x

Hillis, D. M., & Green, D. M. (1990). Evolutionary changes of heterogametic sex in the phylogenetic history of amphibians. *Journal of Evolutionary Biology, 3*(1–2), 49–64. https://doi.org/10.1046/j.1420-9101.1990.3010049.x

Indira Gandhi National Open University. (n.d.). *BBCCT-121 Concepts in genetics, Block 3: Genetic basis of development and sex determination* (Unit 7: Sex determination; Unit 9: Human pedigree analysis). IGNOU.

Kasa, M., Jolapuram, S., Lima, A., Didugu, B. G. L., Poosapati, J. R., & Mamillapalli, A. (2023). Bivoltine cocoon color sex-limited breeds of *Bombyx mori* (Lepidoptera: Bombycidae) show enhanced economic performance and fecundity following spermidine supplementation. *Journal of Economic Entomology, 116*(5), 1679–1688. https://doi.org/10.1093/jee/toad126

Kiuchi, T., Koga, H., Kawamoto, M., Shoji, K., Sakai, H., Arai, Y., Ishihara, G., Kawaoka, S., Sugano, S., Shimada, T., Suzuki, Y., Suzuki, M. G., & Katsuma, S. (2014). A single female-specific piRNA is the primary determiner of sex in the silkworm. *Nature, 509*(7502), 633–636. https://doi.org/10.1038/nature13315

Lee, A. C., Kamalam, A., Adams, S. M., & Jobling, M. A. (2004). Molecular evidence for absence of Y-linkage of the Hairy Ears trait. *European Journal of Human Genetics, 12*(12), 1077–1079. https://doi.org/10.1038/sj.ejhg.5201271

Mangs, A. H., & Morris, B. J. (2007). The human pseudoautosomal region (PAR): Origin, function and future. *Current Genomics, 8*(2), 129–136. https://doi.org/10.2174/138920207780368141

Morgan, T. H. (1910). Sex limited inheritance in *Drosophila*. *Science, 32*(812), 120–122. https://doi.org/10.1126/science.32.812.120

Nakamura, M. (2009). Sex determination in amphibians. *Seminars in Cell & Developmental Biology, 20*(3), 271–282. https://doi.org/10.1016/j.semcdb.2008.10.003

Renner, S. S. (2014). The relative and absolute frequencies of angiosperm sexual systems: Dioecy, monoecy, gynodioecy, and an updated online database. *American Journal of Botany, 101*(10), 1588–1596. https://doi.org/10.3732/ajb.1400196

Sahara, K., Yoshido, A., & Traut, W. (2012). Sex chromosome evolution in moths and butterflies. *Chromosome Research, 20*(1), 83–94. https://doi.org/10.1007/s10577-011-9262-z

Sakai, H., Kirino, Y., Katsuma, S., Aoki, F., & Suzuki, M. G. (2016). Morphological and histomorphological structures of testes and ovaries in early developmental stages of the silkworm, *Bombyx mori*. *Journal of Insect Biotechnology and Sericology, 85*(1), 15–20. https://doi.org/10.11416/jibs.85.1_015

Sinclair, A. H., Berta, P., Palmer, M. S., Hawkins, J. R., Griffiths, B. L., Smith, M. J., Foster, J. W., Frischauf, A.-M., Lovell-Badge, R., & Goodfellow, P. N. (1990). A gene from the human sex-determining region encodes a protein with homology to a conserved DNA-binding motif. *Nature, 346*(6281), 240–244. https://doi.org/10.1038/346240a0

Skaletsky, H., Kuroda-Kawaguchi, T., Minx, P. J., Cordum, H. S., Hillier, L., Brown, L. G., Repping, S., Pyntikova, T., Ali, J., Bieri, T., Chinwalla, A., Delehaunty, A., Delehaunty, K., Du, H., Fewell, G., Fulton, L., Fulton, R., Graves, T., Hou, S.-F., … Page, D. C. (2003). The male-specific region of the human Y chromosome is a mosaic of discrete sequence classes. *Nature, 423*(6942), 825–837. https://doi.org/10.1038/nature01722

Spigler, R. B., Lewers, K. S., Main, D. S., & Ashman, T.-L. (2008). Genetic mapping of sex determination in a wild strawberry, *Fragaria virginiana*, reveals earliest form of sex chromosome. *Heredity, 101*(6), 507–517. https://doi.org/10.1038/hdy.2008.100

Stern, C. (1957). The problem of complete Y-linkage in man. *American Journal of Human Genetics, 9*(3), 147–166. https://pubmed.ncbi.nlm.nih.gov/13469791/

Stern, C., Centerwall, W. R., & Sarkar, S. S. (1964). New data on the problem of Y-linkage of hairy pinnae. *American Journal of Human Genetics, 16*(4), 455–471. https://pubmed.ncbi.nlm.nih.gov/14250426/

Sturtevant, A. H. (1913). The linear arrangement of six sex-linked factors in *Drosophila*, as shown by their mode of association. *Journal of Experimental Zoology, 14*(1), 43–59. https://doi.org/10.1002/jez.1400140104

Tennessen, J. A., Wei, N., Straub, S. C. K., Govindarajulu, R., Liston, A., & Ashman, T.-L. (2018). Repeated translocation of a gene cassette drives sex-chromosome turnover in strawberries. *PLOS Biology, 16*(8), e2006062. https://doi.org/10.1371/journal.pbio.2006062

Trần, T. T. X. (2012). *Một số công thức vận dụng giải bài tập di truyền* [Formulas for solving genetics problems] [Teaching innovation report]. Trường THPT chuyên Lê Hồng Phong.

Tree of Sex Consortium. (2014). Tree of Sex: A database of sexual systems. *Scientific Data, 1*, 140015. https://doi.org/10.1038/sdata.2014.15
