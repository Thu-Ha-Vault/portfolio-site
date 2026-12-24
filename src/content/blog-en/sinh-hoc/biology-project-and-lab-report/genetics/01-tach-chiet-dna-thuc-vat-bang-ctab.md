---
title: >-
  CTAB Plant DNA Extraction: Reading the Gel and Fixing Shearing and RNA
  Carryover
type: article
tags:
  - article
  - biology
  - genetics
  - dna-extraction
  - electrophoresis
section: Sinh học
folder: Sinh học / Biology Project and Lab Report / Genetics
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Sinh học/BV - 01 - Tách chiết DNA thực vật
  bằng CTAB (EN).md
url: /en/blog/tach-chiet-dna-thuc-vat-bang-ctab-va-dien-di-gel-agarose/
topic: biology
updated: '2026-12-24'
date: '2026-12-24'
status: draft
order: 1
lang: en
translationUrl: /blog/tach-chiet-dna-thuc-vat-bang-ctab-va-dien-di-gel-agarose/
translationTitle: 'Tách chiết DNA thực vật bằng CTAB: đọc ảnh gel và sửa lỗi đứt gãy, lẫn RNA'
description: >-
  CTAB plant DNA extraction: what each reagent does, how to read smears, bright
  wells and RNA on an agarose gel, and three steps that give cleaner DNA.
isIndex: false
---
CTAB (cetyltrimethylammonium bromide) extraction of plant DNA lyses tissue in a buffer of 2% CTAB, 1.4 M NaCl, 20 mM EDTA and 100 mM Tris-HCl pH 8, removes protein with chloroform:isoamyl alcohol 24:1, and precipitates the DNA with isopropanol. The method targets two problems specific to plant tissue: a tough cell wall, and the polysaccharides and polyphenols that travel with the DNA. A shortened teaching-lab version (a 15-minute incubation at 65 °C, a single extraction, no RNase) still recovers DNA from most samples, but the agarose gel usually shows smearing, bright signal in the wells and a bright zone at the bottom of the lanes. If you are extracting plant DNA for the first time, this article reads one such 12-sample gel, explains each symptom by its mechanism, and points to the three steps worth adding first.

<div class="callout callout-summary">
<p class="callout-title">Key points</p>

- CTAB breaks down membranes; high NaCl keeps polysaccharides in solution; EDTA ties up Mg²⁺ so DNase cannot cut the DNA.
- Smearing comes mostly from mechanical force; the bright zone at the bottom of the gel is mostly RNA because the protocol has no RNase step.
- The three cheapest changes: an RNase A incubation, a second chloroform:isoamyl alcohol extraction, and gentle inversion instead of vortexing.
- Also measure A260/A280 (about 1.8 for clean DNA) and A260/A230 (usually 2.0–2.2).

</div>

## 1. CTAB and the plant DNA extraction workflow

### 1.1. Why plant DNA is hard to extract

Breaking through the cellulose wall, the plasma membrane and the nuclear envelope is not the hardest part. The trouble lies in what comes out alongside the DNA. Many species accumulate large amounts of polysaccharides and polyphenols in their leaves (Varma et al., 2007; Healey et al., 2014). Polysaccharides have solubility close to that of DNA, so they co-precipitate in isopropanol or ethanol and leave the DNA solution thick and gluey. Phenolic compounds such as tannins oxidize quickly once cells break: the extract turns brown, and the DNA is unusable for downstream work (Healey et al., 2014).

Polysaccharides also inhibit restriction enzymes and Taq polymerase (Fang et al., 1992), so a sample that gives a clean band on a gel may still fail to digest or amplify. A good protocol has to keep the DNA long enough and, at the same time, strip away enough of what comes with it.

### 1.2. Where the method comes from

Murray and Thompson (1980) published the CTAB protocol as a rapid way to isolate high-molecular-weight plant DNA, roughly 50,000 bp and longer, clean enough for complete restriction digestion. The product is total DNA: nuclear, chloroplast and mitochondrial. The genomic DNA band on a gel therefore always includes extranuclear DNA (see [extranuclear inheritance](/en/blog/di-truyen-ngoai-nhan-moi-truong-va-bien-di/)).

