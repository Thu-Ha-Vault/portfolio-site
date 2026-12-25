---
title: 'PQM protease from Cupiennius salei venom: the cut that makes a toxin'
type: article
tags:
  - article
  - biology
  - enzymology
  - protease
  - venom
section: Sinh học
folder: Sinh học / Biology Project and Lab Report / Enzymology
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Sinh học/BV - 04 - Protease PQM từ nọc
  nhện Cupiennius salei (EN).md
url: >-
  /en/blog/identification-of-a-precursor-processing-protease-from-the-spider-cupiennius-sal/
topic: biology
updated: '2026-12-25'
date: '2026-12-25'
status: draft
order: 4
lang: en
translationUrl: >-
  /blog/identification-of-a-precursor-processing-protease-from-the-spider-cupiennius-sal/
translationTitle: 'PQM protease từ nọc nhện Cupiennius salei: bước cắt tạo ra độc tố'
description: >-
  The PQM protease of Cupiennius salei venom cuts after the Arg of the PQM motif
  to activate neurotoxins: structural, functional and purification evidence.
isIndex: false
---
The PQM protease is an S1A-family serine protease found in the venom of the spider *Cupiennius salei*. It cleaves C-terminal to the Arg of the processing quadruplet motif (PQM), turning an inactive neurotoxin precursor into an active toxin. The enzyme was purified in 2018 from 11.5 ml of crude venom, roughly 1150 milkings, to a final purification factor of 1097, and its concentration in venom is only 0.78 ± 0.2 µM, about a thousandfold lower than the main toxin CsTx-1 at 1.4–3.3 mM (Langenegger et al., 2018; Kuhn-Nentwig et al., 1994). Activity peaks at pH 6.0 and disappears entirely with 10 mM AEBSF, two facts that place the enzyme in the venom compartment and in the serine protease class. This review is written for students of enzymology, for people working on the molecular biology of venom, and for anyone producing recombinant peptides; it follows the chain of evidence from trace-level purification to bioinformatics, and points out where that chain is still open.

<div class="callout callout-note">
<p class="callout-title">Quick summary</p>

- Spider toxins are translated as three-part precursors: signal peptide, acidic propeptide, mature peptide. Only the final cut produces an active toxin.
- The PQM is the last four amino acids of the propeptide, with Arg at position −1 and at least one Glu at −2, −3 or −4; the iPQM has Arg at position 1 and a Glu among the next three residues.
- Identification rests on four layers of evidence: mass spectrometry (28 kDa, heterodimer), sequence (the His80/Asp130/Ser231 triad), inhibition (AEBSF) and substrate specificity.
- All functional evidence is in vitro on synthetic peptides. There is still no experimental structure, no recombinant enzyme and no kinetic constants.

</div>

## 1. Venom is a production line, not a bottle of chemicals

Spider venom is not a single poison. In the venom of *C. salei*, a Central American wandering spider kept and milked in laboratories for decades, mass spectrometry has detected at least 286 components, including 49 peptides sequenced for the first time and 30 peptides with an amidated C-terminus (Trachsel et al., 2012). Most of the toxic effect comes from disulfide-rich neurotoxins and from linear, positively charged cytolytic peptides. The boundary between the two groups is not sharp. CsTx-1, the main toxin of this species, both blocks L-type Ca²⁺ channels and lyses cell membranes through its cationic C-terminal tail (Kuhn-Nentwig et al., 2012).

What both groups share is that they are **not synthesized in an active form**. The ribosome makes a much longer chain: a signal peptide that directs it into the endoplasmic reticulum, a negatively charged propeptide, and only then the part that will become the toxin. For a toxin to exist, something has to cut (Kozlov et al., 2005; Kozlov & Grishin, 2007).

```mermaid
flowchart TB
    A["Venom gland mRNA"] --> B["Prepropeptide<br/>signal + acidic propeptide + peptide"]
    B -->|"signal peptidase"| C["Acidic propeptide<br/>+ mature peptide"]
    C -->|"PQM protease"| D["Mature peptide<br/>+ released propeptide"]
    D -->|"carboxypeptidase, PAM"| E["Active toxin"]
```

**Figure 1.** The route from mRNA to an active toxin. The step carried out by the PQM protease decides activity; the carboxypeptidase and C-terminal amidation steps finish the product.

The question of who does the cutting stayed open for more than ten years. The recognition motif was inferred from sequence data: the PQM was described in 2005 (Kozlov et al., 2005), and the iPQM was discussed in work published between 2007 and 2015 (Kozlov & Grishin, 2007; Dubovskii et al., 2015). But a motif inferred from sequence is not yet an enzyme. Through all those years, nobody had caught the protease that actually performs the cut in spider venom.

In 2018, Langenegger's group managed it, and the amount of starting material explains the long wait: 11.5 ml of crude venom, roughly 1150 milkings, for an enzyme whose estimated venom concentration is 0.78 ± 0.2 µM (Langenegger et al., 2018). The same venom contains CsTx-1 at 1.4–3.3 mM (Kuhn-Nentwig et al., 1994). That is about a thousandfold difference: the enzyme has to be separated from the very molecules it produces.

## 2. Precursor architecture: signal peptide, acidic propeptide, mature peptide

A spider toxin precursor has three blocks. The first is the signal peptide, removed by signal peptidase as soon as the chain enters the endoplasmic reticulum. The second is a propeptide rich in Asp and Glu, and therefore negatively charged. The third is the mature peptide, usually strongly cationic.

