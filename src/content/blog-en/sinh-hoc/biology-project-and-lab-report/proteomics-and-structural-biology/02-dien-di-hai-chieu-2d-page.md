---
title: '2D-PAGE: IEF Principles, the IPG Workflow, and Reading a Human Plasma Map'
type: article
tags:
  - article
  - biology
  - proteomics
  - electrophoresis
  - plasma-proteome
section: Sinh học
folder: Sinh học / Biology Project and Lab Report / Proteomics and Structural Biology
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Sinh học/BV - 02 - Điện di hai chiều
  (2D-PAGE) (EN).md
url: /en/blog/dien-di-hai-chieu-2d-page/
topic: biology
updated: '2026-12-25'
date: '2026-12-25'
status: draft
order: 2
lang: en
translationUrl: /blog/dien-di-hai-chieu-2d-page/
translationTitle: >-
  Điện di hai chiều 2D-PAGE: nguyên lý IEF, quy trình IPG và đọc bản đồ huyết
  tương
description: >-
  2D-PAGE explained: IEF and SDS-PAGE principles, why urea, CHAPS, DTT and
  iodoacetamide are used, and how to read a human plasma protein map.
isIndex: false
---
Two-dimensional polyacrylamide gel electrophoresis (2D-PAGE) separates intact proteins by two independent properties: isoelectric point (pI) in the first dimension, using isoelectric focusing (IEF), and molecular mass (Mr) in the second, using SDS-PAGE. With immobilized pH gradient (IPG) strips, a large-format gel can resolve more than 5,000 proteins, about 2,000 routinely, and detect less than 1 ng of protein per spot (Görg et al., 2004). If you are a student or new to a proteomics lab, this guide explains why each chemical is in the IPG protocol and walks you through the PLASMA_HUMAN human plasma map from the SWISS-2DPAGE database using 28 familiar proteins. One fact about plasma is worth keeping in mind from the start. Protein concentrations in plasma span more than 10 orders of magnitude (Anderson & Anderson, 2002), so a 2D gel of untreated plasma mostly shows the most abundant proteins.

<div class="callout callout-note">
<p class="callout-title">Quick summary</p>

- Dimension 1 (IEF) separates by pI; dimension 2 (SDS-PAGE) separates by Mr; each spot has a (pI, Mr) coordinate.
- IPGs anchor the buffering groups in the gel, so the pH gradient does not drift (Bjellqvist et al., 1982).
- Urea, thiourea, CHAPS and DTT keep proteins soluble and reduced; equilibrate with DTT first, iodoacetamide second.
- On the PLASMA_HUMAN map, 23 of 28 familiar plasma proteins have spots; a single protein can occupy dozens of spots.
- Concentrations in this group span only about 3.3 orders of magnitude: the top of the plasma proteome.

</div>

## 1. What 2D-PAGE is: the two-dimension principle

2D-PAGE relies on two properties that are nearly unrelated. Two proteins with the same mass rarely share the same pI. When you separate by one property and then the other along perpendicular axes, a single dark band on a one-dimensional gel breaks apart into hundreds of distinct spots.

### 1.1. Protein charge and the isoelectric point

A protein's net charge is the sum of the charges on its ionizable groups: the N-terminal amine, the C-terminal carboxyl, the side chains of Asp, Glu, Cys and Tyr (negative when deprotonated), and those of Lys, Arg and His (positive when protonated). Each group has its own pKa, so the net charge changes with pH. The isoelectric point (pI) is the pH at which the net charge is zero.

For a free amino acid, the pI is the average of the two pKa values on either side of the neutral zwitterion. Glycine averages the pKa of its carboxyl and amino groups; aspartic acid averages the α-carboxyl and the side-chain carboxyl; lysine averages the α-amino group and the side-chain amine (Hofmann & Clokie, 2018). A protein has tens to hundreds of ionizable groups, so you have to sum the charge of every group with the Henderson–Hasselbalch equation and then find the pH that brings the total to zero. Bjellqvist et al. (1993) derived a pK set from the positions where polypeptides actually focus on IPGs in urea and showed that those positions can be predicted from sequence. The ExPASy Compute pI/Mw tool uses that pK set, which was measured on IPGs between pH 4.5 and 7.3 in 9.2–9.8 M urea (SIB Swiss Institute of Bioinformatics, n.d.).

The code below does exactly that calculation for the mature chain of retinol-binding protein 4 (RBP4, UniProt P02753).

