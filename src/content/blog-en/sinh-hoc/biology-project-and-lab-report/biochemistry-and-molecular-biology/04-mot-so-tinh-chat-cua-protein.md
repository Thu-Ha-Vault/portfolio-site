---
title: >-
  Casein's Isoelectric Point and Protein Colloid Stability: Five Precipitation
  Tests
type: article
tags:
  - article
  - biology
  - biochemistry
  - protein
  - isoelectric-point
section: Sinh học
folder: Sinh học / Biology Project and Lab Report / Biochemistry and Molecular Biology
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Sinh học/BV - 04 - Một số tính chất của
  protein (EN).md
url: /en/blog/xac-dinh-mot-so-tinh-chat-cua-protein/
topic: biology
updated: '2026-12-25'
date: '2026-12-25'
status: draft
order: 4
lang: en
translationUrl: /blog/xac-dinh-mot-so-tinh-chat-cua-protein/
translationTitle: 'Điểm đẳng điện của casein và độ bền keo protein: năm thí nghiệm kết tủa'
description: >-
  How precisely a casein turbidity test finds the isoelectric point:
  recalculated acetate pH, salting out, heat denaturation, TCA and heavy metals.
isIndex: false
---
Casein is the group of cow's milk phosphoproteins defined as the fraction that precipitates when skim milk is acidified to pH 4.6 at 20 °C (Farrell et al., 2004). The isoelectric points (pI) of the casein fractions don't coincide: they run from 4.44 (αs1-casein B) to 5.8 (κ-casein B). A turbidity test on casein in a series of acetate buffers is the standard classroom way to find the pI, but its five tubes sit 0.3–0.7 pH units apart. Calculated with the Henderson–Hasselbalch equation and an activity correction, the five tubes come out at pH 5.71 / 5.41 / 4.71 / 4.11 / 3.81; the pH 4.71 tube gives the most precipitate, so the test only pins the pI to roughly 4.4–5.1. This article is for students and instructors in biochemistry lab courses. It covers the mechanisms behind salting out, heat denaturation, and precipitation by TCA and heavy-metal ions, with code for redesigning the tube series.

<div class="callout callout-summary">
<p class="callout-title">Key points</p>

- The pI is the pH at which a protein's net charge is zero. At the pI the protein surface still carries many charged groups; the positives and negatives simply balance.
- The five acetate tubes only tell you that casein's pI lies around 4.4–5.1; the figure 4.7 is the pH of the tube with the most precipitate.
- Casein is a mixture of fractions with different pIs, so its precipitation zone is broad.
- Isoelectric precipitation, salting out, and pH-dependent heat denaturation can be explained by charge and the hydration layer; TCA and metal ions need additional mechanisms.

</div>

## Abstract

This article analyzes five protein precipitation experiments. The recalculated pH matches the series' target pH in tubes 3–5 (within 0.01); in tubes 1–2 the target pH is 0.11 lower than the calculated value. Maximum precipitation in the pH 4.71 tube places the pI between 4.41 and 5.06. Salting out and pH-dependent heat denaturation fit the two-factor model of colloid stability; precipitation by TCA and by metal ions requires additional mechanisms. Expressed as charge equivalents, 5 drops of 5 % FeCl₃ and 8 drops of 5 % CuSO₄ are nearly equal (a ratio of 0.92 if both salts are anhydrous).

## 1. The isoelectric point and protein colloid stability

### 1.1. pI: zero net charge

Proteins carry many groups that can gain or lose a proton: the carboxyls of Asp, Glu, and the C-terminus; the amino groups of Lys and the N-terminus; the guanidino group of Arg; the imidazole of His. At low pH, most of these groups are protonated and the protein is positively charged. At high pH, they lose their protons and the protein is negatively charged. The pI is the pH at which total positive and negative charge are equal (Nelson & Cox, 2021).

At the pI, a protein still carries plenty of surface charge; only the sum is zero. That is why the molecule doesn't move in an electric field. The same principle drives isoelectric focusing in [two-dimensional electrophoresis](/en/blog/dien-di-hai-chieu-2d-page/): a protein migrates through a pH gradient and stops exactly at its pI.

The pI is set by amino acid composition and by attached groups, such as the phosphate groups of casein. Proteins rich in Asp and Glu have low pIs; proteins rich in Lys and Arg have high ones. Reading protein properties from amino acid composition is also the thread of the [article on protein color reactions](/en/blog/phan-tich-dinh-tinh-amino-acid-va-protein/).

