---
title: 'Complement in Liver Cancer EVs: Reading Dong et al. (2022) Against MISEV2023'
type: article
tags:
  - article
  - biology
  - extracellular-vesicles
  - proteomics
  - hepatocellular-carcinoma
section: Sinh học
folder: Sinh học / Biology Project and Lab Report / Proteomics and Structural Biology
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Sinh học/BV - 09 - Hệ protein exosome ung
  thư gan (Slide) (EN).md
url: >-
  /en/blog/slide-nghien-cuu-xac-dinh-he-protein-exosome-trong-benh-nhan-ung-thu-gan/
topic: biology
updated: '2026-12-26'
date: '2026-12-26'
status: draft
order: 9
lang: en
translationUrl: >-
  /blog/slide-nghien-cuu-xac-dinh-he-protein-exosome-trong-benh-nhan-ung-thu-gan/
translationTitle: >-
  Bổ thể trong túi ngoại bào ung thư gan: đọc phản biện Dong et al. (2022) theo
  MISEV2023
description: >-
  A critical reading of a plasma extracellular vesicle (exosome) study of
  complement in liver cancer against MISEV2023: PEG, corona, stats, 8 questions.
isIndex: false
---
Dong et al. (2022) reported that four complement proteins, C1QB, C1QC, C4BPA and C4BPB, are elevated in plasma extracellular vesicles (EVs) from patients with hepatocellular carcinoma (HCC), and proposed them as potential molecular markers. The catch is that complement and fibrinogen belong to MISEV2023's group of "blood-derived corona proteins" (Welsh et al., 2024). The EVs in the study were also isolated by polyethylene glycol (PEG) precipitation, the method that gave the least pure preparations among those compared (Lobb et al., 2015). The discovery phase used only 3 pooled samples per group, selected 27 differential proteins out of 281 at an unadjusted p < 0.05, and reported no ROC/AUC. This article re-reads the study through three questions and ends with 8 questions you can use to appraise any plasma EV biomarker paper.

<div class="callout callout-note">
<p class="callout-title">Quick summary</p>

- Question 1: PEG precipitation plus TEM, NTA and three positive markers does not rule out complement being co-isolated plasma protein or corona.
- Question 2: 3 pools vs 3, unadjusted p values, no AUC: a discovery-phase study in the sense of Pepe et al. (2001).
- Question 3: F13A1 and COLEC11, the "HCC-only" proteins, have very little independent evidence and both have sources in blood.
- Bottom line: the four complement proteins are candidates worth testing, not biomarkers yet.

</div>

## 1. Background: why a plasma EV paper deserves a second look

Alpha-fetoprotein (AFP) is still the main serum marker in HCC surveillance, yet more than 40% of HCC cases have normal AFP (Singal et al., 2023); Dong et al. (2022) open their paper with exactly this gap. EVs are lipid bilayer-enclosed particles released by cells (Welsh et al., 2024); for an overview of EV proteomics in liver cancer, see the [review of ten studies](/en/blog/seminar-nghien-cuu-xac-dinh-he-protein-exosome-trong-benh-nhan-ung-thu-gan-su-du/).

The difficulty is the sample matrix. Plasma protein concentrations span more than 10 orders of magnitude, from albumin down to the rarest proteins measured in the clinic (Anderson & Anderson, 2002). MISEV2023, the International Society for Extracellular Vesicles (ISEV) minimal-information guidelines for EV research, notes that blood contains cells, platelets, lipoproteins and free proteins such as albumin, immunoglobulins and fibrinogen, all of which can be co-isolated with EVs (Welsh et al., 2024). So a protein "found in EVs" has at least three ways of ending up in the tube (Figure 1).

```mermaid
flowchart TB
    P["Protein X found in<br/>a plasma EV preparation"] --> A["Luminal cargo<br/>(packaged by the cell)"]
    P --> B["Surface corona<br/>(bound after EVs enter blood)"]
    P --> C["Co-isolated<br/>(lipoproteins, protein aggregates,<br/>platelet fragments)"]
```
*Figure 1. Three possible origins of a protein in a plasma EV preparation. Drawn after Welsh et al. (2024) and Tóth et al. (2021).*

On terminology, MISEV2023 recommends "EV" over "exosome" unless the vesicles have been shown to come from the endosomal pathway (Welsh et al., 2024). Dong et al. (2022) call their material small EVs (sEVs); this article uses "EV" and keeps "exosome" only when naming the topic.

## 2. What the study reports

