---
title: >-
  Plasma extracellular vesicle proteomics in liver cancer: ten studies, one
  recurring pattern
type: article
tags:
  - article
  - biology
  - proteomics
  - extracellular-vesicles
  - hepatocellular-carcinoma
section: Sinh học
folder: Sinh học / Biology Project and Lab Report / Proteomics and Structural Biology
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Sinh học/BV - 08 - Hệ protein exosome ung
  thư gan (Tiểu luận) (EN).md
url: >-
  /en/blog/seminar-nghien-cuu-xac-dinh-he-protein-exosome-trong-benh-nhan-ung-thu-gan-su-du/
topic: biology
updated: '2026-12-26'
date: '2026-12-26'
status: draft
order: 8
lang: en
translationUrl: >-
  /blog/seminar-nghien-cuu-xac-dinh-he-protein-exosome-trong-benh-nhan-ung-thu-gan-su-du/
translationTitle: >-
  Proteomics túi ngoại bào trong ung thư gan: mười nghiên cứu, một quy luật lặp
  lại
description: >-
  Plasma extracellular vesicle (exosome) proteomics in liver cancer: a 5-step
  workflow, 10 studies, 4 complement proteins, and the AFP and GALAD benchmark.
isIndex: false
---
Plasma extracellular vesicle (EV) proteomics uses mass spectrometry to look for markers of hepatocellular carcinoma (HCC) inside the small membrane sacs that cells release into the blood. The approach targets a real gap: more than 40% of HCC cases have a normal AFP (Singal et al., 2023), while liver cancer caused 732,489 deaths in 2024, ranking third among cancers by number of deaths (Ervik et al., 2026). Across ten plasma EV proteomics studies with an HCC group published from 2017 to 2026, the signals that recur most often are fibrinogen, VWF, and complement, each appearing in four studies; the four complement proteins C1QB, C1QC, C4BPA, and C4BPB reported by Dong et al. (2022) appear in only one study and have no AUC yet. This article is for students and trainees who are new to proteomics or EVs. You will get the five-step workflow, a table comparing the ten studies, and a ladder for judging any marker that is presented as new.

<div class="callout callout-note">
<p class="callout-title">Quick summary</p>

- Five steps: EV isolation, characterization, sample preparation, LC-MS/MS, statistics. The isolation method shapes the protein list more than anything else.
- Dong et al. (2022): PEG precipitation, 3 pooled samples versus 3, 335 proteins, 27 significantly different proteins; four complement proteins confirmed by Western blot, no ROC/AUC yet.
- Fibrinogen, VWF, and complement keep coming back, but all are abundant plasma proteins: they may be biology, or they may be contamination.
- Of the ten studies, only one reports an AUC on an independent validation cohort (Cao et al., 2024).
- On the Pepe et al. (2001) framework, most EV candidates sit at phase 1–2; GALAD already has phase III data.

</div>

## 1. Extracellular vesicles: definition, nomenclature, and role in HCC

### 1.1. EVs, sEVs, and exosomes

Extracellular vesicle is the umbrella term for lipid-bilayer particles that cells release and that cannot replicate on their own. It is the term recommended by the International Society for Extracellular Vesicles (ISEV). MISEV2023 discourages the word "exosome" unless an endosomal origin has been shown (Welsh et al., 2024). MISEV2018 suggested splitting by size into small EVs (sEVs, for example < 100 nm or < 200 nm) and medium/large EVs, with the size range stated explicitly (Théry et al., 2018). Dong et al. (2022) also use sEV; this article uses "EV" or "sEV" and keeps "exosome" only in study titles.

Exosomes in the strict sense come from the endosomal pathway. The endosomal membrane buds inward to form intraluminal vesicles (ILVs), turning the endosome into a multivesicular body (MVB). If the MVB fuses with a lysosome, its contents are degraded; if it fuses with the plasma membrane, the ILVs are released as exosomes. ILV formation can run through the ESCRT machinery (endosomal sorting complex required for transport) or through ESCRT-independent routes (Wang et al., 2019).

Reviews commonly describe exosomes as roughly 30–150 nm across (Wang et al., 2019), but that range overlaps with vesicles that bud directly from the plasma membrane (ectosomes). Size alone does not tell you which pathway a vesicle came from, so a plasma preparation that is "exosome-sized" should still be called sEV (Théry et al., 2018).

```mermaid
flowchart TB
    A["Plasma membrane invaginates<br/>→ early endosome"] --> B["ILVs form inside the endosome<br/>(ESCRT-dependent or ESCRT-independent)"]
    B --> C["Multivesicular body (MVB)"]
    C --> D["Fusion with lysosome<br/>→ degradation"]
    C --> E["Fusion with plasma membrane<br/>→ exosomes released"]
    F["Direct budding<br/>from plasma membrane"] --> G["Ectosomes (microvesicles)"]
    E --> H["EVs in plasma<br/>(a mix from all sources)"]
    G --> H
```
*Figure 1. Two routes of EV formation; plasma EVs are a mix of both. Drawn after Wang et al. (2019) and Welsh et al. (2024).*

The word "exosome" came out of reticulocyte research. Pan and Johnstone (1983) found that the transferrin receptor was selectively shed as sheep reticulocytes matured in vitro; Johnstone et al. (1987) put the word "exosomes" in the title of their paper to name the released vesicles.

### 1.2. EVs in HCC: mechanistic evidence

Li et al. (2019) showed that LOXL4 is secreted through exosomes and promotes HCC cell invasion and metastasis. Fu et al. (2018) reported that exosomes from the primary tumor carry SMAD3 and help circulating tumor cells adhere; levels of SMAD3-rich exosomes in patients' blood tracked with disease stage. Mao et al. (2020) found that EVs from metastatic HCC cell lines carry complement factor H (CFH), which helps tumor cells escape complement-mediated killing and drives metastasis. That complement thread comes back in section 3.

For liquid biopsy, EVs are attractive because the lipid membrane protects the proteins inside, the vesicles carry traces of their cell of origin, and they can be enriched from small blood volumes (Bandu et al., 2019; Wang et al., 2019). The ExoCarta database collects proteins, RNAs, and lipids reported in exosomes (Keerthikumar et al., 2016). This article covers proteins only; miRNA and DNA in EVs are a separate line of work.

## 2. The plasma EV proteomics workflow: five steps and the choices at each

