---
title: >-
  Reading Agar Plates and Gels to Troubleshoot Transformation, Plasmid Prep, and
  PCR
type: article
tags:
  - article
  - biology
  - molecular-biology
  - pcr
  - troubleshooting
section: Sinh học
folder: Sinh học / Biology Project and Lab Report / Biochemistry and Molecular Biology
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Sinh học/BV - 11 - Phân tích kết quả thực
  hành Sinh học phân tử (EN).md
url: /en/blog/bao-cao-tong-ket-thuc-hanh-sinh-hoc-phan-tu-phan-tich-ket-qua/
topic: biology
updated: '2026-12-26'
date: '2026-12-26'
status: draft
order: 11
lang: en
translationUrl: /blog/bao-cao-tong-ket-thuc-hanh-sinh-hoc-phan-tu-phan-tich-ket-qua/
translationTitle: 'Đọc đĩa thạch và gel để tìm lỗi biến nạp, tách plasmid và PCR'
description: >-
  Read LB plates and agarose gels to find what failed in transformation, plasmid
  prep, or PCR: diagnostic tables, plasmid forms, NTC contamination.
isIndex: false
---
A teaching-lab sequence of transformation, plasmid prep, restriction digest, and PCR can fail at any step, and if every step has its own control, the growth on LB plates and the band pattern on an agarose gel are usually enough to point to the step that broke. A lawn on the antibiotic-free LB plate next to an empty ampicillin plate means the cells survived but none took up the plasmid; an uncut plasmid cannot be sized against a linear DNA ladder; and a single band in the no-template control invalidates the whole PCR batch. This article re-analyzes data from five student groups in one lab session: all five cut their plasmid into two bands of about 3 kb and 1 kb, consistent with the 3015 bp pGEM-T Easy vector carrying a ~1 kb insert, yet three groups had a band in the PCR negative control. It is written for students and teaching assistants and includes diagnostic tables, a checklist, and code.

<div class="callout callout-summary">
<p class="callout-title">Key points</p>

- LB− (no antibiotic) checks survival; LB+ (ampicillin) selects. LB− grows and LB+ is empty: plasmid uptake failed.
- Transformation efficiency is expressed as colonies per 1 µg of DNA (cfu/µg).
- Uncut plasmid comes in several forms (supercoiled, open circular, linear) that run differently; read sizes only after cutting to linear form.
- A band in the no-template control means DNA contamination, and positive bands from the same batch can no longer be trusted.
- With five groups, report each proportion with a 95% Clopper–Pearson confidence interval.

</div>

## 1. One control for every step

A cloning lab usually chains six steps: transforming a plasmid into *Escherichia coli*, isolating the plasmid, cutting it with a restriction enzyme, PCR, multiplex PCR, and electrophoresis. An odd result at the end of the chain can come from any step before it. So each step needs a control, and each control should answer exactly one question.

### 1.1. Chemical transformation and the two control plates

Transformation is the introduction of foreign DNA into a bacterial cell. Mandel and Higa (1970) showed that *E. coli* treated with CaCl₂ could take up phage DNA; two years later, Cohen et al. (1972) used the same approach to move plasmids carrying antibiotic-resistance genes into *E. coli*. Hanahan (1983) described conditions under which roughly one in 400 plasmid molecules produced a transformed cell. Inoue et al. (1990) reached 1–3 × 10⁹ cfu/µg with plasmid pBR322. Chung et al. (1989) used TSS solution with no heat shock at all and still got 10⁷–10⁸ transformants/µg from cells harvested at an OD₆₀₀ of 0.3–0.4.

Nobody has yet fully explained why heat shock works. Panja et al. (2006) found that the shift from 0 to 42 °C lowers the inner-membrane potential, and that the depolarizing agent CCCP can substitute for heat shock. Panja et al. (2008) reported that heat shock reduces outer-membrane fluidity by releasing lipids. A common protocol incubates the cell–DNA mix briefly on ice, holds it at 42 °C for 45 seconds, returns it to ice, then adds SOC and lets the cells recover at 37 °C for 30 minutes with shaking (Froger & Hall, 2007). A course text from Indira Gandhi National Open University specifies 42 °C for 90 seconds (Indira Gandhi National Open University [IGNOU], n.d.).

