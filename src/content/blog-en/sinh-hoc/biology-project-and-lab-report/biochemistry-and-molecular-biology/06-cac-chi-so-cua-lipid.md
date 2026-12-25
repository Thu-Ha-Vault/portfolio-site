---
title: >-
  Acid, saponification and iodine values of peanut oil: calculating them and
  reading the error
type: article
tags:
  - article
  - biology
  - biochemistry
  - lipid
  - measurement-uncertainty
section: Sinh học
folder: Sinh học / Biology Project and Lab Report / Biochemistry and Molecular Biology
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Sinh học/BV - 06 - Các chỉ số của lipid
  (EN).md
url: /en/blog/xac-dinh-mot-so-chi-so-cua-lipid/
topic: biology
updated: '2026-12-25'
date: '2026-12-25'
status: draft
order: 6
lang: en
translationUrl: /blog/xac-dinh-mot-so-chi-so-cua-lipid/
translationTitle: 'Chỉ số acid, xà phòng hoá và iod của dầu lạc: tính đúng và đọc sai số'
description: >-
  How to calculate the acid, saponification and iodine values of peanut oil per
  ISO, the Codex limits, and why sampling by drops skews results severalfold.
isIndex: false
---
The acid value (AV), saponification value (SV) and iodine value (IV) are three classic titrations used to characterize a fat: how much free fatty acid it contains, how long its fatty acid chains are on average, and how unsaturated it is. For peanut oil, Codex sets the SV at 187–196 mg KOH/g and the IV at 86–107; the voluntary AV limits are 0.6 mg KOH/g for refined oil and 4.0 mg KOH/g for cold-pressed oil (Codex Alimentarius Commission, 1999). All three values are calculated per a known sample mass, so a number only means something when the sample has been weighed. Sampling by drops can make the result swing severalfold. This article is written for students running a lipid lab. You will find the formulas built up from their definitions, the key points of the three ISO methods, and a worked re-analysis of data from five lab groups using Monte Carlo error propagation.

<div class="callout callout-summary">
<p class="callout-title">Quick summary</p>

- AV is the mg of KOH that neutralizes the free fatty acids in 1 g of fat; SV is the mg of KOH that saponifies 1 g; IV is the grams of halogen (expressed as I₂) added to 100 g.
- Every formula has the sample mass m in the denominator. Without m, the number is just an amount of reagent, not an index.
- 10 drops of oil can weigh anywhere from 0.18 to 0.46 g; without weighing, the calculated SV could land anywhere from about 90 to nearly 600 mg KOH/g.
- The smaller the difference between two titrations, the larger the relative error; the 2 g sample in ISO 3657 gives a difference of about 13.7 mL.
- The iodine value needs Wijs reagent (ICl), a solvent that dissolves the oil, 1 hour in the dark, and a 50–60% excess of reagent.

</div>

## 1. What the three lipid indices measure

### 1.1. Definitions and chemical meaning

The acid value is the number of mg of KOH needed to neutralize the free fatty acids in 1 g of fat (International Organization for Standardization [ISO], 2020). Free fatty acids form when the ester bonds of triacylglycerol (TAG) are hydrolyzed: by lipase still active in the seed, by water and heat during pressing, or by long storage. That is why Codex sets separate AV limits for refined and cold-pressed oils.

The saponification value is the number of mg of KOH needed to saponify 1 g of fat, counting both the TAG and the free fatty acids (ISO, 2002). Each TAG molecule takes exactly three molecules of KOH, whatever the chain length. Gram for gram, a fat with shorter fatty acid chains contains more TAG molecules and therefore needs more KOH, so SV is inversely proportional to the mean molecular mass. Coconut oil, rich in lauric acid (C12:0), has an SV of 248–265 mg KOH/g; peanut oil, whose fatty acids are mostly 18 carbons long, sits at only 187–196 (Codex Alimentarius Commission, 1999). Turned around, the SV gives an estimate of the mean molar mass of the TAG: $M \approx 3 \times 56.1 \times 1000 / SV$, roughly 859–900 g/mol for peanut oil.

The iodine value is the number of grams of halogen, expressed as iodine, absorbed by 100 g of fat (ISO, 2018). Halogen adds across C=C double bonds, so IV reflects the average number of double bonds. Knothe (2002) points out, however, that IV is a lumped index: many different fatty acid mixtures can give the same IV, so you cannot infer a specific composition from it. TAG structure and its qualitative reactions, including saponification, are covered in the article on [the physicochemical properties of neutral fats](/en/blog/cac-tinh-chat-ly-hoa-cua-mo-trung-tinh-triacylglycerol/).

