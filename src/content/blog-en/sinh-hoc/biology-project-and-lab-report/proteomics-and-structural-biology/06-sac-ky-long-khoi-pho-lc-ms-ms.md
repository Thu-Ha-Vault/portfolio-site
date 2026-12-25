---
title: 'SCX–RP 2D-LC with MALDI-TOF/TOF: How a Proteomics LC-MS/MS System Works'
type: article
tags:
  - article
  - biology
  - proteomics
  - mass-spectrometry
  - chromatography
section: Sinh học
folder: Sinh học / Biology Project and Lab Report / Proteomics and Structural Biology
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Sinh học/BV - 06 - Sắc ký lỏng - khối phổ
  LC-MS-MS (EN).md
url: /en/blog/sac-ky-long-khoi-pho-lc-ms-ms-va-nhan-dang-protein/
topic: biology
updated: '2026-12-26'
date: '2026-12-26'
status: draft
order: 6
lang: en
translationUrl: /blog/sac-ky-long-khoi-pho-lc-ms-ms-va-nhan-dang-protein/
translationTitle: >-
  Sắc ký lỏng hai chiều SCX–RP ghép MALDI-TOF/TOF: đọc hiểu một hệ LC-MS/MS
  proteomics
description: >-
  2D SCX–RP chromatography with MALDI-TOF/TOF: orthogonal separation, desalting
  traps, a 396-minute run schedule, b/y ions, FDR and Python code.
isIndex: false
---
Two-dimensional SCX–RP liquid chromatography coupled to MALDI-TOF/TOF separates a tryptic peptide mixture first by charge and then by hydrophobicity before mass analysis, so the instrument can select and fragment more peptides. The example system in this article uses a 50 × 1 mm strong cation exchange column, six CapTrap desalting cartridges and a 100 × 0.3 mm C18 column, runs three coordinated programs over 396 minutes, and spots each fraction onto a MALDI plate. The main gradient climbs about 1.25% acetonitrile per minute, and spectra are calibrated with two porcine trypsin autolysis peptides at m/z 842.509 and 2211.104. It is written for proteomics students and technicians who need to understand why an HPLC program table looks the way it does, with calculation code and a comparison against a published nano-LC-ESI-MS/MS workflow.

<div class="callout callout-note">
<p class="callout-title">Quick summary</p>

- SCX separates peptides by charge, RP by hydrophobicity; the two dimensions are close to orthogonal, so combining them resolves more peptides.
- The salt used to elute the first dimension has to be removed on a CapTrap cartridge before the peptides reach the second dimension and the mass spectrometer.
- Six SCX fractions, each with its own 60-minute RP cycle; cycles start 60.5 minutes apart, for 396 minutes in total.
- MALDI produces mostly singly charged ions, ESI produces multiply charged ions; the two approaches share 63% of identified proteins.
- Precursor and fragment ion lists are only the input; protein-level conclusions require a database search with FDR control.

</div>

## 1. What two-dimensional LC-MALDI is, and why peptides are separated before MS

Most mass spectrometry-based proteomics is bottom-up: proteins are digested with trypsin into peptides, the instrument measures the peptides, and software infers the proteins back from them (Aebersold & Mann, 2003). Michalski et al. (2011) counted more than 100,000 peptide features eluting in a single shotgun run, yet data-dependent acquisition (DDA) selected only about 16% of them for fragmentation. Separating peptides before they enter the instrument reduces how many compete within the same scan.

Plasma makes the problem harder. Its protein concentrations span more than 10 orders of magnitude, from albumin to the rarest proteins measured in the clinic (Anderson & Anderson, 2002), so peptides from a handful of abundant proteins easily swamp the rest.

There are two routes to separation (Figure 1). The gel route separates intact proteins on a [two-dimensional gel](/en/blog/dien-di-hai-chieu-2d-page/), excises spots, runs an [in-gel digestion](/en/blog/thuy-phan-protein-trong-gel-dien-di/) and then measures them; Shevchenko et al. (1996) used this approach to sequence proteins from silver-stained gels by mass spectrometry. The shotgun route digests the whole protein mixture first and then separates the peptides by liquid chromatography. This article follows the second route.

```mermaid
flowchart TB
    A["Protein mixture"] --> B["2D gel: separate proteins"]
    A --> C["Digest the whole mixture with trypsin"]
    B --> D["Excise spots, in-gel digestion"]
    C --> E["2D-LC: separate peptides, SCX then RP"]
    D --> F["MALDI-TOF: peptide mass fingerprint"]
    E --> G["MS/MS: fragment spectra, database search"]
```
*Figure 1. Two proteomics routes: protein separation on a gel and peptide separation by chromatography (shotgun).*

