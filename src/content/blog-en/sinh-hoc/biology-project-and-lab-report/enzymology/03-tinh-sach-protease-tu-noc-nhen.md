---
title: 'Reading an enzyme purification table: column order, fold and homogeneity'
type: article
tags:
  - article
  - biology
  - enzymology
  - enzyme-purification
  - chromatography
section: Sinh học
folder: Sinh học / Biology Project and Lab Report / Enzymology
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Sinh học/BV - 03 - Tinh sạch protease từ
  nọc nhện (EN).md
url: /en/blog/tinh-sach-enzyme/
topic: biology
updated: '2026-12-25'
date: '2026-12-25'
status: draft
order: 3
lang: en
translationUrl: /blog/tinh-sach-enzyme/
translationTitle: 'Đọc một bảng tinh sạch enzyme: trình tự sắc ký, fold và tiêu chí đồng nhất'
description: >-
  How to read an enzyme purification table through the spider-venom PQM
  protease: three column constraints, step yields, the error on fold, purity
  criteria.
isIndex: false
---
An enzyme purification table has only four columns: total activity, protein content, specific activity and purity (fold). Those four columns constrain each other so tightly that three divisions are enough to tell whether a table contradicts itself. The case used for practice here is the purification of the PQM protease from the venom of the spider *Cupiennius salei*, an enzyme present at roughly 0.78 ± 0.2 µM in the venom and enriched 1097-fold before it yields a homogeneous preparation (Langenegger et al., 2018). Recomputed from that same table: the overall yield is 23.6%, the losses pile up at the cation-exchange step, and the figure of 1097-fold carries an error of about ±510. The article is written for third- and fourth-year students in biology, biotechnology and biochemistry, for graduate students, and for technicians new to a protein lab.

<div class="callout callout-summary">
<p class="callout-title">Key points</p>

- Three internal constraints of any purification table: specific activity = total activity / protein; fold = ratio of specific activities; yield = ratio of total activities.
- In the PQM protease case: step yields of 88.7% → 14.3% → 23.6%; 99.978% of the protein removed.
- Propagating the error through fold 1097 gives roughly 1097 ± 510, so *about 10³-fold enrichment* is the more honest phrasing.
- Total activity **rises** by 64.7% at the last step: that is a diagnostic signal, not a rounding error.
- One silver-stained SDS-PAGE band does not establish homogeneity; orthogonal evidence from mass spectrometry is needed.

</div>

## 1. A trace enzyme and the four questions behind every purification

Purifying an abundant enzyme and purifying a trace enzyme are different problems in economic terms. When the target is thousands of times more dilute than the background material, every step that loses 20% of the activity spends money that cannot be earned back, and starting over is usually off the table because the raw material is scarce. The arithmetic is unforgiving: three steps that each keep 80% of the activity leave 51% at the end, and that is the optimistic scenario.

The case used here is an extreme one. To obtain 11.5 ml of crude venom, the group milked spiders roughly 1150 times, and the target enzyme sits at only 0.78 ± 0.2 µM in that venom (Langenegger et al., 2018). Material like that does not allow much trial and error.

Spider venom is an instructive matrix because its composition is so lopsided. Transcriptome and proteome analysis of the *C. salei* venom gland shows a complex mixture of enzymes, neurotoxins and cytolytic peptides (Kuhn-Nentwig et al., 2019). Most of the mass consists of small peptides; the precursor-processing protease is a tiny fraction of it, yet an obligatory link in the maturation of the toxins. The site this protease cleaves lies at the boundary between the propeptide and the mature peptide and is called the processing quadruplet motif (PQM), together with its inverted form, the iPQM (→ [the biology of the PQM protease](/en/blog/identification-of-a-precursor-processing-protease-from-the-spider-cupiennius-sal/)).

Any purification has to answer four questions, and their order does not change (Figure 1).

```mermaid
flowchart TB
    A["1. What do you measure?<br/>an assay specific for the target"] --> B["2. On which property do you separate,<br/>and in what order?"]
    B --> C["3. What does each step buy,<br/>and at what price? (purification table)"]
    C --> D["4. When do you stop?<br/>homogeneity criteria"]
```

**Figure 1.** The four questions behind an enzyme purification.

This is a re-reading of published numbers, not a report of new experiments. Every derived figure (step yields, the fraction of protein removed, the error interval on fold) is recomputed from Table 1 of Langenegger et al. (2018), with the formulas stated. Affinity chromatography and tagged recombinant proteins fall outside the scope, because the material here is a natural, untagged, trace-level enzyme.

