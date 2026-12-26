---
title: >-
  Core Microbiology Lab Techniques: Gram Staining, CFU Counts, MPN, and ISO
  Methods
type: article
tags:
  - article
  - biology
  - microbiology
  - food-microbiology
  - lab-methods
section: Sinh học
folder: Sinh học / Biology Project and Lab Report / Microbiology
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Sinh học/BV - 01 - Thí nghiệm vi sinh vật
  học (EN).md
url: /en/blog/thi-nghiem-vi-sinh-vat-hoc-microbiology-laboratory-methods/
topic: biology
updated: '2026-12-24'
date: '2026-12-24'
status: draft
order: 1
lang: en
translationUrl: /blog/thi-nghiem-vi-sinh-vat-hoc-microbiology-laboratory-methods/
translationTitle: 'Kỹ thuật vi sinh vật học nền tảng: nhuộm Gram, đếm CFU, MPN và chuẩn ISO'
description: >-
  How Gram staining works, weighted CFU/g, MPN with confidence intervals,
  antibiotic and enzyme plate assays, and food microbiology tests vs. ISO.
isIndex: false
---
The core techniques of microbiology (Gram staining, colony counts in CFU, MPN, and antibiotic and enzyme assays on agar plates) are sound in principle, but the numbers they produce can only be compared when they come with the counting range, the calculation, and the incubation conditions. An MPN result of 3-1-0 reads as 43 MPN/g in the table, yet its 95% confidence interval runs from 9 to 180 MPN/g (Blodgett, 2023). A plate with 26 colonies carries a Poisson error of about ±38%, three times that of a plate with 235. This article is for microbiology lab students and food testing technicians. It covers how each technique works, the original evidence behind it, calculations with runnable code, and a side-by-side table against ISO standards.

<div class="callout callout-summary">
<p class="callout-title">Key points</p>

- Count only plates inside the valid range, and compute CFU/g as a weighted mean based on how much sample each plate received.
- Always report MPN with its 95% confidence interval; a tube combination missing from the table points to a technical error.
- Gram stain young cultures, watch the decolorizing time, and always include known Gram-positive and Gram-negative controls.
- State the standard you followed, the medium, and the incubation temperature and time: 30 °C for 72 hours and 35 °C for 48 hours are two different measurements.

</div>

## 1. What core microbiology techniques are and why they need standardizing

Core microbiology techniques are the operations every microbiology lab relies on: preparing and sterilizing media, isolating pure cultures, staining and microscopy, enumeration (counting chamber, colony counts, MPN), detecting antibiotics and enzymes, testing food for microbiological criteria, and preserving cultures. The microbiology lab manual by Lê Xuân Phương (n.d.), used in Vietnamese university courses, packs these techniques into ten exercises; this article follows that outline and reuses a few of its worked numbers.

Each technique is examined through three questions: how it works, where the original evidence lies, and what current standards add. The third question tends to get skipped in teaching labs, where the goal is to see the phenomenon. A testing lab, by contrast, needs numbers it can compare with other labs.

A small example: four agar plates give 235 and 246 colonies at the 10⁻³ dilution and 26 and 21 colonies at 10⁻⁴. A weighted mean gives 2.40 × 10⁵ CFU/g; the arithmetic mean of the two dilutions' results gives 2.38 × 10⁵ CFU/g. Here the two numbers are close. Section 2.3 shows when they drift apart.

The ISO material is based on each standard's public description. Check the full text before applying it.

## 2. Enumerating microorganisms: counting chamber, CFU, and MPN

These three methods measure three different things. A counting chamber gives the total number of visible cells, live or dead. A colony count gives the number of colony-forming units (CFU) that grow under the chosen conditions. MPN (most probable number) gives the most likely density, inferred from which tubes show growth and which do not.

### 2.1. The counting chamber: geometry and limits

A large square of a hemocytometer covers 1/25 mm² and the chamber is 0.1 mm deep, so each square holds 0.004 mm³, or 4 × 10⁻⁶ ml. If each square holds an average of $a$ cells:

$$N\ (\text{cells/ml}) = \frac{a}{4\cdot10^{-6}} = 0.25\cdot a\cdot10^{6}$$

then multiply by the dilution factor if there is one (Lê Xuân Phương, n.d.). An average of 12 yeast cells per square in a 10-fold dilution gives 3 × 10⁷ cells/ml. Remember that 1 mm³ is 10⁻³ ml: forget the conversion and you are off by exactly three orders of magnitude.

