---
title: 'Peptide Mass Fingerprinting on MALDI-TOF: Re-reading a Mascot Score of 78'
type: article
tags:
  - article
  - biology
  - proteomics
  - mass-spectrometry
  - bioinformatics
section: Sinh học
folder: Sinh học / Biology Project and Lab Report / Proteomics and Structural Biology
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Sinh học/BV - 07 - Khối phổ MALDI-TOF MS
  và nhận dạng protein (EN).md
url: /en/blog/phan-tich-khoi-pho-maldi-tof-ms-va-nhan-dang-protein-pmf/
topic: biology
updated: '2026-12-26'
date: '2026-12-26'
status: draft
order: 7
lang: en
translationUrl: /blog/phan-tich-khoi-pho-maldi-tof-ms-va-nhan-dang-protein-pmf/
translationTitle: >-
  Dấu vân tay khối lượng peptide trên MALDI-TOF: đọc lại một kết quả Mascot
  score 78
description: >-
  PMF on MALDI-TOF: Mascot score, the 70 threshold, Expect and ppm tolerance; a
  Python re-analysis of a keratin hit scoring 78, with a 7-point checklist.
isIndex: false
---
Peptide mass fingerprinting (PMF) identifies a protein by comparing the masses of tryptic peptides measured on a MALDI-TOF instrument with peptides digested in silico from a sequence database, and Mascot scores the result as $-10\log_{10}P$. The case in this article is a search of 10 m/z values against SwissProt (572,214 sequences) that returned Keratin type 1 cytoskeletal 11 from the European river lamprey, *Lampetra fluviatilis*: score 78 against a threshold of 70, Expect 0.0089, and 10/10 peaks matched at a tolerance of ±1.2 Da. Recalculated, the root-mean-square (RMS) error of the 10 peaks is 370 ppm, more than seven times the 50 ppm reference point for internal calibration, and at a 100 ppm tolerance not a single peak still matches. The article is for students and new Mascot users: how to read the score, Expect and tolerance, six re-checks with Python code, and a 7-point checklist.

<div class="callout callout-note">
<p class="callout-title">Quick summary</p>

- A Mascot score tells you how likely it is that a match is random. It does not tell you the protein is in your sample.
- The significance threshold rises with database size: with 572,214 sequences it is 70.6.
- The tolerance must match the instrument's real accuracy; ±1.2 Da works out to roughly 500–1,130 ppm over the m/z 1,065–2,385 range in this case.
- In this case, 9 of 10 peaks have a mass defect outside the range of real tryptic peptides, and recalibration does not bring the error down.
- A keratin hit is a reason to check for contaminants, but keratin shed by the person handling the sample has to be human keratin.

</div>

## 1. What PMF is and what a Mascot score means

In PMF, a fairly pure protein, usually a spot on a two-dimensional gel, is digested with trypsin. Trypsin cleaves after Lys (K) and Arg (R) unless the next residue is Pro. The peptide mixture is measured by MALDI-TOF. MALDI mostly produces singly charged ions (DeLaney et al., 2022), so each peptide shows up as one $[M+H]^+$ peak, written MH⁺ for short. That list of m/z values is the protein's "fingerprint." The software digests every protein in the database in silico by the same rule, then looks for the protein whose theoretical peptides overlap the most measured peaks within a given tolerance.

An example: the peptide LEAEIATYR has a neutral monoisotopic mass of 1,064.550 Da. Add one proton (1.00728 Da) and the MH⁺ is 1,065.558. If you enter a peak at 1,064.9 with a tolerance of ±1.2 Da, this peptide counts as a match. At 100 ppm (about ±0.11 Da at this m/z), it does not.

Mascot uses a probability-based score (Perkins et al., 1999). The score equals $-10\log_{10}(P)$, where P is the probability that the observed match is a random event (Matrix Science, n.d.-a). A score of 78 corresponds to P of about $10^{-7.8}$ for a single protein.

But the database holds hundreds of thousands of proteins, so a probability that small can still turn up by luck when you test that many candidates. The significance threshold at 0.05, after a Bonferroni correction for the number of sequences N, is:

$$S_{\text{thr}} = -10\log_{10}\left(\frac{0.05}{N}\right)$$

Mascot's help page gives a PMF example on a database of 561,356 sequences, where a score above 70 is significant at p < 0.05 (Matrix Science, n.d.-a). For SwissProt 2024_05 with 572,214 sequences, the formula gives a threshold of 70.6, which agrees with the line "scores greater than 70 are significant" on the results page for this case. Restrict the taxonomy to one species and N shrinks, so the threshold drops. Search "All" and the threshold goes up, while every species in the database gets a chance to match.

