---
title: >-
  2D Gel Image Analysis with Phoretix: Spot Volume, %V and Gel-Comparison
  Pitfalls
type: article
tags:
  - article
  - biology
  - proteomics
  - image-analysis
  - biostatistics
section: Sinh học
folder: Sinh học / Biology Project and Lab Report / Proteomics and Structural Biology
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Sinh học/BV - 04 - Phân tích ảnh gel 2D
  bằng Phoretix (EN).md
url: >-
  /en/blog/phan-tich-hinh-anh-ban-gel-dien-di-hai-chieu-su-dung-phan-mem-phoretix/
topic: biology
updated: '2026-12-25'
date: '2026-12-25'
status: draft
order: 4
lang: en
translationUrl: /blog/phan-tich-hinh-anh-ban-gel-dien-di-hai-chieu-su-dung-phan-mem-phoretix/
translationTitle: 'Phân tích ảnh gel 2D bằng Phoretix: volume, %V và cạm bẫy khi so sánh gel'
description: >-
  2D gel image analysis in Phoretix: spot volume, background subtraction, %V
  normalization, matching and FDR, with a 718-spot example and Python code.
isIndex: false
---
Phoretix 2D is image analysis software for two-dimensional gel electrophoresis (2-DE). It detects spots, measures the volume of each spot by pixel densitometry, matches spots across gels, and normalizes volumes to %V so samples can be compared. Phoretix was introduced in 1989 by Nonlinear, a company in Newcastle, UK, and was the first 2D gel analysis package to run on a personal computer (Berth et al., 2007). The volume the software reports is not a direct measurement of protein amount either. Shifting the crop region slightly on the very same gel image produced a coefficient of variation of about 4% with Phoretix 2D Expression v2004 and about 8% with PDQuest 7.2 (Wheelock & Buckpitt, 2005). This article is for students and researchers who use 2-DE: it walks through each image-processing step, a real example with 718 spots, and the statistics you need when comparing hundreds of spots.

<div class="callout callout-note">
<p class="callout-title">Quick summary</p>

- Volume is the sum of pixel intensities inside a spot boundary after background subtraction, in the software's arbitrary units.
- The spot boundary, the background method and the crop region all change the volume; splitting one spot in two can raise the total volume by almost half.
- %V = spot volume divided by the total volume of all spots × 100, which assumes every gel carries the same total protein.
- Automatic spot matching across gels makes frequent errors; the analyst still has to check and fix matches by hand.
- Testing 718 spots at α = 0.05 without correction yields about 36 false positives; you need biological replicates and FDR control.

</div>

## 1. What 2D gel image analysis is and what Phoretix does

Two-dimensional electrophoresis separates proteins by isoelectric point (pI) in the first dimension and by molecular mass (Mr) in the second, so each spot on the gel corresponds to a protein species with its own coordinates (Görg et al., 2004). The principles and lab workflow are covered in the article on [two-dimensional electrophoresis (2D-PAGE)](/en/blog/dien-di-hai-chieu-2d-page/). A single gel holds hundreds to thousands of spots, many of them overlapping or barely above background, so comparing gels by eye isn't feasible. Image analysis software turns the scanned image into a table: one row per spot, with a spot number, coordinates, volume and %V.

Phoretix was one of the earliest systems of this kind, alongside PDQuest and Melanie (Berth et al., 2007). Later papers attribute Phoretix 2-D to Nonlinear Dynamics, PDQuest to Bio-Rad and Melanie to GenBio SA (Stanislaus et al., 2005). Marengo et al. (2005) reviewed both commercial packages (Melanie, PDQuest, Z3, Phoretix, Progenesis) and systems built in-house by individual labs.

Whatever the interface, these programs follow the same pipeline: image acquisition, preprocessing, spot detection and quantification, spot matching across gels, normalization, and statistics (Berth et al., 2007; Dowsey et al., 2003). At every arrow in Figure 1 the analyst has to pick parameters, and each choice can change the final number.

```mermaid
flowchart TB
    A[Scan gel, check for saturation] --> B[Detect spots]
    B --> C[Subtract background]
    C --> D[Manual editing: split, merge, delete, add]
    D --> E[Match spots to reference gel]
    E --> F[Normalize to %V]
    F --> G[Test with multiple-comparison correction]
    G --> H[Excise spots, in-gel digestion, mass spectrometry]
```
*Figure 1. The 2-DE image analysis pipeline, from scanned image to the list of spots sent for identification (summarized from Berth et al., 2007).*

## 2. From pixels to volume: spot detection, background subtraction and manual editing

The first four steps in Figure 1 produce the volume number, and any one of them can skew it.