Most leaf DNA protocols in use today descend from the 1987 CTAB version by Doyle and Doyle; later versions added polyvinylpyrrolidone (PVP) and high-salt solutions to deal with polyphenols and polysaccharides (Healey et al., 2014; Porebski et al., 1997). Very little tissue is needed: Rogers and Bendich (1985) extracted DNA from milligram amounts of fresh tissue, including herbarium specimens and mummified seeds.

### 1.3. What each component does

When a gel goes wrong, you need to know what each reagent does (Table 1) before you can tell which step to fix.

**Table 1.** Role of each component in the CTAB protocol

| Component | Role | Source |
| --- | --- | --- |
| CTAB 2% | Cationic detergent (a quaternary ammonium salt); breaks down cell and organelle membranes, releasing DNA | — |
| NaCl 1.4 M | High salt keeps polysaccharides in solution so they do not co-precipitate with DNA | Fang et al. (1992); Healey et al. (2014) |
| EDTA 20 mM | Chelates Mg²⁺, the ion DNase needs to cut DNA | NIJ (2023b) |
| Tris-HCl pH 8 | Keeps the pH stable during lysis | — |
| Chloroform | Creates a sharp boundary between the organic and aqueous phases; denatured protein collects at the interface | NIJ (2023a) |
| Isoamyl alcohol | Prevents foaming and makes the interface easier to see | NIJ (2023a) |
| Isopropanol, 0.6 volume | Precipitates DNA from the aqueous phase in the presence of salt | — |
| 70% ethanol | Washes salt off the pellet: the water dissolves the salt while the DNA stays insoluble | — |

## 2. Materials and methods

### 2.1. Samples

The data come from one gel run in an undergraduate plant DNA extraction lab: 12 different fresh tissue samples (leaf, flower or fruit), each extracted once and loaded in one lane, alongside a 1 kb DNA ladder on a 13-well gel. The species and tissue type for each lane were not recorded.

### 2.2. Extraction protocol

Table 2 condenses the 13 steps of the protocol into 10 rows. The risk column is what section 4 comes back to when reading the gel.

**Table 2.** Shortened CTAB protocol: settings, purpose and risks

| Step | Settings | Purpose | Risk |
| --- | --- | --- | --- |
| Grind | 50 mg tissue + 1 ml CTAB buffer, porcelain mortar and pestle, room temperature | Break the cell wall | Long grinding, tissue warms up |
| Transfer | 0.5 ml of homogenate into a 1.7 ml tube; cut the tip end if the homogenate is thick | Standardize volume | Narrow tips create shear |
| Incubate | 65 °C, 15 minutes | Lysis | Shorter than the reference protocol |
| Extract | 500 µl CI 24:1, vortex 30 seconds | Remove protein | Vortexing shears DNA |
| Centrifuge | 13,000 rpm, 10 minutes, 4 °C | Separate phases | — |
| Collect aqueous phase | Keep the tip away from the interface | Recover DNA | Pipetting too close carries protein over |
| Precipitate | Isopropanol 0.6 volume, invert gently, 5 minutes on ice | Precipitate DNA | RNA and polysaccharides co-precipitate |
| Pellet | 13,000 rpm, 10 minutes, 4 °C | Collect DNA | Small pellets are easy to lose |
| Wash | 500 µl 70% ethanol, invert once, pour off | Remove salt | Pouring hard washes the pellet away |
| Dissolve | Air-dry, dissolve in 30–100 µl water | Obtain DNA solution | Overdried pellets dissolve poorly |

```mermaid
flowchart TB
    A["Grind 50 mg tissue + CTAB buffer"] --> B["Incubate 65 °C, 15 min"]
    B --> C["+ CI 24:1, vortex, centrifuge"]
    C --> D["Collect aqueous phase"]
    D --> E["+ Isopropanol 0.6 volume"]
    E --> F["Centrifuge, wash with 70% ethanol"]
    F --> G["Dissolve in water, run gel"]
    A -. "mechanical force" .-> X["Risk: sheared DNA"]
    C -. "vortex" .-> X
    D -. "pipetting near interface" .-> Y["Risk: protein carryover"]
    E -. "no RNase" .-> Z["Risk: RNA carryover"]
```

