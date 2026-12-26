---
title: >-
  A Thermo- and Solvent-Stable Lipase from Pseudomonas brenneri and Its
  Biodiesel Potential
type: article
tags:
  - article
  - biology
  - enzymology
  - lipase
  - biodiesel
section: Sinh học
folder: Sinh học / Biology Project and Lab Report / Enzymology
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Sinh học/BV - 02 - Thuyết trình lipase từ
  Pseudomonas brenneri (EN).md
url: >-
  /en/blog/danh-gia-hoat-tinh-cua-enzyme-lipase-tu-pseudomonas-brenneri-va-ung-dung-trong-t/
topic: biology
updated: '2026-12-25'
date: '2026-12-25'
status: draft
order: 2
lang: en
translationUrl: >-
  /blog/danh-gia-hoat-tinh-cua-enzyme-lipase-tu-pseudomonas-brenneri-va-ung-dung-trong-t/
translationTitle: 'Lipase bền nhiệt, bền dung môi từ Pseudomonas brenneri và tiềm năng biodiesel'
description: >-
  A Pseudomonas brenneri lipase stable at 70 °C and activated in hexane:
  rereading the original data, the log P rule, the metalloenzyme debate, and the
  gap to EN 14214.
isIndex: false
---
The extracellular lipase of *Pseudomonas brenneri* H3, isolated from forest soil in Wicklow, Ireland, keeps more than 80% of its activity after 45 min at 70 °C and is activated in solvents with log P ≥ 2.0 (Priyanka et al., 2020). In 50% (v/v) n-hexane the preparation retains 131.02% of the activity of a buffer-incubated control, which is why it was tested as a catalyst for making fatty acid methyl esters (FAME), that is, biodiesel, from olive oil and methanol. The average crude yield was 85% (± 5%) after 72 h at 40 °C with an oil-to-methanol molar ratio of 1:12, while the EN 14214 standard requires an ester content of at least 96.5% (m/m). The distance between those two numbers is the part worth reading closely if you are weighing up a lipase–biodiesel project.

<div class="callout callout-summary">
<p class="callout-title">Quick summary</p>

- The characterization data are good enough for a screening paper: stable at pH 5.0–8.0 over 24 h, more than 80% activity after 45 min at 70 °C, higher activity in high-log P solvents.
- The preparation is only 2.26-fold purified and has no gene sequence, so every statement about "this enzyme" really describes a protein mixture.
- The metalloenzyme label rests on a single observation: 10 mM EDTA abolishes activity.
- The 85% FAME figure is a proof of concept; the gap to EN 14214 lies in quantification, purification, and enzyme reuse.

</div>

## 1. Solvent-stable lipases and the biodiesel problem

### 1.1. What lipases do, and why solvents matter

Lipases (triacylglycerol acylhydrolase, EC 3.1.1.3) hydrolyze the ester bonds of triacylglycerols at the interface between an oil phase and a water phase. Chemically they are serine hydrolases: the Ser–His–Asp/Glu catalytic triad attacks the carbonyl carbon of the ester bond, and no metal ion takes part in the mechanism. Most bacterial lipases are secreted, so harvesting them from the fermentation broth is the whole purification story at the start. They work across wide pH and temperature ranges and are well known for tolerating organic solvents (Gupta et al., 2004). The solvent-tolerant group alone is large enough to have a review of its own (Salihu & Alam, 2015).

That tolerance opens up the most valuable set of applications. In water, the equilibrium of an ester reaction leans toward hydrolysis. Once the water content drops very low, the equilibrium reverses and the lipase becomes an ester-synthesis catalyst, as long as it survives a medium in which most proteins denature (→ [enzyme stability and specificity](/en/blog/xac-dinh-mot-so-tinh-chat-cua-enzyme-tiep/)).

### 1.2. Biodiesel is FAME, and FAME forms in three steps

Biodiesel is a mixture of fatty acid alkyl esters, nearly always methyl esters, because methanol is cheap and available. The reaction that produces them is transesterification: each triacylglycerol hands over its three acyl groups to methanol one at a time, passing through a diacylglycerol and then a monoacylglycerol, and finally leaving glycerol behind (→ [physicochemical properties of neutral fats](/en/blog/cac-tinh-chat-ly-hoa-cua-mo-trung-tinh-triacylglycerol/)).

```mermaid
flowchart TB
    A["Triacylglycerol (TAG)<br/>+ methanol"] --> B["Diacylglycerol (DAG)<br/>+ 1 FAME"]
    B --> C["Monoacylglycerol (MAG)<br/>+ 1 FAME"]
    C --> D["Glycerol<br/>+ 1 FAME"]
    D --> E["Overall: 1 TAG + 3 methanol<br/>→ 3 FAME + 1 glycerol"]
```

