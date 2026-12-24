---
title: >-
  DNA Replication, Transcription, and Translation: Classic Experiments and
  Formulas
type: article
tags:
  - article
  - biology
  - molecular-biology
  - genetics
  - history-of-science
section: Sinh học
folder: Sinh học / Kiến thức chung / B - Cơ chế di truyền và biến dị
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Sinh học/BV - 04 - Nhân đôi DNA, phiên mã
  và dịch mã (EN).md
url: /en/blog/nhan-doi-dna-phien-ma-va-dich-ma/
topic: biology
updated: '2026-12-03'
date: '2026-12-03'
status: draft
order: 4
lang: en
translationUrl: /blog/nhan-doi-dna-phien-ma-va-dich-ma/
translationTitle: 'Nhân đôi DNA, phiên mã và dịch mã: thí nghiệm kinh điển và công thức'
description: >-
  DNA replication, transcription, translation and the genetic code via the
  1950–2000 experiments, with proofs of the 2^k, m + 2 and gene–mRNA formulas.
isIndex: false
---
DNA replication, transcription, and translation are the three steps in the flow of genetic information, DNA → RNA → protein, that Francis Crick called the central dogma. The genetic code is the rule for reading mRNA three nucleotides at a time. Every familiar textbook "principle," from base complementarity and semiconservative replication to the non-overlapping triplet code, is the conclusion of a specific experiment from the period 1950–2000, such as Meselson and Stahl's ¹⁵N/¹⁴N experiment in 1958. For anyone solving problems, the key point is this: after $k$ rounds of replication, a molecule of $N$ nucleotides needs $(2^k-1)N$ nucleotides from the environment under every replication model, while the statement "there are always 2 molecules carrying an old strand" holds only for the semiconservative model. The article is written for high school students in advanced biology programs, students preparing for exams (including Vietnam's national high school exam, whose problem sets rely heavily on these counting formulas), and first-year undergraduates. Each section has an experiment box, proofs of the formulas with their assumptions, and Python code you can run to check them yourself.

<div class="callout callout-note">
<p class="callout-title">Quick summary</p>

- A–T and G–C base pairing (Watson & Crick, 1953) underlies every A/T/G/C formula, including the relationships between a gene and its mRNA.
- Semiconservative replication was demonstrated with CsCl gradient centrifugation (Meselson & Stahl, 1958). The "nucleotides from the environment" formula cannot tell the models apart; the "molecules still carrying an old strand" formula can.
- DNA polymerase can only extend from an existing 3'-OH end, so it needs an RNA primer made by primase, and one strand has to be synthesized as Okazaki fragments.
- The code is triplet, non-overlapping, degenerate, and nearly universal; human mitochondria read UGA as Trp.
- Translation takes place on free ribosomes, on ribosomes bound to the endoplasmic reticulum, and inside mitochondria and chloroplasts; the ribosome's peptide-bond-forming center is made of RNA.

</div>

## 1. The flow of information: DNA → RNA → protein

Each process does one job. **DNA replication** copies the entire genome before the cell divides. **Transcription** copies the sequence of one gene into RNA. **Translation** reads mRNA to link amino acids into a polypeptide chain. Information is encoded at three levels: on the template strand of DNA as triplets, on mRNA as codons, and on tRNA as anticodons, which pair complementarily with codons.

```mermaid
flowchart TB
    D[DNA] -->|replication| D2[DNA]
    D -->|transcription| R[mRNA]
    R -->|"translation (tRNA, ribosome)"| P[Polypeptide chain]
    P --> PR[Functional protein]
```

Crick (1970) restated the central dogma to correct a common misreading. It is not a sequence of steps, "DNA makes RNA makes protein." It is a statement about which directions of sequence-information transfer are allowed. What it forbids is information flowing from protein back to nucleic acid. Section 9 comes back to this point.

Table 1 lists the experiments mentioned in this article in chronological order. Most of them took place between 1950 and 1970, when molecular biology was still a new field.

**Table 1.** Experimental milestones used in this article.

| Year | Authors | Result | Section |
|---|---|---|---|
| 1950 | Chargaff | A ≈ T, G ≈ C in DNA | 2 |
| 1953 | Watson, Crick | Double helix, complementary base pairs | 2 |
| 1957 | Taylor, Woods, Hughes | Broad bean chromosomes replicate semiconservatively | 3 |
| 1958 | Meselson, Stahl | Semiconservative replication in *E. coli* | 3 |
| 1958 | Lehman, Kornberg, and colleagues | Purification of DNA polymerase | 4 |
| 1958 | Hoagland and colleagues | Soluble RNA (tRNA) carries amino acids | 8 |
| 1961 | Brenner, Jacob, Meselson | Unstable intermediate RNA (mRNA) | 6 |
| 1961 | Crick, Barnett, Brenner, Watts-Tobin | Triplet, non-overlapping code | 7 |
| 1961 | Nirenberg, Matthaei | UUU encodes Phe | 7 |
| 1963 | Cairns | Circular *E. coli* chromosome, θ form | 5 |
| 1963 | Warner, Knopf, Rich | Polysomes | 8 |
| 1964 | Marcker, Sanger | N-formyl-methionyl-tRNA | 8 |
| 1966 | Crick | Wobble hypothesis | 7 |
| 1966 | Morgan, Wells, Khorana | Codon assignment with repeating polymers | 7 |
| 1968 | Okazaki and colleagues | Discontinuous synthesis | 4 |
| 1968 | Huberman, Riggs | Multiple replication units in mammals | 5 |
| 1972–1973 | Watson; Olovnikov | End-replication problem | 5 |
| 1975 | Blobel, Dobberstein | Membrane-bound ribosomes, signal peptide | 8 |
| 1977 | Berget, Moore, Sharp | mRNA spliced from separate segments | 6 |
| 1978 | Rowen, Kornberg | Primase (DnaG) | 4 |
| 1979 | Barrell, Bankier, Drouin | Human mitochondrial code differs from the standard code | 7 |
| 2000 | Nissen and colleagues | The ribosome is a ribozyme | 8 |

