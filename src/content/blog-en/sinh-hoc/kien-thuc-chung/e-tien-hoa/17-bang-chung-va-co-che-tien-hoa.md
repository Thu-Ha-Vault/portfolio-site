---
title: 'Evidence and Mechanisms of Evolution: Five Forces, Species, and Speciation'
type: article
tags:
  - article
  - biology
  - evolutionary-biology
  - population-genetics
  - speciation
section: Sinh học
folder: Sinh học / Kiến thức chung / E - Tiến hoá
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Sinh học/BV - 17 - Bằng chứng và cơ chế
  tiến hoá (EN).md
url: /en/blog/bang-chung-va-co-che-tien-hoa/
topic: biology
updated: '2026-12-06'
date: '2026-12-06'
status: draft
order: 17
lang: en
translationUrl: /blog/bang-chung-va-co-che-tien-hoa/
translationTitle: 'Bằng chứng và cơ chế tiến hoá: năm nhân tố, loài và hình thành loài'
description: >-
  Evidence for evolution, the five evolutionary forces, Hardy–Weinberg as a null
  model, Mayr's species concept and polyploidy, with data and code.
isIndex: false
---
Microevolution is the change in allele frequencies within a population across generations, and five forces drive it: mutation, natural selection, gene flow, genetic drift, and nonrandom mating. The evidence for it comes from fossils with absolute dates, comparative anatomy, molecular biology, and experiments you can follow within a single human lifetime, such as the long-term evolution experiment in *E. coli*, which has passed 60,000 generations (Good et al., 2017). This article sets the standard high school framework of "evidence, forces, species, speciation" next to current sources and attaches concrete numbers: carbon-14 only works for samples younger than about 55,000 years, the human mutation rate is about 2.5 × 10⁻⁸ per nucleotide per generation, and polyploidy accompanies roughly 15% of speciation events in flowering plants. It is written for advanced high school biology students (in Vietnam, students in the specialized biology track), first-year undergraduates, and teachers who want this part of evolution at the precision of a university textbook.

<div class="callout callout-note">
<p class="callout-title">Quick summary</p>

- ✔ **Supported:** four lines of evidence; microevolution defined as a change in the genetic makeup of a population; the five forces set against the five Hardy–Weinberg conditions; a species concept based on reproductive isolation.
- ≈ **Needs more precision:** drift happens in every finite population, not only after disasters; a mutation rate needs units; nonrandom mating can raise or lower heterozygosity; neutral theory adds to the modern synthesis rather than replacing it.
- ✘ **Shortcuts that mislead:** "dinosaur fossils are dated with carbon-14," "the appendix has no function," "natural selection always depletes the gene pool," "polyploidy is the main route to new species in flowering plants."

</div>

## 1. Microevolution and the "evidence, forces, species" framework

At the high school level, evolution is usually taught in four blocks. First comes the evidence (fossils, comparative anatomy, cell biology, molecular biology). Then the mechanisms, condensed into "five evolutionary forces" that mirror the five Hardy–Weinberg conditions. Then Ernst Mayr's biological species concept. Last come three routes to new species: geographic separation, speciation within the same area, and polyploidy. University textbooks such as *Campbell Biology* and Futuyma and Kirkpatrick's *Evolution* still use the same skeleton (Campbell et al., n.d.; Futuyma & Kirkpatrick, 2017). What changes is the resolution. Modern evidence comes with measurements, models come with a null hypothesis, and some layers get only a passing mention in school, neutral theory being the clearest case.

This article breaks each block into testable statements, places each one beside a standard textbook and at least one primary study or review, and sorts it into one of three levels: **supported**, **needs more precision**, or **shortcut that misleads**.

```mermaid
flowchart TB
    A["High school framework"] --> B["Break into testable statements"]
    B --> C["Check against standard textbooks"]
    B --> D["Check against primary studies / reviews"]
    C --> E["Assign a level"]
    D --> E
    E --> F["Supported"]
    E --> G["Needs more precision"]
    E --> H["Shortcut that misleads"]
```

The sources are classic papers or well-regarded reviews. The population genetics math stays at the minimum needed (p² + 2pq + q² = 1 and the gene flow formula); the fuller treatment is in [Population genetics](/en/blog/di-truyen-hoc-quan-the/). Macroevolution and the geologic timescale belong to the next article, [The origin and development of life](/en/blog/su-phat-sinh-va-phat-trien-cua-su-song/).

## 2. Evidence for evolution: from fossils to genomes

### 2.1. Fossils and radiometric dating

Fossils are direct evidence: remains of organisms preserved in rock. To use them as evidence for evolution, you need to know which fossil is older. Relative order comes from stratigraphy, where lower layers are usually older than the ones above. Absolute age comes from radiometric clocks. A parent isotope decays into a daughter isotope with a fixed half-life, so the daughter-to-parent ratio tells you how much time has passed (Campbell et al., n.d.).

