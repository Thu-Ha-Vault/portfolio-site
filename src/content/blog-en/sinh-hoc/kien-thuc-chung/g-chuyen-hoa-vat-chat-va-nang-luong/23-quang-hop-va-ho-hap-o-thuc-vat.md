---
title: >-
  Plant photosynthesis and respiration: 30 or 38 ATP, photorespiration,
  C₃–C₄–CAM
type: article
tags:
  - article
  - biology
  - plant-physiology
  - photosynthesis
  - cellular-respiration
section: Sinh học
folder: Sinh học / Kiến thức chung / G - Chuyển hoá vật chất và năng lượng
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Sinh học/BV - 23 - Quang hợp và hô hấp ở
  thực vật (EN).md
url: /en/blog/quang-hop-va-ho-hap-o-thuc-vat/
topic: biology
updated: '2026-12-08'
date: '2026-12-08'
status: draft
order: 23
lang: en
translationUrl: /blog/quang-hop-va-ho-hap-o-thuc-vat/
translationTitle: 'Quang hợp và hô hấp ở thực vật: 30 hay 38 ATP, hô hấp sáng và C₃–C₄–CAM'
description: >-
  Aerobic respiration yields about 30–32 ATP per glucose, not 38; photosynthetic
  O₂ comes from water; photorespiration's costs and uses; C₃, C₄, CAM compared.
isIndex: false
---
Complete aerobic respiration of one glucose molecule yields about 30–32 ATP, not 36–38, because the P/O ratios measured in mitochondria are about 2.5 for NADH and 1.5 for succinate (Hinkle, 2005). The 36–38 figure comes from an older assumption that each NADH gives exactly 3 ATP and each FADH₂ exactly 2. In plants, the alternative oxidase can push the yield even lower (Vanlerberghe, 2013). This review sets the familiar ideas about plant respiration and photosynthesis (O₂ from water, photorespiration, the CO₂ compensation point, the C₃–C₄–CAM table) next to the original experiments and current research, with Python code so you can recompute the ATP count yourself. It is written for advanced high school biology students, first-year undergraduates in biochemistry or plant physiology, and teachers who want updated numbers.

<div class="callout callout-note">
<p class="callout-title">Quick summary</p>

- Aerobic respiration: about **30–32 ATP per glucose** from measured P/O ratios; 36–38 is the old theoretical value.
- Fermentation: **2 ATP per glucose**, all from glycolysis; its main job is to regenerate NAD⁺.
- Photosynthetic O₂ comes from **water**, not from CO₂ or bicarbonate (¹⁸O experiments).
- Photorespiration cuts net photosynthesis by about 25%, but it also protects the photosynthetic machinery and is tied to nitrate assimilation.
- The C₃–C₄–CAM table is a study tool: the CO₂ compensation point is solid data, while the rows on optimal temperature and yield are simplifications.

</div>

## 1. How much ATP does aerobic respiration make?

### 1.1. The part that hasn't changed

The overall equation for aerobic respiration still holds:

$$C_6H_{12}O_6 + 6O_2 + 6H_2O \longrightarrow 6CO_2 + 12H_2O + \text{energy (ATP + heat)}$$

Glycolysis runs in the cytosol. Pyruvate dehydrogenase, the Krebs cycle (TCA cycle) and the electron transport chain run in the mitochondria. O₂ is the final electron acceptor and CO₂ is an end product (for mitochondrial structure, see [the article on organelles](/en/blog/te-bao-chat-bao-quan-va-nhan-te-bao/)). What has changed is only the last step: how much ATP each NADH and FADH₂ can be "exchanged" for.

### 1.2. Where 36–38 comes from

The old calculation assumed that the P/O ratio (ATP made per oxygen atom reduced, that is, per electron pair) is a whole number: 3 for NADH and 2 for FADH₂. From one glucose, glycolysis gives 2 ATP and 2 NADH; pyruvate dehydrogenase gives 2 NADH; the Krebs cycle gives 6 NADH, 2 FADH₂ and 2 ATP (or GTP). That adds up to 4 ATP made directly, 10 NADH and 2 FADH₂. With factors of 3 and 2, the total is 36 or 38, depending on whether the 2 cytosolic NADH count as 2 or 3 ATP each.

### 1.3. Measured P/O and why it isn't a whole number

Hinkle (2005) pulled together P/O measurements going back to 1937 and concluded that the experimental values are about **2.5 for NADH** and **1.5 for succinate** (the source of FADH₂ in the Krebs cycle). If each ATP needs 10/3 H⁺, those values could drop to 2.3 and 1.4.