If [the article on measuring lipase activity with p-NPP](/en/blog/hoat-do-enzyme/) deals with getting the activity measurement right, this one deals with keeping that activity through the separation steps. The two are halves of the same skill.

## 2. Measure first, separate second: when is an assay specific enough

The quality of the whole purification is capped by the quality of the activity assay. If the assay reads the wrong enzyme, every fraction chosen to carry forward may be wrong, and the final purification table is just a tidy set of numbers about a protein nobody needs.

### 2.1. The DABCYL/EDANS pair and the FRET principle

The substrate used in this case is a peptide carrying two groups at its ends: EDANS, which fluoresces, and DABCYL, a dark quencher. While the peptide is intact, the two groups are close enough for the excitation energy of EDANS to pass to DABCYL and be extinguished; once the protease cuts, the two groups separate and the fluorescence signal rises (Figure 2). Matayoshi and colleagues introduced this design in 1990 for HIV-1 protease, with a fluorescence enhancement of about 40-fold per mole of substrate cleaved (Matayoshi et al., 1990). Filters of 340/30 nm for excitation and 485/20 nm for emission match the EDANS spectrum (Langenegger et al., 2018).

```mermaid
flowchart TB
    A["Intact substrate<br/>DABCYL – peptide – EDANS<br/>fluorescence quenched"] --> B["Protease cuts within the peptide"]
    B --> C["Fragments move apart<br/>fluorescence rises<br/>(~40-fold per mole of substrate)"]
```

**Figure 2.** The FRET substrate principle with the DABCYL/EDANS pair (Matayoshi et al., 1990).

Intramolecularly quenched pairs are only one family among the fluorescent probes available for proteases, and each family has its own range of use and its own weaknesses (Neefjes & Dantuma, 2004).

### 2.2. The substrate has to mimic the real cleavage site

A general substrate such as casein or azocasein would also read the other proteases in the venom. The authors instead used a peptide carrying the exact PQM of the CsTx-1 precursor, fused to the mature region of CsTx-9 to avoid the free cysteine at position 2 of CsTx-1. That design detail is worth copying, since a free cysteine readily polymerizes and disturbs the measurement. A second substrate carries the iPQM of CsTx-13, which tests whether the enzyme also cuts the inverted motif (Langenegger et al., 2018), so the assay has two channels rather than one.

Assay conditions: 1.2 µg of substrate in 130 µl of buffer (200 mM NH₄OAc pH 6.0, 100 mM KCl, 1 mM CaCl₂), 20 µl of each fraction added, incubation for 30–120 min at room temperature in a black 96-well plate, endpoint fluorescence read at 25 °C (Langenegger et al., 2018). The pH 6.0 of the assay buffer coincides with the pH optimum of the enzyme and with the pH of the venom itself.

### 2.3. Three layers of evidence for specificity

Specificity is not a property of the substrate; it is a conclusion drawn from several layers of evidence taken together (Table 1).

**Table 1.** Three layers of evidence for assay specificity and what each layer rules out

| Layer of evidence | Content in this case | Rules out |
|---|---|---|
| Substrate that mimics the physiological reaction | PQM of CsTx-1 fused to the mature region of CsTx-9; iPQM substrate from CsTx-13 | proteases unrelated to precursor processing |
| Negative and positive controls | negative: buffer only; positive: 1 µg trypsin, which cleaves the substrate completely (purification-tracking assay) | spontaneous hydrolysis; instrument signal drift |
| Ion and inhibitor profile | at 5 mM, the cations Co²⁺, Mn²⁺, Mg²⁺, Ni²⁺ and Ca²⁺ have no appreciable effect while Zn²⁺ lowers activity; 10 mM EDTA reduces it slightly; 10 mM AEBSF abolishes it | metalloproteases, cysteine proteases and aspartic proteases |

Activity is expressed as the percentage of substrate cleaved on the scale between the negative and the positive control (Langenegger et al., 2018). The last two rows of the table come from two different measurement settings: the 1 µg trypsin positive control belongs to the endpoint assay used to track the purification, whereas the ion and inhibitor profile was measured afterwards on the purified enzyme, with a kinetic assay at 37 °C. The AEBSF result places the enzyme among the serine proteases: sulfonyl fluoride reagents bind covalently to the catalytic serine of the Ser–His–Asp triad and inactivate it irreversibly (Hedstrom, 2002). The enzyme's sequence predicts the triad His80, Asp130, Ser231 and assigns it to subfamily S1A in the MEROPS classification of peptidase families and clans (Langenegger et al., 2018; Rawlings et al., 2018).

<div class="callout callout-warning">
<p class="callout-title">AEBSF is not a perfectly specific probe</p>

