---
title: 'The Wohlgemuth Method for Salivary Amylase: Calculation, Resolution, and Error'
type: article
tags:
  - article
  - biology
  - biochemistry
  - enzyme-assay
  - amylase
section: Sinh học
folder: Sinh học / Biology Project and Lab Report / Biochemistry and Molecular Biology
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Sinh học/BV - 08 - Định tính enzyme và
  hoạt độ amylase (EN).md
url: /en/blog/dinh-tinh-va-xac-dinh-hoat-do-cua-enzyme/
topic: biology
updated: '2026-12-26'
date: '2026-12-26'
status: draft
order: 8
lang: en
translationUrl: /blog/dinh-tinh-va-xac-dinh-hoat-do-cua-enzyme/
translationTitle: 'Phương pháp Wohlgemuth đo amylase nước bọt: cách tính, độ phân giải và sai số'
description: >-
  How to calculate Wohlgemuth units for salivary amylase, why results jump
  two-fold, reading between-group error, and how DNS, CNPG3, IU, and katal
  compare.
isIndex: false
---
The Wohlgemuth method measures α-amylase activity with a two-fold dilution series: the most dilute tube that still decolorizes starch with iodine tells you the smallest amount of enzyme that fully hydrolyzes a fixed amount of starch in 30 minutes. With 2 mg of starch per tube and tube n holding $1/2^n$ mL of enzyme solution, the calculated activity is $2^{n+1}$ units/mL, but that number is only a lower bound: the true value lies in the interval $[2^{n+1}, 2^{n+2})$. Because each step doubles, two groups reporting 8 and 16 units may be measuring the same sample; in a simulation, a true activity of 16 units/mL returned 8 or 16 about equally often. If you study biology, biochemistry, or pharmacy and are writing up an enzyme lab, the sections below walk through the calculation, how to read error in data from five lab groups, and where this method sits next to modern assays (DNS, CNPG3, IU, katal).

<div class="callout callout-summary">
<p class="callout-title">Quick summary</p>

- 1 Wohlgemuth unit (as defined in teaching protocols): the amount of enzyme that decolorizes 1 mg of starch with iodine in 30 minutes at 37 °C in the presence of Cl⁻.
- The formula $2^n \times 2$ is 2 mg of starch divided by the $1/2^n$ mL of enzyme solution in the most dilute yellow tube.
- The correct result is an interval: tube 3 yellow and tube 4 brown means 16 ≤ A < 32 units/mL.
- Two results one tube apart (8 and 16) are within the method's resolution.
- To compare people or groups, record who gave the sample, run replicates, incubate at 37 °C, or switch to a photometric assay.

</div>

## 1. The Wohlgemuth method and its activity unit

### 1.1. Defining the unit

In 1908, J. Wohlgemuth turned the starch–iodine color reaction into a quantitative amylase assay; according to Huggins and Russell (1948), activity was then expressed as the time an enzyme sample needed to make starch stop staining with iodine. Today's common teaching protocol works the other way around: it fixes the incubation time and varies the amount of enzyme through a dilution series. The unit that goes with it is defined as follows: **1 Wohlgemuth unit is the amount of enzyme that completely breaks down 1 mg of starch into products that give no color with iodine in 30 minutes at 37 °C, in the presence of Cl⁻ ions.** This is how current teaching protocols define it; the conditions in the 1908 paper may have been different.

This is an **end-point** unit: you do not measure a rate, you only check whether the starch has lost its color after a fixed time. "1 mg" and "30 minutes" are part of the definition, so changing either one changes the number.

### 1.2. Building the formula from tube volumes

The protocol uses 10 tubes, each holding 1 mL of 0.9% NaCl. Add 1 mL of saliva solution to tube 1, mix, transfer 1 mL to tube 2, and continue through tube 10, then discard 1 mL from tube 10. After this, every tube holds **1 mL**, and the amount of original enzyme solution halves from one tube to the next: tube 1 contains 1/2 mL, tube 2 contains 1/4 mL, tube n contains $1/2^n$ mL. Each tube then receives 2 mL of 0.1% starch, which is **2 mg of starch** (Figure 1).

![One group's two-fold dilution series after adding Lugol's solution: tubes 1–3 yellow, tubes 4–5 brown, tubes 6–10 blue-black](/vault-assets/bv-08-inh-tinh-enzyme-va-hoat-o-amylase-1-en-41bd44ee.webp)
*Figure 1. One group's two-fold dilution series after adding Lugol's solution: tubes 1–3 yellow, tubes 4–5 brown, tubes 6–10 blue-black. The number under each tube is the volume of original enzyme solution it contains.*

