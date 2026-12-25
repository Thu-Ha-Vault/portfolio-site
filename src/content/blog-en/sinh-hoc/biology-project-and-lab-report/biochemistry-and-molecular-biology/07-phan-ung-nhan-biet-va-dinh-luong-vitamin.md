---
title: >-
  Measuring Vitamin C in Dill by Iodine Titration: A Recalculation and
  Comparison
type: article
tags:
  - article
  - biology
  - biochemistry
  - vitamin-c
  - analytical-chemistry
section: Sinh học
folder: Sinh học / Biology Project and Lab Report / Biochemistry and Molecular Biology
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Sinh học/BV - 07 - Phản ứng nhận biết và
  định lượng vitamin (EN).md
url: /en/blog/vitamin-nhan-biet-vitamin-d-b2-va-dinh-luong-vitamin-c/
topic: biology
updated: '2026-12-26'
date: '2026-12-26'
status: draft
order: 7
lang: en
translationUrl: /blog/vitamin-nhan-biet-vitamin-d-b2-va-dinh-luong-vitamin-c/
translationTitle: 'Định lượng vitamin C trong thìa là bằng chuẩn độ iodine: tính lại và đối chiếu'
description: >-
  The iodine titration formula for vitamin C, the 0.88 mg/mL constant, dill
  results versus USDA data, error sources, and riboflavin and vitamin D tests.
isIndex: false
---
Iodine titration measures ascorbic acid (vitamin C) through one simple reaction: ascorbic acid gives two electrons to I₂, and once the ascorbate is used up, the excess iodine meets the starch indicator and turns blue. With 0.01 N I₂, each milliliter corresponds to 0.88 mg of ascorbic acid. If you extract 5 g of sample into 50 mL and titrate 20 mL, the content in mg/100 g is exactly 44 times the milliliters of iodine consumed. In one teaching-lab data set from five groups, dill leaves came out at 101–185 mg/100 g, 1.2–2.2 times the 85 mg/100 g that USDA FoodData Central lists for fresh dill, while the stem gave only about 40 mg/100 g. If you are writing up a vitamin lab, this article walks through how the formula is built, how to compare results with reference data, why the data cannot yet show that old leaves hold more vitamin C than young ones, and how to read the two qualitative tests that usually come with it, for riboflavin and vitamin D.

<div class="callout callout-summary">
<p class="callout-title">Quick summary</p>

- 1 mL of 0.01 N I₂ corresponds to about 0.88 mg of ascorbic acid (M = 176.12 g/mol, two electrons per molecule).
- With a 5 g sample, 50 mL of extract and 20 mL titrated: X (mg/100 g) = 44 × V (mL).
- Dill leaves 101–185 mg/100 g, stem 40 mg/100 g; USDA lists 85 mg/100 g for fresh dill.
- The two young-leaf samples differ 1.74-fold, so old and young leaves cannot be told apart. Stem being lower than leaf is the firmer conclusion.
- Iodine titration counts every substance in the extract that can reduce iodine, not only ascorbic acid; HPLC is more selective.

</div>

## 1. How iodine titration measures vitamin C

### 1.1. Ascorbic acid: a two-electron reductant

Ascorbic acid (C₆H₈O₆) is oxidized through the monodehydroascorbate radical to dehydroascorbic acid (DHA). Its biological roles all come from this ability to donate electrons: it quenches free radicals, and it reduces iron to Fe²⁺ to keep the active site of 2-oxoglutarate-dependent dioxygenases (2-ODDs) working (Smirnoff, 2018). Plants and photosynthetic protists also have a family of ascorbate peroxidases (APX). These enzymes use ascorbate to remove the H₂O₂ produced by the photosynthetic electron transport chain and by photorespiration. Humans and several other animal groups, primates among them, cannot make ascorbate because they no longer have a working gulonolactone oxidase, so vitamin C has to come from food (Smirnoff, 2018).