Every step is reversible, so nobody runs the stoichiometric 1:3 molar ratio; excess methanol is used to push the equilibrium toward the product. Industry today runs mostly on alkaline catalysis. That route is fast, cheap, and high-converting, but it is picky about the feedstock, since free fatty acids form soap. Enzyme catalysis gives a cleaner product under milder conditions, and the biggest barrier is still the price of the enzyme (Ranganathan et al., 2008).

### 1.3. Methanol: both substrate and inactivator

The central paradox of enzymatic biodiesel sits in the methanol. It is a mandatory substrate, yet at high concentration it is also a strongly polar solvent that strips the water layer bound to the protein. The glycerol produced then coats the carrier and blocks the active site of an immobilized enzyme. Three mitigations have become standard: using tert-butanol as a solvent, removing glycerol continuously, and adding the methanol stepwise (Ranganathan et al., 2008). Even for the preparations used most widely at scale, inactivation by short-chain alcohols has not been solved (Tan et al., 2010). So a natural lipase that tolerates methanol and performs better in nonpolar solvents always draws attention.

## 2. How to read a set of enzyme characterization data

A table of enzyme properties only means something together with the conditions that produced it. Four questions decide most of the interpretation.

**Stability or optimum?** Incubating the enzyme in pH 8.0 buffer for 24 h and then assaying it under standard conditions at pH 7.5 measures *pH stability*; measuring activity directly in pH 8.0 buffer measures the *pH optimum*. In the same way, thermostability is a different property from thermophilicity.

**How pure is the preparation?** "Partially purified" means the sample still contains plenty of other proteins, so the rigorous phrasing is "this preparation has property X".

**Are the controls right?** An additive can act on the enzyme, on the substrate, on the emulsion, or on the optical measurement itself; telling those four apart requires its own blank (→ [measuring lipase activity with p-NPP](/en/blog/hoat-do-enzyme/)).

**Does the statistics match the design?** Comparing many conditions against a single control with separate t-tests inflates the chance of a false positive (→ p-values).

## 3. The *P. brenneri* H3 lipase dataset

### 3.1. Isolation and production optimization

Forest soil in the Wicklow mountains, Ireland, yielded two lipid-degrading bacterial strains. Soil samples were incubated for 72 h at 28 °C with shaking at 200 rpm in an enrichment medium using olive oil as the carbon source. Both strains survived when cyclohexane, ethanol, n-hexane, heptane, or methanol was layered onto the agar plate. Sequencing of the 16S rRNA gene placed one strain in the species *Pseudomonas reinekei*, the subject of an earlier paper of its own (Priyanka et al., 2019). The other was *Pseudomonas brenneri*, designated H3, and only that strain is described in the 2020 study (Priyanka et al., 2020). Lipase activity was screened on Rhodamine B agar, where hydrolysis of the substrate produces an orange fluorescent halo under UV light (Kouker & Jaeger, 1987).

Production was optimized one factor at a time: a 2.5% (v/v) inoculum and two days of fermentation gave the highest activity, and 1% (w/v) peptone gave 0.91 IU/mL (p ≤ 0.05 against the other nitrogen sources). This approach is cheap, but it misses interactions between factors.

### 3.2. Purification: two different yield numbers

After the cells were removed by centrifugation came dialysis through a 14 kDa cut-off membrane, alkaline precipitation at pH 9.0, and anion-exchange chromatography on Q-Sepharose HP at pH 8.5, eluted with 750 mM NaCl. The final preparation had a specific activity of 3.18 IU/mg, a 2.26-fold purification (→ [purifying a protease from spider venom](/en/blog/tinh-sach-enzyme/)).

**Table 1.** Purification table for *P. brenneri* H3 lipase, with a recalculated overall-yield column added (source data: Priyanka et al., 2020, Table 1)

| Step | Total activity (IU) | Protein (mg) | Specific activity (IU/mg) | Purification (fold) | "Yield" column in the paper (%) | Recalculated overall yield (%) |
| --- | --- | --- | --- | --- | --- | --- |
| Cell-free supernatant | 120.9 | 86.1 | 1.40 | 1.00 | 100 | 100 |
| Dialysis | 114.7 | 58.5 | 1.96 | 1.40 | 94.86 | 94.9 |
| Alkaline precipitation | 102.8 | 51.2 | 2.01 | 1.43 | 89.57 | 85.0 |
| Anion-exchange chromatography | 58.5 | 18.4 | 3.18 | 2.26 | 56.89 | **48.4** |

The original table legend calls 56.89% the overall yield. Recalculated from the total-activity column, 58.5/120.9 = 48.4%, while 56.89% is exactly 58.5/102.8, the step yield of the chromatography. Both calculations are legitimate as long as each is named clearly.

