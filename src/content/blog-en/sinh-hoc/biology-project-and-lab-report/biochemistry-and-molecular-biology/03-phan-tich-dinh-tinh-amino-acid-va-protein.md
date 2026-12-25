---
title: 'Protein color tests: why egg white turns positive and gelatin does not'
type: article
tags:
  - article
  - biology
  - biochemistry
  - protein-chemistry
  - amino-acid-analysis
section: Sinh học
folder: Sinh học / Biology Project and Lab Report / Biochemistry and Molecular Biology
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Sinh học/BV - 03 - Phân tích định tính
  amino acid và protein (EN).md
url: /en/blog/phan-tich-dinh-tinh-amino-acid-va-protein/
topic: biology
updated: '2026-12-25'
date: '2026-12-25'
status: draft
order: 3
lang: en
translationUrl: /blog/phan-tich-dinh-tinh-amino-acid-va-protein/
translationTitle: >-
  Phản ứng màu của protein: vì sao lòng trắng trứng dương tính, gelatin thì
  không
description: >-
  Which functional group each protein color test detects and why gelatin tests
  negative: UniProt amino acid composition, mechanisms and assays.
isIndex: false
---
The six classic color tests for protein (biuret, ninhydrin, nitrous acid, xanthoproteic, Hopkins–Cole and the lead acetate test) each detect a functional group: the peptide bond, the free amino group, the aromatic ring, the indole ring of tryptophan, or the sulfur of cysteine. So the result of each test depends on the sample's amino acid composition. Counted from UniProt sequences, the mature type I collagen chains (the source of gelatin) contain 0 tryptophan, 0 cysteine and only 0.41 mol% tyrosine, while egg white has about 0.94% tryptophan, 2.74% tyrosine and 3.29% cysteine. This article is for students and instructors in biochemistry lab courses: it reads ten observations from one lab session against that composition, explains the mechanism of each reaction, and links each one to quantitative methods such as Lowry, BCA, Van Slyke and the amino acid analyzer.

<div class="callout callout-summary">
<p class="callout-title">Key points</p>

- Each color test asks a question about a functional group: biuret asks about peptide bonds, ninhydrin and nitrous acid about primary amino groups, the xanthoproteic test about aromatic rings, Hopkins–Cole about the indole ring, and lead acetate about the sulfur of cysteine.
- Mature type I collagen chains have no Trp and no Cys. Every Trp and Cys encoded by the two collagen I genes sits in the signal peptide and the propeptides, segments removed during synthesis and before collagen fibrils form.
- Gelatin is negative in the xanthoproteic test because it has too few aromatic residues, not none: Tyr makes up 0.41% and Phe 1.33% of residues.
- Quantitative methods descended from color tests (Lowry, BCA) inherit their dependence on composition, so the protein standard has to resemble the sample.

</div>

## Abstract

The question: can the positive and negative results of six color tests be explained by the actual amino acid composition of the samples? The data are ten observations from a biochemistry lab session, compared with compositions calculated from UniProt sequences of the four main egg white proteins and the two bovine type I collagen chains (mature chains only). By residue count, egg white (weighted mean) has Trp 0.94%, Tyr 2.74%, Phe 4.52%, Cys 3.29% and Met 3.24%; collagen I has Trp 0, Cys 0, Tyr 0.41%, Phe 1.33% and Met 0.57%. All ten observations agree with these numbers. Gelatin is negative in Hopkins–Cole because collagen has no Trp; its negative xanthoproteic result is a threshold effect, since collagen still contains Tyr and Phe.

## 1. Color tests detect functional groups, not protein

### 1.1. Three kinds of target

The six reactions fall into three groups by what they recognize. Biuret recognizes the peptide bond. Ninhydrin and nitrous acid recognize free primary amino groups. The xanthoproteic, Hopkins–Cole and lead acetate tests recognize the side chains of a few particular amino acids (Phạm Thị Trân Châu & Trần Thị Áng, n.d.). The structures of the 20 amino acids and how their side chains are classified are reviewed in [the chemical composition of the cell](/en/blog/thanh-phan-hoa-hoc-cua-te-bao/).

A tube that stays colorless in the xanthoproteic test does not mean the sample contains no protein. It only tells you there were too few aromatic rings in the tube for the eye to see yellow. Read by functional group, every observation later in this article comes down to one question: how much of that group does the sample have?

**Table 1.** The functional group each test detects