The reason the ratio isn't round lies in the structure of ATP synthase. The enzyme spins like a motor. Its membrane ring (the c-ring) has a different number of c subunits depending on the organism, and each full turn makes 3 ATP. Watt et al. (2010) showed that the c-ring in bovine mitochondria has 8 subunits, so each ATP costs about 2.7 H⁺; the c₁₀–c₁₅ rings in yeast, bacteria and chloroplasts need 3.3–5 H⁺ per ATP. Divide the protons pumped per electron pair by the protons needed per ATP and you almost never get a whole number.

Plug the new factors into the same sum:

| Source (from 1 glucose) | Molecules | Old assumption (3/2) | Measured P/O (2.5/1.5) |
|---|---|---|---|
| Direct ATP/GTP (glycolysis + Krebs) | 4 | 4 | 4 |
| Cytosolic NADH | 2 | 4 or 6 | 3 or 5 |
| Mitochondrial NADH (pyruvate dehydrogenase + Krebs) | 8 | 24 | 20 |
| FADH₂ (succinate) | 2 | 4 | 3 |
| **Total** | | **36 or 38** | **30 or 32** |

*Table 1. ATP from one glucose under two assumptions. Calculation by this article from the P/O values in Hinkle (2005).*

<div class="callout callout-warning">
<p class="callout-title">Two common mistakes when you work it out yourself</p>

- Glycolysis makes 4 ATP but spends 2 ATP in its early steps, so count only **2 ATP net**. Counting all 4 puts your total 2 too high.
- Each glucose gives **2 pyruvate**, so everything from pyruvate dehydrogenase and the Krebs cycle has to be doubled. Forgetting to double is the usual reason a total comes out at roughly half.

</div>

The code below recomputes Table 1. Change the factors and watch the total move.

```python
import pandas as pd

# Molecules made from 1 glucose (glycolysis + pyruvate dehydrogenase + Krebs cycle)
sources = pd.DataFrame({
    "source": ["Direct ATP/GTP", "Cytosolic NADH", "Mitochondrial NADH", "FADH2 (succinate)"],
    "molecules": [4, 2, 8, 2],
})

# Four scenarios: old assumption (whole-number P/O) and measured P/O (Hinkle, 2005),
# each with two ways of moving cytosolic NADH into the mitochondrion
scenarios = {
    "Old, cyto NADH = 2": {"Cytosolic NADH": 2.0, "Mitochondrial NADH": 3.0, "FADH2 (succinate)": 2.0},
    "Old, cyto NADH = 3": {"Cytosolic NADH": 3.0, "Mitochondrial NADH": 3.0, "FADH2 (succinate)": 2.0},
    "Measured, cyto NADH = 1.5": {"Cytosolic NADH": 1.5, "Mitochondrial NADH": 2.5, "FADH2 (succinate)": 1.5},
    "Measured, cyto NADH = 2.5": {"Cytosolic NADH": 2.5, "Mitochondrial NADH": 2.5, "FADH2 (succinate)": 1.5},
}

table = sources.set_index("source")
for name, po in scenarios.items():
    factor = table.index.map(lambda s: po.get(s, 1.0))  # direct ATP: factor 1
    table[name] = table["molecules"] * factor

print(table.to_string())
print(table.drop(columns="molecules").sum().rename("Total ATP per glucose"))
# Old: 36 and 38; measured: 30 and 32
```

![Sources of ATP from one glucose under four scenarios](/vault-assets/bv-23-quang-hop-va-ho-hap-o-thuc-vat-1-en-475cb376.webp)
*Figure 1. Sources of ATP from one glucose under four scenarios. The biggest gap sits in the 8 mitochondrial NADH (24 versus 20 ATP).*

Whether you get 30 or 32 depends on the route electrons from the 2 cytosolic NADH take. The inner mitochondrial membrane doesn't let NADH through, and the different shuttles have different yields. Taiz and Zeiger's (2010) plant physiology textbook gives about 60 ATP per sucrose molecule, or about 30 ATP per hexose, which matches the lower end of Table 1.

### 1.4. Specific to plants: the alternative oxidase and heat

The electron transport chain in plant mitochondria has extra branches that mammals lack. The most important is the alternative oxidase (AOX). It takes electrons from ubiquinol and hands them straight to O₂, skipping the proton-pumping complexes downstream, so the energy isn't conserved as ATP (Vanlerberghe, 2013). When part of the electron flow goes through AOX, the ATP yield per glucose falls below 30. In return, AOX helps keep metabolism and signaling in balance when the plant faces abiotic and biotic stress (Vanlerberghe, 2013). A "less efficient" mitochondrion pays off when the chain is backed up with electrons.

