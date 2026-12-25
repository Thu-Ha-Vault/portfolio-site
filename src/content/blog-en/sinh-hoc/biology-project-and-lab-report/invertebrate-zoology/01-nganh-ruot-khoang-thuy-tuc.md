---
title: 'Hydra Under the Microscope: Stinging Cells, Budding, and Why Hydra Barely Ages'
type: article
tags:
  - article
  - biology
  - invertebrate-zoology
  - cnidaria
  - hydra
section: Sinh học
folder: Sinh học / Biology Project and Lab Report / Invertebrate Zoology
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Sinh học/BV - 01 - Ngành Ruột khoang -
  Thủy tức (EN).md
url: /en/blog/nganh-ruot-khoang-cnidaria-thuy-tuc/
topic: biology
updated: '2026-12-24'
date: '2026-12-24'
status: draft
order: 1
lang: en
translationUrl: /blog/nganh-ruot-khoang-cnidaria-thuy-tuc/
translationTitle: >-
  Thủy tức dưới kính hiển vi: tế bào gai, mọc chồi và vì sao Hydra gần như không
  già
description: >-
  Reading three Hydra slide images under the microscope: what you can see, what
  you can infer, and how stinging cells, budding and regeneration work.
isIndex: false
---
*Hydra* is a freshwater polyp in the phylum Cnidaria. Under a low-power objective, a stained whole mount is enough to show the oral–aboral axis, the tentacle ring and a lateral bud, but the three features that define the phylum (two epithelial layers, the mesoglea and the nematocysts) are not resolved. This report reads three slide images at three levels, clearly visible, inferred and undetermined, then uses the literature to explain stinging cells, budding, head regeneration and why Hydra's death rate does not rise with age. It is written for students taking invertebrate zoology.

<div class="callout callout-note">
<p class="callout-title">Quick summary</p>

- **Clearly visible**: tentacle ring, tubular body column, lateral bud with tentacle rudiments, basal disc.
- **Inferred**: nematocyte batteries on the tentacles, gastric cavity.
- **Not visible** at this magnification: mesoglea, individual nematocysts, the boundary between the two cell layers.
- **Mechanisms** (from the literature): nematocysts discharge with an acceleration above 5 million g; in budding, Wnt/β-catenin starts the process, Nodal sets the axis and Notch separates the bud; three stem cell lineages renew the tissue.
- Hydra **has no medusa stage**.

</div>

## 1. What Hydra is and why it is a model organism

Every cnidarian has stinging cells (nematocytes, cnidocytes), each carrying a nematocyst used to catch prey and defend itself (Beckmann & Özbek, 2012). The body wall consists of two epithelial layers with a layer of extracellular matrix between them, the mesoglea (Sarras, 2012). Because the embryo has only ectoderm and endoderm, cnidarians are usually called diploblastic. Use that label with care: cnidarians do have muscle cells, and the origin of the mesoderm is a question being studied largely in this very group (Technau & Steele, 2011).

According to the phylogenomic analysis by Kayal et al. (2018), the phylum has three main lineages: Anthozoa (sea anemones, corals), Endocnidozoa (parasites, including Myxozoa) and Medusozoa (Cubozoa, Hydrozoa, Scyphozoa, Staurozoa). The medusa, the sexually mature, free-swimming jellyfish stage, exists only in Medusozoa and has been lost several times independently within Hydrozoa (Travert et al., 2023). Hydra is one such case. It is a polyp-only hydrozoan, and its genome has lost many transcription factors that are expressed in the medusae of other hydrozoans such as *Clytia* (Leclère et al., 2019).

Abraham Trembley described Hydra in 1744 and had already seen small light-refracting structures on the tentacles, later identified as nematocysts (Beckmann & Özbek, 2012). Today Hydra is a classic model for body axis formation (Bode, 2011), regeneration and stem cells (Hobmayer et al., 2012), and aging (Schaible et al., 2015).

The report answers four questions. What do the images show for certain? What is the ring of cells in Figure 3? Which mechanisms lie behind the morphology? And how well does Hydra represent the phylum?

