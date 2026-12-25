---
title: 'Carp vs. Tilapia Anatomy: Gut Length, Swim Bladder, Pin Bones, and Diet'
type: article
tags:
  - article
  - biology
  - ichthyology
  - comparative-anatomy
  - vertebrate-zoology
section: Sinh học
folder: Sinh học / Biology Project and Lab Report / Vertebrate Zoology
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Sinh học/BV - 01 - Giải phẫu cá chép và cá
  rô phi (EN).md
url: /en/blog/giai-phau-ca-chep-va-ca-ro-phi/
topic: biology
updated: '2026-12-24'
date: '2026-12-24'
status: draft
order: 1
lang: en
translationUrl: /blog/giai-phau-ca-chep-va-ca-ro-phi/
translationTitle: 'Giải phẫu cá chép và cá rô phi: ruột, bóng hơi, xương dăm và dấu vết chế độ ăn'
description: >-
  Carp vs. tilapia anatomy: why carp have no stomach, two swim bladder types,
  intermuscular bones, and how to measure relative gut length.
isIndex: false
---
Cut open a common carp (*Cyprinus carpio*) and you won't find a stomach. The esophagus runs straight into a swollen stretch of intestine, and about 73% of amino acids are absorbed in the first 20% of the gut (Dabrowski, 1986). Tilapia (genus *Oreochromis*) have an acid-secreting stomach, a long gut coiled into many loops, a closed swim bladder, and fewer pin bones. This article compares the anatomy of these two familiar farmed fish across four organ systems, explains each difference either by diet or by position on the bony-fish family tree, and gives a protocol for measuring relative gut length (RGL) along with analysis code. It is written for students preparing for a fish dissection, teachers who want a sourced example of "form fits function," and anyone who has wondered why carp are so bony.

<div class="callout callout-note">
<p class="callout-title">Quick summary</p>

- Carp have no true stomach. Their teeth sit in the throat (pharyngeal teeth); the mouth jaws are toothless.
- Tilapia have an acid-secreting stomach, a very long gut, and specialized pharyngeal jaws.
- The carp swim bladder connects to the esophagus by a duct (physostome); the tilapia swim bladder is closed (physoclist) and is filled by a gas gland.
- Gut length tracks diet, but trophic groups overlap heavily, so compare fish of the same size.
- The two species can't be ranked as "lower" and "higher." Each is its own combination of derived traits.

</div>

## 1. Two fish from two distant branches of the bony fishes

Carp and tilapia are cheap, easy-to-buy farmed fish, which is why they are common dissection specimens. Both are true bony fishes (Teleostei) with a gill cover, four pairs of gills, and a single circulatory loop (→ [bony fishes](/en/blog/lop-ca-xuong-tong-hop-ly-thuyet-osteichthyes/)). Yet on the family tree they sit on two very distant branches. In the classification of Betancur-R et al. (2017), carp belong to Otomorpha › Ostariophysi › Otophysa › Cypriniformes › Cyprinidae, while tilapia belong to Acanthopterygii › Percomorphaceae › Ovalentaria › Cichliformes › Cichlidae. The molecular ray-finned fish phylogeny of Near et al. (2012) also splits these two lineages near the base of the teleost tree.

So the differences between the two fish on the dissecting tray come from two sources. Gut length, whether there is a stomach, and where the teeth are reflect diet. Scale type, the number of pin bones, and whether the swim bladder has a duct reflect evolutionary history. Mixing the two leads to the claim that "tilapia are more evolved than carp," which treats evolution as a ladder. In fact the two species are distant relatives that have evolved separately from a common ancestor over the same span of time. The accurate way to put it is that each species carries some **ancestral traits** (kept from the common ancestor) and some **derived traits** (that arose on its own branch) (→ [evidence and mechanisms of evolution](/en/blog/bang-chung-va-co-che-tien-hoa/)).

The diet side has quantitative tools: relative gut length (RGL) and Zihler's index (ZI), both compiled across hundreds of fish species (Karachle & Stergiou, 2010; Duque-Correa et al., 2024). The article answers five questions: does gut length match diet; what is the swollen section behind the carp's esophagus, and where are carp teeth; how do the two swim bladder types differ; which branch do ctenoid scales, few pin bones, and a closed swim bladder belong to; and which germ layer gives rise to gill epithelium, and how many segments make up the teleost heart.

## 2. How to dissect and what to measure

### 2.1. Incision line and order of observation