The name "LC-MS/MS" usually brings to mind a column plumbed straight into an electrospray ionization (ESI) source. The system here is different: the reversed-phase column effluent is deposited as droplets on a steel plate, and the whole plate then goes into a MALDI-TOF/TOF instrument. This setup is called offline LC-MALDI. Zhang et al. (2013) note that nanoelectrospray is usually coupled with reversed-phase chromatography, while MALDI usually goes with gel separation; LC-MALDI moves MALDI to the back end of chromatography, with ionization happening on the plate after each fraction has dried with matrix rather than at the end of the column.

## 2. Principle: two nearly orthogonal separation dimensions

**Dimension 1: strong cation exchange (SCX).** The PolySULFOETHYL A stationary phase carries negatively charged sulfoethyl groups. The sulfonate groups stay charged even at low pH, which is why the exchanger is called "strong." Mobile phase A is 10 mM ammonium formate at about pH 3.8. At acidic pH, the N-terminal amino group and the C-terminal Lys or Arg side chain of a tryptic peptide are both protonated; Zhang et al. (2013) state that at pH 2.7 tryptic peptides typically carry a net charge of +2. The example system runs at pH 3.8, slightly higher, so the net charge may fall a little below that value, but the basic groups remain positively charged. Peptides with an extra His or a missed cleavage carry more charge and bind more tightly. As the salt concentration rises (ammonium sulfate in solution B), the salt cations compete for binding sites and push the peptides off, with low-charge peptides eluting first. For MudPIT, Wolters et al. (2001) describe peptides leaving the SCX phase in order of increasing pI.

**Dimension 2: C18 reversed phase (RP).** The 18-carbon alkyl chains retain peptides through hydrophobic interaction. Solution C (0.1% formic acid, 5% acetonitrile) lets peptides bind to the column; solution D (0.1% formic acid, 80% acetonitrile) elutes them. The more hydrophobic residues a peptide has (Leu, Ile, Phe, Trp), the more acetonitrile it needs to come off.

**Orthogonality.** Two dimensions are called orthogonal when retention in one cannot be predicted from retention in the other. If the two are strongly correlated, peptides that co-elute in dimension 1 also co-elute in dimension 2, and the second dimension adds almost nothing. Gilar et al. (2005) compared SCX–RP, HILIC–RP and RP–RP combinations; all three were orthogonal enough to be useful, and RP–RP at two very different pH values gave the highest practical peak capacity among the systems they tested. SCX–RP remains the classic pairing and the easiest one for learning the principle.

An example: two peptides, both +2, elute in the same SCX fraction, but one is rich in Leu and Phe while the other is mostly Ser, Gly and Asp. In the RP dimension the second peptide comes off early and the first comes off late, so dimension 2 separates what dimension 1 lumped together.

**Compatibility between the dimensions.** Shimadzu's guide to LC-MS mobile phases (n.d.) recommends volatile buffers such as ammonium formate or ammonium acetate at no more than 10 mM, and warns that nonvolatile salts can precipitate in the ion source and reduce sensitivity. With ESI, even a few mM of some metal salts causes ion suppression and peak broadening (Flick et al., 2012). The 10 mM ammonium formate in solution A sits right at that limit; the ammonium sulfate in solution B is not on the list of volatile buffers, and it goes up to 100 mM. That is why the system needs CapTraps: a small cartridge holds the peptides back, lets the salt flow through and be washed off with 0.1% formic acid, and only then passes the peptides to the analytical column. MudPIT puts SCX and RP in a single biphasic column coupled directly to ESI (Wolters et al., 2001); the example system splits the two dimensions onto separate columns with CapTraps in between.

## 3. The example system: columns, solutions and flow path

The example is a Shimadzu 2D micro-HPLC system controlled by LabSolution software and coupled offline to a Kratos (Shimadzu) MALDI-TOF/TOF instrument. Table 1 lists the columns and solutions; the solution names reappear in the program tables in section 4.

**Table 1.** Columns and solutions in the example system

| Component | Specification | Role |
|---|---|---|
| PolyLC PolySULFOETHYL A SCX column | 50 × 1 mm, 5 µm particles, 200 Å pores | Dimension 1, separation by charge |
| 6 Peptide CapTrap cartridges | 2 × 0.5 mm | Hold each fraction, remove salt |
| Keystone BetaBasic C18 RP column | 100 × 0.3 mm, 5 µm particles, 150 Å pores | Dimension 2, separation by hydrophobicity |
| A | 10 mM ammonium formate, pH ~3.8 | SCX mobile phase |
| B | A + 100 mM ammonium sulfate | SCX elution by salt steps |
| C | 0.1% formic acid, 5% acetonitrile | RP mobile phase |
| D | 0.1% formic acid, 80% acetonitrile | RP elution |
| CD | 0.1% formic acid | Washes salt off the CapTraps |
| E | activation solution | Activates the SCX column |
| F | 100% methanol | Activates the RP column |

The flow follows Figure 2. Each salt step pushes out one SCX fraction, and a valve routes that fraction to its own CapTrap. After the salt is washed away, another valve connects the CapTraps to the head of the C18 column one at a time, and the C18 effluent is spotted as a row of droplets on the MALDI plate.