## 2. Materials and methods

### 2.1. Specimens and equipment

The specimens are fixed, red-stained slides from an invertebrate zoology teaching lab: two whole mounts and one ring-shaped object that may be a section. The images were taken with a phone through the eyepiece of a brightfield light microscope; the blue glare at the image edges is a reflection, not part of the specimen. Species, stain and magnification were not recorded with the images, so Table 1 leaves them blank rather than guessing.

**Table 1.** Slide information

| Image | Slide type | Objective | Stain | Species |
| --- | --- | --- | --- | --- |
| Figure 1 | whole mount, head region | not recorded | not recorded | *Hydra* sp. |
| Figure 2 | whole mount, budding | not recorded | not recorded | *Hydra* sp. |
| Figure 3 | possibly a cross-section | not recorded | not recorded | not recorded |

Each structure gets one of three labels: **clearly visible** (distinguishable directly on the image), **inferred** (consistent with known anatomy but not detailed enough to confirm) and **undetermined** (obscured, or open to more than one explanation). The images were only cropped and labeled; the originals are unchanged.

### 2.2. Estimating size when the image has no scale bar

The round bright disc in a photo taken through the eyepiece is the field of view, and its real size can be calculated. The field of view (FOV) diameter equals the eyepiece field number (FN) divided by the objective magnification (Nikon Instruments, n.d.-a). FN is the diameter of the eyepiece field stop in mm (Nikon Instruments, n.d.-b), and it is usually printed on the eyepiece itself. The method:

1. Record the FN and the objective magnification for every image at the time you take it.
2. Measure the diameter of the bright disc and the object in pixels (ImageJ/Fiji, straight line tool; for curved objects, trace the midline).
3. Real size = (object pixels ÷ disc pixels) × FOV.

The code below uses real pixel measurements from Figures 2 and 3; FN = 18 mm is an **assumed value** for illustration only.

```python
def size_um(length_px, field_px, field_number_mm, objective_mag):
    """Convert a length measured in pixels to µm, using the field diameter in the same image."""
    fov_um = field_number_mm / objective_mag * 1000   # FOV = FN ÷ objective magnification
    return length_px / field_px * fov_um

# Pixel measurements from Figure 2 and Figure 3 (1536 × 2048 images)
body, field_f2 = 820, 1302     # body length, field diameter in Figure 2
ring, field_f3 = 153, 1320     # ring diameter, field diameter in Figure 3

FN = 18   # ASSUMED for illustration; the real value is printed on the eyepiece
for obj in (4, 10):
    print(f"{obj}× objective: body ≈ {size_um(body, field_f2, FN, obj):.0f} µm, "
          f"ring ≈ {size_um(ring, field_f3, FN, obj):.0f} µm")
```

```text
4× objective: body ≈ 2834 µm, ring ≈ 522 µm
10× objective: body ≈ 1134 µm, ring ≈ 209 µm
```

For the same image, mistaking a 4× objective for a 10× one throws the size off by a factor of 2.5. That is why the magnification has to be written down when the photo is taken. A blurry disc edge and a phone held off-axis add error too, so the numbers are only estimates. For an accurate measurement, photograph a stage micrometer with the same objective.

## 3. Results

### 3.1. Figure 1: head region and tentacle ring

![Head region of Hydra, red-stained whole mount, labeled at the three levels of interpretation](/vault-assets/bv-01-nganh-ruot-khoang-thuy-tuc-1-en-4ffa84ce.webp)

**Figure 1.** Head region of Hydra, red-stained whole mount, labeled at the three levels of interpretation.

**Clearly visible.** A ring of curled tentacles sits at the top of a tubular body column; at least 8 tentacles can be told apart, possibly up to 10 because many overlap. The column just below the tentacle ring is darker than the part further down.

**Inferred.** The dark round beads arranged in rows along the tentacles are consistent with nematocyte batteries, where one large epithelial cell carries many stinging cells (Beckmann & Özbek, 2012). The middle of the column is lighter than its two edges, just as when you look through a hollow tube (at the edges, light passes through more tissue), so this is consistent with the gastric cavity.

