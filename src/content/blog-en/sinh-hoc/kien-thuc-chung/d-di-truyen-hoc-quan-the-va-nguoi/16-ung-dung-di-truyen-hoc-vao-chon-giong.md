---
title: >-
  Plant and Animal Breeding Methods: From Hybrid Vigor and Mutagenesis to Gene
  Editing
type: article
tags:
  - article
  - biology
  - plant-breeding
  - heterosis
  - biotechnology
section: Sinh học
folder: Sinh học / Kiến thức chung / D - Di truyền học quần thể và người
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Sinh học/BV - 16 - Ứng dụng di truyền học
  vào chọn giống (EN).md
url: /en/blog/ung-dung-di-truyen-hoc-vao-chon-giong/
topic: biology
updated: '2026-12-06'
date: '2026-12-06'
status: draft
order: 16
lang: en
translationUrl: /blog/ung-dung-di-truyen-hoc-vao-chon-giong/
translationTitle: 'Các phương pháp tạo giống: từ ưu thế lai, gây đột biến đến chỉnh sửa gen'
description: >-
  How new crop and livestock varieties are made: pure lines, heterosis,
  mutagenesis, cell culture, GMOs, genomic selection and CRISPR, with the
  original studies.
isIndex: false
---
Every method for creating a new variety, whether it is crossing pure lines and exploiting hybrid vigor, mutagenesis, cell technology, genetic engineering, genomic selection or CRISPR gene editing, solves the same problem: create or find useful genetic variation, pick the individuals that carry it, then fix it and multiply it. The methods differ in where the variation comes from and in how fast and how precisely the selection step works. One measurable example: in US Holstein dairy cattle, genomic selection cut the generation interval on the sire-of-bulls pathway from about 7 years to under 2.5 years (García-Ruiz et al., 2016). This article is written for high school seniors, students preparing for biology olympiads, and first-year undergraduates in biology, agriculture and biotechnology, and it ties each method to the original study that proved it worked.

<div class="callout callout-note">
<p class="callout-title">Quick summary</p>

- Every breeding method follows one axis: **source of variation → selection → fixation → multiplication**.
- There are four sources of variation: recombining existing alleles, random mutation, foreign genes (recombinant DNA), and targeted changes at a chosen locus.
- Heterosis has more than one explanation; current genomic evidence points to many loci and to masked deleterious recessive alleles.
- Dolly the sheep was made by fusing a whole mammary cell with an enucleated egg; she carried the donor's nuclear DNA but the egg's mtDNA.
- Molecular markers, genomic selection and CRISPR do not replace classical crossing and selection; they make them faster and more precise.

</div>

## 1. What a variety is and what the breeding process involves

A variety (in crops) or breed (in livestock) is a population of plants or animals selected by people that is genetically uniform, stable across generations, and gives yield and quality suited to a particular set of growing conditions. Uniformity and stability require a fixed genotype. "Suited to" is a reminder that a variety that does well in one region may do poorly in another.

According to the standard Vietnamese grade 12 biology textbook, published by Vietnam's Ministry of Education and Training, creating a new variety requires a source of genetic variation: recombination, mutation and recombinant DNA. Breeders then pick the desired gene combinations and bring them to a homozygous state to produce a true-breeding variety (Bộ Giáo dục và Đào tạo [Bộ GD&ĐT], n.d.). Written as a process, the breeder's work has four steps:

1. **Create variation**: crossing, mutagenesis, gene transfer or gene editing.
2. **Evaluate and select**: assess phenotype (or genotype) to pick individuals carrying the desired gene combination.
3. **Fix**: bring that combination to a homozygous state (a pure line) or maintain it by clonal propagation.
4. **Multiply and release**: field trials, seed or stock multiplication, distribution.

```mermaid
flowchart TB
    A["1. Source of variation<br/>recombination · mutation · foreign genes · gene editing"] --> B["2. Selection<br/>on phenotype or on DNA"]
    B --> C["3. Fixation<br/>pure line · clonal propagation · F1 hybrid"]
    C --> D["4. Multiplication and release"]
```

Germplasm for step 1 comes in two kinds. Natural germplasm includes local landraces, wild species and wild relatives of crops and livestock; artificial germplasm is the lines and varieties that people have created. Natural germplasm is valuable because it may hold alleles for disease resistance or drought tolerance that widely grown varieties have lost. Keeping it requires seed banks, field collections and protected areas, which means long-term investment.

Step 2 is the bottleneck of classical breeding. Phenotype is the product of genotype and environment, so a plant that is tall because of good soil is easy to confuse with one that is tall because it carries a good allele (see [norm of reaction and phenotypic plasticity](/en/blog/di-truyen-ngoai-nhan-moi-truong-va-bien-di/)). To be sure, you need trials across several seasons and locations; for perennial crops and livestock, that means several years. Most of the advances in sections 4 and 7 are ways of shortening exactly this bottleneck.

<div class="callout callout-warning">
<p class="callout-title">Two common mix-ups</p>

**A pure line is not the same as a variety.** A pure line is a set of individuals homozygous at almost every locus; it can be a variety (like IR8) or simply a parent line for producing hybrid seed. **Uniform is not the same as homozygous.** An F1 hybrid variety is heterozygous at a great many loci yet still uniform, because every F1 plant made from the same two pure lines has the same genotype. What it cannot keep is stability into the next generation, so hybrid varieties have to be produced again every season.

</div>