Energy that doesn't become ATP is released as heat. In most plants that heat dissipates without warming the plant noticeably. The famous exception is the inflorescence of some arum family species (Araceae): it heats up during flowering and holds a fairly steady temperature regardless of the surroundings, thanks to respiration routed through AOX (Wagner et al., 2008). So "respiration produces heat to keep warm" is true of these thermogenic plants, not a general description of plants.

## 2. Fermentation: 2 ATP and the NAD⁺ problem

Without O₂, the electron transport chain stops, and the Krebs cycle stops with it because NAD⁺ and FAD are no longer regenerated. The cell is left with glycolysis, which gives **2 ATP per glucose**. Fermentation adds no ATP. Its role is to pass electrons from NADH to pyruvate or acetaldehyde so NAD⁺ is regenerated and glycolysis can keep running (Taiz & Zeiger, 2010). In plants the product is usually ethanol or lactate.

Waterlogged roots are the textbook case. Water displaces air in the soil, O₂ diffuses slowly, and roots have to make ATP and regenerate NAD⁺ through anaerobic metabolism. Bailey-Serres and Voesenek (2008) review the adaptive responses that go with this, from metabolic changes to changes in cell and organ structure. A simple comparison shows the cost: to get 30 ATP, aerobic respiration needs 1 glucose and fermentation needs 15. Roots flooded for a long time therefore burn through their sugar reserves fast while ethanol or lactate builds up. Fermentation only gets a plant through a temporary O₂ shortage.

You can watch ethanol, lactic and acetic fermentation in microbes directly through the experiments in [Microbiology experiments](/en/blog/thi-nghiem-vi-sinh-vat-hoc-microbiology-laboratory-methods/).

## 3. Respiration is more than burning: intermediates as carbon skeletons

CO₂ is the end product of respiration. But if you see respiration only as a furnace that burns glucose for ATP, you miss its second role: the intermediates of glycolysis and the Krebs cycle are **carbon skeletons** for biosynthesis. 2-Oxoglutarate is where nitrogen enters to make glutamate; oxaloacetate leads to aspartate; citrate can be exported from the mitochondrion to other pathways.

Sweetlove et al. (2010) showed that the plant TCA cycle doesn't always run as a closed loop. Under certain conditions, such as in illuminated leaves, in some developing oilseeds, or under low oxygen, flux follows non-cyclic modes: part of the cycle runs to supply intermediates while another part runs slowly or in reverse. Taiz and Zeiger (2010) also stress that respiration is tightly linked to other metabolic pathways.

So "respiratory intermediates are raw material for making other organic compounds" is as worth remembering as the ATP count. The carbon for those pathways comes, in the end, from photosynthesis, the subject of the next sections.

## 4. O₂ comes from water: the ¹⁸O experiments

The photosynthesis equation is usually written:

$$6CO_2 + 12H_2O \xrightarrow{\text{light, chlorophyll}} C_6H_{12}O_6 + 6O_2 + 6H_2O$$

Writing 12H₂O on the left and 6H₂O on the right, instead of netting them to 6H₂O, is deliberate. The 6 O₂ molecules contain 12 oxygen atoms, and all 12 come from the 12 water molecules. The oxygen in CO₂ ends up in glucose and in newly formed water. The netted version still balances, but it hides where the O₂ comes from.

The classic evidence is the experiment of Ruben et al. (1941). The team used the heavy isotope ¹⁸O as a tracer: they labeled either the water or the carbonate and bicarbonate (the CO₂ source in the medium), then measured the ¹⁸O content of the O₂ released. The isotopic makeup of the O₂ tracked the water, not the carbon source.

More than three decades later, the bicarbonate question was tested directly. Bicarbonate stimulates the Hill reaction (isolated chloroplasts release O₂ when given an artificial electron acceptor), so there had been a hypothesis that it was the O₂ source. Stemler and Radmer (1975) added ¹⁸O-labeled bicarbonate to a bicarbonate-stimulated Hill reaction and found that the O₂ released contained only ¹⁶O. Bicarbonate plays a regulatory role, but it isn't the source of O₂.

At the molecular level, water is oxidized at photosystem II (Taiz & Zeiger, 2010):

$$2H_2O \longrightarrow 4H^+ + 4e^- + O_2$$

Electrons from water replace those lost by the reaction-center chlorophyll, and the H⁺ adds to the proton gradient that drives ATP synthesis. The water that roots pull up through the xylem (see [the article on water and mineral transport](/en/blog/trao-doi-nuoc-va-khoang-o-thuc-vat/)) is therefore both the electron source and the O₂ source.

## 5. Light, pigments and the carbon reactions