```mermaid
flowchart TB
    A["Peptide sample"] --> B["SCX column 50 × 1 mm, salt steps"]
    B --> C["Valve splits 6 fractions"]
    C --> D["6 CapTraps: hold peptides, wash salt with CD"]
    D --> E["Valve connects each CapTrap to RP"]
    E --> F["C18 column 100 × 0.3 mm, ACN gradient"]
    F --> G["Fraction collector, spotting on MALDI plate"]
```
*Figure 2. Flow architecture of the example 2D-LC system.*

To read the program tables, start from the "one SCX, six CapTraps, one RP" architecture. The SCX column needs only about 30 minutes to split the sample into six parts, but each part needs an hour on the RP column. The six CapTraps act as a queue: a fraction that is not yet up sits on its own CapTrap and waits.

Calculated from the dimensions, the empty-column volume is about 39 µl for the SCX column and 7 µl for the RP column (code in section 4; real volumes are smaller because particles take up space), so the RP column runs at a lower flow rate: 10 versus 40 µl/min.

**System preparation.** The lines are stored in 50% acetonitrile. Before switching to buffer, the system is flushed with deionized water so that organic solvent never meets salt solution directly. Then the lines are degassed, the SCX column is activated with solution E and the RP column with methanol (F), and each column is equilibrated. Air bubbles make the solvent pump deliver unevenly, so flow and pressure fluctuate with them.

## 4. Three programs and a 396-minute schedule

The system is driven by three programs running in parallel (Table 2).

**Table 2.** The three programs of the example system

| Program | Role | Key settings |
|---|---|---|
| 1 | SCX, valve control and start-up | 0.040 ml/min; P.MAX 15 MPa; column oven 40 °C; 0–396 min |
| 2 | RP preparation, CapTrap wash | 0.010 ml/min; stops at minute 29.6; CD pump 0.040 ml/min |
| 3 | Analytical RP, repeated for 6 cycles | 0.010 ml/min; 60 min per cycle |

**Program 1: splitting the sample and keeping time.** P.MAX 15 MPa is the upper pressure limit of the SCX pump. From minute 0 to minute 5, solution B is at 0%: the peptides that do not bind SCX go straight to CapTrap 1. At minute 4.99 B rises to 10%, and at minute 5.00 the valve switches the flow to CapTrap 2. The following steps keep the same roughly 5-minute rhythm with B increasing, and at minute 25.00 the flow switches to CapTrap 6. At minute 29.99 B goes to 100% to push out the most tightly bound peptides. At minute 30.02 program 1 starts the first RP cycle; later cycles start at 90.52, 151.02, 211.52, 272.02 and 332.52 minutes, exactly 60.5 minutes apart. The last cycle finishes at minute 392.52, and program 1 ends at minute 396.

Each 5-minute step at 40 µl/min sends about 200 µl through a CapTrap, five times the empty volume of the SCX column. Solution B contains 100 mM ammonium sulfate, so 10% B corresponds to about 10 mM.

**Program 2: preparing dimension 2.** During the first 30 minutes, while SCX is splitting the sample, program 2 runs a blank gradient on the RP column from 10% to 80% D at minute 16 and back to 10%, while pumping CD at 40 µl/min. The most plausible reading is that the blank gradient cleans and equilibrates the C18 column before the first cycle, and the 0.1% formic acid stream washes salt off the CapTraps.

The procedure requires opening program 2 before program 1. Program 1 sends event signals (EVENT) that start the other two programs, so they have to be ready to receive the signal first. This is an interpretation of the event table; when you operate a specific instrument, check it against that system's LabSolution documentation. If this reading is right, opening the programs in the wrong order could leave the peptides sitting on the CapTraps, because no RP cycle would ever be started.

**Program 3: one RP cycle per CapTrap.** Each cycle lasts 60 minutes; the fraction collector starts spotting at minute 2.98. D holds at 10% until minute 6 so the peptides from the CapTrap bind to the head of the C18 column, then rises linearly to 60% at minute 36 and to 80% at minute 41, holds until minute 46, drops back to 10% and re-equilibrates until minute 60.

Peptides elute according to the actual acetonitrile concentration. If you assume the other pump delivers solution C, the percentage of acetonitrile is $5 + 0.75 \times \%D$, because C contains 5% and D contains 80% acetonitrile. On that basis, 10% D corresponds to about 12.5% acetonitrile, 60% D to about 50%, and 80% D to about 65%. The main gradient from minute 6 to minute 36 climbs about 1.25% acetonitrile per minute (Figure 4). The 80% D segment washes out the most hydrophobic peptides. Note that "60% D" is not 60% acetonitrile. Under the assumption above, the two values differ by 10 percentage points.

Figure 3 puts it all together: who does what, and when. Fraction 1 waits on its CapTrap for the shortest time (minute 5 to 30), and fraction 6 waits the longest (minute 30 to 332.5).