Dong et al. (2022) collected plasma from 28 patients with histologically confirmed HCC and 22 controls in Guilin, China. EDTA blood was centrifuged at 500 × g and then 2000 × g to remove cells, then at 10,000 × g and 12,000 × g to remove debris. EVs were precipitated with a commercial PEG reagent (RiboBio) for 30 minutes at 4 °C and collected by centrifugation at 15,000 × g for 2 minutes.

EV characterization consisted of transmission electron microscopy (TEM), which showed spherical and cup-shaped particles; nanoparticle tracking analysis (NTA), which gave a mean size of 147.5 nm and a range of 17.5–300 nm; and a Western blot positive for CD63, CD81 and TSG101 and negative for Calnexin, compared against HepG2 cell lysate. From these three results the authors concluded that the kit isolated EVs "efficiently and accurately."

**Table 1.** Study design of Dong et al. (2022)

| Phase | Sample size | Unit of analysis | Method | Statistics |
|---|---|---|---|---|
| Discovery | 21 HCC, 15 controls | 3 pools per group (7 HCC or 5 controls per pool) | label-free nano-LC-MS/MS | fold change ≥ 1.5 or < 0.66 and t-test p < 0.05 |
| Technical check | the same pools | pool | Western blot, 4 complement proteins | p < 0.05 (C4BPB p < 0.01) |
| Verification | 7 HCC, 7 controls | individual | Western blot, 4 complement proteins | p < 0.0001 to < 0.001 |

The authors pooled samples to remove between-individual variation and to save cost. They identified 335 proteins and quantified 281; 54 were differentially expressed proteins (DEPs) by the fold-change threshold, and 27 of those had p < 0.05 (SDEPs): 13 up, 14 down. The top KEGG pathway was "complement and coagulation cascades." The STRING network showed a complement cluster (C1QB, C1QC, C4BPA, C4BPB) and a coagulation cluster (F13B, FGA, FGB, FGG).

```mermaid
flowchart TB
    A["28 HCC, 22 controls"] --> B["Discovery: 21 HCC, 15 controls"]
    A --> C["Verification: 7 HCC, 7 controls"]
    B --> D["3 pools per group<br/>label-free LC-MS/MS"]
    D --> E["335 proteins, 54 DEPs, 27 SDEPs<br/>KEGG, STRING"]
    E --> F["Western blot, 4 complement proteins<br/>on pools and on 7 vs 7"]
    C --> F
```
*Figure 2. Study design of Dong et al. (2022), redrawn from the Methods and Results sections.*

The authors concluded that the four complement proteins "may be potential molecular markers." The next three sections test that conclusion.

## 3. Question 1: are complement proteins EV cargo or plasma proteins along for the ride?

### 3.1. What PEG precipitation brings down

PEG lowers the solubility of large particles and molecules so that they precipitate; nothing about this mechanism is specific to membrane vesicles. MISEV2023 points out that many "exosome purification" kits based on precipitation yield neither pure exosomes nor pure EVs, but a mixture of extracellular particles (Welsh et al., 2024). In human plasma, Lobb et al. (2015) found that precipitation gave the least pure preparations, while size-exclusion chromatography (SEC) performed on par with density gradients. Brennan et al. (2020) found that the choice of method clearly affected how much lipoprotein (APOB, APOE) and protein contaminated EVs from serum.

Spinning at 10,000 and 12,000 × g removes debris and large vesicles, but not soluble proteins or lipoproteins; whatever precipitates with the EVs goes straight into the mass spectrometer.

<div class="callout callout-warning">
<p class="callout-title">Three positive markers are not proof of purity</p>

CD63, CD81 and TSG101 show that a preparation **contains** EVs, not that it contains **only** EVs.

</div>

### 3.2. Complement and fibrinogen are the plasma background

C1q is the recognition molecule that starts the classical complement pathway and is made of three chain types, A, B and C (C1QA, C1QB, C1QC); it circulates with the two proteases C1r and C1s as the C1 complex. C4BP (C4b-binding protein, made of C4BPA and C4BPB chains) works the other way: it acts as a cofactor for factor I to cleave C4b and speeds the decay of the C3 convertase (Merle et al., 2015). Most complement proteins are made by the liver, but C1q comes mainly from dendritic cells, monocytes and macrophages (Merle et al., 2015). UniProt lists plasma C4BPA as sitting on chylomicrons (UniProt Consortium, n.d.-a), a type of lipoprotein. All four proteins are therefore present in healthy human plasma, and C4BPA travels with exactly the kind of particle that PEG precipitation pulls down.

