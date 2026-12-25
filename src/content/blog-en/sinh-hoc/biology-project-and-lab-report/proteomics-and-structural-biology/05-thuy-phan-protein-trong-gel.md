---
title: >-
  In-gel trypsin digestion: the chemistry of each step, from destaining to
  ZipTip
type: article
tags:
  - article
  - biology
  - proteomics
  - sample-preparation
  - mass-spectrometry
section: Sinh học
folder: Sinh học / Biology Project and Lab Report / Proteomics and Structural Biology
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Sinh học/BV - 05 - Thuỷ phân protein trong
  gel (EN).md
url: /en/blog/thuy-phan-protein-trong-gel-dien-di/
topic: biology
updated: '2026-12-25'
date: '2026-12-25'
status: draft
order: 5
lang: en
translationUrl: /blog/thuy-phan-protein-trong-gel-dien-di/
translationTitle: >-
  Thuỷ phân protein trong gel bằng trypsin: hoá học từng bước từ tẩy màu đến
  ZipTip
description: >-
  In-gel trypsin digestion step by step: destaining, DTT reduction,
  iodoacetamide alkylation (+57.021 Da per Cys), digestion, ZipTip C18 and
  troubleshooting.
isIndex: false
---
In-gel digestion is the series of steps that turns a protein spot or band in a polyacrylamide gel into a peptide mixture a mass spectrometer can measure: destain, shrink the gel, reduce with DTT, alkylate with iodoacetamide, digest with trypsin, then desalt on a C18 tip. After alkylation every cysteine is 57.021464 Da heavier, so the search software has to be told that carbamidomethyl cysteine is a fixed modification. The standard protocol of Shevchenko et al. (2006) identifies proteins from silver- or Coomassie-stained spots with sensitivity better than a few femtomoles, and the trypsin step can be cut to 30 minutes (Havliš et al., 2003). This guide is for students and technicians new to proteomics: the chemistry of each step, an in silico analysis of human albumin, and a troubleshooting table.

<div class="callout callout-note">
<p class="callout-title">Quick summary</p>

- The gel shrinks in acetonitrile, then swells in trypsin solution and pulls the enzyme inside.
- DTT opens disulfide bridges; iodoacetamide adds a carbamidomethyl group to cysteine, +57.021464 Da per Cys, set as fixed.
- Trypsin cleaves after K and R; the "no cleavage before P" rule is being revisited; searches usually allow 1 missed cleavage.
- ZipTip C18 is a reversed-phase microcolumn: acidify the sample below pH 4, wash off salt, elute peptides with acetonitrile.
- Keratin, trypsin peptides and odd modifications in a spectrum usually trace back to sample preparation.

</div>

## 1. What in-gel digestion is, and why the intact protein doesn't go into the instrument

Bottom-up proteomics identifies proteins through their peptides. The protein is cut into peptides, the mass spectrometer measures the peptides or their fragments, and software compares them with theoretical peptides generated from a sequence database. Most large-scale proteomics projects use trypsin to turn protein mixtures into peptide populations that are easier to analyze (Olsen et al., 2004).

A protein separated on a gel is trapped in the polyacrylamide network, so the cutting has to happen inside the gel piece; Shevchenko et al. (2006) call in-gel digestion a cornerstone of mass spectrometry–based proteomics. Rosenfeld et al. (1992) replaced lengthy washing, lyophilization and equilibration steps with a single 40-minute wash in 50% acetonitrile, 10 minutes of drying at room temperature, and rehydration of the gel in protease solution. Shevchenko et al. (1996) sequenced proteins from silver-stained gels by mass spectrometry; the optimized 2006 version works for both silver- and Coomassie-stained spots and couples to MALDI-MS or LC-MS/MS. Havliš et al. (2003) measured the reaction kinetics and brought trypsin digestion down to 30 minutes.

In plasma, protein concentrations span more than 10 orders of magnitude, from albumin down to the rarest proteins measured in the clinic (Anderson & Anderson, 2002). Albumin sits at the top of that range, which is why this article uses human albumin for the calculations in section 7. Figure 1 places digestion in the gel-based proteomics workflow.

```mermaid
flowchart TB
    A["2D gel: separation by pI and Mr"] --> B["Image analysis, spot picking"]
    B --> C["Spot excision, in-gel digestion"]
    C --> D["MALDI-TOF: peptide mass fingerprint"]
    C --> E["LC-MS/MS: peptide sequencing"]
```
*Figure 1. Where in-gel digestion sits in the gel-based proteomics workflow.*