Expect is the number of hits with an equal or higher score that you would expect to see by chance alone. According to Matrix Science (n.d.-a), a score sitting exactly on the threshold has an Expect of 0.05. Because the score is on a log scale, every 10 extra points cut Expect by a factor of ten. The approximation $E \approx N \cdot 10^{-S/10}$ gives E ≈ 0.0091 for S = 78, close to the 0.0089 Mascot reported. The gap may come from the empirical correction Mascot applies to PMF searches on large databases (Matrix Science, n.d.-a). This is a rough cross-check, not Mascot's internal formula.

The thing to remember: P is computed under the software's random-match model, with exactly the parameters you entered. It is not the probability that the protein is in the tube. Mixing the two up is the same mistake people often make with p-values in general (see hypothesis testing and p-values).

## 2. From gel spot to peak list

```mermaid
flowchart TB
    A["Protein spot on a 2D gel"] --> B["Reduce, alkylate, digest with trypsin"]
    B --> C["Mix with matrix, spot on MALDI plate"]
    C --> D["Measure by MALDI-TOF, internal calibration"]
    D --> E["MH+ peak list"]
    E --> F["Mascot PMF search"]
    F --> G["Check: error, species, contaminants, decoy"]
```
*Diagram 1. The PMF workflow from gel spot to conclusion. The last step is the one people skip.*

The protein is separated on a [two-dimensional gel](/en/blog/dien-di-hai-chieu-2d-page/), the spot is excised and then [digested in the gel](/en/blog/thuy-phan-protein-trong-gel-dien-di/); Shevchenko et al. (1996) showed this approach is sensitive enough even for silver-stained gels. Cys is reduced and alkylated before digestion, so the search sets Carbamidomethyl (C) as a fixed modification.

How accurate the peak list is depends on calibration. Trypsin digests itself during the digestion, so two porcine trypsin autolysis peptides are usually already in the spectrum and can serve as internal calibrants: VATVSLPR at m/z 842.509 and LGEHNIDVLEGNEQFINAAK at 2211.104, calculated from the UniProt sequence P00761. The comparisons in this article use two reference points: 50 ppm for internal calibration and 100 ppm for external calibration. These are conventions for comparison, not the specification of any particular instrument. Both are still far wider than ±10 ppm, the accuracy that Clauser et al. (1999) showed greatly improves protein discrimination when more than 10 peptide masses are available. The tolerance you enter in Mascot should be on the same scale as the real measurement error.

**Table 1.** Parameters of the example search

| Parameter | Value |
|---|---|
| Database | SwissProt 2024_05 (572,214 sequences; 207,235,166 residues) |
| Server, search date | Mascot Server 3.0; November 11, 2024 |
| Taxonomy | All (no species restriction) |
| Enzyme, missed cleavages | Trypsin; up to 1 |
| Fixed / variable modifications | Carbamidomethyl (C) / Oxidation (M) |
| Peptide tolerance | ±1.2 Da |
| Mass type | MH⁺, monoisotopic |
| Masses entered | 10 |
| Decoy | on |

## 3. The case: a hit with a score of 78

The ten m/z values entered were 1064.9, 1074.8, 1111.9, 1325.1, 1341.1, 1412.1, 1427.1, 1852.4, 1900.4 and 2385.4. They are rounded to one decimal place and come without intensities.

**Table 2.** The top six proteins in the search

| # | Protein | Species | Score | Expect | Matches |
|---|---|---|---|---|---|
| 1 | K1C11_LAMFL, Keratin type 1 cytoskeletal 11 | *Lampetra fluviatilis* | 78 | 0.0089 | 10 |
| 2 | PYRD_CUPTR | *Cupriavidus taiwanensis* | 41 | 50 | 6 |
| 3 | PURB_HUMAN | *Homo sapiens* | 39 | 72 | 6 |
| 4 | PFKB_THETC | *Thermoanaerobacterium thermosaccharolyticum* | 37 | 110 | 5 |
| 5 | MOAA_PECAS | *Pectobacterium atrosepticum* | 37 | 130 | 5 |
| 6 | DCTB_RHILE | *Rhizobium leguminosarum* | 36 | 130 | 6 |

The real database produced 1 hit above the threshold; the decoy database produced 0, and the best decoy hit scored 49. Hit 1 leads hit 2 by 37 points, a difference of almost four orders of magnitude in Expect. From this table alone, "keratin, statistically significant" looks like a safe conclusion.

**Table 3.** The ten K1C11_LAMFL peptides assigned to the ten peaks