Complement and fibrinogen are also familiar faces on the reference two-dimensional gel map of human plasma. According to the SWISS-2DPAGE database (Hoogland et al., 2004), C3, C4, factor B and the fibrinogen β chain all have spots on the PLASMA_HUMAN map (see also [two-dimensional electrophoresis of plasma](/en/blog/dien-di-hai-chieu-2d-page/)). When a list of "EV signatures" overlaps heavily with the plasma map, contamination should be the first question.

### 3.3. Corona: when the contaminant becomes part of the EV

Tóth et al. (2021) incubated freshly released EVs from THP1 cells and from platelets in EV-depleted plasma, then isolated them again. After incubation the EVs had a higher density and carried many new proteins; the nine shared corona proteins were ApoA1, ApoB, ApoC3, ApoE, complement factors 3 and 4B, the fibrinogen α chain and two immunoglobulin γ heavy chains. Beyond a thin corona, whole aggregates of plasma protein also stuck to the EV surface.

MISEV2023 reflects this in its Table 3: group 3a is lipoproteins (apolipoproteins), and group 5a is "blood-derived corona proteins," which include apolipoproteins, complement and fibrinogen (Welsh et al., 2024). Dong et al. (2022) found both of the clusters that typify group 5a: complement and fibrinogen.

The other side has a case too. Karasu et al. (2018) reviewed many functional links between EVs and the complement system. MISEV2023 suggests that some co-isolated molecules may form a functional corona (Welsh et al., 2024). Tóth et al. (2021) also found that corona-coated EVs could activate dendritic cells, while protein aggregates without EVs could not. The fair conclusion is that the data **cannot yet distinguish** cargo, corona and co-isolated material, and do not prove contamination either.

### 3.4. Checking against the MISEV2023 checklist

**Table 2.** MISEV2023 checks in Dong et al. (2022)

| MISEV2023 item | Dong et al. (2022) |
|---|---|
| Transmembrane markers (group 1) | yes: CD63, CD81 |
| Cytosolic markers (group 2) | yes: TSG101 |
| Endoplasmic reticulum negative marker (group 4c) | yes: Calnexin negative |
| Particle morphology and size | yes: TEM, NTA |
| Lipoprotein and albumin markers (group 3) | not found in the paper |
| Assessment of platelet depletion | not found in the paper |
| Orthogonal isolation method | no |
| Comparison with whole plasma or EV-depleted fraction | no |

*Sources: Welsh et al. (2024); Dong et al. (2022).*

The four "yes" rows answer "are there EVs?"; only the four "no" rows would answer "what else is there besides EVs?" MISEV2023 treats platelets as a major confounder for blood EVs, notes that the degree of platelet depletion often goes unreported, and recommends that biomarker studies also test material not enriched for EVs (Welsh et al., 2024). A negative Calnexin result only says there is little endoplasmic reticulum debris; it says nothing about lipoproteins or plasma proteins.

One more detail: NTA gave a range of 17.5–300 nm, while MISEV2018 suggests that "small EVs" be defined with a specific size range, for example < 100 nm or < 200 nm (Théry et al., 2018). Part of the preparation falls outside "small."

### 3.5. The fix: SEC and combined methods

SEC separates by size: particles larger than the gel pores elute first, soluble proteins later. Böing et al. (2014) used Sepharose CL-2B on platelet-free supernatant from platelet concentrates and found that fractions 9–12 contained EVs but less than 5% of HDL and less than 1% of protein. Karimi et al. (2018) ran SEC on human plasma: most particles eluted in fractions 8–12 and most protein in fractions 11–28. SEC alone still lets lipoproteins through. Lipoproteins drop sharply only when a density cushion is added. The steps for running a SEC column with plasma are covered in [isolating plasma EVs by SEC](/en/blog/phan-tach-exosome-va-cac-bong-ngoai-bao-tu-huyet-tuong-nguoi/).

For Dong et al. (2022), the decisive test is to re-isolate the same samples by SEC, or SEC plus a density cushion, and then measure C1q and C4BP. If the four proteins are still higher in the HCC group once free protein and lipoproteins have been sharply reduced, the EV hypothesis gets much stronger; if the signal disappears, it most likely came from co-precipitated plasma.

## 4. Question 2: is the statistical design strong enough for a "biomarker"?

### 4.1. Pooling

Pooling reduces biological variation, but it changes the statistical unit: in the discovery phase, n is 3 pools per group, not 21 and 15 people. Karp and Lilley (2009) found no systematic bias from pooling in DIGE experiments. Even so, they stress that biological and technical variance must be separated when calculating sample size, and that the more people go into each pool, the more people are needed in total. Pools also hide extreme values. A single patient with a lot of plasma protein carried over can push up the whole pool. MISEV2023 asks for pooling to be reported in detail and recommends re-testing on individual samples (Welsh et al., 2024); Dong et al. (2022) did this for the four complement proteins.

