---
title: >-
  Butterflies of Cat Ba National Park: Seven Families or Five, and What 12
  Specimens Show
type: article
tags:
  - article
  - biology
  - entomology
  - butterfly
  - field-study
section: Sinh học
folder: Sinh học / Biology Project and Lab Report / Biological Field Study
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Sinh học/BV - 04 - ĐVKXS trên cạn - Côn
  trùng (EN).md
url: /en/blog/dong-vat-khong-xuong-song-tren-can-con-trung/
topic: biology
updated: '2026-12-25'
date: '2026-12-25'
status: draft
order: 4
lang: en
translationUrl: /blog/dong-vat-khong-xuong-song-tren-can-con-trung/
translationTitle: 'Bướm ở Vườn Quốc gia Cát Bà: 7 họ hay 5 họ, và 12 mẫu nói được gì'
description: >-
  Cat Ba butterflies sorted into the 7 modern Papilionoidea families, a
  comparison of insect traps, and Python code for sample coverage and Chao1.
isIndex: false
---
Molecular phylogenetics puts the true butterflies (Papilionoidea) into 7 families, and it treats the milkweed butterflies (Danainae) and the browns (Satyrinae) as subfamilies of Nymphalidae rather than families of their own (Espeland et al., 2018; Wahlberg et al., 2003). Apply that system to 12 butterflies netted along the Ao Ech trail in Cat Ba National Park, Vietnam, on the morning of June 29, 2023, and the 7 families of the older field-guide scheme shrink to 5. The best-represented family also changes, from Pieridae (3/12) to Nymphalidae (5/12). At species level the sample is almost all singletons: sample coverage is only about 0.02–0.18 and Chao1 jumps to 57–73 taxa, which means there is not enough data to estimate species richness. This article is for students on biology field courses and anyone starting to identify butterflies, and it includes a comparison of four insect traps and Python code that recomputes every index.

<div class="callout callout-note">
<p class="callout-title">Quick summary</p>

- Papilionoidea has 7 families: Papilionidae, Hesperiidae, Hedylidae, Pieridae, Nymphalidae, Lycaenidae, Riodinidae.
- Danaidae and Satyridae, once separate families in many field guides, are now the subfamilies Danainae and Satyrinae of Nymphalidae; Riodinidae remains a family in its own right.
- Switching classification can change the answer to "which family dominates," so field reports should record both.
- Twelve specimens from one morning are a presence list, not a diversity estimate; comparisons need repeated transects and traps with standardized effort.

</div>

## Abstract

The data are 12 butterflies collected with a hand net along one trail in a single morning. Standardized to the phylogenetic tree (Espeland et al., 2018), the 7 morphology-based families become 5, and Nymphalidae accounts for 5/12 specimens. Most specimens can be identified with confidence only to family or genus; species names are suggestions marked "cf." with a confidence level. At species level, sample coverage is 0.016 if the 12 specimens are 12 taxa and 0.182 if one pair is conspecific, so there is no basis for estimating how many species went unseen. Recommendations: Pollard-style transects and fruit-baited traps for butterflies, replicated passive traps for insects in general, and full records of sampling effort.

## 1. Butterflies and the modern family system

On a forest trail on a sunny morning, butterflies are the easiest insects to spot. The wings are large, the colors are distinct, and there are field guides with color plates. That is why students on field courses often practice identifying to family with butterflies. For Vietnam, one such guide is the field guide to common butterflies by Monastyrskii and Devyatkin (2002).

Many popular field guides split families mainly on morphology: wing color, venation, antenna shape, the number of legs used for walking. From the early 2000s, DNA data rearranged the branches. Wahlberg et al. (2003) showed that Nymphalidae consists of a few large clades, with the danaine clade containing Danainae and the satyrine clade containing Satyrinae. Put differently, the milkweed butterflies and the browns sit inside Nymphalidae rather than beside it. The same study also proposed treating Cyrestinae, the group that includes the map butterflies, as a separate subfamily of Nymphalidae. Wahlberg et al. (2009) went on to build a phylogeny of the nymphalid subfamilies and showed that the family diversified strongly after the Cretaceous–Paleogene boundary.

At the superfamily level, Heikkilä et al. (2012) brought the skippers (Hesperiidae) and Hedylidae into Papilionoidea, with Hedylidae as the sister group of Hesperiidae. The phylogenomic analysis of Espeland et al. (2018) confirmed the 7-family structure. Papilionidae branches off first. Next comes the Hesperiidae + Hedylidae clade. The rest consists of Pieridae and its sister group, Nymphalidae + (Lycaenidae + Riodinidae). Riodinidae is therefore a family of its own, sister to Lycaenidae, and not a subfamily of it. The global tree of Kawahara et al. (2023) uses 391 genes from nearly 2,300 species, covering 92% of butterfly genera, and is currently the largest dataset for placing genera on the right branch.

