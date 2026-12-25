---
title: >-
  L-methioninase from an endophytic fungus: from purification table to drug
  candidate
type: article
tags:
  - article
  - biology
  - enzymology
  - l-methioninase
  - cancer-metabolism
section: Sinh học
folder: Sinh học / Biology Project and Lab Report / Enzymology
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Sinh học/BV - 05 - Thuyết trình
  L-methioninase từ Trichoderma harzianum (EN).md
url: >-
  /en/blog/phan-tach-va-xac-dinh-dac-tinh-l-methioninase-tu-trichoderma-harzianum/
topic: biology
updated: '2026-12-25'
date: '2026-12-25'
status: draft
order: 5
lang: en
translationUrl: /blog/phan-tach-va-xac-dinh-dac-tinh-l-methioninase-tu-trichoderma-harzianum/
translationTitle: >-
  L-methioninase từ nấm nội sinh: từ bảng tinh sạch đến ứng viên thuốc chống ung
  thư
description: >-
  L-methioninase as an anticancer enzyme: the Hoffman effect, U versus katal,
  the DTNB assay, protein quantitation, and the gaps before clinical trials.
isIndex: false
---
L-methioninase (methionine γ-lyase, EC 4.4.1.11) is a pyridoxal 5′-phosphate-dependent enzyme that cleaves L-methionine into α-ketobutyrate, ammonia, and methanethiol. Stripping methionine out of the bloodstream is therefore a therapeutic strategy aimed straight at a metabolic weakness of tumors. A 2023 study isolated this enzyme from the endophytic fungus *Trichoderma harzianum* living inside two wild medicinal plants and reported a specific activity of 71.3 U/mg in the paper's own units, after 6.6-fold purification, 48.2% recovery, and an IC₅₀ of 5.0 µg/mL against the MCF-7 breast cancer line (Ashkan et al., 2023). This review rebuilds the mechanistic case for methionine depletion therapy, then re-reads the four measurements that decide what any purification table is worth: the activity unit, assay specificity, the working range of the protein assay, and the criteria for purity. It is written for senior undergraduates and graduate students in biology, biotechnology, biochemistry, and pharmacy who have to read and critique enzymology papers on their own.

<div class="callout callout-note">
<p class="callout-title">Quick summary</p>

- Methionine-dependent cancer cells are not unable to make methionine; they burn SAM on transmethylation reactions faster than they can regenerate it. That is the Hoffman effect.
- The international convention: 1 U = 1 µmol·min⁻¹ = 16.67 nkat, and the katal is 1 mol·s⁻¹ (BIPM, 2019). A definition of "1 mole of product per minute" far exceeds the substrate present in the tube.
- The DTNB assay measures free thiols in general, not methanethiol specifically, and a heat-killed control does not rule out other thiol sources.
- The biuret method was built for proteins at the mg/mL level, so readings at 12–13 µg/mL are not reliable enough to serve as the denominator of a specific activity.
- As of December 25, 2026, ClinicalTrials.gov lists only two methioninase studies; both are Phase I/IIa and both deliver the enzyme inside bacteria rather than as purified protein.

</div>

## 1. An enzyme that cleaves methionine, and the question of 71.3 U/mg

L-methioninase catalyzes a γ-elimination: one molecule of L-methionine is split into α-ketobutyrate, ammonia, and methanethiol, with pyridoxal 5′-phosphate (PLP) bound in the active site as coenzyme (Ashkan et al., 2023). The enzyme occurs in bacteria, fungi, yeasts, and some protozoa, but **not in mammals**. That absence is the foundation of the therapeutic idea: put a catalytic activity the human body does not have into the bloodstream and use it to strip out an essential amino acid.

```mermaid
flowchart TB
    A["L-methionine<br/>C₅H₁₁NO₂S"] --> B["L-methioninase<br/>EC 4.4.1.11, PLP-dependent"]
    B --> C["α-ketobutyrate"]
    B --> D["NH₃"]
    B --> E["Methanethiol<br/>CH₃SH"]
```

**Figure 1.** The γ-elimination reaction catalyzed by L-methioninase (Ashkan et al., 2023).

Ashkan and colleagues (2023) followed a familiar route in applied enzymology: screen microbial sources, culture them, precipitate with ammonium sulfate, run gel filtration and SDS-PAGE, then test cytotoxicity on a cancer cell line.

The figure 71.3 U/mg only means something once you know what U is. In the methods, one unit is defined as the amount of enzyme releasing **1 mole** of methanethiol per minute. The reaction mixture is 1 mL containing 20 mM L-methionine, which is 2 × 10⁻⁵ mol of substrate. One enzyme unit under that definition would consume every molecule of substrate in the tube in 1.2 thousandths of a second. Read literally, 71.3 U/mg is 71.3 moles of product per minute per milligram of protein, roughly three million times more than the substrate available in the tube.

A missing "µ" is almost certainly the explanation. But that missing character is not a typographic detail: it decides whether the table can be compared with any other paper. This article therefore has two layers: the background science of why methionine depletion is selective, and a methodological critique of the four measurements every purification table rests on. The running argument is that the endophytic-fungus screening is a real, reproducible contribution, while the quantitation is not yet solid enough to rank this enzyme alongside other L-methioninases.

## 2. Why methionine depletion is selective: the Hoffman effect

The most common explanation is that methionine is an essential amino acid and cancer cells need a lot of it to proliferate. That is true, but it does not explain selectivity: methionine is essential for *every* animal cell, so if that were the whole mechanism, depletion would kill normal cells too.