## 2. Complementary base pairing: the basis of every A/T/G/C formula

<div class="callout callout-example">
<p class="callout-title">Experiment: the base composition of DNA</p>

**Question:** Is DNA a monotonous repeat of four nucleotides? **Design:** Chargaff (1950) hydrolyzed DNA from many sources and measured each base. **Result:** adenine roughly equaled thymine and guanine roughly equaled cytosine, but the ratio (A+T)/(G+C) varied between species. **Conclusion:** DNA is species-specific, and there is a pairing rule that had not yet been explained.

</div>

Three years later, Watson and Crick (1953) supplied the explanation. DNA consists of two polynucleotide strands coiled around one axis and running in opposite directions, with adenine always paired with thymine and guanine with cytosine. The bases are stacked 3.4 Å apart along the helix axis. The two authors noted in the same paper that this specific pairing suggested a copying mechanism for genetic material. Details of nucleotide structure are covered in the article on [the chemical composition of the cell](/en/blog/thanh-phan-hoa-hoc-cua-te-bao/).

**Proof 1: $A = T$ and $G = C$.** Call the two complementary strands strand 1 and strand 2. Every A on strand 1 faces a T on strand 2, so $A_1 = T_2$; likewise $T_1 = A_2$, $G_1 = C_2$, $C_1 = G_2$. Adding up: $A = A_1 + A_2 = T_2 + T_1 = T$. The same steps give $G = C$. Consequence: $A + G = T + C = N/2$, where $N$ is the total number of nucleotides.

**Proof 2: $\%A = (\%A_1 + \%A_2)/2$.** Each strand has $N/2$ nucleotides. If $\%A_i$ is measured against the nucleotides of strand $i$, then $A_i = \%A_i \cdot N/2$, so

$$\%A = \frac{A_1 + A_2}{N} = \frac{\%A_1 \cdot N/2 + \%A_2 \cdot N/2}{N} = \frac{\%A_1 + \%A_2}{2}.$$

<div class="callout callout-warning">
<p class="callout-title">Common mistake</p>

The formula only works when $\%A_1$ is a percentage **of one strand**. If a problem says "A₁ makes up 10% of all nucleotides in the gene," then $A_1 = 0.1N$, and you must not halve it again.

</div>

<div class="callout callout-example">
<p class="callout-title">Worked example</p>

A gene has $N = 3000$ nucleotides; on strand 1, A makes up 20% and T 30% of the strand's nucleotides. Each strand has 1500 nucleotides, so $A_1 = 300$ and $T_1 = 450$. Because $A_2 = T_1$, we get $A = T = A_1 + T_1 = 750$, or 25% of the gene's nucleotides, exactly $(20\% + 30\%)/2$. From $A + G = N/2$, it follows that $G = C = 1500 - 750 = 750$.

</div>

## 3. Semiconservative replication: three models, one centrifuge tube

The double helix suggested how copying might work but did not say how the two daughter strands are distributed. There are three possibilities (IGNOU, n.d.-a). In the **conservative** model, the parent molecule stays intact and the daughter molecule is entirely new. In the **semiconservative** model, each daughter molecule has one old strand and one new strand. In the **dispersive** model, old and new material are interspersed along both strands.

<div class="callout callout-example">
<p class="callout-title">The Meselson–Stahl experiment (1958)</p>

**Question:** Which model is correct? **Design:** grow *E. coli* for many generations in a medium containing only ¹⁵N so its DNA is "heavy," then transfer the cells to a ¹⁴N medium. Take a sample after each generation and centrifuge the DNA in a cesium chloride (CsCl) gradient, where molecules settle at the position matching their density. **Result:** after one generation there is a single band at an intermediate (hybrid) position; after two generations there are two bands, hybrid and light, in equal amounts. **Conclusion:** the single hybrid band in generation 1 rules out the conservative model; the appearance of a light band in generation 2 rules out the dispersive model (Meselson & Stahl, 1958).

</div>

Figure 1 shows why two generations are enough. These are each model's predictions, generated by simulation, not measured data.

![Predicted DNA bands in a CsCl gradient under the three models, generations 0–3 after the switch from ¹⁵N to ¹⁴N](/vault-assets/bv-04-nhan-oi-dna-phien-ma-va-dich-ma-1-en-ea9cc5b8.webp)
*Figure 1. Predicted DNA bands in a CsCl gradient under the three models, generations 0–3 after the switch from ¹⁵N to ¹⁴N. Band thickness is proportional to the fraction of molecules; the number beside each band is the molecules in that band over the total. Simulated data; the molecule counts in each band match the output of the code in section 9.*

In eukaryotes, Taylor, Woods, and Hughes (1957) let broad bean (*Vicia faba*) root cells replicate in a medium containing tritium (³H)-labeled thymidine, moved them to an unlabeled medium, and then used autoradiography to see which chromatids carried the label. The pattern of labeling across successive divisions was consistent with semiconservative replication at the chromosome level.