### 4.2. Multiple testing

Proteins were selected by fold change and Student's t-test p < 0.05; Benjamini–Hochberg adjustment is mentioned only for the GO/KEGG enrichment analysis (Dong et al., 2022). That procedure controls the false discovery rate (FDR), the proportion of false positives among the results declared significant (Benjamini & Hochberg, 1995).

If none of the 281 proteins truly differed and the tests were independent, the expected number of proteins with p < 0.05 by chance would be $m \times \alpha = 281 \times 0.05 \approx 14$. The code below simulates this 2,000 times.

```python
import numpy as np
from scipy import stats

rng = np.random.default_rng(2022)
m, n, alpha, runs = 281, 3, 0.05, 2000   # 281 proteins, 3 pools per group

def bh(p):
    """Benjamini–Hochberg adjustment."""
    order = np.argsort(p)
    q = p[order] * len(p) / np.arange(1, len(p) + 1)
    q = np.minimum.accumulate(q[::-1])[::-1]
    out = np.empty_like(q)
    out[order] = np.minimum(q, 1)
    return out

n_p, n_bh = [], []
for _ in range(runs):
    # Assumption: no protein truly differs, proteins are independent
    hcc = rng.normal(0, 1, size=(m, n))
    control = rng.normal(0, 1, size=(m, n))
    p = stats.ttest_ind(hcc, control, axis=1).pvalue
    n_p.append((p < alpha).sum())
    n_bh.append((bh(p) < alpha).sum())

n_p, n_bh = np.array(n_p), np.array(n_bh)
print("Mean number with p < 0.05:", n_p.mean().round(2))
print("95% range:", np.percentile(n_p, [2.5, 97.5]))
print("Share of runs with >= 27:", (n_p >= 27).mean())
print("Share of runs with at least 1 protein passing BH:", (n_bh > 0).mean())
```

Result: an average of 14.03 proteins with p < 0.05 per run, 95% of runs between 7 and 22, and only 0.05% of runs reaching 27 or more (Figure 3). After Benjamini–Hochberg adjustment, only 5.3% of simulated runs still had at least one "significant" protein, so the adjustment removed nearly all the false positives.

![Number of proteins with p < 0.05 in 2,000 simulated experiments in which no protein truly differs (simulated data, proteins assumed independent)](/vault-assets/bv-09-he-protein-exosome-ung-thu-gan-slide-1-en-df9a5c5a.webp)
*Figure 3. Number of proteins with p < 0.05 in 2,000 simulated experiments in which no protein truly differs (simulated data, proteins assumed independent).*

The simulation cuts both ways. A count of 27 lies outside the chance range, so the data probably contain a real signal. But up to about half of those 27 could be false positives, and there is no way to tell which ones. The figure of 14 is an upper bound that applies when no protein differs at all; the accompanying fold-change threshold also pulls it down. On the other hand, proteins are not independent. Complement proteins move together, and so do fibrinogen chains, so a shared cause, such as different amounts of carried-over plasma protein in the two groups, can push an entire cluster past the threshold. To find out how many of the 27 survive adjustment, you need the raw p value for each protein, fed into the `bh()` function above.

### 4.3. Verification

Western blotting the same discovery pools is only a technical check: a different measurement on the same samples. The 7 vs 7 comparison is independent of the discovery set (28 = 21 + 7; 22 = 15 + 7), and its p values are very small: below 0.0001 for C1QB, C1QC and C4BPA, below 0.001 for C4BPB.

But the paper reports only p values for band density. There is no ROC curve, AUC, sensitivity, specificity or confidence interval. There is no comparison with AFP. Nor does the paper say whether band quantification was blinded. A small p value only says that the two group means differ. AUC gives the probability that a randomly chosen patient scores higher than a randomly chosen control, and a test meant for individual people needs exactly that number. The Western blots loaded equal amounts of protein by BCA assay. If the preparation is full of plasma protein, total protein reflects contamination more than EV quantity. MISEV2023 asks authors to report how they normalized: by total protein, starting sample volume or particle number (Welsh et al., 2024).

### 4.4. The control group

The paper uses several names for this group: "control patients without liver cancer" in the Methods, "healthy controls" and "normal controls" in the Results (Dong et al., 2022). Participant characteristics are in a supplementary table. The main text does not mention chronic hepatitis or cirrhosis, even though that is precisely the population a test must tell apart from HCC, because HCC surveillance targets people with cirrhosis (Singal et al., 2023). If the controls were healthy, inflammatory and acute-phase proteins could differ because of underlying liver disease rather than cancer. That is a hypothesis to be tested.