Cat Ba National Park lies on Cat Ba Island, a limestone island in the archipelago of the same name off Hai Phong in northern Vietnam ([overview of the field site](/en/blog/tong-quan-thuc-tap-thien-nhien-cat-ba-2023/)). The most recent insect survey recorded 401 species in 68 families and 12 orders; Lepidoptera alone accounted for 224 species, 115 genera and 21 families (Lê Bảo Thanh et al., 2025). Next to that figure, 12 specimens from one morning are a very thin slice.

The article answers five questions:

1. Which taxa do the 12 specimens belong to, and how confident is each identification?
2. How do the family table and the conclusion about the dominant family change under the modern system?
3. Do the families collected match the published butterfly fauna of Cat Ba?
4. Which groups does each insect trap catch, how is it biased, and what is the standard method for butterflies?
5. With 12 individuals, most of them singletons, what can be said about species richness?

## 2. Materials and methods

### 2.1. Study area and transect

Specimens were collected along the trail from the park headquarters up to Ao Ech, on the morning of June 29, 2023, from 7:00 to 9:30, in sunny weather. According to Lê Bảo Thanh et al. (2025), this trail is 4.0 km long and passes through poor secondary evergreen moist forest on limestone, shrubs and regenerating trees on limestone, and scrub on earth hills; it is also one of the five survey transects in that study. The habitat description comes from that study, not from measurements taken in 2023. Coordinates and elevation for each collecting point were not recorded.

### 2.2. Collecting

The direct method was netting and hand collecting along the trail. The number of collectors, number of net sweeps and actual distance walked were not recorded, so sampling effort cannot be standardized (section 4.4).

Four indirect methods commonly used in insect surveys are pitfall traps, yellow pan traps, flight interception traps (FIT) and Malaise traps. There are no data from these traps, so they are discussed in section 4.3 as a methods overview, not as results. Other insects caught with the net have no species list and are outside the scope of the analysis. Moths are not covered either, since none were collected.

### 2.3. Identification

Specimens were photographed and compared with the illustrations and descriptions in the field guide by Monastyrskii and Devyatkin (2002). In the reanalysis, each specimen was assigned four pieces of information:

1. family according to the field guide;
2. family and subfamily under the phylogenetic system (Wahlberg et al., 2003; Espeland et al., 2018);
3. the lowest taxon that can be confirmed from the photo;
4. a confidence level on three steps: "certain," "fairly certain," "uncertain."

Any species name not checked by a specialist carries "cf." (*confer*, "compare with"), so readers can tell records from hypotheses.

### 2.4. Data analysis

Family frequency tables were built for both systems. With abundance data by taxon, the quantities needed are n (number of individuals), S (number of observed taxa), f1 (number of taxa with exactly 1 individual, the singletons) and f2 (number of taxa with exactly 2 individuals, the doubletons). Singletons and doubletons carry information about the unseen part of the community: the more taxa seen only once, the more taxa not seen at all.

Sample coverage is the proportion of individuals in the community that belong to taxa already present in the sample (Chao & Jost, 2012). Ĉ = 0.9 means the next individual caught has about a 10% chance of belonging to a new taxon. The estimator used in the iNEXT package (Hsieh et al., 2016) is:

$$\hat C = 1 - \frac{f_1}{n}\cdot\frac{(n-1)f_1}{(n-1)f_1 + 2f_2}$$

when f2 > 0. When f2 = 0, iNEXT replaces the second fraction with $\frac{n\hat f_0}{n\hat f_0 + f_1}$, with $\hat f_0$ defined below. The number of unseen taxa under Chao1 is $\hat f_0 = \frac{n-1}{n}\cdot\frac{f_1^2}{2f_2}$ when f2 > 0 and $\hat f_0 = \frac{n-1}{n}\cdot\frac{f_1(f_1-1)}{2}$ when f2 = 0; the Chao1 estimate is S + $\hat f_0$ (Chao et al., 2014). The accumulation curve is computed by interpolation (rarefaction) down to m < n individuals and extrapolation up to 2n individuals following Colwell et al. (2012). The Shannon index was not computed, because it has no meaning for presence data from a single collecting session.

```mermaid
flowchart TB
    A["12 specimens, photographed"] --> B["Family per field guide"]
    B --> C["Family, subfamily per phylogeny"]
    C --> D["Lowest taxon + confidence level"]
    D --> E["Frequency table: n, S, f1, f2"]
    E --> F["Coverage, Chao1, accumulation curve"]
    F --> G["Compare with the Cat Ba checklist"]
```

**Figure 1.** Workflow for reanalyzing the butterfly sample. Each step keeps the information from the previous one, so the results can still be matched against literature that uses the older family system.

## 3. Results

### 3.1. From 7 families to 5