**Proving the formulas.** Let $N$ be the number of nucleotides in the parent molecule and $k$ the number of replication rounds.

1. Each round doubles the number of molecules: after $k$ rounds there are $2^k$ molecules, or $2^{k+1}$ strands.
2. The $2^k$ molecules contain $2^k N$ nucleotides in total. The parent molecule contributes $N$ old nucleotides, so the number taken from the environment is $(2^k - 1)N$. By type: $A_{env} = T_{env} = (2^k-1)A$, $G_{env} = C_{env} = (2^k-1)G$.
3. Under the semiconservative model, the two old strands are never cut and always end up in two different molecules, so there are exactly **2 molecules carrying an old strand**, $2^k - 2$ entirely new molecules, and $2^{k+1} - 2$ new strands.

Step 2 relies only on conservation of mass, so it holds for **all three models**. Step 3 depends on the model. The conservative model gives 1 intact old molecule and $2^k - 1$ new ones; the dispersive model gives every molecule some old material. Table 2 does the counting.

**Table 2.** Number of molecules by density after $k$ rounds of replication (simulated; parent molecule ¹⁵N/¹⁵N, medium ¹⁴N).

| $k$ | Conservative (heavy / light) | Semiconservative (hybrid / light) | Dispersive (all mixed) |
|---|---|---|---|
| 1 | 1 / 1 | 2 / 0 | 2 |
| 2 | 1 / 3 | 2 / 2 | 4 |
| 3 | 1 / 7 | 2 / 6 | 8 |

So a problem like "bacteria are moved from ¹⁵N to ¹⁴N; after $k$ generations, how many molecules contain ¹⁵N?" is exactly the question Meselson and Stahl answered experimentally.

Take the 3000-nucleotide gene from section 2 and let it replicate 3 times. There are $2^3 = 8$ daughter molecules. The environment supplies $(2^3 - 1) \times 3000 = 21\,000$ nucleotides, of which $A_{env} = T_{env} = 7 \times 750 = 5250$. Under the semiconservative model, 2 molecules still carry an old strand, 6 molecules are entirely new, and there are $2^4 - 2 = 14$ new strands. A question that is easy to get wrong is "how many molecules contain ¹⁴N?" The answer is all 8, because the two hybrid molecules also have a ¹⁴N strand. Only "how many molecules contain only ¹⁴N?" gives 6.

## 4. The replication machinery: polymerase, primers, and Okazaki fragments

In 1958, Arthur Kornberg's group partially purified an enzyme from *E. coli* that could synthesize DNA in a test tube. The reaction required all four deoxyribonucleoside triphosphates as building blocks and pre-existing DNA as a template (Lehman et al., 1958). The enzyme later became known as DNA polymerase I.

**The 5' → 3' direction and the need for a primer.** DNA polymerase can only add new nucleotides to the 3'-OH end of an existing chain, so a new strand always grows in the 5' → 3' direction and the enzyme cannot start a chain on its own (IGNOU, n.d.-a). The first 3'-OH end is supplied by a short stretch of RNA called a primer.

**The enzyme that makes primers is primase.** In *E. coli*, Rowen and Kornberg (1978) showed that the DnaG protein (the product of the *dnaG* gene) is the enzyme that starts DNA chains and named it primase. In eukaryotes, primase activity sits in the DNA polymerase α–primase complex (IGNOU, n.d.-a). Primase is indeed a DNA-dependent RNA polymerase, but it differs from the transcription enzyme: it makes very short RNA pieces used only as primers, it does not recognize promoters, and its products are removed later.

<div class="callout callout-example">
<p class="callout-title">The Okazaki experiment (1968)</p>

**Question:** The two template strands run in opposite directions, and polymerase moves only one way, so how is the second strand made? **Design:** expose *E. coli* cells to radioactive thymidine for a few seconds (pulse labeling), then analyze the size of the newly made DNA. **Result:** new DNA first appears as short pieces, which are joined into long chains only after some time. **Conclusion:** at least one strand is synthesized discontinuously (Okazaki et al., 1968).

</div>

These short pieces are called Okazaki fragments. The strand synthesized in the same direction as the replication fork moves is the leading strand; the other is the lagging strand. Each Okazaki fragment begins with an RNA primer (Ogawa & Okazaki, 1980). In *E. coli*, Okazaki fragments are about 1200 nucleotides long; in eukaryotes they are much shorter, and their length is tied to the spacing between nucleosomes (Balakrishnan & Bambara, 2013). The RNA primers are then removed, the gaps are filled with DNA, and DNA ligase joins the fragments.

<div class="callout callout-warning">
<p class="callout-title">Leading and lagging are properties of each fork</p>

A new strand is not "leading" or "lagging" along its whole length. In a replication bubble, the same new strand is made continuously at one fork and discontinuously at the other, because the two forks move in opposite directions while polymerase always extends 5' → 3' (see Figure 2 in section 5).

</div>

Besides polymerase, primase, and ligase, the replication fork also needs helicase to separate the two strands, single-strand binding proteins (SSB) to keep single strands from re-annealing, topoisomerase (gyrase in bacteria) to relieve the supercoiling that builds up ahead of the fork, and a sliding clamp to keep polymerase on the template (IGNOU, n.d.-a).