Lay the fish on its side in the tray. Cut from the anus along the ventral midline up to just behind the gill cover, make a cut up toward the back at each end of the incision, then fold back the body wall to expose the body cavity. Keep the scissor tips pointing up and stay shallow, because the gut and swim bladder lie right underneath. Look, in order, at the liver and gallbladder, the digestive tract, the gonads, the swim bladder along the back, and the kidney pressed against the spine. Before pulling out the gut, check whether the swim bladder has a duct to the esophagus; it is thin and tears easily when the viscera are lifted out. Finally, open the gill cover to see the gills, then open the pericardial cavity just below them.

### 2.2. Measuring relative gut length

RGL is intestine length (IL) divided by body length, usually standard length (SL, from snout to the end of the spine) or total length (TL). In the compilation by Karachle and Stergiou (2010), SL was the most common choice (448 cases, versus 178 using TL). With market fish, tail fins are often torn, so SL is also the more stable measure. Zihler's index divides gut length by the cube root of body mass (BM):

$$ZI = \frac{IL\ (\text{mm})}{10 \cdot \sqrt[3]{BM\ (\text{g})}}$$

(Duque-Correa et al., 2024). Mass scales roughly with the cube of length, so $\sqrt[3]{BM}$ acts as a "length" derived from mass. Across 468 species, Duque-Correa et al. (2024) found that body mass explained gut length better than TL or SL did.

Suggested protocol:

1. Use at least 5 fish per species, as close in size as possible; dead fish from a market are fine. Record the source and the species name, because market tilapia may be several species or hybrids.
2. Measure SL and TL, and weigh BM after blotting the fish dry.
3. Remove the whole digestive tract, strip off fat and mesentery, lay it straight on a wet tray without stretching, and measure IL from the end of the esophagus to the anus right after removal.
4. Calculate RGL and ZI for each fish.
5. Compare the two species with a Welch t-test, or Mann–Whitney when n is small (→ [hypothesis testing](/en/blog/kiem-dinh-gia-thiet-thong-ke-trong-nghien-cuu-sinh-hoc/)); add a model log(IL) ~ log(SL) + species to separate out the size effect (→ [correlation and regression](/en/blog/tuong-quan-va-hoi-quy/)).
6. Record whether a stomach is present, where the swim bladder duct sits, and any food left in the gut.

The code below runs steps 4–5 on **illustrative** data for two hypothetical species, A and B. The numbers were made up to test the code; they are not measurements of carp or tilapia.

```python
import io
import numpy as np
import pandas as pd
from scipy import stats

# ILLUSTRATIVE data (made up to test the code), not real measurements of any species
csv = """fish,species,SL_cm,BM_g,IL_cm
A1,A,18.0,210,30.5
A2,A,19.5,260,34.0
A3,A,21.0,320,35.1
A4,A,17.2,185,27.9
A5,A,20.3,290,33.6
A6,A,22.1,360,38.8
B1,B,16.5,190,95.0
B2,B,18.2,240,108.4
B3,B,19.0,275,121.6
B4,B,15.8,170,88.1
B5,B,20.4,330,131.0
B6,B,17.6,225,104.2
"""
df = pd.read_csv(io.StringIO(csv))

# RGL = IL / SL; Zihler's index = IL (mm) / (10 * BM(g)^(1/3))
df["RGL"] = df["IL_cm"] / df["SL_cm"]
df["ZI"] = (df["IL_cm"] * 10) / (10 * df["BM_g"] ** (1 / 3))
print(df.groupby("species")[["RGL", "ZI"]].agg(["mean", "std"]).round(2))

a = df.loc[df.species == "A", "RGL"]
b = df.loc[df.species == "B", "RGL"]
t = stats.ttest_ind(a, b, equal_var=False)          # Welch t-test
u = stats.mannwhitneyu(a, b, alternative="two-sided")
print(f"Welch t = {t.statistic:.2f}, p = {t.pvalue:.2g}")
print(f"Mann-Whitney U = {u.statistic:.0f}, p = {u.pvalue:.3f}")

# log(IL) ~ log(SL) + species: separate the size effect from the species effect
X = np.column_stack([np.ones(len(df)), np.log(df["SL_cm"]),
                     (df["species"] == "B").astype(float)])
coef, *_ = np.linalg.lstsq(X, np.log(df["IL_cm"]), rcond=None)
print(f"log(SL) coefficient = {coef[1]:.2f}; species B offset (log) = {coef[2]:.2f}"
      f" -> B's gut is {np.exp(coef[2]):.1f}x as long as A's at the same SL")
```