Under the field-guide scheme, the 12 specimens belong to 7 families. Converting Danaidae to Danainae and Satyridae to Satyrinae, both within Nymphalidae, leaves 5 families (Table 1, Figure 2). The total number of specimens stays the same; only the grouping changes.

**Table 1.** Specimens per family under the two classification systems

| Family per field guide | Common name | Specimens | Current family (subfamily) |
| --- | --- | ---: | --- |
| Danaidae | Milkweed butterflies | 1 | Nymphalidae (Danainae) |
| Nymphalidae | Brush-footed butterflies | 2 | Nymphalidae |
| Satyridae | Browns | 2 | Nymphalidae (Satyrinae) |
| Pieridae | Whites and yellows | 3 | Pieridae |
| Lycaenidae | Blues | 2 | Lycaenidae |
| Riodinidae | Metalmarks | 1 | Riodinidae |
| Papilionidae | Swallowtails | 1 | Papilionidae |
| **Total** | | **12** | **5 families** |

![Specimens per family before and after standardization](/vault-assets/bv-04-vkxs-tren-can-con-trung-1-en-1c77a245.webp)

**Figure 2.** Specimens per family before and after standardization. Pieridae has the most specimens under the old system (3/12); Nymphalidae has the most under the current one (5/12).

### 3.2. Taxa suggested from photos and confidence levels

Most specimens reach genus, but every species name needs "cf." (Table 2).

**Table 2.** Lowest taxon suggested from specimen photos

| Family (subfamily) | Specimens | Suggested taxon | Confidence |
| --- | ---: | --- | --- |
| Nymphalidae (Danainae) | 1 | *Tirumala* or *Euploea* | certain to subfamily |
| Nymphalidae (Cyrestinae) | 1 | cf. *Cyrestis thyodamas* | fairly certain |
| Nymphalidae (subfamily unclear) | 1 | unidentified | uncertain |
| Nymphalidae (Satyrinae) | 2 | cf. *Elymnias hypermnestra*; 1 specimen unidentified | fairly certain / uncertain |
| Pieridae | 3 | *Eurema* sp., cf. *Ixias pyrene*, *Appias* sp. | fairly certain to genus |
| Lycaenidae | 2 | genus not identified | certain to family |
| Riodinidae | 1 | cf. *Zemeros flegyas* | fairly certain |
| Papilionidae | 1 | *Papilio* sp. | certain to genus |

A checklist should contain only taxa backed by specimens. Species used for comparison while working through a guide, such as *Catopsilia pomona*, *Delias pasithoe*, *Melanitis leda* or *Lethe confusa*, are not records from Ao Ech; adding them would inflate the species count. As for the milkweed butterfly, *Tirumala* and *Euploea* both belong to Danainae, so whichever genus the specimen turns out to be, it still sits in Nymphalidae.

<div class="callout callout-warning">
<p class="callout-title">Limits of identification from photos</p>

The photos show worn specimens, compared against the color plates of a popular guide. No voucher has been checked by a specialist, no genitalia have been examined, and there is no DNA barcode. The "cf." names are hypotheses to test, not species records.

</div>

### 3.3. Sample indices

Because many specimens do not reach species, the indices are computed under two taxon-level scenarios plus one family-level calculation (Table 3). Scenario A assumes the 12 specimens are 12 different taxa, which fits Table 2 if every "unidentified" specimen is distinct. Scenario B assumes exactly one conspecific pair, for example the two Lycaenidae that could not be told apart.

**Table 3.** Sample indices by scenario

| Scenario | n | S | f1 | f2 | Ĉ | Chao1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| A: 12 taxa, one specimen each | 12 | 12 | 12 | 0 | 0.016 | 72.5 |
| B: 11 taxa, one conspecific pair | 12 | 11 | 10 | 1 | 0.182 | 56.8 |
| Family level (current system) | 12 | 5 | 2 | 1 | 0.847 | 6.8 |

In scenario A, Ĉ = 0.016: the 13th individual is almost certain to be a new taxon, and Chao1 = 72.5 is six times the number of taxa observed. Scenario B differs from A by a single specimen, yet Chao1 drops to 56.8 and Ĉ rises more than tenfold. When an estimate swings that much because of one pair of specimens, no number in that range can be trusted as a species estimate.