| Observed m/z | Position | Peptide | Ox | Δ (Da) | Δ (ppm) |
|---|---|---|---|---|---|
| 1064.9 | 388–396 | LEAEIATYR | | −0.657 | −617 |
| 1074.8 | 397–405 | RLLEGEDSR | | +0.246 | +229 |
| 1111.9 | 377–385 | EYADLLNMK | yes | −0.629 | −566 |
| 1325.1 | 386–396 | MKLEAEIATYR | | +0.407 | +307 |
| 1341.1 | 386–396 | MKLEAEIATYR | yes | +0.412 | +307 |
| 1412.1 | 7–20 | SIGGYGGMSTRLGR | | +0.389 | +275 |
| 1427.1 | 7–20 | SIGGYGGMSTRLGR | yes | −0.606 | −424 |
| 1852.4 | 241–258 | AQLEGSSMSVEVDSTKGK | | −0.496 | −268 |
| 1900.4 | 140–154 | DYSAYYTTMQELRDK | yes | +0.557 | +293 |
| 2385.4 | 202–222 | GLLDEYSMARMGLEGEIESLR | yes | +0.258 | +108 |

Δ is the measured mass minus the calculated mass. The ten peptides cover 97 of 482 residues, or 20%. Five of the ten matches need Oxidation (M). Not one value in the Δ (ppm) column falls within ±100 ppm.

## 4. Re-analysis: six checks

The checks below use a Python script and sequences from UniProt release 2026_04 (released November 4, 2026), run on December 26, 2026. The script digests K1C11_LAMFL (UniProt Q8AWA7, 482 aa) in silico with exactly the parameters in Table 1 and reproduces Mascot's peptide table: all ten Δ values agree to the third decimal place. The script only counts matched peaks; it does not compute a Mowse score.

### 4.1. ppm error versus the tolerance entered

The error in ppm is Δ divided by the calculated mass, times $10^6$. The code below computes the errors, the RMS, the tolerance conversion, and the two checks in section 4.2, using nothing but the peptide table.

```python
import numpy as np
import pandas as pd

PROTON = 1.007276  # proton mass (Da)
OX = 15.994915     # Oxidation (M): one added oxygen atom

# 10 observed peaks (MH+) and Mr(calc) of the assigned peptides, copied from the Protein View table
df = pd.DataFrame({
    "obs_MH": [1064.9, 1074.8, 1111.9, 1325.1, 1341.1, 1412.1, 1427.1, 1852.4, 1900.4, 2385.4],
    "peptide": ["LEAEIATYR", "RLLEGEDSR", "EYADLLNMK+Ox", "MKLEAEIATYR", "MKLEAEIATYR+Ox",
                "SIGGYGGMSTRLGR", "SIGGYGGMSTRLGR+Ox", "AQLEGSSMSVEVDSTKGK",
                "DYSAYYTTMQELRDK+Ox", "GLLDEYSMARMGLEGEIESLR+Ox"],
    "calc_Mr": [1064.5502, 1073.5465, 1111.5219, 1323.6856, 1339.6805,
                1410.7038, 1426.6987, 1851.8884, 1898.8356, 2384.1351],
})
df["calc_MH"] = df["calc_Mr"] + PROTON
df["delta_Da"] = df["obs_MH"] - df["calc_MH"]
df["delta_ppm"] = df["delta_Da"] / df["calc_MH"] * 1e6
print(df[["obs_MH", "peptide", "delta_Da", "delta_ppm"]].round(3).to_string(index=False))

# 1) Overall error: RMS (ppm)
rms = np.sqrt((df["delta_ppm"] ** 2).mean())
print(f"RMS = {rms:.0f} ppm; delta range {df.delta_Da.min():+.3f} to {df.delta_Da.max():+.3f} Da")

# 2) The ±1.2 Da tolerance converted to ppm at both ends of the mass range
for m in (df.obs_MH.min(), df.obs_MH.max()):
    print(f"±1.2 Da at m/z {m}: ±{1.2 / m * 1e6:.0f} ppm")

# 3) How many ppm does rounding to one decimal place cost?
print(f"Rounding error ±0.05 Da at 1064.9: ±{0.05 / 1064.9 * 1e6:.0f} ppm")

# 4) Can a linear recalibration rescue it?
a, b = np.polyfit(df["obs_MH"], df["delta_Da"], 1)
resid = df["delta_Da"] - (a * df["obs_MH"] + b)
rms_after = np.sqrt(((resid / df["calc_MH"] * 1e6) ** 2).mean())
print(f"After linear recalibration: RMS = {rms_after:.0f} ppm")

# 5) Peak pairs assigned to the same peptide, with and without Ox
for lo, hi in [(1325.1, 1341.1), (1412.1, 1427.1)]:
    print(f"{hi} - {lo} = {hi - lo:.1f} Da (theoretical Ox {OX:.3f} Da)")

# 6) Mascot threshold and approximate Expect, N = number of sequences in SwissProt 2024_05
N, S = 572_214, 78
thr = -10 * np.log10(0.05 / N)
E = N * 10 ** (-S / 10)
print(f"Threshold = {thr:.1f}; E(S=78) ≈ {E:.4f}")
```