### 2.3. Electrophoresis

A 1% agarose gel was made with 1 g of agarose in 100 ml of 1× TAE, cooled to about 55 °C and poured. Each well received 2 µl of DNA solution, 3 µl of water and 1 µl of 6× loading dye. The gel ran at 150 V for 20 minutes, was stained with ethidium bromide (EtBr) for 5 minutes after the run, and was imaged on a UV gel documentation system.

A setting of 150 V only means something once it is converted to field strength, which is the voltage divided by the distance between the electrodes. Lee et al. (2012) recommend 1–5 V/cm. The distances in the code below are assumptions; measure the tank you actually use.

```python
# E = U / d, where d is the distance between the electrodes (cm)
for d_cm in [15, 20, 30]:
    print(f"150 V, electrodes {d_cm} cm apart -> {150 / d_cm:.1f} V/cm")
```

With electrodes 15 cm apart, 150 V works out to 10 V/cm, twice the upper end of the recommendation; at 30 cm it is exactly 5 V/cm. The same 150 V gives a different field in every tank, so record your running conditions in V/cm.

### 2.4. Semi-quantitative image analysis

A gel image can be turned into numbers with ImageJ/Fiji (Schneider et al., 2012): subtract the background, plot an intensity profile down each lane (Analyze → Plot Profile), export it as CSV, and split the lane into four regions: the well; the high-molecular-weight (HMW) genomic DNA band; the smear; and the bottom of the gel.

```python
import pandas as pd

# Profile along one lane, evenly spaced points; intensity is background-subtracted. Simulated data.
lane = pd.DataFrame({
    "mm": list(range(0, 42, 2)),
    "intensity": [90, 60, 80, 70, 45, 35, 30, 28, 25, 22, 20,
                  18, 17, 16, 18, 30, 55, 60, 40, 15, 5],
})

# Region boundaries (mm); adjust for each gel using the ladder
bounds = {
    "well":       (0, 3),
    "HMW":        (3, 9),     # high-molecular-weight genomic DNA band
    "smear":      (9, 29),    # sheared DNA
    "gel bottom": (29, 41),   # RNA, possibly mixed with polysaccharide
}

def region_fractions(df, bounds):
    total = df["intensity"].sum()
    out = {}
    for name, (lo, hi) in bounds.items():
        mask = (df["mm"] >= lo) & (df["mm"] < hi)
        out[name] = round(df.loc[mask, "intensity"].sum() / total, 3)
    return pd.Series(out)

print(region_fractions(lane, bounds))
```

For this simulated lane, the result is well 0.193, HMW 0.250, smear 0.294 and gel bottom 0.263. Less than a quarter of the signal sits in the intact DNA band. The numbers only hold up if the image is not saturated, the region boundaries stay the same for every lane, and comparisons stay within one gel.

## 3. Results

### 3.1. The whole gel and two typical lanes

Table 3 summarizes what can be read from the image.

**Table 3.** Summary of gel results (12 sample lanes, qualitative assessment)

| Observation | Result |
| --- | --- |
| Lanes with DNA | Most lanes |
| Fairly successful extraction (genomic DNA band visible near the well) | About 5 of 12 samples |
| Recurring symptoms | Smear; faint bands; bright wells; bright zone at the bottom of the lane |
| First typical lane | Acceptable: DNA present but sheared, bright well, clearly bright bottom zone |
| Second typical lane | Faint DNA band, signal still present at the bottom of the lane |
| DNA size | Not estimated: low-resolution image, ladder bands not clearly visible |

The missing size estimate is not a major loss. A standard agarose gel resolves fragments from 100 bp to about 25 kb well; larger fragments need pulsed-field gel electrophoresis (Lee et al., 2012). Intact genomic DNA, at roughly 50 kb and above, therefore shows up only as a tight band near the well.