```python
# pK set from Bjellqvist et al. (1993), the set used by ExPASy Compute pI/Mw
PK_POS = {"K": 10.0, "R": 12.0, "H": 5.98}
PK_NEG = {"D": 4.05, "E": 4.45, "C": 9.0, "Y": 10.0}
PK_NTERM = {"A": 7.59, "M": 7.0, "S": 6.93, "P": 8.36, "T": 6.82, "V": 7.44, "E": 7.7}
PK_CTERM = {"D": 4.55, "E": 4.75}

def net_charge(seq, pH):
    """Net charge of a polypeptide chain at a given pH."""
    z = 1 / (1 + 10 ** (pH - PK_NTERM.get(seq[0], 7.5)))      # N-terminus
    z -= 1 / (1 + 10 ** (PK_CTERM.get(seq[-1], 3.55) - pH))   # C-terminus
    z += sum(seq.count(k) / (1 + 10 ** (pH - pk)) for k, pk in PK_POS.items())
    z -= sum(seq.count(k) / (1 + 10 ** (pk - pH)) for k, pk in PK_NEG.items())
    return z

def isoelectric_point(seq, lo=0.0, hi=14.0, tol=1e-4):
    """Find the pH where the net charge is zero, by bisection."""
    while hi - lo > tol:
        mid = (lo + hi) / 2
        if net_charge(seq, mid) > 0:
            lo = mid          # still positive: the pI is at a higher pH
        else:
            hi = mid
    return round((lo + hi) / 2, 2)

# Mature RBP4 (UniProt P02753, amino acids 19-201)
rbp4 = ("ERDCRVSSFRVKENFDKARFSGTWYAMAKKDPEGLFLQDNIVAEFSVDETGQMSATAKGRV"
        "RLLNNWDVCADMVGTFTDTEDPAKFKMKYWGVASFLQKGNDDHWIVDTDYDTYAVQYSCRL"
        "LNLDGTCADSYSFVFSRDPNGLPPEAQKIVRQRQEELCLARQYRLIVHNGYCDGRSERNLL")
for pH in (4.0, 7.4):
    print(f"pH {pH}: charge {net_charge(rbp4, pH):+.2f}")
print("pI =", isoelectric_point(rbp4))
# pH 4.0: charge +15.14
# pH 7.4: charge -4.43
# pI = 5.27
```

The result matches Biopython's `isoelectric_point` function, which uses the same pK set; for the UniProt sequences of the proteins in section 3, the two calculations differ by at most 0.005 pH units. At pH 4.0, RBP4 carries about +15 charges and moves toward the cathode. At pH 7.4 it carries about −4 and moves toward the anode. At pH 5.27 the electric field no longer pulls it anywhere.

That is how IEF works. Below its pI, a protein moves toward the cathode; above it, toward the anode; it slows as it approaches the pI and stops there. If diffusion nudges it away, it picks up a charge again and gets pulled back. So IEF both separates proteins and concentrates them into narrow bands. Finding the pI of casein by turbidity, described in the [article on protein properties](/en/blog/xac-dinh-mot-so-tinh-chat-cua-protein/), rests on the same principle: a protein is least soluble at its pI.

### 1.2. Dimension 1: IEF with carrier ampholytes and with IPGs

O'Farrell (1975) combined IEF in urea, detergent and DTT with SDS-PAGE to create high-resolution 2-DE. At the time, the pH gradient came from carrier ampholytes, a mixture of many amphoteric molecules with different pIs that line up in pI order once a field is applied. That gradient is unstable: on long runs it drifts toward the cathode (cathodic drift) and flattens in the middle, so spot positions depend on run time, and different ampholyte batches give different gradients (Görg et al., 2007).

IPGs (immobilized pH gradients) fix this weakness by covalently attaching the buffering groups to the polyacrylamide network itself (Bjellqvist et al., 1982). The gradient is built from fewer than 10 well-defined chemicals (the Immobilines) copolymerized with acrylamide (Görg et al., 2007). Bjellqvist et al. (1982) listed the advantages: cathodic drift disappears entirely, resolution and loading capacity go up, and conductivity and buffering capacity are uniform. According to Görg et al. (2004), IPG-based 2-DE has overcome the limits of carrier-ampholyte 2-DE in reproducibility, handling, resolution, and separation of very acidic or very basic proteins; IPGs work across pH 2.5–12.

Two details often get mixed up. First, in an IPG system carrier ampholytes are still present in the rehydration solution at low concentration, but they do not create the pH gradient; they help keep proteins soluble and scavenge cyanate (section 2). Second, an IEF gel has a low polyacrylamide concentration and large pores, so proteins move according to charge without being sieved by size.

### 1.3. Dimension 2: SDS-PAGE

After IEF, the IPG strip is laid horizontally across an SDS-PAGE gel. Reynolds and Tanford (1970) showed that many different proteins bind the same amount of sodium dodecyl sulfate per gram of protein. Once the chain is unfolded and reduced, the SDS coat swamps the protein's own charge, the charge-to-mass ratio becomes nearly constant, and proteins separate by size as they pass through the gel mesh. The discontinuous buffer system widely used for SDS-PAGE goes back to Laemmli (1970).

Every spot on a 2D gel therefore has a (pI, Mr) coordinate. Both values are apparent: glycoproteins, highly charged proteins and proteins with post-translational modifications often sit away from the values calculated from sequence. Section 3 measures that offset on real data.

## 2. The IPG workflow step by step, and why each component is there

```mermaid
flowchart TB
    A[Plasma] --> B[Precipitate protein, remove salt and lipid]
    B --> C[Quantify protein]
    C --> D[Rehydrate IPG strip with sample]
    D --> E[IEF at 20 °C: separate by pI]
    E --> F[Equilibration I: SDS, urea, glycerol, DTT]
    F --> G[Equilibration II: iodoacetamide]
    G --> H[SDS-PAGE: separate by Mr]
    H --> I[Stain and image the gel]
    I --> J[Image analysis, spot picking, mass spectrometry]
```

Table 1 pairs each step with the reference components from the Görg group's laboratory manual and the physicochemical role of each. Commercial kits may use other concentrations, but what each component does stays the same.

**Table 1.** Reference components and their roles in IPG-based 2-DE

