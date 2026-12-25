---
title: >-
  Plasma Extracellular Vesicle Isolation with Sepharose CL-4B Size-Exclusion
  Chromatography
type: article
tags:
  - article
  - biology
  - proteomics
  - extracellular-vesicles
  - chromatography
section: Sinh học
folder: Sinh học / Biology Project and Lab Report / Proteomics and Structural Biology
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Sinh học/BV - 03 - Phân tách exosome và
  bóng ngoại bào từ huyết tương (EN).md
url: /en/blog/phan-tach-exosome-va-cac-bong-ngoai-bao-tu-huyet-tuong-nguoi/
topic: biology
updated: '2026-12-25'
date: '2026-12-25'
status: draft
order: 3
lang: en
translationUrl: /blog/phan-tach-exosome-va-cac-bong-ngoai-bao-tu-huyet-tuong-nguoi/
translationTitle: >-
  Tách túi ngoại bào từ huyết tương bằng sắc ký loại trừ kích thước Sepharose
  CL-4B
description: >-
  Isolate plasma extracellular vesicles (exosomes) with Sepharose CL-4B SEC: a 3
  ml column protocol, SDS-PAGE readout, ultracentrifugation, PEG, MISEV2023.
isIndex: false
---
Size-exclusion chromatography (SEC) on a Sepharose column separates extracellular vesicles (EVs) from most of the soluble protein in plasma in a single step, with no ultracentrifuge (Böing et al., 2014). This article walks through a scaled-down protocol: 90 µl of plasma diluted 1:1, filtered through 0.22 µm, run by gravity on a 3 ml Sepharose CL-4B column, collected as 20 fractions of 150 µl, and checked on a 10% SDS-PAGE gel stained with Coomassie Brilliant Blue (CBB) R-250. Fractions 8–12 cover roughly 35–60% of the column volume, which lines up with the 40–60% occupied by the EV-rich fractions 9–12 in the original Böing et al. (2014) protocol. On the gel, fractions 8–10 show no visible bands, while 11–12 show a faint band just below the well. If you are new to EV work, you will come away knowing how to run the column, how to read the gel, and why, under MISEV2023, fractions 8–10 can only be called "depleted of soluble protein and likely enriched in small EVs."

<div class="callout callout-note">
<p class="callout-title">Quick summary</p>

- Workflow: plasma → spin at 1500 × g, then 10,000 × g → dilute 1:1 in PBS → filter through 0.22 µm → 3 ml Sepharose CL-4B column → 20 fractions × 150 µl.
- 10% SDS-PAGE/CBB gel of fractions 8–12: lanes 8–10 show no clear bands; lanes 11–12 show a faint band near the well.
- The fraction 8–12 window (35–60% of the column volume) is a scaled-down copy of the EV window in Böing et al. (2014), so "EVs are in fractions 8–12" is an expectation derived from the protocol, not something the gel measured.
- A blank lane does not mean a clean sample: lipoproteins and protein below the CBB detection limit can still be present.
- The defensible conclusion for fractions 8–10 is "depleted of soluble protein, likely enriched in small EVs." Without NTA, TEM or Western blot, you cannot claim to have isolated exosomes.

</div>

## 1. What extracellular vesicles are, and why plasma is hard

### 1.1. EVs, exosomes and ectosomes

Extracellular vesicles are lipid-bilayer particles released by cells that cannot replicate on their own. They turn up in blood, urine, saliva and cerebrospinal fluid, carrying proteins, RNA, DNA, lipids and metabolites to other cells. Circulating EVs attract interest as a source of disease biomarkers (Karimi et al., 2018).

Two groups come up most often: exosomes and ectosomes (also called microvesicles). Exosomes form inside the cell. The endosomal membrane buds inward to create small vesicles within the lumen of a multivesicular body (MVB), and when the MVB fuses with the plasma membrane, those vesicles are released (Hessvik & Llorente, 2018). Ectosomes, by contrast, bud directly off the plasma membrane. Biogenesis is covered in more depth in [the essay on the exosome proteome in liver cancer](/en/blog/seminar-nghien-cuu-xac-dinh-he-protein-exosome-trong-benh-nhan-ung-thu-gan-su-du/).

The products of the two pathways overlap in both size and surface proteins. In HeLa cells, CD63 sits mainly in late endosomes and CD9 at the plasma membrane, yet the two proteins transiently colocalize in both places (Mathieu et al., 2021). So the rule of thumb "exosomes carry CD63, ectosomes carry CD9 or CD81" describes a tendency, not an absolute marker distinction.

