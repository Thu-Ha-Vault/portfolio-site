---
title: >-
  Chromosome mutations: aneuploidy, polyploidy, structural changes and gene
  dosage
type: article
tags:
  - article
  - biology
  - genetics
  - cytogenetics
  - polyploidy
section: Sinh học
folder: Sinh học / Kiến thức chung / B - Cơ chế di truyền và biến dị
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Sinh học/BV - 07 - Đột biến nhiễm sắc thể
  (EN).md
url: /en/blog/dot-bien-nhiem-sac-the/
topic: biology
updated: '2026-12-04'
date: '2026-12-04'
status: draft
order: 7
lang: en
translationUrl: /blog/dot-bien-nhiem-sac-the/
translationTitle: 'Đột biến nhiễm sắc thể: lệch bội, đa bội, đột biến cấu trúc và liều lượng gen'
description: >-
  Chromosome mutations explained: nondisjunction in meiosis I vs II, auto- and
  allopolyploidy, four structural types, and why gene dosage matters.
isIndex: false
---
Chromosome mutations are changes in the structure or the number of chromosomes. There are four structural types (deletion, duplication, inversion, translocation) and two numerical groups (aneuploidy, polyploidy). In humans, aneuploidy is the most common chromosome abnormality: it is present in at least 5% of clinically recognized pregnancies and is the leading genetic cause of miscarriage (Hassold & Hunt, 2001). In plants, about 15% of speciation events in flowering plants and 31% in ferns are accompanied by an increase in ploidy (Wood et al., 2009). One extra chromosome 21 causes Down syndrome, yet doubling an entire chromosome set can sometimes produce a new plant species. This article explains that paradox with a single idea, gene dosage. It is written for advanced high school biology students and for undergraduates in biology, medicine and pharmacy.

<div class="callout callout-summary">
<p class="callout-title">Key points</p>

- **Aneuploidy**: when one chromosome pair fails to separate in meiosis I, 100% of gametes are abnormal (½ n+1, ½ n−1); when it happens in meiosis II in one cell, the result is ¼ n+1, ¼ n−1, ½ n. In humans, the error almost always occurs in the egg and rises with maternal age (Nagaoka et al., 2012).
- **Polyploidy**: autopolyploidy multiplies the chromosome set of one species; allopolyploidy ($2n_A + 2n_B$) combines the chromosome sets of two species and can create a new species in one step (Karpechenko, 1928).
- **Structure**: a duplication and a deletion are the two products of the same unequal crossing-over event (Sturtevant, 1925); inversions and translocations move genes without changing their number.
- **The common thread**: changes that skew the dosage ratio among genes (aneuploidy, deletion, duplication) are usually more severe than changes that keep the ratio intact (polyploidy) (Birchler & Veitia, 2012).

</div>

## 1. What chromosome mutations are and how they are classified

Vietnam's grade-12 biology textbook (*Sinh học 12*, published by the Ministry of Education and Training) defines chromosome mutations as changes in the structure or number of chromosomes (Bộ Giáo dục và Đào tạo [Bộ GD&ĐT], n.d.). A gene mutation touches one or a few nucleotide pairs (see [Gene mutations](/en/blog/dot-bien-gen/)). A chromosome mutation usually involves a whole block of genes, from a small segment up to the entire genome.

**Figure 1. Classification of chromosome mutations**

```mermaid
flowchart TB
    A[Chromosome mutations] --> B[Structural]
    A --> C[Numerical]
    B --> B1["Deletion · Duplication<br/>Inversion · Translocation"]
    C --> D[Aneuploidy]
    C --> E[Polyploidy]
    D --> D1["Trisomic 2n+1 · Monosomic 2n−1<br/>Nullisomic 2n−2 · Tetrasomic 2n+2<br/>Double trisomic 2n+1+1 · Double monosomic 2n−1−1"]
    E --> E1["Autopolyploidy<br/>odd: 3n, 5n · even: 4n, 6n"]
    E --> E2["Allopolyploidy<br/>2nA + 2nB"]
```

Within aneuploidy, the notation deserves care. A **nullisomic** (2n−2) has lost both copies of **the same** chromosome pair. A **double monosomic** (2n−1−1) is also missing two chromosomes, but from **two different pairs**, one copy each. Likewise, a **tetrasomic** (2n+2) has four copies of one pair, while a **double trisomic** (2n+1+1) has three copies of two different pairs. The chromosome count is the same in each comparison, but the kind of imbalance is not.

One concept ties all three groups together: **gene dosage**, the number of copies of each gene in a cell. The textbook describes aneuploidy as unbalancing the whole genome (Bộ GD&ĐT, n.d.), and molecular studies show that this imbalance itself causes many of the defects seen in aneuploid cells (Torres et al., 2008). The gene balance hypothesis holds that what matters is the **ratio** of dosages among genes that work in the same complex or regulatory network, not only the absolute dosage of each gene (Birchler & Veitia, 2012). Section 5 comes back to this idea after all three groups of mutations have been covered.