A counting chamber cannot tell live cells from dead ones, and debris is easily mistaken for cells. Samples are often mixed with a formalin solution to fix them, so the result is a total cell count. Knowing how many cells are alive takes a separate assay. Kwolek-Mirek and Zadrag-Tecza (2014) also separate two ideas that often get lumped together: viability (the percentage of live cells) and vitality (the cells' physiological capacity). Each calls for a different method.

### 2.2. Colony counts: counting range and Poisson error

A colony can grow from a single cell or from a clump or chain of cells, so the unit is the CFU rather than a "cell count." Only plates whose colony count falls within a set range are used in the calculation, and that range is not uniform. According to the FDA Bacteriological Analytical Manual (BAM), USDA and AOAC use 30–300 colonies per plate, APHA uses 25–250, and ISO uses 15–300; BAM itself switched from 25–250 to 15–300 in March 2025 (Zhang et al., 2026). The question has been studied since Breed and Dotterrer (1916) and was revisited by Tomasiewicz et al. (1980).

On a crowded plate, colonies overlap and inhibit one another; BAM treats the upper limit as the point beyond which inhibition is suspected. On a sparse plate, the statistical error is large. The number of colonies on a plate roughly follows a Poisson distribution, with variance equal to the mean, so the relative half-width of the 95% confidence interval is approximately $1.96/\sqrt{C}$. A plate with 235 colonies gives ±12.8%; one with 26 colonies gives ±38.4%. Pipetting and dilution errors add to that. Jennison and Wadsworth (1940) were among the first to analyze these sources of error.

![Half-width of the 95% confidence interval for a Poisson count as a function of colonies per plate, compared with the 15–300 and 25–250 counting ranges](/vault-assets/bv-01-thi-nghiem-vi-sinh-vat-hoc-1-en-0e9cb1a9.webp)
*Figure 1. Half-width of the 95% confidence interval for a Poisson count as a function of colonies per plate, compared with the 15–300 and 25–250 counting ranges. Calculated from 1.96/√C, not measured data.*

Lowering the lower limit from 25 to 15 means accepting an error of about ±51% instead of ±39%, in exchange for discarding less data from low-density samples. That is why a report should state the counting range used.

<div class="callout callout-warning">
<p class="callout-title">Limits of colony counting</p>

CFU underestimates cell numbers when cells clump or grow in chains. Injured cells may fail to grow on selective media. The coliform count on VRB agar in Lê Xuân Phương (n.d.) handles this by letting the sample recover for 1–2 hours on a TSA layer before overlaying VRB.

</div>

### 2.3. Two ways to compute CFU/g from the same four plates

When two consecutive dilutions both have plates inside the counting range, there are two ways to combine them. The first is a weighted mean:

$$N = \frac{\sum C}{V\,(n_1 + 0.1\,n_2)\,d}$$

where $\sum C$ is the total number of colonies on all retained plates, $V$ is the volume plated per dish (ml), $n_1$ and $n_2$ are the number of plates at the lower and higher dilution, and $d$ is the lower dilution (here 10⁻³). The second computes CFU/g separately for each dilution and takes the arithmetic mean. Both are used in practice.

**Table 2.** Two calculations on the same four plates (235 and 246 colonies at 10⁻³; 26 and 21 at 10⁻⁴; 1 ml plated per dish)

| | Weighted mean | Arithmetic mean of dilutions |
| --- | --- | --- |
| Calculation | 528 / [1 × (2 + 0.1 × 2) × 10⁻³] | (2.405 × 10⁵ + 2.35 × 10⁵) / 2 |
| Result | 2.40 × 10⁵ CFU/g | 2.38 × 10⁵ CFU/g |
| Each plate counts | in proportion to the sample it received | both dilutions equally |

The weighted mean is simply total colonies divided by the total amount of original sample the plates received: 528 colonies over 0.0022 g. BAM points out that when no plate is overcrowded, the maximum likelihood estimate of density under a Poisson model is exactly this mean (Zhang et al., 2026). The arithmetic mean gives 10⁻⁴ the same weight as 10⁻³, even though that dilution received only a tenth of the sample and has three times the relative error.

The difference shows up when the two dilutions disagree. A simulated example: 168 and 152 colonies at 10⁻², 29 and 25 at 10⁻³. The 10⁻² plates alone give 16,000 CFU/g; the 10⁻³ plates alone give 27,000 CFU/g. The weighted mean gives 17,000 CFU/g, staying close to the more informative dilution. The arithmetic mean gives 21,500 CFU/g, about 26% higher. The fact that 10⁻² is not roughly ten times 10⁻³ is also a sign to recheck the dilution technique.

```python
import pandas as pd

plates = pd.DataFrame({
    "dilution": [1e-3, 1e-3, 1e-4, 1e-4],   # 10^-3 and 10^-4
    "V_ml":     [1, 1, 1, 1],               # volume plated per dish
    "colonies": [235, 246, 26, 21],
})
plates["sample_g"] = plates["dilution"] * plates["V_ml"]   # grams of original sample per plate

# Method 1: total colonies / total sample (weighted mean)
weighted = plates["colonies"].sum() / plates["sample_g"].sum()

# Method 2: CFU/g for each dilution, then the arithmetic mean
by_dilution = plates.groupby("dilution")[["colonies", "sample_g"]].sum()
arithmetic = (by_dilution["colonies"] / by_dilution["sample_g"]).mean()

print(f"Weighted:        {weighted:,.0f} CFU/g")      # 240,000
print(f"Arithmetic mean: {arithmetic:,.0f} CFU/g")    # 237,750
```

Plug the simulated numbers above into the `colonies` and `dilution` columns to watch the two methods pull apart. When reporting, BAM keeps only two significant figures and rounds at the final step (Zhang et al., 2026), so 240,000 is written as 2.4 × 10⁵ CFU/g; writing 237,750 CFU/g implies a precision the count does not have. At the international level, general requirements for microbiological testing of food are set out in ISO 7218; ISO 7218:2024 replaced ISO 7218:2007 and its Amd 1:2013 (ISO, 2024). When you cite it, use the 2024 edition.

### 2.4. MPN: maximum likelihood and confidence intervals

MPN is used when density is too low for plate counts, or when the target organism can only be recognized by a reaction in a tube, such as gas production. The sample is diluted until some tubes receive cells and others do not; the pattern of positive tubes lets you infer the density. The inference rests on four assumptions: organisms are randomly distributed, they do not clump, any tube receiving even one viable cell gives a positive reaction, and tubes are independent (Blodgett, 2023).

The MPN is the density $\lambda$ that makes the observed result most probable. With $K$ dilutions, $g_j$ positive tubes out of $t_j$, and $m_j$ grams of sample per tube, $\lambda$ solves:

$$\sum_{j=1}^{K}\frac{g_j\,m_j}{1-e^{-\lambda m_j}} = \sum_{j=1}^{K} t_j\,m_j$$

McCrady (1915) published the first exact MPN estimates; Cochran (1950) laid out their statistical basis (Blodgett, 2023).

**A worked example.** Inoculate 3 tubes × 1 ml at 10⁻¹, 10⁻², and 10⁻³, so each tube receives 0.1, 0.01, and 0.001 g of sample. A 3-1-0 result solves to 42.7 MPN/g; the FDA BAM table rounds this to 43 MPN/g, with a 95% confidence interval of 9 to 180 MPN/g (Blodgett, 2023). The upper limit is 20 times the lower one. "43" tells you the order of magnitude; it cannot distinguish a sample at 30 MPN/g from one at 60.

Unit conversion is where people slip. Water tables usually use 10, 1, and 0.1 ml of sample and express results as MPN/100 ml. The sample volumes are 100 times larger, but the unit is also per 100 ml, so 3-1-0 is still 43, this time 43 MPN/100 ml. The general rule: multiply the MPN and both confidence limits by the factor that converts your actual sample amounts to the table's. If you inoculate 0.01, 0.001, and 0.0001 g, multiply by 10: 3-1-0 becomes 430 MPN/g (Blodgett, 2023).

```python
import math

def mpn(positive, n_tubes, sample_amount):
    """Maximum likelihood estimate of density (MPN per unit of sample_amount)."""
    def f(lam):   # left side minus right side of the MPN equation
        left = sum(g * m / (1 - math.exp(-lam * m))
                   for g, m in zip(positive, sample_amount) if g > 0)
        right = sum(t * m for t, m in zip(n_tubes, sample_amount))
        return left - right
    lo, hi = 1e-6, 1e9          # f decreases with lambda: bisect on a log scale
    for _ in range(200):
        mid = math.sqrt(lo * hi)
        if f(mid) > 0:
            lo = mid
        else:
            hi = mid
    return mid

print(mpn([3, 1, 0], [3, 3, 3], [0.1, 0.01, 0.001]))   # 42.7 MPN/g (table: 43)
print(mpn([3, 2, 0], [3, 3, 3], [0.1, 0.01, 0.001]))   # 93.3 MPN/g (table: 93)
print(mpn([3, 1, 0], [3, 3, 3], [10, 1, 0.1]) * 100)  # 42.7 MPN/100 ml
```

The function returns 23.1, 42.7, 93.3, and 239.8 MPN/g for 3-0-0, 3-1-0, 3-2-0, and 3-3-0, matching 23, 43, 93, and 240 in the BAM table. It does not compute confidence intervals. The BAM table uses a variant of the de Man (1983) method, while the accompanying Excel spreadsheet uses a normal approximation on log(MPN), so the two can give slightly different limits (Blodgett, 2023).

![Relative log-likelihood of density λ for the MPN result 3-1-0 (3 tubes × 0.1, 0.01, 0.001 g)](/vault-assets/bv-01-thi-nghiem-vi-sinh-vat-hoc-2-en-f6e4814d.webp)
*Figure 2. Relative log-likelihood of density λ for the MPN result 3-1-0 (3 tubes × 0.1, 0.01, 0.001 g). The peak is at 42.7 MPN/g; the shaded band is the 95% confidence interval of 9–180 MPN/g from the FDA BAM table. Calculated from the model, not measured data.*

The likelihood peak is very flat on a log scale. If the true density were 20 or 90 MPN/g, the probability of observing 3-1-0 would still be about 60% of the probability at 42.7 MPN/g. At the other extreme, some combinations are nearly impossible if the assumptions hold, such as positive tubes at a low sample amount alongside negative tubes at a higher one. The BAM table keeps only the combinations within the 99.985% most likely outcomes. A combination missing from the table is a warning that the MPN assumptions may not hold, and repeating the test is the most reliable fix (Blodgett, 2023). Jarvis et al. (2010) give methods for computing the standard deviation, confidence limits, and a rarity index (how unusual a tube combination is) for ISO MPN methods. The idea of a confidence interval here is the same as in [parameter estimation](/en/blog/3-dac-trung-thong-ke-cua-mot-mau-va-uoc-luong-tham-so-cua-tong-the/).

<div class="callout callout-warning">
<p class="callout-title">Limits of MPN</p>

With a 3-tube design, the upper 95% confidence limit is often dozens of times the lower one. Clumped bacteria or inhibitors at low dilutions bias the MPN without any warning. A rare tube combination (low rarity value) suggests a technical error or contamination.

</div>

## 3. Gram staining and endospore staining

### 3.1. Gram staining steps and mechanism

The Gram stain splits bacteria into two groups based on whether they hold on to the dye complex after decolorizing.

**Table 1.** Gram staining steps: what each does and common mistakes

| Step | Time (Lê Xuân Phương, n.d.) | Function | Common mistakes |
| --- | --- | --- | --- |
| Crystal violet | 1 minute | Stains every cell purple | Smear too thick |
| Lugol's iodine | 1 minute | Mordant; forms a complex with crystal violet | Old, faded solution |
| Alcohol | about 30 seconds | Removes the complex from Gram-negative cells | Too long: Gram-positives turn Gram-negative; too short: Gram-negatives stay purple |
| Fuchsin or safranin | 10–30 seconds | Counterstains decolorized cells | Too long masks the purple |

According to the Association of Public Health Laboratories (APHL), crystal violet penetrates the peptidoglycan layer and iodine binds with it to form a complex. During decolorizing, bacteria with a thick peptidoglycan layer retain the complex and stay purple, while those with a thin layer lose it and show only the pink of the counterstain (APHL, n.d.). Peptidoglycan makes up 30–95% of the dry weight of the Gram-positive cell wall, compared with 5–20% in Gram-negative bacteria (Nguyễn Lân Dũng, n.d.). Gram-negative bacteria also have an outer membrane around their thin peptidoglycan layer.

```mermaid
flowchart TB
    A["Fixed smear"] --> B["Crystal violet:<br/>all cells purple"]
    B --> C["Iodine: forms the<br/>crystal violet–iodine complex"]
    C --> D["Decolorize with alcohol"]
    D --> E["Thick peptidoglycan:<br/>keeps complex, stays purple"]
    D --> F["Thin peptidoglycan + outer membrane:<br/>loses complex, colorless"]
    E --> G["After safranin: purple<br/>= Gram-positive"]
    F --> H["After safranin: pink-red<br/>= Gram-negative"]
```

Cell-level evidence comes from Beveridge and Davies (1983), who followed *Bacillus subtilis* and *Escherichia coli* through each staining step with electron microscopy. To make the complex visible under the electron microscope, they replaced iodine with a platinum salt (TPt), so this is a stand-in model for the real mordant. The crystal violet–mordant complex formed in both species. The difference came at decolorizing: the *B. subtilis* wall held the complex, while in *E. coli* the solvent washed it out and disrupted the outer membrane. So the Gram result is not decided by whether dye gets into the cell, but by whether the wall can hold on to the complex when the solvent hits it. Bartholomew and Mittwer (1952) reviewed the history of the Gram stain up to the early 1950s.

### 3.2. When Gram-positives stain Gram-negative

There are two main reasons: technique and biology.

The most common technical error is over-decolorizing. APHL recommends applying decolorizer and rinsing with water almost immediately, repeating until purple stops running off. Decolorizing longer than needed risks making Gram-positive cells look Gram-negative or Gram-variable, and the right time depends on the decolorizer formulation (APHL, n.d.). "30 seconds" is therefore only a reference point: 95% ethanol and ethanol–acetone mixtures decolorize at different rates.

The biological reason is Gram variability. Beveridge (1990) stained ten Gram-variable species with a procedure visible under the electron microscope and found two patterns. In the *Actinomyces*–*Arthrobacter*–*Corynebacterium*–*Mycobacterium*–*Propionibacterium* group, 10–30% of cells already stained Gram-negative by mid-log phase; these were cells forming septa, vulnerable at the division site. In stationary phase, the share rose slightly to 15–40%. In the *Bacillus*–*Butyrivibrio*–*Clostridium* group, the wall layer beneath the S layer thinned as doubling time lengthened; by stationary phase, the culture was almost entirely Gram-negative.

The practical upshot: stain young cultures in early growth, and always stain a known Gram-positive and a known Gram-negative strain in the same batch. If the Gram-positive control comes out pink, the problem is in the technique or the reagents, not the sample.

<div class="callout callout-warning">
<p class="callout-title">Limits of the Gram stain</p>

A Gram result reflects cell wall structure at the time of staining, not an absolute taxonomic label. Some Gram-positive genera stain Gram-negative as cultures age (Beveridge, 1990). Identification needs morphology, biochemistry, or molecular methods as well.

</div>

### 3.3. Endospore staining: Ozheshko and Schaeffer–Fulton

The endospores of *Bacillus* and *Clostridium* have thick coats that resist staining at room temperature. Endospore stains all use heat to drive the primary dye into the spore, then decolorize the vegetative cells and counterstain them in a contrasting color.

The Ozheshko method in Lê Xuân Phương (n.d.) has four steps: treat the smear with 0.5% HCl with heating for 2 minutes, stain with Ziehl's fuchsin with heating for 5 minutes, decolorize with 1% H₂SO₄ for 2 minutes, then counterstain with Loeffler's methylene blue for 5–15 minutes. The sample is *B. subtilis* about two weeks old, so it is rich in spores. Spores stain red; vegetative cells stain blue.

Schaeffer and Fulton (1933) published a simplified endospore stain. As commonly described in microbiology textbooks, it uses malachite green with heating, decolorizes with water, and counterstains with safranin, so the colors are reversed relative to Ozheshko: green spores, pink-red cells. A report should name the method so readers do not read the colors backward.

## 4. Media, sterilization, and isolation

Medium pH is adjusted with 10% HCl or 10% NaOH and checked with a pH meter or bromothymol blue indicator (Lê Xuân Phương, n.d.). Autoclaving at 121 °C is the common standard, but the time varies: PCA agar is autoclaved for 15 minutes, while the semi-solid bran–rice husk medium used to grow enzyme-producing molds is autoclaved for 30 minutes (Lê Xuân Phương, n.d.). The difference fits the fact that heat reaches the center of a porous solid mass more slowly than a small volume of liquid. Holding time at 121 °C only counts once the whole mass has reached that temperature.

The three basic plating techniques serve three different purposes:

```mermaid
flowchart TB
    A["Diluted sample"] --> B["Streak plate:<br/>drag streaks across the agar"]
    A --> C["Spread plate:<br/>0.1 ml spread with a spreader"]
    A --> D["Pour plate:<br/>1 ml mixed with ~45 °C agar"]
    B --> E["Isolated colonies at the end of the streak:<br/>isolation, not counting"]
    C --> F["Surface colonies:<br/>countable, higher detection limit"]
    D --> G["Surface and embedded colonies:<br/>countable; cells must tolerate ~45 °C agar"]
```

Streaking separates single colonies and is not used for counting. Spread plates and pour plates are both used for counting. For pour plates, the agar has to be liquid enough to mix evenly but not too hot; BAM holds the agar in a 45 ± 1 °C water bath before pouring (Zhang et al., 2026).

The detection limit follows directly from how much sample each plate receives. With a 10⁻¹ homogenate (10 g of sample in 90 ml of diluent), a 1 ml pour plate gets 0.1 g of sample: one colony corresponds to 10 CFU/g. A 0.1 ml spread plate from the same homogenate gets only 0.01 g: one colony corresponds to 100 CFU/g.

<div class="callout callout-warning">
<p class="callout-title">Limits of plating techniques</p>

Pour plates take more sample and count colonies inside the agar too, but heat-sensitive cells have to survive molten agar. Spread plates avoid that but take only 0.1 ml, so the detection limit is ten times higher at the same dilution.

</div>

## 5. Secondary metabolites: antibiotics and enzymes

### 5.1. Antibiotic testing: screening strains vs. testing susceptibility

Lê Xuân Phương (n.d.) describes four ways to detect antibiotic activity in a strain: perpendicular streaking (streak the producer strain first, then streak test strains at right angles to it), agar plugs, cylinders, and homemade 6 mm paper discs soaked in culture broth. Plates are incubated at 37 °C for 16–18 hours, and the inhibition zones are measured.

The two tasks share the inhibition zone but follow different logic. The methods above are **screening for antibiotic-producing strains**: the substance and its concentration are unknown, and the question is "does this strain produce an inhibitor?" The Kirby–Bauer test is **antimicrobial susceptibility testing**: a known antibiotic at a fixed amount on a standard disc, and the question is "is this bacterium susceptible or resistant?" Bauer et al. (1966) standardized the single-disc test, which is what made zone diameters translatable into clinical conclusions.

Today, disc testing follows CLSI M02, 14th edition, 2024 (CLSI, 2024), or the EUCAST disk diffusion guidance, version 13.0, 2025, with quality control (QC) tables updated regularly (EUCAST, 2025). These standards fix three variables that screening usually leaves open: the agar medium, the inoculum density, and QC strains with acceptable zone-diameter ranges. Without a QC strain, you cannot tell whether an 18 mm zone reflects a strong strain or just thin agar. With homemade discs, zones can only be compared between strains in the same batch.

### 5.2. Microbial enzymes: culture and activity assays

Mold exoenzymes are usually harvested from surface culture on a semi-solid medium. A typical recipe is 70% bran, 25% rice husk, and 5% inducing substrate at 60–65% moisture, autoclaved at 121 °C for 30 minutes, inoculated with *Aspergillus oryzae*, and incubated at 37 °C for 36 hours; *B. subtilis* enzymes come from submerged culture instead (Lê Xuân Phương, n.d.). The inducer is chosen to match the enzyme: starch for amylase, protein for protease, cellulose for cellulase.

**Amylase** is measured by the Wohlgemuth method, based on a two-fold dilution series of the enzyme solution and the color reaction of the remaining starch with iodine (Lê Xuân Phương, n.d.). A time-based approach using starch hydrolysis with Lugol's iodine is covered in the article on [amylase activity](/en/blog/dinh-tinh-va-xac-dinh-hoat-do-cua-enzyme/).

**Protease** is measured by a modified Anson method: the enzyme hydrolyzes hemoglobin or casein, the reaction is stopped with trichloroacetic acid (TCA), and the TCA-soluble peptides are developed with Folin–Ciocalteu reagent and converted to tyrosine using a standard curve (Lê Xuân Phương, n.d.). Anson's (1938) original method used hemoglobin to assay pepsin, trypsin, papain, and cathepsin; an application of this family of assays appears in the article on [protease purification](/en/blog/tinh-sach-enzyme/).

**Cellulase** can be measured two ways. The first quantifies the reducing sugars released, using the Nelson method. The second drops enzyme solution onto 0.5% Na-carboxymethyl cellulose (CMC) agar at pH 5.0 and measures the diameter of the hydrolysis zone (Lê Xuân Phương, n.d.). Zones on CMC agar are often faint. Teather and Wood (1982) used the interaction of Congo red with intact β-D-glucans to build a fast, sensitive test for strains with β-glucanase activity: where the polysaccharide has been cut, Congo red no longer binds, so the hydrolyzed area shows up as a clear halo on a red background.

**Table 3.** Zone diameter is not a unit of activity

| How it is expressed | Definition | Used for | Comparable between labs? |
| --- | --- | --- | --- |
| U (μmol/min) | amount of enzyme converting 1 μmol of substrate per minute under defined conditions | assays with a standard curve | yes, if all conditions are reported |
| katal (mol/s) | SI unit; 1 U = 16.67 nkat | SI reporting | yes |
| Anson unit | TCA-soluble product expressed as tyrosine, fixed time and conditions | protease | conditionally: depends on substrate |
| Wohlgemuth unit | convention based on a two-fold dilution series and the iodine reaction | amylase, screening | limited |
| mm of hydrolysis zone | diameter of the clear zone around a well or colony | strain screening | no |

How to write a dimensionally complete U/ml formula is shown in the article on [measuring lipase activity with p-NPP](/en/blog/hoat-do-enzyme/).

<div class="callout callout-warning">
<p class="callout-title">Limits of plate zone assays</p>

Zone diameter depends on how the enzyme diffuses through the agar (agar thickness, enzyme molecular weight, substrate concentration) and does not rise linearly with activity. Use zones only for screening; for quantification, use an assay with a standard curve and U.

</div>

## 6. Microbiological criteria for food and the ISO comparison

**Total aerobic count (TPC).** The lab protocol uses PCA agar, pour plating, incubation at 30 °C for 72 hours, and counts plates with 25–250 colonies (Lê Xuân Phương, n.d.). ISO 4833-1:2013 is also a pour plate method at 30 °C, with an Amd 1:2022 amendment clarifying its scope (ISO, 2013). FDA BAM instead incubates at 35 °C for 48 ± 2 hours and counts 15–300 (Zhang et al., 2026). Incubation temperature and time decide which organisms have time to form colonies, so "total aerobic count" is a quantity defined by its method.

**Coliforms.** Coliforms are not a taxonomic group. In FDA BAM, the term is a working definition for Gram-negative, facultatively anaerobic rods that ferment lactose with acid and gas within 48 hours at 35 °C; the group includes *E. coli* and phenotypically similar enteric bacteria such as *Citrobacter*, *Klebsiella*, and *Enterobacter* (Feng et al., 2020). The lab protocol quantifies coliforms by MPN with 3 × 3 tubes of lactose broth (LSB), confirmed in BGLB (brilliant green lactose bile) broth at 37 °C for 48 hours, or by colony count on VRB agar (Lê Xuân Phương, n.d.). These two approaches correspond to ISO 4831:2006 (MPN, suited to densities of about 1–100/g) and ISO 4832:2006 (colony count, recommended above 100/g); according to their public descriptions, both allow incubation at 30 °C or 37 °C (ISO, 2006a, 2006b). BAM uses LST broth incubated at 35 ± 0.5 °C, read at 24 ± 2 and 48 ± 3 hours, then confirmed in BGLB at 35 °C (Feng et al., 2020). All three temperatures, 30, 35, and 37 °C, are valid under their own standards, but a report states one incubation temperature, taken from the standard you chose.

**Thermotolerant coliforms and *E. coli*.** Thermotolerant (or fecal) coliforms are the subset of coliforms that ferment lactose at elevated temperature. Most are *E. coli*, but *Klebsiella* can do it too, which weakens their value as indicators of fecal contamination and has brought *E. coli* back as the main indicator (Feng et al., 2020). In BAM, EC tubes are incubated at 44.5 ± 0.2 °C. This temperature was changed from 45.5 °C in July 2017, partly because the control strain ATCC 25922 grows poorly at 45.5 °C, and suspect colonies are confirmed by Gram stain and the IMViC tests (Feng et al., 2020). ISO 16649-2:2001 counts β-glucuronidase-positive *E. coli* on TBX agar at 44 °C; this method misses strains that do not grow at 44 °C and β-glucuronidase-negative strains such as *E. coli* O157 (ISO, 2001). With a tolerance of ±0.2 °C, 44 °C and 44.5 °C are two different conditions; a report should carry one number, taken from the standard you chose.

**Yeasts and molds.** The lab protocol uses DRBC agar for high-moisture samples and DG18 for dry samples (Lê Xuân Phương, n.d.). This split matches the ISO 21527 series: part 1 covers products with water activity (a_w) above 0.95, using DRBC at 25 °C (ISO, 2008); part 2 covers products with a_w ≤ 0.95.

```mermaid
flowchart TB
    A["10 g sample + 90 ml diluent<br/>= 10⁻¹ dilution"] --> B["Decimal dilution series"]
    B --> C["TPC: PCA, pour plate, 30 °C<br/>ISO 4833-1"]
    B --> D["Coliforms: MPN or colony count<br/>ISO 4831 / ISO 4832"]
    B --> E["Yeasts, molds: DRBC / DG18<br/>ISO 21527-1 / -2"]
    D --> F["E. coli: 44 °C<br/>ISO 16649-2, or EC + IMViC"]
```

**Table 4.** Lab protocol and reference standards

| Test | Lab protocol (Lê Xuân Phương, n.d.) | Reference standard | What to state |
| --- | --- | --- | --- |
| Total aerobic count | PCA, pour plate, 30 °C 72 h, count 25–250 | ISO 4833-1:2013 + Amd 1:2022: pour plate 30 °C; BAM: 35 °C, 48 ± 2 h, count 15–300 | temperature, time, counting range, formula |
| Coliforms (MPN) | 3 × 3 LSB tubes, confirm in BGLB 37 °C 48 h | ISO 4831:2006, 1–100/g, 30 °C or 37 °C; BAM: LST, BGLB 35 °C | incubation temperature; MPN with confidence interval |
| Coliforms (colony count) | TSA layer 1–2 h, VRB overlay | ISO 4832:2006, above 100/g, 30 °C or 37 °C | incubation temperature; recovery step |
| *E. coli* | EC broth at elevated temperature, IMViC confirmation | BAM: EC 44.5 ± 0.2 °C + IMViC; ISO 16649-2:2001: TBX 44 °C | β-glucuronidase-negative strains (O157) are missed |
| Yeasts, molds | DRBC (high-moisture samples), DG18 (dry samples) | ISO 21527-1 (a_w > 0.95; DRBC; 25 °C); ISO 21527-2 (a_w ≤ 0.95) | sample a_w, medium |

<div class="callout callout-warning">
<p class="callout-title">Limits of microbiological criteria</p>

Coliforms and total aerobic count are **indicator** organisms: they reflect hygiene and processing conditions and do not directly show whether pathogens are present. The link between coliforms and pathogens is described as still debated (Lê Xuân Phương, n.d.), and some coliforms occur naturally in the environment (Feng et al., 2020).

</div>

## 7. Preserving microbial cultures

The simplest way to keep a strain is periodic subculturing onto fresh medium. The next step up is a mineral oil overlay: liquid paraffin or neutral petroleum jelly is autoclaved at 121 °C for 2 hours, dried at 170 °C for 1–2 hours to drive off water, then poured over a well-grown agar slant so the oil sits about 1 cm above the top of the agar (Lê Xuân Phương, n.d.). The oil layer slows drying of the agar surface and reduces gas exchange.

Both methods keep cells metabolically active, and each transfer is a round of selection, so a strain can gradually lose traits such as enzyme or antibiotic production. Prakash, Nimonkar, and Shouche (2013) reviewed preservation methods with a focus on cryopreservation and lyophilization (freeze-drying), two ways of bringing cells close to metabolic arrest. They analyzed factors affecting survival after preservation and the stability of genotype and phenotype.

**Table 5.** Qualitative comparison of four preservation methods

| Method | Equipment | Cell state | Main risk |
| --- | --- | --- | --- |
| Periodic subculturing | incubator, refrigerator | slow growth continues | contamination, trait drift over many transfers |
| Mineral oil overlay | autoclave, drying oven | slowed metabolism | still needs periodic checks |
| Lyophilization | freeze dryer | near metabolic arrest | damage during drying; equipment cost |
| Cryopreservation with a cryoprotectant (e.g., glycerol) | ultra-low freezer or liquid nitrogen | near metabolic arrest | damage during freezing and thawing; power failures |

The table gives no storage times because they vary by species and protocol. Strains that need to be kept long-term should have a lyophilized or cryopreserved backup; subcultures serve as working stocks.

## 8. Checklist for a comparable microbiology report

Before you submit a report, check these ten points:

1. The counting range used (e.g., 15–300 or 25–250) and which plates were excluded.
2. The formula: a weighted mean based on sample amount.
3. The right kind of unit: CFU/g, CFU/ml, MPN/g, or MPN/100 ml; cells/ml only for counting chambers.
4. MPN with its 95% confidence interval and the table or software used.
5. The QC strain and its result.
6. Medium, incubation temperature, and time, with tolerances.
7. Negative control (uninoculated medium) and positive control (known strain).
8. Number of plates per dilution and number of independent samples.
9. The standard followed, with full number and year (e.g., ISO 4833-1:2013, ISO 7218:2024).
10. The detection limit, and how you report when no plate has any colonies.

**Where the field is going.** The culture methods above take one to several days and only see organisms that grow on the chosen medium. Alongside them are rapid methods such as chromogenic media, automated systems, and molecular methods such as quantitative PCR (qPCR). qPCR counts DNA copies, not live cells, so it answers a different question from CFU. To compare a new method with culture, you still need to understand what culture measures and where it goes wrong.

The next time you compare two CFU/g figures from two labs, ask three questions first: what range did they count in, which formula did they use, and at what temperature did they incubate?

## Frequently asked questions

**Is CFU/g the same as the number of bacteria per gram?** Not quite. One CFU can be a clump or chain of cells, and cells that do not grow on the chosen medium are not counted. CFU/g is the number of units that grow under the method's conditions.

**Are coliforms the same as *E. coli*?** No. Coliform is a working definition for Gram-negative rods that ferment lactose with gas within 48 hours at 35 °C; *E. coli* is just one member and needs its own confirmation step, such as EC with IMViC or ISO 16649-2.

**Does an MPN of 43 mean the sample has exactly 43 bacteria per gram?** No. It is the most likely density; for a 3-1-0 result in a 3-tube design, the 95% confidence interval is 9–180 MPN/g. MPN tells you the order of magnitude and cannot distinguish two samples that differ by less than a few fold.

**Should you count 15–300 or 25–250 colonies per plate?** Both have a standard behind them: ISO and BAM (since March 2025) use 15–300, and APHA uses 25–250 (Zhang et al., 2026). A lower limit of 15 keeps more data for low-density samples but accepts a Poisson error of about ±51% instead of ±39%. Pick the range from the standard your lab follows, and state it in the report.

## References

Anson, M. L. (1938). The estimation of pepsin, trypsin, papain, and cathepsin with hemoglobin. *Journal of General Physiology, 22*(1), 79–89. https://doi.org/10.1085/jgp.22.1.79

Association of Public Health Laboratories. (n.d.). *Gram stain bench guide: A reference guide to Gram stain preparation, interpretation and troubleshooting*. https://aphl.org/resources/resource-detail/gram-stain-bench-guide

Bartholomew, J. W., & Mittwer, T. (1952). The Gram stain. *Bacteriological Reviews, 16*(1), 1–29. https://doi.org/10.1128/br.16.1.1-29.1952

Bauer, A. W., Kirby, W. M. M., Sherris, J. C., & Turck, M. (1966). Antibiotic susceptibility testing by a standardized single disk method. *American Journal of Clinical Pathology, 45*(4_ts), 493–496. https://doi.org/10.1093/ajcp/45.4_ts.493

Beveridge, T. J. (1990). Mechanism of gram variability in select bacteria. *Journal of Bacteriology, 172*(3), 1609–1620. https://doi.org/10.1128/jb.172.3.1609-1620.1990

Beveridge, T. J., & Davies, J. A. (1983). Cellular responses of *Bacillus subtilis* and *Escherichia coli* to the Gram stain. *Journal of Bacteriology, 156*(2), 846–858. https://doi.org/10.1128/jb.156.2.846-858.1983

Blodgett, R. (2023). *BAM Appendix 2: Most probable number from serial dilutions* (August 2023 ed.). In *Bacteriological Analytical Manual*. U.S. Food and Drug Administration. https://www.fda.gov/food/laboratory-methods-food/bam-appendix-2-most-probable-number-serial-dilutions

Breed, R. S., & Dotterrer, W. D. (1916). The number of colonies allowable on satisfactory agar plates. *Journal of Bacteriology, 1*(3), 321–331. https://doi.org/10.1128/jb.1.3.321-331.1916

Clinical and Laboratory Standards Institute. (2024). *M02: Performance standards for antimicrobial disk susceptibility tests* (14th ed.). https://clsi.org/shop/standards/m02/

Cochran, W. G. (1950). Estimation of bacterial densities by means of the "most probable number". *Biometrics, 6*(2), 105–116. https://doi.org/10.2307/3001491

European Committee on Antimicrobial Susceptibility Testing. (2025). *EUCAST disk diffusion method for antimicrobial susceptibility testing* (Version 13.0). https://www.eucast.org/ast_of_bacteria/disk_diffusion_methodology

Feng, P., Weagant, S. D., Grant, M. A., & Burkhardt, W. (2020). *BAM Chapter 4: Enumeration of Escherichia coli and the coliform bacteria* (October 2020 ed.). In *Bacteriological Analytical Manual*. U.S. Food and Drug Administration. https://www.fda.gov/food/laboratory-methods-food/bam-chapter-4-enumeration-escherichia-coli-and-coliform-bacteria

International Organization for Standardization. (2001). *ISO 16649-2:2001 Microbiology of food and animal feeding stuffs — Horizontal method for the enumeration of beta-glucuronidase-positive Escherichia coli — Part 2: Colony-count technique at 44 °C using 5-bromo-4-chloro-3-indolyl beta-D-glucuronide*. ISO.

International Organization for Standardization. (2006a). *ISO 4831:2006 Microbiology of food and animal feeding stuffs — Horizontal method for the detection and enumeration of coliforms — Most probable number technique*. ISO. https://www.iso.org/standard/38280.html

International Organization for Standardization. (2006b). *ISO 4832:2006 Microbiology of food and animal feeding stuffs — Horizontal method for the enumeration of coliforms — Colony-count technique*. ISO. https://www.iso.org/standard/38282.html

International Organization for Standardization. (2008). *ISO 21527-1:2008 Microbiology of food and animal feeding stuffs — Horizontal method for the enumeration of yeasts and moulds — Part 1: Colony count technique in products with water activity greater than 0,95*. ISO. https://www.iso.org/standard/38275.html

International Organization for Standardization. (2013). *ISO 4833-1:2013 Microbiology of the food chain — Horizontal method for the enumeration of microorganisms — Part 1: Colony count at 30 °C by the pour plate technique* (Amd 1:2022). ISO. https://www.iso.org/standard/53728.html

International Organization for Standardization. (2024). *ISO 7218:2024 Microbiology of the food chain — General requirements and guidance for microbiological examinations*. ISO.

Jarvis, B., Wilrich, C., & Wilrich, P.-T. (2010). Reconsideration of the derivation of Most Probable Numbers, their standard deviations, confidence bounds and rarity values. *Journal of Applied Microbiology, 109*(5), 1660–1667. https://doi.org/10.1111/j.1365-2672.2010.04792.x

Jennison, M. W., & Wadsworth, G. P. (1940). Evaluation of the errors involved in estimating bacterial numbers by the plating method. *Journal of Bacteriology, 39*(4), 389–397. https://doi.org/10.1128/jb.39.4.389-397.1940

Kwolek-Mirek, M., & Zadrag-Tecza, R. (2014). Comparison of methods used for assessing the viability and vitality of yeast cells. *FEMS Yeast Research, 14*(7), 1068–1079. https://doi.org/10.1111/1567-1364.12202

Lê Xuân Phương. (n.d.). *Thí nghiệm vi sinh vật học* [Microbiology laboratory experiments] (Phần II) [Lab manual].

McCrady, M. H. (1915). The numerical interpretation of fermentation-tube results. *Journal of Infectious Diseases, 17*(1), 183–212. https://doi.org/10.1093/infdis/17.1.183

Nguyễn Lân Dũng. (n.d.). *Giáo trình vi sinh vật học* [Microbiology textbook].

Prakash, O., Nimonkar, Y., & Shouche, Y. S. (2013). Practice and prospects of microbial preservation. *FEMS Microbiology Letters, 339*(1), 1–9. https://doi.org/10.1111/1574-6968.12034

Schaeffer, A. B., & Fulton, M. D. (1933). A simplified method of staining endospores. *Science, 77*(1990), 194. https://doi.org/10.1126/science.77.1990.194

Teather, R. M., & Wood, P. J. (1982). Use of Congo red–polysaccharide interactions in enumeration and characterization of cellulolytic bacteria from the bovine rumen. *Applied and Environmental Microbiology, 43*(4), 777–780. https://doi.org/10.1128/aem.43.4.777-780.1982

Tomasiewicz, D. M., Hotchkiss, D. K., Reinbold, G. W., Read, R. B., & Hartman, P. A. (1980). The most suitable number of colonies on plates for counting. *Journal of Food Protection, 43*(4), 282–286. https://doi.org/10.4315/0362-028X-43.4.282

Zhang, G., Ferguson, M., & Blodgett, R. J. (2026). *BAM Chapter 3: Aerobic plate count* (January 2026 ed.). In *Bacteriological Analytical Manual*. U.S. Food and Drug Administration. https://www.fda.gov/food/laboratory-methods-food/bam-chapter-3-aerobic-plate-count