Results: RMS 370 ppm, with Δ from −0.657 to +0.557 Da. A ±1.2 Da tolerance equals ±1,127 ppm at m/z 1064.9 and ±503 ppm at 2385.4, 10–20 times wider than the 50–100 ppm reference points (Figure 1). Rounding to one decimal place alone can shift a value by up to ±0.05 Da, or ±47 ppm at m/z 1064.9. A peak list rounded like this is close to useless at a 50 ppm tolerance.

![Error of the 10 peaks against K1C11_LAMFL peptides](/vault-assets/bv-07-khoi-pho-maldi-tof-ms-va-nhan-dang-pr-1-en-db607f9e.webp)
*Figure 1. Error of the 10 peaks against K1C11_LAMFL peptides. The shaded bands are ±50 and ±100 ppm; the dashed line is the ±1.2 Da tolerance that was entered. Triangles are peptides with Oxidation (M). Data: peptide table of the example search.*

### 4.2. Can recalibration rescue it?

If the instrument were simply off calibration, the errors would follow a roughly straight line against m/z and a recalibration could fix them. Here Δ keeps flipping sign, from about +0.4 Da to about −0.6 Da between neighboring peaks. Fitting a straight line through the ten points and subtracting it only takes the RMS from 370 down to 349 ppm.

The 1412.1 and 1427.1 pair makes the point more clearly. Both peaks are assigned to the same peptide, SIGGYGGMSTRLGR, without and with Ox. They are 15.0 Da apart, while an oxygen atom weighs 15.995 Da. Two peaks only 15 Da apart on the m/z axis carry almost the same calibration error, so a gap of nearly 1 Da between them cannot come from calibration. The 1325.1/1341.1 pair, by contrast, differs by exactly 16.0 Da, as expected.

### 4.3. Mass defect: do the decimals look like peptides?

A peptide's monoisotopic mass sits above the nearest whole number by a fraction called the mass defect. That fraction grows with mass. To get a reference range, the script digested all 20,429 reviewed human proteins in UniProt 2026_04 in silico with the same parameters, giving about 1.29 million peptide forms in the 900–2,600 range, then computed the 1–99% range of the mass defect in each m/z window (Figure 2).