![Net charge and solubility of a hypothetical protein as a function of pH](/vault-assets/bv-04-mot-so-tinh-chat-cua-protein-1-en-b4d8722d.webp)
*Figure 1. Net charge and solubility of a hypothetical protein as a function of pH. The curves are a qualitative simulation for illustration, not measurements.*

Protein solubility is usually lowest near the pI (Figure 1), because the electrostatic repulsion that keeps molecules apart is weakest when net charge is zero. Kramer et al. (2012) compared seven proteins and found that the greater the negative surface charge, the higher the solubility. That is indirect evidence for the role of charge.

### 1.2. Two factors that keep a protein colloid stable

A protein solution is a colloid. It stays stable thanks to two factors: the shell of water around each molecule, and the repulsion between molecules carrying the same sign of charge. Lose both and the protein aggregates and settles out. The hydration layer is far from thin: about 0.3–0.4 g of water per gram of protein, and it plays a decisive part in maintaining both solubility and the native folded conformation (Wingfield, 1998).

The two factors are linked. High salt concentrations both strip water from the protein surface and screen electrostatic repulsion (Section 4.2).

### 1.3. Three ways to break colloid stability

The five experiments test three ways of breaking colloid stability. The first is adjusting the pH toward the pI to remove net charge (Experiment 1). The second is adding salt at high concentration to pull away water and screen charge (Experiment 2). The third is changing protein structure, with heat, a strong acid, or metal ions binding to the surface (Experiments 3–5).

```mermaid
flowchart TB
    A["Stable protein colloid<br/>like charges + hydration layer"] --> B["Shift pH to the pI<br/>Exp. 1: casein"]
    A --> C["High salt<br/>Exp. 2: (NH₄)₂SO₄"]
    A --> D["Change structure, bind ions<br/>Exp. 3 heat, Exp. 4 TCA, Exp. 5 Fe³⁺/Cu²⁺"]
    B --> E["Aggregation and precipitation"]
    C --> E
    D --> E
```

### 1.4. Casein: not one protein but four

Casein is the textbook case of isoelectric precipitation. The Committee on Nomenclature of Milk Proteins of the American Dairy Science Association defines casein as the phosphoproteins that precipitate when skim milk is acidified to pH 4.6 at 20 °C; the protein that stays soluble at that pH is called whey protein (Farrell et al., 2004). Most of the protein in cow's milk sits in particles called casein micelles (Dalgleish & Corredig, 2012). That is why milk curdles when it is acidified into this pH range.

Casein comprises four gene products, αs1, αs2, β, and κ, each with several genetic variants. Table 1 summarizes their content and pI from Farrell et al. (2004).

**Table 1.** Bovine casein fractions (Farrell et al., 2004, Table 1)

| Fraction | Content in skim milk (g/L) | Variant | pI |
|---|---|---|---|
| αs1-casein | 12–15 | B | 4.44–4.76 |
| αs2-casein | 3–4 | A | not listed |
| β-casein | 9–11 | A2 | 4.83–5.07 |
| κ-casein | 2–4 | A / B | 5.45–5.77 / 5.3–5.8 |

A footnote to the original table states that including a value in the table does not mean the Committee endorses it. Even so, the table shows that casein's pI is a range, not a single number. The two most abundant fractions (αs1 and β) have pIs within about 4.4–5.1, while κ-casein sits higher. The solubility of αS- and β-casein also depends strongly on pH, and it differs among casein micelles, sodium caseinate, and calcium caseinate (Post et al., 2012).

Casein's charge isn't evenly spread, either. In β-casein, the N-terminal tenth of the chain carries one-third of the total charge, while 75 % of the residues in the C-terminal tenth are hydrophobic amino acids (Farrell et al., 2004). A molecule built like that responds to pH quite differently from a globular protein with evenly distributed charge.

### 1.5. Questions addressed

The article asks three questions. First, does the pH calculated from the CH₃COO⁻/CH₃COOH ratio match the target pH of the acetate series, and with steps of 0.3–0.7 units, how narrowly can casein's pI be bracketed? Second, why do the pH 4.1 and 3.8 tubes still show heavy precipitate? Third, how far does the two-factor model go in explaining salting out, heat denaturation, TCA, and metal ions?

## 2. Materials and methods

### 2.1. The five experiments

The data come from a single lab session run by a group of students and cover the five experiments in Table 2. All observations were visual, and each condition was run once. The protocol did not measure pH with a meter. The pH listed for each tube in Experiment 1 is the series' target pH, so the article recalculates pH from the buffer ratio as a check on the design (Section 2.2).

**Table 2.** Conditions of the five experiments