### 1.2. Reference values for peanut oil

The Codex standard for named vegetable oils (CODEX-STAN 210-1999) lists the constants for crude peanut oil (Table 1). In Vietnam, the national standard for vegetable oils, TCVN 7597:2018, is based on Codex STAN 210:1999 (amended 2015) and cites the test methods TCVN 6127 (ISO 660), TCVN 6126 (ISO 3657) and TCVN 6122 (ISO 3961) (Hệ Thống Pháp Luật, n.d.).

**Table 1.** Constants and quality limits for peanut oil according to Codex (1999)

| Parameter | Value |
|---|---|
| Relative density (20 °C) | 0.912–0.920 |
| Saponification value (mg KOH/g) | 187–196 |
| Iodine value | 86–107 |
| Maximum AV, refined oil (mg KOH/g) | 0.6 |
| Maximum AV, cold-pressed and virgin oil (mg KOH/g) | 4.0 |

The first three rows are characteristics of crude peanut oil; the last two come from a voluntary annex that applies to all oils in the standard. Codex also specifies that IV is measured by the Wijs method (ISO 3961) or calculated from fatty acid composition. The SV range is narrow (9 units) while the IV range is wide (21 units); section 5.4 works out why.

## 2. Measuring to the standard and calculating from the definition

### 2.1. Formulas

All three formulas follow the same chain: titration volume times concentration gives mmol of reagent; multiplying by molar mass gives mg; dividing by sample mass gives the index.

```mermaid
flowchart TB
    A["Titration volume V (mL) × concentration c (mol/L)"] --> B["mmol of reagent"]
    B --> C["× 56.1 for KOH or × 126.9 for iodine: gives mg"]
    C --> D["÷ sample mass m (g)"]
    D --> E["AV, SV (mg KOH/g); IV converted to g/100 g"]
```

Acid value per ISO 660:2020:

$$AV = \frac{56.1 \cdot c \cdot V}{m}$$

where c is the KOH concentration (mol/L), V is the volume of KOH used (mL), and m is the sample mass (g) (ISO, 2020).

Saponification value per ISO 3657:

$$SV = \frac{(V_0 - V_1) \cdot c \cdot 56.1}{m}$$

where V₀ is the volume of HCl used to titrate the blank, V₁ is the volume used for the sample flask, and c is the HCl concentration (ISO, 2002). The difference V₀ − V₁ is the KOH consumed by the oil, expressed in mL of HCl.

Iodine value per ISO 3961:

$$IV = \frac{12.69 \cdot c \cdot (V_1 - V_2)}{m}$$

where c is the Na₂S₂O₃ concentration and V₁ and V₂ are the Na₂S₂O₃ volumes for the blank and sample flasks (ISO, 2018). The constant 12.69 is 126.9 mg per mmol of iodine atoms, divided by 10 to convert "mg per 1 g" into "g per 100 g".

<div class="callout callout-example">
<p class="callout-title">Worked example</p>

Weigh 2.000 g of oil and saponify it with 25.0 mL of 0.5 mol/L ethanolic KOH. The blank takes 24.90 mL of 0.500 mol/L HCl; the sample flask takes 11.25 mL. SV = (24.90 − 11.25) × 0.500 × 56.1 / 2.000 = 191.4 mg KOH/g, inside the 187–196 range for peanut oil. If you forget to divide by 2.000 g, the 382.9 you get is only the mg of KOH consumed.

</div>

The shortcut factors you often see are these constants multiplied by a specific concentration. The factor 5.61 equals 56.1 × 0.1 and only holds for 0.1 N KOH; with 0.02 N KOH, each mL contains 1.122 mg of KOH. The factor 28 equals 0.5 × 56.1 (rounded) for 0.5 N HCl. The factor 1.269 equals 12.69 × 0.1 for 0.1 N Na₂S₂O₃. With a shortcut factor you still have to divide by m. The correction factor f, if used, is the ratio of the actual concentration (found by restandardizing the solution) to the nominal concentration, and it is usually close to 1. It multiplies into the formula; it does not replace the concentration.

### 2.2. Standard procedures

**Table 2.** Key points of the three ISO methods

