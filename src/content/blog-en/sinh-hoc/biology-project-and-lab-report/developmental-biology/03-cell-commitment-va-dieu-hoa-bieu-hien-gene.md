---
title: 'Cell Commitment and Gene Regulation: One Genome, Many Cell Fates'
type: article
tags:
  - article
  - biology
  - developmental-biology
  - gene-regulation
  - epigenetics
section: Sinh học
folder: Sinh học / Biology Project and Lab Report / Developmental Biology
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Sinh học/BV - 03 - Cell commitment và điều
  hoà biểu hiện gene (EN).md
url: /en/blog/cell-commitment-and-differential-gene-expression/
topic: biology
updated: '2026-12-25'
date: '2026-12-25'
status: draft
order: 3
lang: en
translationUrl: /blog/cell-commitment-and-differential-gene-expression/
translationTitle: >-
  Cell commitment và điều hoà biểu hiện gene: cùng một genome, nhiều số phận tế
  bào
description: >-
  What cell commitment is: specification, determination, genomic equivalence,
  Polycomb, H3K27me3, DNA methylation and splicing, with data and sources.
isIndex: false
---
Cell commitment is the process by which an embryonic cell gradually settles on a fate in two steps: specification, while the state can still be reversed, and determination, when the cell keeps its fate even after being transplanted to another region of the embryo. Differentiation is only the last step, the one you can see in the cell's shape and contents. Throughout, every cell carries the same genome, as nuclear transfer, Dolly the sheep and iPS cells have shown. What differs is which genes get read, and chromatin remembers that choice through cell division using histone marks such as H3K27me3 and DNA methylation, which accounts for only 0.76–1.00% of the bases in human tissue DNA (Ehrlich et al., 1982). This article is written for undergraduates in biology, biotechnology, medicine and pharmacy, and for advanced high school biology students.

<div class="callout callout-note">
<p class="callout-title">Quick summary</p>

- Specification is tested by culturing cells in a neutral medium; determination is tested by transplanting them to another region of the embryo.
- Three modes of specification: autonomous (determinants in the egg cytoplasm), conditional (signals from neighboring cells) and syncytial (gradients in a cytoplasm shared by many nuclei).
- The nucleus of a differentiated cell still holds the full genetic information: commitment is a regulatory state, not lost DNA.
- The state is remembered by Polycomb (PRC2 places H3K27me3 and keeps genes off), Trithorax (keeps genes on) and DNMT1 (copies CpG methylation after every round of replication).

</div>

## 1. What cell commitment is: specification, determination and differentiation

Differentiation is the most visible step: a muscle cell with contractile fibers, a red blood cell packed with hemoglobin. Before that comes an invisible phase of commitment, made of two steps that are told apart by two tests.

**Specification.** Remove a cell or piece of tissue from the embryo and put it in a neutral environment such as a culture dish. If it still differentiates into its expected fate, it has been specified. This state is still soft: placed in another part of the embryo, the cell may switch fate in response to the new signals.

**Determination.** Transplant the cell to a different region of the embryo (a heterotopic graft). If it still differentiates according to its original fate despite the surrounding signals, it is determined. This test is stricter, because the new environment actively pushes the cell in another direction, while a culture dish simply leaves it alone.

```mermaid
flowchart TB
    A[Embryonic cell or tissue piece] --> B[Test 1: culture in a neutral medium]
    A --> C[Test 2: transplant to another embryo region]
    B --> D[Differentiates into expected fate: specified]
    C --> E[Keeps original fate: determined]
    C --> F[Switches to match new region: only specified]
```

<div class="callout callout-warning">
<p class="callout-title">"Irreversible" comes with conditions</p>

Determination is often called irreversible, but only in normal development. Determined cells of the imaginal discs of the fruit fly *Drosophila* can still **transdetermine**, switching to the fate of another disc, for example from leg disc cells to wing cells. This happens after a disc is cut into fragments and regenerates, or when the signaling gene *wingless* is expressed in the wrong place; both alter the expression of the selector genes that drive each disc's own program (Maves & Schubiger, 2003).

</div>

## 2. Three modes of specification and the molecular evidence

Fate information can sit ready in the egg cytoplasm, arrive from neighboring cells, or be spread as a gradient across a single cytoplasm containing many nuclei.

**Table 1.** Three modes of specification

| Mode | Information comes from | Example | Key experiment |
|---|---|---|---|
| Autonomous | Determinants in the egg cytoplasm | Ascidian: macho-1 mRNA | Removing the mRNA eliminates tail muscle; injecting it produces ectopic muscle |
| Conditional | Signals from neighboring cells | Sea urchin: micromeres | Micromeres grafted to the animal pole induce a second gut |
| Syncytial | Gradient within a syncytium | Fruit fly: Bicoid | Antibodies reveal an exponential gradient |

