---
title: 'Trametes polypores in Cat Ba: description, genus-level ID, and white-rot decay'
type: article
tags:
  - article
  - biology
  - mycology
  - polypore
  - white-rot
section: Sinh học
folder: Sinh học / Biology Project and Lab Report / Biological Field Study
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Sinh học/BV - 08 - Thực vật bậc thấp - Nấm
  Trametes (EN).md
url: /en/blog/thuc-vat-bac-thap-nam-tao-mau-nam-trametes-sp/
topic: biology
updated: '2026-12-26'
date: '2026-12-26'
status: draft
order: 8
lang: en
translationUrl: /blog/thuc-vat-bac-thap-nam-tao-mau-nam-trametes-sp/
translationTitle: 'Nấm lỗ Trametes ở Cát Bà: mô tả, định loại đến chi và vai trò nấm mục trắng'
description: >-
  A Trametes polypore on rotting wood in Cat Ba National Park: counting pores/mm
  from photos, look-alikes, why ITS falls short, and how white rot breaks down
  lignin.
isIndex: false
---
*Trametes* is a genus of polypores that cause white rot in hardwood; its best-known species, *T. versicolor* (turkey tail), has a cream to ash-gray pore surface with 4–5 pores per mm (Núñez & Ryvarden, 2001). A fan-shaped bracket fungus growing in tiers on a dead branch along the trail to Ngu Lam Peak in Cat Ba National Park, northern Vietnam, on July 3, 2023, looked a lot like that species, but its pore surface was brown and a photo-based estimate gave only about 3 pores per mm. This article walks through the field description, how to count pores from a photo with a ruler in frame, a table for separating look-alike groups, why the ITS barcode is not enough, and why the GPS elevation disagrees with a digital elevation model. The last part summarizes how white-rot fungi break down lignin. It is written for students heading out on field courses and for anyone new to identifying macrofungi.

<div class="callout callout-note">
<p class="callout-title">Quick summary</p>

- Specimen: a stalkless polypore with fan-shaped, concentrically zoned caps in tiers on a dead branch; recorded as *Trametes* sp.
- From the photo: about 3.0 pores/mm and a brown pore surface; *T. versicolor* has 4–5 pores/mm and a cream pore surface.
- Getting to species requires spores, hyphal system, a section through the flesh, and multi-marker DNA.
- GPS recorded 80 m, the DEM gives about 105 m; report both with their sources.
- *Trametes* breaks down lignin with LiP, MnP, and laccase.

</div>

## 1. What Trametes and white-rot polypores are

Polypores are basidiomycetes (Basidiomycota) whose spore-bearing layer lines tiny tubes that open on the underside of the fruiting body as pores. Most of them live on wood. Older classification schemes lumped fungi in with the "lower plants," although fungi are now recognized as a kingdom of their own.

Wood-decay fungi are split into white rot, brown rot, and soft rot (Martínez et al., 2005). Brown-rot fungi mostly take the cellulose and hemicellulose and only modify the lignin. According to Janusz et al. (2017), only white-rot fungi break lignin down completely to CO₂ and water, and more than 90% of known wood-rotting basidiomycetes work this way. The line is not absolute: across 33 basidiomycete genomes, Riley et al. (2014) found species that lack lignin-degrading peroxidases and still degrade lignin.

*Trametes* has stalkless, fan-shaped fruiting bodies that grow singly or in overlapping tiers, usually with a zoned upper surface; the pore surface is white, cream, or pale gray; the hyphal system is trimitic (three hyphal types); and there are no cystidia (Núñez & Ryvarden, 2001). The boundaries of the genus are being redrawn. Using five markers (nLSU, ITS, RPB1, RPB2, TEF1), Justo and Hibbett (2011) found a trametoid clade that holds most of *Trametes* along with *Lenzites*, *Pycnoporus*, and *Coriolopsis polyzona*, and proposed calling the whole clade *Trametes*. Within the *T. versicolor* complex, ITS varies too little to separate the species clearly (Carlson et al., 2014). In Vietnam, one specimen of *Trametes* in the broad sense was misidentified because the reference sequences in GenBank carried the wrong labels; it turned out to be *Cubamyces menziesii* (Lücking et al., 2020).