| | ISO 660:2020 (AV) | ISO 3657:2002 (SV) | ISO 3961:2018 (IV) |
|---|---|---|---|
| Sample size | 20 g (AV 0–1), 10 g (AV 1–4) | about 2 g (SV 170–200) | 0.25–0.32 g (IV about 100) |
| Reagent | 0.1 mol/L KOH | 25.0 mL of 0.5 mol/L KOH in ethanol | 25.00 mL Wijs reagent (ICl in acetic acid) |
| Solvent | neutralized just before use | ethanol from the reagent | cyclohexane + acetic acid |
| Conditions | hot-ethanol variant: endpoint stable ≥ 15 s | gentle boiling for 60 min under a reflux condenser | 1 hour in the dark (IV < 150) |
| Blank | neutralized solvent | run in parallel, same reagent | run in parallel, same reagent |
| Titrant | KOH | 0.5 mol/L HCl | Na₂S₂O₃ |

The sample size in all three methods is chosen on purpose. In ISO 3657, about 2 g of an oil with SV 170–200 neutralizes roughly half the KOH added. For peanut oil with SV 191.5, the difference V₀ − V₁ is then about 2 × 191.5 / (0.5 × 56.1) ≈ 13.7 mL, large enough that buret reading error becomes a small fraction of it. In ISO 3961, the sample size must leave 50–60% of the reagent in excess, so halogen stays in surplus throughout the reaction. In ISO 660, an oil with AV 0.5 needs only about 1.8 mL of 0.1 mol/L KOH for a 20 g sample.

A blank run in parallel goes through exactly the same steps as the sample flask. Any change in the reagent that is not caused by the oil is therefore subtracted out in V₀ − V₁, provided the two flasks really are identical apart from the oil.

## 3. A lab dataset: five groups, one bottle of peanut oil

### 3.1. Procedure and data

The data below come from a biochemistry lab session in which five student groups measured the same peanut oil sample with a shortened procedure. The biggest difference from ISO: samples were taken by drops, not weighed. Acid value: 15 drops of oil in 20 mL of 96% ethanol, warmed gently, phenolphthalein, titrated with 0.02 N KOH to a faint pink lasting 30 seconds. Saponification value: 10 drops of oil in the sample flask and 10 drops of water in the blank, 20 mL of ethanolic KOH in each, boiled in a water bath without a condenser, titrated with 0.5 N HCl. Iodine value: 5 drops of oil in the sample flask and 5 drops of water in the blank, 5 mL of ethanol and 5 mL of iodine solution in each, left in the dark for about 15 minutes, titrated with Na₂S₂O₃ against starch. Group 1 has no saponification data.

The dataset contains only titration volumes. It lacks sample masses, the actual concentrations of the solutions, correction factors and the buret graduation, and each group measured once. Every calculation below states the assumption standing in for the missing piece. Even so, the dataset resembles a small interlaboratory study (same sample, different people, different equipment), the kind of design ISO 3657 uses to estimate reproducibility (ISO, 2002).

### 3.2. Assumption about drop mass

A drop has no fixed mass. Under Tate's law, a drop leaves the tip once its weight exceeds the surface-tension force holding it around the circumference of the tip, so drop mass depends on surface tension, tip diameter, the angle at which the dropper is held and the dispensing rate (Sklubalová & Zatloukal, 2005, 2006). Even under controlled conditions with one type of plastic tip, the volume of water drops still has a coefficient of variation (CV) of about 3.3% (Sklubalová & Zatloukal, 2005).

No source has measured peanut oil drops from a lab pipette, so this article uses an illustrative assumption: drop volume 20–50 µL, density 0.912–0.920 g/mL. Then 15 drops weigh 0.27–0.69 g, 10 drops 0.18–0.46 g and 5 drops 0.09–0.23 g, a 2.5-fold spread between the ends of the range. Weighing 10 × 10 drops with the actual pipette type would replace this assumption with real numbers.

### 3.3. Analysis

Descriptive statistics are the mean, standard deviation (SD) and CV across groups (see [descriptive sample statistics](/en/blog/3-dac-trung-thong-ke-cua-mot-mau-va-uoc-luong-tham-so-cua-tong-the/)). Uncertainty is propagated following the Guide to the Expression of Uncertainty in Measurement (GUM) (Joint Committee for Guides in Metrology [JCGM], 2008) and the Eurachem/CITAC guide (Ellison & Williams, 2012). Because the formula divides by a quantity that varies widely (m), the article uses a 100,000-iteration Monte Carlo simulation: drop volume uniform on 20–50 µL, density uniform on 0.912–0.920 g/mL, and each titration volume taken as the difference of two buret readings with a rectangular error of ± 0.05 mL (half of a 0.1 mL graduation). The Python code is in the appendix.

## 4. Recalculated results