### 5.1. Which colors of light plants use

Chlorophyll absorbs red and blue-violet light strongly, so the action spectrum of photosynthesis has two peaks there. The classic measurements on crop leaves are McCree's (1971). Green light isn't useless, though. Terashima et al. (2009) showed that green light penetrates deeper into the leaf than red or blue light. In sunflower leaves under strong white light, added green light raised photosynthesis more than the same amount of added red light, because it reached chloroplasts in the lower cell layers.

Emerson and Lewis (1943) measured the quantum yield of photosynthesis in the alga *Chlorella* across wavelengths and found it fell off in the far red, an effect later called the "red drop." That observation was one of the links that led to the idea of two photosystems (photosystem I and II) working together.

### 5.2. The pigment chain and where the reactions happen

Light energy passes from carotenoids → chlorophyll b → chlorophyll a → the chlorophyll a of the reaction center. Carotenoids also have a protective job: they help dissipate excess energy when light is too strong (Taiz & Zeiger, 2010).

Photosynthesis has two sets of reactions in two different places in the chloroplast. The light reactions (light-dependent reactions) take place in the **thylakoid membranes** and make ATP, NADPH and O₂. The Calvin cycle, which fixes CO₂, runs in the **stroma**. The name "dark reactions" suggests the Calvin cycle runs in the dark, which is misleading. It is actually regulated by light: rubisco activity rises in the light, for example, and the ferredoxin–thioredoxin system switches on enzymes of the cycle (Taiz & Zeiger, 2010). That is why modern textbooks call them the "carbon reactions."

### 5.3. Photosynthesis and yield

Most of a plant's dry matter is carbon compounds built from CO₂ fixed in photosynthesis; the rest is mineral elements taken up from the soil. The three familiar levers for yield are more leaf area, a higher photosynthetic rate and a higher harvest index (the share of dry matter in the harvested part). The second lever is being tested by cutting the cost of photorespiration.

## 6. Photorespiration: waste, protection or a link in nitrogen metabolism?

### 6.1. Mechanism

Rubisco, the CO₂-fixing enzyme of the Calvin cycle, can also attach O₂ to ribulose-1,5-bisphosphate (RuBP). This oxygenation reaction produces one molecule of 3-phosphoglycerate (3-PGA) and one molecule of **2-phosphoglycolate** (Wingler et al., 2000). 2-Phosphoglycolate is dephosphorylated to glycolate, which then passes through three organelles so part of its carbon can be recovered (Bauwe et al., 2010; Taiz & Zeiger, 2010):

```mermaid
flowchart TB
    A["Chloroplast<br>RuBP + O₂ → 3-PGA + 2-phosphoglycolate<br>→ glycolate"] --> B["Peroxisome<br>glycolate → glyoxylate → glycine"]
    B --> C["Mitochondrion<br>2 glycine → serine + CO₂ + NH₃"]
    C --> D["Peroxisome<br>serine → glycerate"]
    D --> E["Chloroplast<br>glycerate → 3-PGA, back to the Calvin cycle"]
```

*Figure 2. Carbon flow in photorespiration through the chloroplast, peroxisome and mitochondrion (redrawn from Bauwe et al., 2010 and Taiz & Zeiger, 2010).*

Photorespiration makes no ATP. It spends ATP and reducing power, releases CO₂ that had already been fixed, and releases NH₃ that has to be reassimilated (Wingler et al., 2000). Walker et al. (2016) call 2-phosphoglycolate a toxic compound and photorespiration the pathway that recycles it.

### 6.2. The cost

Rachmilevitch et al. (2004) estimated that photorespiration lowers net photosynthesis by about 25% in most plants. At the production scale, the regional modeling of Walker et al. (2016) showed photorespiration cutting soybean yields by about 36% and wheat yields by about 20% in the United States. The same review cites models suggesting that without photorespiration, gross photosynthesis could be 12–55% higher, even under the climate scenarios with the steepest rise in atmospheric CO₂. Rising CO₂ reduces photorespiration but doesn't erase its cost.

### 6.3. Protection and nitrogen metabolism

Walker et al. (2016) themselves open with the point that photorespiration is essential for C₃ plants, costly as it is. The reason lies in two roles beyond the carbon budget. Kozaki and Takeba (1996) used tobacco plants with altered chloroplast glutamine synthetase activity and showed that photorespiration protects C₃ plants from photooxidation. According to Wingler et al. (2000), when light is in excess and CO₂ is short (for instance, when stomata close in drought), photorespiration consumes ATP and NADPH, keeping the electron transport chain from becoming over-reduced and limiting photoinhibition.