### 3.2. Illustrating the four-region analysis

Figure 1 uses simulated data for three lane types, because the original high-resolution gel image has not been analyzed: lane A has intact, RNase-treated DNA; lane B resembles the first typical lane in Table 3; lane C resembles the second.

![Simulated data, not measurements from a real gel](/vault-assets/bv-01-tach-chiet-dna-thuc-vat-bang-ctab-1-en-d0b7e9e0.webp)
*Figure 1. Simulated data, not measurements from a real gel. Left: intensity profiles along three lanes, with shaded backgrounds marking the four regions. Right: each region's share of the total lane signal.*

In lane A, 85% of the signal sits in the HMW band. Lane B splits 13% in the well, 20% in the HMW band, 26% in the smear and 41% at the bottom of the gel, even though its total signal is about 2.6 times that of lane A: brighter does not mean better. Lane C shows the limit of a ratio-based metric. Its HMW fraction is 35%, higher than lane B's, but its total signal is only 46% of lane A's, so it holds less than a fifth as much intact DNA as lane A. When you report results, give both the fractions and the total signal.

## 4. Discussion

### 4.1. Smearing: DNA cut by mechanical force

Genomic DNA tens of thousands of base pairs long breaks easily under shear, and the shortened protocol has at least three sources of it. Tissue is ground with a mortar and pestle at room temperature, without liquid nitrogen, so grinding takes longer and the tissue warms up. Thick homogenate is drawn through a pipette tip. Then, after CI is added, the tube is vortexed for 30 seconds, right when the DNA is already out of the cells. According to Healey et al. (2014), mechanical force such as vortexing tears DNA strands and produces broad, poorly resolved bands; in their protocol every mixing step is a gentle inversion.

Nucleases are the second cause. EDTA restrains DNase, but if tissue is ground for a long time before the buffer soaks in evenly, the enzymes still have time to work. A smear alone cannot tell you which of the two causes is at play.

### 4.2. Signal in the wells: trapped nucleic acid

EtBr fluoresces when it intercalates between DNA base pairs (Lee et al., 2012); protein on its own cannot produce this signal. The glow in the well is therefore nucleic acid that could not enter the gel. It may be held back by protein left after a single extraction, by polysaccharides that make the sample viscous, or simply because the DNA is very large and tangled. This is an inference from how the stain works, not a measurement. The cheapest check is A260/A280: a ratio clearly below 1.8 suggests protein or phenol contamination (Thermo Fisher Scientific, 2009).

### 4.3. The bright zone at the bottom: RNA, possibly with polysaccharide

CTAB buffer lyses RNA as well, and isopropanol precipitates RNA together with DNA. Without RNase, the RNA enters the gel and runs far toward the bottom because it is much shorter than genomic DNA. Healey et al. (2014) add a useful detail: RNA gives bands at a range of sizes along the gel, while polysaccharides run fast and collect at the bottom as a diffuse fluorescent mass. The bright bottom zone is therefore mostly RNA, but polysaccharide cannot be ruled out. To tell them apart, treat part of a sample with RNase A and run it next to an untreated aliquot: whatever disappears is RNA.

### 4.4. Faint bands: little DNA reaches the well

Each well receives only 2 µl of a 30–100 µl DNA solution, about 2–7% of the yield. Tissue type matters too, and small pellets wash away easily when the ethanol is poured off. For a point of comparison, the modified CTAB protocol of Allen et al. (2006) yields about 5–30 µg of DNA from 200 mg of fresh tissue; scaled to 50 mg of tissue, that is only about 1.25–7.5 µg before any losses. Faint bands in some lanes are therefore nothing unusual.

### 4.5. Comparison with a reference protocol

Table 4 compares the shortened protocol with the CTAB protocol of Healey et al. (2014), which yields DNA suitable for next-generation sequencing ([NGS](/en/blog/giai-trinh-tu-the-he-moi-ngs-va-genomics/)) from species rich in phenolics and polysaccharides.

**Table 4.** Shortened protocol compared with the CTAB protocol of Healey et al. (2014)

