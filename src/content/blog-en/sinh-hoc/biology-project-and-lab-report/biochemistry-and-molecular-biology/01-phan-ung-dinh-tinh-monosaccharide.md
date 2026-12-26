---
title: >-
  Reducing Sugars and the Limits of Color Tests: Fehling, Benedict, Barfoed,
  Seliwanoff
type: article
tags:
  - article
  - biology
  - biochemistry
  - carbohydrate
  - reducing-sugar
section: Sinh học
folder: Sinh học / Biology Project and Lab Report / Biochemistry and Molecular Biology
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Sinh học/BV - 01 - Phản ứng định tính
  monosaccharide (EN).md
url: /en/blog/cac-phan-ung-dinh-tinh-monosaccharide/
topic: biology
updated: '2026-12-24'
date: '2026-12-24'
status: draft
order: 1
lang: en
translationUrl: /blog/cac-phan-ung-dinh-tinh-monosaccharide/
translationTitle: 'Đường khử và giới hạn của phép thử màu: Fehling, Benedict, Barfoed, Seliwanoff'
description: >-
  How far Fehling, Benedict, Barfoed and Seliwanoff tests detect reducing
  sugars: Cu²⁺ chemistry in alkali, reading results by moles and heating time.
isIndex: false
---
The Fehling, Benedict, Barfoed and Seliwanoff reactions are color tests used to detect reducing sugars, tell monosaccharides from disaccharides, and tell ketoses from aldoses. They do not identify a compound; they report how much Cu²⁺ or Ag⁺ a sample can reduce, or how fast it forms furfural, under one specific set of alkalinity, temperature and time. That is why 1% maltose gives less red precipitate than 1% glucose without being a weaker reducer: at the same 1% concentration it carries only about 29 mM of reducing ends, half of what 1% glucose has (55.5 mM). This article is for students and instructors in biochemistry lab courses and covers the mechanisms, how to read results by moles and heating time, the limits of each test, and which quantitative method to use when you need a number.

<div class="callout callout-summary">
<p class="callout-title">Key points</p>

- A reducing sugar has a free anomeric carbon that can open into the carbonyl form; maltose is reducing, sucrose is not.
- The amount of Cu₂O precipitate reflects the moles of reducing ends in the tube, not the percent by weight.
- Barfoed and Seliwanoff discriminate by reaction rate, so a conclusion holds only when heating time is recorded and a control runs alongside.
- For a number, use Nelson–Somogyi, an enzymatic method or HPLC; DNS tends to overestimate.

</div>

## 1. What a reducing sugar is and what color tests measure

### 1.1. A free anomeric carbon: the condition for reducing

In water, monosaccharides exist mostly as rings. In glucose, the aldehyde group at C1 reacts with the hydroxyl at C5 to form a hemiacetal; in fructose, the ketone at C2 forms a hemiketal. The carbon carrying this group is the anomeric carbon. The ring does not stay put. It keeps opening and closing, so at any moment a small fraction of molecules is in the open-chain form with a free carbonyl group. That open-chain fraction is oxidized by metal ions such as Cu²⁺, Ag⁺ or Fe³⁺, and a sugar that can do this is called a reducing sugar. Ring structures and the functional groups of simple sugars are reviewed in the article on [the chemical composition of the cell](/en/blog/thanh-phan-hoa-hoc-cua-te-bao/).

For disaccharides, the only question is whether an anomeric carbon is still free. Maltose is two glucose units joined by an α-1,4-glycosidic bond. C1 of the first unit is locked in the bond, but C1 of the second is still a hemiacetal, so maltose is a reducing sugar with exactly one reducing end per molecule. Sucrose joins C1 of glucose to C2 of fructose, locking both anomeric carbons at once. No ring can open, and sucrose does not reduce. Lactose and cellobiose are reducing sugars for the same reason as maltose.

Maltose weighs almost twice as much as glucose (342.30 vs. 180.16 g/mol) but carries only one reducing end, so at the same percent concentration it has about half as many reducing ends (Section 4.3).

### 1.2. Ketoses reduce through an enediol

Fructose is a ketose with no aldehyde group, yet it still gives positive Fehling and Tollens tests. The reason is the alkaline medium of these reagents. In alkali, aldoses and ketoses interconvert through an enediol intermediate, in what is known as the Lobry de Bruyn–Alberda van Ekenstein transformation (Speck, 1958). The enediol has been demonstrated by an ultraviolet absorption band at 286 nm in the reaction mixture (Delidovich & Palkovits, 2016). So fructose in alkali does not simply turn into glucose; it forms a mixture of glucose, fructose and mannose. Going the other way, from glucose under base catalysis, fructose yields usually do not exceed about 35% (Delidovich & Palkovits, 2016).