The article answers four questions: what the field sheet and photos recorded, how far the identification can honestly go, why the elevations disagree, and how the fungus breaks down wood. For background on the field course, see the [Cat Ba overview](/en/blog/tong-quan-thuc-tap-thien-nhien-cat-ba-2023/).

## 2. Site and methods

### 2.1. Collection site

The specimen was collected on the trail to Ngu Lam Peak, Cat Ba National Park, on July 3, 2023, at 20°47'44" N, 106°59'50" E, at 80 m elevation by GPS. The trail crosses steep limestone slopes full of sharp karst pinnacles, with moist soil under a layer of dry leaves, beneath tropical moist evergreen forest. The day before was sunny at 35–40 °C; on the collection day it was lightly sunny at 30–35 °C.

### 2.2. Field sheet and photos

The macrofungus field sheet covers three groups: habitat, taxonomic placement, and morphology. The specimen was photographed on its substrate next to a millimeter ruler, then removed and photographed from both the upper side and the pore side.

**Table 1.** Field sheet for the polypore on the Ngu Lam trail

| Item | Record |
|---|---|
| Coordinates, elevation | 20°47'44" N, 106°59'50" E; 80 m (GPS) |
| Phylum / Class / Order / Family | Basidiomycota / Agaricomycetes / Polyporales / Polyporaceae |
| Genus | *Trametes* |
| Substrate | branch, rotting wood |
| Cap | fan-shaped, 4.5 × 5 cm, 1–3 mm thick |
| Cap surface, margin | brown, concentric zones darkening toward the base; wavy, light-brown margin |
| Flesh | woody; no distinct odor recorded |
| Stalk | absent |
| Spores | no data |
| Abundance | very abundant on one branch |

### 2.3. Re-measuring from photos

Cap size was measured by hand on three photos, each scaled from the 1 cm and 5 cm marks visible in that photo.

Pores per mm were estimated on the pore-surface photo with a two-dimensional Fourier spectrum. The image scale came from the period of the millimeter marks: 18.9 px/mm. The pore surface was split into 128 × 128 px tiles (about 6.8 mm on a side); for each of 106 valid tiles, the power spectrum was computed and averaged by radius to find the dominant period.

The trap is in converting period to pore count. When pores sit close to a hexagonal lattice, the dominant period is the spacing between rows of pores, which is only √3/2 (about 0.87) of the center-to-center distance. Taking 1/period directly overcounts by about 15%. The code below tests the method on a simulated image with exactly 3 pores per mm:

```python
import numpy as np

def simulated_pore_surface(d_mm=1/3, px_per_mm=19, n=256, r_pore=0.35, seed=1):
    """Simulated pore surface: dark pores on a near-hexagonal lattice, centers d_mm apart."""
    rng = np.random.default_rng(seed)
    d = d_mm * px_per_mm                      # center-to-center distance (px)
    yy, xx = np.mgrid[0:n, 0:n].astype(float)
    img = np.full((n, n), 200.0)              # bright pore walls
    for j, y in enumerate(np.arange(-d, n + d, d * np.sqrt(3) / 2)):
        for x in np.arange(-d, n + d, d) + (j % 2) * d / 2:
            cx, cy = x + rng.normal(0, 0.08 * d), y + rng.normal(0, 0.08 * d)
            img[(xx - cx) ** 2 + (yy - cy) ** 2 < (r_pore * d) ** 2] = 60.0
    return img + rng.normal(0, 15, img.shape)  # add image noise

def dominant_period(tile, pad=512):
    """Dominant period (px) of a square image tile, from the radially averaged power spectrum."""
    n = tile.shape[0]
    tile = (tile - tile.mean()) * np.outer(np.hanning(n), np.hanning(n))
    P = np.abs(np.fft.fftshift(np.fft.fft2(tile, s=(pad, pad)))) ** 2
    yy, xx = np.indices(P.shape) - pad // 2
    r = np.rint(np.hypot(yy, xx)).astype(int)
    spectrum = np.bincount(r.ravel(), P.ravel()) / np.bincount(r.ravel())
    lo, hi = pad // 12, pad // 3              # search periods of 3–12 px only
    k = lo + np.argmax(spectrum[lo:hi])
    return pad / k

px_per_mm = 19
img = simulated_pore_surface(d_mm=1/3, px_per_mm=px_per_mm)   # exactly 3 pores/mm
period = np.median([dominant_period(img[y:y + 128, x:x + 128])
                    for y in (0, 64, 128) for x in (0, 64, 128)])
freq = px_per_mm / period                    # "pore rows" per mm
pores_mm = freq * np.sqrt(3) / 2             # hexagonal-lattice correction
print(f"Dominant period: {period:.2f} px")
print(f"1/period       : {freq:.2f} /mm (overcounts if read as pores/mm)")
print(f"Corrected      : {pores_mm:.2f} pores/mm (true value: 3.00)")
# Dominant period: 5.45 px
# 1/period       : 3.49 /mm (overcounts if read as pores/mm)
# Corrected      : 3.02 pores/mm (true value: 3.00)
```