## 2. Aneuploidy: when one chromosome pair fails to separate

Aneuploidy is a mutation that changes the number of chromosomes in one or a few homologous pairs (Bộ GD&ĐT, n.d.).

### 2.1. A short history

The concept of **nondisjunction** came from fruit flies. In 1916, Calvin Bridges used cases of X chromosome nondisjunction in *Drosophila* to prove that genes lie on chromosomes: the offspring's unusual phenotypes tracked exactly the unusual chromosome sets they had inherited (Bridges, 1916). In humans, in 1959, Lejeune, Gautier and Turpin described children with Down syndrome who had 47 chromosomes, with one extra small chromosome later identified as chromosome 21 (Lejeune et al., 1959). That same year, Jacobs and Strong described an XXY case (Jacobs & Strong, 1959), and Ford and colleagues described a person with Turner syndrome who had only one X chromosome (Ford et al., 1959). In 1960, Patau and colleagues described trisomy 13 (Patau et al., 1960), and Edwards and colleagues described trisomy 18 (Edwards et al., 1960).

### 2.2. The mechanism, one chromosome pair at a time

Take a 2n germ-line cell and follow only one homologous pair. In normal meiosis, the two homologs separate at anaphase I, and then the two sister chromatids of each homolog separate at anaphase II. Each gamete receives exactly one chromosome of the pair (n). An error can happen in either division.

**Nondisjunction in meiosis I.** The homologous pair fails to separate. Both homologs go to one daughter cell and the other daughter cell gets neither. Meiosis II proceeds normally, so the first daughter cell yields two n+1 gametes and the second yields two n−1 gametes. Result: **100% abnormal gametes**, ½ (n+1) and ½ (n−1).

**Nondisjunction in meiosis II.** Meiosis I is normal. Then, in one of the two cells, the sister chromatids fail to separate at the centromere. That cell yields one n+1 gamete and one n−1 gamete, while the other cell yields two normal n gametes. Result: ¼ (n+1), ¼ (n−1) and ½ n.

![Nondisjunction of one chromosome pair in meiosis I (left) and in meiosis II in one cell (right)](/vault-assets/bv-07-ot-bien-nhiem-sac-the-2-en-b8d675a8.svg)

*Figure 2. Nondisjunction of one chromosome pair in meiosis I (left) and in meiosis II in one cell (right).*

**Table 1. Gametes and zygotes when one chromosome pair fails to separate (fertilization by a normal n gamete)**

| Case | Gametes | Gamete ratio | Resulting zygotes |
|---|---|---|---|
| Normal meiosis | n | 100% n | 2n |
| Nondisjunction in meiosis I | n+1, n−1 | ½ : ½ | ½ trisomic (2n+1) : ½ monosomic (2n−1) |
| Nondisjunction in meiosis II (one cell) | n+1, n−1, n | ¼ : ¼ : ½ | ¼ trisomic : ¼ monosomic : ½ normal |

The small simulation below checks the table. The two homologs are labeled A and a, and each consists of two identical sister chromatids.

```python
from fractions import Fraction
from collections import Counter

def meiosis(error=None):
    """One 2n cell, tracking a single homologous pair (homologs A and a).
    Returns 4 gametes; each gamete is a string of the chromatids it receives."""
    # Meiosis I: each homolog is a duplicated chromosome with 2 sister chromatids
    if error == "MI":
        daughters = [["A", "A", "a", "a"], []]      # homologs fail to separate
    else:
        daughters = [["A", "A"], ["a", "a"]]
    gametes = []
    for i, cell in enumerate(daughters):
        if error == "MII" and i == 0:              # sister chromatids stay together in 1 cell
            gametes += ["".join(cell), ""]
        elif len(cell) == 4:                       # the n+1 cell divides normally
            gametes += ["Aa", "Aa"]
        elif len(cell) == 2:
            gametes += [cell[0], cell[1]]
        else:                                      # cell that received no chromosome
            gametes += ["", ""]
    return gametes

def kind(g):
    return {0: "n−1", 1: "n", 2: "n+1"}[len(g)]

for case in (None, "MI", "MII"):
    gt = meiosis(case)
    counts = Counter(kind(g) for g in gt)
    ratio = {k: str(Fraction(v, 4)) for k, v in sorted(counts.items())}
    # fertilization by a normal (n) gamete: copies of this chromosome in the zygote
    zygotes = Counter({0: "2n−1", 1: "2n", 2: "2n+1"}[len(g)] for g in gt)
    print(f"{case or 'Normal':7} gametes {gt} -> {ratio} | zygotes {dict(zygotes)}")
```