The step before is [two-dimensional electrophoresis](/en/blog/dien-di-hai-chieu-2d-page/) and [2D gel image analysis](/en/blog/phan-tich-hinh-anh-ban-gel-dien-di-hai-chieu-su-dung-phan-mem-phoretix/); the step after is [MALDI-TOF and protein identification](/en/blog/phan-tich-khoi-pho-maldi-tof-ms-va-nhan-dang-protein-pmf/) or [liquid chromatography–mass spectrometry](/en/blog/sac-ky-long-khoi-pho-lc-ms-ms-va-nhan-dang-protein/). Each section below asks the same question: what does this step do to the protein molecule, and what does the spectrum look like when it goes wrong?

## 2. Workflow overview and solutions

The example protocol in this article has 10 steps for a Coomassie-stained plasma protein spot, grouped into four blocks (Figure 2). In Table 1, ABC is ammonium bicarbonate (NH4HCO3) and TFA is trifluoroacetic acid.

**Table 1.** Solutions in the example protocol

| Solution | Composition | Role |
|---|---|---|
| 1 | 50 mM ABC, 50% acetonitrile (ACN) | Coomassie destaining |
| 2 | 100% ACN | Dehydration, gel shrinking |
| 3 | 0.1% TFA | Equilibration and salt wash on ZipTip |
| 4 | 70% ACN in 0.1% TFA | ZipTip wetting, peptide elution |
| 5 | 25 mM ABC | Gel wash, trypsin buffer |
| DTT | 5 mM DTT in 25 mM ABC | Disulfide reduction |
| IAA | 55 mM iodoacetamide in 25 mM ABC | Cysteine alkylation |
| Trypsin | trypsin in 25 mM ABC | Digestion |

```mermaid
flowchart TB
    A["Block 1 (steps 1–3): excise spot, destain, shrink gel"] --> B["Block 2 (steps 4–7): reduce, alkylate, wash, shrink"]
    B --> C["Block 3 (step 8): swell in trypsin, incubate at 37 °C"]
    C --> D["Block 4 (steps 9–10): ZipTip C18, spot onto MALDI plate"]
```
*Figure 2. The four blocks of the 10-step protocol.*

Concentrations, temperatures and times differ between labs. Table 2 sets the example protocol next to the in-gel arm of Müller and Winter (2017), a systematic comparison of 13 reduction and alkylation conditions. The biggest differences are in reduction and peptide recovery.

**Table 2.** The example protocol and a published protocol

| Step | Example protocol | Müller & Winter (2017) |
|---|---|---|
| Reduction | 5 mM DTT, 15 min, room temperature | 20 mM DTT in 0.1 M NH4HCO3, 56 °C, 45 min |
| Alkylation | 55 mM IAA, 15 min, in the dark | 55 mM IAA, 23 °C, 30 min, in the dark |
| Digestion | trypsin in 25 mM ABC, 37 °C overnight (at least 60 min) | 1 µg trypsin in 0.1 M NH4HCO3, 37 °C overnight |
| Peptide recovery | supernatant goes straight onto ZipTip | three extractions: 0.1% TFA/50% ACN; 0.1 M NH4HCO3; 100% ACN |

## 3. Block 1: excision, destaining and shrinking

**Excision (step 1).** Cut the spot close to its edge with a scalpel or gel picker and put it in a microcentrifuge tube; for many bands, use a 96-well plate. Excess gel holds no protein but still soaks up reagents and enzyme, so a tight cut concentrates the enzyme where the protein is. Havliš et al. (2003) list the surface area of gel pieces among the factors affecting digestion yield, so a large spot should be cut into several small pieces before processing.

**Destaining (step 2).** Rinse the gel piece in 50 µl of water for 5 minutes, then shake it for 10 minutes in 50 µl of solution 1 (50 mM ABC/50% ACN); repeat until the spot is completely clear. With Coomassie Brilliant Blue G-250, the neutral form of the dye binds protein through hydrophobic interactions combined with heteropolar bonding to basic amino acids (Georgiou et al., 2008). Acetonitrile weakens the hydrophobic part, so the dye lets go of the protein and diffuses into solution. This isn't about looks. Rosenfeld et al. (1992) showed that dye, SDS and other material carried over from the gel interfere with digestion in Coomassie-stained gels, and that a 50% acetonitrile wash removes them.

**Shrinking (step 3).** 50 µl of 100% ACN for 5 minutes draws water out of the polyacrylamide network; the gel piece shrinks and turns opaque white, then air-dries for 15 minutes. Rosenfeld et al. (1992) describe the effect the whole protocol relies on: washing and drying sharply reduce gel volume, and when the gel reswells in protease solution it pulls the enzyme inside. The same shrink–swell cycle is used again before reduction, before alkylation and before adding trypsin, so each reagent gets drawn into the gel instead of only seeping in from the surface.