### 2.1. Image acquisition

Scanners and stains both have a limited dynamic range. When an intense spot exceeds the highest gray level the image can record, its peak gets flattened and the volume is underestimated. Berth et al. (2007) point out that saturation distorts normalized quantification, and that even a 16-bit image has a finite number of gray levels. So every gel in an experiment should be scanned on the same instrument with the same settings, and the most intense spots should be checked for clipping.

### 2.2. Spot detection

There are two families of methods for deciding which pixels belong to which spot (Berth et al., 2007). Image segmentation divides the image into non-overlapping regions, so each pixel belongs either to one spot or to the background. Model-based quantification treats each spot as a two-dimensional Gaussian and fits the model to the image, which makes it possible to separate overlapping spots. Delta2D uses a hybrid of the two (Berth et al., 2007; Dowsey et al., 2003).

Expected spot size, intensity threshold and smoothing filter determine how many real spots, and how many artifacts, the software picks up. Rosengren et al. (2003) found that both PDQuest and Progenesis were sensitive to parameter and filter settings, and that gel quality had a decisive effect on spot detection and matching.

### 2.3. What volume means

The volume of a spot is the sum of pixel intensities inside the spot boundary after background subtraction. Let $S$ be the set of pixels inside the boundary, $I(x,y)$ the intensity and $B(x,y)$ the estimated background at that pixel:

$$V = \sum_{(x,y)\in S} \big(I(x,y) - B(x,y)\big)$$

This is densitometry on a digital image, so it depends on both the size and the darkness of the spot. The unit is the software's arbitrary unit, not micrograms of protein. The formula also points to three sources of change: the boundary $S$, the background model $B$ and the image quality $I$. How each program builds its background surface is documented by the developer; the studies below only measure the consequences.

### 2.4. Background subtraction: help or harm?

Two studies that evaluated Phoretix itself found that background subtraction did not improve reproducibility. Mahon and Dupree (2001) analyzed *Arabidopsis thaliana* protein gels stained with colloidal Coomassie Brilliant Blue G-250 using Phoretix 2D Full. The response was linear with changes in protein load over more than three orders of magnitude. Letting the user place the starting points for spots (user seeding) clearly improved reproducibility, whereas the background subtraction algorithms reduced it.

Wheelock and Buckpitt (2005) measured the variance contributed by the software alone when the same image was processed again. Merely shifting the crop region slightly gave a mean coefficient of variation (CV) of about 8% with PDQuest 7.2 and about 4% with Phoretix 2D Expression v2004, even though the pixel data didn't change. Skipping background subtraction entirely gave the lowest software-induced variance.

That doesn't mean you should drop background subtraction altogether. Gels with vertical streaks or patchy staining still need it. But it adds a source of variation, so quantify your replicate gels with it switched on and off before you decide.

### 2.5. Manual editing: split, merge, delete, add

Automatic spot detection is a heuristic. In regions with overlapping or faint spots it may merge two spots, split one, call noise a spot or miss a faint spot, so users correct it with four tools: split, merge, delete and add (Berth et al., 2007).

Millioni et al. (2010a), however, showed that manual spot segmentation varies between operators and within the same operator on a second pass, and that it tends to overestimate the intensity of faint spots. The authors recommend analyzing hand-edited spots separately and calling a difference only when it is at least 3-fold and backed by a statistical test. The safe approach is to keep manual edits to a minimum, log every action and flag edited spots in the data table.

Figure 2 shows why splitting a spot can change the total volume. In the simulated image, two overlapping Gaussian spots sit on a sloped background, and their true combined volume is 738. Each boundary is drawn at 20% of the peak height of its own spot; the background is taken as the lowest value on the boundary's edge.

![Conceptual simulation](/vault-assets/bv-04-phan-tich-anh-gel-2d-bang-phoretix-1-en-82843f4a.webp)
*Figure 2. Conceptual simulation. A: the merged boundary (dashed) and the two boundaries after splitting (solid). B: volume by background mode; the true volume is 738.*

After the split, the smaller spot gets its own, lower threshold, so its boundary spreads into tail pixels the merged boundary left out; total volume rises by about 12% (from 358 to 401 with background subtraction, from 834 to 931 without). The background level taken at the edge also eats into the spot's tails, so with background subtraction the volume is only about half the true value (358 and 401 versus 738). Real software doesn't necessarily use this rule; the simulation only shows that volume is a product of the boundary rule and the background model.

## 3. Worked example: 718 spots and four editing operations