That is also why the International Society for Extracellular Vesicles (ISEV) recommends "EV" as the umbrella term. MISEV2023 discourages "exosome" unless an endosomal origin has been demonstrated (Welsh et al., 2024). MISEV2018 proposed splitting by size into **small EVs** (for example < 100 nm or < 200 nm) and **medium/large EVs** (> 200 nm). These are operational terms, and authors are expected to state the actual size range (Théry et al., 2018). The 0.22 µm filter in the protocol below removes most particles larger than 220 nm, so the product skews toward small EVs.

### 1.2. Why plasma is difficult

Plasma is packed with soluble protein, above all albumin and immunoglobulins. On a gel these swamp almost everything else, as you can see on [a two-dimensional electrophoresis map of plasma](/en/blog/dien-di-hai-chieu-2d-page/).

Lipoproteins are the harder problem, because they overlap with EVs in either size or density. Based on the figures compiled by Böing et al. (2014), HDL measures 7–12 nm across, LDL 18–23 nm, IDL 23–27 nm, VLDL 27–200 nm and chylomicrons 100–2,000 nm (Figure 1). VLDL and chylomicrons fall in the same size range as small EVs, so a size-based method cannot remove them. HDL is much smaller but shares the density of EVs, so a density gradient cannot remove it (Böing et al., 2014). Sódar et al. (2016) went further and showed that LDL "mimics" EVs during both isolation and detection. Each separation principle lets one class of lipoprotein slip through, which is why the cleanest protocols usually combine both (Section 6).

![Size ranges of plasma lipoproteins and EVs (log axis), with the exclusion limits of Sepharose CL-4B (~42 nm), CL-2B (~75 nm) and a 0.22 µm filter](/vault-assets/bv-03-phan-tach-exosome-va-bong-ngoai-bao-t-1-en-7b09d95d.webp)
*Figure 1. Size ranges of plasma lipoproteins and EVs (log axis), with the exclusion limits of Sepharose CL-4B (~42 nm), CL-2B (~75 nm) and a 0.22 µm filter. Data sources: Böing et al. (2014), Benedikter et al. (2017), Théry et al. (2018); the outer ends of the two EV ranges are illustrative only.*

### 1.3. Four families of isolation methods

There are four main families: differential ultracentrifugation, precipitation with a polymer such as polyethylene glycol (PEG), filtration or ultrafiltration through a membrane, and SEC. In the worldwide survey by Gardiner et al. (2016), ultracentrifugation was the most common (81% of respondents), and 59% combined several methods. SEC gets picked often because it is easy to set up and puts little mechanical stress on the vesicles. Compared with differential centrifugation, SEC does not cause EVs to aggregate and its yield is not reduced by plasma viscosity (Böing et al., 2014).

## 2. SEC protocol on a 3 ml Sepharose CL-4B column

```mermaid
flowchart TB
    A[Blood with EDTA or citrate anticoagulant] --> B[Centrifuge 1500 × g, 5 min]
    B --> C[Centrifuge 10,000 × g, 10 min]
    C --> D[Dilute 1:1 in PBS, filter 0.22 µm]
    D --> E[Load 90 µl onto 3 ml Sepharose CL-4B column]
    E --> F[Elute with PBS, collect 20 fractions × 150 µl]
    F --> G[10% SDS-PAGE, CBB R-250 stain]
    F --> H[EV characterization: NTA, TEM, Western blot]
```

### 2.1. Principle

Sepharose beads are cross-linked agarose riddled with winding pores. Particles small enough to enter the pores take a longer path and elute later. Particles larger than the pores travel only through the liquid between beads, the void volume (V0), and come out first. Böing et al. (2014) estimated the pore diameter of Sepharose CL-2B at about 75 nm: anything larger, including large lipoproteins, travels with the void volume. CL-4B has a smaller exclusion limit, around 42 nm (Benedikter et al., 2017).

The result runs opposite to ordinary filtration: big particles come out first. EVs land in the early fractions, while soluble proteins and HDL are held back longer. The same principle is used in enzyme purification, for example in [purifying a protease from spider venom](/en/blog/tinh-sach-enzyme/).

### 2.2. Preparing the plasma

1. Draw 3–5 ml of blood into a tube with EDTA or citrate anticoagulant.
2. Centrifuge at 1500 × g for 5 minutes; collect the plasma on top and discard the cell pellet.
3. Centrifuge at 10,000 × g for 10 minutes to remove cell debris and large EVs; collect the supernatant.
4. Dilute 45 µl of plasma with 45 µl of 1x PBS and pass it through a 0.22 µm filter.

Böing et al. (2014) recommend fasting blood draws to cut down on chylomicrons and VLDL, the two large lipoproteins that would otherwise travel through the column with EVs. Record the time from blood draw to processing as well (Section 7).

### 2.3. Packing and equilibrating the column

Line the bottom of a syringe or empty column with a bed support so the stationary phase does not wash out. Pour in the Sepharose CL-4B slurry 1 ml at a time, let the gel settle, then open the stopcock and let the liquid drain down to the gel surface; repeat until you have 3 ml of gel. Equilibrate with at least two column volumes of 1x PBS by gravity.