| Experiment | Sample | Procedure | Readout |
|---|---|---|---|
| Exp. 1 – Casein pI | 0.4 % casein in 0.1 N CH₃COONa | 0.1 N CH₃COOH at 0.1 / 0.2 / 1.0 / 4.0 / 8.0 ml + water to 9 ml + 1 ml casein | turbidity |
| Exp. 2 – Salting out | whole egg white | 5 ml egg white + 5 ml saturated (NH₄)₂SO₄, 5 min, filter → precipitate 1; ~4 ml filtrate + 3 g crystals → precipitate 2; add 2–3 ml water | precipitation speed, redissolution |
| Exp. 3 – Heat | 5 % egg white, 2 ml/tube | tube 1 nothing added; 2: 1 drop 1 % acetic acid; 3: 0.5 ml 10 % acetic acid; 4: 0.5 ml 10 % NaOH; 5: as tube 3 + 3–4 drops saturated NaCl; boil | amount of precipitate |
| Exp. 4 – TCA | 5 % egg white, 1 ml | + 5 drops 10 % TCA | precipitate or not |
| Exp. 5 – Heavy metals | 5 % egg white, 2 ml | 1 drop 5 % FeCl₃ or 5 % CuSO₄; take 0.5 ml, keep adding salt until the precipitate dissolves | number of drops |

### 2.2. Recalculating the pH of the acetate series

Each tube contains 0.1 mmol acetate (1 ml of 0.1 N CH₃COONa) and 0.01–0.8 mmol CH₃COOH. Both are in the same 10 ml volume, so the concentration ratio equals the mole ratio. The Henderson–Hasselbalch pH is:

$$\mathrm{pH} = \mathrm{p}K_a + \log\frac{[\mathrm{A^-}]}{[\mathrm{HA}]}$$

with a pKa for acetic acid of 4.756 at 25 °C (National Center for Biotechnology Information [NCBI], n.d.-a). Making a buffer from a weak acid and its salt is reviewed in the section on [acids, bases, and buffers](/en/blog/hoa-hoc-hoa-dai-cuong-hoa-phan-tich-hoa-huu-co/). The equation uses concentrations in place of activities, so it carries error in dilute solutions and when ionic strength changes (Po & Senozan, 2001). To correct for this, the activity coefficient of the acetate ion was estimated with the Davies equation:

$$\log\gamma = -0.509\,z^2\left(\frac{\sqrt{I}}{1+\sqrt{I}} - 0.3\,I\right)$$

The ionic strength I ≈ 0.01 M (from Na⁺ and acetate at 0.01 M), giving log γ = −0.045. The corrected pH equals the Henderson–Hasselbalch pH minus 0.045.

<div class="callout callout-note">
<p class="callout-title">Calculation assumptions</p>

- The buffering capacity of the 4 mg of casein in each tube is ignored.
- Dissociation of CH₃COOH is ignored (in tube 1, [H⁺] is only about 0.2 % of [HA]).
- The activity of neutral CH₃COOH equals its concentration; temperature is 25 °C.
- Pipets deliver exactly the volumes listed in Table 2.

</div>

### 2.3. Coding turbidity

The four levels (slight, moderate, heavy, heaviest) were converted to an ordinal 1–4 scale for plotting precipitation against pH. An ordinal scale keeps order but not distance. The step from moderate to heavy is not necessarily the same size as the step from heavy to heaviest.

### 2.4. Converting to equivalents in Experiment 5

A 5 % (w/v) solution contains 50 g of salt per liter. Charge equivalents equal molar concentration times ionic charge (3 for Fe³⁺, 2 for Cu²⁺). Because it isn't known whether the salts were anhydrous or hydrated, the article works through four cases: FeCl₃ (162.20 g/mol), FeCl₃·6H₂O (270.30), CuSO₄ (159.61), and CuSO₄·5H₂O (249.69). If both salts were dispensed from the same type of dropper, drop volume cancels out when you compare ratios.

### 2.5. Estimating saturation in Experiment 2

Mixing equal volumes of egg white and saturated (NH₄)₂SO₄ gives about 50 % saturation. The mass of solid salt needed to raise one liter of solution from saturation S₁ to S₂ follows Wingfield (1998):

$$g = \frac{G_{sat}(S_2 - S_1)}{1 - P\,S_2}$$

where, at 25 °C, G_sat = 541.80 g (the salt contained in one liter of saturated solution) and P = 0.2945.

The code below runs all three calculations with Python 3 and pandas.