### 4.1. Acid value

**Table 3.** Recalculated acid value (0.02 N KOH; 15 drops assumed to weigh 0.27–0.69 g)

| Group | V KOH (mL) | KOH used (mg) | Estimated AV (mg KOH/g) |
|---|---|---|---|
| 1 | 0.9 | 1.01 | 1.5–3.7 |
| 2 | 0.7 | 0.79 | 1.1–2.9 |
| 3 | 0.5 | 0.56 | 0.8–2.1 |
| 4 | 0.7 | 0.79 | 1.1–2.9 |
| 5 | 0.5 | 0.56 | 0.8–2.1 |

The KOH used, V × 0.02 × 56.1, is only the numerator; dividing by the sample mass gives the acid value, here about 0.8–3.7 mg KOH/g. The volume takes only three values (0.5, 0.7 and 0.9 mL), 0.2 mL apart, so the spread between groups (CV about 25%) mostly reflects the buret's resolution. ISO 660 avoids this by using 10–20 g of sample.

The estimated range is above the 0.6 limit for refined oil and below the 4.0 limit for cold-pressed oil, but that is not enough for a conclusion: the oil type is unknown, the mass is only assumed, and the procedure does not record neutralizing the ethanol. ISO 660 requires the solvent to be neutralized just before use (ISO, 2020); skip that step and AV is biased upward.

### 4.2. Saponification value

**Table 4.** Recalculated saponification value (0.5 N HCl)

| Group | A, blank (mL) | B, sample (mL) | A − B (mL) | KOH used by oil (mg) | m needed if SV = 191.5 (g) | KOH equivalent in blank (N) |
|---|---|---|---|---|---|---|
| 2 | 14.8 | 11.8 | 3.0 | 84.2 | 0.44 | 0.37 |
| 3 | 19.0 | 17.5 | 1.5 | 42.1 | 0.22 | 0.48 |
| 4 | 27.5 | 24.5 | 3.0 | 84.2 | 0.44 | 0.69 |
| 5 | 29.5 | 25.5 | 4.0 | 112.2 | 0.59 | 0.74 |

If each flask is taken to hold exactly 0.5 g of oil, the SVs come out at 84, 168, 168 and 224 mg KOH/g (mean 161, SD 57.8, CV 36%), and none falls within 187–196. But 0.5 g is only an assumption. Ask the question the other way: if the oil has an SV of 191.5, 10 drops must weigh 0.22–0.59 g, or 22–59 mg per drop. The first three groups need drops within the assumed range; group 5 needs drops of about 64 µL, above the upper bound.

Monte Carlo gives 95% intervals for SV (Figure 1): about 186–443 for groups 2 and 4, about 92–222 for group 3, and about 248–590 mg KOH/g for group 5. The first three groups touch the 187–196 band, so the data cannot rule out an oil with a normal SV; but the probability of landing inside the band is only 4–7%, so they cannot confirm it either. Group 5 does not reach the band, which calls for a source of error beyond drop mass.

![95% intervals of the saponification value from the Monte Carlo simulation (bars), medians (white dots) and the value obtained if 10 drops weigh 0.5 g (diamonds)](/vault-assets/bv-06-cac-chi-so-cua-lipid-1-en-42bc8803.webp)
*Figure 1. 95% intervals of the saponification value from the Monte Carlo simulation (bars), medians (white dots) and the value obtained if 10 drops weigh 0.5 g (diamonds). Orange band: 187–196 mg KOH/g per Codex (1999). Assumes 20–50 µL drops and ± 0.05 mL buret reading error.*

That source may be the blank. All four groups used "20 mL of ethanolic KOH", yet the HCl needed for the blank ranges from 14.8 to 29.5 mL, equivalent to 0.37–0.74 N KOH if the HCl volume and concentration are correct. The blank contains no oil, so this 14.7 mL spread comes entirely from the reagent and its handling. Each group subtracts its own blank, so differences between groups do not by themselves distort SV. Inconsistent handling, though (a graduated cylinder instead of a pipette, two flasks heated differently), can also create a difference between the two flasks within one group. With KOH at about 0.7 N, a 0.3 mL difference in reagent between the flasks already shifts A − B by about 0.4 mL of HCl, which is 10% of a 4 mL difference.

The groups' A − B differences are only 1.5–4 mL, 3–9 times smaller than the 13.7 mL of the ISO method. The difference of two independent titrations, each with uncertainty u, has uncertainty u√2, so the relative error grows as the difference shrinks (Figure 2). With u = 0.05 mL, the relative error is 4.7% at a 1.5 mL difference and 0.5% at 13.7 mL; with u = 0.3 mL (once reagent dispensing and endpoint detection are included), the two figures are 28% and 3%.