The amount of vitamin C in fruits and vegetables varies a lot. Lee and Kader (2000) reviewed the factors involved: cultivar, climate and growing practices before harvest, maturity, harvesting method, and postharvest handling. The higher the light intensity during the growing season, the more vitamin C the tissue holds. Heavy nitrogen fertilization tends to lower vitamin C. Produce that loses water after harvest loses vitamin C quickly, and leafy vegetables show this most.

### 1.2. The titration reaction and the starch indicator

In acid solution, ascorbic acid reduces I₂ to I⁻:

$$\mathrm{C_6H_8O_6 + I_2 \rightarrow C_6H_6O_6 + 2\,I^- + 2\,H^+}$$

As long as the flask still contains ascorbate, every drop of iodine is reduced at once and the color does not change. When the ascorbate runs out, excess I₂ (present as I₃⁻ in a solution containing I⁻) slips into the amylose helix of the starch and forms a blue complex. That is the endpoint. The color mechanism of the iodine–amylose complex is covered in the article on [qualitative tests for polysaccharides](/en/blog/cac-phan-ung-dinh-tinh-polysaccharide/). The acid medium also protects the sample, because ascorbate becomes less stable as pH rises (Nováková et al., 2008).

```mermaid
flowchart TB
    A["5 g dill sample + 5% HCl"] --> B["Grind, make up to 50 mL, filter"]
    B --> C["Take 20 mL filtrate + 10 drops 1% starch"]
    C --> D["Add I₂ from buret: ascorbate + I₂ → DHA + 2 I⁻"]
    D --> E{"Ascorbate left?"}
    E -- "yes" --> D
    E -- "no" --> F["Excess I₂ + amylose → blue: record V"]
```

### 1.3. The 0.00088 constant and the formula for X

The formula used in the procedure is:

$$X(\%) = \frac{V \cdot V_1 \cdot 0.00088 \cdot 100}{V_2 \cdot a}$$

where V is the volume of 0.01 N I₂ consumed (mL), V₁ is the total extract volume (50 mL), V₂ is the volume titrated (20 mL), and a is the sample mass (5 g).

The constant 0.00088 follows from the molar mass. Ascorbic acid has M = 176.12 g/mol (National Center for Biotechnology Information [NCBI], n.d.). Each molecule gives up 2 electrons, so its gram equivalent is 176.12 / 2 = 88.06 g. A 0.01 N solution holds 0.01 equivalents per liter, or 0.01 milliequivalents per milliliter. That corresponds to 0.8806 mg of ascorbic acid, rounded to 0.00088 g/mL.

<div class="callout callout-example">
<p class="callout-title">From the formula to "44 × V"</p>

The sample actually in the titration flask is 5 g × 20/50 = 2 g. Substituting V₁ = 50, V₂ = 20, a = 5: X(%) = V × 50 × 0.00088 × 100 / (20 × 5) = 0.044 × V. Converting to mg/100 g (multiply by 1000): X = 44 × V. A titration that uses 3 mL of iodine means 132 mg of ascorbic acid per 100 g of fresh sample.

</div>

<div class="callout callout-warning">
<p class="callout-title">Mixing up N and M</p>

I₂ takes 2 electrons (I₂ + 2e⁻ → 2 I⁻), so a 0.01 N solution is only 0.005 M. If you prepare 0.01 M I₂ (that is, 0.02 N) and still use the 0.00088 constant, the result comes out half as large as it should; the correct constant for that solution is 0.00176 g/mL.

</div>

The constant holds only if the iodine really is 0.01 N. A more dilute solution takes more milliliters for the same amount of ascorbate, and X is inflated by exactly that ratio. I₂ is volatile, so iodine solutions used for quantitative work are usually restandardized before each use.

## 2. The data set and how it was reanalyzed

### 2.1. Procedure

The data come from a biochemistry teaching lab in which five student groups measured vitamin C in three parts of the dill plant (*Anethum graveolens*, family Apiaceae): two groups measured young leaves, two measured old leaves, and one measured stem. Each group ground 5 g of sample with 5 mL of 5% HCl, added distilled water, made the volume up to 50 mL, filtered it, took 20 mL of filtrate, added 10 drops of 1% starch solution, and titrated with iodine until the blue color appeared. Each group titrated once.