AEBSF has documented off-target effects: it blocks activation of the NADPH oxidase complex in macrophages and in a cell-free system by preventing p47^phox and p67^phox from binding cytochrome b559, not by inhibiting a protease; five other serine protease inhibitors tested in parallel produced no comparable effect (Diatchuk et al., 1997). The correct statement is therefore that loss of activity with AEBSF *is consistent with* a serine protease, not that it proves one. The stronger evidence comes from the sequence and the catalytic triad.

</div>

### 2.4. What this assay still does not rule out

The measured activity could still come from several serine proteases that all cut after Arg; AEBSF does not tell them apart. The assay is an endpoint reading rather than an initial rate: activity is computed from the percentage of substrate cleaved after 30–120 min, and the incubation time was not fixed across fractions (Langenegger et al., 2018). As the percentage cleaved approaches the positive control, the signal saturates and the strongest fractions are underestimated. The paper also shows no calibration of signal against enzyme concentration to confirm a linear range.

The later enzyme characterization does use a kinetic assay at 37 °C with 55 ng of enzyme and 5 µM substrate (Langenegger et al., 2018): a rate-based method was available, it was simply not applied while the purification was being tracked. That limitation returns in section 5.

## 3. Ordering the separation steps: size → charge → hydrophobicity

The general rule is that separation steps have to exploit orthogonal properties for purity to accumulate; two steps that rely mainly on the same property just repeat each other's work. In industrial protein purity control, SDS-PAGE, isoelectric focusing, size-exclusion chromatography and the various HPLC modes complement one another because each technique reads a different property (Song et al., 2025).

```mermaid
flowchart TB
    A["SEC – Superdex 75 HR<br/>100 mM NH₄OAc pH 5.0<br/>separates by size<br/>also exchanges buffer, removes salt"] --> B["CEX – MiniS PE 4.6/50<br/>50 mM NH₄OAc pH 5.0<br/>gradient 0–0.65 M NaCl<br/>separates by charge"]
    B --> C["RP-HPLC – Nucleosil 300-5 C4<br/>0.05% TFA, 0–60% acetonitrile<br/>separates by hydrophobicity<br/>product ready for mass spectrometry"]
```

**Figure 3.** The three separation steps, the property each one exploits and its secondary role (Langenegger et al., 2018).

### 3.1. Why size-exclusion chromatography comes first

Size-exclusion chromatography (SEC) tolerates crude material and needs no buffer adjustment before loading. Here it removed 96.48% of the background protein straight away (101.750 → 3.581 µg per 1 µl of venom equivalent) while losing only 11.3% of the activity. The step also serves a function that is easy to forget: it exchanges the buffer and removes salt, preparing the sample for the ion-exchange step that follows.

The price is low sample capacity and a diluted sample. Only 100 µl of venom could be loaded per run (Langenegger et al., 2018), so the 3 ml of venom used in one purification corresponds to about 30 column runs before the active fractions are pooled.

The column at this step is given as Superdex 75 HR (10 × 300 mm) in the Experimental procedures and in the figure legend, while the Results section mentions Sephadex G-75. The two materials are not the same; when reproducing a protocol, the methods section and the figure legends are the more reliable places to look.

### 3.2. Why cation exchange sits in the middle

Cation-exchange chromatography (CEX) separates by charge, independently of size, which is why it enriches so strongly here: fold jumps from 25 to 276. It does require low ionic strength at loading, which means a desalting step has to come before it, exactly what SEC had just done.

The price is also the highest of the three: total activity drops from 5.26 to 0.85, that is, to 16.2% of the preceding step. Section 5 is devoted to where that activity went.

### 3.3. Why reversed-phase chromatography comes last

RP-HPLC separates by hydrophobicity. For peptides, retention behavior in reversed-phase chromatography is governed by hydrophobicity and can be predicted from it (Al Musaimi et al., 2023); that work deals with peptides rather than small proteins specifically, so the connection here is qualitative only. A TFA/acetonitrile mobile phase is the harshest condition for tertiary structure, which is why this step belongs at the end, once the enzyme no longer has to survive another column. The second reason is often overlooked: the RP-HPLC product sits in a volatile solvent with no salt and no detergent, which means it is ready for mass spectrometry.

In this case RP-HPLC did not destroy the activity. After the reversed-phase step the enzyme was still used for the entire characterization of pH optimum, metal ion effects, inhibitor profile and substrate specificity, in buffers containing 7.5% (v/v) acetonitrile (Langenegger et al., 2018). That does not hold for every protein, but it holds for a small, disulfide-rich protein like this protease: the disulfide bonds hold the structural frame together even when organic solvent weakens the hydrophobic interactions.