The real mechanism sits elsewhere. Many cancer cell lines and primary human tumors have an **absolute requirement for exogenous methionine**, while normal cells tolerate methionine restriction relatively well (Cellarier et al., 2003). The key point: methionine-dependent cancer cells **can still synthesize** methionine endogenously from homocysteine, yet they stop proliferating when the external supply is cut. Under methionine restriction they show low S-adenosylmethionine (SAM), high S-adenosylhomocysteine (SAH), and a collapsed SAM/SAH ratio, whereas normal cells in the same conditions keep SAM at normal levels (Hoffman, Stern, et al., 2019).

The cause is attributed to an **elevated overall rate of transmethylation**: cancer cells spend SAM on methyl-transfer reactions faster than they can regenerate it, so the SAM pool runs dry even though the synthetic flux keeps running. This phenomenon is called methionine addiction, or the **Hoffman effect**, by analogy with the Warburg effect for glucose (Hoffman, Stern, et al., 2019; Abo Qoura et al., 2024).

To see where the enzyme cuts in, you need the whole cycle. Methionine is activated to SAM; SAM donates a methyl group to DNA, RNA, proteins, and many small substrates, becoming SAH; SAH is hydrolyzed to homocysteine; homocysteine is either remethylated back to methionine (requiring vitamin B12 and folate) or routed down transsulfuration to cystathionine and then cysteine (Sanderson et al., 2019).

```mermaid
flowchart TB
    M["Methionine"] --> S["SAM"]
    S -->|"methyl donation"| H["SAH"]
    H --> C["Homocysteine"]
    C -->|"remethylation<br/>(B12, folate)"| M
    C -->|"transsulfuration"| Y["Cystathionine → cysteine"]
    L["L-methioninase<br/>cleaves exogenous methionine"] -.->|"removes the input"| M
```

**Figure 2.** The methionine–SAM–SAH–homocysteine cycle and where L-methioninase cuts in (after Sanderson et al., 2019).

Seen this way, L-methioninase inhibits no enzyme in the cycle. It works more crudely: it destroys the input substrate in plasma. Normal cells compensate by remethylating homocysteine; methionine-dependent cells cannot compensate fast enough.

## 3. From the SAM/SAH ratio to cell cycle arrest

Several steps separate "low SAM" from "dead cell," and this is where summaries tend to skip ahead.

**The first step is epigenetic.** SAM is the methyl donor for every histone methyltransferase, so a depleted SAM pool reaches directly into the gene expression program. Under methionine restriction created by recombinant methioninase (rMETase), H3K4me3 and H3K9me3 levels fall sharply in lung and colon cancer lines but stay essentially unchanged in normal human fibroblasts; those normal fibroblasts also tolerate rMETase about ten times better (Yamamoto et al., 2020). This is the piece that explains why the toxicity is selective at the molecular level, not merely at the level of proliferation rate.

**The second step is the cell cycle.** When methionine in the medium is replaced by its direct precursor homocysteine, SV40-transformed human fibroblasts stop proliferating in a reversible way, and flow cytometry shows cells accumulating in S and G2 (Hoffman & Jacobsen, 1980). This is the primary source for the frequent claim that methionine-starved cancer cells arrest in late S–G2; the apoptosis part of later descriptions comes from other studies and was not part of the 1980 observation.

**The third step is in vivo and in humans.** Dietary methionine restriction alters the response to chemotherapy and radiotherapy in mouse models and measurably shifts one-carbon metabolism in human volunteers (Gao et al., 2019). That is the highest level of evidence currently available for the principle.

Systemic methionine restriction is not harmless either. C57BL/6 mice on a methionine- and choline-deficient diet lose their hair after 14 days, and the hair grows back only when methionine is restored, not when homocysteine is given instead (Kubota et al., 2024). Hair follicles, like tumors, depend on a high proliferation rate; "selective" therefore does not mean "harmless to every tissue."

**Table 1.** The evidence ladder for methionine restriction therapy

| Level of evidence | Main observation | Source |
|---|---|---|
| Cells, mechanism | Low SAM, high SAH, collapsed SAM/SAH ratio in methionine-dependent cells | Hoffman, Stern, et al. (2019) |
| Cells, epigenetics | H3K4me3 and H3K9me3 unstable in cancer cells, stable in normal cells | Yamamoto et al. (2020) |
| Cells, cell cycle | Reversible arrest in S and G2 | Hoffman & Jacobsen (1980) |
| Animals | Dietary methionine alters treatment response | Gao et al. (2019) |
| Animals, adverse effects | Hair loss after 14 days in C57BL/6 mice | Kubota et al. (2024) |
| Humans | Shift in one-carbon metabolism in volunteers; isolated case reports; two Phase I/IIa trials recruiting, no published results | Gao et al. (2019); Han et al. (2020); ClinicalTrials.gov (2026) |

## 4. Endophytic fungi as an enzyme source: the strongest part of the study

The screening work of Ashkan and colleagues (2023) is well designed and worth learning from.

Endophytic fungi live inside healthy plant tissue without causing disease and are a rich source of bioactive compounds. To make sure the isolates were genuine endophytes rather than surface contaminants, the authors used a multi-step surface sterilization: a 10-minute wash, 1 cm segments, 1 minute in 75% ethanol, 3 minutes in 5% sodium hypochlorite, 30 seconds in 75% ethanol, then a rinse in sterile distilled water. Leaf and stem samples from two medicinal plants, *Astragalus annularis* and *Calotropis procera*, yielded **78 endophytic fungal isolates across 11 species and 8 genera**, with *Aspergillus* and *Trichoderma* dominating.