The coordinates of these blocks can be read directly from UniProt. CsTx-1 (P81694) is 122 amino acids long: signal peptide 1–20, propeptide 21–47, mature chain 48–121 with an amidated Lys121 and four intrachain disulfide bridges. CsTx-9 (P58604) is 115 amino acids long with the same layout: 1–20, 21–47, 48–115. The interesting case is CsTx-13 (P83919). A single precursor gives rise to **two chains**, the A chain at 48–81 and the B chain at 88–116, separated by an inter-chain propeptide at 82–87, with an amidated Thr116 and two interchain disulfide bridges holding the two pieces together (UniProtKB, entries P81694, P58604, P83919).

**Table 1.** Precursor architecture of three *C. salei* toxins, by UniProt coordinates

| Precursor | Length (aa) | Signal peptide | Propeptide | Mature chain | Features |
| --- | --- | --- | --- | --- | --- |
| CsTx-1 (P81694) | 122 | 1–20 | 21–47 | 48–121 | amidated Lys121; 4 intrachain disulfide bridges |
| CsTx-9 (P58604) | 115 | 1–20 | 21–47 | 48–115 | 4 intrachain disulfide bridges |
| CsTx-13 (P83919) | 117 | 1–20 | 21–47 | A: 48–81; B: 88–116 | inter-chain propeptide 82–87; amidated Thr116; 2 interchain disulfide bridges |

![Architecture of the three precursors, by UniProt coordinates](/vault-assets/bv-04-protease-pqm-tu-noc-nhen-cupiennius-s-1-en-2acb6ea6.webp)

**Figure 2.** Architecture of the three precursors, by UniProt coordinates. The red arrow marks the cleavage site C-terminal to the Arg of the PQM; in CsTx-13, the small red box between the two chains is the inter-chain propeptide at 82–87.

Why is the propeptide negatively charged? The usual hypothesis is charge neutralization: the mature peptide is strongly cationic, and if it were active inside the secretory cell, the venom gland itself would be damaged. That is a functional hypothesis, not an experimental result on spider precursors.

In mammals, the equivalent cut is made by the proprotein convertase family: nine secreted subtilisin/kexin-type serine proteases, seven of which (PC1, PC2, furin, PC4, PC5, PACE4, PC7) cleave after a single or paired basic residue, while SKI-1 and PCSK9 cleave at non-basic sites or act through other routes (Seidah & Prat, 2012). They work in the Golgi apparatus and in secretory vesicles. Spiders instead secrete a chymotrypsin-type serine protease straight into the venom and let it work there (Langenegger et al., 2018). The two systems converge on Arg as the cleavage marker but differ in enzyme family, compartment and pH (see section 5.2).

## 3. PQM and iPQM: a motif inferred from sequence

The **PQM (processing quadruplet motif)** is the last four amino acids of the propeptide, with **Arg at position −1** and at least one **Glu** at position −2, −3 or −4; the cut falls C-terminal to the Arg (Kozlov et al., 2005; Langenegger et al., 2018). The **iPQM (inverted PQM)** is the reversed form: **Arg at position 1** and at least one Glu among the next three amino acids. The iPQM occurs in cytolytic peptide precursors and in the linker between the two chains of heterodimeric toxins (Kozlov & Grishin, 2007; Dubovskii et al., 2015; Langenegger et al., 2018).

The three precursors in Table 1 show how concrete this motif is. The CsTx-1 propeptide ends in …FENE**QAR**, that of CsTx-9 in …LARE**QVR**, and that of CsTx-13 in …IAKE**QVR** (UniProtKB). The two most common PQMs in this species are **EQAR** and **EQVR**; according to Langenegger et al. (2018), they appear in roughly 85% of transcripts encoding neurotoxin precursors. In the paper that figure rests on an unpublished personal communication, so read it as an estimate rather than as peer-reviewed data.

The linker between the two CsTx-13 chains illustrates the iPQM: by UniProt coordinates, the inter-chain propeptide at 82–87 has the sequence **RSETAR**, with Arg at position 1 and Glu at position 3, which fits the iPQM definition exactly.

A methodological warning belongs here. Four amino acids are a weak signal: the rule "Arg at the end, Glu nearby" also matches positions that are never cut. Scanning the three precursor sequences from Table 1 with that exact rule shows the problem immediately:

```python
# Precursor sequences taken from UniProt (P81694, P58604, P83919)
PRE = {
    "CsTx-1 (P81694)": "MKVLIISAVLFITIFSNISAEIEDDFLEDESFEAEDIIPFFENEQARSCIPKHEECTNDKHNC"
                       "CRKGLFKLKCQCSTFDDESGQPTERCACGRPMGHQAIETGLNIFRGLFKGKKKNKKTKG",
    "CsTx-9 (P58604)": "MKVLVICAVLFLAIFSNSSAETEDDFLEDESFEADDVIPFLAREQVRKDDKNCIPKHHECTND"
                       "KKNCCKKGLTKMKCKCFTVADAKGATSERCACDSSLLQKFGFTGLHIIKGLF",
    "CsTx-13 (P83919)": "MKVLVIFAVLSLVIFSNCSAETDEDFFGEESFEADDIIPFIAKEQVRSDCTLRNHDCTDDRHS"
                        "CCRSKMFKDVCTCFYPSQRSETARAKKELCTCQQPKHLKYIEKGLQKAKDYATG",
}

def pqm_sites(seq):
    """Positions of Arg with at least one Glu in the three preceding residues (PQM rule)."""
    return [i + 1 for i, aa in enumerate(seq) if aa == "R" and "E" in seq[max(0, i - 3):i]]

for name, seq in PRE.items():
    print(f"{name:18s} {len(seq):3d} aa | Arg: {seq.count('R')} | PQM rule matches: {pqm_sites(seq)}")
```

```text
CsTx-1 (P81694)    122 aa | Arg: 5 | PQM rule matches: [47, 88]
CsTx-9 (P58604)    115 aa | Arg: 3 | PQM rule matches: [47, 92]
CsTx-13 (P83919)   117 aa | Arg: 6 | PQM rule matches: [47, 87]
```