The two agar plates answer two different questions. LB− asks whether the cells survived CaCl₂, heat shock, and recovery; LB+ asks whether any cell picked up the ampicillin-resistance plasmid. The LB− plate only needs to show growth. If you want to count viable cells, dilute before plating, as in the colony counts of a [microbiology lab](/en/blog/thi-nghiem-vi-sinh-vat-hoc-microbiology-laboratory-methods/). Transformation efficiency is the number of colonies on the selective plate divided by the amount of DNA in the portion you plated, in cfu/µg (Chung et al., 1989; Inoue et al., 1990). That is the standard unit for comparing against the literature; the percentage of cells transformed is a different quantity.

$$\text{Efficiency (cfu/µg)} = \frac{\text{colonies on LB+}}{\text{µg DNA added} \times \dfrac{V_\text{plated}}{V_\text{total}} \times \dfrac{1}{\text{dilution factor}}}$$

Example: 1 ng of plasmid, recovered in 1000 µl, 100 µl plated undiluted, 150 colonies counted. The plated portion contains 0.0001 µg of DNA, so the efficiency is 1.5 × 10⁶ cfu/µg.

### 1.2. Plasmid isolation and the three topological forms

The alkaline lysis method of Birnboim and Doly (1979) relies on selective denaturation. Large chromosomal DNA is separated into single strands, while the covalently closed circular plasmid DNA stays double-stranded; on neutralization, the chromosomal DNA clumps into an insoluble mass and is removed with the pellet. What you recover is not uniform in shape. Under typical electrophoresis conditions, supercoiled plasmid is the most compact form and runs fastest, followed by the linear form of the same size, with the open circular (nicked) form running slowest (Lee et al., 2012). A single break in one strand is enough to relax a supercoiled plasmid into an open circle.

This order is not fixed. How fast DNA moves depends on its size, agarose concentration, molecular conformation, voltage, ethidium bromide, agarose type, and buffer (Lee et al., 2012). A DNA ladder consists entirely of linear fragments, so it can only be used to size linear DNA. Compare a supercoiled band with the ladder and you get an "apparent" size smaller than the real one; compare an open circular band and you get a larger number. General DNA electrophoresis is covered in the article on [plant DNA extraction with CTAB](/en/blog/tach-chiet-dna-thuc-vat-bang-ctab-va-dien-di-gel-agarose/).

A restriction digest turns every form into linear fragments. With a vector that has cut sites on both sides of the insert, one enzyme gives two bands, vector and insert, and the two add up to the size of the recombinant plasmid. For enzyme specificity, see [enzyme stability and specificity](/en/blog/xac-dinh-mot-so-tinh-chat-cua-enzyme-tiep/).

### 1.3. PCR, multiplex PCR, and contamination

PCR is sensitive enough that a tiny amount of stray DNA is enough to give a band. Kwok and Higuchi (1989) warned that DNA contamination can ruin an entire experiment. The no-template control (NTC) contains everything except template; a band in it means foreign DNA is present. The student's reaction with template is the test reaction, while the positive control uses a template known to give a band; Elnifro et al. (2000) call for negative control samples and one positive control for each target. PCR principles are covered in [PCR fundamentals](/en/blog/cac-van-de-co-ban-polymerase-chain-reaction/).

Multiplex PCR is harder, because several targets are amplified in the same tube. Henegariu et al. (1997) list the relative concentrations of the primer pairs, buffer concentration, cycling temperatures, and the MgCl₂/dNTP balance as the deciding factors. The diagram below pairs each step with its control.

```mermaid
flowchart TB
    A["1. Transformation<br/>LB− (survival) · LB+ no DNA · reference plasmid"] --> B["2. Plasmid isolation<br/>measure concentration · lane P"]
    B --> C["3. Restriction digest<br/>uncut P next to RE"]
    C --> D["4. PCR<br/>NTC (S−) · known template"]
    D --> E["5. Multiplex PCR<br/>NTC (M−) · known template for each target"]
    E --> F["6. Electrophoresis<br/>DNA ladder · lane map written beforehand"]
```

## 2. The dataset and how it was re-analyzed

### 2.1. Five groups, six lanes, two plates