The direct method gives 3.49/mm and the corrected one gives 3.02, close to the true value. Real pores are not arranged in a perfect hexagon, so the true number may fall between the two. A photo-based estimate is only a screen; the figure that goes into a description should come from counting under a hand lens.

### 2.4. Elevation, and what was not done

Elevation was read from Copernicus DEM GLO-30 (pixels of about 29 × 31 m at this latitude) at the pixel containing the point and in the surrounding 3 × 3 and 5 × 5 windows; the EGM2008 geoid height was looked up with GeoidEval (Karney, n.d.). Two other points from the same field course were read the same way.

The specimen was not kept as a numbered voucher. No microscope sections were made, spores were not measured, no KOH test was run, and no DNA was extracted.

## 3. Results

The fruiting body was stalkless, attached directly to the rotting branch, with many fan-shaped caps in tiers. The upper surface was reddish brown, with zones darkening toward the base and fine fibers radiating outward; the margin was thin, wavy, and paler. The underside was the pore surface: pores round to angular, with fairly thick walls, clearly visible to the naked eye next to the millimeter marks. The pore surface was brown to light brown, paler in a band near the margin, with many patches of soil stuck to it.

**Table 2.** Measurements: field sheet vs. re-measured from photos

| Character | Field sheet | From photos |
|---|---|---|
| Cap size | 4.5 × 5 cm | about 3.7–4.2 × 4.2–5.1 cm |
| Thickness | 1–3 mm | not measurable |
| Pores/mm | not recorded | 3.0 (IQR 2.8–3.2) after correction; 3.4 (IQR 3.3–3.7) if taken directly |
| Pore surface color | not recorded | brown to light brown, paler near the margin |

The measurements vary because the specimen and the ruler were not in the same plane.

![(A) A patch of pore surface cropped from the field photo](/vault-assets/bv-08-thuc-vat-bac-thap-nam-trametes-1-en-3ba765ab.webp)
*Figure 1. (A) A patch of pore surface cropped from the field photo; the 2 mm bar is scaled from the ruler in the photo. (B) Pores per mm estimated on 106 image tiles, corrected for the hexagonal lattice; the blue band is the 4–5 pores/mm of T. versicolor, and the dashed line is the 3 pores/mm threshold in the East Asian Trametes key (Núñez & Ryvarden, 2001).*

**Table 3.** GPS and Copernicus DEM GLO-30 elevations (m)

| Point | GPS | DEM, pixel | DEM, 3 × 3 window |
|---|---|---|---|
| Fungus site | 80 | 104.5 | 101.7–117.6 |
| Trung Trang Cave | 50 | 63.1 | 53.4–79.2 |
| Crow sighting | 20–30 | 30.3 | 28.9–34.3 |

At the fungus site, the DEM reads about 25 m higher than the GPS; the [Cat Ba satellite map](/projects/virtual-lab/), built from the same DEM and interpolated on a 50 m grid, gives about 107 m. The 5 × 5 pixel window (about 150 × 150 m) spans 87.5 to 149.2 m. The EGM2008 geoid height here is −24.15 m.

![GPS and Copernicus DEM GLO-30 elevations at three points](/vault-assets/bv-08-thuc-vat-bac-thap-nam-trametes-2-en-f5d422c2.webp)
*Figure 2. GPS and Copernicus DEM GLO-30 elevations at three points; black bars show the elevation range within the 3 × 3 pixel window.*

## 4. Discussion

### 4.1. How well the specimen fits Trametes

A stalkless fruiting body, thin and tough caps with concentric zones, tiered growth on rotting wood, and a fairly even pore surface of small pores. That combination matches the genus description in Núñez and Ryvarden (2001) and is enough to record the genus in the field.

