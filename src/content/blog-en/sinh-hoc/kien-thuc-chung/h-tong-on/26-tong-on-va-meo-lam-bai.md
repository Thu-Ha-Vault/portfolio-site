---
title: 'High School Biology Exam Shortcuts: Which Rules Hold and Which Need Conditions'
type: article
tags:
  - article
  - biology
  - genetics
  - fact-check
  - exam-review
section: Sinh học
folder: Sinh học / Kiến thức chung / H - Tổng ôn
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Sinh học/BV - 26 - Tổng ôn và mẹo làm bài
  (EN).md
url: /en/blog/tong-on-va-meo-lam-bai/
topic: biology
updated: '2026-12-16'
date: '2026-12-08'
status: draft
order: 26
lang: en
translationUrl: /blog/tong-on-va-meo-lam-bai/
translationTitle: 'Mẹo làm bài Sinh học 12: quy tắc nào đúng, quy tắc nào cần thêm điều kiện'
description: >-
  35 grade 12 biology exam shortcuts graded by accuracy, with conditions and
  sources: pedigrees, crossing over, the 30 nm fiber, biomagnification.
isIndex: false
---
Biology exam shortcuts are quick rules about pedigrees, genotype counts, chromosome structure or biomagnification that let you answer a multiple-choice question in a few seconds. This review sorts 35 common shortcuts from the Vietnamese high school biology curriculum into four grades: correct, correct but simplified, outdated and wrong, each grade backed by primary literature with a DOI. Most of the rules hold up within the scope of the syllabus. The trouble starts when a condition gets dropped: the cross Ab/aB × Ab/ab gives 7 genotypes only when crossing over happens in the Ab/aB parent, and the 30 nm chromatin fiber is not consistently seen in intact cells. The review is written for students preparing for Vietnam's national high school graduation exam, for students in specialized biology programs, and for teachers who want a sourced reference table.

<div class="callout callout-note">
<p class="callout-title">Quick summary</p>

- 35 shortcuts: 21 correct, 12 correct but simplified, 1 partly outdated, 1 wrong.
- The 11 → 30 → 300 → 700 → 1400 nm ladder is a model built from isolated chromatin, not a picture taken inside a cell.
- The number of genotypes under crossing over depends on which sex recombines; a short Python script reproduces all ten sample crosses.
- Harmful dominant alleles never disappear completely, because new mutations keep adding them back.

</div>

## 1. Exam shortcuts and the four-grade scale

An exam shortcut squeezes a chunk of knowledge into one sentence: "unaffected parents with an affected child means the disease is recessive." Short sentences are easy to remember, but they lose their conditions. That one is true only when the disease is controlled by a single gene, everyone who carries the disease allele shows the trait, and no new mutation has arisen in the family. Exam questions usually assume all three, so the shortcut gives the right answer. Outside the exam, the same rule can lead to a wrong conclusion about a real family.

This review treats every shortcut as a hypothesis and asks three questions: does any primary source support it, what does it quietly assume, and has a counterexample been documented? Based on the answers, each shortcut lands in one of four grades.

**Table 1.** The four-grade scale

| Grade | Meaning | Example |
|---|---|---|
| **C** – Correct | Correct at high school level without extra conditions | Simultaneous transcription and translation in bacteria |
| **CS** – Correct but simplified | Correct once one or two conditions are added; documented counterexamples exist | "Trp is encoded by only one codon": false in human mitochondria |
| **O** – Outdated | Once the standard view, now challenged by newer evidence | A regular 30 nm chromatin fiber inside the nucleus |
| **W** – Wrong | False in the general case, or wrong in direction or number | "Harmful dominant alleles are completely eliminated" |

## 2. How the shortcuts were graded

