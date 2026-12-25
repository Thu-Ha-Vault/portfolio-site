---
title: >-
  Bidens pilosa var. minor: a critical reading of its morphology, anatomy and
  taxonomy
type: article
tags:
  - article
  - biology
  - botany
  - plant-anatomy
  - asteraceae
section: Sinh học
folder: Sinh học / Biology Project and Lab Report / Botany
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Sinh học/BV - 03 - Bidens pilosa - Hình
  thái và giải phẫu (EN).md
url: >-
  /en/blog/morphological-and-anatomical-study-of-bidens-pilosa-var-minor-blume-sher-from-tr/
topic: biology
updated: '2026-12-25'
date: '2026-12-25'
status: draft
order: 3
lang: en
translationUrl: >-
  /blog/morphological-and-anatomical-study-of-bidens-pilosa-var-minor-blume-sher-from-tr/
translationTitle: >-
  Bidens pilosa var. minor: đọc phê bình hình thái, giải phẫu và vị trí phân
  loại
description: >-
  A critical review of a Bidens pilosa var. minor description: correct name,
  tribe Coreopsideae, bicollateral bundles, root anatomy and GBIF code.
isIndex: false
---
*Bidens pilosa* var. *minor* (Blume) Sherff, a name published in *Botanical Gazette* 80: 387 in 1925, is now treated by the World Checklist of Vascular Plants as a synonym of *Bidens pilosa* L., the weedy herb known in Vietnamese as xuyến chi (World Checklist of Vascular Plants [WCVP], 2026; Lê et al., 2022). A morphological and anatomical description of this variety by Ngu Wah Win and Min Htay Wai Linn (Department of Botany, University of Mandalay) makes a good case study in reading species descriptions critically: it places the plant in tribe Heliantheae, while current molecular classification puts *Bidens* in tribe Coreopsideae. Its leaf and stem descriptions match what is known for the sunflower family. The bicollateral bundles lack clear enough images to prove them, and the root description fits a root that has undergone secondary growth better than a primary root.

<div class="callout callout-note">
<p class="callout-title">Key points</p>

- Correct name: *B. pilosa* var. *minor* (Blume) **Sherff**, *Bot. Gaz.* **80**: 387 (1925); WCVP treats it as a synonym of *B. pilosa* L.
- *Bidens* belongs to tribe **Coreopsideae**, not Heliantheae.
- Leaf and stem: consistent with the Asteraceae. Bicollateral bundles in the midrib and petiole: insufficient evidence. Root: contradicts primary structure.
- Use the paper as a qualitative description; rely on the Results, not the Abstract or the anatomical measurements that lost their units.

</div>

If you are studying plant morphology, anatomy or taxonomy, this review gives you three things you can reuse: a scoring table for 12 anatomical claims, a Python snippet that checks names through GBIF, and a way to sanity-check measurements when the unit symbols are gone.

## 1. Bidens pilosa and the paper under review

*Bidens pilosa* is an erect herb found widely in temperate and tropical regions and used as food and in folk medicine; the genus *Bidens* has about 230–240 species (Bartolome et al., 2013). It belongs to the Asteraceae, a family that makes up about 10% of all flowering plant species (Mandel et al., 2019). In a family that large, getting the species and tribe right is what makes any anatomical comparison meaningful.

The *B. pilosa* complex is notoriously hard to identify. *B. pilosa*, *B. alba* and *B. subalternans* look alike and are often confused; anatomy and histochemistry help separate the three (Sabedotti et al., 2026). When Wu et al. (2023) sequenced the plastomes of five plants labeled *B. pilosa*, the samples fell into three clades rather than one monophyletic group, and the authors raised the possibility that some had been misidentified.

Even the life form is unsettled. Bartolome et al. (2013) and Wu et al. (2023) call *B. pilosa* a perennial; K. Zhang et al. (2019) call it an annual herb, and Ballard (1986) describes all three species of the complex in North and Central America as annuals. The Mandalay paper says "annual."