```python
import pandas as pd

table = pd.DataFrame({
    "step": ["Cell-free supernatant", "Dialysis", "Alkaline precipitation", "AEX chromatography"],
    "total_activity_IU": [120.9, 114.7, 102.8, 58.5],
    "protein_mg": [86.1, 58.5, 51.2, 18.4],
})
table["specific_activity"] = table.total_activity_IU / table.protein_mg
table["purification_fold"] = table.specific_activity / table.specific_activity.iloc[0]
table["step_yield_%"] = table.total_activity_IU / table.total_activity_IU.shift(1) * 100
table["overall_yield_%"] = table.total_activity_IU / table.total_activity_IU.iloc[0] * 100
print(table.round(2).to_string(index=False))
# step_yield_% for the AEX step = 56.91; overall_yield_% = 48.39
```

The degree of purification says more than the yield does. A 2.26-fold increase means most of the protein in the sample is still not the lipase of interest. There is no SDS-PAGE with a zymogram and no published molecular weight, so several lipid-degrading enzymes contributing to the measured activity cannot be ruled out. Everything below therefore describes a *preparation*.

### 3.3. pH: this is stability, not an optimum

The enzyme was incubated for 24 h at 28 °C in eight buffer systems covering pH 3.0–10.0, and only then assayed: more than 90% relative activity across pH 5.0–8.0, with significant losses at pH 3.0, 4.0, and 10.0 (Priyanka et al., 2020).

This design measures pH stability rather than a pH optimum, because every measurement runs in the standard assay at pH 7.5. The paper does report an optimum of pH 6.0–8.0, but that figure comes from the same 24 h incubation followed by assay at pH 7.5, so it is still stability data. The pH 5.0–9.0 range given in the abstract reads the same way: it is the range over which the enzyme survives. Finding the pH that gives the highest rate requires measuring initial rates directly in each buffer.

### 3.4. Temperature: an interesting constraint between two numbers

Thermal stability was examined by incubating the enzyme for 45 min at 4, 20, 30, 40, 50, 60, 70, and 80 °C and then measuring residual activity: more than 80% remained after 45 min at 70 °C. A separate experiment incubated the enzyme for 4 h at 60 °C and gave a half-life of 190 min under a first-order inactivation model; the paper states explicitly that t½ was not measured at any other temperature (Priyanka et al., 2020).

Put side by side, the two numbers create a constraint worth thinking about. Under a first-order model, $k_{60} = \ln 2 / 190 \approx 0.00365$ min⁻¹; keeping more than 80% after 45 min at 70 °C requires $k_{70} < \ln(1/0.80)/45 \approx 0.00496$ min⁻¹.

```python
import math

k60 = math.log(2) / 190              # t1/2 = 190 min at 60 °C
k70_max = math.log(1 / 0.80) / 45    # >80% remaining after 45 min at 70 °C
print(round(k60, 5), round(k70_max, 5), round(k70_max / k60, 2))
# 0.00365 0.00496 1.36  -> a 10 °C rise speeds inactivation by at most 1.36-fold
```

In other words, a 10 °C rise would speed up inactivation by at most 1.36-fold, whereas thermal inactivation of proteins usually carries a very large activation energy. Three explanations are equally reasonable: the enzyme really is unusually stable in this range; inactivation does not follow simple first-order kinetics; or the 70 °C point is a single measurement with a wide error.

![The first-order inactivation curve at 60 °C drawn from t½ = 190 min, next to the 70 °C curve for the largest inactivation constant still compatible with the…](/vault-assets/bv-02-thuyet-trinh-lipase-tu-pseudomonas-br-2-en-b5f2cd73.webp)
*Figure 1. The first-order inactivation curve at 60 °C drawn from t½ = 190 min, next to the 70 °C curve for the largest inactivation constant still compatible with the reported "more than 80% activity after 45 min". Only the 60 °C data are measured directly; the 70 °C curve is an inferred constraint. Source data: Priyanka et al. (2020).*

### 3.5. Metal ions and additives

Each additive was tested at 10 mM, incubated for 24 h at 28 °C, against an enzyme sample with no additive.

**Table 2.** Residual activity of the lipase preparation after 24 h with 10 mM additives (Priyanka et al., 2020, Table 2; n = 3, mean ± SD; additive names kept as printed in the paper)

| Additive | Residual activity (%) | Significant difference |
| --- | --- | --- |
| Control (no additive) | 100.00 ± 0.00 | — |
| CaCl₂ | 106.03 ± 2.76 | no |
| MgCl₂ | 93.52 ± 2.32 | no |
| KCl | 103.12 ± 2.24 | no |
| NaCl | 99.84 ± 2.18 | no |
| CoCl₂ | 91.14 ± 2.92 | no |
| MnCl₃ | 94.55 ± 2.13 | no |
| FeCl₃ | 6.68 ± 1.86 | p < 0.0001 |
| ZnSO₄ | 0.00 | p < 0.0001 |
| EDTA | 0.00 | p < 0.0001 |
| 4-mercaptaethanol | 103.10 ± 2.13 | no |
| Poly-80 | 98.29 ± 2.11 | no |
| Triton X-100 | 89.94 ± 2.75 | no |
| SDS | 59.70 ± 1.46 | p ≤ 0.01 |