As for stains, colloidal Coomassie G-250 "blue silver" is more sensitive (Candiano et al., 2004), and silver staining also works with mass spectrometry (Shevchenko et al., 1996, 2006). Staining methods are covered in the [two-dimensional electrophoresis](/en/blog/dien-di-hai-chieu-2d-page/) article.

## 4. Block 2: reducing and alkylating cysteine

**Reduction (step 4).** Incubate in 50 µl of 5 mM DTT for 15 minutes at room temperature. DTT (dithiothreitol) has two thiol groups; it reduces the disulfide bridge between two cysteines to two free –SH groups, and the DTT itself closes into a ring as its oxidized form:

$$\text{Protein–S–S–Protein} + \text{DTT}_{\text{reduced}} \rightarrow 2\ \text{Protein–SH} + \text{DTT}_{\text{oxidized}}$$

Disulfide bonds are opened sometimes to improve digestion, and usually so they don't complicate analysis of the digest (Boja & Fales, 2001). After reduction, the gel is dried again with 100% ACN.

**Alkylation (step 5).** Incubate in 20 µl of 55 mM iodoacetamide (IAA) for 15 minutes in the dark. The thiol attacks the iodine-bearing carbon in a nucleophilic substitution, iodide leaves, and the cysteine picks up a –CH2–CONH2 group:

$$\text{Protein–SH} + \text{I–CH}_2\text{–CONH}_2 \rightarrow \text{Protein–S–CH}_2\text{–CONH}_2 + \text{HI}$$

Once the –SH is capped, it can't randomly re-form disulfide bonds (Boja & Fales, 2001). Unimod calls the product carbamidomethyl ("Iodoacetamide derivative"), with an added composition of H(3) C(2) N O and a monoisotopic mass of +57.021464 Da (Unimod, n.d.). You can check it from the isotopic masses of the atoms:

$$2 \times 12.000000 + 3 \times 1.007825 + 14.003074 + 15.994915 = 57.021464\ \text{Da}$$

**Fixed or variable modification.** When alkylation is close to complete, every Cys can be treated as carrying +57.021464 Da. So when searching with Mascot (Perkins et al., 1999) or similar software, Carbamidomethyl (C) is set as a fixed modification: the software adds 57.021464 Da to every Cys. A modification that may or may not be present, such as Oxidation (M), is set as variable: the software tries both forms. Human albumin has 35 Cys; in section 7, 18 of the 34 albumin peptides in the illustrative mass window contain Cys. Forget to set it, and each Cys shifts its peptide by 57.021 Da, so more than half of the usable peptides fail to match.

**Reagent ratios and working in the dark.** 50 µl of 5 mM DTT holds 250 nmol DTT, or 500 nmol of thiol groups; 20 µl of 55 mM IAA holds 1,100 nmol IAA, more than twice that number of thiols even if all the DTT were still in the gel. Excess IAA ensures complete alkylation, but it is also the source of the side reactions in section 8. Müller and Winter (2017) always alkylated in the dark to limit unwanted side reactions.

**Spots from 2D gels.** In two-dimensional electrophoresis, the IPG strip is equilibrated first in buffer with DTT and then in buffer with iodoacetamide; the iodoacetamide alkylates –SH groups and simplifies in-gel digestion for mass spectrometry (Görg et al., 2007). A spot cut from a 2D gel has therefore already been through one round of reduction and alkylation; the protocol keeps steps 4–5 so it also works for bands from one-dimensional SDS-PAGE.

**Wash and dry again (steps 6–7).** Wash the gel with 50 µl of 25 mM ABC, then shrink it with 100% ACN for 15 minutes, twice, until fully white; a vacuum concentrator (speed vac) can be used for drying. The wash removes excess IAA, a common practice with gel-separated proteins (Boja & Fales, 2001), and brings the gel back into trypsin buffer.

## 5. Block 3: trypsin

**The K/R rule.** Trypsin cleaves the peptide bond on the C-terminal side of lysine (K) and arginine (R). Using sub-ppm mass accuracy, Olsen et al. (2004) concluded that trypsin cleaves only after R and K. Peptides that break the tryptic rule appear only as protein C-terminal peptides, or as fragments of fully tryptic peptides at the N-terminal side of an internal proline. At low mass accuracy, many proteins get misidentified through non-tryptic peptides, so the authors recommend searching with strict trypsin specificity.

**Cleavage before proline.** The rule "no cleavage when K/R is directly followed by P", often called the Keil rule, was re-examined by Rodriguez et al. (2008) across 14.5 million MS/MS spectra. They found more cleavage before Pro than expected and suggested search algorithms accept those sites. Many peptide identification algorithms still use the rule as a filter (Rodriguez et al., 2008). When you search, know which rule your software applies.