The paper runs 17 pages. The specimens were collected in Pyin Oo Lwin (Mandalay Region, Myanmar), and some were pressed as dried herbarium specimens. The images come in two plates: the first shows the habit and the inflorescence, the second shows five sections through the leaf blade, midrib, petiole, stem and root. The sections below look at what the specimen should be called, which anatomical claims hold up, and how the paper's internal contradictions affect anyone who wants to cite it.

## 2. Review method and citation details

The method has four steps and works for any species description:

1. Read the full text and copy each claim into a table, noting whether it comes from the Abstract, Results or Discussion.
2. Look up the name in the World Checklist of Vascular Plants (WCVP) through GBIF and record the date.
3. Check the anatomy against standard references: Evert (2006) for tissues and vascular bundles, Clark et al. (2018) for root structure, Fischer et al. (2019) for the cambium.
4. Check the taxonomy against Ballard (1986), Huang and Kao (2015), Kimball and Crawford (2004), Wu et al. (2023) and Wang et al. (2024).

Each claim is assigned one of the three ratings in Table 1.

**Table 1.** Rating scale for claims

| Rating | Used when | Example |
| --- | --- | --- |
| Consistent with the literature | matches standard sources and is internally consistent | stem has one ring of collateral bundles |
| Insufficient evidence | may be true, but the data cannot confirm it | bicollateral bundles in the midrib |
| Contradictory | conflicts with standard sources or with itself | "polyarch" root with a ring of phloem |

The PDF lists only the two authors and their department, with no journal, year, volume or pages. Myanmar's MERAL repository (meral.edu.mm) has a record for the paper, but it could not be accessed to confirm the year, so this review gives no year.

<div class="callout callout-example">
<p class="callout-title">Citing an undated source in APA 7</p>

(Ngu Wah Win & Min Htay Wai Linn, n.d.). Burmese names have no Western-style surname, so keep the full name.

</div>

## 3. Nomenclature and taxonomic position

### 3.1. Name and authority

The paper gives "*Bidens pilosa* var. *minor* (Blume) Sher., Bot. Gaz. 70. 1925." The WCVP record on GBIF gives the full name *B. pilosa* var. *minor* (Blume) Sherff, published in *Bot. Gaz.* 80: 387 (1925), with the status synonym of *B. pilosa* L. (WCVP, 2026). The authority should be written out as "Sherff," and the volume is 80; the paper does get the basionym, *B. sundaica* var. *minor* Blume, right.

Sources do not treat this name the same way. Catalogue of Life China (2013) lists var. *minor* as a synonym of *B. pilosa* var. *radiata* Sch.Bip. A GBIF search on December 25, 2026, found 21 datasets with this name at variety rank: 8 treat it as accepted, 11 as a synonym of *B. pilosa* L., 1 as a synonym of var. *radiata*, and 1 lists a malformed accepted name (GBIF.org, 2026; Figure 1). Many datasets copy from the same source, so the count shows how inconsistent the treatments are; it is not a vote.

![Status of B. pilosa var. minor in 21 GBIF datasets, queried December 25, 2026.](/vault-assets/bv-03-bidens-pilosa-hinh-thai-va-giai-phau-1-en-baed9ae0.webp)

**Figure 1.** Status of *B. pilosa* var. *minor* in 21 GBIF datasets, queried December 25, 2026.

The code below repeats both lookups with the GBIF Species API, using only the Python standard library. Dataset counts change over time, so record the query date when you cite them.

```python
import json
import urllib.parse
import urllib.request
from collections import Counter

API = "https://api.gbif.org/v1/species"

def fetch(url):
    with urllib.request.urlopen(url, timeout=60) as r:
        return json.load(r)

# 1) One specific record: the name in WCVP (usageKey 206719222)
name = fetch(f"{API}/206719222")
print(name["scientificName"], "|", name["taxonomicStatus"], "|",
      name.get("accepted"), "|", name.get("publishedIn"))

# 2) Every GBIF checklist that has this name at variety rank
q = urllib.parse.urlencode({"q": "Bidens pilosa var. minor",
                            "rank": "VARIETY", "limit": 200})
results = [x for x in fetch(f"{API}/search?{q}")["results"]
           if "minor" in x.get("scientificName", "")]
print("Datasets:", len({x["datasetKey"] for x in results}))
counts = Counter((x["taxonomicStatus"], x.get("accepted")) for x in results)
for (status, accepted_name), n in counts.most_common():
    print(n, status, accepted_name)
```