The same session included two qualitative tests. The vitamin D test used 4 drops of fish oil, 1 mL of chloroform and 3 drops of aniline, shaken and then boiled for 30 seconds. The riboflavin test used 1 mL of 0.015% riboflavin (kept in a dark bottle), 10 drops of concentrated HCl and a zinc pellet, with the color watched over time.

### 2.2. Missing information

The data set records only iodine volumes. It lacks the restandardized concentration of the iodine solution (0.01 N is simply an assumption built into the constant), the buret graduation, the time from grinding to titration, the actual mass of the stem sample (this article assumes 5 g, as for the leaves), blanks and replicates. There are no recorded criteria for "young" and "old" leaves either, and the cultivar, source and age of the dill bunch are unknown. Every calculation below is therefore conditional: it holds if the assumptions hold.

### 2.3. Reference data

USDA FoodData Central, SR Legacy data set, entry "Dill weed, fresh" (FDC ID 172233) lists 85.0 mg of vitamin C and 85.95 g of water per 100 g of fresh dill (U.S. Department of Agriculture, Agricultural Research Service [USDA ARS], n.d.). This is an average for one food, not a level every bunch of dill has to reach. Deviating from it does not prove a measurement wrong.

The second source is dill grown as a microgreen: about 151 mg of total ascorbic acid per 100 g fresh weight, extracted with 6% TCA, n = 3, measured with the spectrophotometric method of Kampfenkel and colleagues (Giordano et al., 2022; Kampfenkel et al., 1995). Microgreens are seedlings a few weeks old, unlike market dill, and this method also measures DHA. The two sources give a reference range, not one "correct" number.

### 2.4. Reanalysis

The reanalysis has four steps. Step one: recalculate X and convert it to mg/100 g for all five groups (code in the appendix). Step two: compute the expected volume. If the sample held exactly 85 mg/100 g, the 2 g in the flask would contain 1.7 mg of ascorbic acid and need 1.7 / 0.88 = 1.93 mL of 0.01 N I₂. Step three: estimate the buret reading error, assuming ± 0.05 mL per reading (half of a 0.1 mL graduation) and two readings per titration; the approach mirrors the error propagation in the article on [lipid indices](/en/blog/xac-dinh-mot-so-chi-so-cua-lipid/). Step four: compare plant parts with a dot plot and value ranges, without p-values. With n = 2 per leaf type, a t-test has almost no statistical power (see [sample statistics and parameter estimation](/en/blog/3-dac-trung-thong-ke-cua-mot-mau-va-uoc-luong-tham-so-cua-tong-the/)).

The results are judged against the familiar criteria for a biochemical measurement: precision, accuracy, detection limit, and analytical specificity, meaning the extent to which a method responds only to the analyte (Hofmann & Clokie, 2018).

## 3. Results

### 3.1. Recalculated vitamin C

**Table 1.** Vitamin C recalculated from iodine volume (assuming 0.01 N I₂ and a 5 g sample)

| Group | Plant part | V (mL) | X (%) | mg/100 g fresh | Relative to USDA (85) |
|---|---|---|---|---|---|
| 1 | Young leaf | 4.0 | 0.1760 | 176.0 | 2.07× |
| 2 | Old leaf | 4.2 | 0.1848 | 184.8 | 2.17× |
| 3 | Young leaf | 2.3 | 0.1012 | 101.2 | 1.19× |
| 4 | Old leaf | 3.8 | 0.1672 | 167.2 | 1.97× |
| 5 | Stem | 0.9 | 0.0396 | 39.6 | 0.47× |

The four leaf samples took 2.3–4.2 mL of iodine, more than the expected 1.93 mL. Converted to content, the leaves fall between 101 and 185 mg/100 g, 1.19–2.17 times the USDA value and clustered around the roughly 151 mg/100 g reported for dill microgreens (Figure 1). The stem reached only 0.47 times the USDA value.