**Table 2.** What each step buys and what it costs

| Step | Main function | Secondary function | Price |
|---|---|---|---|
| SEC | removes most of the peptide and protein background by size | buffer exchange and desalting for the next step | low sample capacity, diluted sample |
| CEX | strong enrichment by charge | narrows the volume of the active fraction | largest activity loss; eluate sits in high NaCl |
| RP-HPLC | removes the remaining contaminating peptides by hydrophobicity | gives a salt-free sample, ready for MS | organic solvent and TFA are harsh on structure |

### 3.4. When this order is the wrong one

The size → charge → hydrophobicity order suits material that is small in volume, low in ionic strength and heavy in peptide background. Microbial culture supernatant is the opposite: large volume, dilute, so it has to open with a concentration or capture step such as ammonium sulfate precipitation or a high-capacity ion-exchange column, because SEC cannot carry that volume. Large, delicate, multi-subunit proteins usually do not survive RP-HPLC and are moved to hydrophobic interaction chromatography instead. For a tagged recombinant protein, one affinity step replaces the first two, and the problem shifts to tag removal and to clearing non-specifically bound protein.

There is no standard order for every enzyme, only a standard question: which property of the target differs most from the background, and which step exploits that property with the least damage to the enzyme?

## 4. Reading a purification table: four columns and three constraints

**Table 3.** Purification table for the PQM protease, re-presented from Table 1 of Langenegger et al. (2018); the derived columns in Tables 4 and 5 are calculations added here. Units normalized to 1 µl of venom equivalent: total activity ×10⁻¹⁰ mol l⁻¹ s⁻¹; protein in µg; specific activity ×10⁻¹² mol l⁻¹ s⁻¹ µg⁻¹.

| Step | Total activity | Protein content | Specific activity | Fold |
|---|---|---|---|---|
| Crude venom | 5.93 ± 1.40 | 101.750 ± 6.124 | 5.8 ± 1.7 | 1 |
| SEC | 5.26 ± 0.53 | 3.581 ± 0.110 | 146.8 ± 19.2 | 25 |
| CEX | 0.85 ± 0.14 | 0.053 ± 0.009 | 1601.7 ± 527.8 | 276 |
| RP-HPLC | 1.40 ± 0.16 | 0.022 ± 0.006 | 6364.3 ± 2305.6 | 1097 |

### 4.1. Three constraints to check before trusting a table

Constraint one: specific activity is the quotient of the two columns before it. 5.26 / 3.581 = 1.469 ×10⁻¹⁰ mol l⁻¹ s⁻¹ µg⁻¹, that is 146.9 in the units of the table; 0.85 / 0.053 gives 1604; 1.40 / 0.022 gives 6364. All three match within rounding error, the largest deviation being 0.5%.

Constraint two: fold is the ratio of specific activity to that of the crude material. 146.8 / 5.8 = 25.3; 1601.7 / 5.8 = 276.2; 6364.3 / 5.8 = 1097.3, which matches the printed fold column.

Constraint three: yield is the ratio of total activities. The original table has no such column, so it has to be calculated (Table 4).

<div class="callout callout-example">
<p class="callout-title">What an inconsistent table looks like</p>

Suppose a table reports total activity 12.0 U, protein 3.0 mg and specific activity 5.0 U/mg. The division gives 4.0 U/mg, 25% away from the printed number: one of the three columns was either copied wrong or computed on a different volume. The check takes thirty seconds and should come first.

</div>

**Table 4.** Step yields and the fraction of protein removed, recomputed from Table 3

| Step | Vs crude venom | Vs previous step | Cumulative protein removed |
|---|---|---|---|
| Crude venom | 100% | — | 0% |
| SEC | 88.7% | 88.7% | 96.481% |
| CEX | 14.3% | 16.2% | 99.948% |
| RP-HPLC | 23.6% | 164.7% | 99.978% |

The whole table reads as one sentence: fold rises 1097-fold mainly because the protein denominator falls about 4625-fold, not because activity rises. Activity in fact drops by roughly three quarters. Figure 4 shows the two quantities moving in opposite directions, and the gap between them is the price of the procedure.

![Specific activity (bars, log scale) and activity remaining relative to crude venom (line) across the four steps](/vault-assets/bv-03-tinh-sach-protease-tu-noc-nhen-1-en-13076150.webp)

**Figure 4.** Specific activity (bars, log scale) and activity remaining relative to crude venom (line) across the four steps. Error bars come from two independent purifications, each measured in triplicate; the SD on specific activity is the result of error propagation, not a directly measured SD. Data: Table 3.

### 4.2. Checking a table with a few lines of code