The principle holds, but the choice of isotope matters. Carbon-14 has a half-life of about 5,730 years (Campbell et al., n.d.). After roughly ten half-lives, too little carbon-14 remains to measure reliably. The international calibration curve IntCal20 covers radiocarbon ages only from 0 to 55,000 years ago (Reimer et al., 2020). Carbon-14 suits bone, wood, charcoal, and shell in archaeology and the late Quaternary. It does not suit dinosaur or trilobite fossils.

Fossils that are millions to hundreds of millions of years old are dated indirectly. The sedimentary rock holding the fossil usually can't be dated directly, but volcanic ash layers within it can. Zircon crystals that grow in magma take up uranium and almost no lead when they form. Uranium-238 has a half-life of about 4.5 billion years (Campbell et al., n.d.). U–Pb dating of zircon can give the age of an ash bed interlayered with fossil-bearing rock to a precision of 0.1% or better; the other main method for ash beds is Ar–Ar dating of minerals such as feldspar or biotite (Bowring et al., 2006). A fossil sitting between two dated ash layers has an age between those two values.

**Table 1.** Some radiometric clocks used in paleontology

| Isotope system | Half-life | Usable age range | Typical material | Source |
|---|---|---|---|---|
| ¹⁴C → ¹⁴N | ≈ 5,730 years | 0–55,000 years (per IntCal20) | Bone, wood, charcoal, shell | Campbell et al. (n.d.); Reimer et al. (2020) |
| ²³⁸U → ²⁰⁶Pb | ≈ 4.5 billion years | Millions to billions of years | Zircon in volcanic ash | Campbell et al. (n.d.); Bowring et al. (2006) |
| ⁴⁰Ar/³⁹Ar | Not applied directly (an argon isotope ratio method) | Millions of years and older | Feldspar, biotite in volcanic ash | Bowring et al. (2006) |

The order of fossils is also a testable prediction. If tetrapods evolved from fish, fish fossils should appear in older layers than fossils of land-dwelling tetrapods, and that is what the record shows (Campbell et al., n.d.).

### 2.2. Comparative anatomy: homology, analogy, vestigial structures, and deep homology

Homologous structures share an origin but can differ in function. The forelimbs of humans, cats, whales, and bats share one bone plan: an upper arm bone, two forearm bones, wrist bones, and digits. The shared plan reflects common ancestry; the differences reflect divergent evolution. You can see the five-digit limb plan clearly on [a frog skeleton](/en/blog/bo-xuong-ech-va-nguon-goc-luong-cu/). Homology shows up in embryos too: every vertebrate embryo has a post-anal tail and pharyngeal pouches at some stage of development (Campbell et al., n.d.).

Analogous structures do the same job but have different origins, like bird wings and insect wings. They come from convergent evolution, where separate lineages face similar selective pressures.