Against *T. versicolor*, three points do not fit. Pore surface color: that species has a cream to ash-gray pore surface, while this specimen is brown. Age or drying, soil contamination, or a different taxon could all explain it. The paler band near the margin hints that age and dirt play some part, but the photo cannot settle it.

Pore count: about 3 vs. 4–5 pores per mm. The first couplet of the East Asian *Trametes* key separates a group with 1–3 pores per mm (or lamellate to labyrinthine hymenophores) from a group with 3–8 per mm (Núñez & Ryvarden, 2001). The specimen sits right on the boundary, so a slightly off count sends it down a different branch of the key.

Characters not yet observed: *T. versicolor* has a velvety upper surface, and its cream flesh has a thin black layer just under the hairy layer (Núñez & Ryvarden, 2001). The photos are not close enough to show the hairs, and no longitudinal section was cut to look for the black layer. Both checks take only a hand lens and a razor blade and can be done the same day.

### 4.2. Separating it from look-alikes

**Table 4.** Differential diagnosis

| Group | Underside | Underside color | Other characters | Vs. specimen |
|---|---|---|---|---|
| *T. versicolor* | pores round to angular, 4–5/mm | cream to ash-gray | velvety upper surface; black layer under the hairs; spores 5–6 × 1.5–2 µm | color and pore count don't fit |
| *Trichaptum* | pores, toothed or lamellate | light brown to violet | two-layered flesh, lower layer dense and dark | not ruled out |
| *Stereum* (Stereaceae) | smooth or tuberculate, no pores | various | also causes white rot | ruled out |
| *Lenzites* | lamellate to labyrinthine | white to pale yellow | from above, looks very like some *Trametes* | ruled out |
| *Pycnoporus* | pores, 3–4/mm | orange-red to cinnabar | upper surface and flesh also orange-red | ruled out |
| *Cubamyces* | pores | see Lücking et al. (2020) | once mistaken for *Trametes* in Vietnam | needs DNA |

Sources: Núñez and Ryvarden (2001) for *T. versicolor*, *Trichaptum*, *Lenzites*, and *Pycnoporus*; Xu et al. (2025) for Stereaceae; Lücking et al. (2020) for *Cubamyces*.

*Stereum* can also form caps on wood and cause white rot, but genera in Stereaceae have a smooth or tuberculate hymenophore with no pores (Xu et al., 2025); flip the specimen over and it is ruled out. *Trichaptum* is harder. Its hymenophore is light brown to violet when actively growing (Núñez & Ryvarden, 2001), so a brown pore surface is not enough to exclude it. You have to cut the cap lengthwise and see whether the flesh has two layers with a dark lower one.

*Lenzites* and *Pycnoporus* now sit inside the trametoid clade (Justo & Hibbett, 2011), but they are still easy to separate in the field: one has a lamellate underside, the other is orange-red from the upper surface through the flesh. *Cubamyces* can only be told apart with DNA.

### 4.3. The ITS barcode: necessary but not sufficient

The ITS region of nuclear ribosomal DNA is the standard barcode for fungi, proposed by a large consortium of mycologists (Schoch et al., 2012). For *Trametes*, ITS is still worth sequencing, but on its own it falls short. Carlson et al. (2014) found that ITS varies too little to separate the species of the *T. versicolor* complex (*T. versicolor* in the strict sense, *T. ochracea*, *T. pubescens*, *T. ectypa*); three protein-coding genes, TEF1, RPB1, and RPB2, separated them better.

The Vietnamese case shows a second risk. When Lücking et al. (2020) identified a specimen of *Trametes* in the broad sense with BLAST, the correct name was not among the top hits, mainly because many GenBank reference sequences carried the wrong labels. The authors recommend analyzing sequences in a phylogenetic tree rather than accepting the top hit, sorting hits by percent identity rather than Total score or E value, and letting third parties re-annotate mislabeled sequences.

```mermaid
flowchart TB
    A[Field: stalkless, zoned cap, even pores] --> B[Record genus: Trametes sp.]
    B --> C[Hand lens, section: pores/mm, hairs, black layer]
    C --> D[Microscope: hyphal system, spores]
    D --> E[DNA: ITS plus TEF1, RPB1, or RPB2]
    E --> F[Tree with label-checked references]
    F --> G[Assign species name]
```

For the Cat Ba specimen, the data stop at the second box.