The data come from one molecular biology lab session in which five student groups (groups 1–5) ran the same sequence. Each group ran a 1% agarose gel with six sample lanes and one ladder lane: P (uncut plasmid), RE (plasmid cut with a restriction enzyme), S− and S+ (PCR without and with template), M− and M+ (multiplex PCR without and with template), and L (a 75 bp – 20 kb ladder). The transformation data are photos of group 1's two plates; the other groups have descriptions only, with no colony counts. Figure 1 shows the expected band pattern when every step works.

![Expected band pattern (schematic, not to scale)](/vault-assets/bv-11-phan-tich-ket-qua-thuc-hanh-sinh-hoc-1-en-55c4d561.webp)
*Figure 1. Expected band pattern (schematic, not to scale). In lane P the position of the linear form varies with running conditions; S− and M− must show no band.*

### 2.2. The vector

The vector is pGEM-T Easy, 3015 bp long, with EcoRI and NotI sites flanking the insertion site; cutting with either enzyme releases the insert (Promega Corporation, n.d.). The vector carries an ampicillin-resistance gene, so cells that take up the plasmid grow on LB+. The vector size is the reference for checking the combined size of the RE bands.

### 2.3. Data coding and statistics

The band tally was coded as eight present/absent variables (Table 1).

With n = 5, a Wald confidence interval has zero width when the proportion is 0/5 or 5/5. This article uses 95% Clopper–Pearson intervals, computed exactly from the binomial distribution (Clopper & Pearson, 1934); for how to read a confidence interval, see [sample statistics and parameter estimation](/en/blog/3-dac-trung-thong-ke-cua-mot-mau-va-uoc-luong-tham-so-cua-tong-the/). No between-group hypothesis tests are run, because each group did the experiment only once (see [statistical hypothesis testing](/en/blog/kiem-dinh-gia-thiet-thong-ke-trong-nghien-cuu-sinh-hoc/)).

Sizing linear bands: measure the migration distance of the ladder bands, fit log₁₀(bp) against distance, then interpolate. On the simulated measurements in the appendix, a straight line is off by up to about 13% at the ends of the ladder, while a quadratic stays under 3%. This method applies only to linear bands (RE, S+, M+). The gel images in this dataset were taken with a phone and have low contrast, so the sizes in this article are visual estimates.

<div class="callout callout-warning">
<p class="callout-title">Missing information</p>

*E. coli* strain, amount of plasmid, plating volume, ampicillin concentration, restriction enzyme, primer sequences, thermal program, gel voltage and run time, and lane order on one of the gels. Every inference below about where a band comes from is a hypothesis.

</div>

## 3. Results

This section only describes what is visible on the plates and gels; interpretation is in section 4.

### 3.1. Transformation

In group 1, the LB− plate grew so densely that individual colonies could not be told apart, and the LB+ plate had no colonies at all. The transformant count was zero. According to the descriptions, groups 2 and 4 had colonies on LB+, group 3 had a lawn on LB−, and there is no plate information for group 5.

### 3.2. Uncut and cut plasmid

Lane P showed two bands in four groups and one band in group 3. In group 1 the two bands sat close together at positions corresponding to about 3.5 kb (strong) and 6 kb (faint) on the ladder. These are apparent sizes (section 1.2).

Lane RE gave two clear bands, about 3 kb and 1 kb, in all five groups (5/5; 95% CI 0.48–1.00). The ~3 kb band matches the 3015 bp vector, the ~1 kb band is the insert, and the total of about 4 kb is the size of the recombinant plasmid. No band remained at the lane P positions, so the digest was most likely complete.

### 3.3. PCR and multiplex PCR

S+ had a strong band at about 1.25 kb in four groups; group 4 had a strong band at about 5 kb. S+ in groups 1 and 2 also had two very faint bands larger than 1.25 kb, curved into a U shape in group 1. S− had a band in three groups: faint in group 2, strong in groups 3 and 5. M− had a band in group 3.

M+ had the 1.25 kb band in all five groups, the 500 bp band only in group 1, and all five groups had a faint band outside the expected sizes, at about 3 kb. Bright DNA in the well was seen in S+ and M+ of group 4 and M+ of group 5. One gel shared by several groups had a diffuse bright smear in the low-molecular-weight region; that gel has no recorded lane order, so it is not interpreted here.

**Table 1.** Signal matrix for the five groups (1 = present, 0 = absent)