On December 25, 2026, the first line printed `Bidens pilosa var. minor (Blume) Sherff | SYNONYM | Bidens pilosa L. | Bot. Gaz. 80: 387 (1925)`. This leaves a checkable trail, in the spirit of [evaluating data sources](/en/blog/prepare-data-for-exploration/).

### 3.2. Heliantheae or Coreopsideae

The paper places the plant in tribe Heliantheae, following the systems of Hooker (1881) and Heywood and colleagues (1978), as cited in Ngu Wah Win and Min Htay Wai Linn (n.d.). Current molecular classification places *Bidens* in tribe Coreopsideae, a tribe of 21 genera. Kimball and Crawford (2004) used ITS sequences from representatives of 19 genera and found that several genera, *Bidens* among them, are not monophyletic. Recent genome studies all treat *Bidens* as a genus of Coreopsideae (Wu et al., 2023; Wang et al., 2024). Wang et al. (2024) also showed that *Dahlia*, *Cosmos* and *Bidens alba* share a whole-genome duplication (WGD-2) with other species in the Heliantheae alliance.

```mermaid
flowchart TB
    A["Sunflower family (Asteraceae)<br/>about 10% of flowering plant species"] --> B["Heliantheae alliance<br/>shared WGD-2 genome duplication"]
    B --> C["Tribe Coreopsideae<br/>21 genera"]
    B --> D["Tribe Heliantheae<br/>type genus Helianthus"]
    C --> E["Bidens<br/>not monophyletic"]
    C --> F["Cosmos, Dahlia"]
```

**Figure 2.** Position of *Bidens* within the Asteraceae, drawn from Kimball and Crawford (2004), Mandel et al. (2019) and Wang et al. (2024).

### 3.3. var. minor, B. pilosa or B. alba?

Ballard (1986) split the North and Central American populations formerly lumped as *B. pilosa* in Sherff's sense into three species: *B. odorata* (n = 12), *B. alba* (n = 24) and *B. pilosa* (n = 36). The three differ in ray floret length and width, outer involucral bract traits and leaf chalcones. Huang and Kao (2015) counted chromosomes in three varieties in Taiwan: var. *radiata* 2n = 48 (tetraploid), var. *minor* and var. *pilosa* 2n = 72 (hexaploid); hand crosses between var. *radiata* and the other two all failed. The count 2n = 72 corresponds to Ballard's n = 36 for *B. pilosa*, and 2n = 48 to n = 24 for *B. alba* (see also [polyploidy](/en/blog/dot-bien-nhiem-sac-the/)).

**Table 2.** Data from the Mandalay specimen compared with species-level criteria

| Criterion | Mandalay specimen | Used in | Still missing |
| --- | --- | --- | --- |
| Ray florets | 5–6, white, sterile, ligule 5–10 × 4–6 mm | Ballard (1986) | comparison with key thresholds |
| Outer involucral bracts | 8–10, spatulate, 3–5 × 1–2 mm | Ballard (1986) | same as above |
| Leaf chalcones | not analyzed | Ballard (1986) | chromatography of leaf extracts |
| Chromosome number | not counted | Ballard (1986); Huang and Kao (2015) | root-tip counts |
| Voucher specimen | pressed, no accession number | — | accession number, herbarium |

Without a chromosome count, chalcone data or a voucher number, the paper cannot decide between var. *minor*, *B. pilosa* in the narrow sense and *B. alba*. The ray floret measurements (white, ligule 5–10 mm) are exactly the kind of data Ballard's (1986) key uses, but the paper never sets them against the key's thresholds, so they cannot settle the name. The Taiwanese data also do not transfer directly to Myanmar: the same variety name in two regions may refer to different populations.

## 4. Morphology