Write down the diameter, bed height, flow rate and temperature: these four parameters set the resolution. For comparison, the column in Böing et al. (2014) was a 10 ml syringe, 1.6 cm in diameter, with a 6.2 cm bed.

**Table 1.** Parameters of the scaled-down protocol vs. Böing et al. (2014)

| Parameter | Scaled-down protocol | Böing et al. (2014) |
|---|---|---|
| Gel | Sepharose CL-4B | Sepharose CL-2B |
| Gel volume | 3 ml | 10 ml (1.6 × 6.2 cm) |
| Sample | 90 µl plasma diluted 1:1 | 1.5 ml platelet-free supernatant |
| Sample / gel volume | 3% | 15% |
| Fractions | 20 × 150 µl | 26 × 0.5 ml |
| Fraction / gel volume | 5% | 5% |
| Elution buffer | 1x PBS | PBS/0.32% citrate |

### 2.4. Collecting fractions

1. Number 20 tubes and mark the 150 µl level on each.
2. Load the sample gently onto the gel surface and collect the flow-through in tube 1.
3. As soon as the sample has soaked into the gel, add PBS equal to the sample volume and collect into tube 2.
4. Keep adding PBS and collecting 150 µl fractions through tube 20.

If you keep the proportions of Böing et al. (2014), EVs are expected to elute around fractions 8–12 (Section 3.2).

<div class="callout callout-warning">
<p class="callout-title">Common column mistakes</p>

- **Letting the gel surface run dry**: air gets into the bed and opens channels that short-circuit the flow, scrambling the elution order. Always add the next solution as soon as the previous one has just soaked in.
- **Uneven fraction volumes**: collecting by hand-drawn marks can be off by a few tens of µl per tube; if the errors all run in the same direction, after 8 fractions the EV window can shift into the neighboring fraction. Weigh tubes before and after collection to get the real volume (1 µl of a dilute solution weighs roughly 1 mg).

</div>

### 2.5. SDS-PAGE check

Mix 10 µl of each fraction with 10 µl of 2x Laemmli sample buffer containing reducing agent, load onto a 10% polyacrylamide gel with SDS, and run at 180 V in 1x TGS buffer. Fix the proteins for 15 minutes, stain with CBB R-250 on a shaker overnight, then destain until the background clears and image the gel. A common destaining solution is 40% ethanol, 10% glacial acetic acid and 50% water (by volume), with gentle shaking for about 1–2 hours (QIAGEN, n.d.). Böing et al. (2014) used the same 10 µl fraction + 10 µl 2x reducing sample buffer ratio, but on an 8–16% gradient gel stained with Coomassie G-250.

**Buffer table.** Composition of the main solutions (Thermo Fisher Scientific, n.d.)

| Solution | Composition (working concentration) |
|---|---|
| 1x PBS, pH 7.4 | Isotonic; the usual 10x recipe has 80 g NaCl/L, i.e., about 137 mM NaCl at 1x |
| 2x Laemmli | 125 mM Tris-HCl pH 6.8, 20% glycerol, 4% SDS, 0.005% bromophenol blue; add reducing agent (e.g., DTT) before use |
| 1x TGS | 25 mM Tris base, 192 mM glycine, 0.1% SDS, pH 8.3 |

Böing et al. (2014) give their PBS as 12.4 mmol/L Na2HPO4, 2.05 mmol/L NaH2PO4 and 1.54 mol/L NaCl. That NaCl figure is ten times an isotonic solution (0.9% NaCl is roughly 154 mM). The phosphate is at 10x too: 12.4 mM Na2HPO4 diluted tenfold gives 1.24 mM. If you use this recipe, treat it as a 10x stock and dilute it before it goes on the column. TGS 10x (29 g Tris base, 144 g glycine, 10 g SDS per 1 L) contains 1.92 M glycine and 1% SDS and also needs a tenfold dilution.

### 2.6. Washing and storing the column

Once all fractions are collected, wash the column with one column volume of PBS to push out remaining protein, then one column volume of deionized water to remove salt, and finally load 20% ethanol (3 ml, 1 ml at a time) to prevent microbial growth. Cap both ends and store at 4 °C. A thoroughly washed column can be reused; how many times depends on how clean the samples run on it were.

## 3. Results: SDS-PAGE gel of fractions 8–12

### 3.1. What the gel shows

Figure 2A is a gel image of the five fractions 8–12 from a single run. Lanes 8, 9 and 10 have no bands visible to the eye. Lanes 11 and 12 have a faint band right below the well, and the pale blue haze below it gets darker from left to right.