The picture is clear enough. Alkali and alkaline-earth ions and several transition metals leave activity essentially unchanged, while Fe³⁺, Zn²⁺, and EDTA wipe out almost all of it. The paper reads the EDTA result as a sign that the enzyme *may* be a metalloenzyme (Priyanka et al., 2020); section 4.3 returns to that. Among the detergents, the two nonionic ones, Triton X-100 and Poly-80, take away only about 2–10% of the activity, while anionic SDS removes more than 40%, the classic difference between the two groups.

One line is easy to overlook: the thiol-reducing agent, printed in the original table as 4-mercaptaethanol (that is, 2-mercaptoethanol), still left 103.10% activity after 10 mM for 24 h. That is a single measurement on the native protein, so the safe conclusion is that the preparation does not depend on any readily reducible disulfide bond under these conditions; a disulfide buried in the protein core could still exist.

### 3.6. Solvents: where this enzyme really stands out

Solvent stability was measured at two temperatures (28 °C, 40 °C) and two time points (1 h, 24 h), against a solvent-free buffer sample at the same temperature.

![Residual activity of the P](/vault-assets/bv-02-thuyet-trinh-lipase-tu-pseudomonas-br-1-en-ac87ec27.webp)
*Figure 2. Residual activity of the P. brenneri H3 lipase preparation after 24 h in organic solvents, incubated at 28 °C and 40 °C. Data: Priyanka et al. (2020), Table 3; log P values are XLogP from PubChem (National Center for Biotechnology Information, 2026).*

Three main observations:

- **Low alcohol concentrations are tolerated.** 10% (v/v) methanol has almost no effect; 20% (v/v) methanol leaves 80.02 ± 2.59% at 28 °C and 91.55 ± 2.40% at 40 °C after 24 h.
- **There is a sharp threshold.** 20% (v/v) ethanol leaves only 16.60 ± 1.99% at 28 °C, and 30% (v/v) methanol at 40 °C drops to 6.10 ± 0.12%. Tolerated and dead are sometimes 10 percentage points of concentration apart.
- **Nonpolar solvents raise activity.** At 50% (v/v) after 24 h at 28 °C: cyclohexane 122.48%, n-hexane 131.02%, n-heptane 128.80%.

Values above 100% are the easiest thing to misread. They only mean that a preparation incubated in a two-phase system hydrolyzes substrate faster than one incubated in buffer, not that the solvent creates extra enzyme.

### 3.7. Substrate and kinetics

The preparation hydrolyzes p-nitrophenyl esters of fatty acids from C8:0 to C16:0, most strongly C12:0 (p-NP dodecanoate), and barely touches the very short C2:0 ester. A preference for medium to long chains is true lipase behavior and a good sign for a biodiesel target, because the fatty acids in vegetable oils are mostly C16–C18 (→ [lipid indices](/en/blog/xac-dinh-mot-so-chi-so-cua-lipid/)).

Kinetic parameters were estimated from a Lineweaver–Burk plot with 0.2–2 mM p-NPP at 28 °C: Km = 0.37 ± 0 mM and Vmax = 5.17 ± 0.12 mmol/min/mg (Priyanka et al., 2020). That Vmax corresponds to 5,170 IU/mg, roughly 1,600 times the preparation's own specific activity of 3.18 IU/mg; the most plausible reading is that the real unit is µmol/min/mg, in which case Vmax ≈ 5.17 IU/mg and sits in the same range as the specific activity. The reciprocal transform in a Lineweaver–Burk plot also amplifies error at low substrate concentrations, so nonlinear regression on the Michaelis–Menten equation gives more trustworthy estimates.

## 4. Discussion

### 4.1. log P and the essential water layer

The classic rule for solvents in biocatalysis comes from Laane et al. (1987). Log P is the logarithm of a solvent's partition coefficient between n-octanol and water, a measure of hydrophobicity: activity is low when log P < 2, moderate when log P falls between 2 and 4, and high when log P > 4. The correlation runs parallel to how strongly a solvent pulls away the essential water layer that stabilizes the enzyme.

The usual mechanistic account goes like this: a protein needs a quantity of bound water on its surface to keep its conformational mobility, so in a near-anhydrous medium it stiffens, and hydrophobic solvents strip that water layer less than hydrophilic ones do (Kumar et al., 2016). The H3 data fit that description. Methanol and ethanol (negative log P) cause activity loss above a concentration threshold, while cyclohexane, n-hexane, and n-heptane (log P 3.4–4.4) raise activity. The paper wraps this into a single sentence: the enzyme is activated in solvents with log P > 2.0 (Priyanka et al., 2020).

Three things are worth saying plainly, so the result is not overread.

First, log P is an empirical rule, not a law. Activity also responds to dielectric constant, dipole moment, hydrogen-bonding capacity, and polarizability, and no single parameter predicts it reliably (Kumar et al., 2016).