Every study in section 4 goes through the same five steps, and the choices made at each step explain most of why ten studies produced ten different lists. Dong et al. (2022) serves as the running example.

### 2.1. Step 1: pre-analytics and EV isolation

Dong et al. (2022) collected EDTA blood, centrifuged it at 500 × g and then 2000 × g to remove cells and platelets, then at 10,000 × g and 12,000 × g to remove debris and large vesicles. EVs were precipitated with a commercial PEG reagent (RiboBio) for 30 minutes at 4 °C and pelleted at 15,000 × g.

Other HCC studies chose very different isolation methods (Table 1).

**Table 1.** EV isolation methods in the HCC proteomics studies of section 4

| Isolation method | Study | Details |
|---|---|---|
| PEG precipitation (RiboBio) | Dong et al. (2022) | 30 minutes at 4 °C, spin at 15,000 × g |
| ExoQuick-TC precipitation | Huang et al. (2023) | 500 µL serum, 4 °C overnight, spin at 1500 × g |
| SEC (Exosupur column) | Ye et al. (2022) | from 1 mL plasma |
| TiO2 microspheres | Zhao et al. (2021) | from 1 µL serum |
| Chitosan-coated magnetic beads | Cao et al. (2024) | chosen after comparison with five other methods |
| Immunocapture of hepatocyte EVs | Figueiras et al. (2026) | ASGR1, ASGR2, TFR2, SLCO1B1; does not capture platelet or leukocyte EVs |

The core trade-off is yield versus purity. Gámez-Valero et al. (2016) found that SEC removed most of the excess plasma protein while PEG did not, and only the SEC preparations showed detectable EV markers. SEC is not perfectly clean either: Karimi et al. (2018) showed that SEC alone still lets lipoproteins through, and adding a density cushion cut lipoproteins by about 100-fold. Cao et al. (2024) compared six methods (ultracentrifugation, immunocapture, density gradient, PEG, SEC, chitosan) on the same pooled serum sample and saw clearly different numbers of identified proteins. Same drop of blood, different isolation, different list. A do-it-yourself SEC protocol on a Sepharose CL-4B column is in [the article on EV isolation by SEC](/en/blog/phan-tach-exosome-va-cac-bong-ngoai-bao-tu-huyet-tuong-nguoi/).

### 2.2. Step 2: EV characterization

Dong et al. (2022) used three measurements: nanoparticle tracking analysis (NTA) gave a mean size of 147.5 nm (range 17.5–300 nm), transmission electron microscopy (TEM) showed spherical and cup-shaped particles, and Western blot was positive for CD63, CD81, and TSG101 and negative for Calnexin.

These three measurements show that EVs are present. They do not show what else is in the tube. For plasma EVs, MISEV2018 suggests also measuring apolipoprotein A1/2, apolipoprotein B, and albumin as contamination markers (Théry et al., 2018). Dong et al. (2022) did not report these markers, and that gap decides how pattern 1 in section 4 should be read.

### 2.3. Step 3: protein sample preparation

Dong et al. (2022) lysed EVs in SDT buffer containing 4% SDS, then ran ultrafiltration in 8 M urea in the FASP style (filter-aided sample preparation). Proteins were alkylated with iodoacetamide, digested with trypsin overnight at 37 °C, and peptides were desalted on a C18 column. The reduction, alkylation, and trypsin chemistry is identical to in-gel digestion ([the article on in-gel protein digestion](/en/blog/thuy-phan-protein-trong-gel-dien-di/)); the difference is that the proteins sit on a filter instead of in a gel.

### 2.4. Step 4: LC-MS/MS and quantification

Dong et al. (2022) ran a Q Exactive coupled to an Easy-nLC with a 90-minute gradient, in top-10 data-dependent acquisition (DDA) mode with HCD fragmentation. Searches used MaxQuant 1.5.3.17 at FDR < 1%, with label-free quantification. Other studies used iTRAQ 4-plex (Huang et al., 2023) or data-independent acquisition (DIA) (Zhao et al., 2021; Cao et al., 2024).

DDA picks the most intense ions for fragmentation, so peptides from low-abundance proteins are easily missed: Michalski et al. (2011) counted more than 100,000 eluting peptide features in a single run, yet DDA selected only about 16% of them for fragmentation. DIA isolates and fragments every ion within each predefined m/z window in turn (Zhang et al., 2013). Plasma makes the problem worse, because its protein concentrations span more than 10 orders of magnitude (Anderson & Anderson, 2002): if an EV preparation still carries abundant plasma proteins, their peptides take up most of the fragmentation events. Details are in [the LC-MS/MS article](/en/blog/sac-ky-long-khoi-pho-lc-ms-ms-va-nhan-dang-protein/).

### 2.5. Step 5: statistics and bioinformatics

Dong et al. (2022) selected differentially expressed proteins with a fold-change cutoff of ≥ 1.5 or < 0.66 (roughly 1/1.5) and a t-test at p < 0.05, on 3 pooled samples versus 3 pooled samples. GO/KEGG enrichment used Fisher's exact test with Benjamini–Hochberg correction, and the interaction network was built in STRING. Multiple-testing correction appears only at the enrichment step, not at the step that selects differentially expressed proteins (for p-values and multiple testing, see hypothesis testing and p-values).

Cao et al. (2024) used machine learning with 5-fold cross-validation on the training cohort, then evaluated the model on a separate validation cohort that took no part in training (classification problems). The AUC is therefore computed on people the model had never seen, which makes it less likely to be inflated by overfitting.

```mermaid
flowchart TB
    S1["1. EV isolation<br/>Dong: PEG precipitation<br/>Others: SEC, TiO2, ExoQuick, chitosan, immunocapture"] --> S2["2. Characterization<br/>NTA, TEM, Western blot<br/>MISEV: add ApoA1, ApoB, albumin"]
    S2 --> S3["3. Sample preparation<br/>SDS, FASP, iodoacetamide, trypsin, C18"]
    S3 --> S4["4. LC-MS/MS<br/>Dong: label-free DDA<br/>Others: iTRAQ, DIA"]
    S4 --> S5["5. Statistics, bioinformatics<br/>Dong: fold change, t-test, GO/KEGG, STRING<br/>Cao: machine learning + separate validation cohort"]
```
*Figure 2. The five steps of plasma EV proteomics: the choices made by Dong et al. (2022) and by other studies.*

## 3. The central study: Dong et al. (2022) and four complement proteins

### 3.1. Design and results