**Undetermined.** The hypostome, the cone-shaped projection with the mouth at its tip, is hidden by the tentacles. The basal disc is at the opposite end, outside the frame. A small brown object among the tentacles may be a piece of prey or debris.

### 3.2. Figure 2: a budding individual

![A budding individual showing the whole oral–aboral axis](/vault-assets/bv-01-nganh-ruot-khoang-thuy-tuc-2-en-97ceecf1.webp)

**Figure 2.** A budding individual showing the whole oral–aboral axis. The dashed line traces the body length measurement.

**Clearly visible.** Tentacle ring at the top, a long slender column, basal disc at the bottom. Along the midline, from the base of the tentacle ring to the basal disc, the body measures 820 pixels (0.63 of the field diameter); the mid-column width is about 60 pixels (0.046 of the field diameter). A lateral bud grows at about 60% of the body length, counted from the base of the tentacle ring. It is about 160 pixels long, roughly a fifth of the parent's body, and its tip has already split into short branches that look like tentacle rudiments.

**Undetermined.** On the side opposite the bud, at about the same height, there is a small round bulge with no tentacle rudiments. It may be a second, early bud, or just a fold from contraction during fixation.

**Inferred.** A bud with tentacle rudiments means the offspring's head has already formed, while the bud is still attached to the parent. The bud's axis is nearly perpendicular to the parent's axis, consistent with studies of bud orientation (Watanabe et al., 2014).

### 3.3. Figure 3: a ring of cells around a clear area

![A red-stained ring of cells in the middle of the field](/vault-assets/bv-01-nganh-ruot-khoang-thuy-tuc-3-en-ad7276a2.webp)

**Figure 3.** A red-stained ring of cells in the middle of the field; the inset is magnified 4×. The nature of the object is undetermined.

**Clearly visible.** A closed, slightly oval ring of red-stained cells surrounds a clear area with an irregular inner edge. Its long diameter is 153 pixels, or 0.116 of the field diameter.

**Undetermined.** Two cell layers cannot be separated and no mesoglea is visible, so this cannot be confirmed as a cross-section of the body column. Without the objective, measurement does not help either: if the objective was the same as for Figure 2, the ring is about 2.5 times the column width in Figure 2; if Figure 3 was taken at 10× and Figure 2 at 4×, the two sizes are nearly equal.

**Table 2.** Three hypotheses for the ring of cells in Figure 3

| Hypothesis | What a retake at 40× should show |
| --- | --- |
| Cross-section of the body column | two cell layers separated by a thin line of mesoglea (Sarras, 2012); diameter equal to the column width at the same objective |
| Cross-section of a tentacle | much smaller than the column; nematocyte batteries in the outer layer (Beckmann & Özbek, 2012) |
| Something else | no cellular structure when magnified |

**Table 3.** Structure × image matrix

| Structure | Figure 1 | Figure 2 | Figure 3 |
| --- | --- | --- | --- |
| Tentacle ring | clearly visible | clearly visible | — |
| Hypostome | undetermined | not visible | — |
| Nematocyte batteries | inferred | not visible | not visible |
| Gastric cavity | inferred | not visible | inferred if it is a column section |
| Epidermis, gastrodermis | not distinguishable | not distinguishable | not distinguishable |
| Mesoglea | not visible | not visible | not visible |
| Bud | — | clearly visible | — |
| Basal disc | outside the frame | clearly visible | — |

The key result sits in the three rows that define the phylum: two epithelial layers, mesoglea and nematocysts have no cell marked clearly visible.

## 4. Discussion

### 4.1. Two epithelial layers and the mesoglea

The outer layer of the body wall is the epidermis, derived from ectoderm; the inner layer lining the gastric cavity is the gastrodermis, derived from endoderm. The mesoglea consists of two basement membranes sandwiching an interstitial matrix, containing laminin, collagen type IV and fibrillar collagens, and it is flexible enough for the column to contract and stretch continuously (Sarras, 2012). Figure 4 is a schematic cross-section of the column to compare with Figure 3.