| Signal | G1 | G2 | G3 | G4 | G5 | Proportion | 95% CI |
|---|---|---|---|---|---|---|---|
| P has 2 bands | 1 | 1 | 0 | 1 | 1 | 4/5 | 0.28–0.99 |
| RE: ~3 kb + ~1 kb | 1 | 1 | 1 | 1 | 1 | 5/5 | 0.48–1.00 |
| Band in S− | 0 | 1 | 1 | 0 | 1 | 3/5 | 0.15–0.95 |
| S+ has 1.25 kb band | 1 | 1 | 1 | 0 | 1 | 4/5 | 0.28–0.99 |
| Band in M− | 0 | 0 | 1 | 0 | 0 | 1/5 | 0.005–0.72 |
| M+ has both 1.25 kb and 500 bp | 1 | 0 | 0 | 0 | 0 | 1/5 | 0.005–0.72 |
| M+ has faint ~3 kb band | 1 | 1 | 1 | 1 | 1 | 5/5 | 0.48–1.00 |
| DNA stuck in well | 0 | 0 | 0 | 1 | 1 | 2/5 | 0.05–0.85 |

![Matrix of the eight signals across the five groups](/vault-assets/bv-11-phan-tich-ket-qua-thuc-hanh-sinh-hoc-2-en-3be7d0d8.webp)
*Figure 2. Matrix of the eight signals across the five groups.*

Figure 2 separates two kinds of signal. Signals present in every group (correct RE pattern, the ~3 kb band in M+) most likely come from something shared: the vector, the primers, the thermal program. Scattered signals (bands in S−, DNA stuck in wells) most likely come from a group's own handling or reagents.

![Proportion of groups showing each signal, with 95% Clopper–Pearson confidence intervals](/vault-assets/bv-11-phan-tich-ket-qua-thuc-hanh-sinh-hoc-3-en-f285ccce.webp)
*Figure 3. Proportion of groups showing each signal, with 95% Clopper–Pearson confidence intervals.*

With five groups, every interval is wide (Figure 3). "All five groups cut correctly" is still compatible with a true success rate as low as about 48%, and 3/5 groups with a band in S− is compatible with a true rate anywhere from 15% to 95%.

## 4. Discussion

### 4.1. Transformation: differential diagnosis

The two plates give four combinations. Each one narrows the cause down to a different group of explanations (Table 2).

**Table 2.** Growth patterns on the two plates, interpretation, and next test

| LB− | LB+ | Interpretation | Next test |
|---|---|---|---|
| growth | empty | cells alive; no cell took up and expressed the plasmid | transform a reference plasmid of known amount in parallel |
| empty | empty | cells dead, or wrong plate or medium | check bath temperature, timing, medium; plate untreated cells |
| growth | lawn | antibiotic missing, wrong concentration, or inactive | plate cells without DNA on LB+ |
| growth | separate colonies | normal | count, calculate cfu/µg |

Group 1 falls in the first row: the lawn on LB− rules out the hypothesis that heat killed the cells. The remaining causes all sit in the uptake step: no DNA or too little DNA in the tube, poorly competent cells, wrong heat-shock timing, a skipped recovery step, or too much ampicillin. Without a positive transformation control plate, there is no way to choose among them.

A hypothesis often raised in this situation is that the bath temperature jumped to about 44 °C during the last few seconds of the heat shock. Standard protocols use 42 °C (Froger & Hall, 2007; IGNOU, n.d.), and the heat step acts through the cell membranes (Panja et al., 2006, 2008), so a temperature deviation could lower efficiency. But there are no verified data on how much efficiency drops after a few seconds at 44 °C, and the TSS method reaches 10⁷–10⁸ transformants/µg without any heat shock (Chung et al., 1989). So one cannot conclude that a few seconds at 44 °C is enough to bring efficiency to zero. The test: same batch of cells, same amount of reference plasmid, one tube at 42 °C and one at 44 °C, with temperature read from an independent thermometer in the bath.

Zero colonies also carries quantitative information. If colony counts follow a Poisson distribution, observing 0 colonies is compatible with an expected value of at most about 3 at 95% one-sided confidence. Assuming the plated portion contained 0.0001 µg of DNA (1 ng, 1/10 of the volume plated), that tube's true efficiency was at most about 3 × 10⁴ cfu/µg. That is more than two orders of magnitude below TSS cells (10⁷–10⁸). It was a real failure, not bad luck in sampling. Without the actual DNA amount, this is only an illustration of why the DNA amount and plating volume should be recorded.