![Mass defect d = m - mathrm{round}(m - 0.0005,m) of in silico human tryptic peptides (shaded band, 1–99%](/vault-assets/bv-07-khoi-pho-maldi-tof-ms-va-nhan-dang-pr-2-en-80add422.webp)
*Figure 2. Mass defect $d = m - \mathrm{round}(m - 0.0005\,m)$ of in silico human tryptic peptides (shaded band, 1–99%; line is the median) and of the 10 observed peaks (red). Subtracting $0.0005\,m$ before rounding keeps the defect of large peptides, which grows with mass, from rolling over to the next whole number.*

Nine of the ten peaks fall outside the band. For example, within ±5 Da of m/z 1065, 98% of human tryptic peptide forms have a fractional part between 0.43 and 0.68 Da; the value 1064.9 lands in the gap between the clusters at 1064.4–1064.7 and 1065.4–1065.7. Only 2385.4 sits at the upper edge of the band. The band covers only unmodified and Met-oxidized peptides, so one or two peaks outside it could be peptides with other modifications or non-peptide ions. When almost the whole list is outside the band, though, the simplest explanation is that the numbers are not accurately measured peptide masses.

### 4.4. Narrowing the tolerance

The second code block downloads the sequence from the UniProt REST API, digests it in silico, and counts matched peaks at four tolerances.

```python
import urllib.request

# Monoisotopic residue masses (Da); C includes carbamidomethyl (+57.02146)
RES = dict(G=57.02146, A=71.03711, S=87.03203, P=97.05276, V=99.06841, T=101.04768,
           C=160.03065, L=113.08406, I=113.08406, N=114.04293, D=115.02694, Q=128.05858,
           K=128.09496, E=129.04259, M=131.04049, H=137.05891, F=147.06841, R=156.10111,
           Y=163.06333, W=186.07931)
H2O, PROTON, OX = 18.010565, 1.007276, 15.994915
PEAKS = [1064.9, 1074.8, 1111.9, 1325.1, 1341.1, 1412.1, 1427.1, 1852.4, 1900.4, 2385.4]

def fasta(acc):
    url = f"https://rest.uniprot.org/uniprotkb/{acc}.fasta"
    with urllib.request.urlopen(url) as r:
        return "".join(r.read().decode().splitlines()[1:])

def tryptic_mh(seq, missed=1):
    """MH+ of tryptic peptides (cleave after K/R, not before P), Met-ox as variable."""
    cut = [0] + [i + 1 for i in range(len(seq) - 1)
                 if seq[i] in "KR" and seq[i + 1] != "P"] + [len(seq)]
    out = []
    for i in range(len(cut) - 1):
        for j in range(i + 1, min(i + 2 + missed, len(cut))):
            pep = seq[cut[i]:cut[j]]
            base = sum(RES[a] for a in pep) + H2O + PROTON
            out += [base + k * OX for k in range(pep.count("M") + 1)]
    return out

def n_matched(masses, peaks, tol, unit="Da"):
    n = 0
    for p in peaks:
        t = tol if unit == "Da" else p * tol * 1e-6
        n += any(abs(p - m) <= t for m in masses)
    return n

mh = tryptic_mh(fasta("Q8AWA7"))  # K1C11_LAMFL
for tol, unit in [(1.2, "Da"), (0.5, "Da"), (100, "ppm"), (50, "ppm")]:
    print(f"±{tol} {unit}: {n_matched(mh, PEAKS, tol, unit)}/10 peaks matched")
```

K1C11_LAMFL matches 10/10 peaks at ±1.2 Da, 6/10 at ±0.5 Da, 0/10 at 100 ppm and 0/10 at 50 ppm (Figure 3, left). At a tolerance suited to an internally calibrated MALDI-TOF, the hit disappears entirely.

### 4.5. Target database versus reversed database

The next check counts how many of the ten values match each of the 20,429 human proteins and each of their reversed sequences. At ±1.2 Da the two distributions nearly overlap: the target database has 1 protein matching 10 peaks, 5 matching 9 and 12 matching 8; the reversed database has 1, 3 and 8 (Figure 3, right). The protein matching 10/10 in both is titin, the longest protein in the human proteome at 34,350 residues. Longer proteins have more theoretical peptides, so raw match counts always favor giant proteins; a probability-based score has to account for that chance of random matches. At 100 ppm, no human protein matches more than 1 peak, and the reversed set tops out at 2.

![Left: matched peaks for K1C11_LAMFL by tolerance](/vault-assets/bv-07-khoi-pho-maldi-tof-ms-va-nhan-dang-pr-3-en-dadd94e4.webp)
*Figure 3. Left: matched peaks for K1C11_LAMFL by tolerance. Right: number of human proteins matching 6–10 peaks at ±1.2 Da, target and reversed databases.*

### 4.6. A random baseline

If the ten numbers were random, how many would match? The script builds fake mass sets by adding to each real value an offset drawn from a uniform distribution over ±30 Da. The offset is a real number, so the decimals get scrambled too; the mass range stays the same, but any link to a sequence is gone. Against K1C11_LAMFL alone at ±1.2 Da, 10,000 fake sets matched 2.1 peaks on average, only 1 set reached 8, and none reached 9 or 10. Across the whole human proteome, 988 of 1,000 fake sets had at least one protein matching 10/10 at ±1.2 Da; at 100 ppm, only 7 of 1,000 sets had a protein matching 8 or more peaks (Figure 4).

![Left: peaks matched to K1C11_LAMFL by 10,000 random mass sets at ±1.2 Da](/vault-assets/bv-07-khoi-pho-maldi-tof-ms-va-nhan-dang-pr-4-en-7b3165cc.webp)
*Figure 4. Left: peaks matched to K1C11_LAMFL by 10,000 random mass sets at ±1.2 Da. Right: peaks matched by the top-ranked human protein for 1,000 random sets, at ±1.2 Da and 100 ppm.*

The two halves of Figure 4 say different things. Left: for a protein of about 482 residues, a random 10/10 match almost never happens, just as the Expect of 0.0089 suggests. Right: a raw match count at ±1.2 Da carries almost no information once you compare it against an entire proteome.

## 5. Discussion

### 5.1. Which question does a score of 78 answer?

Section 4.6 confirms what Mascot says: these ten values do not fall randomly around the peptides of K1C11_LAMFL. But "not random" is not the same as "this protein is in the sample." Checks 4.1–4.3 show the peak list lacks the accuracy of a calibrated peptide measurement: errors of several hundred ppm that flip sign, an Ox pair off by 1 Da, and mass defects outside the range of real peptides. A list like that can come from many processes (rounding, copying by hand, or generating values from a sequence and adding noise), and ten numbers alone cannot tell you which. When the input lacks the accuracy the model assumes, the statistical significance computed on it does not turn into a biological conclusion.

### 5.2. Tolerance is the deciding variable

Mascot's help page gives a concrete example. With the same data set, widening the tolerance to ±1.0 Da pushes the score of the correct hit just below the threshold, and at ±2.0 Da the correct hit is no longer at the top (Matrix Science, n.d.-a).

Wide default tolerances have a historical reason. MOWSE in 1993 was designed to tolerate errors of a few daltons so it could work with inexpensive TOF instruments (Pappin et al., 1993); Yates et al. (1993) used a tolerance of 1 amu. Six years later, Clauser et al. (1999) showed the value of ±10 ppm accuracy. Matrix Science (n.d.-b) recommends estimating the error from known calibrant peaks and then adding a safety margin. When the spectrum contains the two trypsin peaks at 842.509 and 2211.104, those are exactly the calibrant peaks to estimate from. Entering ±1.2 Da throws away the information the calibration produced.

### 5.3. Oxidation (M) and how many independent pieces of evidence

Five of the ten matches need Ox. Met oxidizes easily in vitro during sample preparation and analysis (Bettinger et al., 2020), so setting Ox as a variable modification is the usual choice. The cost is that every Met-containing peptide gets extra theoretical masses, which means extra ±1.2 Da windows for a peak to land in.

Ten matches are also not ten independent pieces of evidence. Two peak pairs (1325.1/1341.1 and 1412.1/1427.1) share a peptide. LEAEIATYR (388–396) lies entirely inside MKLEAEIATYR (386–396). Taken together, the ten peaks point to eight distinct peptides in five regions of the sequence. When you read a PMF result, count independent peptides, not just the "Matches" column.

### 5.4. Keratin: contaminant or endogenous protein?

Most contaminants are introduced in the lab itself, from the person doing the work (skin and hair keratin) or from reagents such as trypsin; Hodge et al. (2013) built exclusion lists to reduce them in HPLC-MS/MS. The cRAP database collects about 115 common contaminant proteins in five groups; the "dust and contact" group includes human skin and hair keratins, sheep wool keratins and latex glove proteins (The Global Proteome Machine, n.d.). Not every keratin is a contaminant: Lyngholm et al. (2011) proposed telling endogenous from contaminating cytokeratins in a 2D spot study based on how often they appear. Nawrot et al. (2013) showed that misannotated keratin peptides can lead to wrong interpretations.

The contaminant argument has a testable consequence: keratin shed by the person handling the sample has to be human keratin. The script counted matches for common human skin keratins. At ±1.2 Da, human K1, K10, K9 and K2e match only 2–3/10 peaks; at 100 ppm, 0/10. Of the eight distinct K1C11_LAMFL peptides, only LEAEIATYR appears intact in a human protein (K1C18). These ten peaks do not look like a human keratin fingerprint, and a river lamprey keratin is unlikely to be present in a lab that does not work with that species.

### 5.5. 20% coverage is not the problem

A 20% coverage with a high score is often seen as a contradiction, but ten peptides on a 482-residue protein covering about one fifth of the sequence is normal. A complete digest of K1C11_LAMFL gives 54 tryptic peptides, yet only 32 have an MH⁺ in the 800–3,000 range. The glycine- and serine-rich stretch at 406–466 has no cleavage site at all, so it yields a single 61-residue peptide with an MH⁺ of about 4,985, outside the range PMF usually measures. Matrix Science (n.d.-b) treats sequence coverage as an important criterion, but in this case the suspicious part is not the low coverage. It is a 10/10 match rate at such a wide tolerance.

### 5.6. From PMF to MS/MS and target-decoy

PMF by MALDI-MS, together with sequencing by MS/MS, are the main methods for identifying proteins from 2D gels (Thiede et al., 2005). PMF assumes the spot contains one protein; when it holds a mixture, peaks from several proteins mix together and matching becomes less reliable. MS/MS fragments each precursor ion, giving b- and y-ion series that reflect the sequence (Steen & Mann, 2004), so each spectrum is evidence for one specific peptide.

Target-decoy searching is a simple and effective way to estimate the false-positive rate (Elias & Gygi, 2007), but it works best on large sets of results, such as thousands of MS/MS spectra from one run. For a PMF search with a single hit, a decoy score of 49 against 78 is only a rough check: it rules out the possibility that everything is noise, but it does not prove the hit is right. See also [two-dimensional liquid chromatography coupled to MALDI-TOF/TOF](/en/blog/sac-ky-long-khoi-pho-lc-ms-ms-va-nhan-dang-protein/) and a nano-LC-MS/MS workflow with a keratin-removal step in [the essay on the liver cancer exosome proteome](/en/blog/seminar-nghien-cuu-xac-dinh-he-protein-exosome-trong-benh-nhan-ung-thu-gan-su-du/).

## 6. Brief background: PMF since 1993

PMF only became possible once there were "soft" ionization methods for large biomolecules: MALDI (Karas & Hillenkamp, 1988) and ESI (Fenn et al., 1989). In 1993, at least five groups independently published the idea of searching databases with peptide masses: Pappin et al. (1993) with MOWSE, Henzel et al. (1993) with proteins from two-dimensional gels, Mann et al. (1993), James et al. (1993) with "mass profile fingerprinting," and Yates et al. (1993) with "peptide mass maps." In 1999, Mascot introduced a probability-based score and a simple rule for deciding whether a result is significant (Perkins et al., 1999). Proteomics today relies mostly on LC-MS/MS (Aebersold & Mann, 2003), but PMF is still used in teaching labs and for 2D gel spots. For an overview of the proteomics pipeline, see [proteomics and protein structure](/en/blog/proteomics-va-cau-truc-protein/).

## 7. Checklist, limitations and conclusion

When you read a PMF result, you can walk through these seven points before writing "protein X was identified":

1. **Real error versus the tolerance entered.** Compute Δ (ppm) for the matched peptides and compare it with the error of the calibrant peaks.
2. **Species of the hit.** The hit should fit the source of the sample; if it does not, restrict the taxonomy and search again.
3. **Number of independent peptides.** Merge pairs with and without a modification, and merge nested peptides.
4. **Contaminants.** Check against cRAP; keratin, trypsin and BSA need a look before you interpret anything.
5. **Decoy.** Record the best decoy hit, and remember that with a single hit this is only a rough check.
6. **Database version.** Record the name, version and number of sequences, because the threshold depends on N.
7. **Record every parameter needed to reproduce the search.** Enzyme, modifications, tolerance, mass type, search date, software version.

Applied to the case here, points 1, 2 and 3 all fail.

These checks have limits. There is no raw spectrum, no intensities, no full peak list, and no record of which spot the sample came from. The re-analysis script only counts matched peaks and does not compute a Mowse score; the tolerance, taxonomy and modification matrix has not been rerun in Mascot or ProteinProspector MS-Fit. The numbers in sections 4.3–4.6 come from calculations on the human proteome, not on all of SwissProt.

A score of 78 tells you the ten numbers do not fall randomly around the peptides of K1C11_LAMFL; it does not tell you the sample contains lamprey keratin. To get an identification, you need a peak list measured to within a few tens of ppm with the two trypsin peaks as internal calibrants, a matching tolerance (about 50 ppm), a taxonomy set to the sample's source, and at least one MS/MS spectrum confirming the sequence.

## Frequently asked questions

**What Mascot score is significant?** There is no fixed number. The threshold is $-10\log_{10}(0.05/N)$, so it depends on how many sequences were searched: about 70 for the full SwissProt, lower when you restrict the search to one species. Mascot prints the threshold right on the results page.

**Why does keratin show up so often in proteomics results?** Keratin from the skin and hair of the person doing the work is a common contaminant (Hodge et al., 2013). A human keratin hit should be checked as a contaminant; a keratin hit from a species unrelated to the sample is a sign that the search parameters or the input data have a problem.

## References

Aebersold, R., & Mann, M. (2003). Mass spectrometry-based proteomics. *Nature, 422*(6928), 198–207. https://doi.org/10.1038/nature01511

Bettinger, J. Q., Welle, K. A., Hryhorenko, J. R., & Ghaemmaghami, S. (2020). Quantitative analysis of in vivo methionine oxidation of the human proteome. *Journal of Proteome Research, 19*(2), 624–633. https://doi.org/10.1021/acs.jproteome.9b00505

Clauser, K. R., Baker, P., & Burlingame, A. L. (1999). Role of accurate mass measurement (±10 ppm) in protein identification strategies employing MS or MS/MS and database searching. *Analytical Chemistry, 71*(14), 2871–2882. https://doi.org/10.1021/ac9810516

DeLaney, K., Phetsanthad, A., & Li, L. (2022). Advances in high-resolution MALDI mass spectrometry for neurobiology. *Mass Spectrometry Reviews, 41*(2), 194–214. https://doi.org/10.1002/mas.21661

Elias, J. E., & Gygi, S. P. (2007). Target-decoy search strategy for increased confidence in large-scale protein identifications by mass spectrometry. *Nature Methods, 4*(3), 207–214. https://doi.org/10.1038/nmeth1019

Fenn, J. B., Mann, M., Meng, C. K., Wong, S. F., & Whitehouse, C. M. (1989). Electrospray ionization for mass spectrometry of large biomolecules. *Science, 246*(4926), 64–71. https://doi.org/10.1126/science.2675315

Henzel, W. J., Billeci, T. M., Stults, J. T., Wong, S. C., Grimley, C., & Watanabe, C. (1993). Identifying proteins from two-dimensional gels by molecular mass searching of peptide fragments in protein sequence databases. *Proceedings of the National Academy of Sciences, 90*(11), 5011–5015. https://doi.org/10.1073/pnas.90.11.5011

Hodge, K., ten Have, S., Hutton, L., & Lamond, A. I. (2013). Cleaning up the masses: Exclusion lists to reduce contamination with HPLC-MS/MS. *Journal of Proteomics, 88*, 92–103. https://doi.org/10.1016/j.jprot.2013.02.023

James, P., Quadroni, M., Carafoli, E., & Gonnet, G. (1993). Protein identification by mass profile fingerprinting. *Biochemical and Biophysical Research Communications, 195*(1), 58–64. https://doi.org/10.1006/bbrc.1993.2009

Karas, M., & Hillenkamp, F. (1988). Laser desorption ionization of proteins with molecular masses exceeding 10,000 daltons. *Analytical Chemistry, 60*(20), 2299–2301. https://doi.org/10.1021/ac00171a028

Lyngholm, M., Vorum, H., Nielsen, K., Ehlers, N., & Honoré, B. (2011). Attempting to distinguish between endogenous and contaminating cytokeratins in a corneal proteomic study. *BMC Ophthalmology, 11*, 3. https://doi.org/10.1186/1471-2415-11-3

Mann, M., Højrup, P., & Roepstorff, P. (1993). Use of mass spectrometric molecular weight information to identify proteins in sequence databases. *Biological Mass Spectrometry, 22*(6), 338–345. https://doi.org/10.1002/bms.1200220605

Matrix Science. (n.d.-a). *Mascot help: Scoring*. Retrieved December 26, 2026, from https://www.matrixscience.com/help/scoring_help.html

Matrix Science. (n.d.-b). *Mascot help: Peptide mass fingerprint*. Retrieved December 26, 2026, from https://www.matrixscience.com/help/pmf_help.html

Nawrot, R., Barylski, J., & Schulze, W. X. (2013). Incorrectly annotated keratin derived peptide sequences lead to misleading MS/MS data interpretation. *Journal of Proteomics, 91*, 270–273. https://doi.org/10.1016/j.jprot.2013.07.009

Pappin, D. J., Hojrup, P., & Bleasby, A. J. (1993). Rapid identification of proteins by peptide-mass fingerprinting. *Current Biology, 3*(6), 327–332. https://doi.org/10.1016/0960-9822(93)90195-T

Perkins, D. N., Pappin, D. J. C., Creasy, D. M., & Cottrell, J. S. (1999). Probability-based protein identification by searching sequence databases using mass spectrometry data. *Electrophoresis, 20*(18), 3551–3567. https://doi.org/10.1002/(SICI)1522-2683(19991201)20:18<3551::AID-ELPS3551>3.0.CO;2-2

Shevchenko, A., Wilm, M., Vorm, O., & Mann, M. (1996). Mass spectrometric sequencing of proteins from silver-stained polyacrylamide gels. *Analytical Chemistry, 68*(5), 850–858. https://doi.org/10.1021/ac950914h

Steen, H., & Mann, M. (2004). The ABC's (and XYZ's) of peptide sequencing. *Nature Reviews Molecular Cell Biology, 5*(9), 699–711. https://doi.org/10.1038/nrm1468

The Global Proteome Machine. (n.d.). *cRAP: common Repository of Adventitious Proteins*. Retrieved December 26, 2026, from https://www.thegpm.org/crap/

Thiede, B., Höhenwarter, W., Krah, A., Mattow, J., Schmid, M., Schmidt, F., & Jungblut, P. R. (2005). Peptide mass fingerprinting. *Methods, 35*(3), 237–247. https://doi.org/10.1016/j.ymeth.2004.08.015

UniProt Consortium. (2026). *UniProtKB release 2026_04: Q8AWA7 (K1C11_LAMFL), P00761 (TRYP_PIG) and the reviewed human proteome (20,429 sequences)*. Retrieved December 26, 2026, from https://rest.uniprot.org/uniprotkb/Q8AWA7.fasta

Yates, J. R., Speicher, S., Griffin, P. R., & Hunkapiller, T. (1993). Peptide mass maps: A highly informative approach to protein identification. *Analytical Biochemistry, 214*(2), 397–408. https://doi.org/10.1006/abio.1993.1514