The same medium also fragments sugars. Base pushes sugars toward acidic products such as saccharinic acid and lactic acid while the solution darkens (Delidovich & Palkovits, 2016), and the fragments formed in hot alkali also reduce Cu²⁺ to Cu⁺ (Simoni et al., 2002). Diagram 1 pulls these branches together.

```mermaid
flowchart TB
    A["Cyclic sugar<br/>hemiacetal / hemiketal"] -->|"ring opening"| B["Open-chain form<br/>free carbonyl group"]
    B -->|"OH⁻, heat"| C["Enediol"]
    B -->|"oxidized"| E["Cu²⁺ → red Cu₂O<br/>Ag⁺ → Ag"]
    C --> D["Aldose ⇄ ketose<br/>glucose, fructose, mannose"]
    C --> F["Fragmentation into<br/>smaller acids"]
    F -->|"also reduce"| E
```

*Diagram 1. Reaction branches of a reducing sugar in alkaline reagents. Redrawn from the descriptions in Delidovich and Palkovits (2016) and Simoni et al. (2002); not drawn to scale for rates.*

### 1.3. Six reagents in one table

Table 1 sorts six reagents common in carbohydrate qualitative labs by reacting ion, medium and the information they give.

**Table 1.** Six color tests for carbohydrates

| Reagent | Main components | Medium | Positive sign | Used to |
|---|---|---|---|---|
| Trommer | CuSO₄ + NaOH | strongly alkaline, no ligand holding Cu²⁺ | orange-red Cu₂O precipitate | detect reducing sugars |
| Fehling | CuSO₄ + tartrate + NaOH | strongly alkaline | brick-red Cu₂O precipitate | detect reducing sugars |
| Benedict | CuSO₄ + citrate + Na₂CO₃ | milder alkali | precipitate from green, yellow, orange to brick red | detect, semi-quantify |
| Barfoed | copper(II) acetate | slightly acidic | brick-red Cu₂O precipitate within a short time | tell monosaccharides from disaccharides |
| Tollens | Ag⁺ in ammonia solution | alkaline | silver layer on the tube wall | detect aldehyde groups, reducing sugars |
| Seliwanoff | resorcinol + HCl | strong acid, heated | red color | tell ketoses from aldoses |

The first five reagents rely on the same redox reaction: the sugar is oxidized and the metal ion is reduced. Seliwanoff works quite differently. Strong acid dehydrates the sugar to a furfural derivative, which then condenses with resorcinol to form a color.

### 1.4. Measuring reducing power, not identity

Each of these tests tells you what a sample can do under those conditions, not what the sample is. A positive Fehling test says only that something in hot alkali reduced Cu²⁺, which could be glucose, maltose, fructose, their fragmentation products, or a reducing agent that is not a sugar. Barfoed and Seliwanoff add a rate variable: the same sample can test negative after short heating and positive after long heating.

The rest of the article reads a small lab dataset through five questions:

1. At 0.1% glucose, which reagents still give a signal, and does the amount of precipitate follow the moles of reducing ends?
2. Why is the Cu(OH)₂–glucose equation only a simplified model?
3. What do tartrate and citrate do, and why is Trommer the hardest to read?
4. Why are Barfoed and Seliwanoff rate tests?
5. When you need a number, which method should you use?

## 2. Six tests in one lab session: procedure, mole conversion and coding

### 2.1. Procedure

The example dataset comes from a student biochemistry lab session: 6 tests, 17 test tubes, each tube run once, colors read by eye. Table 2 records the procedure.

**Table 2.** Procedure for the six tests in the example dataset

| Test | Sample | Reagent and conditions |
|---|---|---|
| Trommer | 2 mL glucose 0.1 / 1 / 5% | + 2 mL 10% NaOH, add 5% CuSO₄ dropwise until a blue Cu(OH)₂ precipitate appears, boil |
| Fehling | 1 mL sucrose 1%, maltose 1%, glucose 0.1 / 1 / 5% (5 tubes) | + 1 mL Fehling's reagent, heat all 5 tubes until they begin to boil |
| Benedict | 8 drops glucose 0.1 / 1 / 5% | into 5 mL Benedict's reagent, boiling water bath for 5 minutes |
| Barfoed | 1 mL glucose 5% or maltose 5% | + 1 mL copper(II) acetate reagent, boiling water bath for 10 minutes |
| Tollens | 3 mL glucose 5% | into 1 mL 5% AgNO₃ with NH₃ added until the precipitate just dissolves, warm gently |
| Seliwanoff | 2 drops fructose 0.1% (1 tube) or glucose 0.1% (2 tubes) | into 1 mL reagent, heat; remove the fructose tube and one glucose tube when the fructose tube changes color, keep heating the other glucose tube |

The 0.1 / 1 / 5% glucose series repeats across all three Cu²⁺ reagents, so sensitivity can be compared. The 1% sucrose and maltose tubes in the Fehling series serve as a negative control and a reducing disaccharide.