![Taxon accumulation by number of individuals (solid: interpolation](/vault-assets/bv-04-vkxs-tren-can-con-trung-3-en-a589be88.webp)

**Figure 3.** Taxon accumulation by number of individuals (solid: interpolation; dashed: extrapolation to 24 individuals). At species level the curve nearly follows the 1:1 line; at family level it starts to bend.

## 4. Discussion

### 4.1. Why 7 families become 5

Danainae and Satyrinae fall within Nymphalidae in molecular phylogenetic analyses (Wahlberg et al., 2003, 2009). The phylogenomic tree keeps this structure and places Riodinidae as the sister family of Lycaenidae (Espeland et al., 2018). The reason for merging is the principle of monophyly: a family must include a common ancestor and all of its descendants. Split off Danainae and Satyrinae, and the remaining Nymphalidae lacks some descendants of its own common ancestor, which makes it paraphyletic.

![Relationships among the 7 families of Papilionoidea, with the branching order redrawn after Espeland et al](/vault-assets/bv-04-vkxs-tren-can-con-trung-2-en-7993eea0.webp)

**Figure 4.** Relationships among the 7 families of Papilionoidea, with the branching order redrawn after Espeland et al. (2018). Filled box: family present in the sample; open box: family absent.

In this sample, Riodinidae was already treated as a separate family, in line with the modern system. The only change is folding Danaidae and Satyridae into Nymphalidae, and that alone is enough to flip the conclusion: Pieridae leads with 3/12 under the old guide, while under the current system Nymphalidae has 5/12, nearly twice as many. A statement like "family X dominates" therefore has to name the classification used, especially when families differ by only one or two individuals.

The practical recommendation is to keep both columns in a field report: family per field guide, for comparison with Vietnamese-language literature, and current family (subfamily), for comparison with international literature. Two columns prevent two reports from the same trail from reaching opposite conclusions just because they used different books.

### 4.2. Comparison with the butterfly fauna of Cat Ba

Lê Bảo Thanh et al. (2025) surveyed insects on five transects in Cat Ba National Park, including the headquarters–Ao Ech trail, using hand collecting, nets, light traps and pitfall traps. Within Lepidoptera, the most species-rich family was Lycaenidae (48 species), followed by Nymphalidae (41), Hesperiidae (39), Papilionidae (21) and Pieridae (20). All 5 families in the sample appear on that checklist, so nothing about the sample is unusual at family level.

What the sample lacks is more interesting. Hesperiidae ranks third in species at Cat Ba but has no specimen here. One possible explanation is that skippers tend to be small, brown and fast-flying, easy for a beginner to overlook or miss with the net; this is a hypothesis without a source to confirm it. The family-level result in Table 3 points the same way: Chao1 = 6.8 families, so the sample may be missing one or two families, and Hesperiidae is the most obvious candidate.

Nguyen et al. (2025) surveyed the mangroves of Cat Ba and recorded 163 insect species, including *Euploea core*, *Papilio demoleus* and the large swallowtail *Troides aeacus*; the genera *Euploea* and *Papilio* also occur in this sample. A species-level comparison needs a full species list and verified identifications; until those exist, stopping at family and genus is the honest choice.

Timing also affects identification. Late June falls in the rainy season in northern Vietnam, and some tropical butterflies have dry-season and wet-season forms with different wing patterns, such as *Melanitis leda* (Brakefield, 1987; Brakefield & Larsen, 1984). If a guide's plate shows only one form, a specimen collected in the other season can look like a different species. Seasonality in the Vietnamese butterfly fauna has been documented in the south of the country (Spitzer, 1983).

### 4.3. Four insect traps and the methods specific to butterflies

Each trap captures only part of the insect community. No trap catches everything, so choosing a trap also means choosing the group you will study (Table 4).

**Table 4.** Comparison of insect collecting methods

| Method | Main groups caught | Strengths | Limitations | Source |
| --- | --- | --- | --- | --- |
| Pitfall trap | Ground-active arthropods | Cheap, easy to deploy in numbers | Measures activity-density; differing designs are hard to compare | Brown & Matthews (2016) |
| Yellow pan trap | Flying insects drawn to color: bees, flies | Standard for bee surveys | Color-dependent; few species in mangroves | Westphal et al. (2008); Nguyen et al. (2025) |
| Flight interception trap | Flying insects that hit a barrier | Can be placed in the canopy | Needs a rule for placement height | Kowalski et al. (2011) |
| Malaise trap | Diptera, Hymenoptera | Runs continuously under a standard protocol | Large catches, skewed toward flies and wasps/bees | Karlsson et al. (2020); Hallmann et al. (2017) |
| Pollard transect | Butterflies | Counts without killing, repeatable | Counter must recognize butterflies in flight | Pollard (1977); Caldas & Robbins (2003) |
| Fruit-baited trap | Fruit-feeding butterflies | Samples by forest stratum | Misses nectar-only species | DeVries et al. (1997) |

A **pitfall trap** is a cup sunk flush with the ground that catches arthropods walking across and falling in. Diameter, preservative, funnel and rain cover vary widely between studies. Brown and Matthews (2016) reviewed published designs, found that the variation has not decreased over time, and proposed a standard design about 11 cm in diameter, with a funnel and a clear rain cover, using a non-toxic fluid such as propylene glycol. Pitfall traps estimate "activity-density": the number caught depends on both density and how much animals move, so species that run a lot look more abundant than they are.

A **yellow pan trap** is a shallow dish of water with a surfactant to break the surface tension; the yellow color attracts flying insects searching for flowers. Among six bee survey methods compared across Europe, pan traps performed best in terms of sample coverage and species number (Westphal et al., 2008). Pan color is a design variable that needs tuning for each group of flower visitors (Vrdoljak & Samways, 2012). In the mangroves of Cat Ba, yellow pans caught only 10 species, mostly Diptera, compared with 110 species by net and 62 by light trap (Nguyen et al., 2025; Figure 5).

![Insect species by collecting method in the mangroves of Cat Ba, from Nguyen et al](/vault-assets/bv-04-vkxs-tren-can-con-trung-4-en-c7d7a446.webp)

**Figure 5.** Insect species by collecting method in the mangroves of Cat Ba, from Nguyen et al. (2025). The three bars add up to more than 163 because one species can be caught by several methods.

A **flight interception trap** is a clear upright panel; flying insects hit it and drop into a tray of preservative below. The trap can hang at different heights, including in the canopy. Kowalski et al. (2011) derived six strategies for choosing trap height from forest inventory data and tested a "mid-crown" strategy across 150 forest stands. In the field, traps are comparable only when height follows a fixed rule.

A **Malaise trap** is a mesh tent open on both sides; flying insects hit the central wall, climb to the highest point and fall into a collecting bottle at the top. The trap runs for days without anyone attending it. The Swedish Malaise Trap Project deployed 73 traps at 55 sites; Diptera made up 75% and Hymenoptera 15% of individuals (Karlsson et al., 2020). In Germany, Malaise traps run under a standard protocol for 27 years in 63 protected areas showed a decline of more than 75% in flying insect biomass (Hallmann et al., 2017); keeping the protocol fixed over many years is what made that comparison possible.

**Combining methods.** Montgomery et al. (2021) reviewed seven main insect monitoring methods (Malaise traps, light traps, pan traps, pitfall traps, beat sheets, acoustic recording, observation) and called for standardized practice. Missa et al. (2009) looked at the effects of collecting method and habitat on arthropod catches in a tropical landscape at the same time. A catch reflects both the community and the tool, so trap data need to come with the number of traps, trap-days and placement.

**Methods specific to butterflies.** The Pollard transect is the standard way to count butterflies: walk a fixed route at a steady pace, record butterflies within a narrow band, and repeat regularly through the season (Pollard, 1977); Caldas and Robbins (2003) adapted the method for tropical forest. Fruit-baited traps add the butterflies that feed on fermenting fruit through the proboscis ([insect mouthparts](/en/blog/nganh-chan-khop-arthropoda-gian-va-phan-phu-mieng-con-trung/)). In an Ecuadorian rainforest, DeVries et al. (1997) caught 6,690 individuals of 130 species with traps in the canopy and understory, and showed that a sample from one habitat, one height and one time period holds only a small share of the community's species. Malaise traps, yellow pans and pitfall traps target other groups (Table 4), which is why the butterfly sample from Ao Ech relied on the net.

### 4.4. What 12 specimens can and cannot tell you

A species accumulation curve plots the cumulative number of species against the number of individuals or samples. A curve that is still steep means each new individual often adds a new species, and the sample is not yet adequate. Comparing raw species counts between two sites sampled with different effort is wrong, because the site sampled more will almost always have more species; the counts must be brought to the same number of individuals or samples (Gotelli & Colwell, 2001), or to the same sample coverage (Chao & Jost, 2012).

For this sample, species-level Ĉ is only 0.016–0.182, the accumulation curve nearly follows the 1:1 line (Figure 3), and Chao1 ranges from 56.8 to 72.5. The correct conclusion is that there is not enough data to estimate species richness, not that "the Ao Ech trail has about 70 butterfly species"; the 12 specimens also cannot be used to compare diversity between trails or years. The family-level Ĉ of 0.847 looks high only because there are so few butterfly families to begin with, and it says nothing about species numbers.

The sample still has value as a presence-only list with date, time, trail and photos that can be rechecked. That value grows when identifications follow the modern system, the confidence of each specimen is stated openly, and the list is set next to long-term surveys on the same trail (Lê Bảo Thanh et al., 2025). Biodiversity monitoring is meaningful only when the design can be repeated ([assessing outcomes and adaptive management](/en/blog/monitoring-anr-part-2-assessing-outcomes-and-adaptive-management/)). A minimum design for the next field course:

1. One fixed transect, walked on several mornings in the same time window.
2. Record start time, end time, distance, number of collectors and weather.
3. Photograph the upper and under side of each individual's wings with a scale; release it if permitted.
4. Fruit-baited traps at two heights for the fruit-feeding Nymphalidae.
5. Replicated passive traps for insects in general, with traps × trap-days recorded.
6. Report the frequency table, Ĉ and the accumulation curve, not just the species count.

Sample size and confidence intervals for replicated plots or traps are covered in the article on [random sampling](/en/blog/phuong-phap-lay-mau/); standard plots and diversity indices in another Cat Ba habitat are in the article on [the Phu Long mangroves](/en/blog/co-so-sinh-thai-hoc-o-tieu-chuan-va-chi-so-da-dang/). You can also try placing traps and watching the species accumulation curve change in the [Virtual Lab field simulation](/projects/virtual-lab/).

## 5. Conclusion

The sample consists of 12 butterflies in 5 families under the phylogenetic system, equivalent to 7 families under the morphology-based scheme. With Danainae and Satyrinae in their proper place, Nymphalidae accounts for 5/12 specimens instead of Pieridae (3/12), so any statement about composition has to name the classification used. Most specimens can be identified with confidence only to family or genus; confidence levels and the "cf." label keep records separate from hypotheses.

Twelve specimens are not enough to assess species richness: sample coverage is only 0.016–0.182, the accumulation curve has not leveled off, and Chao1 shifts by almost 16 units because of a single pair of specimens. The next field course should use standardized transects and fruit-baited traps for butterflies, replicated passive traps for insects in general, full records of sampling effort, and a comparison against the Cat Ba insect checklist (Lê Bảo Thanh et al., 2025).

## Appendix: Python code to recompute the indices

The code below uses pandas and the Python standard library and reproduces the numbers in Table 1 and Table 3. For bootstrap confidence intervals and full plots, you can use the iNEXT package in R (Hsieh et al., 2016) with the same abundance vector.

```python
import math
import pandas as pd

# Specimens per family: field-guide system (old) -> phylogenetic system (current)
table = pd.DataFrame({
    "family_old": ["Danaidae", "Nymphalidae", "Pieridae", "Lycaenidae",
                   "Riodinidae", "Satyridae", "Papilionidae"],
    "family_new": ["Nymphalidae", "Nymphalidae", "Pieridae", "Lycaenidae",
                   "Riodinidae", "Nymphalidae", "Papilionidae"],
    "specimens": [1, 2, 3, 2, 1, 2, 1],
})
print(table.groupby("family_new")["specimens"].sum().sort_values(ascending=False))

def f0_chao1(x):
    """Number of unseen taxa under Chao1 (the form used in iNEXT)."""
    n, f1, f2 = sum(x), x.count(1), x.count(2)
    if f2 > 0:
        return (n - 1) / n * f1 ** 2 / (2 * f2)
    return (n - 1) / n * f1 * (f1 - 1) / 2

def indices(x):
    """x: number of individuals of each observed taxon."""
    n, S, f1, f2 = sum(x), len(x), x.count(1), x.count(2)
    f0 = f0_chao1(x)
    A = n * f0 / (n * f0 + f1) if f1 > 0 else 1
    return dict(n=n, S=S, f1=f1, f2=f2,
                C=round(1 - f1 / n * A, 3),      # sample coverage
                Chao1=round(S + f0, 1))

def accumulation(x, m):
    """Expected taxa at m individuals: interpolation if m <= n, extrapolation if m > n."""
    n, S, f1 = sum(x), len(x), x.count(1)
    if m <= n:
        return S - sum(math.comb(n - xi, m) / math.comb(n, m) for xi in x)
    f0 = f0_chao1(x)
    if f0 == 0:
        return S
    return S + f0 * (1 - (1 - f1 / (n * f0 + f1)) ** (m - n))

scenarios = {
    "A: 12 taxa, one specimen each": [1] * 12,
    "B: 11 taxa, one conspecific pair": [2] + [1] * 10,
    "Family level (current system)": [5, 3, 2, 1, 1],
}
for name, x in scenarios.items():
    print(name, indices(x), [round(accumulation(x, m), 1) for m in (6, 12, 24)])
```

Output: Nymphalidae 5, Pieridae 3, Lycaenidae 2, Papilionidae 1, Riodinidae 1; scenario A gives Ĉ = 0.016 and Chao1 = 72.5; scenario B gives 0.182 and 56.8; family level gives 0.847 and 6.8. Extrapolating to 24 individuals gives 22.8, 19.9 and 6.2 taxa.

## Frequently asked questions

**How many butterfly families are there?** Under current phylogenetics, the superfamily Papilionoidea has 7 families: Papilionidae, Hesperiidae, Hedylidae, Pieridae, Nymphalidae, Lycaenidae and Riodinidae (Espeland et al., 2018). Danaidae and Satyridae, once treated as families in older books, are now the subfamilies Danainae and Satyrinae of Nymphalidae.

**Are skippers butterflies?** Yes. Hesperiidae is placed in Papilionoidea together with Hedylidae (Heikkilä et al., 2012). At Cat Ba, Hesperiidae has 39 species, third among the butterfly families (Lê Bảo Thanh et al., 2025).

**How many specimens do you need to estimate butterfly species richness?** There is no fixed number. Watch the accumulation curve and sample coverage: once the curve bends clearly and Ĉ is high enough, the estimate becomes stable; when comparing two transects, bring them to the same coverage (Chao & Jost, 2012).

**Which trap suits a butterfly survey?** Pollard-style transect counts for butterflies in general and fruit-baited traps for the fruit-feeding group (Pollard, 1977; DeVries et al., 1997). Malaise traps, yellow pans and pitfall traps are better suited to flies, bees and wasps, and ground-active arthropods.

## References

Brakefield, P. M. (1987). Tropical dry and wet season polyphenism in the butterfly *Melanitis leda* (Satyrinae): Phenotypic plasticity and climatic correlates. *Biological Journal of the Linnean Society, 31*(2), 175–191. https://doi.org/10.1111/j.1095-8312.1987.tb01988.x

Brakefield, P. M., & Larsen, T. B. (1984). The evolutionary significance of dry and wet season forms in some tropical butterflies. *Biological Journal of the Linnean Society, 22*(1), 1–12. https://doi.org/10.1111/j.1095-8312.1984.tb00795.x

Brown, G. R., & Matthews, I. M. (2016). A review of extensive variation in the design of pitfall traps and a proposal for a standard pitfall trap design for monitoring ground-active arthropod biodiversity. *Ecology and Evolution, 6*(12), 3953–3964. https://doi.org/10.1002/ece3.2176

Caldas, A., & Robbins, R. K. (2003). Modified Pollard transects for assessing tropical butterfly abundance and diversity. *Biological Conservation, 110*(2), 211–219. https://doi.org/10.1016/S0006-3207(02)00190-8

Chao, A., Gotelli, N. J., Hsieh, T. C., Sander, E. L., Ma, K. H., Colwell, R. K., & Ellison, A. M. (2014). Rarefaction and extrapolation with Hill numbers: A framework for sampling and estimation in species diversity studies. *Ecological Monographs, 84*(1), 45–67. https://doi.org/10.1890/13-0133.1

Chao, A., & Jost, L. (2012). Coverage-based rarefaction and extrapolation: Standardizing samples by completeness rather than size. *Ecology, 93*(12), 2533–2547. https://doi.org/10.1890/11-1952.1

Colwell, R. K., Chao, A., Gotelli, N. J., Lin, S.-Y., Mao, C. X., Chazdon, R. L., & Longino, J. T. (2012). Models and estimators linking individual-based and sample-based rarefaction, extrapolation and comparison of assemblages. *Journal of Plant Ecology, 5*(1), 3–21. https://doi.org/10.1093/jpe/rtr044

DeVries, P. J., Murray, D., & Lande, R. (1997). Species diversity in vertical, horizontal, and temporal dimensions of a fruit-feeding butterfly community in an Ecuadorian rainforest. *Biological Journal of the Linnean Society, 62*(3), 343–364. https://doi.org/10.1111/j.1095-8312.1997.tb01630.x

Espeland, M., Breinholt, J., Willmott, K. R., Warren, A. D., Vila, R., Toussaint, E. F. A., Maunsell, S. C., Aduse-Poku, K., Talavera, G., Eastwood, R., Jarzyna, M. A., Guralnick, R., Lohman, D. J., Pierce, N. E., & Kawahara, A. Y. (2018). A comprehensive and dated phylogenomic analysis of butterflies. *Current Biology, 28*(5), 770–778.e5. https://doi.org/10.1016/j.cub.2018.01.061

Gotelli, N. J., & Colwell, R. K. (2001). Quantifying biodiversity: Procedures and pitfalls in the measurement and comparison of species richness. *Ecology Letters, 4*(4), 379–391. https://doi.org/10.1046/j.1461-0248.2001.00230.x

Hallmann, C. A., Sorg, M., Jongejans, E., Siepel, H., Hofland, N., Schwan, H., Stenmans, W., Müller, A., Sumser, H., Hörren, T., Goulson, D., & de Kroon, H. (2017). More than 75 percent decline over 27 years in total flying insect biomass in protected areas. *PLOS ONE, 12*(10), e0185809. https://doi.org/10.1371/journal.pone.0185809

Heikkilä, M., Kaila, L., Mutanen, M., Peña, C., & Wahlberg, N. (2012). Cretaceous origin and repeated tertiary diversification of the redefined butterflies. *Proceedings of the Royal Society B, 279*(1731), 1093–1099. https://doi.org/10.1098/rspb.2011.1430

Hsieh, T. C., Ma, K. H., & Chao, A. (2016). iNEXT: An R package for rarefaction and extrapolation of species diversity (Hill numbers). *Methods in Ecology and Evolution, 7*(12), 1451–1456. https://doi.org/10.1111/2041-210X.12613

Karlsson, D., Hartop, E., Forshage, M., Jaschhof, M., & Ronquist, F. (2020). The Swedish Malaise Trap Project: A 15 year retrospective on a countrywide insect inventory. *Biodiversity Data Journal, 8*, e47255. https://doi.org/10.3897/BDJ.8.e47255

Kawahara, A. Y., Storer, C., Carvalho, A. P. S., Plotkin, D. M., Condamine, F. L., Braga, M. P., Ellis, E. A., St Laurent, R. A., Li, X., Barve, V., Cai, L., Earl, C., Frandsen, P. B., Owens, H. L., Valencia-Montoya, W. A., Aduse-Poku, K., Toussaint, E. F. A., Dexter, K. M., Doleck, T., … Lohman, D. J. (2023). A global phylogeny of butterflies reveals their evolutionary history, ancestral hosts and biogeographic origins. *Nature Ecology & Evolution, 7*(6), 903–913. https://doi.org/10.1038/s41559-023-02041-9

Kowalski, E., Gossner, M. M., Türke, M., Lange, M., Veddeler, D., Hessenmöller, D., Schulze, E.-D., & Weisser, W. W. (2011). The use of forest inventory data for placing flight-interception traps in the forest canopy. *Entomologia Experimentalis et Applicata, 140*(1), 35–44. https://doi.org/10.1111/j.1570-7458.2011.01134.x

Lê Bảo Thanh, Hoàng Thị Hằng, & Đoàn Thanh Sơn. (2025). Thành phần, phân bố và vai trò của côn trùng tại Vườn quốc gia Cát Bà, Hải Phòng [Composition, distribution and role of insects in Cat Ba National Park, Hai Phong]. *Tạp chí Khoa học và Công nghệ Lâm nghiệp, 14*(4), 138–146. https://doi.org/10.55250/jo.vnuf.14.4.2025.138-146

Missa, O., Basset, Y., Alonso, A., Miller, S. E., Curletti, G., De Meyer, M., Eardley, C., Mansell, M. W., & Wagner, T. (2009). Monitoring arthropods in a tropical landscape: Relative effects of sampling methods and habitat types on trap catches. *Journal of Insect Conservation, 13*(1), 103–118. https://doi.org/10.1007/s10841-007-9130-5

Monastyrskii, A., & Devyatkin, A. (2002). *Common butterflies of Vietnam: Field guide* (W. Gibbs, Illus.). Labour & Social Affairs Publishing House. https://openlibrary.org/books/OL21262413M

Montgomery, G. A., Belitz, M. W., Guralnick, R. P., & Tingley, M. W. (2021). Standards and best practices for monitoring and benchmarking insects. *Frontiers in Ecology and Evolution, 8*, 579193. https://doi.org/10.3389/fevo.2020.579193

Nguyen, T. A. N., Pham, P. V., Le, T. Q., Nguyen, T. S., Tran, A. D., & Duong, C. V. (2025). Insect diversity and new records from mangrove forests of Cat Ba National Park, Vietnam, using multi-method sampling. *Biodiversitas, 26*(9), 4606–4617. https://doi.org/10.13057/biodiv/d260931

Pollard, E. (1977). A method for assessing changes in the abundance of butterflies. *Biological Conservation, 12*(2), 115–134. https://doi.org/10.1016/0006-3207(77)90065-9

Spitzer, K. (1983). Seasonality of the butterfly fauna in southeastern Vietnam (Papilionoidea). *The Journal of Research on the Lepidoptera, 22*(2), 126–130. https://doi.org/10.5962/p.266815

Vrdoljak, S. M., & Samways, M. J. (2012). Optimising coloured pan traps to survey flower visiting insects. *Journal of Insect Conservation, 16*(3), 345–354. https://doi.org/10.1007/s10841-011-9420-9

Wahlberg, N., Leneveu, J., Kodandaramaiah, U., Peña, C., Nylin, S., Freitas, A. V. L., & Brower, A. V. Z. (2009). Nymphalid butterflies diversify following near demise at the Cretaceous/Tertiary boundary. *Proceedings of the Royal Society B, 276*(1677), 4295–4302. https://doi.org/10.1098/rspb.2009.1303

Wahlberg, N., Weingartner, E., & Nylin, S. (2003). Towards a better understanding of the higher systematics of Nymphalidae (Lepidoptera: Papilionoidea). *Molecular Phylogenetics and Evolution, 28*(3), 473–484. https://doi.org/10.1016/S1055-7903(03)00052-6

Westphal, C., Bommarco, R., Carré, G., Lamborn, E., Morison, N., Petanidou, T., Potts, S. G., Roberts, S. P. M., Szentgyörgyi, H., Tscheulin, T., Vaissière, B. E., Woyciechowski, M., Biesmeijer, J. C., Kunin, W. E., Settele, J., & Steffan-Dewenter, I. (2008). Measuring bee diversity in different European habitats and biogeographical regions. *Ecological Monographs, 78*(4), 653–671. https://doi.org/10.1890/07-1292.1