Second, the 50% (v/v) solvents here are water-immiscible, so the system is biphasic rather than near-anhydrous: the enzyme sits in the aqueous phase and meets the solvent only at the interface. Lipases carry a lid over the active site and are activated by hydrophobic surfaces, so the rise in activity may simply reflect a larger fraction of enzyme molecules in the open form, not a more stable protein.

Third, in 20% (v/v) methanol the residual activity after 24 h is higher at 40 °C (91.55%) than at 28 °C (80.02%), the opposite of the usual expectation. At the 1 h time point, though, the order runs the familiar way: 92.49 ± 2.45% at 28 °C against 78.90 ± 2.65% at 40 °C. And of the two 24 h values, only 80.02% is flagged as a significant difference (p ≤ 0.05). The paradox most likely sits inside measurement scatter and needs no new mechanism.

### 4.2. Lipase families and the role of Ca²⁺

To predict how a bacterial lipase will behave, the first step is to place it in a family. The eight-family classification of Arpigny and Jaeger (1999), built from protein and nucleotide sequences, supports predictions about active-site residues, disulfide bonds, secretion pathway, and the need for a dedicated foldase. True *Pseudomonas* lipases belong to family I.

Within subfamily I.3, the lipase from *Pseudomonas* sp. MIS38 (PML) has been solved in both states. The enzyme has two lids: lid1 is anchored by a Ca²⁺ ion (called Ca1) in the open form, while in the closed form the Ca1 site does not form and lid1 changes both its structure and its position; lid2 folds into a helical hairpin in the open form and covers the active site in the closed form (Angkawidjaja et al., 2007). Combining X-ray crystallography with molecular dynamics simulation, Ca1 has been described as a hook: it stabilizes lid1 in the fully open form and triggers the subsequent opening of lid2 (Angkawidjaja et al., 2010).

```mermaid
flowchart TB
    A["Closed form<br/>lid2 covers the active site<br/>no Ca1 site"] --> B["Contact with a hydrophobic surface<br/>(oil droplet, micelle)"]
    B --> C["Ca²⁺ binds the Ca1 site<br/>anchoring lid1 in the open form"]
    C --> D["lid2 follows<br/>Ser–His–Asp active site exposed"]
```

Mutagenesis clarified the roles of the three Ca²⁺ sites in the N-catalytic domain of PML: removing Ca1 gives a protein as stable as the wild type but almost entirely devoid of lipase activity, while removing Ca2 or Ca3 lowers T½ by about 5 °C, with loss of Ca2 also reducing activity and loss of Ca3 leaving activity intact (Kuwahara et al., 2008). In this lipase family, Ca²⁺ takes part in the lid-opening mechanism and stabilizes the structure, but it is not a catalytic ion.

The *P. brenneri* H3 lipase has neither a gene sequence nor mass spectrometry data, so it cannot yet be placed in a family, and every link to the Ca²⁺ mechanism of family I.3 remains a hypothesis. What can be taken from it is a negative statement: a lipase that loses activity in the presence of EDTA may well depend on Ca²⁺ only structurally, without using a metal for catalysis.

### 4.3. "Metalloenzyme": how far the evidence goes

A metalloenzyme, strictly defined, is an enzyme with a tightly bound metal ion that is essential for catalysis. An enzyme that is merely stabilized by a metal, or that needs one to reach its active conformation, does not belong in that group. Lipases are serine hydrolases (Gupta et al., 2004), so the chance of a metal ion replacing the role of the serine nucleophile is very low.

The available evidence consists of exactly three observations in Table 2, and each of them has more than one explanation.

**EDTA.** The simplest explanation is that EDTA chelates a structural Ca²⁺, the scenario in section 4.2; but at 10 mM, EDTA can also act on the substrate emulsion. A discriminating set of experiments has three parts: a concentration series instead of a single point, re-adding excess Ca²⁺ after incubation with EDTA, and quantifying protein-bound metal by ICP-MS. If activity recovers, the correct conclusion is "Ca²⁺-dependent", a narrower property than the metalloenzyme label.

**Zn²⁺ and Fe³⁺ at 10 mM.** These two salts raise a technical problem beyond biochemistry. Fe³⁺ hydrolyzes strongly at neutral pH and forms a colored hydroxide precipitate, and both ions can form poorly soluble salts with the released fatty acids, while precipitate and color both interfere with an optical reading at 405–410 nm. That is still a hypothesis; no study has measured this interference directly in a p-nitrophenyl ester assay, and the way to check is to add an enzyme-free control.

**What the paper does not claim.** The paper says only that the enzyme "may" be a metalloenzyme, and Table 2 supports that caution: CaCl₂ gives 106.03%, about 6 percentage points above the control and not flagged as significant. If Ca²⁺ were genuinely required for activity, the binding sites were probably already saturated from the culture medium. Table 2 also compares 13 additives against a single control with separate t-tests, where the design calls for ANOVA with a Dunnett post hoc test.

The data support the statement "the activity of this preparation depends on metal ions, most likely Ca²⁺". They do not yet support "this enzyme is a metalloenzyme".