Dong et al. (2022) collected samples from 28 HCC patients and 22 controls in Guilin, China. The discovery set had 21 HCC patients and 15 controls, pooled into 3 samples per group; the authors gave reducing between-individual variation and saving cost as the reasons. The verification set had 7 HCC patients and 7 controls, measured by Western blot.

From the pooled samples, the study identified 335 proteins and quantified 281. Fifty-four proteins passed the fold-change cutoff (DEPs, differentially expressed proteins), and 27 of them were statistically significant (SDEPs): 13 up, 14 down. The top KEGG pathway was "complement and coagulation cascades." In the STRING network, the complement cluster centered on C1QB, C1QC, C4BPA, and C4BPB, and the coagulation cluster centered on F13B, FGA, FGB, and FGG. Western blot confirmed that all four complement proteins were higher in EVs from the HCC group, with p from < 0.05 to < 0.01 in the pooled samples and from < 0.0001 to < 0.001 in the 7-versus-7 set. Another 24 proteins were seen only in the HCC group, and F13A1 and COLEC11 were present in all 3 HCC pools.

### 3.2. What C1q and C4BP do in the complement system

C1q is the recognition molecule that starts the classical pathway. It is made of 18 chains of three types, A, B, and C (C1QA, C1QB, C1QC), forming six globular heads on a collagen-like stalk. C1q circulates with two proteases, C1r and C1s, as the C1 complex; once activated, C1 cleaves C4 and C2 to form the C3 convertase C4b2a (Merle et al., 2015). C4BP (C4b-binding protein, made of C4BPA and C4BPB) works as a brake: it acts as a cofactor for factor I to cleave C4b into C4c and C4d, and it speeds the decay of the C3 convertase (Merle et al., 2015; UniProt Consortium, n.d.-a).

```mermaid
flowchart TB
    A["Antigen–antibody complex<br/>or charged surface"] --> B["C1 = C1q + C1r + C1s<br/>(C1q made of C1QA, C1QB, C1QC)"]
    B --> C["Cleaves C4 and C2"]
    C --> D["C3 convertase C4b2a"]
    D --> E["C3b, C5 convertase<br/>→ membrane attack complex"]
    R["C4BP (C4BPA, C4BPB)<br/>+ factor I"] -. "cleaves C4b, dissociates C4b2a" .-> D
```
*Figure 3. The classical complement pathway: C1q starts it, C4BP restrains it. Drawn after Merle et al. (2015).*

Dong et al. (2022) explain the rise of both the starter and the brake by the double-edged role of complement in cancer. On the C4BP side there is independent support: the hepatitis B virus X protein (HBx) raises C4BPα through the transcription factor Sp1, which helps hepatoma cells escape complement attack (Feng et al., 2016). Those are cell data, not plasma EV data, but they show that the idea of a tumor raising C4BP to protect itself has a concrete mechanism, much like the CFH case (Mao et al., 2020).

Two other details argue for caution. According to Merle et al. (2015), most complement proteins are made by the liver, but C1q comes mainly from immature dendritic cells, monocytes, and macrophages; C1q recognizes charged patches and can bind more than 100 target molecules. So C1q may simply stick to particle surfaces during isolation rather than being cargo packaged by tumor cells. For C4BPA, UniProt lists its plasma location as on chylomicrons (UniProt Consortium, n.d.-a), a type of lipoprotein, and lipoproteins are a major contaminant of plasma EV preparations (Karimi et al., 2018). Both points are still hypotheses; telling them apart requires comparing preparations made by several isolation methods.

### 3.3. Three reasons for caution

**Isolation.** PEG precipitation pulls down plasma proteins (Gámez-Valero et al., 2016), and no contamination markers were reported.

**Statistics.** The list of 27 SDEPs rests on n = 3 versus n = 3, with p-values not corrected for multiple testing. If all 281 proteins are tested at α = 0.05, the expected number of false positives is $m \times \alpha = 281 \times 0.05 \approx 14$ even if no real difference exists. That number does not say the 27 SDEPs are false. It says signal has not yet been separated from noise. The Western blot on the "pooled" samples reuses the discovery samples themselves, so only the 7-versus-7 set is a check on different people.

**Clinical design.** The study reports no ROC/AUC, the controls are not patients with chronic hepatitis or cirrhosis, and AFP was not measured alongside. The four proteins are therefore discovery-phase candidates, not diagnostic markers. A detailed critique against MISEV2023 is in [the next article in this series](/en/blog/slide-nghien-cuu-xac-dinh-he-protein-exosome-trong-benh-nhan-ung-thu-gan/).

## 4. The wider picture: ten plasma EV proteomics studies in HCC

The ten studies below were drawn from a PubMed search combining "hepatocellular carcinoma," "extracellular vesicle"/"exosome," "proteomics," and "plasma"/"serum." This is a narrative review, not a systematic review following PRISMA. A dash "—" marks information not given in the abstract, to avoid guessing.

**Table 2.** Ten plasma/serum EV proteomics studies with an HCC group (2017–2026)

| Study | Groups and sample size | EV isolation | MS / quantification | Main candidates | Verification on separate samples | AUC |
|---|---|---|---|---|---|---|
| Arbelaiz et al. (2017) | HCC 29, CCA 43, PSC 30, healthy 32 | — | mass spectrometry | many DEPs, separates HCC from CCA | — | 0.904 (HCC vs. healthy) |
| Uzzaman et al. (2020) | liver cancer, cirrhosis, healthy; plus EVs from HepG2 and Lo2 | — | label-free | THBS1, FBLN1, FGG | immunoassay | — |
| Zhao et al. (2021) | HCC and normal individuals | TiO2 microspheres, 1 µL serum | DIA | VWF, LGALS3BP, TGFB1, SERPINC1, HPX, HP, HBA1, FGA, FGB, FGG | no | complete separation (per the abstract) |
| Dong et al. (2022) | 21 HCC, 15 controls (pooled 3 vs. 3); WB 7 vs. 7 | PEG precipitation | label-free DDA | C1QB, C1QC, C4BPA, C4BPB; F13B, FGA, FGB, FGG | WB 7 vs. 7 | not reported |
| Ye et al. (2022) | CHB 10, cirrhosis 7, HCC 7, healthy 4 | SEC (Exosupur) | LC-MS/MS | C9, LBP, SVEP1, VWF, KV311 | no | 0.857–0.950, on the discovery samples themselves |
| Huang et al. (2023) | iTRAQ 10 vs. 10; EV ELISA 60 vs. 60; serum ELISA 112 HCC, 50 healthy | ExoQuick-TC | iTRAQ 4-plex | VWF↑, PSMB2↑, CAMP↓ | ELISA, larger sample | not reported |
| Zertuche-Martínez et al. (2024) | healthy 8, cirrhosis 8, HCC 8 | — | label-free | LRG1, C9, HP, FGA, FGG, FN1, PLG, APOB, ITIH2… | no (exploratory) | no |
| Cao et al. (2024) | training 96, validation 96 (healthy, CHB, cirrhosis, HCC) | chitosan-coated magnetic beads | DIA + machine learning | KNG1, F11, KLKB1, CAPNS1, CDH1, CPN2, NME2 | separate validation cohort | 0.978 (vs. CHB), 0.943 (vs. cirrhosis), 0.953 (vs. non-HCC) |
| Sometani et al. (2026) | 242 CHB patients on NUC therapy, 44 developed HCC, median follow-up 10.1 years | — | EV proteomics | fibulin-3, VCAM-1, fibronectin, VWF, FGFBP2 | ELISA on whole serum | Cox model |
| Figueiras et al. (2026) | HCC, non-cancer cirrhosis, healthy | immunocapture of hepatocyte EVs | proteomics | PGD, H2AZ1, PRDX5; CFB, PCSK9 | — | not given in abstract |