| Test | Main reagent | Group detected | Positive color |
|---|---|---|---|
| Biuret | Cu²⁺ in NaOH | peptide bonds (at least two) | violet |
| Ninhydrin | ninhydrin, heated or dried | primary amino groups; imino acids give a different color | purple (proline: yellow) |
| Nitrous acid | NaNO₂ + acetic acid | aliphatic primary amino groups | N₂ gas bubbles |
| Xanthoproteic | concentrated HNO₃, then alkali | aromatic rings (Tyr, Trp, Phe) | yellow, turning orange in alkali |
| Hopkins–Cole | glyoxylic acid + concentrated H₂SO₄ | indole ring of Trp | violet ring at the interface |
| Lead acetate | boiling NaOH, then Pb²⁺ | sulfur of Cys and cystine | black PbS precipitate |

### 1.2. From color tests to measurement

Color reactions were the first tools for analyzing protein, long before chromatography and mass spectrometry. In 1901, Hopkins and Cole showed that the color-producing agent in the Adamkiewicz reaction was glyoxylic acid present as an impurity in acetic acid (Hopkins & Cole, 1901a). They then isolated, from a tryptic digest of protein, the very product that reacts with it: tryptophan (Hopkins & Cole, 1901b). Ruhemann described ninhydrin in 1910 (Ruhemann, 1910; Friedman, 2004); Van Slyke (1911) turned the nitrous acid reaction into a gas-volume measurement; Gornall and colleagues (1949) standardized the biuret reaction for measuring serum protein. Many of these reactions later gave rise to a quantitative method, which you could call their descendants (Figure 1).

![Key milestones from color reactions to quantitative methods for protein and amino acids](/vault-assets/bv-03-phan-tich-inh-tinh-amino-acid-va-prot-1-en-1e9cb11f.webp)
*Figure 1. Key milestones from color reactions to quantitative methods for protein and amino acids. Years follow the original papers cited.*

Today proteins are identified mostly by electrophoresis and mass spectrometry ([two-dimensional electrophoresis](/en/blog/dien-di-hai-chieu-2d-page/), [proteomics](/en/blog/proteomics-va-cau-truc-protein/)), but the logic hasn't changed. You measure a chemical property and infer composition from it.

### 1.3. Why compare egg white with gelatin

Egg white and gelatin make a control pair you can find in any kitchen. In egg white, ovalbumin accounts for about 54% of the protein, ovotransferrin 12%, ovomucoid 11%, and ovomucin and lysozyme 3.5% each (Abeyrathne et al., 2013). Gelatin is collagen that has been denatured and partly hydrolyzed. The three collagen chains wind together so tightly that only Gly fits at every third position, so the sequence repeats the Xaa-Yaa-Gly pattern; type I collagen is a heterotrimer of two α1(I) chains and one α2(I) chain (Shoulders & Raines, 2009). About 22% of residues in human collagen chains are Pro or hydroxyproline (Hyp), and ProHypGly is the most common triplet, at 10.5% (Shoulders & Raines, 2009).

This pair raises five questions:

1. Is gelatin negative in the xanthoproteic test because it has no aromatic residues, or because they fall below the detection threshold?
2. Which sulfur-containing amino acid does lead acetate detect? Does methionine give PbS?
3. Why does egg white give only a faint purple with ninhydrin?
4. Are the bubbles in the glycine tube with nitrous acid really N₂ from glycine?
5. Which quantitative method did each reaction become, and what interferes with it?

## 2. Materials and methods

### 2.1. The six tests in the lab session

The dataset is the result of a student biochemistry lab session, using the procedures in Table 2.

**Table 2.** Procedures for the six tests

| Test | Sample | Procedure |
|---|---|---|
| Biuret | crystalline urea; 1% egg white | Tube 1: melt urea to form biuret, add 2 ml 10% NaOH and 1–2 drops 1% CuSO₄. Tube 2: 3 ml egg white + 1 ml 10% NaOH + CuSO₄ |
| Ninhydrin | 1% egg white; 1% proline | spot sample on filter paper, add 1% ninhydrin in 95% acetone, dry |
| Nitrous acid | 0.5% glycine | 1 ml 10% NaNO₂ + 2 ml 2N acetic acid + 0.5 ml glycine |
| Xanthoproteic | 1% egg white; 1% gelatin | 3 ml sample + 1 ml concentrated HNO₃, boil, cool, add concentrated NH₄OH |
| Hopkins–Cole (Adamkiewicz) | 5% egg white; 1% gelatin | (a) sample + concentrated acetic acid with a trace of glyoxylic acid + CuSO₄, run concentrated H₂SO₄ down the side of the tube; (b) variant with 1% sucrose + 5% CuSO₄ + concentrated H₂SO₄ |
| Lead acetate (Folia) | 1% egg white | 2 ml sample + 2 ml 10% NaOH, boil, add 1% lead acetate |

When urea melts, two molecules condense into biuret and release NH₃; the biuret tube is the positive control. In the ninhydrin test, the filter paper is handled with forceps. Skin carries enough amino acids to leave a purple fingerprint on the paper.