### 2.2. Converting to moles

The percentages in the procedure are g/100 mL. Comparing glucose and maltose by percent leads to the wrong conclusion, because the reaction follows the number of reducing ends, not grams. The code below converts to mM, computes µmol of reducing ends in each Fehling tube, and finds the minimum Cu²⁺ concentration that 1 mL of reagent must contain for Cu to stay in excess, assuming the reaction follows a strict 2 Cu²⁺ : 1 reducing end ratio.

```python
import pandas as pd

M = {"glucose": 180.16, "maltose": 342.30, "sucrose": 342.30}   # g/mol, anhydrous
reducing_ends = {"glucose": 1, "maltose": 1, "sucrose": 0}       # reducing ends per molecule

tubes = pd.DataFrame({
    "sample": ["sucrose", "maltose", "glucose", "glucose", "glucose"],
    "pct":    [1, 1, 0.1, 1, 5],     # % weight/volume (g/100 mL)
    "V_mL":   [1, 1, 1, 1, 1],       # sample volume in each Fehling tube
})

tubes["mM"] = tubes["pct"] * 10 / tubes["sample"].map(M) * 1000            # g/L divided by g/mol, converted to mM
tubes["umol_ends"] = tubes["mM"] * tubes["V_mL"] * tubes["sample"].map(reducing_ends)
# Simplified equation: 1 reducing end reduces 2 Cu2+.
# Minimum Cu2+ concentration in 1 mL of reagent for Cu to stay in excess:
tubes["Cu_breakeven_mM"] = 2 * tubes["umol_ends"] / 1.0

print(tubes.round(1).to_string(index=False))

# Benedict test: 8 drops of sample into 5 mL of reagent; drop volume was not measured, so test a range
for v_drop in (0.03, 0.04, 0.05):                                  # mL per drop
    V = 8 * v_drop
    dilution = (5 + V) / V
    print(f"drop {v_drop} mL: sample {V:.2f} mL, diluted {dilution:.0f}x, "
          f"0.1% glucose is {5.55 / dilution:.2f} mM in the tube")
```

**Table 3.** Converted concentrations and moles of reducing ends in the Fehling tubes (rounded from the code output)

| Tube | Concentration (mM) | µmol reducing ends in 1 mL | Minimum Cu²⁺ in 1 mL reagent (mM, at 2:1) |
|---|---|---|---|
| Sucrose 1% | 29.2 | 0 | 0 |
| Glucose 0.1% | 5.6 | 5.6 | 11 |
| Maltose 1% | 29.2 | 29.2 | 58 |
| Glucose 1% | 55.5 | 55.5 | 111 |
| Glucose 5% | 277.5 | 277.5 | 555 |

The last column is a break-even point. If the reagent holds less Cu²⁺ than this, copper, not sugar, becomes the limiting reagent, and a more concentrated tube gives no extra precipitate. From 11 to 555 mM is a fiftyfold range, so it is hard for any reagent formula to be sensitive at 0.1% glucose and still have excess Cu at 5% glucose. With the reagent formula in hand, you only need to compare its Cu²⁺ concentration with this column to see which tubes ran short of copper.

For Benedict, the volume of one Pasteur-pipette drop varies with the tip and how hard you squeeze. If a drop is 0.03–0.05 mL, 8 drops are 0.24–0.40 mL, diluted 14–22 times in 5 mL of reagent. Glucose at 0.1% (5.55 mM) is then only about 0.25–0.41 mM in the tube.

### 2.3. Coding colors on an ordinal scale

Color descriptions were coded on a 0–4 ordinal scale: 0 is no color change and no precipitate; 1 is a slight color change with almost no precipitate; 2 is a little precipitate; 3 is moderate precipitate; 4 is the most precipitate or the deepest color in the series (for Seliwanoff, the scale applies to the solution color). The scale is self-defined and subjective: it keeps the order among tubes within one test, but the steps are uneven and scores from two different reagents cannot be compared directly.

### 2.4. What the dataset lacks

Each tube was run once, so repeatability cannot be estimated. There was no blank (water plus reagent), so color from the sugar cannot be separated from color the reagent develops on its own when heated. There were no standard solutions, drop volume was not measured, and the time of color change was not recorded, except for the roughly 10 minutes in Seliwanoff. Any detection limit mentioned in this article is only a rough estimate from three concentration levels spaced 10 and 5 times apart.

## 3. Results

### 3.1. The glucose series with three Cu²⁺ reagents

With Trommer, all three tubes turned orange-red. The amount of suspended precipitate rose with glucose concentration; in the 0.1% tube, the orange-red came from a very thin suspension with almost no settled precipitate. With Fehling, precipitate increased in the order glucose 0.1% < 1% < 5%. With Benedict, the 0.1% glucose tube gave a yellowish light-blue precipitate in a solution that still had the reagent's blue color; the 1% tube gave an orange-red precipitate; the 5% tube gave a brick-red precipitate that first floated in two layers and then gradually sank to the bottom.