The lawn on group 3's LB− plate is the normal result for a survival control. A complete plate set has four plates: LB− (survival), LB+ with cells but no DNA (antibiotic check), LB+ with a known amount of reference plasmid (competence check), and LB+ with the real sample.

### 4.2. Reading lane P again

From lane RE, the plasmid is about 4 kb long. Given the usual migration order (Lee et al., 2012), its supercoiled form sits at an apparent position below 4 kb and its open circular form above 4 kb. The strong ~3.5 kb band and faint ~6 kb band in group 1 fit this model: the lower band is the supercoiled form and the upper band is the open circular form of the same plasmid. The upper band could also be a plasmid dimer.

Reading the upper band as chromosomal DNA fits less well, for three reasons. First, alkaline lysis removes most chromosomal DNA during neutralization (Birnboim & Doly, 1979). Second, what remains is a mix of fragments of different lengths, which rarely forms a tight band at a single position. Third, lane RE in all five groups shows only the 3 kb and 1 kb bands; if the upper band were chromosomal DNA, the restriction enzyme would cut it into many pieces and leave a background smear, not make it disappear. This is still an inference from low-quality images. The direct test: cut sample P with an enzyme that cuts the plasmid only once; if the two bands merge into a single linear band of ~4 kb, both are plasmid.

The open circular form arises whenever anything breaks one phosphodiester bond on one strand. The duration of alkaline lysis is one factor to control, and QIAGEN (2006) advises not letting the lysis reaction run for more than 5 minutes. For transformation, the supercoiled fraction matters less than it might seem: Hanahan (1983) found that relaxed and supercoiled plasmids transform with about the same probability.

A single band in group 3's lane P has two possible readings: the sample is almost entirely supercoiled, or there is so little DNA that the minor form is invisible. Only loading equal masses of DNA and comparing intensities can tell these apart; the number of bands in lane P is not a measure of prep quality.

### 4.3. Contamination in the negative controls

A band in the NTC means foreign DNA is present in the reaction, and positive bands from the same reagent batch can no longer be trusted (Kwok & Higuchi, 1989). The PCR results of the three groups with a band in S− are therefore undetermined, even though their S+ had a band of the right size.

Stray DNA usually comes from one of three places: shared reagents (master mix, water, primers), pipettes and tips, and product from earlier PCR runs that became aerosol or got onto gloves (carryover) (Aslanzadeh, 2004; Kwok & Higuchi, 1989). A band in S− at exactly 1.25 kb, like S+, points to template or amplified product; a band elsewhere could be other foreign DNA, or primer dimer if it is very small. The dataset does not record where the S− bands sat, so they cannot be classified yet.

How the bands are spread across groups is also a clue. Group 3 had bands in both S− and M−, which suggests a shared source within the group, such as a water tube or master mix used for both reactions. If the contamination were in a reagent bottle shared by the whole class, every group using that bottle would have a band in its NTC; two groups had no band in S−, so group-specific sources are more likely.

Contamination control includes separating the pre-PCR area from the area where product tubes are opened, dedicated pipettes and filter tips for each area, aliquoted reagents, and one NTC per tube of master mix (Aslanzadeh, 2004). At larger scale, you can replace dTTP with dUTP in every reaction and treat each new mix with uracil DNA glycosylase (UNG) before cycling: the enzyme destroys old uracil-containing products but leaves natural template alone (Longo et al., 1990).

### 4.4. Multiplex, stray bands, and electrophoresis errors

Only one of five groups saw the 500 bp band in M+, while the 1.25 kb band appeared in all five. When targets in one tube compete for reagents, one can be amplified in preference to another (Elnifro et al., 2000), and the relative concentration of the primer pairs is a deciding factor (Henegariu et al., 1997). A band missing in four groups therefore points to an imbalance in the shared primers, template, or cycling program rather than to mistakes by individual groups. The test: run each primer pair alone (singleplex) on the same template.

The faint ~3 kb band in M+ of all five groups is also systematic. Elnifro et al. (2000) note that nonspecific products in multiplex PCR can be amplified even more efficiently than the targets. This band sits near the 3 kb vector band of lane RE, so two hypotheses are worth testing: leftover plasmid template, and a product from a secondary primer-binding site on the vector. Without primer sequences there is no way to choose; the check is an extra reaction using empty vector as template.