Output:

```text
Normal  gametes ['A', 'A', 'a', 'a'] -> {'n': '1'} | zygotes {'2n': 4}
MI      gametes ['Aa', 'Aa', '', ''] -> {'n+1': '1/2', 'n−1': '1/2'} | zygotes {'2n+1': 2, '2n−1': 2}
MII     gametes ['AA', '', 'a', 'a'] -> {'n': '1/2', 'n+1': '1/4', 'n−1': '1/4'} | zygotes {'2n+1': 1, '2n−1': 1, '2n': 2}
```

Look at the n+1 gametes. A meiosis I error produces **Aa** gametes (two homologs, one from the grandfather and one from the grandmother), while a meiosis II error produces **AA** gametes (two sister chromatids). Researchers use exactly this difference in humans: they follow the inheritance of DNA polymorphisms to tell whether the extra chromosome came from the father or the mother, and from which division. The results show that most trisomies are maternal in origin, but the relative contribution of maternal meiosis I and meiosis II errors varies a great deal from chromosome to chromosome (Nagaoka et al., 2012).

<div class="callout callout-warning">
<p class="callout-title">Easy to confuse: "½ normal gametes"</p>

The ratio of ½ normal gametes holds only when the error occurs in meiosis II in **one** daughter cell. A meiosis I error gives 0% normal gametes. Another case also gives ½: an individual heterozygous for a structural mutation (one homolog carries a deletion, the other is normal) produces ½ gametes with the normal chromosome and ½ with the mutant one.

</div>

### 2.3. Errors in mitosis

Nondisjunction also happens in mitosis. If a few chromosomes fail to separate at anaphase, the daughter cells will be 2n+x and 2n−x. When this happens in somatic cells of an embryo, it produces a **mosaic**: an individual with two or more cell lines carrying different chromosome sets (Bộ GD&ĐT, n.d.). If **all** the replicated chromosomes fail to separate at the zygote's first mitotic division, the cell does not divide and becomes **one** 4n cell; this is one route to a tetraploid (Bộ GD&ĐT, n.d.). The cytoplasm does not divide, so no daughter cell ends up with zero chromosomes.

### 2.4. Consequences in humans

Hassold and Hunt (2001) describe aneuploidy (trisomy or monosomy) as the most common chromosome abnormality in humans, present in at least 5% of clinically recognized pregnancies. Most aneuploid pregnancies end in fetal death, which makes aneuploidy the leading genetic cause of miscarriage. Some survive to birth, and taken together, aneuploidy is the most common known cause of intellectual disability.

Nagaoka et al. (2012) estimate that aneuploid embryos make up at least 10% of pregnancies, and in women nearing the end of their reproductive years the figure may exceed 50%. The error almost always occurs in the egg. The maternal age effect comes from several interacting factors. One mechanism that has drawn attention is the gradual loss of **cohesin**, the protein complex that holds sister chromatids together. Cohesin is loaded onto chromosomes while the oocyte is still in the fetal ovary, but chromosome segregation happens many years later in the adult. Mouse models show that cohesin is lost with age and that this raises aneuploidy, but the authors caution against extrapolating directly to humans, because in women the trisomy rate starts rising at least a decade before menopause (Nagaoka et al., 2012).

**Table 2. Common aneuploidies in live births**

| Syndrome | Karyotype (ISCN) | First karyotype description |
|---|---|---|
| Down | 47,XX,+21 or 47,XY,+21 | Lejeune et al. (1959) |
| Edwards | 47,XX,+18 or 47,XY,+18 | Edwards et al. (1960) |
| Patau | 47,XX,+13 or 47,XY,+13 | Patau et al. (1960) |
| Klinefelter | 47,XXY | Jacobs & Strong (1959) |
| Turner | 45,X | Ford et al. (1959) |

Why these chromosomes? The genetics laboratory manual from Indira Gandhi National Open University (IGNOU) explains that chromosomes 13, 18 and 21 are small and carry few genes, so the imbalance from one extra copy is better tolerated (Indira Gandhi National Open University [IGNOU], n.d.). Standard karyotype notation is covered separately in [the article on chromosome banding and karyotypes](/en/blog/di-truyen-te-bao-nguoi-bang-nst-karyotype-va-hemoglobin/).

Not every case of Down syndrome comes from nondisjunction. Some people have 46 chromosomes but carry one chromosome formed by a Robertsonian translocation between chromosomes 14 and 21 (14q21q), so they have extra chromosome 21 material. This form is not linked to maternal age and can recur in a family, because a parent may carry the translocation in balanced form (IGNOU, n.d.). Translocations are discussed in Section 4.5.

### 2.5. Why aneuploidy is harmful