The qualitative screen used a medium with methionine as the sole nitrogen source plus 0.07% phenol red as a pH indicator: ammonia released by the reaction alkalinizes the medium and produces a pink halo around the colony. This is a cheap, fast assay built on sound chemistry. Its limit should be stated just as clearly: the pink color reports **ammonia**, not L-methioninase specifically. Any deaminase activity acting on methionine gives the same result, so the quantitative step downstream is what actually discriminates. The logic is identical to screening plates for lipase- or protease-producing microbes: the indicator halo tells you which isolate to measure next, not how much enzyme it makes (→ [lipase from *Pseudomonas brenneri*](/en/blog/danh-gia-hoat-tinh-cua-enzyme-lipase-tu-pseudomonas-brenneri-va-ung-dung-trong-t/)).

Nine *T. harzianum* isolates went into the quantitative round. Isolates 4 and 8, with the strongest halos and the highest biomass, were selected for purification; both were identified with the ITS1/ITS4 primer pair and deposited in GenBank under accession numbers MZ675363 and MZ675362 (Ashkan et al., 2023). The ITS region of rDNA is the standard DNA barcode for fungi (Schoch et al., 2012), so this was the right choice.

The purified enzyme was also reasonably well characterized: active across pH 5–9 with a maximum at pH 8 (crude preparation: pH 8.5); stable between pH 6.0 and 9.0 after 24 hours of incubation; a temperature optimum of 35 °C (crude preparation: 40 °C); about 80% of activity retained over 120 minutes below 40 °C and complete loss after one hour at 70 °C. With 1 mM EDTA, 95% of activity remained, consistent with an enzyme that needs no metal ion.

## 5. Measurement one: the activity unit, U and katal

The screening answers the question of where to get the enzyme. The next four sections ask a different one: how trustworthy are the numbers describing it. Start with units, the easiest thing to get wrong and the easiest to check.

The international convention is explicit. Resolution 12 of the 21st General Conference on Weights and Measures in 1999 noted that the "unit," symbol U, is a non-SI unit equal to **1 µmol·min⁻¹**, in wide use in medicine and biochemistry since 1964, and then adopted the special name **katal** (symbol kat) for the SI unit mol·s⁻¹ used to express catalytic activity (BIPM, 2019). The conversion follows immediately:

$$1\ \text{U} = 1\ \frac{\mu\text{mol}}{\text{min}} = \frac{10^{-6}}{60}\ \frac{\text{mol}}{\text{s}} = 16.67\ \text{nkat}$$

This is the same convention you use when measuring lipase activity with p-nitrophenyl palmitate, where one unit is the amount of enzyme releasing 1 µmol of p-nitrophenol per minute under defined assay conditions (→ [lipase activity with p-NPP](/en/blog/hoat-do-enzyme/)). The convention only helps if it is reported in full: alongside the number you need the substrate, the temperature, and the pH of the measurement.

In the 2023 study, one unit is defined as the amount of enzyme releasing 1 mole of methanethiol per minute, off the convention by a factor of 10⁶. In the section describing the ammonia measurement with Nessler's reagent, the unit becomes the amount of enzyme releasing **one mole of ammonia per hour**: two definitions in the same paper, differing in both order of magnitude and time denominator, and the results tables do not say which measurement each U value belongs to.

The problem is not a single missing character. It is that **some quantities remain readable and others do not**:

- **Fold purification** and **recovery (%)** are ratios of two numbers in the same unit, so as long as one unit, however wrong, is used consistently at every step, the ratio is unaffected. Those two columns still read.
- **Absolute activity** and **specific activity** do not: 71.3 U/mg means something only once you know whether U is µmol/min or mol/h.

The most plausible assumption is that U here still means µmol/min. Table 2 converts on that assumption.

**Table 2.** The purification table of Ashkan et al. (2023), recomputed and converted to katal (assuming 1 U = 1 µmol·min⁻¹)

| Step | Isolate | Total activity (U) | Specific activity (U/mg → µkat/mg) | Fold (reported → recomputed) | Recovery (reported → recomputed) |
|---|---|---|---|---|---|
| Crude enzyme | 4 | 3233 | 10.1 → 0.168 | 1 → 1.00 | 100% → 100% |
| 70% ammonium sulfate | 4 | 3100 | 13.5 → 0.225 | 1.33 → 1.34 | 95.8% → 95.9% |
| Sephadex G-200 | 4 | 1551 | 70.6 → 1.177 | 6.9 → 6.99 | 47.9% → 48.0% |
| Crude enzyme | 8 | 3303 | 10.78 → 0.180 | 1 → 1.00 | 100% → 100% |
| 70% ammonium sulfate | 8 | 3163 | 14.1 → 0.235 | 1.30 → 1.31 | 95.7% → 95.8% |
| Sephadex G-200 | 8 | 1594 | 71.3 → 1.188 | 6.6 → 6.61 | 48.2% → 48.3% |

*The µkat/mg column holds only if 1 U = 1 µmol·min⁻¹; the original paper defines U differently, as discussed above.*

The recomputed values match the published ones within rounding; the one real difference is the fold value for isolate 4, where 70.6 ÷ 10.1 = 6.99 rather than 6.9. The code below reproduces the whole table:

```python
import pandas as pd

pur = pd.DataFrame({
    "step": ["Crude enzyme", "70% ammonium sulfate", "Sephadex G-200"],
    "U_4": [3233, 3100, 1551], "U_8": [3303, 3163, 1594],
    "sp_4": [10.1, 13.5, 70.6], "sp_8": [10.78, 14.1, 71.3],
})
for s in ("4", "8"):
    pur[f"fold_{s}"] = (pur[f"sp_{s}"] / pur[f"sp_{s}"].iloc[0]).round(2)
    pur[f"yield_{s}"] = (100 * pur[f"U_{s}"] / pur[f"U_{s}"].iloc[0]).round(1)
    pur[f"protein_mg_{s}"] = (pur[f"U_{s}"] / pur[f"sp_{s}"]).round(1)   # implied total protein
    pur[f"ukat_mg_{s}"] = (pur[f"sp_{s}"] * 1e-6 / 60 * 1e6).round(3)    # assuming U = µmol/min
print(pur.to_string(index=False))
```

![Specific activity (bars, left axis) and cumulative recovery (lines, right axis) across the two purification steps, built from Table 4 of Ashkan et al](/vault-assets/bv-05-thuyet-trinh-l-methioninase-tu-tricho-1-en-514d8463.webp)

**Figure 3.** Specific activity (bars, left axis) and cumulative recovery (lines, right axis) across the two purification steps, built from Table 4 of Ashkan et al. (2023).

Figure 3 shows a very familiar shape for a two-step purification: ammonium sulfate precipitation keeps almost all the activity but purifies very little, because it separates proteins by solubility in concentrated salt (→ [properties of proteins](/en/blog/xac-dinh-mot-so-tinh-chat-cua-protein/)); gel filtration is what raises specific activity fivefold, at the cost of half the total activity.

<div class="callout callout-warning">
<p class="callout-title">Three quick tests for any purification table</p>

- Divide the specific activity at each step by the specific activity of the crude enzyme: does the result match the fold column?
- Divide total activity by specific activity: does the implied protein amount match the measured protein, and is it smaller than the biomass?
- Read the unit definition, then multiply it by the substrate actually present in the tube: can the reaction even run for the incubation time?

</div>

## 6. Measurement two: what the DTNB assay actually measures

Activity was measured by the method of Laakso and Nurmikko (1976): the methanethiol produced reacts with 5,5′-dithio-bis-2-nitrobenzoic acid (DTNB) to form yellow thionitrobenzoate, read at 420 nm, with a standard curve built from sodium methanethiolate.

The principle comes from Ellman (1959), and the title of that original paper states its scope correctly: DTNB measures **sulfhydryl groups**, meaning every free thiol in the mixture. Laakso and Nurmikko (1976) called their method an assay for **demethiolating activity**, meaning it measures the thiol produced and inferring activity from it, without identifying methanethiol.

```mermaid
flowchart TB
    A["Methanethiol from<br/>L-methioninase"] --> D["DTNB"]
    B["H₂S from<br/>desulfhydrase activity"] --> D
    C["Background thiols: cysteine,<br/>glutathione in crude extract"] --> D
    D --> E["Yellow TNB²⁻, read at 412–420 nm"]
```

**Figure 4.** Three different thiol sources feeding the same colorimetric signal.

In a crude enzyme preparation from fungal culture fluid, at least three thiol sources coexist: methanethiol from the target reaction; hydrogen sulfide from desulfhydrase activity on cysteine; and free thiols already present in the culture medium. The control used in the study was enzyme heat-inactivated at 95 °C for 30 minutes. That control rules out spontaneous chemical reaction between mixture components and DTNB, and it rules out the background signal of the tube. It does **not** rule out the possibility that another enzyme, equally heat-labile, also produces thiol from a different substrate in the crude preparation.

Three additional controls would close the argument: a **no-substrate** tube (enzyme, buffer, DTNB) to measure the preparation's own thiol background; a tube with **L-cysteine in place of methionine** to estimate the contribution of desulfhydrase activity; and an independent product confirmation, such as α-ketobutyrate by the MBTH method or ammonia with Nessler's reagent. The study describes both alternative measurements but presents no data comparing them.

The chemistry of the assay also touches another experiment. In the inhibitor screen, the enzyme was incubated with 1 mM 2-mercaptoethanol and 1 mM cysteine and then measured with the same standard assay; the residual activities of 56% and 57% were read as evidence that the enzyme requires a disulfide bond. But the standard assay mixture contains only 0.25 mM DTNB, while the two added compounds are free thiols at four times that concentration: they react with DTNB before the enzyme can do anything. The reading at 420 nm then no longer reflects enzyme activity alone, so the conclusion about disulfide bonds needs a measurement that does not use thiol as its indicator.

## 7. Measurement three: biuret protein quantitation at the microgram level

Specific activity is a fraction. Section 5 was about the numerator; this section is about the denominator.

Protein concentration was measured with biuret reagent, read at 540 nm, against a bovine serum albumin standard curve. The biuret reaction relies on the complex formed between peptide bonds and Cu²⁺ in alkaline conditions, in the same family as the familiar color reactions used to detect protein qualitatively (→ [qualitative analysis of amino acids and proteins](/en/blog/phan-tich-dinh-tinh-amino-acid-va-protein/)). The original publication by Gornall, Bardawill, and David (1949) developed the method for **serum protein**, that is, at the milligram-per-milliliter level. That is the range where the reaction gives a linear, readable signal.