![Relative error of the difference A − B as a function of its size, for three levels of uncertainty per titration](/vault-assets/bv-06-cac-chi-so-cua-lipid-2-en-be1b40f0.webp)
*Figure 2. Relative error of the difference A − B as a function of its size, for three levels of uncertainty per titration. Gray band: the groups' differences (1.5–4 mL). Dashed line: about 13.7 mL with a 2 g sample per ISO 3657.*

For comparison, the interlaboratory study in ISO 3657:2002 on rapeseed oil (mean SV 190.2) reports a repeatability SD of 0.7 and a reproducibility SD of 1.8 mg KOH/g (ISO, 2002), a reproducibility CV of about 1%. If the sample mass were known exactly, buret reading error alone would give SV a CV of 1.4–3.8% (from the simulation).

### 4.3. Iodine value

All five groups have the same 0.2 mL Na₂S₂O₃ difference between blank and sample; the blank takes 0.6–0.8 mL. Assuming 0.1 N Na₂S₂O₃, the blank contains 7.6–10.2 mg of iodine and the oil takes up 0.2 × 0.1 × 126.9 = 2.5 mg, or 25–33% of what was added. This percentage is a ratio of two volumes, so it does not depend on the assumed concentration.

If the oil has an IV of 86–107 and 5 drops weigh 0.09–0.23 g, the halogen required is about 78–246 mg, roughly 8–32 times the iodine in the flask (Figure 3). The oil should have consumed all of the iodine. In practice it took up only a quarter to a third, and iodine was still left over. So the problem is not just too little reagent: in 15 minutes, under these conditions, the reaction does not go to completion. Dividing 2.5 mg by the assumed mass gives an apparent IV of only 1.1–2.8, 30–100 times lower than the reference value.