**Where it happens.** In prokaryotes, replication takes place on the chromosome and plasmids in the cytoplasm. In eukaryotes, most of it occurs in the nucleus, but mitochondria and chloroplasts have their own genomes and replicate them separately (see [organelles and the nucleus](/en/blog/te-bao-chat-bao-quan-va-nhan-te-bao/)).

## 5. Replication units and the primer formula

<div class="callout callout-example">
<p class="callout-title">The Cairns experiment (1963)</p>

Cairns grew *E. coli* with ³H-labeled thymidine, extracted the chromosome gently so it would not break, and then made autoradiographs. The images showed that the chromosome is a closed circle and that a replicating molecule looks like the Greek letter θ (Cairns, 1963).

</div>

The θ shape is consistent with replication proceeding through two forks from a single origin (IGNOU, n.d.-a). The entire circular bacterial chromosome is one replication unit (replicon). In mammals, Huberman and Riggs (1968) stretched out labeled DNA fibers and made autoradiographs, finding many replicating segments lined up one after another on the same fiber: each eukaryotic chromosome contains many replicons.

**Proving "number of primers = number of Okazaki fragments + 2."** Problem sets often use $k$ for the number of Okazaki fragments, which clashes with $k$ as the number of replication rounds in section 3; this article uses $m$ for the number of Okazaki fragments. The formula rests on three assumptions:

1. Each Okazaki fragment needs exactly one primer.
2. Each replicon has two forks moving in opposite directions.
3. At each fork, the leading strand needs only one primer, near the origin.

It follows that one replicon with $m$ Okazaki fragments (counting both forks) needs $m + 2$ primers. With $r$ replicons and $m$ Okazaki fragments in total, the number of primers is $m + 2r$. If the molecule replicates $k$ times and every round is identical, the total number of "single-molecule replications" is $1 + 2 + \dots + 2^{k-1} = 2^k - 1$, so the total number of primers is $(m + 2r)(2^k - 1)$.

![A replication bubble with 3 Okazaki fragments at each fork (m = 6)](/vault-assets/bv-04-nhan-oi-dna-phien-ma-va-dich-ma-2-en-1b550948.webp)
*Figure 2. A replication bubble with 3 Okazaki fragments at each fork (m = 6). The two leading strands have one primer each (numbers 1 and 2), and the six Okazaki fragments have one primer each: 8 = 6 + 2 in total. Original schematic, not to scale.*

When the assumptions change, the formula changes with them. If a replicon has only one fork (unidirectional replication, seen in some bacteria according to IGNOU, n.d.-a), the number of primers is $m + 1$. The formula is also a counting model: at a real origin, the way the leading strand gets primed is more complicated than the three assumptions above.

**The end-replication problem.** In linear eukaryotic DNA, when the RNA primer at the very end of the lagging strand is removed, there is no 3'-OH end ahead of it for polymerase to fill the gap. Watson (1972) and Olovnikov (1973) independently pointed out that this means linear DNA can get slightly shorter at its ends with each round of replication. This is why eukaryotic chromosomes have telomeres; the details are left for the article on DNA repair and mutation.

## 6. Transcription: finding the intermediate RNA

By the late 1950s, researchers knew that proteins are made on ribosomes, but not how information got from the gene to the ribosome.

<div class="callout callout-example">
<p class="callout-title">The Brenner–Jacob–Meselson experiment (1961)</p>

**Question:** Does each gene have its own information-carrying ribosome, or is the ribosome general machinery that reads a temporary copy? **Design:** grow *E. coli* in a heavy-isotope medium so its ribosomes are heavy, then infect it with phage T4 and switch it to a light medium. **Result:** after infection, the cell makes only phage proteins but builds no new ribosomes; newly made phage RNA attaches to the pre-existing heavy ribosomes. **Conclusion:** information is carried to the ribosome by an unstable RNA; ribosomes do not carry gene-specific information (Brenner et al., 1961).

</div>

That intermediate RNA is mRNA. A **gene** is a stretch of DNA that carries the information for a defined product (a polypeptide chain or an RNA). In the description used by the Vietnamese grade-12 biology textbook, a structural gene has three regions: a regulatory region at the 3' end of the template strand, where RNA polymerase recognizes and binds the gene; a coding region; and a termination region (Bộ Giáo dục và Đào tạo, n.d.). During transcription, RNA polymerase unwinds the gene while synthesizing RNA, sliding along the template strand in the 3' → 5' direction, so mRNA is made 5' → 3'.

**Proving the gene–mRNA relationships.** Suppose strand 2 is the template strand. The mRNA is complementary to strand 2, so its sequence matches strand 1 with U in place of T:

$$A_m = T_2 = A_1, \quad U_m = A_2 = T_1, \quad G_m = C_2 = G_1, \quad C_m = G_2 = C_1.$$

It follows that $A_m + U_m = A_1 + T_1 = A_{gene}$ and $G_m + C_m = G_{gene}$. The mRNA has half as many ribonucleotides as the gene has nucleotides, $N_{RNA} = N/2$, and its length is $L = (N/2) \times 3.4$ Å.

**Limits.** The two formulas $N_{gene} = 2N_{RNA}$ and $L_{gene} = L_{RNA}$ hold only when "gene" means the transcribed stretch and the RNA is the primary transcript. The regulatory region is not transcribed into mRNA. In eukaryotes, many genes are split: Berget, Moore, and Sharp (1977) found that adenovirus mRNA is assembled from segments lying far apart on the DNA, meaning some stretches (introns) are cut out when the mature mRNA is made. In that case the mature mRNA is shorter than the gene. Problems usually assume, without saying so, that the gene is not split; when you read a problem, look for that assumption.