```text
          RGL           ZI
         mean   std   mean  std
species
A        1.69  0.05   5.17  0.2
B        6.01  0.34  17.44  1.2
Welch t = -30.57, p = 4.3e-07
Mann-Whitney U = 0, p = 0.002
log(SL) coefficient = 1.38; species B offset (log) = 1.30 -> B's gut is 3.7x as long as A's at the same SL
```

With 6 fish per group, Mann–Whitney cannot return a p-value below about 0.002, even when the groups don't overlap at all. That is a limit of rank tests at small sample sizes. A log(SL) coefficient clearly different from 1 means RGL itself changes with fish size, and in that case comparing RGL between groups of different sizes gives a biased answer.

## 3. Four organ systems once the belly is open

### 3.1. Digestive system

The first thing you usually see is the liver: large, lobed, filling the front of the body cavity and wedged between the loops of gut. The gallbladder sits against the liver and holds dark green bile.

Carp have a short esophagus that opens directly into a swollen section of intestine (the intestinal bulb). It looks like a stomach but isn't one. In stomachless fish the esophagus joins a widened anterior intestine (Reifel & Travill, 1978), and the family Cyprinidae is the textbook stomachless (agastric) group (Wilson & Castro, 2010). Behind the bulb, the intestine makes a few loops before reaching the anus.

Tilapia have a distinct sac-shaped stomach, followed by a very long intestine coiled into many complex loops that fill the abdominal cavity (Smith et al., 2000). You can lay two fish of the same size side by side and compare by eye, but to know how big the difference is, you have to measure as in Section 2.2.

### 3.2. Respiratory system

Under the gill cover are four pairs of gills. Each gill has a bony gill arch, gill rakers pointing into the mouth cavity to catch food particles, and two rows of red gill filaments pointing outward. Water enters the mouth, passes over the filaments, and exits through the gill slits, while blood in the filaments flows in the opposite direction. As a result, all along the filament the water stays richer in O₂ than the blood flowing beside it, and the blood picks up most of the O₂ in the water. This is countercurrent exchange (→ [digestion and respiration in animals](/en/blog/tieu-hoa-va-ho-hap-o-dong-vat/)).

### 3.3. Swim bladder

The swim bladder lies against the back, above the digestive tract. In carp, a constriction divides it into a front and a rear chamber, and a pneumatic duct connects it to the esophagus. That is the physostome type. In tilapia, the swim bladder is a closed, thin-walled sac with no connection to the esophagus, called the physoclist type (Pelster, 2021).

### 3.4. Urogenital system

Males have two testes, long white lobed strips; females have two white-to-yellow ovaries that fill most of the body cavity when ripe. The ducts are short in both sexes. Bony fishes have no cloaca, the shared chamber into which the gut, urinary ducts, and reproductive ducts all empty. The anus and the urogenital opening open to the outside separately. Both species fertilize externally and have no copulatory organ.

### 3.5. Circulatory system

The teleost heart has four segments in series: the sinus venosus, atrium, ventricle, and bulbus arteriosus (Icardo, 2012). It is still commonly called a two-chambered heart, since it has one atrium and one ventricle. The heart receives only O₂-poor blood from the veins and pumps it to the gills. O₂-rich blood from the gills does not return to the heart; it travels straight through the dorsal aorta to the organs. This is a single, closed circuit in which blood passes through two capillary beds in a row before returning to the heart (Figure 1; → [circulation and homeostasis](/en/blog/tuan-hoan-va-can-bang-noi-moi/)).

```mermaid
flowchart TB
    V["Veins<br/>O₂-poor blood"] --> SV["Sinus venosus"]
    SV --> A["Atrium"]
    A --> VE["Ventricle"]
    VE --> B["Bulbus arteriosus"]
    B --> VA["Ventral aorta"]
    VA --> G["Gill capillaries<br/>pick up O₂"]
    G --> DA["Dorsal aorta<br/>O₂-rich blood"]
    DA --> O["Organ capillaries"]
    O --> V
    classDef poor fill:#dbe4f3,stroke:#4C72B0
    classDef rich fill:#f6d5d5,stroke:#C44E52
    class V,SV,A,VE,B,VA poor
    class DA,O rich
```

**Figure 1.** The single circulatory loop of a bony fish. Blue boxes: O₂-poor blood (the only kind the heart holds); red boxes: O₂-rich blood. Drawn after Icardo (2012).