Written as code, the three constraints run on anybody's table, and the machine flags by itself the steps where total activity rises:

```python
import numpy as np
import pandas as pd

# Table 1 of Langenegger et al. (2018), normalized to 1 µl of venom equivalent
df = pd.DataFrame({
    "step":    ["Crude venom", "SEC", "CEX", "RP-HPLC"],
    "act":     [5.93, 5.26, 0.85, 1.40],
    "sd_act":  [1.40, 0.53, 0.14, 0.16],
    "prot":    [101.750, 3.581, 0.053, 0.022],
    "sp":      [5.8, 146.8, 1601.7, 6364.3],
    "sd_sp":   [1.7, 19.2, 527.8, 2305.6],
})

df["sp_calc"] = df["act"] / df["prot"] * 100          # constraint 1
df["fold"] = df["sp"] / df["sp"].iloc[0]              # constraint 2
df["yield_pct"] = df["act"] / df["act"].iloc[0] * 100 # constraint 3
df["vs_previous"] = df["act"] / df["act"].shift() * 100
df["protein_removed"] = (1 - df["prot"] / df["prot"].iloc[0]) * 100

rsd = df["sd_sp"] / df["sp"]                          # error propagation for fold
df["sd_fold"] = df["fold"] * np.sqrt(rsd**2 + rsd.iloc[0]**2)

print("largest deviation for constraint 1: {:.1%}".format(
    ((df["sp_calc"] - df["sp"]).abs() / df["sp"]).max()))
if (df["act"].diff() > 0).any():
    print("warning: total activity rises at step",
          ", ".join(df.loc[df["act"].diff() > 0, "step"]))
```

```text
largest deviation for constraint 1: 0.5%
warning: total activity rises at step RP-HPLC
```

### 4.3. Fold is a derived number and inherits error

The paper propagates error into the specific activity column but does not do the same for fold. Since fold is the quotient of two independently measured quantities, its relative standard deviation is approximately $\mathrm{RSD}(\text{fold}) \approx \sqrt{\mathrm{RSD}^2(a_\text{step}) + \mathrm{RSD}^2(a_\text{crude})}$, where $a$ is specific activity.

At the final step, the RSD of specific activity is 2305.6 / 6364.3 = 36.2%, and that of the crude venom is 1.7 / 5.8 = 29.3%. Adding them in quadrature gives $\sqrt{0.362^2 + 0.293^2} = 0.466$, which multiplied by fold 1097.3 comes to ±511.

**Table 5.** Fold with its propagated error interval

| Step | RSD of specific activity | RSD of fold | Fold ± SD |
|---|---|---|---|
| SEC | 13.1% | 32.1% | 25 ± 8 |
| CEX | 33.0% | 44.1% | 276 ± 122 |
| RP-HPLC | 36.2% | 46.6% | 1097 ± 511 |

The plausible range for the final fold is therefore 590–1610. Four significant figures on a quantity with an RSD near 50% is false precision; *about 10³-fold enrichment* is more honest and loses no information.

### 4.4. Normalized units and a gap in the methods

The total activity column here is not the absolute total for the batch but the activity normalized to 1 µl of starting venom. That presentation is immune to dilution: comparing steps means comparing recovery ratios, which stays valid even when volumes change a great deal. The cost is that the reader never learns how many micrograms of real enzyme the lab handled at each step.

The paper also does not state how protein was quantified at the intermediate steps; only the final preparation was quantified by amino acid analysis (Langenegger et al., 2018). With protein amounts of 0.02–0.05 µg per 1 µl of venom equivalent, the common colorimetric methods, which work in the microgram range (Bradford, 1976), all sit at the edge of their sensitivity. If different steps were measured by different methods, the fold column is not methodologically uniform, and that deserves a line in the footnote.

## 5. The anomaly: why activity is higher at the last step than at the one before

Total activity goes from 0.85 ± 0.14 after CEX to 1.40 ± 0.16 after RP-HPLC, a rise of 64.7%. The difference of 0.55 against a pooled error of 0.21 is about 2.6 pooled standard deviations. With n = 2 this is not a statistical test, but it is large enough not to ignore. The Results section of the paper comments only on the activity lost at the CEX step and says nothing about the recovery at the next one (Langenegger et al., 2018). That is a gap in interpretation, not an error in the data.

In principle a separation step cannot create enzyme. So when the total activity column goes up, what changed has to be the measurement conditions rather than the amount of enzyme. None of the four hypotheses below has been tested for this enzyme; each is paired with an experiment that would distinguish it from the others (Table 6).

**Table 6.** Four hypotheses for the rise in activity at the last step