If tube n is the most dilute tube that stays yellow, then $1/2^n$ mL of enzyme solution hydrolyzed all 2 mg of starch in 30 minutes. The activity per mL of enzyme solution is at least

$$A \geq \frac{2\ \text{mg}}{1/2^n\ \text{mL}} = 2^{n+1}\ \text{units/mL}.$$

That is the formula $2^n \times 2$; the factor 2 is the number of milligrams of starch in the tube. Tube 3 yellow gives $2^3 \times 2 = 16$ units/mL.

This factor depends on the starch concentration. With 1% starch, each tube holds 20 mg and the formula becomes $20 \times 2^n$; calculating with $2^n \times 2$ anyway makes the result 10 times too low. Glassware with leftover starch also puts more than 2 mg of substrate in a tube: the tube is harder to decolorize and the result is pulled down. The unit refers to 1 mL of **the enzyme solution that went into the dilution**; if the saliva was diluted beforehand, multiply by that dilution factor to get back to undiluted saliva.

### 1.3. The result is an interval, not a point

Tube n+1 did not decolorize, meaning $1/2^{n+1}$ mL of enzyme solution was not enough to hydrolyze all 2 mg, so $A < 2^{n+2}$. Combining the two inequalities:

$$2^{n+1} \leq A < 2^{n+2}.$$

With tube 3 yellow and tube 4 brown, the correct way to write it is **16 ≤ A < 32 units/mL**; "16 units" is only the lower bound. In statistics, this is interval-censored data: the true value lies between two cut points, and you cannot tell where. The method can only report the values 4, 8, 16, 32, 64…, and neighboring values are always a factor of two apart.

## 2. Running and reading a dilution series

1. Set up 10 tubes, each with 1 mL of 0.9% NaCl; number them before you start.
2. Add 1 mL of saliva solution to tube 1 and mix; transfer 1 mL to tube 2 and mix; repeat through tube 10, then discard 1 mL from tube 10.
3. Add 2 mL of 0.1% starch to every tube and mix.
4. Incubate for 30 minutes at the temperature in the definition (37 °C); if you use a different temperature, record it.
5. Bring the tubes quickly to room temperature, add the same amount of Lugol's solution to each, and read the color against a white background.
6. Find the most dilute tube that is still yellow (tube n) and the next tube that still has color (tube n+1); report the result as an interval.

```mermaid
flowchart TB
    A["10 tubes × 1 mL 0.9% NaCl"] --> B["Serially dilute 1 mL saliva, tube 1 → 10"]
    B --> C["Add 2 mL 0.1% starch (2 mg)"]
    C --> D["Incubate 30 min, 37 °C"]
    D --> E["Add Lugol's, read color"]
    E --> F["Tube n yellow, tube n+1 still colored"]
    F --> G["Report 2^(n+1) ≤ A < 2^(n+2) units/mL"]
```

The 0.9% NaCl has a job of its own. Huggins and Russell (1948) reported that Cl⁻ ions activate amylase: the activity of dialyzed saliva (saliva stripped of its ions) rose 3.8-fold when NaCl was added to 3.42 mM, and they diluted samples in 0.9% NaCl to keep activity at its maximum. Dilute with distilled water instead, and the tubes at the end of the series have both less enzyme and less Cl⁻, so activity falls faster than the dilution alone would predict.

When you read the series, the colors must be **monotonic**: from tube 1 to tube 10 they should move in one direction only, yellow → brown → blue-black, because the amount of enzyme keeps falling. A yellow tube after a brown one signals a handling error (misnumbered tubes, a skipped transfer, a wrong volume). Record that series as "undetermined" rather than picking one reading.

## 3. Biochemical basis and history of the assay

Salivary α-amylase cleaves α-1,4-glycosidic bonds inside starch chains, producing maltose, maltotriose, and larger oligosaccharides; amylase makes up roughly 40–50% of the protein in saliva (Mandel et al., 2010). Iodine stains starch when the glucan chains are long enough, and the color changes with chain length (Bailey & Whelan, 1961). As amylase shortens the chains, the color shifts from blue-black through purple and reddish-brown until it disappears, leaving only the yellow of Lugol's solution. This reaction and other polysaccharide tests are covered in the article on [qualitative polysaccharide tests](/en/blog/cac-phan-ung-dinh-tinh-polysaccharide/).