Position 47 is the real cleavage site in all three precursors, and in CsTx-13 position 87 is a real processing boundary as well, at the end of the inter-chain propeptide. But position 88 in CsTx-1 and position 92 in CsTx-9 sit in the middle of the mature chain, in a region locked down by disulfide bridges, with no sign that they are ever cut. Even in three short sequences, a third of the motif matches are false positives. What separates a real cleavage site from one that merely looks right is its position in the precursor, the folding state, and the accessibility of the polypeptide chain.

A motif like this only becomes trustworthy with two further things: conservation across many species at the same functional position, and a specific enzyme that recognizes it. The first condition was already met. In Australian funnel-web spiders, the signal peptide and the protease recognition site at the propeptide–mature peptide boundary are conserved while the rest of the toxin superfamily diversifies rapidly (Pineda et al., 2014). The second condition is what the 2018 work supplied.

## 4. The enzyme: structural evidence

**Mass and oligomeric state.** The final fraction gave a single band slightly below 30 kDa on SDS-PAGE and a mass of 28 kDa by MALDI-TOF-MS, with no contaminants detected by either method (Langenegger et al., 2018) (→ [MALDI-TOF MS](/en/blog/phan-tich-khoi-pho-maldi-tof-ms-va-nhan-dang-protein-pmf/)).

**Heterodimer.** LC-MS on the reduced and alkylated protein resolved two chains. The light chain has a monoisotopic mass of 1621.935 Da in its carboxyamidomethylated Cys form, matching the theoretical 1621.934 Da; it is C-terminally amidated and linked to the heavy chain by **one** disulfide bridge (Langenegger et al., 2018) (→ [LC-MS/MS](/en/blog/sac-ky-long-khoi-pho-lc-ms-ms-va-nhan-dang-protein/), [in-gel protein digestion](/en/blog/thuy-phan-protein-trong-gel-dien-di/)).

**From cDNA.** An 840 bp open reading frame encodes the signal peptide Met1–Gly18, the light chain Lys19–Gln33, a Gly34–Arg35 spacer and the heavy chain Ile36–Thr280. The venom gland transcriptome yields two isoforms: VSP1_a1 at about 90% of reads and VSP1_a2 at about 10%, differing at F98Y and D176N, both confirmed at the protein level, plus an isobaric I100L change that mass spectrometry cannot distinguish (Langenegger et al., 2018).

**The precursor-processing enzyme is itself a processed precursor.** From these coordinates, the authors propose the following maturation model: the single-chain precursor is cleaved after Arg35, Arg35 is removed by an exopeptidase, and then PAM (peptidylglycine α-amidating monooxygenase) uses Gly34 as the amide donor to amidate Gln33 (Langenegger et al., 2018). This is a **model inferred from the product**, not a reaction sequence reconstituted in vitro.

```mermaid
flowchart TB
    A["280-residue precursor<br/>Met1–Thr280"] -->|"signal peptidase"| B["Lys19–Thr280"]
    B -->|"cleavage after Arg35"| C["Light chain Lys19–Arg35<br/>+ heavy chain Ile36–Thr280"]
    C -->|"exopeptidase removes Arg35"| D["Light chain Lys19–Gly34"]
    D -->|"PAM amidates Gln33"| E["Active heterodimer<br/>joined by one disulfide bridge"]
```

**Figure 3.** The maturation model for the PQM protease itself, after Langenegger et al. (2018). The model was proposed from the mass and sequence of the final product and has not been demonstrated directly.

**Classification.** Sequence-based functional analysis places the enzyme in peptidase subfamily **S1A**, with the catalytic triad His80, Asp130, Ser231 and the substrate-binding sites Asp225, Ala251, Gly253 (Langenegger et al., 2018). In MEROPS, S1A sits within family S1 of clan PA, the chymotrypsin group (Rawlings et al., 2018). One note on how independent this evidence is: the tool the authors used for the functional analysis step was InterPro (Finn et al., 2017). Querying InterPro again returns exactly those entries, from the trypsin domain IPR001254, subfamily IPR001314, clan IPR009003 and active site IPR018114 to Pfam PF00089, but that reproduces the original annotation rather than confirming it independently. Independent confirmation comes from chemistry: the inhibitors in section 5.2.

**One terminological tangle worth untying.** The paper calls the enzyme "chymotrypsin-like," yet it cuts after Arg, which is trypsin-like specificity. The two phrases describe different things: the chymotrypsin fold is the shared architecture of the whole S1 family, while trypsin-like specificity refers to an S1 pocket that prefers a basic residue at P1 (Hedstrom, 2002). An enzyme can have the chymotrypsin fold and trypsin specificity at the same time.

**Table 2.** Database identifiers for the proteins discussed here

| Protein | UniProt | Species | Length (aa) | EC | Notes |
| --- | --- | --- | --- | --- | --- |
| Venom serine protease 1 (PQM protease) isoform b2 | A0A4Y5UGE2 | *C. salei* | 281 | — | TrEMBL entry, not manually curated; 281 aa, while the numbering in Langenegger et al. (2018) ends at Thr280; EMBL MH766622 (Kuhn-Nentwig et al., 2019) |
| Toxin CSTX-1 | P81694 | *C. salei* | 122 | — | PQM is EQAR |
| Toxin CSTX-9 | P58604 | *C. salei* | 115 | — | PQM is EQVR |
| Neurotoxic enhancer CSTX-13 | P83919 | *C. salei* | 117 | — | two chains; iPQM at 82–87 |
| U21-ctenitoxin-Pn1a (proteinase PN47) | P84033 | *Phoneutria nigriventer* | 245 | 3.4.21.- | family S1; hydrolyzes gelatin |
| Omega-agatoxin-1A | P15969 | *Agelenopsis aperta* | 112 | — | heterodimer joined by one disulfide bridge |
| Venom peptide isomerase, light chain | Q9TWH3 | *A. aperta* | 18 | 5.1.1.16 | heterodimer |
| Venom peptide isomerase, heavy chain | Q9TXD8 | *A. aperta* | 243 | 5.1.1.16 | family S1 |