Photorespiration is also tied to nitrogen. Rachmilevitch et al. (2004) found that conditions that suppress photorespiration also suppress nitrate assimilation in wheat and *Arabidopsis* shoots. Bloom et al. (2010) showed that CO₂ enrichment inhibits nitrate assimilation in the same two species. The pathway itself also supplies glycine and serine, two amino acids used in many biosynthetic pathways (Wingler et al., 2000; Bauwe et al., 2010).

### 6.4. Engineering: lowering the cost, not removing the pathway

South et al. (2019) introduced synthetic glycolate metabolism pathways into tobacco that process glycolate inside the chloroplast. In field trials, the transgenic plants raised quantum yield by about 20% and biomass by more than 40%. Lowering the cost of photorespiration helps, but it doesn't make the native pathway useless: the plant still has to deal with 2-phosphoglycolate.

So is photorespiration harmful? It **drains carbon and energy**, but it also protects the photosynthetic machinery and connects to nitrogen metabolism. "Harmful" is accurate only if you count the carbon budget alone.

## 7. C₄: Kranz anatomy, the CO₂ compensation point and evolution

### 7.1. Discovery and mechanism

Hatch and Slack (1966) studied sugarcane leaves and found a new carboxylation reaction: the first stable product of CO₂ fixation was a 4-carbon acid, not 3-carbon 3-PGA. That is where the name "C₄ plants" comes from.

The C₄ mechanism is a CO₂ pump that splits the work between two cell types (Taiz & Zeiger, 2010):

```mermaid
flowchart TB
    A["Mesophyll cell<br>PEP carboxylase: HCO₃⁻ + PEP → oxaloacetate (4C)"] --> B["Oxaloacetate → malate or aspartate"]
    B --> C["Bundle sheath cell<br>decarboxylation → concentrated CO₂"]
    C --> D["Rubisco + Calvin cycle<br>in a CO₂-rich environment"]
    C --> E["3C acid returns to mesophyll<br>→ PEP regenerated (costs ATP)"]
```

*Figure 3. The C₄ pathway between mesophyll and bundle sheath cells.*

PEP carboxylase doesn't bind O₂, so the first fixation step faces no competition. CO₂ is concentrated in the bundle sheath cells, where rubisco works. As a result, photorespiration in C₄ (and CAM) plants is much lower than in C₃ plants (Nobel, 1991). Much lower doesn't mean zero: rubisco in the bundle sheath can still bind O₂, just at a very small rate.

The pump isn't free. According to Nobel (1991), fixing one CO₂ takes 3 ATP and 2 NADPH in C₃ plants, 4–5 ATP and 2 NADPH in C₄ plants, and 5.5–6.5 ATP and 2 NADPH in CAM plants. C₄ only pays off when the savings on photorespiration outweigh the extra ATP, which usually happens in hot, bright, dry places.

### 7.2. The CO₂ compensation point: a difference backed by data

The CO₂ compensation point is the CO₂ concentration at which photosynthesis just equals respiration (including photorespiration). Krenzer et al. (1975) measured the compensation points of several hundred flowering plant species and found them falling into two clear groups: a high group (≥ 40 µl/l) and a low group (≤ 10 µl/l). The low group is the C₄ species, because their CO₂ is concentrated and their photorespiration is very low. "C₃ plants have a higher CO₂ compensation point than C₄ plants" is therefore a claim backed by solid experimental data.

### 7.3. C₄ evolved many times

C₄ doesn't have a single origin. Sage (2004) estimated that C₄ evolved independently more than 45 times in 19 families of flowering plants. By 2012 the count had risen to at least 66 independent origins, and C₃–C₄ intermediate species often have "C₂ photosynthesis," a mechanism that uses photorespiration itself to concentrate CO₂ (Sage et al., 2012). The number grows with phylogenetic data, so cite the year along with it.

### 7.4. What it takes to see Kranz anatomy in a section

Kranz anatomy (from the German for "wreath") is the anatomical signature of most C₄ plants: each vascular bundle is ringed by large, chloroplast-rich bundle sheath cells, with mesophyll cells arranged radially outside them. The bundles sit close together, so only a few mesophyll cells separate two neighboring bundles. The project to bring C₄ into rice also treats higher vein density as a necessary step toward a high-efficiency C₄ rice (Ermakova et al., 2020).

To see these features, a cross section of a maize leaf should be thin and unstained (to keep the chloroplast color), photographed at 10× (vein spacing) and 40× (the bundle sheath ring). A general overview of maize and rice leaf anatomy is in [the article on leaf, stem and root anatomy](/en/blog/giai-phau-la-than-re-cay-mot-la-mam-va-hai-la-mam/). To turn the observation into data, you could count the mesophyll cells between neighboring bundles, about 10 bundle pairs per leaf, in maize (C₄) and rice (C₃), then compare the two groups with a Mann–Whitney U test or a t-test (see [Statistical hypothesis testing](/en/blog/kiem-dinh-gia-thiet-thong-ke-trong-nghien-cuu-sinh-hoc/)).

