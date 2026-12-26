---
title: >-
  Extranuclear Inheritance, Reaction Norms and Plasticity: When Nuclear Genes
  Aren't Enough
type: article
tags:
  - article
  - biology
  - extranuclear-inheritance
  - phenotypic-plasticity
  - gene-environment-interaction
section: Sinh học
folder: Sinh học / Kiến thức chung / C - Quy luật di truyền
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Sinh học/BV - 13 - Di truyền ngoài nhân,
  môi trường và biến dị (EN).md
url: /en/blog/di-truyen-ngoai-nhan-moi-truong-va-bien-di/
topic: biology
updated: '2026-12-05'
date: '2026-12-05'
status: draft
order: 13
lang: en
translationUrl: /blog/di-truyen-ngoai-nhan-moi-truong-va-bien-di/
translationTitle: >-
  Di truyền ngoài nhân, mức phản ứng và thường biến: khi kiểu gen trong nhân
  chưa đủ
description: >-
  Extranuclear inheritance explained: 1909 four o'clock crosses, mtDNA and LHON,
  Himalayan rabbits, hydrangeas, PKU, reaction norms, Python simulation.
isIndex: false
---
Extranuclear inheritance is the inheritance of genes carried in mitochondria and chloroplasts. Because these organelles travel in the egg's cytoplasm, reciprocal crosses give different results and the offspring usually resemble the mother. Crosses published in 1909 on the four o'clock plant, *Mirabilis jalapa*, showed that the offspring's phenotype depends on the maternal branch: green branches give green offspring, white branches give white offspring, and variegated branches give all three types, green, white and variegated. Beyond organelle genes, the environment also changes the phenotype of a single genotype. Examples include a heat-sensitive tyrosinase in Himalayan rabbits, Al³⁺ ions in hydrangea flowers, and diet in phenylketonuria (about 1 in 10,000 newborns). This review is written for advanced high school biology students, undergraduates and teachers, and it includes a Python simulation of plastid segregation and a quick-reference table for reading reciprocal crosses.

<div class="callout callout-note">
<p class="callout-title">Key points</p>

- Extranuclear genes sit in mitochondria and chloroplasts and follow the egg's cytoplasm, so reciprocal crosses differ and Mendelian ratios do not apply.
- A variegated four o'clock branch does not give "100% variegated offspring": the progeny are green, white and variegated, because plastids are partitioned at random during cell division.
- "Maternal" is a strong tendency, not an absolute rule: in *Pelargonium*, plastids come from both parents; in humans, recent cases of "paternal mtDNA" are mostly explained by stretches of mtDNA inserted into the nucleus (NUMTs).
- The environment acts on a specific step in the gene → protein → trait chain, and that step can be identified experimentally.
- The reaction norm is set by the genotype, varies genetically and can evolve, so the statement "modifications are not inherited" needs a qualifier.

</div>