**Missed cleavages.** A K/R site that trypsin fails to cut is a missed cleavage. Thiede et al. (2000) analyzed 104 in-gel digests and found that about 90% of peptides with missed cleavages fall into three groups: K/R followed by P; adjacent K/R, such as KK or RR; and K/R next to aspartic or glutamic acid. Siepen et al. (2007) note that search tools usually consider at most one missed cleavage. Each extra missed cleavage you allow multiplies the theoretical peptides: for albumin in section 7, 79 peptides with no missed cleavages become 157 when one is allowed.

**Cold first, then 37 °C (step 8).** Add 10 µl of trypsin solution to the dried gel and keep it on ice or at 4 °C for 15 minutes, then add 30 µl of 25 mM ABC, seal with parafilm and incubate at 37 °C overnight, for at least 60 minutes. At low temperature the reaction is slow while the gel has time to swell and pull the enzyme deep inside (Rosenfeld et al., 1992). Digestion doesn't have to run overnight: Havliš et al. (2003) studied the effects of temperature, enzyme concentration, time and gel piece surface area using ¹⁸O-labeled peptides, then proposed a 30-minute protocol with no loss in peptide yield or sensitivity compared with overnight digestion.

**Modified trypsin.** Trypsin is itself a protein with K and R, so in solution it cuts itself (autolysis). Rice et al. (1977) showed that reductive methylation leaves the activity of bovine trypsin almost unchanged but makes it autolyze less, because its lysines become dimethyllysine, which trypsin does not cleave. Even so, trypsin autolysis peptides remain familiar peaks in spectra (sections 7 and 8).

## 6. Block 4: desalting with ZipTip C18

The digest still contains ABC, salts and material from the gel. A ZipTip C18 is a pipette tip with a bed of reversed-phase C18 beads fixed at its end (Millipore, 2001). Peptides bind to C18 through hydrophobic interactions; salts and ABC don't bind and are washed away; raising the acetonitrile makes the solvent hydrophobic enough to pull the peptides off the beads. Figure 3 shows the five ZipTip steps in the example protocol.

```mermaid
flowchart TB
    A["1. Wet C18: 70% ACN/0.1% TFA, 3 times"] --> B["2. Equilibrate: 0.1% TFA, 3 times"]
    B --> C["3. Aspirate–dispense sample 15 times: peptides bind"]
    C --> D["4. Wash salt: 0.1% TFA, 7 times"]
    D --> E["5. Elute: 2 µl 70% ACN/0.1% TFA onto matrix-coated plate, 3 times"]
```
*Figure 3. The five ZipTip C18 steps in the example protocol.*

Step 1 is wetting: the C18 beads are hydrophobic and need organic solvent to soak in first, and if left dry they lose this solvent layer in less than a minute (Millipore, 2001). Only step 2 is equilibration, which brings the column to loading conditions. The manufacturer's guide wets with 50% ACN, equilibrates and washes with 0.1% TFA, and elutes with 0.1% TFA/50% ACN with or without MALDI matrix (Millipore, 2001). The example protocol uses 70% ACN for both wetting and elution.

The sample must be acidified with TFA to below pH 4, at a final TFA concentration of 0.1–1%; insufficient acidification is one reason peptides bind poorly, and the fix is to add a few microliters of 0.5–1% TFA (Millipore, 2001). The digest sits in ABC buffer, not in acid, so an acidification step needs to be added before loading. Because C18 beads dry out so quickly, keep the tip submerged in 0.1% TFA until just before loading the sample. The capacity of a ZipTip C18 is typically about 2.0 µg (Millipore, 2001); a very heavy spot, such as an albumin spot, can exceed it.

StageTips are a do-it-yourself version of the same principle: a small disk of C18 beads lodged in a pipette tip, with a capacity of 2–4 µg of digest and quantitative recovery of 5 fmol of BSA digest (Rappsilber et al., 2003); desalting and concentration take only about 5 minutes (Rappsilber et al., 2007). Rodzik et al. (2023) reported that using ZipTip raised sequence coverage after in-gel digestion from 49% to 60% for β-lactoglobulin and from 20% to 26% for β-casein.

The supernatant doesn't hold all the peptides. Rosenfeld et al. (1992) recovered peptides by passive elution; Müller and Winter (2017) added three extractions with 0.1% TFA/50% ACN, 0.1 M NH4HCO3 and 100% ACN (Table 2). If you pool the extracts with the supernatant, evaporate some of the acetonitrile and re-acidify before the ZipTip, because high organic solvent keeps peptides from binding to C18.

Step 10 spots 1 µl of a high-mass standard and 1 µl of a low-mass standard on the plate, covered with matrix, to calibrate the mass scale; see the [MALDI-TOF and protein identification](/en/blog/phan-tich-khoi-pho-maldi-tof-ms-va-nhan-dang-protein-pmf/) article.