### 4.4. Elevation: 80 m or about 105 m

The roughly 25 m gap has at least four sources. First, Copernicus DEM is a digital surface model (DSM) that includes buildings and vegetation; its nominal absolute vertical accuracy is better than 4 m at the 90% level, averaged globally, with local deviations (Airbus Defence and Space, 2022). DEM measurement error alone is unlikely to produce 25 m. The forest canopy may contribute a good deal, since a DSM measures the top of the canopy, but there is no canopy-height measurement at this point to say how much.

Second, phone GPS is off by about 2–4 m horizontally in the open and by 3–20 m under broadleaf forest in leaf (Tomaštik et al., 2017, as cited in Chapman & Wieczorek, 2020); elevation error is typically 2–3 times the horizontal error (Chapman & Wieczorek, 2020).

Third, karst terrain: within the 5 × 5 pixel window, elevation spans 87.5–149.2 m, so a horizontal error of a few tens of meters is enough to shift the DEM reading by more than ten meters.

Fourth, the vertical datum. GPS directly measures only height above the ellipsoid; height above sea level requires subtracting the geoid height (Chapman & Wieczorek, 2020), and the DEM uses the EGM2008 geoid (Airbus Defence and Space, 2022; Pavlis et al., 2012). If the device recorded ellipsoidal height, the height above the geoid would be about 80 + 24 ≈ 104 m, very close to the DEM pixel. That match is not conclusive: Trung Trang Cave differs by 13 m and the crow sighting by 0–10 m, not the constant offset the hypothesis requires.

The honest way to report it is to give both values with their sources, for example "80 m (GPS, datum unknown); about 105 m (Copernicus DEM GLO-30, EGM2008)," and to leave the field-sheet number unchanged.

### 4.5. Why it matters: Trametes and lignin breakdown

Lignin is a complex phenolic polymer that fills wood cell walls, especially in secondary xylem (see [leaf, stem, and root anatomy](/en/blog/giai-phau-la-than-re-cay-mot-la-mam-va-hai-la-mam/)), and wraps around cellulose. Kirk and Farrell (1987) called microbial lignin breakdown "enzymatic combustion." Enzymes are too large to get inside intact wood cell walls, so the fungus also needs small molecules that can diffuse (Janusz et al., 2017). There are three main enzyme groups (Martínez et al., 2005; Janusz et al., 2017):

- **Lignin peroxidase (LiP)**, first discovered in *Phanerochaete chrysosporium* (Tien & Kirk, 1983) and later in *T. versicolor*. A redox potential of about 1.2 V at pH 3 lets LiP oxidize even non-phenolic lignin structures. Each catalytic cycle starts when H₂O₂ oxidizes the enzyme.
- **Manganese peroxidase (MnP)**, a Mn(II)-dependent peroxidase (Glenn & Gold, 1985), oxidizes Mn(II) to Mn(III). Organic acids such as oxalate chelate the Mn(III), which then leaves the enzyme and diffuses into the wood as a small-molecule oxidant.
- **Laccase**, a four-copper oxidase that uses O₂ as its electron acceptor. Its lower redox potential means it mainly oxidizes phenolic units; with small-molecule mediators, it can attack non-phenolic compounds too.

```mermaid
flowchart TB
    A[White-rot hyphae secrete enzymes] --> B[LiP + H₂O₂: oxidizes non-phenolic structures]
    A --> C[MnP + H₂O₂: Mn²⁺ to Mn³⁺]
    A --> D[Laccase + O₂: oxidizes phenolic units]
    C --> E[Mn³⁺ chelated by oxalate, diffuses into the wall]
    D --> F[Mediators extend reach to non-phenolic structures]
    B --> G[Lignin broken into small fragments, cellulose exposed]
    E --> G
    F --> G
    G --> H[Carbon in wood returns to the atmosphere as CO₂]
```

In *T. versicolor*, Jönsson and Nyman (1992) characterized a LiP gene, and Johansson and Nyman (1996) reported a gene cluster encoding the major isozymes of both LiP and MnP. The activity of these enzymes is measured with chromogenic substrates, on the same logic as [lipase activity with p-NPP](/en/blog/hoat-do-enzyme/).