An extra chromosome means the dosage of every gene on it rises from 2 to 3 copies at once, while the rest of the genome stays at 2. Torres et al. (2008) review the molecular basis of the defects caused by aneuploidy and stress that it impairs the growth and development of the organism. Birchler and Veitia (2012) explain it with the gene balance hypothesis: many proteins work in macromolecular complexes, interaction networks and signaling pathways, so when the dosage of some components rises while the rest stay the same, the stoichiometry among them is thrown off and the whole system's function suffers.

### 2.6. Significance

The textbook names two points of significance: aneuploidy supplies raw material for evolution, and in plants, monosomics and nullisomics can be used to find which chromosome a gene sits on (Bộ GD&ĐT, n.d.). The classic example is jimsonweed (*Datura*). Blakeslee (1922) described variations in *Datura* caused by changes in chromosome number, and the textbook notes that trisomics have been found for all 12 chromosome pairs in this species, each with a different fruit shape (Bộ GD&ĐT, n.d.).

## 3. Polyploidy: multiplying the whole chromosome set

### 3.1. Autopolyploidy

**Autopolyploidy** is an increase in the haploid chromosome set of a single species by a whole-number multiple greater than 2n. There are **odd polyploids** (3n, 5n…) and **even polyploids** (4n, 6n…) (Bộ GD&ĐT, n.d.). A 2n gamete (from nondisjunction of all chromosomes in meiosis) fused with an n gamete gives a triploid. Two 2n gametes fused together give a tetraploid. A mitotic error in the zygote (Section 2.3) is the third route.

In the lab, polyploidy is usually induced with **colchicine**. This compound binds tubulin and disrupts microtubule dynamics, so the spindle does not form; the chromosomes have replicated but are not pulled to the two poles (IGNOU, n.d.).

<div class="callout callout-example">
<p class="callout-title">Try it in the lab</p>

The IGNOU lab manual soaks onion root tips (*Allium cepa*, 2n = 16) in colchicine solution, then stains and squashes them. Under the microscope you can find cells with more than 16 chromosomes, for example 3n and 4n cells (IGNOU, n.d.).

</div>

Odd polyploids almost never produce normal gametes, because in meiosis three copies of the same chromosome cannot be split evenly between two poles. This trait is used to breed seedless fruit such as grapes and watermelons (Bộ GD&ĐT, n.d.).

### 3.2. Allopolyploidy and wide hybridization with chromosome doubling

A hybrid between two species is usually sterile: the chromosome sets of the two species are not homologous, so they cannot pair in meiosis. If the hybrid's chromosome set is doubled, each chromosome gets a homologous partner to pair with, and the hybrid becomes fertile. An organism carrying the diploid sets of two species, written $2n_A + 2n_B$, is called an **allotetraploid**, one form of **allopolyploidy** (Bộ GD&ĐT, n.d.).

The classic experiment is Karpechenko's (1928) cross between radish (*Raphanus sativus*) and cabbage (*Brassica oleracea*), each with 2n = 18.

**Figure 3. Karpechenko's wide cross with chromosome doubling**

```mermaid
flowchart TB
    P["Radish Raphanus 2n = 18 (18R)<br/>× Cabbage Brassica 2n = 18 (18B)"] --> G["Gametes 9R and 9B"]
    G --> F1["F1: 9R + 9B<br/>no homologous partners → sterile"]
    F1 --> X["Chromosome set doubled"]
    X --> S["Allotetraploid 18R + 18B<br/>normal pairing → fertile"]
```

Bread wheat is a familiar agricultural example of allopolyploidy: its genome is allohexaploid, made of three closely related subgenomes A, B and D that descend from ancestral diploid species (Marcussen et al., 2014).

### 3.3. Polyploidy and speciation

An allotetraploid is reproductively isolated from both parent species from the very first generation, so polyploidy is a fast route to a new species. The question is how common that route is.

![Two estimates of the share of speciation events that involve a change in ploidy](/vault-assets/bv-07-ot-bien-nhiem-sac-the-1-en-a4e0e2e9.webp)

*Figure 4. Two estimates of the share of speciation events that involve a change in ploidy. Data: Otto & Whitton (2000); Wood et al. (2009).*

Otto and Whitton (2000) estimated that ploidy changes account for about 2–4% of speciation events in flowering plants and about 7% in ferns. Almost a decade later, Wood et al. (2009) combined chromosome-count data with phylogenies and arrived at much higher figures: 15% in flowering plants and 31% in ferns. In flowering plants, the two estimates differ by a factor of about four (Wood et al., 2009). The exact figure therefore remains open. What both studies agree on is that the rate is higher in ferns than in flowering plants.

Fast speciation, however, does not mean polyploid lineages diversify faster over the long run. Wood et al. (2009) found no direct evidence for this, and Otto and Whitton (2000) also concluded that convincing evidence was lacking.