![Iodine in the blank, iodine taken up by the oil, and the halogen required if IV is 86–107 (log scale](/vault-assets/bv-06-cac-chi-so-cua-lipid-3-en-67e960f5.webp)
*Figure 3. Iodine in the blank, iodine taken up by the oil, and the halogen required if IV is 86–107 (log scale; the light portion extends to the upper bound). Assumes 0.1 N Na₂S₂O₃ and 20–50 µL drops.*

Identical results across five groups are not good repeatability: 0.2 mL is just two graduations, and the measurement has hit its resolution limit. The difference has one significant figure, so any result calculated from it should also carry only one significant figure.

### 4.4. Summary of error sources

**Table 5.** Error sources in the dataset, ranked by estimated size

| Source | Direction | Estimated size | Remedy |
|---|---|---|---|
| Sample mass missing from the formula | wrong units | not comparable with reference | check mg/g units |
| Iodine measurement not by Wijs | IV far too low | apparent IV 1–3 instead of 86–107 | follow ISO 3961 |
| Unknown drop mass | both ways | mass varies up to 2.5-fold | weigh the sample |
| Reagent handling, blank | both ways | blank equivalent to 0.37–0.74 N | pipette, same bottle |
| Small A − B difference | both ways | 2–28% depending on u | difference ≥ 10 mL |
| Buret reading | both ways | CV 1.4–3.8% for SV | larger titration volumes |
| Incomplete saponification | SV low | not quantified | reflux for 60 min |
| Ethanol not neutralized | AV high | not quantified | neutralize the solvent |

## 5. Discussion

### 5.1. Sample mass and the reflux condenser

Two causes are commonly offered for data like these: sampling by drops and the missing reflux condenser. The first points the right way: on its own it can spread SV from below 100 to above 400 mg KOH/g. The second needs to be stated more precisely. KOH is not volatile, so ethanol evaporating from an open flask does not remove KOH and, in principle, does not directly change the HCl needed for the titration. In ISO 3657, the reflux keeps the solution at a steady gentle boil for 60 minutes so that saponification is complete, and so that the sample and blank flasks experience the same conditions (ISO, 2002). Incomplete saponification lowers SV: it may contribute to group 3's low value, but it cannot explain group 5's high value. A paired experiment (the same weighed sample, one flask with reflux and one without) would separate the two factors; until those data exist, this remains an inference.

### 5.2. Inconsistent blanks

A twofold spread in blanks between groups has several explanations worth checking: reagent from different bottles or batches, measuring 20 mL with a graduated cylinder, or a blank flask heated or left open longer. Absorbed CO₂ converts some OH⁻ into CO₃²⁻; with phenolphthalein, carbonate is usually titrated only to HCO₃⁻, which can reduce the HCl needed. ISO 3657 uses the same 25.0 mL of reagent, delivered by pipette, for two flasks run in parallel (ISO, 2002), precisely to eliminate that group of causes, in line with the test-process controls in ISO/IEC 17025.

### 5.3. Why the iodine value needs Wijs reagent

The shortened iodine test differs from ISO 3961 in four ways: iodine instead of ICl in acetic acid; ethanol instead of cyclohexane + acetic acid, the mixture used to dissolve the fat completely; 15 minutes instead of 1 hour in the dark; and about 10 mg of iodine, whereas ISO sets the sample size so that 50–60% of the reagent remains in excess (ISO, 2018). The ICl reagent is named after J. J. A. Wijs, who published on determining the iodine value in *The Analyst* in 1900 (Wijs, 1900); CODEX-STAN 210-1999 cites the Wijs method for vegetable oils (Codex Alimentarius Commission, 1999). A titration method that does without Wijs solution also exists (Shimamoto et al., 2016), but it should be validated against an oil of known IV before use. If you keep the shortened procedure, call the result a qualitative test for double bonds, not an iodine value.

### 5.4. Theoretical values from fatty acid composition

Gopinath et al. (2009) modeled SV and IV from fatty acid composition, and ISO 3961:2018 also has an annex for calculating IV from a composition measured by gas chromatography (ISO, 2018). Here the calculation works from stoichiometry: the mean molar mass of the fatty acids, then the molar mass of the TAG (glycerol plus three fatty acids minus three water molecules). SV = 3 × 56.1 × 1000 / M_TAG; IV = mean number of double bonds per TAG × 253.8 × 100 / M_TAG. The calculation treats the oil as pure TAG.

Table 6 uses three illustrative compositions, each within the Codex range for every fatty acid (C18:1 35.0–69%, C18:2 12.0–43.0%, and so on) (Codex Alimentarius Commission, 1999), differing in their oleic/linoleic (O/L) ratio. Conventional peanut varieties have an O/L of about 1.5–2.0, and high-oleic varieties 9 or more (Davis et al., 2016).

**Table 6.** SV and IV calculated from fatty acid composition (illustrative compositions within the Codex ranges)

| Composition | C18:1 / C18:2 (%) | O/L | SV (mg KOH/g) | IV (g/100 g) |
|---|---|---|---|---|
| Mid-range | 52.0 / 27.5 | 1.9 | 190.4 | 92.9 |
| Low O/L | 40.0 / 39.5 | 1.0 | 190.6 | 103.3 |
| High O/L | 66.0 / 15.5 | 4.3 | 189.9 | 84.2 |

When O/L rises from 1.0 to 4.3, SV moves by only 0.7 units while IV moves by 19. Oleic (282.46 g/mol) and linoleic (280.45 g/mol) acids weigh almost the same, so SV is nearly insensitive to composition; linoleic acid has twice as many double bonds, so IV is very sensitive. As Knothe (2002) observed, IV does not tell you the composition. The high-O/L composition gives an IV of 84.2, below the Codex 1999 lower bound of 86, so oil from high-oleic varieties can fall outside that range. For this dataset, what matters is that the SV of peanut oil always sits around 190, so values like 84 or 224 come from the measurement, not from the oil.

### 5.5. Limits of the analysis

With four groups and one measurement each, there is no way to test statistically the gap between a CV of 36% and 1%, or to separate within-group from between-group error. Every estimated range depends on the assumptions of 20–50 µL drops and 0.1 N Na₂S₂O₃; the simulation reflects only the assumptions fed into it and cannot stand in for measurements.

### 5.6. A practical improved procedure

Most of the improvements need only an analytical balance and pipettes, two tools a biochemistry teaching lab usually has (Table 7).

**Table 7.** Shortened procedure and proposed improved procedure

| Step | Shortened procedure | Proposed improvement |
|---|---|---|
| Sampling | by drops | weigh by difference on an analytical balance |
| Saponification sample | 10 drops | 1–2 g, so that A − B ≥ 10 mL with 0.5 N HCl |
| KOH reagent | 20 mL, tool not recorded | pipette, same bottle for every flask |
| Heating | water bath, open | under a reflux condenser, 60 min |
| Acid value | 15 drops, ethanol not neutralized | at least 5 g with 0.02 N KOH; neutralize the ethanol first |
| Iodine value | I₂ in ethanol, 15 min | Wijs if available; otherwise report as a qualitative test |
| Reporting | a single number | result, sample mass, sensible significant figures, assumptions |

Where "at least 5 g" comes from: an oil with AV 0.5 needs 0.5 / 1.122 ≈ 0.45 mL of 0.02 N KOH per gram, so 5 g needs about 2.2 mL, and one 0.1 mL graduation is then only about 5% of the result.

## 6. Conclusion

Why did five groups measuring the same bottle of oil get five different results? Most of the answer lies in the measurement, not the oil. An index only means something when it is divided by a weighed sample mass; without that step, the number is an amount of reagent and cannot be compared with the 187–196 range. With drop sampling and titration differences of only 1.5–4 mL, the unknown sample mass and reagent handling are enough to explain most of the spread. And an iodine test without Wijs reagent, without enough reagent and without enough time does not measure the iodine value.

If you are about to redo this lab, three changes make the biggest difference: weigh the sample on an analytical balance; choose a sample size that gives a titration difference of 10 mL or more; and report the sample mass, the assumptions and the uncertainty alongside the result. This analysis is still limited by a small n and by assumptions not yet replaced with measurements. The same kinds of problems (buret resolution, iodine concentration) come up again in the iodometric titration of vitamin C covered in the article on [vitamin assays](/en/blog/vitamin-nhan-biet-vitamin-d-b2-va-dinh-luong-vitamin-c/).

## Frequently asked questions

**What is the saponification value of peanut oil?** According to Codex STAN 210-1999, 187–196 mg KOH/g for crude peanut oil; the iodine value is 86–107 (Codex Alimentarius Commission, 1999).

**Where does the factor 5.61 in the acid value formula come from?** It is 56.1 (the molar mass of KOH) times 0.1 (a KOH concentration of 0.1 N). With a different KOH concentration, change the factor, and always divide by the sample mass in grams.

**What acid value means the oil is still good?** The Codex annex sets voluntary limits of 0.6 mg KOH/g for refined oil and 4.0 mg KOH/g for cold-pressed or virgin oil.

**Can the iodine value be calculated without a titration?** Yes: from a fatty acid composition measured by gas chromatography (ISO 3961:2018, annex), as in the example in section 5.4.

## Appendix: Python code

The code runs with Python 3, numpy and pandas: a Monte Carlo simulation of SV, then SV and IV calculated from fatty acid composition.

```python
import numpy as np
import pandas as pd

KOH = 56.106                       # g/mol
rng = np.random.default_rng(2026)
N = 100_000                        # number of Monte Carlo iterations

# Saponification titration data (mL of 0.5 N HCl)
sap = pd.DataFrame({"group": [2, 3, 4, 5],
                    "A": [14.8, 19.0, 27.5, 29.5],   # blank flask
                    "B": [11.8, 17.5, 24.5, 25.5]})  # flask with oil

def read_err(n):
    # each volume = difference of two buret readings, each with uniform error ±0.05 mL
    return rng.uniform(-0.05, 0.05, n) - rng.uniform(-0.05, 0.05, n)

rows = []
for r in sap.itertuples():
    vol = rng.uniform(0.020, 0.050, N)        # volume of one drop (mL), assumed
    rho = rng.uniform(0.912, 0.920, N)        # peanut oil density (g/mL)
    m = 10 * vol * rho                        # mass of 10 drops (g)
    diff = (r.A + read_err(N)) - (r.B + read_err(N))
    sv = diff * 0.5 * KOH / m                 # mg KOH/g
    lo, med, hi = np.percentile(sv, [2.5, 50, 97.5])
    p_ref = np.mean((sv >= 187) & (sv <= 196))
    rows.append((r.group, round(lo), round(med), round(hi), round(100 * p_ref, 1)))
print(pd.DataFrame(rows, columns=["group", "p2.5", "median", "p97.5", "%_in_187_196"]))

# Theoretical SV and IV from fatty acid composition (% by mass)
fa = pd.DataFrame({
    "M":  [256.43, 284.48, 282.46, 280.45, 312.54, 310.52, 340.59, 368.64],
    "db": [0, 0, 1, 2, 0, 1, 0, 0],               # number of double bonds
    "w":  [11.0, 2.75, 52.0, 27.5, 1.5, 1.2, 3.0, 1.5],
}, index=["16:0", "18:0", "18:1", "18:2", "20:0", "20:1", "22:0", "24:0"])
n = fa.w / fa.w.sum() / fa.M                       # mol of fatty acid per 1 g
M_fa = 1 / n.sum()                                 # mole-weighted mean M
db = (n * fa.db).sum() * M_fa                      # mean double bonds per fatty acid
M_tag = 3 * M_fa + 92.094 - 3 * 18.015             # glycerol + 3 FA − 3 H2O
print(f"SV = {3 * KOH * 1000 / M_tag:.1f} mg KOH/g")
print(f"IV = {3 * db * 253.81 * 100 / M_tag:.1f} g I2/100 g")
```

Output: the probability that SV falls within 187–196 is 7.3% (group 2), 3.7% (group 3), 7.2% (group 4) and 0% (group 5); the mid-range composition gives an SV of 190.4 and an IV of 92.9. Once you have measured drop masses, replace the `vol` line.

## References

Codex Alimentarius Commission. (1999). *Codex standard for named vegetable oils* (CODEX-STAN 210-1999). In *Codex Alimentarius, Volume 8: Fats, oils and related products* (2nd ed., revised 2001). FAO/WHO. https://www.fao.org/4/y2774e/y2774e04.htm

Davis, J. P., Price, K. M., Dean, L. L., Sweigart, D. S., Cottonaro, J. M., & Sanders, T. H. (2016). Peanut oil stability and physical properties across a range of industrially relevant oleic acid/linoleic acid ratios. *Peanut Science, 43*(1), 1–11. https://doi.org/10.3146/0095-3679-43.1.1

Ellison, S. L. R., & Williams, A. (Eds.). (2012). *Eurachem/CITAC guide: Quantifying uncertainty in analytical measurement* (3rd ed.). Eurachem. https://www.eurachem.org/index.php/publications/guides/quam

Gopinath, A., Puhan, S., & Nagarajan, G. (2009). Theoretical modeling of iodine value and saponification value of biodiesel fuels from their fatty acid composition. *Renewable Energy, 34*(7), 1806–1811. https://doi.org/10.1016/j.renene.2008.11.023

Hệ Thống Pháp Luật. (n.d.). *Tiêu chuẩn quốc gia TCVN 7597:2018 về dầu thực vật* [National standard TCVN 7597:2018 on vegetable oils]. https://hethongphapluat.com/tieu-chuan-quoc-gia-tcvn-7597-2018-ve-dau-thuc-vat.html

International Organization for Standardization. (2002). *Animal and vegetable fats and oils — Determination of saponification value* (ISO 3657:2002). https://standards.iteh.ai/catalog/standards/iso/c221b6b1-69c0-4273-94db-66ca44cae7b1/iso-3657-2002

International Organization for Standardization. (2018). *Animal and vegetable fats and oils — Determination of iodine value* (ISO 3961:2018). https://standards.iteh.ai/catalog/standards/iso/83058896-50e2-4ff1-93fe-9867c899a710/iso-3961-2018

International Organization for Standardization. (2020). *Animal and vegetable fats and oils — Determination of acid value and acidity* (ISO 660:2020). https://cdn.standards.iteh.ai/samples/75594/90e8488f0492461cb04d4ac36a77297e/ISO-660-2020.pdf

Joint Committee for Guides in Metrology. (2008). *Evaluation of measurement data — Guide to the expression of uncertainty in measurement* (JCGM 100:2008). BIPM. https://doi.org/10.59161/JCGM100-2008E

Knothe, G. (2002). Structure indices in FA chemistry. How relevant is the iodine value? *Journal of the American Oil Chemists' Society, 79*(9), 847–854. https://doi.org/10.1007/s11746-002-0569-4

Shimamoto, G. G., Aricetti, J. A., & Tubino, M. (2016). A simple, fast, and green titrimetric method for the determination of the iodine value of vegetable oils without Wijs solution (ICl). *Food Analytical Methods, 9*(9), 2479–2483. https://doi.org/10.1007/s12161-016-0401-1

Sklubalová, Z., & Zatloukal, Z. (2005). Systematic study of factors affecting eye drop size and dosing variability. *Die Pharmazie, 60*(12), 917–921. https://pubmed.ncbi.nlm.nih.gov/16398268/

Sklubalová, Z., & Zatloukal, Z. (2006). Study of eye drops dispensing and dose variability by using plastic dropper tips. *Drug Development and Industrial Pharmacy, 32*(2), 197–205. https://doi.org/10.1080/03639040500466130

Wijs, J. J. A. (1900). On the determination of the iodine value. *The Analyst, 25*, 31. https://doi.org/10.1039/an900250031c