The reported values: purified preparation protein of 12.23 µg/mL for isolate 4 and 12.13 µg/mL for isolate 8, with crude preparations at 13.36 and 12.75 µg/mL. Two comments.

**First, the µg/mL level sits two to three orders of magnitude below the working range of the biuret method.** At that concentration the absorbance barely separates from background and the relative error is large. Two suitable methods have been available for decades: Bradford (1976), based on protein binding to Coomassie Brilliant Blue G-250 and designed precisely for microgram quantities; and the BCA method of Smith et al. (1985), comparably sensitive and more tolerant of detergents. The methods section also cites an albumin standard curve after Smith et al. (1985) while the measurement itself is biuret. The two chemistries are completely different, and so are the two working ranges.

**Second, that protein figure does not agree with the specific activity column in the same paper.** Specific activity is activity divided by protein, so dividing the other way gives the protein amount that column implies. For isolate 8: 282.9 U/mL ÷ 10.78 U/mg = 26.2 mg/mL. Compared with the 12.75 µg/mL measured by biuret, the two numbers differ by a factor of about 2,000. The same test across all nine isolates in the screening table produces a second, even more visible contradiction. The implied protein falls between 26 and 41 mg/mL, while the **dry biomass** from the same cultures is only 3.35–5.30 mg/mL. Taken isolate by isolate, the ratio of implied protein to dry weight is 5.0–9.9 fold. Culture fluid cannot contain that much more extracellular protein than the total biomass that produced it.

![Measured dry weight versus the protein implied by activity divided by specific activity, nine T](/vault-assets/bv-05-thuyet-trinh-l-methioninase-tu-tricho-2-en-57eb4a99.webp)

**Figure 5.** Measured dry weight versus the protein implied by activity divided by specific activity, nine *T. harzianum* isolates; log vertical axis. Data from Table 2 of Ashkan et al. (2023); the division is this article's own.

The contradiction can be read several ways: the two columns may use different denominators that the table fails to annotate, they may have been measured at different dilutions, or it may simply be a transcription error. The published data are not enough to decide, and that is precisely the problem.

**Table 3.** Three commonly used protein quantitation methods

| Method | Principle | Typical working range | Points to watch | Source |
|---|---|---|---|---|
| Biuret, 540 nm | Cu²⁺ complex with peptide bonds in alkali | milligrams per milliliter | Built for serum protein; little interference but low sensitivity | Gornall et al. (1949) |
| Bradford, 595 nm | Coomassie Brilliant Blue G-250 binding to protein | micrograms | Designed for microgram quantities; detergents interfere | Bradford (1976) |
| BCA, 562 nm | Cu²⁺ reduced to Cu⁺, then complexed with bicinchoninic acid | micrograms | Sensitive, more tolerant of detergents | Smith et al. (1985) |

The errors in sections 5 and 7 compound rather than cancel: the numerator has an undetermined unit, the denominator was measured outside its reliable range. Specific activity, and every comparison based on specific activity, therefore carries an error of unknown size.

## 8. Measurement four: does "a single 48 kDa band" prove purity?

After gel filtration, Coomassie-stained SDS-PAGE showed a single band at about 48 kDa, and this was taken as evidence of complete purification. One band is a necessary condition, but three reasons keep it from being sufficient. First, Coomassie staining has a finite detection threshold; contaminants below it are present without showing a band. Second, two different proteins can comigrate at the same apparent mass. Third, denaturing SDS-PAGE says nothing about the oligomeric state of the enzyme under native conditions: L-methionine γ-lyase from *Pseudomonas putida* is a homotetramer with a solved crystal structure (Motoshima et al., 2000), and the recombinant form of that enzyme is described as a homotetramer of about 172 kDa, implying a subunit of roughly 43 kDa (Tan et al., 1998). A 48 kDa band is therefore **consistent** with a tetrameric enzyme but does not demonstrate one.

A sufficient evidence set for a purity claim has three pieces: mass spectrometry (peptide mass fingerprint or LC-MS/MS) to identify the protein in the band (→ [proteomics and protein structure](/en/blog/proteomics-va-cau-truc-protein/)); analytical gel filtration or SEC-MALS to determine the native mass; and absorbance spectra at 280 and 420 nm to confirm bound PLP, that is, that the preparation is holoenzyme rather than apoenzyme, exactly as El-Sayed and colleagues (2012) did for the *Aspergillus flavipes* L-methioninase. A complete counterexample is the purification of the PQM protease from spider venom, where MALDI-TOF-MS and LC-MS were used to identify the protein in the band before calling it the target enzyme (→ [PQM protease from spider venom](/en/blog/identification-of-a-precursor-processing-protease-from-the-spider-cupiennius-sal/)). When two proteins are suspected of comigrating, two-dimensional electrophoresis adds separation by isoelectric point and is a cheap step before resorting to mass spectrometry (→ [two-dimensional electrophoresis](/en/blog/dien-di-hai-chieu-2d-page/)).

The 6.6–6.9-fold purification is worth a careful look as well. That number is low compared with many enzyme purification protocols, and it has two opposite explanations: either the crude preparation was already rich in the target enzyme, which is plausible for an extracellular enzyme induced by methionine, or the protein measurement in the denominator compressed the fold value.

