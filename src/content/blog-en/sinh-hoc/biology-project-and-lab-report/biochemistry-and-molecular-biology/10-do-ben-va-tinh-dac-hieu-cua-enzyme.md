---
title: 'Enzyme Stability and Specificity: Optimal Does Not Mean Stable'
type: article
tags:
  - article
  - biology
  - biochemistry
  - enzyme-stability
  - substrate-specificity
section: Sinh học
folder: Sinh học / Biology Project and Lab Report / Biochemistry and Molecular Biology
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Sinh học/BV - 10 - Độ bền và tính đặc hiệu
  của enzyme (EN).md
url: /en/blog/xac-dinh-mot-so-tinh-chat-cua-enzyme-tiep/
topic: biology
updated: '2026-12-26'
date: '2026-12-26'
status: draft
order: 10
lang: en
translationUrl: /blog/xac-dinh-mot-so-tinh-chat-cua-enzyme-tiep/
translationTitle: 'Độ bền và tính đặc hiệu của enzyme: tối ưu không có nghĩa là bền'
description: >-
  Optimum temperature vs. enzyme stability (residual activity, T50, t½, Tm), and
  how to read specificity tests for α-amylase, urease and invertase.
isIndex: false
---
The optimum temperature (Topt) is the temperature at which an enzyme runs fastest when it is measured at that temperature. Thermostability is the share of activity left after the enzyme has been held at some temperature and then brought back to standard conditions for the assay. The two numbers are not the same. An α-amylase from the thermophilic bacterium *Anoxybacillus*, without Ca²⁺, has a Topt of 60 °C, a T50 of 63.5 °C and a Tm of 67.3 °C; with Ca²⁺, all three rise by about 10 °C (Liao et al., 2019). Substrate specificity is also a matter of degree: jack bean urease hydrolyzes urea with a kcat of 5870 s⁻¹, yet it still hydrolyzes acetamide with a kcat of 0.55 s⁻¹ (Dixon et al., 1980). If you are writing up an enzyme lab, this article walks through one dataset on α-amylase, urease and invertase: how to read the results, what to calculate, and which controls are missing.

<div class="callout callout-summary">
<p class="callout-title">Quick summary</p>

- An optimum measures activity *under* the test condition; stability measures the activity *left* after pre-incubation, assayed under standard conditions.
- T50 is the incubation temperature at which 50 % of activity remains after a fixed time; t½ is the incubation time at one temperature that leaves 50 %; Tm measures structure, not activity.
- Activity that is lost when assayed at pH 5.3 but returns when the enzyme is brought back to pH 6.5 points to reversible inhibition; activity lost after 30 minutes at 100 °C is irreversible inactivation.
- Urease is not "absolutely" specific: its kcat for acetamide is about 10⁴ times lower than for urea, and phenolphthalein cannot see the products of acetamide.
- A substrate × enzyme crossover design is a strong control, but it still lacks a no-enzyme tube.

</div>

## 1. Optimum and stability: two different questions

### 1.1. The optimum temperature depends on assay time

When you measure enzyme activity at several temperatures, two processes run at once. The catalytic rate rises with temperature, as for any chemical reaction. At the same time, at high temperature part of the enzyme loses its structure and stops working over time. The peak of the activity-versus-temperature curve is the balance point between these two trends. So it shifts with assay time: a 10-minute assay gives a higher Topt than a 60-minute one, because over 60 minutes the enzyme has more time to be inactivated. Calling it an apparent optimum temperature is more accurate.

Daniel and colleagues (2001) showed that not every temperature peak comes from inactivation. They proposed the Equilibrium Model: besides the active and denatured forms, an enzyme also has an inactive but not yet denatured form that equilibrates rapidly with the active form. As temperature rises, the equilibrium shifts toward the inactive form, and activity falls even though the enzyme is not damaged. The model fits data that activation energy and thermal stability alone cannot explain (Daniel & Danson, 2010); Peterson and colleagues (2007) describe how to measure its parameters.

In practice, an optimum temperature only means something when it comes with the assay time, pH, substrate and ion concentration. If you test only three levels, 4, 55 and 100 °C, then 55 °C is the best of the three levels tested, not Topt.

### 1.2. Residual activity, T50, t½ and Tm

Stability answers a different question: after enduring a condition for some time, how much catalytic capacity does the enzyme keep? The standard method is to incubate the enzyme without substrate under the test condition, chill it quickly, then assay activity under standard conditions. **Residual activity** is that activity divided by the activity of an untreated sample, times 100 %.

Two summary quantities come from residual activity. **T50** is the incubation temperature at which the enzyme keeps 50 % of its activity after a fixed time (usually 10–30 minutes). **t½** (half-life) is the incubation time at a fixed temperature that leaves 50 %. If inactivation is first-order, $A(t) = A_0 e^{-kt}$ and $t_{1/2} = \ln 2 / k$. **Tm** (melting temperature) measures structure instead: the temperature at which half the molecules are folded and half unfolded, determined by differential scanning calorimetry (DSC) or circular dichroism (CD).