## 8. The C₃–C₄–CAM table: which rows are data and which are simplifications

A table comparing the three groups is a good study tool, but its rows aren't equally certain (Table 2).

| Criterion | C₃ | C₄ | CAM | Certainty |
|---|---|---|---|---|
| Examples | Rice, wheat, soybean, most trees | Sugarcane, maize, sorghum, millet, amaranth | Cacti, pineapple, dragon fruit, *Agave* | Solid |
| First CO₂ acceptor | RuBP | PEP | PEP | Solid |
| First stable product | 3-PGA (3C) | Oxaloacetate (4C) | Oxaloacetate (4C) | Solid |
| Spatial/temporal organization | One cell type | Mesophyll + bundle sheath | Fixation at night, decarboxylation by day | Solid |
| Photorespiration | Yes, substantial | Very low | Very low | Solid (not zero) |
| CO₂ compensation point | ≥ 40 µl/l | ≤ 10 µl/l | — | Solid (data from several hundred species) |
| Optimal temperature | Lower than C₄ | Higher than C₃ | Day and night phases adjust separately | Simplification: the optimum shifts with growth conditions |
| ATP per CO₂ fixed | 3 | 4–5 | 5.5–6.5 | Solid (energy accounting) |
| Water use efficiency | Lower | Higher than C₃ | High, an advantage in drought | Solid on direction |
| Yield | Low to very high | Usually high | Usually low in wild species; very high in some crops | Simplification |

*Table 2. C₃–C₄–CAM comparison with a certainty column. Sources: Hatch & Slack (1966), Krenzer et al. (1975), Nobel (1991), Yamori et al. (2014), Walker et al. (2016), Ermakova et al. (2020), Taiz & Zeiger (2010).*

**C₃ crops.** Most staple food crops are C₃: wheat and soybean (Walker et al., 2016), and rice too, which is why there is an international project to bring the C₄ pathway into rice (Ermakova et al., 2020).

**CAM.** CAM doesn't run a full C₄ cycle at night. At night the stomata open and PEP carboxylase fixes CO₂ (as HCO₃⁻) into oxaloacetate and then malate, stored in the vacuole as malic acid. During the day the stomata close to save water, malate is decarboxylated, and the CO₂ enters the Calvin cycle (Taiz & Zeiger, 2010). C₄ separates the two steps in space; CAM separates them in time.

**Temperature.** The optimal temperature for photosynthesis isn't a fixed range for each group. Yamori et al. (2014) review how it shifts with growth temperature: C₃ plants acclimate across a wide range, C₄ plants are adapted to warm environments, and CAM plants adjust their day and night phases in different ways. The safe way to put it is "C₄ plants usually have a higher optimal temperature than C₃ plants."

**Water.** The advantage of C₄ is higher **water use efficiency**: it fixes more CO₂ per unit of water lost through the stomata (Taiz & Zeiger, 2010).

**CAM yield.** Nobel (1991) analyzed some *Agave* and platyopuntia (prickly pear cactus) species reaching an average aboveground dry-matter productivity of about 43 Mg ha⁻¹ yr⁻¹, on par with high-yield C₃ and C₄ plants: the six most productive C₄ crops averaged 49, six C₃ crops averaged 35, and six C₃ tree species averaged 39 Mg ha⁻¹ yr⁻¹. The same paper notes that net CO₂ uptake over 24 hours is similar across the three groups, and that CAM's high water use efficiency is an advantage in drought. Yang et al. (2015) cast *Agave* and *Opuntia* as CAM crops for food and bioenergy in a hotter, drier world. "CAM yields are low" holds only for most wild species.

## 9. Conclusion

| Claim | Status | Main sources |
|---|---|---|
| 36–38 ATP per glucose | Outdated; about 30–32 from measured P/O, possibly lower in plants | Hinkle (2005); Vanlerberghe (2013) |
| Fermentation gives 2 ATP per glucose | Correct | Taiz & Zeiger (2010) |
| Photosynthetic O₂ comes from water | Correct, with isotope evidence | Ruben et al. (1941); Stemler & Radmer (1975) |
| Photorespiration is "harmful" | Half right: costly, but it protects and supports N metabolism | Walker et al. (2016); Kozaki & Takeba (1996) |
| CO₂ compensation point C₃ > C₄ | Correct, with data from several hundred species | Krenzer et al. (1975) |
| Optimal temperatures for C₃/C₄/CAM are fixed ranges | Simplification: the optimum shifts with growth conditions; only the direction (C₄ higher than C₃) is solid | Yamori et al. (2014) |
| "CAM yields are low" | True of most wild species; some CAM plants match C₃/C₄ yields | Nobel (1991); Yang et al. (2015) |
| C₄ plants have "no" photorespiration | Simplification: very low, not zero | Nobel (1991) |

