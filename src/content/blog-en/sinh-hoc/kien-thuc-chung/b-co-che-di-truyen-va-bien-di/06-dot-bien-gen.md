---
title: >-
  Gene mutations: rates, mechanisms, consequences and ACMG variant
  classification
type: article
tags:
  - article
  - biology
  - genetics
  - mutation
  - molecular-evolution
section: Sinh học
folder: Sinh học / Kiến thức chung / B - Cơ chế di truyền và biến dị
vaultPath: Projects/Portfolio Website/Bài viết/Sinh học/BV - 06 - Đột biến gen (EN).md
url: /en/blog/dot-bien-gen/
topic: biology
updated: '2026-12-03'
date: '2026-12-03'
status: draft
order: 6
lang: en
translationUrl: /blog/dot-bien-gen/
translationTitle: 'Đột biến gen: tần số, cơ chế, hậu quả và cách đọc biến thể theo ACMG'
description: >-
  Gene mutations explained: 10⁻⁶–10⁻⁴ per gene vs 1.2 × 10⁻⁸ per nucleotide,
  rare tautomers, 5-BU, UV, consequences and the five ACMG classes.
isIndex: false
---
A gene mutation is a change in the structure of a gene; a point mutation involves a single nucleotide pair. The familiar figure "mutation frequency of 10⁻⁶–10⁻⁴" is usually read as a rate per gene, while the rate measured directly in humans is about 1.20 × 10⁻⁸ per nucleotide per generation (Kong et al., 2012). This article shows how to convert between the two numbers, how mutations arise from rare tautomers, 5-bromouracil and UV light, and why most mutations are neutral even though the ones that show up in a phenotype are usually harmful. It ends with a table linking textbook terms to HGVS nomenclature and to the five ACMG/AMP variant classes, and it is written for advanced high school biology students and for undergraduates in biology, medicine and pharmacy.

<div class="callout callout-summary">
<p class="callout-title">Quick summary</p>

- **Rate**: 10⁻⁶–10⁻⁴ is usually read as a rate per gene; in humans the rate per nucleotide is 1.20 × 10⁻⁸ per generation (Kong et al., 2012). Multiply by a "target size" of about 10³ bp and the two numbers agree.
- **Mechanism**: the rare tautomer hypothesis now has structural and NMR evidence behind it (Wang et al., 2011; Kimsey et al., 2015). A rare tautomer needs at least 2 rounds of replication, and 5-BU inserted opposite A needs 3, to produce a mutant base pair.
- **Consequences**: the shares of neutral, nearly neutral and deleterious mutations differ between coding and non-coding DNA (Eyre-Walker & Keightley, 2007).
- **Clinical use**: ACMG/AMP sorts variants into 5 classes using several kinds of evidence, not the mutation type alone (Richards et al., 2015).

</div>

## 1. What a gene mutation is: lesions, mutations and point mutations

Vietnam's grade-12 biology textbook (*Sinh học 12*, published by the Ministry of Education and Training) defines gene mutations as changes in the structure of a gene, and point mutations as mutations involving only one nucleotide pair (Bộ Giáo dục và Đào tạo [Bộ GD&ĐT], n.d.). The three basic kinds of point mutation are substitution, deletion and insertion of one nucleotide pair. An individual carrying a mutation that is expressed in its phenotype is called a **mutant**.

One more distinction is needed: a **DNA lesion** is not the same thing as a **mutation**. A lesion is a chemical change in DNA, such as a deaminated base or two pyrimidines joined together by UV light. It becomes a mutation only when the replication machinery "copies" the wrong base opposite the lesion and the wrong pair is fixed on both strands. Until then, the cell can still repair it. This intermediate state is often called a **premutation**.

In 1935, J. B. S. Haldane published one of the earliest estimates of the spontaneous mutation rate of a human gene (Haldane, 1935). Today, research groups sequence the genomes of a father, a mother and their child, then count directly the variants found only in the child.

This article covers gene mutations only. Chromosomal mutations belong to the next article, [Chromosomal mutations](/en/blog/dot-bien-nhiem-sac-the/).

## 2. Mutation rate: one number, three units

### 2.1. The 10⁻⁶–10⁻⁴ figure

The grade-12 textbook states that every gene can mutate at a very low frequency, about 10⁻⁶–10⁻⁴, and that this frequency varies with the mutagen and with the structural features of the gene (Bộ GD&ĐT, n.d.). To compare it with the research literature, you have to ask what unit the number refers to. A mutation rate always has two denominators: a **unit of DNA** (one nucleotide, one gene or a whole genome) and a **unit of time** (one replication, one cell division or one generation). The textbook sentence gives no unit. The number is usually read as a rate **per gene (locus) per generation**, and the conversion in section 2.4 shows why that reading makes sense.