**Table 1.** Anatomy of carp and tilapia compared

| Trait | Carp | Tilapia | Source |
| --- | --- | --- | --- |
| Classification | Otophysa › Cypriniformes › Cyprinidae | Acanthopterygii › Ovalentaria › Cichlidae | Betancur-R et al. (2017) |
| Scales | cycloid | ctenoid | external morphology |
| Teeth | no jaw teeth; pharyngeal teeth on ceratobranchial 5 | oral jaw teeth and specialized pharyngeal jaws | Pasco-Viel et al. (2010); Liem (1973) |
| Stomach | absent; esophagus joins a swollen anterior intestine | present, acid-secreting | Wilson & Castro (2010); Moriarty (1973) |
| Gut | bottom-feeding omnivore; no RGL data measured under the same conditions as tilapia | very long, many loops | Weber & Brown (2009); Smith et al. (2000) |
| Swim bladder | two chambers, with duct (physostome); front chamber linked to the Weberian apparatus | closed (physoclist), gas gland and rete mirabile | Pelster (2021); Ladich & Schulz-Mirbach (2016) |
| Pin bones | many | few, as in many spiny-finned fishes | Patterson & Johnson (1995); Nie et al. (2020) |

## 4. Explaining the differences

### 4.1. Gut length and diet

The rule of thumb usually quoted is RGL < 1 for carnivores, 1–3 for omnivores, and > 3 for herbivores or detritivores (Karachle & Stergiou, 2010). But when Karachle and Stergiou (2010) pooled gut data for 498 species, RGL in 454 cases ranged from 0.21 to 28.71, with a median of 1.22, and the RGL ranges of the trophic groups overlapped heavily (Figure 2). The medians still differed significantly between groups, so the authors concluded that RGL gives only a rough estimate of diet.

![Range of species mean RGL by trophic group](/vault-assets/bv-01-giai-phau-ca-chep-va-ca-ro-phi-1-en-85b1ab81.webp)

**Figure 2.** Range of species mean RGL by trophic group. Blue bars show the min–max range, diamonds the group mean, and n the number of cases; dashed lines at RGL = 1 and 3 mark the two conventional cutoffs. Data: Karachle and Stergiou (2010), Table 2.

Herbivores have a mean RGL of 4.84, but their minimum is only 1.6, squarely in the "omnivore" zone. Plant-leaning omnivores range from 0.47 to 18.2. A species with an RGL of 2 could belong to any of the first three groups.

The compilation by Duque-Correa et al. (2024) across 468 species points the same way: herbivores have longer guts than omnivores and animal eaters, fish eaters have the shortest, but the groups overlap considerably. Kramer and Bryant (1995) showed that relative gut length changes with fish size, so you should compare only fish of the same size or use a model with a size term, as in Section 2.2. Within the carp family alone, Liu et al. (2022) found that species with short RGL eat benthic invertebrates and zooplankton, while species with long RGL eat plants and algae. RGL therefore reflects each species' feeding niche, not a trait shared by the whole family.

For carp, the key is what they actually eat. Carp feed on the bottom and have a strong effect on the benthic invertebrates and zooplankton where they live (Weber & Brown, 2009). In Lake Banyoles (Spain), carp diets included detritus, amphipods, larvae of *Chaoborus* (a non-biting midge), diatoms, and plant fragments, in proportions that shifted with fish size and feeding depth (García-Berthou, 2001). That is an omnivorous diet tilted toward bottom-dwelling animals, which fits a gut that isn't especially long.

Tilapia went another way. Moriarty (1973) showed that *Tilapia nilotica* (an older name for *Oreochromis niloticus*) can digest blue-green algae because its strongly acidic stomach breaks down the algal cell walls. Bowen (1976) described a similar mechanism in *Sarotherodon mossambicus* (now *O. mossambicus*): stomach acid helps digest bacteria in detritus. Hard-to-digest food like this goes with a very long gut (Smith et al., 2000). Zihler (1981) showed that the layout of the cichlid digestive tract carries both a dietary signal and a phylogenetic one.

### 4.2. No stomach, and teeth in the throat

According to the review by Wilson and Castro (2010), loss of the stomach has happened many times independently in bony-fish history. Castro et al. (2014) showed that in lineages that lost the stomach, stomach genes such as pepsinogen and the proton pump were lost too. The carp's missing stomach is therefore a derived trait, not a sign of primitiveness.