| # | Hypothesis | Mechanism | Test experiment | Cost |
|---|---|---|---|---|
| 1 | Salt carried over from CEX inhibits the enzyme during the assay | the active fraction elutes in the high-NaCl region; RP-HPLC removes the salt completely | measure the same CEX fraction before and after dialysis; build an activity curve over 0–0.8 M NaCl | low |
| 2 | Contaminating peptides in the CEX fraction compete for the substrate | the remaining neurotoxins may carry genuine PQM/iPQM sites and compete with the FRET peptide | add purified contaminating peptide to clean enzyme at a comparable concentration and see whether the signal drops | medium |
| 3 | The endpoint assay is not linear | incubation of 30–120 min was not fixed; strong fractions approach complete cleavage | repeat with initial rates, reading kinetics instead of an endpoint | low |
| 4 | Batch-to-batch variation and fraction pooling | only two independent purifications, each measured in triplicate | increase the number of purifications and report batches separately rather than averaged | high |

Hypothesis 1 is the most plausible. The CEX elution gradient runs up to 0.65 M NaCl, whereas the paper's test of monovalent cations used acetate salts at 0.2 M and concluded that this group has no appreciable effect (Langenegger et al., 2018). A conclusion drawn at 0.2 M does not cover an ionic strength more than three times higher. The influence of ionic strength on protease activity is a variable that has been studied since the 1960s with trypsin (Béchet et al., 1968), so the question is hardly novel; what is missing is a measurement for this particular enzyme, and that is also the cheapest of the four experiments.

Hypothesis 2 rests on another observation from the same paper: the contaminating peptides removed at the reversed-phase step are the genuine neurotoxins of the venom, identified by mass spectrometry (Langenegger et al., 2018). If they carry real PQM or iPQM sites, they compete with the FRET peptide for the enzyme, lowering the signal without lowering the amount of enzyme.

Hypothesis 3 has a consequence that is easy to picture. Figure 5 simulates two fractions that differ only in enzyme content, with a true ratio of 4: read at 30 min, the measured ratio is 3.3; read at 120 min, it is down to 2.1. The stronger a fraction is, the more it is underestimated, and two steps incubated for different lengths of time cannot be compared directly.

![Simulated schematic of the relationship between percentage of substrate cleaved and incubation time](/vault-assets/bv-03-tinh-sach-protease-tu-noc-nhen-2-en-b2e32443.webp)

**Figure 5.** Simulated schematic of the relationship between percentage of substrate cleaved and incubation time. This illustrates the principle under assumed first-order kinetics; it is not measured data.

A fifth hypothesis should be ruled out explicitly: refolding after RP-HPLC. Acetonitrile and TFA strip away tertiary structure, and if the enzyme refolds correctly once the solvent evaporates, activity can recover in part. But that mechanism cannot push activity above its own level. It only explains the rise if activity at the CEX step was underestimated for one of the three reasons above, so it depends on the other hypotheses rather than replacing them.

The specific activity column at the CEX step also has to be read correctly: it rises from 146.8 to 1601.7, nearly 11 times the SEC value. What falls at that step is total activity, not specific activity; the two columns moving in opposite directions is normal behavior for a strong enrichment step. For whoever writes the report, one line explaining an anomaly is worth more than a table of numbers with no rough edges.

## 6. When to stop: criteria for a homogeneous enzyme

The answer *one band and you are done* is not enough; a ranked list is more useful.

The first criterion is a plateau in specific activity: when an additional separation step no longer raises specific activity appreciably, the protein contaminants have most likely run out. In this case specific activity still rose 3.97-fold from CEX to RP-HPLC, so this criterion was not met and the evidence for homogeneity had to come from elsewhere.

The second criterion is a single band on silver-stained SDS-PAGE. Silver staining reaches the low nanogram range, considerably below Coomassie, but its quantitative response is poor and protein-dependent (Rabilloud, 2012); its blind spots are listed in Table 7. The enzyme here gives one band slightly under 30 kDa on a silver-stained 8–25% gradient gel (Langenegger et al., 2018).

The third criterion is the intact mass measured by MALDI-TOF-MS: 28 kDa, consistent with the band position on the gel, with no contaminant peaks across several different matrices (Langenegger et al., 2018). This is evidence orthogonal to electrophoresis, because it reads the real molecular mass rather than mobility in a gel (→ [MALDI-TOF MS in protein identification](/en/blog/phan-tich-khoi-pho-maldi-tof-ms-va-nhan-dang-protein-pmf/)).