### 2.2. Per nucleotide

Kong et al. (2012) sequenced the whole genomes of 78 Icelandic parent–offspring trios at high coverage. With an average paternal age of 29.7, the average de novo mutation rate was **1.20 × 10⁻⁸ per nucleotide per generation**. The pilot phase of the 1000 Genomes Project, which deeply sequenced two trios, also directly estimated a rate of about 10⁻⁸ per base pair per generation (The 1000 Genomes Project Consortium, 2010). Two independent studies landed on the same order of magnitude.

### 2.3. Per genome

Drake et al. (1998) found that in microbes with DNA genomes the mutation rate is nearly constant, about **1/300 per genome per replication**, even though genome sizes vary widely. In higher eukaryotes, the rate per genome per sexual generation varies much more, from **0.1 to 100**. IGNOU's textbook gives a value of the same order for bacteria and phages, 3–4 × 10⁻³ per genome per generation (Indira Gandhi National Open University [IGNOU], n.d.).

### 2.4. Converting between units

The rate for one gene is roughly the rate per nucleotide multiplied by the **target size**: the number of sites in the gene where a mutation would affect its function. Assuming a target size of 10³ bp:

$$\mu_{\text{gene}} \approx \mu_{\text{bp}} \times L = 1.2 \times 10^{-8} \times 10^{3} = 1.2 \times 10^{-5}$$

The result falls inside the 10⁻⁶–10⁻⁴ range. The 10³ bp figure is only an assumption for illustration; every gene has its own target size.

```python
rate_bp = 1.2e-8   # new mutations / nucleotide / generation in humans (Kong et al., 2012)

# Target size: number of sites where a mutation would impair gene function (assumed)
for target_size in (100, 1_000, 10_000):
    rate_gene = rate_bp * target_size
    in_range = 1e-6 <= rate_gene <= 1e-4
    print(f"{target_size:>6} bp -> {rate_gene:.1e} / gene / generation | within 1e-6–1e-4: {in_range}")
```

Output: 100 bp gives 1.2 × 10⁻⁶; 1,000 bp gives 1.2 × 10⁻⁵; 10,000 bp gives 1.2 × 10⁻⁴, just above the upper bound.

**Table 1. Three ways to express a mutation rate**

| Unit | Value | Organism | Source |
|---|---|---|---|
| Per nucleotide, per generation | 1.20 × 10⁻⁸ | Humans (78 trios, Iceland) | Kong et al. (2012) |
| Per base pair, per generation | about 10⁻⁸ | Humans (2 trios) | The 1000 Genomes Project Consortium (2010) |
| Per gene, per generation (common reading) | 10⁻⁶–10⁻⁴ | General | Bộ GD&ĐT (n.d.) |
| Per genome, per replication | about 1/300 | DNA-based microbes | Drake et al. (1998) |
| Per genome, per sexual generation | 0.1–100 | Higher eukaryotes | Drake et al. (1998) |
| Per genome, per generation | 3–4 × 10⁻³ | Bacteria, phages | IGNOU (n.d.) |

![Mutation rate values on a single log₁₀ axis](/vault-assets/bv-06-ot-bien-gen-1-en-f00e4cc8.webp)
*Figure 1. Mutation rate values on a single log₁₀ axis. The diamond is the illustrative calculation with an assumed target size of 10³ bp.*

### 2.5. The mutation rate is not fixed

The mutation rate varies with the mutagen and with features of the gene, and genome data show that it also varies with the parent who transmits the mutation. Kong et al. (2012) found that the father's age at conception drives most of the variation in the number of de novo point mutations: each additional year of paternal age adds about two mutations, and under an exponential model the number of paternal mutations doubles every 16.5 years. Jónsson et al. (2017), working with 1,548 Icelandic trios and 108,778 de novo mutations including both substitutions and indels, separated each parent's contribution: maternal mutations rise by 0.37 per year of age, only a quarter of the 1.51 per year from fathers.

The same study showed that the rate depends on genomic location and on mutation type. A 20-megabase region on chromosome arm 8p has a maternal C>G mutation rate up to 50 times higher than the rest of the genome, and the maternal mutation spectrum shifts with age (Jónsson et al., 2017). The textbook idea that "frequency varies with the structural features of the gene" now comes with measured numbers. On the medical side, Kong et al. (2012) note that the paternal age effect helps explain the risk of some conditions, such as schizophrenia and autism.

These numbers are averages for the germline of Icelandic families. When you cite them, give the unit, the population and the year of the study.

### 2.6. Why the mutation rate never reaches zero

