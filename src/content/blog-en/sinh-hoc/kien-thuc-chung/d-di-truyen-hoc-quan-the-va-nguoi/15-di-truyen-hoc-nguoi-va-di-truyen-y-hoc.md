---
title: 'Human and Medical Genetics: Pedigrees, Twins, Syndromes and Gene Therapy'
type: article
tags:
  - article
  - biology
  - human-genetics
  - medical-genetics
  - evidence-based-review
section: Sinh học
folder: Sinh học / Kiến thức chung / D - Di truyền học quần thể và người
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Sinh học/BV - 15 - Di truyền học người và
  di truyền y học (EN).md
url: /en/blog/di-truyen-hoc-nguoi-va-di-truyen-y-hoc/
topic: biology
updated: '2026-12-06'
date: '2026-12-06'
status: draft
order: 15
lang: en
translationUrl: /blog/di-truyen-hoc-nguoi-va-di-truyen-y-hoc/
translationTitle: >-
  Di truyền học người và di truyền y học: phả hệ, trẻ đồng sinh, hội chứng và
  liệu pháp gen
description: >-
  Pedigree probabilities (1/3 AA : 2/3 Aa), twin studies and heritability,
  chromosome syndromes, single-gene disease, inherited cancer and gene therapy.
isIndex: false
---
Human genetics studies inheritance in people through three main groups of methods: pedigrees, twin studies, and cellular and molecular analysis; medical genetics uses those methods to find the mechanisms of inherited disease and to diagnose, prevent and treat it. Pooled across 50 years of twin research, the average heritability of human traits is 49% (Polderman et al., 2015), so almost no trait is purely "genetic" or purely "environmental." Several classic textbook examples have been revised: hairy ears are not Y-linked (Lee et al., 2004), sickle cell disease is autosomal recessive, and gene therapy has passed phase 3 trials (Russell et al., 2017; Frangoul et al., 2024). This review is written for advanced high school biology students, undergraduates in biology, medicine and pharmacy, and high school teachers, with Python code that checks pedigree probabilities and quick-reference tables.

<div class="callout callout-note">
<p class="callout-title">Key points</p>

- **Pedigrees**: drawn with standard NSGC symbols; the probability sequence 1/3 AA : 2/3 Aa → 2/5 : 3/5 → 1/2 : 1/2 follows from conditional probability.
- **Twin studies** estimate heritability, a population parameter; adult height has a heritability of 0.87–0.93 in men (Silventoinen et al., 2003).
- **The Y chromosome**: no morphological trait in humans has been shown to be Y-linked; syndactyly type 1 is autosomal dominant.
- **Disease and therapy**: sickle cell disease is autosomal recessive; chronic myeloid leukemia is tied to the t(9;22) translocation; gene addition and gene editing both have phase 3 results.

</div>

## 1. What human genetics is and how it is studied

Human genetics asks how traits and diseases pass from one generation of people to the next. Unlike fruit flies or pea plants, people cannot be crossed on purpose; a generation lasts twenty to thirty years, and each family has only a few children. So the field has to reason indirectly from data that already exist.

| Method group | Question it answers | Main limitation |
|---|---|---|
| Pedigree analysis | Dominant or recessive; autosomal or sex-linked | Small families, few generations, easily skewed by chance |
| Twin studies | How much of a trait's variation in a population is tied to genetic differences | Rests on assumptions about the twins' shared environment |
| Cellular and molecular methods | The specific karyotype, gene or protein behind a disease | Needs a laboratory, but gives the most direct evidence |

The three groups complement each other: pedigrees suggest hypotheses, and molecular data test them (Section 4 has a clear example). Medical genetics is the applied side: finding the mechanisms of inherited disease, diagnosing it, counseling families, preventing it and treating it. Chromosome banding and karyotypes are covered in [the article on chromosome banding, karyotypes and hemoglobin](/en/blog/di-truyen-te-bao-nguoi-bang-nst-karyotype-va-hemoglobin/).

## 2. Pedigree analysis: symbols, inference and probability

Pedigree analysis follows a trait through several generations of one family to learn whether it is dominant or recessive, caused by one gene or many, and carried on an autosome or a sex chromosome.

### 2.1. Standard symbols

Pedigree symbols follow an international standard recommended by the National Society of Genetic Counselors (NSGC) since 1995. A 2008 review concluded that it is the only consistently recognized standard for recording family history (Bennett et al., 2008). The 2022 update added no new symbols; it clarified how to record sex assigned at birth and gender identity and adjusted how carriers are shown. If you draw clinical pedigrees, check that version directly (Bennett et al., 2022).

![Basic pedigree symbols and a sample pedigree, drawn after University of Iowa (n.d.) based on NSGC recommendations](/vault-assets/bv-15-di-truyen-hoc-nguoi-va-di-truyen-y-ho-1-en-4073898f.webp)
*Figure 1. Basic pedigree symbols and a sample pedigree, drawn after University of Iowa (n.d.) based on NSGC recommendations.*

Two details are easy to forget: monozygotic twins get an extra horizontal bar joining their two branches, and the proband, the first affected person who brings the family to medical attention, is marked with an arrow (University of Iowa, n.d.). Generations are numbered with Roman numerals and individuals with Arabic numerals from left to right, so "II-2" is the second person in the second generation.

### 2.2. Inferring the mode of inheritance

For a disease caused by one gene with two alleles, three inferences are certain:

1. **Two unaffected parents have an affected child** → the disease allele is recessive. If it were dominant, at least one parent would carry it and show the disease.
2. **A recessive disease, an affected daughter and an unaffected father** → the gene is autosomal. If it were on the X, the daughter would be $X^aX^a$ and would have received one $X^a$ from her father; with only one X, he would be $X^aY$ and affected.
3. **A mother with a recessive disease has an unaffected son** → the gene is autosomal. If it were on the X, an $X^aX^a$ mother could only pass on $X^a$, and her son would be $X^aY$.

All three follow from how X-linked inheritance works (see [the article on sex-linked inheritance](/en/blog/di-truyen-lien-ket-voi-gioi-tinh/)). The reverse does not hold: an affected daughter with an affected father fits both an X-linked and an autosomal gene.

The rule of thumb "a recessive trait seen mostly in males is X-linked" is only a **hint**, because a real pedigree has just a few affected people. Suppose the disease is autosomal recessive, so each affected person is male with probability 1/2. With four affected people, what is the probability that at least three are male?