The three reagents show the same trend: higher concentration, more precipitate. At 0.1% glucose all three still gave a signal (all scored 1): Benedict gave a recognizable precipitate, Fehling gave the least precipitate in its series, and Trommer mostly just changed color.

### 3.2. Disaccharide controls with Fehling

Sucrose 1% kept the reagent's blue color with no precipitate. Maltose 1% gave an orange-red precipitate, more than glucose 0.1% but less than glucose 1%. The full order of the five Fehling tubes was sucrose 1% < glucose 0.1% < maltose 1% < glucose 1% < glucose 5%.

### 3.3. Barfoed

After 10 minutes in a boiling water bath, the 5% glucose tube gave a brick-red precipitate and the 5% maltose tube gave none.

### 3.4. Tollens

Glucose 5% formed a bright silver layer evenly coating the tube wall.

### 3.5. Seliwanoff

Fructose 0.1% turned red first. The 0.1% glucose tube removed at the same moment as the fructose tube showed no color change. The other 0.1% glucose tube, heated for about 10 more minutes, turned yellow but not red.

### 3.6. The full picture, read in moles

Figure 1 brings all results together on the 0–4 scale. Grey cells are combinations that were not tested; Tollens is left out because it had only one tube.

![Ordinal scores (0–4) by reagent and sample, coded from by-eye color descriptions in one lab session (each tube run once)](/vault-assets/bv-01-phan-ung-inh-tinh-monosaccharide-1-en-f3642d30.webp)
*Figure 1. Ordinal scores (0–4) by reagent and sample, coded from by-eye color descriptions in one lab session (each tube run once). The two Seliwanoff rows are the same 0.1% glucose concentration at two time points.*

Figure 2 places the five Fehling tubes on an axis of µmol reducing ends instead of percent. Maltose 1% (29.2 µmol) sits between glucose 0.1% (5.6 µmol) and glucose 1% (55.5 µmol) on both axes. At the same µmol, the maltose point falls less than one step below the line through the glucose tubes. On a subjective scale with each tube run once, a gap that size cannot be told apart from color-reading error.

![Fehling test: precipitate score versus µmol of reducing ends in 1 mL of sample (log scale)](/vault-assets/bv-01-phan-ung-inh-tinh-monosaccharide-2-en-92241d5c.webp)
*Figure 2. Fehling test: precipitate score versus µmol of reducing ends in 1 mL of sample (log scale). Sucrose has no reducing ends and is placed at the left edge for comparison. Ordinal scores, single run.*

## 4. Discussion

### 4.1. Cu(II) in alkali does not react stoichiometrically

The Trommer reaction is often written as one tidy equation, with sodium gluconate as the organic product:

$$2CuSO_4 + 5NaOH + C_6H_{12}O_6 \rightarrow Cu_2O + 2Na_2SO_4 + C_6H_{11}O_7Na + 3H_2O$$

The silver mirror reaction has a similar equation, with ammonium gluconate:

$$C_6H_{12}O_6 + 2AgNO_3 + 3NH_3 + H_2O \rightarrow C_6H_{11}O_7NH_4 + 2Ag + 2NH_4NO_3$$

Both are balanced by element. The code below counts atoms on each side to check; ammonium gluconate is written as C₆H₁₅NO₇ and NH₄NO₃ as N₂H₄O₃ so the counting function stays simple.

```python
import re
from collections import Counter

def count_atoms(formula):
    """Count atoms in a formula without parentheses, e.g. C6H11O7Na."""
    c = Counter()
    for element, n in re.findall(r"([A-Z][a-z]?)(\d*)", formula):
        c[element] += int(n or 1)
    return c

def side_total(species):
    total = Counter()
    for coef, formula in species:
        for element, n in count_atoms(formula).items():
            total[element] += coef * n
    return total

equations = {
    # Trommer: the organic product is sodium gluconate
    "Trommer": ([(2, "CuSO4"), (5, "NaOH"), (1, "C6H12O6")],
                [(1, "Cu2O"), (2, "Na2SO4"), (1, "C6H11O7Na"), (3, "H2O")]),
    # Tollens: ammonium gluconate written as C6H15NO7
    "Tollens": ([(1, "C6H12O6"), (2, "AgNO3"), (3, "NH3"), (1, "H2O")],
                [(1, "C6H15NO7"), (2, "Ag"), (2, "N2H4O3")]),
}
for name, (left, right) in equations.items():
    print(name, "balanced:", side_total(left) == side_total(right), dict(side_total(left)))
```