Sources were ranked in this order: primary research (such as the nucleosome crystal structure of Luger et al., 1997, or Ingram's 1957 hemoglobin analysis), then reviews and meta-analyses, and textbooks last. Every source in this review has a DOI or a URL you can look up. A two-part shortcut can get two grades. For example, "recessive alleles are not completely eliminated" is correct, while "dominant alleles are completely eliminated" is wrong.

Computational shortcuts have no paper to cite: the number of genotypes in a cross follows logically from segregation and recombination. The way to check them is to enumerate with a small program: generate every gamete, pair every combination, merge identical genotypes, then count.

```mermaid
flowchart TB
    A["Exam shortcut"] --> B["Find the hidden conditions"]
    B --> C["Check primary sources or enumerate with code"]
    C --> D["Assign grade C / CS / O / W"]
```

The grading is a judgment against these criteria, not an experimental result. The calculations only recheck the combinatorial logic; they do not replace actual breeding experiments.

## 3. Chromosome structure: the 11–1400 nm ladder and the nucleosome

Background material is in the article on [cytoplasm, organelles and the nucleus](/en/blog/te-bao-chat-bao-quan-va-nhan-te-bao/).

### 3.1. Does the 30 nm chromatin fiber exist in cells?

Shortcut: DNA wraps around histones to form nucleosomes; a string of nucleosomes makes the 11 nm basic fiber, which coils into the 30 nm chromatin fiber, then a 300 nm supercoiled fiber, a 700 nm chromatid, and a metaphase chromosome about 1400 nm across. **Grade: O at the 30 nm step, CS for the ladder as a whole.**

The 30 nm fiber has a clear experimental origin. Finch and Klug (1976) cut chromatin out of nuclei with micrococcal nuclease, placed the isolated fragments in a solution containing Mg²⁺, and saw them coil into a spring-like fiber, which became the solenoid model. That was an in vitro observation, on chromatin removed from the cell, under ionic conditions chosen by the experimenters.

Once methods arrived that could look at chromatin in something close to its native state, the 30 nm fiber became hard to find:

**Table 2.** The textbook model versus near-native observations

| Study | Sample and method | Result |
|---|---|---|
| Finch & Klug (1976) | Isolated chromatin, Mg²⁺ solution | Regular solenoid fiber, the basis of the 30 nm model |
| Eltsov et al. (2008) | Cryo-EM of vitreous sections of metaphase chromosomes in cells | Data do not support a 30 nm fiber |
| Nishino et al. (2012) | Cryo-EM and X-ray scattering, mitotic chromosomes from HeLa cells | No regular structure larger than 11 nm; nucleosome fibers fold irregularly |
| Ou et al. (2017) | ChromEMT, intact cells | Disordered, flexible chains 5–24 nm in diameter, in both interphase and mitosis |

Ou et al. (2017) themselves describe the 11 → 30 → 120 → 300–700 nm sequence as a hierarchical model built from in vitro structures and electron microscopy studies. For students, this does not mean dropping the 11–1400 nm ladder from exam answers, because questions still follow the textbook. The accurate way to remember it is "according to the textbook model…", plus one sentence: studies inside cells from 2008 to 2017 did not find a regular 30 nm fiber. One more common misreading: 1400 nm is the width of the whole metaphase chromosome with its two chromatids, not the thickness of a single fiber.

### 3.2. How many base pairs are in a nucleosome?

Shortcut: "a nucleosome has about 146 base pairs wrapped 1¾ turns around 8 histone molecules." **Grade: C (with rounding).**

Luger et al. (1997) solved the crystal structure of the nucleosome core particle at 2.8 Å resolution, with 146 base pairs of DNA wound in a superhelix around the histone octamer. Davey et al. (2002) published a 1.9 Å structure using a 147 bp DNA fragment, one pair longer. Both 146 and 147 therefore have a source, and neither number is wrong if it shows up on an exam. The number of turns is usually rounded; what matters is that the DNA wraps fewer than two full turns around the eight-histone core.

## 4. DNA replication, transcription, translation and the genetic code

From structure we move to the processes that read and copy DNA; background is in the article on [DNA replication, transcription and translation](/en/blog/nhan-doi-dna-phien-ma-va-dich-ma/).

**Okazaki fragments are longer in prokaryotes than in eukaryotes (C).** Okazaki et al. (1968) showed that newly made DNA first appears as short pieces. According to the review by Balakrishnan and Bambara (2013), prokaryotic Okazaki fragments are about 1200 nucleotides long, while eukaryotic ones are much shorter, with a length set by the nucleosome repeat. Smith and Whitehouse (2012) gave direct evidence in the yeast *Saccharomyces cerevisiae*: Okazaki fragment length matches the nucleosome repeat, and the junctions sit preferentially near nucleosome midpoints. That points to lagging-strand synthesis running in step with nucleosome reassembly.

**Mitochondrial DNA replicates independently of the nucleus (C, if "independently" is read correctly).** Bogenhagen and Clayton (1977) labeled newly synthesized DNA in mouse L cells and found that mitochondrial DNA molecules are picked at random for replication throughout the cell cycle, while nuclear DNA replicates only in S phase. "Independent" here refers to timing and to how molecules are chosen: one molecule can replicate twice while another has not replicated at all.

**"Cells that don't divide don't replicate their DNA" (CS).** In a typical cell cycle, replication comes before division. But in endoreplication cycles, cells copy their DNA many times without dividing (Edgar & Orr-Weaver, 2001), and mitochondrial DNA also replicates out of step with division. The shortcut holds only with the qualifier "for nuclear DNA, in an ordinary cell cycle."

**Transcription and translation happen at the same time in prokaryotes (C).** Bacteria have no nuclear envelope, so ribosomes can attach to an mRNA while it is still being made. Miller et al. (1970) photographed active bacterial genes under the electron microscope and concluded that in *Escherichia coli*, translation is coupled to transcription.

**Met and Trp each have only one codon; the number of codons equals $n^3$ (CS).** In the standard genetic code, methionine has only AUG and tryptophan only UGG. Human mitochondria use a different table: Barrell et al. (1979) found that UGA, a stop codon in the standard code, encodes tryptophan. The vertebrate mitochondrial code compiled by NCBI lists four differences: AUA codes for methionine instead of isoleucine, UGA codes for tryptophan, and AGA and AGG are stop codons instead of arginine (Elzanowski & Ostell, n.d.). So in human mitochondria, Met has two codons (AUG, AUA) and so does Trp (UGG, UGA).

The formula $n^3$ ($n$ is the number of nucleotide types) assumes a triplet code in which every combination occurs: $4^3 = 64$. The companion rule "codons that specify amino acids = $n^3$ minus the stop codons" is logically sound, but the number of stop codons depends on the code: 3 in the standard code, 4 in the vertebrate mitochondrial code.

## 5. Checking a table of 10 crosses with Python

This part you can verify entirely on your own, without trusting any source. Background is in the articles on [Mendel's laws](/en/blog/quy-luat-mendel/), [gene linkage and crossing over](/en/blog/lien-ket-gen-va-hoan-vi-gen/) and [gamete problems](/en/blog/nguyen-phan-giam-phan-va-bai-tap-giao-tu/).

The "cross → number of genotypes, number of phenotypes" table is the most memorized kind of shortcut. Instead of trusting the table, you can rebuild it in three steps:

1. An individual heterozygous for two linked genes produces two parental gamete types, each at $(1-f)/2$, and two recombinant gamete types, each at $f/2$ ($f$ is the recombination frequency; with no crossing over, $f = 0$).
2. Pair every male gamete with every female gamete, multiply the frequencies, and normalize genotypes (AB/ab and ab/AB are the same).
3. Count genotypes, assign phenotypes assuming complete dominance, and count phenotypes.

```python
from collections import Counter
from fractions import Fraction
from itertools import product

def gametes(genotype, f=0):
    """Gamete frequencies for a double heterozygote with linked genes; f: recombination frequency."""
    f = Fraction(f)
    h1, h2 = genotype.split('/')
    g = Counter()
    for h in (h1, h2):                        # parental gametes
        g[h] += (1 - f) / 2
    for h in (h1[0] + h2[1], h2[0] + h1[1]):  # recombinant gametes
        g[h] += f / 2
    return {k: v for k, v in g.items() if v > 0}

def phenotype(gt):                            # complete dominance
    h1, h2 = gt.split('/')
    a = 'A-' if 'A' in h1[0] + h2[0] else 'aa'
    b = 'B-' if 'B' in h1[1] + h2[1] else 'bb'
    return a + b

def cross(male, female, f_male=0, f_female=0):
    gts = Counter()
    for (x, px), (y, py) in product(gametes(male, f_male).items(),
                                    gametes(female, f_female).items()):
        gts['/'.join(sorted([x, y]))] += px * py   # AB/ab ≡ ab/AB
    phs = Counter()
    for gt, p in gts.items():
        phs[phenotype(gt)] += p
    return gts, phs

f = Fraction(1, 5)                     # f = 20%, for illustration only
gts, phs = cross("Ab/aB", "Ab/ab", f, 0)   # crossing over in the Ab/aB parent
print(len(gts), len(phs))              # 7 4
gts, phs = cross("Ab/aB", "Ab/ab", 0, f)   # crossing over only in the Ab/ab parent
print(len(gts), len(phs))              # 4 3
```

Single-gene crosses (Aa × Aa and so on) can be checked with the same functions by keeping the second locus homozygous (AB/aB × AB/aB in place of Aa × Aa).

**Table 3.** Number of genotypes and phenotypes among offspring, by enumeration; complete dominance; $f = 20\%$ where crossing over occurs. Phenotype ratios are in the order A-B- : A-bb : aaB- : aabb, with zero classes omitted.

| # | Cross | Crossing over | Genotypes | Phenotypes | Phenotype ratio |
|---|---|---|---|---|---|
| 1 | Aa × Aa | – | 3 | 2 | 3 : 1 |
| 2 | Aa × AA | – | 2 | 1 | 1 |
| 3 | Aa × aa | – | 2 | 2 | 1 : 1 |
| 4 | AA × aa | – | 1 | 1 | 1 |
| 5 | AB/ab × AB/ab | none | 3 | 2 | 3 : 1 |
| 6 | AB/ab × Ab/aB | none | 4 | 3 | 2 : 1 : 1 |
| 7 | ♂ AB/ab × ♀ AB/ab | in ♀ | 7 | 4 | 70 : 5 : 5 : 20 (%) |
| 8 | ♂ Ab/aB × ♀ AB/ab | in ♀ | 7 | 3 | 2 : 1 : 1 |
| 9 | ♂ Ab/aB × ♀ AB/ab | both sexes | 10 | 4 | 54 : 21 : 21 : 4 (%) |
| 10a | Ab/aB × Ab/ab | in the Ab/aB parent | 7 | 4 | 30 : 45 : 20 : 5 (%) |
| 10b | Ab/aB × Ab/ab | only in the Ab/ab parent | 4 | 3 | 1 : 2 : 1 |

Three takeaways. First, the cross Ab/aB × Ab/ab "with crossing over" has two answers. The Ab/ab parent is homozygous bb, so even if crossing over happens, its gametes are still only Ab and ab. Only when the Ab/aB parent recombines do the new gametes AB and ab appear, giving 7 genotypes and 4 phenotypes. The general rule: **crossing over only matters in an individual heterozygous at both loci**.

Second, the number of genotype classes stays the same for any $f$ (with $0 < f < 50\%$), but the proportions change. In cross 9, if you count cells in a Punnett square, AB/ab and Ab/aB each come from two gamete pairings. Cell counts are not true proportions, though, because parental and recombinant gametes occur at different frequencies: computed with the `cross` function, each of these genotypes makes up $f(1-f)/2$, or 8% when $f = 20\%$.

Third, cross 8 produces no aabb because the Ab/aB father does not recombine and so makes no ab gametes. That is the basis of the shortcut "a repulsion-phase Ab/aB parent with no aabb offspring means complete linkage" (**C**, when the Ab/aB individual is the one in the cross).

<div class="callout callout-warning">
<p class="callout-title">Common mistake</p>

The question says "with crossing over" but doesn't say in which sex. Before you look anything up, figure out which parent is heterozygous at both loci: only crossing over in that parent changes the result.

</div>

A question that often gets mixed up with this one is the number of genotypes **in a population**. If an autosome carries $k$ loci with 2 alleles each, there are $r = 2^k$ chromosome types and $r(r+1)/2$ genotypes. With 3 loci, $r = 8$ and the number of genotypes is $8 \times 9 / 2 = 36$.

Two related shortcuts. "The number of linkage groups equals the number of chromosomes in a gamete ($n$)" holds for the homogametic sex. In the heterogametic XY sex, X and Y carry largely different sets of genes, so they need separate treatment when you count linkage groups (**CS**). "One AB/ab spermatocyte with a crossover between the two loci gives 4 gamete types in a 1:1:1:1 ratio" is **C**: crossing over involves two of the four chromatids, so the four sperm include two parental and two recombinant gametes.

![The two ways chromosomes of an AaBb cell can line up in meiosis I, giving 2 Ab : 2 aB or 2 AB : 2 ab gametes](/vault-assets/hinh-hai-cach-sap-xep-nst-o-giam-phan-te-bao-aabb-en-1d2377b4.svg)

## 6. Mutation and variation

Background: [gene mutations](/en/blog/dot-bien-gen/) and [chromosomal mutations](/en/blog/dot-bien-nhiem-sac-the/). All three shortcuts in this section get a **C**, because they follow directly from definitions.

Exchange of homologous segments between two sister chromatids creates no variation, because the two chromatids are identical. When two chromatids pair out of register and then cross over, which is called unequal crossing over, one chromatid gains a segment and the other loses it: a duplication and a deletion arise at the same time. The classic example is the Bar locus in the fruit fly *Drosophila*, where Sturtevant (1925) analyzed the consequences of unequal crossing over.

"Chromosomal mutations can change the number of genes, gene mutations can't": a gene mutation changes the sequence within one gene, while a deletion or duplication removes or adds a whole segment that may contain many genes.

"Failure of the whole chromosome set to separate at a growing tip produces a mosaic": the error happens during mitosis in a group of cells, so only the descendants of that group become polyploid, and the organism ends up with two kinds of tissue.

## 7. Population genetics and natural selection

This section contains the only shortcut graded W. Background: [population genetics](/en/blog/di-truyen-hoc-quan-the/) and [evidence for and mechanisms of evolution](/en/blog/bang-chung-va-co-che-tien-hoa/).

### 7.1. Why don't harmful dominant alleles disappear completely?

Shortcut: "harmful dominant mutations are quickly (and completely) removed from the population by selection, while recessive alleles are not completely removed." **Grade: the recessive part is C; the "dominant alleles are completely removed" part is W.**

Recessive alleles hide in heterozygotes, where they are not expressed and so escape selection. When an allele is rare, almost every copy sits in a heterozygote, and its frequency falls very slowly. Selection works far better against a dominant allele, because everyone who carries it expresses it. But "completely removed" ignores new mutation: every generation, normal alleles can mutate into the harmful dominant allele at a small rate $\mu$. Selection removes, mutation adds, and the frequency settles at a low equilibrium rather than at 0. Haldane (1935) used this mutation–selection balance argument to estimate the mutation rate of a human gene, using hemophilia.

Figure 1 simulates this with a deterministic model: a harmful dominant allele cuts reproductive success by 50% ($s = 0.5$) in both homozygotes and heterozygotes, starting at a frequency of 0.1. With no new mutation, the frequency drops to about $10^{-13}$ after 40 generations. With new mutation at $\mu = 10^{-5}$ per generation, the frequency levels off near $2 \times 10^{-5}$, exactly $\mu/s$.

![Frequency of a harmful dominant allele over 40 generations, with and without recurrent mutation](/vault-assets/bv-26-tong-on-va-meo-lam-bai-1-en-01e70593.webp)
*Figure 1. Frequency of a harmful dominant allele over 40 generations, with and without recurrent mutation. Deterministic simulation with illustrative parameters (s = 0.5; μ = 10⁻⁵; starting frequency 0.1), not real population data.*

A real example is achondroplasia, a dominant condition. According to Horton et al. (2007), more than 95% of patients carry the same point mutation in the *FGFR3* gene, and more than 80% of cases are new mutations: the parents are unaffected. The condition shows up in every generation not because selection "misses" it but because mutation keeps creating new alleles. More broadly, Agrawal and Whitlock (2012) review the concept of mutation load: populations always carry many harmful alleles at low frequency, most with small effects, kept there by the balance between mutation and selection.

### 7.2. Haploid bacteria

The shortcut "bacteria are haploid, so dominant and recessive alleles are both expressed and eliminated equally" is **C**. For a gene on a single-copy chromosome, each gene has only one allele, so dominance and recessiveness lose their meaning and selection acts directly on every allele.

## 8. Pedigree shortcuts and human genetic disease

The last two sections explained why new mutations matter; pedigree shortcuts are where that directly changes the conclusion. Background: [human genetics](/en/blog/di-truyen-hoc-nguoi-va-di-truyen-y-hoc/), [sex-linked inheritance](/en/blog/di-truyen-lien-ket-voi-gioi-tinh/) and [extranuclear inheritance](/en/blog/di-truyen-ngoai-nhan-moi-truong-va-bien-di/).

### 8.1. Shortcuts for pedigree problems

Pedigree shortcuts rest on one shared model: the disease is caused by a single nuclear gene, the allele is always expressed (complete penetrance), and there are no new mutations. Within that model the shortcuts are correct; outside it, each one has counterexamples.

**Table 4.** Pedigree shortcuts, their hidden conditions and counterexamples

| Shortcut | Grade | Counterexample when the condition is dropped | Source |
|---|---|---|---|
| Unaffected parents, affected child ⇒ recessive | CS | A new dominant mutation in the child; a parent carries the dominant allele but doesn't express it | Veltman & Brunner (2012); Cooper et al. (2013) |
| Affected parents, unaffected child ⇒ dominant | C | – | – |
| Affected father → all daughters affected ⇒ X-linked dominant | CS | A small family fits by chance; a daughter carries the allele but doesn't express it | Cooper et al. (2013) |
| Affected mother → all sons affected ⇒ X-linked recessive | CS | As above; mitochondrial genes also produce an "affected mother, all children affected" pattern | – |
| Recessive disease, unaffected father, affected daughter ⇒ autosomal | C | – | – |
| Affected father → all sons affected ⇒ Y-linked | CS | "Hairy ears" was long considered Y-linked; molecular data don't support it | Lee et al. (2004) |

New (de novo) mutations are the most common source of counterexamples; Veltman and Brunner (2012) review their role in many human genetic diseases. Achondroplasia from section 7.1 is a case in point: most affected children have unaffected parents even though the condition is dominant, so applying the first shortcut mechanically would wrongly conclude it is recessive. The second source is reduced penetrance: Cooper et al. (2013) compiled many diseases in which genotype does not predict phenotype. One person who carries the allele without showing it "breaks" the chain of inheritance and defeats the "all daughters" and "all sons" shortcuts.

The Y-linkage shortcut calls for the most caution. Hairy ears, the trait of tufts of hair on the rim of the ear, used to be a textbook example of Y-linkage; Lee et al. (2004) analyzed Y haplogroups in a group of South Indian men and found no association with Y lineage. One family that fits the rule is not enough to conclude a gene sits on the Y chromosome. Finally, mitochondrial genes are inherited through the mother: she passes them to all her children and the father passes none, so they follow none of the rules in the table.

### 8.2. The sickle cell mutation: say which strand

Shortcut: "sickle cell anemia is caused by a base-pair substitution in codon 6 of the β-globin chain, Glu to Val." **Grade: C, once you state the strand direction and numbering system.**

Pauling et al. (1949) called it a "molecular disease": the hemoglobin of patients (HbS) differs from normal hemoglobin (HbA). Ingram (1957) identified the chemical difference between the two, and today the disease is described as caused by mutation in the *HBB* gene, which encodes the β-globin chain (Kato et al., 2018). The ClinVar database records this variant (accession VCV000015333) in HGVS nomenclature as NM_000518.5(HBB):c.20A>T (p.Glu7Val), along with the older names p.Glu6Val and HbS (National Center for Biotechnology Information [NCBI], n.d.).

"Position 6" is the traditional numbering, counted from the mature protein, so it leaves out the initiator methionine. HGVS counts the methionine, so it writes position 7. "c.20A>T" means that on the coding strand (same sequence as the mRNA, with T in place of U), nucleotide 20, counted from the A of the start codon, changes from A to T. Nucleotide 20 is the middle base of codon 7, so the Glu codon (GA_) becomes a Val codon (GT_).

**Table 5.** One mutation, two ways to write the base pair

| Read from | Before → after | Written as |
|---|---|---|
| Coding strand first | A–T → T–A | A-T → T-A |
| Template strand first | T–A → A–T | T-A → A-T |

On an exam, the safest answer is "an A-T pair replaced by a T-A pair (reading the coding strand)."

### 8.3. Phenylketonuria

The shortcut "phenylketonuria is caused by a missing enzyme that converts phenylalanine to tyrosine" is **C**. Phenylketonuria is the most common inborn error of amino acid metabolism, caused by mutations in the gene for the enzyme phenylalanine hydroxylase (Blau et al., 2010). Phenylalanine builds up in the blood and, without treatment, causes irreversible neurological damage.

## 9. Physiology: blood pressure, heart valves, respiration

Background: [circulation and homeostasis](/en/blog/tuan-hoan-va-can-bang-noi-moi/) and [photosynthesis and respiration](/en/blog/quang-hop-va-ho-hap-o-thuc-vat/).

Shortcut for blood pressure control: blood pressure rises → pressure receptors in blood vessels → cardiovascular control center in the medulla → heart and blood vessels → the heart slows and beats less forcefully, vessels dilate → blood pressure returns to normal. **Grade: C.** This is the arterial baroreflex, a negative feedback loop reviewed long ago (Kirchheim, 1976; Benarroch, 2008). Exams like to test the order of the four links: receptor, control center, effector, response.

![Negative feedback loop that keeps blood pressure stable: receptors, medulla control center, heart and blood vessels](/vault-assets/hinh-vong-dieu-hoa-nguoc-duy-tri-huyet-ap-en-d6f2aa52.svg)

The shortcut "a leaky atrioventricular valve → blood flows back into the atrium → less blood enters the arteries → the heart beats faster to compensate → heart failure" is **CS**: the causal chain points the right way, but it compresses many compensatory mechanisms that play out over a long time.

Respiration shortcut: in C₆H₁₂O₆ + 6O₂ → 6CO₂ + 6H₂O, the oxygen from O₂ ends up in H₂O, not in CO₂. **Grade: C.** O₂ is the final electron acceptor of the electron transport chain and is reduced to water; the carbon in CO₂ comes from glucose through earlier reactions.

## 10. Ecology: biomes, energy pyramids, biomagnification

Background: [ecosystems and the biosphere](/en/blog/he-sinh-thai-va-sinh-quyen/).

**Biomes from the poles to the equator (CS).** The sequence tundra → boreal coniferous forest (taiga) → temperate deciduous forest → tropical rainforest is right for a transect through humid regions, but it skips deserts, grasslands and savannas. Biomes depend on both temperature and rainfall, so two places at the same latitude can be forest or desert.

**Energy pyramids are wide at the base and narrow at the top (C).** Lindeman (1942) laid the foundation for viewing ecosystems as energy flowing through trophic levels: at each level, most energy is lost to respiration and to material that isn't eaten, so an energy pyramid can never be inverted.

**Biomagnification (CS, correct for persistent, hard-to-excrete substances).** Biomagnification is the increase in a substance's concentration in organisms at successively higher trophic levels. The classic field evidence is DDT: Woodwell et al. (1967) measured DDT residues in a salt marsh on the south shore of Long Island (USA) and found concentrations rising by more than three orders of magnitude, from 0.04 ppm in plankton to 75 ppm in a gull.

For mercury, Lavoie et al. (2013) compiled 69 studies covering 205 aquatic food webs and measured biomagnification with the trophic magnification slope (TMS): the regression slope of log₁₀ mercury concentration against δ¹⁵N, an isotope index that rises with trophic level. The mean TMS for methylmercury was 0.24 ± 0.08 (range 0.08–0.53), about 1.5 times that of total mercury (0.16 ± 0.11).

![Relative concentration predicted from the mean slopes in Lavoie et al](/vault-assets/bv-26-tong-on-va-meo-lam-bai-2-en-7de020a8.webp)
*Figure 2. Relative concentration predicted from the mean slopes in Lavoie et al. (2013): with TMS = 0.24, methylmercury concentration rises about 83-fold when δ¹⁵N increases by 8‰; with the total mercury TMS of 0.16, about 19-fold. The lines illustrate the equation; they are not measured data.*

The shortcut's hidden condition is that the substance must be persistent and hard to excrete. Kelly et al. (2007) showed that some moderately hydrophobic chemicals do not biomagnify in aquatic food webs but biomagnify strongly in food webs that include air-breathing animals, humans among them, because those chemicals are hard to eliminate through exhaled air. Biomagnification therefore depends on both the chemical's properties and the structure of the food web.

**"Many narrow niches: tropical forests" (CS).** Tropical rainforests have a great many coexisting species, so each species tends to specialize in a narrow slice of resources. This is a tendency, not a law for every species.

## 11. Plant and animal breeding, and microscope practice

"Crossing different inbred lines produces hybrid vigor" is **C** as a description of the phenomenon: F1 hybrids between two pure lines often outperform their parents in some traits (see [applying genetics to breeding](/en/blog/ung-dung-di-truyen-hoc-vao-chon-giong/)).

For a light microscope, total magnification equals eyepiece times objective (**C**): a ×10 eyepiece with a ×40 objective gives 400×. The ×100 objective is rarely used in high school because it is an oil-immersion lens and needs a drop of immersion oil between the slide and the lens. The article on [zebrafish embryos](/en/blog/danh-gia-tac-dong-cua-propylene-glycol-pg-len-su-phat-trien-phoi-ca-ngua-van/) is an example of microscopy used in real research.

## 12. Reviewing with learning science

The results above suggest what to study: rules together with their conditions and counterexamples. Learning science tells you how to review.

**Retrieval practice.** Roediger and Karpicke (2006) had students read a passage and then either reread it or take a recall test. On a test 5 minutes later, the rereading group remembered more; on tests after 2 days and 1 week, the testing group remembered clearly more. A meta-analysis by Adesope et al. (2017) reinforces the conclusion that self-testing helps learning more than many other review methods.

**Spaced practice.** Cepeda et al. (2006) synthesized 839 assessments from 317 experiments and found that splitting study time into several separated sessions improves retention compared with cramming; most of the data came from verbal memory tasks. Dunlosky et al. (2013) evaluated ten learning techniques and rated practice testing and distributed practice as high utility.

<div class="callout callout-example">
<p class="callout-title">A three-sided review card</p>

Side 1: the rule ("unaffected parents, affected child ⇒ recessive").
Side 2: the conditions (one gene, complete penetrance, no new mutations).
Side 3: one counterexample (achondroplasia: a dominant condition, more than 80% new mutations).
Review on a spaced schedule, and answer before you flip the card.

</div>

## 13. Summary table and conclusion

**Table 6.** The 35 shortcuts and their grades

| Shortcut | Grade |
|---|---|
| The 11 → 30 → 300 → 700 → 1400 nm ladder | O (30 nm) / CS |
| Nucleosome: 146 bp, fewer than 2 turns, 8 histones | C |
| Okazaki fragments longer in prokaryotes than eukaryotes | C |
| Mitochondrial DNA replicates independently of the nucleus | C |
| No division means no replication | CS |
| Simultaneous transcription and translation in prokaryotes | C |
| Met and Trp each have one codon | CS |
| Number of codons $n^3$; amino acid codons = $n^3$ − stop codons | CS |
| Crosses 1–9 (Table 3) | C |
| Ab/aB × Ab/ab with crossing over → 7 genotypes / 4 phenotypes | CS |
| Number of linkage groups = $n$ | CS |
| Ab/aB with no aabb offspring ⇒ complete linkage | C |
| One spermatocyte with a crossover → 1:1:1:1 | C |
| Exchange of homologous / non-homologous segments | C |
| Chromosomal mutations change gene number, gene mutations don't | C |
| Nondisjunction at a growing tip → mosaic | C |
| Harmful recessive alleles are not completely eliminated | C |
| Harmful dominant alleles are completely eliminated | W |
| Haploid bacteria: dominant and recessive eliminated equally | C |
| Unaffected parents, affected child ⇒ recessive | CS |
| Affected parents, unaffected child ⇒ dominant | C |
| Affected father → all daughters affected ⇒ X-linked dominant; affected mother → all sons affected ⇒ X-linked recessive | CS |
| Recessive disease, unaffected father, affected daughter ⇒ autosomal | C |
| Affected father → all sons affected ⇒ Y-linked | CS |
| HbS: one base-pair substitution in codon 6, Glu → Val | C (state the strand) |
| Phenylketonuria: missing enzyme converting Phe → Tyr | C |
| Baroreflex | C |
| Leaky atrioventricular valve → heart failure | CS |
| O from O₂ ends up in H₂O | C |
| Sequence of biomes from poles to equator | CS |
| Energy pyramid wide at the base, narrow at the top | C |
| Biomagnification up trophic levels | CS |
| Many narrow niches: tropical forests | CS |
| Crossing inbred lines → hybrid vigor | C |
| Magnification = eyepiece × objective | C |

Of the 35 shortcuts, 21 are graded C, 12 CS, 1 O (partly, at the 30 nm fiber step) and 1 W. Most biology exam shortcuts are trustworthy within the scope of the exam. The thing to watch for is not wrong shortcuts but correct ones missing a condition: which sex recombines, whether the allele is fully expressed, whether there are new mutations, whether the substance is persistent, which strand you read first.

Two habits make shortcuts safe to use. First, learn each rule with its conditions and one counterexample, and review with self-testing and spacing. Second, when you doubt a lookup table, rebuild it yourself with pen and paper or a few dozen lines of code as in section 5, instead of memorizing yet another table. The topic articles in the *General Knowledge – High School Biology* series are listed in the [series index](/topics/kien-thuc-chung/).

## References

Adesope, O. O., Trevisan, D. A., & Sundararajan, N. (2017). Rethinking the use of tests: A meta-analysis of practice testing. *Review of Educational Research, 87*(3), 659–701. https://doi.org/10.3102/0034654316689306

Agrawal, A. F., & Whitlock, M. C. (2012). Mutation load: The fitness of individuals in populations where deleterious alleles are abundant. *Annual Review of Ecology, Evolution, and Systematics, 43*, 115–135. https://doi.org/10.1146/annurev-ecolsys-110411-160257

Balakrishnan, L., & Bambara, R. A. (2013). Okazaki fragment metabolism. *Cold Spring Harbor Perspectives in Biology, 5*(2), a010173. https://doi.org/10.1101/cshperspect.a010173

Barrell, B. G., Bankier, A. T., & Drouin, J. (1979). A different genetic code in human mitochondria. *Nature, 282*(5735), 189–194. https://doi.org/10.1038/282189a0

Benarroch, E. E. (2008). The arterial baroreflex: Functional organization and involvement in neurologic disease. *Neurology, 71*(21), 1733–1738. https://doi.org/10.1212/01.wnl.0000335246.93495.92

Blau, N., van Spronsen, F. J., & Levy, H. L. (2010). Phenylketonuria. *The Lancet, 376*(9750), 1417–1427. https://doi.org/10.1016/S0140-6736(10)60961-0

Bogenhagen, D., & Clayton, D. A. (1977). Mouse L cell mitochondrial DNA molecules are selected randomly for replication throughout the cell cycle. *Cell, 11*(4), 719–727. https://doi.org/10.1016/0092-8674(77)90286-0

Cepeda, N. J., Pashler, H., Vul, E., Wixted, J. T., & Rohrer, D. (2006). Distributed practice in verbal recall tasks: A review and quantitative synthesis. *Psychological Bulletin, 132*(3), 354–380. https://doi.org/10.1037/0033-2909.132.3.354

Cooper, D. N., Krawczak, M., Polychronakos, C., Tyler-Smith, C., & Kehrer-Sawatzki, H. (2013). Where genotype is not predictive of phenotype: Towards an understanding of the molecular basis of reduced penetrance in human inherited disease. *Human Genetics, 132*(10), 1077–1130. https://doi.org/10.1007/s00439-013-1331-2

Davey, C. A., Sargent, D. F., Luger, K., Maeder, A. W., & Richmond, T. J. (2002). Solvent mediated interactions in the structure of the nucleosome core particle at 1.9 Å resolution. *Journal of Molecular Biology, 319*(5), 1097–1113. https://doi.org/10.1016/S0022-2836(02)00386-8

Dunlosky, J., Rawson, K. A., Marsh, E. J., Nathan, M. J., & Willingham, D. T. (2013). Improving students' learning with effective learning techniques: Promising directions from cognitive and educational psychology. *Psychological Science in the Public Interest, 14*(1), 4–58. https://doi.org/10.1177/1529100612453266

Edgar, B. A., & Orr-Weaver, T. L. (2001). Endoreplication cell cycles: More for less. *Cell, 105*(3), 297–306. https://doi.org/10.1016/S0092-8674(01)00334-8

Eltsov, M., MacLellan, K. M., Maeshima, K., Frangakis, A. S., & Dubochet, J. (2008). Analysis of cryo-electron microscopy images does not support the existence of 30-nm chromatin fibers in mitotic chromosomes in situ. *Proceedings of the National Academy of Sciences, 105*(50), 19732–19737. https://doi.org/10.1073/pnas.0810057105

Elzanowski, A., & Ostell, J. (n.d.). *The genetic codes*. National Center for Biotechnology Information. Retrieved December 8, 2026, from https://www.ncbi.nlm.nih.gov/Taxonomy/Utils/wprintgc.cgi?chapter=tgencodes

Finch, J. T., & Klug, A. (1976). Solenoidal model for superstructure in chromatin. *Proceedings of the National Academy of Sciences, 73*(6), 1897–1901. https://doi.org/10.1073/pnas.73.6.1897

Haldane, J. B. S. (1935). The rate of spontaneous mutation of a human gene. *Journal of Genetics, 31*(3), 317–326. https://doi.org/10.1007/BF02982403

Horton, W. A., Hall, J. G., & Hecht, J. T. (2007). Achondroplasia. *The Lancet, 370*(9582), 162–172. https://doi.org/10.1016/S0140-6736(07)61090-3

Ingram, V. M. (1957). Gene mutations in human haemoglobin: The chemical difference between normal and sickle cell haemoglobin. *Nature, 180*(4581), 326–328. https://doi.org/10.1038/180326a0

Kato, G. J., Piel, F. B., Reid, C. D., Gaston, M. H., Ohene-Frempong, K., Krishnamurti, L., Smith, W. R., Panepinto, J. A., Weatherall, D. J., Costa, F. F., & Vichinsky, E. P. (2018). Sickle cell disease. *Nature Reviews Disease Primers, 4*, 18010. https://doi.org/10.1038/nrdp.2018.10

Kelly, B. C., Ikonomou, M. G., Blair, J. D., Morin, A. E., & Gobas, F. A. P. C. (2007). Food web-specific biomagnification of persistent organic pollutants. *Science, 317*(5835), 236–239. https://doi.org/10.1126/science.1138275

Kirchheim, H. R. (1976). Systemic arterial baroreceptor reflexes. *Physiological Reviews, 56*(1), 100–177. https://doi.org/10.1152/physrev.1976.56.1.100

Lavoie, R. A., Jardine, T. D., Chumchal, M. M., Kidd, K. A., & Campbell, L. M. (2013). Biomagnification of mercury in aquatic food webs: A worldwide meta-analysis. *Environmental Science & Technology, 47*(23), 13385–13394. https://doi.org/10.1021/es403103t

Lee, A. C., Kamalam, A., Adams, S. M., & Jobling, M. A. (2004). Molecular evidence for absence of Y-linkage of the Hairy Ears trait. *European Journal of Human Genetics, 12*(12), 1077–1079. https://doi.org/10.1038/sj.ejhg.5201271

Lindeman, R. L. (1942). The trophic-dynamic aspect of ecology. *Ecology, 23*(4), 399–417. https://doi.org/10.2307/1930126

Luger, K., Mäder, A. W., Richmond, R. K., Sargent, D. F., & Richmond, T. J. (1997). Crystal structure of the nucleosome core particle at 2.8 Å resolution. *Nature, 389*(6648), 251–260. https://doi.org/10.1038/38444

Miller, O. L., Hamkalo, B. A., & Thomas, C. A. (1970). Visualization of bacterial genes in action. *Science, 169*(3943), 392–395. https://doi.org/10.1126/science.169.3943.392

National Center for Biotechnology Information. (n.d.). *NM_000518.5(HBB):c.20A>T (p.Glu7Val)* (ClinVar VCV000015333). Retrieved December 8, 2026, from https://www.ncbi.nlm.nih.gov/clinvar/variation/15333/

Nishino, Y., Eltsov, M., Joti, Y., Ito, K., Takata, H., Takahashi, Y., Hihara, S., Frangakis, A. S., Imamoto, N., Ishikawa, T., & Maeshima, K. (2012). Human mitotic chromosomes consist predominantly of irregularly folded nucleosome fibres without a 30-nm chromatin structure. *The EMBO Journal, 31*(7), 1644–1653. https://doi.org/10.1038/emboj.2012.35

Okazaki, R., Okazaki, T., Sakabe, K., Sugimoto, K., & Sugino, A. (1968). Mechanism of DNA chain growth. I. Possible discontinuity and unusual secondary structure of newly synthesized chains. *Proceedings of the National Academy of Sciences, 59*(2), 598–605. https://doi.org/10.1073/pnas.59.2.598

Ou, H. D., Phan, S., Deerinck, T. J., Thor, A., Ellisman, M. H., & O'Shea, C. C. (2017). ChromEMT: Visualizing 3D chromatin structure and compaction in interphase and mitotic cells. *Science, 357*(6349), eaag0025. https://doi.org/10.1126/science.aag0025

Pauling, L., Itano, H. A., Singer, S. J., & Wells, I. C. (1949). Sickle cell anemia, a molecular disease. *Science, 110*(2865), 543–548. https://doi.org/10.1126/science.110.2865.543

Roediger, H. L., & Karpicke, J. D. (2006). Test-enhanced learning: Taking memory tests improves long-term retention. *Psychological Science, 17*(3), 249–255. https://doi.org/10.1111/j.1467-9280.2006.01693.x

Smith, D. J., & Whitehouse, I. (2012). Intrinsic coupling of lagging-strand synthesis to chromatin assembly. *Nature, 483*(7390), 434–438. https://doi.org/10.1038/nature10895

Sturtevant, A. H. (1925). The effects of unequal crossing over at the Bar locus in *Drosophila*. *Genetics, 10*(2), 117–147. https://doi.org/10.1093/genetics/10.2.117

Woodwell, G. M., Wurster, C. F., & Isaacson, P. A. (1967). DDT residues in an East Coast estuary: A case of biological concentration of a persistent insecticide. *Science, 156*(3776), 821–824. https://doi.org/10.1126/science.156.3776.821