![The 0–396 minute schedule of the example system](/vault-assets/bv-06-sac-ky-long-khoi-pho-lc-ms-ms-1-en-3afcedfd.webp)
*Figure 3. The 0–396 minute schedule of the example system. Time points come from the three programs; program 2 starting at minute 0 is inferred.*

![%D in program 3 (solid line) and calculated %acetonitrile (dashed line) over one RP cycle](/vault-assets/bv-06-sac-ky-long-khoi-pho-lc-ms-ms-2-en-cfcc9c6a.webp)
*Figure 4. %D in program 3 (solid line) and calculated %acetonitrile (dashed line) over one RP cycle. The step back to 10% D is drawn immediately after minute 46.*

The code below (Python standard library only) recalculates the numbers in sections 3–4 and the m/z values in sections 5–6.

```python
import math

# 1) Convert %D to %acetonitrile (assumption: the rest is solution C)
ACN_C, ACN_D = 5.0, 80.0          # % ACN in solutions C and D

def acn(pct_d):
    return ACN_C + (ACN_D - ACN_C) * pct_d / 100

for d in (10, 60, 80):
    print(f"D {d:>2}% -> ACN {acn(d):.1f}%")
print(f"Slope 6-36 min: {(acn(60) - acn(10)) / 30:.2f}% ACN/min")

# 2) Flow rate, empty-column volume and nominal linear velocity
cols = {  # name: (inner diameter mm, length mm, flow rate µl/min)
    "SCX 1 mm x 50 mm":       (1.0,   50, 40),
    "RP 0.3 mm x 100 mm":     (0.3,  100, 10),
    "nano 75 µm x 100 mm":    (0.075, 100, 0.3),
}
for name, (d, L, q) in cols.items():
    area = math.pi * (d / 2) ** 2            # mm2
    vol = area * L                           # mm3 = µl
    u = q / area                             # mm/min (1 µl = 1 mm3)
    print(f"{name:22s} V = {vol:6.2f} µl  u = {u:6.1f} mm/min")
print(f"RP/nano flow-rate ratio: {10 / 0.3:.1f}")
print(f"Volume of one SCX fraction: {5 * 40} µl")

# 3) Internal-standard peptides, b/y ions and m/z by charge state
mono = {"G": 57.02146, "A": 71.03711, "S": 87.03203, "P": 97.05276,
        "V": 99.06841, "T": 101.04768, "L": 113.08406, "I": 113.08406,
        "N": 114.04293, "D": 115.02694, "Q": 128.05858, "K": 128.09496,
        "E": 129.04259, "H": 137.05891, "F": 147.06841, "R": 156.10111}
H2O, PROTON = 18.010565, 1.007276

def mass(seq):                     # neutral monoisotopic mass M
    return sum(mono[a] for a in seq) + H2O

def mz(seq, z):                    # m/z of the [M+zH]z+ ion
    return (mass(seq) + z * PROTON) / z

for pep in ("VATVSLPR", "LGEHNIDVLEGNEQFINAAK"):
    print(pep, " ".join(f"{z}+: {mz(pep, z):.4f}" for z in (1, 2, 3)))

pep = "VATVSLPR"
for i in range(1, len(pep)):
    b = sum(mono[a] for a in pep[:i]) + PROTON
    y = sum(mono[a] for a in pep[-i:]) + H2O + PROTON
    print(f"b{i} {pep[:i]:8s} {b:9.4f}   y{i} {pep[-i:]:8s} {y:9.4f}")
```

The output matches the numbers in the article; the nominal linear velocities come out at 50.9 mm/min (SCX), 141.5 mm/min (RP) and 67.9 mm/min (the 75 µm nano column used in section 9).

## 5. From fractions to spectra: MALDI-TOF/TOF on the plate

After 396 minutes, the chromatography leaves behind a steel plate carrying six rows of spots: each row is one SCX fraction, and each spot is one time window on the RP column.

**MALDI.** In MALDI (matrix-assisted laser desorption/ionization), peptides are co-crystallized with a matrix that absorbs laser light. A laser pulse vaporizes the matrix and carries the peptides into the gas phase as ions. Karas and Hillenkamp (1988) used this approach for proteins above 10,000 Da. The example system uses α-cyano-4-hydroxycinnamic acid (CHCA) as matrix. How the matrix gets into the sample well depends on the design of each system: Bodnar et al. (2003) mixed the column effluent with matrix solution just before spotting it on the plate.

**Calibration.** A TOF analyzer measures flight time and converts it to m/z, so it has to be calibrated. For external calibration, the standard is mixed 1:1 with CHCA, 1–2 µl is spotted into calibration wells spread evenly across the plate and left to dry; laser energy is optimized with a peptide standard mixture.