A balanced equation does not mean the real reaction follows it. The equation assumes each glucose molecule is oxidized only at C1 to gluconate and reduces exactly 2 Cu²⁺. In hot alkali, glucose at the same time isomerizes to fructose and mannose (Delidovich & Palkovits, 2016) and breaks down into smaller acids, and those fragments also reduce Cu²⁺ (Simoni et al., 2002). The effect of initial concentration on alkaline glucose degradation (Yang & Montgomery, 1996) and the kinetics of Cu(II) oxidation of 11 reducing sugars in alkali (Singh et al., 1970) have each been studied separately.

The moles of Cu₂O per mole of glucose are therefore not a constant 1. They change with temperature, heating time, alkalinity and concentration. Quantitative methods based on Cu²⁺ must build a standard curve with pure sugar under the exact measurement conditions rather than back-calculating from the equation. The break-even table in Section 2.2 gives only an order of magnitude.

### 4.2. Tartrate, citrate and why Trommer is hard to read

Cu²⁺ in strong alkali precipitates at once as blue Cu(OH)₂. Trommer has nothing to keep Cu²⁺ in solution, so the procedure adds CuSO₄ drop by drop and stops as soon as a blue precipitate appears. If CuSO₄ is in excess, the Cu(OH)₂ that the sugar does not reduce dehydrates on heating to black CuO and masks the orange-red of Cu₂O. That makes Trommer the hardest of the three Cu²⁺ reagents to read; at 0.1% glucose there is only a very thin orange-red suspension, hard to separate from the background color.

Fehling solved this with tartrate. Fehling's reagent (1849) was originally meant for quantifying sugar and starch with CuSO₄; tartrate complexes Cu²⁺ and keeps it dissolved in strong NaOH. Benedict (1909) replaced hydroxide with carbonate to make the reagent less caustic and replaced tartrate with citrate to make it more stable (Simoni et al., 2002). The Na₂CO₃ in Benedict's reagent is therefore a milder source of alkalinity than NaOH and does not take part directly in the redox reaction with glucose.

Milder alkali also means less sugar degradation (Section 4.1), something quantitative methods run into as well. DNS and PAHBAH overestimate reducing-sugar concentration, mainly because sugars degrade at pH ≥ 12.9 and 100 °C, while BCA, which runs in milder alkali, overestimates the least (Coddens et al., 2026). The more alkaline and hotter the reagent, the more of the signal comes from something other than the original reducing ends.

### 4.3. Detection limits and semi-quantitation

The first question has two parts: order and threshold. Order can be answered straight from Table 3. Glucose 0.1%, maltose 1% and glucose 1% contain 5.6, 29.2 and 55.5 µmol of reducing ends, matching the observed order of precipitate. There is no need to assume maltose is a weaker reducer, since 1% maltose has only about 53% of the reducing ends in 1% glucose.

The threshold is harder. Benedict gave a recognizable precipitate at 0.1% glucose, when the concentration in the tube was only about 0.25–0.41 mM. That is not Benedict's detection limit; it shows only that the limit lies below this level under the lab's conditions, and this article found no verified standard limit to compare against. To get a real threshold you need a denser dilution series (for example 0.01–0.1%), a blank, and replicates.

Semi-quantitation, reading concentration from precipitate color, needs two conditions. First, Cu²⁺ must remain in excess in every tube, or the most concentrated tube saturates in color. By Table 3, the 5% glucose tube needs more than 555 mM Cu²⁺ in 1 mL of reagent, so copper likely ran short; that can be checked only with the reagent formula. Second, all tubes must be heated for the same time at the same temperature (Section 4.1).

Benedict's main value comes from this semi-quantitative ability. Benedict's solution and its variants were the standard reagents for measuring sugar for more than 50 years, until enzymatic methods such as glucose oxidase replaced them because of their lack of specificity (Simoni et al., 2002). Free et al. (1957) described a specific urine glucose test strip based on glucose oxidase; Trinder (1969) measured blood glucose with glucose oxidase and an alternative oxygen acceptor. Benedict still has a place where nonspecificity is an advantage. In 80 boys aged 3–24 months with acute diarrhea, Benedict's test on hydrolyzed stool with a result above 2+ was the most sensitive and specific test for distinguishing osmotic from secretory diarrhea (Castro-Rodríguez et al., 1997).

### 4.4. Barfoed and Seliwanoff are rate tests

**Barfoed.** Barfoed (1873) published this test to find grape sugar (glucose) alongside dextrin. The reagent uses copper(II) acetate in a slightly acidic medium, unlike the alkali of Fehling and Benedict, and there monosaccharides reduce Cu²⁺ faster than disaccharides. The question Barfoed answers is therefore fast or slow, not present or absent. The problem was later solved quantitatively: Tauber and Kleiner (1932) published a method for measuring monosaccharides in the presence of disaccharides and applied it to blood analysis.