The single strong band at about 5 kb in group 4's S+ looks more like a loading mix-up than a side product, since side products are usually faint and appear alongside the correct band. Only a lane map written down before loading can confirm it.

**Table 3.** Gel signals, likely causes, and tests

| Signal | Likely cause | Test |
|---|---|---|
| Band in S− or M− | template contamination, old product, reagents | compare position with S+; NTC for each reagent tube |
| One band missing in multiplex | imbalance in primers, template, cycling | singleplex for each primer pair |
| Unexpected band in every group | primer design, leftover template | compare with lanes P and RE; empty vector as template |
| One strong band of unexpected size | sample loaded in wrong lane | check the lane map |
| Bright DNA in the well | overloading, protein or cell debris in sample | load less, purify again |
| U-shaped bands | uneven heat and electric field across gel width | lower voltage, enough buffer, level gel |

For bright DNA in the well, Thermo Fisher Scientific (n.d.) lists four causes: overloading, protein and cell debris in the sample, no current, and the wrong buffer. Other lanes on the same gel ran normally, which leaves load amount and sample purity. Overloading DNA also smears bands, and too high a voltage causes trailing (QIAGEN, n.d.).

Thermo Fisher Scientific (n.d.) attributes curved, U-shaped bands ("smiling") to uneven heat and electric field across the width of the gel; very high voltage and excess heat also cause abnormal migration. Running too long (over-run) is, on its own, one cause of faint bands (Thermo Fisher Scientific, n.d.). Recommended voltage is 1–5 V/cm according to Lee et al. (2012) and 1–10 V/cm according to QIAGEN (n.d.), and you should lower the voltage if the buffer heats up.

### 4.5. Limitations

The dataset has only five groups, and each ran the experiment once. Bands were counted by eye, not measured as intensities. Most protocol parameters are missing, so every interpretation of where a band came from is a hypothesis. The gel images have low contrast, one gel has no lane map, and only one group has photos of its transformation plates.

## 5. Checklist for the next run

**Table 4.** Checklist by step

| Step | What to do |
|---|---|
| Transformation | independent thermometer in the bath; stopwatch; four plates (LB−, LB+ no DNA, LB+ reference plasmid, LB+ sample); record DNA amount and plating volume; calculate cfu/µg |
| Plasmid isolation | time the alkaline lysis step (≤ 5 min); measure DNA concentration before loading |
| Restriction digest | run uncut P right next to RE; check the combined band size against the vector map |
| PCR | separate pre- and post-PCR areas; filter tips; aliquoted reagents; one NTC per master mix tube; one positive control with a known template |
| Multiplex PCR | run singleplex in parallel when a band goes missing; record the sequence and concentration of each primer pair |
| Electrophoresis | write the lane map before loading; load equal DNA masses; keep voltage in the recommended range; do not over-run; photograph with ladder and lane labels |

Before the next lab session, print this table and tick each cell as you go. A failed result with its controls in place is still data, because it tells you which step to fix; a clean-looking result without controls supports no firm conclusion.

## 6. Frequently asked questions

**Is a lawn on the antibiotic-free LB plate a problem?** No. LB− is the survival control and only needs to show growth. To count viable cells, make serial dilutions and plate them separately.

**Why does uncut plasmid give two or three bands?** A single plasmid exists in several topological forms: supercoiled, open circular, linear, sometimes a dimer. They run differently even though their sequence is identical.

**Can I read plasmid size from the uncut lane?** No. The DNA ladder is made of linear fragments; read the size only after cutting the plasmid into linear form, then add up the fragments.

**If the PCR negative control has a faint band, can I still use the results?** You shouldn't. A faint band is still foreign DNA; repeat with fresh, aliquoted reagents.

## Appendix: code for proportions, confidence intervals, band sizes, and efficiency

The code runs on Python 3 with pandas, numpy, and scipy. Part 2 uses simulated measurements to illustrate the calibration; part 3 uses assumed numbers.