<div class="callout callout-example">
<p class="callout-title">From template strand to amino acid chain</p>

The template strand 3'-TAC GGA TTC-5' gives the mRNA 5'-AUG CCU AAG-3' (T → A, A → U, G → C, C → G). These three codons encode Met – Pro – Lys in the standard code. The three triplets on the template strand are TAC, GGA, TTC; the three anticodons on the matching tRNAs are UAC, GGA, UUC (written 3' → 5'). One sequence, three names, depending on whether you are looking at DNA, mRNA, or tRNA.

</div>

## 7. The genetic code: cracked by genetics and biochemistry

There are 4 kinds of nucleotides and 20 amino acids. A doublet code has only $4^2 = 16$ combinations, not enough; a triplet code has $4^3 = 64$, more than enough. But arithmetic is not evidence.

<div class="callout callout-example">
<p class="callout-title">The Crick–Brenner experiment (1961)</p>

**Design:** induce single-nucleotide insertion or deletion mutations in the rII gene of phage T4, then combine the mutations. **Result:** a single insertion (+) or deletion (−) knocks out the gene; combining a + with a nearby − restores function; combining three mutations of the same sign also restores function. **Conclusion:** the code is read from a fixed starting point, in non-overlapping groups of nucleotides, and the group size is most likely 3 (Crick et al., 1961).

</div>

The same year, Nirenberg and Matthaei (1961) added poly(U), a synthetic RNA made only of uracil, to a cell-free protein synthesis system from *E. coli* and obtained polyphenylalanine: UUU encodes phenylalanine. The remaining codons were assigned step by step; Khorana's group used synthetic RNAs with repeating sequences (for example, repeating triplets) to assign many more (Morgan et al., 1966).

The result is the 64-codon table: 61 codons encode amino acids and 3 are stop codons (UAA, UAG, UGA). The genetic code has four properties:

- **Read continuously in non-overlapping triplets** from a defined starting point (Crick et al., 1961).
- **Degenerate**: several codons encode the same amino acid, except AUG (Met) and UGG (Trp) in the standard code.
- **Specific**: each codon encodes only one amino acid.
- **Universal**: almost all organisms share one code, with a few exceptions (Bộ Giáo dục và Đào tạo, n.d.).

**Wobble.** Crick (1966) proposed that the third base of a codon pairs "loosely" with the first base of the anticodon. For example, inosine in an anticodon can pair with U, C, or A. This lets one tRNA read several codons, so the cell does not need all 61 kinds of tRNA.

**Exceptions to universality.** Barrell, Bankier, and Drouin (1979) compared the sequence of the cytochrome oxidase II gene in human mitochondrial DNA with the corresponding protein and found that UGA encodes tryptophan, while AUA may encode methionine. NCBI's vertebrate mitochondrial code table also lists AGA and AGG as stop codons, with a note that in humans these two codons actually cause a −1 frameshift (National Center for Biotechnology Information [NCBI], n.d.).

**Table 3.** Some differences between the standard code and the human mitochondrial code.

| Codon | Standard code | Human mitochondria | Source |
|---|---|---|---|
| UGA | stop | Trp | Barrell et al. (1979); NCBI (n.d.) |
| AUA | Ile | Met | Barrell et al. (1979, "may"); NCBI (n.d.) |
| AGA | Arg | stop (in the NCBI table) | NCBI (n.d.) |
| AGG | Arg | stop (in the NCBI table) | NCBI (n.d.) |

So in human mitochondria, Met has two codons (AUG, AUA) and Trp has two codons (UGG, UGA): the observation that "AUG and UGG are the only single codons" is true only of the standard code. When accessed on November 12, 2026, NCBI's Genetic Codes page listed 27 code tables, including the standard code, the mitochondrial codes, the bacterial and plastid code, and the nuclear codes of some groups such as ciliates (NCBI, n.d.).

Specificity also needs a footnote. The codon UGA, normally a stop codon, is read as selenocysteine in certain genes thanks to a special structure on the mRNA. Selenocysteine is regarded as the 21st amino acid and has its own tRNA (Böck et al., 1991). The same codon carries two meanings, depending on the context of the mRNA. Knight, Freeland, and Landweber (2001) reviewed these variants and argued that the genetic code can still evolve.

## 8. Translation: adaptors, ribosomes, and polysomes

As the textbook presents it, translation has two steps: amino acid activation, then polypeptide synthesis in three stages, initiation, elongation, and termination (Bộ Giáo dục và Đào tạo, n.d.). Behind each step is a separate experiment.

**tRNA is the "adaptor."** Hoagland and colleagues (1958) found that amino acids are first attached to a soluble RNA, in a reaction that requires ATP, and only then transferred into protein. That is amino acid activation: amino acid + tRNA + ATP → aminoacyl-tRNA + AMP + pyrophosphate, catalyzed by aminoacyl-tRNA synthetase (Alberts et al., 2015).

**Starting with Met or fMet.** Marcker and Sanger (1964) found N-formyl-methionyl-tRNA in *E. coli*. In prokaryotes, polypeptide chains start with formylmethionine (fMet); in eukaryotes, with methionine; mitochondria and chloroplasts use an initiation mechanism close to that of prokaryotes (Kozak, 1983). AUG is the main start codon, and some organisms also use GUG or UUG (IGNOU, n.d.-b).