![Ascorbic acid content calculated from iodine titration, by plant part](/vault-assets/bv-07-phan-ung-nhan-biet-va-inh-luong-vitam-1-en-f054359c.webp)
*Figure 1. Ascorbic acid content calculated from iodine titration, by plant part. Dashed line: USDA FDC value for fresh dill (85 mg/100 g); blue band: dill microgreens at about 151 mg/100 g, measured by a different method (Giordano et al., 2022).*

### 3.2. Between-group variation and buret reading error

The two old-leaf samples gave 167.2 and 184.8 mg/100 g, a 10% difference. The two young-leaf samples gave 101.2 and 176.0, a 1.74-fold difference. The old-leaf mean is 176.0 and the young-leaf mean is 138.6. But the young-leaf range covers the old-leaf range: the spread within the young-leaf pair is larger than the gap between the two means.

Buret reading error cannot account for that gap. At ± 0.05 mL per reading, the worst-case error of one titration is ± 0.1 mL; if reading error is treated as a rectangular distribution, the standard uncertainty is 0.041 mL. As a percentage, the worst-case error is 2.4% at V = 4.2 mL, 4.3% at 2.3 mL and 11% at 0.9 mL (Figure 2). The 1.7 mL gap between the two young-leaf samples is 17 times the worst-case error. The difference must come from the samples or the technique (waiting time, how the endpoint was judged), not from reading the scale.

![Relative buret reading error versus titrant volume, assuming ± 0.05 mL per reading](/vault-assets/bv-07-phan-ung-nhan-biet-va-inh-luong-vitam-2-en-8fe2c657.webp)
*Figure 2. Relative buret reading error versus titrant volume, assuming ± 0.05 mL per reading. Red dots: the five titrations.*

Figure 2 also shows that the stem sample sits on the steep part of the curve. At 39.6 mg/100 g, increasing the stem sample to 15 g (keeping 50 mL of extract and 20 mL titrated) would give V of about 2.7 mL and cut the worst-case error to about 3.7%.

A back-calculation shows how sensitive the result is to iodine concentration. For the leaf samples to match exactly 85 mg/100 g, the iodine would need a true concentration of about 0.0046–0.0084 N, which is 16–54% more dilute than labeled. This does not prove the iodine was dilute. It only shows that a concentration error of that size would be enough to explain the entire gap from USDA.

### 3.3. Riboflavin with Zn/HCl

When a zinc pellet is dropped into riboflavin acidified with concentrated HCl, H₂ bubbles up around the zinc. The color changes over time: yellow at first, pale green after about 15 seconds, pale pink after about 1 minute, nearly colorless after about 2 minutes. Left to stand for a while, the solution turns yellow again. These are visual observations without spectrophotometry, so the color names are descriptive only.

### 3.4. Vitamin D with aniline

After heating, the liquid at the bottom of the tube was reddish brown. The test had no controls: no tube of vitamin D–free vegetable oil, and no tube of chloroform and aniline without oil.

## 4. Discussion

### 4.1. Why the leaves came out higher than USDA

Table 2 sorts the candidate causes by the direction in which they push X. Some push it up and some pull it down, so a result that looks reasonable can still be the sum of two errors in opposite directions.

**Table 2.** Sources of bias and their direction

| Source | Effect on X | How to check |
|---|---|---|
| Biological variation: cultivar, light, season, maturity, storage (Lee & Kader, 2000) | up or down | sample several bunches; record source and date |
| Iodine more dilute than 0.01 N | up | restandardize iodine against standard Na₂S₂O₃ or pure ascorbic acid |
| Other reductants in the extract (polyphenols) | up | split the filtrate, destroy ascorbate in one portion and titrate again |
| Endpoint hard to see against a green background | up (overtitration) | spike-recovery titration; potentiometric endpoint |
| Ascorbate oxidized during grinding and filtering | down | titrate immediately; keep cold; acidify |
| Titration does not measure DHA | down relative to "total ascorbic acid" | reduce DHA before measuring, or use HPLC |