The authors acknowledge their own limits: the small sample and pooled design kept them from analyzing links with tumor features such as differentiation grade or TNM stage (Dong et al., 2022).

### 4.5. Where it sits on the biomarker pipeline

Pepe et al. (2001) divide the development of biomarkers for early cancer detection into five phases: preclinical exploration; clinical assay development for established disease, where the ROC curve is estimated; retrospective longitudinal studies on stored specimens; prospective screening; and cancer control. Dong et al. (2022) sit in phase 1: finding candidates, with no ROC estimated yet. Rifai et al. (2006) describe six components: candidate discovery, qualification, verification, assay optimization, validation and commercialization; on this article's reading, the four complement proteins have passed the first step and part of the second.

**Table 3.** What the statistics do and do not cover

| Item | Dong et al. (2022) |
|---|---|
| Statistical unit in discovery | pool, n = 3 per group |
| FDR when selecting proteins | not stated |
| Verification in other individuals | 7 vs 7, Western blot |
| ROC/AUC, sensitivity, specificity | no |
| Chronic liver disease controls | not stated |
| Comparison with AFP | no |

Sensitivity and ROC are explained in the classification problem, and p values and multiple testing in hypothesis testing.

## 5. Question 3: F13A1 and COLEC11, the two "HCC-only" proteins

### 5.1. What "only" means in label-free data

Dong et al. (2022) identified 293 proteins in the control group, 296 in the HCC group and 272 shared by both. That leaves 24 proteins seen only in HCC and 21 seen only in controls (Figure 4). Even within one group, only 78.2% (controls) and 79.7% (HCC) of proteins were present in all three pools; roughly one in five was missing from at least one pool.

![Number of proteins seen only in controls, shared by both groups, and seen only in HCC, taken from the Venn diagram in Dong et al](/vault-assets/bv-09-he-protein-exosome-ung-thu-gan-slide-2-en-c73a55ba.webp)
*Figure 4. Number of proteins seen only in controls, shared by both groups, and seen only in HCC, taken from the Venn diagram in Dong et al. (2022). The diagram totals 317 proteins, fewer than the 335 proteins identified in the text; the paper does not explain the difference.*

Not detected does not mean absent. Missing values in label-free proteomics arise for different reasons, and each kind needs its own handling (Lazar et al., 2016). A protein can be missing because its concentration is below the detection limit, or simply because none of its peptides were picked for fragmentation in that run: in data-dependent acquisition (DDA), the instrument fragments only a small fraction of the eluting peptides (Michalski et al., 2011). Of the 24 proteins, only F13A1 and COLEC11 were present in all three HCC pools. "Present in 3/3 HCC pools, 0/3 control pools" is weak evidence when each group has only three pools. In the other direction there are 21 "control-only" proteins, though it is unclear how many of them were in all three pools, and nobody treats those as markers of health.

### 5.2. COLEC11

Collectin-11 (CL-11, CL-K1) is a soluble lectin found in serum that takes part in the lectin pathway of complement (Selman & Hansen, 2012). Bayarri-Olmos et al. (2015) measured CL-K1 in the serum of healthy people and found its levels linked to genetic variants of COLEC11. A normal serum protein that turns up in a PEG preparation also has to be considered as a possible co-isolate.

Evidence for COLEC11 in HCC is very thin. A PubMed search for "COLEC11 hepatocellular carcinoma" (November 11 and 12, 2026) returned a single result: Yu et al. (2021) included COLEC11 in a 9-gene prognostic signature, built from TCGA/GEO expression data, to predict early recurrence after R0 liver resection. That is mRNA in tissue, not protein in EVs. Wang et al. (2023) showed that CL-11 promotes cancer cell proliferation, mainly in melanoma models.

### 5.3. F13A1

A PubMed search for "F13A1 hepatocellular carcinoma" (same dates) returned nothing. Coagulation factor XIII circulates as a tetramer of two catalytic A subunits (FXIII-A, gene F13A1) and two carrier B subunits (FXIII-B, gene F13B) (Bagoly et al., 2012; UniProt Consortium, n.d.-b). Dong et al. (2022) also found F13B in the coagulation cluster, which means both halves of the plasma complex were in the preparation.