Liao and colleagues (2019) measured all four quantities on the same α-amylase (AGXA, from *Anoxybacillus* sp. GXS-BL), with and without Ca²⁺:

| Quantity | How the study measured it | No Ca²⁺ | With Ca²⁺ |
|---|---|---|---|
| Topt | activity over 10 minutes at 40–80 °C, pH 8.0 | 60 °C | 70 °C |
| T50 | residual activity after 30 minutes at 60–80 °C | 63.5 °C | 73.8 °C |
| Tm | DSC | 67.3 °C | 77.8 °C |
| Survival at 70 °C | residual activity over incubation time | all lost after 4 minutes | above 90 % after 200 minutes |

The three temperatures for the same enzyme sit a few degrees apart, and the order Topt < T50 < Tm here is not a general rule. The big difference is in the last row. If you only measured Topt with a 10-minute assay, you would see a 10 °C gap between the two forms and miss the difference between 4 minutes and more than 200 minutes of survival at 70 °C.

<div class="callout callout-warning">
<p class="callout-title">Common mistakes in lab reports</p>

- Writing "the enzyme is stable at 80 °C" when you only measured activity at 80 °C for a few minutes. That is activity, not stability.
- Reporting Topt without the assay time, pH and ion concentration.
- Treating no color change as zero activity, when the correct conclusion is activity below the detection limit within the test time.

</div>

### 1.3. Reversible and irreversible inactivation

Lost activity may or may not come back. For *Bacillus licheniformis* α-amylase, Violet and Meunier (1989) showed that irreversible thermal inactivation passes through two steps, with a temperature-dependent intermediate. The Lumry–Eyring framework describes the general case: the protein unfolds reversibly, then the unfolded form undergoes an irreversible step such as aggregation (Sanchez-Ruiz, 1992). Feller and colleagues (1999) found that mesophilic α-amylases from pig pancreas, human salivary glands, *B. amyloliquefaciens* and *B. licheniformis* all unfold irreversibly when heated.

For α-amylase, Ca²⁺ is the main stabilizer. Dialysis against a chelator inactivates *B. licheniformis* α-amylase, but reversibly; with 5 mM CaCl₂, the enzyme is fully stable below 75 °C (Violet & Meunier, 1989). In homologous α-amylases, the height of the unfolding energy barrier scales with the number of bound Ca²⁺ ions (Kumari et al., 2010). Industry raises stability through immobilization, stabilizing additives and protein engineering (Bommarius & Paye, 2013). Seen from the protein side, denaturation by heat and pH is the same phenomenon covered in the article on [properties of proteins](/en/blog/xac-dinh-mot-so-tinh-chat-cua-protein/).

```mermaid
flowchart TB
    subgraph A["In-situ assay (optimum)"]
        A1["Enzyme + substrate"] --> A2["Incubate at test temperature or pH"] --> A3["Measure product"]
    end
    subgraph B["Pre-incubate, then assay (stability)"]
        B1["Enzyme, no substrate yet"] --> B2["Incubate at test temperature or pH"] --> B3["Return to standard conditions"] --> B4["Add substrate, measure residual activity"]
    end
```
*Figure 1. Two methods answer two questions. An in-situ assay tells you how fast the enzyme runs under that condition; pre-incubating and then assaying tells you how much enzyme is left after enduring that condition.*

## 2. Four experiments and how the colors were coded

The dataset used here comes from an undergraduate biochemistry lab session, one tube per condition, read by eye. Experiment 1 (E1) held 1 ml of α-amylase solution for 30 minutes at 4 °C (ice bucket), 80 °C (water bath) and 100 °C (boiling on a hot plate), cooled it, added 3 ml of 1 % starch, incubated at 55 °C, ran Lugol spot tests on a porcelain plate at minutes 0, 3, 6, 7 and 8.5, then tested the whole tube at the end. E2 mixed 0.1 ml of α-amylase with 0.9 ml of buffer at pH 5.3, 6.5 or 8.4, left it 10 minutes at room temperature, added 5 ml of pH 6.5 buffer and 1 ml of starch, incubated at 55 °C and read after 3 minutes. E3 added 1 ml of urease to 4 ml of 5 % urea or 5 % acetamide containing phenolphthalein. E4 was a crossover design: starch and sucrose, each with 1 % α-amylase and with yeast invertase; starch was read with Lugol, sucrose with Fehling.