Internal calibration uses peptides already present in the sample. Trypsin digests itself during the digestion, so samples digested with porcine trypsin usually contain autolysis peptides of known mass. The example system uses two peaks at m/z 842.509 and 2211.104 [M+H]⁺. These values match the peptides VATVSLPR and LGEHNIDVLEGNEQFINAAK, both in the porcine trypsin sequence (UniProt Consortium, n.d.); calculated from monoisotopic masses they come to 842.5094 and 2211.1040 (code in section 4). The two peaks sit far apart on the m/z axis, so using both corrects the whole region between them.

**TOF/TOF.** From the MS spectrum, the instrument selects a precursor ion, collides it with gas to fragment it, and measures the fragment ions in a second flight tube. Medzihradszky et al. (2000) showed that a MALDI-TOF/TOF instrument records a complete fragment spectrum in a single measurement, using high-energy collision-induced dissociation (CID). Figure 5 summarizes the steps on the example system, which end in a list of precursor masses with their fragment ions.

```mermaid
flowchart TB
    A["Sample well: peptide + CHCA"] --> B["Laser: ionization, mostly [M+H]+"]
    B --> C["First TOF: MS spectrum, select precursor"]
    C --> D["Collision cell: fragmentation"]
    D --> E["Second TOF: fragment spectrum"]
    E --> F["List of precursor and fragment ions"]
```
*Figure 5. MALDI-TOF/TOF measurement steps on one fraction well.*

**b and y ions.** When a peptide breaks at a peptide bond, the fragment that keeps the charge on the N-terminal side is called a b ion, and the fragment that keeps it on the C-terminal side is a y ion; these are the two most common ion types (Zhang et al., 2013). Two consecutive b (or y) ions differ by exactly one amino acid residue, so a long enough ion series lets you read the sequence. Table 3 gives calculated values for VATVSLPR, not a measured spectrum.

**Table 3.** Theoretical b and y ions (1+) of VATVSLPR

| i | b fragment | m/z | y fragment | m/z |
|---|---|---|---|---|
| 1 | V | 100.0757 | R | 175.1190 |
| 2 | VA | 171.1128 | PR | 272.1717 |
| 3 | VAT | 272.1605 | LPR | 385.2558 |
| 4 | VATV | 371.2289 | SLPR | 472.2878 |
| 5 | VATVS | 458.2609 | VSLPR | 571.3562 |
| 6 | VATVSL | 571.3450 | TVSLPR | 672.4039 |
| 7 | VATVSLP | 668.3977 | ATVSLPR | 743.4410 |

Subtracting y2 from y3 gives 113.0841, exactly the mass of a Leu residue (or Ile, which has the same mass). The table also hides a trap: b6 (571.3450) and y5 (571.3562) are only 0.011 apart, so a low-resolution instrument sees them as a single peak.

**The offline advantage.** Because separation and measurement are independent steps, the plate can be measured again to select more precursors or to run MS/MS on peaks that were missed. With online LC-ESI, a peptide that has left the column is gone.

## 6. MALDI and ESI: singly and multiply charged ions

According to the review by DeLaney et al. (2022), MALDI tends to produce mainly singly charged ions, which makes MS/MS fragmentation less efficient than in ESI-MS/MS. ESI, which Fenn et al. (1989) brought to the analysis of large biomolecules, allows liquid chromatography to be coupled directly to the instrument and produces multiply charged ions (DeLaney et al., 2022).

Charge determines where an ion lands on the m/z axis. A peptide with neutral mass $M$ carrying $z$ protons has $m/z = (M + z \times 1.00728)/z$. For VATVSLPR, the 1+ ion is at 842.51 and the 2+ ion at 421.76. For LGEHNIDVLEGNEQFINAAK, the 1+ ion is at 2211.10, the 2+ ion at 1106.06 and the 3+ ion at 737.71. ESI pulls long peptides down into the lower m/z range. A practical consequence: Dong et al. (2022) acquired MS scans over 300–1800 m/z, so the 1+ ion of the trypsin peptide at 2211 falls outside the scan range, while the 2+ ion at 1106 falls inside. Moving from MALDI to ESI means recalculating the scan range around charge.

In practice the two techniques make up for each other's gaps. Bodnar et al. (2003) split the effluent of a single nano-LC column: 20% went to online ESI, and 80% was mixed with matrix and spotted onto a MALDI plate. The two data sets shared 63% of their proteins, and each approach found peptides and proteins the other missed. Table 4 summarizes the differences.

**Table 4.** Offline LC-MALDI versus online LC-ESI

| Feature | Offline LC-MALDI | Online LC-ESI | Source |
|---|---|---|---|
| Dominant charge state | 1+ | multiply charged | DeLaney et al. (2022) |
| MS/MS fragmentation efficiency | lower | higher | DeLaney et al. (2022) |
| Coupling to LC | via the plate, after fraction collection | directly from column to source | DeLaney et al. (2022); Bodnar et al. (2003) |
| Re-measuring the sample | possible, the plate stays intact | not possible | Bodnar et al. (2003) |
| Sensitivity | not compared in the source | concentration-dependent | Bodnar et al. (2003) |
| Proteins identified | 63% shared, each method has unique hits | 63% shared, each method has unique hits | Bodnar et al. (2003) |

