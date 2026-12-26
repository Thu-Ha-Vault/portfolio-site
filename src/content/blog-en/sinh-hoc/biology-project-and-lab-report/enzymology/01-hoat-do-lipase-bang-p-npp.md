---
title: >-
  Measuring Lipase Activity with p-NPP: Principle, Protocol, Unit Math, and
  Error Sources
type: article
tags:
  - article
  - biology
  - enzymology
  - lipase
  - enzyme-assay
section: Sinh học
folder: Sinh học / Biology Project and Lab Report / Enzymology
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Sinh học/BV - 01 - Hoạt độ lipase bằng
  p-NPP (EN).md
url: /en/blog/hoat-do-enzyme/
topic: biology
updated: '2026-12-24'
date: '2026-12-24'
status: draft
order: 1
lang: en
translationUrl: /blog/hoat-do-enzyme/
translationTitle: 'Đo hoạt độ lipase bằng p-NPP: nguyên lý, protocol, cách tính U và nguồn sai số'
description: >-
  Lipase activity with p-NPP: why the ε of p-nitrophenol shifts with pH, a
  protocol with controls, U/ml, U/mg and katal formulas, and a reporting
  checklist.
isIndex: false
---
The p-nitrophenyl palmitate (p-NPP) assay measures lipase activity through the yellow p-nitrophenol it releases, read at roughly 405–410 nm; 1 U is the amount of enzyme that produces 1 μmol of p-nitrophenol per minute. The assay is cheap and fast, but p-nitrophenol is a weak acid with a pKa of 7.15 at 25 °C, so at pH 7.5 only about 69% of the product is in the colored form. Apply the molar absorption coefficient measured in alkali (18,380 L·mol⁻¹·cm⁻¹) to a sample read at pH 7.5, and you underestimate activity by about 31%. This article is for anyone running enzymology labs or a thesis project on lipases: the principle, a protocol with proper controls, dimensionally complete formulas with code, and a case study that rereads published data on a *Pseudomonas brenneri* lipase.

<div class="callout callout-summary">
<p class="callout-title">Quick summary</p>

- Build the p-nitrophenol standard curve in the same mixture, at the same wavelength, with the same stop method as your samples.
- The U/ml formula needs ΔA, total volume, dilution factor, ε × l, time in minutes, and enzyme volume.
- Always run a substrate blank and an enzyme blank, plus an additive blank whenever you screen additives.

</div>

## 1. What the p-NPP assay measures

### 1.1. The reaction and the colored product

Lipases (triacylglycerol lipases) hydrolyze the ester bonds of triglycerides at an oil–water interface, and many lipases also show esterase activity. As a result, lipase assays come in many forms that differ in principle, substrate, and sensitivity (Gupta et al., 2003). Spectrophotometric assays with p-nitrophenyl esters are popular because they are fast, inexpensive, and microplate-friendly. Gupta et al. (2002) published a simplified p-NPP version for both lipases and esterases.

The lipase cleaves the ester bond between palmitic acid (C16:0) and p-nitrophenol, releasing palmitic acid and p-nitrophenol (pNP). p-NPP itself is colorless. Ionized pNP is yellow, so absorbance around 400–410 nm rises with the amount of product. This is the same kind of ester hydrolysis that happens when fats are saponified (→ [physicochemical properties of neutral fats](/en/blog/cac-tinh-chat-ly-hoa-cua-mo-trung-tinh-triacylglycerol/)); the only difference is that the alcohol group was chosen to give color.

```mermaid
flowchart TB
    A["p-nitrophenyl palmitate<br/>(colorless, hydrophobic)"] -->|"lipase + H2O"| B["palmitic acid"]
    A -->|"lipase + H2O"| C["p-nitrophenol (pNP)<br/>acid form, colorless"]
    C -- "pH above pKa 7.15" --> D["p-nitrophenolate<br/>yellow, peak ~400 nm"]
    D --> E["Read A405 or A410<br/>→ convert to μmol pNP"]
```

Most of the assay's error comes from two properties. p-NPP is very hydrophobic and has to be emulsified (section 2), and the colored product is a weak acid (section 1.2).

### 1.2. pNP is a weak acid: why ε depends on pH

The acid (phenol) form of pNP absorbs maximally at 317 nm and dominates below pH 4. The phenolate form absorbs maximally at 400 nm and dominates above pH 9. The two spectra cross at an isosbestic point of 347 nm (Peng et al., 2016). The pKa of pNP in water is 7.15 at 25 °C (Serjeant & Dempsey, 1979), so near neutral pH both forms are present.

The reference molar absorption coefficient (ε) of pNP is 18,380 ± 90 L·mol⁻¹·cm⁻¹ at 401 nm in 10 mM NaOH at 25 °C (Bowers et al., 1980). In NaOH, pNP is almost fully ionized, so this is the ε of the phenolate form. At lower pH, the phenolate fraction follows the Henderson–Hasselbalch equation:

$$f_{\text{phenolate}} = \frac{1}{1 + 10^{\,\mathrm{p}K_a - \mathrm{pH}}}$$

```python
import numpy as np

pKa = 7.15          # p-nitrophenol, 25 °C (Serjeant & Dempsey, 1979)
for pH in [6.5, 7.0, 7.5, 8.0, 9.0, 10.0]:
    f = 1 / (1 + 10 ** (pKa - pH))          # fraction of pNP in the phenolate form
    print(f"pH {pH:4.1f}: phenolate = {f:6.1%}  ->  underestimate {1 - f:6.1%} with alkaline ε")
```

The phenolate fraction is 41.5% at pH 7.0, 69.1% at pH 7.5, 87.6% at pH 8.0, and 98.6% at pH 9.0. Read a sample at pH 7.5, divide by the alkaline ε, and the calculated pNP is only 69% of the true amount. Activity is then underestimated by about 31%, and by nearly 60% at pH 7.0. The error always points the same way, so no number of replicates will reveal it.

![Fraction of p-nitrophenol in the phenolate form, and the resulting underestimate of activity when the ε measured in alkali is used, as a function of the pH at…](/vault-assets/bv-01-hoat-o-lipase-bang-p-npp-1-en-720d8982.webp)
*Figure 1. Fraction of p-nitrophenol in the phenolate form, and the resulting underestimate of activity when the ε measured in alkali is used, as a function of the pH at reading. Theoretical calculation with pKa 7.15 (25 °C), ignoring the small absorbance of the acid form at 405 nm.*

pKa also shifts with temperature and ionic strength, so the real numbers may differ by a few percent. The conclusion stands: ε has to be measured in the same mixture you read the samples in.

### 1.3. 405 nm or 410 nm?

400, 405, and 410 nm all sit on the broad phenolate absorption peak; Glogauer et al. (2011), for example, read at 410 nm. Any of them works, as long as the pNP standard curve is measured at the same wavelength, in the same buffer and volume, and with the same stop method as the samples. There are three ways to deal with the pH effect:

1. **Stop the reaction with alkali** to push nearly all pNP into the phenolate form, then use a standard curve made up in the same alkalinized mixture.
2. **Build the pNP standard curve in the reaction buffer itself**, at the right pH and temperature. This is mandatory for continuous monitoring; Glogauer et al. (2011) determined the ε of pNP separately for each reaction condition.
3. **Read at the 347 nm isosbestic point**, where absorbance does not depend on pH. The trade-off is roughly a threefold loss in sensitivity compared with 400 nm (Peng et al., 2016).

## 2. A standard protocol, step by step

Table 1 summarizes the standard assay of Glogauer et al. (2011), a continuous microplate assay described in enough detail to reproduce. You can change the volume or temperature, but keep its structure.

**Table 1.** Example protocol for a continuous p-NPP microplate assay (after Glogauer et al., 2011)

| Step | Components, conditions |
| --- | --- |
| Stock solution | 20 mM p-NPP in acetonitrile/isopropanol (1:4, v/v) |
| Working substrate | Mixed with Tris-HCl buffer pH 7.5 containing CaCl₂ and Triton X-100, stirred at 60 °C until clear |
| Final mixture | 50 mM Tris-HCl pH 7.5; 1 mM CaCl₂; 0.3% Triton X-100; 1 mM p-NPP; 4% isopropanol; 1% acetonitrile; 250 μL |
| Measurement | 410 nm, at least 30 min, 30 °C |
| Calibration | ε of pNP determined for each condition; non-enzymatic hydrolysis subtracted |
| Calculation | Initial rate by linear regression; 1 U = 1 μmol pNP/min |

**Substrate and emulsifier.** Without an emulsifier, p-NPP precipitates. Turbidity raises the apparent absorbance, while the precipitated substrate never reaches the enzyme. Triton X-100 helps with emulsification but, depending on concentration, can also denature the lipase (Glogauer et al., 2011). Its concentration therefore has to stay constant across conditions.

**Buffer and pH.** Record the buffer type, concentration, pH, and how pH was measured, as the STRENDA guidelines require (STRENDA Commission, 2021). A shift of just 0.5 pH units around 7.5 at the time of reading changes the phenolate fraction from 69% to 42% (pH 7.0) or 88% (pH 8.0).

**Time and linearity.** A continuous assay takes the initial rate from the slope of the early part of the progress curve. An end-point assay reads only once after a fixed time, so you must first show that pNP increases linearly with time and in proportion to the amount of enzyme, as STRENDA requires (STRENDA Commission, 2021; see also Bisswanger, 2014). A quick check: a tube with 0.5× enzyme should give close to half the signal.