A four-angled stem, decussate leaves (each pair rotated 90° from the pair below) and compound leaves are all traits consistent with *Bidens*.

The leaf terminology is where things get tricky. The Results say "ternately divided into tri to pentapinnate compound," while the Abstract says "trifoliolate." "Trifoliolate" means exactly three leaflets, whereas "pentapinnate" literally means pinnately divided five times. The reading that fits the paper's measurements of terminal and lateral leaflets is a compound leaf with 3–5 leaflets; this is an interpretation, since the paper has no photograph of a single leaf.

The paper calls the fruit both an "achene" and a "cysela" (correctly spelled *cypsela*). The achene is four-angled, with a pappus of 2–4 retrorsely barbed awns. These clinging fruits are why *Bidens* species have English names such as Spanish needles and beggar's ticks (Bartolome et al., 2013). *B. pilosa* also has heteromorphic achenes: those in the center of the head are dark brown, long and bear four stiff awns; those at the edge are black and shorter; the central achenes germinate better and tolerate osmotic stress better (K. Zhang et al., 2019). The paper describes the fruit as "black, 6–10 mm long" without separating the two types.

The Discussion also contains the sentence "all leaves are simple but leaves of *Bidens* … are compound," which only makes sense when several species are being compared (see Section 6).

## 5. Anatomy

### 5.1. Leaf blade

The paper itself compares the leaf blade with Metcalfe and Chalk (1950): a dorsiventral leaf, anomocytic stomata more numerous on the lower surface, multicellular multiseriate non-glandular hairs, and veins with a parenchymatous bundle sheath and bundle-sheath extensions (Metcalfe & Chalk, 1950, as cited in Ngu Wah Win & Min Htay Wai Linn, n.d.). One layer of palisade on the upper side and 3–5 layers of spongy mesophyll on the lower side is the textbook dorsiventral pattern. These traits are rated consistent, with the caveat that the comparison with the reference book is the paper's own.

The contradiction lies in the bundle type. The Results call the leaf-blade bundles "bicollateral type," yet the same paragraph describes xylem on the upper side and phloem on the lower side, which is a collateral arrangement; the Discussion says "collateral type." The "bicollateral" claim for the leaf blade is therefore rated contradictory.

### 5.2. Midrib and petiole: bicollateral bundles

The midrib has 4–9 bundles and the petiole 6–12, arranged in a crescent and described as bicollateral and open, with a cambium 2–4 layers thick. A bicollateral bundle has phloem on both the outer and the inner side of the xylem (Evert, 2006). Phloem on the inner side of the xylem was described in the stems and roots of dicots as early as the late 19th century (Scott & Brebner, 1891). The pumpkin stem is the classic example (Dannenhoffer et al., 2001); you can compare pumpkin bundles in the [article on leaf, stem and root anatomy](/en/blog/giai-phau-la-than-re-cay-mot-la-mam-va-hai-la-mam/) with the paper's plates.

The paper quotes Metcalfe and Chalk as saying that Asteraceae petioles have "an arc of phloem around the inner edge of the xylem"; this is a secondhand quotation that could not be checked against the book. Akhtar et al. (2022) surveyed petioles of 15 Asteraceae species, but their abstract does not mention bicollateral bundles. The paper's images are small, with no arrows pointing to inner phloem. Rating: insufficient evidence.

### 5.3. Stem

The stem has 16–23 collateral bundles in a discontinuous ring, a large parenchymatous pith, collenchyma beneath the epidermis and crescent-shaped sclerenchyma caps outside the phloem. The paper cites Metcalfe and Chalk for herbaceous Asteraceae stems having a single ring of collateral bundles. This stem type resembles the sunflower stem, from the same family: one ring of separate bundles, phloem outside, xylem inside, large pith (Evert, 2006). Rating: consistent.

The "3–5-layered cambium" between xylem and phloem is the fascicular cambium of an open bundle (Evert, 2006). The paper describes no interfascicular cambium or secondary xylem, so there is no basis for saying the stem has undergone secondary growth. A "distinct" endodermis in the stem is cited from Pandey and Chadha (1993), but the paper used no specific stain to distinguish the endodermis from the innermost cortical layer, so this claim is rated insufficient evidence.