With long enough heating, a reducing disaccharide such as maltose can also precipitate, giving a false positive. Lab guides therefore cap the heating time, but the numbers differ between sources and this article found no peer-reviewed source that measured the cutoff, so no minute count is given. In the dataset, after 10 minutes in a boiling water bath, 5% glucose precipitated and 5% maltose did not. One run does not prove that 10 minutes is safe for every maltose concentration, so a Barfoed result always needs the heating time recorded and a disaccharide control run alongside.

**Seliwanoff.** Seliwanoff (1887) described this reaction for fruit sugar, that is, fructose. The reagent is resorcinol in HCl. On heating, the acid dehydrates the sugar to 5-hydroxymethylfurfural (HMF), and HMF condenses with resorcinol to give a red color. For fructose, a mechanistic study in water at 250 °C supports a pathway that keeps the fructofuranose ring intact rather than going through the open chain (Antal et al., 1990). Those conditions are far from a test tube in a water bath, but they show that fructose has a short route to HMF built in.

```mermaid
flowchart TB
    A["Fructose (ketose)"] -->|"HCl, heat: fast"| C["5-hydroxymethylfurfural<br/>(HMF)"]
    B["Glucose (aldose)"] -->|"HCl, heat: much slower"| C
    C -->|"+ resorcinol"| D["Red condensation<br/>product"]
```

*Diagram 2. The Seliwanoff test separates ketoses from aldoses through the difference in HMF formation rate, not because aldoses do not react at all.*

Glucose forms HMF too, only much more slowly. A common explanation is that glucose must first isomerize to a ketose; there are no quantitative data on how long glucose takes to develop color compared with fructose, so this is only a plausible explanation. The dataset gives one piece of direct evidence: when the fructose tube was already red, the glucose tube removed at the same moment had not changed color, while the glucose tube heated about 10 minutes longer turned yellow but not red. Read the results after long heating and it is easy to record glucose as weakly positive.

The ketose–resorcinol reaction was later adapted for quantitation as well: Roe (1934) used it to measure fructose in blood and urine.

### 4.5. From qualitative to quantitative

The color tests appeared in the second half of the 19th century and were gradually replaced in the 20th by photometric, enzymatic and chromatographic methods. Table 4 lists the main milestones by year.

**Table 4.** Milestones in sugar detection and quantitation

| Year | Author | Contribution |
|---|---|---|
| 1849 | Fehling | Quantifying sugar and starch with CuSO₄ |
| 1873 | Barfoed | Detecting glucose alongside dextrin |
| 1882 | Tollens | Ammoniacal alkaline silver solution as an aldehyde reagent |
| 1887 | Seliwanoff | Color reaction for fructose |
| 1909 | Benedict | Reducing-sugar reagent using citrate and carbonate |
| 1932 | Tauber and Kleiner | Quantifying monosaccharides in the presence of disaccharides |
| 1934 | Roe | Colorimetric fructose assay in blood and urine |
| 1944 | Nelson | Photometric adaptation of the Somogyi glucose method |
| 1957 | Free et al. | Specific urine glucose test strip based on glucose oxidase |
| 1959 | Miller | Dinitrosalicylic acid (DNS) reagent for reducing sugar |
| 1969 | Trinder | Blood glucose with glucose oxidase and an alternative oxygen acceptor |

When you need a number, the right method depends on the question. Table 5 compares the methods mentioned in this article.

**Table 5.** Comparison of sugar detection and quantitation methods

| Method | Principle | Specificity | Quantitative | Main sources of error |
|---|---|---|---|---|
| Fehling, Benedict | Cu²⁺ reduction in alkali, precipitate read by eye | any reducing agent | qualitative, semi-quantitative | time, temperature, Cu shortage, subjective color reading |
| Nelson–Somogyi | Cu²⁺ reduction, color read by spectrophotometer (Nelson, 1944) | any reducing end | yes, needs standard curve | still measures any reducing agent; overestimates less than DNS (Gusakov et al., 2011) |
| DNS | Dinitrosalicylic acid reduction in hot alkali (Miller, 1959) | any reducing agent | yes, needs standard curve | overestimation from sugar degradation, side reactions |
| Glucose oxidase–peroxidase | Enzyme oxidizes glucose, H₂O₂ produces color (Free et al., 1957; Trinder, 1969) | glucose | yes | reports glucose only, not other sugars |
| HPLC-RID | Chromatographic separation, refractive index detection | each sugar separately | yes, with LOD/LOQ | needs instrument, standard for each sugar |

DNS overestimation has been measured directly. Across twelve commercial enzyme preparations, DNS gave cellulase activity on CMC about 40–50% higher than Nelson–Somogyi, and 3 to 13 times higher for xylanase, β-mannanase and β-glucanase (Gusakov et al., 2011). Nelson–Somogyi gives the same color response for equal molar amounts of xylose, xylobiose, xylotriose and xylotetraose, so it counts cleaved bonds correctly. DNS does not, and McCleary and McGeough (2015) recommended abandoning DNS for endo-xylanase assays. The main cause, as in Section 4.2, is sugar degradation in hot alkali (Coddens et al., 2026).