**Stopping the reaction.** Kanwar et al. (2005) compared ways to block residual lipase activity in the p-NPP assay. Direct chilling reduced activity by 94%; cold ethanol:acetone (1:1) by 95%; 0.05% (w/v) SDS blocked it completely; 15 mM PMSF reduced it by 99.5%; 200 mM EDTA by 100%. Avoid stopping with acid, which converts pNP back into its colorless form. Whatever stop solution you use, prepare the standard curve with it.

**Controls.** Each tube in Table 2 answers one question. Leave one out and you accept a source of error you cannot measure.

**Table 2.** Control matrix for the p-NPP assay

| Tube | Enzyme | Substrate | Question it answers |
| --- | --- | --- | --- |
| Substrate blank | no | yes | Is pNP released without enzyme? Is the solution turbid? |
| Enzyme blank | yes | no | Does the enzyme solution have background color at 405 nm? |
| Heat-inactivated enzyme | boiled | yes | Does the signal come from protein catalysis? |
| Additive blank | no | yes, with additive | Does the additive break down substrate or change color on its own? |

The additive blank matters most when the additive is a reducing agent. 2-Mercaptoethanol and dithiothreitol decompose p-NPP, which makes the colorimetric measurement unusable (Kanwar et al., 2005). Without this tube, yellow color from substrate breakdown by the reducing agent gets counted as enzyme activity.

**pNP standard curve.** Use at least 5–6 concentrations, made up in the exact reaction mixture including the stop solution, at the same final volume, measured in replicate. Report the equation, R², and concentration range. With the x-axis in mol/L, the slope equals ε × l; in a microplate, the path length depends on the well volume.

## 3. Calculations and units: from ΔA to U/mg and katal

### 3.1. U and katal

1 U (sometimes written IU) is the amount of enzyme that catalyzes the conversion of 1 μmol of substrate per minute under defined conditions (Nomenclature Committee of the International Union of Biochemistry [NC-IUB], 1979). The SI unit is the katal, 1 kat = 1 mol/s (Dybkær, 2001; Hofmann & Clokie, 2018), so 1 U = 1/60 μkat ≈ 16.67 nkat.

**Table 3.** Activity unit conversions

| Quantity | Common unit | SI conversion |
| --- | --- | --- |
| Activity, total activity | U = μmol/min | 1 U = 16.67 nkat |
| Activity concentration | U/ml | 1 U/ml = 16.67 μkat/L |
| Specific activity | U/mg protein | 1 U/mg = 16.67 μkat/g |

### 3.2. A dimensionally complete formula

By the Beer–Lambert law, $c = \Delta A / (\varepsilon \times l)$ with c in mol/L. The activity of the original enzyme solution is:

$$\text{Activity (U/ml)} = \frac{\Delta A \times V_{\text{total}} \times D \times 10^{3}}{\varepsilon \times l \times t \times v}$$

Here ΔA is blank-corrected absorbance; $V_{\text{total}}$ is the volume at reading (ml, including stop solution); D is the dilution factor of the enzyme solution; ε is in L·mol⁻¹·cm⁻¹; l is the path length (cm); t is time (min); and v is the volume of enzyme solution added (ml). The factor 10³ comes from (mol/L) × ml × 10⁻³ L/ml × 10⁶ μmol/mol. Drop any term and the result is off by exactly that factor. Forgetting v = 0.1 ml makes the result 10 times too small; entering t in hours makes it 60 times too large. If you have a standard curve in the right mixture, replace ε × l with its slope.

### 3.3. Four quantities that often get mixed up

- **Activity (U/ml)**: the concentration of catalytic activity in the solution.
- **Total activity (U)**: activity × volume; used to calculate purification yield.
- **Specific activity (U/mg protein)**: an index of purity; always state the protein assay used.
- **Residual and relative activity (%)**: residual is relative to the same sample before treatment; relative is relative to the highest value in a series of conditions. Figure legends should say which one is used (→ [enzyme stability and specificity](/en/blog/xac-dinh-mot-so-tinh-chat-cua-enzyme-tiep/)).

<div class="callout callout-example">
<p class="callout-title">Worked example (hypothetical numbers)</p>

$V_{\text{total}}$ = 1.0 ml, v = 0.1 ml of enzyme solution diluted 10-fold (D = 10), t = 30 min at pH 7.5, l = 1 cm, ΔA = 0.45; the original enzyme solution contains 0.25 mg protein/ml.
- With the alkaline ε of 18,380: 0.45 × 1.0 × 10 × 10³ / (18,380 × 1 × 30 × 0.1) = **0.0816 U/ml**.
- With the effective ε at pH 7.5 = 18,380 × 0.691 ≈ 12,700: **0.118 U/ml**, 45% higher.
- Specific activity = 0.118 / 0.25 = **0.47 U/mg**; in SI units ≈ **1.97 nkat/ml**.

0.0816 is 69% of 0.118. "45% higher" and "31% underestimate" describe the same error.

</div>