| Exp. | Question | Variable | Controls present | Controls missing |
|---|---|---|---|---|
| 1 | Thermal stability | 4 / 80 / 100 °C, 30 minutes | 4 °C tube as reference | untreated sample at room temperature; replicates |
| 2 | pH stability | buffer pH 5.3 / 6.5 / 8.4, 10 minutes | pH 6.5 tube | 0-minute tube at each pH |
| 3 | Urease specificity | urea / acetamide | the substrate pair | no enzyme; enzyme without substrate |
| 4 | Amylase and invertase specificity | 2 substrates × 2 enzymes | each enzyme controls for the other | substrate without enzyme |

To compare tubes, Lugol colors were converted to an ordinal scale: blue-black = 0, black = 1, dark brown or earthy brown = 2, red-brown = 3, orange or yellow-orange = 4, yellow = 5. The step from 2 to 3 is less certain than the step from 4 to 5, so color codes should not be averaged. The usable quantity is the time to reach yellow, called the achromic point; relative activity is inversely proportional to that time, a rough estimate. A tube that is not yet yellow when the test stops is right-censored data: you only know that its time to yellow is longer than 8.5 minutes. How iodine gives different colors depending on glucan chain length is covered in the article on [qualitative tests for polysaccharides](/en/blog/cac-phan-ung-dinh-tinh-polysaccharide/).

## 3. Thermal stability: 80 °C survives, 100 °C does not

### 3.1. Reading the data

![Lugol color code over incubation time at 55 °C for three α-amylase tubes pretreated for 30 minutes at 4, 80 and 100 °C](/vault-assets/bv-10-o-ben-va-tinh-ac-hieu-cua-enzyme-1-en-c3125c80.webp)
*Figure 2. Lugol color code over incubation time at 55 °C for three α-amylase tubes pretreated for 30 minutes at 4, 80 and 100 °C. One tube per condition; classroom data.*

The tube pretreated at 80 °C reached yellow at minute 8.5. The 4 °C tube stopped at dark brown (code 2), and when Lugol was added to the whole tube it turned deep red-brown. The 100 °C tube stayed blue-black for the full 8.5 minutes.

Under the framework in section 1, the 4 °C tube is the reference: the enzyme was not heat-stressed, so its activity counts as 100 %. The residual activity of the 80 °C tube must therefore be at most 100 %. Yet the data show the 80 °C tube running faster, which means above 100 %, something the simple model does not allow. This needs explaining. It is not evidence that the enzyme got stronger after heating.

The 100 °C tube did not change color in 8.5 minutes: residual activity was below the detection limit, not necessarily 0 %.

### 3.2. The enzyme source decides the reading

The data only describe the enzyme as a 1 % α-amylase solution, without the source species. And α-amylases differ enormously in stability. *B. licheniformis* α-amylase had an optimum temperature of 93 °C in a study that expressed the cloned gene (Ortlepp et al., 1983), and 76 °C with a pH optimum of 5–7 in another strain (Bose & Das, 1996). Its crystal structure has three domains with a (β/α)₈ core; its thermostability has been linked to ionic interactions and internal packing (Hwang et al., 1997). Thermostable *Bacillus* α-amylases are the workhorse enzymes of industrial starch processing (Pandey et al., 2000).

The familiar line that most enzymes lose activity above 70 °C holds for enzymes from mesophiles, but not for enzymes from thermostable bacteria. Activity surviving 30 minutes at 80 °C fits a thermostable bacterial α-amylase better than salivary amylase, but that cannot be proven without knowing what the preparation label says.

Two cheap tests can check this hypothesis. Assay activity at 55, 70 and 80 °C: if the enzyme is a thermostable *Bacillus* α-amylase, activity at 70–80 °C will be higher than at 55 °C. Incubate the enzyme for 30 minutes at 80 °C with and without EDTA: because the stability of *B. licheniformis* α-amylase depends on Ca²⁺ (Violet & Meunier, 1989), EDTA should clearly lower residual activity.

### 3.3. Three explanations for the slower 4 °C tube

**(a) Starting temperature difference.** Mixing 1 ml of enzyme at 4 °C with 3 ml of starch, assuming the starch is at 25 °C and has the heat capacity of water, gives a starting mix at about (1 × 4 + 3 × 25)/4 ≈ 20 °C. An 80 °C tube that had not fully cooled could start above 55 °C. But a 4 ml test tube in a 55 °C bath usually reaches thermal equilibrium within a few minutes, so this explanation alone hardly covers a gap that lasts the whole 8.5 minutes.

**(b) The enzyme has a Topt above 55 °C.** If the enzyme is a thermostable *Bacillus* α-amylase, a still-warm 80 °C tube would run much faster in the first few minutes. (a) and (b) reinforce each other, but (b) only holds if the enzyme really is the thermostable kind.

**(c) Random variation or handling.** One tube per condition, with drops taken at slightly different times; with a single replicate, this possibility cannot be ruled out.