## 5. The enzyme: functional evidence

### 5.1. Measuring activity by FRET: the substrate has to be the real one

Assay design decides the value of the whole study. Track a purification with a generic substrate such as casein and what you end up holding is "some protease." The authors did the opposite: the substrate *is* the real cleavage site, flanked by the FRET pair DABCYL (quencher) and EDANS (fluorophore), giving `DABCYL-PFFENEQARKDDKN-Glu(EDANS)-NH₂` for the PQM and `DABCYL-FYPSQRSETD-Glu(EDANS)-NH₂` for the iPQM (Langenegger et al., 2018). The PQM substrate joins the **PQM of CsTx-1** to the **N-terminus of the mature region of CsTx-9**, because the mature part of CsTx-1 has a free cysteine near its N-terminus that could interfere.

There are **two** different assays here, and they are easy to conflate. The purification-tracking assay: 1.2 µg of substrate in 130 µl of 200 mM NH₄OAc buffer at pH 6.0 with 100 mM KCl and 1 mM CaCl₂, plus 20 µl of the fraction; incubation for 30–120 minutes at room temperature; endpoint fluorescence read at 25 °C with 340/30 nm and 485/20 nm filters; activity expressed as the percentage of substrate cleaved relative to a negative control (buffer) and a positive control (1 µg trypsin). The characterization assay differs: 55 ng of enzyme is preincubated for 15 minutes at 37 °C, then PQM substrate is added to 5 µM and the fluorescence kinetics are followed (Langenegger et al., 2018).

Activity here is a rate per µl of venom equivalent (mol·l⁻¹·s⁻¹ per µl of venom), not units or katals. That choice makes sense when the substrate is an expensive synthetic peptide, but it leaves the numbers not directly comparable with other literature (→ [lipase activity with p-NPP](/en/blog/hoat-do-enzyme/)).

### 5.2. Enzyme properties: pH, cations, inhibitors

A pH survey from 3.5 to 8.5 in 0.5 steps gave an optimum at **pH 6.0**, with no activity at pH ≤ 4 or ≥ 8 (Langenegger et al., 2018). As the authors describe it, pH 6.0 is also the pH of the venom itself: the enzyme is tuned to work in the venom compartment rather than inside the cell.

The divalent cations Co²⁺, Mn²⁺, Mg²⁺, Ni²⁺ and Ca²⁺ at 5 mM had no appreciable effect; 5 mM Zn²⁺ alone reduced activity fivefold. Monovalent cations, tested at 0.2 M as acetate salts, had no effect (Langenegger et al., 2018). Zn²⁺ inhibition of serine proteases is a known phenomenon, usually from metal binding to the catalytic His; but 5 mM is far above physiological levels, so this is a chemical experiment rather than a physiological statement.

Two inhibitors give a clear answer. 10 mM EDTA reduced activity only slightly, so the enzyme is not a metalloprotease. 10 mM AEBSF **abolished** activity completely, exactly as expected for a serine protease whose catalytic Ser becomes sulfonylated (Langenegger et al., 2018; Hedstrom, 2002). This is a piece of chemical evidence independent of the sequence annotation in section 4.

### 5.3. Substrate specificity: the strongest piece of evidence

Incubating the enzyme overnight with synthetic peptides that mimic the real cleavage sites, then analyzing the products by LC-MS, gives the most direct result. With the PQMs of CsTx-1 (EQAR) and CsTx-9 (EQVR), the enzyme cleaves specifically C-terminal to the Arg of the motif (Langenegger et al., 2018).

![The two FRET substrates and their cleavage sites](/vault-assets/bv-04-protease-pqm-tu-noc-nhen-cupiennius-s-2-en-adc53b8f.webp)

**Figure 4.** The two FRET substrates and their cleavage sites. The yellow box is the motif; the blue box is the part corresponding to the mature peptide. Drawn from the substrate sequences given in the methods of Langenegger et al. (2018).

With heterodimeric precursors the enzyme cuts twice: after the PQM and after the Arg at position 6 of the iPQM. The examples examined are CsTx-13, ω-agatoxin-1A of *A. aperta*, which UniProt confirms as a two-chain heterodimer joined by one disulfide bridge (entry P15969), and CsTx-40, a **putative** heterodimer reported in the paper on the basis of an unpublished personal communication. The C-terminus of the mature α chain reaches only to position 5, so one Arg is left over after cleavage and a **carboxypeptidase** must remove it (Langenegger et al., 2018). That carboxypeptidase is an inference from the product; the enzyme itself has not been isolated.

A negative result also carries information: the iPQM sitting close to the PQM in the CsTx-9 mimicking substrate was **not** cleaved. The authors' hypothesis is that the spacing is too short, three amino acids against four or five in heterodimeric precursors, which blocks recognition (Langenegger et al., 2018). If that holds, the enzyme has a spatial requirement on top of the sequence requirement, but it remains a hypothesis.

The clearest limit of this section: the differing cleavage efficiencies between sites are inferred from chromatographic peak height ratios, and the paper **does not measure kinetic constants**, k_cat and K_M, for the individual substrates. Without those two numbers, no site can be called a better substrate than another.

## 6. Rereading the purification table: where the numbers disagree

The protocol has three chromatographic steps: gel filtration on Superdex 75 HR in 100 mM NH₄OAc pH 5.0; cation exchange on MiniS PE with a 0–0.65 M NaCl gradient; and RP-HPLC on Nucleosil 300-5 C4 with a 0–60% acetonitrile gradient in TFA. The figures are means of two independent purifications, each from 3 ml of venom (Langenegger et al., 2018).