*—: not given in the abstract. CCA: cholangiocarcinoma; PSC: primary sclerosing cholangitis; CHB: chronic hepatitis B; NUC: nucleos(t)ide analogues; WB: Western blot.*

### 4.1. Pattern 1: fibrinogen and VWF keep coming back

Fibrinogen chains (FGA, FGB, FGG) are candidates in four studies: Uzzaman et al. (2020), Zhao et al. (2021), Dong et al. (2022), and Zertuche-Martínez et al. (2024). VWF is also a candidate in four studies (Zhao, Ye, Huang, Sometani), and it shows up in the set of proteins shared by cirrhosis and HCC in Zertuche-Martínez et al. (2024). Both are plasma proteins of the coagulation system: thrombin cleaves fibrinogen to build the fibrin mesh, and VWF helps platelets stick to damaged vessel walls (UniProt Consortium, n.d.-b, n.d.-c). Fibrinogen and many complement proteins also appear on the two-dimensional gel map of human plasma, where only the most abundant proteins stand out ([two-dimensional electrophoresis](/en/blog/dien-di-hai-chieu-2d-page/)).

There are two ways to read this. They may truly reflect the inflammation, coagulation, and endothelial damage of liver disease; or they may have slipped into the EV preparation because isolation was not clean enough. Uzzaman et al. (2020) combined data from HepG2 cell-line EVs to pick candidates, and Dong et al. (2022) cite Uzzaman as supporting evidence. But agreement among studies that share low-purity isolation methods cannot rule out the second reading; ruling it out takes cleaner preparations or tissue-specific isolation (Figueiras et al., 2026).

![Candidate proteins named across nine studies (Arbelaiz et al., 2017 do not name proteins in the abstract)](/vault-assets/bv-08-he-protein-exosome-ung-thu-gan-tieu-l-1-en-89d7ea4f.webp)
*Figure 4. Candidate proteins named across nine studies (Arbelaiz et al., 2017 do not name proteins in the abstract). The Cao et al. (2024) column is empty because none of its candidates fall into the groups plotted (its candidates are KNG1, F11, KLKB1…). The number in brackets is how many studies name that protein as a main candidate. Data compiled from Table 2.*

You can rebuild the Figure 4 count in pandas, with one row per "study – main candidate protein" pair:

```python
import pandas as pd

# One row per protein that a study names as a main candidate
# (compiled from abstracts and full texts; see Table 2)
candidates = pd.DataFrame({
    "study": ["Uzzaman 2020"] + ["Zhao 2021"] * 6 + ["Dong 2022"] * 7
             + ["Ye 2022"] * 2 + ["Huang 2023"] + ["Zertuche 2024"] * 4
             + ["Sometani 2026", "Figueiras 2026"],
    "protein": ["FGG",
                "FGA", "FGB", "FGG", "VWF", "HP", "LGALS3BP",
                "FGA", "FGB", "FGG", "C1QB", "C1QC", "C4BPA", "C4BPB",
                "VWF", "C9",
                "VWF",
                "FGA", "FGG", "C9", "HP",
                "VWF", "CFB"],
})

group = {"FGA": "fibrinogen", "FGB": "fibrinogen", "FGG": "fibrinogen",
         "VWF": "VWF", "C9": "complement", "C1QB": "complement", "C1QC": "complement",
         "C4BPA": "complement", "C4BPB": "complement", "CFB": "complement"}
candidates["group"] = candidates["protein"].map(group).fillna("other")

# Number of studies naming each protein
print(candidates.groupby("protein")["study"].nunique()
      .sort_values(ascending=False).head(6))

# Number of studies with at least one protein in each group
print(candidates.groupby("group")["study"].nunique())

# Expected false positives when testing 281 proteins at alpha = 0.05
print(281 * 0.05)
```

Output: FGG and VWF appear in 4 studies, FGA in 3; the fibrinogen, VWF, and complement groups each appear in 4 studies; the last line prints 14.05. Adding a new study only takes new rows.

### 4.2. Pattern 2: complement is there, but not the same proteins

Complement shows up in four studies, each in its own way: C9 in Ye et al. (2022) and Zertuche-Martínez et al. (2024), CFB in Figueiras et al. (2026), and the four proteins C1QB, C1QC, C4BPA, and C4BPB in Dong et al. (2022). Yet C1QB, C1QC, C4BPA, and C4BPB are not on the main candidate list of any other study, based on the abstracts and the full texts read. The complement–EV hypothesis has a biological basis (Mao et al., 2020; Feng et al., 2016), but no independent group has reproduced these four specific proteins.

### 4.3. Pattern 3: designs are improving

Over time, designs have improved in four directions. Controls have moved from healthy people to patients with chronic hepatitis B (CHB) and cirrhosis (Ye et al., 2022; Zertuche-Martínez et al., 2024; Cao et al., 2024; Figueiras et al., 2026), which is the population that actually needs surveillance (Singal et al., 2023). Cao et al. (2024) had a separate validation cohort of 96 people, reported the AUC on that cohort, and stated that their model beat AFP alone. Sometani et al. (2026) followed 242 CHB patients for a median of 10.1 years; 44 (18.2%) developed HCC, and fibulin-3 was an independent predictor in multivariable analysis, alongside AFP and a few clinical variables. Figueiras et al. (2026) isolated hepatocyte EVs specifically with four markers and identified 57% more proteins than whole-EV isolation, with better reproducibility.