If most mutations are harmful or neutral, why hasn't selection pushed the mutation rate down to zero? Lynch (2010a) proposed the drift-barrier hypothesis: selection can lower the mutation rate only until the benefit of lowering it further becomes too small relative to genetic drift. Per cell division, the human germline mutation rate is among the lowest of any species measured (Lynch, 2010b).

<div class="callout callout-note">
<p class="callout-title">Mutation rate is not allele frequency</p>

The mutation rate is the number of **new** mutation events per unit of DNA and time. Allele frequency is the share of an allele in a population. A mutant allele may have arisen only once and still reach high frequency over many generations through selection or drift. Vietnamese uses the same word, "tần số", for both, which makes the two easy to confuse.

</div>

## 3. Types of point mutation

**Single base-pair substitutions** fall into two groups. A transition replaces a purine with another purine or a pyrimidine with another pyrimidine. A transversion replaces a purine with a pyrimidine or the reverse (IGNOU, n.d.). Counting by base pair, without distinguishing strands, there are 2 kinds of transition and 4 kinds of transversion.

An A–T pair has 2 hydrogen bonds and a G–C pair has 3 (Hoàng Trọng Phán, 2012), so the number of hydrogen bonds in a gene changes with the type of substitution.

**Table 2. The six base-pair substitutions**

| Substitution | Group | Change in hydrogen bonds | Example agent in this article |
|---|---|---|---|
| A–T → G–C | Transition | +1 | 5-BU (section 4.2) |
| G–C → A–T | Transition | −1 | Rare-tautomer G (section 4.1); deamination of C inside a UV-induced CPD (section 4.3) |
| A–T → T–A | Transversion | 0 | — |
| A–T → C–G | Transversion | +1 | — |
| G–C → C–G | Transversion | 0 | — |
| G–C → T–A | Transversion | −1 | UVA, via oxidized bases (section 4.3) |

**Deletion or insertion of one nucleotide pair** shortens or lengthens the gene by one step of the helix, about 3.4 Å in B-form DNA (Hoàng Trọng Phán, 2012). In a coding region, deleting or inserting a number of pairs that is not a multiple of 3 causes a **frameshift**. If the number is a multiple of 3, the reading frame is kept (in-frame), and the protein loses or gains amino acids. The classic example is the CFTR gene: Riordan et al. (1989) found in cystic fibrosis patients a 3-bp deletion that removes one phenylalanine from the protein.

The international nomenclature for variants is HGVS, with the prefix `c.` for coding sequence and `p.` for protein (den Dunnen et al., 2016); section 7 uses it again.

## 4. How mutations arise

Causes of gene mutation include internal factors (physiological and biochemical disturbances in the cell) and external ones (physical, chemical and biological agents) (Bộ GD&ĐT, n.d.). This section looks at three mechanisms: rare tautomers (internal), the base analog 5-BU (chemical) and UV light (physical).

### 4.1. Rare tautomers

Each base can exist in a rare tautomeric form, for example the imino forms of A and C and the enol forms of G and T. In its rare form a base mispairs; G* (rare-tautomer G), for instance, pairs with T instead of C (IGNOU, n.d.). A–C and G–T pairs therefore appear only as exceptions, when a base has tautomerized (Hoàng Trọng Phán, 2012). Topal and Fresco (1976) extended the idea of complementary pairing to A–C, G–T, A–A, G–G and G–A pairs through imino, enol or protonated forms, and used it to explain the origin, nature and extent of spontaneous substitution mutations as well as the action of base analogs.

Direct evidence came much later. Wang et al. (2011) used X-ray crystallography on a DNA polymerase replicating DNA inside the crystal and saw that a C•A mispair in the nucleotide-binding site looked almost indistinguishable from a Watson–Crick pair, thanks to a shifted proton. This "disguise" lets the mispair slip past the polymerase's error checking. Kimsey et al. (2015) used NMR relaxation dispersion to show that dG•dT mispairs exist in dynamic equilibrium with a Watson–Crick-like form, stabilized by enol or anionic bases, with a probability of 10⁻³–10⁻⁵.

**Why at least 2 rounds of replication?** Suppose a G on one strand switches to G* just as replication begins:

1. Round 1: G* pairs with T. One daughter molecule carries a G–T mispair; the other is still correct (C–G).
2. Round 2: the strand carrying T serves as a template and pairs with A. An A–T pair appears in one of the four daughter molecules.

The result is G–C → A–T, a transition. After round 1 the mutation is not yet complete: the mismatch repair system can still spot the G–T pair and fix it. Only after round 2 do both strands of one molecule carry the wrong information, with no "correct copy" left in that molecule to check against. That is why a rare tautomer needs **at least 2 rounds of replication** to become a mutation.

<div class="callout callout-note">
<p class="callout-title">Counting mutant molecules after n rounds of replication</p>