After Wohlgemuth, methods went in three directions. The first measures **product**: reducing sugars are quantified with 3,5-dinitrosalicylic acid (DNS) following Bernfeld's (1955) protocol, based on the reagent Miller (1959) standardized. The second still uses iodine but reads it photometrically over time, such as Fuwa's (1954) method with amylose as substrate or the colorimetric method of Huggins and Russell (1948). The third, common in clinical labs, uses a **chromogenic substrate** such as 2-chloro-4-nitrophenyl-α-maltotrioside (CNPG3), read kinetically at 405 nm (Winn-Deen et al., 1988); the International Federation of Clinical Chemistry (IFCC) has its own reference procedure for α-amylase (Lorentz, 1998).

Salivary amylase activity varies a lot between people and shifts with stress and time of day (Mandel et al., 2010; Nater et al., 2007; Nater & Rohleder, 2009). So the question "do five groups get different numbers because of who gave the sample or because of technique?" is a real one; the following sections answer it on a concrete data set.

## 4. A teaching-lab data set: five groups, one session

### 4.1. Protocol and data

The data come from one biochemistry lab session in which five student groups ran two experiments with salivary amylase. The time-course experiment used two tubes, each with 3 mL of 1% starch (30 mg); tube 1 received 1 mL of saliva solution, tube 2 received 1 mL of distilled water; both went into a water bath; every 3 minutes, one drop from each tube was placed on a porcelain spot plate with 1–2 drops of Lugol's solution. The Wohlgemuth experiment was the 10-tube series from Section 2, but incubated at 50 °C for 30 minutes. Each group ran one series.

The data include the last yellow tube for all five groups, the full color series for groups 3 and 5, and the time-course color table. Missing: whose saliva was used (one person per group or a shared sample), whether it was diluted beforehand, when it was collected; the water bath temperature; the Lugol concentration.

### 4.2. How the data were reanalyzed

The analysis had four steps: (1) write each result as the interval $[2^{n+1}, 2^{n+2})$; (2) convert to the log₂ scale, that is, the number of dilution steps (16 → 4, 8 → 3, 4 → 2), then compute the mean, standard deviation, and geometric mean on that scale because the measurement steps are geometric (see [sample statistics](/en/blog/3-dac-trung-thong-ke-cua-mot-mau-va-uoc-luong-tham-so-cua-tong-the/)); (3) run a Monte Carlo simulation with a fixed true activity plus pipetting error and color-reading error; (4) check whether the two experiments agree.

## 5. Results

### 5.1. Hydrolysis over time

**Table 1.** Color of the test drop on the spot plate over time

| Minute | 0 | 3 | 6 | 9 | 12 | 15 |
|---|---|---|---|---|---|---|
| Tube 1 (saliva) | blue-black | blue-black | dark brown | turmeric yellow | yellow | yellow |
| Tube 2 (distilled water) | blue-black | blue-black | blue-black | blue-black | blue-black | blue-black |

The saliva tube passed through every color stage and reached the achroic point within 9–12 minutes; the control tube stayed blue-black for all 15 minutes, and adding Lugol's directly to both tubes at the end of the session also gave tube 1 yellow and tube 2 blue-black. This end point was read on a single drop on the spot plate, where the starch-to-iodine ratio differs from that in the whole tube.

### 5.2. Group 3's dilution series

Tubes 1–3 were yellow, tubes 4–5 earthy brown, tubes 6–10 blue-black (Figure 1). The most dilute yellow tube is tube 3, so 16 ≤ A < 32 units/mL of enzyme solution, at 50 °C, 30 minutes, read by eye. Between the last yellow tube (tube 3) and the first blue-black tube (tube 6) sit two brown tubes, so the transition zone spans three dilution steps: an 8-fold difference in enzyme. With an end point that blurry, two readers could place tube 4 in different color groups.

### 5.3. Five groups on the log₂ scale

**Table 2.** The five groups' results rewritten as intervals