## 7. In silico analysis: human albumin and porcine trypsin

This section is a theoretical calculation and says nothing about real digestion efficiency. Sequences come from UniProt: human albumin P02768, mature chain residues 25–609, 585 amino acids long (UniProt Consortium, n.d.-a); porcine trypsin P00761 (UniProt Consortium, n.d.-b). Assumptions: cleavage after K/R, no cleavage when the next residue is P, no missed cleavages, every Cys carries +57.021464 Da, and masses are monoisotopic [M+H]⁺.

The code below (Python standard library only) digests a stretch of the porcine trypsin sequence and computes [M+H]⁺ for each peptide.

```python
import re

# Monoisotopic residue masses of amino acids (Da)
MONO = {"G": 57.021464, "A": 71.037114, "S": 87.032028, "P": 97.052764,
        "V": 99.068414, "T": 101.047679, "C": 103.009185, "L": 113.084064,
        "I": 113.084064, "N": 114.042927, "D": 115.026943, "Q": 128.058578,
        "K": 128.094963, "E": 129.042593, "M": 131.040485, "H": 137.058912,
        "F": 147.068414, "R": 156.101111, "Y": 163.063329, "W": 186.079313}
WATER, PROTON, CAM = 18.010565, 1.007276, 57.021464   # CAM: carbamidomethyl on Cys

def trypsin_digest(seq):
    """Cleave after K/R, not when the next residue is P; no missed cleavages."""
    return [p for p in re.split(r"(?<=[KR])(?!P)", seq) if p]

def mh(pep):
    """Monoisotopic [M+H]+, every Cys carbamidomethylated (fixed modification)."""
    return sum(MONO[a] for a in pep) + pep.count("C") * CAM + WATER + PROTON

# A stretch of porcine trypsin (UniProt P00761, residues 54–133)
segment = ("IQVRLGEHNIDVLEGNEQFINAAKIITHPNFNGNTLDNDIMLIKLSSPATLNSR"
           "VATVSLPRSCAAAGTECLISGWGNTK")
for pep in trypsin_digest(segment):
    print(f"{pep:22s} {len(pep):3d} aa  [M+H]+ = {mh(pep):.4f}")
# IQVR                     4 aa  [M+H]+ = 515.3300
# LGEHNIDVLEGNEQFINAAK    20 aa  [M+H]+ = 2211.1040
# IITHPNFNGNTLDNDIMLIK    20 aa  [M+H]+ = 2283.1802
# LSSPATLNSR              10 aa  [M+H]+ = 1045.5636
# VATVSLPR                 8 aa  [M+H]+ = 842.5094
# SCAAAGTECLISGWGNTK      18 aa  [M+H]+ = 1882.8422
```

Two lines deserve attention: VATVSLPR (842.5094) and LGEHNIDVLEGNEQFINAAK (2211.1040), two autolysis peptides of porcine trypsin. Their masses can be calculated exactly from the sequence and they show up in almost every digest, so these two peaks are both noise and potential internal calibrants. The second snippet applies the same two functions to albumin, fetching the sequence directly from UniProt:

```python
import urllib.request

url = "https://rest.uniprot.org/uniprotkb/P02768.fasta"
fasta = urllib.request.urlopen(url).read().decode().splitlines()
albumin = "".join(fasta[1:])[24:609]          # mature chain, residues 25–609
peps = trypsin_digest(albumin)
usable = [p for p in peps if 800 <= mh(p) <= 3500]
print(len(albumin), albumin.count("C"), len(peps), len(usable))
# 585 35 79 34
print(sum("C" in p for p in usable))
# 18
```

The [M+H]⁺ window of 800–3500 was chosen to illustrate the measured range of a MALDI-TOF spectrum used for peptide mass fingerprinting; other instruments and methods will have other windows. Table 3 summarizes the results.

**Table 3.** Theoretical tryptic peptides of human albumin (no missed cleavages)

| Metric | Value |
|---|---|
| Mature chain / Cys count / K/R sites followed by P | 585 amino acids / 35 / 5 |
| Total peptides | 79 |
| Shorter than 6 amino acids / 6–20 / longer than 20 | 38 / 37 / 4 |
| Peptides with [M+H]⁺ in 800–3500 | 34 |
| Sequence coverage of those 34 peptides | 73.3% |
| Cys-containing peptides / of which in 800–3500 | 23 / 18 |
| Peptides when 1 missed cleavage is allowed | 157 |

![Lengths of the 79 theoretical tryptic peptides of human albumin](/vault-assets/bv-05-thuy-phan-protein-trong-gel-1-en-c126db0c.webp)
*Figure 4. Lengths of the 79 theoretical tryptic peptides of human albumin; dark blue: [M+H]⁺ within 800–3500 (computed from UniProt P02768).*