How to check: put a thermometer in the tube, equilibrate both tubes for 5 minutes at 55 °C before adding starch, add an untreated sample kept at room temperature, and run three replicates. If the two tubes change color at nearly the same time after thermal equilibration, explanation (a) is correct.

Compared with the in-situ assay in the article on [effects of temperature, pH and ions on amylase](/en/blog/xac-dinh-mot-so-tinh-chat-cua-enzyme/), a tube kept at 4 °C for the full 21 minutes did not hydrolyze starch, while enzyme stored at 4 °C and then moved to 55 °C still worked. Low temperature slows the reaction reversibly, though keep in mind that the two measurements may have used different enzyme sources.

## 4. pH stability: the clearest test of optimum versus stability

With pH, the comparison between in-situ assay and pre-incubation gives cleaner results. After 3 minutes at 55 °C, the tube pre-incubated at pH 6.5 was yellow; the pH 5.3 tube was earthy brown on the porcelain plate and yellow-orange when Lugol was added to the whole tube; the pH 8.4 tube was blue-black. Residual activity ranks pH 6.5 > pH 5.3 ≫ pH 8.4. At pH 5.3 most of the activity remained; a single reading after 3 minutes is not enough to quantify how much was lost.

| pH | In-situ assay (salivary amylase, 17 minutes) | Pre-incubated 10 minutes, assayed at pH 6.5 (3 minutes) | Interpretation |
|---|---|---|---|
| 5.3 | blue-black for all 17 minutes | earthy brown / yellow-orange | mostly reversible |
| 6.5 – 6.8 | yellow at minute 17 (pH 6.8) | yellow | good working range |
| 8.4 | blue-black for all 17 minutes | blue-black | no recovery within the test |

The in-situ column comes from a separate assay with salivary amylase, while section 3.2 noted that the enzyme source of the pre-incubation dataset is unknown. The two columns may therefore be two different enzymes, and the table shows only the trend; it does not support cell-by-cell comparison.

First, 0.9 ml of treatment buffer mixed with 5 ml of pH 6.5 buffer does not necessarily give pH 6.5. If all three buffers are the same 1/15 M phosphate system with an apparent pKa of 6.8 (a buffer of 2.5 ml Na₂HPO₄ + 2.5 ml KH₂PO₄ gives pH 6.8), you can calculate:

```python
import math

PKA2 = 6.8  # apparent pKa' of H2PO4-/HPO4^2- in 1/15 M buffer

def base_fraction(ph, pka=PKA2):
    """Fraction of phosphate present as HPO4^2- at a given pH."""
    r = 10 ** (ph - pka)
    return r / (1 + r)

def mix_ph(parts, pka=PKA2):
    """parts: list of (volume in ml, pH) for buffers of equal phosphate concentration."""
    base = sum(v * base_fraction(ph, pka) for v, ph in parts)
    acid = sum(v * (1 - base_fraction(ph, pka)) for v, ph in parts)
    return pka + math.log10(base / acid)

for ph_treat in (5.3, 6.5, 8.4):
    ph_final = mix_ph([(0.9, ph_treat), (5.0, 6.5)])
    print(f"Pretreated at pH {ph_treat}: pH during assay ≈ {ph_final:.2f}")
# Pretreated at pH 5.3: pH during assay ≈ 6.41
# Pretreated at pH 6.5: pH during assay ≈ 6.50
# Pretreated at pH 8.4: pH during assay ≈ 6.68
```

The pH 8.4 tube was assayed at about pH 6.7 and the pH 5.3 tube at about 6.4, both within the enzyme's good working range. So the blue-black color of the 8.4 tube is not due to the assay pH but to the enzyme having lost activity during the 10-minute incubation, provided the buffer assumption is right. That assumption has a weak spot: pH 8.4 is more than 1.5 units from pKa 6.8, where phosphate buffers poorly, so the pH 8.4 buffer may well be a different system.

The pH 8.4 result is the most surprising and needs repeating. A few hypotheses can be tested: diluting the enzyme tenfold in buffer may strip loosely bound Ca²⁺, and a chelator inactivates *B. licheniformis* α-amylase (Violet & Meunier, 1989); if the pH 8.4 buffer contains a Ca²⁺ chelator, that is the first suspect. The low enzyme amount after dilution also makes a 3-minute test less sensitive, and a tube mix-up cannot be ruled out.

The design is missing one important tube: at each pH, a tube that gets the pH 6.5 buffer immediately (0 minutes of incubation). Without it, you cannot separate the immediate effect of the buffer from inactivation over time. A time series of 0, 10, 30 and 60 minutes at each pH is better still: if residual activity at pH 5.3 stays nearly constant over time, inhibition at that pH is reversible; if it declines steadily, the enzyme is slowly denaturing.

## 5. Urease: very high specificity, but not absolute