![(A) 10% SDS-PAGE gel stained with CBB R-250, fractions 8–12, no ladder](/vault-assets/bv-03-phan-tach-exosome-va-bong-ngoai-bao-t-2-en-94ab225b.webp)
*Figure 2. (A) 10% SDS-PAGE gel stained with CBB R-250, fractions 8–12, no ladder. (B) Excess stain in the strip just below the wells, computed as the blue-channel minus red-channel difference (B − R) of the image, relative to the strip immediately below and to the mid-gel region of the same lane.*

To compare more objectively than by eye, the stain was measured on the image. CBB absorbs red light, so regions with protein have a higher B − R than the background. The excess in the near-well strip of lanes 8–10 falls between 7.2 and 10.1 (relative to the strip just below) and between 13.7 and 15.3 (relative to mid-gel). Lane 11 reaches 13.1 and 17.9, and lane 12 reaches 17.3 and 21.7, i.e., about 1.2–1.9 times the lane 8–10 average depending on the reference region (Figure 2B). The image is unevenly lit and the lanes have no sharp boundaries, so these numbers only rank the lanes; they do not quantify anything. Proper densitometry needs an evenly lit gel-imager photo and dedicated software, as when [analyzing 2D gel images with Phoretix](/en/blog/phan-tich-hinh-anh-ban-gel-dien-di-hai-chieu-su-dung-phan-mem-phoretix/).

### 3.2. Where fractions 8–12 sit on the column

A five-lane gel cannot tell you whether EVs really are in fractions 8–12. What you can do is work out which part of the column volume fractions 8–12 correspond to, then compare that with the column in Böing et al. (2014). The code below computes cumulative elution volume for two scenarios: every fraction is 150 µl (A), or fractions 1 and 2 equal the 90 µl sample volume, as described in steps 2–3 of Section 2.4 (B). The 10 ml column of Böing et al. (2014) is computed assuming fraction 1 starts when the sample is loaded.

```python
import pandas as pd

def window(fraction_sizes_ml, column_volume_ml, first, last):
    """Cumulative elution volume (ml and % of column volume) for fractions first..last."""
    s = pd.Series(fraction_sizes_ml, index=range(1, len(fraction_sizes_ml) + 1))
    end = s.cumsum()                  # volume eluted when each fraction ends
    start = end - s                   # volume eluted when each fraction starts
    lo, hi = start[first], end[last]
    return round(lo, 2), round(hi, 2), f"{lo / column_volume_ml * 100:.0f}–{hi / column_volume_ml:.0%}"

table = pd.DataFrame(
    [("3 ml, scenario A (all fractions 150 µl)", *window([0.15] * 20, 3, 8, 12)),
     ("3 ml, scenario B (fractions 1–2 = 90 µl)", *window([0.09, 0.09] + [0.15] * 18, 3, 8, 12)),
     ("Böing et al. (2014), 10 ml, fractions 9–12", *window([0.5] * 26, 10, 9, 12))],
    columns=["Protocol", "From (ml)", "To (ml)", "% of column volume"])
print(table.to_string(index=False))
```

**Table 2.** Cumulative elution volume (output of the code; the first column also lists the fraction range)

| Protocol | From (ml) | To (ml) | % of column volume |
|---|---|---|---|
| 3 ml, scenario A (all fractions 150 µl), fractions 8–12 | 1.05 | 1.80 | 35–60% |
| 3 ml, scenario B (fractions 1–2 = 90 µl), fractions 8–12 | 0.93 | 1.68 | 31–56% |
| Böing et al. (2014), 10 ml, fractions 9–12 | 4.00 | 6.00 | 40–60% |

![Fraction collection windows as a percentage of gel volume](/vault-assets/bv-03-phan-tach-exosome-va-bong-ngoai-bao-t-3-en-da6ea761.webp)
*Figure 3. Fraction collection windows as a percentage of gel volume. Computed from nominal volumes; the actual void volume of the column has not been measured.*

The two windows almost coincide, because the ratio of fraction volume to column volume is the same in both protocols (150 µl/3 ml and 0.5 ml/10 ml, both 5%). The 3 ml protocol is a scaled-down version of Böing et al. (2014), so the 8–12 window is an expectation derived from that ratio, not something that has been measured. Strictly by proportion, fractions 9–12 of the 3 ml column are what correspond to fractions 9–12 of the 10 ml column; fraction 8 is a "safety" fraction added at the front. Scenario B shifts the whole window about half a fraction earlier, so the volumes of the first two fractions need to be recorded precisely. To know where EVs actually elute, you have to measure the void volume of your own column or count particles in each fraction.

### 3.3. What the gel does not tell you

The gel has no protein ladder, so the faint band in lanes 11–12 cannot be assigned a molecular weight. There is also no lane of unfractionated plasma for comparison, and no fractions 1–7 or 13–20. With only two lanes containing protein, you cannot say whether protein keeps rising after fraction 11 or where the protein peak lies.