Almost half of the peptides (38/79) are shorter than 6 amino acids, and 14 of them have only one or two residues, such as K, R or FK; they are too light to measure and carry almost no identifying information. Length isn't the only criterion either: peptides of 6–7 residues can still fall below 800, while all four peptides longer than 20 residues (the longest has 27) stay under 3500. Even if every peptide in the window were measured, theoretical coverage would be only about 73%; peptides that ionize poorly push real coverage lower still.

![Theoretical tryptic peptides along the albumin chain, 35 Cys and 5 K/R–P sites (computed from UniProt P02768)](/vault-assets/bv-05-thuy-phan-protein-trong-gel-2-en-58a918a7.webp)
*Figure 5. Theoretical tryptic peptides along the albumin chain, 35 Cys and 5 K/R–P sites (computed from UniProt P02768).*

In Figure 5, Cys residues are scattered along the whole chain, many in adjacent pairs, as in ETYGEMADCCAK or CCTESLVNR. The five K/R–P sites also produce longer peptides than expected, for example LVRPEVDVMCTAFHDNEETFLK (22 residues), because the R before P is not cleaved. The nine adjacent K/R pairs in albumin are where missed cleavages are likely, according to Thiede et al. (2000).

## 8. Troubleshooting

Table 4 groups common problems as symptom, cause and prevention.

**Table 4.** Troubleshooting in-gel protein digestion

| Symptom | Common cause | Prevention |
|---|---|---|
| Keratin in the identification list | skin, hair, clothing of the person handling samples (Hodge et al., 2013) | gloves; laminar flow hood; keep tip boxes and reagent bottles closed; HPLC-grade chemicals |
| Peaks at 842.51 and 2211.10 in every spectrum | trypsin autolysis (section 7) | reductively methylated trypsin (Rice et al., 1977); use as internal calibrants |
| Cys-containing peptides don't match | Carbamidomethyl (C) not set (section 4) | set as fixed |
| +57.021 Da on peptides without Cys | excess IAA reacting with the N-terminus, K, H, D, E, S, T, Y (Boja & Fales, 2001; Unimod, n.d.) | wash the gel thoroughly after alkylation |
| Few Met-containing peptides | iodine-containing reagents alkylate Met (Müller & Winter, 2017) | consider acrylamide |
| Lys +114.0429 Da assigned as ubiquitination | two carbamidomethyl groups match the GlyGly composition (Nielsen et al., 2008) | treat GlyGly with caution when using IAA |
| Few peptides, sparse spectrum | gel not shrunk enough, residual dye or SDS (Rosenfeld et al., 1992) | destain fully, shrink the gel until fully white |
| Salty spectrum, poor peptide binding | sample not acidic enough, C18 dried out (Millipore, 2001) | acidify below pH 4; keep the tip submerged in 0.1% TFA |
| Hydrophobic peptides don't elute | binding too strongly to C18 (Millipore, 2001) | raise elution ACN to 75–90% |

**Keratin.** Hodge et al. (2013) drew on data from about 500 mass spectrometry runs and found that most contaminants came from the lab itself: from the people doing the work (keratin from skin and hair) or from reagents (such as trypsin). One lab once identified sheep keratin in its samples; the source was a wool sweater a member wore during a cold spell. Because protein contamination can't be eliminated entirely, the authors propose exclusion lists so the instrument skips known contaminant peptides. Keller et al. (2008) give a broader survey of interferences in mass spectrometry. If a plasma spot comes back as keratin, check sample preparation first; the [MALDI-TOF and protein identification](/en/blog/phan-tich-khoi-pho-maldi-tof-ms-va-nhan-dang-protein-pmf/) article discusses how to read a result like that.

**Overalkylation.** When excess IAA was left in during digestion, Boja and Fales (2001) found N-alkylation at peptide N-termini to be the rule rather than the exception, and also saw O-alkylation. Müller and Winter (2017) recorded off-target alkylation on 7 amino acid types and at the N-terminus with every reagent; in in-gel digests, iodine-containing reagents cut the number of Met-containing PSMs (peptide-spectrum matches) more than ninefold, because Met gets alkylated and then undergoes neutral loss during ionization or fragmentation.

**Two carbamidomethyl groups that look like GlyGly.** Nielsen et al. (2008) described an iodoacetamide-induced artifact that mimics ubiquitination. The arithmetic shows why: 2 × C2H3NO = C4H6N2O2, exactly the composition of the GlyGly remnant that ubiquitin leaves on lysine after trypsin digestion, so both modifications weigh 114.0429 Da (Unimod, n.d.). Your list of variable modifications should therefore reflect how the sample was prepared, not just the biological question.