After 2 rounds, the mutation is present in only **1 of 4** daughter molecules, not in all of them. The original strand carrying C is unaffected, and G* returns to its normal form, so later rounds from that strand still give the correct pair. The answer to "how many molecules are mutant after n rounds" therefore depends on how long you assume the rare tautomer lasts.

</div>

### 4.2. The base analog 5-bromouracil

5-bromouracil (5-BU) is a base analog of thymine. It can pair with either A or G and causes A–T → G–C substitutions (Bộ GD&ĐT, n.d.; IGNOU, n.d.). Benzer and Freese (1958) used 5-BU to induce specific mutations in phage T4, and Freese (1959) extended the work to the specific effects of base analogs in general.

The A–T → G–C route takes 3 rounds of replication: in round 1, 5-BU goes in opposite A in place of T; in round 2, 5-BU shifts to its enol form and pairs with G; in round 3, G pairs with C, creating a G–C pair. If 5-BU is inserted opposite G at the very first incorporation, the reverse change, G–C → A–T, can occur (IGNOU, n.d.).

You can check this with a small counting model:

```python
from collections import Counter

# Standard pairing rules; rare tautomers and analogs are handled per replication round
STANDARD = {"A": "T", "T": "A", "G": "C", "C": "G"}

def pair_with(base, rnd):
    """Base inserted opposite 'base' in replication round 'rnd'."""
    if base == "G*":                     # rare-tautomer G exists only in round 1
        return "T" if rnd == 1 else "C"
    if base == "BU":                     # 5-BU: shifts to the enol form in round 2 and pairs with G
        return "G" if rnd == 2 else "A"
    return STANDARD[base]

def replicate(molecules, rounds, bu_in_round1=False):
    """molecules: list of (strand 1, strand 2) pairs at one site."""
    for rnd in range(1, rounds + 1):
        new = []
        for s1, s2 in molecules:
            for template in (s1, s2):    # semiconservative replication: each strand is a template
                b = pair_with(template, rnd)
                if bu_in_round1 and rnd == 1 and b == "T":
                    b = "BU"             # 5-BU replaces T; present in the medium only in round 1
                template = "G" if template == "G*" else template   # G* reverts to normal G
                new.append((template, b))
        molecules = new
    return Counter("-".join(sorted(p)) for p in molecules)

for n in (1, 2, 3):
    print("G*   after", n, "rounds:", dict(replicate([("G*", "C")], n)))
for n in (1, 2, 3):
    print("5-BU after", n, "rounds:", dict(replicate([("A", "T")], n, bu_in_round1=True)))
```

| Case | After 1 round | After 2 rounds | After 3 rounds |
|---|---|---|---|
| G* (starting from 1 molecule) | 1 G–T, 1 C–G | 1 A–T, 3 C–G | 2 A–T, 6 C–G |
| 5-BU (starting from 1 A–T molecule) | 1 A–BU, 1 A–T | 1 BU–G, 3 A–T | 1 G–C, 1 A–BU, 6 A–T |

The code prints each pair in alphabetical order, so `C-G` in the output is the G–C pair in the table.

The model assumes 5-BU is present in the medium only during the first round and switches to its enol form in the second. Change the assumptions and the counts change too, but the G–C pair still appears only from the third round: 2 rounds is the minimum for a rare tautomer, while 5-BU inserted opposite A needs 3.

### 4.3. UV light

UV light covalently links two adjacent pyrimidines on the same strand, forming a **pyrimidine dimer**. Two adjacent Ts are the textbook example (Bộ GD&ĐT, n.d.), but dimers also form at pairs that include C. According to the review by Pfeifer et al. (2005), the signature of UVC- and UVB-induced mutations is a high frequency of **transitions at dipyrimidine sites that contain cytosine**. The **cyclobutane pyrimidine dimer (CPD)**, rather than the 6-4 photoproduct or other lesions, causes most UVB-induced mutations, and deamination of cytosine or 5-methylcytosine inside a CPD is an important mechanism. In human skin cancers, about 35% of p53 gene mutations are transitions at dipyrimidines in the sequences 5'-TCG and 5'-CCG. Long-wave UVA has a different mutation spectrum, mostly G → T transversions, probably through oxidized bases.

```mermaid
flowchart TB
    A["UVB hits DNA"] --> B["CPD at a C-containing dipyrimidine"]
    B --> C["C in the CPD deaminates to U (or 5mC to T)"]
    C --> D["Replication: A is inserted opposite"]
    D --> E["Next round: a T–A pair is fixed"]
    E --> F["Result: C→T (G–C → A–T)"]
```

### 4.4. Replication fixes lesions in place