**The ribosome is a ribozyme.** Nissen and colleagues (2000) solved the structure of the large ribosomal subunit and found no protein side chain within about 18 Å of the site where peptide bonds form: the reaction is catalyzed by rRNA. The energy for elongation comes mainly from GTP hydrolyzed by translation factors (Rodnina, 2018), not from ATP.

**Polysomes.** Warner, Knopf, and Rich (1963) studied reticulocytes making hemoglobin and saw many ribosomes attached to a single mRNA. Each ribosome makes one polypeptide chain, and the chains are identical, so polysomes raise the output of translation.

**Where translation happens.** Cytosolic proteins are translated on free ribosomes. Secreted and membrane proteins start on free ribosomes; then, guided by a signal peptide at the start of the chain, the ribosome is brought to the endoplasmic reticulum and binds to it. Blobel and Dobberstein (1975) showed this with immunoglobulin light chains. Mitochondria and chloroplasts have their own ribosomes and translation systems (Kozak, 1983).

```mermaid
flowchart TB
    M[mRNA in the cytoplasm] --> F[Free ribosome]
    F -->|no signal peptide| C[Cytosolic protein]
    F -->|signal peptide| ER[Ribosome bound to rough ER]
    ER --> S[Secreted and membrane proteins]
    O[Mitochondria, chloroplasts] --> OP[Proteins encoded by the organelle genome]
```

**Is the initiator Met always removed?** No. In *E. coli*, methionine aminopeptidase removes Met from the start of many cytosolic proteins, but removal drops off as the side chain of the second amino acid gets longer (Hirel et al., 1989). So the formula "amino acids in the mature protein = $N/6 - 2$" is a convention of problem sets (subtracting the stop codon and the initiator Met), not a law.

Example: an unsplit gene of 1800 nucleotides gives an mRNA of 900 ribonucleotides, or 300 codons. Minus the stop codon, the newly made polypeptide has 299 amino acids, including the initiator Met. If Met is removed, the mature protein has 298 amino acids, exactly $1800/6 - 2$; if Met is kept, the protein has 299 amino acids.

## 9. The central dogma and the limits of the textbook model

Crick (1970) sorted the directions of information transfer into general transfers (DNA → DNA, DNA → RNA, RNA → protein), special transfers that occur only in some cases (including RNA → RNA and RNA → DNA, found in some viruses), and transfers that never occur (from protein to nucleic acid or to protein). That is why reverse transcription does not contradict the central dogma.

**Table 4.** The assumptions behind each formula.

| Formula | Assumption | Fails when |
|---|---|---|
| $A = T$, $G = C$ | double-stranded DNA | single-stranded DNA |
| $(2^k-1)N$ nucleotides from the environment | conservation of mass | replication is incomplete (e.g., loss at the ends of linear DNA, section 5) |
| 2 molecules carry an old strand | semiconservative | other models give other counts |
| $m + 2$ primers | 1 primer per Okazaki fragment, 2 forks | unidirectional replication: $m + 1$ |
| $N_{gene} = 2N_{RNA}$ | unsplit gene, counting the primary transcript | mature eukaryotic mRNA is shorter |
| Protein = $N/6 - 2$ amino acids | Met always removed | many proteins keep Met |

This knowledge is used directly in the lab. PCR amplifies DNA with synthetic primers and a heat-stable DNA polymerase (Saiki et al., 1988); see the article on [PCR](/en/blog/cac-van-de-co-ban-polymerase-chain-reaction/). RNA-seq measures the transcription layer ([transcriptomics](/en/blog/transcriptomics-rna-seq-va-single-cell/)), and proteomics measures the translation layer ([proteomics](/en/blog/proteomics-va-cau-truc-protein/)).

The code below simulates the three replication models and checks the formulas from sections 3 and 5 for $k = 1$ to 6.

```python
from fractions import Fraction as F

def replicate(molecules, model):
    """Each molecule = (strand 1, strand 2); value = fraction of old (15N) material in the strand."""
    children = []
    for s1, s2 in molecules:
        if model == "semiconservative":
            children += [(s1, F(0)), (s2, F(0))]
        elif model == "conservative":
            children += [(s1, s2), (F(0), F(0))]
        else:  # dispersive: old material is split evenly among the 4 daughter strands
            x = (s1 + s2) / 4
            children += [(x, x), (x, x)]
    return children

N = 3000  # nucleotides in the parent molecule
for model in ["conservative", "semiconservative", "dispersive"]:
    mols = [(F(1), F(1))]
    for k in range(1, 7):
        mols = replicate(mols, model)
        old = sum(a + b for a, b in mols) * N / 2          # old nucleotides still present
        assert len(mols) * N - old == (2**k - 1) * N       # holds for every model
        with_old = sum(1 for a, b in mols if a + b > 0)
        print(model, k, "molecules with old material:", with_old)

# Counting primers: each fork has 1 leading strand (1 primer) + its Okazaki fragments (1 primer each)
def n_primers(okazaki_per_fork):        # list of Okazaki fragment counts, one per fork
    return sum(1 + m for m in okazaki_per_fork)

assert n_primers([3, 3]) == 6 + 2                     # 1 replicon, m = 6
assert n_primers([3, 3, 4, 2, 5, 5]) == 22 + 2 * 3    # 3 replicons, m = 22
```

## 10. Conclusion