**Table 3.** The purification table of Langenegger et al. (2018), with two recalculated recovery columns

| Step | Total activity (×10⁻¹⁰ mol·l⁻¹·s⁻¹ per µl venom) | Protein (µg per µl venom) | Specific activity (×10⁻¹² mol·l⁻¹·s⁻¹·µg⁻¹) | Purification (fold) | Recovery vs. previous step | Cumulative recovery |
| --- | --- | --- | --- | --- | --- | --- |
| Crude venom | 5.93 ± 1.40 | 101.750 ± 6.124 | 5.8 ± 1.7 | 1 | — | 100% |
| SEC | 5.26 ± 0.53 | 3.581 ± 0.110 | 146.8 ± 19.2 | 25 | 88.7% | 88.7% |
| CEX | 0.85 ± 0.14 | 0.053 ± 0.009 | 1601.7 ± 527.8 | 276 | 16.2% | 14.3% |
| RP-HPLC | 1.40 ± 0.16 | 0.022 ± 0.006 | 6364.3 ± 2305.6 | 1097 | 164.7% | 23.6% |

The first four columns are the original data; the last two are secondary calculations from the total activity column.

```python
import pandas as pd

# Data from Table 1 of Langenegger et al. (2018): means of two independent purifications
t = pd.DataFrame({
    "step": ["Crude venom", "SEC", "CEX", "RP-HPLC"],
    "total_activity": [5.93, 5.26, 0.85, 1.40],  # ×10⁻¹⁰ mol·l⁻¹·s⁻¹ per µl venom
    "protein": [101.750, 3.581, 0.053, 0.022],   # µg per µl venom
})
t["specific_activity"] = t.total_activity * 100 / t.protein          # ×10⁻¹² mol·l⁻¹·s⁻¹·µg⁻¹
t["fold"] = t.specific_activity / t.specific_activity.iloc[0]        # purification factor
t["recovery_prev_step"] = t.total_activity / t.total_activity.shift(1) * 100   # %
t["recovery_cumulative"] = t.total_activity / t.total_activity.iloc[0] * 100   # %
print(t.round({"total_activity": 2, "protein": 3, "specific_activity": 1,
               "fold": 0, "recovery_prev_step": 1, "recovery_cumulative": 1})
       .to_string(index=False, na_rep="—"))
```

```text
       step  total_activity  protein  specific_activity   fold  recovery_prev_step  recovery_cumulative
Crude venom            5.93  101.750                5.8    1.0                   —                100.0
        SEC            5.26    3.581              146.9   25.0                88.7                 88.7
        CEX            0.85    0.053             1603.8  275.0                16.2                 14.3
    RP-HPLC            1.40    0.022             6363.6 1092.0               164.7                 23.6
```

The recalculated specific activity and purification columns match the original table within rounding error: 6363.6 against 6364.3, and 1092 against 1097 (the paper calculates from unrounded values). The purification column is internally consistent.

The column worth pausing on is recovery. Read cumulatively, the final number is 1.40/5.93 = 23.6%, arithmetically correct but a **start-to-finish ratio** rather than a monotonic recovery curve. Read step by step, the picture is clearer: SEC retains 88.7%, CEX leaves only 16.2%, and RP-HPLC gives 164.7%. Activity **increases** across a purification step, which cannot happen if each step only loses material.

There are at least three explanations, and the available data rule out none of them:

1. An endogenous inhibitor travels with the enzyme through CEX and is removed at RP-HPLC.
2. Variation between the two independent purifications: the SD of the CEX step is ±0.14 on a value of 0.85.
3. Error in measuring the percentage of substrate cleaved when the amount of enzyme per well changes sharply.

The paper does discuss the **loss** of activity at the CEX step and raises two possibilities, enzyme damage lowering specific activity or material lost during purification, but it does not comment on the activity rising again at the RP-HPLC step. That is a gap in interpretation, not a contradiction with the paper.

![Remaining protein and specific activity across the four points of the protocol, on a log scale](/vault-assets/bv-04-protease-pqm-tu-noc-nhen-cupiennius-s-3-en-78e49783.webp)

**Figure 5.** Remaining protein and specific activity across the four points of the protocol, on a log scale. Data from Table 1 of Langenegger et al. (2018).

The units of the table deserve attention too: every quantity is normalized per **µl of input venom**, not per fraction volume. That allows comparisons between steps within the same batch, but it differs from the familiar U/mg style of reporting (→ [lipase activity with p-NPP](/en/blog/hoat-do-enzyme/), [purifying a protease from spider venom](/en/blog/tinh-sach-enzyme/)).

The last number in this section explains why the protocol is so demanding. The enzyme concentration in venom, calculated from amino acid analysis, is 0.78 ± 0.2 µM and may be underestimated because of losses during purification (Langenegger et al., 2018). In the same venom, hyaluronidase is present at 1.3–9.3 µM (Biner et al., 2015) and CsTx-1 at 1.4–3.3 mM (Kuhn-Nentwig et al., 1994).

## 7. The evolutionary angle: the enzyme is more conserved than the toxin

Searching venom gland cDNA libraries from other species, the authors found PQM protease homologs in **18 species from nine spider families** within the RTA clade, with 59–98% amino acid identity. That family count assumes *Cupiennius* is not a ctenid, a point the phylogeny paragraph below returns to. Every sequence retains the catalytic triad, the substrate-binding sites, the cysteine pattern and the Arg35–Val37 residues at the cleavage site that creates the heterodimer (Langenegger et al., 2018; alignment in Fig. S19).