### 4.4. From 85% FAME to fuel-grade biodiesel

The application section is described briefly: 500 IU of lipase (at 3.18 IU/mg specific activity, about 157 mg of freeze-dried preparation) per 1 g of olive oil, shaken at 120 rpm at 40 °C for 72 h, then centrifuged to separate the FAME-containing layer. The product was identified by TLC and GC, with retention times compared against a 37-component standard mixture. The average yield over five batches was 85% (± 5%) (Priyanka et al., 2020).

**The methanol ratio.** The methods section gives a methanol-to-oil molar ratio of 9:1, while the results section gives an olive oil-to-methanol ratio of 1:12. The two numbers do not agree, so anyone repeating the work will have to ask the authors. Whichever number applies, the amount of methanol far exceeds anything whose effect on stability was tested:

```python
M_oil, d_oil = 885.0, 0.91       # triolein ≈ 885 g/mol; olive oil density ≈ 0.91 g/mL
M_meoh, d_meoh = 32.04, 0.792

v_oil = M_oil / d_oil            # volume of 1 mol of oil, mL
v_meoh = 12 * M_meoh / d_meoh    # volume of 12 mol of methanol, mL
print(round(v_meoh / (v_oil + v_meoh) * 100, 1))   # 33.3% by volume
```

At a 1:12 molar ratio, methanol makes up roughly a third of the mixture by volume, whereas the stability experiments stopped at 20% (v/v) at 28 °C and 30% (v/v) at 40 °C, where residual activity after 24 h was only 6.10%. And yet the enzyme still delivered 85% after 72 h under conditions harsher than anything tested. Either most of the reaction finishes before the enzyme dies, or the oil phase shields the enzyme from the methanol; without a time course, there is no way to decide.

**Comparison with commercial standards.** The paper places its 85% next to Novozym 435 (> 90%) and *Candida* sp. 99-125 (87%), but those two numbers are quoted from a different review (Tan et al., 2010) with different feedstocks, enzyme loadings, and reaction times. They are a reference point, not a parallel experiment. Novozym 435 itself, *Candida antarctica* lipase B on an acrylic resin, has its own advantages and drawbacks (Ortiz et al., 2019).

**Table 3.** *Pseudomonas* lipases used for biodiesel synthesis: four studies, four levels of maturity

| Enzyme | Form used | Feedstock | Conditions | Reported yield | Reuse |
| --- | --- | --- | --- | --- | --- |
| *P. brenneri* H3 (Priyanka et al., 2020) | free, partially purified | olive oil, 1:12 molar ratio | 40 °C, 72 h | 85 ± 5% (crude FAME) | not studied |
| Recombinant Pflip1a from *P. fluorescens* Pf0-1 (Liu et al., 2017) | immobilized on magnetic nanoparticles | solvent-free system | 70 °C, 24 h | 80.5% | 82% activity left after 10 cycles |
| Amano L-AK from *P. fluorescens* (Bartha-Vári et al., 2020) | covalently immobilized on carbon nanotubes | sunflower oil | optimized conditions, 4 h | > 99% conversion | > 99% activity retained over repeated cycles |
| *P. cepacia* lipase (Martínez Gil et al., 2022) | immobilized on a modified metal–organic framework | palm oil | — | > 90% | — |

This table does not say the H3 enzyme is weaker. It shows that the other three studies took two further steps: immobilization and reuse measurements. Free enzyme is hard to recover, and enzyme price dominates production cost (Ranganathan et al., 2008), so the number of reuse cycles is usually a better question than the first-batch yield.

**Fuel standards.** According to a summary of EN 14214, commercial biodiesel must have an ester content of at least 96.5% (m/m) by method EN 14103, total glycerol no higher than 0.25% (m/m), and residual methanol no higher than 0.20% (m/m) (DieselNet, 2024). The 85% figure for a crude product is some way below that threshold, and there is a more important difference as well: EN 14103 is a GC method with an internal standard used to *quantify*, whereas the H3 study used GC to *identify* components by retention time. Identification does not produce a mass percentage.

**A question mark in the composition table.** The FAME composition table for the product lists linoleic acid C18:2n6c at 40.41% of peak area and nervonic acid C24:1n9 at 38.97%, while no peak is assigned to oleic acid C18:1. Under the Codex standard, oleic acid makes up 55.0–83.0% of the total methyl esters of olive oil and linoleic acid 3.5–21.0%, and the standard table has no row for C24:1 at all (FAO/WHO Codex Alimentarius, 1981/1989). The product composition therefore does not match the feedstock, and the most plausible explanation is that identifying peaks by retention time on a single column is not reliable enough. Anyone repeating this experiment should plan for GC-MS from the start.

## 5. Gaps and the experiments worth doing next

The criticism above turns into a list of tasks, each one within reach of an undergraduate thesis.

**Table 4.** Gaps, proposed experiments, and the conclusions they would support