In the discussion, the study concludes that the *T. harzianum* enzyme has the highest specific activity among comparable studies, then cites three benchmarks: *A. flavipes* purified 12.1-fold with 39.8% recovery and 14.6 U/mg specific activity; *Candida tropicalis* at 43.19-fold with 27.985% recovery; and *P. putida* at 270-fold with 8.4% recovery. Only the first is a specific activity; the other two are **fold purification**, a completely different quantity. Judged by fold, 6.6 is the lowest in the group. Beyond that, specific activities are comparable only when both sides use the same definition of U, the same substrate, the same pH, and the same temperature, and those conditions have not been established here.

## 9. Cytotoxicity on MCF-7: the numbers present and the numbers missing

The cell assays gave clear results: the crude preparation inhibited 60% and the purified preparation 80% of MCF-7 breast cancer cell growth; the IC₅₀ of the crude preparation was 12.6 µg/mL (isolate 8) and 17.4 µg/mL (isolate 4), and of the purified preparation 5.0 and 15.2 µg/mL. Purification lowered the IC₅₀ of isolate 8 about 2.5-fold, meaning higher potency, which is the expected direction.

But two missing pieces keep these results from saying anything about selectivity, which is the entire rationale for this therapeutic approach. Without a normal cell line as control, no selectivity index can be computed. And the dose axis is in µg of protein per milliliter, so it inherits every error in the protein quantitation discussed in section 7; an IC₅₀ expressed in activity units, together with a measurement of methionine remaining in the medium, would hold up much better.

## 10. Lessons from L-asparaginase: obstacles already known

Amino acid depletion therapy is not a new idea, and it has exactly one successful precedent: L-asparaginase in acute lymphoblastic leukemia (ALL). Pegaspargase, the PEGylated form of the enzyme, is approved in the United States and Europe and sits in standard multi-drug regimens (Heo et al., 2019). Half a century of clinical use has exposed the obstacles any therapeutic enzyme will meet.

**Immunogenicity** comes first: roughly 25–30% of patients experience dose-limiting or therapy-limiting toxicity, hypersensitivity reactions above all, and having to stop treatment or letting levels fall below the therapeutic threshold is associated with worse disease-free survival (Bender et al., 2021). The drug class also carries its own toxicity profile: pancreatitis, thrombosis, liver dysfunction, osteonecrosis, and lipid abnormalities.

The methioninase trajectory repeats nearly every step. **PEGylation** of rMETase from *P. putida* extended the serum half-life in rats from about 80 minutes to about 160 minutes, retained roughly 70% of activity, and kept serum methionine below 0.1 µM for about 8 hours instead of 2 (Tan et al., 1998). **PLP is a limiting factor specific to this enzyme**: co-infusing pyridoxal 5′-phosphate substantially extends how long the holoenzyme remains active (Hoffman, Tan, et al., 2019). In **primates** the picture changes sharply: in *Macaca fascicularis*, an intravenous dose of 4000 U/kg drove plasma methionine below the detection limit (<0.5 µM) for 8 hours with minimal apparent toxicity, **but** redosing on day 28 caused anaphylactic shock and the death of one animal, with IgG titers rising across doses (Yang et al., 2004).

Fungal sources are not exempt either: *A. flavipes* L-methioninase raised rabbit IgG titers about 1.66-fold over 25 days (El-Sayed et al., 2012). "Fungal enzymes are less immunogenic than bacterial ones" is therefore a comparison of degree, not a safety claim.

**Table 4.** L-asparaginase and L-methioninase compared on six criteria

| Criterion | L-asparaginase | L-methioninase |
|---|---|---|
| Substrate depleted | L-asparagine | L-methionine |
| Regulatory status | Pegaspargase approved in the US and EU (Heo et al., 2019) | No approved preparation |
| Highest level of evidence | Standard regimen for ALL | Phase I/IIa, still recruiting |
| Main toxicities | Hypersensitivity, pancreatitis, thrombosis, liver and lipid abnormalities (Bender et al., 2021) | Anaphylactic shock on redosing in primates (Yang et al., 2004) |
| Measures to prolong action | PEGylation | PEGylation; co-infusion of PLP (Tan et al., 1998; Hoffman, Tan, et al., 2019) |
| Leading obstacle | Antibodies abolishing activity | Short half-life, PLP dependence, immunogenicity |

The lesson for any paper reporting a new L-methioninase: three measurements decide whether the phrase "drug candidate" is earned, namely in vivo half-life, antibody response, and the plasma methionine level achieved. None of the three appears in the 2023 study.

## 11. Clinical status: look it up, don't guess

The outlook sections of therapeutic enzyme papers are often written from speculation. There is a better option that takes a few minutes: query the clinical trial registry directly. A keyword search for `methioninase` on ClinicalTrials.gov via REST API v2 on December 25, 2026 returned **exactly two studies**, both for **SGN1** and both from the same sponsor. SGN1 is an engineered *Salmonella typhimurium* strain carrying L-methioninase: bacteria as the vehicle that delivers the enzyme to the tumor.

**Table 5.** Clinical trials related to methioninase (ClinicalTrials.gov, searched December 25, 2026)

| NCT number | Agent | Phase | Route | Status | Start date | Sponsor |
|---|---|---|---|---|---|---|
| NCT05038150 | SGN1 | I/IIa | Intravenous infusion | Recruiting | January 16, 2023 | Guangzhou Sinogen Pharmaceutical |
| NCT05103345 | SGN1 | I/IIa | Direct intratumoral injection | Recruiting | April 19, 2023 | Guangzhou Sinogen Pharmaceutical |