The dataset has three limitations. Each tube was run once and colors were read by eye. There were no reagent blanks. Gelatin was tested only with the xanthoproteic and Hopkins–Cole reactions. So this article does not infer concentrations from color, and any conclusion about gelatin in the untested reactions is a prediction.

### 2.2. Calculating amino acid composition from UniProt

Sequences were retrieved from UniProtKB through the REST API on December 25, 2026 (UniProt Consortium, 2025, 2026). Egg white was approximated by four proteins: ovalbumin P01012 (chain 2–386, Met1 removed), ovotransferrin P02789 (20–705), ovomucoid P01005 (25–210) and lysozyme C P00698 (19–147). Bovine type I collagen consists of COL1A1 P02453 (chain 162–1217) and COL1A2 P02465 (chain 80–1117). Mature chain boundaries come from the UniProt "Chain" feature, which excludes the signal peptide and propeptides.

For each chain, the mol% of an amino acid is its residue count divided by the chain length:

$$\text{mol\%}_X = \frac{n_X}{L} \times 100$$

Egg white is a weighted mean using the 54 : 12 : 11 : 3.5 ratio of the four proteins (Abeyrathne et al., 2013). Collagen I is calculated for the three-chain molecule, two α1 and one α2, giving a total of $2 \times 1056 + 1038 = 3150$ residues.

```mermaid
flowchart TB
    A["UniProtKB REST<br/>6 entries, retrieved 2026-12-25"] --> B["Trim to mature chain<br/>using the Chain feature"]
    B --> C["Count W, Y, F, C, M residues<br/>→ mol%"]
    C --> D["Egg white: weighted mean<br/>Collagen I: 2α1 + α2"]
    D --> E["Compare with color results"]
```

The code below reproduces the calculation for collagen I. The `mol_percent` function is first tested on a short made-up sequence to check the counting.

```python
import json
import urllib.request

def mol_percent(seq, residues="WYFCM"):
    """mol% of each residue in an amino acid sequence."""
    n = len(seq)
    return {aa: round(100 * seq.count(aa) / n, 2) for aa in residues}

def mature_chain(acc, start, end):
    """Download a sequence from UniProt REST and cut out the mature chain (1-based positions)."""
    url = f"https://rest.uniprot.org/uniprotkb/{acc}.json?fields=sequence"
    with urllib.request.urlopen(url) as r:
        seq = json.load(r)["sequence"]["value"]
    return seq[start - 1:end]

# Test on a made-up 20-residue sequence: 1 W, 1 Y, 1 F, 2 C, 0 M
print(mol_percent("GPPGAPGWCYGPFGCPGEKG"))
# {'W': 5.0, 'Y': 5.0, 'F': 5.0, 'C': 10.0, 'M': 0.0}

a1 = mature_chain("P02453", 162, 1217)   # bovine collagen α1(I)
a2 = mature_chain("P02465", 80, 1117)    # bovine collagen α2(I)
print(len(a1), len(a2), mol_percent(a1 + a1 + a2))   # trimer 2α1 + α2
# 1056 1038 {'W': 0.0, 'Y': 0.41, 'F': 1.33, 'C': 0.0, 'M': 0.57}
```

To check where Trp and Cys are located, the count was repeated on the full-length COL1A1 and COL1A2 sequences, including the signal peptide and propeptides.

### 2.3. Three ways to classify a result

Each observation was placed in one of three categories. *Consistent* means the result matches what the composition predicts, including a negative result because the group is completely absent. *Threshold-limited* means the group is present but scarce; a negative result then only says the amount is below the detection threshold. *Contradictory* means the result runs against the composition, for example gelatin testing positive in Hopkins–Cole.

The mol% values from sequence do not account for post-translational modifications (Pro to Hyp, Lys to hydroxylysine) and ignore ovomucin and the minor egg white proteins. The source of the gelatin was not recorded, so bovine collagen serves as a stand-in.

## 3. Results

### 3.1. Ten observations

**Table 3.** Ten observations and their classification (groups detected: see Table 1)

| # | Test | Sample | Observation | Classification |
|---|---|---|---|---|
| 1 | Biuret | biuret (from urea) | pinkish violet | consistent (positive control) |
| 2 | Biuret | egg white | bluish violet | consistent |
| 3 | Ninhydrin | egg white | faint purple | consistent |
| 4 | Ninhydrin | proline | bright yellow | consistent (imino acid) |
| 5 | Nitrous acid | glycine | colorless gas bubbles | consistent, with a caveat (section 4.3) |
| 6 | Xanthoproteic | egg white | yellow on boiling with HNO₃, orange after adding alkali | consistent |
| 7 | Xanthoproteic | gelatin | no color change | threshold-limited |
| 8 | Hopkins–Cole | egg white | colored ring at the interface of the two layers | consistent |
| 9 | Hopkins–Cole | gelatin | no reaction | consistent (Trp = 0) |
| 10 | Lead acetate | egg white | brownish-black solution and precipitate | consistent |