A second limit is the stain itself. According to QIAGEN (n.d.), Coomassie staining typically reveals bands containing about 50 ng of protein, while silver staining detects 2–5 ng per band. Each well received only 10 µl of a fraction that had already been diluted on the column. EV protein, if present, could easily sit below the CBB threshold. A blank lane therefore tells you only that the fraction is **low in soluble protein**, not whether it contains EVs.

## 4. How well the result matches published protocols

Böing et al. (2014) ran platelet-free supernatant on CL-2B. Fractions 9–12 held the most particles larger than 70 nm and the most platelet-derived EVs, but less than 5% of HDL and less than 1% of protein. HDL concentrated in fractions 18–20 and protein in 19–21. EV recovery in fractions 9–12 was 43 ± 23%, an 8-fold enrichment over HDL and a 70-fold enrichment over protein. On a Coomassie gel, protein appeared at low levels from fraction 8 or 9 and mostly eluted from fraction 15 onward. The main sample was platelet supernatant; for human plasma the group only noted similar results without presenting data.

Karimi et al. (2018) ran SEC on human plasma and serum: most particles were in fractions 8–12, most plasma protein in 11–28, and EV markers peaked in 7–11, though those same fractions also contained lipoproteins. Welton et al. (2015) used commercial SEC columns with plasma from healthy people: the CD9 and CD81 peak came before the albumin peak, and taking just that peak removed more than 95% of the protein.

The pattern "lanes 8–10 blank, protein starting to appear in 11–12" is consistent with all three reports: plasma protein begins to elute at the trailing edge of the EV window. But that is only agreement in shape. The other reports measured particle counts and markers, whereas the data here consist of one protein-stained gel.

## 5. CL-4B or CL-2B: what you gain, what you lose

Böing et al. (2014) used CL-2B, with pores of about 75 nm. The scaled-down protocol uses CL-4B, with an exclusion limit of about 42 nm (Benedikter et al., 2017). The smaller pores cut both ways.

**Gain.** Böing et al. (2014) suggested that on CL-2B, EVs smaller than 75 nm probably end up mixed into the HDL-rich fractions (18–20), and estimated that only about half of all EVs are larger than 75 nm. The authors themselves proposed that a smaller-pore Sepharose might keep sub-75 nm EVs in the early fractions, at the price of more lipoprotein contamination. Baranyai et al. (2015) compared several column types with plasma: Sepharose CL-4B and Sephacryl S-400 yielded a small fraction of exosomes without substantial albumin, Sepharose 2B did not, although most exosomes still co-eluted with albumin.

**Loss.** Benedikter et al. (2017), who used CL-4B for cell culture media, cautioned that this matrix may resolve EVs from HDL less well when applied to plasma. Their EV recovery in the early fractions was 40%, close to the 43% for CL-2B in Böing et al. (2014), but the two numbers come from different sample types and different measurement methods.

On a CL-4B column, the practical consequence is that fractions 8–10 may contain VLDL and chylomicrons (larger than the gel pores, so they travel with the void volume), along with some LDL. Lipoproteins do carry protein (apolipoproteins), but the amount of apolipoprotein in 10 µl of a fraction may be below the CBB threshold. **A blank gel does not mean a clean sample**: SEC alone does not fully separate lipoproteins from plasma EVs (Karimi et al., 2018; Takov et al., 2019), and LDL can be mistaken for EVs (Sódar et al., 2016).

As for the faint near-well band in lanes 11–12: with no ladder, it could be a very high-molecular-weight protein, a complex, or material that never entered the gel. One candidate worth testing is apolipoprotein B-100 from LDL and VLDL, whose precursor chain is 4,563 amino acids long with a mass of about 515 kDa (UniProt Consortium, n.d.), large enough to sit near the top of a 10% gel. This is only a hypothesis; a Western blot with an ApoB antibody would settle it.

Sample load differs too: 3% of gel volume, compared with 15% in Böing et al. (2014). A lighter load improves resolution but lowers the absolute amount of EVs in each fraction.

## 6. SEC vs. ultracentrifugation, PEG precipitation and membrane filtration

**Ultracentrifugation.** In mouse plasma, Takov et al. (2019) found that SEC gave more particles and stronger small-EV marker signals, but carried far more APOB+ lipoproteins and non-EV protein; ultracentrifugation gave lower yield but much higher purity. Böing et al. (2014) add a drawback of high-force centrifugation: the risk of forming protein complexes and aggregating EVs.