```python
from math import comb

# Autosomal recessive disease: each affected person is male with probability 1/2
n = 4                                   # number of affected people in the pedigree
for k in range(n + 1):
    p = comb(n, k) * 0.5 ** n
    print(f"{k}/{n} affected are male: {p:.4f}")
p_at_least_3 = sum(comb(n, k) for k in (3, 4)) * 0.5 ** n
print(f"P(at least 3/4 male) = {p_at_least_3:.4f}")
# ... 4/4 affected are male: 0.0625
# P(at least 3/4 male) = 0.3125
```

Nearly a third of four-patient pedigrees with an autosomal gene still "look" male-biased. A firmer conclusion requires pooling many families and testing segregation ratios (see [the article on statistical hypothesis testing](/en/blog/kiem-dinh-gia-thiet-thong-ke-trong-nghien-cuu-sinh-hoc/)). Within a single pedigree, only the three certain inferences above are reliable.

Put together, a pedigree problem can be solved in four steps:

```mermaid
flowchart TB
    A["Step 1. Dominant or recessive?<br/>Find parents with the same phenotype<br/>who have a child with a different one"] --> B["Step 2. Assign alleles<br/>A: normal, a: disease (if recessive)"]
    B --> C["Step 3. Autosomal or X-linked?<br/>Use the three certain rules;<br/>treat male excess as a hint only"]
    C --> D["Step 4. Each person's genotype<br/>Start from recessive phenotypes,<br/>work up to parents and down to children"]
    D --> E["Compute the probability<br/>for the person in question"]
```

### 2.3. Conditional probability in pedigree problems

The table below shows familiar results for pedigree problems with an autosomal gene. Here is how each row is derived.

| Father | Mother | Genotype probabilities of a child with the dominant phenotype |
|---|---|---|
| Aa | Aa | 1/3 AA : 2/3 Aa |
| Aa | 1/3 AA : 2/3 Aa | 2/5 AA : 3/5 Aa |
| 1/3 AA : 2/3 Aa | 1/3 AA : 2/3 Aa | 1/2 AA : 1/2 Aa |

**Row 1.** The cross Aa × Aa gives AA : Aa : aa = 1/4 : 1/2 : 1/4. Knowing that the child has the dominant phenotype rules out aa, so we divide by the probability of the dominant phenotype, 3/4. By Bayes' theorem:

$$P(AA \mid \text{dominant}) = \frac{P(AA)}{P(\text{dominant})} = \frac{1/4}{3/4} = \frac{1}{3}, \qquad P(Aa \mid \text{dominant}) = \frac{1/2}{3/4} = \frac{2}{3}$$

This is where people slip. The unaffected brother of someone with a recessive disease is a carrier with probability 2/3, not 1/2. The 1/2 figure is the probability that a child of *unknown phenotype* is Aa.

**Row 2.** The second parent is 1/3 AA : 2/3 Aa. The fastest route is through gamete frequencies: $A = 1/3 + (2/3)(1/2) = 2/3$, $a = 1/3$. The Aa parent gives A = a = 1/2. The children are AA = (1/2)(2/3) = 1/3; Aa = (1/2)(1/3) + (1/2)(2/3) = 1/2; aa = (1/2)(1/3) = 1/6. The probability of the dominant phenotype is 1 − 1/6 = 5/6, so:

$$P(AA \mid \text{dominant}) = \frac{1/3}{5/6} = \frac{2}{5}, \qquad P(Aa \mid \text{dominant}) = \frac{1/2}{5/6} = \frac{3}{5}$$

**Row 3.** Each parent gives A = 2/3, a = 1/3. The children are AA = 4/9, Aa = 2 × (2/3)(1/3) = 4/9, aa = 1/9. Dividing by 8/9 gives AA = Aa = 1/2.

The general rule: work out the offspring genotype frequencies, drop the genotypes that contradict what you know, and divide by what remains. The code below checks all three rows with exact fractions; the basics of Bayes' theorem are in [the article on probability](/en/blog/probability-biology/).

```python
from fractions import Fraction as F

def gametes(p_AA, p_Aa):
    """Frequencies of A and a gametes for a person with genotype probabilities (AA, Aa)."""
    A = p_AA + p_Aa * F(1, 2)
    return A, 1 - A

def child_dominant(father, mother):
    """father, mother: (P(AA), P(Aa)). Returns P(AA | dominant), P(Aa | dominant), P(dominant)."""
    A1, a1 = gametes(*father)
    A2, a2 = gametes(*mother)
    AA, Aa, aa = A1 * A2, A1 * a2 + a1 * A2, a1 * a2
    dom = AA + Aa
    return AA / dom, Aa / dom, dom

Aa = (F(0), F(1))               # known heterozygote
maybe = (F(1, 3), F(2, 3))      # 1/3 AA : 2/3 Aa
for name, father, mother in [("Aa x Aa", Aa, Aa),
                             ("Aa x (1/3 AA : 2/3 Aa)", Aa, maybe),
                             ("(1/3:2/3) x (1/3:2/3)", maybe, maybe)]:
    pAA, pAa, dom = child_dominant(father, mother)
    print(f"{name:26s} P(dom)={dom}  AA={pAA}  Aa={pAa}")
# Aa x Aa                    P(dom)=3/4  AA=1/3  Aa=2/3
# Aa x (1/3 AA : 2/3 Aa)     P(dom)=5/6  AA=2/5  Aa=3/5
# (1/3:2/3) x (1/3:2/3)      P(dom)=8/9  AA=1/2  Aa=1/2
```

![Genotype probabilities of a child with the dominant phenotype in three crosses, computed with the code above](/vault-assets/bv-15-di-truyen-hoc-nguoi-va-di-truyen-y-ho-2-en-8493d061.webp)
*Figure 2. Genotype probabilities of a child with the dominant phenotype in three crosses, computed with the code above.*

<div class="callout callout-warning">
<p class="callout-title">A common trap: several children of the same couple</p>

Worked example (our own numbers): a husband and wife are both unaffected, and each has a sibling with the same autosomal recessive disease, so each is Aa with probability 2/3. What is the probability that **both of their first two children** are unaffected? The wrong approach computes it for one child, $1 - (4/9)(1/4) = 8/9$, then squares it to get 64/81 ≈ 0.790. That fails because the parents' genotypes are **shared** by every child. If the parents are not both Aa, no child can be affected; if both are Aa (probability 4/9), each child has a 3/4 chance of being unaffected. The right approach splits the cases by parental genotype: $5/9 + (4/9)(3/4)^2 = 29/36 \approx 0.806$.