**U21-ctenitoxin-Pn1a** of *Phoneutria nigriventer* (UniProt P84033, 245 amino acids, EC 3.4.21.-, also known as proteinase PN47) is 76% identical. It hydrolyzes gelatin and succinyl casein, is secreted from the venom gland, and is classified in peptidase family S1 (UniProtKB; Richardson et al., 2006). It was originally described as a monomeric enzyme, yet the congeneric *Phoneutria fera* has all the structural features needed to form a heterodimer and is 95% identical to P84033 (Langenegger et al., 2018). That discrepancy is still unresolved.

The **peptide isomerase** of *Agelenopsis aperta* (Q9TWH3, light chain of 18 amino acids, and Q9TXD8, heavy chain of 243 amino acids, EC 5.1.1.16) is 56% identical, but the similarities matter more than the number: the same disulfide pattern and the same residues at the predicted active site (Langenegger et al., 2018). This enzyme was isolated and described in 1995 (Shikata et al., 1995); its substrate specificity and two-base epimerization mechanism were investigated afterward (Heck et al., 1996).

**Table 4.** Three related enzymes in peptidase family S1

| Enzyme | UniProt | Chains | EC | Identity with the PQM protease | Functional status |
| --- | --- | --- | --- | --- | --- |
| PQM protease | A0A4Y5UGE2 | 2 (light + heavy) | — | — | cleaves after the Arg of the PQM, shown in vitro |
| U21-ctenitoxin-Pn1a | P84033 | 1 as originally described | 3.4.21.- | 76% | hydrolyzes gelatin and succinyl casein; natural substrate unknown |
| Peptide isomerase | Q9TWH3 + Q9TXD8 | 2 | 5.1.1.16 | 56% | isomerase by annotation; protease under an alternative hypothesis |

That second pair leads into the most contentious part. Langenegger et al. (2018) suggest that the **single-step** purification used in the original 1995 report may not have brought the enzyme to homogeneity, so the observed isomerase activity could come from a contaminating isomerase while the S1A protein itself could be a protease. They cite a precedent: Tex31 from the cone snail *Conus textile* was first described as a conotoxin precursor-processing protease (Milne et al., 2003), and was later shown to owe that proteolytic activity to an unidentified contaminating protease rather than to Tex31 itself (Qian et al., 2008).

This is a hypothesis, no experiment has tested it, and UniProt still annotates Q9TXD8 as an isomerase with EC 5.1.1.16. The lesson is not which side is right; it is the standard of proof. A trace-level foreign activity is enough to create an enzyme that does not exist.

A maximum likelihood tree built from the PQM protease sequences with 1000 bootstrap replicates gives a topology consistent with recent taxonomic work; notably, the two *Cupiennius* species separate from Ctenidae, the family they are currently assigned to, and group closer to Lycosidae and Pisauridae (Langenegger et al., 2018, Fig. 7). If other molecular markers confirm this, venom enzyme sequences may carry taxonomic information.

Put the pieces together and the evolutionary argument takes shape. In Australian funnel-web spiders, the toxin superfamily diversifies quickly through gene duplication: ω-hexatoxins are under episodic positive selection, κ-hexatoxins under negative selection, while the signal peptide and the protease recognition site stay conserved (Pineda et al., 2014). The PQM protease data supply the other half of the picture: the enzyme that reads the motif is conserved too, 59–98% across nine families. What selection preserves is the **interface between enzyme and motif**. A single enzyme has to serve an entire combinatorial peptide library, so changing either the enzyme or the motif breaks the whole library at once.

The data for checking any of this are public: nucleotide sequences at GenBank MF537412–MF537430, proteomics at ProteomeXchange PXD007126 (Langenegger et al., 2018), and a "PQM protease" query on UniProtKB on November 12, 2026 returns seven entries, six of them 280 amino acids long and from six different spider species.

## 8. Applications: a scalpel for recombinant peptides?

Producing recombinant toxin peptides always runs into the same problem: the fusion tag has to come off without touching the peptide. The usual tools, trypsin, enterokinase, TEV protease and thrombin, are either insufficiently specific or leave extra residues at the N-terminus; with disulfide-rich peptides, every extra residue can affect folding (Klint et al., 2013).

The PQM protease is appealing for three reasons. It recognizes a four-residue motif in an acidic context rather than a single basic residue. It works at pH 6.0, gentler than many alternative protocols. And most importantly, its specificity matches the natural precursor architecture of spider toxins, so the natural sequence itself can serve as the cleavage site instead of an artificial linker.

The application context already exists. Spider venom peptides are being pursued as bioinsecticides and as pharmacological tools because of their protease stability and their selectivity for insect ion channels (King & Hardy, 2013), and periplasmic expression in *E. coli* has been optimized for 2–8 kDa peptides with 2–6 disulfide bridges (Klint et al., 2013). The PQM protease would sit at the last step of that pipeline.

Four things are still missing before it can be used:

1. **An active recombinant enzyme.** None exists yet. And according to the model in section 4, the enzyme needs one cleavage step and one PAM-dependent amidation step to mature, so expression in *E. coli* is far from straightforward.
2. **Kinetic data**, k_cat/K_M across a substrate series, together with a specificity map from P4 to P1′.
3. **Off-target data**: whether the enzyme makes unwanted cuts inside a fusion protein, especially at Arg residues preceded by Glu.
4. **A matching carboxypeptidase**, if the product needs a clean C-terminus.

The third condition can be screened roughly with the same code from section 3. Scanning *E. coli* maltose-binding protein (UniProt P0AEX9, 396 amino acids), a very common fusion partner, with the rule "Arg with a Glu in the three preceding residues" returns **no** sites: none of the protein's seven Arg residues sits in an acidic context. A sequence scan obviously cannot replace an experiment, since it knows nothing about which residues are surface-exposed, but it is the cheapest screen available before ordering a construct. The potential is real, though for now it remains a technological hypothesis, which is how the paper frames it as well.