Egg white was positive in all five tests run on it; nitrous acid was tested only on glycine. No observation fell into the contradictory category.

### 3.2. Amino acid composition from sequence

**Table 4.** Residue counts and mol% of five amino acids in the mature chains (UniProtKB, retrieved December 25, 2026)

| Protein (mature chain) | Length | Trp | Tyr | Phe | Cys | Met |
|---|---|---|---|---|---|---|
| Ovalbumin P01012 (2–386) | 385 | 3 (0.78%) | 10 (2.60%) | 20 (5.19%) | 6 (1.56%) | 16 (4.16%) |
| Ovotransferrin P02789 (20–705) | 686 | 10 (1.46%) | 21 (3.06%) | 26 (3.79%) | 30 (4.37%) | 11 (1.60%) |
| Ovomucoid P01005 (25–210) | 186 | 0 | 6 (3.23%) | 5 (2.69%) | 18 (9.68%) | 2 (1.08%) |
| Lysozyme C P00698 (19–147) | 129 | 6 (4.65%) | 3 (2.33%) | 3 (2.33%) | 8 (6.20%) | 2 (1.55%) |
| **Egg white, weighted mean** | – | **0.94%** | **2.74%** | **4.52%** | **3.29%** | **3.24%** |
| Bovine collagen α1(I) P02453 (162–1217) | 1056 | 0 | 5 (0.47%) | 13 (1.23%) | 0 | 7 (0.66%) |
| Bovine collagen α2(I) P02465 (80–1117) | 1038 | 0 | 3 (0.29%) | 16 (1.54%) | 0 | 4 (0.39%) |
| **Collagen I (2α1 + α2)** | 3150 | **0** | **13 (0.41%)** | **42 (1.33%)** | **0** | **18 (0.57%)** |

Collagen I is 33.05% Gly and 21.90% Pro by residue count (Pro here includes residues later converted to Hyp), which fits the Xaa-Yaa-Gly framework: in the mature α1 chain, 339 of the 352 third positions are Gly.

For ovalbumin, UniProt records that the Gly at position 2 (the N-terminus of the mature chain) is N-acetylated, and that ovalbumin has one disulfide bond between Cys74 and Cys121. That leaves 4 of its 6 Cys residues as free thiols (UniProt Consortium, 2026; Huntington & Stein, 2001).

### 3.3. Where collagen's Trp and Cys are located

The mature collagen I chains have no Trp or Cys. The genes do. The full-length bovine COL1A1 sequence (1463 residues) has 6 Trp and 18 Cys; COL1A2 (1364 residues) has 5 Trp and 9 Cys. All of them lie outside the mature chain, in the signal peptide and the N- and C-terminal propeptides (Figure 2; UniProt Consortium, 2026). According to the UniProt annotation, these segments are cleaved off as collagen matures. Collagen in skin and bone, the raw material for gelatin, therefore no longer contains Trp or Cys.

![Positions of Trp (red triangles) and Cys (green triangles) along the full-length bovine type I collagen sequences](/vault-assets/bv-03-phan-tich-inh-tinh-amino-acid-va-prot-2-en-5591dbe2.webp)
*Figure 2. Positions of Trp (red triangles) and Cys (green triangles) along the full-length bovine type I collagen sequences. The light blue band marks the mature chain according to UniProt (P02453, P02465); no Trp or Cys falls inside it.*

### 3.4. Comparing the two samples

Egg white is richer than collagen in all five residues (Figure 3). Taking Tyr and Trp together, egg white has 3.68% versus 0.41% for collagen, roughly a ninefold difference by residue count.

![Mol% of Trp, Tyr, Phe, Cys and Met in egg white (weighted mean of four proteins) and bovine collagen I (2α1 + α2), calculated from UniProt mature chains](/vault-assets/bv-03-phan-tich-inh-tinh-amino-acid-va-prot-3-en-336d808a.webp)
*Figure 3. Mol% of Trp, Tyr, Phe, Cys and Met in egg white (weighted mean of four proteins) and bovine collagen I (2α1 + α2), calculated from UniProt mature chains. Symbols above the bars give the result of the corresponding test: ✓ positive, ✗ negative, ? not tested.*

In the lab, solutions are made up by weight, so comparing per gram of protein is closer to what happens in the tube. The mean residue mass calculated from sequence is about 110.5 Da for egg white and 89.7 Da for collagen I (a third of its residues are Gly). One gram of egg white protein contains about 0.33 mmol of Tyr plus Trp; one gram of collagen I contains about 0.046 mmol of Tyr, a difference of about sevenfold. A 1% gelatin solution (10 g/L) holds about 111 mM amino acid residues, of which Tyr is about 0.46 mM; because Hyp is heavier than Pro, the true value is slightly lower.