Many lesions occur **without** replication: deamination, oxidation, base loss, UV dimers. Replication is the step that turns a lesion into a fixed mutation (Pfeifer et al., 2005; IGNOU, n.d.). Strictly speaking, then, most point mutations are **fixed** by DNA replication rather than all arising during it.

### 4.5. DNA repair

Cells have several repair systems, for example photolyase, which reverses UV dimers, and nucleotide excision repair (NER) (IGNOU, n.d.). These pathways are beyond the scope of this article.

## 5. How mutations are expressed: gametic, early embryonic, somatic

A mutation has hereditary consequences only if it reaches the next generation. There are three cases, depending on timing and cell type.

```mermaid
flowchart TB
    A["Gene mutation"] --> B["Gametic mutation"]
    A --> C["Early embryonic mutation"]
    A --> D["Somatic mutation"]
    B --> E["Passed on through sexual reproduction"]
    C --> E
    D --> F["Plants: passed on through vegetative propagation"]
    D --> G["Animals: not passed to offspring; linked to cancer and aging"]
```

A gametic mutation enters the zygote. If it is dominant, it shows up right away in the offspring. If it is recessive, it persists in the heterozygous state and is expressed only in a homozygous combination. An individual whose mutation is expressed as a new phenotype is called a mutant (Bộ GD&ĐT, n.d.).

In plants, somatic mutations can be multiplied through vegetative propagation. In animals, somatic mutations do not enter the germline and are not passed to offspring. Somatic mutations accumulate throughout life; early somatic mutations can cause developmental disorders, and gradual accumulation can lead to cancer and contribute to aging (Martincorena & Campbell, 2015). TP53 mutations are among the most common in cancer (Hassin & Oren, 2023).

The model of "one somatic mutation, one tumor" turns out to be too simple. Martincorena et al. (2015) ultra-deep sequenced 74 cancer genes in 234 small biopsies of normal, sun-exposed eyelid skin from four people. The average somatic mutation burden was 2–6 mutations per megabase per cell, similar to many cancers, and carried the signature of UV light, the same kind of mutation described in section 4.3. Positively selected mutations were present in 18–32% of normal skin cells, while the tissue kept its normal physiological function. Three ideas from this article meet here: UV creates lesions, replication fixes them as somatic mutations, and somatic mutations are not inherited but can be the first step toward cancer.

The germline–soma distinction also explains why the studies in section 2 rely on parent–offspring trios: only variants present in the child but absent in both parents reflect new germline mutations.

## 6. Consequences: neutral, harmful, beneficial

### 6.1. The textbook framework

The grade-12 textbook states that at the molecular level most point mutations are harmless (neutral), that mutations changing protein function are usually harmful, and that how harmful a mutant allele is depends on the environment and the gene combination (Bộ GD&ĐT, n.d.).

### 6.2. Neutral and nearly neutral theory

Kimura (1968) proposed the neutral theory of molecular evolution, and King and Jukes (1969) developed a similar view they called "non-Darwinian evolution". Ohta (1973) emphasized the class of **nearly neutral** mutations, especially slightly deleterious ones: in small populations drift can overpower selection, so these mutations behave as if they were neutral.

### 6.3. The distribution of fitness effects

Eyre-Walker and Keightley (2007) reviewed the distribution of fitness effects (DFE) of new mutations. The shares of beneficial, nearly neutral and deleterious mutations differ among species, and the DFE of coding DNA differs from that of non-coding DNA. Beneficial mutations are rare, and the distribution of deleterious mutations is complex, with several peaks.

![Conceptual sketch of the DFE, drawn from simulated data based on the qualitative description in Eyre-Walker and Keightley (2007)](/vault-assets/bv-06-ot-bien-gen-2-en-fe1ba598.webp)
*Figure 2. Conceptual sketch of the DFE, drawn from simulated data based on the qualitative description in Eyre-Walker and Keightley (2007); not measured values.*

So "mostly neutral at the molecular level" and "usually harmful at the organism level" do not contradict each other. The first statement is about mutations that land at random across the whole genome. The second is about mutations already expressed in a phenotype, which usually sit in functional regions.

### 6.4. Population evidence

The pilot phase of 1000 Genomes showed that each person carries on average about 250–300 loss-of-function (LoF) variants in annotated genes and 50–100 variants previously implicated in inherited disease (The 1000 Genomes Project Consortium, 2010). The gnomAD data set of 141,456 people contains 443,769 high-confidence predicted loss-of-function (pLoF) variants; essential genes carry fewer of these variants than expected, a sign of purifying selection (Karczewski et al., 2020).

### 6.5. Substitutions are not always mild