</div>

```python
from fractions import Fraction as F

# Husband and wife both unaffected, each with an affected sibling (recessive disease)
p_both_Aa = F(2, 3) * F(2, 3)            # = 4/9

# Right: split by the parents' genotypes
right = (1 - p_both_Aa) * 1 + p_both_Aa * F(3, 4) ** 2
# Wrong: treat the two children as independent
p_one_child_unaffected = 1 - p_both_Aa * F(1, 4)   # = 8/9
wrong = p_one_child_unaffected ** 2

print("Right:", right, float(round(right, 4)))   # Right: 29/36 0.8056
print("Wrong:", wrong, float(round(wrong, 4)))   # Wrong: 64/81 0.7901
```

## 3. Twin studies: from "nature or nurture" to heritability

Height or blood pressure varies continuously and is shaped by many genes plus the environment; twin studies are the classic way to separate those two sources of variation.

### 3.1. Identical and fraternal twins

Monozygotic (MZ, identical) twins come from one zygote that splits into two embryos, so they share a sex and nearly identical genomes. Dizygotic (DZ, fraternal) twins come from two separately fertilized eggs; genetically they are as alike as ordinary siblings, sharing about half their alleles on average.

The word "nearly" matters. Sequencing Icelandic monozygotic twins together with their parents and children showed that the twins differ by an average of 5.2 mutations that arose early in embryonic development, and about 15% of pairs carry a substantial number of such mutations in only one twin (Jonsson et al., 2021). "Same genotype" is a good approximation, not an absolute.

### 3.2. What heritability is, and what it is not

Heritability ($h^2$) is the share of a trait's phenotypic variance **within a population** that is associated with genetic differences. Since Sewall Wright and Ronald Fisher, it has been defined as a **population parameter**, unitless, used to compare the relative roles of genes and environment (Visscher et al., 2008).

Both kinds of twin pairs are assumed to share their family environment to the same degree, so the extra similarity of MZ pairs is attributed to genetics. Falconer's classic formula (Falconer & Mackay, 1996):

$$h^2 = 2\,(r_{MZ} - r_{DZ}), \qquad c^2 = r_{MZ} - h^2, \qquad e^2 = 1 - r_{MZ}$$

where $c^2$ is the environment the twins share (family, childhood diet) and $e^2$ is the environment unique to each twin, including measurement error. An example with made-up numbers:

```python
# Illustration of Falconer's formula with made-up numbers
r_MZ, r_DZ = 0.80, 0.45                 # within-pair correlation, MZ / DZ twins
h2 = 2 * (r_MZ - r_DZ)                  # estimated heritability
c2 = r_MZ - h2                          # shared environment
e2 = 1 - r_MZ                           # unique environment (incl. measurement error)
print(f"h2 = {h2:.2f}, c2 = {c2:.2f}, e2 = {e2:.2f}")
# h2 = 0.70, c2 = 0.10, e2 = 0.20
```

Because $h^2$ is a population parameter, three consequences are easy to get wrong:

- **It does not apply to one person.** A heritability of 0.8 for height does not mean 80% of your height is "genetic"; it describes *the differences between people* in the population studied.
- **It changes with population and environment**, for example between men and women (Section 3.3).
- **High does not mean unchangeable.** It says nothing about the average when the environment changes, which is the point of the norm of reaction in [the article on extranuclear inheritance, environment and variation](/en/blog/di-truyen-ngoai-nhan-moi-truong-va-bien-di/).

### 3.3. What fifty years of twin studies show

The largest meta-analysis on the subject pooled 17,804 traits from 2,748 twin publications spanning about 50 years. The mean heritability across all traits was 49%. For 69% of traits, twin resemblance fit a simple model in which similarity comes only from additive genetic variation (Polderman et al., 2015).

Height is a clear case. Silventoinen and colleagues analyzed 30,111 complete twin pairs in eight countries. The heritability of adult height in men was 0.87–0.93 and barely differed across countries; in women it was lower and more variable, 0.68–0.84 under a model with a shared-environment component (Silventoinen et al., 2003). Mean male height still ranged from 177 cm (Italy) to 184 cm (the Netherlands), with heights mostly self-reported (seven of the eight populations). The two findings do not conflict: heritability describes variation *within* each population, while differences *between* populations can be environmental.

![Heritability of height by sex in eight countries (Silventoinen et al., 2003), compared with the mean across all traits (Polderman et al., 2015)](/vault-assets/bv-15-di-truyen-hoc-nguoi-va-di-truyen-y-ho-3-en-31df233e.webp)
*Figure 3. Heritability of height by sex in eight countries (Silventoinen et al., 2003), compared with the mean across all traits (Polderman et al., 2015).*