Biological variation is a reasonable explanation but an untested one: dill sold at a Vietnamese market may differ from the USDA samples in cultivar, light, nitrogen fertilization and time from field to lab bench (Lee & Kader, 2000). Iodine concentration is the easiest suspect to check; as the calculation in section 3.2 shows, a single restandardization during the session is enough to rule it in or out.

Other reductants raise a question of specificity. Nováková et al. (2008) note that HPLC is preferred because it is more selective than spectrophotometric, titrimetric or enzymatic methods. Dill extract is rich in polyphenols; among 18 compounds quantified by HPLC, chlorogenic acid was the most abundant at 22526.51 μg/mL (Mashraqi, 2023). If these compounds reduce iodine under titration conditions, X goes up. No source yet quantifies this interference, and the extraction solvent in that study differs from 5% HCl, so this remains a hypothesis.

The endpoint is also suspect. The blue of the iodine–starch complex has to be picked out against the green of chlorophyll in a cloudy filtrate, so the person titrating may wait for a deeper color than needed. This is an inference from the technique, without measured support. A simple check is to add a known amount of ascorbic acid to part of the filtrate and see how much of it is recovered.

In the other direction, ascorbate and DHA are unstable in aqueous solution. Light, heat, rising pH, O₂ and metal ions all speed their breakdown (Nováková et al., 2008). HPLC procedures therefore usually freeze and acidify samples right away (Spínola et al., 2014). The 5% HCl lowers pH and slows oxidation, but no source was found that compares it directly with metaphosphoric acid or TCA. Titration also measures only the reduced form, while "total ascorbic acid" may include DHA, so the two numbers are not necessarily the same quantity.

### 4.2. Iodine, DCPIP and HPLC

**Table 3.** Comparison of three method families

| | Iodine titration | DCPIP titration | HPLC |
|---|---|---|---|
| Principle | I₂ oxidizes ascorbate; starch signals excess I₂ | ascorbate reduces the dye 2,6-dichloroindophenol to colorless; excess dye is pink in acid | separates ascorbate from other compounds on a column; UV or electrochemical detection |
| Measures DHA | no | no | yes, after a DHA reduction step |
| Selectivity | low: anything that reduces iodine is counted | low: still a redox reaction | high (Nováková et al., 2008) |
| Colored samples | endpoint hard to see | endpoint hard to see | no visual endpoint needed |

DCPIP titration is the official AOAC method 967.21 for juices (Nielsen, 2017), and it also relies on color. Spínola et al. (2013) compared UHPLC-PDA directly with iodometric titration on fruits and vegetables from Madeira Island. Both measured L-ascorbic acid, but UHPLC was preferred for its selectivity, speed and accuracy. The same study found that the extracts were stable for at least 24 hours at 4 °C and for 4 weeks when stored at −80 °C. A review of validated HPLC methods for vitamin C in foods reports recoveries typically between 81% and 109% (Spínola et al., 2014). The spectrophotometric method of Kampfenkel et al. (1995), used in the dill microgreen study, measures both ascorbate and DHA in plant tissue (Giordano et al., 2022).

For a teaching lab, iodine titration is still worth running: it is cheap and makes stoichiometry concrete. What needs to change is how the result is read. Until controls or a more selective method confirm it, the number is best called "iodine-reducing substances expressed as ascorbic acid."

### 4.3. Old leaves, young leaves and stem

The data support only one weak conclusion: the stem is lower than the leaves. The 2.5–4.7-fold gap is far larger than any reading error, but there is only one stem sample. Between old and young leaves, no conclusion can be drawn.

Nor is there any basis for calling the 176.0 young-leaf sample "wrong" and the 101.2 sample "right": both went through the same procedure, and no check (blank, replicate, recovery) separates them. Dropping a point only because it does not fit the hypothesis turns weak data into a false conclusion.

Biologically, leaves are photosynthetic tissue, where APX uses ascorbate to remove H₂O₂ (Smirnoff, 2018), and strong light raises vitamin C in tissue (Lee & Kader, 2000). That fits the stem being lower than the leaves. It makes no clear prediction for old versus young leaves, though, and no study directly comparing leaf age in dill turned up. A design that could answer the question is in the "How to redo it" box in section 5.