## 9. Open gaps and where to go next

There is still no **experimental 3D structure**. UniProt lists no PDB cross-references for A0A4Y5UGE2, P84033 or Q9TXD8 (checked November 12, 2026); an AlphaFold model exists for A0A4Y5UGE2, but that is a predicted structure and cannot serve as evidence about the substrate pocket. It is also unclear why the enzyme needs to exist as a heterodimer; the hypothesis that the light chain is a retained propeptide held by a disulfide bridge, as in the trypsinogen–trypsin relationship, is untested (Langenegger et al., 2018; Hedstrom, 2002).

There is no **in vivo** evidence either: the experiment to run is a knockdown of the enzyme in the venom gland, followed by a check for precursor accumulation.

The hypothesized **carboxypeptidase** has not been isolated, and whether the enzyme also participates in the maturation of **cytolytic peptides** remains unknown; that is still an inference from motif similarity. Transcriptome data on cupiennin precursors, with multiple cationic peptides separated by acidic linkers characteristic of each transcript family, offer a testable framework (Kuhn-Nentwig, 2021).

The **isomerase versus protease** conflict in *A. aperta* is still open. The decisive experiment is fairly obvious: express Q9TWH3/Q9TXD8 recombinantly and measure both activities on the same preparation.

Finally, the state of the field. A citation search for the 2018 paper on Europe PMC on December 25, 2026 returns 21 citing articles, mostly venomic and transcriptome studies in other species. Judging by their titles and abstracts, none of them contradicts the results. A recent review notes that the biological activity of spider venom enzymes is almost unstudied, apart from sphingomyelinase D in Sicariidae and a few enzymes involved in neurotoxin maturation (Dresler et al., 2024). The PQM protease belongs to that rare group of exceptions.

## 10. Conclusion

The final cut is where genetic information becomes biological activity. A transcriptome shows only precursors, a proteome only products. The PQM protease is the piece that explains the route between them, and it is the first case in spiders where the full chain of evidence, from purification and mass spectrometry through sequence and inhibition to substrate specificity, closes at the in vitro level.

That chain also shows that no single piece of evidence is enough. The sequence annotation says the enzyme belongs to family S1A, but the same tool produced the original classification; AEBSF confirms a catalytic Ser but says nothing about where the enzyme cuts; LC-MS shows the cleavage site, but only on synthetic peptides. The conclusion holds because the pieces point the same way, not because any one of them is strong alone.

The methodological lesson is broader than this topic: proving homogeneity is a precondition for assigning function, as the Tex31 case and the doubts around the peptide isomerase both show. For an enzyme as dilute as 0.78 µM in a mixture containing millimolar toxins, that demand is anything but light.

And if the enzyme is more conserved than the toxin it cuts, then what venom evolution really protects is not each individual arrow, but the machine that sharpens them.

## References

Biner, O., Trachsel, C., Moser, A., Kopp, L., Langenegger, N., Kämpfer, U., von Ballmoos, C., Nentwig, W., Schürch, S., Schaller, J., & Kuhn-Nentwig, L. (2015). Isolation, N-glycosylations and function of a hyaluronidase-like enzyme from the venom of the spider *Cupiennius salei*. *PLoS ONE, 10*(12), e0143963. https://doi.org/10.1371/journal.pone.0143963

Dresler, J., Herzig, V., Vilcinskas, A., & Lüddecke, T. (2024). Enlightening the toxinological dark matter of spider venom enzymes. *npj Biodiversity, 3*, 25. https://doi.org/10.1038/s44185-024-00058-2

Dubovskii, P. V., Vassilevski, A. A., Kozlov, S. A., Feofanov, A. V., Grishin, E. V., & Efremov, R. G. (2015). Latarcins: Versatile spider venom peptides. *Cellular and Molecular Life Sciences, 72*(23), 4501–4522. https://doi.org/10.1007/s00018-015-2016-x

Finn, R. D., Attwood, T. K., Babbitt, P. C., Bateman, A., Bork, P., Bridge, A. J., Chang, H.-Y., Dosztányi, Z., El-Gebali, S., Fraser, M., Gough, J., Haft, D., Holliday, G. L., Huang, H., Huang, X., Letunic, I., Lopez, R., Lu, S., Marchler-Bauer, A., … Mitchell, A. L. (2017). InterPro in 2017 — beyond protein family and domain annotations. *Nucleic Acids Research, 45*(D1), D190–D199. https://doi.org/10.1093/nar/gkw1107

Heck, S. D., Faraci, W. S., Kelbaugh, P. R., Saccomano, N. A., Thadeio, P. F., & Volkmann, R. A. (1996). Posttranslational amino acid epimerization: Enzyme-catalyzed isomerization of amino acid residues in peptide chains. *Proceedings of the National Academy of Sciences, 93*(9), 4036–4039. https://doi.org/10.1073/pnas.93.9.4036

Hedstrom, L. (2002). Serine protease mechanism and specificity. *Chemical Reviews, 102*(12), 4501–4524. https://doi.org/10.1021/cr000033x

King, G. F., & Hardy, M. C. (2013). Spider-venom peptides: Structure, pharmacology, and potential for control of insect pests. *Annual Review of Entomology, 58*, 475–496. https://doi.org/10.1146/annurev-ento-120811-153650

Klint, J. K., Senff, S., Saez, N. J., Seshadri, R., Lau, H. Y., Bende, N. S., Undheim, E. A. B., Rash, L. D., Mobli, M., & King, G. F. (2013). Production of recombinant disulfide-rich venom peptides for structural and functional analysis via expression in the periplasm of *E. coli*. *PLoS ONE, 8*(5), e63865. https://doi.org/10.1371/journal.pone.0063865