![Schematic cross-section of the Hydra body column, drawn from the description in Sarras (2012)](/vault-assets/bv-01-nganh-ruot-khoang-thuy-tuc-4-en-7adb033e.webp)

**Figure 4.** Schematic cross-section of the Hydra body column, drawn from the description in Sarras (2012); not to scale.

Ectoderm and endoderm are germ layers; epidermis and gastrodermis are tissue layers of the adult; the mesoglea is not a third germ layer. The gastric cavity has a single opening that both takes in food and expels waste (see [digestion in animals with a gastrovascular cavity](/en/blog/tieu-hoa-va-ho-hap-o-dong-vat/)).

### 4.2. Stinging cells and nematocysts

The nematocyst is a large organelle produced by the Golgi apparatus inside the stinging cell, about 5–100 µm long depending on type. It consists of a capsule wall and an inverted hollow tubule coiled inside, and its molecular makeup has much in common with the extracellular matrix. The mature capsule accumulates poly-gamma-glutamate and cations, building an osmotic pressure of about 150 bar. When triggered, the lid (operculum) opens, the spines thrust out, and the inverted tubule everts like a harpoon, delivering toxins, with an acceleration above 5 million g (Beckmann & Özbek, 2012). Kinetic measurements show that discharge happens on a nanosecond scale (Nüchter et al., 2006).

Stinging cells are not made in the tentacles. They come from the interstitial stem cell lineage. Committed cells divide 3–5 times, forming nests of 8–32 cells connected by cytoplasmic bridges, and the nematocysts form inside these nests in the body column. At maturity the nests break up into single cells, which migrate along the epithelium to the tentacles and are mounted in battery cells. Each Hydra battery cell carries one to two stenoteles and several isorhizas, surrounded by desmonemes; the stinging cells contact sensory neurons, so the whole battery fires in a coordinated way (Beckmann & Özbek, 2012).

The beads in rows in Figure 1 are therefore consistent with battery cells. Individual capsules cannot be seen. With the assumed FN of 18 mm, each pixel corresponds to about 3.5 µm at 4× and 1.4 µm at 10×, so a 5 µm capsule covers only 1–4 pixels.

### 4.3. Budding

At the site where a bud will form, a new head organizer appears early, at the same time as Wnt, β-catenin and Tcf expression rises (Hobmayer et al., 2000). The Nodal-related gene (*Ndr*) is expressed only in the early lateral bud, acts downstream of β-catenin, induces *Pitx*, and helps orient the bud axis relative to the parent's (Watanabe et al., 2014). Finally, Notch signaling sharpens the parent–bud boundary; when Notch is blocked with DAPT, the bud does not constrict at its base, does not form a basal disc and does not detach (Münder et al., 2010).

```mermaid
flowchart TB
    A["Wnt/β-catenin/Tcf rise<br/>new head organizer forms"] --> B["Ndr (Nodal) in bud primordium<br/>induces Pitx, orients bud axis"]
    B --> C["Bud elongates, tentacle rudiments appear<br/>(stage seen in Figure 2)"]
    C --> D["Notch sharpens the boundary<br/>bud constricts, forms basal disc"]
    D --> E["Bud detaches from parent"]
```

**Figure 5.** Steps of budding and the signals involved, summarized from Hobmayer et al. (2000), Watanabe et al. (2014) and Münder et al. (2010).

The bud in Figure 2 is past organizer formation but has not reached detachment. It is not a branch of the parent's body. It is a new individual with its own organizer, axis and head.

### 4.4. Regeneration and the head organizer

In 1909, Ethel Browne grafted small pieces of tissue into the body column of another individual and obtained new heads (hydranths) (Browne, 1909). The experiment used pigmented and unpigmented animals to tell graft tissue from host tissue; the head organizer was discovered through this experiment (Galliot & Wenger, 2025).