## 9. Expected results, limitations and conclusions

The expected result of the protocol is qualitative: a desalted peptide mixture on the MALDI plate, with peptide peaks from the target protein plus trypsin autolysis peaks such as 842.51 and 2211.10. The sensitivity of "better than a few femtomoles of starting protein" belongs to the standard protocol in the hands of the group that developed it (Shevchenko et al., 2006); it is not a figure every lab can expect. The analysis in section 7 is only a theoretical limit and does not replace a measured spectrum.

Three points to remember:

1. Shrinking the gel and then letting it swell in reagent solution is how DTT, iodoacetamide and trypsin get inside it (Rosenfeld et al., 1992).
2. Each alkylated cysteine gains 57.021464 Da and is set as a fixed modification.
3. An unexpected peak in a spectrum is first of all a trace of sample preparation.

Read next: peptides from this step go into [liquid chromatography–mass spectrometry](/en/blog/sac-ky-long-khoi-pho-lc-ms-ms-va-nhan-dang-protein/) or [MALDI-TOF and peptide mass fingerprinting](/en/blog/phan-tich-khoi-pho-maldi-tof-ms-va-nhan-dang-protein-pmf/). Background on protein structure and databases is in [proteomics and protein structure](/en/blog/proteomics-va-cau-truc-protein/).

## Frequently asked questions

**Should Carbamidomethyl (C) be a fixed or variable modification?** Fixed, when the protein has been reduced with DTT and alkylated with iodoacetamide. The software will add 57.021464 Da to every Cys. Oxidation (M) is set as variable, because methionine may or may not be oxidized.

**Does trypsin digestion have to run overnight?** No. Havliš et al. (2003) proposed a 30-minute protocol with peptide yield and sensitivity no worse than overnight digestion. The 60-minute minimum in the example protocol is a safe margin for beginners.

## References

Anderson, N. L., & Anderson, N. G. (2002). The human plasma proteome: History, character, and diagnostic prospects. *Molecular & Cellular Proteomics, 1*(11), 845–867. https://doi.org/10.1074/mcp.R200007-MCP200

Boja, E. S., & Fales, H. M. (2001). Overalkylation of a protein digest with iodoacetamide. *Analytical Chemistry, 73*(15), 3576–3582. https://doi.org/10.1021/ac0103423

Candiano, G., Bruschi, M., Musante, L., Santucci, L., Ghiggeri, G. M., Carnemolla, B., Orecchia, P., Zardi, L., & Righetti, P. G. (2004). Blue silver: A very sensitive colloidal Coomassie G-250 staining for proteome analysis. *Electrophoresis, 25*(9), 1327–1333. https://doi.org/10.1002/elps.200305844

Georgiou, C. D., Grintzalis, K., Zervoudakis, G., & Papapostolou, I. (2008). Mechanism of Coomassie brilliant blue G-250 binding to proteins: A hydrophobic assay for nanogram quantities of proteins. *Analytical and Bioanalytical Chemistry, 391*(1), 391–403. https://doi.org/10.1007/s00216-008-1996-x

Görg, A., Klaus, A., Lück, C., Weiland, F., & Weiss, W. (2007). *Two-dimensional electrophoresis with immobilized pH gradients for proteome analysis: A laboratory manual*. Technische Universität München. https://web.archive.org/web/20210116143715/https://www.proteomik.wzw.tum.de/fileadmin/documents/2D_Manual-Gorg_2007-short.pdf

Havliš, J., Thomas, H., Šebela, M., & Shevchenko, A. (2003). Fast-response proteomics by accelerated in-gel digestion of proteins. *Analytical Chemistry, 75*(6), 1300–1306. https://doi.org/10.1021/ac026136s

Hodge, K., Ten Have, S., Hutton, L., & Lamond, A. I. (2013). Cleaning up the masses: Exclusion lists to reduce contamination with HPLC-MS/MS. *Journal of Proteomics, 88*, 92–103. https://doi.org/10.1016/j.jprot.2013.02.023

Keller, B. O., Sui, J., Young, A. B., & Whittal, R. M. (2008). Interferences and contaminants encountered in modern mass spectrometry. *Analytica Chimica Acta, 627*(1), 71–81. https://doi.org/10.1016/j.aca.2008.04.043

Millipore Corporation. (2001). *ZipTip pipette tips, Packard BioScience MultiPROBE II compatible: User guide for reversed-phase* (P36404). https://mmsf.ucsd.edu/_files/Zip-tips.pdf

Müller, T., & Winter, D. (2017). Systematic evaluation of protein reduction and alkylation reveals massive unspecific side effects by iodine-containing reagents. *Molecular & Cellular Proteomics, 16*(7), 1173–1187. https://doi.org/10.1074/mcp.M116.064048