| Gap | Experiment | Conclusion it would support |
| --- | --- | --- |
| Sequence and lipase family unknown | PCR and sequencing of the lipase gene, or LC-MS/MS | family assignment under Arpigny & Jaeger (1999) |
| Purification only 2.26-fold | hydrophobic interaction or gel filtration chromatography; SDS-PAGE with zymogram | whether activity comes from one protein or several |
| "Metalloenzyme" rests on a single EDTA point | EDTA concentration series; Ca²⁺ re-addition; ICP-MS | separates Ca²⁺ dependence from catalytic metal |
| Possible interference from Zn²⁺ and Fe³⁺ | enzyme-free control; p-nitrophenol standard control | real inhibition or an optical artifact |
| t½ measured at only one temperature | inactivation curves at 50, 60, 65, and 70 °C | tests the first-order model |
| Methanol stability not tested at the reaction ratio | incubation at the exact FAME reaction ratio; stepwise methanol addition | how long the enzyme survives under real conditions |
| FAME not quantified to a standard | GC with internal standard per EN 14103; time course | comparison against the 96.5% (m/m) threshold |
| No immobilization, no reuse data | immobilization on a porous carrier; at least 5 cycles measured | enzyme cost per kg of biodiesel |

On the ladder that runs from qualitative screening to pilot trials, the *P. brenneri* H3 lipase has reached the gram-scale proof-of-concept rung: the normal position for a paper describing a new enzyme.

## 6. Frequently asked questions

**At what log P is a solvent safe for an enzyme?** Under the rule of Laane et al. (1987), log P < 2 usually makes biocatalysis poor, 2–4 is the unpredictable zone, and > 4 is usually good. It is a rule of thumb, not a substitute for testing your own enzyme.

**How does enzymatic biodiesel differ from alkali-catalyzed biodiesel?** Alkaline catalysis is fast, cheap, and high-converting, but free fatty acids in the feedstock form soap, so it demands clean oil. Lipases run at lower temperatures, tolerate feedstocks rich in free fatty acids, and give cleaner glycerol. The price is the enzyme itself and the speed: reactions take hours to days rather than minutes (Ranganathan et al., 2008).

**Is an 85% FAME yield already biodiesel?** Not yet. EN 14214 requires an ester content of at least 96.5% (m/m) measured by EN 14103, along with limits on total glycerol and residual methanol (DieselNet, 2024); a crude product needs purification and proper quantification before it can be compared with the standard.

**Why immobilize an enzyme before thinking about real use?** Free enzyme is dispersed through the reaction mixture and expensive to recover, so in practice it gets used once. When enzyme price drives the cost of biodiesel, the number worth asking about is reuse cycles rather than first-batch yield: the *P. fluorescens* Pf0-1 lipase immobilized on magnetic nanoparticles still retained 82% activity after 10 cycles (Liu et al., 2017).

**What should you measure first when starting a lipase–biodiesel project?** Measure t½ at several temperatures and stability in methanol at the exact ratio of the reaction; both are far cheaper than a series of transesterification runs.

## 7. Conclusion

The extracellular lipase of *Pseudomonas brenneri* H3 has a profile worth pursuing: broad pH stability over 24 h, more than 80% activity after 45 min at 70 °C, tolerance of methanol up to 20% (v/v), and higher activity in high-log P solvents, all with three replicates and standard deviations reported.

The gaps lie elsewhere. The preparation is only 2.26-fold purified, so the source of the activity is still unclear; without a sequence, the lipase family cannot be assigned; the metalloenzyme label rests on a design that does not separate a catalytic metal from a structural Ca²⁺; and the 85% FAME figure is an identification result rather than a quantification against a standard, obtained with free enzyme that has never been reused.

Three questions carry over to any new enzyme. Is the number you just read measured data, an inference, or a hypothesis? Under what conditions was it measured, and against which control? And where does it stand relative to a product standard, rather than relative to a number in another paper? The distance between 85% and 96.5% is exactly the work that remains.

## References

Angkawidjaja, C., Matsumura, H., Koga, Y., Takano, K., & Kanaya, S. (2010). X-ray crystallographic and MD simulation studies on the mechanism of interfacial activation of a family I.3 lipase with two lids. *Journal of Molecular Biology, 400*(1), 82–95. https://doi.org/10.1016/j.jmb.2010.04.051

Angkawidjaja, C., You, D.-J., Matsumura, H., Kuwahara, K., Koga, Y., Takano, K., & Kanaya, S. (2007). Crystal structure of a family I.3 lipase from *Pseudomonas* sp. MIS38 in a closed conformation. *FEBS Letters, 581*(26), 5060–5064. https://doi.org/10.1016/j.febslet.2007.09.048

Arpigny, J. L., & Jaeger, K.-E. (1999). Bacterial lipolytic enzymes: Classification and properties. *Biochemical Journal, 343*(1), 177–183. https://doi.org/10.1042/bj3430177