| Step | Reference component | Role | Source |
|---|---|---|---|
| Sample preparation | TCA/acetone precipitation | Removes salt and lipid; inactivates proteases | Görg et al. (2007) |
| Quantification | Bradford | Know how much protein you load | Bradford (1976) |
| Sample solubilization buffer | 7 M urea + 2 M thiourea | Chaotropes: unfold proteins, increase solubility | Görg et al. (2007); Rabilloud (1998) |
|  | 4% CHAPS | Zwitterionic detergent, adds no charge | Hjelmeland (1980); Görg et al. (2007) |
|  | 1% DTT (about 65 mM) | Reduces disulfide bonds | Görg et al. (2007) |
|  | 2% carrier ampholytes | Improve solubility; scavenge cyanate from urea | Görg et al. (2007) |
| IEF | 20 °C; initially ≤ 50 µA per strip and 150 V | Keeps spot positions stable; avoids heating from salt | Görg et al. (2007) |
| Equilibration I | 50 mM Tris-HCl pH 8.8; 2% SDS; 6 M urea; 30% glycerol; 1% DTT; 10–15 min | SDS coats proteins; urea and glycerol reduce electroendosmosis; DTT keeps proteins reduced | Görg et al. (2007) |
| Equilibration II | Same, with 4% iodoacetamide instead of DTT; 10–15 min | Alkylates excess DTT and –SH groups | Görg et al. (1987, 2007) |
| SDS-PAGE | Strip placed on the gel, optionally sealed with agarose | Separates by Mr | Görg et al. (2007) |
| Staining | Coomassie, silver, fluorescence | Makes spots visible | Görg et al. (2007) |

**Sample preparation.** Salt raises the conductivity of the IPG strip, which drives the current up, generates heat and distorts the gradient. Lipids interact with proteins and use up detergent. Precipitating proteins with TCA/acetone removes these substances and inactivates proteases, but it can also cost you some protein, because certain proteins dissolve in organic solvent or do not redissolve after precipitation (Görg et al., 2007). The protein is then quantified, usually with the Bradford (1976) method, so that gels you want to compare receive the same amount of protein.

**Solubilization and rehydration buffer.** Urea breaks hydrogen bonds and unfolds proteins without an ionic detergent. Thiourea dissolves hydrophobic proteins better, and 2 M thiourea plus 7 M urea is the standard recipe for hard-to-dissolve samples (Rabilloud, 1998; Görg et al., 2007). The detergent has to be nonionic or zwitterionic, such as CHAPS, a zwitterionic derivative of cholic acid (Hjelmeland, 1980), because an ionic detergent would add charge to the proteins and wreck the IEF. DTT reduces disulfide bonds so the chains come apart. The dry IPG strip is rehydrated in this solution. You can load the sample during rehydration (in-gel rehydration), which suits high protein loads, or apply it with a cup on the surface of a strip that has already been rehydrated (Görg et al., 2007).

**IEF.** At the start, the current is limited to about 50 µA per strip and 150 V to avoid Joule heating, since there is still a lot of salt. As the salt ions migrate to the electrodes, conductivity falls and the voltage is raised step by step to several thousand volts. The paper pads under the electrodes are where the salt collects, and they can be replaced mid-run to desalt the sample right in the gel. The temperature is held at 20 °C because spot positions along the pH axis shift with temperature (Görg et al., 2007).

**Carbamylation.** Urea in solution exists in equilibrium with ammonium cyanate. Cyanate reacts with the amino groups of lysine and the N-terminus and removes a positive charge, so the protein's pI shifts and you get artifact spots. That is why solutions containing urea must never be heated above 37 °C, and why carrier ampholytes are added as cyanate scavengers (Görg et al., 2007). McCarthy et al. (2003) found that carbamylation does not occur during electrophoresis in urea, even on long runs, but it can become a serious problem when samples are prepared and stored without temperature control. At the other extreme, urea crystallizes in the cold, so urea extracts are centrifuged at 15 °C rather than 4 °C (Görg et al., 2007).

**Equilibration.** After IEF, the proteins in the IPG strip have to be coated with SDS before they move into the second dimension. Focused proteins bind more tightly to the fixed charged groups of an IPG gel than to a carrier-ampholyte gel, so the strip needs 10–15 minutes of equilibration plus urea and glycerol to reduce electroendosmosis and help the proteins transfer into the SDS gel (Görg et al., 2007). Step I contains DTT to keep proteins reduced. Step II swaps DTT for iodoacetamide. Iodoacetamide alkylates leftover DTT; otherwise the DTT migrates through the SDS gel and causes point streaking that shows up clearly after silver staining (Görg et al., 1987). Iodoacetamide also alkylates cysteine –SH groups, which prevents disulfide bonds from re-forming and simplifies in-gel digestion for mass spectrometry (Görg et al., 2007). The order cannot be reversed: alkylate before reducing and the cysteines are still locked in disulfide bonds.

**Choosing the pH range of the IPG strip.** Wide ranges (3–10, 3–12) give an overview; a medium range such as 4–7, or a narrow range, gives higher resolution per pH unit (Görg et al., 2007). A quick calculation for a linear gradient: on a 7 cm strip, a 3–10 range gives about 1 cm per pH unit, and a 4–7 range gives about 2.3 cm. On the PLASMA_HUMAN map in section 3, 88.2% of the 634 spots fall between pI 4 and 7; leaving out the immunoglobulin entries, 208 of the 211 spots of the 20 proteins in Table 2 fall in that range. A 4–7 strip therefore covers most classical plasma proteins, while immunoglobulin chains, which reach a pI of about 9, only show up fully on a wide range.

<div class="callout callout-warning">
<p class="callout-title">Common mistakes</p>