Without a stomach, protein digestion shifts to the front of the intestine. In an in vivo study, Dabrowski (1986) found that about 73.2% of amino acids were absorbed in the first 20% of the carp's intestine. The swollen section just behind the esophagus does most of the work.

Cypriniformes have no teeth on their oral jaws. Their teeth sit on the lower pharyngeal bones, the fifth ceratobranchials, which are modified remnants of the last gill arch (Pasco-Viel et al., 2010). To see a carp's teeth, you have to open the throat region behind the gills and find the two pharyngeal bones carrying rows of teeth.

Tilapia have small teeth on the oral jaws that feel rough to the touch, plus a second set of jaws in the throat. Liem (1973) considered the specialized pharyngeal jaws of cichlids a major morphological innovation: the throat jaws take over food processing, leaving the mouth jaws free to specialize in capturing prey.

### 4.3. Physostome and physoclist swim bladders

The carp's physostome swim bladder adjusts its gas volume by gulping air at the surface or releasing gas through the pneumatic duct. The tilapia's physoclist bladder has no such passage, so it takes gas from the blood through a gas gland and a "wonderful net" of blood vessels (rete mirabile), and releases gas through the oval (Pelster, 2021). The gas gland secretes lactic acid, which lowers blood pH. The hemoglobin of many bony fishes shows the Root effect: when pH drops, hemoglobin loses its ability to hold O₂, so O₂ is released. The rete mirabile is a bundle of incoming and outgoing capillaries packed side by side that exchange in countercurrent. It keeps O₂ and acid in the gas gland region and multiplies their concentration, enough to push O₂ into the swim bladder (Berenbrink et al., 2005).

```mermaid
flowchart TB
    subgraph P["Physostome: carp"]
        P1["Esophagus"] <-->|"pneumatic duct: gulp, release air"| P2["Two-chambered swim bladder"]
        P2 --> P3["Front chamber vibrates with sound<br/>→ Weberian apparatus → inner ear"]
    end
    subgraph C["Physoclist: tilapia"]
        C1["Arterial blood"] --> C2["Rete mirabile<br/>countercurrent exchange"]
        C2 --> C3["Gas gland secretes lactic acid<br/>Root effect releases O₂"]
        C3 --> C4["Closed swim bladder"]
        C4 --> C5["Oval<br/>reabsorbs gas"]
    end
```

**Figure 3.** The two swim bladder types. Drawn after Pelster (2021), Berenbrink et al. (2005), and Ladich and Schulz-Mirbach (2016).

Pelster's (2021) review describes a trade-off between two roles of the swim bladder: buoyancy control and air breathing. Using the bladder as a buoyancy organ means giving up air breathing and needing a gas-secretion mechanism like the one above. Buoyancy control has its limits too. At depth, water pressure compresses the bladder, and both secreting and absorbing gas are slow. Carp are not air breathers, so one can infer that the carp swim bladder works mainly for buoyancy. That is an inference from the general framework, since Pelster (2021) does not discuss carp specifically.

The carp's swim bladder also helps it hear. The Weberian apparatus of the Otophysa is a chain of small bones that carries vibrations from the front wall of the swim bladder to the inner ear, boosting hearing sensitivity (Ladich & Schulz-Mirbach, 2016). In goldfish (*Carassius auratus*, also in the carp family), removing the tripus, the largest bone in the chain, reduced hearing sensitivity by 7 dB at 100 Hz up to 33 dB at 2 kHz, and the fish could no longer hear frequencies above 2 kHz (Ladich & Wysocki, 2003, as cited in Ladich & Schulz-Mirbach, 2016).

### 4.4. Scales, pin bones, and the "more evolved" question

Carp have cycloid scales with a smooth rear edge. Tilapia have ctenoid scales whose rear edge carries tiny spines, so they feel rough when you run a finger from tail to head. Ctenoid scales occur in many spiny-finned fish groups, but scale types are not distributed across bony fishes along a clean boundary. Here, then, scales serve only to tell the two species apart, not as a classification marker.

Pin bones (intermuscular bones) are small rod- or fork-shaped bones embedded in the connective tissue between muscle segments, not attached to the spine. Patterson and Johnson's (1995) monograph on the intermuscular bones and ligaments of teleosts shows that pin bones are numerous in the carp family and reduced or lost in many spiny-finned groups. In farmed cyprinids, pin bones make processing and eating harder, so their development is being studied with breeding in mind (Nie et al., 2020).