Eye color, by contrast, used to be taught as a one-gene dominance series. A genome-wide association study (GWAS) of almost 195,000 people found 61 associated loci, 50 of them new; common variants explained 53.2% of the variation in eye color (Simcoe et al., 2021). Eye color is polygenic. The ABO blood group remains a good example of one gene with multiple alleles ([the article on Mendel's laws](/en/blog/quy-luat-mendel/)).

## 4. Is any trait really Y-linked?

The two examples usually given for Y-linked inheritance in humans are hairy ears and webbed toes. Neither holds up against current data.

### 4.1. Hairy ears

Hairy ears (long hair growing on the rim of the ear) became the textbook case because, in the pedigrees described, only men had them; Stern, Centerwall and Sarkar published new data on the "problem of Y-linkage" of this trait as early as 1964 (Stern et al., 1964). Most of the Y chromosome does not recombine with the X, so it passes intact from father to son, and accumulated mutations divide it into branches called haplogroups. If hairy ears were caused by a gene in that region, everyone with the trait would fall on one branch or a few closely related ones.

Lee and colleagues typed Y-chromosome haplotypes in South Indian men with hairy ears. Their haplotypes were scattered across **many branches** of the Y-chromosome tree, and the haplogroup distribution did not differ from controls. The authors concluded that the trait cannot be Y-linked in this population and is unlikely to be Y-linked in any population (Lee et al., 2004). What gets overturned here is the morphological example, not the role of the Y chromosome: its intact transmission down the paternal line is exactly what makes it a tool for testing the hypothesis.

### 4.2. Syndactyly type 1

Bosse and colleagues studied a large German family with syndactyly type 1, webbing between **fingers 3 and 4** and/or **toes 2 and 3**. The condition is **autosomal dominant**; linkage analysis placed the gene at **2q34–q36** with a maximum LOD score of 12.40 (Bosse et al., 2000), far above the usual threshold of 3.

So "webbing of toes 2–3, a Y-linked gene, males only" should be rewritten as "webbing of toes 2–3 and/or fingers 3–4, autosomal dominant, seen in both sexes."

## 5. Syndromes and inherited diseases: mechanisms and modes of inheritance

Inherited diseases in humans fall into chromosomal disorders (number or structure) and molecular disorders caused by gene mutations; Table 1 at the end of this section summarizes examples.

### 5.1. Abnormal chromosome number

Aneuploidy, an extra or missing chromosome, is the most commonly identified chromosome abnormality in humans, found in at least 5% of clinically recognized pregnancies. Most aneuploid fetuses die in utero, making aneuploidy the leading genetic cause of miscarriage; some survive to birth (Hassold & Hunt, 2001). The common mechanism is **nondisjunction** of a chromosome pair during meiosis, producing n+1 or n−1 gametes; meiosis is covered in [the article on chromosome mutations](/en/blog/dot-bien-nhiem-sac-the/).

Down syndrome occurs in about 1 in 700 newborns, mostly as free trisomy 21. The error usually happens during egg formation, sometimes during sperm formation, and the chance of having a child with Down syndrome rises with maternal age. A smaller number of cases result from part of chromosome 21 being translocated onto another chromosome (MedlinePlus Genetics, n.d.-c). Trisomy 13 (Patau syndrome) occurs in about 1 in 16,000 newborns and trisomy 18 (Edwards syndrome) in about 1 in 5,000 live births. Most cases of both are not inherited but arise from nondisjunction during egg or sperm formation (MedlinePlus Genetics, n.d.-l, n.d.-m).

Sex chromosome aneuploidies tend to be milder. Klinefelter syndrome (47,XXY) affects about 1 in 650 newborn boys and is the most common sex chromosome disorder (MedlinePlus Genetics, n.d.-f). Turner syndrome (45,X or one altered X) affects about 1 in 2,000 newborn girls and usually arises by chance during gamete formation or early fetal development (MedlinePlus Genetics, n.d.-i). Trisomy X (47,XXX) and 47,XYY each occur in about 1 in 1,000 newborns of the same sex; many people have no distinctive features, and only about 10% of women with trisomy X are estimated to be diagnosed (MedlinePlus Genetics, n.d.-a, n.d.-j). That is why the karyotype names are better than the old labels "superfemale" and "supermale," which wrongly suggest someone "superior."

### 5.2. Structural chromosome abnormalities

**Chronic myeloid leukemia (CML).** In 1973 Janet Rowley used quinacrine fluorescence and Giemsa staining to identify a consistent chromosome abnormality in CML cells (Rowley, 1973). Today it is described as a **reciprocal translocation** t(9;22)(q34;q11) between chromosomes 9 and 22. The shortened chromosome 22 is called the Philadelphia chromosome. The junction creates the BCR-ABL1 fusion gene, which encodes a constantly active tyrosine kinase that keeps cells proliferating, blocks differentiation and resists cell death (Kang et al., 2016).

So "leukemia caused by a deletion of chromosome 21" or "a deletion of 22" is wrong: chromosome 22 is shorter because it swapped segments with chromosome 9, and chromosome 21 is not involved. The der(22) karyotype is shown in [the article on chromosome banding and karyotypes](/en/blog/di-truyen-te-bao-nguoi-bang-nst-karyotype-va-hemoglobin/).

**DiGeorge syndrome.** The more precise name is 22q11.2 deletion syndrome, a **microdeletion** too small to see on a standard karyotype. It is the most common chromosomal microdeletion syndrome, estimated at about 1 in 1,000 fetuses, and most cases arise de novo rather than being inherited from a parent (McDonald-McGinn et al., 2015).

**Cri-du-chat syndrome.** Loss of the end of the short arm of chromosome 5 (5p−) gives affected infants a high-pitched cry like a cat's, along with developmental delay and a small head. Estimated frequency is 1 in 20,000 to 1 in 50,000 newborns. About 10% of cases are inherited from an unaffected parent who carries a balanced chromosome rearrangement (MedlinePlus Genetics, n.d.-b).

### 5.3. Single-gene disorders

**Sickle cell disease: recessive at the level of disease.** Sickle cell disease is caused by mutations in HBB, the gene for the β-globin subunit. Hemoglobin with mutant β-globin (HbS) polymerizes when oxygen is low, distorting red cells into a sickle shape. About 300,000 to 400,000 babies are born with the disease worldwide each year (Kato et al., 2018). It is inherited in an **autosomal recessive** pattern: both copies of the gene must carry a variant to cause disease, and the parents of an affected person usually each carry one copy without symptoms (MedlinePlus Genetics, n.d.-h).

The label "dominant" sticks to this disease because people look at the protein level: heterozygotes make both HbA and HbS, so the two alleles are codominant. At the level of disease, heterozygotes are usually not ill, so the disease allele is recessive. HbS is also the classic example of **pleiotropy**: one point mutation causes anemia, vascular occlusion and damage to many organs. The substitution mutation in HBB is covered in [the article on gene mutations](/en/blog/dot-bien-gen/).

**Phenylketonuria (PKU).** In 1934 Asbjørn Følling described urinary excretion of phenylpyruvic acid together with intellectual disability (Følling, 1934). PKU is now understood as a deficiency of phenylalanine hydroxylase (PAH): phenylalanine is not converted to tyrosine and builds up to levels toxic to the brain. It is autosomal recessive, affects about 1 in 10,000 newborns, and is caught early by newborn screening (van Spronsen et al., 2021). The first mass screening method was published by Guthrie and Susi in 1963 (Guthrie & Susi, 1963). Children diagnosed early and kept on a special diet develop nearly normally.

**Other recessive disorders.** Oculocutaneous albinism and galactosemia are both autosomal recessive (MedlinePlus Genetics, n.d.-d, n.d.-g). Hemophilia A is caused by variants in F8 and hemophilia B by variants in F9; both are **X-linked recessive**. In males a single mutated copy is enough to cause disease, and fathers do not pass X-linked traits to their sons (MedlinePlus Genetics, n.d.-e).

**Dominant disorders: don't lump different conditions together.** Achondroplasia is autosomal dominant; about 80% of affected people have unaffected parents and carry a new variant in FGFR3 (MedlinePlus Genetics, n.d.-k). Polydactyly and brachydactyly are separate groups with many types, and the mode of inheritance has to be looked up for each type.

### 5.4. Mitochondrial disorders

Mitochondrial DNA (mtDNA) is inherited through the mother, and a single cell can hold both mutant and normal mtDNA (heteroplasmy). In MERRF (myoclonic epilepsy with ragged-red fibers), Shoffner and colleagues found an A→G mutation at nucleotide 8344 in the mtDNA tRNA^Lys^ gene, heteroplasmic in three pedigrees (Shoffner et al., 1990). In MELAS, Goto and colleagues found an A→G mutation at position 3243 in the tRNA^Leu(UUR)^ gene in 26 of 31 unrelated patients and in none of 50 controls (Goto et al., 1990).

"Epilepsy is caused by a mitochondrial point mutation" is therefore true only of **some** forms with a mitochondrial cause, such as MERRF, not of epilepsy in general. The basis of maternal inheritance is covered in [the article on extranuclear inheritance](/en/blog/di-truyen-ngoai-nhan-moi-truong-va-bien-di/).

**Table 1. Selected human syndromes and inherited diseases**

| Syndrome / disease | Mechanism | Inheritance or origin | Frequency (where available) |
|---|---|---|---|
| Down | Trisomy 21 (47,+21); less often a translocation | Usually nondisjunction in the egg, sometimes in sperm | ~1 in 700 newborns |
| Patau / Edwards | Trisomy 13 / trisomy 18 | Usually nondisjunction during egg or sperm formation, not inherited | ~1 in 16,000 newborns / ~1 in 5,000 live births |
| Klinefelter | 47,XXY (male) | Nondisjunction in either parent | ~1 in 650 newborn boys |
| Turner | 45,X or one altered X (female) | Usually arises by chance during gamete formation or early fetal development, not inherited | ~1 in 2,000 newborn girls |
| Trisomy X | 47,XXX (female) | Nondisjunction | ~1 in 1,000 newborn girls |
| 47,XYY syndrome | 47,XYY (male) | Nondisjunction during sperm formation | ~1 in 1,000 newborn boys |
| Chronic myeloid leukemia | Reciprocal translocation t(9;22)(q34;q11), BCR-ABL1 gene | Somatic mutation | – |
| DiGeorge | 22q11.2 microdeletion | Mostly de novo | ~1 in 1,000 fetuses |
| Cri-du-chat | 5p− deletion | ~10% inherited from a parent carrying a rearrangement | 1 in 20,000–50,000 |
| Sickle cell disease | HBB mutation (HbS) | Autosomal recessive | 300,000–400,000 births/year |
| Phenylketonuria | PAH deficiency | Autosomal recessive | ~1 in 10,000 newborns |
| Oculocutaneous albinism, galactosemia | Mutations in enzyme genes | Autosomal recessive | – |
| Hemophilia A / B | F8 / F9 mutation | X-linked recessive | – |
| Achondroplasia | FGFR3 mutation | Autosomal dominant, ~80% new mutations | – |
| MERRF / MELAS | A8344G in tRNA^Lys^ / A3243G in tRNA^Leu(UUR)^ (mtDNA) | Maternal | – |

## 6. Cancer, HIV and genetic load

### 6.1. Is cancer inherited?

Cancer is the uncontrolled proliferation of a cell lineage. Answering the question means separating two kinds of mutation. Somatic mutations arise in body cells, stay in the tumor and are not passed to children. Germline mutations are present from the zygote, so they are in every cell, including the gametes.

In 1971 Alfred Knudson analyzed 48 cases of retinoblastoma and proposed that the disease requires **two mutational events**. In the dominantly inherited form, the first mutation is inherited through the germ cells and the second occurs in a somatic cell; in the nonhereditary form, both are somatic (Knudson, 1971). Someone who inherits one mutant allele needs only one more event, so their risk is much higher. This is the foundation of the tumor suppressor gene concept.

Breast cancer is the most familiar example. BRCA1, on the long arm of chromosome 17, was found by positional cloning (Miki et al., 1994). BRCA2, at 13q12–q13, carries germline mutations in families with many cases of breast cancer; a small fraction of breast cancer is due to an **autosomal dominant, highly penetrant** inherited predisposition (Wooster et al., 1995). The claim "cancer is not inherited" therefore misses families that carry germline mutations like these. For them, pedigrees and genetic testing have real practical value.

### 6.2. HIV and "genetic approaches"

The CCR5 gene encodes a receptor that most HIV-1 strains use to enter cells; the CCR5Δ32 allele lacks 32 base pairs, shifts the reading frame and yields a nonfunctional receptor. Samson and colleagues found an allele frequency of 0.092 in the white populations they surveyed and did not find it in the West and Central African or Japanese populations they surveyed. The HIV-infected group contained no homozygotes, and the frequency of heterozygotes was 35% lower than in the general population (Samson et al., 1996). Allele frequencies that differ between populations are the subject of [the article on population genetics](/en/blog/di-truyen-hoc-quan-the/).

In 2009 Hütter and colleagues reported an HIV-positive patient with acute myeloid leukemia who received a stem-cell transplant from a donor homozygous for CCR5Δ32. After antiretroviral therapy was stopped, the virus did not rebound during 20 months of follow-up (Hütter et al., 2009). That is **one case**, in a patient who needed a transplant for leukemia anyway, not a general treatment for HIV.

### 6.3. Genetic load

Genetic load refers to a population's gene pool carrying many harmful alleles, which lowers average fitness; the concept ties into selection and mutation, discussed in [the article on population genetics](/en/blog/di-truyen-hoc-quan-the/).

## 7. Genetic counseling and gene therapy: from "the future" to the clinic

When a family already has a member with an inherited disease, they usually ask three things: how likely the next child is to be affected, whether it can be detected before birth, and whether it can be treated.

Genetic counseling answers the first question using pedigree analysis (Section 2), biochemical tests and genetic tests, then advises on marriage, childbearing and prevention. The second question belongs to prenatal diagnosis; the two classic techniques are amniocentesis and chorionic villus sampling, which allow analysis of fetal chromosomes and DNA. Both are invasive, so their use should follow current professional guidelines.

The third question has changed the most: gene therapy now has phase 3 results along two lines.

**Adding a working gene.** In a randomized, controlled, open-label phase 3 trial for retinal dystrophy caused by biallelic RPE65 mutations, patients received a subretinal injection of voretigene neparvovec, an AAV2 vector carrying a normal copy of RPE65 (Russell et al., 2017). The mutant gene is still there, but the cells gain a working copy.

**Editing a gene.** In sickle cell disease and β-thalassemia, the patient's own CD34+ hematopoietic stem cells are edited with CRISPR-Cas9 at the erythroid-specific enhancer of BCL11A and then infused back. Inactivating BCL11A in the red-cell lineage switches fetal hemoglobin (HbF) back on, compensating for the defective β-globin. The first two patients, one with transfusion-dependent β-thalassemia and one with sickle cell disease, were free of transfusion dependence more than a year later (Frangoul et al., 2021). A single-group, open-label phase 3 trial of exagamglogene autotemcel (exa-cel) for severe sickle cell disease enrolled 44 patients; of the 30 with enough follow-up, 29 (97%) were free of severe vaso-occlusive crises for at least 12 consecutive months (Frangoul et al., 2024).

Editing BCL11A does not fix the HBB mutation; it reactivates a gene that is already there. That is why it helps to distinguish at least **gene addition**, **gene replacement or correction**, and **editing to change gene regulation**, rather than only "adding a healthy gene" and "replacing the disease gene."

![Selected milestones in medical genetics mentioned in this article, 1934–2024 (drawn from the sources cited)](/vault-assets/bv-15-di-truyen-hoc-nguoi-va-di-truyen-y-ho-4-en-59c30185.webp)
*Figure 4. Selected milestones in medical genetics mentioned in this article, 1934–2024 (drawn from the sources cited).*

## 8. Conclusion and quick-reference table

The basic framework still holds; the examples and numbers have changed. Table 2 collects the points most often stated wrongly, for review.

**Table 2. Quick reference: old statement vs. accurate statement**

| Old statement | Accurate statement | Source |
|---|---|---|
| Hairy ears are caused by a Y-linked gene | Y haplogroup data do not support Y-linkage | Lee et al. (2004) |
| Webbed toes 2–3, Y-linked, males only | Syndactyly type 1: toes 2–3 and/or fingers 3–4, autosomal dominant (2q34–q36) | Bosse et al. (2000) |
| Height is an environmental trait | Heritability 0.87–0.93 in men and 0.68–0.84 in women in the populations studied | Silventoinen et al. (2003) |
| Eye color: brown dominant to black, black dominant to blue | Polygenic trait, 61 loci | Simcoe et al. (2021) |
| Leukemia is caused by a deletion of chromosome 21 | CML: reciprocal translocation t(9;22)(q34;q11), BCR-ABL1 gene | Rowley (1973); Kang et al. (2016) |
| Sickle cell disease is dominant | Autosomal recessive (at the level of disease) | MedlinePlus Genetics (n.d.-h) |
| Epilepsy is caused by a mitochondrial point mutation | Only some forms, e.g., MERRF (A8344G) | Shoffner et al. (1990) |
| Cancer is not inherited | Germline predisposition exists (two-hit model; BRCA1/2 in a small fraction of breast cancer) | Knudson (1971); Wooster et al. (1995) |
| Genetic approaches against AIDS | CCR5Δ32; stem-cell transplant from a Δ32 homozygote (one case) | Samson et al. (1996); Hütter et al. (2009) |
| Gene therapy is a technology of the future | Phase 3 trials exist: RPE65 gene addition, BCL11A editing (exa-cel) | Russell et al. (2017); Frangoul et al. (2024) |

When a genetics example sounds too neat, ask what data it rests on and whether newer methods have tested it again. The next article, [Applying genetics to plant and animal breeding](/en/blog/ung-dung-di-truyen-hoc-vao-chon-giong/), puts heritability and gene technology to work in breeding.

## Frequently asked questions

**Is sickle cell disease dominant or recessive?**
Autosomal recessive at the level of disease; at the protein level, heterozygotes make both HbA and HbS (Section 5.3).

**Is height determined by genes or environment?**
Both. The heritability of adult height is 0.87–0.93 in men and 0.68–0.84 in women in twin cohorts from eight countries (Silventoinen et al., 2003), but that figure describes differences between people within a population, not your own height (Sections 3.2 and 3.3).

**Is cancer inherited?**
Somatic mutations in a tumor are not passed to children. A small fraction of breast cancer is tied to germline BRCA1/2 predisposition, inherited as an autosomal dominant trait; a carrier of one mutant allele needs only one more event (Section 6.1).

**Are any human traits Y-linked?**
The classic morphological examples, hairy ears and webbed toes, do not hold up against current data (Section 4). The Y chromosome does carry real genes, such as SRY, which encodes a transcription factor that starts the development of testes in the fetus (MedlinePlus Genetics, n.d.-n).

**Has gene therapy been used in people?**
Yes. There are phase 3 trials for RPE65 retinal disease (gene addition) and for sickle cell disease through BCL11A editing (Section 7).

## References

Bennett, R. L., French, K. S., Resta, R. G., & Austin, J. (2022). Practice resource-focused revision: Standardized pedigree nomenclature update centered on sex and gender inclusivity: A practice resource of the National Society of Genetic Counselors. *Journal of Genetic Counseling, 31*(6), 1238–1248. https://doi.org/10.1002/jgc4.1621

Bennett, R. L., French, K. S., Resta, R. G., & Doyle, D. L. (2008). Standardized human pedigree nomenclature: Update and assessment of the recommendations of the National Society of Genetic Counselors. *Journal of Genetic Counseling, 17*(5), 424–433. https://doi.org/10.1007/s10897-008-9169-9

Bosse, K., Betz, R. C., Lee, Y.-A., Wienker, T. F., Reis, A., Kleen, H., Propping, P., Cichon, S., & Nöthen, M. M. (2000). Localization of a gene for syndactyly type 1 to chromosome 2q34-q36. *American Journal of Human Genetics, 67*(2), 492–497. https://doi.org/10.1086/303028

Falconer, D. S., & Mackay, T. F. C. (1996). *Introduction to quantitative genetics* (4th ed.). Longman.

Følling, A. (1934). Über Ausscheidung von Phenylbrenztraubensäure in den Harn als Stoffwechselanomalie in Verbindung mit Imbezillität. *Hoppe-Seyler's Zeitschrift für physiologische Chemie, 227*(1–4), 169–181. https://doi.org/10.1515/bchm2.1934.227.1-4.169

Frangoul, H., Altshuler, D., Cappellini, M. D., Chen, Y.-S., Domm, J., Eustace, B. K., Foell, J., de la Fuente, J., Grupp, S., Handgretinger, R., Ho, T. W., Kattamis, A., Kernytsky, A., Lekstrom-Himes, J., Li, A. M., Locatelli, F., Mapara, M. Y., de Montalembert, M., Rondelli, D., … Corbacioglu, S. (2021). CRISPR-Cas9 gene editing for sickle cell disease and β-thalassemia. *New England Journal of Medicine, 384*(3), 252–260. https://doi.org/10.1056/NEJMoa2031054

Frangoul, H., Locatelli, F., Sharma, A., Bhatia, M., Mapara, M., Molinari, L., Wall, D., Liem, R. I., Telfer, P., Shah, A. J., Cavazzana, M., Corbacioglu, S., Rondelli, D., Meisel, R., Dedeken, L., Lobitz, S., de Montalembert, M., Steinberg, M. H., Walters, M. C., … Grupp, S. A. (2024). Exagamglogene autotemcel for severe sickle cell disease. *New England Journal of Medicine, 390*(18), 1649–1662. https://doi.org/10.1056/NEJMoa2309676

Goto, Y., Nonaka, I., & Horai, S. (1990). A mutation in the tRNA^Leu(UUR)^ gene associated with the MELAS subgroup of mitochondrial encephalomyopathies. *Nature, 348*(6302), 651–653. https://doi.org/10.1038/348651a0

Guthrie, R., & Susi, A. (1963). A simple phenylalanine method for detecting phenylketonuria in large populations of newborn infants. *Pediatrics, 32*(3), 338–343. https://doi.org/10.1542/peds.32.3.338

Hassold, T., & Hunt, P. (2001). To err (meiotically) is human: The genesis of human aneuploidy. *Nature Reviews Genetics, 2*(4), 280–291. https://doi.org/10.1038/35066065

Hütter, G., Nowak, D., Mossner, M., Ganepola, S., Müßig, A., Allers, K., Schneider, T., Hofmann, J., Kücherer, C., Blau, O., Blau, I. W., Hofmann, W. K., & Thiel, E. (2009). Long-term control of HIV by CCR5 Delta32/Delta32 stem-cell transplantation. *New England Journal of Medicine, 360*(7), 692–698. https://doi.org/10.1056/NEJMoa0802905

Jonsson, H., Magnusdottir, E., Eggertsson, H. P., Stefansson, O. A., Arnadottir, G. A., Eiriksson, O., Zink, F., Helgason, E. A., Jonsdottir, I., Gylfason, A., Jonasdottir, A., Jonasdottir, A., Beyter, D., Steingrimsdottir, T., Norddahl, G. L., Magnusson, O. T., Masson, G., Halldorsson, B. V., Thorsteinsdottir, U., … Stefansson, K. (2021). Differences between germline genomes of monozygotic twins. *Nature Genetics, 53*(1), 27–34. https://doi.org/10.1038/s41588-020-00755-1

Kang, Z.-J., Liu, Y.-F., Xu, L.-Z., Long, Z.-J., Huang, D., Yang, Y., Liu, B., Feng, J.-X., Pan, Y.-J., Yan, J.-S., & Liu, Q. (2016). The Philadelphia chromosome in leukemogenesis. *Chinese Journal of Cancer, 35*, 48. https://doi.org/10.1186/s40880-016-0108-0

Kato, G. J., Piel, F. B., Reid, C. D., Gaston, M. H., Ohene-Frempong, K., Krishnamurti, L., Smith, W. R., Panepinto, J. A., Weatherall, D. J., Costa, F. F., & Vichinsky, E. P. (2018). Sickle cell disease. *Nature Reviews Disease Primers, 4*, 18010. https://doi.org/10.1038/nrdp.2018.10

Knudson, A. G. (1971). Mutation and cancer: Statistical study of retinoblastoma. *Proceedings of the National Academy of Sciences, 68*(4), 820–823. https://doi.org/10.1073/pnas.68.4.820

Lee, A. C., Kamalam, A., Adams, S. M., & Jobling, M. A. (2004). Molecular evidence for absence of Y-linkage of the Hairy Ears trait. *European Journal of Human Genetics, 12*(12), 1077–1079. https://doi.org/10.1038/sj.ejhg.5201271

McDonald-McGinn, D. M., Sullivan, K. E., Marino, B., Philip, N., Swillen, A., Vorstman, J. A. S., Zackai, E. H., Emanuel, B. S., Vermeesch, J. R., Morrow, B. E., Scambler, P. J., & Bassett, A. S. (2015). 22q11.2 deletion syndrome. *Nature Reviews Disease Primers, 1*, 15071. https://doi.org/10.1038/nrdp.2015.71

MedlinePlus Genetics. (n.d.-a). *47,XYY syndrome*. National Library of Medicine. Retrieved December 6, 2026, from https://medlineplus.gov/genetics/condition/47xyy-syndrome/

MedlinePlus Genetics. (n.d.-b). *Cri-du-chat syndrome*. National Library of Medicine. Retrieved December 6, 2026, from https://medlineplus.gov/genetics/condition/cri-du-chat-syndrome/

MedlinePlus Genetics. (n.d.-c). *Down syndrome*. National Library of Medicine. Retrieved December 6, 2026, from https://medlineplus.gov/genetics/condition/down-syndrome/

MedlinePlus Genetics. (n.d.-d). *Galactosemia*. National Library of Medicine. Retrieved December 6, 2026, from https://medlineplus.gov/genetics/condition/galactosemia/

MedlinePlus Genetics. (n.d.-e). *Hemophilia*. National Library of Medicine. Retrieved December 6, 2026, from https://medlineplus.gov/genetics/condition/hemophilia/

MedlinePlus Genetics. (n.d.-f). *Klinefelter syndrome*. National Library of Medicine. Retrieved December 6, 2026, from https://medlineplus.gov/genetics/condition/klinefelter-syndrome/

MedlinePlus Genetics. (n.d.-g). *Oculocutaneous albinism*. National Library of Medicine. Retrieved December 6, 2026, from https://medlineplus.gov/genetics/condition/oculocutaneous-albinism/

MedlinePlus Genetics. (n.d.-h). *Sickle cell disease*. National Library of Medicine. Retrieved December 6, 2026, from https://medlineplus.gov/genetics/condition/sickle-cell-disease/

MedlinePlus Genetics. (n.d.-i). *Turner syndrome*. National Library of Medicine. Retrieved December 6, 2026, from https://medlineplus.gov/genetics/condition/turner-syndrome/

MedlinePlus Genetics. (n.d.-j). *Trisomy X*. National Library of Medicine. Retrieved December 6, 2026, from https://medlineplus.gov/genetics/condition/triple-x-syndrome/

MedlinePlus Genetics. (n.d.-k). *Achondroplasia*. National Library of Medicine. Retrieved December 6, 2026, from https://medlineplus.gov/genetics/condition/achondroplasia/

MedlinePlus Genetics. (n.d.-l). *Trisomy 13*. National Library of Medicine. Retrieved December 6, 2026, from https://medlineplus.gov/genetics/condition/trisomy-13/

MedlinePlus Genetics. (n.d.-m). *Trisomy 18*. National Library of Medicine. Retrieved December 6, 2026, from https://medlineplus.gov/genetics/condition/trisomy-18/

MedlinePlus Genetics. (n.d.-n). *SRY gene*. National Library of Medicine. Retrieved December 6, 2026, from https://medlineplus.gov/genetics/gene/sry/

Miki, Y., Swensen, J., Shattuck-Eidens, D., Futreal, P. A., Harshman, K., Tavtigian, S., Liu, Q., Cochran, C., Bennett, L. M., Ding, W., Bell, R., Rosenthal, J., Hussey, C., Tran, T., McClure, M., Frye, C., Hattier, T., Phelps, R., Haugen-Strano, A., … Skolnick, M. H. (1994). A strong candidate for the breast and ovarian cancer susceptibility gene BRCA1. *Science, 266*(5182), 66–71. https://doi.org/10.1126/science.7545954

Polderman, T. J. C., Benyamin, B., de Leeuw, C. A., Sullivan, P. F., van Bochoven, A., Visscher, P. M., & Posthuma, D. (2015). Meta-analysis of the heritability of human traits based on fifty years of twin studies. *Nature Genetics, 47*(7), 702–709. https://doi.org/10.1038/ng.3285

Rowley, J. D. (1973). A new consistent chromosomal abnormality in chronic myelogenous leukaemia identified by quinacrine fluorescence and Giemsa staining. *Nature, 243*(5405), 290–293. https://doi.org/10.1038/243290a0

Russell, S., Bennett, J., Wellman, J. A., Chung, D. C., Yu, Z.-F., Tillman, A., Wittes, J., Pappas, J., Elci, O., McCague, S., Cross, D., Marshall, K. A., Walshire, J., Kehoe, T. L., Reichert, H., Davis, M., Raffini, L., George, L. A., Hudson, F. P., … Maguire, A. M. (2017). Efficacy and safety of voretigene neparvovec (AAV2-hRPE65v2) in patients with RPE65-mediated inherited retinal dystrophy: A randomised, controlled, open-label, phase 3 trial. *The Lancet, 390*(10097), 849–860. https://doi.org/10.1016/S0140-6736(17)31868-8

Samson, M., Libert, F., Doranz, B. J., Rucker, J., Liesnard, C., Farber, C.-M., Saragosti, S., Lapouméroulie, C., Cognaux, J., Forceille, C., Muyldermans, G., Verhofstede, C., Burtonboy, G., Georges, M., Imai, T., Rana, S., Yi, Y., Smyth, R. J., Collman, R. G., … Parmentier, M. (1996). Resistance to HIV-1 infection in Caucasian individuals bearing mutant alleles of the CCR-5 chemokine receptor gene. *Nature, 382*(6593), 722–725. https://doi.org/10.1038/382722a0

Shoffner, J. M., Lott, M. T., Lezza, A. M. S., Seibel, P., Ballinger, S. W., & Wallace, D. C. (1990). Myoclonic epilepsy and ragged-red fiber disease (MERRF) is associated with a mitochondrial DNA tRNA^Lys^ mutation. *Cell, 61*(6), 931–937. https://doi.org/10.1016/0092-8674(90)90059-N

Silventoinen, K., Sammalisto, S., Perola, M., Boomsma, D. I., Cornes, B. K., Davis, C., Dunkel, L., de Lange, M., Harris, J. R., Hjelmborg, J. V. B., Luciano, M., Martin, N. G., Mortensen, J., Nisticò, L., Pedersen, N. L., Skytthe, A., Spector, T. D., Stazi, M. A., Willemsen, G., & Kaprio, J. (2003). Heritability of adult body height: A comparative study of twin cohorts in eight countries. *Twin Research, 6*(5), 399–408. https://doi.org/10.1375/136905203770326402

Simcoe, M., Valdes, A., Liu, F., Furlotte, N. A., Evans, D. M., Hemani, G., Ring, S. M., Smith, G. D., Duffy, D. L., Zhu, G., Gordon, S. D., Medland, S. E., Vuckovic, D., Girotto, G., Sala, C., Catamo, E., Concas, M. P., Brumat, M., Gasparini, P., … Hysi, P. G. (2021). Genome-wide association study in almost 195,000 individuals identifies 50 previously unidentified genetic loci for eye color. *Science Advances, 7*(11), eabd1239. https://doi.org/10.1126/sciadv.abd1239

Stern, C., Centerwall, W. R., & Sarkar, S. S. (1964). New data on the problem of Y-linkage of hairy pinnae. *American Journal of Human Genetics, 16*(4), 455–471. https://pubmed.ncbi.nlm.nih.gov/14250426/

University of Iowa, Iowa Institute of Human Genetics. (n.d.). *How to draw a pedigree*. Retrieved December 6, 2026, from https://humangenetics.medicine.uiowa.edu/resources/how-draw-pedigree

van Spronsen, F. J., Blau, N., Harding, C., Burlina, A., Longo, N., & Bosch, A. M. (2021). Phenylketonuria. *Nature Reviews Disease Primers, 7*, 36. https://doi.org/10.1038/s41572-021-00267-0

Visscher, P. M., Hill, W. G., & Wray, N. R. (2008). Heritability in the genomics era — concepts and misconceptions. *Nature Reviews Genetics, 9*(4), 255–266. https://doi.org/10.1038/nrg2322

Wooster, R., Bignell, G., Lancaster, J., Swift, S., Seal, S., Mangion, J., Collins, N., Gregory, S., Gumbs, C., Micklem, G., Barfoot, R., Hamoudi, R., Patel, S., Rices, C., Biggs, P., Hashim, Y., Smith, A., Connor, F., Arason, A., … Stratton, M. R. (1995). Identification of the breast cancer susceptibility gene BRCA2. *Nature, 378*(6559), 789–792. https://doi.org/10.1038/378789a0