The two sources Dong et al. (2022) cite to link F13A1 with cancer actually point to sources outside the tumor. Ercan et al. (2021) found F13A1 in the platelet proteome of lung cancer patients, with an increase in a 55 kDa cleavage fragment. Peltier et al. (2018) found the serum activation peptide AP-F13A1 **decreased**, not increased, in patients with colorectal cancer. Lu et al. (2026) found that F13A1+ macrophages predominate in livers with metabolic dysfunction-associated steatohepatitis (MASH). F13A1 in a plasma EV preparation could therefore come from plasma, platelets or macrophages, which brings us straight back to question 1.

## 6. What would be convincing: design for the next study

A critique is useful when it names the experiment that would change the conclusion. Each proposal below fills a "missing" cell in Table 2 or Table 3.

1. **Orthogonal isolation**: SEC, or SEC combined with a density gradient (Böing et al., 2014; Karimi et al., 2018; Welsh et al., 2024).
2. **Report contaminants**: APOA1, APOB, albumin and the degree of platelet depletion (Welsh et al., 2024).
3. **Measure C1q and C4BP side by side in whole plasma and in the EV-depleted fraction**. If the HCC/control ratio in whole plasma rises as much as in EVs, the EVs add no information (Welsh et al., 2024).
4. **Analyze individuals instead of pools, and adjust for FDR** when selecting proteins (Benjamini & Hochberg, 1995; Karp & Lilley, 2009).
5. **Include cirrhosis and chronic hepatitis controls; report ROC/AUC with confidence intervals; compare and combine with AFP; add an external validation cohort** (Pepe et al., 2001; Rifai et al., 2006; Singal et al., 2023).
6. **Locate the proteins**: in the lumen, in the membrane or stuck to the outside. MISEV2023 recommends planning topology assays at the design stage (Welsh et al., 2024); Cvjetkovic et al. (2016) combined proteinase treatment with biotin labeling and found that many proteins of cytosolic origin were in fact on the EV surface. Complement proteins that are fully digested by proteinase while the membrane stays intact most likely sit outside the vesicle.

## 7. Conclusion

Dong et al. (2022) offer a list of candidates worth following and a reasonable hypothesis about EVs and complement in HCC. The claim that "complement in EVs is an HCC marker" goes beyond the data: the isolation method does not rule out co-isolated plasma proteins, the statistics stop at the discovery phase, and both "HCC-only" proteins have sources in blood. When you read an EV paper based on blood, ask "is this protein abundant in plasma?" before asking "what does this protein mean biologically?"

<div class="callout callout-example">
<p class="callout-title">8 questions to ask of a plasma EV biomarker paper</p>

1. How were the EVs isolated, and was there an orthogonal method?
2. Were lipoprotein and albumin markers reported?
3. How thoroughly were platelets removed?
4. Is the statistical unit a pool or an individual?
5. Was FDR adjusted when proteins were selected?
6. Who are the controls: healthy people or patients with chronic liver disease?
7. Is there ROC/AUC in a separate validation cohort?
8. What does the same protein look like in whole plasma?

</div>

## References

Anderson, N. L., & Anderson, N. G. (2002). The human plasma proteome: History, character, and diagnostic prospects. *Molecular & Cellular Proteomics, 1*(11), 845–867. https://doi.org/10.1074/mcp.R200007-MCP200

Bagoly, Z., Koncz, Z., Hársfalvi, J., & Muszbek, L. (2012). Factor XIII, clot structure, thrombosis. *Thrombosis Research, 129*(3), 382–387. https://doi.org/10.1016/j.thromres.2011.11.040

Bayarri-Olmos, R., Hansen, S., Henriksen, M. L., Storm, L., Thiel, S., Garred, P., & Munthe-Fog, L. (2015). Genetic variation of COLEC10 and COLEC11 and association with serum levels of collectin liver 1 (CL-L1) and collectin kidney 1 (CL-K1). *PLOS ONE, 10*(2), e0114883. https://doi.org/10.1371/journal.pone.0114883

Benjamini, Y., & Hochberg, Y. (1995). Controlling the false discovery rate: A practical and powerful approach to multiple testing. *Journal of the Royal Statistical Society: Series B (Methodological), 57*(1), 289–300. https://doi.org/10.1111/j.2517-6161.1995.tb02031.x

Böing, A. N., van der Pol, E., Grootemaat, A. E., Coumans, F. A. W., Sturk, A., & Nieuwland, R. (2014). Single-step isolation of extracellular vesicles by size-exclusion chromatography. *Journal of Extracellular Vesicles, 3*, 23430. https://doi.org/10.3402/jev.v3.23430

Brennan, K., Martin, K., FitzGerald, S. P., O'Sullivan, J., Wu, Y., Blanco, A., Richardson, C., & Mc Gee, M. M. (2020). A comparison of methods for the isolation and separation of extracellular vesicles from protein and lipid particles in human serum. *Scientific Reports, 10*(1), 1039. https://doi.org/10.1038/s41598-020-57497-7