## 7. From spectra to proteins: database searching and FDR

The ion list from section 5 is only the input to the search software. There are two kinds of search.

Peptide mass fingerprinting (PMF) uses only the peptide masses in the MS spectrum and suits a gel spot holding one or a few proteins (see [MALDI-TOF and protein identification](/en/blog/phan-tich-khoi-pho-maldi-tof-ms-va-nhan-dang-protein-pmf/)). An MS/MS ion search also uses the fragment ions of each precursor, so every spectrum provides evidence for the sequence of one peptide; shotgun mixtures need this kind of search. Mascot applies a probability model to both kinds of search (Perkins et al., 1999); SEQUEST, an earlier algorithm, correlates MS/MS spectra with sequences in a database (Eng et al., 1994).

An MS/MS spectrum always matches some peptide, even when the match is wrong. The target-decoy strategy deals with this: search the real database and a fake one (reversed or shuffled sequences) at the same time, and use the number of matches to fake sequences to estimate the false discovery rate (FDR) (Elias & Gygi, 2007). Peng et al. (2003) used a reversed yeast database to bring false positives below 1%. Dong et al. (2022) filtered at an FDR below 1% for both peptides and proteins in MaxQuant.

How precursors are chosen also affects the result. DDA scans the precursors and picks the most intense ones for fragmentation (Zhang et al., 2013), so weak peptides are easily skipped. This helps explain why only about 16% of peptide features were selected for fragmentation (Michalski et al., 2011); scan speed and the number of co-eluting peptides also affect that fraction. Data-independent acquisition (DIA) isolates and fragments every ion within each predefined m/z window in turn (Zhang et al., 2013); how to extract data from DIA spectra and the SWATH-MS workflow are described in Gillet et al. (2012) and Ludwig et al. (2018). Multidimensional separation reduces how many peptides arrive at once; DIA drops the selection step altogether. Both approaches target the same problem. For statistics and data analysis tools, see also [proteomics and protein structure](/en/blog/proteomics-va-cau-truc-protein/).

## 8. A short history: from Link and colleagues in 1999 to offline SCX–RP

SCX–RP has been a proven method since the late 1990s (Table 5). Link et al. (1999) used multidimensional liquid chromatography coupled to MS/MS to analyze protein complexes directly and found a new component of the yeast 40S ribosomal subunit. Washburn et al. (2001) coined the name MudPIT (multidimensional protein identification technology) and identified even low-abundance transcription factors and protein kinases. Peng et al. (2003) moved SCX offline, with 1 mg of yeast protein split into 80 fractions.

**Table 5.** Milestones in multidimensional chromatography coupled to MS/MS

| Year | Group | Coupling | Result reported in the paper |
|---|---|---|---|
| 1999 | Link et al. | Multidimensional LC + MS/MS, protein complexes | capacity to identify >100 proteins per run; a new 40S subunit component |
| 2001 | Washburn et al. | MudPIT | 1,484 yeast proteins |
| 2001 | Wolters et al. | Automated MudPIT, biphasic SCX + RP column, ESI-MS/MS | peptides leave SCX in order of increasing pI |
| 2003 | Peng et al. | Offline SCX, 80 fractions + RP-LC-MS/MS | 1,504 proteins; reversed database to estimate false positives |

On that spectrum, the example system sits on the offline branch with an intermediate cartridge: six fractions instead of 80, six CapTraps in place of a biphasic column, and MALDI instead of ESI. Fewer fractions means each fraction is more complex, but in exchange the whole system runs automatically from a single sample injection.

## 9. The example system next to a research workflow: Dong and colleagues 2022

Dong et al. (2022) ran a proteomic analysis of small extracellular vesicles from the plasma of patients with hepatocellular carcinoma, using one-dimensional nano-LC coupled to ESI. Table 6 sets the two designs side by side.

**Table 6.** The example system and the workflow of Dong et al. (2022)

| Feature | Example system | Dong et al. (2022) |
|---|---|---|
| Separation dimensions | 2 (SCX, RP) | 1 (RP) |
| Columns | C18 300 µm × 10 cm, 5 µm particles; 6 CapTraps | C18 trap 100 µm × 2 cm; C18 column 75 µm × 10 cm, 3 µm particles |
| RP flow rate | 10 µl/min | 300 nl/min |
| Run time | 396 minutes for 6 fractions | 90 minutes |
| Ionization, instrument | offline MALDI-TOF/TOF | ESI, Q Exactive |
| Acquisition | precursor selection on each well | MS 300–1800 m/z at 70,000 resolution; DDA top 10, HCD |
| Data processing | list of precursor and fragment ions | MaxQuant 1.5.3.17, FDR below 1%; contaminant proteins removed (keratin, BSA, trypsin) |