The organizer at the tip of the head sends activating and inhibiting signals in gradients along the column, with canonical Wnt as the main pathway (Bode, 2011). The Wnt3/β-catenin/TCF/Sp5/Zic4 network decides where the organizer sits: Wnt/β-catenin activates head formation at the tip of the hypostome, while Sp5 restricts it elsewhere. When the column is cut, cells just below the cut switch from a repressed state to that of a new organizer (Galliot & Wenger, 2025).

Head regeneration works mainly by morphallaxis, that is, by rearranging existing tissue, and it uses the same set of genes as head maintenance in the adult (Bode, 2003). This ability rests on the stemness of the column epithelium, which keeps dividing (Bosch, 2007). The organizer concept also applies to vertebrate embryos, for example Hensen's node in the chick embryo (see [early development of the chick embryo](/en/blog/su-phat-trien-phoi-som-o-chim/)); the next article in the series moves on to [flatworms (Platyhelminthes)](/en/blog/nganh-giun-dep-platyhelminthes/).

### 4.5. Three stem cell lineages and the question of aging

Hydra tissue is renewed from three stem cell populations that cannot substitute for one another: ectodermal epithelial cells, endodermal epithelial cells and multipotent interstitial stem cells. They sit in the body column and pause in G2; at the head tip, about 80% of cells are differentiated and no longer divide, reflecting the high density of neurons and stinging cells there (Buzgariu et al., 2014). The three lineages differ in how stem-like they are and in how they commit to differentiation (Hobmayer et al., 2012; see [cell commitment](/en/blog/cell-commitment-and-differential-gene-expression/)).

Martínez (1998) followed three cohorts for four years and found no sign of senescence. Schaible et al. (2015) scaled this up to 2,256 individuals and more than 3.9 million individual-days of observation: mortality was very low and constant with age, and fertility showed no systematic decline.

The result does not hold for every species. *Hydra oligactis* shows rising mortality and decline after sexual reproduction (Martínez & Bridge, 2012). In a cold-sensitive strain of *H. oligactis*, low temperature switches animals to sexual reproduction, together with higher expression of genes for cellular senescence, apoptosis and DNA repair, and lower expression of stem cell maintenance genes (Sun et al., 2020). The accurate claim is that no aging has been seen in the lab, in the species studied so far; that is not enough to call Hydra immortal.

### 4.6. How well Hydra represents the phylum

At the tissue level, Hydra represents the phylum well; for the life cycle, it does not (Table 4).

**Table 4.** Polyp and medusa across cnidarian groups

| Group | Polyp | Medusa | Source |
| --- | --- | --- | --- |
| Anthozoa | present | absent | Kayal et al. (2018); Travert et al. (2023) |
| Hydrozoa | present in most (lost in Trachylinae) | present in many species, lost several times independently; Hydra is polyp-only | Kayal et al. (2018); Travert et al. (2023); Leclère et al. (2019) |
| Scyphozoa | benthic, reproduces asexually | reproduces sexually; the polyp produces young jellyfish by strobilation of one or many discs | Schiariti et al. (2024) |
| Cubozoa | present | the polyp metamorphoses into a medusa; in *Carybdea marsupialis* this is a modified strobilation | Straehler-Pohl & Jarms (2005) |
| Staurozoa | the polyp metamorphoses into a benthic adult (stauromedusa) with features of both polyp and medusa | not free-swimming | Kayal et al. (2018) |
| Endocnidozoa | lost | absent | Kayal et al. (2018) |

The Scyphozoa row comes from a review of the order Rhizostomeae (Schiariti et al., 2024). Kayal et al. (2018) also infer that the last common ancestor of Cnidaria was most likely a solitary polyp without a medusa.

The nervous system also needs a qualified generalization. The traditional view treats the cnidarian nervous system as a diffuse nerve net, which fits polyps such as Hydra. For medusae, Satterlie (2011) argues that many groups have neurons concentrated into nerve rings and ganglion-like structures that act as integrating centers. Describing the nervous system as only a net, with no ganglia, therefore applies only to polyps.

### 4.7. Limitations