The fourth criterion is identification and structure by LC-MS/MS. After reduction and alkylation, the preparation turned out to be a heterodimer: a light chain of monoisotopic mass 1621.935 Da with an amidated C-terminus, joined to the heavy chain by one disulfide bond, with 100% sequence coverage over the region Ile36–Thr280 (Langenegger et al., 2018). This is where only mass spectrometry will do: a preparation that gives a single band on a non-reducing gel can still be two chains linked by a disulfide bond, which is exactly the case here (→ [LC-MS/MS](/en/blog/sac-ky-long-khoi-pho-lc-ms-ms-va-nhan-dang-protein/)).

The fifth criterion is functional consistency: the purified enzyme cuts after Arg in the PQM of the model peptides and also cuts the iPQM, meaning the activity travels with the protein rather than with a contaminant.

**Table 7.** Homogeneity criteria, the matching methods and the blind spot of each method

| Criterion | Method | Cannot detect |
|---|---|---|
| Plateau in specific activity | purification table | inactive contaminants that make up little mass |
| Homogeneity in apparent mass | silver-stained SDS-PAGE | contaminants of the same mass; small peptides that run off the gel |
| Homogeneity in true mass | MALDI-TOF-MS | isomers and variants differing by a few daltons at low resolution |
| Homogeneity in sequence | LC-MS/MS | proteins absent from the sequence database |
| Functional consistency | specific assay | another enzyme with the same cleavage specificity |

A general framework: homogeneity in mass (gel, MS), in charge (isoelectric focusing, 2D-PAGE), in sequence (LC-MS/MS) and in function (specific activity, substrate specificity). A preparation called pure should satisfy at least two of the four by orthogonal methods, which is how purity is controlled in industrial protein work (Song et al., 2025) (→ [2D-PAGE and IEF](/en/blog/dien-di-hai-chieu-2d-page/)). Two pieces of evidence of the same kind do not add up to a stronger conclusion: running SDS-PAGE twice is still one kind of evidence.

## 7. A checklist for your own purification table

Ten questions worth answering before publishing a purification table:

1. Does the assay use a substrate that mimics the real reaction?
2. Are there negative and positive controls?
3. Is activity measured as an initial rate or as an endpoint, and is that stated?
4. Has the linear range been checked against enzyme concentration and against time?
5. By which method was protein quantified, and was it the same method at every step?
6. What is n, and what is the SD in the table the SD of?
7. Does the table have a yield column?
8. Does the fold column carry an error interval?
9. Do the three internal constraints hold when you run the divisions?
10. Wherever activity rises unexpectedly, has that been explained?

Three common mistakes when reading a table: treating fold as the only measure of quality; treating one SDS-PAGE band as sufficient evidence; and comparing total activity between steps when the assay has not been shown to be linear.

Setting this case beside an opposite one makes the point clearer. L-methioninase from *Trichoderma harzianum* was purified with a single Sephadex G-200 column, reaching 6.6-fold purity with a specific activity of 71.3 U/mg and a recovery of 48.2% (Ashkan et al., 2023). A single-digit fold does not mean a poor procedure: that enzyme is secreted by the fungus into the culture medium, where the background is far lighter, so the distance from raw material to clean preparation is much shorter (→ [L-methioninase from Trichoderma harzianum](/en/blog/phan-tach-va-xac-dinh-dac-tinh-l-methioninase-tu-trichoderma-harzianum/)). Comparing fold between cases with different starting material compares two different distances; comparing yield is more meaningful, because yield measures the enzyme that was kept.

One direction worth noting: the enzyme in this case has been proposed as a tool for producing recombinant toxin peptides (Langenegger et al., 2018). Down that road the purification table takes a very different shape: fewer steps, lower fold because the starting material is already rich in the target, and the problem shifts to clearing non-specifically bound protein.

## 8. Conclusion

Four questions, four short answers. What to measure: a substrate that mimics the physiological reaction, plus controls at both ends and an inhibitor profile, with the reading stated as an initial rate or an endpoint. In what order to separate: by orthogonal properties, with the harshest step last. What each step buys: read all four columns at once, because fold rises mostly through a shrinking protein denominator. When to stop: when at least two orthogonal methods agree that the preparation is homogeneous.

A purification table is an argument, not a scorecard. The anomalies in it, such as an activity column that goes up where it should go down, usually carry more information than the tidy parts. Before reporting your own table, run the three checking divisions, add a yield column, and write one sentence of explanation for every anomaly.

## Frequently asked questions

**How do fold purification and yield differ?** Fold measures purity: specific activity at the step in question divided by specific activity of the crude material. Yield measures the enzyme kept: total activity at that step divided by the starting total activity. A high fold paired with a 2% yield means nearly all of the enzyme is gone.