| Point of comparison | Shortened protocol | Healey et al. (2014) |
| --- | --- | --- |
| Tissue/buffer ratio | 50 mg / 1 ml | 1 g / 10 ml |
| Grinding | Mortar and pestle, room temperature | In liquid nitrogen, to a fine powder |
| Incubation | 65 °C, 15 minutes | 65 °C, 30 minutes–1 hour, inverted every 10 minutes; tissue debris spun out |
| Reducing agent, PVP | None | 0.3% β-mercaptoethanol; PVP optional |
| CI extraction | Once, vortex 30 seconds | Twice, gentle inversion for 5 minutes each |
| RNase | None | 5 µl RNase A at 10 mg/ml, 37 °C, 15 minutes, between the two extractions |
| Precipitation | Isopropanol 0.6 volume, 5 minutes on ice | ½ volume 5 M NaCl + 3 volumes cold 95% ethanol, −20 °C, 1 hour |

The differences fall exactly on the steps linked to the gel symptoms. Table 5 pulls those links together.

**Table 5.** Troubleshooting a gel of CTAB-extracted DNA

| Symptom | Likely cause | Fix | Source |
| --- | --- | --- | --- |
| Smear | Shear during grinding, vortexing, pipetting; nucleases | Liquid nitrogen or quick grinding on ice; gentle inversion; wide-bore tips | Healey et al. (2014) |
| Bright well | Nucleic acid held back by protein or polysaccharide | Second CI extraction; measure A260/A280 | Thermo Fisher Scientific (2009) |
| Bottom of gel, with bands | RNA | RNase A incubation at 37 °C | Healey et al. (2014) |
| Bottom of gel, diffuse mass | Polysaccharide | Reprecipitate in 1.0–2.5 M NaCl | Fang et al. (1992) |
| Faint band | Little tissue, low loading, lost pellet | More tissue, load more, pour ethanol off carefully | Allen et al. (2006) |
| Brown extract, no DNA | Oxidized polyphenols | β-mercaptoethanol; consider PVP | Healey et al. (2014); Porebski et al. (1997) |

### 4.6. Improvements, ordered by cost

First comes an **RNase A incubation**: Healey et al. (2014) add 5 µl of 10 mg/ml RNase A and incubate at 37 °C for 15 minutes, placing it between the two CI extractions so the second extraction also removes the enzyme. Second is a **second CI extraction**, with the same reagents and just one more mix and one more spin. Third costs almost nothing: **gentle inversion instead of vortexing**, wide-bore tips, and quick grinding on ice when liquid nitrogen is not available.

The other two improvements depend on the tissue. For polyphenol-rich tissue, β-mercaptoethanol acts as a reducing agent that keeps phenolics from oxidizing. The Healey et al. (2014) protocol did not need PVP, and the authors suggest this was most likely thanks to β-mercaptoethanol and the step that spins out tissue debris. PVP does not always help either: Abdel-Latif and Osman (2017) added 1% PVP to a CTAB protocol for maize kernels and got no DNA band at all on the gel. For polysaccharide-rich tissue, a single reprecipitation in 1.0–2.5 M NaCl removes most of the polysaccharide; at 3.0 M the salt itself precipitates (Fang et al., 1992).

Last comes **spectrophotometry**. An A260/A280 of about 1.8 is generally accepted as pure DNA and about 2.0 as pure RNA; A260/A230 is usually about 2.0–2.2, and a markedly lower ratio points to contaminants that absorb at 230 nm, such as EDTA, carbohydrates or phenol (Thermo Fisher Scientific, 2009). These ratios have limits. The pH and ionic strength of the measuring solution shift A260/A280 (Wilfinger et al., 1997), and the reliability of A260/A280 as a purity measure was questioned long ago (Glasel, 1995). The thresholds are not absolute either: *Corymbia* samples with an A260/A230 of about 1.3–1.4 still sequenced well (Healey et al., 2014). Read the gel and the spectrophotometer results together.

## 5. From DNA to PCR