A frameshift usually changes the entire amino acid sequence downstream of the mutation (IGNOU, n.d.), so its effect is usually worse than that of a single substitution. Even so, one substitution can be severe: it can create a premature stop codon (nonsense) that truncates the protein (IGNOU, n.d.), or it can disrupt an intron splice site; Lynch (2010b) argues that mutations at key splice sites are a major source of mortality in humans. Even synonymous substitutions can affect protein expression, conformation and function (Sauna & Kimchi-Sarfaty, 2011).

### 6.6. Significance

Gene mutations are the primary raw material for evolution and for breeding (Bộ GD&ĐT, n.d.). See also [Evidence and mechanisms of evolution](/en/blog/bang-chung-va-co-che-tien-hoa/).

## 7. From textbook terms to clinical reports: HGVS and ACMG

**Table 3. Textbook terms, HGVS and effect on the protein** (the c./p. notations are made-up examples for illustration)

| Textbook term (Vietnamese) | International term | Effect on the protein | Example notation (illustrative) |
|---|---|---|---|
| Đồng nghĩa | Synonymous (silent) | No amino acid change | c.123C>T, p.(Leu41=) |
| Sai nghĩa | Missense | One amino acid changed | c.200A>G, p.(Asp67Gly) |
| Vô nghĩa | Nonsense (stop-gained) | Premature stop codon, shortened protein | c.301C>T, p.(Gln101Ter) |
| Dịch khung | Frameshift | Reading frame shifted from the mutation onward | c.410del, p.(Lys137ArgfsTer5) |
| Mất/thêm giữ khung | In-frame deletion/insertion | Amino acids lost or gained | c.520_522del, p.(Phe174del) |
| Đột biến vị trí cắt nối | Splice-site | Affects intron splicing | c.600+1G>A |

ACMG and AMP place variants in five classes: pathogenic, likely pathogenic, uncertain significance, likely benign and benign (Richards et al., 2015). Each class rests on a combination of several kinds of evidence: population data, computational predictions, functional experiments and segregation in pedigrees. The variant type is only one of them.

This matters directly when you read a report. A missense variant is not automatically "pathogenic": if it occurs at high frequency in population data such as gnomAD, sits at a poorly conserved position and does not segregate with the disease in the family, it may be classified as likely benign. Conversely, a synonymous variant is not automatically benign, because synonymous substitutions can still affect protein expression and function (Sauna & Kimchi-Sarfaty, 2011). Frequency in gnomAD (Karczewski et al., 2020) is an important source of population evidence within the ACMG framework, in line with section 6.4: genes under strong selection rarely carry loss-of-function variants in the general population.

<div class="callout callout-warning">
<p class="callout-title">Don't classify a variant from a label</p>

Table 3 helps you read the terminology; it does not replace clinical classification. Classifying a specific variant requires all the evidence categories in Richards et al. (2015) and is done by a clinical geneticist.

</div>

The practical side, from sequencing data to a variant list and its classification, belongs to next-generation sequencing; see [next-generation sequencing and genomics](/en/blog/giai-trinh-tu-the-he-moi-ngs-va-genomics/). The medical context of diseases caused by gene mutations is covered in [Human genetics and medical genetics](/en/blog/di-truyen-hoc-nguoi-va-di-truyen-y-hoc/).

## 8. Conclusion

A mutation rate means something only when it comes with a **unit** of DNA and a unit of time. Read 10⁻⁶–10⁻⁴ as a rate per gene, and it matches 1.20 × 10⁻⁸ per nucleotide once you multiply by the target size.

**A lesion is not yet a mutation.** Rare tautomers, 5-BU and UV dimers become mutations only when replication fixes them, which is where the "at least 2 rounds of replication" rule comes from.

Consequences depend on the **region of the genome**. Across the whole genome, most mutations are neutral. The ones that land in functional regions and show up in a phenotype are usually harmful, and a single substitution can still be severe.

| Question | Short answer |
|---|---|
| What unit is the mutation rate in? | 10⁻⁶–10⁻⁴ is usually read as per gene; in humans, 1.20 × 10⁻⁸ per nucleotide per generation |
| Are rare tautomers real? | Yes, there is structural and NMR evidence |
| Neutral or harmful? | Depends on the genomic region and the environment |
| Does a missense variant cause disease? | Not automatically; ACMG requires multiple lines of evidence |

The next article in the series moves from the nucleotide level to the chromosome level: [Chromosomal mutations](/en/blog/dot-bien-nhiem-sac-the/). The previous article, [Gene regulation](/en/blog/dieu-hoa-hoat-dong-gen/), helps explain why mutations in regulatory regions can change the phenotype without changing the protein sequence.

## Frequently asked questions

**What is the gene mutation rate?** It depends on the unit: about 10⁻⁶–10⁻⁴ if counted per gene, 1.20 × 10⁻⁸ per nucleotide in humans, and about 1/300 per genome per replication in microbes (see Table 1).