Cvjetkovic, A., Jang, S. C., Konečná, B., Höög, J. L., Sihlbom, C., Lässer, C., & Lötvall, J. (2016). Detailed analysis of protein topology of extracellular vesicles: Evidence of unconventional membrane protein orientation. *Scientific Reports, 6*, 36338. https://doi.org/10.1038/srep36338

Dong, W., Xia, Z., Chai, Z., Qiu, Z., Wang, X., Yang, Z., Wang, J., Zhang, T., Zhang, Q., & Jin, J. (2022). Proteomic analysis of small extracellular vesicles from the plasma of patients with hepatocellular carcinoma. *World Journal of Surgical Oncology, 20*(1), 387. https://doi.org/10.1186/s12957-022-02849-y

Ercan, H., Mauracher, L. M., Grilz, E., Hell, L., Hellinger, R., Schmid, J. A., Moik, F., Ay, C., Pabinger, I., & Zellner, M. (2021). Alterations of the platelet proteome in lung cancer: Accelerated F13A1 and ER processing as new actors in hypercoagulability. *Cancers, 13*(9), 2260. https://doi.org/10.3390/cancers13092260

Hoogland, C., Mostaguir, K., Sanchez, J.-C., Hochstrasser, D. F., & Appel, R. D. (2004). SWISS-2DPAGE, ten years later. *Proteomics, 4*(8), 2352–2356. https://doi.org/10.1002/pmic.200300830

Karasu, E., Eisenhardt, S. U., Harant, J., & Huber-Lang, M. (2018). Extracellular vesicles: Packages sent with complement. *Frontiers in Immunology, 9*, 721. https://doi.org/10.3389/fimmu.2018.00721

Karimi, N., Cvjetkovic, A., Jang, S. C., Crescitelli, R., Hosseinpour Feizi, M. A., Nieuwland, R., Lötvall, J., & Lässer, C. (2018). Detailed analysis of the plasma extracellular vesicle proteome after separation from lipoproteins. *Cellular and Molecular Life Sciences, 75*(15), 2873–2886. https://doi.org/10.1007/s00018-018-2773-4

Karp, N. A., & Lilley, K. S. (2009). Investigating sample pooling strategies for DIGE experiments to address biological variability. *Proteomics, 9*(2), 388–397. https://doi.org/10.1002/pmic.200800485

Lazar, C., Gatto, L., Ferro, M., Bruley, C., & Burger, T. (2016). Accounting for the multiple natures of missing values in label-free quantitative proteomics data sets to compare imputation strategies. *Journal of Proteome Research, 15*(4), 1116–1125. https://doi.org/10.1021/acs.jproteome.5b00981

Lobb, R. J., Becker, M., Wen, S. W., Wong, C. S. F., Wiegmans, A. P., Leimgruber, A., & Möller, A. (2015). Optimized exosome isolation protocol for cell culture supernatant and human plasma. *Journal of Extracellular Vesicles, 4*, 27031. https://doi.org/10.3402/jev.v4.27031

Lu, Q., Ong, M., Yi, X., Xing, M., Tian, X., Zhang, K., Lu, L., Wang, H., Lin, X., Fang, J., Mu, A., Cao, J., Jiang, J., Gao, F., Li, H., Wang, B., & Ling, Q. (2026). F13A1-mediated macrophage activation promotes MASH progression via the PKM2/HIF1A pathway. *Advanced Science, 13*(13), e18128. https://doi.org/10.1002/advs.202518128

Merle, N. S., Church, S. E., Fremeaux-Bacchi, V., & Roumenina, L. T. (2015). Complement system part I – Molecular mechanisms of activation and regulation. *Frontiers in Immunology, 6*, 262. https://doi.org/10.3389/fimmu.2015.00262

Michalski, A., Cox, J., & Mann, M. (2011). More than 100,000 detectable peptide species elute in single shotgun proteomics runs but the majority is inaccessible to data-dependent LC−MS/MS. *Journal of Proteome Research, 10*(4), 1785–1793. https://doi.org/10.1021/pr101060v

Peltier, J., Roperch, J.-P., Audebert, S., Borg, J.-P., & Camoin, L. (2018). Activation peptide of the coagulation factor XIII (AP-F13A1) as a new biomarker for the screening of colorectal cancer. *Clinical Proteomics, 15*, 15. https://doi.org/10.1186/s12014-018-9191-3