CTAB-extracted DNA usually ends up as a PCR template, and leftover contaminants act as PCR inhibitors. Polysaccharides inhibit Taq polymerase (Fang et al., 1992) and RAPD reactions (Pandey et al., 1996). More broadly, PCR inhibitors are highly diverse and can cause false-negative results (Schrader et al., 2012). In principle, a sheared sample can still amplify short targets, since PCR only needs template molecules longer than the target. If PCR fails on CTAB-extracted DNA, suspect contaminants before you suspect the primers. The reaction itself is covered in [PCR basics](/en/blog/cac-van-de-co-ban-polymerase-chain-reaction/).

## 6. Limitations

The assessment is qualitative and gel-based only, with no spectrophotometry or yield data. Each sample was extracted once and run in a single lane, with no technical replicates. Tissue types varied, the image is low resolution, and post-run staining can make signal uneven across lanes. The explanations in section 4 are therefore hypotheses. Testing them would mean repeated extractions from one leaf type, with and without RNase A, spectrophotometric measurements, and a comparison using [statistical hypothesis testing](/en/blog/kiem-dinh-gia-thiet-thong-ke-trong-nghien-cuu-sinh-hoc/).

## 7. Conclusion

The shortened CTAB protocol recovers total DNA from most samples, but the DNA is not intact enough or clean enough for demanding applications. Each symptom on the gel points back to a step that was cut: smearing to mechanical force, bright wells to a single extraction, the bright bottom zone to the missing RNase step. On your next extraction, start with the three cheapest changes: an RNase A incubation, a second chloroform:isoamyl alcohol extraction, and gentle inversion instead of vortexing. Then measure A260/A280 and A260/A230, so you know how clean the sample is from numbers rather than by eye alone.

## Frequently asked questions

### Does isoamyl alcohol precipitate DNA?

No. In chloroform:isoamyl alcohol 24:1, the isoamyl alcohol prevents foaming and makes the interface between the two phases easier to see (NIJ, 2023a). DNA precipitates with isopropanol or ethanol in the presence of a monovalent cation such as Na⁺.

### Why wash the DNA pellet with 70% ethanol instead of absolute ethanol?

The wash needs water to pull salt off the pellet. The roughly 30% water in 70% ethanol does that job, while the ethanol concentration stays high enough to keep the DNA from redissolving.

### What A260/A280 and A260/A230 values indicate clean DNA?

An A260/A280 of about 1.8 for clean DNA, and an A260/A230 usually around 2.0–2.2 (Thermo Fisher Scientific, 2009). These are reference points, not hard cutoffs; section 4.6 covers their limits.

## Appendix: making 100 ml of CTAB buffer

```python
import pandas as pd

V_final_ml = 100  # volume of CTAB buffer to prepare

# C1·V1 = C2·V2  →  V1 = C2·V2 / C1
stocks = pd.DataFrame({
    "component": ["Tris-HCl pH 8", "EDTA pH 8", "NaCl"],
    "stock (M)": [1.0, 0.5, 5.0],
    "final (M)": [0.100, 0.020, 1.4],
})
stocks["take (ml)"] = stocks["final (M)"] * V_final_ml / stocks["stock (M)"]
print(stocks)

ctab_g = 2 / 100 * V_final_ml          # 2% (w/v) = 2 g/100 ml
print(f"CTAB: {ctab_g:.1f} g; add water to {V_final_ml} ml")
```

Result: 10 ml of 1 M Tris-HCl, 4 ml of 0.5 M EDTA, 28 ml of 5 M NaCl and 2 g of CTAB, made up to 100 ml with water.

## References