Two things can be read from this table. The methionine depletion principle **has reached the bedside**, but only at Phase I/IIa and by a route quite unlike injected purified enzyme: bacteria carrying the enzyme. And nearly half a century after the first observations of methionine dependence, **no Phase III trial** of methioninase exists.

Outside the registered trial framework there are also **case reports** of oral rMETase: circulating methionine fell by 50% within 4 hours in a patient with advanced ovarian cancer, and PSA dropped about 70% over three months in a patient with bone-metastatic prostate cancer (Han et al., 2020); a rectal cancer patient achieved long-term stable disease combining oral rMETase with a low-methionine diet (Kubota et al., 2022). These are single, uncontrolled case reports, mostly from the same research group: enough to justify further trials, not enough to conclude anything about efficacy.

## 12. Gaps and conclusion

From all of this, a follow-up research program for *T. harzianum* L-methioninase can be written as five groups of tasks.

**On measurement:** publish an explicit unit definition with katal conversion; replace biuret with Bradford or BCA at the microgram level; add no-substrate and cysteine controls to the DTNB assay; and repeat the inhibitor experiment with a method that does not use thiol as its indicator.

**On identification:** mass spectrometry of the 48 kDa band; determination of the native mass; 280 and 420 nm spectra to confirm PLP; and sequence comparison with known methionine γ-lyases.

**On catalytic characterization:** K_M and k_cat are still missing. Without those two numbers the enzyme cannot be ranked against any other study, regardless of whether the units are right.

**On preclinical work:** IC₅₀ values across several cancer lines *and* on a normal cell control, so that a selectivity index exists; methionine levels in the culture medium; in vivo half-life and antibody response.

**On publication:** include enough raw data for a reader to recompute the purification table. Most of the contradictions described here surface after a handful of divisions.

The endophytic fungus screening is a genuine contribution: two *T. harzianum* isolates producing extracellular L-methioninase, identified by ITS and deposited in GenBank, with pH and temperature behavior characterized. The quantitation is not yet usable for ranking this enzyme against published L-methioninases. And even if every number were right, the distance to a drug dossier would still be set by the things the study did not measure: plasma half-life, immunogenicity, selectivity index.

Critiquing methods is not the same as rejecting results. It is the only way to know which results can be used for what, and with a purification table the question is always this: if you redo the division yourself, do the columns agree?

## References

Abo Qoura, L., Balakin, K. V., Hoffman, R. M., & Pokrovsky, V. S. (2024). The potential of methioninase for cancer treatment. *Biochimica et Biophysica Acta – Reviews on Cancer, 1879*(4), 189122. https://doi.org/10.1016/j.bbcan.2024.189122

Ashkan, M. F., Younis, S. A., & Elazab, N. T. (2023). Isolation and characterization of *Trichoderma harzianum* L-methioninase with promising a powerful anticancer. *Saudi Journal of Biological Sciences, 30*(12), 103870. https://doi.org/10.1016/j.sjbs.2023.103870

Bender, C., Maese, L., Carter-Febres, M., & Verma, A. (2021). Clinical utility of pegaspargase in children, adolescents and young adult patients with acute lymphoblastic leukemia: A review. *Blood and Lymphatic Cancer: Targets and Therapy, 11*, 25–40. https://doi.org/10.2147/BLCTT.S245210

Bradford, M. M. (1976). A rapid and sensitive method for the quantitation of microgram quantities of protein utilizing the principle of protein-dye binding. *Analytical Biochemistry, 72*(1–2), 248–254. https://doi.org/10.1016/0003-2697(76)90527-3

Bureau International des Poids et Mesures. (2019). *The International System of Units (SI)* (9th ed.). https://www.bipm.org/en/publications/si-brochure

Cellarier, E., Durando, X., Vasson, M. P., Farges, M. C., Demiden, A., Maurizis, J. C., Madelmont, J. C., & Chollet, P. (2003). Methionine dependency and cancer treatment. *Cancer Treatment Reviews, 29*(6), 489–499. https://doi.org/10.1016/S0305-7372(03)00118-X

ClinicalTrials.gov. (2026). *Search results for "methioninase"*. U.S. National Library of Medicine. Retrieved December 25, 2026, from https://clinicaltrials.gov/search?term=methioninase

Ellman, G. L. (1959). Tissue sulfhydryl groups. *Archives of Biochemistry and Biophysics, 82*(1), 70–77. https://doi.org/10.1016/0003-9861(59)90090-6

El-Sayed, A. S., Shouman, S. A., & Nassrat, H. M. (2012). Pharmacokinetics, immunogenicity and anticancer efficiency of *Aspergillus flavipes* L-methioninase. *Enzyme and Microbial Technology, 51*(4), 200–210. https://doi.org/10.1016/j.enzmictec.2012.06.004

Gao, X., Sanderson, S. M., Dai, Z., Reid, M. A., Cooper, D. E., Lu, M., Richie, J. P., Ciccarella, A., Calcagnotto, A., Mikhael, P. G., Mentch, S. J., Liu, J., Ables, G., Kirsch, D. G., Hsu, D. S., Nichenametla, S. N., & Locasale, J. W. (2019). Dietary methionine influences therapy in mouse cancer models and alters human metabolism. *Nature, 572*(7769), 397–401. https://doi.org/10.1038/s41586-019-1437-3

Gornall, A. G., Bardawill, C. J., & David, M. M. (1949). Determination of serum proteins by means of the biuret reaction. *Journal of Biological Chemistry, 177*(2), 751–766. https://doi.org/10.1016/S0021-9258(18)57021-6