Three ideas are worth keeping. Each principle stands because an experiment ruled out the competing hypotheses. Each formula is a counting model, so before you use one, ask what it assumes (Table 4). "Universal" means nearly universal, and the exceptions are data about how the code evolved. The next article in the series, on [gene regulation](/en/blog/dieu-hoa-hoat-dong-gen/), takes up the next question: how does a cell decide which genes to transcribe, and when?

## Frequently asked questions

**Which enzyme makes the primers in DNA replication?** Primase, a DNA-dependent RNA polymerase specialized for priming: the DnaG protein in *E. coli* (Rowen & Kornberg, 1978) and the DNA polymerase α–primase complex in eukaryotes (IGNOU, n.d.-a). It is not the RNA polymerase that transcribes genes.

**Why are Okazaki fragments necessary?** The two template strands run in opposite directions, and DNA polymerase extends only 5' → 3'. At each fork, one strand is made continuously as the fork opens, and the other has to be made in short pieces in the opposite direction and then joined (Okazaki et al., 1968).

**Does the $(2^k - 1)N$ formula prove semiconservative replication?** No. It holds for all three models because it rests only on conservation of mass. What distinguishes the models is how the old material is distributed among daughter molecules, and that is what the CsCl gradient reveals (Meselson & Stahl, 1958).

**Is the genetic code really universal?** Nearly. Human mitochondria read UGA as Trp (Barrell et al., 1979), and when accessed on November 12, 2026, NCBI listed 27 different code tables (NCBI, n.d.).

**Does translation happen only on the rough endoplasmic reticulum?** No. Most cytosolic proteins are translated on free ribosomes; only ribosomes making proteins with a signal peptide bind to the endoplasmic reticulum (Blobel & Dobberstein, 1975). Mitochondria and chloroplasts have their own translation systems (Kozak, 1983).

## References

Alberts, B., Johnson, A., Lewis, J., Morgan, D., Raff, M., Roberts, K., & Walter, P. (2015). *Molecular biology of the cell* (6th ed.). Garland Science.

Balakrishnan, L., & Bambara, R. A. (2013). Okazaki fragment metabolism. *Cold Spring Harbor Perspectives in Biology, 5*(2), a010173. https://doi.org/10.1101/cshperspect.a010173

Barrell, B. G., Bankier, A. T., & Drouin, J. (1979). A different genetic code in human mitochondria. *Nature, 282*(5735), 189–194. https://doi.org/10.1038/282189a0

Berget, S. M., Moore, C., & Sharp, P. A. (1977). Spliced segments at the 5′ terminus of adenovirus 2 late mRNA. *Proceedings of the National Academy of Sciences, 74*(8), 3171–3175. https://doi.org/10.1073/pnas.74.8.3171

Blobel, G., & Dobberstein, B. (1975). Transfer of proteins across membranes. I. Presence of proteolytically processed and unprocessed nascent immunoglobulin light chains on membrane-bound ribosomes of murine myeloma. *Journal of Cell Biology, 67*(3), 835–851. https://doi.org/10.1083/jcb.67.3.835

Böck, A., Forchhammer, K., Heider, J., Leinfelder, W., Sawers, G., Veprek, B., & Zinoni, F. (1991). Selenocysteine: The 21st amino acid. *Molecular Microbiology, 5*(3), 515–520. https://doi.org/10.1111/j.1365-2958.1991.tb00722.x

Bộ Giáo dục và Đào tạo [Ministry of Education and Training]. (n.d.). *Sinh học 12* [Biology 12]. Nhà xuất bản Giáo dục Việt Nam.

Brenner, S., Jacob, F., & Meselson, M. (1961). An unstable intermediate carrying information from genes to ribosomes for protein synthesis. *Nature, 190*(4776), 576–581. https://doi.org/10.1038/190576a0

Cairns, J. (1963). The bacterial chromosome and its manner of replication as seen by autoradiography. *Journal of Molecular Biology, 6*(3), 208–213. https://doi.org/10.1016/S0022-2836(63)80070-4

Chargaff, E. (1950). Chemical specificity of nucleic acids and mechanism of their enzymatic degradation. *Experientia, 6*(6), 201–209. https://doi.org/10.1007/BF02173653

Crick, F. H. C. (1966). Codon–anticodon pairing: The wobble hypothesis. *Journal of Molecular Biology, 19*(2), 548–555. https://doi.org/10.1016/S0022-2836(66)80022-0

Crick, F. (1970). Central dogma of molecular biology. *Nature, 227*(5258), 561–563. https://doi.org/10.1038/227561a0

Crick, F. H. C., Barnett, L., Brenner, S., & Watts-Tobin, R. J. (1961). General nature of the genetic code for proteins. *Nature, 192*(4809), 1227–1232. https://doi.org/10.1038/1921227a0

Hirel, P. H., Schmitter, J. M., Dessen, P., Fayat, G., & Blanquet, S. (1989). Extent of N-terminal methionine excision from *Escherichia coli* proteins is governed by the side-chain length of the penultimate amino acid. *Proceedings of the National Academy of Sciences, 86*(21), 8247–8251. https://doi.org/10.1073/pnas.86.21.8247

Hoagland, M. B., Stephenson, M. L., Scott, J. F., Hecht, L. I., & Zamecnik, P. C. (1958). A soluble ribonucleic acid intermediate in protein synthesis. *Journal of Biological Chemistry, 231*(1), 241–257. https://doi.org/10.1016/S0021-9258(19)77302-5