**How many rounds of replication does 5-BU need to cause an A–T → G–C mutation?** Three, if 5-BU goes in opposite A in the first round: it is incorporated, shifts form and pairs with G, and then G pairs with C.

**Are somatic mutations inherited?** In animals, somatic mutations are not passed to offspring through sexual reproduction, but they can lead to cancer (Martincorena & Campbell, 2015). In plants, somatic mutations can be multiplied through vegetative propagation.

**Are synonymous mutations always harmless?** No. A synonymous substitution does not change the amino acid but can still affect protein expression and function (Sauna & Kimchi-Sarfaty, 2011).

<div class="callout callout-example">
<p class="callout-title">Self-check exercises</p>

1. In a DNA molecule, one G switches to G* during the first round of replication and then reverts to normal. After 3 rounds of replication, how many daughter molecules carry an A–T pair at that site?
2. An A–T molecule replicates once in a medium containing 5-BU, after which the medium no longer contains 5-BU. Under the assumptions of the model in section 4.2, how many daughter molecules carry G–C after 3 rounds of replication?
3. A gene has a target size of 500 bp and a mutation rate of 1.2 × 10⁻⁸ per nucleotide per generation. What is the mutation rate of this gene, and is it within the 10⁻⁶–10⁻⁴ range?

**Answers** (checked with the code in sections 2.4 and 4.2): (1) 2 of 8 molecules. (2) 1 of 8 molecules. (3) 6 × 10⁻⁶, which is within the range.

</div>

## References

Benzer, S., & Freese, E. (1958). Induction of specific mutations with 5-bromouracil. *Proceedings of the National Academy of Sciences, 44*(2), 112–119. https://doi.org/10.1073/pnas.44.2.112

Bộ Giáo dục và Đào tạo. (n.d.). *Sinh học 12* [Biology 12] (Bài 4: Đột biến gen [Lesson 4: Gene mutation]). Nhà xuất bản Giáo dục Việt Nam [Vietnam Education Publishing House].

Drake, J. W., Charlesworth, B., Charlesworth, D., & Crow, J. F. (1998). Rates of spontaneous mutation. *Genetics, 148*(4), 1667–1686. https://doi.org/10.1093/genetics/148.4.1667

den Dunnen, J. T., Dalgleish, R., Maglott, D. R., Hart, R. K., Greenblatt, M. S., McGowan-Jordan, J., Roux, A.-F., Smith, T., Antonarakis, S. E., & Taschner, P. E. M. (2016). HGVS recommendations for the description of sequence variants: 2016 update. *Human Mutation, 37*(6), 564–569. https://doi.org/10.1002/humu.22981

Eyre-Walker, A., & Keightley, P. D. (2007). The distribution of fitness effects of new mutations. *Nature Reviews Genetics, 8*(8), 610–618. https://doi.org/10.1038/nrg2146

Freese, E. (1959). The specific mutagenic effect of base analogues on phage T4. *Journal of Molecular Biology, 1*(2), 87–105. https://doi.org/10.1016/S0022-2836(59)80038-3

Haldane, J. B. S. (1935). The rate of spontaneous mutation of a human gene. *Journal of Genetics, 31*(3), 317–326. https://doi.org/10.1007/BF02982403

Hassin, O., & Oren, M. (2023). Drugging p53 in cancer: One protein, many targets. *Nature Reviews Drug Discovery, 22*(2), 127–144. https://doi.org/10.1038/s41573-022-00571-8

Hoàng Trọng Phán. (2012). *Sinh học phân tử* [Molecular biology]. Đại học Huế [Hue University].

Indira Gandhi National Open University. (n.d.). *Block 4: Mutations and DNA repair* (BBCCT-117; Unit 11: Molecular basis of mutations; Unit 12: DNA damage and repair). eGyanKosh. https://egyankosh.ac.in/handle/123456789/105495

Jónsson, H., Sulem, P., Kehr, B., Kristmundsdottir, S., Zink, F., Hjartarson, E., Hardarson, M. T., Hjorleifsson, K. E., Eggertsson, H. P., Gudjonsson, S. A., Ward, L. D., Arnadottir, G. A., Helgason, E. A., Helgason, H., Gylfason, A., Jonasdottir, A., Jonasdottir, A., Rafnar, T., Frigge, M., … Stefansson, K. (2017). Parental influence on human germline de novo mutations in 1,548 trios from Iceland. *Nature, 549*(7673), 519–522. https://doi.org/10.1038/nature24018

Karczewski, K. J., Francioli, L. C., Tiao, G., Cummings, B. B., Alföldi, J., Wang, Q., … MacArthur, D. G. (2020). The mutational constraint spectrum quantified from variation in 141,456 humans. *Nature, 581*(7809), 434–443. https://doi.org/10.1038/s41586-020-2308-7

