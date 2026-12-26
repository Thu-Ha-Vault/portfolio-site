---
title: 'Biological Communities: Keystone Species, Food Webs, and Succession Explained'
type: article
tags:
  - article
  - biology
  - ecology
  - community-ecology
  - ecological-succession
section: Sinh học
folder: Sinh học / Kiến thức chung / F - Sinh thái học
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Sinh học/BV - 20 - Quần xã sinh vật
  (EN).md
url: /en/blog/quan-xa-sinh-vat/
topic: biology
updated: '2026-12-16'
date: '2026-12-07'
status: draft
order: 20
lang: en
translationUrl: /blog/quan-xa-sinh-vat/
translationTitle: 'Quần xã sinh vật: loài chủ chốt, lưới thức ăn và diễn thế qua bằng chứng'
description: >-
  How dominant and keystone species differ, how to measure food-web complexity,
  and the three mechanisms of succession, with classic experiments and Python.
isIndex: false
---
A biological community is a set of populations of different species living in the same place at the same time, bound together into a unified and fairly stable whole (Mai Sỹ Tuấn & Cù Huy Quảng, n.d.). The topic has three main parts, species roles, food webs, and succession, and in each one you have to say what you are measuring. A keystone species is identified by its effect, not its numbers: it is a species whose impact is large, and disproportionately large relative to its abundance (Power et al., 1996). Tropical food webs hold more species, yet across 196 food webs, latitude did not change web structure in estuarine, marine, or terrestrial systems (Cirtwill et al., 2015). Of the three mechanisms of succession, inhibition had the most supporting evidence (Connell & Slatyer, 1977). This article is written for advanced high school biology students, first-year undergraduates, and high school teachers, and it includes Python code for computing food-web metrics.

<div class="callout callout-note">
<p class="callout-title">Quick summary</p>

- A **dominant species** is abundant and has large biomass; a **keystone species** has a large effect relative to its abundance, and it can usually be identified only by a removal experiment.
- A predator can *increase* the number of species below it: remove sea stars from a rocky shore and the community loses species (Paine, 1966).
- "Food webs are more complex in the tropics" holds if you mean more species. It does not hold consistently if you mean network structure.
- Succession is driven by more than competition: there are three mechanisms, facilitation, tolerance, and inhibition, and the "climax" is a model concept.

</div>

## 1. What a biological community is

A mangrove forest has mangrove trees such as *Rhizophora* and *Kandelia*, crabs that eat fallen leaves, birds that feed at low tide, and bacteria that break down detritus. Calling the whole assemblage a community means treating these populations as one unit with its own structure. The Vietnamese specialized high school biology text, written for the country's gifted-school track, describes a community by three groups of traits: species composition, the spatial distribution of species, and the relationships among species (Mai Sỹ Tuấn & Cù Huy Quảng, n.d.).

```mermaid
flowchart TB
    A["Biological community"] --> B["Species composition and species roles (section 2)"]
    A --> C["Interactions between species (section 3)"]
    C --> D["Food webs (section 4)"]
    B --> E["Ecological succession (section 5)"]
    D --> E
```

The thread running through these sections is an experiment on a Pacific rocky intertidal shore: Robert Paine removed the sea star *Pisaster* from a stretch of shore. Intuition says that removing a predator should leave a richer community. The result went the other way. The system lost diversity, because nothing was left to stop one species from monopolizing space to attach to (Paine, 1966). A one-line definition of "biological control in nature" or "species role" cannot explain that result.

## 2. Species composition and the role of each species

### 2.1. Species richness and diversity

Species composition covers both the number of species and the number of individuals of each. The number of species on its own is species richness. Diversity in the narrow sense also takes evenness into account. Take two communities with 10 species each. In one, the species are roughly equally abundant; in the other, a single species makes up almost all the individuals. The first community is more diverse (Magurran, 2004). You will need this distinction in section 6.

### 2.2. Dominant, characteristic, and keystone species

A dominant species is abundant, has large biomass, or is highly active, and it sets the overall look of the community (Mai Sỹ Tuấn & Cù Huy Quảng, n.d.). A characteristic species occurs only in one community, or is far more abundant there than in other communities.