- Air bubbles trapped under the IPG strip when you lay it in the rehydration groove; the strip should also stay movable rather than sticking to the tray (Görg et al., 2007).
- Rehydrating at the wrong temperature: strips are covered with silicone oil and rehydrated overnight at about 20 °C; above 37 °C risks carbamylation, and below 10 °C urea crystallizes (Görg et al., 2007).
- Running IEF too long: the IPG gel exudes water at its surface because of reverse electroendosmotic flow, causing horizontal streaks at the basic end and loss of protein (Görg et al., 2007).

</div>

## 3. Reading a plasma map: 28 proteins on PLASMA_HUMAN

### 3.1. Data and matching method

SWISS-2DPAGE is the 2-DE database of the Swiss Institute of Bioinformatics. It holds reference maps whose spots were identified by sequencing, mass spectrometry, antibodies or gel matching (Hoogland et al., 2004). The database is no longer updated, but the data can still be downloaded from the Expasy FTP server. The example below uses the file `ch2d19_2.dat` (release 19.2, November 2011; SIB Swiss Institute of Bioinformatics, 2011). The PLASMA_HUMAN human plasma map has 69 entries and 634 spots, with pI from 4.11 to 9.20 and apparent Mr from 7.3 to 190.6 kDa. It is a historical map, useful for illustration, not a current standard.

The matching takes three steps: take 28 familiar plasma proteins by their current UniProt names (The UniProt Consortium, 2023); find their spots on PLASMA_HUMAN; and compute the theoretical pI and Mr of each mature chain (signal peptide removed) with the Bjellqvist et al. (1993) pK set. Each SWISS-2DPAGE entry records spots in the form `SPOT <id>=<pI>/<Mr>`; the following code turns that format into a table.

```python
import io, re
import pandas as pd

sample = """ID   A1AT_HUMAN; STANDARD; 2DG.
2D   -!- MASTER: PLASMA_HUMAN;
2D   -!-   PI/MW: SPOT 2D-0004QH=4.91/57706;
2D   -!-   PI/MW: SPOT 2D-0004QK=4.87/57549;
2D   -!-   PI/MW: SPOT 2D-0004R9=5.00/56313;
2D   -!-   PI/MW: SPOT 2D-0004XH=4.99/48369;
ID   HPT_HUMAN; STANDARD; 2DG.
2D   -!- MASTER: PLASMA_HUMAN;
2D   -!-   PI/MW: SPOT 2D-0004ZV=4.88/44344;
2D   -!-   PI/MW: SPOT 2D-00052T=5.69/40342;
2D   -!-   PI/MW: SPOT 2D-0005G9=5.68/17069;
2D   -!-   PI/MW: SPOT 2D-0012J9=5.13/11861;
"""
rows, entry = [], None
for line in io.StringIO(sample):
    if line.startswith("ID   "):
        entry = line[5:].split(";")[0]          # entry name, e.g. A1AT_HUMAN
    m = re.search(r"SPOT (\S+)=([\d.]+)/(\d+);", line)
    if m:
        rows.append({"protein": entry, "spot": m[1],
                     "pI": float(m[2]), "Mr_kDa": int(m[3]) / 1000})
spots = pd.DataFrame(rows)
print(spots.groupby("protein").agg(
    n_spots=("spot", "size"),
    pI_min=("pI", "min"), pI_max=("pI", "max"),
    Mr_min=("Mr_kDa", "min"), Mr_max=("Mr_kDa", "max")).round(2))
#             n_spots  pI_min  pI_max  Mr_min  Mr_max
# protein
# A1AT_HUMAN        4    4.87    5.00   48.37   57.71
# HPT_HUMAN         4    4.88    5.69   11.86   44.34
```

In the real file, one entry can appear on several maps (liver, cerebrospinal fluid, plasma, and so on), so you need to filter for the `MASTER: PLASMA_HUMAN` block before counting. Immunoglobulins sit in pooled entries with their own identifiers, so they have to be mapped by hand.

### 3.2. The 28 proteins by functional group

**Table 2.** 28 plasma proteins grouped by function (protease inhibitors, transport and binding, complement, coagulation, immunoglobulins, other): theoretical values and spots on PLASMA_HUMAN