### 3.4. Consequences and roles

Polyploid cells carry multiplied amounts of DNA, so the cells are larger, vegetative organs are bigger, and the plants grow and tolerate stress well (Bộ GD&ĐT, n.d.). According to Comai's (2005) review, polyploids can be surprisingly stable, but right after they form, the redundant gene copies interact at both the genetic and epigenetic levels and affect the phenotype. Polyploidy is common in plants and rare in animals (Bộ GD&ĐT, n.d.). Genome analyses also show that many eukaryotes, humans included, have polyploid ancestors (Comai, 2005). Applications in breeding are covered in [the article on plant and animal breeding](/en/blog/ung-dung-di-truyen-hoc-vao-chon-giong/).

## 4. Structural mutations: breaks, rejoining and misplaced crossing over

### 4.1. General mechanisms

The textbook describes structural mutations as, at bottom, a rearrangement of gene blocks within one chromosome or between chromosomes, caused by agents such as radiation, chemicals and viruses (Bộ GD&ĐT, n.d.). At the molecular level there are two main groups of mechanisms. The first is **breakage followed by faulty rejoining**. The second is **non-allelic homologous recombination** (NAHR): crossing over between two stretches of nearly identical sequence that sit at different positions (Gu et al., 2008). Stankiewicz and Lupski (2002) showed that **low-copy repeats** (LCRs), about 10–400 kb long and at least 97% identical, are the substrate for NAHR and cause a class of conditions they called genomic disorders, which result from abnormal gene dosage.

![The four types of structural chromosome mutation, illustrated with the gene order A–H](/vault-assets/bv-07-ot-bien-nhiem-sac-the-3-en-208fcbb6.svg)

*Figure 5. The four types of structural chromosome mutation, illustrated with the gene order A–H.*

### 4.2. Deletion

A deletion removes a segment of a chromosome. It lowers the number of genes, unbalances the genome and usually reduces viability or is lethal (Bộ GD&ĐT, n.d.). A human example is cri du chat ("cat's cry") syndrome, caused by loss of part of the short arm of chromosome 5, written 5p− (Bộ GD&ĐT, n.d.; IGNOU, n.d.). A deletion can come from a direct break or be a product of unequal crossing over (see 4.3). In crop breeding, **small deletions** can be induced to remove unwanted genes from a chromosome (Bộ GD&ĐT, n.d.).

### 4.3. Duplication

A duplication is a chromosome segment repeated one or more times, which raises the number of genes. The classic mechanism is **unequal crossing over** between two chromatids of a homologous pair. In 1925, Sturtevant analyzed the Bar locus in fruit flies and showed that unequal crossing over occurs there (Sturtevant, 1925). In 1936, Bridges confirmed that the Bar "gene" is actually a duplication (Bridges, 1936). The number of copies of this segment affects eye phenotype, an early illustration of the idea that gene copy number affects phenotype (Sturtevant, 1925).

**Figure 6. Unequal crossing over produces a duplication and a deletion at the same time**

```mermaid
flowchart TB
    A["Two chromatids ABCDEFG<br/>paired out of register"] --> B["Crossing over at two<br/>non-matching points"]
    B --> C["Chromatid 1: ABC DE DE FG<br/>duplication of DE"]
    B --> D["Chromatid 2: ABC FG<br/>deletion of DE"]
```

A duplication and a deletion are therefore the two mirror-image products of a single event. NAHR between LCRs is the molecular version of the same principle (Stankiewicz & Lupski, 2002).

The effect of a duplication can go either way. More gene copies can mean more gene product: in humans, the copy number of the salivary amylase gene *AMY1* correlates positively with the amount of enzyme in saliva, and populations with high-starch diets carry more *AMY1* copies on average (Perry et al., 2007). But under the gene balance hypothesis, if the duplicated gene encodes one component of a complex, raising its dosage alone can throw off the stoichiometry and reduce function (Birchler & Veitia, 2012). A duplication can thus either strengthen or weaken the expression of a trait.

Over the long run, duplication supplies raw material for new genes. Ohno (1970) laid the groundwork for this idea: one copy keeps the old function while the other is free to accumulate mutations. Zhang (2003) summarized the possible fates of duplicated genes: loss of function, division of the original function between the two copies, or a new function. Whole-genome duplication, from Section 3, is duplication on the largest possible scale (Comai, 2005).

### 4.4. Inversion

An inversion happens when a chromosome segment breaks off, turns 180° and rejoins, changing the gene order. A gene moved to a new position may stop working or change its activity level, and inversion heterozygotes may have reduced fertility (Bộ GD&ĐT, n.d.).