## 2. Recombination: pure lines and heterosis

### 2.1. The cytological basis of recombination

Recombinant variation means new combinations of alleles that arise from crossing, without any new allele appearing. All three mechanisms that produce it belong to sexual reproduction: chromosome pairs assort independently in meiosis, crossing over between non-sister chromatids creates chromosomes carrying new allele combinations, and fertilization joins gametes at random (see [meiosis and gametes](/en/blog/nguyen-phan-giam-phan-va-bai-tap-giao-tu/), [recombination between linked genes](/en/blog/lien-ket-gen-va-hoan-vi-gen/)). Independent assortment alone means an individual heterozygous for $n$ gene pairs on $n$ different chromosome pairs makes $2^n$ kinds of gametes. That is why a cross between two different parent varieties can produce offspring with combinations never seen in either parent.

### 2.2. Building pure lines from recombination

Producing a pure line from recombinant variation takes three jobs: cross different parent lines to create new gene combinations; pick the desired combinations; and self-pollinate or inbreed for many generations to bring those genes to homozygosity (Bộ GD&ĐT, n.d.).

The classic example is IR8 rice. In 1962, Peter Jennings's team at the International Rice Research Institute (IRRI) crossed Dee-geo-woo-gen, a semi-dwarf variety from Taiwan, with Peta, a tall variety from Indonesia. In the F2 they noticed that short stature was controlled by a single recessive gene, later named *sd-1*. In 1964, Hank Beachell picked a single plant from the F4 generation and named it IR8-288-3; after trials in several countries, IRRI released IR8 on November 28, 1966 (International Rice Research Institute [IRRI], 2020). IR8 went through all three jobs: crossing, selection in the segregating generations, fixation by selfing.

Why self for so many generations? At a heterozygous locus Aa, each round of selfing gives 1/4 AA : 1/2 Aa : 1/4 aa, so the share of heterozygotes halves. After $t$ generations, the proportion of loci still heterozygous is

$$H_t = H_0 \left(\tfrac{1}{2}\right)^t$$

Starting from a fully heterozygous F1, about 1.56% of loci are still heterozygous after 6 generations of selfing, and 0.39% after 8 (Figure 1). The price is **inbreeding depression**: as homozygosity rises, deleterious recessive alleles that were masked in heterozygotes show up in aa homozygotes, and plants become weaker and lower yielding. This is the same phenomenon analyzed with the inbreeding coefficient $F$ in the [population genetics article](/en/blog/di-truyen-hoc-quan-the/).

<div class="callout callout-example">
<p class="callout-title">One locus versus a hundred</p>

The $H_t$ formula is about a single locus. The breeder's question is different: what share of individuals is homozygous at **every** segregating locus? With $n$ independent loci, that share is $\left(1 - (1/2)^t\right)^n$. If the parents differ at only 10 loci, about 85.4% of individuals are fully homozygous after 6 generations of selfing; if they differ at 100 loci, the figure drops to about 20.7%, and reaches about 67.6% after 8 generations. Real parent varieties usually differ at a great many loci, so a "pure" line after a few generations of selfing may still be segregating in some regions of the genome.

</div>

![Proportion of loci still heterozygous by number of selfing generations after F1 (calculated from H_t = H_0(1/2)^t, not measured data), compared with doubled…](/vault-assets/bv-16-ung-dung-di-truyen-hoc-vao-chon-giong-1-en-201fbfc6.webp)
*Figure 1. Proportion of loci still heterozygous by number of selfing generations after F1 (calculated from $H_t = H_0(1/2)^t$, not measured data), compared with doubled haploids, which are homozygous at every locus after a single step (section 4.2).*

### 2.3. Heterosis: the phenomenon, the hypotheses and the evidence

**Heterosis** (hybrid vigor) is when hybrid offspring show greater vigor, growth, stress tolerance and yield than their parents. It peaks in the F1 and declines in later generations, so F1 hybrids are sold as a commercial product rather than kept as seed stock (Bộ GD&ĐT, n.d.). Farmers who grow hybrid corn or hybrid rice therefore have to buy fresh F1 seed every season.

To produce heterosis, breeders use single crosses (A × B), double crosses ((A × B) × (C × D)) and reciprocal crosses to find the best combination. In some cases the cross in one direction shows no heterosis while the reciprocal cross does (Bộ GD&ĐT, n.d.), which hints at a role for cytoplasm passed down through the mother ([extranuclear inheritance](/en/blog/di-truyen-ngoai-nhan-moi-truong-va-bien-di/)).

The mechanism of heterosis has been debated since the early twentieth century (Charlesworth & Willis, 2009). Vietnamese high school textbooks present the overdominance hypothesis (Bộ GD&ĐT, n.d.); the fuller picture includes at least three hypotheses (Table 1).

*Table 1. Three main hypotheses for heterosis*

| Hypothesis | Core idea | Testable prediction | Evidence, sources |
|---|---|---|---|
| Dominance | Each parent line carries deleterious recessive alleles at different loci; in the F1, the dominant allele from one line masks the recessive allele from the other | A pure line carrying all the good dominant alleles could match the F1; heterosis drops by about half in the F2 | Jones (1917) added the idea of dominance of linked factors; Charlesworth and Willis (2009) |
| Overdominance | At a single locus, the heterozygote outperforms both homozygotes: AA < Aa > aa | No pure line can match the F1 | Proposed in the early twentieth century; little support at the level of individual loci (Charlesworth & Willis, 2009; Huang et al., 2016) |
| Gene interaction and regulation of expression | Alleles at different loci interact (epistasis); parental genomes differ in gene content and expression patterns | Heterosis depends on the specific cross and on each trait | Schnable and Springer (2013) |