```mermaid
flowchart TB
    T["Teleostei: true bony fishes"] --> CL["Clupeocephala"]
    CL --> O["Otomorpha › Ostariophysi"]
    CL --> E["Euteleosteomorpha"]
    O --> OT["Otophysa<br/>Weberian apparatus"]
    OT --> CY["Cypriniformes › Cyprinidae: carp<br/>pharyngeal teeth, stomach lost"]
    E --> AC["Acanthopterygii<br/>fin spines, few pin bones"]
    AC --> PE["Percomorphaceae › Ovalentaria"]
    PE --> CI["Cichliformes › Cichlidae: tilapia<br/>specialized pharyngeal jaws"]
```

**Figure 4.** Simplified phylogeny placing carp and tilapia, after Betancur-R et al. (2017) and Near et al. (2012); trait labels follow the sources in Sections 4.2–4.4. Intermediate ranks are omitted.

Read off the tree, tilapia carry traits common in spiny-finned fishes, such as fin spines and few pin bones (Patterson & Johnson, 1995), plus the cichlids' own pharyngeal jaws (Liem, 1973). A closed swim bladder is also common in spiny-finned fishes, but the sources cited here do not classify it as a derived trait of that branch, so treat that as an inference. Carp keep some more ancestral states, such as a swim bladder with a duct to the esophagus. They also have derived traits of their own that tilapia lack: the Weberian apparatus, pharyngeal teeth in place of jaw teeth, and loss of the stomach along with the stomach genes.

### 4.5. Where gill epithelium comes from, and how the heart is built

An older hypothesis held that the gills of jawed fishes develop from ectoderm while those of jawless fishes develop from endoderm, meaning the two kinds of gills evolved separately. Gillis and Tidswell (2017) used cell lineage tracing in the little skate (*Leucoraja erinacea*), a cartilaginous fish, and found that gill epithelium is endodermal in origin, supporting the idea that all vertebrate gills share a single origin. In bony fishes, this origin has not been tested directly by lineage tracing; the conclusion currently rests on cartilaginous fishes (Gillis & Tidswell, 2017).

The outflow tract of the teleost heart is mostly the bulbus arteriosus, which is thick-walled, elastic, and not made of cardiac muscle (Icardo, 2012). It stretches to take in blood when the ventricle contracts, then keeps pushing blood toward the gills. For a long time, modern teleosts were thought to have lost the conus arteriosus, the muscular part of the outflow tract. Icardo (2006) examined 28 teleost species from 19 families and 10 orders and found a conus in every one, either as a short segment of cardiac muscle or as a muscular ring between the ventricle and the bulbus, supporting the outflow valves. In primitive fish groups, the outflow tract has two parts: a conus arteriosus close to the ventricle and a bulbus arteriosus further out (Icardo, 2006). Cartilaginous fishes are the familiar example, with a muscular conus as the prominent part of the outflow tract.

## 5. Conclusion

The two fish on the tray can't be ranked as lower and higher. Each is a combination of traits from two distant branches of the true bony fishes: Otophysa/Cypriniformes and Acanthopterygii/Cichliformes.

**Table 2.** Five questions and what the literature says

| Question | Answer | Confidence |
| --- | --- | --- |
| Does gut length match diet? | In direction, yes: tilapia eat algae and detritus; carp are bottom-feeding omnivores. RGL is only a rough estimate | Direction: high. Magnitude: needs measuring |
| What is the swollen section behind the carp's esophagus? | A widened anterior intestine, not a stomach; the teeth are on the pharyngeal bones | High |
| How do the two swim bladder types differ? | Carp are physostome; tilapia are physoclist, filled by a gas gland and rete | High for the general types |
| Scales, pin bones, closed swim bladder? | Few pin bones are common in spiny-finned fishes; the closed bladder is an inference; carp have derived traits of their own | High for pin bones; scales are descriptive only |
| Gill origin, heart structure? | Endodermal gills (shown in cartilaginous fish); a four-segment heart with a bulbus and a small conus | Gills: moderate for bony fish. Heart: high |

