---
title: >-
  General Chemistry in Living Cells: ΔG°', Arrhenius, Henderson–Hasselbalch,
  Nernst
type: article
tags:
  - article
  - university-courses
  - general-chemistry
  - biochemistry
  - bioenergetics
section: Học phần đại cương
folder: Học phần đại cương
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Học phần đại cương/BV - 02 - Hoá học
  (EN).md
url: /en/blog/hoa-hoc-hoa-dai-cuong-hoa-phan-tich-hoa-huu-co/
topic: university-courses
updated: '2026-12-26'
date: '2026-12-26'
status: draft
order: 2
lang: en
translationUrl: /blog/hoa-hoc-hoa-dai-cuong-hoa-phan-tich-hoa-huu-co/
translationTitle: 'Hoá đại cương trong hệ sống: ΔG°'', Arrhenius, Henderson–Hasselbalch và Nernst'
description: >-
  Four general chemistry equations inside cells: ΔG°' vs. real ΔG, Arrhenius and
  enzymes, a 0.4 pH buffer gap from ionic strength, Nernst potentials.
isIndex: false
---
ΔG = ΔH − TΔS (together with ΔG° = −RT ln K), the Arrhenius equation, the Henderson–Hasselbalch equation and the Nernst equation are the four general chemistry equations that biology students run into most often later on. All four still work inside cells, as long as you fix the right assumption: switch to the biochemical standard state ΔG°', apply Arrhenius only to initial rates on the rising limb of an enzyme's temperature curve, replace concentrations with activities, and remember that Nernst gives the equilibrium potential of a single ion. Phosphate buffer is the easiest case to check. Mix equal volumes of 1/15 M KH₂PO₄ and Na₂HPO₄, and Henderson–Hasselbalch with pKa₂ = 7.20 predicts pH 7.20, while electrochemical measurement gives about 6.82 (Bates & Acree, 1945). This article is for first- to third-year students who will reuse these equations in biochemistry, enzymology and physiology. Every number in it can be recomputed with the Python code in the appendix.

<div class="callout callout-summary">
<p class="callout-title">Quick summary</p>

- The direction of a reaction in the cell is set by the actual ΔG = ΔG°' + RT ln Q. ATP hydrolysis has ΔG°' = −30.5 kJ/mol but about −57 kJ/mol in a living cell.
- Arrhenius describes only the rising limb of an enzyme's activity–temperature curve; the "optimum temperature" shifts with assay time.
- Henderson–Hasselbalch uses concentrations; for a 1/15 M phosphate buffer, ignoring activity coefficients makes the calculated pH 0.2–0.5 units too high.
- Nernst gives the equilibrium potential of one ion (E_K ≈ −90 mV at 37 °C); the resting potential of about −70 mV needs the Goldman–Hodgkin–Katz equation.

</div>

## 1. Four equations, three questions

Table 1 lists the four equations as they appear in a general chemistry textbook (Zumdahl, 2007) and the biology topics where they come back.

**Table 1.** The four equations and where they reappear in biology

| Equation | General chemistry form | Main assumption | Comes back in |
| --- | --- | --- | --- |
| Gibbs | ΔG = ΔH − TΔS; ΔG° = −RT ln K | constant T, P; standard state 1 M, 1 bar | metabolism, ATP |
| Arrhenius | k = A·e^(−Ea/RT) | constant A, Ea; one mechanism | enzymes, temperature |
| Henderson–Hasselbalch | pH = pKa + log([A⁻]/[HA]) | concentration stands in for activity | buffers, protein pI |
| Nernst | E = E° − (RT/nF) ln Q | equilibrium; one permeant ion | membrane potential, pH electrode |

Each equation gets the same three questions. What assumption sits behind it? Which assumption breaks inside a cell? How does a biologist correct for it? Figure 0 groups the four equations into two families and shows the common kind of fix.

```mermaid
flowchart TB
    R["Four general chemistry equations"] --> N["Energy and rate:<br/>Gibbs (metabolism, ATP)<br/>Arrhenius (enzymes, temperature)"]
    R --> M["Solutions and membranes:<br/>Henderson–Hasselbalch (buffers, pI)<br/>Nernst (membrane potential, pH electrode)"]
    N --> E["Fix the assumption: standard state,<br/>valid range, activity, number of permeant ions"]
    M --> E
```

*Figure 0. Four equations, two families of biology topics, and the matching kind of correction.*

In a university general chemistry textbook, these four equations are spread across the chapters on thermodynamics, equilibrium, kinetics, solutions and electrochemistry (Zumdahl, 2007). Each chapter teaches the formula under the standard conditions of a chemistry lab. This article picks up where those chapters stop: how far each formula holds once you move into a cell. From the chapters on atomic structure and bonding, only one idea is needed here. Hydrogen bonding gives water its unusual properties, and water is the solvent for every reaction below (see [the chemical composition of the cell](/en/blog/thanh-phan-hoa-hoc-cua-te-bao/)).

## 2. Gibbs: from ΔG = ΔH − TΔS to ΔG°' and the actual ΔG in the cell

### 2.1. The equation and its assumptions

The second law of thermodynamics says a process is spontaneous when the total entropy change of system and surroundings is positive: ΔS_sys + ΔS_surr > 0. At constant temperature and pressure, the heat exchanged with the surroundings equals −ΔH of the system, so ΔS_surr = −ΔH/T. Substitute and multiply by −T, and the condition becomes ΔG = ΔH − TΔS < 0. The rule "spontaneous if ΔG < 0" therefore holds only at constant T and P. Cells almost always meet that condition.

The second equation links ΔG to equilibrium:

$$\Delta G^\circ = -RT\ln K$$

Here K is dimensionless: each concentration or pressure is divided by its standard value (1 M or 1 bar). Taking the logarithm of a K that still carries units of atm or mol/L is wrong in principle, even when the number happens to come out the same.

### 2.2. Example 1: urea hydrolysis by Hess's law

The reaction CO(NH₂)₂(s) + H₂O(l) → CO₂(g) + 2NH₃(g) is the one catalyzed by the enzyme urease. Given:

1. CO(g) + H₂O(g) → CO₂(g) + H₂(g), ΔH°₁ = −41.13 kJ
2. CO(g) + Cl₂(g) → COCl₂(g), ΔH°₂ = −112.5 kJ
3. COCl₂(g) + 2NH₃(g) → CO(NH₂)₂(s) + 2HCl(g), ΔH°₃ = −201.0 kJ
4. H₂O(l) → H₂O(g), ΔH°₄ = +44.01 kJ
5. H₂(g) + Cl₂(g) → 2HCl(g), ΔH°₅ = 2 × (−92.30) = −184.6 kJ

The combination (1) + (4) − (2) − (3) + (5) cancels CO, H₂O(g), H₂, Cl₂, COCl₂ and HCl, giving ΔH° = −41.13 + 44.01 + 112.5 + 201.0 − 184.6 ≈ **+131.8 kJ**. You can cross-check with standard enthalpies of formation from the NIST Chemistry WebBook: solid urea −333.11; gaseous NH₃ −45.94; gaseous CO₂ −393.51; liquid H₂O −285.83 kJ/mol (Linstrom & Mallard, n.d.). Products minus reactants gives **+133.6 kJ**. The two routes differ by 1.8 kJ, within the error of the rounded input data.

The reaction is strongly endothermic, yet urease hydrolyzes urea quickly (see [the urease test](/en/blog/dinh-tinh-va-xac-dinh-hoat-do-cua-enzyme/)). There is no contradiction. An enzyme lowers the activation energy; it does not change ΔH, ΔG or K. Also, the textbook conditions (liquid water, gaseous NH₃ and CO₂, 1 bar) are far from physiological ones, where NH₃ is mostly present as NH₄⁺ and CO₂ equilibrates with HCO₃⁻. To talk about reaction direction in the body, you need a different standard state.

### 2.3. Example 2: an endothermic reaction driven by entropy

For SiO₂(s) + 2C(graphite) + 2Cl₂(g) → SiCl₄(g) + 2CO(g), standard tables give ΔH° = +32.9 kJ and ΔS° = +226.5 J/K. At 298 K, ΔG° = 32.9 − 298 × 0.2265 ≈ **−34.6 kJ**. The reaction is endothermic but still spontaneous, because the moles of gas rise from 2 to 3 and entropy increases enough. If ΔH and ΔS do not change with temperature, ΔG° changes sign at T = ΔH/ΔS ≈ 145 K. Below that temperature the reaction is not spontaneous. The example is a reminder that the sign of ΔH alone does not decide which way a reaction goes.

### 2.4. ΔG°': the biochemist's standard state

The chemical standard state puts every species at unit activity, H⁺ included, which means pH 0. No cell works at pH 0. That is why the IUPAC–IUBMB recommendations on biochemical thermodynamics use the **standard transformed Gibbs energy**, written ΔG°', defined at a specified pH, pMg and ionic strength, usually pH 7 (Alberty, 1994, 2003). In this framework, the different protonation states of ATP or phosphate are lumped into a single "reactant." That is exactly how biologists already write ATP → ADP + Pᵢ.

The practical consequence: a reaction that releases H⁺ has a ΔG°' that differs from its ΔG° by a pH-dependent amount, because the H⁺ concentration has been fixed into the standard state. The eQuilibrator tool computes ΔG°' as a function of pH, ionic strength and metabolite concentrations from published thermodynamic data, so you do not have to make the correction by hand (Flamholz et al., 2012).

**Table 2.** Three Gibbs quantities

| Quantity | Standard state | pH | Used for |
| --- | --- | --- | --- |
| ΔG | actual concentrations | actual | deciding reaction direction |
| ΔG° | unit activity, H⁺ included | 0 | physical chemistry tables, thermodynamic K |
| ΔG°' | unit activity, H⁺ (and Mg²⁺) held fixed | usually 7 | biochemistry tables, K' |

### 2.5. The actual ΔG in the cell

Reaction direction is set by the actual ΔG:

$$\Delta G = \Delta G^{\circ\prime} + RT\ln Q$$

where Q is the ratio of product to reactant concentrations at the moment considered. ATP is the classic example. Under standard conditions, hydrolyzing one mole of ATP to ADP and Pᵢ has a ΔG of about −30.5 kJ/mol. In a living cell the value is nearly double, about −57 kJ/mol (Clark et al., 2018). Plug both numbers into the equation at 37 °C and you get Q = [ADP][Pᵢ]/[ATP] of about 3 × 10⁻⁵ (in M). In other words, the cell holds ATP very far from equilibrium, since equilibrium sits at Q of about 10⁵ (Figure 1).