Calculated from column dimensions, the example system's flow rate is about 33 times higher (10 versus 0.3 µl/min), and its nominal linear velocity (flow rate divided by the empty-column cross-section, ignoring porosity) is about 141.5 mm/min versus 67.9 mm/min. Bodnar et al. (2003) point out that ESI is concentration-sensitive; it follows that the same amount of peptide eluting in a 300 nl/min stream is far more concentrated than in a 10 µl/min stream, which is one reason research labs use nano columns.

The design of Dong et al. (2022) trades the second separation dimension for speed, the sensitivity of nano-ESI and a full statistical pipeline. The example system is much slower, but every part of it is visible, which makes it well suited to learning multidimensional separation. For extracellular vesicle sample preparation, see also [isolating exosomes from plasma](/en/blog/phan-tach-exosome-va-cac-bong-ngoai-bao-tu-huyet-tuong-nguoi/); for a research synthesis, see [the liver cancer exosome proteome](/en/blog/seminar-nghien-cuu-xac-dinh-he-protein-exosome-trong-benh-nhan-ung-thu-gan-su-du/).

## 10. Limitations and conclusion

This article covers the method; it does not present any chromatogram, spectrum or protein list from the example system. For the SCX dimension, it gives only the first salt step (10% B) and the last (100% B). The acetonitrile percentages, volumes and flow velocities are calculations from nominal specifications, not measurements. The program opening order and the role of program 2 are interpretations of the program tables.

When you meet a different 2D-LC program table, you can read it in four steps:

1. Identify which property each dimension separates by. SCX and RP separate by charge and hydrophobicity; the less the two dimensions correlate, the more the system can resolve (Gilar et al., 2005).
2. Sketch the flow architecture before reading individual lines: in the example system, one SCX column, six CapTraps acting as a queue, one RP column and a fraction collector.
3. Convert %D to actual %acetonitrile from the composition of the two solutions, as in the code in section 4.
4. Treat precursor and fragment ion lists as input; protein-level conclusions require an MS/MS search with FDR control (Elias & Gygi, 2007).

The step after the MALDI plate is the database search; see also [MALDI-TOF and peptide mass fingerprinting](/en/blog/phan-tich-khoi-pho-maldi-tof-ms-va-nhan-dang-protein-pmf/).

## Frequently asked questions

**Is LC-MALDI a form of LC-MS/MS?** Yes, if LC-MS/MS means liquid chromatography followed by two stages of mass spectrometry. Unlike LC-ESI-MS/MS, LC-MALDI runs chromatography and mass analysis as separate steps, linked by the MALDI plate.

**Why do spectra of trypsin digests often show peaks at 842.51 and 2211.10?** They are porcine trypsin autolysis peptides, VATVSLPR and LGEHNIDVLEGNEQFINAAK. Because they are usually present and have known masses, they serve as internal calibration standards.

## References

Aebersold, R., & Mann, M. (2003). Mass spectrometry-based proteomics. *Nature, 422*(6928), 198–207. https://doi.org/10.1038/nature01511

Anderson, N. L., & Anderson, N. G. (2002). The human plasma proteome: History, character, and diagnostic prospects. *Molecular & Cellular Proteomics, 1*(11), 845–867. https://doi.org/10.1074/mcp.R200007-MCP200

Bodnar, W. M., Blackburn, R. K., Krise, J. M., & Moseley, M. A. (2003). Exploiting the complementary nature of LC/MALDI/MS/MS and LC/ESI/MS/MS for increased proteome coverage. *Journal of the American Society for Mass Spectrometry, 14*(9), 971–979. https://doi.org/10.1016/S1044-0305(03)00209-5

DeLaney, K., Phetsanthad, A., & Li, L. (2022). Advances in high-resolution MALDI mass spectrometry for neurobiology. *Mass Spectrometry Reviews, 41*(2), 194–214. https://doi.org/10.1002/mas.21661

Dong, W., Xia, Z., Chai, Z., Qiu, Z., Wang, X., Yang, Z., Wang, J., Zhang, T., Zhang, Q., & Jin, J. (2022). Proteomic analysis of small extracellular vesicles from the plasma of patients with hepatocellular carcinoma. *World Journal of Surgical Oncology, 20*(1), 387. https://doi.org/10.1186/s12957-022-02849-y

Elias, J. E., & Gygi, S. P. (2007). Target-decoy search strategy for increased confidence in large-scale protein identifications by mass spectrometry. *Nature Methods, 4*(3), 207–214. https://doi.org/10.1038/nmeth1019

Eng, J. K., McCormack, A. L., & Yates, J. R. (1994). An approach to correlate tandem mass spectral data of peptides with amino acid sequences in a protein database. *Journal of the American Society for Mass Spectrometry, 5*(11), 976–989. https://doi.org/10.1016/1044-0305(94)80016-2