The article has three limitations. The literature cited has no RGL values measured under the same conditions for both species. The physiology sources in Section 4.1 worked on *O. niloticus* and *O. mossambicus*, while market tilapia are often of unknown species. The tilapia's closed swim bladder is described from the general spiny-finned pattern. A good next step is to measure RGL following Section 2.2 with at least five fish per species, and to dissect a carnivore such as snakehead (*Channa*) to get a third point on the diet axis. The next article in the series moves onto land with [the anatomy of the rice-field frog](/en/blog/giai-phau-ech-dong/), whose heart has three chambers and two circulatory loops; further on come the stomach and cecum of [the lab rat](/en/blog/giai-phau-chuot-bach/).

## Frequently asked questions

**Do carp have a stomach?** No. The family Cyprinidae is the textbook stomachless group (Wilson & Castro, 2010); the swollen section behind the esophagus is the front of the intestine, where most amino acids are absorbed (Dabrowski, 1986).

**Why do carp have so many pin bones?** The carp lineage keeps many intermuscular bones, while many spiny-finned groups such as tilapia have reduced them (Patterson & Johnson, 1995; Nie et al., 2020).

**How many chambers does a fish heart have?** It is usually called two-chambered (one atrium, one ventricle), but a fuller description is four segments: sinus venosus, atrium, ventricle, and bulbus arteriosus, plus a small conus (Icardo, 2006, 2012). The heart holds only O₂-poor blood.

**Are tilapia more evolved than carp?** That's not a good way to put it. The two species belong to distant branches (Betancur-R et al., 2017). Tilapia have traits common in spiny-finned fishes, such as fin spines and few pin bones (Patterson & Johnson, 1995), while carp have derived traits of their own, such as the Weberian apparatus and pharyngeal teeth.

## References

Berenbrink, M., Koldkjær, P., Kepp, O., & Cossins, A. R. (2005). Evolution of oxygen secretion in fishes and the emergence of a complex physiological system. *Science, 307*(5716), 1752–1757. https://doi.org/10.1126/science.1107793

Betancur-R, R., Wiley, E. O., Arratia, G., Acero, A., Bailly, N., Miya, M., Lecointre, G., & Ortí, G. (2017). Phylogenetic classification of bony fishes. *BMC Evolutionary Biology, 17*(1), Article 162. https://doi.org/10.1186/s12862-017-0958-3

Bowen, S. H. (1976). Mechanism for digestion of detrital bacteria by the cichlid fish *Sarotherodon mossambicus* (Peters). *Nature, 260*(5547), 137–138. https://doi.org/10.1038/260137a0

Castro, L. F. C., Gonçalves, O., Mazan, S., Tay, B.-H., Venkatesh, B., & Wilson, J. M. (2014). Recurrent gene loss correlates with the evolution of stomach phenotypes in gnathostome history. *Proceedings of the Royal Society B: Biological Sciences, 281*(1775), Article 20132669. https://doi.org/10.1098/rspb.2013.2669

Dabrowski, K. (1986). Protein digestion and amino acid absorption along the intestine of the common carp (*Cyprinus carpio* L.), a stomachless fish: An in vivo study. *Reproduction Nutrition Développement, 26*(3), 755–768. https://doi.org/10.1051/rnd:19860501

Duque-Correa, M. J., Clements, K. D., Meloro, C., Ronco, F., Boila, A., Indermaur, A., Salzburger, W., & Clauss, M. (2024). Diet and habitat as determinants of intestine length in fishes. *Reviews in Fish Biology and Fisheries, 34*(3), 1017–1034. https://doi.org/10.1007/s11160-024-09853-3

García-Berthou, E. (2001). Size- and depth-dependent variation in habitat and diet of the common carp (*Cyprinus carpio*). *Aquatic Sciences, 63*(4), 466–476. https://doi.org/10.1007/s00027-001-8045-6

Gillis, J. A., & Tidswell, O. R. A. (2017). The origin of vertebrate gills. *Current Biology, 27*(5), 729–732. https://doi.org/10.1016/j.cub.2017.01.022

Icardo, J. M. (2006). Conus arteriosus of the teleost heart: Dismissed, but not missed. *The Anatomical Record Part A: Discoveries in Molecular, Cellular, and Evolutionary Biology, 288*(8), 900–908. https://doi.org/10.1002/ar.a.20361

Icardo, J. M. (2012). The teleost heart: A morphological approach. In D. Sedmera & T. Wang (Eds.), *Ontogeny and phylogeny of the vertebrate heart* (pp. 35–53). Springer. https://doi.org/10.1007/978-1-4614-3387-3_2

Karachle, P. K., & Stergiou, K. I. (2010). Intestine morphometrics of fishes: A compilation and analysis of bibliographic data. *Acta Ichthyologica et Piscatoria, 40*(1), 45–54. https://doi.org/10.3750/AIP2010.40.1.06