## 4. Discussion

### 4.1. Biuret: Cu²⁺ binds the nitrogen of the peptide bond

In strong alkali, the amide nitrogen of the peptide bond loses its proton and coordinates Cu²⁺, forming a violet complex with an absorption maximum around 540 nm. The reaction needs at least two peptide bonds, so free amino acids and dipeptides test negative (Phạm Thị Trân Châu & Trần Thị Áng, n.d.). Biuret (NH₂–CO–NH–CO–NH₂) has no peptide bond, but its two adjacent amide groups can clamp Cu²⁺, so it tests positive.

The biuret tube turned pinkish violet and the egg white tube bluish violet. One possible explanation is that the color of the Cu²⁺ complex shifts with the number of nitrogen atoms bound around the copper ion, and that this number may differ between the small biuret molecule and a long polypeptide chain (see the review by Sigel & Martin, 1982). For lab purposes, both shades read as positive. Cu²⁺ in alkali is also the reagent in Fehling's and Benedict's tests, but there it is reduced by sugars to Cu₂O (see [qualitative tests for monosaccharides](/en/blog/cac-phan-ung-dinh-tinh-monosaccharide/)). That reduction of Cu²⁺ to Cu⁺ turns out to be the key step in Lowry and BCA.

**From qualitative to quantitative.** Gornall and colleagues (1949) standardized the biuret reaction for serum protein. Lowry and colleagues (1951) added the Folin–Ciocalteu reagent after the biuret step. This reagent is reduced mainly by Tyr and Trp (Lowry et al., 1951; Noble & Bailey, 2009), which raises sensitivity but makes the color depend on the protein. At the same concentration, trypsin gives about 3 times as much Lowry color as gelatin (Phạm Thị Trân Châu & Trần Thị Áng, n.d.). Table 4 accounts for the gap: gelatin has almost no residues that can reduce the Folin reagent. Smith and colleagues (1985) replaced Folin with bicinchoninic acid (BCA), which forms an intense purple complex with Cu⁺, and showed that BCA tolerates nonionic detergents and buffer salts better than Lowry. The catch is that Cys, Trp, Tyr and the peptide bond itself all reduce Cu²⁺, and the total color is not a simple sum of the individual groups (Wiechelman et al., 1988). BCA therefore still depends on composition.

<div class="callout callout-warning">
<p class="callout-title">Choosing a protein standard</p>

Lowry and BCA measure functional groups, not protein mass directly. A gelatin-rich sample measured against a standard curve built from a protein rich in Tyr and Trp will read lower than it really is. The standard should have a composition close to the sample's.

</div>

### 4.2. Ninhydrin: Ruhemann's purple and the yellow of proline

Ninhydrin reacts with primary amino groups to form the purple pigment Ruhemann's purple; at pH 5.5, every primary amine, whether amino acid, peptide, protein or ammonia, gives this same pigment. Imino acids such as proline and pipecolic acid, whose nitrogen sits inside a ring, give a different pigment (Friedman, 2004). That is the bright yellow of the proline tube. By color alone, ninhydrin already sets proline apart from the other amino acids.

**Why egg white is only faintly purple.** An intact protein has very few primary amino groups. Each chain has a single N-terminus, and the N-terminus of ovalbumin, the protein that makes up more than half of egg white, is N-acetylated as well (UniProt Consortium, 2026; Huntington & Stein, 2001). The remaining amino groups are mostly the ε-amino groups of Lys, about 5.9% of residues, or one group per roughly 17 residues. The faint purple could therefore come from Lys, from free amino acids and from ammonia in the sample (Friedman, 2004); the dataset does not show how much each source contributes.

**The quantitative descendant.** Spackman, Stein and Moore (1958) built an automatic recording apparatus for amino acid chromatography. Amino acids were separated on an ion-exchange column and mixed with ninhydrin right after the column for color measurement. The amino acid analyzer was later built on this foundation.

### 4.3. Nitrous acid and the Van Slyke method

Nitrous acid reacts with aliphatic primary amino groups:

$$\text{R–NH}_2 + \text{HNO}_2 \rightarrow \text{R–OH} + \text{N}_2 + \text{H}_2\text{O}$$

Each amino group releases one molecule of N₂, and Van Slyke (1911) measured the volume of this gas to quantify amino nitrogen. At 20 °C, the α-amino groups of natural amino acids react completely within 5 minutes; the ε-amino group of lysine needs half an hour; ammonia needs 1.5–2 hours; urea needs 8 hours. Proline and hydroxyproline release no nitrogen (Van Slyke, 1911).