```python
def activity_U_per_ml(dA, V_total_ml, v_enzyme_ml, t_min, eps_l, D=1.0):
    """Activity (U/ml of original enzyme solution) from blank-corrected ΔA.
    eps_l: ε × l (L/mol), or the standard-curve slope when standards are in mol/L."""
    umol_pNP = dA / eps_l * V_total_ml * 1e3        # (mol/L) × ml × 10³ = μmol
    return umol_pNP / t_min / v_enzyme_ml * D

dA = 0.45                                            # sample A405 − blanks (hypothetical)
U_alk = activity_U_per_ml(dA, 1.0, 0.1, 30, eps_l=18380 * 1.0, D=10)
U_75  = activity_U_per_ml(dA, 1.0, 0.1, 30, eps_l=18380 * 0.691, D=10)
protein_mg_per_ml = 0.25                             # original enzyme solution (hypothetical)

print(f"Alkaline ε        : {U_alk:.4f} U/ml")
print(f"Effective ε       : {U_75:.4f} U/ml  (difference {U_75 / U_alk - 1:.0%})")
print(f"Specific activity : {U_75 / protein_mg_per_ml:.3f} U/mg")
print(f"In katal          : {U_75 / 60 * 1e3:.3f} nkat/ml")
```

## 4. Systematic error sources and how to control them

Systematic error does not shrink with replication, and a small standard deviation can hide it. Table 4 sorts the sources by the direction of their effect.

**Table 4.** Systematic errors in the p-NPP assay

| Error source | Calculated activity | Control |
| --- | --- | --- |
| ε not matched to pH, wavelength, mixture | lower than true | Standard curve in the right mixture, or alkaline stop |
| Non-enzymatic hydrolysis | higher | Substrate blank for each condition |
| Turbidity from precipitated p-NPP | higher | Emulsifier; substrate blank |
| Additive degrades substrate or shifts pH | higher or lower | Additive blank; measure final-mixture pH |
| Loss of linearity, out of range | lower | Continuous assay; dilute and record D |
| Esterases also cleave pNP esters | right number, wrong enzyme | Confirmatory assay on triglycerides |

**Non-enzymatic hydrolysis.** Some p-NPP hydrolyzes spontaneously in buffer, and how much depends on the mixture and incubation conditions. Glogauer et al. (2011) subtracted it separately for each reaction condition. In a pH screen, using a single pH 7.5 blank for the whole pH 5–10 series can give the wrong correction at every other point.

**Additives that shift pH.** If an additive lowers the mixture pH from 7.5 to 7.2, the phenolate fraction falls from 69% to 53% (section 1.2), even though the enzyme is not inhibited at all.

**An artificial substrate.** Esterases also hydrolyze p-nitrophenyl esters, especially short-chain ones, so a p-NPP assay on its own cannot tell a lipase from an esterase (Gupta et al., 2003). To call an enzyme a lipase, you need a confirmatory assay on a natural substrate. Examples include titrating fatty acids released from olive oil or tributyrin (pH-stat) or a fluorescence assay. Reviews of lipase assay methods compare the pros and cons of each group (Beisson et al., 2000; Hasan et al., 2009; Stoytcheva et al., 2012).

## 5. Designing characterization experiments and the statistics

### 5.1. pH optimum is not pH stability

The pH optimum measures activity directly in buffer at each pH. pH stability incubates the enzyme at each pH for a set time and then measures it with the standard assay. One design cannot stand in for the other.

```mermaid
flowchart TB
    A["Enzyme solution"] --> B["pH optimum:<br/>react directly at each pH"]
    A --> C["pH stability:<br/>incubate at each pH (e.g., 24 h)"]
    B --> D["Separate pNP standard curve per pH,<br/>or alkaline stop"]
    C --> E["Return to standard pH,<br/>then run the standard assay"]
    D --> F["Report: relative activity<br/>(% of highest pH value)"]
    E --> G["Report: residual activity<br/>(% of pre-incubation value)"]
```

Measuring the pH optimum with p-NPP runs straight into the problem from section 1.2. The same amount of pNP gives a different color at pH 6 than at pH 9, so a single shared standard curve drags the pH-optimum curve toward the alkaline side purely because of color (→ [effects of temperature, pH, and ions on amylase](/en/blog/xac-dinh-mot-so-tinh-chat-cua-enzyme/)).

### 5.2. Temperature optimum and thermal stability

The temperature optimum measures activity directly at each temperature; thermal stability measures the activity left after incubation. For first-order inactivation:

$$A(t) = A_0\, e^{-k_d t}, \qquad t_{1/2} = \frac{\ln 2}{k_d}$$

This formula is handy for cross-checking data. A half-life of 190 min at 60 °C gives $k_d$ ≈ 0.00365 min⁻¹ and predicts about 85% activity remaining after 45 min at 60 °C. At higher temperatures $k_d$ is larger, so residual activity after the same time should be lower.

### 5.3. Metal ions and additives