| Protein (accession) | Theoretical Mr (kDa) / pI | Spots | pI; apparent Mr (kDa) |
|---|---|---|---|
| A1AT (P01009) | 44.3 / 5.37 | 22 | 4.87–5.11; 48.4–108.9 |
| AACT (P01011) | 45.3 / 5.32 | 20 | 4.57–4.79; 56.8–65.2 |
| A2MG (P01023) | 160.8 / 5.98 | 11 | 5.33–5.62; 186.7–190.6 |
| ALBU (P02768) | 66.5 / 5.67 | 7 | 5.56–7.38; 21.0–68.3 |
| AFAM (P43652) | 66.6 / 5.58 | 0 | none |
| TRFE (P02787) | 75.2 / 6.70 | 22 | 6.14–6.64; 75.7–87.2 |
| HEMO (P02790) | 49.3 / 6.43 | 7 | 4.48–5.59; 18.3–77.2 |
| HPT (P00738) | β 27.3 / 6.32; α 15.9 / 5.57 | 24 | 4.81–6.07; 11.9–44.5 |
| CERU (P00450) | 120.1 / 5.41 | 27 | 4.96–5.36; 123.7–161.3 |
| RET4 (P02753) | 21.1 / 5.27 | 3 | 5.06–5.24; 19.8–20.2 |
| APOA1 (P02647) | 28.1 / 5.27 | 9 | 4.79–7.27; 7.5–23.5 |
| APOA4 (P06727) | 43.4 / 5.18 | 8 | 4.87–5.16; 9.1–43.6 |
| APOH (P02749) | 36.3 / 8.37 | 0 | none |
| CLUS (P10909) | α 25.9 / 5.66; β 24.2 / 6.27 | 17 | 4.73–5.07; 35.2–39.5 |
| CO3 (P01024) | β 71.3 / 6.82; α 113.0 / 5.55 | 6 | 4.84–6.98; 40.9–71.5 |
| CO4B (P0C0L5) | γ 33.1 / 6.37 | 2 | 6.41–6.54; 31.7–31.9 |
| CO6 (P13671) | 102.4 / 6.17 | 0 | none |
| CO7 (P10643) | 91.1 / 6.09 | 0 | none |
| CFAB (P00751) | 83.0 / 6.66 | 6 | 5.88–6.28; 99.2–104.3 |
| CFAH (P08603) | 137.1 / 6.12 | 0 | none |
| CFAI (P05156) | heavy 35.3 / 6.69; light 27.6 / 6.24 | 1 | 5.03; 37.9 |
| FIBB (P02675) | 50.8 / 7.95 | 4 | 6.10–6.55; 54.8–56.2 |
| PLMN (P00747) | 88.4 / 7.08 | 7 | 6.32–6.49; 112.8–116.1 |
| γ heavy chain (pooled entry IGHG_HUMAN) | – | 80 | 6.15–9.02; 50.7–112.0 |
| α heavy chain (pooled entry IGHA_HUMAN) | – | 7 | 5.04–5.61; 62.4–62.6 |
| Ig light chain (pooled entry IGLC_HUMAN) | – | 158 | 4.94–8.81; 22.6–29.4 |
| A1BG (P04217) | 51.9 / 5.63 | 6 | 4.99–5.25; 73.4–76.0 |
| HBB (P68871) | 15.9 / 6.81 | 2 | 6.88–7.05; 10.5 |

*Note:* Theoretical Mr and pI are calculated on the mature chain (UniProt, accessed December 25, 2026); for multi-chain proteins, the chain related to the spots is listed. On SWISS-2DPAGE, immunoglobulins are stored in pooled entries (γ heavy chain, α heavy chain, and a light chain entry shared by kappa and lambda), so no theoretical values are given. These three rows stand in for IGHG1 (P01857), IGHA1 (P01876) and IGKC (P01834) in the list of 28 proteins; the 158 spots in the light chain row belong to the whole shared light chain entry, not to kappa chains alone.

Of the 28 proteins, 23 have spots on PLASMA_HUMAN, 456 spots in total. The five with no entry on this map are afamin (AFAM), beta-2-glycoprotein 1 (APOH), complement factor H (CFAH), C6 and C7; the data file gives no reason. Absence from the map only means the spot was not identified, not that the protein is missing from plasma.

The transport and binding group is the largest: albumin, transferrin, hemopexin, haptoglobin, ceruloplasmin, RBP4 and the apolipoproteins. Among the protease inhibitors, A1AT and AACT are serpins, whereas alpha-2-macroglobulin (A2MG) belongs to the protease inhibitor I39 family, not the serpins (UniProt P01023). The complement system has seven members on the list; this group is also a frequent signature in the proteome of plasma extracellular vesicles, as discussed in the [essay on exosome proteins in liver cancer](/en/blog/seminar-nghien-cuu-xac-dinh-he-protein-exosome-trong-benh-nhan-ung-thu-gan-su-du/). Hemoglobin β (HBB) is not a plasma protein; SWISS-2DPAGE labels its spots on PLASMA_HUMAN as "red cell contamination," a sign that red cells got into the sample during collection or handling.

### 3.3. Spot trains, subunits and apparent Mr

![Spots of 23 proteins on the PLASMA_HUMAN map (SWISS-2DPAGE release 19.2)](/vault-assets/bv-02-ien-di-hai-chieu-2d-page-1-en-a8253068.webp)
*Figure 1. Spots of 23 proteins on the PLASMA_HUMAN map (SWISS-2DPAGE release 19.2). The × marks show the theoretical pI/Mr of the mature chain for six proteins, with arrows pointing to the experimental spot cluster.*

Figure 1 redraws the spots of the 23 proteins as a virtual gel. You can read four things from it.

**Horizontal spot trains.** A protein usually does not give one spot but a row of spots with the same Mr and different pIs. The immunoglobulin light chain has 158 spots, the γ heavy chain 80, ceruloplasmin 27, haptoglobin 24, and A1AT and transferrin 22 each. For immunoglobulins, the reason is that every antibody has its own variable region. For the other proteins, the main reason is post-translational modification: Görg et al. (2007) note that phosphorylated, glycosylated or partially cleaved proteins often appear as spot trains along the horizontal or vertical axis. UniProt lists three complex N-glycan sites on A1AT and four on the haptoglobin β chain. The number of glycan branches and of negatively charged sialic acid residues varies from molecule to molecule, so each form has a slightly different pI.

**Theory versus experiment.** Mature A1AT has a theoretical Mr of 44.3 kDa and a pI of 5.37, yet its main spot cluster sits at 48–58 kDa and pI 4.87–5.11. It runs heavier and more acidic, which is exactly the direction expected for a sialylated glycoprotein. Fibrinogen β, with one N-glycan site, shifts even further to the acidic side: theoretical pI 7.95, spots at 6.10–6.55. RBP4, by contrast, has no glycan sites in UniProt and lands close to theory: 21.1 kDa and pI 5.27 versus spots at 19.8–20.2 kDa and pI 5.06–5.24. Albumin, which carries no N-glycans except in two rare variants according to UniProt, also sits near its theoretical position (main cluster around 67 kDa, pI 5.56–5.88). The documentation for ExPASy Compute pI/Mw points out that the tool ignores post-translational modifications and that glycosylation can make a protein migrate to a different position on a 2D gel (SIB Swiss Institute of Bioinformatics, n.d.).