Kimsey, I. J., Petzold, K., Sathyamoorthy, B., Stein, Z. W., & Al-Hashimi, H. M. (2015). Visualizing transient Watson–Crick-like mispairs in DNA and RNA duplexes. *Nature, 519*(7543), 315–320. https://doi.org/10.1038/nature14227

Kimura, M. (1968). Evolutionary rate at the molecular level. *Nature, 217*(5129), 624–626. https://doi.org/10.1038/217624a0

King, J. L., & Jukes, T. H. (1969). Non-Darwinian evolution. *Science, 164*(3881), 788–798. https://doi.org/10.1126/science.164.3881.788

Kong, A., Frigge, M. L., Masson, G., Besenbacher, S., Sulem, P., Magnusson, G., Gudjonsson, S. A., Sigurdsson, A., Jonasdottir, A., Jonasdottir, A., Wong, W. S., Sigurdsson, G., Walters, G. B., Steinberg, S., Helgason, H., Thorleifsson, G., Gudbjartsson, D. F., Helgason, A., Magnusson, O. T., … Stefansson, K. (2012). Rate of de novo mutations and the importance of father's age to disease risk. *Nature, 488*(7412), 471–475. https://doi.org/10.1038/nature11396

Lynch, M. (2010a). Evolution of the mutation rate. *Trends in Genetics, 26*(8), 345–352. https://doi.org/10.1016/j.tig.2010.05.003

Lynch, M. (2010b). Rate, molecular spectrum, and consequences of human mutation. *Proceedings of the National Academy of Sciences, 107*(3), 961–968. https://doi.org/10.1073/pnas.0912629107

Martincorena, I., & Campbell, P. J. (2015). Somatic mutation in cancer and normal cells. *Science, 349*(6255), 1483–1489. https://doi.org/10.1126/science.aab4082

Martincorena, I., Roshan, A., Gerstung, M., Ellis, P., Van Loo, P., McLaren, S., Wedge, D. C., Fullam, A., Alexandrov, L. B., Tubio, J. M., Stebbings, L., Menzies, A., Widaa, S., Stratton, M. R., Jones, P. H., & Campbell, P. J. (2015). High burden and pervasive positive selection of somatic mutations in normal human skin. *Science, 348*(6237), 880–886. https://doi.org/10.1126/science.aaa6806

Ohta, T. (1973). Slightly deleterious mutant substitutions in evolution. *Nature, 246*(5428), 96–98. https://doi.org/10.1038/246096a0

Pfeifer, G. P., You, Y.-H., & Besaratinia, A. (2005). Mutations induced by ultraviolet light. *Mutation Research/Fundamental and Molecular Mechanisms of Mutagenesis, 571*(1–2), 19–31. https://doi.org/10.1016/j.mrfmmm.2004.06.057

Richards, S., Aziz, N., Bale, S., Bick, D., Das, S., Gastier-Foster, J., Grody, W. W., Hegde, M., Lyon, E., Spector, E., Voelkerding, K., & Rehm, H. L. (2015). Standards and guidelines for the interpretation of sequence variants: A joint consensus recommendation of the American College of Medical Genetics and Genomics and the Association for Molecular Pathology. *Genetics in Medicine, 17*(5), 405–424. https://doi.org/10.1038/gim.2015.30

Riordan, J. R., Rommens, J. M., Kerem, B., Alon, N., Rozmahel, R., Grzelczak, Z., Zielenski, J., Lok, S., Plavsic, N., Chou, J. L., Drumm, M. L., Iannuzzi, M. C., Collins, F. S., & Tsui, L.-C. (1989). Identification of the cystic fibrosis gene: Cloning and characterization of complementary DNA. *Science, 245*(4922), 1066–1073. https://doi.org/10.1126/science.2475911

Sauna, Z. E., & Kimchi-Sarfaty, C. (2011). Understanding the contribution of synonymous mutations to human disease. *Nature Reviews Genetics, 12*(10), 683–691. https://doi.org/10.1038/nrg3051

The 1000 Genomes Project Consortium. (2010). A map of human genome variation from population-scale sequencing. *Nature, 467*(7319), 1061–1073. https://doi.org/10.1038/nature09534

Topal, M. D., & Fresco, J. R. (1976). Complementary base pairing and the origin of substitution mutations. *Nature, 263*(5575), 285–289. https://doi.org/10.1038/263285a0

Wang, W., Hellinga, H. W., & Beese, L. S. (2011). Structural evidence for the rare tautomer hypothesis of spontaneous mutagenesis. *Proceedings of the National Academy of Sciences, 108*(43), 17644–17648. https://doi.org/10.1073/pnas.1114496108