### 4.4. Pattern 4: age imbalance and other confounders

In the iTRAQ set of Huang et al. (2023), the mean age was 63.9 in HCC patients versus 37.6 in healthy controls; in the EV ELISA set it was 65.4 versus 39.9. With groups about 25–26 years apart, a differentially expressed protein may reflect age rather than HCC. Small sample sizes make this worse: Ye et al. (2022) had only 4 healthy people, and Zertuche-Martínez et al. (2024) had 8 per group.

Recounting the whole table: of the ten studies, only one (Cao et al., 2024) reports an AUC on an independent validation cohort; six use CHB or cirrhosis controls; two bring AFP into the same analysis (Cao et al., 2024; Sometani et al., 2026). Most of the evidence is therefore still discovery evidence.

## 5. From candidate to test: the AFP/GALAD benchmark and the Pepe framework

### 5.1. Disease burden

According to GLOBOCAN 2024, liver and intrahepatic bile duct cancer accounted for 843,045 new cases (ranked 7th) and 732,489 deaths (ranked 3rd); Asia accounted for 591,519 cases, or 70.2% of new cases (Ervik et al., 2026; Sung et al., 2026). The earlier estimate for 2020 gave about 905,700 new cases and 830,200 deaths, with a projected 55% rise in new cases by 2040 (Rumgay, Arnold, et al., 2022). The two sets of figures come from different estimation rounds, so the difference between them should not be read as a trend. GLOBOCAN's "liver cancer" category includes intrahepatic bile duct cancer; HCC is the dominant type, about 80% of primary liver cancers in 2018 (Rumgay, Ferlay, et al., 2022).

### 5.2. Current tools and their limits

The 2023 guidance from the American Association for the Study of Liver Diseases (AASLD) recommends surveillance of high-risk people, such as patients with cirrhosis, using liver ultrasound plus AFP (Singal et al., 2023). A meta-analysis of 32 studies with 13,367 patients found that ultrasound alone detected early-stage HCC with 47% sensitivity; in studies with direct comparisons, adding AFP raised sensitivity from 45% to 63% (Tzartzeva et al., 2018).

**Table 3.** Serum markers currently used for HCC

| Marker | What it is | Current role | Main limitation |
|---|---|---|---|
| AFP | serum glycoprotein | surveillance, combined with ultrasound | more than 40% of HCC have normal AFP; also rises in some other cancers; no longer a diagnostic criterion |
| AFP-L3% | AFP fraction that binds *Lens culinaris* lectin | FDA-approved for risk stratification, not for surveillance | not sensitive enough for early HCC on its own |
| DCP (PIVKA-II) | prothrombin variant, secreted at high levels by some HCCs | same as AFP-L3% | same as AFP-L3% |
| GALAD | model combining gender, age, AFP-L3%, AFP, DCP | under evaluation for surveillance | case–control: 60–80% sensitivity for early HCC; phase III (HEDS): 65% sensitivity, 82% specificity |

*Sources: Singal et al. (2023); Johnson et al. (2014) for the GALAD model.*

AASLD places EVs under liquid biopsy, notes that exosome-derived RNA signatures have so far only been discovered in case–control studies, and advises against diagnosing HCC with biomarkers or liquid biopsy until they are validated in phase III–IV cohort studies (Singal et al., 2023). That is the bar for every EV candidate. A high AUC against healthy controls is not enough; a candidate has to add information beyond AFP or GALAD, in the population that is actually under surveillance.

### 5.3. Pepe's five phases and where the EV studies sit

Pepe et al. (2001) divided the development of biomarkers for early cancer detection into five phases, from weak to strong evidence: (1) preclinical exploratory, finding features specific to the tumor; (2) clinical assay development for clinical disease, estimating the ROC curve; (3) retrospective longitudinal studies on stored repository samples, checking whether the biomarker departs from controls before diagnosis; (4) prospective screening, counting the number and type of cases detected along with false positives; (5) cancer control, asking whether screening reduces the cancer burden in the population. The authors also note that phase 2 should consider factors such as gender and age in the control group, which is exactly the issue in pattern 4.