```python
import numpy as np
import pandas as pd
from scipy.stats import beta, chi2

# 1) Signal matrix for the 5 groups (1 = present, 0 = absent)
cols = ["P_2bands", "RE_correct", "Sneg_band", "Spos_correct",
        "Mneg_band", "Mpos_both", "Mpos_3kb", "stuck_in_well"]
M = pd.DataFrame([[1, 1, 0, 1, 0, 1, 1, 0],
                  [1, 1, 1, 1, 0, 0, 1, 0],
                  [0, 1, 1, 1, 1, 0, 1, 0],
                  [1, 1, 0, 0, 0, 0, 1, 1],
                  [1, 1, 1, 1, 0, 0, 1, 1]],
                 index=[f"Group{i}" for i in range(1, 6)], columns=cols)

def clopper_pearson(k, n, alpha=0.05):
    """Exact CI for a binomial proportion k/n."""
    lo = 0.0 if k == 0 else beta.ppf(alpha / 2, k, n - k + 1)
    hi = 1.0 if k == n else beta.ppf(1 - alpha / 2, k + 1, n - k)
    return lo, hi

n = len(M)
for c in cols:
    k = int(M[c].sum())
    lo, hi = clopper_pearson(k, n)
    print(f"{c:13s} {k}/{n}  95% CI {lo:.3f}-{hi:.3f}")

# 2) Estimate linear band sizes from the ladder calibration curve
#    These are SIMULATED measurements to illustrate the method, not real data.
ladder_bp = np.array([10000, 7000, 5000, 4000, 3000, 2000, 1500, 1000, 700, 500])
dist_mm = np.array([9.8, 12.6, 15.1, 17.0, 19.6, 23.7, 26.8, 31.2, 35.4, 39.3])
b1, b0 = np.polyfit(dist_mm, np.log10(ladder_bp), 1)   # log10(bp) = b0 + b1*d
pred = 10 ** (b0 + b1 * dist_mm)
print("relative error, straight line (%):", np.round(100 * (pred / ladder_bp - 1), 1))

q = np.polyfit(dist_mm, np.log10(ladder_bp), 2)           # try a quadratic
pred2 = 10 ** np.polyval(q, dist_mm)
print("relative error, quadratic (%):", np.round(100 * (pred2 / ladder_bp - 1), 1))

def size_from_distance(d, coef=q):
    return 10 ** np.polyval(coef, d)

for d in (19.9, 31.0, 28.4):   # three hypothetical linear bands: vector, insert, PCR product
    print(f"band at {d} mm ≈ {size_from_distance(d):,.0f} bp")

# 3) Transformation efficiency (cfu/µg) with assumed numbers
colonies = 150        # colonies on LB+amp
dna_ng = 1.0          # plasmid added to the tube (ng)
plated_ul, total_ul = 100, 1000
dilution = 1          # 1 = undiluted
dna_plated_ug = dna_ng / 1000 * (plated_ul / total_ul) / dilution
print(f"efficiency = {colonies / dna_plated_ug:.2e} cfu/µg")

# With 0 colonies: one-sided 95% upper bound on the Poisson mean
upper = chi2.ppf(0.95, 2) / 2          # ≈ 3.0 colonies
print(f"0 colonies → efficiency ≤ {upper / dna_plated_ug:.1e} cfu/µg")
```

Output: CIs as in Table 1; straight-line errors from −12.8% to +9.0%, quadratic errors within ±2.6%; the three hypothetical bands at about 2971, 998, and 1262 bp; example efficiency 1.5 × 10⁶ cfu/µg; with 0 colonies, an upper bound of 3.0 × 10⁴ cfu/µg.

## References

Aslanzadeh, J. (2004). Preventing PCR amplification carryover contamination in a clinical laboratory. *Annals of Clinical and Laboratory Science, 34*(4), 389–396. https://pubmed.ncbi.nlm.nih.gov/15648778/

Birnboim, H. C., & Doly, J. (1979). A rapid alkaline extraction procedure for screening recombinant plasmid DNA. *Nucleic Acids Research, 7*(6), 1513–1523. https://doi.org/10.1093/nar/7.6.1513

Chung, C. T., Niemela, S. L., & Miller, R. H. (1989). One-step preparation of competent *Escherichia coli*: Transformation and storage of bacterial cells in the same solution. *Proceedings of the National Academy of Sciences, 86*(7), 2172–2175. https://doi.org/10.1073/pnas.86.7.2172

Clopper, C. J., & Pearson, E. S. (1934). The use of confidence or fiducial limits illustrated in the case of the binomial. *Biometrika, 26*(4), 404–413. https://doi.org/10.1093/biomet/26.4.404