Record the concentration, incubation time and temperature, and whether the additive is still present during measurement; if it is, you need an additive blank. Loss of activity with EDTA only suggests that the enzyme needs a metal ion. Calling it a metalloenzyme takes more evidence, such as activity recovering when the ion is added back (→ [some properties of proteins](/en/blog/xac-dinh-mot-so-tinh-chat-cua-protein/)).

### 5.4. Kinetics: nonlinear regression instead of Lineweaver–Burk

The Lineweaver–Burk plot (1/v against 1/[S]) amplifies error at low substrate concentrations. When v is small, a small error in v becomes a large error in 1/v, and those are exactly the points with the most leverage. Estimate Km and Vmax by nonlinear regression directly on v versus [S], with standard errors and the substrate concentration range. STRENDA also asks you to state how parameters were estimated and the quality of the fit (STRENDA Commission, 2021).

In the simulation in Figure 2, the two methods have nearly the same median, but 95% of the nonlinear estimates fall within 0.311–0.514 mM, while Lineweaver–Burk spreads over 0.280–0.628 mM. Real data give you a single estimate, so the method with less spread is the one to trust.

![Distribution of Km estimates from 2,000 simulated data sets (true Km 0.40 mM, Vmax 5.0, S 0.2–2 mM, constant measurement error SD 0.15)](/vault-assets/bv-01-hoat-o-lipase-bang-p-npp-2-en-3b330e79.webp)
*Figure 2. Distribution of Km estimates from 2,000 simulated data sets (true Km 0.40 mM, Vmax 5.0, [S] 0.2–2 mM, constant measurement error SD 0.15). Simulated data, not measurements.*

In Python you can use `scipy.optimize.curve_fit`; in R, the `drc` package fits a wide range of nonlinear regression models (Ritz & Streibig, 2005). The regression background is covered in [correlation and regression](/en/blog/tuong-quan-va-hoi-quy/).

```python
import numpy as np
from scipy.optimize import curve_fit
from scipy import stats

rng = np.random.default_rng(42)
S = np.array([0.2, 0.3, 0.5, 0.75, 1.0, 1.5, 2.0])                    # mM
v = 5.0 * S / (0.40 + S) * (1 + rng.normal(0, 0.05, S.size))           # simulated data

mm = lambda S, Vmax, Km: Vmax * S / (Km + S)
p, cov = curve_fit(mm, S, v, p0=[v.max(), np.median(S)])
se = np.sqrt(np.diag(cov))
print(f"Nonlinear      : Vmax = {p[0]:.2f} ± {se[0]:.2f}, Km = {p[1]:.3f} ± {se[1]:.3f} mM")

lb = stats.linregress(1 / S, 1 / v)                                     # Lineweaver–Burk
print(f"Lineweaver–Burk: Vmax = {1 / lb.intercept:.2f}, Km = {lb.slope / lb.intercept:.3f} mM")
```

### 5.5. Statistics with n = 3

Three wells from the same enzyme solution are technical replicates; three independent fermentation batches are biological replicates. A report should say which kind n refers to, name the type of error bar (SD describes the data; SE and 95% confidence intervals are for inference), and give n (Cumming et al., 2007). With n = 3, an effect size with a confidence interval tells you more than a p-value.

Comparing several additives with one control through a string of separate t-tests inflates the false-positive rate. Dunnett's (1955) procedure compares several treatments with a single control while controlling the familywise type I error. Once the control is normalized to 100.00 ± 0.00%, its variability has been erased. Run the test on the raw values from each replicate, then convert to percentages (→ [statistical hypothesis testing](/en/blog/kiem-dinh-gia-thiet-thong-ke-trong-nghien-cuu-sinh-hoc/), Hypothesis Testing and p-values).

```python
import numpy as np
from scipy.stats import dunnett          # requires SciPy >= 1.11

# Raw activity (U/ml), 3 independent replicates per group; simulated values
control = np.array([1.02, 0.97, 1.01])
CaCl2   = np.array([1.08, 1.04, 1.11])
MgCl2   = np.array([0.93, 0.95, 0.90])
FeCl3   = np.array([0.07, 0.05, 0.08])

res = dunnett(CaCl2, MgCl2, FeCl3, control=control)
for name, p_val in zip(["CaCl2", "MgCl2", "FeCl3"], res.pvalue):
    print(f"{name}: p = {p_val:.4f}")
print(res.confidence_interval())        # 95% confidence interval of the difference (group − control)
```

With these simulated values, all three groups differ from the control at p < 0.05. The confidence intervals show that CaCl₂ raises activity by only 0.01–0.14 U/ml, while FeCl₃ lowers it by 0.87–1.00 U/ml, leaving about 7% of control activity.

## 6. Case study: rereading the data on a *Pseudomonas brenneri* lipase

Priyanka et al. (2020) isolated a *P. brenneri* strain from soil that secretes a thermostable, solvent-stable extracellular lipase, partially purified the enzyme, and used it to synthesize fatty acid methyl esters (FAME) from olive oil. The full text is openly available, which makes it a good exercise for applying sections 1–5. The point is to practice asking questions of the data, not to dismiss the authors' results.