The remaining two experiments no longer ask how much enzyme is left; they ask which substrate the enzyme picks. In E3, the urea tube turned pink and the acetamide tube did not change color. Urease is often cited as the example of absolute specificity, but kinetic data tell a different story. Dixon and colleagues (1980) first showed that acetamide and N-methylurea are substrates of jack bean urease; at pH 7.0 and 38 °C, kcat is 5870 s⁻¹ for urea, 85 for formamide, 0.55 for acetamide and 0.075 for N-methylurea. Thiourea was not hydrolyzed to any detectable extent.

![kcat of jack bean urease with four substrates, log scale](/vault-assets/bv-10-o-ben-va-tinh-ac-hieu-cua-enzyme-2-en-81f79c34.webp)
*Figure 3. kcat of jack bean urease with four substrates, log scale. Redrawn from data in Dixon et al. (1980).*

The urea/acetamide kcat ratio is 5870/0.55 ≈ 10⁴. Calling urease very highly specific is more accurate than calling it absolutely specific. The amount of product the enzyme makes from urea in one second takes about three hours with saturating acetamide (5870/0.55 ≈ 10,700 seconds); in a 10-minute classroom test, the fraction of acetamide hydrolyzed is orders of magnitude below the detection limit. kcat is only the maximum rate; a fuller measure of specificity is kcat/Km, for which this article has no acetamide data.

The second reason lies with the indicator: phenolphthalein cannot see the products of acetamide. Urease hydrolyzes urea into NH₃ and carbamate, and carbamate breaks down spontaneously into a second NH₃ and carbonic acid; in water, the products are ammonium and hydrogen carbonate (International Union of Biochemistry and Molecular Biology [IUBMB], n.d.-c). Two NH₃ per carbonic acid make the solution alkaline, and phenolphthalein changes color in the pH 8.2–9.8 range (National Center for Biotechnology Information [NCBI], n.d.-c). Acetamide hydrolyzes into acetic acid and NH₃ at a 1:1 ratio, which is ammonium acetate:

```python
pka_acetic = 4.76            # acetic acid, 25 °C
pka_nh4 = 14 - 4.751         # from the pKb of NH3 at 25 °C
print(f"pKa NH4+ = {pka_nh4:.2f}")
print(f"pH of ammonium acetate ≈ {(pka_acetic + pka_nh4) / 2:.1f}")
# pKa NH4+ = 9.25
# pH of ammonium acetate ≈ 7.0
```

With a pKa of 4.76 for acetic acid and a pKb of 4.751 for NH₃ at 25 °C (NCBI, n.d.-a, n.d.-b), an ammonium acetate solution has a pH of about 7.0, below the color-change range. Even if acetamide were hydrolyzed, phenolphthalein would stay colorless. To find out whether urease hydrolyzes acetamide at all, you have to measure NH₄⁺ (Nessler reagent or the Berthelot reaction) with long incubation and a large amount of enzyme.

E3 also lacks three controls: urea without enzyme, urease without substrate (the preparation may contain an alkaline buffer), and urea + acetamide + urease (to check that acetamide does not inhibit and that the indicator still changes color against an acetamide background).

Structurally, the urease active site holds two Ni atoms close together (Mazzei et al., 2020). The mechanism first proposed by Dixon and colleagues (1980) begins with urea binding through its O atom to one Ni²⁺ ion; the later steps have been the subject of a long debate (Mazzei et al., 2020). Urease also has a special place in history: Sumner (1926) crystallized urease from jack bean, the first demonstration that an enzyme is a protein and can be crystallized (IUBMB, n.d.-c).

## 6. α-Amylase and invertase: a 2×2 crossover design

![Results of the substrate × enzyme crossover design](/vault-assets/bv-10-o-ben-va-tinh-ac-hieu-cua-enzyme-3-en-3d390c6b.webp)
*Figure 4. Results of the substrate × enzyme crossover design. Green cell: hydrolysis; gray cell: none. Classroom data, one tube per cell.*

Starch with α-amylase turned yellow with Lugol (starch gone); starch with invertase gave dark blue (starch remaining). Sucrose with α-amylase gave light-blue Fehling (no reducing sugar); sucrose with invertase gave a brick-red Cu₂O precipitate. Positives sit on the diagonal, negatives off it.

Each enzyme is the negative control for the other, and each substrate is the negative control for the other. That is why the crossover result cannot be explained by a broken enzyme or a bad reagent.