**PEG precipitation.** Dong et al. (2022) isolated small EVs from the plasma of patients with hepatocellular carcinoma using a commercial PEG precipitation reagent, then confirmed them by TEM, NTA and Western blot for CD63, CD81, TSG101 and Calnexin. After a 30-minute incubation with the reagent at 4 °C, EVs were pelleted at 15,000 × g for 2 minutes. Precipitation is fast but drags protein along. Gámez-Valero et al. (2016) found that SEC removed most soluble plasma protein while PEG did not, and only the SEC preparations showed CD9, CD63 and CD81. Lobb et al. (2015) likewise found precipitation gave the least pure preparations, with SEC on par with density gradients. Among the 27 differentially expressed proteins (out of 335 identified) reported by Dong et al. (2022), complement and coagulation proteins stand out, and these are abundant in plasma; whether they are inside EVs or merely co-precipitated is a question for the next article.

**Filtration and ultrafiltration.** Benedikter et al. (2017) combined ultrafiltration with CL-4B SEC to isolate EVs from culture media. Brennan et al. (2020) compared common methods, alone and in combination, on 200 µl of human serum and concluded that the choice of method clearly affects yield as well as the level of lipoprotein and protein contamination.

**Combinations.** Karimi et al. (2018) added a density cushion to their SEC workflow, cutting lipoprotein contamination about 100-fold and identifying 1187 proteins in plasma EVs. Separating first by size and then by density lets each step cover the other's blind spot (Section 1.2).

**Table 3.** Comparison of methods for isolating EVs from plasma (only what the cited sources report)

| Criterion | SEC | Ultracentrifugation | PEG precipitation | SEC + density cushion |
|---|---|---|---|---|
| Main equipment | gel column, gravity | ultracentrifuge | standard centrifuge | ultracentrifuge and gel column |
| Particle yield | higher than ultracentrifugation | lower than SEC | – | – |
| Soluble protein | mostly removed | purer than SEC | much remaining, least pure | – |
| Lipoproteins | substantial (APOB+) | fewer than SEC | – | ~100-fold reduction |
| Sources | Gámez-Valero 2016; Takov 2019 | Takov 2019 | Gámez-Valero 2016; Lobb 2015 | Karimi 2018 |

If your goal is EV proteomics, freedom from soluble protein matters more than yield, because co-isolated plasma proteins will drown out the mass spectrometry signal. SEC is a reasonable starting point; consider adding a density-based step.

## 7. Checking against MISEV: what you can conclude

MISEV2018 and MISEV2023 ask authors to report the sample source and handling, the isolation protocol, quantification (particle number, protein), positive markers and negative markers or contaminants, and single-particle imaging (Théry et al., 2018; Welsh et al., 2024). Both use a five-category protein framework: categories 1–2 (membrane proteins and luminal proteins) demonstrate the presence of EVs, and category 3 assesses contaminants. For plasma EVs, MISEV2018 suggests apolipoproteins A1/2, apolipoprotein B and albumin as negative markers.

**Table 4.** MISEV checklist for the run

| Requirement | Status | Additional measurement |
|---|---|---|
| Sample source, anticoagulant, centrifugation steps | done | – |
| Time from blood draw to processing, fasting or not | not recorded | add to the sample sheet |
| Column parameters (dimensions, flow rate) | partly missing | measure and record |
| Particle quantification | not done | NTA |
| Protein quantification | not done | BCA or Bradford |
| Category 1–2 positive markers | not done | Western blot CD63, CD81, TSG101 |
| Negative markers/contaminants | not done | Western blot ApoA1, ApoB, albumin |
| Single-particle imaging | not done | negative-stain TEM |
| Replication | no (n = 1) | repeat over several runs |

Most rows still read "not done." The appropriately cautious conclusion is therefore that fractions 8–10 are **depleted of soluble protein and likely enriched in small EVs**. You cannot yet say "exosomes were isolated," or even "EVs were isolated," because no measurement has shown that vesicles are present. That label still tells you the column behaves as the model predicts on the protein side, and it spells out which measurements are missing.

## 8. If you repeat it: validation experiments

<div class="callout callout-example">
<p class="callout-title">If you repeat it</p>

1. Run a gel of all 20 fractions with a ladder and a lane of unfractionated plasma, the way Böing et al. (2014) loaded the starting sample next to the fractions; measure protein in each fraction by BCA or Bradford to draw an elution curve.
2. Run NTA on each fraction to find the particle peak (Böing et al., 2014; Karimi et al., 2018).
3. Image the peak-particle fraction by negative-stain TEM (Böing et al., 2014).
4. Western blot for CD63, CD81, TSG101 (positive) and Calnexin (negative) as in Dong et al. (2022); add ApoB and ApoA1 to measure lipoproteins (Karimi et al., 2018; Takov et al., 2019).
5. Run CL-2B and CL-4B side by side on the same sample.
6. Use fasting blood draws (Böing et al., 2014).

</div>