### 5.4. Root

A primary dicot root has alternating xylem and phloem with an X-shaped xylem core; the endodermis is found only in roots and controls what enters the vascular tissue; the pericycle is the outermost layer of the vascular cylinder (Clark et al., 2018). The paper describes something quite different: a "polyarch" stele, "collateral" bundles, xylem as a "continuous cylinder" arranged in a "radiate group," and 5–8 layers of phloem surrounding the xylem in a ring; the cortex is only 3–4 layers thick, the pericycle is a continuous 3–5-layered sclerenchyma, and there is no mention of an endodermis.

A solid xylem core is not a problem in itself, since primary dicot roots also have one. The problem is the continuous ring of phloem and the "collateral" label. Polyarch means many xylem poles alternating with many phloem strands; if the phloem forms one continuous ring, there are no poles left to count.

A more plausible hypothesis is that the root segment sectioned had already undergone secondary growth. The cambium produces secondary xylem inward and secondary phloem outward (Fischer et al., 2019), so a section would show a large xylem cylinder in the center with a ring of phloem around it. In roots, pericycle divisions contribute to forming the cambium and periderm (Y. Zhang et al., 2022), so the "sclerenchymatous pericycle" could be secondary tissue. The "radiate group" could be rows of xylem separated by rays radiating from the center, a hallmark of secondary xylem (Evert, 2006). This remains a hypothesis; testing it would require images of a young root segment near the tip.

The measurements also support this reading. The unit symbols for the anatomical measurements were lost in the PDF (most likely µm), but the ratio of two measurements from the same section does not depend on the unit.

```python
import pandas as pd

# Measurements taken from the paper (unit lost in the PDF, most likely µm)
m = pd.DataFrame({
    "organ": ["root", "root", "stem"],
    "part":  ["xylem cylinder", "vascular region", "pith"],
    "part_min":  [625.0, 875.0, 1000.0],
    "part_max":  [1312.5, 1875.0, 2125.0],
    "whole_min": [1162.5, 1162.5, 2125.0],   # diameter of the whole organ (stem: tangential diameter)
    "whole_max": [1750.0, 1750.0, 3687.5],
})

# Unit-free ratios: compare low end with low end, high end with high end
m["ratio_min"] = (m["part_min"] / m["whole_min"]).round(2)
m["ratio_max"] = (m["part_max"] / m["whole_max"]).round(2)
# A part larger than the organ that contains it signals a data error
m["exceeds_whole"] = m["part_max"] > m["whole_max"]
print(m[["organ", "part", "ratio_min", "ratio_max", "exceeds_whole"]].to_string(index=False))
```

The xylem cylinder takes up about 0.54–0.75 of the root diameter; the stem pith takes up 0.47–0.58 of the stem diameter. Add the phloem ring and the thin cortex, and vascular tissue fills almost the entire root cross-section, which matches diagram D better than diagram C in Figure 3. The "vascular region" row gives a ratio of 1.07: the upper end of the vascular region (1875) exceeds the upper end of the root diameter (1750), which is impossible if both were measured on the same section. This rough check is enough to rule the measurements out for quantitative analysis.

![Four arrangements of vascular tissue: (A) collateral bundle, (B) bicollateral bundle, (C) primary dicot root, (D) root after secondary growth](/vault-assets/bv-03-bidens-pilosa-hinh-thai-va-giai-phau-2-en-405d76cf.webp)

**Figure 3.** Four arrangements of vascular tissue: (A) collateral bundle, (B) bicollateral bundle, (C) primary dicot root, (D) root after secondary growth. Original diagrams drawn from Evert (2006), Clark et al. (2018) and Fischer et al. (2019); not to scale.

### 5.5. Maceration

The paper lists the components of the xylem (vessels, tracheids, fibers, parenchyma) and phloem (sieve tubes, companion cells, parenchyma, fibers) but gives no images of macerated cells and no counts. Table 3 summarizes the ratings.

**Table 3.** 12 anatomical claims and their ratings