**Assay method.** Activity was measured with p-NPP at pH 7.5, citing Winkler and Stuckmann (1979) and a modified version of the Glogauer et al. (2011) method: initial-rate conditions, static incubation for 30 min at 28 °C. The methods section does not give the wavelength, ε or standard curve, the emulsifier, or the stop method.

**Purification table.** The legend of the paper's Table 1 gives an overall yield of 56.89%. Recalculating from the total activity column shows that, from the alkaline precipitation step on, the yield column is the step yield relative to the previous step (Table 5).

**Table 5.** Recalculated purification table for the *P. brenneri* lipase (original data from Priyanka et al., 2020)

| Step | Total activity (IU) | Protein (mg) | Specific activity (IU/mg) | "Yield" column (%) | Step yield (%) | Overall yield (%) |
| --- | --- | --- | --- | --- | --- | --- |
| Cell-free supernatant | 120.9 | 86.1 | 1.40 | 100 | — | 100 |
| Dialysis | 114.7 | 58.5 | 1.96 | 94.86 | 94.9 | 94.9 |
| Alkaline precipitation | 102.8 | 51.2 | 2.01 | 89.57 | 89.6 | 85.0 |
| Anion exchange | 58.5 | 18.4 | 3.18 | 56.89 | 56.9 | **48.4** |

Specific activity matches the division, and purification after anion exchange is 2.26-fold, as the paper states. The paper's yield column matches the step yields (differences under 0.1 percentage points, from rounding). The overall yield is 58.5/120.9 = 48.4%. A purification table should carry both columns with clear names (→ [purifying protease from spider venom](/en/blog/tinh-sach-enzyme/)).

```python
import pandas as pd

table = pd.DataFrame({
    "step": ["Cell-free supernatant", "Dialysis", "Alkaline precipitation", "AEX chromatography"],
    "total_activity_IU": [120.9, 114.7, 102.8, 58.5],
    "protein_mg": [86.1, 58.5, 51.2, 18.4],
})
table["specific_activity"] = table.total_activity_IU / table.protein_mg
table["purification_fold"] = table.specific_activity / table.specific_activity.iloc[0]
table["overall_yield_%"] = table.total_activity_IU / table.total_activity_IU.iloc[0] * 100
table["step_yield_%"] = table.total_activity_IU / table.total_activity_IU.shift(1) * 100
print(table.round(2).to_string(index=False))
```

**Kinetic parameters.** The paper reports Vmax = 5.17 ± 0.12 mmol/min/mg and Km = 0.37 ± 0 mM, estimated by Lineweaver–Burk with 0.2–2 mM p-NPP at 28 °C. 5.17 mmol/min/mg equals 5,170 U/mg, about 1,600 times the 3.18 U/mg specific activity of the same preparation. With a Km of 0.37 mM, for the measured activity to be only 1/1,600 of Vmax, the p-NPP in the standard assay would have to be below 1 μM, which is unlikely for a spectrophotometric assay. The value fits μmol/min/mg better, but that needs confirmation from the authors. A Km with a standard deviation of zero across three independent experiments is also unusual.

**pH: stability or optimum?** The enzyme was incubated for 24 h at 28 °C in buffers from pH 3.0 to 10.0, then measured with the standard assay and expressed as a percentage of the highest value. That is a pH stability design. The results show more than 90% relative activity from pH 5.0 to 8.0. The discussion calls pH 6.0–8.0 the "optimal pH," while the abstract says the enzyme is active at pH 5.0–9.0. What the data actually show is pH stability after 24 h; the pH optimum was never measured directly.

**Temperature.** The enzyme retained more than 80% activity after 45 min at 70 °C, and its half-life at 60 °C was 190 min (t½ was measured only at 60 °C). To keep more than 80% after 45 min at 70 °C, $k_d$ at 70 °C must be below ln(1/0.8)/45 ≈ 0.0050 min⁻¹, no more than about 1.4 times $k_d$ at 60 °C. Measuring t½ at one more temperature would test this.

**Additive table.** Additives were used at 10 mM, with 24 h incubation at 28 °C. "4-mercaptaethanol" in the table is not the name of a real compound, because ethanol has only two carbons. It was most likely 2-mercaptoethanol, but the authors would need to confirm that. If so, the residual activity of 103.10 ± 2.13% should be read alongside a question: does 2-mercaptoethanol left in the assay mixture break down p-NPP (Kanwar et al., 2005)? The methods do not mention an additive blank, so this number is not enough to conclude that the enzyme lacks essential disulfide bonds. The name "MnCl₃" (the discussion writes Mn³⁺) also needs checking with the authors. The control is listed as 100.00 ± 0.00 and comparisons use t-tests, exactly the situation described in section 5.5. One more spot worth cross-reading: the methods give a methanol:oil molar ratio of 9:1 for FAME synthesis, while the results give olive oil:methanol 1:12.