![ΔG of ATP hydrolysis at 37 °C as a function of log₁₀Q, with ΔG°' = −30.5 kJ/mol](/vault-assets/bv-02-hoa-hoc-1-en-3fa3fd6c.webp)

*Figure 1. ΔG of ATP hydrolysis at 37 °C as a function of log₁₀Q, with ΔG°' = −30.5 kJ/mol. Red dot: the Q needed for ΔG ≈ −57 kJ/mol. Each tenfold change in Q shifts ΔG by 5.9 kJ/mol.*

<div class="callout callout-warning">
<p class="callout-title">Common misconception: "a positive ΔG°' means the reaction can't run in the cell"</p>

The aldolase step of glycolysis splits fructose 1,6-bisphosphate into two triose phosphates. It has a ΔG°' of about +24 kJ/mol but still runs forward, because the next step keeps consuming the products (Jakubowski & Flatt, n.d.). Calculated from ΔG°' at 37 °C, a Q below roughly 10⁻⁴ M is enough to make ΔG negative. The reaction has two products and one reactant, so at micromolar concentrations Q drops very quickly.

</div>

### 2.6. Van't Hoff: the bridge to kinetics

Equilibrium constants also change with temperature, following the Van't Hoff relation:

$$\ln\frac{K_2}{K_1} = -\frac{\Delta H^\circ}{R}\left(\frac{1}{T_2}-\frac{1}{T_1}\right)$$

Example 3: N₂O₄ ⇌ 2NO₂ has ΔH° = 57 kJ and Kp(320 K) = 0.674. With R = 8.314 J·mol⁻¹·K⁻¹, ln(K₃₀₀/K₃₂₀) = −(57,000/8.314)(1/300 − 1/320) ≈ −1.428, so Kp(300 K) ≈ **0.162**. R must be in the same energy units as ΔH°. The value 0.082 L·atm·mol⁻¹·K⁻¹ belongs only in PV = nRT or Kp = Kc(RT)^Δn. The reaction is endothermic, so lowering the temperature lowers K, as Le Chatelier's principle says. Mathematically, the relation has the same shape as Arrhenius: a quantity that depends exponentially on −(energy)/RT.

## 3. Arrhenius: why enzymes don't keep speeding up with temperature

### 3.1. The equation and its assumptions

$$k = A\,e^{-E_a/RT}$$

Arrhenius (1889) proposed this equation while studying the rate of acid-catalyzed inversion of cane sugar (sucrose); Laidler (1984) reviews how the equation was developed and interpreted. It rests on two assumptions. The pre-exponential factor A and the activation energy Ea are roughly constant over the temperature range studied, and the reaction mechanism does not change. The two-point form used in problem sets is:

$$\ln\frac{k_2}{k_1} = \frac{E_a}{R}\left(\frac{1}{T_1}-\frac{1}{T_2}\right)$$

### 3.2. Example 4: decomposition of AsH₃

AsH₃ decomposition has k₁ = 3.8 × 10⁻³ s⁻¹ at 25 °C and k₂ = 7.2 × 10⁻³ s⁻¹ at 35 °C. ln(7.2/3.8) = 0.639; 1/298 − 1/308 = 1.09 × 10⁻⁴ K⁻¹; so Ea ≈ **48.8 kJ/mol**. The temperature coefficient Q₁₀ is the rate ratio for a 10 °C rise, which here is simply k₂/k₁ ≈ 1.9 for the 25–35 °C range.

Q₁₀ is not a constant, even when Ea is. With the same Ea = 48.8 kJ/mol, the rate ratio between 45 °C and 35 °C drops to about 1.8, because 1/T changes more slowly at higher temperatures. When you compare Q₁₀ values from two studies, check which temperature range each one used.

If Ea stays fixed, extrapolation gives k(37 °C)/k(25 °C) ≈ 2.1 and k(100 °C)/k(25 °C) ≈ 52. For a simple gas-phase reaction, that extrapolation is reasonable. For an enzyme it is not, and section 3.3 explains why.

### 3.3. Where enzymes depart from Arrhenius

Measure an enzyme's initial rate at many temperatures and you will see two limbs. The rising limb roughly follows Arrhenius: ln v falls linearly with 1/T. The falling limb does not. Above some temperature, activity drops.

The classical model explains the falling limb with two processes: catalysis and irreversible inactivation. Peterson et al. (2007) showed that the two-process model cannot account for observed behavior and proposed the **Equilibrium Model**. In this model, the active form of the enzyme is in rapid, reversible equilibrium with an inactive but not yet denatured form, and it is this inactive form that undergoes irreversible denaturation. The equilibrium is characterized by T_eq, the temperature at which the two forms are equally abundant. T_eq is an intrinsic parameter of the enzyme, which the authors liken to a "thermal Km" (Peterson et al., 2007; Daniel & Danson, 2010).

Two other findings clarify the rising limb. Surveying published data, Elias et al. (2014) found that thermophilic, mesophilic and psychrophilic enzymes have practically indistinguishable rate–temperature dependencies. Every enzyme loses more than tenfold of its rate enhancement over the uncatalyzed reaction when the temperature rises by 25 °C. Macromolecular rate theory (MMRT) describes the temperature dependence of catalytic rates, separately from protein stability, through the change in heat capacity of activation, ΔC‡p, which is usually negative (Arcus et al., 2016). When ΔC‡p is nonzero, ΔH‡ and ΔS‡ change with temperature, so a plot of ln k against 1/T curves instead of staying straight. MMRT uses this to explain an optimum temperature without invoking denaturation.

### 3.4. The "optimum temperature" depends on assay time

Suppose you incubate an enzyme with substrate for a fixed time and then measure the amount of product. The peak of the resulting curve is not a constant of the enzyme. Almeida and Marana (2019) showed that the optimum temperature of a β-glucosidase shifted by 5 °C just by changing the assay time, and that it also changed with enzyme concentration. Figure 2 illustrates the mechanism with a simulation.

![Simulation with illustrative parameters, not measurements of a specific enzyme](/vault-assets/bv-02-hoa-hoc-2-en-98217d65.webp)

*Figure 2. Simulation with illustrative parameters, not measurements of a specific enzyme. (a) Catalytic rate under Arrhenius (solid line) and rate measured over the first minute when inactivation occurs (dashed line). (b) Product after 3, 15 and 60 minutes: the apparent peak moves from 56 °C down to 48 °C.*

The longer the incubation, the more time the enzyme at high temperature has to inactivate, so the peak slides toward cooler temperatures. A "T_opt" reported without an assay time only tells half the story.

### 3.5. Reading an iodine–starch experiment through Arrhenius

A common biochemistry lab exercise puts three tubes of starch with α-amylase at 4 °C, 55 °C and in a boiling water bath, then spots a drop into Lugol's iodine every 3 minutes. In a typical data set of this kind, the 4 °C tube stays blue-black for all 21 minutes: activity is very low but reversible. The 55 °C tube moves gradually through brown and reaches yellow at minute 21. The tube in boiling water turns dark brown as early as minute 3, ahead of the 55 °C tube, and then stalls at reddish brown from minute 12 to 18.

That "fast at first, then stops" pattern is exactly what an Arrhenius-times-inactivation model predicts if enzyme and starch are mixed at room temperature before going into the bath. The reaction runs hard while the tube warms through the 30–70 °C range, then stops once the enzyme is inactivated. The reddish-brown color reflects the starch already cleaved in the first few minutes. It is not evidence that the enzyme tolerates 100 °C. A detailed analysis of this data set, including how to turn colors into scores, is in [effects of temperature, pH and ions on amylase](/en/blog/xac-dinh-mot-so-tinh-chat-cua-enzyme/).

<div class="callout callout-example">
<p class="callout-title">How to redo it</p>

1. Bring the substrate and enzyme solutions to the target temperature separately before mixing; start timing at mixing.
2. Use at least 6–8 temperatures, for example 15–70 °C, with a thermometer in a dummy tube.
3. Measure time to the colorless end point, or the absorbance of the iodine–starch complex over time.
4. Take initial rates; plot ln v against 1/T on the rising limb to estimate Ea.
5. To describe the whole curve, fit the progress curves with the Equilibrium Model (Peterson et al., 2007).

</div>

<div class="callout callout-warning">
<p class="callout-title">Common misconception: "T_opt is a constant of the enzyme"</p>

An optimum temperature measured as product after a fixed incubation depends on incubation time and enzyme concentration (Almeida & Marana, 2019). Keep initial activity and accumulated product apart.

</div>

## 4. Henderson–Hasselbalch: phosphate and acetate buffers and protein pI

### 4.1. History and form of the equation

Henderson (1908) wrote the relation between [H⁺] and the acid/salt ratio while asking why a solution of a weak acid and its salt "preserves neutrality." Hasselbalch (1916) moved it onto the pH scale and into logarithmic form to calculate blood pH from free and bound CO₂. The familiar form is:

$$\mathrm{pH} = \mathrm{p}K_a + \log\frac{[\mathrm{A^-}]}{[\mathrm{HA}]}$$

### 4.2. Four assumptions

The equation is an approximation (Po & Senozan, 2001) built on four assumptions:

1. The equilibrium concentrations of HA and A⁻ equal the amounts added, which ignores dissociation of the acid and hydrolysis of the base.
2. Concentrations stand in for activities.
3. The pKa matches the temperature of the solution.
4. The pKa matches the ionic strength of the solution.

Assumption 1 fails when the solution is very dilute, or when the pH is too close to 7 relative to the buffer concentration. Assumptions 2 and 4 fail for buffers with highly charged ions, most obviously phosphate.

### 4.3. Example 5: formate buffer

Mix 900 mL of 0.5 M HCOOH with 100 mL of 1.5 M NaOH: 0.45 mol of acid reacts with 0.15 mol of base, leaving 0.30 mol HCOOH and 0.15 mol HCOO⁻ in 1 L. With Ka = 1.8 × 10⁻⁴, pKa = 3.74 and pH = 3.74 + log(0.15/0.30) ≈ **3.44**. At 0.15–0.30 M, assumptions 1 and 2 are both acceptable for a textbook problem.

### 4.4. Phosphate buffer: why it is off by 0.4 pH units

The H₂PO₄⁻/HPO₄²⁻ pair has pK₂ = 7.1976 at 25 °C from hydrogen-electrode cell measurements without a liquid junction (Bates & Acree, 1945), rounded to 7.20. By Henderson–Hasselbalch, an equimolar mixture of the two salts should give pH 7.20. Bates and Acree measured equimolar KH₂PO₄–Na₂HPO₄ mixtures directly and summarized the results at 25 °C with the formula pH = 7.169 + 2.39c − 2.324√c, where c is the molarity of each salt from 0.005 to 0.1 M. Mixing equal volumes of two 1/15 M solutions leaves each salt at 1/30 M, which gives pH **6.82**. The 0.1 M Sørensen/Gomori buffer table also lists pH 6.8 for 51 mL NaH₂PO₄ and 49 mL Na₂HPO₄ at 0.2 M, diluted twofold (Ruzin, 1999). So the 0.4 gap is not a mixing error.

The gap comes from activity. Written correctly, pH = pKa + log(γ_A[A⁻]/γ_HA[HA]). HPO₄²⁻ carries a −2 charge and H₂PO₄⁻ a −1 charge, so their activity coefficients differ a lot. The Davies equation (Davies, 1938), in its commonly used form, estimates the activity coefficient:

$$\log\gamma = -A z^2\left(\frac{\sqrt{I}}{1+\sqrt{I}} - 0.3I\right)$$

with A = 0.509 at 25 °C and ionic strength I = ½Σcᵢzᵢ².

Table 3 applies this to a series of seven tubes made from 1/15 M Na₂HPO₄ and KH₂PO₄ (5 mL total). This is the kind of recipe table used in lab exercises on the pH optimum of amylase. The "table pH" column is the pH listed with the recipe.

**Table 3.** pH of a 1/15 M phosphate buffer series: tabulated value, pure Henderson–Hasselbalch, and with Davies correction

| Na₂HPO₄ : KH₂PO₄ (mL) | I (M) | Table pH | Pure HH | HH + Davies |
| --- | --- | --- | --- | --- |
| 0.1 : 4.9 | 0.07 | 5.3 | 5.51 | 5.22 |
| 0.3 : 4.7 | 0.07 | 5.6 | 6.01 | 5.71 |
| 1.0 : 4.0 | 0.09 | 6.2 | 6.60 | 6.28 |
| 2.5 : 2.5 | 0.13 | 6.8 | 7.20 | 6.85 |
| 3.5 : 1.5 | 0.16 | 7.2 | 7.57 | 7.20 |
| 4.5 : 0.5 | 0.19 | 7.7 | 8.15 | 7.78 |
| 4.9 : 0.1 | 0.20 | 8.4 | 8.89 | 8.51 |

Pure HH runs 0.2–0.5 units above the table pH in all seven tubes. With the Davies correction, the deviation shrinks to between −0.08 and +0.11. Figure 3 makes this visible. The table points run parallel below the HH line, sit on top of the Davies points, and the Bates and Acree measurement for the 1:1 mixture lands right there too.

![pH of the 1/15 M phosphate buffer series against the log of the base/acid ratio](/vault-assets/bv-02-hoa-hoc-3-en-54de1175.webp)

*Figure 3. pH of the 1/15 M phosphate buffer series against the log of the base/acid ratio. Blue line: Henderson–Hasselbalch with pKa₂ = 7.20. Black dots: pH listed in the recipe table. Red crosses: HH with Davies correction. Green diamond: measured pH for the 1:1 mixture from the Bates and Acree (1945) formula.*

The lesson for anyone at the bench is that Sørensen-style recipe tables already have the ionic-strength correction built in. If you make a "pH 6.8" buffer from two 1/15 M solutions using pure HH with pKa 7.20, you will pick a Na₂HPO₄ : KH₂PO₄ ratio of about 1 : 2.5. By the Davies correction, the real pH is then only around 6.5. An error of 0.3 pH units is enough to put a "pH optimum" experiment off the true peak. There is one more catch: adding starch in NaCl and enzyme solution to the buffer tube changes volume and ionic strength, and the enzyme solution may carry its own buffer. Measure the actual pH of the reaction mixture with a meter (section 5.5).

### 4.5. Acetate buffer and the isoelectric point of casein

With acetate, the charges are smaller and the ionic strength is low, so the effect is much smaller. A series of five tubes used to find the isoelectric point (pI) of casein contains 1 mL of 0.1 N sodium acetate, 1 mL of casein and 0.1–8 mL of 0.1 N CH₃COOH, made up to 10 mL with water. With an acetic acid pKa of 4.756 (National Center for Biotechnology Information [NCBI], n.d.) and an ionic strength of about 0.01 M, the results are in Table 4.

**Table 4.** pH of an acetate buffer series (ionic strength ≈ 0.01 M)

| CH₃COOH (mL) | Table pH | Pure HH | HH + Davies |
| --- | --- | --- | --- |
| 0.1 | 5.6 | 5.76 | 5.71 |
| 0.2 | 5.3 | 5.45 | 5.41 |
| 1.0 | 4.7 | 4.76 | 4.71 |
| 4.0 | 4.1 | 4.15 | 4.11 |
| 8.0 | 3.8 | 3.85 | 3.81 |

The table pH corresponds to an apparent pKa of 4.6 in the first two tubes and 4.7 in the other three. The Davies correction subtracts only 0.045, so the first two tubes are still off by 0.11. Those two tubes have [HA] of just 0.001–0.002 M, where the "ignore dissociation" assumption and pipetting error matter most. Casein is defined as the milk protein fraction that precipitates at pH 4.6 and 20 °C (Farrell et al., 2004). With a jump from 5.3 to 4.7 between two neighboring tubes, this series can only bracket the pI to within a few tenths of a pH unit. Details are in [some properties of proteins](/en/blog/xac-dinh-mot-so-tinh-chat-cua-protein/).

### 4.6. pKa changes with temperature; pI isn't one equation

The pK₂ of phosphate from Bates and Acree (1945) is 7.23 at 15 °C, 7.20 at 25 °C and about 7.18 at 37 °C (calculated from their formula pK = 2073.0/T − 5.9884 + 0.020912T, valid from 0 to 50 °C). For phosphate, going from lab temperature to body temperature shifts the pKa by only a few hundredths of a unit, much less than the ionic-strength effect in section 4.4. But that is a property of phosphate, not a general rule. Each buffer has its own ionization enthalpy, and the tables of Goldberg et al. (2002) compile pK and ionization ΔH° for 64 buffers at 298.15 K so you can make the correction yourself. Good et al. (1966) set out criteria for buffers used in biological research: a pKa in the 6–8 range, little complexation with metal ions, and dissociation that depends little on concentration and temperature. HEPES, MES and PIPES are among the buffers they introduced.

The pI of a protein, on the other hand, cannot be calculated with a single HH equation. A protein has dozens of ionizable groups with different pKa values, and the pI is the pH at which the net charge of all of them is zero. That is also the principle behind the isoelectric focusing step in [two-dimensional electrophoresis](/en/blog/dien-di-hai-chieu-2d-page/).

<div class="callout callout-warning">
<p class="callout-title">Common misconception: "diluting a buffer doesn't change its pH"</p>

Dilution keeps the base/acid ratio but lowers the ionic strength, so the activity coefficients change. Bates and Acree (1945) note that diluting a phosphate buffer twofold with water changes its pH by about 0.1 unit. By their formula, an equimolar mixture has pH 6.67 at 0.1 M but 7.02 at 0.005 M.

</div>

## 5. Nernst: from the galvanic cell to the neuron's membrane potential

### 5.1. The general chemistry form

For a cell or an electrode:

$$E = E^\circ - \frac{RT}{nF}\ln Q, \qquad \Delta G = -nFE$$

A concentration cell is a special case. The two electrodes are identical and differ only in concentration, so E° = 0 and the whole emf comes from the concentration ratio. For example, two silver electrodes in 0.001 M and 0.1 M AgNO₃ at 25 °C give E = 0.0592 × log(0.1/0.001) ≈ 0.118 V. With n = 1, ΔG = −nFE ≈ −11.4 kJ/mol, exactly −RT ln 100. A cell membrane separating two solutions of different ion concentrations is also a concentration cell. The difference is that the "wire" between the two sides is a set of selective ion channels.

### 5.2. The physiological form

For an ion X with charge z, the equilibrium potential across the membrane is:

$$E_X = \frac{RT}{zF}\ln\frac{[X]_o}{[X]_i}$$

Switching to base-10 logarithms, the factor 2.303RT/F equals 59.2 mV at 25 °C and 61.5 mV at 37 °C. So each tenfold concentration difference of a monovalent ion produces about 60 mV. The assumptions: only ion X crosses the membrane, the system is at equilibrium (zero net ion current), and strictly speaking activities should be used.

### 5.3. Example 6: equilibrium potentials of four ions

Table 5 uses typical ion concentrations for mammalian cells. Exact values vary between cell types and between species (Neurotext, n.d.).

**Table 5.** Nernst equilibrium potentials at 37 °C

| Ion | Inside (mM) | Outside (mM) | E_X (mV) |
| --- | --- | --- | --- |
| K⁺ | 130 | 4.5 | −90 |
| Na⁺ | 15 | 140 | +60 |
| Cl⁻ | 7 | 116 | −75 |
| Ca²⁺ | 0.0001 | 1 | +123 |

### 5.4. When several ions are permeant

A neuron's resting potential is about −70 mV (Betts et al., 2022), close to E_K but not equal to it. Leak channels let Na⁺ in and K⁺ out slowly, and the Na⁺/K⁺ pump makes up the difference (Betts et al., 2022). When several ions are permeant, the membrane potential is a weighted average of their equilibrium potentials, with permeabilities as the weights. Goldman (1943) derived an equation based on the assumption of a constant electric field across the membrane. Hodgkin and Katz (1949) applied it to the squid giant axon, giving the Goldman–Hodgkin–Katz (GHK) equation:

$$V_m = \frac{RT}{F}\ln\frac{P_K[K^+]_o + P_{Na}[Na^+]_o + P_{Cl}[Cl^-]_i}{P_K[K^+]_i + P_{Na}[Na^+]_i + P_{Cl}[Cl^-]_o}$$

With the concentrations in Table 5 and assumed permeability ratios P_K : P_Na : P_Cl = 1 : 0.04 : 0.45, the equation gives about −70 mV. Three years later, Hodgkin and Huxley (1952) gave a quantitative description of ion currents across the axon membrane and explained how the action potential arises.

The difference V_m − E_X is the electrochemical driving force on each ion. At −70 mV, K⁺ has a driving force of +20 mV outward and Na⁺ has −130 mV inward. Neither ion is at equilibrium, so both leak continuously and the Na⁺/K⁺ pump has to spend ATP to maintain the gradients. This is where the two halves of the article meet: the membrane potential stays stable thanks to the negative ΔG of ATP hydrolysis from section 2.5.

### 5.5. A teaching experiment and the pH meter

Moran et al. (1999) mounted a piece of dialysis membrane between the two halves of an Ussing-style chamber. When [K⁺] on the "cytoplasmic" side was high, the membrane potential was negative, with a slope of about −45 mV per tenfold change in [K⁺], below the Nernst value of 59 mV. The reason is that the counterion H₂PO₄⁻ also partly crosses the membrane pores. The slope reaches the Nernst value only when the counterion's permeability is zero. Students also used the membrane capacitance to calculate how many ions must cross the membrane. That number is tiny compared with the ions in solution, so both solutions stay electrically neutral. The membrane as a capacitor is covered in detail in [Electricity and Optics](/en/blog/dien-va-quang-chep-tu-anh-chup-bang-lop-vat-ly-dai-cuong/) and [the cell membrane](/en/blog/mang-te-bao-va-trao-doi-chat-qua-mang/).

A pH meter is also a Nernst electrode. The glass electrode produces a potential proportional to the log of H⁺ activity, about 59 mV per pH unit at 25 °C. The meter measures activity, not concentration, so the pH it reads is exactly the quantity the Davies equation in section 4.4 tries to calculate.

<div class="callout callout-warning">
<p class="callout-title">Common misconception: "the resting potential equals E_K"</p>

The resting potential is only close to E_K because the resting membrane is most permeable to K⁺, but it is still partly permeable to Na⁺ and Cl⁻ (Goldman, 1943; Hodgkin & Katz, 1949). With the data in Table 5, E_K ≈ −90 mV while the resting potential is about −70 mV.

</div>

## 6. Summary: assumptions, violations and fixes

Table 6 puts the four sections in one place for quick reference. The "If you forget" column uses the numbers calculated in this article.

**Table 6.** The four equations inside the cell

| Equation | Assumption | In the cell | If you forget | Fix |
| --- | --- | --- | --- | --- |
| Gibbs | standard 1 M, 1 bar, pH 0 | pH 7, µM–mM concentrations | ATP off by ≈ 27 kJ/mol | ΔG°' + RT ln Q; eQuilibrator |
| Arrhenius | constant A, Ea | enzyme inactivation | T_opt off by a few degrees | initial rates; Equilibrium Model |
| Henderson–Hasselbalch | concentration = activity | I 0.1–0.2 M | pH off by 0.2–0.5 | Davies; measure with a meter |
| Nernst | one permeant ion | several ions, pumps | resting potential off by 20 mV | GHK, Hodgkin–Huxley |

The four rows share one feature. The general chemistry equation is never replaced, only extended by a term or a condition. ΔG°' is still Gibbs, Davies is still Henderson–Hasselbalch, and GHK reduces to Nernst when only one ion is permeant.

## 7. Conclusion

The four equations are not wrong in biology. They give wrong answers when the user forgets the standard state, the valid range and what is actually being measured: activity rather than concentration, initial rate rather than product accumulated over a fixed incubation, the equilibrium potential of one ion rather than the resting potential of the whole membrane.

The next time you make a phosphate buffer, look up a Sørensen table instead of computing the ratio with pure HH, then measure the pH of the final reaction mixture with a meter. When you measure how temperature affects an enzyme, equilibrate substrate and enzyme separately before mixing, and report the assay time next to every "optimum temperature." For further reading, start with the standard forms of the four equations in a general chemistry textbook such as Zumdahl (2007), move to a biochemistry textbook for ΔG°' and physiological buffers, then read the original papers: Po and Senozan (2001), Peterson et al. (2007), Hodgkin and Huxley (1952). The previous article in the series is [Mathematics](/en/blog/toan-hoc-dai-so-tuyen-tinh-giai-tich-xac-suat-thong-ke/); the next one is [Physics](/en/blog/vat-ly-dai-cuong-co-nhiet-dien-quang/).

## Frequently asked questions

**How is ΔG°' different from ΔG°?** ΔG° puts every species, H⁺ included, at unit activity (pH 0). ΔG°' fixes pH (usually 7), pMg and ionic strength, then lumps the protonation states into a single reactant (Alberty, 1994). Biochemistry tables use ΔG°'; reaction direction in the cell is set by ΔG = ΔG°' + RT ln Q.

**Why is the pH of a buffer made from a table lower than the Henderson–Hasselbalch value?** Because the equation uses concentrations, while pH depends on activities. In phosphate, the HPO₄²⁻ ion carries a −2 charge, so its activity coefficient is small; a 1/15 M buffer sits 0.2–0.5 units below the HH value. The Davies correction brings the error down to about 0.1.

**Does the Nernst equation give the resting potential?** No. Nernst gives the equilibrium potential of one ion, for example E_K ≈ −90 mV. The resting potential of about −70 mV results from several ions being permeant at once and is calculated with the Goldman–Hodgkin–Katz equation.

## Appendix: Python code

The code below reproduces Table 3, the measured pH from the Bates and Acree (1945) formula, the Hess and NIST example, the Ea and Q₁₀ of AsH₃, Table 5 and the GHK potential (Python 3, pandas). Figures 1–3 were drawn with matplotlib from the same formulas; Figure 2 is a simulation.

```python
import math
import pandas as pd

R, F = 8.314, 96485.0          # J/(mol·K), C/mol

def log_gamma(z, I, A=0.509):
    """Davies equation (0.3 coefficient form), A = 0.509 at 25 °C."""
    s = math.sqrt(I)
    return -A * z**2 * (s / (1 + s) - 0.3 * I)

# 1) Phosphate buffer: Na2HPO4 and KH2PO4, both 1/15 M, 5 mL total
C, pK2 = 1 / 15, 7.20
tubes = pd.DataFrame({
    "Na2HPO4_mL": [0.1, 0.3, 1.0, 2.5, 3.5, 4.5, 4.9],
    "KH2PO4_mL":  [4.9, 4.7, 4.0, 2.5, 1.5, 0.5, 0.1],
    "pH_table":   [5.3, 5.6, 6.2, 6.8, 7.2, 7.7, 8.4],
})
base = C * tubes.Na2HPO4_mL / 5          # [HPO4 2-]
acid = C * tubes.KH2PO4_mL / 5           # [H2PO4 -]
I = 0.5 * (2 * acid + 2 * base + 4 * base)   # K+, H2PO4-, 2 Na+, HPO4 2-
tubes["HH"] = pK2 + (base / acid).apply(math.log10)
tubes["HH_Davies"] = [hh + log_gamma(2, i) - log_gamma(1, i) for hh, i in zip(tubes.HH, I)]
tubes["I"] = I
print(tubes.round(2).to_string(index=False))

# 2) Empirical formula of Bates & Acree (1945), equimolar mixture, c of each salt (M)
c = 1 / 30
print("measured pH (1:1, 1/30 M):", round(7.169 + 2.39 * c - 2.324 * math.sqrt(c), 2))

# 3) Hess and NIST for urea + H2O -> CO2 + 2 NH3 (kJ)
print("Hess:", round(-41.13 + 44.01 + 112.5 + 201.0 - 184.6, 1),
      "| NIST:", round(-393.51 + 2 * -45.94 + 333.11 + 285.83, 1))

# 4) Two-point Arrhenius (AsH3) and Q10
k1, k2, T1, T2 = 3.8e-3, 7.2e-3, 298.0, 308.0
Ea = R * math.log(k2 / k1) / (1 / T1 - 1 / T2)
print("Ea =", round(Ea / 1000, 1), "kJ/mol; Q10 =", round(k2 / k1, 2),
      "; k100/k25 =", round(math.exp(-Ea / R * (1 / 373 - 1 / 298)), 0))

# 5) Nernst equilibrium potentials at 37 °C, outside/inside concentrations (mM)
T = 310.15
ions = {"K+": (1, 4.5, 130), "Na+": (1, 140, 15), "Cl-": (-1, 116, 7), "Ca2+": (2, 1, 0.0001)}
for name, (z, outside, inside) in ions.items():
    print(name, round(1000 * R * T / (z * F) * math.log(outside / inside), 1), "mV")

# 6) Goldman–Hodgkin–Katz with assumed permeability ratios PK : PNa : PCl = 1 : 0.04 : 0.45
pK, pNa, pCl = 1, 0.04, 0.45
V = 1000 * R * T / F * math.log((pK * 4.5 + pNa * 140 + pCl * 7) / (pK * 130 + pNa * 15 + pCl * 116))
print("V_GHK =", round(V, 1), "mV")
```

Output: pure HH 5.51 → 8.89 and HH + Davies 5.22 → 8.51 across the seven tubes; measured pH 6.82; Hess 131.8 and NIST 133.6 kJ; Ea 48.8 kJ/mol, Q₁₀ 1.89, k₁₀₀/k₂₅ ≈ 52; E_K −89.9, E_Na +59.7, E_Cl −75.0, E_Ca +123.1 mV; V_GHK −70.1 mV.

## References

Alberty, R. A. (1994). Recommendations for nomenclature and tables in biochemical thermodynamics (IUPAC Recommendations 1994). *Pure and Applied Chemistry, 66*(8), 1641–1666. https://doi.org/10.1351/pac199466081641

Alberty, R. A. (2003). *Thermodynamics of biochemical reactions*. Wiley. https://doi.org/10.1002/0471332607

Almeida, V. M., & Marana, S. R. (2019). Optimum temperature may be a misleading parameter in enzyme characterization and application. *PLoS ONE, 14*(2), e0212977. https://doi.org/10.1371/journal.pone.0212977

Arcus, V. L., Prentice, E. J., Hobbs, J. K., Mulholland, A. J., Van der Kamp, M. W., Pudney, C. R., Parker, E. J., & Schipper, L. A. (2016). On the temperature dependence of enzyme-catalyzed rates. *Biochemistry, 55*(12), 1681–1688. https://doi.org/10.1021/acs.biochem.5b01094

Arrhenius, S. (1889). Über die Reaktionsgeschwindigkeit bei der Inversion von Rohrzucker durch Säuren. *Zeitschrift für Physikalische Chemie, 4U*(1), 226–248. https://doi.org/10.1515/zpch-1889-0416

Bates, R. G., & Acree, S. F. (1945). pH of aqueous mixtures of potassium dihydrogen phosphate and disodium hydrogen phosphate at 0° to 60° C. *Journal of Research of the National Bureau of Standards, 34*(4), 373–394. https://doi.org/10.6028/jres.034.020

Betts, J. G., Young, K. A., Wise, J. A., Johnson, E., Poe, B., Kruse, D. H., Korol, O., Johnson, J. E., Womble, M., & DeSaix, P. (2022). *Anatomy and physiology* (2nd ed.). OpenStax. https://openstax.org/books/anatomy-and-physiology-2e/pages/12-4-the-action-potential

Clark, M. A., Douglas, M., & Choi, J. (2018). *Biology* (2nd ed.). OpenStax. https://openstax.org/books/biology-2e/pages/6-4-atp-adenosine-triphosphate

Daniel, R. M., & Danson, M. J. (2010). A new understanding of how temperature affects the catalytic activity of enzymes. *Trends in Biochemical Sciences, 35*(10), 584–591. https://doi.org/10.1016/j.tibs.2010.05.001

Davies, C. W. (1938). The extent of dissociation of salts in water. Part VIII. An equation for the mean ionic activity coefficient of an electrolyte in water, and a revision of the dissociation constants of some sulphates. *Journal of the Chemical Society (Resumed)*, 2093. https://doi.org/10.1039/JR9380002093

Elias, M., Wieczorek, G., Rosenne, S., & Tawfik, D. S. (2014). The universality of enzymatic rate–temperature dependency. *Trends in Biochemical Sciences, 39*(1), 1–7. https://doi.org/10.1016/j.tibs.2013.11.001

Farrell, H. M., Jr., Jimenez-Flores, R., Bleck, G. T., Brown, E. M., Butler, J. E., Creamer, L. K., Hicks, C. L., Hollar, C. M., Ng-Kwai-Hang, K. F., & Swaisgood, H. E. (2004). Nomenclature of the proteins of cows' milk—Sixth revision. *Journal of Dairy Science, 87*(6), 1641–1674. https://doi.org/10.3168/jds.S0022-0302(04)73319-6

Flamholz, A., Noor, E., Bar-Even, A., & Milo, R. (2012). eQuilibrator—the biochemical thermodynamics calculator. *Nucleic Acids Research, 40*(D1), D770–D775. https://doi.org/10.1093/nar/gkr874

Goldberg, R. N., Kishore, N., & Lennen, R. M. (2002). Thermodynamic quantities for the ionization reactions of buffers. *Journal of Physical and Chemical Reference Data, 31*(2), 231–370. https://doi.org/10.1063/1.1416902

Goldman, D. E. (1943). Potential, impedance, and rectification in membranes. *Journal of General Physiology, 27*(1), 37–60. https://doi.org/10.1085/jgp.27.1.37

Good, N. E., Winget, G. D., Winter, W., Connolly, T. N., Izawa, S., & Singh, R. M. M. (1966). Hydrogen ion buffers for biological research. *Biochemistry, 5*(2), 467–477. https://doi.org/10.1021/bi00866a011

Hasselbalch, K. A. (1916). Die Berechnung der Wasserstoffzahl des Blutes aus der freien und gebundenen Kohlensäure desselben, und die Sauerstoffbindung des Blutes als Funktion der Wasserstoffzahl. *Biochemische Zeitschrift, 78*, 112–144. https://archive.org/details/biochemische-zeitschrift-78.1916

Henderson, L. J. (1908). Concerning the relationship between the strength of acids and their capacity to preserve neutrality. *American Journal of Physiology, 21*(2), 173–179. https://doi.org/10.1152/ajplegacy.1908.21.2.173

Hodgkin, A. L., & Huxley, A. F. (1952). A quantitative description of membrane current and its application to conduction and excitation in nerve. *The Journal of Physiology, 117*(4), 500–544. https://doi.org/10.1113/jphysiol.1952.sp004764

Hodgkin, A. L., & Katz, B. (1949). The effect of sodium ions on the electrical activity of the giant axon of the squid. *The Journal of Physiology, 108*(1), 37–77. https://doi.org/10.1113/jphysiol.1949.sp004310

Jakubowski, H., & Flatt, P. (n.d.). 13.1: Glycolysis. In *Fundamentals of biochemistry*. LibreTexts. Retrieved December 26, 2026, from https://bio.libretexts.org/Bookshelves/Biochemistry/Fundamentals_of_Biochemistry_(Jakubowski_and_Flatt)/02%3A_Unit_II-_Bioenergetics_and_Metabolism/13%3A_Glycolysis_Gluconeogenesis_and_the_Pentose_Phosphate_Pathway/13.01%3A_Glycolysis

Laidler, K. J. (1984). The development of the Arrhenius equation. *Journal of Chemical Education, 61*(6), 494. https://doi.org/10.1021/ed061p494

Linstrom, P. J., & Mallard, W. G. (Eds.). (n.d.). *NIST Chemistry WebBook, NIST Standard Reference Database Number 69*. National Institute of Standards and Technology. Retrieved December 26, 2026. https://doi.org/10.18434/T4D303

Moran, W. M., Denton, J., Wilson, K., Williams, M., & Runge, S. W. (1999). A simple, inexpensive method for teaching how membrane potentials are generated. *Advances in Physiology Education, 277*(6), S51–S59. https://doi.org/10.1152/advances.1999.277.6.S51

National Center for Biotechnology Information. (n.d.). *PubChem compound summary for CID 176, acetic acid*. Retrieved December 26, 2026, from https://pubchem.ncbi.nlm.nih.gov/compound/176

Neurotext. (n.d.). Membrane transport. In *Cellular neurophysiology*. Stony Brook University Libraries. Retrieved December 26, 2026, from https://neurotext.library.stonybrook.edu/C1/C1_5/C1_5.html

Peterson, M. E., Daniel, R. M., Danson, M. J., & Eisenthal, R. (2007). The dependence of enzyme activity on temperature: Determination and validation of parameters. *Biochemical Journal, 402*(2), 331–337. https://doi.org/10.1042/BJ20061143

Po, H. N., & Senozan, N. M. (2001). The Henderson–Hasselbalch equation: Its history and limitations. *Journal of Chemical Education, 78*(11), 1499. https://doi.org/10.1021/ed078p1499

Ruzin, S. E. (1999). *Plant microtechnique and microscopy*. Oxford University Press. Sørensen/Gomori phosphate buffer table reproduced at https://microscopy.berkeley.edu/buffers-and-buffer-tables

Zumdahl, S. S. (2007). *Chemistry* (7th ed.). Houghton Mifflin.