**Multi-chain proteins.** 2D gels run under reducing conditions, so proteins made of several chains joined by disulfide bonds come apart into separate chains. Haptoglobin gives a β-chain cluster around 37–44 kDa and small α-chain spots near 17 kDa and 12 kDa; SWISS-2DPAGE records the Hp1-1, Hp2-1 and Hp2-2 phenotypes as positional variants. The β cluster is much heavier than the theoretical 27.3 kDa, consistent with the four N-glycans on that chain. C3 gives a β-chain cluster at 71 kDa and pI 6.4–7.0, matching the theoretical β chain at 71.3 kDa and pI 6.82, plus one spot at 40.9 kDa and pI 4.84, close to the α' fragment at 39.5 kDa and pI 4.79. For C4, the map records only the γ chain, at 31.7 kDa. Fibrinogen β (FIBB) is just one of fibrinogen's three chains. A single "protein" on the list can therefore occupy several distant regions of the gel.

**Apparent Mr is off in both directions.** Mr on a gel is interpolated from standards. Glycoproteins usually run heavier than theory (A1AT, transferrin, ceruloplasmin), but some small proteins run lighter: the main APOA1 cluster sits at about 23 kDa versus 28.1 kDa in theory, and HBB at 10.5 kDa versus 15.9 kDa. An Mr read from a gel is only an estimate; identifying a spot takes mass spectrometry, sequencing or antibodies.

## 4. Limits of plasma 2-DE and how to work around them

The map in section 3 only shows what made it onto the gel. What does not make it is just as important, because it determines which questions about plasma a 2D gel can answer.

### 4.1. Dynamic range

According to Anderson and Anderson (2002), besides the classical plasma proteins, plasma contains proteins leaking from every tissue and a vast number of immunoglobulin sequences, with more than 10 orders of magnitude in concentration between albumin and the rarest proteins measured clinically. The authors argued that the narrow dynamic range of the technologies of the time, 2D gels and mass spectrometry included, had limited the list of proteins reported in plasma to 289.

![Reference concentrations of the 20 proteins in Table 2 that have a concentration listed in SWISS-2DPAGE (log scale)](/vault-assets/bv-02-ien-di-hai-chieu-2d-page-2-en-c9002ad7.webp)
*Figure 2. Reference concentrations of the 20 proteins in Table 2 that have a concentration listed in SWISS-2DPAGE (log scale).*

Figure 2 shows that the proteins in Table 2 span only 30–35 mg/L (RBP4, factor I) to 55,000 mg/L (albumin), roughly 3.3 orders of magnitude. That is only the top of the plasma proteome. Even at the low end of their reference ranges, albumin and IgG together (43,000 mg/L) outweigh the combined upper limits of the other 18 proteins (about 30,800 mg/L); on a gel, these two proteins tend to form dark zones that spill over neighboring spots. Gygi et al. (2000) showed the same limit with yeast proteins. A narrow pH 4.9–5.7 IPG gel loaded with 0.5 mg of protein showed more than 1,500 spots after silver staining. Yet among 50 spots in a 4 cm² region identified by mass spectrometry, none came from genes with a codon bias below 0.1, the low-abundance proteins, even though half of all yeast genes fall in that group. The sample was yeast, but the reason applies to plasma too: the concentration range of the sample is wider than what the gel can display.

### 4.2. Depleting abundant proteins and prefractionation

Echan et al. (2005) used an antibody column to remove the six most abundant proteins ("Top-6"), which took out about 85% of total protein from serum or plasma and allowed 10–20 times more sample to be loaded onto a 2D gel. The number of new spots was modest, however, and most of them were minor forms of relatively abundant proteins. Pieper et al. (2003) went further. They removed abundant proteins by immunoaffinity, then split the sample into 74 fractions by anion-exchange and size-exclusion chromatography before running 2-DE. The result was nearly 3,700 spots and 325 distinct proteins in serum. The price is dozens of gels per sample: to see low-abundance proteins, you have to split the sample into many parts. Isolating extracellular vesicles before analysis is a different route to enrichment; see the [article on isolating EVs from plasma](/en/blog/phan-tach-exosome-va-cac-bong-ngoai-bao-tu-huyet-tuong-nguoi/).

### 4.3. Hard-to-see proteins and choosing a stain

Görg et al. (2007) list very hydrophobic proteins, membrane proteins and low-abundance proteins as a shared limitation of most proteomic technologies. Thiourea and newer zwitterionic detergents improve solubility (Rabilloud, 1998), but they do not remove this limitation.

**Table 3.** Three approaches to staining 2D gels

| Stain | Sensitivity | Mass spectrometry compatibility | Source |
|---|---|---|---|
| Colloidal Coomassie G-250 ("blue silver") | Detects about 1 ng of BSA; close to, but still below, classical silver staining | Full | Candiano et al. (2004) |
| Silver staining | Most sensitive of the colorimetric stains | Yes, with a suitable protocol; sequencing at the low-nanogram level | Candiano et al. (2004); Shevchenko et al. (1996) |
| Fluorescence (DIGE) | Two samples labeled with two different fluorescent dyes, run on the same gel | Yes | Ünlü et al. (1997) |