### 4.4. Riboflavin: one electron, two electrons

Flavins can accept one electron or two. That lets FMN and FAD bridge the two-electron oxidations of most organic substrates and the one-electron steps of the respiratory chain (Massey, 2000). The oxidized form is yellow. The fully reduced form (leucoflavin, dihydroflavin) is nearly colorless. The one-electron form is the semiquinone, a radical with a color of its own.

```mermaid
flowchart TB
    A["Oxidized riboflavin (yellow)"] -->|"+1 e⁻, +H⁺"| B["Semiquinone (red in strong acid)"]
    B -->|"+1 e⁻, +H⁺"| C["Leucoflavin (nearly colorless)"]
    C -->|"reoxidized by dissolved O₂"| A
```

In the test tube, metallic zinc is the reductant. In acid, Zn gives electrons both to H⁺, forming H₂ (the bubbles), and to riboflavin. Michaelis et al. (1936) described flavin dissolved in strong HCl going from deep yellow through red to pale yellow as it is reduced; the intermediate is the semiquinone, red at pH < 1 and green at pH > 2. They also noted that shaking with air runs the color sequence backward through the same steps. Ten drops of concentrated HCl in 1 mL of solution make the medium strongly acidic, so the pink at about 1 minute fits the red semiquinone. The green at 15 seconds cannot be assigned without an absorption spectrum: it could be a mixture of forms, or a region of different pH right around the zinc.

The leucoflavin turns yellow again because dissolved O₂ oxidizes it. The reaction of reduced flavin with O₂ can produce superoxide (Massey, 2000). Riboflavin is also light-sensitive: blue light can photoreduce flavins (Penzkofer, 2012), so the stock solution needs a dark bottle, as the procedure specified.

### 4.5. Vitamin D and aniline

Shear's color reaction uses aniline and hydrochloric acid. Levine et al. (1933) published a critical study of this reaction that examined furan, furan derivatives and terpenes. Three years later, Halden and Tzoni (1936) proposed a different color reaction for determining vitamin D in the presence of ergosterol and other sterols.

Fish oil contains many compounds besides vitamin D, such as unsaturated fatty acids, vitamin A and lipid oxidation products. There is no basis for ruling out that one of them gives a color when heated with aniline. Without controls, the reddish-brown color cannot be attributed to vitamin D. Shear's original reaction includes HCl, so a lab report should state whether acid was used. Three controls are worth adding: vegetable oil run through the same procedure; chloroform and aniline with no oil; and, if available, a vitamin D standard.

Today LC-MS/MS is the preferred method for measuring vitamin D metabolites because of its sensitivity and specificity (Alonso et al., 2023); the principle is covered in the article on [liquid chromatography–tandem mass spectrometry](/en/blog/sac-ky-long-khoi-pho-lc-ms-ms-va-nhan-dang-protein/). That source concerns clinical samples; measuring vitamin D in fish oil requires its own procedure.

### 4.6. Limitations

Five measurements, one titration each, no blanks; the true iodine concentration is unknown, and the stem sample mass is assumed. The two qualitative tests had no controls and only visual observations. USDA and the dill microgreen study used different methods and sample types.

## 5. Conclusion

The formula and the 0.00088 constant are chemically sound; with the 5 g – 50 mL – 20 mL procedure, the content equals 44 times the iodine volume. Dill leaves gave 101–185 mg/100 g, above the USDA value of 85 mg/100 g but in the same range as dill microgreens measured by another method. The stem was clearly lower, at about 40 mg/100 g. Old and young leaves cannot be told apart, because the two young-leaf samples differ more than the two leaf types do.

This lab is a compact lesson in specificity: a titration with correct stoichiometry still gives a biased number if ascorbic acid is not the only iodine reductant in the extract. The riboflavin test with Zn/HCl shows the one- and two-electron chemistry of flavins. The aniline test for vitamin D is better treated as a lesson in the history of methods than as an identification test.