```python
import math
import pandas as pd

PKA, A = 4.756, 0.509          # acetic acid at 25 °C; Debye–Hückel constant
I = 0.1 / 10                   # 0.1 mmol Na+ in 10 ml -> 0.01 M

def log_gamma(z, I):           # Davies equation
    s = math.sqrt(I)
    return -A * z**2 * (s / (1 + s) - 0.3 * I)

v_hac = [0.1, 0.2, 1.0, 4.0, 8.0]          # ml of 0.1 N CH3COOH
ph = [PKA + math.log10(0.1 / (v * 0.1)) + log_gamma(-1, I) for v in v_hac]
print([round(x, 2) for x in ph])           # [5.71, 5.41, 4.71, 4.11, 3.81]

salts = pd.DataFrame({"M": [162.20, 270.30, 159.61, 249.69], "z": [3, 3, 2, 2],
                      "drops": [5, 5, 8, 8]},
                     index=["FeCl3", "FeCl3.6H2O", "CuSO4", "CuSO4.5H2O"])
salts["eq_L"] = 50 / salts["M"] * salts["z"]
salts["eq_x_drops"] = salts["eq_L"] * salts["drops"]
print(salts.round(3))

G_SAT, P = 541.80, 0.2945                  # (NH4)2SO4, 25 °C
print(round(G_SAT * (1.0 - 0.5) / (1 - P * 1.0), 1))   # 384.0 g/L
```

## 3. Results

### 3.1. Recalculated pH versus target pH

**Table 3.** pH of the acetate series

| Tube | CH₃COOH (mmol) | [A⁻]/[HA] | Henderson–Hasselbalch pH | Davies-corrected pH | Target pH | Precipitate |
|---|---|---|---|---|---|---|
| 1 | 0.01 | 10 | 5.76 | 5.71 | 5.6 | Slight |
| 2 | 0.02 | 5 | 5.45 | 5.41 | 5.3 | Moderate |
| 3 | 0.10 | 1 | 4.76 | 4.71 | 4.7 | Heaviest |
| 4 | 0.40 | 0.25 | 4.15 | 4.11 | 4.1 | Heavy |
| 5 | 0.80 | 0.125 | 3.85 | 3.81 | 3.8 | Heavy |

In the three acid-rich tubes (3–5), calculated and target pH agree within 0.01 units. In the two low-acid tubes (1–2), the target pH is 0.11 below the calculated value. A pH calculated from the buffer ratio is only an estimate, and these two tubes are the most sensitive to pipetting error because they hold just 0.1–0.2 ml of acid. Over-delivering 0.02 ml in tube 1 is enough to lower the pH by 0.08 (log(0.10/0.12)). That is why pH should be measured with a meter, not just calculated.

The 0.11 discrepancy is small next to the spacing between tubes, so it doesn't change the conclusion about where precipitation peaks. With the 0.25-unit steps proposed in Section 5, it's a different story: an error of 0.1 is close to half a step, and measuring pH becomes mandatory.

### 3.2. Precipitation as a function of pH

The precipitation order is 3 > 4 = 5 > 2 > 1, with the maximum in tube 3 (pH 4.71). The neighboring tubes are at pH 4.11 and 5.41, so the crudest estimate puts the pI between 4.1 and 5.4. Taking the midpoints between the peak tube and each neighbor gives a reasonable range of 4.41–5.06 (Figure 2).

![Casein precipitation against recalculated pH](/vault-assets/bv-04-mot-so-tinh-chat-cua-protein-2-en-d7457fa8.webp)
*Figure 2. Casein precipitation against recalculated pH. Shaded band: pI range inferred from the midpoints between tubes. Purple bars: pI ranges of three casein fractions from Farrell et al. (2004). Dotted line: pH 4.6 from the definition of casein.*

On the acid side of the peak, precipitation doesn't drop. Tubes 4 and 5 still show heavy precipitate, while on the alkaline side it falls steadily from heaviest to moderate to slight.

### 3.3. Salting out

At about 50 % saturation, precipitate 1 formed quickly and was opaque white. When 3 g of (NH₄)₂SO₄ crystals were added to about 4 ml of filtrate, precipitate 2 formed slowly and was only faintly cloudy. By the formula in Section 2.5, going from 50 % to 100 % saturation takes about 384 g per liter, or 1.54 g for 4 ml. Three grams is nearly double that, so the filtrate was saturated with crystals left over. When distilled water was added, precipitate 2 dissolved completely and quickly; precipitate 1 dissolved slowly and stayed hazy white.

### 3.4. Heat denaturation

After boiling, the precipitation order was 2 > 5 > 1 > 3 = 4. Tube 2 (one drop of 1 % acetic acid) gave the most precipitate. Tube 3 (a lot of acid) and tube 4 (NaOH) gave almost none. Tube 5 had the same amount of acid as tube 3 plus saturated NaCl, yet it precipitated heavily, second only to tube 2.