Shevchenko et al. (1996) showed that proteins from silver-stained gels give the same peptide maps as proteins from Coomassie-stained gels. Blue silver is fully compatible with mass spectrometry because the dye does not bind covalently to proteins (Candiano et al., 2004). Standard Coomassie formulations such as R-250 are less sensitive than blue silver (Candiano et al., 2004), but for the strong spots of abundant proteins they are still enough to pick spots for digestion and mass spectrometry ([article on in-gel protein digestion](/en/blog/thuy-phan-protein-trong-gel-dien-di/)). DIGE removes gel-to-gel variation because both samples run on one gel.

## 5. 2-DE in proteomics today

Görg et al. (2004) called IPG-based 2-DE combined with mass spectrometry the "workhorse" of proteomics, because the gel gives a map of intact proteins that reflects expression levels, isoforms and post-translational modifications. LC-MS/MS methods analyze peptides, so they lose the pI and Mr of the original protein ([article on LC-MS/MS](/en/blog/sac-ky-long-khoi-pho-lc-ms-ms-va-nhan-dang-protein/)). Rabilloud et al. (2010) reviewed the known limitations of 2D gels but also stressed their underrated strengths: ruggedness, high resolution and the ability to separate intact proteins.

In a plasma proteomics workflow, the 2D gel is the first step. The gel image is quantified with software ([article on 2D gel image analysis](/en/blog/phan-tich-hinh-anh-ban-gel-dien-di-hai-chieu-su-dung-phan-mem-phoretix/)), spots are picked and digested ([article on in-gel digestion](/en/blog/thuy-phan-protein-trong-gel-dien-di/)), and the proteins are identified by mass spectrometry ([article on MALDI-TOF MS](/en/blog/phan-tich-khoi-pho-maldi-tof-ms-va-nhan-dang-protein-pmf/)). The broader context of proteomics and protein structure is covered in the [proteomics overview](/en/blog/proteomics-va-cau-truc-protein/).

## 6. Frequently asked questions

**Why equilibrate with DTT first and iodoacetamide second?** DTT reduces disulfide bonds and keeps cysteines in the –SH form. Iodoacetamide then caps those –SH groups and destroys leftover DTT, which prevents point streaking on silver-stained gels (Görg et al., 1987, 2007).

**Should I pick a pH 3–10 or a pH 4–7 IPG strip?** A 3–10 strip gives an overview, including the basic immunoglobulin chains. A 4–7 strip stretches out the region where most classical plasma proteins sit (section 2), so it separates closely spaced spot trains better. Always record the pH range alongside the gel image.

**Why does one protein give many spots?** Glycosylation and other post-translational modifications change the pI from molecule to molecule; multi-chain proteins come apart under reducing conditions; cleavage creates fragments; and for immunoglobulins, every antibody has a different variable region (section 3.3).

## 7. Conclusion

When you read a 2D gel of plasma, keep three things in mind. One protein can occupy dozens of spots. Multi-chain proteins split into regions far apart from each other. The Mr you read off the gel often differs from the theoretical value. A gel of untreated plasma mostly shows the most abundant proteins; to go deeper, you have to deplete abundant proteins or fractionate the sample before the run.

When you run gels yourself, record at least the pH range and length of the IPG strip, the IEF program (V·h), the protein load, the SDS gel concentration and the staining method. Without these details, a gel image is hard to compare with a reference map and hard to reuse at the image analysis stage. If your gel shows horizontal streaks at the basic end or point streaking after silver staining, check the IEF time and the iodoacetamide equilibration step first (section 2).

## References

Anderson, N. L., & Anderson, N. G. (2002). The human plasma proteome: History, character, and diagnostic prospects. *Molecular & Cellular Proteomics, 1*(11), 845–867. https://doi.org/10.1074/mcp.R200007-MCP200

Bjellqvist, B., Ek, K., Righetti, P. G., Gianazza, E., Görg, A., Westermeier, R., & Postel, W. (1982). Isoelectric focusing in immobilized pH gradients: Principle, methodology and some applications. *Journal of Biochemical and Biophysical Methods, 6*(4), 317–339. https://doi.org/10.1016/0165-022X(82)90013-6

Bjellqvist, B., Hughes, G. J., Pasquali, C., Paquet, N., Ravier, F., Sanchez, J.-C., Frutiger, S., & Hochstrasser, D. (1993). The focusing positions of polypeptides in immobilized pH gradients can be predicted from their amino acid sequences. *Electrophoresis, 14*(10), 1023–1031. https://doi.org/10.1002/elps.11501401163

Bradford, M. M. (1976). A rapid and sensitive method for the quantitation of microgram quantities of protein utilizing the principle of protein-dye binding. *Analytical Biochemistry, 72*(1–2), 248–254. https://doi.org/10.1016/0003-2697(76)90527-3

Candiano, G., Bruschi, M., Musante, L., Santucci, L., Ghiggeri, G. M., Carnemolla, B., Orecchia, P., Zardi, L., & Righetti, P. G. (2004). Blue silver: A very sensitive colloidal Coomassie G-250 staining for proteome analysis. *Electrophoresis, 25*(9), 1327–1333. https://doi.org/10.1002/elps.200305844

Echan, L. A., Tang, H.-Y., Ali-Khan, N., Lee, K., & Speicher, D. W. (2005). Depletion of multiple high-abundance proteins improves protein profiling capacities of human serum and plasma. *Proteomics, 5*(13), 3292–3303. https://doi.org/10.1002/pmic.200401228