The reason for specificity lies in the bond being cut. α-Amylase (EC 3.2.1.1) cleaves (1→4)-α-D-glucosidic bonds internally in polysaccharides containing three or more α-1,4-linked glucose units (IUBMB, n.d.-a). Sucrose is α-glucose(1→2)β-fructose and has no α-1,4 bond at all. Invertase, systematically named β-fructofuranosidase (EC 3.2.1.26), hydrolyzes terminal non-reducing β-D-fructofuranoside residues; it recognizes the fructose side of sucrose and is less choosy about the other side, and some invertases also act on short fructooligosaccharides such as raffinose (IUBMB, n.d.-b). That is group specificity, not absolute specificity. The structure of *Saccharomyces* invertase has the β-propeller catalytic domain of family GH32; the monomers assemble into dimers, and this assembly limits oligosaccharides longer than four units from entering the active site (Sainz-Polo et al., 2013).

Two historical models are often used to explain specificity: Fischer's (1894) lock-and-key and Koshland's (1958) induced fit. The first treats the active site as a rigid mold that fits the substrate exactly; the second holds that the enzyme changes shape when the substrate binds. They are useful as images, but real structures show that specificity also comes from parts far from the active site, such as the non-catalytic domains of invertase. In *B. licheniformis* α-amylase, the three catalytic residues Asp231, Glu261 and Asp328 sit in the (β/α)₈ core (Hwang et al., 1997).

Tube 4 is Fehling-positive because both glucose and fructose are reducing sugars. Fructose is a ketose, but in alkaline solution it isomerizes through an enediol intermediate (the Lobry de Bruyn–Alberda van Ekenstein transformation) and itself reduces Cu²⁺ (Speck, 1958; Delidovich & Palkovits, 2016); details are in the article on [qualitative tests for monosaccharides](/en/blog/cac-phan-ung-dinh-tinh-monosaccharide/).

The design still has weak points: there is no substrate-without-enzyme tube; the starch tubes were not tested with Fehling (maltose and dextrins also reduce Fehling); and incubation temperature is tied to the enzyme (amylase at 55 °C, invertase at room temperature), so the two factors are confounded.

The proposed design is 3 × 2 tubes, read with both reagents, incubated at the same temperature, with three replicates. The table below gives the expected results if both enzymes are as specific as theory says:

| Enzyme | Starch: Lugol / Fehling | Sucrose: Lugol / Fehling |
|---|---|---|
| No enzyme | blue-black / negative | no color change / negative |
| α-Amylase | yellow / positive | no color change / negative |
| Invertase | blue-black / negative | no color change / positive |

The no-enzyme row is the baseline: if sucrose without enzyme already gives a positive Fehling test (for example, from contaminating reducing sugar), the invertase tube result means nothing.

## 7. A stability protocol you can run in a teaching lab

Pulling the suggestions above together, a proper stability session with ordinary equipment could look like this. Liao and colleagues (2019) did almost exactly this: 30 minutes of incubation, 10 minutes of chilling at 4 °C, then residual activity assayed under standard conditions.

1. Incubate the enzyme without substrate at six temperatures (for example, 25, 60, 70, 80, 90, 100 °C) for three durations (10, 30, 60 minutes).
2. Chill quickly on ice, then equilibrate for 5 minutes at the assay temperature before adding substrate.
3. Measure activity with a quantitative assay (reducing sugar by DNS, or spectrophotometric iodine–starch) instead of reading colors by eye.
4. Calculate residual activity against the untreated sample, then calculate k, t½ and T50 (code below).
5. Repeat with and without Ca²⁺, and with and without EDTA.

```python
import numpy as np
import pandas as pd

# SIMULATED data (not real measurements): activity after incubation at 70 °C
ti = pd.DataFrame({
    "minutes": [0, 10, 20, 30, 45, 60],
    "activity": [1.20, 0.95, 0.74, 0.60, 0.42, 0.31],
})
ti["residual_pct"] = 100 * ti["activity"] / ti.loc[0, "activity"]
x = ti["minutes"].to_numpy()
y = np.log(ti["residual_pct"] / 100).to_numpy()
k = -(x @ y) / (x @ x)          # ln(A/A0) = -k t, regression through the origin
print(f"k = {k:.4f} /min; t½ = {np.log(2) / k:.1f} min")

# SIMULATED data: residual activity after 30 min at each temperature
td = pd.DataFrame({"temp_c": [25, 60, 70, 80, 90, 100],
                   "residual_pct": [100, 97, 85, 58, 21, 2]})
above = td[td["residual_pct"] >= 50].iloc[-1]
below = td[td["residual_pct"] < 50].iloc[0]
t50 = above.temp_c + (above.residual_pct - 50) * (below.temp_c - above.temp_c) / (
    above.residual_pct - below.residual_pct)
print(f"T50 (30 min) ≈ {t50:.1f} °C")
# k = 0.0230 /min; t½ = 30.2 min
# T50 (30 min) ≈ 82.2 °C
```

With real measurements, watch two things. If the plot of ln(residual activity) against time is curved, inactivation is not first-order, and the two-step model (Violet & Meunier, 1989) fits better than a single constant k. An interpolated T50 is only trustworthy when there are data points close to 50 % on both sides; Liao and colleagues (2019) used 2 °C steps around the transition.