Cohen, S. N., Chang, A. C. Y., & Hsu, L. (1972). Nonchromosomal antibiotic resistance in bacteria: Genetic transformation of *Escherichia coli* by R-factor DNA. *Proceedings of the National Academy of Sciences, 69*(8), 2110–2114. https://doi.org/10.1073/pnas.69.8.2110

Elnifro, E. M., Ashshi, A. M., Cooper, R. J., & Klapper, P. E. (2000). Multiplex PCR: Optimization and application in diagnostic virology. *Clinical Microbiology Reviews, 13*(4), 559–570. https://doi.org/10.1128/CMR.13.4.559

Froger, A., & Hall, J. E. (2007). Transformation of plasmid DNA into *E. coli* using the heat shock method. *Journal of Visualized Experiments, (6)*, e253. https://doi.org/10.3791/253

Hanahan, D. (1983). Studies on transformation of *Escherichia coli* with plasmids. *Journal of Molecular Biology, 166*(4), 557–580. https://doi.org/10.1016/S0022-2836(83)80284-8

Henegariu, O., Heerema, N. A., Dlouhy, S. R., Vance, G. H., & Vogt, P. H. (1997). Multiplex PCR: Critical parameters and step-by-step protocol. *BioTechniques, 23*(3), 504–511. https://doi.org/10.2144/97233rr01

Indira Gandhi National Open University. (n.d.). *MBC-006 Recombinant DNA technology, Block II: Formation of recombinants* (Unit 5: Introduction of foreign DNA into host cells). eGyanKosh. https://egyankosh.ac.in/bitstream/123456789/107182/1/Block-2.pdf

Inoue, H., Nojima, H., & Okayama, H. (1990). High efficiency transformation of *Escherichia coli* with plasmids. *Gene, 96*(1), 23–28. https://doi.org/10.1016/0378-1119(90)90336-P

Kwok, S., & Higuchi, R. (1989). Avoiding false positives with PCR. *Nature, 339*(6221), 237–238. https://doi.org/10.1038/339237a0

Lee, P. Y., Costumbrado, J., Hsu, C.-Y., & Kim, Y. H. (2012). Agarose gel electrophoresis for the separation of DNA fragments. *Journal of Visualized Experiments, (62)*, e3923. https://doi.org/10.3791/3923

Longo, M. C., Berninger, M. S., & Hartley, J. L. (1990). Use of uracil DNA glycosylase to control carry-over contamination in polymerase chain reactions. *Gene, 93*(1), 125–128. https://doi.org/10.1016/0378-1119(90)90145-H

Mandel, M., & Higa, A. (1970). Calcium-dependent bacteriophage DNA infection. *Journal of Molecular Biology, 53*(1), 159–162. https://doi.org/10.1016/0022-2836(70)90051-3

Panja, S., Aich, P., Jana, B., & Basu, T. (2008). How does plasmid DNA penetrate cell membranes in artificial transformation process of *Escherichia coli*? *Molecular Membrane Biology, 25*(5), 411–422. https://doi.org/10.1080/09687680802187765

Panja, S., Saha, S., Jana, B., & Basu, T. (2006). Role of membrane potential on artificial transformation of *E. coli* with plasmid DNA. *Journal of Biotechnology, 127*(1), 14–20. https://doi.org/10.1016/j.jbiotec.2006.06.008

Promega Corporation. (n.d.). *pGEM®-T and pGEM®-T Easy Vector Systems* (Technical Manual TM042). https://promega.com/resources/protocols/technical-manuals/0/pgem-t-and-pgem-t-easy-vector-systems-protocol

QIAGEN. (n.d.). *DNA analysis using analytical gels*. https://www.qiagen.com/us/knowledge-and-support/knowledge-hub/bench-guide/dna/analysing-dna/dna-analysis-using-analytical-gels

QIAGEN. (2006). *QIAprep Miniprep handbook* (2nd ed.). https://kirschner.med.harvard.edu/files/protocols/QIAGEN_QIAprepMiniprepKit_EN.pdf

Thermo Fisher Scientific. (n.d.). *Nucleic acid gel electrophoresis troubleshooting*. https://www.thermofisher.com/us/en/home/life-science/cloning/cloning-learning-center/invitrogen-school-of-molecular-biology/na-electrophoresis-education/na-electrophoresis-troubleshooting.html