The objective, field number, stain and species are missing, so all measurements are relative. Three images from one or two slides carry no statistical weight, and photos through the eyepiece may be distorted. Figure 3 remains undetermined, and every molecular mechanism in section 4 comes from the literature.

## 5. Conclusion

At low magnification, the three images confirm the oral–aboral axis, the tentacle ring and asexual reproduction by budding; the two epithelial layers, mesoglea and nematocysts have to be inferred, or need a section and a 40× objective. That simple body has a single axis, three constantly dividing stem cell lineages and a Wnt/β-catenin network. Those are enough to explain why a piece of the column can regrow a head and why mortality does not rise with age in the species studied. Hydra still does not represent the life cycle of the whole phylum, because it has no medusa.

If you repeat this lab, you only need to add three things: record the field number and objective for every image, photograph an eyepiece reticle alongside, and image a cross-section at 40×.

## References

Beckmann, A., & Özbek, S. (2012). The nematocyst: A molecular map of the cnidarian stinging organelle. *The International Journal of Developmental Biology, 56*(6–8), 577–582. https://doi.org/10.1387/ijdb.113472ab

Bode, H. (2011). Axis formation in hydra. *Annual Review of Genetics, 45*, 105–117. https://doi.org/10.1146/annurev-genet-102209-163540

Bode, H. R. (2003). Head regeneration in *Hydra*. *Developmental Dynamics, 226*(2), 225–236. https://doi.org/10.1002/dvdy.10225

Bosch, T. C. G. (2007). Why polyps regenerate and we don't: Towards a cellular and molecular framework for *Hydra* regeneration. *Developmental Biology, 303*(2), 421–433. https://doi.org/10.1016/j.ydbio.2006.12.012

Browne, E. N. (1909). The production of new hydranths in *Hydra* by the insertion of small grafts. *Journal of Experimental Zoology, 7*(1), 1–23. https://doi.org/10.1002/jez.1400070102

Buzgariu, W., Crescenzi, M., & Galliot, B. (2014). Robust G2 pausing of adult stem cells in *Hydra*. *Differentiation, 87*(1–2), 83–99. https://doi.org/10.1016/j.diff.2014.03.001

Galliot, B., & Wenger, Y. (2025). Organizer formation, organizer maintenance and epithelial cell plasticity in *Hydra*: Role of the Wnt3/β-catenin/TCF/Sp5/Zic4 gene network. *Cells & Development, 184*, 204002. https://doi.org/10.1016/j.cdev.2025.204002

Hobmayer, B., Jenewein, M., Eder, D., Eder, M.-K., Glasauer, S., Gufler, S., Hartl, M., & Salvenmoser, W. (2012). Stemness in *Hydra* – a current perspective. *The International Journal of Developmental Biology, 56*(6–8), 509–517. https://doi.org/10.1387/ijdb.113426bh

Hobmayer, B., Rentzsch, F., Kuhn, K., Happel, C. M., von Laue, C. C., Snyder, P., Rothbächer, U., & Holstein, T. W. (2000). WNT signalling molecules act in axis formation in the diploblastic metazoan *Hydra*. *Nature, 407*(6801), 186–189. https://doi.org/10.1038/35025063

Kayal, E., Bentlage, B., Pankey, M. S., Ohdera, A. H., Medina, M., Plachetzki, D. C., Collins, A. G., & Ryan, J. F. (2018). Phylogenomics provides a robust topology of the major cnidarian lineages and insights on the origins of key organismal traits. *BMC Evolutionary Biology, 18*, 68. https://doi.org/10.1186/s12862-018-1142-0

Leclère, L., Horin, C., Chevalier, S., Lapébie, P., Dru, P., Peron, S., … Copley, R. R. (2019). The genome of the jellyfish *Clytia hemisphaerica* and the evolution of the cnidarian life-cycle. *Nature Ecology & Evolution, 3*(5), 801–810. https://doi.org/10.1038/s41559-019-0833-2