Quantitative activity assays are covered in the article on [enzyme qualitative tests and amylase activity](/en/blog/dinh-tinh-va-xac-dinh-hoat-do-cua-enzyme/). The article on [lipase from Pseudomonas brenneri](/en/blog/danh-gia-hoat-tinh-cua-enzyme-lipase-tu-pseudomonas-brenneri-va-ung-dung-trong-t/) is an example of a study that reports stability as residual activity.

## 8. Frequently asked questions

**Why does Ca²⁺ make α-amylase more stable?** In homologous α-amylases, the energy barrier for unfolding rises with the number of bound Ca²⁺ ions (Kumari et al., 2010); for AGXA, the structural model places up to 4 Ca²⁺ ions in and between domains (Liao et al., 2019).

**Is urease absolutely specific?** Not quite. Jack bean urease also hydrolyzes formamide, acetamide and N-methylurea, but with kcat values roughly 70 to nearly 80,000 times lower than for urea (Dixon et al., 1980). Under classroom conditions, it behaves almost as if it were absolutely specific.

## 9. Conclusion

A good enzyme report states clearly whether it measures an optimum or stability. Combining in-situ assays with pre-incubation assays, this dataset shows that 4 °C slows the enzyme reversibly, pH 5.3 shows signs of mostly reversible inhibition, and 30 minutes at 100 °C (and possibly 10 minutes at pH 8.4) causes irreversible loss of activity. The statement that α-amylase is stable at 80 °C is a conclusion about one specific preparation, consistent with a thermostable bacterial amylase, not about α-amylase in general.

Urease and invertase are very highly specific under classroom conditions. Calling them absolute overstates it, and the limits of the indicator help create that appearance of absoluteness.

When you rerun the experiments, start with the three cheapest fixes: a substrate-without-enzyme tube for each reagent, a 0-minute tube at each pH, and the source label of the α-amylase preparation. The no-enzyme tube is the cheapest tube in the rack, and it is often the one that decides how far you are allowed to take your conclusions.

## References

Bommarius, A. S., & Paye, M. F. (2013). Stabilizing biocatalysts. *Chemical Society Reviews, 42*(15), 6534–6565. https://doi.org/10.1039/c3cs60137d

Bose, K., & Das, D. (1996). Thermostable alpha-amylase production using *Bacillus licheniformis* NRRL B14368. *Indian Journal of Experimental Biology, 34*(12), 1279–1282. https://pubmed.ncbi.nlm.nih.gov/9246926/

Daniel, R. M., & Danson, M. J. (2010). A new understanding of how temperature affects the catalytic activity of enzymes. *Trends in Biochemical Sciences, 35*(10), 584–591. https://doi.org/10.1016/j.tibs.2010.05.001

Daniel, R. M., Danson, M. J., & Eisenthal, R. (2001). The temperature optima of enzymes: A new perspective on an old phenomenon. *Trends in Biochemical Sciences, 26*(4), 223–225. https://doi.org/10.1016/s0968-0004(01)01803-5

Delidovich, I., & Palkovits, R. (2016). Catalytic isomerization of biomass-derived aldoses: A review. *ChemSusChem, 9*(6), 547–561. https://doi.org/10.1002/cssc.201501577

Dixon, N. E., Riddles, P. W., Gazzola, C., Blakeley, R. L., & Zerner, B. (1980). Jack bean urease (EC 3.5.1.5). V. On the mechanism of action of urease on urea, formamide, acetamide, N-methylurea, and related compounds. *Canadian Journal of Biochemistry, 58*(12), 1335–1344. https://doi.org/10.1139/o80-181

Feller, G., d'Amico, D., & Gerday, C. (1999). Thermodynamic stability of a cold-active α-amylase from the Antarctic bacterium *Alteromonas haloplanctis*. *Biochemistry, 38*(14), 4613–4619. https://doi.org/10.1021/bi982650+

Fischer, E. (1894). Einfluss der Configuration auf die Wirkung der Enzyme. *Berichte der deutschen chemischen Gesellschaft, 27*(3), 2985–2993. https://doi.org/10.1002/cber.18940270364

Hwang, K. Y., Song, H. K., Chang, C., Lee, J., Lee, S. Y., Kim, K. K., Choe, S., Sweet, R. M., & Suh, S. W. (1997). Crystal structure of thermostable alpha-amylase from *Bacillus licheniformis* refined at 1.7 Å resolution. *Molecules and Cells, 7*(2), 251–258. https://pubmed.ncbi.nlm.nih.gov/9163741/

International Union of Biochemistry and Molecular Biology. (n.d.-a). *EC 3.2.1.1: α-amylase*. ExplorEnz – The Enzyme Database. Retrieved December 26, 2026, from https://www.enzyme-database.org/query.php?ec=3.2.1.1