<div class="callout callout-tip">
<p class="callout-title">How to redo it</p>

1. Restandardize the iodine solution during the session, against standard Na₂S₂O₃ or pure ascorbic acid.
2. Define leaves by position on the stem (for example, the top three leaves as young and the three lowest still-green leaves as old); take three biological replicates from three plants for each part, titrate each filtrate twice, and use 20 mL of HCl diluted as for the samples plus starch as the blank.
3. Increase the stem sample so that V ≥ 2.5 mL.
4. Split the filtrate in two: destroy ascorbate in one portion and titrate again to measure interference; spike the other with a known amount of ascorbic acid to measure recovery.
5. Add controls to the vitamin D test.

</div>

## Frequently asked questions

**How many mg of vitamin C does 1 mL of 0.01 N iodine correspond to?** About 0.88 mg. The gram equivalent of ascorbic acid is 176.12 / 2 = 88.06 g, and 1 mL of a 0.01 N solution contains 0.01 milliequivalents.

**How much vitamin C is in dill?** USDA FoodData Central lists 85.0 mg per 100 g of fresh dill; dill microgreens have about 151 mg/100 g (Giordano et al., 2022). Real samples vary with cultivar, light, maturity and storage (Lee & Kader, 2000).

**Why can iodine titration read higher than the true value?** Three main reasons: the iodine solution is more dilute than labeled; other reductants in the extract (polyphenols, for example) also reduce iodine; and the endpoint is hard to see in a colored extract, which makes overtitration easy.

**Why does riboflavin lose its color and then turn yellow again?** Zn in HCl reduces yellow riboflavin through the semiquinone to nearly colorless leucoflavin. Dissolved O₂ then oxidizes the leucoflavin back to the yellow form (Massey, 2000; Michaelis et al., 1936).

## Appendix: Python code

The code below recalculates Table 1, the worst-case buret reading error, the iodine concentration needed to match USDA, and the expected volume; it runs with Python 3 and pandas.

```python
import pandas as pd

# Data: volume of 0.01 N I2 consumed (mL)
df = pd.DataFrame({
    "group": [1, 2, 3, 4, 5],
    "part": ["young leaf", "old leaf", "young leaf", "old leaf", "stem"],
    "V_ml": [4.0, 4.2, 2.3, 3.8, 0.9],
})

V1, V2, a = 50, 20, 5   # mL extract, mL titrated, g sample
K = 0.00088             # g ascorbic acid per 1 mL of 0.01 N I2
USDA = 85.0             # mg/100 g, fresh dill (FDC 172233)

df["X_pct"] = df["V_ml"] * V1 * K * 100 / (V2 * a)
df["mg_100g"] = df["X_pct"] * 1000
df["x_USDA"] = df["mg_100g"] / USDA
df["max_err_pct"] = 0.10 / df["V_ml"] * 100   # ±0.05 mL × 2 readings
df["N_to_match_USDA"] = 0.01 * USDA / df["mg_100g"]   # I2 normality that would match USDA

# Expected V if the sample held exactly 85 mg/100 g
m_flask = a * V2 / V1                      # 2 g of sample in the flask
V_expected = USDA / 100 * m_flask / (K * 1000)

print(df.round(4).to_string(index=False))
print(df.groupby("part")["mg_100g"].agg(["mean", "min", "max"]).round(1))
print(f"Expected V: {V_expected:.2f} mL")
```

## References

Alonso, N., Zelzer, S., Eibinger, G., & Herrmann, M. (2023). Vitamin D metabolites: Analytical challenges and clinical relevance. *Calcified Tissue International, 112*(2), 158–177. https://doi.org/10.1007/s00223-022-00961-5

Giordano, M., Petropoulos, S. A., Kyriacou, M. C., Graziani, G., Zarrelli, A., Rouphael, Y., & El-Nakhel, C. (2022). Nutritive and phytochemical composition of aromatic microgreen herbs and spices belonging to the Apiaceae family. *Plants, 11*(22), 3057. https://doi.org/10.3390/plants11223057