Kirkpatrick (2010) calls inversions a major engine of genome evolution. In heterozygotes, an inversion **suppresses recombination** within the inverted region: gametes carrying crossover products from that region are usually unbalanced and lost, so the alleles inside the inversion are passed on together as a block. If an inversion "captures" a few alleles that are jointly adapted to local conditions, it gains a selective advantage and can spread (Kirkpatrick, 2010). A well-studied example is the malaria mosquito: analysis of the polytene chromosomes of the *Anopheles gambiae* complex used fixed inversions to work out the relationships among seven species, and found populations with stable genetic differentiation within the same area, which suggests speciation in progress (Coluzzi et al., 2002).

### 4.5. Translocation

A translocation is an exchange of segments **within one chromosome** or **between nonhomologous chromosomes** (Bộ GD&ĐT, n.d.). An exchange of segments between two chromatids of a homologous pair is crossing over, whether normal or unequal as in 4.3, and is not called a translocation. Translocations change linkage groups (see [gene linkage and recombination](/en/blog/lien-ket-gen-va-hoan-vi-gen/)). Translocation heterozygotes usually have reduced fertility, because meiosis produces some unbalanced gametes (Bộ GD&ĐT, n.d.).

A famous medical example is the Philadelphia chromosome in chronic myeloid leukemia. Chromosome 22 in patients is shorter than normal, so it looks like a deletion. In 1973, Rowley used quinacrine fluorescence and Giemsa staining to show that the missing part of chromosome 22 is in fact attached to chromosome 9, meaning this is a **reciprocal translocation**, t(9;22) (Rowley, 1973).

Translocations also play a part in the evolution of chromosome number. Human chromosome 2 formed from an end-to-end fusion of two chromosomes in the ancestor we share with the great apes (chimpanzees, gorillas…). The evidence is that band 2q13 still holds two arrays of telomere repeats (TTAGGG) facing each other, a trace of the two chromosome ends that were joined (IJdo et al., 1991). A Robertsonian translocation (Section 2.4) is a different kind of chromosome fusion, one that happens around the centromeres of two acrocentric chromosomes.

Because translocation heterozygotes have reduced fertility, the textbook notes that insect strains carrying translocations can be used in pest control (Bộ GD&ĐT, n.d.). The idea was put forward as early as the 1960s, including the use of translocations to drive desirable genes into insect populations (Curtis, 1968).

**Table 3. The four types of structural chromosome mutation**

| | Deletion | Duplication | Inversion | Translocation |
|---|---|---|---|---|
| Feature | A segment is lost; fewer genes | A segment is repeated; more genes | A segment is turned 180°; gene order changes | Segments are exchanged within one chromosome or between nonhomologous chromosomes |
| Mechanism | Breakage; unequal crossing over | Unequal crossing over; NAHR | Breakage and rejoining | Breakage and rejoining at another site |
| Gene dosage | Lower | Higher | Unchanged | Unchanged (balanced form) |
| Sourced example | 5p− cri du chat (IGNOU, n.d.) | Bar in fruit flies (Bridges, 1936); *AMY1* (Perry et al., 2007) | *Anopheles gambiae* (Coluzzi et al., 2002) | t(9;22) (Rowley, 1973); human chromosome 2 (IJdo et al., 1991) |

## 5. Gene dosage: the common thread

The textbook asks why aneuploidy usually has more severe consequences than polyploidy (Bộ GD&ĐT, n.d.). One way to answer is to compute the **dosage ratio**: the number of copies of genes in the affected region divided by the number of copies of genes in the rest of the genome.

```python
# Dosage ratio: copies of a gene in the affected chromosome/segment divided by copies of genes in the rest of the genome
types = {
    # name: (copies in the affected region, copies in the rest of the genome)
    "Diploid 2n":                 (2, 2),
    "Trisomic 2n+1":              (3, 2),
    "Monosomic 2n−1":             (1, 2),
    "Triploid 3n":                (3, 3),
    "Tetraploid 4n":              (4, 4),
    "Duplication (1 homolog)":    (3, 2),
    "Deletion (1 homolog)":       (1, 2),
    "Balanced inversion/translocation": (2, 2),
}
for name, (region, rest) in types.items():
    print(f"{name:34} dosage ratio = {region}/{rest} = {region / rest:.2f}")
```

**Table 4. Gene dosage and main consequences by mutation type**

| Type | Dosage ratio (affected region : rest of genome) | Main consequence |
|---|---|---|
| Trisomic 2n+1 | 3 : 2 = 1.50 | Imbalance; many cases die in utero |
| Monosomic 2n−1 | 1 : 2 = 0.50 | Imbalance; usually severe |
| Triploid 3n, tetraploid 4n | 1.00 | Ratio kept; problems mainly in meiosis and reproduction |
| Duplication, deletion | 1.50 / 0.50 in that region | Local imbalance; severity depends on segment length |
| Balanced inversion, translocation | 1.00 | Dosage kept; reduced fertility, effects on the next generation |