Huberman, J. A., & Riggs, A. D. (1968). On the mechanism of DNA replication in mammalian chromosomes. *Journal of Molecular Biology, 32*(2), 327–341. https://doi.org/10.1016/0022-2836(68)90013-2

Indira Gandhi National Open University. (n.d.-a). *BBCCT-117 Gene organisation, replication and repair, Block 2: DNA replication* (Units 5–7). IGNOU.

Indira Gandhi National Open University. (n.d.-b). *BBCCT-123 Gene expression and regulation, Block 3: Genetic code and translation* (Units 8–10). IGNOU.

Knight, R. D., Freeland, S. J., & Landweber, L. F. (2001). Rewiring the keyboard: Evolvability of the genetic code. *Nature Reviews Genetics, 2*(1), 49–58. https://doi.org/10.1038/35047500

Kozak, M. (1983). Comparison of initiation of protein synthesis in procaryotes, eucaryotes, and organelles. *Microbiological Reviews, 47*(1), 1–45. https://doi.org/10.1128/mr.47.1.1-45.1983

Lehman, I. R., Bessman, M. J., Simms, E. S., & Kornberg, A. (1958). Enzymatic synthesis of deoxyribonucleic acid. I. Preparation of substrates and partial purification of an enzyme from *Escherichia coli*. *Journal of Biological Chemistry, 233*(1), 163–170. https://doi.org/10.1016/S0021-9258(19)68048-8

Marcker, K., & Sanger, F. (1964). N-formyl-methionyl-S-RNA. *Journal of Molecular Biology, 8*(6), 835–840. https://doi.org/10.1016/S0022-2836(64)80164-9

Meselson, M., & Stahl, F. W. (1958). The replication of DNA in *Escherichia coli*. *Proceedings of the National Academy of Sciences, 44*(7), 671–682. https://doi.org/10.1073/pnas.44.7.671

Morgan, A. R., Wells, R. D., & Khorana, H. G. (1966). Studies on polynucleotides, LIX. Further codon assignments from amino acid incorporations directed by ribopolynucleotides containing repeating trinucleotide sequences. *Proceedings of the National Academy of Sciences, 56*(6), 1899–1906. https://doi.org/10.1073/pnas.56.6.1899

National Center for Biotechnology Information. (n.d.). *The genetic codes*. Retrieved November 12, 2026, from https://www.ncbi.nlm.nih.gov/Taxonomy/Utils/wprintgc.cgi

Nirenberg, M. W., & Matthaei, J. H. (1961). The dependence of cell-free protein synthesis in *E. coli* upon naturally occurring or synthetic polyribonucleotides. *Proceedings of the National Academy of Sciences, 47*(10), 1588–1602. https://doi.org/10.1073/pnas.47.10.1588

Nissen, P., Hansen, J., Ban, N., Moore, P. B., & Steitz, T. A. (2000). The structural basis of ribosome activity in peptide bond synthesis. *Science, 289*(5481), 920–930. https://doi.org/10.1126/science.289.5481.920

Ogawa, T., & Okazaki, T. (1980). Discontinuous DNA replication. *Annual Review of Biochemistry, 49*, 421–457. https://doi.org/10.1146/annurev.bi.49.070180.002225

Okazaki, R., Okazaki, T., Sakabe, K., Sugimoto, K., & Sugino, A. (1968). Mechanism of DNA chain growth. I. Possible discontinuity and unusual secondary structure of newly synthesized chains. *Proceedings of the National Academy of Sciences, 59*(2), 598–605. https://doi.org/10.1073/pnas.59.2.598

Olovnikov, A. M. (1973). A theory of marginotomy. *Journal of Theoretical Biology, 41*(1), 181–190. https://doi.org/10.1016/0022-5193(73)90198-7

Rodnina, M. V. (2018). Translation in prokaryotes. *Cold Spring Harbor Perspectives in Biology, 10*(9), a032664. https://doi.org/10.1101/cshperspect.a032664

Rowen, L., & Kornberg, A. (1978). Primase, the dnaG protein of *Escherichia coli*: An enzyme which starts DNA chains. *Journal of Biological Chemistry, 253*(3), 758–764. https://doi.org/10.1016/S0021-9258(17)38167-X

Saiki, R. K., Gelfand, D. H., Stoffel, S., Scharf, S. J., Higuchi, R., Horn, G. T., Mullis, K. B., & Erlich, H. A. (1988). Primer-directed enzymatic amplification of DNA with a thermostable DNA polymerase. *Science, 239*(4839), 487–491. https://doi.org/10.1126/science.2448875

Taylor, J. H., Woods, P. S., & Hughes, W. L. (1957). The organization and duplication of chromosomes as revealed by autoradiographic studies using tritium-labeled thymidine. *Proceedings of the National Academy of Sciences, 43*(1), 122–128. https://doi.org/10.1073/pnas.43.1.122

Warner, J. R., Knopf, P. M., & Rich, A. (1963). A multiple ribosomal structure in protein synthesis. *Proceedings of the National Academy of Sciences, 49*(1), 122–129. https://doi.org/10.1073/pnas.49.1.122

Watson, J. D. (1972). Origin of concatemeric T7 DNA. *Nature New Biology, 239*(94), 197–201. https://doi.org/10.1038/newbio239197a0

Watson, J. D., & Crick, F. H. C. (1953). Molecular structure of nucleic acids: A structure for deoxyribose nucleic acid. *Nature, 171*(4356), 737–738. https://doi.org/10.1038/171737a0