| # | Claim | Rating | Reason |
| --- | --- | --- | --- |
| 1 | Dorsiventral leaf, 1 palisade layer | Consistent | matches the Asteraceae description cited |
| 2 | Anomocytic stomata | Consistent | same as above |
| 3 | Multicellular multiseriate hairs | Consistent | same as above |
| 4 | Parenchymatous bundle sheath | Consistent | same as above |
| 5 | Leaf-blade bundles "bicollateral" | Contradictory | same paper describes them as collateral |
| 6 | Midrib with 4–9 bicollateral bundles | Insufficient | images do not show inner phloem |
| 7 | Petiole with 6–12 bicollateral bundles | Insufficient | same as above |
| 8 | Stem with one ring of 16–23 collateral bundles | Consistent | matches herbaceous Asteraceae stems |
| 9 | Stem with a distinct endodermis | Insufficient | no confirming stain |
| 10 | Polyarch root with a phloem ring | Contradictory | conflicts with primary root structure |
| 11 | Root without an endodermis | Insufficient | primary roots have an endodermis |
| 12 | Vascular components by maceration | Insufficient | no images, no counts |

## 6. Internal contradictions and reporting quality

A full read also turns up contradictions that need no outside reference to spot:

1. The running header reads "Study on some members of Sub-family Panicoideae," a subfamily of the grasses.
2. The Abstract calls the leaves "trifoliolate" and says ray and disc florets are both bisexual; the Results give 3–5 leaflets and sterile ray florets.
3. The Abstract contradicts itself on the endodermis within one sentence: "inconspicuous only in roots," then "conspicuous in stem and root."
4. Leaf-blade bundles: bicollateral in the Results, collateral in the Discussion.
5. The Discussion refers to "four species" and "all species," though the paper covers only one.
6. The Introduction calls the Asteraceae the second-largest family and, a few lines later, the largest; it cites 900 genera and 13,000 species, then 1,000 genera and 8,000 species, with no modern figure.
7. The list of 11 tribes following Hooker mixes in subfamily-style names such as Asteroideae and Inuloideae.
8. Sections are said to be "0.5–1 mm" thick, many times the cell sizes the paper itself measures; this may be a unit error.
9. The material was preserved in 50% ethanol, yet FAA is said to have been used for fixation after sectioning and maceration.
10. "Jaffery (1917)" is missing from the reference list; "Johnson (1940)" appears where the reference list has Johansen (1940).
11. "Bogor (1999, 2002)" is cited as if it were an author, but Bogor is a city in Indonesia, most likely the place of publication.
12. The anatomical measurements lack unit symbols, sample size n, means or standard deviations, while comparable studies such as Akhtar et al. (2022) report means ± standard deviation.

Points 1 and 5, together with the "all leaves are simple" sentence, suggest that part of the text was carried over from a multi-species manuscript. These errors do not invalidate the whole paper, but they show it did not go through careful peer review.

## 7. Discussion and recommendations

The paper still has value as a qualitative description of a *B. pilosa* population from the Mandalay region, with images of all five organs. If you are doing a similar descriptive study:

- Record the voucher number and the herbarium where it is deposited (see [collecting and pressing specimens](/en/blog/thuc-vat-bac-cao-thu-mau-va-dinh-loai-ardisia-sp/)).
- Count chromosomes or use DNA to decide between *B. pilosa* and *B. alba* (Ballard, 1986; Huang & Kao, 2015; Wu et al., 2023).
- Photograph sections with a scale bar and use arrows to point out each tissue, especially inner phloem.
- Report measurements with n, mean, standard deviation and units.
- Photograph both young and old roots, noting the distance from the root tip.
- Compare your results with the anatomical and chemical study of three *Bidens* species by Sabedotti et al. (2026).

In the *Botany* series, [article 01](/en/blog/giai-phau-la-than-re-cay-mot-la-mam-va-hai-la-mam/) reads self-made slides, [article 02](/en/blog/thuc-vat-bac-thap-tao-va-vong-doi-xen-ke-the-he/) moves on to algae, and this article reads someone else's paper. The standard stays the same: every claim needs something visible in an image or a source that can be checked.