Where homology ends and analogy begins depends on the level you compare. Fruit fly eyes and mouse eyes are built completely differently. Yet when Halder et al. (1995) expressed the fruit fly gene *eyeless*, the counterpart of the mouse gene *Small eye*/*Pax6*, in the wrong places, the flies grew extra eyes on their wings, legs, and antennae. When structures with different anatomical origins draw on the same ancient regulatory gene network, the term is deep homology (Shubin et al., 2009). Fly and mouse eyes are analogous as organs but share homologous parts at the gene level.

Vestigial structures are reduced compared with the homologous structure in related species. The usual example is the human appendix compared with the large cecum of plant-eating mammals. Calling the appendix reduced relative to the cecum is accurate. Calling it "functionless" doesn't fit the data. Smith et al. (2009) compared the anatomy of many mammals and found that the appendix evolved independently at least twice and has persisted for at least 80 million years. A useless structure would struggle to last that long. The authors' hypothesis is that the appendix serves as a refuge for beneficial gut bacteria.

**Table 2.** Pairs of structures and how they are classified today

| Example | Classic label | Current understanding |
|---|---|---|
| Human forelimb – bat wing – whale flipper | Homologous | Homologous; divergent evolution from a five-digit limb |
| Bird wing – insect wing | Analogous | Analogous at the organ level; convergent evolution |
| Fruit fly eye – mouse eye | Analogous | Analogous in structure, deep homology at the level of regulatory genes (Halder et al., 1995; Shubin et al., 2009) |
| Human appendix – herbivore cecum | Vestigial | Reduced in size but with a hypothesized function, maintained ≥ 80 million years (Smith et al., 2009) |

### 2.3. Cell biology and molecular biology

Cell theory says all organisms are made of cells and that cells arise only from earlier cells. At the molecular level, all organisms use DNA as genetic material, use four kinds of nucleotides, share a nearly universal genetic code, and build proteins from about 20 amino acids (Campbell et al., n.d.). Theobald (2010) turned common descent into a formal statistical test. He compared a model of universal common ancestry against multiple-origin models on protein sequence data, and the results favored common ancestry.

How similar two DNA or protein sequences are reflects how closely related the species are: the more recently two species split, the more alike their sequences. This is the basis of molecular phylogenetics, which builds evolutionary trees from sequences. Hug et al. (2016) built a tree of life from genome data, including more than 1,000 organisms that had never been grown in a lab. They found that bacteria account for most of the tree's evolutionary diversity, including one large radiation made up entirely of organisms with no isolated representatives.

```mermaid
flowchart TB
    LUCA["Universal common ancestor"] --> B["Bacteria"]
    LUCA --> AE["Archaea + Eukarya"]
    AE --> A["Archaea"]
    AE --> E["Eukaryotes (Eukarya)"]
```

The diagram is only a conceptual sketch. The full tree in Hug et al. (2016) has thousands of branches, and the exact position of eukaryotes relative to Archaea is still being worked out.

The rate at which sequence differences accumulate also lets researchers estimate divergence times, which is the molecular clock. The clock runs fairly steadily precisely because most molecular substitutions are neutral, Kimura's (1968) idea discussed in section 3.3.

## 3. The five evolutionary forces through population genetics

### 3.1. Hardy–Weinberg as a null hypothesis

Hardy (1908) showed that in a randomly mating population, allele frequencies do not change on their own from one generation to the next, and genotype frequencies settle at p² : 2pq : q². That equilibrium holds only when five conditions are met together: no mutation, random mating, no selection, a very large population, and no gene flow (Campbell et al., n.d.). That is why the principle works as a null model. If observed genotype frequencies depart from expectation, at least one condition has been broken, meaning an evolutionary force is acting or mating is not random.

Pairing the five forces with the five conditions is structurally correct, with two caveats. First, "a very large population" in the model means infinite. Every real population is finite, so every real population drifts to some degree. Second, random mating restores genotype frequencies to p² : 2pq : q² after a single generation, but by itself it does not cause evolution.

**Table 3.** The five evolutionary forces against four criteria

| Hardy–Weinberg condition violated | Force | Changes allele frequencies? | Directional? | Effect on genetic diversity |
|---|---|---|---|---|
| No mutation | Mutation | Yes (very slowly) | Random | Increases |
| No selection | Natural selection | Yes | Directional (toward adaptation) | Decreases (directional, purifying) or maintains (balancing) |
| No gene flow | Gene flow | Yes | Pulls toward the source population's frequency | Increases within the recipient population, reduces differences between populations |
| Infinite population | Genetic drift | Yes | Random | Decreases |
| Random mating | Nonrandom mating | No (changes genotype frequencies only) | — | Inbreeding, positive assortative mating: more homozygotes; negative assortative mating: more heterozygotes |

To use Hardy–Weinberg as a null hypothesis, you estimate allele frequencies from the data, work out the expected genotype counts, and compare them with a χ² test. The code below runs on a hypothetical sample of 100 individuals.

```python
# Requires scipy: pip install scipy
from scipy.stats import chi2

# Hypothetical data: number of individuals per genotype, n = 100
obs = {"AA": 50, "Aa": 30, "aa": 20}
n = sum(obs.values())
p = (2*obs["AA"] + obs["Aa"]) / (2*n)       # frequency of allele A
q = 1 - p
exp = {"AA": p**2*n, "Aa": 2*p*q*n, "aa": q**2*n}
x2 = sum((obs[g] - exp[g])**2 / exp[g] for g in obs)
pval = chi2.sf(x2, df=1)   # 3 classes − 1 − 1 estimated parameter (p)
print(f"p = {p:.2f}; expected = { {g: round(v, 1) for g, v in exp.items()} }")
print(f"chi2 = {x2:.2f}; p-value = {pval:.4f}")
# p = 0.65; expected = {'AA': 42.3, 'Aa': 45.5, 'aa': 12.2}
# chi2 = 11.60; p-value = 0.0007
```

There are far fewer heterozygotes than expected (30 versus 45.5), and the p-value is small, so you reject the hypothesis that the population is at equilibrium. A heterozygote deficit like this points to inbreeding or a subdivided population. The test only says "there is a departure"; it doesn't say which force caused it. Two common mistakes: using 2 degrees of freedom instead of 1 (forgetting to subtract the parameter p, which was estimated from the same data), and concluding that "the population is not evolving" when the null hypothesis isn't rejected. With small samples, or when any genotype class has an expected count below 5, the χ² test is also unreliable.

### 3.2. The forces one by one

**Mutation** is the primary source of variation. It happens at random, not in a direction that benefits the organism (Campbell et al., n.d.). Any mutation rate needs units: per nucleotide or per gene, per generation or per cell division. Measured per nucleotide site, Nachman and Crowell (2000) estimated the human rate at about 2.5 × 10⁻⁸ per nucleotide per generation, which works out to roughly 175 new mutations per diploid genome. A gene is thousands of nucleotides long, so a rate expressed per gene will be several orders of magnitude higher than the per-nucleotide rate. Two numbers in different units can't be compared side by side. The kinds of mutations are covered in [Gene mutations](/en/blog/dot-bien-gen/).

**Natural selection** is the only mechanism that consistently produces adaptive evolution (Campbell et al., n.d.). Three modes are usually distinguished: stabilizing selection keeps the average phenotype, directional selection shifts the average to one side, and disruptive selection favors both extremes.

The claim that "natural selection depletes the gene pool" holds only for some kinds of selection. Directional and purifying selection (removing harmful alleles) do reduce variation. Balancing selection, though, keeps several alleles in a population. The classic example is heterozygote advantage at the hemoglobin gene. People carrying one HbS allele are partly protected against malaria caused by *Plasmodium falciparum* (Allison, 1954), so in malaria regions HbS persists even though HbS homozygotes have sickle cell disease. A second kind is frequency-dependent selection. In one scale-eating fish, individuals with mouths bent to the left and to the right take turns having the advantage, so the ratio of the two forms oscillates around 50% (Campbell et al., n.d.). Charlesworth (2006) reviews how balancing selection maintains polymorphism and leaves traces in nearby DNA sequence.

Artificial selection follows the same logic, except that people do the choosing; its uses in agriculture are covered in [Applying genetics to plant and animal breeding](/en/blog/ung-dung-di-truyen-hoc-vao-chon-giong/).

**Gene flow**, or migration, is the movement of alleles between populations through individuals or gametes. Let m be the proportion of immigrants in the population after mixing. The allele frequency after mixing is:

$$p' = (1 - m)\,p_{recipient} + m\,p_{source}$$

Rearranging gives m from observed frequencies: $m = \dfrac{p' - p_{recipient}}{p_{source} - p_{recipient}}$. For example, if the recipient population has p = 0.2, the source population has p = 0.8, and m = 0.1, then p' = 0.26: gene flow pulls the two populations closer together. It enriches the recipient's gene pool and reduces differences between populations. It can also bring in poorly adapted alleles and hold back local adaptation.

**Genetic drift** is the random change in allele frequencies caused by sampling gametes each generation. When a disaster or epidemic shrinks a population suddenly, that is the bottleneck effect; when a small group leaves to found a new population, that is the founder effect (Campbell et al., n.d.). Both are special cases. Drift happens in every generation of every finite population, and it gets stronger as population size shrinks (Wright, 1931).

![Simulated data from a Wright–Fisher model: 10 replicate lines, starting frequency 0.5, no selection](/vault-assets/bv-17-bang-chung-va-co-che-tien-hoa-1-en-72e3c17c.webp)
*Figure 1. Simulated data from a Wright–Fisher model: 10 replicate lines, starting frequency 0.5, no selection. At N = 20, most lines lose or fix the allele within 100 generations; at N = 500, the frequency only wanders slowly around its starting value.*

The model in Figure 1 has no selection, only random sampling of 2N gene copies each generation. Expected heterozygosity declines as $H_t = H_0 \left(1 - \frac{1}{2N}\right)^t$, so small populations lose variation much faster. Nei et al. (1975) analyzed how bottlenecks affect genetic variability along these lines. The damage depends on how far the population shrinks and how long it stays small: by the formula above, each generation at small size multiplies heterozygosity by another factor of $(1 - 1/2N)$.

**Nonrandom mating** changes genotype frequencies but not allele frequencies (Futuyma & Kirkpatrick, 2017). Selfing and inbreeding raise homozygosity, expose harmful recessive alleles, and cause inbreeding depression (Charlesworth & Willis, 2009). Positive assortative mating (similar individuals preferring each other) also raises homozygosity at the genes involved. Negative assortative mating (dissimilar individuals preferring each other) does the opposite and raises heterozygosity (Futuyma & Kirkpatrick, 2017). So "nonrandom mating increases homozygosity" is true for inbreeding and positive assortative mating, and false for negative assortative mating.

### 3.3. Neutral theory and the "extended synthesis"

By the late 1960s, protein sequence data showed that amino acid substitutions accumulated at a fairly steady and high rate. Kimura (1968) argued that this rate was too high to be explained by selection alone. Most molecular substitutions, he proposed, are neutral, neither helpful nor harmful, and become fixed through drift. Ohta (1973) extended this into the nearly neutral theory: many mutations are slightly harmful, and their fate depends on population size. In small populations, drift overrides weak selection.

Neutral theory is often presented as the next stage that replaced the modern synthesis. In fact it adds to the synthesis at the molecular level: much sequence change may be neutral, while adaptive evolution of form and function is still driven by selection (Futuyma & Kirkpatrick, 2017).

**Table 4.** Three frameworks for explaining evolution

| Criterion | Darwin | Modern synthesis | Neutral theory (Kimura) |
|---|---|---|---|
| Unit of evolution | Individual, species | Population | Population, viewed at the gene and sequence level |
| Raw material | Individual variation (mechanism unknown) | Mutation, recombination | Neutral and nearly neutral mutations |
| Main mechanism | Natural selection | Five forces, with selection as the directing force | Drift fixing neutral alleles |
| Where it applies best | Morphology, adaptation | Populations, speciation | DNA and protein sequences, the molecular clock |

Is a new framework needed? Laland et al. (2015) proposed an "extended evolutionary synthesis" that emphasizes developmental bias, forms of inheritance beyond genes, and niche construction. It is a proposal in an open debate, not a consensus in the field. The open question is whether these phenomena call for a new framework or fit within the familiar five forces.

## 4. Microevolution you can measure: the LTEE and Darwin's finches

Microevolution happens at the scale of populations over relatively short periods, so it can be studied experimentally. The two long-term programs below are the clearest examples.

The Long-Term Evolution Experiment (LTEE) in *E. coli* was started by Richard Lenski in 1988 with 12 populations descended from a single ancestor and grown in identical conditions. After 2,000 generations, mean fitness had risen by about 37% relative to the ancestor, and the populations had diverged from one another (Lenski et al., 1991). Around generation 31,500, one population evolved the ability to use citrate as a carbon source in the presence of oxygen (Cit⁺), something wild *E. coli* cannot do. Blount et al. (2008) showed that this innovation depended on historical contingency: it required earlier "potentiating" mutations in that same lineage. Good et al. (2017) analyzed genomes across 60,000 generations and described molecular evolutionary dynamics more complex than simple models predict.

```mermaid
flowchart TB
    A["1988: 12 populations from one ancestor"] --> B["2,000 generations: fitness up ≈ 37%"]
    B --> C["≈ 31,500 generations: Cit⁺ in one population"]
    C --> D["60,000 generations: molecular dynamics analysis"]
```

In the wild, Peter and Rosemary Grant followed Darwin's finches in the Galápagos Islands. After 30 years, they found that selection on beak size and shape fluctuated from year to year with climate, which makes long-term evolution hard to predict (Grant & Grant, 2002). They documented character displacement in *Geospiza fortis* when it competed with *G. magnirostris* (Grant & Grant, 2006). One hybrid lineage in the population became reproductively isolated after just three generations (Lamichhaney et al., 2018). An analysis of data from the 1977 drought is in [the report on natural selection in Darwin's finches](/en/blog/chon-loc-tu-nhien-va-tien-hoa-loai-chim-se-darwin/).

Both settings had the three ingredients an adapted population needs: heritable variation, selective pressure, and time for beneficial alleles to rise in frequency. The LTEE also shows the role of history: in the same environment, only one of the 12 populations evolved Cit⁺ (Blount et al., 2008).

So microevolution is something you can observe directly, not just infer. But it does not inevitably lead to a new species. All 12 LTEE populations are still *E. coli* after tens of thousands of generations, and the finch populations' beaks shift back and forth from year to year. Speciation needs one more thing, reproductive isolation, and to say isolated from whom, you first have to say what a species is.

## 5. What is a species? Mayr and the species concept debate

Ernst Mayr laid out the biological species concept (BSC) in a 1940 paper and a 1942 book (Mayr, 1940, 1942). Under the BSC, a species is a group of populations whose members can interbreed in nature and produce viable, fertile offspring, and which is reproductively isolated from other such groups. The core is reproductive isolation, not similarity in form or physiology. Two species can look very alike and still not interbreed; one species can be highly variable in phenotype.

The BSC has known limits. It doesn't apply to asexual organisms or fossil species, and it is hard to test for populations that live apart (Campbell et al., n.d.). That's why other concepts exist: morphological, ecological, and phylogenetic (Coyne & Orr, 2004).

De Queiroz (2007) proposed a way to reconcile them, the unified species concept. A species is defined as a separately evolving metapopulation lineage. Reproductive isolation, morphological difference, monophyly, and ecological difference stop being definitions and become lines of evidence for delimiting species. The more lines of evidence point the same way, the firmer the conclusion. The criteria for telling two closely related species apart that students learn in high school (morphology, geography and ecology, physiology and biochemistry, reproductive isolation) are therefore best read as four lines of evidence, not four definitions.

**Table 5.** Reproductive isolating mechanisms (Campbell et al., n.d.)

| Prezygotic (prevent fertilization) | Postzygotic (hybrids do poorly) |
|---|---|
| Habitat isolation, behavioral isolation (songs, courtship displays), temporal isolation (breeding seasons out of sync) | Reduced hybrid viability, early death |
| Mechanical isolation (reproductive organs don't fit), gametic isolation (sperm can't fertilize the egg) | Reduced hybrid fertility, as in the mule (horse × donkey); hybrid breakdown in later generations |

## 6. Speciation: allopatric, sympatric, and polyploid

Allopatric speciation happens when a population is split by a geographic barrier. Each part undergoes its own mutation, selection, and drift, and the parts gradually diverge until they are reproductively isolated. This is the common route. Sympatric speciation is rarer but still happens when gene flow is reduced by polyploidy, a shift to a new habitat, or sexual selection (Campbell et al., n.d.).

Darwin's finches are a familiar example of allopatric speciation on islands. But even on the Galápagos there is more than one route: alongside allopatric divergence and character displacement (Grant & Grant, 2006), there is hybrid speciation at the same ploidy level (Lamichhaney et al., 2018).

**Polyploidy** is the fastest route. In autopolyploidy, the chromosome set of a single species is doubled, for instance when faulty meiosis produces 2n gametes. A tetraploid (4n) plant crossed with a diploid (2n) plant gives sterile triploid (3n) offspring, so the 4n plant is reproductively isolated from its parent population from the first generation. In allopolyploidy, two different species hybridize and the hybrid is usually sterile. If the hybrid's chromosome set doubles, every chromosome has a homologous partner for meiosis, and the hybrid becomes a new, fertile species (Campbell et al., n.d.). The chromosomal mechanics of polyploidy are covered in [Chromosomal mutations](/en/blog/dot-bien-nhiem-sac-the/).

```mermaid
flowchart TB
    A["Species A (2n)"] --> B["2n gamete from faulty meiosis"]
    B --> C["Autotetraploid 4n: isolated from 2n"]
    D["Species A (2n) × Species B (2n)"] --> E["Sterile hybrid"]
    E --> F["Chromosome doubling: fertile allopolyploid"]
```

How common is polyploidy? Wood et al. (2009) combined cytological and phylogenetic databases and estimated that about 15% of speciation events in flowering plants and 31% in ferns are accompanied by an increase in ploidy; on average, 35% of species in a genus are polyploid. They found no evidence that polyploid lineages diversify faster after they form. Otto and Whitton (2000) review the frequency and evolution of polyploidy.

![Share of speciation events accompanied by an increase in ploidy in flowering plants and ferns, and the average share of polyploid species within a genus](/vault-assets/bv-17-bang-chung-va-co-che-tien-hoa-2-en-4bb404b5.webp)
*Figure 2. Share of speciation events accompanied by an increase in ploidy in flowering plants and ferns, and the average share of polyploid species within a genus. Data: Wood et al. (2009).*

Polyploidy is therefore an important route, especially for sympatric speciation in plants, but it is not the main route for all speciation in flowering plants: the remaining roughly 85% of speciation events in angiosperms involve no change in ploidy.

**Table 6.** Comparing three routes to speciation

| Criterion | Allopatric | Sympatric (without polyploidy) | Polyploidy |
|---|---|---|---|
| Starting condition | A geographic barrier splits the population | Gene flow reduced by habitat or sexual selection | Chromosome doubling (autopolyploidy) or hybridization plus doubling (allopolyploidy) |
| Main isolating mechanism | Differences accumulate during separation | Habitat and behavioral isolation | Different ploidy: hybrids with the parent species are sterile |
| Speed | Usually slow, many generations | Variable | Can happen in one generation |
| Example in this article | Divergence among finch populations on different islands | A hybrid finch lineage isolated after three generations (Lamichhaney et al., 2018) | ≈ 15% of events in angiosperms, 31% in ferns (Wood et al., 2009) |

## 7. Ten shortcuts worth stating more precisely

<div class="callout callout-warning">
<p class="callout-title">Common phrasing → more precise version</p>

1. "Fossils are dated by carbon decay" → carbon-14 only works for samples younger than about 55,000 years; older fossils are dated with U–Pb or Ar–Ar on volcanic ash layers (section 2.1).
2. "The appendix has no function" → reduced, but with a hypothesized function and maintained for ≥ 80 million years (section 2.2).
3. "Natural selection depletes the gene pool" → balancing selection maintains polymorphism (section 3.2).
4. "Chance effects mean natural disasters" → drift happens in every finite population (section 3.2).
5. "Nonrandom mating increases homozygosity" → negative assortative mating increases heterozygosity (section 3.2).
6. "The mutation rate is very low" (with no units) → state whether it is per nucleotide or per gene, per generation or per cell division; in humans ≈ 2.5 × 10⁻⁸ per nucleotide per generation (section 3.2).
7. "Neutral theory replaced the modern synthesis" → it adds to it at the molecular level (section 3.3).
8. "A species is a group of individuals that look alike" → the biological species concept rests on reproductive isolation (section 5).
9. "Polyploidy is the main route to new species in flowering plants" → about 15% of events in angiosperms (section 6).
10. "Microevolution produces new species" → reproductive isolation is also needed (section 4).

</div>

## 8. Conclusions and suggestions for learning and teaching

The "four lines of evidence, five forces, species, three routes" framework is good scaffolding. Most of its statements are supported; what it mostly needs is more precision and the numbers that go with it. When you teach or review this material, a few things help. Present Hardy–Weinberg as a null hypothesis and have students run the χ² test themselves. Classify the forces by asking whether each changes allele or only genotype frequencies, whether it is directional or random, and whether it raises or lowers diversity. Add continuous drift, balancing selection, and neutral theory. Replace "the functionless appendix" with "vestigial structure."

The article's limits should be stated plainly: the sources were selected rather than systematically searched, the math was kept to a minimum, and the debate over the unit of selection (gene, individual, or group) is out of scope.

The next article in the series moves on to macroevolution: [the origin and development of life](/en/blog/su-phat-sinh-va-phat-trien-cua-su-song/) across the geologic eras.

## Frequently asked questions

**Why can't carbon-14 date dinosaur fossils?** Carbon-14 has a half-life of about 5,730 years, and the IntCal20 calibration curve covers only 0–55,000 years. Dinosaur fossils, tens of millions of years old, are dated through the volcanic ash layers above and below them, using U–Pb on zircon or Ar–Ar (Bowring et al., 2006; Reimer et al., 2020).

**Can evolution be observed within a human lifetime?** Yes. The *E. coli* LTEE recorded a fitness gain of about 37% after 2,000 generations, and citrate use appeared around generation 31,500 (Lenski et al., 1991; Blount et al., 2008); Darwin's finches showed selection fluctuating over 30 years (Grant & Grant, 2002).

**Does the appendix have a function?** The appendix is reduced compared with the cecum of plant-eating mammals, but it has evolved independently at least twice in mammals and has persisted for at least 80 million years (Smith et al., 2009). The proposed function is a refuge for beneficial gut bacteria; that remains a hypothesis.

**What is the Hardy–Weinberg principle used for?** It serves as a null hypothesis. From allele frequencies you calculate expected genotype counts as p² : 2pq : q², then compare them with observed counts using a χ² test with one degree of freedom. A significant departure means at least one condition is being violated (section 3.1).

## References

Allison, A. C. (1954). Protection afforded by sickle-cell trait against subtertian malarial infection. *BMJ, 1*(4857), 290–294. https://doi.org/10.1136/bmj.1.4857.290

Blount, Z. D., Borland, C. Z., & Lenski, R. E. (2008). Historical contingency and the evolution of a key innovation in an experimental population of *Escherichia coli*. *Proceedings of the National Academy of Sciences, 105*(23), 7899–7906. https://doi.org/10.1073/pnas.0803151105

Bowring, S. A., Schoene, B., Crowley, J. L., Ramezani, J., & Condon, D. J. (2006). High-precision U-Pb zircon geochronology and the stratigraphic record: Progress and promise. *The Paleontological Society Papers, 12*, 25–45. https://doi.org/10.1017/S1089332600001339

Campbell, N. A., Reece, J. B., et al. (n.d.). *Campbell Biology* (Vietnamese translation), Unit 4: Mechanisms of Evolution.

Charlesworth, D. (2006). Balancing selection and its effects on sequences in nearby genome regions. *PLoS Genetics, 2*(4), e64. https://doi.org/10.1371/journal.pgen.0020064

Charlesworth, D., & Willis, J. H. (2009). The genetics of inbreeding depression. *Nature Reviews Genetics, 10*(11), 783–796. https://doi.org/10.1038/nrg2664

Coyne, J. A., & Orr, H. A. (2004). *Speciation*. Sinauer Associates.

de Queiroz, K. (2007). Species concepts and species delimitation. *Systematic Biology, 56*(6), 879–886. https://doi.org/10.1080/10635150701701083

Futuyma, D. J., & Kirkpatrick, M. (2017). *Evolution* (4th ed.). Sinauer Associates.

Good, B. H., McDonald, M. J., Barrick, J. E., Lenski, R. E., & Desai, M. M. (2017). The dynamics of molecular evolution over 60,000 generations. *Nature, 551*(7678), 45–50. https://doi.org/10.1038/nature24287

Grant, P. R., & Grant, B. R. (2002). Unpredictable evolution in a 30-year study of Darwin's finches. *Science, 296*(5568), 707–711. https://doi.org/10.1126/science.1070315

Grant, P. R., & Grant, B. R. (2006). Evolution of character displacement in Darwin's finches. *Science, 313*(5784), 224–226. https://doi.org/10.1126/science.1128374

Halder, G., Callaerts, P., & Gehring, W. J. (1995). Induction of ectopic eyes by targeted expression of the *eyeless* gene in *Drosophila*. *Science, 267*(5205), 1788–1792. https://doi.org/10.1126/science.7892602

Hardy, G. H. (1908). Mendelian proportions in a mixed population. *Science, 28*(706), 49–50. https://doi.org/10.1126/science.28.706.49

Hug, L. A., Baker, B. J., Anantharaman, K., Brown, C. T., Probst, A. J., Castelle, C. J., et al. (2016). A new view of the tree of life. *Nature Microbiology, 1*(5), Article 16048. https://doi.org/10.1038/nmicrobiol.2016.48

Kimura, M. (1968). Evolutionary rate at the molecular level. *Nature, 217*(5129), 624–626. https://doi.org/10.1038/217624a0

Laland, K. N., Uller, T., Feldman, M. W., Sterelny, K., Müller, G. B., Moczek, A., Jablonka, E., & Odling-Smee, J. (2015). The extended evolutionary synthesis: Its structure, assumptions and predictions. *Proceedings of the Royal Society B: Biological Sciences, 282*(1813), 20151019. https://doi.org/10.1098/rspb.2015.1019

Lamichhaney, S., Han, F., Webster, M. T., Andersson, L., Grant, B. R., & Grant, P. R. (2018). Rapid hybrid speciation in Darwin's finches. *Science, 359*(6372), 224–228. https://doi.org/10.1126/science.aao4593

Lenski, R. E., Rose, M. R., Simpson, S. C., & Tadler, S. C. (1991). Long-term experimental evolution in *Escherichia coli*. I. Adaptation and divergence during 2,000 generations. *The American Naturalist, 138*(6), 1315–1341. https://doi.org/10.1086/285289

Mayr, E. (1940). Speciation phenomena in birds. *The American Naturalist, 74*(752), 249–278. https://doi.org/10.1086/280892

Mayr, E. (1942). *Systematics and the origin of species*. Columbia University Press.

Nachman, M. W., & Crowell, S. L. (2000). Estimate of the mutation rate per nucleotide in humans. *Genetics, 156*(1), 297–304. https://doi.org/10.1093/genetics/156.1.297

Nei, M., Maruyama, T., & Chakraborty, R. (1975). The bottleneck effect and genetic variability in populations. *Evolution, 29*(1), 1–10. https://doi.org/10.1111/j.1558-5646.1975.tb00807.x

Ohta, T. (1973). Slightly deleterious mutant substitutions in evolution. *Nature, 246*(5428), 96–98. https://doi.org/10.1038/246096a0

Otto, S. P., & Whitton, J. (2000). Polyploid incidence and evolution. *Annual Review of Genetics, 34*, 401–437. https://doi.org/10.1146/annurev.genet.34.1.401

Reimer, P. J., Austin, W. E. N., Bard, E., Bayliss, A., Blackwell, P. G., Bronk Ramsey, C., et al. (2020). The IntCal20 Northern Hemisphere radiocarbon age calibration curve (0–55 cal kBP). *Radiocarbon, 62*(4), 725–757. https://doi.org/10.1017/RDC.2020.41

Shubin, N., Tabin, C., & Carroll, S. (2009). Deep homology and the origins of evolutionary novelty. *Nature, 457*(7231), 818–823. https://doi.org/10.1038/nature07891

Smith, H. F., Fisher, R. E., Everett, M. L., Thomas, A. D., Bollinger, R. R., & Parker, W. (2009). Comparative anatomy and phylogenetic distribution of the mammalian cecal appendix. *Journal of Evolutionary Biology, 22*(10), 1984–1999. https://doi.org/10.1111/j.1420-9101.2009.01809.x

Theobald, D. L. (2010). A formal test of the theory of universal common ancestry. *Nature, 465*(7295), 219–222. https://doi.org/10.1038/nature09014

Wood, T. E., Takebayashi, N., Barker, M. S., Mayrose, I., Greenspoon, P. B., & Rieseberg, L. H. (2009). The frequency of polyploid speciation in vascular plants. *Proceedings of the National Academy of Sciences, 106*(33), 13875–13879. https://doi.org/10.1073/pnas.0811575106

Wright, S. (1931). Evolution in Mendelian populations. *Genetics, 16*(2), 97–159. https://doi.org/10.1093/genetics/16.2.97