The dominance hypothesis met an early objection: if all you need is to collect enough dominant alleles, why can't anyone breed a pure line as good as the F1? Jones (1917) answered with the idea of "dominance of linked factors." Favorable dominant alleles and deleterious recessive alleles lie interspersed on the same chromosomes, so tightly linked that it is hard to separate them and gather every dominant allele into one line. A consequence of this argument is that a chromosome segment carrying a favorable dominant allele at one locus and a deleterious recessive allele at the neighboring locus will, when heterozygous, look like overdominance even though each locus acts only by dominance. This is usually called pseudo-overdominance.

Modern evidence does not support a single mechanism. Schnable and Springer (2013) concluded that heterosis is usually caused by many loci, each affecting different traits in different hybrid combinations, and that complementation of alleles, gene content and gene expression patterns is probably a key factor. Charlesworth and Willis (2009), synthesizing classical genetics and molecular evolution, argued that inbreeding depression and heterosis are caused mainly by deleterious recessive mutations; the two phenomena are two sides of the same coin.

The largest genomic dataset comes from rice. Huang and colleagues (2016) generated, sequenced and phenotyped 10,074 F2 lines from 17 representative hybrid rice crosses. They found no heterosis locus shared by all lines. Within each group of crosses, a small number of loci from the female parent explained most of the hybrid's yield advantage over the male parent, and at some loci the data supported incomplete dominance of the heterozygote for yield-related traits. The result leans toward dominance rather than overdominance at individual loci.

Why does heterosis decline from the F2 onward? Under the dominance hypothesis, the F1 is heterozygous at every locus where the parents differ, while in the F2 one quarter of individuals are homozygous recessive at each locus. The code below simulates this with 10 independent loci.

```python
import numpy as np
import pandas as pd

rng = np.random.default_rng(16)
n_loci = 10                      # 10 independent loci, each with one favorable dominant allele A
# P1 is dominant at loci 0-4, P2 at loci 5-9 (different deleterious recessives)
p1 = np.array([2]*5 + [0]*5)     # number of A alleles at each locus (0, 1 or 2)
p2 = 2 - p1

def value(n_A, h=1.0):
    """Per locus: AA = 1, Aa = h, aa = 0. h = 1 means complete dominance."""
    return np.where(n_A == 2, 1.0, np.where(n_A == 1, h, 0.0)).sum(axis=-1)

def gametes(genotype, n_ind):
    # each locus passes on one allele; a heterozygote passes A with probability 1/2
    return rng.binomial(1, genotype / 2, size=(n_ind, n_loci))

f1 = np.ones(n_loci)             # F1 is heterozygous Aa at every locus
f2 = gametes(f1, 5000) + gametes(f1, 5000)   # self F1 -> F2

results = []
for h in (1.0, 0.75, 0.5):       # complete dominance, partial dominance, additive
    midparent = (value(p1, h) + value(p2, h)) / 2
    for gen, v in (("F1", value(f1, h)), ("F2", value(f2, h).mean())):
        results.append({"h": h, "generation": gen, "mean value": round(float(v), 2),
                        "heterosis over midparent (%)": round(100 * (v - midparent) / midparent, 1)})
print(pd.DataFrame(results).to_string(index=False))
```

```text
   h generation  mean value  heterosis over midparent (%)
1.00         F1       10.00                         100.0
1.00         F2        7.53                          50.5
0.75         F1        7.50                          50.0
0.75         F2        6.28                          25.5
0.50         F1        5.00                           0.0
0.50         F2        5.03                           0.5
```

With dominance (h = 1 or 0.75), heterosis in the F2 is only about half of what it was in the F1, matching the halving of heterozygosity. When alleles act additively (h = 0.5), the F1 just equals the midparent value. No dominance, no heterosis, even though the F1 is heterozygous at every locus.

On the applied side, hybrid corn was one of the first cases of genetic theory being put to successful use in food production. Oddly, as of 2001 the genetic basis of heterosis was still not well understood, yet new hybrids kept outyielding older ones because they were hardier and more stress tolerant (Duvick, 2001). In rice, China launched a national "super rice" breeding program in 1996; from 1998 to 2005, 34 super hybrid rice varieties were released, planted on a combined 13.5 million hectares and adding 6.7 billion kilograms of grain (Cheng et al., 2007).

## 3. Mutagenesis and polyploidy

When the desired alleles are not already in the gene pool, breeders can create them by mutation. The process has three steps (Bộ GD&ĐT, n.d.):

1. Treat the material (seeds, shoots, pollen, microorganisms) with a physical mutagen (X-rays, gamma rays, ultraviolet light) or a chemical one (alkylating agents, 5-BU, colchicine) at a suitable dose and duration.
2. Select mutants with the desired phenotype.
3. Develop pure lines from the selected mutants.

The method rests on Muller (1927), who showed that X-rays cause mutations in the fruit fly *Drosophila*, meaning mutation could be induced artificially. Ten years later, Blakeslee and Avery (1937) described methods for using colchicine to double chromosome number in plants. Colchicine blocks spindle formation, so chromosomes that have already replicated fail to separate, producing polyploid cells.