## 8. Conclusion

The correct name is *Bidens pilosa* var. *minor* (Blume) Sherff, *Bot. Gaz.* 80: 387 (1925), treated by WCVP as a synonym of *B. pilosa* L.; *Bidens* belongs to tribe Coreopsideae. Whether the Mandalay specimen is *B. pilosa* in the narrow sense or *B. alba*, the paper does not have the data to say. The leaf and stem descriptions are usable, the bicollateral bundles need better images, and the root description should be read as that of a root after secondary growth.

If you need to cite this paper, cite the Results rather than the Abstract, give the name as WCVP has it along with your GBIF query date, and leave out the anatomical measurements that lost their units.

## Frequently asked questions

**What is a bicollateral vascular bundle?** It is a bundle with phloem on both sides of the xylem, outer and inner (Evert, 2006); the pumpkin stem is the classic example (Dannenhoffer et al., 2001).

**Is *Bidens pilosa* an annual or a perennial?** Sources disagree: Bartolome et al. (2013) and Wu et al. (2023) call it a perennial, while K. Zhang et al. (2019) and Ballard (1986) call it an annual.

**How do *Bidens pilosa* and *Bidens alba* differ?** According to Ballard (1986), they differ in chromosome number (*B. alba* n = 24, *B. pilosa* n = 36), ray florets, outer involucral bracts and leaf chalcones. Anatomy and histochemistry can also separate the two, along with *B. subalternans* (Sabedotti et al., 2026).

## References

Akhtar, A., Ahmad, M., Mahmood, T., Khan, A. M., Arfan, M., Abbas, Q., Zafar, M., Sultana, S., Batool, R., Fatima, A., Khan, S., Aman Ullah, S., & Khan, A. (2022). Microscopic characterization of petiole anatomy of Asteraceous taxa of Western Himalaya-Pakistan. *Microscopy Research and Technique, 85*(2), 591–606. https://doi.org/10.1002/jemt.23933

Ballard, R. (1986). *Bidens pilosa* complex (Asteraceae) in North and Central America. *American Journal of Botany, 73*(10), 1452–1465. https://doi.org/10.1002/j.1537-2197.1986.tb10891.x

Bartolome, A. P., Villaseñor, I. M., & Yang, W.-C. (2013). *Bidens pilosa* L. (Asteraceae): Botanical properties, traditional uses, phytochemistry, and pharmacology. *Evidence-Based Complementary and Alternative Medicine, 2013*, Article 340215. https://doi.org/10.1155/2013/340215

Catalogue of Life China. (2013). *Bidens pilosa* var. *minor* (Blume) Sherff [Name record, 2013 Annual Checklist, accessed via GBIF]. https://www.gbif.org/species/114487141

Clark, M. A., Douglas, M., & Choi, J. (2018). *Biology 2e* (Section 30.3: Roots). OpenStax. https://openstax.org/books/biology-2e/pages/30-3-roots

Dannenhoffer, J. M., Suhr, R. C., & Thompson, G. A. (2001). Phloem-specific expression of the pumpkin fruit trypsin inhibitor. *Planta, 212*(2), 155–162. https://doi.org/10.1007/s004250000405

Evert, R. F. (2006). *Esau's plant anatomy: Meristems, cells, and tissues of the plant body: Their structure, function, and development* (3rd ed.). Wiley. https://doi.org/10.1002/0470047380

Fischer, U., Kucukoglu, M., Helariutta, Y., & Bhalerao, R. P. (2019). The dynamics of cambial stem cell activity. *Annual Review of Plant Biology, 70*, 293–319. https://doi.org/10.1146/annurev-arplant-050718-100402

GBIF.org. (2026). *Species search: "Bidens pilosa var. minor", rank variety* [Data set query, accessed 25 December 2026]. https://api.gbif.org/v1/species/search?q=Bidens%20pilosa%20var.%20minor&rank=VARIETY

Huang, Y.-L., & Kao, W.-Y. (2015). Chromosome numbers of populations of three varieties of *Bidens pilosa* in Taiwan. *Botanical Studies, 56*, Article 23. https://doi.org/10.1186/s40529-015-0107-5