Kozlov, S., Malyavka, A., McCutchen, B., Lu, A., Schepers, E., Herrmann, R., & Grishin, E. (2005). A novel strategy for the identification of toxinlike structures in spider venom. *Proteins: Structure, Function, and Bioinformatics, 59*(1), 131–140. https://doi.org/10.1002/prot.20390

Kozlov, S. A., & Grishin, E. V. (2007). The universal algorithm of maturation for secretory and excretory protein precursors. *Toxicon, 49*(5), 721–726. https://doi.org/10.1016/j.toxicon.2006.11.007

Kuhn-Nentwig, L. (2021). Complex precursor structures of cytolytic cupiennins identified in spider venom gland transcriptomes. *Scientific Reports, 11*(1), 4009. https://doi.org/10.1038/s41598-021-83624-z

Kuhn-Nentwig, L., Fedorova, I. M., Lüscher, B. P., Kopp, L. S., Trachsel, C., Schaller, J., Vu, X. L., Seebeck, T., Streitberger, K., Nentwig, W., Sigel, E., & Magazanik, L. G. (2012). A venom-derived neurotoxin, CsTx-1, from the spider *Cupiennius salei* exhibits cytolytic activities. *Journal of Biological Chemistry, 287*(30), 25640–25649. https://doi.org/10.1074/jbc.M112.339051

Kuhn-Nentwig, L., Langenegger, N., Heller, M., Koua, D., & Nentwig, W. (2019). The dual prey-inactivation strategy of spiders — in-depth venomic analysis of *Cupiennius salei*. *Toxins, 11*(3), 167. https://doi.org/10.3390/toxins11030167

Kuhn-Nentwig, L., Schaller, J., & Nentwig, W. (1994). Purification of toxic peptides and the amino acid sequence of CSTX-1 from the multicomponent venom of *Cupiennius salei* (Araneae: Ctenidae). *Toxicon, 32*(3), 287–302. https://doi.org/10.1016/0041-0101(94)90082-5

Langenegger, N., Koua, D., Schürch, S., Heller, M., Nentwig, W., & Kuhn-Nentwig, L. (2018). Identification of a precursor processing protease from the spider *Cupiennius salei* essential for venom neurotoxin maturation. *Journal of Biological Chemistry, 293*(6), 2079–2090. https://doi.org/10.1074/jbc.M117.810911

Milne, T. J., Abbenante, G., Tyndall, J. D. A., Halliday, J., & Lewis, R. J. (2003). Isolation and characterization of a cone snail protease with homology to CRISP proteins of the pathogenesis-related protein superfamily. *Journal of Biological Chemistry, 278*(33), 31105–31110. https://doi.org/10.1074/jbc.M304843200

Pineda, S. S., Sollod, B. L., Wilson, D., Darling, A., Sunagar, K., Undheim, E. A. B., Kely, L., Antunes, A., Fry, B. G., & King, G. F. (2014). Diversification of a single ancestral gene into a successful toxin superfamily in highly venomous Australian funnel-web spiders. *BMC Genomics, 15*, 177. https://doi.org/10.1186/1471-2164-15-177

Qian, J., Guo, Z.-Y., & Chi, C.-W. (2008). Cloning and isolation of a *Conus* cysteine-rich protein homologous to Tex31 but without proteolytic activity. *Acta Biochimica et Biophysica Sinica, 40*(2), 174–181. https://doi.org/10.1111/j.1745-7270.2008.00385.x

Rawlings, N. D., Barrett, A. J., Thomas, P. D., Huang, X., Bateman, A., & Finn, R. D. (2018). The MEROPS database of proteolytic enzymes, their substrates and inhibitors in 2017 and a comparison with peptidases in the PANTHER database. *Nucleic Acids Research, 46*(D1), D624–D632. https://doi.org/10.1093/nar/gkx1134

Richardson, M., Pimenta, A. M. C., Bemquerer, M. P., Santoro, M. M., Beirao, P. S. L., Lima, M. E., Figueiredo, S. G., Bloch, C., Vasconcelos, E. A. R., Campos, F. A. P., Gomes, P. C., & Cordeiro, M. N. (2006). Comparison of the partial proteomes of the venoms of Brazilian spiders of the genus *Phoneutria*. *Comparative Biochemistry and Physiology Part C: Toxicology & Pharmacology, 142*(3–4), 173–187. https://doi.org/10.1016/j.cbpc.2005.09.010

Seidah, N. G., & Prat, A. (2012). The biology and therapeutic targeting of the proprotein convertases. *Nature Reviews Drug Discovery, 11*(5), 367–383. https://doi.org/10.1038/nrd3699

Shikata, Y., Watanabe, T., Teramoto, T., Inoue, A., Kawakami, Y., Nishizawa, Y., Katayama, K., & Kuwada, M. (1995). Isolation and characterization of a peptide isomerase from funnel web spider venom. *Journal of Biological Chemistry, 270*(28), 16719–16723. https://doi.org/10.1074/jbc.270.28.16719

Trachsel, C., Siegemund, D., Kämpfer, U., Kopp, L. S., Bühr, C., Grossmann, J., Lüthi, C., Cunningham, M., Nentwig, W., Kuhn-Nentwig, L., Schürch, S., & Schaller, J. (2012). Multicomponent venom of the spider *Cupiennius salei*: A bioanalytical investigation applying different strategies. *FEBS Journal, 279*(15), 2683–2694. https://doi.org/10.1111/j.1742-4658.2012.08650.x

UniProt Consortium. (n.d.). *UniProtKB* [Database]. https://www.uniprot.org (entries P81694, P58604, P83919, A0A4Y5UGE2, P84033, P15969, Q9TWH3, Q9TXD8; accessed November 12, 2026 and December 25, 2026)