A keystone species is something else. The Vietnamese specialized high school text describes it as a species that controls other species, usually a carnivore at the top of a food chain (Mai Sỹ Tuấn & Cù Huy Quảng, n.d.). That description fits the original example: Paine (1969) introduced the keystone concept to describe a predator that keeps a dominant species in check. In 1996, ten ecologists, Paine among them, proposed a broader definition: a keystone species is one whose impact on its community or ecosystem is large, and disproportionately large relative to its abundance (Power et al., 1996). What makes a species keystone is the *ratio* of impact to abundance, not its position in the food chain. A dominant species also has a large impact, but that impact is in proportion to its mass. A keystone species is scarce yet influential.

In practice, this means you rarely spot a keystone species by counting. The most direct approach is to remove the species, or to compare sites with and without it, and then measure how the community changes, as Paine did. A common mistake is to call the most abundant species the keystone. The most abundant species is only a candidate for the dominant role.

| Role | Criterion | How to identify it in the field | Example |
| --- | --- | --- | --- |
| Dominant species | Abundant, large biomass, highly active | Count individuals, weigh biomass, measure cover | Trees forming the canopy layer of a forest |
| Characteristic species | Found only in one community, or far more abundant there | Compare species lists across communities | Mangrove species in coastal forest |
| Keystone species | Disproportionately large impact relative to abundance | Removal experiments, comparing sites with and without the species | The sea star *Pisaster* on a rocky shore (Paine, 1966) |

*Table 1. Three species roles and how to measure them. The examples in the first two rows are illustrative.*

### 2.3. Distribution in space

Vertically, a tropical rainforest is layered according to the light needs of its plants. Horizontally, organisms change with climate and resources, and in the sea the coastal zone is more diverse than the open ocean (Mai Sỹ Tuấn & Cù Huy Quảng, n.d.). This kind of distribution reduces competition among species.

### 2.4. Does more diversity mean more stability?