Kramer, D. L., & Bryant, M. J. (1995). Intestine length in the fishes of a tropical stream: 2. Relationships to diet — the long and short of a convoluted issue. *Environmental Biology of Fishes, 42*(2), 129–141. https://doi.org/10.1007/BF00001991

Ladich, F., & Schulz-Mirbach, T. (2016). Diversity in fish auditory systems: One of the riddles of sensory biology. *Frontiers in Ecology and Evolution, 4*, Article 28. https://doi.org/10.3389/fevo.2016.00028

Liem, K. F. (1973). Evolutionary strategies and morphological innovations: Cichlid pharyngeal jaws. *Systematic Zoology, 22*(4), 425–441. https://doi.org/10.2307/2412950

Liu, Y., Li, X., Li, Y., Li, J., & Zhu, S. (2022). Gut microbiomes of cyprinid fish exhibit host-species symbiosis along gut trait and diet. *Frontiers in Microbiology, 13*, Article 936601. https://doi.org/10.3389/fmicb.2022.936601

Moriarty, D. J. W. (1973). The physiology of digestion of blue-green algae in the cichlid fish, *Tilapia nilotica*. *Journal of Zoology, 171*(1), 25–39. https://doi.org/10.1111/j.1469-7998.1973.tb07514.x

Near, T. J., Eytan, R. I., Dornburg, A., Kuhn, K. L., Moore, J. A., Davis, M. P., Wainwright, P. C., Friedman, M., & Smith, W. L. (2012). Resolution of ray-finned fish phylogeny and timing of diversification. *Proceedings of the National Academy of Sciences, 109*(34), 13698–13703. https://doi.org/10.1073/pnas.1206625109

Nie, C.-H., Hilsdorf, A. W. S., Wan, S.-M., & Gao, Z.-X. (2020). Understanding the development of intermuscular bones in teleost: Status and future directions for aquaculture. *Reviews in Aquaculture, 12*(2), 759–772. https://doi.org/10.1111/raq.12348

Pasco-Viel, E., Charles, C., Chevret, P., Semon, M., Tafforeau, P., Viriot, L., & Laudet, V. (2010). Evolutionary trends of the pharyngeal dentition in Cypriniformes (Actinopterygii: Ostariophysi). *PLoS ONE, 5*(6), Article e11293. https://doi.org/10.1371/journal.pone.0011293

Patterson, C., & Johnson, G. D. (1995). The intermuscular bones and ligaments of teleostean fishes. *Smithsonian Contributions to Zoology, 559*, 1–83. https://doi.org/10.5479/si.00810282.559

Pelster, B. (2021). Using the swimbladder as a respiratory organ and/or a buoyancy structure—Benefits and consequences. *Journal of Experimental Zoology Part A: Ecological and Integrative Physiology, 335*(9–10), 831–842. https://doi.org/10.1002/jez.2460

Reifel, C. W., & Travill, A. A. (1978). Gross morphology of the alimentary canal in 10 teleostean species. *Anatomischer Anzeiger, 144*(5), 441–449. https://pubmed.ncbi.nlm.nih.gov/747221/

Smith, B. J., Smith, S. A., Tengjaroenkul, B., & Lawrence, T. A. (2000). Gross morphology and topography of the adult intestinal tract of the tilapian fish, *Oreochromis niloticus* L. *Cells Tissues Organs, 166*(3), 294–303. https://doi.org/10.1159/000016743

Weber, M. J., & Brown, M. L. (2009). Effects of common carp on aquatic ecosystems 80 years after "Carp as a Dominant": Ecological insights for fisheries management. *Reviews in Fisheries Science, 17*(4), 524–537. https://doi.org/10.1080/10641260903189243

Wilson, J. M., & Castro, L. F. C. (2010). Morphological diversity of the gastrointestinal tract in fishes. In M. Grosell, A. P. Farrell, & C. J. Brauner (Eds.), *Fish physiology: Vol. 30. The multifunctional gut of fish* (pp. 1–55). Academic Press. https://doi.org/10.1016/S1546-5098(10)03001-3

Zihler, F. (1981). Gross morphology and configuration of digestive tracts of Cichlidae (Teleostei, Perciformes): Phylogenetic and functional significance. *Netherlands Journal of Zoology, 32*(4), 544–571. https://doi.org/10.1163/002829682X00210