Bartha-Vári, J. H., Moisă, M. E., Bencze, L. C., Irimie, F. D., Paizs, C., & Toșa, M. I. (2020). Efficient biodiesel production catalyzed by nanobioconjugate of lipase from *Pseudomonas fluorescens*. *Molecules, 25*(3), 651. https://doi.org/10.3390/molecules25030651

DieselNet. (2024). *EU: Fuels — Biodiesel (EN 14214)*. https://dieselnet.com/standards/eu/fuel_biodiesel.php

FAO/WHO Codex Alimentarius. (1989). *Codex standard for olive oil, virgin and refined, and for refined olive-pomace oil* (CODEX STAN 33-1981, Rev. 1-1989). https://www.fao.org/4/y2774e/y2774e04.htm

Gupta, R., Gupta, N., & Rathi, P. (2004). Bacterial lipases: An overview of production, purification and biochemical properties. *Applied Microbiology and Biotechnology, 64*(6), 763–781. https://doi.org/10.1007/s00253-004-1568-8

Kouker, G., & Jaeger, K.-E. (1987). Specific and sensitive plate assay for bacterial lipases. *Applied and Environmental Microbiology, 53*(1), 211–213. https://doi.org/10.1128/aem.53.1.211-213.1987

Kumar, A., Dhar, K., Kanwar, S. S., & Arora, P. K. (2016). Lipase catalysis in organic solvents: Advantages and applications. *Biological Procedures Online, 18*, 2. https://doi.org/10.1186/s12575-016-0033-2

Kuwahara, K., Angkawidjaja, C., Matsumura, H., Koga, Y., Takano, K., & Kanaya, S. (2008). Importance of the Ca²⁺-binding sites in the N-catalytic domain of a family I.3 lipase for activity and stability. *Protein Engineering, Design & Selection, 21*(12), 737–744. https://doi.org/10.1093/protein/gzn057

Laane, C., Boeren, S., Vos, K., & Veeger, C. (1987). Rules for optimization of biocatalysis in organic solvents. *Biotechnology and Bioengineering, 30*(1), 81–87. https://doi.org/10.1002/bit.260300112

Liu, W., Li, M., & Yan, Y. (2017). Heterologous expression and characterization of a new lipase from *Pseudomonas fluorescens* Pf0-1 and used for biodiesel production. *Scientific Reports, 7*, 15711. https://doi.org/10.1038/s41598-017-16036-7

Martínez Gil, J. M., Reyes, R. V., Bastidas-Barranco, M., Giraldo, L., & Moreno-Piraján, J. C. (2022). Biodiesel production from transesterification with lipase from *Pseudomonas cepacia* immobilized on modified structured metal organic materials. *ACS Omega, 7*(46), 41882–41896. https://doi.org/10.1021/acsomega.2c02873

National Center for Biotechnology Information. (2026). *PubChem compound summaries*: methanol (CID 887), ethanol (CID 702), cyclohexane (CID 8078), hexane (CID 8058), heptane (CID 8900). https://pubchem.ncbi.nlm.nih.gov/

Ortiz, C., Ferreira, M. L., Barbosa, O., dos Santos, J. C. S., Rodrigues, R. C., Berenguer-Murcia, Á., Briand, L. E., & Fernandez-Lafuente, R. (2019). Novozym 435: The "perfect" lipase immobilized biocatalyst? *Catalysis Science & Technology, 9*(10), 2380–2420. https://doi.org/10.1039/C9CY00415G

Priyanka, P., Kinsella, G., Henehan, G. T., & Ryan, B. J. (2019). Isolation, purification and characterization of a novel solvent stable lipase from *Pseudomonas reinekei*. *Protein Expression and Purification, 153*, 121–130. https://doi.org/10.1016/j.pep.2018.08.007

Priyanka, P., Kinsella, G. K., Henehan, G. T., & Ryan, B. J. (2020). Isolation and characterization of a novel thermo-solvent-stable lipase from *Pseudomonas brenneri* and its application in biodiesel synthesis. *Biocatalysis and Agricultural Biotechnology, 29*, 101806. https://doi.org/10.1016/j.bcab.2020.101806 (open full text: https://arrow.tudublin.ie/schfsehart/380)

Ranganathan, S. V., Narasimhan, S. L., & Muthukumar, K. (2008). An overview of enzymatic production of biodiesel. *Bioresource Technology, 99*(10), 3975–3981. https://doi.org/10.1016/j.biortech.2007.04.060

Salihu, A., & Alam, M. Z. (2015). Solvent tolerant lipases: A review. *Process Biochemistry, 50*(1), 86–96. https://doi.org/10.1016/j.procbio.2014.10.019

Tan, T., Lu, J., Nie, K., Deng, L., & Wang, F. (2010). Biodiesel production with immobilized lipase: A review. *Biotechnology Advances, 28*(5), 628–634. https://doi.org/10.1016/j.biotechadv.2010.05.012