The rules covered earlier in this series, from [Mendel's laws](/en/blog/quy-luat-mendel/), [gene interaction](/en/blog/tuong-tac-gen/) and [sex-linked inheritance](/en/blog/di-truyen-lien-ket-voi-gioi-tinh/) to [linkage and recombination](/en/blog/lien-ket-gen-va-hoan-vi-gen/), rest on two assumptions. First, genes sit on chromosomes in the nucleus and are distributed evenly to gametes through meiosis. Second, if you know the genotype, you can read off the phenotype. This article looks at two situations where those assumptions fall short: genes that live outside the nucleus, and environments that make one genotype produce several phenotypes. Section 7 sets some familiar summary statements from the Vietnamese high school curriculum, such as "modifications are not inherited" and "modifications are not raw material for evolution," against the evidence. The statement "offspring always resemble the mother" is taken up in sections 3 and 4 and in Table 3.

## 1. What extranuclear inheritance is and how to recognize it

Mitochondria and chloroplasts (together with other plastids, the DNA-bearing organelles) carry their own genomes. Their genes are not on nuclear chromosomes, so they do not take part in the orderly segregation of meiosis. They travel with the organelles, and the organelles travel with the cytoplasm. Vietnam's national 12th-grade biology textbook gives two signs that a trait is controlled by extranuclear genes: reciprocal crosses give different results, with the offspring showing the mother's trait; and when a cell's nucleus is replaced with a nucleus of a different genotype, the cytoplasmically controlled trait stays the same (Bộ GD&ĐT, n.d.).

Why maternal? The first reason is size. An egg cell holds a large amount of cytoplasm, while a sperm cell or the sperm nucleus of a pollen grain carries little more than a nucleus. The second reason often gets overlooked: in many species, active mechanisms eliminate the father's organelles, so the few mitochondria a sperm brings usually do not survive in the zygote (Birky, 2001; Greiner et al., 2015). Greiner and colleagues (2015) reviewed why most organelle genomes are transmitted maternally and proposed that male gametes carry a higher mutational load, while uniparental inheritance limits the spread of "selfish" cytoplasmic elements.

```mermaid
flowchart TB
    A["Egg: lots of cytoplasm,<br/>many mitochondria and plastids"] --> C["Zygote: organelles<br/>almost entirely maternal"]
    B["Sperm / sperm nucleus:<br/>very little cytoplasm,<br/>mitochondria often destroyed"] --> C
    C --> D["Offspring carry the mother's<br/>organelle genes"]
    C --> E["If the egg carries a mix<br/>of green and white plastids"]
    E --> F["Cell division splits plastids<br/>at random → green, white, variegated"]
```

Each cell has many organelles, and each organelle has many copies of its DNA. So the offspring do not receive "one allele" outside the nucleus the way they do for a nuclear gene. They receive a small population of DNA molecules. That one detail explains both variegated leaves and mitochondrial disease in humans.

## 2. The variegated four o'clock and the year 1909

### Correns, Baur and two explanations

In 1909, in the first volume of the journal *Zeitschrift für Induktive Abstammungs- und Vererbungslehre*, Carl Correns published crosses on the four o'clock plant *Mirabilis jalapa* with green branches, white branches (pale green, almost white) and variegated branches (Correns, 1909). In the same volume, Erwin Baur published work on a white-margined variety of the geranium *Pelargonium zonale* (Baur, 1909).

The two men explained their results differently. According to Hagemann's (2000) analysis, Baur made three points: plastids carry hereditary factors that can mutate; in variegated plants, plastids are partitioned at random; and in *Pelargonium*, plastids are transmitted through both the egg cell and the sperm cell. Correns instead proposed that the cytoplasm of variegated plants was in an "unstable" state that passed through the mother and later settled permanently into a "healthy" state (plastids becoming green chloroplasts) or a "diseased" one (white plastids). Hagemann concluded that Baur was the one who actually laid the foundation of plastid inheritance theory, an idea later strengthened by Otto Renner's work on the genus *Oenothera*. Both original papers are in German. The account below relies on secondary syntheses and does not reproduce the specific counts from each cross.

### Results by maternal branch

What decides the offspring's phenotype is the **maternal branch** carrying the pollinated flower. Which branch the pollen came from makes almost no difference (Correns, 1909; Hagemann, 2000).

**Table 1.** Crosses in *Mirabilis jalapa* by the type of branch bearing the female flower (adapted from Correns, 1909; Hagemann, 2000).

| Female flower on branch | Pollen from branch | Offspring |
|---|---|---|
| Green | green, white or variegated | green |
| White | green, white or variegated | white |
| Variegated | green, white or variegated | green, white and variegated, in no fixed ratio |

<div class="callout callout-example">
<p class="callout-title">Reading Table 1 through a pair of reciprocal crosses</p>

Forward cross: a flower on a white branch receives pollen from a green branch, and all the offspring are white. Reverse cross: a flower on a green branch receives pollen from a white branch, and all the offspring are green. The two crosses use exactly the same two kinds of "parents" yet give opposite results, and each result matches the mother plant. For a nuclear gene on an autosome, forward and reverse crosses must give the same result.

</div>

The last row of the table is the one that matters. A variegated plant does not produce "100% variegated offspring." Flowers on a variegated branch give three kinds of seedlings, because an egg cell on that branch may receive only green plastids, only white plastids, or both. The textbook also stresses that phenotypic segregation for cytoplasmic genes is "very complex" (Bộ GD&ĐT, n.d.).

### The mechanism: vegetative segregation

Chromosomes are divided evenly between daughter cells by the mitotic spindle. Organelles are not. Plastids, mitochondria and their genomes replicate and are handed out to daughter cells at random. Birky (2001) calls the result of this random partitioning vegetative segregation: a cell carrying a mix of two organelle types gives rise, after many divisions, to cell lineages that hold only one type. A lineage of pure green plastids forms a green patch on the leaf, and a lineage of pure white plastids forms a white patch. When an entire branch descends from a pure lineage, the whole branch is green or the whole branch is white.

A simple simulation makes the process visible. Each cell has a fixed number of plastids. Before division, every plastid duplicates, and the tracked daughter cell receives a random half.

```python
import random

def divide(green, total):
    """Duplicate every plastid, then hand a random half to the tracked daughter cell."""
    pool = ["G"] * (2 * green) + ["W"] * (2 * (total - green))
    return random.sample(pool, total).count("G")

def simulate(total=10, green_start=5, divisions=30, lineages=10_000, seed=1):
    random.seed(seed)
    lines = [green_start] * lineages      # number of green plastids in each cell lineage
    results = []
    for d in range(divisions + 1):
        pure_green = sum(x == total for x in lines) / lineages
        pure_white = sum(x == 0 for x in lines) / lineages
        results.append((d, pure_green, pure_white, 1 - pure_green - pure_white))
        lines = [divide(x, total) for x in lines]
    return results

for d, green, white, mixed in simulate():
    if d in (0, 5, 10, 20, 30):
        print(f"after {d:>2} divisions: pure green {green:.1%}, "
              f"pure white {white:.1%}, still mixed {mixed:.1%}")
```

With 10 plastids per cell and a starting ratio of 5 green to 5 white, after 10 divisions 12.0% of lineages are pure green, 12.0% are pure white and 76.1% are still mixed. After 30 divisions the figures are 37.0%, 36.4% and 26.7%. The more plastids a cell has, the slower the lineages become pure (Figure 1).

![Simulated vegetative segregation: the share of cell lineages still carrying both green and white plastids falls with each division](/vault-assets/bv-13-di-truyen-ngoai-nhan-moi-truong-va-bi-1-en-4b801d29.webp)
*Figure 1. Simulated vegetative segregation: the share of cell lineages still carrying both green and white plastids falls with each division; cells with 20 plastids sort out more slowly than cells with 10. Simulated data, not measurements from real plants.*

<div class="callout callout-warning">
<p class="callout-title">How to summarize the four o'clock experiment correctly</p>

The result for flowers on a variegated branch cannot be packed into a fixed ratio. An accurate summary has two parts: the offspring depend on the maternal branch, and a variegated branch gives non-uniform offspring (green, white, variegated). Nor can a 3 : 1 or 1 : 2 : 1 ratio be used for prediction, because there are no two "alleles" being split evenly as with nuclear genes.

</div>

The model is deliberately simple. The real number of plastids per cell varies by tissue, and mutant plastids may multiply faster or slower than normal ones. Even so, it shows that random partitioning alone is enough to produce green patches, white patches and non-uniform offspring. Birky (2001) also notes that a simple binomial probability model is a useful approximation when the real parameters have not been measured.

## 3. Features of extranuclear genes, with their conditions

The human mitochondrial genome is a circular DNA molecule about 16.6 kb long (16,569 base pairs) that encodes 13 proteins, 22 tRNAs and 2 rRNAs (Anderson et al., 1981). Each human cell holds hundreds to thousands of copies, while the nucleus holds just two copies of each gene (Bogenhagen, 2012). The four features usually listed for extranuclear genes are all true, but each one comes with a condition.

**Circular DNA without histones.** True of animal mtDNA and chloroplast DNA. But "no histones" does not mean "naked DNA": mtDNA is packaged into nucleoids, each holding one or a few DNA molecules bound to proteins (Bogenhagen, 2012).

**Replication independent of the nucleus.** True in terms of timing: organelle DNA does not replicate on the nuclear cell cycle. It is not independent in terms of machinery, though. With only 13 protein-coding genes, mtDNA cannot encode all the enzymes that copy and transcribe it, or the proteins that package it; those come from nuclear genes. A mitochondrion keeps the blueprint for a small share of its proteins and "borrows" most of its machinery from the nucleus. That is why mitochondria and chloroplasts are called semi-autonomous organelles, a point discussed in [the article on organelles and endosymbiosis](/en/blog/te-bao-chat-bao-quan-va-nhan-te-bao/).

**Offspring resemble the mother because the egg has more cytoplasm.** True but incomplete, as section 1 explained: there are also mechanisms that actively remove the sperm's mitochondria.

**Swap the nucleus and the cytoplasmic trait stays.** This is the strongest experimental test for separating extranuclear genes from nuclear ones (Bộ GD&ĐT, n.d.).

<div class="callout callout-warning">
<p class="callout-title">Maternal inheritance is not the same as a maternal effect</p>

**Maternal inheritance:** the gene sits in the egg's cytoplasm; offspring show the mother's phenotype in every generation.
**Maternal effect:** the gene sits in the nucleus, but the offspring's phenotype is set by the **mother's genotype**, because the mother loads her gene products into the egg in advance. The classic example is shell coiling direction in the snail *Limnaea* (Sturtevant, 1923).
Both give different results in reciprocal crosses. To tell them apart: with a maternal effect, the phenotype follows the mother's genotype, and Mendelian ratios show up one generation later, when the F2 females lay their own eggs.

</div>

## 4. Mitochondria in humans: LHON, heteroplasmy and the "paternal mtDNA" debate

### Human mtDNA is maternally inherited

Giles and colleagues (1980) showed that mtDNA variants in humans pass from mother to child, with no detectable contribution from the father. This result became the basis for maternal-line genealogy and for diagnosing mitochondrial disease.

### LHON: one disease, three variants, incomplete penetrance

In 1988, Wallace and colleagues linked a point mutation in mtDNA to a human disease for the first time: Leber hereditary optic neuropathy (LHON) (Wallace et al., 1988). Today, more than 95% of LHON cases are caused by one of three variants, m.11778G>A, m.3460G>A and m.14484T>C (Shamsnajafabadi et al., 2023).

LHON shows that extranuclear inheritance is not simply "if the mother has it, the child has it." The disease has incomplete penetrance: many carriers never develop it, and men are affected more often than women (Shamsnajafabadi et al., 2023). A meta-analysis of the m.11778G>A variant estimated that about 77% of patients are male and that the pooled age of onset is about 22.1 years (Yuan et al., 2023). When the same mtDNA variant gives different outcomes by sex, some additional factor, nuclear or environmental, must be involved. That is the bridge to section 5.

### Heteroplasmy and the mitochondrial bottleneck

A cell can carry normal and mutant mtDNA at the same time, a state called heteroplasmy. The proportion is not fixed. It shifts between tissues and between mother and child. Stewart and Chinnery (2015) reviewed the evidence for an mtDNA genetic bottleneck in mammals: in the female germ line, only a small fraction of mtDNA molecules are "chosen" as templates for the next generation, so a new variant can rise to high levels within a single generation. It is the same principle as the variegated branch in section 2: random sampling from a small population of organelles.

### The 2018–2020 debate: paternal mtDNA or NUMT?

Exceptions had been recorded long before. Schwartz and Vissing (2002) reported a patient with paternal mtDNA in muscle tissue. In 2018, Luo and colleagues described three unrelated multigenerational families with a total of 17 individuals carrying high levels of heteroplasmy (24–76%). Samples were deep-sequenced in the group's own lab and in two accredited clinical laboratories, and the authors concluded that mtDNA had been transmitted from both father and mother, in a pattern resembling autosomal dominant inheritance (Luo et al., 2018).

That autosomal-dominant-like pattern turned out to be the key clue for the critics. Lutz-Bonengel and Parson (2019) argued that there was still no new evidence of paternal mtDNA "leakage." Balciuniene and Balciunas (2019) proposed that a long chain of mtDNA copies joined end to end and inserted into the nucleus (a Mega-NUMT) could produce a signal identical to paternal mtDNA. Luo and colleagues (2019) replied that NUMTs could hardly explain their data.

Wei and colleagues (2020) settled the question with big data. Among 11,035 father–mother–child trios with whole-genome sequencing, they found 7 trios with a similar "heteroplasmic haplotype," at allele fractions of 5–25%. But when they analyzed the nuclear genomes, all 7 families had a large, rare mega-NUMT inherited from the father. Mega-NUMTs turned up in 0.13% of fathers and were transmitted in an autosomal pattern. The group concluded that they found no evidence of paternal mtDNA transmission in humans.

```mermaid
flowchart TB
    S["Blood sample"] --> M["mtDNA in mitochondria<br/>(hundreds to thousands of copies)"]
    S --> N["NUMT in the nucleus<br/>(mtDNA segment inserted into a chromosome)"]
    M --> R["Sequencing reads<br/>all carry mtDNA sequence"]
    N --> R
    R --> Q["Check: does the signal segregate<br/>like a nuclear locus?"]
    Q --> Y["Yes: suspect a paternal NUMT"]
    Q --> K["No: consider genuine<br/>paternal mtDNA"]
```

The lesson here is about method. A sequencer cannot tell whether a read came from a mitochondrion or from the nucleus. If a "mitochondrial signal" segregates in a neat Mendelian pattern, it most likely sits on a chromosome. The Wei et al. (2020) study also points to an effective check: analyze the father's nuclear genome alongside the child's whenever unusual heteroplasmy turns up. Greiner and colleagues (2015) also note that the absoluteness of uniparental inheritance is increasingly being questioned across many groups of organisms. "Maternal" is therefore a strong rule, not yet a law without exceptions.

## 5. Same genotype, different environment: three examples at the molecular level

The sections above were about where genes are located. This section is about what happens after a gene has been read. The gene → mRNA → protein → trait chain (see [transcription and translation](/en/blog/nhan-doi-dna-phien-ma-va-dich-ma/)) has many steps, and the environment can step in at any of them. Three familiar examples show three different steps.

### Himalayan rabbits: a heat-sensitive enzyme

Himalayan rabbits have white fur on the body but black fur on the ears, nose, feet and tail. The textbook describes an experiment in which white fur on the back is shaved and the spot is kept cold with ice: the fur that grows back there is black (Bộ GD&ĐT, n.d.).

The gene here encodes tyrosinase, the enzyme that starts the melanin pigment pathway. The clearest molecular evidence comes from Himalayan mice: the mRNA of the Himalayan allele is normal, but the enzyme it produces is poorly glycosylated, unstable and heat-sensitive (Halaban et al., 1988); the change lies in a single amino acid, His420Arg (Kwon et al., 1989). In humans, one form of albinism involves a tyrosinase that loses activity above about 35–37 °C, so pigment appears only in cooler skin (King et al., 1991). Siamese cats have a similar "pointed" coat pattern, linked to the TYR G302R mutation (Lyons et al., 2005). In rabbits, different strains carry different variants of the tyrosinase gene (Aigner et al., 2000), but the direct evidence for heat sensitivity is clearest in mice and humans.

So the accurate way to put it is this: low temperature does not "switch on" the gene. The gene is transcribed everywhere. Temperature decides whether the **protein** stays active. On the warm body, the enzyme loses activity and the fur is white; at the cooler extremities, the enzyme works and the fur is black. It is the same principle as the experiment on [temperature and amylase activity](/en/blog/xac-dinh-mot-so-tinh-chat-cua-enzyme/), except that it happens inside a living body.

### Hydrangeas: Al³⁺ and a colored complex

*Hydrangea macrophylla* flowers can be red, purple or blue on the same cultivar. Yoshida and colleagues (2021) reviewed how all of those colors come from the same set of organic compounds: the pigment 3-O-glucosyldelphinidin and 5-O-acylquinic acid copigments. Blue appears when aluminum ions are added to the mix. Ito and colleagues (2019) directly mapped the "hydrangea blue complex" in sepal tissue and showed that it consists of delphinidin glucoside, Al³⁺ and 5-O-acylquinic acid in a 1:1:1 ratio, located in the second cell layer of the sepal.

Soil pH plays an indirect role. Acidic soil makes aluminum more soluble, the plant takes up more Al³⁺, and the blue gets deeper (Yoshida et al., 2021). The plant also needs transport proteins: Negishi and colleagues (2012) identified two aquaporin-family transporters, VALT on the vacuolar membrane and PALT1 on the plasma membrane, that help move aluminum into sepal cells. So the statement "flower color depends on soil pH" is more fully stated as "soil pH determines how much Al³⁺ the plant can take up, and Al³⁺ determines whether the pigment forms the blue complex."

### Phenylketonuria: diet as environment

Phenylketonuria (PKU) is an autosomal recessive disease caused by mutations in the phenylalanine hydroxylase (PAH) gene, with an average worldwide frequency of about 1 in 10,000 newborns (van Spronsen et al., 2021). Without the enzyme, phenylalanine builds up to high levels and disrupts brain function. Untreated children develop severe intellectual disability, seizures and behavioral problems.

The disease's history begins when Følling (1934) found phenylpyruvic acid in the urine of children with intellectual disability. Almost twenty years later, Bickel, Gerrard and Hickmans (1953) reported the effect of restricting phenylalanine in the diet. Today, affected babies are identified through newborn screening, and a phenylalanine-restricted diet started early prevents most neurological complications (Blau et al., 2010). Diet has been the mainstay of treatment for more than 60 years (van Spronsen et al., 2021). About 20% of patients respond to tetrahydrobiopterin, which boosts the remaining PAH activity (Blau et al., 2010).

PKU is the clearest example of the statement "phenotype results from genotype and environment": the genotype does not change, but the dietary environment decides whether the disease appears. Medical genetics is covered further in [human genetics](/en/blog/di-truyen-hoc-nguoi-va-di-truyen-y-hoc/).

**Table 2.** Which step of the gene → trait chain the environment acts on.

| Example | Gene / protein | Environmental factor | Step affected | Source |
|---|---|---|---|---|
| Himalayan rabbit, Siamese cat | tyrosinase | local body temperature | enzyme activity and stability | Halaban et al. (1988); King et al. (1991); Lyons et al. (2005) |
| Hydrangea | pigment-synthesis enzymes; VALT, PALT1 transporters | dissolved Al³⁺, dependent on soil pH | pigment–metal complex formation in the vacuole | Ito et al. (2019); Negishi et al. (2012) |
| PKU | phenylalanine hydroxylase | phenylalanine intake in the diet | substrate buildup in blood and brain | Blau et al. (2010); van Spronsen et al. (2021) |

## 6. Reaction norms and phenotypic plasticity

### Definitions

A reaction norm is the set of phenotypes a single genotype produces across different environments. Phenotypic plasticity is the capacity of a genotype to change its phenotype under different environmental conditions; the Vietnamese textbook uses the term "thường biến" (modifications) for such phenotypic changes (Bộ GD&ĐT, n.d.). In short: the genotype sets the **range** of the response, and the environment picks the **specific point** within that range.

### History of the concept

The concept of the *Reaktionsnorm* appeared in 1909 in Richard Woltereck's work on the water flea *Daphnia* (Sarkar, 1999). Sarkar (1999) traced the concept over the following half century, from the *Reaktionsnorm* to the "adaptive norm," as its meaning narrowed into today's "norm of reaction." So 1909 saw both the Correns and Baur plastid experiments and the reaction norm concept: two answers to the question "is the nuclear genotype enough?" arrived at the same time.

### The yarrow example and reaction norm lines

The textbook illustrates this with two genotypes of yarrow, *Achillea millefolium*, grown at different altitudes: plant height in each genotype changes with altitude, and the two genotypes change in different ways (Bộ GD&ĐT, n.d.). Plot phenotype against environment for each genotype and you get reaction norm lines (Figure 2).

![Three shapes of reaction norm: (a) broad, (b) narrow, (c) two crossing lines (genotype × environment interaction)](/vault-assets/bv-13-di-truyen-ngoai-nhan-moi-truong-va-bi-2-en-0a6f2b8d.webp)
*Figure 2. Three shapes of reaction norm: (a) broad, (b) narrow, (c) two crossing lines (genotype × environment interaction). Schematic illustration, not measured data.*

Panel (c) deserves the closest look. When the lines of two genotypes cross, genotype A does better in environment 1 but worse in environment 3. There is no "best" genotype in general, only a best genotype for a given environment. That is genotype × environment interaction (G×E). Via and Lande (1985) used G×E itself to model the evolution of phenotypic plasticity: if genotypes differ in the slope of their reaction norm lines, that slope is a trait with genetic variation, and selection can act on it. Pigliucci (2005) observed that variation in plasticity, once treated as "noise" in evolutionary research, has become a main subject of study.

The practical consequence appears in the textbook itself: a single rice variety should not be planted over a wide area, because one genotype can yield well in one region and poorly in another (Bộ GD&ĐT, n.d.).

### Quantitative and qualitative traits

A common generalization says that quantitative traits (yield, milk production, height) have broad reaction norms, while qualitative traits (color, shape) have narrow ones. Treat this as a **tendency**. Quantitative traits are usually controlled by many genes (see [gene interaction](/en/blog/tuong-tac-gen/)) and are subject to cumulative environmental effects, so they vary widely. Yet coat color in Himalayan rabbits, a textbook qualitative trait, depends strongly on temperature.

## 7. Three summary statements that need qualifiers

### "Modifications are not inherited"

True for a specific phenotype: a well-fed cow that gives a lot of milk does not pass "high milk yield" on to her calf. But the **capacity to respond**, the reaction norm, is set by the genotype and is therefore heritable (Bộ GD&ĐT, n.d.; Via & Lande, 1985).

There is a further layer of complexity. Agrawal and colleagues (1999) showed in both animals and plants that the environment experienced by the mother generation can induce defenses in the offspring, a phenomenon called transgenerational plasticity. Bonduriansky and Day (2009) reviewed pathways of inheritance that do not run through gene sequence (epigenetic, cytoplasmic, nutritional, behavioral) and argued that they have evolutionary consequences. Caution is needed, though. Heard and Martienssen (2014) stress that multigenerational epigenetic inheritance is well documented in plants, while in humans its extent and the role of the environment remain unclear. Popular claims along the lines of "your grandparents' diet changed your genes" usually go well beyond the evidence (see also [epigenomics](/en/blog/epigenomics-metagenomics-va-da-omics/)).

### "Changes are uniform and in one direction"

True for **one genotype** facing one environmental change: every plant of the same pure line grows taller with enough fertilizer. In a population made up of many genotypes, the reaction norm lines have different slopes and can cross, so the same environmental change makes one individual gain a lot, another gain a little, and a third decline (Via & Lande, 1985). Plasticity is not always beneficial either: the cost of plasticity is one of the most actively studied questions in the field (Pigliucci, 2005).

### "Not raw material for evolution or breeding"

A modification by itself is not passed on, so it is not directly selected. But selection can act on the **capacity** to produce that phenotype. Waddington (1953) selected fruit flies for a wing change that appeared only after an environmental treatment. After many generations of selection, the change appeared even without the treatment. He called this genetic assimilation: a trait first induced by the environment becomes genetically fixed, without any Lamarckian inheritance of acquired characteristics.

**Table 3.** Familiar statements and more precise versions.

| Familiar statement | More precise version | Source |
|---|---|---|
| Offspring always resemble the mother (cytoplasmic genes) | Offspring usually carry the mother's organelles; there are exceptions (biparental plastids in *Pelargonium*, rare paternal mtDNA); a heteroplasmic mother can have offspring that differ from one another | Hagemann (2000); Schwartz & Vissing (2002); Stewart & Chinnery (2015) |
| Modifications are not inherited | The specific phenotype is not inherited; the reaction norm is heritable; transgenerational plasticity exists | Via & Lande (1985); Agrawal et al. (1999) |
| Modifications are uniform and in one direction | True within a genotype; across genotypes, direction and size differ (G×E) | Via & Lande (1985) |
| Modifications are not raw material for evolution | Modifications are not directly selected, but plastic capacity is under selection and can lead to genetic assimilation | Waddington (1953); Pigliucci (2005) |

## 8. Closing the series: a map of inheritance patterns and types of variation

Put the five articles side by side and you can draw a tree of inheritance patterns based on where the gene sits.

```mermaid
flowchart TB
    G["Gene controlling the trait"] --> N["Nuclear gene<br/>(on a chromosome)"]
    G --> E["Extranuclear gene<br/>(mitochondria, chloroplasts): article 13"]
    N --> A["Autosome: segregation,<br/>independent assortment (09),<br/>gene interaction (10),<br/>linkage, recombination (12)"]
    N --> S["Sex chromosome:<br/>genes on X, Y (11)"]
    A --> K["Phenotype = genotype<br/>+ environment (reaction norm)"]
    S --> K
    E --> K
```

When reciprocal crosses give different results, Table 4 offers a quick reading.

**Table 4.** Reading reciprocal cross results.

| Sign | Interpretation | Source |
|---|---|---|
| Reciprocal crosses agree, Mendelian ratios | autosomal gene | Bộ GD&ĐT (n.d.) |
| Crosses differ, phenotypes distributed differently between males and females | sex-linked gene | Bộ GD&ĐT (n.d.) |
| Crosses differ, offspring resemble the mother in both sexes, no Mendelian ratio | extranuclear gene | Bộ GD&ĐT (n.d.); Birky (2001) |
| Crosses differ, offspring follow the mother's genotype, Mendelian ratios appear one generation late | maternal effect (nuclear gene) | Sturtevant (1923) |

Last comes the classification of variation. Heritable variation includes recombinational variation (the reshuffling of genes through meiosis and fertilization, as in articles 09–12) and mutation (see [gene mutation](/en/blog/dot-bien-gen/) and [chromosomal mutation](/en/blog/dot-bien-nhiem-sac-the/)). Non-heritable variation is modification.

**Table 5.** Types of variation.

| Type | Basis | Heritable? | Qualifier |
|---|---|---|---|
| Recombinational variation | recombining existing alleles | yes | depends on linkage and recombination |
| Gene mutation, chromosomal mutation | change in genetic material | yes, if it occurs in the germ line | somatic mutations are passed on only through asexual reproduction |
| Modification | same genotype, different environment | specific phenotype: no | reaction norm is heritable; transgenerational plasticity (section 7) |

Heritable variation is the raw material for [population genetics](/en/blog/di-truyen-hoc-quan-the/) and [the mechanisms of evolution](/en/blog/bang-chung-va-co-che-tien-hoa/); [Darwin's finches](/en/blog/chon-loc-tu-nhien-va-tien-hoa-loai-chim-se-darwin/) are a real-world example.

## Frequently asked questions

**How do maternal inheritance and maternal effects differ?** Maternal inheritance comes from genes in the cytoplasm; a maternal effect comes from genes in the mother's nucleus. To tell them apart, follow one more generation.

**Do children inherit their father's mitochondria?** Very rarely. One case has been documented in muscle tissue (Schwartz & Vissing, 2002); reports of paternal mtDNA transmission across several families are now mostly explained by mega-NUMTs in the nucleus (Wei et al., 2020).

**Why do hydrangeas change color?** Because the amount of Al³⁺ the plant absorbs changes with soil pH; Al³⁺ forms a blue complex with the delphinidin pigment and its copigments (Ito et al., 2019; Yoshida et al., 2021).

**Are modifications inherited?** The specific phenotype is not; the capacity to respond to the environment is.

## Conclusion

When a cross gives different results in the forward and reverse directions, work through the questions in Table 4 in order: does the phenotype differ between the sexes, do the offspring resemble the mother in both sexes, and do Mendelian ratios show up in the next generation? For a trait that shifts with the environment, the next question is which step of the gene → protein → trait chain the environment acts on, as Table 2 does for tyrosinase, Al³⁺ and phenylalanine. To see how plastid number matters, rerun the simulation in section 2 with `simulate(total=20, green_start=10)`: after 30 divisions, 63.6% of lineages are still mixed, compared with 26.7% when a cell has 10 plastids. For further reading, Greiner and colleagues (2015) on organelle inheritance, Stewart and Chinnery (2015) on heteroplasmy, and Pigliucci (2005) on the evolution of phenotypic plasticity are three good starting points.

## References

Agrawal, A. A., Laforsch, C., & Tollrian, R. (1999). Transgenerational induction of defences in animals and plants. *Nature, 401*(6748), 60–63. https://doi.org/10.1038/43425

Aigner, B., Besenfelder, U., Müller, M., & Brem, G. (2000). Tyrosinase gene variants in different rabbit strains. *Mammalian Genome, 11*(8), 700–702. https://doi.org/10.1007/s003350010120

Anderson, S., Bankier, A. T., Barrell, B. G., de Bruijn, M. H. L., Coulson, A. R., Drouin, J., Eperon, I. C., Nierlich, D. P., Roe, B. A., Sanger, F., Schreier, P. H., Smith, A. J. H., Staden, R., & Young, I. G. (1981). Sequence and organization of the human mitochondrial genome. *Nature, 290*(5806), 457–465. https://doi.org/10.1038/290457a0

Balciuniene, J., & Balciunas, D. (2019). A nuclear mtDNA concatemer (Mega-NUMT) could mimic paternal inheritance of mitochondrial genome. *Frontiers in Genetics, 10*, 518. https://doi.org/10.3389/fgene.2019.00518

Baur, E. (1909). Das Wesen und die Erblichkeitsverhältnisse der „Varietates albomarginatae hort." von *Pelargonium zonale*. *Zeitschrift für Induktive Abstammungs- und Vererbungslehre, 1*(1), 330–351. https://doi.org/10.1007/BF01990603

Bickel, H., Gerrard, J., & Hickmans, E. M. (1953). Preliminary communication [Influence of phenylalanine intake on phenylketonuria]. *The Lancet, 262*(6790), 812–813. https://doi.org/10.1016/S0140-6736(53)90473-5

Birky, C. W., Jr. (2001). The inheritance of genes in mitochondria and chloroplasts: Laws, mechanisms, and models. *Annual Review of Genetics, 35*, 125–148. https://doi.org/10.1146/annurev.genet.35.102401.090231

Blau, N., van Spronsen, F. J., & Levy, H. L. (2010). Phenylketonuria. *The Lancet, 376*(9750), 1417–1427. https://doi.org/10.1016/S0140-6736(10)60961-0

Bộ Giáo dục và Đào tạo [Ministry of Education and Training, Vietnam]. (n.d.). *Sinh học 12* [Biology 12] (Bài 12: Di truyền liên kết với giới tính và di truyền ngoài nhân [Lesson 12: Sex-linked and extranuclear inheritance]; Bài 13: Ảnh hưởng của môi trường lên sự biểu hiện của gen [Lesson 13: Environmental effects on gene expression]). NXB Giáo dục Việt Nam.

Bogenhagen, D. F. (2012). Mitochondrial DNA nucleoid structure. *Biochimica et Biophysica Acta – Gene Regulatory Mechanisms, 1819*(9–10), 914–920. https://doi.org/10.1016/j.bbagrm.2011.11.005

Bonduriansky, R., & Day, T. (2009). Nongenetic inheritance and its evolutionary implications. *Annual Review of Ecology, Evolution, and Systematics, 40*, 103–125. https://doi.org/10.1146/annurev.ecolsys.39.110707.173441

Correns, C. (1909). Vererbungsversuche mit blass(gelb)grünen und buntblättrigen Sippen bei *Mirabilis Jalapa*, *Urtica pilulifera* und *Lunaria annua*. *Zeitschrift für Induktive Abstammungs- und Vererbungslehre, 1*(1), 291–329. https://doi.org/10.1007/BF01990602

Følling, A. (1934). Über Ausscheidung von Phenylbrenztraubensäure in den Harn als Stoffwechselanomalie in Verbindung mit Imbezillität. *Hoppe-Seyler's Zeitschrift für physiologische Chemie, 227*(1–4), 169–181. https://doi.org/10.1515/bchm2.1934.227.1-4.169

Giles, R. E., Blanc, H., Cann, H. M., & Wallace, D. C. (1980). Maternal inheritance of human mitochondrial DNA. *Proceedings of the National Academy of Sciences, 77*(11), 6715–6719. https://doi.org/10.1073/pnas.77.11.6715

Greiner, S., Sobanski, J., & Bock, R. (2015). Why are most organelle genomes transmitted maternally? *BioEssays, 37*(1), 80–94. https://doi.org/10.1002/bies.201400110

Hagemann, R. (2000). Erwin Baur or Carl Correns: Who really created the theory of plastid inheritance? *Journal of Heredity, 91*(6), 435–440. https://doi.org/10.1093/jhered/91.6.435

Halaban, R., Moellmann, G., Tamura, A., Kwon, B. S., Kuklinska, E., Pomerantz, S. H., & Lerner, A. B. (1988). Tyrosinases of murine melanocytes with mutations at the albino locus. *Proceedings of the National Academy of Sciences, 85*(19), 7241–7245. https://doi.org/10.1073/pnas.85.19.7241

Heard, E., & Martienssen, R. A. (2014). Transgenerational epigenetic inheritance: Myths and mechanisms. *Cell, 157*(1), 95–109. https://doi.org/10.1016/j.cell.2014.02.045

Ito, T., Aoki, D., Fukushima, K., & Yoshida, K. (2019). Direct mapping of hydrangea blue-complex in sepal tissues of *Hydrangea macrophylla*. *Scientific Reports, 9*, 5450. https://doi.org/10.1038/s41598-019-41968-7

King, R. A., Townsend, D., Oetting, W., Summers, C. G., Olds, D. P., White, J. G., & Spritz, R. A. (1991). Temperature-sensitive tyrosinase associated with peripheral pigmentation in oculocutaneous albinism. *Journal of Clinical Investigation, 87*(3), 1046–1053. https://doi.org/10.1172/JCI115064

Kwon, B. S., Halaban, R., & Chintamaneni, C. (1989). Molecular basis of mouse Himalayan mutation. *Biochemical and Biophysical Research Communications, 161*(1), 252–260. https://doi.org/10.1016/0006-291x(89)91588-x

Luo, S., Valencia, C. A., Zhang, J., Lee, N.-C., Slone, J., Gui, B., Wang, X., Li, Z., Dell, S., Brown, J., Chen, S. M., Chien, Y.-H., Hwu, W.-L., Fan, P.-C., Wong, L.-J., Atwal, P. S., & Huang, T. (2018). Biparental inheritance of mitochondrial DNA in humans. *Proceedings of the National Academy of Sciences, 115*(51), 13039–13044. https://doi.org/10.1073/pnas.1810946115

Luo, S., Valencia, C. A., Zhang, J., Lee, N.-C., et al. (2019). Reply to Lutz-Bonengel et al.: Biparental mtDNA transmission is unlikely to be the result of nuclear mitochondrial DNA segments. *Proceedings of the National Academy of Sciences, 116*(6), 1823–1824. https://doi.org/10.1073/pnas.1821357116

Lutz-Bonengel, S., & Parson, W. (2019). No further evidence for paternal leakage of mitochondrial DNA in humans yet. *Proceedings of the National Academy of Sciences, 116*(6), 1821–1822. https://doi.org/10.1073/pnas.1820533116

Lyons, L. A., Imes, D. L., Rah, H. C., & Grahn, R. A. (2005). Tyrosinase mutations associated with Siamese and Burmese patterns in the domestic cat (*Felis catus*). *Animal Genetics, 36*(2), 119–126. https://doi.org/10.1111/j.1365-2052.2005.01253.x

Negishi, T., Oshima, K., Hattori, M., Kanai, M., Mano, S., Nishimura, M., & Yoshida, K. (2012). Tonoplast- and plasma membrane-localized aquaporin-family transporters in blue hydrangea sepals of aluminum hyperaccumulating plant. *PLoS ONE, 7*(8), e43189. https://doi.org/10.1371/journal.pone.0043189

Pigliucci, M. (2005). Evolution of phenotypic plasticity: Where are we going now? *Trends in Ecology & Evolution, 20*(9), 481–486. https://doi.org/10.1016/j.tree.2005.06.001

Sarkar, S. (1999). From the *Reaktionsnorm* to the adaptive norm: The norm of reaction, 1909–1960. *Biology and Philosophy, 14*(2), 235–252. https://doi.org/10.1023/A:1006690502648

Schwartz, M., & Vissing, J. (2002). Paternal inheritance of mitochondrial DNA. *New England Journal of Medicine, 347*(8), 576–580. https://doi.org/10.1056/NEJMoa020350

Shamsnajafabadi, H., MacLaren, R. E., & Cehajic-Kapetanovic, J. (2023). Current and future landscape in genetic therapies for Leber hereditary optic neuropathy. *Cells, 12*(15), 2013. https://doi.org/10.3390/cells12152013

Stewart, J. B., & Chinnery, P. F. (2015). The dynamics of mitochondrial DNA heteroplasmy: Implications for human health and disease. *Nature Reviews Genetics, 16*(9), 530–542. https://doi.org/10.1038/nrg3966

Sturtevant, A. H. (1923). Inheritance of direction of coiling in *Limnaea*. *Science, 58*(1501), 269–270. https://doi.org/10.1126/science.58.1501.269

van Spronsen, F. J., Blau, N., Harding, C., Burlina, A., Longo, N., & Bosch, A. M. (2021). Phenylketonuria. *Nature Reviews Disease Primers, 7*, 36. https://doi.org/10.1038/s41572-021-00267-0

Via, S., & Lande, R. (1985). Genotype-environment interaction and the evolution of phenotypic plasticity. *Evolution, 39*(3), 505–522. https://doi.org/10.1111/j.1558-5646.1985.tb00391.x

Waddington, C. H. (1953). Genetic assimilation of an acquired character. *Evolution, 7*(2), 118–126. https://doi.org/10.1111/j.1558-5646.1953.tb00070.x

Wallace, D. C., Singh, G., Lott, M. T., Hodge, J. A., Schurr, T. G., Lezza, A. M. S., Elsas, L. J., II, & Nikoskelainen, E. K. (1988). Mitochondrial DNA mutation associated with Leber's hereditary optic neuropathy. *Science, 242*(4884), 1427–1430. https://doi.org/10.1126/science.3201231

Wei, W., Pagnamenta, A. T., Gleadall, N., Sanchis-Juan, A., et al. (2020). Nuclear-mitochondrial DNA segments resemble paternally inherited mitochondrial DNA in humans. *Nature Communications, 11*, 1740. https://doi.org/10.1038/s41467-020-15336-3

Yoshida, K., Oyama, K.-I., & Kondo, T. (2021). Insight into chemical mechanisms of sepal color development and variation in hydrangea. *Proceedings of the Japan Academy, Series B, 97*(2), 51–68. https://doi.org/10.2183/pjab.97.003

Yuan, J., Zhao, J., Ye, C., Pang, L., Zhang, X., Luk, A., Du, Y., Fan, K. Y., Zhang, X., Li, B., & Chen, C. (2023). Leber's hereditary optic neuropathy with mitochondrial DNA mutation G11778A: A systematic literature review and meta-analysis. *BioMed Research International, 2023*, 1107866. https://doi.org/10.1155/2023/1107866