Görg, A., Klaus, A., Lück, C., Weiland, F., & Weiss, W. (2007). *Two-dimensional electrophoresis with immobilized pH gradients for proteome analysis: A laboratory manual*. Technische Universität München. https://web.archive.org/web/20210116143715/https://www.proteomik.wzw.tum.de/fileadmin/documents/2D_Manual-Gorg_2007-short.pdf

Görg, A., Postel, W., Weser, J., Günther, S., Strahler, J. R., Hanash, S. M., & Somerlot, L. (1987). Elimination of point streaking on silver stained two-dimensional gels by addition of iodoacetamide to the equilibration buffer. *Electrophoresis, 8*(2), 122–124. https://doi.org/10.1002/elps.1150080207

Görg, A., Weiss, W., & Dunn, M. J. (2004). Current two-dimensional electrophoresis technology for proteomics. *Proteomics, 4*(12), 3665–3685. https://doi.org/10.1002/pmic.200401031

Gygi, S. P., Corthals, G. L., Zhang, Y., Rochon, Y., & Aebersold, R. (2000). Evaluation of two-dimensional gel electrophoresis-based proteome analysis technology. *Proceedings of the National Academy of Sciences, 97*(17), 9390–9395. https://doi.org/10.1073/pnas.160270797

Hjelmeland, L. M. (1980). A nondenaturing zwitterionic detergent for membrane biochemistry: Design and synthesis. *Proceedings of the National Academy of Sciences, 77*(11), 6368–6370. https://doi.org/10.1073/pnas.77.11.6368

Hofmann, A., & Clokie, S. (Eds.). (2018). *Wilson and Walker's principles and techniques of biochemistry and molecular biology* (8th ed.). Cambridge University Press. https://doi.org/10.1017/9781316677056

Hoogland, C., Mostaguir, K., Sanchez, J.-C., Hochstrasser, D. F., & Appel, R. D. (2004). SWISS-2DPAGE, ten years later. *Proteomics, 4*(8), 2352–2356. https://doi.org/10.1002/pmic.200300830

Laemmli, U. K. (1970). Cleavage of structural proteins during the assembly of the head of bacteriophage T4. *Nature, 227*(5259), 680–685. https://doi.org/10.1038/227680a0

McCarthy, J., Hopwood, F., Oxley, D., Laver, M., Castagna, A., Righetti, P. G., Williams, K., & Herbert, B. (2003). Carbamylation of proteins in 2-D electrophoresis: Myth or reality? *Journal of Proteome Research, 2*(3), 239–242. https://doi.org/10.1021/pr025564b

O'Farrell, P. H. (1975). High resolution two-dimensional electrophoresis of proteins. *Journal of Biological Chemistry, 250*(10), 4007–4021. https://doi.org/10.1016/S0021-9258(19)41496-8

Pieper, R., Gatlin, C. L., Makusky, A. J., Russo, P. S., Schatz, C. R., Miller, S. S., Su, Q., McGrath, A. M., Estock, M. A., Parmar, P. P., Zhao, M., Huang, S.-T., Zhou, J., Wang, F., Esquer-Blasco, R., Anderson, N. L., Taylor, J., & Steiner, S. (2003). The human serum proteome: Display of nearly 3700 chromatographically separated protein spots on two-dimensional electrophoresis gels and identification of 325 distinct proteins. *Proteomics, 3*(7), 1345–1364. https://doi.org/10.1002/pmic.200300449

Rabilloud, T. (1998). Use of thiourea to increase the solubility of membrane proteins in two-dimensional electrophoresis. *Electrophoresis, 19*(5), 758–760. https://doi.org/10.1002/elps.1150190526

Rabilloud, T., Chevallet, M., Luche, S., & Lelong, C. (2010). Two-dimensional gel electrophoresis in proteomics: Past, present and future. *Journal of Proteomics, 73*(11), 2064–2077. https://doi.org/10.1016/j.jprot.2010.05.016

Reynolds, J. A., & Tanford, C. (1970). Binding of dodecyl sulfate to proteins at high binding ratios: Possible implications for the state of proteins in biological membranes. *Proceedings of the National Academy of Sciences, 66*(3), 1002–1007. https://doi.org/10.1073/pnas.66.3.1002

Shevchenko, A., Wilm, M., Vorm, O., & Mann, M. (1996). Mass spectrometric sequencing of proteins from silver-stained polyacrylamide gels. *Analytical Chemistry, 68*(5), 850–858. https://doi.org/10.1021/ac950914h

SIB Swiss Institute of Bioinformatics. (n.d.). *Compute pI/Mw: Documentation*. Expasy. Retrieved December 25, 2026, from https://web.expasy.org/compute_pi/pi_tool-doc.html

SIB Swiss Institute of Bioinformatics. (2011). *SWISS-2DPAGE* (Release 19.2) [Data set]. Expasy. https://ftp.expasy.org/databases/swiss-2dpage/

The UniProt Consortium. (2023). UniProt: The Universal Protein Knowledgebase in 2023. *Nucleic Acids Research, 51*(D1), D523–D531. https://doi.org/10.1093/nar/gkac1052

Ünlü, M., Morgan, M. E., & Minden, J. S. (1997). Difference gel electrophoresis: A single gel method for detecting changes in protein extracts. *Electrophoresis, 18*(11), 2071–2077. https://doi.org/10.1002/elps.1150181133