As for scale, Ahloowalia and colleagues (2004) counted more than 2,250 crop varieties released worldwide over roughly the preceding 70 years that were derived directly from mutants or from their progeny. The authors also noted that mutation breeding has mostly improved already well-adapted varieties by altering one or two traits, and that some of these changes increased yield and quality. That is the most sensible use of mutation: keep almost the entire genotype of a good variety and fix only its weak point.

Polyploidization is its own branch of mutagenesis. The textbook example is making tetraploid mulberry, then crossing it with the diploid form to get triploid mulberry with high leaf yield (Bộ GD&ĐT, n.d.). Triploids are sterile because three homologous chromosome sets cannot pair and segregate evenly in meiosis (see [chromosomal mutations](/en/blog/dot-bien-nhiem-sac-the/)). For crops grown for leaves, stems or seedless fruit, though, sterility is an advantage.

Mutagenesis works best in microorganisms because they reproduce quickly, form large populations and are easy to screen (Bộ GD&ĐT, n.d.). In crops, the main limitation is that mutation is undirected: the mutagen does not choose which gene changes, and most mutations are harmful or have no visible effect. To find one useful mutant, breeders must treat and screen very large numbers of samples, then remove the harmful mutations that come along with it by backcrossing or further rounds of selection. The method is rarely used in higher animals. Their reproductive organs sit deep inside the body and are hard to treat. Their bodies are sensitive and readily die or become sterile after irradiation or chemical treatment. Long generation times and few offspring also make rare mutants hard to screen for.

<div class="callout callout-example">
<p class="callout-title">Seeing polyploidy on a slide</p>

A squash preparation of colchicine-treated onion root tips is the classic experiment for seeing polyploidization with your own eyes. Root tips are where cells divide most actively, so colchicine's effect on the spindle shows clearly: compared with an untreated control slide, the treated slide contains cells whose chromosome number has multiplied.

</div>

## 4. Plant cell technology

### 4.1. Tissue culture and micropropagation

Plant cells are totipotent: a differentiated cell still carries all the genetic information needed to regenerate a complete plant. By culturing tissue explants on a nutrient medium with a suitable ratio of auxin to cytokinin, you get callus, and then steer the callus to form shoots and roots. Micropropagation can produce thousands of uniform, disease-free plants from a single mother plant in a short time.

Keep in mind that micropropagation produces **copies** of an existing genotype, so it belongs to the "multiply" step, not the "create variation" step. The exception is somaclonal variation that arises during culture, which can be screened as a minor source of variation.

### 4.2. Anther culture and doubled haploids

Guha and Maheshwari (1964) were the first to obtain embryos from anthers of *Datura* cultured in vitro, opening the way to producing haploid plants from gametes. Making doubled haploids works like this: culture pollen or ovules (n) to get haploid plants; treat them with colchicine to double the chromosome set; recover 2n plants that are homozygous at every locus. As Figure 1 shows, selfing needs many generations to push heterozygosity below 1–2%, while doubled haploids get there in one step. According to Forster and colleagues (2007), technical advances, a better understanding of the underlying control mechanisms and demand from applications have revived interest in haploids for breeding.

Haploid tissue has another advantage for screening. Each gene has only one copy, so recessive alleles show up in the phenotype immediately instead of being masked by a dominant allele. In principle, then, you can culture haploid cells on media containing herbicide, at low temperature or under high osmotic pressure to select tolerant cell lines, and then double them. This is an inference from the mechanism; how well it works for any given trait depends on species-specific research.

### 4.3. Protoplast fusion

Protoplast fusion goes like this: remove the cellulose wall with enzymes to get protoplasts; fuse protoplasts from two species using polyethylene glycol (PEG) or electrical pulses; select the hybrid cells; culture them to regenerate hybrid plants. Davey and colleagues (2005) stress the value of somatic hybridization: it can combine all or part of the nuclear and cytoplasmic genomes of two species, even two genera, getting around the sterility barriers of sexual crosses. The same review also notes that many species remain very hard to culture as protoplasts despite more than four decades of effort.

The classic example is the somatic hybrid between potato and tomato that Melchers and colleagues (1978) regenerated from fused protoplasts. It is a proof of principle that two different species can combine their genomes by a cellular route, not a commercial variety. A somatic hybrid carries the chromosome sets of both species, much like an amphidiploid made by wide crossing (between species or genera) followed by chromosome doubling.

The three techniques in this section sit at three different points on the breeding axis: micropropagation belongs to multiplication, doubled haploids to fixation, and protoplast fusion to creating variation. In animals the picture is completely different. Differentiated animal cells do not regenerate into whole organisms on their own the way plant cells do, so cloning has to rely on the cytoplasm of an egg.

## 5. Animal cell technology

### 5.1. Cloning by somatic cell nuclear transfer

In 1997, Wilmut and colleagues reported live lambs born from three cell populations: mammary cells from an adult ewe, fetal cells and embryonic cells. The technical detail that made it work was putting the donor cells into a quiescent state before nuclear transfer. The lamb born from a mammary cell was Dolly. Biologically, the authors' most important conclusion was that a lamb born from an adult cell confirms that differentiation of that cell did not involve irreversible modification of the genetic material required for development (Wilmut et al., 1997).

The technique was **electrofusion of the whole donor cell with an enucleated egg**, not removing the nucleus and injecting it into the egg (Evans et al., 1999). In outline:

1. Take mammary cells from the donor ewe, culture them and bring them into quiescence.
2. Take an unfertilized egg from another ewe and remove its nucleus.
3. Place the donor cell next to the enucleated egg and fuse the two with an electrical pulse.
4. Culture the embryo to a suitable stage, then transfer it into the uterus of a surrogate ewe.

Because the whole cell was fused, it was predicted that clones would carry mtDNA from both the donor cell and the egg. Evans and colleagues (1999) tested Dolly and nine other sheep cloned from fetal cells: in all ten, the mtDNA came only from the recipient egg, and no donor-cell mtDNA was detected. So these animals are copies in terms of nuclear DNA but are in fact genetic chimeras: nuclear DNA from the donor cell, mtDNA from the egg. Calling Dolly "identical" to the nucleus donor is not accurate (see [extranuclear inheritance](/en/blog/di-truyen-ngoai-nhan-moi-truong-va-bien-di/)).

For breeding, cloning belongs to the "multiply" step. It preserves a valuable genotype, for example an individual with an unusual trait or one carrying a transgene, but it does not create new variation.

### 5.2. Embryo transfer and embryo splitting

These two terms often get mixed up. **Embryo transfer** means moving an embryo from a donor female into the uterus of a recipient female to carry the pregnancy. **Embryo splitting** means dividing an early embryo into several parts, each of which develops into an individual with the same genotype, before each part is transferred. Willadsen (1979) described a method for culturing micromanipulated sheep embryos and used it to produce identical (monozygotic) twin lambs. So the technique for getting several offspring with the same genotype from one embryo is embryo splitting combined with embryo transfer.

## 6. Genetic engineering: recombinant DNA and genetically modified organisms

### 6.1. The principle

Genetic engineering moves a gene from one species into another, so the source of variation is a foreign gene. The basic components are the gene to be transferred, a vector such as a plasmid, phage or artificial chromosome, restriction enzymes and DNA ligase (Brown, 2016). A plasmid is a circular, double-stranded DNA molecule in the bacterial cytoplasm, outside the nucleoid, that replicates independently of the chromosome.

```mermaid
flowchart TB
    A["Isolate the target gene and the plasmid"] --> B["Cut both with the same restriction enzyme"]
    B --> C["Join with DNA ligase → recombinant DNA"]
    C --> D["Transform host cells<br/>CaCl₂ or electroporation"]
    D --> E["Select cells carrying recombinant DNA<br/>using a marker gene"]
    E --> F["Culture, express the gene, collect the product"]
```

This is also the sequence of a basic molecular biology lab: plasmid isolation, restriction digestion, transformation of *E. coli*, and colony selection on antibiotic plates (see [analyzing molecular biology lab results](/en/blog/bao-cao-tong-ket-thuc-hanh-sinh-hoc-phan-tu-phan-tich-ket-qua/)).

### 6.2. Bacteria that make human hormones

In 1977, Itakura and colleagues chemically synthesized a gene encoding somatostatin, a 14-amino-acid hormone, and joined it downstream of the *lacZ* gene so that *E. coli* expressed it as a fusion protein with β-galactosidase. They then used cyanogen bromide to cleave the fusion and release somatostatin (Itakura et al., 1977).

Human insulin came next. Goeddel and colleagues (1979), with Itakura as a coauthor, separately synthesized genes for the A and B chains of insulin, expressed each in *E. coli*, then joined the two chains in vitro to make active insulin. Getting from a small 14-amino-acid hormone to two-chain insulin took just two years.

### 6.3. Genetically modified crops

Delayed-ripening tomatoes came from two different strategies. Smith and colleagues (1988) used antisense RNA to suppress the polygalacturonase gene, which encodes an enzyme that breaks down pectin in the cell wall, so the fruit softened more slowly. Hamilton and colleagues (1990) used an antisense gene to block synthesis of ethylene, the hormone that drives ripening (the ACC oxidase gene); Oeller and colleagues (1991) suppressed ACC synthase, and as the title of their paper says, this inhibition of ripening was reversible. The ethylene strategy suppresses ripening itself; the polygalacturonase strategy only slows softening.

Bt cotton carries a *cry* gene from the bacterium *Bacillus thuringiensis*, which encodes a protein toxic to the larvae of certain insect pests. Perlak and colleagues (1990) reported insect-resistant transgenic cotton plants.

<div class="callout callout-warning">
<p class="callout-title">Biosafety</p>

Commonly raised concerns about genetically modified crops include transgene flow to wild relatives, effects on non-target organisms and the evolution of resistance in pests (National Academies of Sciences, Engineering, and Medicine [NASEM], 2016). Each country has its own risk assessment and approval process; this article does not analyze policy.

</div>

## 7. Molecular markers, genomic selection and gene editing

### 7.1. Marker-assisted selection

Marker-assisted selection (MAS) picks individuals based on a DNA marker tightly linked to a target gene instead of waiting for the phenotype. According to Nguyễn Đức Thành (2014), markers for MAS should ideally be codominant, stable, cheap, easy to use and evenly spread across the genome; SCAR and STS markers have been used for MAS and for checking the purity of hybrid seed. The biggest benefit is that selection can happen at the seedling stage, in any environment. A DNA marker does not change with season or soil, so selection results are not clouded by the environment the way phenotypic selection is. The limitation of MAS is that you need to know in advance about a major gene and a marker tightly linked to it. If the marker sits far from the gene, crossing over can separate the two and the marker loses its predictive value.