Kimball, R. T., & Crawford, D. J. (2004). Phylogeny of Coreopsideae (Asteraceae) using ITS sequences suggests lability in reproductive characters. *Molecular Phylogenetics and Evolution, 33*(1), 127–139. https://doi.org/10.1016/j.ympev.2004.04.022

Lê, L. S., Lê, T. H., Nguyễn, Q. M., Hồ, X. A. V., Trần, T. M., Nguyễn, V. T., Nguyễn, Đ. G. C., Lê, T. T., Lê, T. M. L., & Trần, T. V. T. (2022). Thành phần hóa học và hoạt tính chống oxy hóa của các dịch chiết từ hoa xuyến chi (*Bidens pilosa*) [Chemical composition and antioxidant activity of extracts from *Bidens pilosa* flowers]. *Hue University Journal of Science: Natural Science, 131*(1C), 35–45. https://doi.org/10.26459/hueunijns.v131i1C.6670

Mandel, J. R., Dikow, R. B., Siniscalchi, C. M., Thapa, R., Watson, L. E., & Funk, V. A. (2019). A fully resolved backbone phylogeny reveals numerous dispersals and explosive diversifications throughout the history of Asteraceae. *Proceedings of the National Academy of Sciences, 116*(28), 14083–14088. https://doi.org/10.1073/pnas.1903871116

Ngu Wah Win, & Min Htay Wai Linn. (n.d.). *Morphological and anatomical study of Bidens pilosa var. minor (Blume.) Sher. from tribe Heliantheae* [Unpublished manuscript]. Department of Botany, University of Mandalay.

Sabedotti, C., da Silveira, I., Migacz, I. P., Cruz, L. S., Ventura, A. C. T., Farago, P. V., Mondin, C. A., Raman, V., de Brito, E. S., Ribeiro, P. R. V., Beltrame, F. L., & Manfron, J. (2026). Exploring anatomical and chemical markers to characterize and differentiate among *Bidens* species. *Revista Brasileira de Farmacognosia, 36*, Article 47. https://doi.org/10.1007/s43450-026-00759-8

Scott, D. H., & Brebner, G. (1891). On internal phloëm in the root and stem of dicotyledons. *Annals of Botany, os-5*(3), 259–300. https://doi.org/10.1093/oxfordjournals.aob.a090640

Wang, H., Xu, D., Jiang, F., Wang, S., Wang, A., Liu, H., Lei, L., Qian, W., & Fan, W. (2024). The genomes of *Dahlia pinnata*, *Cosmos bipinnatus*, and *Bidens alba* in tribe Coreopsideae provide insights into polyploid evolution and inulin biosynthesis. *GigaScience, 13*, Article giae032. https://doi.org/10.1093/gigascience/giae032

World Checklist of Vascular Plants. (2026). *Bidens pilosa* var. *minor* (Blume) Sherff [Name record, accessed via GBIF on 25 December 2026]. https://www.gbif.org/species/206719222

Wu, X., Jiang, M., Liu, M., Wang, B., Yu, Q., Chen, H., Wang, L., & Liu, C. (2023). Analysis of the complete plastomes of *Bidens pilosa* L. 1753 (Asteraceae, Coreopsideae) from Beijing, China reveals high genetic diversity and possible misidentifications. *Mitochondrial DNA Part B, 8*(5), 612–618. https://doi.org/10.1080/23802359.2023.2189979

Zhang, K., Yao, L., Zhang, Y., & Tao, J. (2019). Achene heteromorphism in *Bidens pilosa* (Asteraceae): Differences in germination and possible adaptive significance. *AoB Plants, 11*(3), Article plz026. https://pmc.ncbi.nlm.nih.gov/articles/PMC6545624/

Zhang, Y., Umeda, M., & Kakimoto, T. (2022). Pericycle cell division competence underlies various developmental programs. *Plant Biotechnology, 39*(1), 29–36. https://doi.org/10.5511/plantbiotechnology.21.1202a