Aneuploidy, deletions and duplications **skew the dosage ratio**. Polyploidy multiplies every gene equally and so **keeps the ratio** (Birchler & Veitia, 2012). Balanced inversions and translocations **keep dosage** but change gene positions and linkage groups. Their consequences therefore fall on meiosis: heterozygotes produce some unbalanced gametes and have reduced fertility (Bộ GD&ĐT, n.d.). This framework also helps explain why polyploidy is used so widely in breeding and has left such a large mark on genome evolution (see [evidence and mechanisms of evolution](/en/blog/bang-chung-va-co-che-tien-hoa/)).

## 6. Conclusion

All three groups of chromosome mutations come down to two questions: how chromosomes behave during cell division, and how gene dosage changes. When you meet a new type of mutation, you can ask exactly those two questions. Did the error happen in meiosis I or II, in one pair or in the whole set? What is the dosage ratio between the affected region and the rest of the genome? The two answers are usually enough to predict which gametes form and whether the consequences will be mild or severe. The next article, [mitosis, meiosis and gamete problems](/en/blog/nguyen-phan-giam-phan-va-bai-tap-giao-tu/), extends the gamete table from Section 2 to several chromosome pairs.

## Frequently asked questions

**Does nondisjunction in meiosis I or meiosis II give more normal gametes?** For one chromosome pair and one cell: a meiosis I error gives 0% normal gametes, and a meiosis II error in one daughter cell gives 50%.

**Why does the risk of Down syndrome rise with maternal age?** Segregation errors almost always occur in the egg, and the maternal age effect results from several factors; gradual loss of cohesin is one mechanism supported by mouse models (Nagaoka et al., 2012). Down syndrome caused by a Robertsonian translocation does not depend on maternal age.

**Why are triploid watermelons seedless?** Three copies of the same chromosome cannot be split evenly between two poles in meiosis, so almost no normal gametes form (Bộ GD&ĐT, n.d.).

## References

Birchler, J. A., & Veitia, R. A. (2012). Gene balance hypothesis: Connecting issues of dosage sensitivity across biological disciplines. *Proceedings of the National Academy of Sciences, 109*(37), 14746–14753. https://doi.org/10.1073/pnas.1207726109

Blakeslee, A. F. (1922). Variations in *Datura* due to changes in chromosome number. *The American Naturalist, 56*(642), 16–31. https://doi.org/10.1086/279845

Bộ Giáo dục và Đào tạo. (n.d.). *Sinh học 12* [Biology 12] (Bài 5: Nhiễm sắc thể và đột biến cấu trúc nhiễm sắc thể [Lesson 5: Chromosomes and structural chromosome mutations]; Bài 6: Đột biến số lượng nhiễm sắc thể [Lesson 6: Numerical chromosome mutations]). Nhà xuất bản Giáo dục Việt Nam [Vietnam Education Publishing House].

Bridges, C. B. (1916). Non-disjunction as proof of the chromosome theory of heredity. *Genetics, 1*(1), 1–52. https://doi.org/10.1093/genetics/1.1.1

Bridges, C. B. (1936). The Bar "gene" a duplication. *Science, 83*(2148), 210–211. https://doi.org/10.1126/science.83.2148.210

Coluzzi, M., Sabatini, A., della Torre, A., Di Deco, M. A., & Petrarca, V. (2002). A polytene chromosome analysis of the *Anopheles gambiae* species complex. *Science, 298*(5597), 1415–1418. https://doi.org/10.1126/science.1077769

Comai, L. (2005). The advantages and disadvantages of being polyploid. *Nature Reviews Genetics, 6*(11), 836–846. https://doi.org/10.1038/nrg1711

Curtis, C. F. (1968). Possible use of translocations to fix desirable genes in insect pest populations. *Nature, 218*(5139), 368–369. https://doi.org/10.1038/218368a0

Edwards, J. H., Harnden, D. G., Cameron, A. H., Crosse, V. M., & Wolff, O. H. (1960). A new trisomic syndrome. *The Lancet, 275*(7128), 787–790. https://doi.org/10.1016/S0140-6736(60)90675-9