### 7.2. Genomic selection

MAS suits traits controlled by a few major genes, but many economic traits are controlled by a large number of small-effect genes. Meuwissen, Hayes and Goddard (2001) proposed estimating the effects of all markers densely covering the genome at once in a reference population, then using those effects to predict the breeding value of individuals that have only been genotyped. This idea is called genomic selection.

Why does genomic selection speed up genetic progress? The basic equation of quantitative genetics for genetic gain per year is

$$\frac{\Delta G}{\text{year}} = \frac{i \cdot r \cdot \sigma_A}{L}$$

where $i$ is selection intensity, $r$ is the accuracy of the estimated breeding value, $\sigma_A$ is the additive genetic standard deviation and $L$ is the generation interval (Falconer & Mackay, 1996). In dairy cattle, evaluating a bull by progeny testing means waiting until his daughters are milking, so $L$ is long. Genomic selection allows a prediction as soon as the bull calf is born.

```python
# Annual genetic gain: ΔG/year = i * r * sigma_A / L
i, r, sigma_A = 2.0, 0.7, 100.0      # assumed values, for illustration only
for L in (7.0, 2.5):                 # generation interval (years)
    print(f"L = {L} years -> ΔG/year = {i * r * sigma_A / L:.1f} units")
print(f"Ratio: {7.0 / 2.5:.1f}x")
```

```text
L = 7.0 years -> ΔG/year = 20.0 units
L = 2.5 years -> ΔG/year = 56.0 units
Ratio: 2.8x
```

Real data from US Holsteins: García-Ruiz and colleagues (2016) found that the generation interval on the sire-of-bulls pathway fell from about 7 years to under 2.5 years, and annual genetic gain rose by roughly 50–100% for yield traits and 3- to 4-fold for low-heritability traits. The illustrative calculation changes only $L$ and holds everything else constant, so its 2.8x figure should not be compared directly with the real-world gains.

### 7.3. CRISPR/Cas gene editing in crops

Gene editing creates variation that is **targeted to a specific locus**. Chen and colleagues (2019) concluded that CRISPR/Cas enables efficient targeted modification in most crops, including base editing tools that change single nucleotides, and that DNA-free methods of delivering the editing machinery into cells have tied gene editing to breeding. Gao (2021) highlights improvements made possible by gene editing that conventional breeding cannot achieve.

A primary example: bread wheat is hexaploid, and each gene usually has three homoeologous copies on the A, B and D genomes. Wang and colleagues (2014) used TALENs to mutate all three *TaMLO* homoeologs in the same plant and obtained broad-spectrum, heritable resistance to powdery mildew, a trait absent from natural populations because of gene redundancy. The same study used CRISPR-Cas9 to produce wheat plants with mutations in the *TaMLO-A1* allele. The example shows what gene editing offers polyploid crops: resistance requires knocking out all three gene copies at once, which is almost impossible to achieve quickly by random mutagenesis followed by crossing to stack the mutations.

The difference from the genetic engineering in section 6: a transgenic plant carries a foreign gene, while a gene-edited plant may carry only a small change in one of its own genes. Gene editing still has limits. You have to know which gene controls the trait, and areas that still need work include delivery of the tools into cells, editing specificity and the efficiency of homology-directed repair (Chen et al., 2019). For traits controlled by hundreds of small-effect genes, the genomic selection described in section 7.2 remains the better tool.

![Breeding milestones cited in this article, 1917–2016](/vault-assets/bv-16-ung-dung-di-truyen-hoc-vao-chon-giong-2-en-c15baec0.webp)
*Figure 2. Breeding milestones cited in this article, 1917–2016.*

## 8. Comparing breeding methods

*Table 2. Breeding methods compared along the variation → fixation axis*

| Method | Source of variation | Fixation, multiplication | Sourced example | Limitations |
|---|---|---|---|---|
| Pure-line breeding | Recombining existing alleles | Selfing, inbreeding over many generations | IR8 rice (IRRI, 2020) | Slow; inbreeding depression |
| Heterosis | Combining two pure lines | Producing F1 seed every season | Super hybrid rice (Cheng et al., 2007) | Lost in the F2 |
| Mutagenesis, polyploidy | Random mutation | Pure lines; clonal propagation | >2,250 varieties (Ahloowalia et al., 2004) | Undirected; most mutations harmful |
| Doubled haploids | Allele combinations in gametes | Chromosome doubling with colchicine | *Datura* anther embryos (Guha & Maheshwari, 1964) | Many species hard to regenerate |
| Protoplast fusion | Genomes of two species | Regenerating hybrid plants | Potato + tomato (Melchers et al., 1978) | Mostly proof of principle |
| Cloning, embryo splitting | No new variation | Copying a genotype | Dolly (Wilmut et al., 1997); sheep embryo splitting (Willadsen, 1979) | No new variation; mtDNA from the egg |
| Genetic engineering | Foreign gene | Transgenic lines | Insulin (Goeddel et al., 1979); Bt cotton (Perlak et al., 1990) | Biosafety regulation |
| Genomic selection | Existing variation | Early selection on DNA | Holstein cattle (García-Ruiz et al., 2016) | Needs a large reference population |
| Gene editing | Targeted change | Pure lines, possibly free of foreign DNA | *TaMLO* in wheat (Wang et al., 2014) | Target gene must be known |

## 9. Frequently asked questions