Nielsen, M. L., Vermeulen, M., Bonaldi, T., Cox, J., Moroder, L., & Mann, M. (2008). Iodoacetamide-induced artifact mimics ubiquitination in mass spectrometry. *Nature Methods, 5*(6), 459–460. https://doi.org/10.1038/nmeth0608-459

Olsen, J. V., Ong, S.-E., & Mann, M. (2004). Trypsin cleaves exclusively C-terminal to arginine and lysine residues. *Molecular & Cellular Proteomics, 3*(6), 608–614. https://doi.org/10.1074/mcp.T400003-MCP200

Perkins, D. N., Pappin, D. J. C., Creasy, D. M., & Cottrell, J. S. (1999). Probability-based protein identification by searching sequence databases using mass spectrometry data. *Electrophoresis, 20*(18), 3551–3567. https://doi.org/10.1002/(SICI)1522-2683(19991201)20:18<3551::AID-ELPS3551>3.0.CO;2-2

Rappsilber, J., Ishihama, Y., & Mann, M. (2003). Stop and go extraction tips for matrix-assisted laser desorption/ionization, nanoelectrospray, and LC/MS sample pretreatment in proteomics. *Analytical Chemistry, 75*(3), 663–670. https://doi.org/10.1021/ac026117i

Rappsilber, J., Mann, M., & Ishihama, Y. (2007). Protocol for micro-purification, enrichment, pre-fractionation and storage of peptides for proteomics using StageTips. *Nature Protocols, 2*(8), 1896–1906. https://doi.org/10.1038/nprot.2007.261

Rice, R. H., Means, G. E., & Brown, W. D. (1977). Stabilization of bovine trypsin by reductive methylation. *Biochimica et Biophysica Acta (BBA) – Protein Structure, 492*(2), 316–321. https://doi.org/10.1016/0005-2795(77)90082-4

Rodriguez, J., Gupta, N., Smith, R. D., & Pevzner, P. A. (2008). Does trypsin cut before proline? *Journal of Proteome Research, 7*(1), 300–305. https://doi.org/10.1021/pr0705035

Rodzik, A., Railean, V., Pomastowski, P., Buszewski, B., & Szumski, M. (2023). Immobilized enzyme microreactors for analysis of tryptic peptides in β-casein and β-lactoglobulin. *Scientific Reports, 13*, Article 16551. https://doi.org/10.1038/s41598-023-43521-z

Rosenfeld, J., Capdevielle, J., Guillemot, J. C., & Ferrara, P. (1992). In-gel digestion of proteins for internal sequence analysis after one- or two-dimensional gel electrophoresis. *Analytical Biochemistry, 203*(1), 173–179. https://doi.org/10.1016/0003-2697(92)90061-B

Shevchenko, A., Tomas, H., Havliš, J., Olsen, J. V., & Mann, M. (2006). In-gel digestion for mass spectrometric characterization of proteins and proteomes. *Nature Protocols, 1*(6), 2856–2860. https://doi.org/10.1038/nprot.2006.468

Shevchenko, A., Wilm, M., Vorm, O., & Mann, M. (1996). Mass spectrometric sequencing of proteins from silver-stained polyacrylamide gels. *Analytical Chemistry, 68*(5), 850–858. https://doi.org/10.1021/ac950914h

Siepen, J. A., Keevil, E.-J., Knight, D., & Hubbard, S. J. (2007). Prediction of missed cleavage sites in tryptic peptides aids protein identification in proteomics. *Journal of Proteome Research, 6*(1), 399–408. https://doi.org/10.1021/pr060507u

Thiede, B., Lamer, S., Mattow, J., Siejak, F., Dimmler, C., Rudel, T., & Jungblut, P. R. (2000). Analysis of missed cleavage sites, tryptophan oxidation and N-terminal pyroglutamylation after in-gel tryptic digestion. *Rapid Communications in Mass Spectrometry, 14*(6), 496–502. https://doi.org/10.1002/(SICI)1097-0231(20000331)14:6<496::AID-RCM899>3.0.CO;2-1

UniProt Consortium. (n.d.-a). *Albumin, Homo sapiens (P02768, ALBU_HUMAN)*. UniProtKB. Retrieved December 25, 2026, from https://rest.uniprot.org/uniprotkb/P02768.fasta

UniProt Consortium. (n.d.-b). *Trypsin, Sus scrofa (P00761, TRYP_PIG)*. UniProtKB. Retrieved December 25, 2026, from https://rest.uniprot.org/uniprotkb/P00761.fasta

Unimod. (n.d.). *Unimod protein modifications for mass spectrometry: Carbamidomethyl (accession 4) and GlyGly*. Retrieved December 25, 2026, from https://www.unimod.org/xml/unimod.xml