### 2.1. Autonomous: fate is inherited

A blastomere receives morphogenetic determinants, usually transcription factors or their mRNAs, from a particular region of the egg cytoplasm. The ascidian egg has a yellow region called the myoplasm that goes mostly into the muscle-lineage blastomeres. Nishida and Sawada (2001) showed that the maternal mRNA of *macho-1*, which encodes a zinc finger protein, is localized to the myoplasm of *Halocynthia roretzi* eggs. Depleting this mRNA eliminates the primary muscle cells of the tail; injecting synthetic mRNA makes even non-muscle-lineage cells form muscle. The authors were careful to say that macho-1 *may* be both necessary and sufficient for muscle fate.

Embryos that develop mainly this way are called mosaic embryos. In 1888, Wilhelm Roux used a hot needle to kill one of the two blastomeres of a frog embryo and got only half an embryo (Kearl, 2012).

### 2.2. Conditional: fate depends on position

Here fate depends on position and on signals secreted by neighboring cells (paracrine factors). Embryos of this type are capable of regulation, meaning that if cells are lost, the remaining cells make up for them. In 1891, Hans Driesch shook apart the two blastomeres of the sea urchin *Echinus microtuberculatus*, and each blastomere became a smaller than normal but complete pluteus larva (Kearl, 2012).

Sea urchins also have powerful signaling cells. Ransick and Davidson (1993) took the micromeres from the vegetal pole of a 16-cell embryo and grafted them onto the animal pole of another embryo. Cells next to the graft, which would normally have become ectoderm, turned into vegetal plate cells, expressed the full set of vegetal plate genes and then formed a second, three-part gut. So filing sea urchin embryos entirely under "regulative" is a simplification; most embryos use both modes.

In vertebrates, the organizer is the standout example of conditional specification: Hensen's node in the chick embryo sends signals that organize the body axis, as described in [the article on the chick embryo](/en/blog/su-phat-trien-phoi-som-o-chim/).

### 2.3. Syncytial: a gradient in one mass of cytoplasm

In the early insect embryo, nuclei divide many times without the cytoplasm dividing, which produces a syncytium. With no membranes in the way, transcription factors diffuse freely, and nuclei in different positions meet different concentrations. Driever and Nüsslein-Volhard (1988) used antibodies and found that Bicoid protein forms an exponential gradient, peaking at the anterior end, falling to background levels in the posterior third of the embryo, and concentrated in the nuclei of cleavage-stage embryos. The gradient probably arises from diffusion away from an mRNA source at the anterior end, combined with degradation.