*Table 3. Summary of the main claims.*

Every number in a textbook comes with an assumption: 38 ATP is right if P/O is a whole number, and "harmful" is right if you count only the carbon budget. Know the assumption and you know how far the number can be trusted.

To check this yourself, change the factors in the code in section 1.3 to 2.3 and 1.4 (the values Hinkle, 2005, gives for 10/3 H⁺ per ATP): the total drops below 30. The animal side is covered in [the article on digestion and respiration in animals](/en/blog/tieu-hoa-va-ho-hap-o-dong-vat/), where the c₈ ring of animal mitochondrial ATP synthase (Watt et al., 2010) applies directly.

## Frequently asked questions

**Do the "dark reactions" happen at night?** No. The Calvin cycle needs ATP and NADPH from the light reactions, and many of its enzymes are switched on only in the light (Taiz & Zeiger, 2010).

**Do plants respire during the day?** Yes. Respiration runs day and night; during the day it is masked by faster photosynthesis, and the TCA cycle in illuminated leaves keeps running in its own flux modes (Sweetlove et al., 2010).

**Is rice a C₃ or a C₄ plant?** C₃, which is why there is an international project to bring the C₄ pathway into rice (Ermakova et al., 2020).

## References

Bailey-Serres, J., & Voesenek, L. A. C. J. (2008). Flooding stress: Acclimations and genetic diversity. *Annual Review of Plant Biology, 59*, 313–339. https://doi.org/10.1146/annurev.arplant.59.032607.092752

Bauwe, H., Hagemann, M., & Fernie, A. R. (2010). Photorespiration: Players, partners and origin. *Trends in Plant Science, 15*(6), 330–336. https://doi.org/10.1016/j.tplants.2010.03.006

Bloom, A. J., Burger, M., Rubio Asensio, J. S., & Cousins, A. B. (2010). Carbon dioxide enrichment inhibits nitrate assimilation in wheat and *Arabidopsis*. *Science, 328*(5980), 899–903. https://doi.org/10.1126/science.1186440

Emerson, R., & Lewis, C. M. (1943). The dependence of the quantum yield of *Chlorella* photosynthesis on wave length of light. *American Journal of Botany, 30*(3), 165–178. https://doi.org/10.1002/j.1537-2197.1943.tb14744.x

Ermakova, M., Danila, F. R., Furbank, R. T., & von Caemmerer, S. (2020). On the road to C₄ rice: Advances and perspectives. *The Plant Journal, 101*(4), 940–950. https://doi.org/10.1111/tpj.14562

Hatch, M. D., & Slack, C. R. (1966). Photosynthesis by sugar-cane leaves. A new carboxylation reaction and the pathway of sugar formation. *Biochemical Journal, 101*(1), 103–111. https://doi.org/10.1042/bj1010103

Hinkle, P. C. (2005). P/O ratios of mitochondrial oxidative phosphorylation. *Biochimica et Biophysica Acta (BBA) – Bioenergetics, 1706*(1–2), 1–11. https://doi.org/10.1016/j.bbabio.2004.09.004

Kozaki, A., & Takeba, G. (1996). Photorespiration protects C3 plants from photooxidation. *Nature, 384*(6609), 557–560. https://doi.org/10.1038/384557a0

Krenzer, E. G., Moss, D. N., & Crookston, R. K. (1975). Carbon dioxide compensation points of flowering plants. *Plant Physiology, 56*(2), 194–206. https://doi.org/10.1104/pp.56.2.194

McCree, K. J. (1971). The action spectrum, absorptance and quantum yield of photosynthesis in crop plants. *Agricultural Meteorology, 9*, 191–216. https://doi.org/10.1016/0002-1571(71)90022-7

Nobel, P. S. (1991). Achievable productivities of certain CAM plants: Basis for high values compared with C3 and C4 plants. *New Phytologist, 119*(2), 183–205. https://doi.org/10.1111/j.1469-8137.1991.tb01022.x

Rachmilevitch, S., Cousins, A. B., & Bloom, A. J. (2004). Nitrate assimilation in plant shoots depends on photorespiration. *Proceedings of the National Academy of Sciences, 101*(31), 11506–11510. https://doi.org/10.1073/pnas.0404388101