Halden, W., & Tzoni, H. (1936). A colour reaction for the detection and determination of vitamin D. *Nature, 137*(3474), 909. https://doi.org/10.1038/137909b0

Hofmann, A., & Clokie, S. (Eds.). (2018). *Wilson and Walker's principles and techniques of biochemistry and molecular biology* (8th ed.). Cambridge University Press. https://doi.org/10.1017/9781316677056

Kampfenkel, K., Van Montagu, M., & Inzé, D. (1995). Extraction and determination of ascorbate and dehydroascorbate from plant tissue. *Analytical Biochemistry, 225*(1), 165–167. https://doi.org/10.1006/abio.1995.1127

Lee, S. K., & Kader, A. A. (2000). Preharvest and postharvest factors influencing vitamin C content of horticultural crops. *Postharvest Biology and Technology, 20*(3), 207–220. https://doi.org/10.1016/S0925-5214(00)00133-2

Levine, V. E., Seaman, C. le R., & Shaughnessy, E. J. (1933). Critical study of Shear's aniline-hydrochloric acid reaction associated with vitamin D: Furan and derivatives. II. Terpenes. *Biochemical Journal, 27*(6), 2047–2050. https://doi.org/10.1042/bj0272047

Mashraqi, A. (2023). Induction role of chitosan nanoparticles to *Anethum graveolens* extract against food-borne bacteria, oxidant, and diabetic activities in vitro. *Frontiers in Microbiology, 14*, 1209524. https://doi.org/10.3389/fmicb.2023.1209524

Massey, V. (2000). The chemical and biological versatility of riboflavin. *Biochemical Society Transactions, 28*(4), 283–296. https://doi.org/10.1042/bst0280283

Michaelis, L., Schubert, M. P., & Smythe, C. V. (1936). Potentiometric study of the flavins. *Journal of Biological Chemistry, 116*(2), 587–607. https://doi.org/10.1016/S0021-9258(18)74634-6

National Center for Biotechnology Information. (n.d.). *PubChem compound summary for CID 54670067, Ascorbic acid*. Retrieved December 26, 2026, from https://pubchem.ncbi.nlm.nih.gov/compound/54670067

Nielsen, S. S. (2017). Vitamin C determination by indophenol method. In S. S. Nielsen (Ed.), *Food analysis laboratory manual* (3rd ed., pp. 143–146). Springer. https://doi.org/10.1007/978-3-319-44127-6_15

Nováková, L., Solich, P., & Solichová, D. (2008). HPLC methods for simultaneous determination of ascorbic and dehydroascorbic acids. *TrAC Trends in Analytical Chemistry, 27*(10), 942–958. https://doi.org/10.1016/j.trac.2008.08.006

Penzkofer, A. (2012). Reduction–oxidation photocycle dynamics of flavins in starch films. *International Journal of Molecular Sciences, 13*(7), 9157–9183. https://doi.org/10.3390/ijms13079157

Smirnoff, N. (2018). Ascorbic acid metabolism and functions: A comparison of plants and mammals. *Free Radical Biology and Medicine, 122*, 116–129. https://doi.org/10.1016/j.freeradbiomed.2018.03.033

Spínola, V., Llorent-Martínez, E. J., & Castilho, P. C. (2014). Determination of vitamin C in foods: Current state of method validation. *Journal of Chromatography A, 1369*, 2–17. https://doi.org/10.1016/j.chroma.2014.09.087

Spínola, V., Mendes, B., Câmara, J. S., & Castilho, P. C. (2013). Effect of time and temperature on vitamin C stability in horticultural extracts. UHPLC-PDA vs iodometric titration as analytical methods. *LWT – Food Science and Technology, 50*(2), 489–495. https://doi.org/10.1016/j.lwt.2012.08.020

U.S. Department of Agriculture, Agricultural Research Service. (n.d.). *Dill weed, fresh* (FDC ID 172233, SR Legacy) [Data set]. FoodData Central. Retrieved December 26, 2026, from https://fdc.nal.usda.gov/fdc-app.html#/food-details/172233/nutrients