The capacity is very old. From 31 genomes, Floudas et al. (2012) found that lignin-degrading peroxidases expanded in the lineage leading to the ancestor of Agaricomycetes, a white-rot species, and then contracted in parallel in brown-rot and mycorrhizal lineages. Molecular-clock estimates suggest that lignin degradation may have arisen around the same time as the sharp drop in organic carbon burial at the end of the Carboniferous.

In moist forests like Cat Ba's, white-rot fungi help return the carbon in dead branches and trunks to the cycle; any link to [assisted natural regeneration](/en/blog/biophysical-barriers-and-enabling-factors-for-assisted-natural-regeneration/) here is only a suggestion.

## 5. Conclusion and a checklist for next time

The fungus on the Ngu Lam Peak trail is a white-rot polypore consistent with *Trametes* in the broad sense, so it should be recorded as *Trametes* sp. In fruiting-body shape it resembles *T. versicolor*. But the brown pore surface and roughly 3 pores per mm depart from that species' standard description, and spores, hyphal system, and DNA are still missing. The most valuable part is a field sheet with coordinates and photos with a ruler in frame: more than three years later, the pore count and elevation can still be re-measured.

1. Keep one fruiting body as a numbered dried voucher, and write the same number on the field sheet and in the first photo.
2. Photograph the pore surface up close next to a millimeter ruler while fresh, with the camera parallel to the pore surface.
3. Count pores under a hand lens in at least five places and record the mean and standard deviation.
4. Cut one cap lengthwise to see the flesh color and look for a black layer under the hairs.
5. Make a spore print or a section to measure spores and examine the hyphal system.
6. Put a piece in silica gel; sequence ITS plus at least one protein-coding gene.
7. Record elevation with its source: GPS and its datum, or the name of the DEM.

## 6. Appendix: other fungi on the trail

On the same day, the forest floor held many gilled, stalked mushrooms with white to light-brown caps. Several other polypores grew on rotting wood: a cream, zoned one; one with a light-brown pore surface and very small pores; and one with a reddish-brown cap and a white rim. None of them **has been identified**, and the article does not guess at names. No algae were collected; for background, see the article on [algae and alternation of generations](/en/blog/thuc-vat-bac-thap-tao-va-vong-doi-xen-ke-the-he/).

## References

Airbus Defence and Space. (2022). *Copernicus DEM: Copernicus digital elevation model – Product handbook* (Version 5.0; GEO.2018-1988-2). Copernicus Data Space Ecosystem. https://dataspace.copernicus.eu/sites/default/files/media/files/2024-06/geo1988-copernicusdem-spe-002_producthandbook_i5.0.pdf

Carlson, A., Justo, A., & Hibbett, D. S. (2014). Species delimitation in *Trametes*: A comparison of ITS, RPB1, RPB2 and TEF1 gene phylogenies. *Mycologia, 106*(4), 735–745. https://doi.org/10.3852/13-275

Chapman, A. D., & Wieczorek, J. R. (2020). *Georeferencing best practices*. GBIF Secretariat. https://doi.org/10.15468/doc-gg7h-s853

Floudas, D., Binder, M., Riley, R., Barry, K., Blanchette, R. A., Henrissat, B., Martínez, A. T., Otillar, R., Spatafora, J. W., Yadav, J. S., Aerts, A., Benoit, I., Boyd, A., Carlson, A., Copeland, A., Coutinho, P. M., de Vries, R. P., Ferreira, P., Findley, K., … Hibbett, D. S. (2012). The Paleozoic origin of enzymatic lignin decomposition reconstructed from 31 fungal genomes. *Science, 336*(6089), 1715–1719. https://doi.org/10.1126/science.1221748

Glenn, J. K., & Gold, M. H. (1985). Purification and characterization of an extracellular Mn(II)-dependent peroxidase from the lignin-degrading basidiomycete, *Phanerochaete chrysosporium*. *Archives of Biochemistry and Biophysics, 242*(2), 329–341. https://doi.org/10.1016/0003-9861(85)90217-6

Janusz, G., Pawlik, A., Sulej, J., Świderska-Burek, U., Jarosz-Wilkołazka, A., & Paszczyński, A. (2017). Lignin degradation: Microorganisms, enzymes involved, genomes analysis and evolution. *FEMS Microbiology Reviews, 41*(6), 941–962. https://doi.org/10.1093/femsre/fux049