**Are the bubbles N₂ from glycine?** Possibly, but bubbles alone don't prove it. Van Slyke (1911) wrote that nitrous acid decomposes on its own in solution and produces nitric oxide (NO); his apparatus absorbed NO in alkaline permanganate before measuring the remaining N₂. He also noted that commercial sodium nitrite contains impurities that release traces of N₂ when acidified, for example 0.2 ml after 5 minutes and 0.5 ml after 2 hours, so each batch of reagent had to be corrected for. NO and N₂ are both colorless, so the bubbles in the glycine tube cannot exclude gas coming from the reagent itself. Two more tubes are needed:

1. A blank: NaNO₂ and acetic acid, with no amino acid. The bubbling in this tube is the background.
2. A proline tube: if proline bubbles about as much as the blank, only the extra bubbling in the glycine tube is N₂ from the amino group.

### 4.4. Xanthoproteic test: negative because of a threshold, not absence

With concentrated HNO₃, the aromatic residues Tyr, Trp and Phe form yellow derivatives that turn orange when alkali is added (Phạm Thị Trân Châu & Trần Thị Áng, n.d.). The color comes from nitration of the aromatic ring; the product from Tyr is 3-nitrotyrosine, with a characteristic absorption band at 428 nm (Bray & Clarke, 1995). By the rules of organic chemistry, the –OH group activates the ring, so Tyr should nitrate more easily than Phe, though there are no direct measurements under test-tube conditions.

**Answer to question 1.** Collagen I does have aromatic residues: Tyr 0.41% and Phe 1.33% (Table 4); it lacks only Trp. A 1% gelatin solution tests negative because it holds too few easily nitrated aromatic residues to show color, even though aromatic amino acids are present. Each gram of egg white protein has about 0.33 mmol of Tyr plus Trp, while each gram of gelatin has only about 0.046 mmol of Tyr. Since the xanthoproteic test has no standard detection threshold, the below-threshold claim is not yet a numerical comparison. A gelatin concentration series (1%, 5%, 10%) would settle it directly: if 10% gelatin turns yellow, the negative result at 1% really is a threshold effect.

### 4.5. Hopkins–Cole: no Trp, no violet ring

The reaction is named after Adamkiewicz, who described a violet color when protein meets acetic acid and concentrated H₂SO₄; Hopkins and Cole (1901a) showed that the color-producing agent was glyoxylic acid present as an impurity in the acetic acid. In concentrated acid, the indole ring of Trp condenses with glyoxylic acid and forms a violet ring at the interface with the denser H₂SO₄ layer below. Sucrose heated in concentrated H₂SO₄ is dehydrated to hydroxymethylfurfural, an aldehyde that also gives a colored ring with Trp (Phạm Thị Trân Châu & Trần Thị Áng, n.d.).

Mature collagen I chains contain 0 Trp. Here gelatin's negative result is fully consistent, and the threshold plays no role. The Trp in egg white (0.94%) comes mostly from ovotransferrin and lysozyme; lysozyme makes up only 3.5% of the protein but has 6 Trp in 129 residues, while ovomucoid has no Trp at all. Because Trp is an essential amino acid, gelatin also cannot serve as a dietary source of Trp.

### 4.6. Lead acetate: a test for the sulfur of cysteine

In boiling NaOH, disulfide bonds break down by β-elimination, producing persulfide that sits in equilibrium with HS⁻ ions (Florence, 1980; Nashef et al., 1977). Sulfide meets Pb²⁺ and forms a black precipitate:

$$\text{S}^{2-} + \text{Pb}^{2+} \rightarrow \text{PbS}\downarrow$$

The equation $\text{RSH} + 2\,\text{NaOH} \rightarrow \text{Na}_2\text{S} + \text{ROH} + \text{H}_2\text{O}$ is only a shorthand; the real pathway runs through β-elimination and persulfide.

**Answer to question 2.** Egg white is 3.29% Cys by residue count, with ovomucoid the richest at 9.68%, so the brownish-black precipitate is a consistent result. Ovalbumin has 6 Cys, only 2 of which form a disulfide; the other 4 are free thiols and also supply sulfide in hot alkali. Methionine is different. Its sulfur sits in a thioether group (–CH₂–S–CH₃), attached to the γ carbon rather than the β carbon as in cysteine, so the β-elimination route does not apply. Lab manuals usually list methionine as negative, but no study measuring this directly has turned up. The safest reading is to treat lead acetate as a test for Cys and cystine.

<div class="callout callout-note">
<p class="callout-title">Prediction for gelatin</p>

Mature collagen I chains have Cys = 0 and only 0.57% Met, so gelatin is predicted to test negative with lead acetate. If you can add only one tube to the next lab session, make it this one.

</div>

### 4.7. From six reactions to quantitative methods

**Table 5.** Qualitative reactions and their quantitative descendants