| Group | Last yellow tube | Reported units | log₂ | Interval (units/mL) | Note |
|---|---|---|---|---|---|
| 1 | 3 | 16 | 4 | [16, 32) | |
| 2 | 2 | 8 | 3 | [8, 16) | series redone after the first attempt used 1% starch |
| 3 | 3 | 16 | 4 | [16, 32) | color series in Figure 1 |
| 4 | 3 | 16 | 4 | [16, 32) | |
| 5 | 1 | 4 | 2 | undetermined | tube 2 brown, tube 3 yellow, tube 4 brown |

![Activity intervals inferred from each group's dilution series on a log₂ axis](/vault-assets/bv-08-inh-tinh-enzyme-va-hoat-o-amylase-2-en-afeb0249.webp)
*Figure 2. Activity intervals inferred from each group's dilution series on a log₂ axis. Dots are the reported values (lower bounds). Group 5's gray bar runs from 4 to 32 because the two ways of reading its color series give two different intervals.*

On the log₂ scale, the five results are 4, 3, 4, 4, 2. The mean log₂ is 3.4 (geometric mean ≈ 10.6 units/mL), and the standard deviation of log₂ ≈ 0.89. Without group 5, the mean log₂ is 3.75 (geometric mean ≈ 13.5) and the standard deviation 0.5: the remaining four groups differ by at most **one dilution step**, exactly the method's resolution.

On the linear scale, the arithmetic mean is 12, the standard deviation 5.66, and the coefficient of variation 47%. A figure of 47% suggests the groups measured very different things, but it mostly reflects the two-fold jumps of the scale.

Group 5's color series is not monotonic. Read as "the last tube before the first brown tube," the last yellow tube is tube 1, giving 4 units/mL; read as "the most dilute tube that is still yellow," it is tube 3, giving 16. The result depends on the reading, so it should be recorded as "undetermined." Meanwhile, group 2's interval, [8, 16), and that of groups 1, 3, and 4, [16, 32), **touch at 16**.

### 5.4. Simulation: one true activity, two results

This claim can be checked by simulation: 10,000 dilution series for each true activity value. Assumptions (not measurements): each 1 mL pipetting step is off by 3% (relative standard deviation); the "decolorized" threshold varies randomly on a log-normal distribution, 10% shared across the whole series (time, temperature) and 10% for each individual tube (color reading). A tube is yellow when A times the amount of enzyme solution in the tube exceeds 2 mg times the threshold.

![Frequency of each reported result by true activity, 10,000 simulated series per point](/vault-assets/bv-08-inh-tinh-enzyme-va-hoat-o-amylase-3-en-96062852.webp)
*Figure 3. Frequency of each reported result by true activity, 10,000 simulated series per point. Simulated data under the assumptions stated in the text.*

With A = 16 units/mL, 50.4% of series reported 8 and 49.6% reported 16. With A = 12, 96.6% reported 8; with A = 20, 92.0% reported 16. A sample near 16 units/mL, measured by equally skilled groups, will yield both 8 and 16. A result of 4 is rare: with A = 16, rerunning 100,000 series per scenario, it made up 0.02% when pipetting error doubled (6%) and about 1% when all three errors doubled. Group 2 and groups 1, 3, and 4 are consistent with a shared value near 16 units/mL; group 5's 4 is hard to explain with ordinary error.

### 5.5. Do the two experiments agree?

If the saliva solution had A = 16 units/mL and the rate scaled with the amount of enzyme, 1 mL would hydrolyze 16 mg in 30 minutes, so it would take about $30 \times 30/16 \approx 56$ minutes to decolorize the 30 mg in the time-course experiment. In practice it took 9–12 minutes, which corresponds to an apparent activity of about 75–100 units/mL, 5–6 times higher.

There are at least three explanations. One: the saliva solution used in the two experiments was not diluted to the same degree. Two: the rate does not scale because the starch concentrations differ by about 11-fold (7.5 mg/mL versus about 0.67 mg/mL); the hydrolysis rate drops once substrate is no longer in excess (Huggins & Russell, 1948), so the same amount of enzyme works faster in the concentrated tube. Three: the end point on a single drop on a spot plate differs from the end point of the whole tube. The available data cannot distinguish among the three.

## 6. Discussion

### 6.1. What the method actually measures

The Wohlgemuth method measures the **minimum amount of enzyme** that removes the iodine color from a fixed amount of starch. Under IUPAC, catalytic activity is defined by the rate of substrate conversion under specified conditions, with the SI unit katal, 1 kat = 1 mol/s (Dybkær, 2001); the familiar unit 1 U = 1 µmol/min ≈ 16.67 nkat. The Wohlgemuth unit departs from this definition in two ways: the starch is used up entirely instead of staying in excess throughout the assay, and "no iodine color" does not correspond to a defined number of moles of bonds cleaved.

Huggins and Russell (1948) already pointed out the first limitation: the enzyme needs excess substrate to reach optimal activity, so an end point that requires all the starch to disappear is unsatisfactory. In their system, the rate stayed linear over time until about 35 of 80 mg of starch (44%) had been hydrolyzed, then dropped sharply. The Wohlgemuth assay goes all the way to 100%.

That is why there is no general factor for converting Wohlgemuth units to IU or katal; to convert, you have to measure the same sample in parallel with both methods. Compare the Bernfeld unit, which is product-based: 1 unit releases 1 mg of maltose in 3 minutes at pH 6.9 and 20 °C, and the INFOGEST group calculated 1 Bernfeld unit = 0.97 IU (Freitas et al., 2025). The conversion works because 1 mg of maltose ≈ 2.92 µmol, and divided by 3 minutes that is ≈ 0.97 µmol/min.

### 6.2. Temperature and Cl⁻ ions

The definition uses 37 °C, the data set was incubated at 50 °C, and the direction of the bias cannot be predicted with confidence. Higher temperature speeds up the reaction: amylase activity rose 3.3 ± 0.3-fold from 20 °C to 37 °C in the INFOGEST interlaboratory study (Freitas et al., 2025). Huggins and Russell (1948) found an apparent optimum of 55 °C in a one-hour assay, but they also cited O'Donovan's observation that activity dropped markedly after the enzyme was held at 58 °C for 30 minutes. At 50 °C, the enzyme may run fast at first and then gradually lose activity; without a parallel series at 37 °C, the only safe statement is that the 50 °C result cannot be compared with the definition. The effects of temperature, pH, and ions on this enzyme are the subject of [the next article](/en/blog/xac-dinh-mot-so-tinh-chat-cua-enzyme/).

Cl⁻ is present in every tube thanks to the 0.9% NaCl. The 1.6 Å crystal structure of human salivary α-amylase shows a Cl⁻ ion bound to residues Arg195, Asn298, and Arg337 (Ramasubbu et al., 1996). Together with the 3.8-fold effect in Section 2, that is why every tube in the series needs Cl⁻.

### 6.3. Comparison with modern methods

**Table 3.** Four ways to measure amylase activity

| Method | Quantity measured | End point or rate | Unit | Equipment |
|---|---|---|---|---|
| Wohlgemuth (dilution series) | amount of enzyme that removes the iodine color | end point, read by eye | Wohlgemuth unit, two-fold steps | test tubes, incubator |
| Reducing sugars with DNS (Bernfeld) | maltose equivalents | single point (original) or four time points (INFOGEST) | mg maltose/3 min or IU | spectrophotometer |
| Photometric iodine (Huggins & Russell) | remaining starch | rate in the linear range (≤ 44% of starch hydrolyzed) | mg starch/hour at 37 °C, pH 7 | colorimeter |
| Chromogenic substrate CNPG3 | 2-chloro-4-nitrophenol, 405 nm | rate, kinetic reading | IU/L | clinical chemistry analyzer |

The DNS method is cheap and easy, but its reproducibility between laboratories used to be very poor: the single-point version at 20 °C had an interlaboratory coefficient of variation of 66–87%. The optimized INFOGEST version, with four time points at 37 °C, was tested in 13 laboratories across 12 countries on four samples (one was saliva pooled from ten healthy people) and achieved within-lab coefficients of variation of 8–13% and between-lab values of 16–21% (Freitas et al., 2025). DNS has its own limits: for xylanase, β-mannanase, and β-glucanase it gave values 3–13 times higher than the Nelson–Somogyi method (Gusakov et al., 2011), although that study did not examine amylase.

With CNPG3, salivary and pancreatic amylase cleave the substrate directly, with no auxiliary enzymes; the signal becomes linear in under 30 seconds and results are available in under 5 minutes (Winn-Deen et al., 1988). In the presence of KSCN, the reaction also involves transglycosylation (Suganuma et al., 1997). What modern methods share is that they measure a rate under defined conditions, so their units convert to µmol/min and their repeatability can be reported. How to calculate U/mL and U/mg for a different enzyme is covered in the article on [lipase activity with p-NPP](/en/blog/hoat-do-enzyme/).

### 6.4. Biological variation between people

The copy number of AMY1, the gene encoding salivary amylase, varies between people and correlates positively with the amount of amylase protein in saliva; populations with starch-rich diets carry more copies on average (Perry et al., 2007). Mandel et al. (2010) found that the amount and activity of salivary amylase differ considerably between people, and AMY1 copy number predicted both. Salivary amylase rises under stress and has been proposed as a marker of sympathetic nervous system activity (Nater & Rohleder, 2009). It also has a clear daily rhythm: it drops sharply in the 60 minutes after waking, then rises gradually through the day (Nater et al., 2007). Rohleder and Nater (2009) review the factors that affect it and give recommendations on how to measure it.

In a lab session, if each group used saliva from a different person, collected at different times during the morning, differences of several-fold between groups could well be biological. But without knowing whose saliva was used, the biological part cannot be separated from the technical part.

### 6.5. Three sources of variation and a better design

**Table 4.** Three sources of variation and how to address them

| Source | How it shows up in this data set | Remedy |
|---|---|---|
| Method | two-fold steps; end point read by eye; 50 °C incubation | dilution factor √2 or 1.5; standard color scale or photographs; incubate at 37 °C |
| Handling | non-monotonic series (group 5); possible leftover starch (group 2) | run 3 series; number tubes beforehand; use new tubes when redoing |
| Biology | sample donor, collection time, stress, AMY1 | record donor and collection time; each group also measures one shared sample |

For this data set, groups 1–4 fall within the method's resolution, group 5 needs to be redone, and the biological component has not been measured. If each group measured two samples, its own and one shared by the whole class, the differences on the shared sample would be between-group error, and the remaining differences on the individual samples would be between-person variation. A √2 dilution series needs 20 tubes to cover the same concentration range but narrows each interval to 1.41-fold. If you have a spectrophotometer, switching to multi-point DNS is the single biggest improvement.

## 7. The urease experiment: reading a qualitative result

Urease catalyzes the hydrolysis of urea:

$$\mathrm{CO(NH_2)_2 + H_2O \rightarrow 2\,NH_3 + CO_2}$$

NH₃ takes a proton from water to form NH₄⁺ and OH⁻, the solution turns basic, and phenolphthalein turns pink. Urease is a nickel-containing enzyme: Dixon et al. (1975) showed that jack bean urease is a Ni metalloenzyme, and the review by Mazzei et al. (2020) lays out the structure-based reaction mechanism of this Ni-dependent enzyme. In the history of biochemistry, Sumner (1926) isolated and crystallized urease, and in 1946 he received one half of the Nobel Prize in Chemistry for discovering that enzymes can be crystallized (The Nobel Prize, n.d.).

In the data set, two tubes contained urease; tube 1 was boiled, tube 2 was incubated at 37 °C for 30 minutes, and then phenolphthalein was added to both. The boiled tube did not change color; the 37 °C tube gradually turned pink. The result is consistent with urease activity being heat-inactivated, provided the mixture contained urea as substrate. A firm conclusion needs two more controls: urea with phenolphthalein and no enzyme (to rule out spontaneous urea breakdown or an already basic solution) and enzyme without urea (to rule out an already basic enzyme solution). The boiled tube should be cooled before adding the indicator.

## 8. Conclusion

When you write up a Wohlgemuth assay, three things are worth doing. Report the result as the interval $[2^{n+1}, 2^{n+2})$, since $2^{n+1}$ alone is only a lower bound. Treat two results one tube apart as not yet different. Record the sample donor, collection time, and incubation temperature before comparing groups. In the five-group data set, four groups differ by at most one dilution step, consistent with a shared value near 16 units/mL; group 5's color series is not monotonic, so it needs to be redone. Biological variation between people is well documented in the literature, but a single-series design that does not record the donor cannot measure it. The next article keeps the same enzyme and the same Lugol reading but changes the variable to temperature, pH, and ions.

## Frequently asked questions

**Why is the formula $2^n \times 2$ and not $2^n$?** The factor 2 is the number of milligrams of starch in each tube (2 mL of 0.1% starch). With a different amount of starch, substitute the corresponding number of milligrams.

**Can Wohlgemuth units be converted to IU?** There is no general factor, because the Wohlgemuth unit is based on a decolorization end point, not on micromoles of product per minute. To convert, measure the same sample in parallel with a method that yields IU.

**If two groups get 8 and 16, are the results different?** Not necessarily. The two results are only one tube apart, and a sample with a true activity near 16 units/mL can produce either.

## Appendix: Python code

The code below computes Table 2 and runs the simulation in Section 5.4 (Python 3, numpy, pandas). Replace the parameters `cv_pipette`, `sd_series`, and `sd_tube` with measured values if you have them.

```python
import numpy as np
import pandas as pd

# Data from five groups: number of the most dilute tube that stayed yellow
df = pd.DataFrame({"group": [1, 2, 3, 4, 5], "n": [3, 2, 3, 3, 1]})
df["lower"] = 2 ** (df["n"] + 1)        # 2 mg divided by 1/2^n mL
df["upper"] = 2 ** (df["n"] + 2)        # tube n+1 did not decolorize
df["log2"] = np.log2(df["lower"])
print(df)

for name, d in [("5 groups", df), ("without group 5", df[df.group != 5])]:
    m, s = d["log2"].mean(), d["log2"].std(ddof=1)
    print(f"{name}: geometric mean = {2**m:.1f}, SD log2 = {s:.2f}")

# Simulation: true activity A, pipetting error, and color-reading threshold (assumed)
rng = np.random.default_rng(2026)

def simulate(A, n_rep=10_000, n_tubes=10, cv_pipette=0.03, sd_series=0.10, sd_tube=0.10):
    x = 1 + cv_pipette * rng.standard_normal((n_rep, n_tubes + 1))  # mL transferred
    w = 1 + cv_pipette * rng.standard_normal((n_rep, n_tubes))      # mL NaCl
    conc = np.cumprod(x[:, :n_tubes] / (x[:, :n_tubes] + w), axis=1)
    enzyme_ml = conc * (x[:, :n_tubes] + w - x[:, 1:])
    threshold = 2 * np.exp(sd_series * rng.standard_normal((n_rep, 1))
                           + sd_tube * rng.standard_normal((n_rep, n_tubes)))
    yellow = A * enzyme_ml >= threshold              # tube fully decolorized
    n = np.where(yellow.any(axis=1), n_tubes - np.argmax(yellow[:, ::-1], axis=1), 0)
    return np.where(n > 0, 2 ** (n + 1), 0)

for A in [12, 16, 20]:
    res, count = np.unique(simulate(A), return_counts=True)
    print(A, dict(zip(res.tolist(), (count / count.sum()).round(3).tolist())))
```

Output: geometric means of 10.6 and 13.5; with A = 16, the frequencies of results 8 and 16 are 0.504 and 0.496.

## References

Bailey, J. M., & Whelan, W. J. (1961). Physical properties of starch. I. Relationship between iodine stain and chain length. *Journal of Biological Chemistry, 236*(4), 969–973. https://doi.org/10.1016/S0021-9258(18)64226-7

Bernfeld, P. (1955). Amylases, α and β. In *Methods in Enzymology* (Vol. 1, pp. 149–158). Academic Press. https://doi.org/10.1016/0076-6879(55)01021-5

Dixon, N. E., Gazzola, C., Blakeley, R. L., & Zerner, B. (1975). Jack bean urease (EC 3.5.1.5). Metalloenzyme. Simple biological role for nickel. *Journal of the American Chemical Society, 97*(14), 4131–4133. https://doi.org/10.1021/ja00847a045

Dybkær, R. (2001). Unit "katal" for catalytic activity (IUPAC Technical Report). *Pure and Applied Chemistry, 73*(6), 927–931. https://doi.org/10.1351/pac200173060927

Freitas, D., Gwala, S., Henry, G., Lazaridou, A., Boesch, C., Duijsens, D., Wheller, F., Lopez-Rodulfo, I. M., Kotsiou, K., Corbin, K. R., Alongi, M., Martinez, M. M., Hafiz, M. S., Tomassen, M. M. M., Perez-Moral, N., Vidal, N. P., Ariëns, R. M. C., Simsek, S., El, S. N., . . . Grassby, T. (2025). Interlaboratory validation of an optimized protocol for measuring α-amylase activity by the INFOGEST international research network. *Scientific Reports, 15*, 30985. https://doi.org/10.1038/s41598-025-12561-y

Fuwa, H. (1954). A new method for microdetermination of amylase activity by the use of amylose as the substrate. *The Journal of Biochemistry, 41*(5), 583–603. https://doi.org/10.1093/oxfordjournals.jbchem.a126476

Gusakov, A. V., Kondratyeva, E. G., & Sinitsyn, A. P. (2011). Comparison of two methods for assaying reducing sugars in the determination of carbohydrase activities. *International Journal of Analytical Chemistry, 2011*, 283658. https://doi.org/10.1155/2011/283658

Huggins, C., & Russell, P. S. (1948). Colorimetric determination of amylase. *Annals of Surgery, 128*(4), 668–678. https://doi.org/10.1097/00000658-194810000-00003

Lorentz, K. (1998). Approved recommendation on IFCC methods for the measurement of catalytic concentration of enzymes. Part 9. IFCC method for α-amylase (1,4-α-D-glucan 4-glucanohydrolase, EC 3.2.1.1). *Clinical Chemistry and Laboratory Medicine, 36*(3), 185–203. https://doi.org/10.1515/CCLM.1998.034

Mandel, A. L., Peyrot des Gachons, C., Plank, K. L., Alarcon, S., & Breslin, P. A. S. (2010). Individual differences in AMY1 gene copy number, salivary α-amylase levels, and the perception of oral starch. *PLoS ONE, 5*(10), e13352. https://doi.org/10.1371/journal.pone.0013352

Mazzei, L., Musiani, F., & Ciurli, S. (2020). The structure-based reaction mechanism of urease, a nickel dependent enzyme: Tale of a long debate. *Journal of Biological Inorganic Chemistry, 25*(6), 829–845. https://doi.org/10.1007/s00775-020-01808-w

Miller, G. L. (1959). Use of dinitrosalicylic acid reagent for determination of reducing sugar. *Analytical Chemistry, 31*(3), 426–428. https://doi.org/10.1021/ac60147a030

Nater, U. M., & Rohleder, N. (2009). Salivary alpha-amylase as a non-invasive biomarker for the sympathetic nervous system: Current state of research. *Psychoneuroendocrinology, 34*(4), 486–496. https://doi.org/10.1016/j.psyneuen.2009.01.014

Nater, U. M., Rohleder, N., Schlotz, W., Ehlert, U., & Kirschbaum, C. (2007). Determinants of the diurnal course of salivary alpha-amylase. *Psychoneuroendocrinology, 32*(4), 392–401. https://doi.org/10.1016/j.psyneuen.2007.02.007

Perry, G. H., Dominy, N. J., Claw, K. G., Lee, A. S., Fiegler, H., Redon, R., Werner, J., Villanea, F. A., Mountain, J. L., Misra, R., Carter, N. P., Lee, C., & Stone, A. C. (2007). Diet and the evolution of human amylase gene copy number variation. *Nature Genetics, 39*(10), 1256–1260. https://doi.org/10.1038/ng2123

Ramasubbu, N., Paloth, V., Luo, Y., Brayer, G. D., & Levine, M. J. (1996). Structure of human salivary α-amylase at 1.6 Å resolution: Implications for its role in the oral cavity. *Acta Crystallographica Section D, 52*(3), 435–446. https://doi.org/10.1107/S0907444995014119

Rohleder, N., & Nater, U. M. (2009). Determinants of salivary α-amylase in humans and methodological considerations. *Psychoneuroendocrinology, 34*(4), 469–485. https://doi.org/10.1016/j.psyneuen.2008.12.004

Suganuma, T., Maeda, Y., Kitahara, K., & Nagahama, T. (1997). Study of the action of human salivary alpha-amylase on 2-chloro-4-nitrophenyl alpha-maltotrioside in the presence of potassium thiocyanate. *Carbohydrate Research, 303*(2), 219–227. https://doi.org/10.1016/s0008-6215(97)00150-x

Sumner, J. B. (1926). The isolation and crystallization of the enzyme urease. *Journal of Biological Chemistry, 69*(2), 435–441. https://doi.org/10.1016/S0021-9258(18)84560-4

The Nobel Prize. (n.d.). *The Nobel Prize in Chemistry 1946*. NobelPrize.org. https://www.nobelprize.org/prizes/chemistry/1946/summary/

Winn-Deen, E. S., David, H., Sigler, G., & Chavez, R. (1988). Development of a direct assay for alpha-amylase. *Clinical Chemistry, 34*(10), 2005–2008. https://doi.org/10.1093/clinchem/34.10.2005