The list runs from cheap to expensive: step 1 needs only extra gels and a protein assay reagent; steps 2–4 need specialized instruments and are the measurements MISEV calls for.

A self-packed 3 ml Sepharose column runs by gravity and needs no ultracentrifuge, which makes it a good fit for teaching labs. The gel of fractions 8–12 is consistent with a model in which EVs are separated from soluble protein; to go further, start with step 1 of the list above, then work through the "not done" rows of Table 4 one by one. The next article in the series moves from isolation to reading the plasma EV proteome in liver cancer, building on [the essay on exosomes in liver cancer](/en/blog/seminar-nghien-cuu-xac-dinh-he-protein-exosome-trong-benh-nhan-ung-thu-gan-su-du/).

## 9. Frequently asked questions

**Is SEC or ultracentrifugation better?** SEC yields more particles, ultracentrifugation gives purer preparations (Takov et al., 2019); choose based on the downstream analysis.

**Which fractions contain EVs?** On a self-packed Sepharose column built to the proportions of Böing et al. (2014), EVs are expected at about 35–60% of the column volume. Your column may differ; only NTA or markers measured in each fraction can pin it down.

**Should I choose Sepharose CL-2B or CL-4B?** CL-2B (~75 nm) separates small lipoproteins better but lets small EVs slip into the HDL region; CL-4B (~42 nm) keeps smaller EVs in the early fractions but may separate them less well from HDL in plasma (Benedikter et al., 2017; Böing et al., 2014).

**Does a blank gel mean the preparation is clean?** No. CBB only shows bands with about 50 ng of protein or more (QIAGEN, n.d.), and lipoproteins can co-elute with EVs (Karimi et al., 2018).

## References

Baranyai, T., Herczeg, K., Onódi, Z., Voszka, I., Módos, K., Marton, N., Nagy, G., Mäger, I., Wood, M. J., El Andaloussi, S., Pálinkás, Z., Kumar, V., Nagy, P., Kittel, Á., Buzás, E. I., Ferdinandy, P., & Giricz, Z. (2015). Isolation of exosomes from blood plasma: Qualitative and quantitative comparison of ultracentrifugation and size exclusion chromatography methods. *PLoS ONE, 10*(12), e0145686. https://doi.org/10.1371/journal.pone.0145686

Benedikter, B. J., Bouwman, F. G., Vajen, T., Heinzmann, A. C. A., Grauls, G., Mariman, E. C., Wouters, E. F. M., Savelkoul, P. H., Lopez-Iglesias, C., Koenen, R. R., Rohde, G. G. U., & Stassen, F. R. M. (2017). Ultrafiltration combined with size exclusion chromatography efficiently isolates extracellular vesicles from cell culture media for compositional and functional studies. *Scientific Reports, 7*(1), 15297. https://doi.org/10.1038/s41598-017-15717-7

Böing, A. N., van der Pol, E., Grootemaat, A. E., Coumans, F. A. W., Sturk, A., & Nieuwland, R. (2014). Single-step isolation of extracellular vesicles by size-exclusion chromatography. *Journal of Extracellular Vesicles, 3*, 23430. https://doi.org/10.3402/jev.v3.23430

Brennan, K., Martin, K., FitzGerald, S. P., O'Sullivan, J., Wu, Y., Blanco, A., Richardson, C., & Mc Gee, M. M. (2020). A comparison of methods for the isolation and separation of extracellular vesicles from protein and lipid particles in human serum. *Scientific Reports, 10*(1), 1039. https://doi.org/10.1038/s41598-020-57497-7

Dong, W., Xia, Z., Chai, Z., Qiu, Z., Wang, X., Yang, Z., Wang, J., Zhang, T., Zhang, Q., & Jin, J. (2022). Proteomic analysis of small extracellular vesicles from the plasma of patients with hepatocellular carcinoma. *World Journal of Surgical Oncology, 20*(1), 387. https://doi.org/10.1186/s12957-022-02849-y

Gámez-Valero, A., Monguió-Tortajada, M., Carreras-Planella, L., Franquesa, M., Beyer, K., & Borràs, F. E. (2016). Size-exclusion chromatography-based isolation minimally alters extracellular vesicles' characteristics compared to precipitating agents. *Scientific Reports, 6*, 33641. https://doi.org/10.1038/srep33641

Gardiner, C., Di Vizio, D., Sahoo, S., Théry, C., Witwer, K. W., Wauben, M., & Hill, A. F. (2016). Techniques used for the isolation and characterization of extracellular vesicles: Results of a worldwide survey. *Journal of Extracellular Vesicles, 5*, 32945. https://doi.org/10.3402/jev.v5.32945

Hessvik, N. P., & Llorente, A. (2018). Current knowledge on exosome biogenesis and release. *Cellular and Molecular Life Sciences, 75*(2), 193–208. https://doi.org/10.1007/s00018-017-2595-9