| Original reaction | Quantitative method | What is measured | Depends on composition |
|---|---|---|---|
| Biuret | Serum biuret (Gornall et al., 1949) | Cu²⁺–peptide bond complex, about 540 nm | mainly on the number of peptide bonds |
| Biuret + Folin | Lowry (Lowry et al., 1951) | reduced Folin reagent | yes: Tyr, Trp; trypsin ≈ 3 times gelatin |
| Biuret + BCA | BCA (Smith et al., 1985) | Cu⁺–BCA complex | yes: Cys, Trp, Tyr, peptide bonds (Wiechelman et al., 1988) |
| (no copper) | Bradford (1976) | Coomassie G-250 binding to protein | yes, with dye-specific interferences (Noble & Bailey, 2009) |
| Ninhydrin | Amino acid analyzer (Spackman et al., 1958) | each amino acid after ion-exchange chromatography | no, since each amino acid is measured separately |
| Nitrous acid | Van Slyke (1911) | volume of N₂ from primary amino groups | counts amino groups; proline and Hyp do not contribute |

No method is right for every sample (Noble & Bailey, 2009). Lowry and BCA are more sensitive than biuret partly because they rely on side chains, and for the same reason they are affected when the sample's composition differs from the standard's.

### 4.8. Limitations and how to redesign the lab session

The data are single observations without blanks. Composition is based on four proteins standing in for egg white and on bovine collagen standing in for gelatin. These approximations cannot reverse the results: the zero counts of Trp and Cys in mature collagen chains do not depend on post-translational modification, and every collagen has the Xaa-Yaa-Gly framework. But they keep the analysis qualitative. A redesigned lab session could answer all five questions with five changes:

1. Add a reagent blank for every test, especially nitrous acid.
2. Add a proline tube to the nitrous acid test as a negative control.
3. Run gelatin through all six tests, especially biuret (predicted positive) and lead acetate (predicted negative).
4. Use a concentration series for the xanthoproteic test to estimate the detection threshold.
5. Photograph the tubes against a white background with the same color scale, or measure absorbance if a spectrophotometer is available.

These six reactions have simulated versions in the [Virtual Lab](/projects/virtual-lab/) for practicing the procedures beforehand.

## 5. Conclusion

All ten observations agree with the composition calculated from UniProt, and none contradicts it. Gelatin is negative in Hopkins–Cole because mature collagen I chains have no Trp; the Trp and Cys encoded by the collagen genes sit only in the signal peptide and propeptides. In the xanthoproteic test, gelatin is negative because its aromatic residues are too few (Tyr 0.41%, Phe 1.33%), not absent. The lead acetate test detects the sulfur of cysteine and cystine; gelatin, with Cys = 0, is predicted to be negative.

When you use quantitative methods descended from color tests, pick a protein standard with a composition close to your sample, because Lowry and BCA also read functional groups. When you teach or run qualitative tests, add blanks and negative controls before drawing conclusions. And before explaining a negative tube, look up the protein's sequence in UniProt: a few lines of code like those in section 2.2 are enough to tell whether the group is absent or just scarce.

The next article in the series looks at the physical properties of proteins (precipitation, denaturation, isoelectric point) in [properties of proteins](/en/blog/xac-dinh-mot-so-tinh-chat-cua-protein/).

## Frequently asked questions

**Does gelatin contain tryptophan?** Mature type I collagen chains, the main source of gelatin, contain no Trp residues (UniProt P02453, P02465). Trp occurs only in the signal peptide and propeptides, segments removed during synthesis and before collagen fibrils form. That is why gelatin tests negative in the Hopkins–Cole reaction.

**Can the lead acetate test detect methionine?** The test relies on hot alkali releasing sulfide from cysteine and cystine. Methionine is a thioether and does not follow this pathway; lab manuals usually list it as negative, but this point should be treated as still needing confirmation.

## References

Abeyrathne, E. D. N. S., Lee, H. Y., & Ahn, D. U. (2013). Egg white proteins and their potential use in food processing or as nutraceutical and pharmaceutical agents—A review. *Poultry Science, 92*(12), 3292–3299. https://doi.org/10.3382/ps.2013-03391

Bradford, M. M. (1976). A rapid and sensitive method for the quantitation of microgram quantities of protein utilizing the principle of protein-dye binding. *Analytical Biochemistry, 72*(1–2), 248–254. https://doi.org/10.1016/0003-2697(76)90527-3

Bray, M. R., & Clarke, A. J. (1995). Identification of an essential tyrosyl residue in the binding site of *Schizophyllum commune* xylanase A. *Biochemistry, 34*(6), 2006–2014. https://doi.org/10.1021/bi00006a022