Han, Q., Tan, Y., & Hoffman, R. M. (2020). Oral dosing of recombinant methioninase is associated with a 70% drop in PSA in a patient with bone-metastatic prostate cancer and 50% reduction in circulating methionine in a high-stage ovarian cancer patient. *Anticancer Research, 40*(5), 2813–2819. https://doi.org/10.21873/anticanres.14254

Heo, Y.-A., Syed, Y. Y., & Keam, S. J. (2019). Pegaspargase: A review in acute lymphoblastic leukaemia. *Drugs, 79*(7), 767–777. https://doi.org/10.1007/s40265-019-01120-1

Hoffman, R. M., & Jacobsen, S. J. (1980). Reversible growth arrest in simian virus 40-transformed human fibroblasts. *Proceedings of the National Academy of Sciences, 77*(12), 7306–7310. https://doi.org/10.1073/pnas.77.12.7306

Hoffman, R. M., Stern, P. H., Coalson, D. W., Wallace, C. D., & Erbe, R. W. (2019). Altered methionine metabolism in cancer cells. *Methods in Molecular Biology, 1866*, 13–26. https://doi.org/10.1007/978-1-4939-8796-2_2

Hoffman, R. M., Tan, Y., Li, S., Han, Q., Yagi, S., Takakura, T., Takimoto, A., Inagaki, K., & Kudou, D. (2019). Development of recombinant methioninase for cancer treatment. *Methods in Molecular Biology, 1866*, 107–131. https://doi.org/10.1007/978-1-4939-8796-2_10

Kubota, Y., Han, Q., Hamada, K., Aoki, Y., Masaki, N., Obara, K., Tsunoda, T., & Hoffman, R. M. (2022). Long-term stable disease in a rectal-cancer patient treated by methionine restriction with oral recombinant methioninase and a low-methionine diet. *Anticancer Research, 42*(8), 3857–3861. https://doi.org/10.21873/anticanres.15877

Kubota, Y., Varshney, N., Kobayashi, K., Tsunoda, T., & Hoffman, R. M. (2024). Methionine dependence of hair maintenance in C57BL/6 mice. *In Vivo, 38*(3), 1199–1202. https://doi.org/10.21873/invivo.13555

Laakso, S., & Nurmikko, V. (1976). A spectrophotometric assay for demethiolating activity. *Analytical Biochemistry, 72*(1–2), 600–605. https://doi.org/10.1016/0003-2697(76)90572-8

Motoshima, H., Inagaki, K., Kumasaka, T., Furuichi, M., Inoue, H., Tamura, T., Esaki, N., Soda, K., Tanaka, N., Yamamoto, M., & Tanaka, H. (2000). Crystal structure of the pyridoxal 5′-phosphate dependent L-methionine γ-lyase from *Pseudomonas putida*. *Journal of Biochemistry, 128*(3), 349–354. https://doi.org/10.1093/oxfordjournals.jbchem.a022760

Sanderson, S. M., Gao, X., Dai, Z., & Locasale, J. W. (2019). Methionine metabolism in health and cancer: A nexus of diet and precision medicine. *Nature Reviews Cancer, 19*(11), 625–637. https://doi.org/10.1038/s41568-019-0187-8

Schoch, C. L., Seifert, K. A., Huhndorf, S., Robert, V., Spouge, J. L., Levesque, C. A., Chen, W., & Fungal Barcoding Consortium. (2012). Nuclear ribosomal internal transcribed spacer (ITS) region as a universal DNA barcode marker for Fungi. *Proceedings of the National Academy of Sciences, 109*(16), 6241–6246. https://doi.org/10.1073/pnas.1117018109

Smith, P. K., Krohn, R. I., Hermanson, G. T., Mallia, A. K., Gartner, F. H., Provenzano, M. D., Fujimoto, E. K., Goeke, N. M., Olson, B. J., & Klenk, D. C. (1985). Measurement of protein using bicinchoninic acid. *Analytical Biochemistry, 150*(1), 76–85. https://doi.org/10.1016/0003-2697(85)90442-7

Tan, Y., Sun, X., Xu, M., An, Z., Tan, X., Han, Q., Miljkovic, D. A., Yang, M., & Hoffman, R. M. (1998). Polyethylene glycol conjugation of recombinant methioninase for cancer therapy. *Protein Expression and Purification, 12*(1), 45–52. https://doi.org/10.1006/prep.1997.0805

Yamamoto, J., Han, Q., Inubushi, S., Sugisawa, N., Hamada, K., Nishino, H., Miyake, K., Kumamoto, T., Matsuyama, R., Bouvet, M., Endo, I., & Hoffman, R. M. (2020). Histone methylation status of H3K4me3 and H3K9me3 under methionine restriction is unstable in methionine-addicted cancer cells, but stable in normal cells. *Biochemical and Biophysical Research Communications, 533*(4), 1034–1038. https://doi.org/10.1016/j.bbrc.2020.09.108

Yang, Z., Wang, J., Yoshioka, T., Li, B., Lu, Q., Li, S., Sun, X., Tan, Y., Yagi, S., Frenkel, E. P., & Hoffman, R. M. (2004). Pharmacokinetics, methionine depletion, and antigenicity of recombinant methioninase in primates. *Clinical Cancer Research, 10*(6), 2131–2138. https://doi.org/10.1158/1078-0432.CCR-03-0068