### 3.5. TCA

An opaque white precipitate appeared as soon as TCA was added. If each drop is about 0.05 ml (an assumption, since drop volume wasn't recorded), 5 drops of 10 % TCA in 1 ml of sample give a final concentration of about 2 % (w/v), or roughly 0.12 M. With a pKa of 0.51 and a molar mass of 163.38 g/mol (NCBI, n.d.-b), the pH of that solution is about 1.0, ignoring the buffering capacity of the protein.

### 3.6. Heavy metals

After one drop of salt produced a precipitate, it took 5 more drops of FeCl₃ or 8 more drops of CuSO₄ to redissolve it. Table 4 converts drop counts into charge equivalents.

**Table 4.** Equivalent conversion in Experiment 5

| 5 % (w/v) salt | Concentration (M) | Equivalents (eq/L) | Drops | Equivalents × drops |
|---|---|---|---|---|
| FeCl₃ anhydrous | 0.308 | 0.925 | 5 | 4.62 |
| FeCl₃·6H₂O | 0.185 | 0.555 | 5 | 2.77 |
| CuSO₄ anhydrous | 0.313 | 0.627 | 8 | 5.01 |
| CuSO₄·5H₂O | 0.200 | 0.400 | 8 | 3.20 |

![Amount of salt needed to redissolve the precipitate in Experiment 5, in charge equivalents and in moles of metal ion, under four assumptions about the salt form](/vault-assets/bv-04-mot-so-tinh-chat-cua-protein-3-en-a83177fa.webp)
*Figure 3. Amount of salt needed to redissolve the precipitate in Experiment 5, in charge equivalents and in moles of metal ion, under four assumptions about the salt form.*

If both salts are anhydrous, the amount of positive charge added is almost the same (Fe/Cu ratio = 0.92), even though the number of Fe³⁺ ions is only 0.62 times the number of Cu²⁺ ions. If the FeCl₃ is hydrated and the CuSO₄ anhydrous, the charge ratio drops to 0.55; the other way around, it is 1.44.

## 4. Discussion

### 4.1. Casein's pI: what the test tells you

The result agrees with the literature. Maximum precipitation sits close to the pH 4.6 in the definition of casein and inside the pI ranges of αs1- and β-casein (Farrell et al., 2004). But 4.7 is the pH of the tube with the most precipitate, not a measured pI. With steps of 0.6–0.7 units around the peak, the test only says that the pI lies within about 4.4–5.1. Narrowing it down takes extra tubes at pH 4.4 and 5.0 (Section 5).

Three reasons could explain why tubes 4 and 5 still precipitate heavily. One: casein is a mixture of fractions with different pIs (Table 1), so its precipitation zone is wider than that of a pure protein. Two: an observation made right after mixing may not have reached equilibrium, and precipitate that has already formed may redissolve slowly. Three: the eye has trouble telling heaviest from heavy.

The first reason can be checked against Figure 2. Tube 3 (pH 4.71) falls inside the pI range of αs1-casein and next to that of β-casein, the two fractions that make up most of the casein. In tube 2 (pH 5.41), these two fractions already carry a clear negative charge, while κ-casein is near its own pI; precipitation drops to moderate. In tubes 4 and 5, every fraction is below its pI and positively charged, but the net charge may not yet be large enough to pull the precipitate back into solution within the observation time. This reading fits the data but isn't a conclusion. To be sure, you would need to track turbidity over time.

The casein here had been separated from milk and redissolved in sodium acetate, so it was no longer in micelles as in fresh milk. The pH-dependent solubility of micelles, sodium caseinate, and calcium caseinate differs (Post et al., 2012), so the test result can't stand in for the coagulation pH of milk.

### 4.2. Salting out and the Hofmeister series

At low salt concentrations (below about 0.15 M), the solubility of globular proteins rises (salting-in). At high concentrations, solubility falls and the protein precipitates (salting out) (Wingfield, 1998). Salting out works through preferential hydration: salt is excluded from the layer of water bound closely to the protein surface, which makes it energetically more favorable for the protein to separate from solution (Wingfield, 1998). Arakawa and Timasheff (1984) measured preferential hydration increasing in the order Cl⁻ < CH₃COO⁻ < SO₄²⁻, the same order the anions take in the Hofmeister series (Zhang & Cremer, 2006; Kunz et al., 2004).

(NH₄)₂SO₄ is the salt of choice because sulfate is a strong salting-out ion and the salt is extremely soluble: up to 4.1 M at 25 °C, far more than any phosphate salt (Wingfield, 1998). At high concentration, the dense crowd of ions screens the electrostatic repulsion between molecules.

Egg white is a mixture of many proteins. Ovalbumin makes up about 54 %, ovotransferrin 12 %, ovomucoid 11 %, and ovomucin and lysozyme 3.5 % each (Abeyrathne et al., 2013). So the precipitate at 50 % saturation and the precipitate at full saturation are both mixtures of many proteins. Smaller proteins generally need more salt than larger ones to precipitate; serum IgG, for example, precipitates at 40–45 % saturation (Wingfield, 1998). This kind of fractional precipitation is the first step in many enzyme purification protocols, for example for [L-methioninase](/en/blog/phan-tach-va-xac-dinh-dac-tinh-l-methioninase-tu-trichoderma-harzianum/).

Adding solid (NH₄)₂SO₄ also acidifies the solution, which is why Wingfield (1998) recommends at least 50 mM buffer. Whole egg white has no such buffer, so the pH of the filtrate may have shifted when the 3 g of crystals went in.

Salt-induced precipitation is reversible. The protein comes out of solution because its solubility drops, not because it denatures, so it redissolves in buffer (Wingfield, 1998). Precipitate 2 dissolved completely, just as expected. Precipitate 1 dissolved slowly and stayed hazy, possibly because some protein denatured at the surface during shaking or filtering, or because the precipitate contained poorly soluble components. The data can't distinguish between these two possibilities.

### 4.3. Heat denaturation depends on pH

Heat unfolds proteins and exposes hydrophobic regions; the unfolded molecules then aggregate. For ovalbumin at pH 7, denaturation follows irreversible first-order kinetics, and its rate does not depend on protein or salt concentration (Weijers et al., 2003).

The results from the five tubes are consistent with a charge-based explanation. Egg white proteins have a pI of about 5.0 (Chang et al., 2016). A single drop of 1 % acetic acid in tube 2 may bring the pH close to that range; the unfolded molecules then barely repel one another and aggregate strongly. Tube 3 (a lot of acid) and tube 4 (NaOH) are far from the pI, the proteins carry a large net charge and repel each other, and the solution stays nearly clear. Because pH wasn't measured, the idea that tube 2 sat near the pI is an inference.

Tube 5 shows the role of charge most clearly. It had the same amount of acid as tube 3, but the NaCl may have screened the electrostatic repulsion, letting the denatured molecules aggregate. Kleemann et al. (2018) likewise reported that adding NaCl to egg white protein solutions had the same effect as lowering the pH toward the pI during heat-set gelation.

### 4.4. TCA: not an isoelectric mechanism

TCA (trichloroacetic acid) is a strong acid with a pKa of 0.51 (NCBI, n.d.-b). At a pH of about 1 (Section 3.5), egg white proteins are far from their pI, so isoelectric precipitation can't explain what happens.

Rajalingam et al. (2009) showed that the TCA precipitation curve is U-shaped and independent of the physicochemical properties of the protein. Fully unfolded protein is precipitated by TCA much less efficiently than the intermediate state. For the protein aFGF, a partially structured, molten-globule-like intermediate accumulates most at 5 % (w/v) trichloroacetate; these intermediates associate reversibly with each other and precipitate. TCA precipitation is a routine step in preparing samples for proteomics (Rajalingam et al., 2009).

### 4.5. Heavy metals: precipitate, then redissolve

Multivalent metal ions bind to carboxylate groups on the protein surface, reducing the negative charge and causing aggregation. With excess ions, the surface charge flips sign and the protein goes back into solution. Zhang et al. (2008) described this with trivalent ions (Y³⁺, La³⁺) acting on negatively charged globular proteins: the proteins condense between two critical concentrations, C* and C**, and redissolve above C**. The phenomenon is called reentrant condensation and is driven by short-range electrostatic interactions between the multivalent cations and acidic residues.

```mermaid
flowchart TB
    A["Few M³⁺ ions<br/>protein still negative, soluble"] --> B["Between C* and C**<br/>surface charge near 0, precipitates"]
    B --> C["Excess ions, above C**<br/>charge flips positive, redissolves"]
```

Experiment 5 follows these three steps exactly: the first drop of salt produces a precipitate, and later drops dissolve it.

Roosen-Runge et al. (2013) found charge inversion with many protein–salt pairs. However, the phase-separation zone was much narrower with acidic salts such as AlCl₃ and FeCl₃ than with YCl₃ and LaCl₃, because hydrolysis of the metal ion changes the pH. These studies used purified proteins under conditions unlike egg white, so they serve only as an analogous mechanism.

According to Table 4, if both salts are anhydrous, 5 drops of FeCl₃ and 8 drops of CuSO₄ deliver nearly the same amount of positive charge. That fits the reading that total added charge is what matters, rather than Fe³⁺ itself being more potent than Cu²⁺. FeCl₃ also hydrolyzes and acidifies the solution, so part of the redissolution may be due to pH; separating the two effects requires measuring pH after every drop. The 5 % egg white was made from fresh eggs, and its protein content wasn't measured. As a result, drop counts can only be compared between two series that share the same solution, as here, not with another run.

## 5. Conclusions and a redesign proposal

The casein turbidity test agrees qualitatively with the literature but only brackets the pI within about 4.4–5.1. The charge and hydration-layer model explains isoelectric precipitation, salting out, and pH-dependent heat denaturation well. TCA precipitation needs the partially structured intermediate mechanism; precipitation by metal ions needs the charge-inversion mechanism.

<div class="callout callout-warning">
<p class="callout-title">Three easy misreadings</p>

- Treating the pH of the tube with the most precipitate as the pI. That is the position of one tube; its precision is limited by the pH step between tubes.
- Treating pH calculated from the buffer ratio as the true pH. A 0.02 ml pipetting error in a low-acid tube already shifts the pH by 0.08.
- Comparing drop counts of two different salts without converting to equivalents and without knowing the salt form.

</div>

If you teach or redesign this lab, these four changes are worth making first:

1. Measure the pH of every tube with a pH meter.
2. Use an eight-tube series with 0.25-unit steps (Table 5), keeping acetate constant so ionic strength doesn't change.
3. Measure turbidity with a spectrophotometer, for example at 600 nm, in triplicate.
4. In Experiment 5, record the salt form, use a micropipette instead of drops, and measure pH after each addition.

**Table 5.** Proposed eight-tube series (1 ml casein in 0.1 N CH₃COONa, 10 ml total)

| Target pH | 0.1 N CH₃COOH (ml) | Water (ml) |
|---|---|---|
| 3.80 | 8.15 | 0.85 |
| 4.05 | 4.58 | 4.42 |
| 4.30 | 2.58 | 6.42 |
| 4.55 | 1.45 | 7.55 |
| 4.80 | 0.82 | 8.18 |
| 5.05 | 0.46 | 8.54 |
| 5.30 | 0.26 | 8.74 |
| 5.55 | 0.14 | 8.86 |

Table 5 was calculated with the formula in Section 2.2. The three highest-pH tubes need less than 0.5 ml of acid, so they call for a micropipette; a 0.02 ml error in the 5.55 tube already shifts the pH by about 0.06. The new series puts two tubes inside the 4.41–5.06 range that the five-tube series leaves empty, enough to tell whether the peak lies closer to 4.55 or to 4.80.

The charged groups and tertiary structure discussed here also govern enzyme activity as a function of pH and temperature, the subject of two articles on [amylase under different temperatures, pH, and ions](/en/blog/xac-dinh-mot-so-tinh-chat-cua-enzyme/) and [enzyme stability](/en/blog/xac-dinh-mot-so-tinh-chat-cua-enzyme-tiep/).

## Frequently asked questions

**What is the isoelectric point of casein?** There isn't a single number. Casein is defined by precipitation at pH 4.6 and 20 °C; the pI of αs1-casein B is 4.44–4.76, of β-casein A2 4.83–5.07, and of κ-casein A 5.45–5.77 (Farrell et al., 2004).

**Does ammonium sulfate salting out damage the protein?** Usually not. The protein precipitates because its solubility drops, not because it denatures, so it redissolves in buffer and the salt can be removed by gel filtration (Wingfield, 1998).

**Why does TCA precipitate proteins?** Not by bringing the pH to the pI. TCA is a strong acid (pKa 0.51); it produces a partially structured intermediate state, and these intermediates associate with each other and precipitate (Rajalingam et al., 2009).

## References

Abeyrathne, E. D. N. S., Lee, H. Y., & Ahn, D. U. (2013). Egg white proteins and their potential use in food processing or as nutraceutical and pharmaceutical agents—A review. *Poultry Science, 92*(12), 3292–3299. https://doi.org/10.3382/ps.2013-03391

Arakawa, T., & Timasheff, S. N. (1984). Mechanism of protein salting in and salting out by divalent cation salts: Balance between hydration and salt binding. *Biochemistry, 23*(25), 5912–5923. https://doi.org/10.1021/bi00320a004

Chang, C., Niu, F., Su, Y., Qiu, Y., Gu, L., & Yang, Y. (2016). Characteristics and emulsifying properties of acid and acid-heat induced egg white protein. *Food Hydrocolloids, 54*, 342–350. https://doi.org/10.1016/j.foodhyd.2015.09.026

Dalgleish, D. G., & Corredig, M. (2012). The structure of the casein micelle of milk and its changes during processing. *Annual Review of Food Science and Technology, 3*, 449–467. https://doi.org/10.1146/annurev-food-022811-101214

Farrell, H. M., Jr., Jimenez-Flores, R., Bleck, G. T., Brown, E. M., Butler, J. E., Creamer, L. K., Hicks, C. L., Hollar, C. M., Ng-Kwai-Hang, K. F., & Swaisgood, H. E. (2004). Nomenclature of the proteins of cows' milk—Sixth revision. *Journal of Dairy Science, 87*(6), 1641–1674. https://doi.org/10.3168/jds.S0022-0302(04)73319-6

Kleemann, C., Selmer, I., Smirnova, I., & Kulozik, U. (2018). Tailor made protein based aerogel particles from egg white protein, whey protein isolate and sodium caseinate: Influence of the preceding hydrogel characteristics. *Food Hydrocolloids, 83*, 365–374. https://doi.org/10.1016/j.foodhyd.2018.05.021

Kramer, R. M., Shende, V. R., Motl, N., Pace, C. N., & Scholtz, J. M. (2012). Toward a molecular understanding of protein solubility: Increased negative surface charge correlates with increased solubility. *Biophysical Journal, 102*(8), 1907–1915. https://doi.org/10.1016/j.bpj.2012.01.060

Kunz, W., Lo Nostro, P., & Ninham, B. W. (2004). The present state of affairs with Hofmeister effects. *Current Opinion in Colloid & Interface Science, 9*(1–2), 1–18. https://doi.org/10.1016/j.cocis.2004.05.004

National Center for Biotechnology Information. (n.d.-a). *PubChem compound summary for CID 176, Acetic acid*. Retrieved December 25, 2026, from https://pubchem.ncbi.nlm.nih.gov/compound/176

National Center for Biotechnology Information. (n.d.-b). *PubChem compound summary for CID 6421, Trichloroacetic acid*. Retrieved December 25, 2026, from https://pubchem.ncbi.nlm.nih.gov/compound/6421

Nelson, D. L., & Cox, M. M. (2021). *Lehninger principles of biochemistry* (8th ed.). Macmillan Learning.

Po, H. N., & Senozan, N. M. (2001). The Henderson-Hasselbalch equation: Its history and limitations. *Journal of Chemical Education, 78*(11), 1499. https://doi.org/10.1021/ed078p1499

Post, A. E., Arnold, B., Weiss, J., & Hinrichs, J. (2012). Effect of temperature and pH on the solubility of caseins: Environmental influences on the dissociation of αS- and β-casein. *Journal of Dairy Science, 95*(4), 1603–1616. https://doi.org/10.3168/jds.2011-4641

Rajalingam, D., Loftis, C., Xu, J. J., & Kumar, T. K. S. (2009). Trichloroacetic acid-induced protein precipitation involves the reversible association of a stable partially structured intermediate. *Protein Science, 18*(5), 980–993. https://doi.org/10.1002/pro.108

Roosen-Runge, F., Heck, B. S., Zhang, F., Kohlbacher, O., & Schreiber, F. (2013). Interplay of pH and binding of multivalent metal ions: Charge inversion and reentrant condensation in protein solutions. *The Journal of Physical Chemistry B, 117*(18), 5777–5787. https://doi.org/10.1021/jp401874t

Weijers, M., Barneveld, P. A., Cohen Stuart, M. A., & Visschers, R. W. (2003). Heat-induced denaturation and aggregation of ovalbumin at neutral pH described by irreversible first-order kinetics. *Protein Science, 12*(12), 2693–2703. https://doi.org/10.1110/ps.03242803

Wingfield, P. (1998). Protein precipitation using ammonium sulfate. *Current Protocols in Protein Science, 13*, Appendix 3F. https://doi.org/10.1002/0471140864.psa03fs13

Zhang, F., Skoda, M. W. A., Jacobs, R. M. J., Zorn, S., Martin, R. A., Martin, C. M., Clark, G. F., Weggler, S., Hildebrandt, A., Kohlbacher, O., & Schreiber, F. (2008). Reentrant condensation of proteins in solution induced by multivalent counterions. *Physical Review Letters, 101*(14), 148101. https://doi.org/10.1103/PhysRevLett.101.148101

Zhang, Y., & Cremer, P. S. (2006). Interactions between macromolecules and ions: The Hofmeister series. *Current Opinion in Chemical Biology, 10*(6), 658–663. https://doi.org/10.1016/j.cbpa.2006.09.020