Fenn, J. B., Mann, M., Meng, C. K., Wong, S. F., & Whitehouse, C. M. (1989). Electrospray ionization for mass spectrometry of large biomolecules. *Science, 246*(4926), 64–71. https://doi.org/10.1126/science.2675315

Flick, T. G., Cassou, C. A., Chang, T. M., & Williams, E. R. (2012). Solution additives that desalt protein ions in native mass spectrometry. *Analytical Chemistry, 84*(17), 7511–7517. https://doi.org/10.1021/ac301629s

Gilar, M., Olivova, P., Daly, A. E., & Gebler, J. C. (2005). Orthogonality of separation in two-dimensional liquid chromatography. *Analytical Chemistry, 77*(19), 6426–6434. https://doi.org/10.1021/ac050923i

Gillet, L. C., Navarro, P., Tate, S., Röst, H., Selevsek, N., Reiter, L., Bonner, R., & Aebersold, R. (2012). Targeted data extraction of the MS/MS spectra generated by data-independent acquisition: A new concept for consistent and accurate proteome analysis. *Molecular & Cellular Proteomics, 11*(6), O111.016717. https://doi.org/10.1074/mcp.O111.016717

Karas, M., & Hillenkamp, F. (1988). Laser desorption ionization of proteins with molecular masses exceeding 10,000 daltons. *Analytical Chemistry, 60*(20), 2299–2301. https://doi.org/10.1021/ac00171a028

Link, A. J., Eng, J., Schieltz, D. M., Carmack, E., Mize, G. J., Morris, D. R., Garvik, B. M., & Yates, J. R., III. (1999). Direct analysis of protein complexes using mass spectrometry. *Nature Biotechnology, 17*(7), 676–682. https://doi.org/10.1038/10890

Ludwig, C., Gillet, L., Rosenberger, G., Amon, S., Collins, B. C., & Aebersold, R. (2018). Data-independent acquisition-based SWATH-MS for quantitative proteomics: A tutorial. *Molecular Systems Biology, 14*(8), e8126. https://doi.org/10.15252/msb.20178126

Medzihradszky, K. F., Campbell, J. M., Baldwin, M. A., Falick, A. M., Juhasz, P., Vestal, M. L., & Burlingame, A. L. (2000). The characteristics of peptide collision-induced dissociation using a high-performance MALDI-TOF/TOF tandem mass spectrometer. *Analytical Chemistry, 72*(3), 552–558. https://doi.org/10.1021/ac990809y

Michalski, A., Cox, J., & Mann, M. (2011). More than 100,000 detectable peptide species elute in single shotgun proteomics runs but the majority is inaccessible to data-dependent LC−MS/MS. *Journal of Proteome Research, 10*(4), 1785–1793. https://doi.org/10.1021/pr101060v

Peng, J., Elias, J. E., Thoreen, C. C., Licklider, L. J., & Gygi, S. P. (2003). Evaluation of multidimensional chromatography coupled with tandem mass spectrometry (LC/LC-MS/MS) for large-scale protein analysis: The yeast proteome. *Journal of Proteome Research, 2*(1), 43–50. https://doi.org/10.1021/pr025556v

Perkins, D. N., Pappin, D. J. C., Creasy, D. M., & Cottrell, J. S. (1999). Probability-based protein identification by searching sequence databases using mass spectrometry data. *Electrophoresis, 20*(18), 3551–3567. https://doi.org/10.1002/(SICI)1522-2683(19991201)20:18<3551::AID-ELPS3551>3.0.CO;2-2

Shevchenko, A., Wilm, M., Vorm, O., & Mann, M. (1996). Mass spectrometric sequencing of proteins from silver-stained polyacrylamide gels. *Analytical Chemistry, 68*(5), 850–858. https://doi.org/10.1021/ac950914h

Shimadzu Corporation. (n.d.). *Mobile phases compatible for LC/MS*. Retrieved December 26, 2026, from https://www.shimadzu.com/an/service-support/technical-support/analysis-basics/basics_of_lcms/compatible_for_lcms.html

UniProt Consortium. (n.d.). *Trypsin, Sus scrofa (P00761, TRYP_PIG)*. UniProtKB. Retrieved December 26, 2026, from https://rest.uniprot.org/uniprotkb/P00761.fasta

Washburn, M. P., Wolters, D., & Yates, J. R., III. (2001). Large-scale analysis of the yeast proteome by multidimensional protein identification technology. *Nature Biotechnology, 19*(3), 242–247. https://doi.org/10.1038/85686

Wolters, D. A., Washburn, M. P., & Yates, J. R., III. (2001). An automated multidimensional protein identification technology for shotgun proteomics. *Analytical Chemistry, 73*(23), 5683–5690. https://doi.org/10.1021/ac010617e

Zhang, Y., Fonslow, B. R., Shan, B., Baek, M.-C., & Yates, J. R., III. (2013). Protein analysis by shotgun/bottom-up proteomics. *Chemical Reviews, 113*(4), 2343–2394. https://doi.org/10.1021/cr3003533