Florence, T. M. (1980). Degradation of protein disulphide bonds in dilute alkali. *Biochemical Journal, 189*(3), 507–520. https://doi.org/10.1042/bj1890507

Friedman, M. (2004). Applications of the ninhydrin reaction for analysis of amino acids, peptides, and proteins to agricultural and biomedical sciences. *Journal of Agricultural and Food Chemistry, 52*(3), 385–406. https://doi.org/10.1021/jf030490p

Gornall, A. G., Bardawill, C. J., & David, M. M. (1949). Determination of serum proteins by means of the biuret reaction. *Journal of Biological Chemistry, 177*(2), 751–766. https://doi.org/10.1016/S0021-9258(18)57021-6

Hopkins, F. G., & Cole, S. W. (1901a). On the proteid reaction of Adamkiewicz, with contributions to the chemistry of glyoxylic acid. *Proceedings of the Royal Society of London, 68*, 21–33. https://doi.org/10.1098/rspl.1901.0008

Hopkins, F. G., & Cole, S. W. (1901b). A contribution to the chemistry of proteids: Part I. A preliminary study of a hitherto undescribed product of tryptic digestion. *The Journal of Physiology, 27*(4–5), 418–428. https://doi.org/10.1113/jphysiol.1901.sp000880

Huntington, J. A., & Stein, P. E. (2001). Structure and properties of ovalbumin. *Journal of Chromatography B: Biomedical Sciences and Applications, 756*(1–2), 189–198. https://doi.org/10.1016/s0378-4347(01)00108-6

Lowry, O. H., Rosebrough, N. J., Farr, A. L., & Randall, R. J. (1951). Protein measurement with the Folin phenol reagent. *Journal of Biological Chemistry, 193*(1), 265–275. https://doi.org/10.1016/S0021-9258(19)52451-6

Nashef, A. S., Osuga, D. T., Lee, H. S., Ahmed, A. I., Whitaker, J. R., & Feeney, R. E. (1977). Effects of alkali on proteins. Disulfides and their products. *Journal of Agricultural and Food Chemistry, 25*(2), 245–251. https://doi.org/10.1021/jf60210a020

Noble, J. E., & Bailey, M. J. A. (2009). Quantitation of protein. *Methods in Enzymology, 463*, 73–95. https://doi.org/10.1016/S0076-6879(09)63008-1

Phạm Thị Trân Châu (Ed.), & Trần Thị Áng. (n.d.). *Hoá sinh học* [Biochemistry] (10th reprint). Vietnam Education Publishing House.

Ruhemann, S. (1910). CCXII.—Triketohydrindene hydrate. *Journal of the Chemical Society, Transactions, 97*, 2025–2031. https://doi.org/10.1039/ct9109702025

Shoulders, M. D., & Raines, R. T. (2009). Collagen structure and stability. *Annual Review of Biochemistry, 78*, 929–958. https://doi.org/10.1146/annurev.biochem.77.032207.120833

Sigel, H., & Martin, R. B. (1982). Coordinating properties of the amide bond. Stability and structure of metal ion complexes of peptides and related ligands. *Chemical Reviews, 82*(4), 385–426. https://doi.org/10.1021/cr00050a003

Smith, P. K., Krohn, R. I., Hermanson, G. T., Mallia, A. K., Gartner, F. H., Provenzano, M. D., Fujimoto, E. K., Goeke, N. M., Olson, B. J., & Klenk, D. C. (1985). Measurement of protein using bicinchoninic acid. *Analytical Biochemistry, 150*(1), 76–85. https://doi.org/10.1016/0003-2697(85)90442-7

Spackman, D. H., Stein, W. H., & Moore, S. (1958). Automatic recording apparatus for use in chromatography of amino acids. *Analytical Chemistry, 30*(7), 1190–1206. https://doi.org/10.1021/ac60139a006

UniProt Consortium. (2025). UniProt: The Universal Protein Knowledgebase in 2025. *Nucleic Acids Research, 53*(D1), D609–D617. https://doi.org/10.1093/nar/gkae1010

UniProt Consortium. (2026). *UniProtKB entries P01012 (v211), P02789 (v179), P01005 (v174), P00698 (v253), P02453 (v184), P02465 (v186)* [Data set]. Retrieved December 25, 2026, from https://rest.uniprot.org/uniprotkb/

Van Slyke, D. D. (1911). A method for quantitative determination of aliphatic amino groups. *Journal of Biological Chemistry, 9*(3), 185–204. https://doi.org/10.1016/S0021-9258(18)91459-6

Wiechelman, K. J., Braun, R. D., & Fitzpatrick, J. D. (1988). Investigation of the bicinchoninic acid protein assay: Identification of the groups responsible for color formation. *Analytical Biochemistry, 175*(1), 231–237. https://doi.org/10.1016/0003-2697(88)90383-1