The example in this section is one analysis run on the gel image "example 1a", compared against the reference gel "example 1_Ref", in a 2004 version of Phoretix. The sample type and stain weren't recorded with the images, so the example only illustrates how the software behaves and supports no biological conclusion. After automatic detection and editing, gel example 1a has **718 spots**; detected spots are outlined in green, and regions that differ from the reference gel are highlighted in red.

Phoretix displays volumes in the US/UK format, for example "112,836.000": the comma separates thousands and the period is the decimal mark. Readers used to the decimal comma (as in Vietnam and much of continental Europe) can easily read that value as 112.836, which is three orders of magnitude off.

**Table 1.** Four editing operations on gel example 1a (volume, in the software's arbitrary units)

| Operation | Before | After | Change | Change (%) |
|---|---|---|---|---|
| Split spot 229 in two | 112,836 | 49,137 + 116,403 = 165,540 | +52,704 | +46.7 |
| Merge spot 365 into spot 361 | 47,597 + 29,844 = 77,441 | 80,454 | +3,013 | +3.9 |
| Delete spot 235 | 8,921 | – | total gel volume drops by 8,921 | – |
| Add a spot | – | 11,622 | total gel volume rises by 11,622 | – |

The code below recomputes the first two rows with pandas so you can check the arithmetic.

```python
import pandas as pd

edits = pd.DataFrame({
    "edit": ["Split spot 229", "Merge spots 365 + 361"],
    "before": [112_836, 47_597 + 29_844],
    "after":  [49_137 + 116_403, 80_454],
})
edits["change"] = edits["after"] - edits["before"]
edits["change_%"] = (100 * edits["change"] / edits["before"]).round(1)
print(edits.to_string(index=False))
#                  edit  before  after  change  change_%
#        Split spot 229  112836 165540   52704      46.7
# Merge spots 365 + 361   77441  80454    3013       3.9
```

![Volume before and after the split and merge operations on gel example 1a (real analysis data, replotted from Table 1)](/vault-assets/bv-04-phan-tich-anh-gel-2d-bang-phoretix-2-en-f959c1bb.webp)
*Figure 3. Volume before and after the split and merge operations on gel example 1a (real analysis data, replotted from Table 1).*

Total volume is **not conserved** when boundaries change. Splitting spot 229 raised the total by 52,704 units, or 46.7%. Merging spots 365 and 361 also raised it, but by much less: 3,013 units, or 3.9%. Splitting or merging can't create protein, so volume can't be a protein amount.

Without the software's technical documentation, the internal mechanism of Phoretix can't be pinned down; there are only two hypotheses. First, each new spot gets its own boundary and takes in extra tail pixels, as in the Figure 2 simulation. Second, each new spot gets its own background surface, lower than the one the original spot had. Both hypotheses are testable: repeat the exact same split on the same spot with background subtraction on and then off, and compare the spot area (pixel count) before and after. If the difference nearly disappears with background subtraction off, the cause is the background model; if the area grows, the cause is the boundary.

The other two operations don't change the volume of any other spot, but they do change the total volume of the gel. Deleting spot 235 lowers the %V denominator by 8,921, so the %V of every remaining spot rises slightly; adding a spot of 11,622 raises the denominator and lowers the %V of every other spot slightly. The example data don't include the gel's total volume, so actual %V values can't be computed here; section 4 illustrates the effect on a simulated gel.

As for design, one sample gel against one reference gel allows only a **qualitative comparison**: which spots are present, which are missing, which regions differ. The red regions are the result of an image comparison, not a statistical conclusion, because without replicates there is no estimate of gel-to-gel variation.

## 4. %V normalization: formula, assumption and when it fails

Raw volumes can't be compared between two gels because protein load, staining, exposure and scanner all differ. The most common normalization divides each spot's volume by the total volume of all spots on the same gel, giving the normalized volume (%V):

$$\%V = \frac{V_{spot}}{\sum V_{\text{all spots}}} \times 100$$

This division assumes **every gel carries the same total amount of protein**. When the assumption holds, normalization corrects for the differences listed above; when it doesn't, %V can create false differences or hide real ones, in three main situations (Berth et al., 2007).

The first is when a few very strong spots account for most of the total volume. Any change in those spots drags the %V of every other spot along with it. One fix is to leave a share of the strongest spots, for example 10%, out of the denominator. The second is signal saturation: a saturated spot is underestimated, which skews both its own numerator and the denominator for every other spot. The third is when the set of detected spots differs between gels, so the denominators of two gels aren't summed over the same set of proteins.

The code below demonstrates all three effects on a simulated six-spot gel in which spot A is very intense.

```python
import pandas as pd

# Simulated gel with 6 spots (arbitrary volume units); spot A is very intense
gel = pd.Series({"A": 50_000, "B": 12_000, "C": 9_000,
                 "D": 6_000, "E": 2_000, "F": 1_000})

def pct_v(v):
    return (100 * v / v.sum()).round(2)

print(pct_v(gel).to_dict())
# {'A': 62.5, 'B': 15.0, 'C': 11.25, 'D': 7.5, 'E': 2.5, 'F': 1.25}

# Delete spot F: the denominator shrinks, so %V of every remaining spot rises
print(pct_v(gel.drop("F")).to_dict())
# {'A': 63.29, 'B': 15.19, 'C': 11.39, 'D': 7.59, 'E': 2.53}

# Spot A saturates: the software reads only 30,000 instead of 50,000
saturated = gel.copy()
saturated["A"] = 30_000
print(pct_v(saturated).to_dict())
# {'A': 50.0, 'B': 20.0, 'C': 15.0, 'D': 10.0, 'E': 3.33, 'F': 1.67}

# Variant: leave the top 10% most intense spots (here, 1 spot) out of the denominator
def pct_v_trim_top(v, fraction=0.10):
    k = max(1, int(round(fraction * len(v))))
    denominator = v.sort_values(ascending=False).iloc[k:].sum()
    return (100 * v / denominator).round(2)

print(pct_v_trim_top(gel)["B"], pct_v_trim_top(saturated)["B"])
# 40.0 40.0
```

Look at spot B. Its true amount is the same in both gels, yet when A saturates, B's %V climbs from 15 to 20, an increase of one third. Compare the normal gel with the saturated one and the software will report B as upregulated when nothing changed. With the strongest spot left out of the denominator, B's normalized value is 40 on both gels. That value is no longer a percentage of the total, but it is immune to the error in spot A.

Plasma may make this problem worse. Plasma protein concentrations span more than 10 orders of magnitude, from albumin down to the rarest proteins (Anderson & Anderson, 2002), so a plasma gel run without depleting the abundant proteins has a few large spots that take up a sizable share of total volume. The %V denominator of a plasma gel is therefore likely to be dominated by those spots. This is an inference from the two sources above, not a result measured directly on plasma gels. The cautious approach is to try both standard %V and %V without the strongest spots, and see whether the list of differential spots stays stable.

Total-volume normalization isn't the only option. Berth et al. (2007) describe distribution-based normalization; DeCyder, for example, fits the parameters of a normal distribution to the ratio data. For 2D-DIGE, Karp et al. (2004) showed that DeCyder alone could not identify the ratio thresholds corresponding to 90% or 95% confidence, and proposed an alternative normalization together with a standardizing function to set a 90% threshold independently for each gel.

## 5. Matching and reproducibility across gels

Once you move from one gel to many, the new problem is spot matching: which spot on gel B corresponds to spot 229 on gel A. The same protein never lands in exactly the same place on two gels. The software has to warp the images to bring the gels into a common coordinate system. Warping distorts the image, so Berth et al. (2007) recommend quantifying on the original image and using the warped image only for matching.

Clark and Gutstein (2008) tested five commercial packages on 18 replicate gels. Less than 3% of the total processing time was automated; total time ranged from 22 to 84 hours depending on the package; the rate of correct automatic matches was only 1 to 62%, and accuracy dropped as the number of gels grew. If you plan to compare dozens of gels, budget time up front for checking matches by hand.

Incomplete matching produces missing values: a spot has a measurement on one gel but is blank on another, and it isn't clear whether the protein is truly absent or the software missed it. The solution is a consensus spot pattern: warp the images first, build one shared set of boundaries, then apply it to every gel for quantification, which yields a data table with no empty cells (Berth et al., 2007; Bandow et al., 2008). Bandow et al. (2008) used this workflow to compare the plasma of 24 smokers with chronic obstructive pulmonary disease (COPD) against 24 smokers without the disease, and found eight candidate biomarkers. Karp et al. (2008) compared SameSpots, which uses the same shared-boundary principle, with traditional analysis: on Deep Purple-stained gels SameSpots gave clearly lower noise, while with DIGE there was no difference. According to the authors, shared boundaries stabilize spot area, something DIGE already achieves by detecting its channels simultaneously.

Software variance sits on top of the variance of the technique itself. Molloy et al. (2003) reported technical variation in 2-DE of about 20–30% CV. On a set of five replicate gels, software-induced variance accounted for up to 25% of the total observed variance with PDQuest 7.2 (Wheelock & Buckpitt, 2005). Millioni et al. (2012) reviewed the sources of error that come from operators and from software. Difference gel electrophoresis (2D-DIGE), which runs several fluorescently labeled samples on the same gel, reduces gel-to-gel variation but still needs appropriate normalization and thresholds (Karp et al., 2004).

## 6. Statistics for hundreds of spots

After image processing you have a %V table: one row per spot, one column per gel. The testing problem here differs from the familiar one in hypothesis testing and p-values: replicates are usually very few, and the number of tests equals the number of spots.

**Biological replicates matter more than technical replicates.** Technical replicates (the same sample on several gels) only measure process variation; biological replicates (several independent individuals) are what let you generalize to a population. Horgan (2007) showed that sample size should be calculated from the size of the change you want to detect. Hunt et al. (2005) analyzed a two-level design (number of biological samples, number of gels per sample) to find the optimal replication scheme. The type of replicate (technical, biological, pooled) determines which analyses are valid, so you can't mix them and treat them as independent samples (Karp et al., 2005a; Karp & Lilley, 2007).

**Multiple comparisons.** If you test 718 spots at α = 0.05 when no spot truly differs, the expected number of false positives is 718 × 0.05 = 35.9, so about 36 spots cross the threshold by chance alone. The Bonferroni correction sets a per-spot threshold of 0.05 / 718 ≈ 7.0 × 10⁻⁵; it controls the probability of even a single false positive, but it is very strict. Benjamini and Hochberg (1995) proposed controlling the false discovery rate (FDR), the proportion of false positives among the spots reported as different; Storey and Tibshirani (2003) introduced the q-value as the per-test version of FDR. FDR has been recommended for 2-DE expression data (Berth et al., 2007); the theory behind the tests is in [statistical hypothesis testing in biological research](/en/blog/kiem-dinh-gia-thiet-thong-ke-trong-nghien-cuu-sinh-hoc/).

The code below is a simulation: 718 spots, 20 of them truly up 2-fold, 25% biological CV, three gels per group, and a t-test on log2 %V.

```python
import numpy as np
from scipy import stats

def bh_reject(p, q=0.05):
    """Benjamini-Hochberg: True for hypotheses rejected at FDR = q."""
    p = np.asarray(p)
    m = len(p)
    order = np.argsort(p)
    passed = p[order] <= q * np.arange(1, m + 1) / m
    k = np.max(np.nonzero(passed)[0]) + 1 if passed.any() else 0
    result = np.zeros(m, dtype=bool)
    result[order[:k]] = True
    return result

rng = np.random.default_rng(2026)
n_spots, n_changed, n_reps, cv, fold = 718, 20, 3, 0.25, 2.0
sigma = np.sqrt(np.log(1 + cv**2))              # 25% CV on the log scale
baseline = rng.lognormal(8, 1, n_spots)          # baseline expression of each spot
ratio = np.ones(n_spots); ratio[:n_changed] = fold  # the first 20 spots truly go up 2-fold
group1 = baseline[:, None] * rng.lognormal(0, sigma, (n_spots, n_reps))
group2 = (baseline * ratio)[:, None] * rng.lognormal(0, sigma, (n_spots, n_reps))
_, p = stats.ttest_ind(np.log2(group1), np.log2(group2), axis=1)

truth = np.arange(n_spots) < n_changed
for name, hits in [("p < 0.05", p < 0.05),
                   ("Bonferroni", p < 0.05 / n_spots),
                   ("BH, FDR 5%", bh_reject(p))]:
    print(f"{name:12s} detected {hits.sum():3d} | true {(hits & truth).sum():2d} | false {(hits & ~truth).sum():2d}")
# p < 0.05     detected  51 | true 15 | false 36
# Bonferroni   detected   0 | true  0 | false  0
# BH, FDR 5%   detected   0 | true  0 | false  0
```

With three gels per group, the uncorrected test flags 51 spots with p < 0.05, 36 of them false positives, exactly as 718 × 0.05 predicts; with correction, nothing is detected. The `bh_reject` function gives the same result as `scipy.stats.false_discovery_control`. Figure 4 repeats the simulation 200 times at each level from 3 to 10 gels per group.

![Simulation (simulated data, 200 runs per level): true spots detected (left) and false positives (right) by number of biological replicate gels per group](/vault-assets/bv-04-phan-tich-anh-gel-2d-bang-phoretix-3-en-92007306.webp)
*Figure 4. Simulation (simulated data, 200 runs per level): true spots detected (left) and false positives (right) by number of biological replicate gels per group.*

Without correction you always get about 35 false positives. With BH at 5% FDR, the mean number of true spots detected is only 0.1 with 3 gels per group, rising to 5.4 with 5 gels, 11.9 with 6, 18.3 with 8 and 19.7 with 10, while mean false positives stay at about 1 or fewer. Bonferroni is slower: 16.5 true spots at 10 gels. The numbers depend on the assumed CV and effect size, but the trend is clear: to correct for multiple testing and still see a 2-fold change you need more than three biological replicates, and you need to calculate sample size before running any gels (Horgan, 2007).

A fold-change cutoff alone (1.5- or 2-fold) can't replace a statistical test because it ignores variation between replicates. For hand-edited spots, Millioni et al. (2010a) recommend combining a cutoff of at least 3-fold with a test. Multivariate analysis such as PLS-DA (partial least squares discriminant analysis) considers all spots at once and is a complementary approach that helps reduce the risk of false positives (Karp et al., 2005b).

## 7. Comparing 2-DE image analysis software

Table 2 lists only packages with verified evaluation studies, by the version tested. Many of them have since been renamed or discontinued after the 2001–2011 period these studies cover.

**Table 2.** 2-DE image analysis software in evaluation studies

| Software | Developer (per source) | Version tested | Main findings | Sources |
|---|---|---|---|---|
| Phoretix 2D (Full, Expression) | Nonlinear Dynamics | 2D Full; 2D Expression v2004 | Linear over more than 3 orders of magnitude; background subtraction reduces reproducibility; crop-induced CV about 4% | Mahon & Dupree (2001); Wheelock & Buckpitt (2005); Stanislaus et al. (2005) |
| PDQuest | Bio-Rad | 7.2; 6.1 and 8.0 | Crop-induced CV about 8%; results differ between versions; more stable than Progenesis but needs more user intervention | Wheelock & Buckpitt (2005); Stessl et al. (2009); Arora et al. (2005) |
| Progenesis | not stated in the sources used | not given in the abstract | Very accurate quantification; sensitive to parameters | Rosengren et al. (2003) |
| Melanie | GenBio SA | 3.0 | Better quantification than Z3 at high volume ratios | Raman et al. (2002); Stanislaus et al. (2005) |
| Z3 | Compugen | not given | Detects about 89% of true spots; 99% correct matching (with geometric distortion), 95% (without) | Raman et al. (2002); Berth et al. (2007) |
| Delta2D | Decodon | 3.6 (Stessl et al., 2009) | Versus Proteomweaver (Bio-Rad): 50% fewer false negatives, 77% fewer false positives, 30% of the time | Millioni et al. (2010b); Stessl et al. (2009); Berth et al. (2007) |
| DeCyder (DIGE) | GE Healthcare | not given | Used alone, cannot set 90–95% confidence thresholds | Karp et al. (2004); Berth et al. (2007) |
| SameSpots | Nonlinear | not given | Lower noise with Deep Purple, no difference with DIGE | Karp et al. (2008); Berth et al. (2007) |
| Pinnacle | MD Anderson (non-commercial) | free interface | Automated spot detection and quantification | Morris & Gutstein (2016) |

Each study used its own gel set and criteria, so the table can't support an overall ranking. Stessl et al. (2009) showed that on the very same set of images, PDQuest 6.1, PDQuest 8.0 and Delta2D 3.6 produced different quantitative results; in other words, switching versions in the middle of an experiment amounts to switching methods. Gel quality also has a decisive effect on the results (Rosengren et al., 2003). If you don't have access to commercial software, Pinnacle is a free option with a published method (Morris & Gutstein, 2016).

## 8. Practical checklist

1. Scan every gel on the same instrument with the same settings; check that the most intense spots aren't saturated (Berth et al., 2007).
2. Use the same analysis region and the same spot-detection parameters for every gel; report the parameter set in your methods.
3. Run a test quantification with background subtraction on and off across replicate gels, and choose the option with better reproducibility.
4. Keep manual edits to a minimum, log every action, and flag and analyze edited spots separately (Millioni et al., 2010a).
5. Quantify on the original images and use warped images only for matching; set aside time to check matches by hand.
6. Check the %V assumption; for samples like plasma, also try %V with the strongest spots left out.
7. Calculate sample size in advance and prioritize biological replicates.
8. Test with multiple-comparison correction using FDR.
9. Confirm differential spots with an independent method.

Only spots that make it through these nine steps are worth excising from the gel for [in-gel trypsin digestion](/en/blog/thuy-phan-protein-trong-gel-dien-di/) and identification by [MALDI-TOF mass spectrometry](/en/blog/phan-tich-khoi-pho-maldi-tof-ms-va-nhan-dang-protein-pmf/), the next two steps in a gel-based proteomics workflow.

## Frequently asked questions

**Should I turn on background subtraction when analyzing 2D gels in Phoretix?** There's no general answer. In the Phoretix versions that were evaluated, background subtraction reduced reproducibility (Mahon & Dupree, 2001; Wheelock & Buckpitt, 2005); try both modes on replicate gels and then choose.

**Why does splitting or merging a spot change the total volume?** In the section 3 example, splitting spot 229 (112,836) into two spots brought the total to 165,540, an increase of 46.7%. Without technical documentation the mechanism can't be confirmed, so there are only two hypotheses: the new spots get their own boundaries that take in extra tail pixels, or they get their own, lower background surfaces. Repeating the operation with background subtraction on and then off would tell the two apart.

**How many replicate gels do I need?** That depends on the size of the change you want to detect and the variability of your system (Horgan, 2007). The simulation in section 6 (25% CV, 2-fold change) shows that three gels per group detect almost nothing after FDR correction, while eight gels per group detect on average 18 of the 20 true spots.

## References

Anderson, N. L., & Anderson, N. G. (2002). The human plasma proteome: History, character, and diagnostic prospects. *Molecular & Cellular Proteomics, 1*(11), 845–867. https://doi.org/10.1074/mcp.R200007-MCP200

Arora, P. S., Yamagiwa, H., Srivastava, A., Bolander, M. E., & Sarkar, G. (2005). Comparative evaluation of two two-dimensional gel electrophoresis image analysis software applications using synovial fluids from patients with joint disease. *Journal of Orthopaedic Science, 10*(2), 160–166. https://doi.org/10.1007/s00776-004-0878-0

Bandow, J. E., Baker, J. D., Berth, M., Painter, C., Sepulveda, O. J., Clark, K. A., Kilty, I., & VanBogelen, R. A. (2008). Improved image analysis workflow for 2-D gels enables large-scale 2-D gel-based proteomics studies – COPD biomarker discovery study. *Proteomics, 8*(15), 3030–3041. https://doi.org/10.1002/pmic.200701184

Benjamini, Y., & Hochberg, Y. (1995). Controlling the false discovery rate: A practical and powerful approach to multiple testing. *Journal of the Royal Statistical Society: Series B (Methodological), 57*(1), 289–300. https://doi.org/10.1111/j.2517-6161.1995.tb02031.x

Berth, M., Moser, F. M., Kolbe, M., & Bernhardt, J. (2007). The state of the art in the analysis of two-dimensional gel electrophoresis images. *Applied Microbiology and Biotechnology, 76*(6), 1223–1243. https://doi.org/10.1007/s00253-007-1128-0

Clark, B. N., & Gutstein, H. B. (2008). The myth of automated, high-throughput two-dimensional gel analysis. *Proteomics, 8*(6), 1197–1203. https://doi.org/10.1002/pmic.200700709

Dowsey, A. W., Dunn, M. J., & Yang, G.-Z. (2003). The role of bioinformatics in two-dimensional gel electrophoresis. *Proteomics, 3*(8), 1567–1596. https://doi.org/10.1002/pmic.200300459

Görg, A., Weiss, W., & Dunn, M. J. (2004). Current two-dimensional electrophoresis technology for proteomics. *Proteomics, 4*(12), 3665–3685. https://doi.org/10.1002/pmic.200401031

Horgan, G. W. (2007). Sample size and replication in 2D gel electrophoresis studies. *Journal of Proteome Research, 6*(7), 2884–2887. https://doi.org/10.1021/pr070114a

Hunt, S. M. N., Thomas, M. R., Sebastian, L. T., Pedersen, S. K., Harcourt, R. L., Sloane, A. J., & Wilkins, M. R. (2005). Optimal replication and the importance of experimental design for gel-based quantitative proteomics. *Journal of Proteome Research, 4*(3), 809–819. https://doi.org/10.1021/pr049758y

Karp, N. A., Feret, R., Rubtsov, D. V., & Lilley, K. S. (2008). Comparison of DIGE and post-stained gel electrophoresis with both traditional and SameSpots analysis for quantitative proteomics. *Proteomics, 8*(5), 948–960. https://doi.org/10.1002/pmic.200700812

Karp, N. A., Griffin, J. L., & Lilley, K. S. (2005b). Application of partial least squares discriminant analysis to two-dimensional difference gel studies in expression proteomics. *Proteomics, 5*(1), 81–90. https://doi.org/10.1002/pmic.200400881

Karp, N. A., Kreil, D. P., & Lilley, K. S. (2004). Determining a significant change in protein expression with DeCyder during a pair-wise comparison using two-dimensional difference gel electrophoresis. *Proteomics, 4*(5), 1421–1432. https://doi.org/10.1002/pmic.200300681

Karp, N. A., & Lilley, K. S. (2007). Design and analysis issues in quantitative proteomics studies. *Proteomics, 7*(Suppl. 1), 42–50. https://doi.org/10.1002/pmic.200700683

Karp, N. A., Spencer, M., Lindsay, H., O'Dell, K., & Lilley, K. S. (2005a). Impact of replicate types on proteomic expression analysis. *Journal of Proteome Research, 4*(5), 1867–1871. https://doi.org/10.1021/pr050084g

Mahon, P., & Dupree, P. (2001). Quantitative and reproducible two-dimensional gel analysis using Phoretix 2D Full. *Electrophoresis, 22*(10), 2075–2085. https://doi.org/10.1002/1522-2683(200106)22:10<2075::AID-ELPS2075>3.0.CO;2-C

Marengo, E., Robotti, E., Antonucci, F., Cecconi, D., Campostrini, N., & Righetti, P. G. (2005). Numerical approaches for quantitative analysis of two-dimensional maps: A review of commercial software and home-made systems. *Proteomics, 5*(3), 654–666. https://doi.org/10.1002/pmic.200401015

Millioni, R., Miuzzo, M., Sbrignadello, S., Murphy, E., Puricelli, L., Tura, A., Bertacco, E., Rattazzi, M., Iori, E., & Tessari, P. (2010b). Delta2D and Proteomweaver: Performance evaluation of two different approaches for 2-DE analysis. *Electrophoresis, 31*(8), 1311–1317. https://doi.org/10.1002/elps.200900766

Millioni, R., Puricelli, L., Sbrignadello, S., Iori, E., Murphy, E., & Tessari, P. (2012). Operator- and software-related post-experimental variability and source of error in 2-DE analysis. *Amino Acids, 42*(5), 1583–1590. https://doi.org/10.1007/s00726-011-0873-7

Millioni, R., Sbrignadello, S., Tura, A., Iori, E., Murphy, E., & Tessari, P. (2010a). The inter- and intra-operator variability in manual spot segmentation and its effect on spot quantitation in two-dimensional electrophoresis analysis. *Electrophoresis, 31*(10), 1739–1742. https://doi.org/10.1002/elps.200900674

Molloy, M. P., Brzezinski, E. E., Hang, J., McDowell, M. T., & VanBogelen, R. A. (2003). Overcoming technical variation and biological variation in quantitative proteomics. *Proteomics, 3*(10), 1912–1919. https://doi.org/10.1002/pmic.200300534

Morris, J. S., & Gutstein, H. B. (2016). Detection and quantification of protein spots by Pinnacle. In *2-D PAGE map analysis* (Methods in Molecular Biology, Vol. 1384, pp. 185–201). Springer New York. https://doi.org/10.1007/978-1-4939-3255-9_11

Raman, B., Cheung, A., & Marten, M. R. (2002). Quantitative comparison and evaluation of two commercially available, two-dimensional electrophoresis image analysis software packages, Z3 and Melanie. *Electrophoresis, 23*(14), 2194–2202. https://doi.org/10.1002/1522-2683(200207)23:14<2194::AID-ELPS2194>3.0.CO;2-#

Rosengren, A. T., Salmi, J. M., Aittokallio, T., Westerholm, J., Lahesmaa, R., Nyman, T. A., & Nevalainen, O. S. (2003). Comparison of PDQuest and Progenesis software packages in the analysis of two-dimensional electrophoresis gels. *Proteomics, 3*(10), 1936–1946. https://doi.org/10.1002/pmic.200300544

Stanislaus, R., Chen, C., Franklin, J., Arthur, J., & Almeida, J. S. (2005). AGML Central: Web based gel proteomic infrastructure. *Bioinformatics, 21*(9), 1754–1757. https://doi.org/10.1093/bioinformatics/bti246

Stessl, M., Noe, C. R., & Lachmann, B. (2009). Influence of image-analysis software on quantitation of two-dimensional gel electrophoresis data. *Electrophoresis, 30*(2), 325–328. https://doi.org/10.1002/elps.200800213

Storey, J. D., & Tibshirani, R. (2003). Statistical significance for genomewide studies. *Proceedings of the National Academy of Sciences, 100*(16), 9440–9445. https://doi.org/10.1073/pnas.1530509100

Wheelock, Å. M., & Buckpitt, A. R. (2005). Software-induced variance in two-dimensional gel electrophoresis image analysis. *Electrophoresis, 26*(23), 4508–4520. https://doi.org/10.1002/elps.200500253