Karimi, N., Cvjetkovic, A., Jang, S. C., Crescitelli, R., Hosseinpour Feizi, M. A., Nieuwland, R., Lötvall, J., & Lässer, C. (2018). Detailed analysis of the plasma extracellular vesicle proteome after separation from lipoproteins. *Cellular and Molecular Life Sciences, 75*(15), 2873–2886. https://doi.org/10.1007/s00018-018-2773-4

Lobb, R. J., Becker, M., Wen Wen, S., Wong, C. S. F., Wiegmans, A. P., Leimgruber, A., & Möller, A. (2015). Optimized exosome isolation protocol for cell culture supernatant and human plasma. *Journal of Extracellular Vesicles, 4*, 27031. https://doi.org/10.3402/jev.v4.27031

Mathieu, M., Névo, N., Jouve, M., Valenzuela, J. I., Maurin, M., Verweij, F. J., Palmulli, R., Lankar, D., Dingli, F., Loew, D., Rubinstein, E., Boncompain, G., Perez, F., & Théry, C. (2021). Specificities of exosome versus small ectosome secretion revealed by live intracellular tracking of CD63 and CD9. *Nature Communications, 12*(1), 4389. https://doi.org/10.1038/s41467-021-24384-2

QIAGEN. (n.d.). *Visualization of proteins in SDS-PAGE gels*. Retrieved December 25, 2026, from https://www.qiagen.com/kr/knowledge-and-support/knowledge-hub/bench-guide/protein/protein-analysis/visualization-of-proteins-in-sds-page-gels

Sódar, B. W., Kittel, Á., Pálóczi, K., Vukman, K. V., Osteikoetxea, X., Szabó-Taylor, K., Németh, A., Sperlágh, B., Baranyai, T., Giricz, Z., Wiener, Z., Turiák, L., Drahos, L., Pállinger, É., Vékey, K., Ferdinandy, P., Falus, A., & Buzás, E. I. (2016). Low-density lipoprotein mimics blood plasma-derived exosomes and microvesicles during isolation and detection. *Scientific Reports, 6*, 24316. https://doi.org/10.1038/srep24316

Takov, K., Yellon, D. M., & Davidson, S. M. (2019). Comparison of small extracellular vesicles isolated from plasma by ultracentrifugation or size-exclusion chromatography: Yield, purity and functional potential. *Journal of Extracellular Vesicles, 8*(1), 1560809. https://doi.org/10.1080/20013078.2018.1560809

Théry, C., Witwer, K. W., Aikawa, E., Alcaraz, M. J., Anderson, J. D., Andriantsitohaina, R., Antoniou, A., Arab, T., Archer, F., Atkin-Smith, G. K., Ayre, D. C., Bach, J.-M., Bachurski, D., Baharvand, H., Balaj, L., Baldacchino, S., Bauer, N. N., Baxter, A. A., Bebawy, M., … Zuba-Surma, E. K. (2018). Minimal information for studies of extracellular vesicles 2018 (MISEV2018): A position statement of the International Society for Extracellular Vesicles and update of the MISEV2014 guidelines. *Journal of Extracellular Vesicles, 7*(1), 1535750. https://doi.org/10.1080/20013078.2018.1535750

Thermo Fisher Scientific. (n.d.). *Protein electrophoresis and western blot recipes* [PDF]. Retrieved December 25, 2026, from https://documents.thermofisher.com/TFS-Assets/BID/Reference-Materials/protein-electrophoresis-western-blot-recipes-protocol.pdf

UniProt Consortium. (n.d.). *P04114 · APOB_HUMAN: Apolipoprotein B-100*. UniProtKB. Retrieved December 25, 2026, from https://www.uniprot.org/uniprotkb/P04114/entry

Welsh, J. A., Goberdhan, D. C. I., O'Driscoll, L., Buzas, E. I., Blenkiron, C., Bussolati, B., Cai, H., Di Vizio, D., Driedonks, T. A. P., Erdbrügger, U., Falcon-Perez, J. M., Fu, Q.-L., Hill, A. F., Lenassi, M., Lim, S. K., Mahoney, M. G., Mohanty, S., Möller, A., Nieuwland, R., … Witwer, K. W. (2024). Minimal information for studies of extracellular vesicles (MISEV2023): From basic to advanced approaches. *Journal of Extracellular Vesicles, 13*(2), e12404. https://doi.org/10.1002/jev2.12404

Welton, J. L., Webber, J. P., Botos, L.-A., Jones, M., & Clayton, A. (2015). Ready-made chromatography columns for extracellular vesicle isolation from plasma. *Journal of Extracellular Vesicles, 4*, 27269. https://doi.org/10.3402/jev.v4.27269