Ford, C. E., Jones, K. W., Polani, P. E., de Almeida, J. C., & Briggs, J. H. (1959). A sex-chromosome anomaly in a case of gonadal dysgenesis (Turner's syndrome). *The Lancet, 273*(7075), 711–713. https://doi.org/10.1016/S0140-6736(59)91893-8

Gu, W., Zhang, F., & Lupski, J. R. (2008). Mechanisms for human genomic rearrangements. *PathoGenetics, 1*, Article 4. https://doi.org/10.1186/1755-8417-1-4

Hassold, T., & Hunt, P. (2001). To err (meiotically) is human: The genesis of human aneuploidy. *Nature Reviews Genetics, 2*(4), 280–291. https://doi.org/10.1038/35066065

IJdo, J. W., Baldini, A., Ward, D. C., Reeders, S. T., & Wells, R. A. (1991). Origin of human chromosome 2: An ancestral telomere-telomere fusion. *Proceedings of the National Academy of Sciences, 88*(20), 9051–9055. https://doi.org/10.1073/pnas.88.20.9051

Indira Gandhi National Open University. (n.d.). *BBCCL-122: Concepts in genetics (laboratory)* (Experiment 2: To observe polyploidy in colchicine treated squash of onion root tips; Experiment 5: Karyotyping).

Jacobs, P. A., & Strong, J. A. (1959). A case of human intersexuality having a possible XXY sex-determining mechanism. *Nature, 183*(4657), 302–303. https://doi.org/10.1038/183302a0

Karpechenko, G. D. (1928). Polyploid hybrids of *Raphanus sativus* L. × *Brassica oleracea* L. *Zeitschrift für Induktive Abstammungs- und Vererbungslehre, 48*(1), 1–85. https://doi.org/10.1007/BF01740955

Kirkpatrick, M. (2010). How and why chromosome inversions evolve. *PLoS Biology, 8*(9), Article e1000501. https://doi.org/10.1371/journal.pbio.1000501

Lejeune, J., Gautier, M., & Turpin, R. (1959). Étude des chromosomes somatiques de neuf enfants mongoliens. *Comptes Rendus Hebdomadaires des Séances de l'Académie des Sciences, 248*(11), 1721–1722. https://pubmed.ncbi.nlm.nih.gov/13639368/

Marcussen, T., Sandve, S. R., Heier, L., Spannagl, M., Pfeifer, M., International Wheat Genome Sequencing Consortium, Jakobsen, K. S., Wulff, B. B. H., Steuernagel, B., Mayer, K. F. X., & Olsen, O.-A. (2014). Ancient hybridizations among the ancestral genomes of bread wheat. *Science, 345*(6194), Article 1250092. https://doi.org/10.1126/science.1250092

Nagaoka, S. I., Hassold, T. J., & Hunt, P. A. (2012). Human aneuploidy: Mechanisms and new insights into an age-old problem. *Nature Reviews Genetics, 13*(7), 493–504. https://doi.org/10.1038/nrg3245

Ohno, S. (1970). *Evolution by gene duplication*. Springer. https://doi.org/10.1007/978-3-642-86659-3

Otto, S. P., & Whitton, J. (2000). Polyploid incidence and evolution. *Annual Review of Genetics, 34*, 401–437. https://doi.org/10.1146/annurev.genet.34.1.401

Patau, K., Smith, D. W., Therman, E., Inhorn, S. L., & Wagner, H. P. (1960). Multiple congenital anomaly caused by an extra autosome. *The Lancet, 275*(7128), 790–793. https://doi.org/10.1016/S0140-6736(60)90676-0

Perry, G. H., Dominy, N. J., Claw, K. G., Lee, A. S., Fiegler, H., Redon, R., Werner, J., Villanea, F. A., Mountain, J. L., Misra, R., Carter, N. P., Lee, C., & Stone, A. C. (2007). Diet and the evolution of human amylase gene copy number variation. *Nature Genetics, 39*(10), 1256–1260. https://doi.org/10.1038/ng2123

Rowley, J. D. (1973). A new consistent chromosomal abnormality in chronic myelogenous leukaemia identified by quinacrine fluorescence and Giemsa staining. *Nature, 243*(5405), 290–293. https://doi.org/10.1038/243290a0

Stankiewicz, P., & Lupski, J. R. (2002). Genome architecture, rearrangements and genomic disorders. *Trends in Genetics, 18*(2), 74–82. https://doi.org/10.1016/S0168-9525(02)02592-1

Sturtevant, A. H. (1925). The effects of unequal crossing over at the Bar locus in *Drosophila*. *Genetics, 10*(2), 117–147. https://doi.org/10.1093/genetics/10.2.117

Torres, E. M., Williams, B. R., & Amon, A. (2008). Aneuploidy: Cells losing their balance. *Genetics, 179*(2), 737–746. https://doi.org/10.1534/genetics.108.090878

Wood, T. E., Takebayashi, N., Barker, M. S., Mayrose, I., Greenspoon, P. B., & Rieseberg, L. H. (2009). The frequency of polyploid speciation in vascular plants. *Proceedings of the National Academy of Sciences, 106*(33), 13875–13879. https://doi.org/10.1073/pnas.0811575106

Zhang, J. (2003). Evolution by gene duplication: An update. *Trends in Ecology & Evolution, 18*(6), 292–298. https://doi.org/10.1016/S0169-5347(03)00033-8