![Simulation, not measurement: the gradient C(x) = e^{-x/lambda} with lambda = 0.15 of embryo length (chosen so the concentration approaches 0 in the posterior…](/vault-assets/bv-03-cell-commitment-va-ieu-hoa-bieu-hien-1-en-2eaaa6cb.webp)
*Figure 1. Simulation, not measurement: the gradient $C(x) = e^{-x/\lambda}$ with $\lambda = 0.15$ of embryo length (chosen so the concentration approaches 0 in the posterior third) and two arbitrary thresholds, 0.5 and 0.1.*

Genes that need a high concentration and genes that need only a low one switch on in different regions, so a single gradient is enough to divide the axis into several zones. Whatever the mode, the result is a set of nuclei holding different transcription factors. That only makes sense if every nucleus still has the full set of genes to read, which is the question of section 3.

## 3. Genomic equivalence: the same genome, the evidence and the exceptions

Every somatic cell descends from the zygote by mitosis, so in principle it carries the same set of chromosomes (see [DNA replication, transcription and translation](/en/blog/nhan-doi-dna-phien-ma-va-dich-ma/)). The principle of genomic equivalence turns this into a testable hypothesis: differentiated cells do not lose genes, they just use different ones. In 1942, Waddington proposed the word "epigenotype" for the whole complex of developmental processes lying between genotype and phenotype (Waddington, 1942/2012).

Here are four experiments, each using nuclei from cells more differentiated than the one before:

1. Briggs and King (1952) transferred nuclei from blastula cells into enucleated frog eggs, and the eggs developed into embryos.
2. Gurdon (1962) examined the developmental capacity of nuclei taken from intestinal epithelium cells of feeding tadpoles, which are differentiated cells.
3. Wilmut et al. (1997) produced a live lamb from the nucleus of an adult sheep mammary gland cell (Dolly), confirming that differentiation of that cell did not require irreversible modification of the genetic material.
4. Takahashi and Yamanaka (2006) did without eggs altogether: four factors, Oct3/4, Sox2, c-Myc and Klf4, were enough to return mouse fibroblasts to a pluripotent state (iPS cells); Nanog turned out to be unnecessary. When injected into blastocysts, iPS cells contributed to embryonic development.

If four transcription factors can erase the differentiated state, that state must be recorded in something other than the DNA sequence.

The principle has real exceptions. Hozumi and Tonegawa (1976) cut DNA from mouse embryos and from a κ-chain-producing plasmacytoma with BamHI, then hybridized it with labeled κ mRNA. In embryonic DNA, the variable-region gene (Vκ) and the constant-region gene (Cκ) sat on two separate fragments; in the plasmacytoma, both sat on a single, shorter fragment. The V and C genes are joined during lymphocyte differentiation, on both homologous chromosomes.

Apart from cases like this, the difference between cell types is **differential gene expression**: unused genes are not destroyed or mutated, they simply are not read. If you already know the *lac* operon (see [Regulation of gene expression](/en/blog/dieu-hoa-hoat-dong-gen/)), what follows is a multilayered version of the same idea.

## 4. Four levels of gene regulation

1. **Differential transcription**: which genes are transcribed into nuclear RNA.
2. **Selective nuclear RNA processing**: which transcripts, or which parts of them, reach the cytoplasm as mRNA.
3. **Selective translation**: which mRNAs are translated, and when.
4. **Differential protein modification**: which proteins are kept and active.

```mermaid
flowchart TB
    A[DNA in chromatin] -->|1. Differential transcription| B[Nuclear RNA]
    B -->|2. Selective RNA processing| C[mRNA in the cytoplasm]
    C -->|3. Selective translation| D[Polypeptide chain]
    D -->|4. Protein modification| E[Active protein]
```

Sections 5 and 6 deal with level 1, where the committed state is remembered; section 7 covers the other three.

## 5. Chromatin and epigenetic memory

### 5.1. Nucleosomes and histone marks

The basic unit of chromatin is the nucleosome. The crystal structure at 2.8 Å resolution shows **146 base pairs** of DNA wrapped in a superhelix around an octamer of histones (Luger et al., 1997). Nucleosomes are joined by linker DNA, where histone H1 binds. The amino-terminal tails of the histones stick out between the turns of DNA, and that is where the cell attaches chemical marks.

Acetylation of lysines on histone tails neutralizes the lysine's positive charge, so the histones hold the negatively charged DNA less tightly, the nucleosome loosens and the gene becomes easier to transcribe; histone deacetylases reverse this effect. Allfrey et al. (1964) proposed that histone acetylation and methylation regulate RNA synthesis. Histone methylation is more complicated, because its effect depends on which lysine is modified and how many methyl groups it carries (Table 2).

**Table 2.** Selected histone marks

| Mark | Enzyme that places it | Associated with | Source |
|---|---|---|---|
| Lysine acetylation | Histone acetyltransferase | Active genes | Allfrey et al. (1964) |
| H3K4me3 | Set1 (in yeast) | Actively transcribed genes (yeast) | Santos-Rosa et al. (2002) |
| H3K9me | SUV39H1 | Higher-order, closed chromatin | Rea et al. (2000) |
| H3K27me3 | PRC2 (EZH2 subunit) | Genes held off by Polycomb | Cao et al. (2002) |

In yeast, dimethylated H3K4 is found on both inactive and active genes, while trimethylated H3K4 is found only on active genes, so the number of methyl groups itself carries information (Santos-Rosa et al., 2002). Lysine 9 of H3, on the other hand, is selectively methylated by SUV39H1 through its SET domain (Rea et al., 2000).

### 5.2. Polycomb and Trithorax

Polycomb group (PcG) and Trithorax group (TrxG) proteins were first identified as a cellular memory system: Polycomb maintains the **off** state of genes, Trithorax the **on** state (Schuettengruber et al., 2017). The classic example is the *HOX* gene cluster, which Polycomb keeps silent wherever those genes should not be active (Cao et al., 2002).

Mammals have two main Polycomb complexes (Margueron & Reinberg, 2011). **PRC2** methylates H3 on lysine 27: Cao et al. (2002) purified the human EED–EZH2 complex and showed that it specifically methylates H3K27 on nucleosomes. **PRC1** compacts chromatin and attaches a ubiquitin to H2A; methylated H3K27 helps the Polycomb protein of PRC1 bind the H3 tail (Cao et al., 2002). The H3K9 mark belongs to the SUV39H group, not to PRC2 (Rea et al., 2000).

The H3K27me3 mark can sustain itself. Margueron et al. (2009) found that the carboxy-terminal domain of the EED subunit binds specifically to histone tails carrying repressive trimethyl marks, and that this binding allosterically activates PRC2 itself. Mutations that stop EED from recognizing the mark leave PRC2 unactivated, and in fruit flies they reduce methylation and disrupt development.

```mermaid
flowchart TB
    A[PRC2: EZH2 places H3K27me3] --> B[EED in PRC2 reads the existing mark]
    B --> C[PRC2 is activated and marks the neighboring nucleosome]
    C --> A
    C --> D[PRC1 binds the mark and compacts chromatin]
```

This read–write loop lets the mark spread to neighboring nucleosomes and pass from mother cell to daughter cells, so a stretch of genes stays off through many rounds of division (Margueron et al., 2009).

X-chromosome inactivation in female mammals uses the same machinery (see [Sex-linked inheritance](/en/blog/di-truyen-lien-ket-voi-gioi-tinh/)). The Eed–Ezh2 complex is transiently recruited to the inactive X when inactivation begins, together with H3K27 methylation, thanks to Xist RNA; but the H3K27 mark alone is not enough to silence the X (Plath et al., 2003).

## 6. Gene anatomy, pioneer factors and DNA methylation

### 6.1. Promoters and the TATA box

The core promoter is the minimal stretch of DNA around the transcription start site that is enough to recruit the basal transcription machinery. The TATA box is the best-known promoter element, but it is not common: about 76% of human core promoters lack any TATA-like element, and of the roughly 24% that have one, only about 10% are canonical TATA boxes. TATA-less genes tend to be housekeeping genes, while TATA-containing genes tend to be tightly regulated, as in stress responses (Yang et al., 2007). The initiator (INR) is more widespread: about 46% of core promoters have a consensus INR, and about 46% have neither a TATA-like element nor an INR (Yang et al., 2007).

![Composition of human core promoters (Yang et al., 2007)](/vault-assets/bv-03-cell-commitment-va-ieu-hoa-bieu-hien-2-en-ba2e6fa9.webp)
*Figure 2. Composition of human core promoters (Yang et al., 2007). The "canonical TATA" bar is a derived number (about 10% of 24%), not reported directly.*

### 6.2. Enhancers, transcription factors and silencers

Banerji et al. (1981) introduced the rabbit β-globin gene into HeLa cells and got almost no transcripts, but when the plasmid also carried SV40 viral DNA, the amount of transcript rose about 200-fold. The SV40 segment worked only on the same molecule as the gene (acting in **cis**), yet it worked in either orientation, and whether it sat 1,400 bp upstream or 3,300 bp downstream of the start site. Enhancers are defined by exactly these operational properties.

Transcription factors recognize regulatory sequences in DNA and then recruit protein complexes that control gene expression (Zaret & Carroll, 2011). A silencer is the mirror image of an enhancer. NRSF (neuron-restrictive silencer factor), a protein with eight zinc fingers, binds the NRSE sequence and represses neuronal genes in non-neuronal cells; a consensus NRSE is present in 18 neuron-specific genes. NRSF mRNA is found in most non-neural tissues and in undifferentiated neuronal progenitors, but not in differentiated neurons (Schoenherr & Anderson, 1995). The same protein, under the name REST, restricts type II sodium channel gene expression to neurons (Chong et al., 1995).

### 6.3. Pioneer factors

Because most DNA is wrapped in nucleosomes, most potential binding sites for transcription factors are unoccupied. Pioneer factors can bind their targets in closed chromatin before other factors and then open the chromatin locally; FoxA is the textbook example (Zaret & Carroll, 2011). FoxA1 also bookmarks genes: about 15% of its interphase target sites stay bound during mitosis, including genes important for liver differentiation, which helps those genes switch back on promptly after division (Caravaca et al., 2013).

Pioneer factors can choose cell fate. In the pituitary, corticotropes (anterior lobe) and melanotropes (intermediate lobe) both express the hormone precursor POMC. Inactivating Pax7 abolishes expression of melanotrope genes and switches corticotrope genes on; Pax7 opens a new set of enhancers for the factor Tpit to bind (Budry et al., 2012). In muscle, the homeodomain protein Pbx is already sitting at the *myogenin* promoter, and MyoD binds there stably through its interaction with a Pbx-containing complex (Berkes et al., 2004).

### 6.4. DNA methylation

In animals, the cytosine in a CpG dinucleotide is often methylated after synthesis, giving 5-methylcytosine (5mC), and CpG methylation is involved in the long-term silencing of certain genes during development (Nan et al., 1998). Ehrlich et al. (1982) measured 1.00 and 0.98 mol% 5mC in thymus and brain, 0.76 and 0.84 mol% in placenta and sperm, and 0.57–0.85 mol% in six cell lines. Mol% is calculated over all bases; to get the percentage of cytosines that are methylated, you need the GC content of the human genome, 40.9% (Piovesan et al., 2019):

```python
import pandas as pd

# 5mC from Ehrlich et al. (1982), mol % of all bases
df = pd.DataFrame({
    "sample": ["Thymus", "Brain", "Sperm", "Placenta",
               "Cell lines (low)", "Cell lines (high)"],
    "m5C_mol_pct": [1.00, 0.98, 0.84, 0.76, 0.57, 0.85],
})

gc = 0.409                        # GC content of the human nuclear genome (Piovesan et al., 2019)
c_pct_of_bases = gc / 2 * 100     # C (including 5mC) ≈ 20.45% of bases

df["pct_C_methylated"] = (df["m5C_mol_pct"] / c_pct_of_bases * 100).round(1)
print(df.to_string(index=False))
```

Result: about 4.9% of cytosines are methylated in thymus, 3.7% in placenta and 2.8–4.2% in the cell lines.

![5-methylcytosine in human DNA by tissue (Ehrlich et al., 1982)](/vault-assets/bv-03-cell-commitment-va-ieu-hoa-bieu-hien-3-en-eba59eb4.webp)
*Figure 3. 5-methylcytosine in human DNA by tissue (Ehrlich et al., 1982). Right axis: estimated percentage of cytosines methylated, converted using a GC content of 40.9% (Piovesan et al., 2019).*

<div class="callout callout-warning">
<p class="callout-title">≈ 3.7–4.9% of cytosines is an estimate</p>

The conversion assumes that the DNA measured in 1982 had the same GC content as the average of today's reference genome. ≈ 4.9% is the highest value among the tissue samples in Ehrlich et al. (1982); the figure varies with tissue and measurement method and is not a constant.

</div>

Methylation represses genes by blocking transcription factor binding sites or by recruiting proteins that read the methyl mark. MeCP2 binds chromosomes in a methylation-dependent way; its repression domain associates with a complex containing mSin3A and histone deacetylase, and the deacetylase inhibitor trichostatin A relieves the repression. MeCP2 therefore links DNA methylation to histone deacetylation (Nan et al., 1998).

Methyl marks survive cell division thanks to two groups of enzymes:

- **DNMT1 maintains.** After semiconservative replication, the CpG on the old strand still carries its mark while the opposite CpG on the new strand does not yet (a hemimethylated CpG). DNMT1 is the main enzyme that maintains methylation patterns; an autoinhibitory mechanism keeps unmethylated CpGs away from the active site, so only hemimethylated CpGs get methylated (Song et al., 2011). Knocking out this gene in mice leaves about one third of the 5mC and kills embryos at midgestation (Li et al., 1992).
- **DNMT3A and DNMT3B set up new marks.** These two enzymes are needed for de novo methylation, mainly in early development and gametogenesis, and are essential for mouse development (Okano et al., 1999).

```mermaid
flowchart TB
    A[Early embryo, gametes: DNMT3A/3B place new marks] --> B[CpG methylated on both strands]
    B --> C[DNA replication: new strand unmarked]
    C --> D[DNMT1 copies the mark to the new strand]
    D --> B
```

## 7. After transcription: splicing, translation and proteins

Alternative splicing joins different combinations of exons from one pre-mRNA, for example exons 1-2-4-5 in one cell type and 1-2-3 in another, so one gene yields a whole family of proteins. About 95% of human multi-exon genes undergo alternative splicing (Pan et al., 2008). An analysis of 15 human tissues and cell lines put the figure at 92–94%, and found that most alternative splicing and alternative polyadenylation events differ between tissues (Wang et al., 2008). The *Dscam* gene of the fruit fly can in theory produce more than 38,000 isoforms (Schmucker et al., 2000).

Splicing can also be a fate switch. The *Sex-lethal* (*Sxl*) gene of the fruit fly must be active in females and inactive in males. Only the female transcripts encode a functional protein; the male transcripts retain an exon that truncates the open reading frame. The Sxl protein resembles RNA-binding proteins and was proposed to control the splicing of its own transcripts as well as those of downstream genes, both establishing and maintaining the sexual state (Bell et al., 1988).

**Selective translation.** Bicoid protein cannot be detected in oocytes even though its mRNA is already there, so translation is controlled in time (Driever & Nüsslein-Volhard, 1988). The *lin-4* gene of the roundworm *C. elegans* does not encode a protein but produces two small RNAs of about 22 and 61 nucleotides that are complementary to the 3' UTR of the *lin-14* mRNA; the amount of LIN-14 protein falls from the first larval stage, and the authors proposed that *lin-4* represses translation through RNA–RNA pairing (Lee et al., 1993).

**Protein modification.** The final level decides whether a polypeptide is cleaved, gets chemical groups attached or is moved to the right place to work; this level is outside the scope of the article.

## 8. Conclusion: commitment is a state

The chain of events reads from top to bottom: signals put different transcription factors into different nuclei, pioneer factors open chromatin, enhancers and silencers select genes, and then Polycomb, Trithorax and DNA methylation record the decision so it survives cell division.

Because it is a state written on chromatin, commitment can be reversed under special conditions (Dolly, iPS cells). For the same reason, a foreign agent acting just as the embryo is setting up those states could push cell fates off course; that is an open question for embryo toxicity studies such as [propylene glycol in zebrafish embryos](/en/blog/danh-gia-tac-dong-cua-propylene-glycol-pg-len-su-phat-trien-phoi-ca-ngua-van/), not a proven mechanism.

**Table 3.** Key numbers

| Item | Value | Source |
|---|---|---|
| DNA wrapped around the nucleosome core | 146 bp | Luger et al. (1997) |
| Human core promoters without a TATA-like element | about 76% | Yang et al. (2007) |
| 5mC in human tissue DNA | 0.76–1.00 mol% | Ehrlich et al. (1982) |
| Human multi-exon genes with alternative splicing | about 95% | Pan et al. (2008) |

To measure differential gene expression between cell types directly, the modern tool is single-cell RNA-seq, covered in [the transcriptomics article](/en/blog/transcriptomics-rna-seq-va-single-cell/).

## Self-check questions

<div class="callout callout-example">
<p class="callout-title">Question 1. What happens when sea urchin micromeres are grafted onto the animal pole of another embryo?</p>

Neighboring cells switch from ectoderm to vegetal plate and form a second gut: the micromeres are a source of inductive signals (section 2.2).

</div>

<div class="callout callout-example">
<p class="callout-title">Question 2. In normal development, what happens to genes a cell does not use?</p>

They are not lost or mutated; they are simply not transcribed, usually held off by Polycomb or DNA methylation. The exception is antibody gene rearrangement in lymphocytes (sections 3, 5 and 6).

</div>

<div class="callout callout-example">
<p class="callout-title">Question 3. Why do male flies have no active Sxl protein?</p>

The male transcripts retain an exon that truncates the open reading frame: regulation at the level of RNA processing (section 7).

</div>

<div class="callout callout-example">
<p class="callout-title">Question 4. Which complex appears on the inactive X when inactivation begins?</p>

Eed–Ezh2 (PRC2), together with H3K27 methylation; this mark alone is not enough to silence the X (section 5.2).

</div>

## References

Allfrey, V. G., Faulkner, R., & Mirsky, A. E. (1964). Acetylation and methylation of histones and their possible role in the regulation of RNA synthesis. *Proceedings of the National Academy of Sciences of the United States of America, 51*(5), 786–794. https://doi.org/10.1073/pnas.51.5.786

Banerji, J., Rusconi, S., & Schaffner, W. (1981). Expression of a β-globin gene is enhanced by remote SV40 DNA sequences. *Cell, 27*(2 Pt 1), 299–308. https://doi.org/10.1016/0092-8674(81)90413-x

Bell, L. R., Maine, E. M., Schedl, P., & Cline, T. W. (1988). *Sex-lethal*, a *Drosophila* sex determination switch gene, exhibits sex-specific RNA splicing and sequence similarity to RNA binding proteins. *Cell, 55*(6), 1037–1046. https://doi.org/10.1016/0092-8674(88)90248-6

Berkes, C. A., Bergstrom, D. A., Penn, B. H., Seaver, K. J., Knoepfler, P. S., & Tapscott, S. J. (2004). Pbx marks genes for activation by MyoD indicating a role for a homeodomain protein in establishing myogenic potential. *Molecular Cell, 14*(4), 465–477. https://doi.org/10.1016/s1097-2765(04)00260-6

Briggs, R., & King, T. J. (1952). Transplantation of living nuclei from blastula cells into enucleated frogs' eggs. *Proceedings of the National Academy of Sciences of the United States of America, 38*(5), 455–463. https://doi.org/10.1073/pnas.38.5.455

Budry, L., Balsalobre, A., Gauthier, Y., Khetchoumian, K., L'honoré, A., Vallette, S., Brue, T., Figarella-Branger, D., Meij, B., & Drouin, J. (2012). The selector gene Pax7 dictates alternate pituitary cell fates through its pioneer action on chromatin remodeling. *Genes & Development, 26*(20), 2299–2310. https://doi.org/10.1101/gad.200436.112

Cao, R., Wang, L., Wang, H., Xia, L., Erdjument-Bromage, H., Tempst, P., Jones, R. S., & Zhang, Y. (2002). Role of histone H3 lysine 27 methylation in Polycomb-group silencing. *Science, 298*(5595), 1039–1043. https://doi.org/10.1126/science.1076997

Caravaca, J. M., Donahue, G., Becker, J. S., He, X., Vinson, C., & Zaret, K. S. (2013). Bookmarking by specific and nonspecific binding of FoxA1 pioneer factor to mitotic chromosomes. *Genes & Development, 27*(3), 251–260. https://doi.org/10.1101/gad.206458.112

Chong, J. A., Tapia-Ramírez, J., Kim, S., Toledo-Aral, J. J., Zheng, Y., Boutros, M. C., Altshuller, Y. M., Frohman, M. A., Kraner, S. D., & Mandel, G. (1995). REST: A mammalian silencer protein that restricts sodium channel gene expression to neurons. *Cell, 80*(6), 949–957. https://doi.org/10.1016/0092-8674(95)90298-8

Driever, W., & Nüsslein-Volhard, C. (1988). A gradient of bicoid protein in *Drosophila* embryos. *Cell, 54*(1), 83–93. https://doi.org/10.1016/0092-8674(88)90182-1

Ehrlich, M., Gama-Sosa, M. A., Huang, L. H., Midgett, R. M., Kuo, K. C., McCune, R. A., & Gehrke, C. (1982). Amount and distribution of 5-methylcytosine in human DNA from different types of tissues or cells. *Nucleic Acids Research, 10*(8), 2709–2721. https://doi.org/10.1093/nar/10.8.2709

Gurdon, J. B. (1962). The developmental capacity of nuclei taken from intestinal epithelium cells of feeding tadpoles. *Journal of Embryology and Experimental Morphology, 10*, 622–640. https://pubmed.ncbi.nlm.nih.gov/13951335/

Hozumi, N., & Tonegawa, S. (1976). Evidence for somatic rearrangement of immunoglobulin genes coding for variable and constant regions. *Proceedings of the National Academy of Sciences of the United States of America, 73*(10), 3628–3632. https://doi.org/10.1073/pnas.73.10.3628

Kearl, M. (2012, January 1). *"The potency of the first two cleavage cells in echinoderm development. Experimental production of partial and double formations" (1891–1892), by Hans Driesch*. Embryo Project Encyclopedia. https://embryo.asu.edu/pages/potency-first-two-cleavage-cells-echinoderm-development-experimental-production-partial-and

Lee, R. C., Feinbaum, R. L., & Ambros, V. (1993). The *C. elegans* heterochronic gene *lin-4* encodes small RNAs with antisense complementarity to *lin-14*. *Cell, 75*(5), 843–854. https://doi.org/10.1016/0092-8674(93)90529-y

Li, E., Bestor, T. H., & Jaenisch, R. (1992). Targeted mutation of the DNA methyltransferase gene results in embryonic lethality. *Cell, 69*(6), 915–926. https://doi.org/10.1016/0092-8674(92)90611-f

Luger, K., Mäder, A. W., Richmond, R. K., Sargent, D. F., & Richmond, T. J. (1997). Crystal structure of the nucleosome core particle at 2.8 Å resolution. *Nature, 389*(6648), 251–260. https://doi.org/10.1038/38444

Margueron, R., Justin, N., Ohno, K., Sharpe, M. L., Son, J., Drury, W. J., III, Voigt, P., Martin, S. R., Taylor, W. R., De Marco, V., Pirrotta, V., Reinberg, D., & Gamblin, S. J. (2009). Role of the polycomb protein EED in the propagation of repressive histone marks. *Nature, 461*(7265), 762–767. https://doi.org/10.1038/nature08398

Margueron, R., & Reinberg, D. (2011). The Polycomb complex PRC2 and its mark in life. *Nature, 469*(7330), 343–349. https://doi.org/10.1038/nature09784

Maves, L., & Schubiger, G. (2003). Transdetermination in *Drosophila* imaginal discs: A model for understanding pluripotency and selector gene maintenance. *Current Opinion in Genetics & Development, 13*(5), 472–479. https://doi.org/10.1016/j.gde.2003.08.006

Nan, X., Ng, H. H., Johnson, C. A., Laherty, C. D., Turner, B. M., Eisenman, R. N., & Bird, A. (1998). Transcriptional repression by the methyl-CpG-binding protein MeCP2 involves a histone deacetylase complex. *Nature, 393*(6683), 386–389. https://doi.org/10.1038/30764

Nishida, H., & Sawada, K. (2001). *macho-1* encodes a localized mRNA in ascidian eggs that specifies muscle fate during embryogenesis. *Nature, 409*(6821), 724–729. https://doi.org/10.1038/35055568

Okano, M., Bell, D. W., Haber, D. A., & Li, E. (1999). DNA methyltransferases Dnmt3a and Dnmt3b are essential for de novo methylation and mammalian development. *Cell, 99*(3), 247–257. https://doi.org/10.1016/s0092-8674(00)81656-6

Pan, Q., Shai, O., Lee, L. J., Frey, B. J., & Blencowe, B. J. (2008). Deep surveying of alternative splicing complexity in the human transcriptome by high-throughput sequencing. *Nature Genetics, 40*(12), 1413–1415. https://doi.org/10.1038/ng.259

Piovesan, A., Pelleri, M. C., Antonaros, F., Strippoli, P., Caracausi, M., & Vitale, L. (2019). On the length, weight and GC content of the human genome. *BMC Research Notes, 12*, 106. https://doi.org/10.1186/s13104-019-4137-z

Plath, K., Fang, J., Mlynarczyk-Evans, S. K., Cao, R., Worringer, K. A., Wang, H., de la Cruz, C. C., Otte, A. P., Panning, B., & Zhang, Y. (2003). Role of histone H3 lysine 27 methylation in X inactivation. *Science, 300*(5616), 131–135. https://doi.org/10.1126/science.1084274

Ransick, A., & Davidson, E. H. (1993). A complete second gut induced by transplanted micromeres in the sea urchin embryo. *Science, 259*(5098), 1134–1138. https://doi.org/10.1126/science.8438164

Rea, S., Eisenhaber, F., O'Carroll, D., Strahl, B. D., Sun, Z. W., Schmid, M., Opravil, S., Mechtler, K., Ponting, C. P., Allis, C. D., & Jenuwein, T. (2000). Regulation of chromatin structure by site-specific histone H3 methyltransferases. *Nature, 406*(6796), 593–599. https://doi.org/10.1038/35020506

Santos-Rosa, H., Schneider, R., Bannister, A. J., Sherriff, J., Bernstein, B. E., Emre, N. C. T., Schreiber, S. L., Mellor, J., & Kouzarides, T. (2002). Active genes are tri-methylated at K4 of histone H3. *Nature, 419*(6905), 407–411. https://doi.org/10.1038/nature01080

Schmucker, D., Clemens, J. C., Shu, H., Worby, C. A., Xiao, J., Muda, M., Dixon, J. E., & Zipursky, S. L. (2000). *Drosophila* Dscam is an axon guidance receptor exhibiting extraordinary molecular diversity. *Cell, 101*(6), 671–684. https://doi.org/10.1016/s0092-8674(00)80878-8

Schoenherr, C. J., & Anderson, D. J. (1995). The neuron-restrictive silencer factor (NRSF): A coordinate repressor of multiple neuron-specific genes. *Science, 267*(5202), 1360–1363. https://doi.org/10.1126/science.7871435

Schuettengruber, B., Bourbon, H.-M., Di Croce, L., & Cavalli, G. (2017). Genome regulation by Polycomb and Trithorax: 70 years and counting. *Cell, 171*(1), 34–57. https://doi.org/10.1016/j.cell.2017.08.002

Song, J., Rechkoblit, O., Bestor, T. H., & Patel, D. J. (2011). Structure of DNMT1-DNA complex reveals a role for autoinhibition in maintenance DNA methylation. *Science, 331*(6020), 1036–1040. https://doi.org/10.1126/science.1195380

Takahashi, K., & Yamanaka, S. (2006). Induction of pluripotent stem cells from mouse embryonic and adult fibroblast cultures by defined factors. *Cell, 126*(4), 663–676. https://doi.org/10.1016/j.cell.2006.07.024

Waddington, C. H. (2012). The epigenotype. *International Journal of Epidemiology, 41*(1), 10–13. https://doi.org/10.1093/ije/dyr184 (Original work published 1942)

Wang, E. T., Sandberg, R., Luo, S., Khrebtukova, I., Zhang, L., Mayr, C., Kingsmore, S. F., Schroth, G. P., & Burge, C. B. (2008). Alternative isoform regulation in human tissue transcriptomes. *Nature, 456*(7221), 470–476. https://doi.org/10.1038/nature07509

Wilmut, I., Schnieke, A. E., McWhir, J., Kind, A. J., & Campbell, K. H. S. (1997). Viable offspring derived from fetal and adult mammalian cells. *Nature, 385*(6619), 810–813. https://doi.org/10.1038/385810a0

Yang, C., Bolotin, E., Jiang, T., Sladek, F. M., & Martinez, E. (2007). Prevalence of the initiator over the TATA box in human and yeast genes and identification of DNA motifs enriched in human TATA-less core promoters. *Gene, 389*(1), 52–65. https://doi.org/10.1016/j.gene.2006.09.029

Zaret, K. S., & Carroll, J. S. (2011). Pioneer transcription factors: Establishing competence for gene expression. *Genes & Development, 25*(21), 2227–2241. https://doi.org/10.1101/gad.176826.111