![The five phases of Pepe et al](/vault-assets/bv-08-he-protein-exosome-ung-thu-gan-tieu-l-2-en-da5fc4eb.webp)
*Figure 5. The five phases of Pepe et al. (2001) and the approximate position of the studies in Table 2 (this article's interpretation).*

Placing the Table 2 studies on this ladder is this article's interpretation. On that reading, Uzzaman, Zhao, Dong, Zertuche-Martínez, and Figueiras are at phase 1: the goal is to find candidates, and there is no finished assay yet. Arbelaiz, Ye, and Huang sit on the phase 1–2 boundary: they have an AUC computed on the discovery set itself, or an ELISA without an AUC. Cao et al. (2024) come close to meeting the phase 2 goal thanks to the separate validation cohort. Sometani et al. (2026) are near phase 3 because they used samples stored before HCC appeared, although the final measurement was a whole-serum ELISA rather than an EV assay. For comparison, GALAD has been evaluated in a phase III study (Singal et al., 2023).

Three barriers remain: pre-analytics and isolation must be standardized and fully reported as MISEV2023 requires (Welsh et al., 2024); methods should be registered transparently on EV-TRACK (EV-TRACK Consortium et al., 2017); and a candidate that is meant for surveillance usually has to move from mass spectrometry to an immunoassay, as Huang et al. (2023) and Sometani et al. (2026) did with ELISA.

## 6. Recommendations for future studies

A checklist for an EV proteomics project, student projects included:

1. **Isolate cleanly and measure purity.** Use SEC or a combination of methods, and report ApoA1, ApoB, and albumin as contamination markers (Théry et al., 2018; Karimi et al., 2018). A simple SEC protocol is in [the EV isolation article](/en/blog/phan-tach-exosome-va-cac-bong-ngoai-bao-tu-huyet-tuong-nguoi/).
2. **Choose the right controls.** Include CHB and cirrhosis patients as controls, not only healthy people (Singal et al., 2023; Cao et al., 2024). Match by age and gender.
3. **Think twice about pooling.** Pooling throws away information on between-individual variation; if you must pool, verify on individual samples from other people.
4. **Correct for multiple testing when selecting differentially expressed proteins**, for example with Benjamini–Hochberg, not only at the functional enrichment step.
5. **Report ROC/AUC with confidence intervals on a separate validation cohort**, and compare with or combine with AFP and GALAD (Johnson et al., 2014; Cao et al., 2024).
6. **Share the data.** Deposit raw mass spectrometry data in ProteomeXchange and register methods on EV-TRACK (EV-TRACK Consortium et al., 2017).

## 7. Conclusion

Plasma EV proteomics is a well-grounded way to look for HCC markers, because tumor EVs carry proteins with real roles in invasion, metastasis, and immune evasion (Li et al., 2019; Fu et al., 2018; Mao et al., 2020). Yet the signals that recur most often across ten studies are fibrinogen, VWF, and complement, which are proteins plasma is full of. The four complement proteins from Dong et al. (2022) are therefore a hypothesis with a plausible mechanism, not a diagnostic marker: no AUC yet, no chronic liver disease controls yet, no replication by another group yet.

The field's next step depends less on more powerful mass spectrometers and more on three things: cleaner or tissue-specific EV preparations, the right control population, and an independent validation cohort compared head-to-head with AFP or GALAD. When you read a new EV proteomics paper, you can ask those three questions before looking at the AUC: how were the EVs isolated and was contamination measured, who are the controls, and which cohort was used for validation. The next article in this series reads Dong et al. (2022) section by section against MISEV2023.

## Frequently asked questions

**Can exosomes be used to diagnose liver cancer yet?** No. AASLD 2023 advises against diagnosing HCC with biomarkers or liquid biopsy, EV-based approaches included, until phase III–IV validation is available (Singal et al., 2023).

**Does a normal AFP rule out HCC?** No. More than 40% of HCC cases have a normal AFP, and AFP can also rise in some other cancers (Singal et al., 2023). That is why AFP is paired with ultrasound for surveillance. This article is not medical advice; decisions about testing belong to the treating physician.

## Quick glossary

| Term | Short meaning |
|---|---|
| EV, sEV | extracellular vesicle; small EV, with the size range stated |
| Exosome | EV of endosomal origin, released when an MVB fuses with the plasma membrane |
| MVB, ILV | multivesicular body; intraluminal vesicle inside an MVB |
| DEP, SDEP | differentially expressed protein; statistically significant DEP |
| Label-free, iTRAQ | quantification without labels; peptide labeling with isobaric tags |
| DDA, DIA | fragment the most intense ions; fragment all ions window by m/z window |
| FDR | proportion of false positives among accepted results |
| AUC | area under the ROC curve; 0.5 is chance, 1 is perfect |

## References

Anderson, N. L., & Anderson, N. G. (2002). The human plasma proteome: History, character, and diagnostic prospects. *Molecular & Cellular Proteomics, 1*(11), 845–867. https://doi.org/10.1074/mcp.R200007-MCP200

Arbelaiz, A., Azkargorta, M., Krawczyk, M., Santos-Laso, A., Lapitz, A., Perugorria, M. J., Erice, O., Gonzalez, E., Jimenez-Agüero, R., Lacasta, A., Ibarra, C., Sanchez-Campos, A., Jimeno, J. P., Lammert, F., Milkiewicz, P., Marzioni, M., Macias, R. I., Marin, J. J., Patel, T., … Banales, J. M. (2017). Serum extracellular vesicles contain protein biomarkers for primary sclerosing cholangitis and cholangiocarcinoma. *Hepatology, 66*(4), 1125–1143. https://doi.org/10.1002/hep.29291

Bandu, R., Oh, J. W., & Kim, K. P. (2019). Mass spectrometry-based proteome profiling of extracellular vesicles and their roles in cancer biology. *Experimental & Molecular Medicine, 51*(3), 1–10. https://doi.org/10.1038/s12276-019-0218-2

Cao, L., Zhou, Y., Lin, S., Yang, C., Guan, Z., Li, X., Yang, S., Gao, T., Zhao, J., Fan, N., Song, Y., Li, D., Li, X., Li, Z., Guan, F., & Tan, Z. (2024). The trajectory of vesicular proteomic signatures from HBV-HCC by chitosan-magnetic bead-based separation and DIA-proteomic analysis. *Journal of Extracellular Vesicles, 13*(9), e12499. https://doi.org/10.1002/jev2.12499

Dong, W., Xia, Z., Chai, Z., Qiu, Z., Wang, X., Yang, Z., Wang, J., Zhang, T., Zhang, Q., & Jin, J. (2022). Proteomic analysis of small extracellular vesicles from the plasma of patients with hepatocellular carcinoma. *World Journal of Surgical Oncology, 20*(1), 387. https://doi.org/10.1186/s12957-022-02849-y

Ervik, M., Laversanne, M., Lam, F., Colombet, M., Ferlay, J., Filho, A. M., & Bray, F. (2026). *Global Cancer Observatory: Cancer Today (2024 estimates, version 1.0) – Liver and intrahepatic bile ducts fact sheet*. International Agency for Research on Cancer. https://gco.iarc.who.int/media/globocan/factsheets/cancers/11-liver-and-intrahepatic-bile-ducts-fact-sheet.pdf

EV-TRACK Consortium, Van Deun, J., Mestdagh, P., Agostinis, P., Akay, Ö., Anand, S., Anckaert, J., Martinez, Z. A., Baetens, T., Beghein, E., Bertier, L., Berx, G., Boere, J., Boukouris, S., Bremer, M., Buschmann, D., Byrd, J. B., Casert, C., Cheng, L., … Hendrix, A. (2017). EV-TRACK: Transparent reporting and centralizing knowledge in extracellular vesicle research. *Nature Methods, 14*(3), 228–232. https://doi.org/10.1038/nmeth.4185

Feng, G., Li, J., Zheng, M., Yang, Z., Liu, Y., Zhang, S., Ye, L., Zhang, W., & Zhang, X. (2016). Hepatitis B virus X protein up-regulates C4b-binding protein α through activating transcription factor Sp1 in protection of hepatoma cells from complement attack. *Oncotarget, 7*(19), 28013–28026. https://doi.org/10.18632/oncotarget.8472

Figueiras, R., Vagueiro, S., Kay, R., Persia, E., de Alwis, R., Hijazi, R., Davidson, B., von Bargen, K., Arsène, P., & Dias, T. (2026). Tissue-specific isolation of hepatocyte extracellular vesicles from human plasma enables tissue-resolved proteomic and miRNA profiling. *Journal of Extracellular Vesicles, 15*(10), e70372. https://doi.org/10.1002/jev2.70372

Fu, Q., Zhang, Q., Lou, Y., Yang, J., Nie, G., Chen, Q., Chen, Y., Zhang, J., Wang, J., Wei, T., Qin, H., Dang, X., Bai, X., & Liang, T. (2018). Primary tumor-derived exosomes facilitate metastasis by regulating adhesion of circulating tumor cells via SMAD3 in liver cancer. *Oncogene, 37*(47), 6105–6118. https://doi.org/10.1038/s41388-018-0391-0

Gámez-Valero, A., Monguió-Tortajada, M., Carreras-Planella, L., Franquesa, M., Beyer, K., & Borràs, F. E. (2016). Size-exclusion chromatography-based isolation minimally alters extracellular vesicles' characteristics compared to precipitating agents. *Scientific Reports, 6*, 33641. https://doi.org/10.1038/srep33641

Huang, L. H., Rau, C. S., Liu, Y. W., Lin, H. P., Wu, Y. C., Tsai, C. W., Chien, P. C., Wu, C. J., Huang, C. Y., Hsieh, T. M., & Hsieh, C. H. (2023). Cathelicidin antimicrobial peptide acts as a tumor suppressor in hepatocellular carcinoma. *International Journal of Molecular Sciences, 24*(21), 15652. https://doi.org/10.3390/ijms242115652

Johnson, P. J., Pirrie, S. J., Cox, T. F., Berhane, S., Teng, M., Palmer, D., Morse, J., Hull, D., Patman, G., Kagebayashi, C., Hussain, S., Graham, J., Reeves, H., & Satomura, S. (2014). The detection of hepatocellular carcinoma using a prospectively developed and validated model based on serological biomarkers. *Cancer Epidemiology, Biomarkers & Prevention, 23*(1), 144–153. https://doi.org/10.1158/1055-9965.EPI-13-0870

Johnstone, R. M., Adam, M., Hammond, J. R., Orr, L., & Turbide, C. (1987). Vesicle formation during reticulocyte maturation. Association of plasma membrane activities with released vesicles (exosomes). *Journal of Biological Chemistry, 262*(19), 9412–9420. https://doi.org/10.1016/S0021-9258(18)48095-7

Karimi, N., Cvjetkovic, A., Jang, S. C., Crescitelli, R., Hosseinpour Feizi, M. A., Nieuwland, R., Lötvall, J., & Lässer, C. (2018). Detailed analysis of the plasma extracellular vesicle proteome after separation from lipoproteins. *Cellular and Molecular Life Sciences, 75*(15), 2873–2886. https://doi.org/10.1007/s00018-018-2773-4

Keerthikumar, S., Chisanga, D., Ariyaratne, D., Al Saffar, H., Anand, S., Zhao, K., Samuel, M., Pathan, M., Jois, M., Chilamkurti, N., Gangoda, L., & Mathivanan, S. (2016). ExoCarta: A web-based compendium of exosomal cargo. *Journal of Molecular Biology, 428*(4), 688–692. https://doi.org/10.1016/j.jmb.2015.09.019

Li, R., Wang, Y., Zhang, X., Feng, M., Ma, J., Li, J., Yang, X., Fang, F., Xia, Q., Zhang, Z., Shang, M., & Jiang, S. (2019). Exosome-mediated secretion of LOXL4 promotes hepatocellular carcinoma cell invasion and metastasis. *Molecular Cancer, 18*(1), 18. https://doi.org/10.1186/s12943-019-0948-8

Mao, X., Zhou, L., Tey, S. K., Ma, A. P. Y., Yeung, C. L. S., Ng, T. H., Wong, S. W. K., Liu, B. H. M., Fung, Y. M. E., Patz, E. F., Cao, P., Gao, Y., & Yam, J. W. P. (2020). Tumour extracellular vesicle-derived complement factor H promotes tumorigenesis and metastasis by inhibiting complement-dependent cytotoxicity of tumour cells. *Journal of Extracellular Vesicles, 10*(1), e12031. https://doi.org/10.1002/jev2.12031

Merle, N. S., Church, S. E., Fremeaux-Bacchi, V., & Roumenina, L. T. (2015). Complement system part I – Molecular mechanisms of activation and regulation. *Frontiers in Immunology, 6*, 262. https://doi.org/10.3389/fimmu.2015.00262

Michalski, A., Cox, J., & Mann, M. (2011). More than 100,000 detectable peptide species elute in single shotgun proteomics runs but the majority is inaccessible to data-dependent LC−MS/MS. *Journal of Proteome Research, 10*(4), 1785–1793. https://doi.org/10.1021/pr101060v

Pan, B. T., & Johnstone, R. M. (1983). Fate of the transferrin receptor during maturation of sheep reticulocytes in vitro: Selective externalization of the receptor. *Cell, 33*(3), 967–978. https://doi.org/10.1016/0092-8674(83)90040-5

Pepe, M. S., Etzioni, R., Feng, Z., Potter, J. D., Thompson, M. L., Thornquist, M., Winget, M., & Yasui, Y. (2001). Phases of biomarker development for early detection of cancer. *Journal of the National Cancer Institute, 93*(14), 1054–1061. https://doi.org/10.1093/jnci/93.14.1054

Rumgay, H., Arnold, M., Ferlay, J., Lesi, O., Cabasag, C. J., Vignat, J., Laversanne, M., McGlynn, K. A., & Soerjomataram, I. (2022). Global burden of primary liver cancer in 2020 and predictions to 2040. *Journal of Hepatology, 77*(6), 1598–1606. https://doi.org/10.1016/j.jhep.2022.08.021

Rumgay, H., Ferlay, J., de Martel, C., Georges, D., Ibrahim, A. S., Zheng, R., Wei, W., Lemmens, V. E. P. P., & Soerjomataram, I. (2022). Global, regional and national burden of primary liver cancer by subtype. *European Journal of Cancer, 161*, 108–118. https://doi.org/10.1016/j.ejca.2021.11.023

Singal, A. G., Llovet, J. M., Yarchoan, M., Mehta, N., Heimbach, J. K., Dawson, L. A., Jou, J. H., Kulik, L. M., Agopian, V. G., Marrero, J. A., Mendiratta-Lala, M., Brown, D. B., Rilling, W. S., Goyal, L., Wei, A. C., & Taddei, T. H. (2023). AASLD Practice Guidance on prevention, diagnosis, and treatment of hepatocellular carcinoma. *Hepatology, 78*(6), 1922–1965. https://doi.org/10.1097/HEP.0000000000000466

Sometani, E., Murai, K., Hikita, H., Sung, J., Muraoka, S., Toyoda, H., Tanaka, S., Miyake, T., Kuriki, S., Fukumoto, K., Shigeno, S., Myojin, Y., Maesaka, K., Shirai, K., Makino, Y., Tahata, Y., Saito, Y., Kodama, T., Sakamori, R., … Takehara, T. (2026). Proteomic analysis of serum extracellular vesicles revealed fibulin-3 as a novel predictive biomarker for hepatocellular carcinoma in patients with chronic hepatitis B. *Hepatology Research, 56*(11), 1614–1631. https://doi.org/10.1111/hepr.70234

Sung, H., Filho, A. M., Laversanne, M., Ferlay, J., Siegel, R. L., Soerjomataram, I., Jemal, A., & Bray, F. (2026). Global cancer statistics 2024: GLOBOCAN estimates of incidence and mortality worldwide for 34 cancers in 186 countries. *CA: A Cancer Journal for Clinicians, 76*(4), e70090. https://doi.org/10.3322/caac.70090

Théry, C., Witwer, K. W., Aikawa, E., Alcaraz, M. J., Anderson, J. D., Andriantsitohaina, R., Antoniou, A., Arab, T., Archer, F., Atkin-Smith, G. K., Ayre, D. C., Bach, J.-M., Bachurski, D., Baharvand, H., Balaj, L., Baldacchino, S., Bauer, N. N., Baxter, A. A., Bebawy, M., … Zuba-Surma, E. K. (2018). Minimal information for studies of extracellular vesicles 2018 (MISEV2018): A position statement of the International Society for Extracellular Vesicles and update of the MISEV2014 guidelines. *Journal of Extracellular Vesicles, 7*(1), 1535750. https://doi.org/10.1080/20013078.2018.1535750

Tzartzeva, K., Obi, J., Rich, N. E., Parikh, N. D., Marrero, J. A., Yopp, A., Waljee, A. K., & Singal, A. G. (2018). Surveillance imaging and alpha fetoprotein for early detection of hepatocellular carcinoma in patients with cirrhosis: A meta-analysis. *Gastroenterology, 154*(6), 1706–1718.e1. https://doi.org/10.1053/j.gastro.2018.01.064

UniProt Consortium. (n.d.-a). *P04003 · C4BPA_HUMAN: C4b-binding protein alpha chain*. UniProtKB. Retrieved December 26, 2026, from https://www.uniprot.org/uniprotkb/P04003/entry

UniProt Consortium. (n.d.-b). *P02671 · FIBA_HUMAN: Fibrinogen alpha chain*. UniProtKB. Retrieved December 26, 2026, from https://www.uniprot.org/uniprotkb/P02671/entry

UniProt Consortium. (n.d.-c). *P04275 · VWF_HUMAN: von Willebrand factor*. UniProtKB. Retrieved December 26, 2026, from https://www.uniprot.org/uniprotkb/P04275/entry

Uzzaman, A., Zhang, X., Qiao, Z., Zhan, H., Sohail, A., Wahid, A., Shang, Z., Guan, X., Cao, C. X., & Xiao, H. (2020). Discovery of small extracellular vesicle proteins from human serum for liver cirrhosis and liver cancer. *Biochimie, 177*, 132–141. https://doi.org/10.1016/j.biochi.2020.08.013

Wang, H., Lu, Z., & Zhao, X. (2019). Tumorigenesis, diagnosis, and therapeutic potential of exosomes in liver cancer. *Journal of Hematology & Oncology, 12*(1), 133. https://doi.org/10.1186/s13045-019-0806-6

Welsh, J. A., Goberdhan, D. C. I., O'Driscoll, L., Buzas, E. I., Blenkiron, C., Bussolati, B., Cai, H., Di Vizio, D., Driedonks, T. A. P., Erdbrügger, U., Falcon-Perez, J. M., Fu, Q.-L., Hill, A. F., Lenassi, M., Lim, S. K., Mahoney, M. G., Mohanty, S., Möller, A., Nieuwland, R., … Witwer, K. W. (2024). Minimal information for studies of extracellular vesicles (MISEV2023): From basic to advanced approaches. *Journal of Extracellular Vesicles, 13*(2), e12404. https://doi.org/10.1002/jev2.12404

Ye, B., Shen, Y., Chen, H., Lin, S., Mao, W., Dong, Y., & Li, X. (2022). Differential proteomic analysis of plasma-derived exosomes as diagnostic biomarkers for chronic HBV-related liver disease. *Scientific Reports, 12*(1), 14428. https://doi.org/10.1038/s41598-022-13272-4

Zertuche-Martínez, C., Velázquez-Enríquez, J. M., González-García, K., Santos-Álvarez, J. C., Romero-Tlalolini, M. de los Á., Pina-Canseco, S., Pérez-Campos Mayoral, L., Muriel, P., Villa-Treviño, S., Baltiérrez-Hoyos, R., Arellanes-Robledo, J., & Vásquez-Garzón, V. R. (2024). Discovery of candidate biomarkers from plasma-derived extracellular vesicles of patients with cirrhosis and hepatocellular carcinoma: An exploratory proteomic study. *Molecular Omics, 20*(7), 483–495. https://doi.org/10.1039/d4mo00043a

Zhang, Y., Fonslow, B. R., Shan, B., Baek, M.-C., & Yates, J. R., III. (2013). Protein analysis by shotgun/bottom-up proteomics. *Chemical Reviews, 113*(4), 2343–2394. https://doi.org/10.1021/cr3003533

Zhao, L., Shi, J., Chang, L., Wang, Y., Liu, S., Li, Y., Zhang, T., Zuo, T., Fu, B., Wang, G., Ruan, Y., Zhang, Y., & Xu, P. (2021). Serum-derived exosomal proteins as potential candidate biomarkers for hepatocellular carcinoma. *ACS Omega, 6*(1), 827–835. https://doi.org/10.1021/acsomega.0c05408