Pepe, M. S., Etzioni, R., Feng, Z., Potter, J. D., Thompson, M. L., Thornquist, M., Winget, M., & Yasui, Y. (2001). Phases of biomarker development for early detection of cancer. *Journal of the National Cancer Institute, 93*(14), 1054–1061. https://doi.org/10.1093/jnci/93.14.1054

Rifai, N., Gillette, M. A., & Carr, S. A. (2006). Protein biomarker discovery and validation: The long and uncertain path to clinical utility. *Nature Biotechnology, 24*(8), 971–983. https://doi.org/10.1038/nbt1235

Selman, L., & Hansen, S. (2012). Structure and function of collectin liver 1 (CL-L1) and collectin 11 (CL-11, CL-K1). *Immunobiology, 217*(9), 851–863. https://doi.org/10.1016/j.imbio.2011.12.008

Singal, A. G., Llovet, J. M., Yarchoan, M., Mehta, N., Heimbach, J. K., Dawson, L. A., Jou, J. H., Kulik, L. M., Agopian, V. G., Marrero, J. A., Mendiratta-Lala, M., Brown, D. B., Rilling, W. S., Goyal, L., Wei, A. C., & Taddei, T. H. (2023). AASLD Practice Guidance on prevention, diagnosis, and treatment of hepatocellular carcinoma. *Hepatology, 78*(6), 1922–1965. https://doi.org/10.1097/HEP.0000000000000466

Théry, C., Witwer, K. W., Aikawa, E., Alcaraz, M. J., Anderson, J. D., Andriantsitohaina, R., Antoniou, A., Arab, T., Archer, F., Atkin-Smith, G. K., Ayre, D. C., Bach, J.-M., Bachurski, D., Baharvand, H., Balaj, L., Baldacchino, S., Bauer, N. N., Baxter, A. A., Bebawy, M., … Zuba-Surma, E. K. (2018). Minimal information for studies of extracellular vesicles 2018 (MISEV2018): A position statement of the International Society for Extracellular Vesicles and update of the MISEV2014 guidelines. *Journal of Extracellular Vesicles, 7*(1), 1535750. https://doi.org/10.1080/20013078.2018.1535750

Tóth, E. Á., Turiák, L., Visnovitz, T., Cserép, C., Mázló, A., Sódar, B. W., Försönits, A. I., Petővári, G., Sebestyén, A., Komlósi, Z., Drahos, L., Kittel, Á., Nagy, G., Bácsi, A., Dénes, Á., Gho, Y. S., Szabó-Taylor, K. É., & Buzás, E. I. (2021). Formation of a protein corona on the surface of extracellular vesicles in blood plasma. *Journal of Extracellular Vesicles, 10*(11), e12140. https://doi.org/10.1002/jev2.12140

UniProt Consortium. (n.d.-a). *P04003 · C4BPA_HUMAN: C4b-binding protein alpha chain*. UniProtKB. Retrieved December 26, 2026, from https://www.uniprot.org/uniprotkb/P04003/entry

UniProt Consortium. (n.d.-b). *P00488 · F13A_HUMAN: Coagulation factor XIII A chain*. UniProtKB. Retrieved December 26, 2026, from https://www.uniprot.org/uniprotkb/P00488/entry

Wang, J.-X., Cao, B., Ma, N., Wu, K.-Y., Chen, W.-B., Wu, W., Dong, X., Liu, C.-F., Gao, Y.-F., Diao, T.-Y., Min, X.-Y., Yong, Q., Li, Z.-F., Zhou, W., & Li, K. (2023). Collectin-11 promotes cancer cell proliferation and tumor growth. *JCI Insight, 8*(5), e159452. https://doi.org/10.1172/jci.insight.159452

Welsh, J. A., Goberdhan, D. C. I., O'Driscoll, L., Buzas, E. I., Blenkiron, C., Bussolati, B., Cai, H., Di Vizio, D., Driedonks, T. A. P., Erdbrügger, U., Falcon-Perez, J. M., Fu, Q.-L., Hill, A. F., Lenassi, M., Lim, S. K., Mahoney, M. G., Mohanty, S., Möller, A., Nieuwland, R., … Witwer, K. W. (2024). Minimal information for studies of extracellular vesicles (MISEV2023): From basic to advanced approaches. *Journal of Extracellular Vesicles, 13*(2), e12404. https://doi.org/10.1002/jev2.12404

Yu, B., Liang, H., Ye, Q., & Wang, Y. (2021). Establishment of a genomic-clinicopathologic nomogram for predicting early recurrence of hepatocellular carcinoma after R0 resection. *Journal of Gastrointestinal Surgery, 25*(1), 112–124. https://doi.org/10.1007/s11605-020-04554-1