**Why aren't F1 hybrids kept as seed stock?** Because heterosis peaks in the F1 and declines in the F2, as heterozygosity falls and homozygous recessive combinations reappear.

**Is Dolly identical to the sheep that donated the cell?** Identical in nuclear DNA, different in mtDNA, because Dolly's mtDNA came from the egg (Evans et al., 1999).

**Is a gene-edited plant a GMO?** Technically, gene editing may leave no foreign DNA in the final plant; legally, each country classifies it differently.

**Is heterosis caused by overdominance?** Overdominance is one of three hypotheses. Modern reviews hold that there is no single mechanism (Schnable & Springer, 2013), and genomic data from rice support a role for incomplete dominance at a small number of loci (Huang et al., 2016).

**How does genomic selection differ from marker-assisted selection?** MAS uses a few markers linked to known major genes; genomic selection uses thousands of markers across the whole genome at once to predict breeding value, including for traits controlled by many small-effect genes (Meuwissen et al., 2001).

## 10. Conclusion

From IR8 to mildew-resistant wheat, every breeding method follows the axis of variation → selection → fixation → multiplication. The methods differ first in the source of variation: recombining existing alleles, random mutation, a foreign gene, and finally a targeted change at one chosen locus. They also differ in what the selection step relies on: phenotype in the field, then a single DNA marker, then prediction from the whole genome.

When you come across a new variety, whether on an exam or on a seed packet, you can ask three questions along this axis: where did the variation come from, was selection based on phenotype or on DNA, and is the genotype maintained as a pure line, as F1 seed or by clonal propagation? Answer those three and you have classified the method. The two places people most often go wrong were covered above. Heterosis is tied to inbreeding depression through deleterious recessive alleles; it is not simply a matter of being heterozygous. Dolly was a copy in nuclear DNA, carried her egg's mtDNA, and was made by fusing a whole cell. New technology does not take the place of crossing and selection, either: a gene-edited plant or a genomically selected bull still has to go through crossing, field testing and multiplication like any other variety. This article closes the series on population and human genetics, following [population genetics](/en/blog/di-truyen-hoc-quan-the/) and [human genetics](/en/blog/di-truyen-hoc-nguoi-va-di-truyen-y-hoc/); the next article, on [evolution](/en/blog/bang-chung-va-co-che-tien-hoa/), shows natural selection working by the same logic.

## References

Ahloowalia, B. S., Maluszynski, M., & Nichterlein, K. (2004). Global impact of mutation-derived varieties. *Euphytica, 135*(2), 187–204. https://doi.org/10.1023/B:EUPH.0000014914.85465.4f

Blakeslee, A. F., & Avery, A. G. (1937). Methods of inducing doubling of chromosomes in plants. *Journal of Heredity, 28*(12), 393–411. https://doi.org/10.1093/oxfordjournals.jhered.a104294

Bộ Giáo dục và Đào tạo. (n.d.). *Sinh học 12* [Biology 12] (standard program). Nhà xuất bản Giáo dục Việt Nam.

Brown, T. A. (2016). *Gene cloning and DNA analysis: An introduction* (7th ed.). Wiley-Blackwell.

Charlesworth, D., & Willis, J. H. (2009). The genetics of inbreeding depression. *Nature Reviews Genetics, 10*(11), 783–796. https://doi.org/10.1038/nrg2664

Chen, K., Wang, Y., Zhang, R., Zhang, H., & Gao, C. (2019). CRISPR/Cas genome editing and precision plant breeding in agriculture. *Annual Review of Plant Biology, 70*, 667–697. https://doi.org/10.1146/annurev-arplant-050718-100049

Cheng, S.-H., Cao, L.-Y., Zhuang, J.-Y., Chen, S.-G., Zhan, X.-D., Fan, Y.-Y., Zhu, D.-F., & Min, S.-K. (2007). Super hybrid rice breeding in China: Achievements and prospects. *Journal of Integrative Plant Biology, 49*(6), 805–810. https://doi.org/10.1111/j.1744-7909.2007.00514.x

Davey, M. R., Anthony, P., Power, J. B., & Lowe, K. C. (2005). Plant protoplasts: Status and biotechnological perspectives. *Biotechnology Advances, 23*(2), 131–171. https://doi.org/10.1016/j.biotechadv.2004.09.008

Duvick, D. N. (2001). Biotechnology in the 1930s: The development of hybrid maize. *Nature Reviews Genetics, 2*(1), 69–74. https://doi.org/10.1038/35047587

Evans, M. J., Gurer, C., Loike, J. D., Wilmut, I., Schnieke, A. E., & Schon, E. A. (1999). Mitochondrial DNA genotypes in nuclear transfer-derived cloned sheep. *Nature Genetics, 23*(1), 90–93. https://doi.org/10.1038/12696

Falconer, D. S., & Mackay, T. F. C. (1996). *Introduction to quantitative genetics* (4th ed.). Longman.

Forster, B. P., Heberle-Bors, E., Kasha, K. J., & Touraev, A. (2007). The resurgence of haploids in higher plants. *Trends in Plant Science, 12*(8), 368–375. https://doi.org/10.1016/j.tplants.2007.06.007

Gao, C. (2021). Genome engineering for crop improvement and future agriculture. *Cell, 184*(6), 1621–1635. https://doi.org/10.1016/j.cell.2021.01.005