International Union of Biochemistry and Molecular Biology. (n.d.-b). *EC 3.2.1.26: β-fructofuranosidase*. ExplorEnz – The Enzyme Database. Retrieved December 26, 2026, from https://www.enzyme-database.org/query.php?ec=3.2.1.26

International Union of Biochemistry and Molecular Biology. (n.d.-c). *EC 3.5.1.5: urease*. ExplorEnz – The Enzyme Database. Retrieved December 26, 2026, from https://www.enzyme-database.org/query.php?ec=3.5.1.5

Koshland, D. E. (1958). Application of a theory of enzyme specificity to protein synthesis. *Proceedings of the National Academy of Sciences, 44*(2), 98–104. https://doi.org/10.1073/pnas.44.2.98

Kumari, A., Rosenkranz, T., Kayastha, A. M., & Fitter, J. (2010). The effect of calcium binding on the unfolding barrier: A kinetic study on homologous alpha-amylases. *Biophysical Chemistry, 151*(1–2), 54–60. https://doi.org/10.1016/j.bpc.2010.05.005

Liao, S.-M., Liang, G., Zhu, J., Lu, B., Peng, L.-X., Wang, Q.-Y., Wei, Y.-T., Zhou, G.-P., & Huang, R.-B. (2019). Influence of calcium ions on the thermal characteristics of α-amylase from thermophilic *Anoxybacillus* sp. GXS-BL. *Protein and Peptide Letters, 26*(2), 148–157. https://doi.org/10.2174/0929866526666190116162958

Mazzei, L., Musiani, F., & Ciurli, S. (2020). The structure-based reaction mechanism of urease, a nickel dependent enzyme: Tale of a long debate. *Journal of Biological Inorganic Chemistry, 25*(6), 829–845. https://doi.org/10.1007/s00775-020-01808-w

National Center for Biotechnology Information. (n.d.-a). *PubChem compound summary for CID 176, Acetic acid*. Retrieved December 26, 2026, from https://pubchem.ncbi.nlm.nih.gov/compound/176

National Center for Biotechnology Information. (n.d.-b). *PubChem compound summary for CID 222, Ammonia*. Retrieved December 26, 2026, from https://pubchem.ncbi.nlm.nih.gov/compound/222

National Center for Biotechnology Information. (n.d.-c). *PubChem compound summary for CID 4764, Phenolphthalein*. Retrieved December 26, 2026, from https://pubchem.ncbi.nlm.nih.gov/compound/4764

Ortlepp, S. A., Ollington, J. F., & McConnell, D. J. (1983). Molecular cloning in *Bacillus subtilis* of a *Bacillus licheniformis* gene encoding a thermostable alpha amylase. *Gene, 23*(3), 267–276. https://doi.org/10.1016/0378-1119(83)90017-3

Pandey, A., Nigam, P., Soccol, C. R., Soccol, V. T., Singh, D., & Mohan, R. (2000). Advances in microbial amylases. *Biotechnology and Applied Biochemistry, 31*(2), 135–152. https://doi.org/10.1042/BA19990073

Peterson, M. E., Daniel, R. M., Danson, M. J., & Eisenthal, R. (2007). The dependence of enzyme activity on temperature: Determination and validation of parameters. *Biochemical Journal, 402*(2), 331–337. https://doi.org/10.1042/BJ20061143

Sainz-Polo, M. A., Ramírez-Escudero, M., Lafraya, A., González, B., Marín-Navarro, J., Polaina, J., & Sanz-Aparicio, J. (2013). Three-dimensional structure of *Saccharomyces* invertase: Role of a non-catalytic domain in oligomerization and substrate specificity. *Journal of Biological Chemistry, 288*(14), 9755–9766. https://doi.org/10.1074/jbc.M112.446435

Sanchez-Ruiz, J. M. (1992). Theoretical analysis of Lumry–Eyring models in differential scanning calorimetry. *Biophysical Journal, 61*(4), 921–935. https://doi.org/10.1016/S0006-3495(92)81899-4

Speck, J. C. (1958). The Lobry de Bruyn–Alberda van Ekenstein transformation. *Advances in Carbohydrate Chemistry, 13*, 63–103. https://doi.org/10.1016/S0096-5332(08)60352-5

Sumner, J. B. (1926). The isolation and crystallization of the enzyme urease. *Journal of Biological Chemistry, 69*(2), 435–441. https://doi.org/10.1016/S0021-9258(18)84560-4

Violet, M., & Meunier, J. C. (1989). Kinetic study of the irreversible thermal denaturation of *Bacillus licheniformis* alpha-amylase. *Biochemical Journal, 263*(3), 665–670. https://doi.org/10.1042/bj2630665