- Abdel-Latif, A., & Osman, G. (2017). Comparison of three genomic DNA extraction methods to obtain high DNA quality from maize. *Plant Methods, 13*, 1. https://doi.org/10.1186/s13007-016-0152-4
- Allen, G. C., Flores-Vergara, M. A., Krasynanski, S., Kumar, S., & Thompson, W. F. (2006). A modified protocol for rapid DNA isolation from plant tissues using cetyltrimethylammonium bromide. *Nature Protocols, 1*(5), 2320–2325. https://doi.org/10.1038/nprot.2006.384
- Fang, G., Hammar, S., & Grumet, R. (1992). A quick and inexpensive method for removing polysaccharides from plant genomic DNA. *BioTechniques, 13*(1), 52–54, 56. https://pubmed.ncbi.nlm.nih.gov/1503775/
- Glasel, J. A. (1995). Validity of nucleic acid purities monitored by 260nm/280nm absorbance ratios. *BioTechniques, 18*(1), 62–63. https://pubmed.ncbi.nlm.nih.gov/7702855/
- Healey, A., Furtado, A., Cooper, T., & Henry, R. J. (2014). Protocol: A simple method for extracting next-generation sequencing quality genomic DNA from recalcitrant plant species. *Plant Methods, 10*, 21. https://doi.org/10.1186/1746-4811-10-21
- Lee, P. Y., Costumbrado, J., Hsu, C.-Y., & Kim, Y. H. (2012). Agarose gel electrophoresis for the separation of DNA fragments. *Journal of Visualized Experiments, 62*, e3923. https://doi.org/10.3791/3923
- Murray, M. G., & Thompson, W. F. (1980). Rapid isolation of high molecular weight plant DNA. *Nucleic Acids Research, 8*(19), 4321–4326. https://doi.org/10.1093/nar/8.19.4321
- National Institute of Justice. (2023a, July 6). *Removal of denatured proteins*. DNA Extraction and Quantitation for Forensic Analysts. https://nij.ojp.gov/nij-hosted-online-training-courses/dna-extraction-and-quantitation-forensic-analysts/organic-extraction/organic-extraction-process/removal-denatured-proteins
- National Institute of Justice. (2023b, July 6). *Solubilization of stain components*. DNA Extraction and Quantitation for Forensic Analysts. https://nij.ojp.gov/nij-hosted-online-training-courses/dna-extraction-and-quantitation-forensic-analysts/organic-extraction/organic-extraction-process/solubilization-stain-components
- Pandey, R. N., Adams, R. P., & Flournoy, L. E. (1996). Inhibition of random amplified polymorphic DNAs (RAPDs) by plant polysaccharides. *Plant Molecular Biology Reporter, 14*(1), 17–22. https://doi.org/10.1007/BF02671898
- Porebski, S., Bailey, L. G., & Baum, B. R. (1997). Modification of a CTAB DNA extraction protocol for plants containing high polysaccharide and polyphenol components. *Plant Molecular Biology Reporter, 15*(1), 8–15. https://doi.org/10.1007/BF02772108
- Rogers, S. O., & Bendich, A. J. (1985). Extraction of DNA from milligram amounts of fresh, herbarium and mummified plant tissues. *Plant Molecular Biology, 5*(2), 69–76. https://doi.org/10.1007/BF00020088
- Schneider, C. A., Rasband, W. S., & Eliceiri, K. W. (2012). NIH Image to ImageJ: 25 years of image analysis. *Nature Methods, 9*(7), 671–675. https://doi.org/10.1038/nmeth.2089
- Schrader, C., Schielke, A., Ellerbroek, L., & Johne, R. (2012). PCR inhibitors – occurrence, properties and removal. *Journal of Applied Microbiology, 113*(5), 1014–1026. https://doi.org/10.1111/j.1365-2672.2012.05384.x
- Thermo Fisher Scientific. (2009). *260/280 and 260/230 ratios* (Technical Bulletin T042, Rev. 3/09). https://agtc.umd.edu/files/Note-on-the-260_280-and-260_230-Ratios.pdf
- Varma, A., Padh, H., & Shrivastava, N. (2007). Plant genomic DNA isolation: An art or a science. *Biotechnology Journal, 2*(3), 386–392. https://doi.org/10.1002/biot.200600195
- Wilfinger, W. W., Mackey, K., & Chomczynski, P. (1997). Effect of pH and ionic strength on the spectrophotometric assessment of nucleic acid purity. *BioTechniques, 22*(3), 474–481. https://doi.org/10.2144/97223st01