**What the paper does well.** Experiments were run in three independent replicates, with SDs stated in the legends. Solvent stability was tested at two temperatures: after 24 h in 20% methanol, the enzyme retained 80.02% activity at 28 °C and 91.55% at 40 °C.

## 7. Checklist for reporting lipase activity measured with p-NPP

STRENDA (Standards for Reporting Enzymology Data) defines the minimum information to include when publishing enzyme data (Tipton et al., 2014; Swainston et al., 2018). Version 1.8 (November 30, 2021) has Level 1A, describing the experiment, and Level 1B, describing the activity data (STRENDA Commission, 2021). Table 6 condenses them for the p-NPP assay.

**Table 6.** A 10-item checklist for reporting lipase activity with p-NPP

| # | Item | What to report |
| --- | --- | --- |
| 1 | Enzyme | Source, purification level, protein concentration and protein assay |
| 2 | Substrate | p-NPP concentration, solvent, emulsifier |
| 3 | Buffer | Type, concentration, pH and how it was measured; added ions |
| 4 | Temperature, volume | Incubation temperature; volume; cuvette or microplate |
| 5 | Linearity | Continuous or end-point; evidence of initial rate |
| 6 | Photometry | Wavelength; path length; ε and its source, or a pNP standard curve |
| 7 | Stopping | Agent used, concentration |
| 8 | Controls | Blanks and how they were subtracted |
| 9 | Units | Definition of U; calculation formula |
| 10 | Statistics | Number and type of replicates; error bars; statistical test; how Km and Vmax were estimated |

Any item you cannot fill in is an item your reader has to guess.

## 8. Frequently asked questions

**What is the molar absorption coefficient of p-nitrophenol?** 18,380 ± 90 L·mol⁻¹·cm⁻¹ at 401 nm in 10 mM NaOH at 25 °C (Bowers et al., 1980). It only applies when pNP is almost fully ionized.

**Should I read at 405 nm or 410 nm?** Either works, as long as the pNP standard curve is measured at the same wavelength and in the same mixture as the samples (section 1.3).

**How should I stop the reaction?** 0.05% SDS blocks residual lipase activity completely, and 200 mM EDTA reduces it by 100% (Kanwar et al., 2005). Do not use acid, because it makes pNP lose its color.

**How many katals is 1 U?** 1 U = 1 μmol/min ≈ 16.67 nkat.

## 9. Conclusion

The p-NPP assay works well for screening strains, comparing fermentation conditions, or tracking a purification within one lab. For a U/mg figure to mean something to anyone else, you need a pNP standard curve in the right mixture, evidence of initial rate, a full set of blanks, and a dimensionally complete formula. To claim the enzyme is a lipase, add an assay on a triglyceride.

The next article in the series looks more closely at the *P. brenneri* lipase and its use for biodiesel (→ [lipase from *Pseudomonas brenneri*](/en/blog/danh-gia-hoat-tinh-cua-enzyme-lipase-tu-pseudomonas-brenneri-va-ung-dung-trong-t/)). The article on [amylase activity](/en/blog/dinh-tinh-va-xac-dinh-hoat-do-cua-enzyme/) shows the same principles applied to a different assay.

## References

Beisson, F., Tiss, A., Rivière, C., & Verger, R. (2000). Methods for lipase detection and assay: A critical review. *European Journal of Lipid Science and Technology, 102*(2), 133–153. https://doi.org/10.1002/(SICI)1438-9312(200002)102:2<133::AID-EJLT133>3.0.CO;2-X

Bisswanger, H. (2014). Enzyme assays. *Perspectives in Science, 1*(1–6), 41–55. https://doi.org/10.1016/j.pisc.2014.02.005

Bowers, G. N., Jr., McComb, R. B., Christensen, R. G., & Schaffer, R. (1980). High-purity 4-nitrophenol: Purification, characterization, and specifications for use as a spectrophotometric reference material. *Clinical Chemistry, 26*(6), 724–729. https://doi.org/10.1093/clinchem/26.6.724

Cumming, G., Fidler, F., & Vaux, D. L. (2007). Error bars in experimental biology. *The Journal of Cell Biology, 177*(1), 7–11. https://doi.org/10.1083/jcb.200611141

Dunnett, C. W. (1955). A multiple comparison procedure for comparing several treatments with a control. *Journal of the American Statistical Association, 50*(272), 1096–1121. https://doi.org/10.1080/01621459.1955.10501294

Dybkær, R. (2001). Unit "katal" for catalytic activity (IUPAC Technical Report). *Pure and Applied Chemistry, 73*(6), 927–931. https://doi.org/10.1351/pac200173060927