Johansson, T., & Nyman, P. O. (1996). A cluster of genes encoding major isozymes of lignin peroxidase and manganese peroxidase from the white-rot fungus *Trametes versicolor*. *Gene, 170*(1), 31–38. https://doi.org/10.1016/0378-1119(95)00846-2

Jönsson, L., & Nyman, P. O. (1992). Characterization of a lignin peroxidase gene from the white-rot fungus *Trametes versicolor*. *Biochimie, 74*(2), 177–182. https://doi.org/10.1016/0300-9084(92)90043-e

Justo, A., & Hibbett, D. S. (2011). Phylogenetic classification of *Trametes* (Basidiomycota, Polyporales) based on a five-marker dataset. *Taxon, 60*(6), 1567–1583. https://doi.org/10.1002/tax.606003

Karney, C. F. F. (n.d.). *GeoidEval: Online geoid height calculator* [Online tool]. GeographicLib. Retrieved December 26, 2026, from https://geographiclib.sourceforge.io/cgi-bin/GeoidEval

Kirk, T. K., & Farrell, R. L. (1987). Enzymatic "combustion": The microbial degradation of lignin. *Annual Review of Microbiology, 41*, 465–501. https://doi.org/10.1146/annurev.mi.41.100187.002341

Lücking, R., Truong, B. V., Huong, D. T. T., Le, N. H., Nguyen, Q. D., Nguyen, V. D., Raab-Straube, E. von, Bollendorff, S., Govers, K., & Di Vincenzo, V. (2020). Caveats of fungal barcoding: A case study in *Trametes* s.lat. (Basidiomycota: Polyporales) in Vietnam reveals multiple issues with mislabelled reference sequences and calls for third-party annotations. *Willdenowia, 50*(3), 383–403. https://doi.org/10.3372/wi.50.50302

Martínez, A. T., Speranza, M., Ruiz-Dueñas, F. J., Ferreira, P., Camarero, S., Guillén, F., Martínez, M. J., Gutiérrez, A., & del Río, J. C. (2005). Biodegradation of lignocellulosics: Microbial, chemical, and enzymatic aspects of the fungal attack of lignin. *International Microbiology, 8*(3), 195–204. https://pubmed.ncbi.nlm.nih.gov/16200498/

Núñez, M., & Ryvarden, L. (2001). *East Asian polypores: Vol. 2. Polyporaceae s. lato* (Synopsis Fungorum 14). Fungiflora. ISBN 82-90724-23-3

Pavlis, N. K., Holmes, S. A., Kenyon, S. C., & Factor, J. K. (2012). The development and evaluation of the Earth Gravitational Model 2008 (EGM2008). *Journal of Geophysical Research: Solid Earth, 117*(B4), B04406. https://doi.org/10.1029/2011JB008916

Riley, R., Salamov, A. A., Brown, D. W., Nagy, L. G., Floudas, D., Held, B. W., Levasseur, A., Lombard, V., Morin, E., Otillar, R., Lindquist, E. A., Sun, H., LaButti, K. M., Schmutz, J., Jabbour, D., Luo, H., Baker, S. E., Pisabarro, A. G., Walton, J. D., … Grigoriev, I. V. (2014). Extensive sampling of basidiomycete genomes demonstrates inadequacy of the white-rot/brown-rot paradigm for wood decay fungi. *Proceedings of the National Academy of Sciences, 111*(27), 9923–9928. https://doi.org/10.1073/pnas.1400592111

Schoch, C. L., Seifert, K. A., Huhndorf, S., Robert, V., Spouge, J. L., Levesque, C. A., Chen, W., & Fungal Barcoding Consortium. (2012). Nuclear ribosomal internal transcribed spacer (ITS) region as a universal DNA barcode marker for Fungi. *Proceedings of the National Academy of Sciences, 109*(16), 6241–6246. https://doi.org/10.1073/pnas.1117018109

Tien, M., & Kirk, T. K. (1983). Lignin-degrading enzyme from the hymenomycete *Phanerochaete chrysosporium* Burds. *Science, 221*(4611), 661–663. https://doi.org/10.1126/science.221.4611.661

Xu, Y. L., Cao, Y. F., Liu, S. L., Nakasone, K. K., & He, S. H. (2025). Taxonomy and phylogeny of Stereaceae (Russulales, Basidiomycota): Two new genera, nine new species and twenty new combinations. *Persoonia, 54*, 119–145. https://doi.org/10.3114/persoonia.2025.54.04