García-Ruiz, A., Cole, J. B., VanRaden, P. M., Wiggans, G. R., Ruiz-López, F. J., & Van Tassell, C. P. (2016). Changes in genetic selection differentials and generation intervals in US Holstein dairy cattle as a result of genomic selection. *Proceedings of the National Academy of Sciences, 113*(28), E3995–E4004. https://doi.org/10.1073/pnas.1519061113

Goeddel, D. V., Kleid, D. G., Bolivar, F., Heyneker, H. L., Yansura, D. G., Crea, R., Hirose, T., Kraszewski, A., Itakura, K., & Riggs, A. D. (1979). Expression in *Escherichia coli* of chemically synthesized genes for human insulin. *Proceedings of the National Academy of Sciences, 76*(1), 106–110. https://doi.org/10.1073/pnas.76.1.106

Guha, S., & Maheshwari, S. C. (1964). In vitro production of embryos from anthers of *Datura*. *Nature, 204*(4957), 497. https://doi.org/10.1038/204497a0

Hamilton, A. J., Lycett, G. W., & Grierson, D. (1990). Antisense gene that inhibits synthesis of the hormone ethylene in transgenic plants. *Nature, 346*(6281), 284–287. https://doi.org/10.1038/346284a0

Huang, X., Yang, S., Gong, J., Zhao, Q., Feng, Q., Zhan, Q., Zhao, Y., Li, W., Cheng, B., Xia, J., Chen, N., Huang, T., Zhang, L., Fan, D., Chen, J., Zhou, C., Lu, Y., Weng, Q., & Han, B. (2016). Genomic architecture of heterosis for yield traits in rice. *Nature, 537*(7622), 629–633. https://doi.org/10.1038/nature19760

International Rice Research Institute. (2020, November 15). Changing the world with seeds: The breeding history of IR8. *Rice Today*. https://ricetoday.irri.org/changing-the-world-with-seeds-the-breeding-history-of-ir8/

Itakura, K., Hirose, T., Crea, R., Riggs, A. D., Heyneker, H. L., Bolivar, F., & Boyer, H. W. (1977). Expression in *Escherichia coli* of a chemically synthesized gene for the hormone somatostatin. *Science, 198*(4321), 1056–1063. https://doi.org/10.1126/science.412251

Jones, D. F. (1917). Dominance of linked factors as a means of accounting for heterosis. *Genetics, 2*(5), 466–479. https://doi.org/10.1093/genetics/2.5.466

Melchers, G., Sacristán, M. D., & Holder, A. A. (1978). Somatic hybrid plants of potato and tomato regenerated from fused protoplasts. *Carlsberg Research Communications, 43*(4), 203–218. https://doi.org/10.1007/BF02906548

Meuwissen, T. H. E., Hayes, B. J., & Goddard, M. E. (2001). Prediction of total genetic value using genome-wide dense marker maps. *Genetics, 157*(4), 1819–1829. https://doi.org/10.1093/genetics/157.4.1819

Muller, H. J. (1927). Artificial transmutation of the gene. *Science, 66*(1699), 84–87. https://doi.org/10.1126/science.66.1699.84

National Academies of Sciences, Engineering, and Medicine. (2016). *Genetically engineered crops: Experiences and prospects*. The National Academies Press. https://doi.org/10.17226/23395

Nguyễn Đức Thành. (2014). Các kỹ thuật chỉ thị DNA trong nghiên cứu và chọn lọc thực vật [DNA marker techniques in plant research and selection]. *Tạp chí Sinh học, 36*(3), 265–294. https://doi.org/10.15625/0866-7160/v36n3.5974

Oeller, P. W., Lu, M.-W., Taylor, L. P., Pike, D. A., & Theologis, A. (1991). Reversible inhibition of tomato fruit senescence by antisense RNA. *Science, 254*(5030), 437–439. https://doi.org/10.1126/science.1925603

Perlak, F. J., Deaton, R. W., Armstrong, T. A., Fuchs, R. L., Sims, S. R., Greenplate, J. T., & Fischhoff, D. A. (1990). Insect resistant cotton plants. *Bio/Technology, 8*(10), 939–943. https://doi.org/10.1038/nbt1090-939

Schnable, P. S., & Springer, N. M. (2013). Progress toward understanding heterosis in crop plants. *Annual Review of Plant Biology, 64*, 71–88. https://doi.org/10.1146/annurev-arplant-042110-103827

Smith, C. J. S., Watson, C. F., Ray, J., Bird, C. R., Morris, P. C., Schuch, W., & Grierson, D. (1988). Antisense RNA inhibition of polygalacturonase gene expression in transgenic tomatoes. *Nature, 334*(6184), 724–726. https://doi.org/10.1038/334724a0

Wang, Y., Cheng, X., Shan, Q., Zhang, Y., Liu, J., Gao, C., & Qiu, J.-L. (2014). Simultaneous editing of three homoeoalleles in hexaploid bread wheat confers heritable resistance to powdery mildew. *Nature Biotechnology, 32*(9), 947–951. https://doi.org/10.1038/nbt.2969

Willadsen, S. M. (1979). A method for culture of micromanipulated sheep embryos and its use to produce monozygotic twins. *Nature, 277*(5694), 298–300. https://doi.org/10.1038/277298a0

Wilmut, I., Schnieke, A. E., McWhir, J., Kind, A. J., & Campbell, K. H. S. (1997). Viable offspring derived from fetal and adult mammalian cells. *Nature, 385*(6619), 810–813. https://doi.org/10.1038/385810a0