No color test can tell you each sugar separately. HPLC with a refractive index detector (HPLC-RID) separates and quantifies fructose, glucose, sucrose and maltose together. In a study of Corinthian currants, the method reached R² > 0.999, detection limits of 6.23–186.66 mg/L and quantitation limits of 18.89–565.65 mg/L depending on the sugar (Nikolidaki et al., 2017). The cost is the instrument and a pure standard for each sugar.

DNS and Lugol's iodine come back when measuring amylase activity ([amylase activity](/en/blog/dinh-tinh-va-xac-dinh-hoat-do-cua-enzyme/)) and when following invertase hydrolysis of sucrose ([enzyme stability and specificity](/en/blog/xac-dinh-mot-so-tinh-chat-cua-enzyme-tiep/)).

<div class="callout callout-note">
<p class="callout-title">What to record when running carbohydrate qualitative tests</p>

- Number each tube and enter it in the table before adding reagent; keep one table for procedure, results and interpretation.
- Record when heating starts and when each tube begins to change color, especially for Barfoed and Seliwanoff.
- Always heat a blank (water + reagent) at the same time, plus a standard with a known result (for example glucose for Barfoed, fructose for Seliwanoff).
- Record the reagent formula (Cu²⁺ concentration, complexing agent, alkalinity) so you can work out whether Cu was in excess.
- Measure drop volume by counting the drops in 1 mL of water with the same pipette you used.
- Photograph the tubes against a white background under the same light; describe colors with the same set of words for every tube.
- Repeat at least three times if you want to talk about thresholds or trends.

</div>

## 5. Conclusion

Read by moles of reducing ends and by reaction time, this small dataset agrees with theory. All three Cu²⁺ reagents still gave a signal at 0.1% glucose, the order glucose 0.1% < maltose 1% < glucose 1% matches 5.6 < 29.2 < 55.5 µmol of reducing ends, and the rest is explained by alkalinity, the agent keeping Cu²⁺ in solution, and heating time. With Trommer, keep in mind that excess CuSO₄ leaves Cu(OH)₂ that dehydrates to black CuO and masks the red.

When you run these tests again, three points are worth keeping. Fehling or Benedict is reliable enough to separate reducing from nonreducing sugars. Barfoed and Seliwanoff can be trusted only when you record heating time and run a control alongside. Semi-quantitation is valid only when read by moles of reducing ends with Cu still in excess. If the question calls for a number, switch to Nelson–Somogyi, an enzymatic method or HPLC-RID, and remember that DNS tends to overestimate. The next article in the series covers [qualitative tests for polysaccharides](/en/blog/cac-phan-ung-dinh-tinh-polysaccharide/).

## Frequently asked questions

**Why is sucrose not a reducing sugar while maltose is?** Sucrose joins C1 of glucose to C2 of fructose, locking both anomeric carbons so no ring can open. Maltose joins C1 of the first glucose unit to C4 of the second, leaving a free anomeric carbon on the second unit.

**Fructose has no aldehyde group, so why does it give positive Fehling and silver mirror tests?** In alkali, fructose isomerizes through an enediol into a mixture containing glucose and mannose, and it fragments into compounds that also reduce Cu²⁺.

**How do Fehling and Benedict differ?** Fehling keeps Cu²⁺ in solution with tartrate in NaOH. Benedict replaces NaOH with Na₂CO₃ and tartrate with citrate, making it milder, less caustic and more stable (Simoni et al., 2002).

**Can Benedict measure glucose concentration?** Only semi-quantitatively, when Cu is in excess and all tubes are heated under the same conditions, and Benedict reacts with any reducing agent. For accurate glucose measurement, use glucose oxidase or HPLC.

## References

Antal, M. J., Mok, W. S. L., & Richards, G. N. (1990). Mechanism of formation of 5-(hydroxymethyl)-2-furaldehyde from D-fructose and sucrose. *Carbohydrate Research, 199*(1), 91–109. https://doi.org/10.1016/0008-6215(90)84096-D

Barfoed, C. (1873). Ueber die Nachweisung des Traubenzuckers neben Dextrin und verwandten Körpern. *Zeitschrift für Analytische Chemie, 12*, 27–32. https://doi.org/10.1007/BF01462957

Benedict, S. R. (1909). A reagent for the detection of reducing sugars. *Journal of Biological Chemistry, 5*(5), 485–487. https://doi.org/10.1016/S0021-9258(18)91645-5

Castro-Rodríguez, J. A., Salazar-Lindo, E., & León-Barúa, R. (1997). Differentiation of osmotic and secretory diarrhoea by stool carbohydrate and osmolar gap measurements. *Archives of Disease in Childhood, 77*(3), 201–205. https://doi.org/10.1136/adc.77.3.201