Ruben, S., Randall, M., Kamen, M., & Hyde, J. L. (1941). Heavy oxygen (O¹⁸) as a tracer in the study of photosynthesis. *Journal of the American Chemical Society, 63*(3), 877–879. https://doi.org/10.1021/ja01848a512

Sage, R. F. (2004). The evolution of C₄ photosynthesis. *New Phytologist, 161*(2), 341–370. https://doi.org/10.1111/j.1469-8137.2004.00974.x

Sage, R. F., Sage, T. L., & Kocacinar, F. (2012). Photorespiration and the evolution of C₄ photosynthesis. *Annual Review of Plant Biology, 63*, 19–47. https://doi.org/10.1146/annurev-arplant-042811-105511

South, P. F., Cavanagh, A. P., Liu, H. W., & Ort, D. R. (2019). Synthetic glycolate metabolism pathways stimulate crop growth and productivity in the field. *Science, 363*(6422), eaat9077. https://doi.org/10.1126/science.aat9077

Stemler, A., & Radmer, R. (1975). Source of photosynthetic oxygen in bicarbonate-stimulated Hill reaction. *Science, 190*(4213), 457–458. https://doi.org/10.1126/science.190.4213.457

Sweetlove, L. J., Beard, K. F. M., Nunes-Nesi, A., Fernie, A. R., & Ratcliffe, R. G. (2010). Not just a circle: Flux modes in the plant TCA cycle. *Trends in Plant Science, 15*(8), 462–470. https://doi.org/10.1016/j.tplants.2010.05.006

Taiz, L., & Zeiger, E. (2010). *Plant physiology* (5th ed.). Sinauer Associates.

Terashima, I., Fujita, T., Inoue, T., Chow, W. S., & Oguchi, R. (2009). Green light drives leaf photosynthesis more efficiently than red light in strong white light: Revisiting the enigmatic question of why leaves are green. *Plant and Cell Physiology, 50*(4), 684–697. https://doi.org/10.1093/pcp/pcp034

Vanlerberghe, G. C. (2013). Alternative oxidase: A mitochondrial respiratory pathway to maintain metabolic and signaling homeostasis during abiotic and biotic stress in plants. *International Journal of Molecular Sciences, 14*(4), 6805–6847. https://doi.org/10.3390/ijms14046805

Wagner, A. M., Krab, K., Wagner, M. J., & Moore, A. L. (2008). Regulation of thermogenesis in flowering Araceae: The role of the alternative oxidase. *Biochimica et Biophysica Acta (BBA) – Bioenergetics, 1777*(7–8), 993–1000. https://doi.org/10.1016/j.bbabio.2008.04.001

Walker, B. J., VanLoocke, A., Bernacchi, C. J., & Ort, D. R. (2016). The costs of photorespiration to food production now and in the future. *Annual Review of Plant Biology, 67*, 107–129. https://doi.org/10.1146/annurev-arplant-043015-111709

Watt, I. N., Montgomery, M. G., Runswick, M. J., Leslie, A. G. W., & Walker, J. E. (2010). Bioenergetic cost of making an adenosine triphosphate molecule in animal mitochondria. *Proceedings of the National Academy of Sciences, 107*(39), 16823–16827. https://doi.org/10.1073/pnas.1011099107

Wingler, A., Lea, P. J., Quick, W. P., & Leegood, R. C. (2000). Photorespiration: Metabolic pathways and their role in stress protection. *Philosophical Transactions of the Royal Society of London. Series B: Biological Sciences, 355*(1402), 1517–1529. https://doi.org/10.1098/rstb.2000.0712

Yamori, W., Hikosaka, K., & Way, D. A. (2014). Temperature response of photosynthesis in C3, C4, and CAM plants: Temperature acclimation and temperature adaptation. *Photosynthesis Research, 119*(1–2), 101–117. https://doi.org/10.1007/s11120-013-9874-6

Yang, X., Cushman, J. C., Borland, A. M., Edwards, E. J., Wullschleger, S. D., Tuskan, G. A., Owen, N. A., Griffiths, H., Smith, J. A. C., De Paoli, H. C., Weston, D. J., Cottingham, R., Hartwell, J., Davis, S. C., Silvera, K., Ming, R., Schlauch, K., Abraham, P., Stewart, J. R., … Holtum, J. A. M. (2015). A roadmap for research on crassulacean acid metabolism (CAM) to enhance sustainable food and bioenergy production in a hotter, drier world. *New Phytologist, 207*(3), 491–504. https://doi.org/10.1111/nph.13393