Glogauer, A., Martini, V. P., Faoro, H., Couto, G. H., Müller-Santos, M., Monteiro, R. A., Mitchell, D. A., de Souza, E. M., Pedrosa, F. O., & Krieger, N. (2011). Identification and characterization of a new true lipase isolated through metagenomic approach. *Microbial Cell Factories, 10*, 54. https://doi.org/10.1186/1475-2859-10-54

Gupta, N., Rathi, P., & Gupta, R. (2002). Simplified para-nitrophenyl palmitate assay for lipases and esterases. *Analytical Biochemistry, 311*(1), 98–99. https://doi.org/10.1016/S0003-2697(02)00379-2

Gupta, R., Rathi, P., Gupta, N., & Bradoo, S. (2003). Lipase assays for conventional and molecular screening: An overview. *Biotechnology and Applied Biochemistry, 37*(1), 63–71. https://doi.org/10.1042/BA20020059

Hasan, F., Shah, A. A., & Hameed, A. (2009). Methods for detection and characterization of lipases: A comprehensive review. *Biotechnology Advances, 27*(6), 782–798. https://doi.org/10.1016/j.biotechadv.2009.06.001

Hofmann, A., & Clokie, S. (Eds.). (2018). *Wilson and Walker's principles and techniques of biochemistry and molecular biology* (8th ed.). Cambridge University Press. https://doi.org/10.1017/9781316677056

Kanwar, S. S., Kaushal, R. K., Jawed, A., Gupta, R., & Chimni, S. S. (2005). Methods for inhibition of residual lipase activity in colorimetric assay: A comparative study. *Indian Journal of Biochemistry & Biophysics, 42*(4), 233–237. https://pubmed.ncbi.nlm.nih.gov/23923547/

Nomenclature Committee of the International Union of Biochemistry. (1979). Units of enzyme activity. *European Journal of Biochemistry, 97*(2), 319–320. https://doi.org/10.1111/j.1432-1033.1979.tb13116.x

Peng, Y., Fu, S., Liu, H., & Lucia, L. A. (2016). Accurately determining esterase activity via the isosbestic point of p-nitrophenol. *BioResources, 11*(4), 10099–10111. https://doi.org/10.15376/biores.11.4.10099-10111

Priyanka, P., Kinsella, G. K., Henehan, G. T., & Ryan, B. J. (2020). Isolation and characterization of a novel thermo-solvent-stable lipase from *Pseudomonas brenneri* and its application in biodiesel synthesis. *Biocatalysis and Agricultural Biotechnology, 29*, 101806. https://doi.org/10.1016/j.bcab.2020.101806 (open full text: https://arrow.tudublin.ie/schfsehart/380)

Ritz, C., & Streibig, J. C. (2005). Bioassay analysis using R. *Journal of Statistical Software, 12*(5). https://doi.org/10.18637/jss.v012.i05

Serjeant, E. P., & Dempsey, B. (1979). *Ionisation constants of organic acids in aqueous solution* (IUPAC Chemical Data Series No. 23). Pergamon Press. pKa of 4-nitrophenol retrieved via PubChem CID 980: https://pubchem.ncbi.nlm.nih.gov/compound/980

Stoytcheva, M., Montero, G., Zlatev, R., León, J. A., & Gochev, V. (2012). Analytical methods for lipases activity determination: A review. *Current Analytical Chemistry, 8*(3), 400–407. https://doi.org/10.2174/157341112801264879

STRENDA Commission. (2021). *STRENDA Guidelines: Level 1A and Level 1B* (Version 1.8). Beilstein-Institut. https://doi.org/10.3762/strenda.18

Swainston, N., Baici, A., Bakker, B. M., Cornish-Bowden, A., Fitzpatrick, P. F., Halling, P., Leyh, T. S., O'Donovan, C., Raushel, F. M., Reschel, U., Rohwer, J. M., Schnell, S., Schomburg, D., Tipton, K. F., Tsai, M.-D., Westerhoff, H. V., Wittig, U., Wohlgemuth, R., & Kettner, C. (2018). STRENDA DB: Enabling the validation and sharing of enzyme kinetics data. *The FEBS Journal, 285*(12), 2193–2204. https://doi.org/10.1111/febs.14427

Tipton, K. F., Armstrong, R. N., Bakker, B. M., Bairoch, A., Cornish-Bowden, A., Halling, P. J., Hofmeyr, J.-H., Leyh, T. S., Kettner, C., Raushel, F. M., Rohwer, J., Schomburg, D., & Steinbeck, C. (2014). Standards for Reporting Enzyme Data: The STRENDA Consortium: What it aims to do and why it should be helpful. *Perspectives in Science, 1*(1–6), 131–137. https://doi.org/10.1016/j.pisc.2014.02.012

Winkler, U. K., & Stuckmann, M. (1979). Glycogen, hyaluronate, and some other polysaccharides greatly enhance the formation of exolipase by *Serratia marcescens*. *Journal of Bacteriology, 138*(3), 663–670. https://doi.org/10.1128/jb.138.3.663-670.1979