"The more diverse a community, the more stable it is" sounds familiar, but it has been debated for decades. May's (1972) model showed that a large, randomly connected system stays stable only up to a certain connectance threshold and becomes unstable beyond it: more complex is not automatically more stable. On the other side, Tilman and Downing's (1994) grassland experiment found that plots with more plant species held up their productivity better and recovered more fully after a major drought. McCann (2000) brought the two lines of work together and argued that losing diversity may speed up the simplification of communities. The safe way to put it is that diversity is *often* linked to stability at the community level, depending on how "stability" is defined (stability of each species' population, or stability of total biomass).

## 3. Interactions between species and natural population control

### 3.1. Six types of interaction

Interactions between two species are usually written as a pair of signs: (+) beneficial, (−) harmful, (0) no effect.

| Interaction | Signs | Term | Characteristics |
| --- | --- | --- | --- |
| Obligate mutualism | +/+ | obligate mutualism | Both species benefit and depend on each other |
| Facultative mutualism | +/+ | facultative mutualism | Both species benefit but can live apart |
| Commensalism | +/0 | commensalism | One species benefits, the other is unaffected |
| Parasitism; predation and herbivory | +/− | parasitism; predation, herbivory | One species uses the other as a resource |
| Amensalism | 0/− | amensalism | One species incidentally harms another |
| Competition | −/− | competition | Both species are harmed when they share a resource |

*Table 2. Types of interaction between two species.*

Vietnamese high school biology treats these two +/+ types as separate categories, often translated as "symbiosis" and "cooperation," and tells them apart by asking whether the two species can live apart. The international literature groups both under mutualism, an interaction that benefits both species, and adds two adjectives for the degree of dependence: obligate and facultative (Boucher et al., 1982).

### 3.2. The signs can change with context

The red-billed oxpecker picking ticks off the backs of antelope and cattle is a familiar example of a mutually beneficial relationship. An experiment on cattle in Zimbabwe found something different: keeping the birds away did not change the number of adult ticks on the cattle, and the birds made wounds slower to heal by pecking at them (Weeks, 2000). In that setting at least, the relationship looks closer to parasitism than to mutualism. A +/− sign describes an interaction under specific conditions; it is not a fixed label for a pair of species.

Amensalism also needs to be split into two layers. Amensalism is a *type* of interaction (0/−). Allelopathy is a chemical *mechanism*, in which a plant releases compounds that inhibit other species. Callaway and Aschehoug (2000) showed that the invasive plant *Centaurea diffusa* harmed North American grasses much more than it harmed related grasses from its native range, and they attributed the effect to root exudates and to how those exudates affect competition for resources. In nature, allelopathy is rarely separable from competition. A familiar textbook example is a dinoflagellate bloom killing fish and shrimp (Mai Sỹ Tuấn & Cù Huy Quảng, n.d.).

### 3.3. Natural population control and trophic cascades

Natural population control (the Vietnamese curriculum's *khống chế sinh học*) is the phenomenon in which the size of one species' population is held at a certain level by supporting or antagonistic interactions among species in the community. It differs from biological control, a method in which people use natural enemies to suppress pests (Mai Sỹ Tuấn & Cù Huy Quảng, n.d.).

Paine's (1966) experiment showed that natural population control can shape a whole community, because the predator stops one species from monopolizing a limited resource. Along the North Pacific coast, sea otters control populations of plant-eating invertebrates; where the otters are gone, large kelp beds are destroyed (Estes & Palmisano, 1974). Hairston, Smith, and Slobodkin (1960) had argued that herbivores are seldom limited by food and are usually limited by predators, which is why plants are not eaten down. An effect that runs from the top down through several levels like this is called a trophic cascade. The dashed arrows in the diagram show what happens when the predator is lost.

```mermaid
flowchart TB
    A["Predator (sea otter)"] -- "eats, keeps numbers low" --> B["Plant-eating invertebrates"]
    B -- "grazing pressure drops" --> C["Kelp beds thrive"]
    D["Predator lost"] -.-> E["Plant-eaters increase"]
    E -.-> F["Kelp beds destroyed"]
```

## 4. Food chains, food webs, and trophic levels

### 4.1. Two kinds of chain and trophic levels

Food chains come in two kinds: those that start with a producer (grass → grasshopper → frog) and those that start with organic detritus (fallen leaves → earthworm → chicken). Lindeman (1942) laid the groundwork for viewing communities through trophic levels and the flow of energy between them. Producers are trophic level 1, and primary consumers are trophic level 2. In general, the trophic level equals the consumer order plus 1.

In a food web, a species that eats several kinds of prey sits on several levels. A snake that eats a mouse (level 2) is at level 3; when it eats a frog (level 3), it is at level 4. Modern ecology handles this with the prey-averaged trophic level: a species' level is 1 plus the average level of its prey, so it can be a fraction such as 3.75.

<div class="callout callout-warning">
<p class="callout-title">A common mistake when counting levels</p>

Trophic level and consumer order differ by 1: a grasshopper is a primary consumer but sits at trophic level 2. Decomposers are not given a separate level in standard high school food-chain diagrams. For a species that eats several kinds of prey, say which chain you are counting along.

</div>

![An illustrated terrestrial food web and its trophic levels](/vault-assets/bv-20-quan-xa-sinh-vat-3-en-55d1dacd.svg)

*An illustrated terrestrial food web and its trophic levels.*

### 4.2. What "complex" is measured by

"Complex" can refer to at least five quantities: the number of species S, the number of feeding links L, links per species L/S, connectance C = L/S² (the fraction of possible links that actually occur), and chain length. Dunne, Williams, and Martinez (2002) used connectance as their measure of complexity when they analyzed 16 food webs with 25 to 172 nodes. The code below computes these quantities for an illustrative 6-species web (hypothetical data).

```python
import numpy as np
import pandas as pd

# Illustrative 6-species food web (hypothetical data, not field measurements)
links = pd.DataFrame({
    "consumer": ["Grasshopper", "Mouse", "Mouse", "Frog", "Snake", "Snake", "Owl", "Owl"],
    "resource": ["Grass", "Grass", "Grasshopper", "Grasshopper", "Frog", "Mouse", "Mouse", "Snake"],
})
species = ["Grass", "Grasshopper", "Mouse", "Frog", "Snake", "Owl"]

S = len(species)              # number of species (nodes)
L = len(links)                # number of feeding links
print(f"S = {S}, L = {L}, L/S = {L/S:.2f}, C = L/S² = {L/S**2:.3f}")

# Prey-averaged trophic level: TL_i = 1 + mean TL of the prey of i
idx = {s: i for i, s in enumerate(species)}
A = np.zeros((S, S))
for _, r in links.iterrows():
    A[idx[r.consumer], idx[r.resource]] = 1
n_prey = A.sum(axis=1, keepdims=True)
P = np.divide(A, n_prey, out=np.zeros_like(A), where=n_prey > 0)
TL = np.linalg.solve(np.eye(S) - P, np.ones(S))
print(pd.Series(TL.round(2), index=species).to_string())
```

Output: S = 6, L = 8, L/S = 1.33, C = 0.222; the trophic levels are 1, 2, 2.5, 3, 3.75, and 4.12 for grass, grasshopper, mouse, frog, snake, and owl. The mouse eats both grass and grasshoppers, so it sits between levels 2 and 3. Some studies use a different denominator for connectance, so check the formula before comparing numbers.

![Illustrative 6-species food web](/vault-assets/bv-20-quan-xa-sinh-vat-1-en-e9b60e10.webp)

*Figure 1. Illustrative 6-species food web; the vertical axis is the prey-averaged trophic level. Hypothetical data.*

### 4.3. Are food webs more complex at low latitudes?

Whether "food webs grow more complex from high to low latitudes" is true depends on what "complex" means.

If it means number of species, the claim is strongly supported. A meta-analysis of nearly 600 gradients found that diversity declining away from the equator is a very general pattern, clearer at regional scales and at higher trophic levels (Hillebrand, 2004). If it means interaction strength, most of the evidence also agrees: biotic interactions such as herbivory and predation on insects tend to matter more in the tropics (Schemske et al., 2009). An experiment with dummy caterpillars along a gradient spanning 11,660 km across six continents found that predation risk rose toward the equator and at lower elevations, driven by predatory arthropods rather than birds or mammals (Roslin et al., 2017).

At the local scale, the story is quite different. Paine (1966) himself, comparing rocky shores from 10° to 49° N, found no relationship between latitude and diversity at the scale of a single shore. He explained local diversity by the number of predators and how effective they were.

If it means network structure, the picture is inconsistent. Across 196 food webs, latitude did not affect the relationship between species number and linkage metrics in estuarine, marine, or terrestrial webs; it did so only in freshwater webs (Cirtwill et al., 2015). A review by Baiser and colleagues (2019) found weak evidence in either direction for chain length versus latitude, while generality (diet breadth) and link density actually increased at high latitudes.

| Meaning of "complex" | Evidence | Verdict |
| --- | --- | --- |
| Number of species | Nearly 600 gradients (Hillebrand, 2004) | Strongly supported |
| Interaction strength | Schemske et al. (2009); Roslin et al. (2017) | Mostly supported |
| Structural metrics scaled by species number | Cirtwill et al. (2015); Baiser et al. (2019) | Inconsistent |

*Table 3. The claim "food webs are more complex at low latitudes" under three meanings.*

A fuller statement: low-latitude communities usually have more species and more interactions, so their food webs are *larger*, but structural metrics scaled by species number do not rise consistently toward the equator. For the claim that food webs grow "more complex from the open sea toward the coast," the available source speaks to higher diversity on the coast than offshore (Mai Sỹ Tuấn & Cù Huy Quảng, n.d.). No synthesis yet compares web structure directly between the two zones.

## 5. Ecological succession

### 5.1. Definition, primary and secondary succession

Ecological succession is the sequential change of a community through a series of stages, matched by changes in the environment (Mai Sỹ Tuấn & Cù Huy Quảng, n.d.). Primary succession starts in an environment with no living organisms, such as bare rock after a volcanic eruption: lichens, mosses, grasses, shrubs, and then trees replace one another in turn. Secondary succession starts where an earlier community was destroyed, such as forest after fire or abandoned swidden fields, so soil and a seed supply are already present. The Vietnamese specialized high school text holds that secondary succession mostly leads to a stable but less diverse community, called a disclimax; read this as one view, not a rule.

![An illustration of primary and secondary succession](/vault-assets/bv-20-quan-xa-sinh-vat-4-en-5f5bf3c4.svg)

*An illustration of primary and secondary succession.*

### 5.2. Climax: a real state or a model?

The climax concept is tied to Clements (1916), who compared succession to the development of an organism, moving toward a final community determined by regional climate. The image of the community as a "superorganism" was mostly developed by ecologists after him. Gleason (1926) countered with the individualistic concept: each species is distributed according to its own needs, and a community is the overlap of many distributions. Whittaker (1953) proposed seeing the climax as a population and a pattern that changes continuously along environmental gradients. The most useful reading today treats the climax as a model concept for predicting trends, not a fixed end state.

### 5.3. Three mechanisms of species replacement

Connell and Slatyer (1977) proposed three models for the question of which species replaces which, and why.

| Model | Mechanism | Strength of evidence in 1977 |
| --- | --- | --- |
| Facilitation | Early species "prepare the ground" for later ones; later species can enter only once conditions have changed | Mainly in some primary successions and in heterotrophic succession |
| Tolerance | Later species tolerate lower resource levels and can grow while earlier species are still present | Little evidence |
| Inhibition | Early arrivals hold space and keep later species out until they die or are damaged | The most evidence |

*Table 4. Connell and Slatyer's (1977) three models of succession.*

Inhibition is close to the idea that "competition drives succession." Facilitation, by contrast, is a supporting interaction: pioneer species improve the soil, cast shade, and hold moisture for the species that come after. Bruno, Stachowicz, and Bertness (2003) argued that facilitation should be brought into mainstream ecological theory. The internal drivers of succession therefore include both competition and facilitation between species. Odum (1969) also saw succession as a combination of many processes, some of which cancel each other out, and noted that very few hypotheses about it had been tested experimentally. A recent synthesis adds historical contingency, disturbance intensity, dispersal limitation, species functional traits, and belowground communities (Chang & Turner, 2019).

### 5.4. Application: assisted natural regeneration

Assisted natural regeneration (ANR) speeds up natural succession rather than replacing it, by removing barriers such as degraded soil, competition from weeds, and repeated disturbance from fire, grazing, and logging (Shono et al., 2007). Weeds crowding out tree seedlings are inhibition; pioneer trees shading shade-tolerant timber species are facilitation. For more on these barriers and on folding ANR into conservation, see [barriers to natural regeneration](/en/blog/biophysical-barriers-and-enabling-factors-for-assisted-natural-regeneration/) and [ANR in ecosystem restoration](/en/blog/integrating-anr-with-ecosystem-restoration-and-biodiversity-conservation/).

## 6. A worked case: what the Cát Bà National Park species list can tell you

Cát Bà National Park (Hải Phòng, northern Vietnam) has a checklist of 357 terrestrial vertebrate species in 4 classes and 1,595 vascular plant species in 5 divisions. The checklist was compiled in a 2023 field-course report (Nhóm 4 – K66 Sinh học, 2023); it is secondary data, not field counts.

![Species composition of Cát Bà National Park by class (animals) and division (plants)](/vault-assets/bv-20-quan-xa-sinh-vat-2-en-95d842bd.webp)

*Figure 2. Species composition of Cát Bà National Park by class (animals) and division (plants). Secondary data, compiled in 2023.*

From the checklist, you can describe species composition: birds account for 209 of the 357 animal species, and flowering plants (Magnoliophyta) for 1,501 of the 1,595 plant species; 16 of the 63 mammal species (25.4%) are threatened. But a checklist records only whether a species is present.

| Question about the community | Can the checklist answer it? | Why |
| --- | --- | --- |
| Species richness, composition by group | Yes | Species counts by class and division are available |
| Dominant species | No | No counts of individuals or biomass |
| Margalef and Shannon indices, evenness | No | No counts of individuals per plot |
| Empirical food web | No | No observations of who eats whom |
| Succession | No | No time series |

*Table 5. What a species checklist can say about community structure.*

Measurements in the Phù Long mangrove forest on July 1, 2023, gave a pH of 5.8, indicating slightly acidic substrate (see [sample plots at Phù Long](/en/blog/co-so-sinh-thai-hoc-o-tieu-chuan-va-chi-so-da-dang/)). A follow-up survey should record the number of individuals of each species in every plot, measure stem diameters, note feeding observations (crabs eating leaves, birds eating crabs), and record the unit of every measurement.

## 7. Conclusion

The standard textbook concepts about communities are a good framework for learning. When you meet a claim like "this species is a keystone" or "the food web here is more complex," ask two questions: measured by which metric, and shown by which experiment? For species roles, the metric is impact relative to abundance. For food webs, it is S, L/S, or C. For succession, it is which mechanism of species replacement is at work, and the climax is only a model. The next article in the series, on energy flow and nutrient cycling, is [Ecosystems and the biosphere](/en/blog/he-sinh-thai-va-sinh-quyen/).

## Frequently asked questions

**Is a keystone species always a carnivore?** No. The original example was a predator, but the modern definition rests on an impact that is disproportionately large relative to abundance, not on position in the food chain (Power et al., 1996).

**How is a dominant species different from a keystone species?** A dominant species is identified by counting and weighing. A keystone species is identified by its impact relative to its abundance, which usually shows only when it is removed (Paine, 1966; Power et al., 1996).

**How is natural population control different from biological control?** Natural population control is something that happens on its own within a community. Biological control is a method in which people use natural enemies to suppress pests (Mai Sỹ Tuấn & Cù Huy Quảng, n.d.).

**Does secondary succession always return to the original community?** Not necessarily. The outcome depends on the level of disturbance, the seed supply, and barriers such as weeds and fire (Chang & Turner, 2019; Shono et al., 2007).

## References

Baiser, B., Gravel, D., Cirtwill, A. R., Dunne, J. A., Fahimipour, A. K., Gilarranz, L. J., Grochow, J. A., Li, D., Martinez, N. D., McGrew, A., Poisot, T., Romanuk, T. N., Stouffer, D. B., Trotta, L. B., Valdovinos, F. S., Williams, R. J., Wood, S. A., & Yeakel, J. D. (2019). Ecogeographical rules and the macroecology of food webs. *Global Ecology and Biogeography, 28*(9), 1204–1218. https://doi.org/10.1111/geb.12925

Boucher, D. H., James, S., & Keeler, K. H. (1982). The ecology of mutualism. *Annual Review of Ecology and Systematics, 13*, 315–347. https://doi.org/10.1146/annurev.es.13.110182.001531

Bruno, J. F., Stachowicz, J. J., & Bertness, M. D. (2003). Inclusion of facilitation into ecological theory. *Trends in Ecology & Evolution, 18*(3), 119–125. https://doi.org/10.1016/S0169-5347(02)00045-9

Callaway, R. M., & Aschehoug, E. T. (2000). Invasive plants versus their new and old neighbors: A mechanism for exotic invasion. *Science, 290*(5491), 521–523. https://doi.org/10.1126/science.290.5491.521

Chang, C. C., & Turner, B. L. (2019). Ecological succession in a changing world. *Journal of Ecology, 107*(2), 503–509. https://doi.org/10.1111/1365-2745.13132

Cirtwill, A. R., Stouffer, D. B., & Romanuk, T. N. (2015). Latitudinal gradients in biotic niche breadth vary across ecosystem types. *Proceedings of the Royal Society B: Biological Sciences, 282*(1819), 20151589. https://doi.org/10.1098/rspb.2015.1589

Clements, F. E. (1916). *Plant succession: An analysis of the development of vegetation* (Publication No. 242). Carnegie Institution of Washington. https://doi.org/10.5962/bhl.title.56234

Connell, J. H., & Slatyer, R. O. (1977). Mechanisms of succession in natural communities and their role in community stability and organization. *The American Naturalist, 111*(982), 1119–1144. https://doi.org/10.1086/283241

Dunne, J. A., Williams, R. J., & Martinez, N. D. (2002). Food-web structure and network theory: The role of connectance and size. *Proceedings of the National Academy of Sciences, 99*(20), 12917–12922. https://doi.org/10.1073/pnas.192407699

Estes, J. A., & Palmisano, J. F. (1974). Sea otters: Their role in structuring nearshore communities. *Science, 185*(4156), 1058–1060. https://doi.org/10.1126/science.185.4156.1058

Gleason, H. A. (1926). The individualistic concept of the plant association. *Bulletin of the Torrey Botanical Club, 53*(1), 7–26. https://doi.org/10.2307/2479933

Hairston, N. G., Smith, F. E., & Slobodkin, L. B. (1960). Community structure, population control, and competition. *The American Naturalist, 94*(879), 421–425. https://doi.org/10.1086/282146

Hillebrand, H. (2004). On the generality of the latitudinal diversity gradient. *The American Naturalist, 163*(2), 192–211. https://doi.org/10.1086/381004

Lindeman, R. L. (1942). The trophic-dynamic aspect of ecology. *Ecology, 23*(4), 399–417. https://doi.org/10.2307/1930126

Magurran, A. E. (2004). *Measuring biological diversity*. Blackwell Publishing. https://openlibrary.org/isbn/9780632056330

Mai Sỹ Tuấn (Chủ biên), & Cù Huy Quảng. (n.d.). *Tài liệu chuyên Sinh học Trung học phổ thông: Sinh thái học* [Specialized high school biology: Ecology] (tái bản lần thứ năm). Nhà xuất bản Giáo dục Việt Nam.

May, R. M. (1972). Will a large complex system be stable? *Nature, 238*(5364), 413–414. https://doi.org/10.1038/238413a0

McCann, K. S. (2000). The diversity–stability debate. *Nature, 405*(6783), 228–233. https://doi.org/10.1038/35012234

Nhóm 4 – K66 Sinh học, Trường Đại học Khoa học Tự nhiên, ĐHQG Hà Nội. (2023). *Báo cáo thực tập thiên nhiên: Vườn Quốc gia Cát Bà* [Field course report: Cát Bà National Park] [Báo cáo thực tập, không xuất bản].

Odum, E. P. (1969). The strategy of ecosystem development. *Science, 164*(3877), 262–270. https://doi.org/10.1126/science.164.3877.262

Paine, R. T. (1966). Food web complexity and species diversity. *The American Naturalist, 100*(910), 65–75. https://doi.org/10.1086/282400

Paine, R. T. (1969). A note on trophic complexity and community stability. *The American Naturalist, 103*(929), 91–93. https://doi.org/10.1086/282586

Power, M. E., Tilman, D., Estes, J. A., Menge, B. A., Bond, W. J., Mills, L. S., Daily, G., Castilla, J. C., Lubchenco, J., & Paine, R. T. (1996). Challenges in the quest for keystones. *BioScience, 46*(8), 609–620. https://doi.org/10.2307/1312990

Roslin, T., Hardwick, B., Novotny, V., Petry, W. K., Andrew, N. R., Asmus, A., Barrio, I. C., Basset, Y., Boesing, A. L., Bonebrake, T. C., Cameron, E. K., Dáttilo, W., Donoso, D. A., Drozd, P., Gray, C. L., Hik, D. S., Hill, S. J., Hopkins, T., Huang, S., … Slade, E. M. (2017). Higher predation risk for insect prey at low latitudes and elevations. *Science, 356*(6339), 742–744. https://doi.org/10.1126/science.aaj1631

Schemske, D. W., Mittelbach, G. G., Cornell, H. V., Sobel, J. M., & Roy, K. (2009). Is there a latitudinal gradient in the importance of biotic interactions? *Annual Review of Ecology, Evolution, and Systematics, 40*, 245–269. https://doi.org/10.1146/annurev.ecolsys.39.110707.173430

Shono, K., Cadaweng, E. A., & Durst, P. B. (2007). Application of assisted natural regeneration to restore degraded tropical forestlands. *Restoration Ecology, 15*(4), 620–626. https://doi.org/10.1111/j.1526-100X.2007.00274.x

Tilman, D., & Downing, J. A. (1994). Biodiversity and stability in grasslands. *Nature, 367*(6461), 363–365. https://doi.org/10.1038/367363a0

Weeks, P. (2000). Red-billed oxpeckers: Vampires or tickbirds? *Behavioral Ecology, 11*(2), 154–160. https://doi.org/10.1093/beheco/11.2.154

Whittaker, R. H. (1953). A consideration of climax theory: The climax as a population and pattern. *Ecological Monographs, 23*(1), 41–78. https://doi.org/10.2307/1943519