Coddens, L., De Schepper, C. F., Brijs, K., & Courtin, C. M. (2026). Comparative evaluation of DNS, PAHBAH, and BCA colourimetric assays for quantifying reducing sugars. *Carbohydrate Research, 560*, 109770. https://doi.org/10.1016/j.carres.2025.109770

Delidovich, I., & Palkovits, R. (2016). Catalytic isomerization of biomass-derived aldoses: A review. *ChemSusChem, 9*(6), 547–561. https://doi.org/10.1002/cssc.201501577

Fehling, H. (1849). Die quantitative Bestimmung von Zucker und Stärkmehl mittelst Kupfervitriol. *Justus Liebigs Annalen der Chemie, 72*, 106–113. https://doi.org/10.1002/jlac.18490720112

Free, A. H., Adams, E. C., Kercher, M. L., Free, H. M., & Cook, M. H. (1957). Simple specific test for urine glucose. *Clinical Chemistry, 3*(3), 163–168. https://doi.org/10.1093/clinchem/3.3.163

Gusakov, A. V., Kondratyeva, E. G., & Sinitsyn, A. P. (2011). Comparison of two methods for assaying reducing sugars in the determination of carbohydrase activities. *International Journal of Analytical Chemistry, 2011*, 283658. https://doi.org/10.1155/2011/283658

McCleary, B. V., & McGeough, P. (2015). A comparison of polysaccharide substrates and reducing sugar methods for the measurement of endo-1,4-β-xylanase. *Applied Biochemistry and Biotechnology, 177*(5), 1152–1163. https://doi.org/10.1007/s12010-015-1803-z

Miller, G. L. (1959). Use of dinitrosalicylic acid reagent for determination of reducing sugar. *Analytical Chemistry, 31*(3), 426–428. https://doi.org/10.1021/ac60147a030

Nelson, N. (1944). A photometric adaptation of the Somogyi method for the determination of glucose. *Journal of Biological Chemistry, 153*(2), 375–380. https://doi.org/10.1016/S0021-9258(18)71980-7

Nikolidaki, E. K., Chiou, A., Christea, M., Gkegka, A. P., Karvelas, M., & Karathanos, V. T. (2017). Sun dried Corinthian currant (*Vitis vinifera* L., var. Apyrena) simple sugar profile and macronutrient characterization. *Food Chemistry, 221*, 365–372. https://doi.org/10.1016/j.foodchem.2016.10.070

Roe, J. H. (1934). A colorimetric method for the determination of fructose in blood and urine. *Journal of Biological Chemistry, 107*(1), 15–22. https://doi.org/10.1016/S0021-9258(18)75382-9

Seliwanoff, T. (1887). Notiz über eine Fruchtzuckerreaction. *Berichte der deutschen chemischen Gesellschaft, 20*, 181–182. https://doi.org/10.1002/cber.18870200144

Simoni, R. D., Hill, R. L., & Vaughan, M. (2002). Benedict's solution, a reagent for measuring reducing sugars: The clinical chemistry of Stanley R. Benedict. *Journal of Biological Chemistry, 277*(16), e5–e6. https://doi.org/10.1016/S0021-9258(19)61050-1

Singh, S. V., Saxena, O. C., & Singh, M. P. (1970). Mechanism of copper(II) oxidation of reducing sugars. I. Kinetics and mechanism of oxidation of D-xylose, L-arabinose, D-glucose, D-fructose, D-mannose, D-galactose, L-sorbose, lactose, maltose, cellobiose, and melibiose by copper(II) in alkaline medium. *Journal of the American Chemical Society, 92*(3), 537–541. https://doi.org/10.1021/ja00706a020

Speck, J. C. (1958). The Lobry de Bruyn–Alberda van Ekenstein transformation. *Advances in Carbohydrate Chemistry, 13*, 63–103. https://doi.org/10.1016/S0096-5332(08)60352-5

Tauber, H., & Kleiner, I. S. (1932). A method for the determination of monosaccharides in the presence of disaccharides and its application to blood analysis. *Journal of Biological Chemistry, 99*(1), 249–255. https://doi.org/10.1016/S0021-9258(18)76089-4

Tollens, B. (1882). Ueber ammon-alkalische Silberlösung als Reagens auf Aldehyd. *Berichte der deutschen chemischen Gesellschaft, 15*, 1635–1639. https://doi.org/10.1002/cber.18820150243

Trinder, P. (1969). Determination of glucose in blood using glucose oxidase with an alternative oxygen acceptor. *Annals of Clinical Biochemistry, 6*(1), 24–27. https://doi.org/10.1177/000456326900600108

Yang, B. Y., & Montgomery, R. (1996). Alkaline degradation of glucose: Effect of initial concentration of reactants. *Carbohydrate Research, 280*(1), 27–45. https://doi.org/10.1016/0008-6215(95)00294-4