Martínez, D. E. (1998). Mortality patterns suggest lack of senescence in hydra. *Experimental Gerontology, 33*(3), 217–225. https://doi.org/10.1016/s0531-5565(97)00113-7

Martínez, D. E., & Bridge, D. (2012). *Hydra*, the everlasting embryo, confronts aging. *The International Journal of Developmental Biology, 56*(6–8), 479–487. https://doi.org/10.1387/ijdb.113461dm

Münder, S., Käsbauer, T., Prexl, A., Aufschnaiter, R., Zhang, X., Towb, P., & Böttger, A. (2010). Notch signalling defines critical boundary during budding in *Hydra*. *Developmental Biology, 344*(1), 331–345. https://doi.org/10.1016/j.ydbio.2010.05.517

Nikon Instruments. (n.d.-a). *Field of view (FOV)*. Glossary of microscopy terms. Retrieved December 24, 2026, from https://www.microscope.healthcare.nikon.com/resources/glossary/field-of-view

Nikon Instruments. (n.d.-b). *Field number (FN)*. Glossary of microscopy terms. Retrieved December 24, 2026, from https://www.microscope.healthcare.nikon.com/resources/glossary/field-number

Nüchter, T., Benoit, M., Engel, U., Özbek, S., & Holstein, T. W. (2006). Nanosecond-scale kinetics of nematocyst discharge. *Current Biology, 16*(9), R316–R318. https://doi.org/10.1016/j.cub.2006.03.089

Sarras, M. P., Jr. (2012). Components, structure, biogenesis and function of the *Hydra* extracellular matrix in regeneration, pattern formation and cell differentiation. *The International Journal of Developmental Biology, 56*(6–8), 567–576. https://doi.org/10.1387/ijdb.113445ms

Satterlie, R. A. (2011). Do jellyfish have central nervous systems? *Journal of Experimental Biology, 214*(8), 1215–1223. https://doi.org/10.1242/jeb.043687

Schaible, R., Scheuerlein, A., Dańko, M. J., Gampe, J., Martínez, D. E., & Vaupel, J. W. (2015). Constant mortality and fertility over age in *Hydra*. *Proceedings of the National Academy of Sciences, 112*(51), 15701–15706. https://doi.org/10.1073/pnas.1521002112

Schiariti, A., Holst, S., Tiseo, G. R., Miyake, H., & Morandini, A. C. (2024). Life cycles and reproduction of Rhizostomeae. *Advances in Marine Biology, 98*, 193–254. https://doi.org/10.1016/bs.amb.2024.07.006

Straehler-Pohl, I., & Jarms, G. (2005). Life cycle of *Carybdea marsupialis* Linnaeus, 1758 (Cubozoa, Carybdeidae) reveals metamorphosis to be a modified strobilation. *Marine Biology, 147*(6), 1271–1277. https://doi.org/10.1007/s00227-005-0031-4

Sun, S., White, R. R., Fischer, K. E., Zhang, Z., Austad, S. N., & Vijg, J. (2020). Inducible aging in *Hydra oligactis* implicates sexual reproduction, loss of stem cells, and genome maintenance as major pathways. *GeroScience, 42*(4), 1119–1132. https://doi.org/10.1007/s11357-020-00214-z

Technau, U., & Steele, R. E. (2011). Evolutionary crossroads in developmental biology: Cnidaria. *Development, 138*(8), 1447–1458. https://doi.org/10.1242/dev.048959

Travert, M., Boohar, R., Sanders, S. M., Boosten, M., Leclère, L., Steele, R. E., & Cartwright, P. (2023). Coevolution of the *Tlx* homeobox gene with medusa development (Cnidaria: Medusozoa). *Communications Biology, 6*(1), 709. https://doi.org/10.1038/s42003-023-05077-6

Watanabe, H., Schmidt, H. A., Kuhn, A., Höger, S. K., Kocagöz, Y., Laumann-Lipp, N., Özbek, S., & Holstein, T. W. (2014). Nodal signalling determines biradial asymmetry in *Hydra*. *Nature, 515*(7525), 112–115. https://doi.org/10.1038/nature13666