**Is one SDS-PAGE band enough to call an enzyme pure?** No. Silver staining reaches the low nanogram range (Rabilloud, 2012), so a single band is substantial evidence, but it cannot exclude a contaminant of the same mass. At least one orthogonal method is needed, usually mass spectrometry.

**Why is RP-HPLC not placed first?** Because a TFA/acetonitrile mobile phase is the harshest condition for tertiary structure. Putting it last also has a technical advantage: the product sits in a volatile, salt-free solvent and can go straight to the mass spectrometer.

**If total activity rises after a purification step, does that mean a calculation error?** Not necessarily. Three common causes are an inhibitor that has just been removed, a competing substrate that has just been removed, and a non-linear assay. The right response is to state the observation, offer hypotheses and name the experiment that would test them.

## References

Al Musaimi, O., Mercado Valenzo, O. M., & Williams, D. R. (2023). Prediction of peptides retention behavior in reversed-phase liquid chromatography based on their hydrophobicity. *Journal of Separation Science, 46*(2), e2200743. https://doi.org/10.1002/jssc.202200743

Ashkan, M. F., Younis, S. A., & Elazab, N. T. (2023). Isolation and characterization of *Trichoderma harzianum* L-methioninase with promising a powerful anticancer. *Saudi Journal of Biological Sciences, 30*(12), 103870. https://doi.org/10.1016/j.sjbs.2023.103870

Béchet, J. J., Chevallier, J., Labouesse, J., Arnould, B., Aldin-Cicarelli, S., & Yon, J. (1968). Influence de la force ionique sur l'activité de la trypsine et de la trypsine acétylée [Influence of ionic strength on the activity of trypsin and acetylated trypsin]. *Biochimica et Biophysica Acta (BBA) – Enzymology, 151*(1), 165–177. https://doi.org/10.1016/0005-2744(68)90171-x

Bradford, M. M. (1976). A rapid and sensitive method for the quantitation of microgram quantities of protein utilizing the principle of protein-dye binding. *Analytical Biochemistry, 72*(1–2), 248–254. https://doi.org/10.1016/0003-2697(76)90527-3

Diatchuk, V., Lotan, O., Koshkin, V., Wikstroem, P., & Pick, E. (1997). Inhibition of NADPH oxidase activation by 4-(2-aminoethyl)-benzenesulfonyl fluoride and related compounds. *Journal of Biological Chemistry, 272*(20), 13292–13301. https://doi.org/10.1074/jbc.272.20.13292

Hedstrom, L. (2002). Serine protease mechanism and specificity. *Chemical Reviews, 102*(12), 4501–4524. https://doi.org/10.1021/cr000033x

Kuhn-Nentwig, L., Langenegger, N., Heller, M., Koua, D., & Nentwig, W. (2019). The dual prey-inactivation strategy of spiders — In-depth venomic analysis of *Cupiennius salei*. *Toxins, 11*(3), 167. https://doi.org/10.3390/toxins11030167

Langenegger, N., Koua, D., Schürch, S., Heller, M., Nentwig, W., & Kuhn-Nentwig, L. (2018). Identification of a precursor processing protease from the spider *Cupiennius salei* essential for venom neurotoxin maturation. *Journal of Biological Chemistry, 293*(6), 2079–2090. https://doi.org/10.1074/jbc.M117.810911

Matayoshi, E. D., Wang, G. T., Krafft, G. A., & Erickson, J. (1990). Novel fluorogenic substrates for assaying retroviral proteases by resonance energy transfer. *Science, 247*(4945), 954–958. https://doi.org/10.1126/science.2106161

Neefjes, J., & Dantuma, N. P. (2004). Fluorescent probes for proteolysis: Tools for drug discovery. *Nature Reviews Drug Discovery, 3*(1), 58–69. https://doi.org/10.1038/nrd1282

Rabilloud, T. (2012). Silver staining of 2D electrophoresis gels. *Methods in Molecular Biology, 893*, 61–73. https://doi.org/10.1007/978-1-61779-885-6_5

Rawlings, N. D., Barrett, A. J., Thomas, P. D., Huang, X., Bateman, A., & Finn, R. D. (2018). The MEROPS database of proteolytic enzymes, their substrates and inhibitors in 2017 and a comparison with peptidases in the PANTHER database. *Nucleic Acids Research, 46*(D1), D624–D632. https://doi.org/10.1093/nar/gkx1134

Song, X., Tian, H., Jing, R., Liu, K., Xu, K., Guo, L., & Zhang, G. (2025). Navigating the frontier: Advances in monoclonal antibody purity control. *Protein Expression and Purification, 232*, 106725. https://doi.org/10.1016/j.pep.2025.106725
