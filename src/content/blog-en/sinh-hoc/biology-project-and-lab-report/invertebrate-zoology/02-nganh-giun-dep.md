---
title: >-
  Flatworms: From Free-Living Planarians to Liver Flukes, Body Plan and Life
  Cycles
type: article
tags:
  - article
  - biology
  - invertebrate-zoology
  - platyhelminthes
  - parasitology
section: Sinh học
folder: Sinh học / Biology Project and Lab Report / Invertebrate Zoology
vaultPath: Projects/Portfolio Website/Bài viết/Sinh học/BV - 02 - Ngành Giun dẹp (EN).md
url: /en/blog/nganh-giun-dep-platyhelminthes/
topic: biology
updated: '2026-12-25'
date: '2026-12-25'
status: draft
order: 2
lang: en
translationUrl: /blog/nganh-giun-dep-platyhelminthes/
translationTitle: >-
  Giun dẹp: từ sán lông tự do đến sán lá gan, cơ thể, vòng đời và lối sống ký
  sinh
description: >-
  Flatworms (Platyhelminthes): why the body is flat, the Neodermata tree, three
  fluke and tapeworm life cycles, and identifying liver flukes in Vietnam.
isIndex: false
---
Flatworms (Platyhelminthes) are bilaterally symmetrical animals with no body cavity and no dedicated circulatory or respiratory system. The phylum covers free-living planarians as well as the flukes and tapeworms that parasitize people and livestock. Phylogenomic analyses show that the three parasitic groups form a single clade, Neodermata, which sprouts from among the free-living lineages, so the "class Turbellaria" of older classifications is paraphyletic (Egger et al., 2015; Laumer et al., 2015). In Vietnam, 53,109 patients with fascioliasis, the disease caused by large liver flukes, were recorded between 1995 and 2019 (De et al., 2024), and most of the "small form" flukes that look like *Fasciola hepatica* actually turn out to be hybrid or introgressed forms carrying *F. gigantica* mtDNA (Nguyen et al., 2018). If you study biology, veterinary science, or medicine, the sections below move from the body plan and the phylogeny, through three representative life cycles, to reading a liver fluke slide.

<div class="callout callout-note">
<p class="callout-title">Quick summary</p>

- **Body**: flat so that every cell sits close to the surface; diffusion replaces circulatory and respiratory systems.
- **Phylogeny**: Neodermata (monogeneans, digenean flukes, tapeworms) is one clade, sister to the free-living order Bothrioplanida.
- **Life cycles**: *Fasciola* spreads through snails and aquatic plants, the fish tapeworm through copepods and fish, *Taenia* through pork and beef.
- **Vietnam**: morphology alone cannot identify *Fasciola* to species; human cases peak in June.

</div>

## 1. What flatworms are

Three traits define the phylum: bilateral symmetry, an embryo with three germ layers, and cephalization, meaning that sense organs and the main nerve centers are concentrated at the front end. Compared with [hydra](/en/blog/nganh-ruot-khoang-cnidaria-thuy-tuc/) in the previous article of this series, the body now has a front–back axis and a dorsal and ventral side. When the animal moves, the head goes first and meets stimuli first.

About 6,500 free-living flatworm species have been described, and the true number may run into the tens of thousands. The parasitic clade Neodermata is estimated at 40,000–100,000 species, and there is evidence that most vertebrate species host at least one neodermatan (Laumer et al., 2015).

Most free-living flatworms, though, are tiny. Only three lineages, the planarians (Tricladida), the polyclads (Polycladida), and Neodermata, reach a body length beyond 1–2 mm; the remaining nine or ten orders are lumped together as "microturbellarians" (Laumer et al., 2015). Planarians are also famous for regeneration. New cells come from a population of neoblast stem cells that includes pluripotent cells (cNeoblasts), while the positional information that makes tissue regrow in the right place resides mainly in muscle (Reddien, 2018).

## 2. Body plan: flat, acoelomate, and living by diffusion

### 2.1. Why the body has to be flat

Free-living flatworms rely almost entirely on their ciliated epidermis for movement, respiration, and circulation, which confines them to water or damp places (Laumer et al., 2015, citing Hyman, 1951). Planarians have no body cavity and no circulating body fluid (Kobayashi et al., 2022). Gas exchange happens entirely by diffusion, in other words [breathing through the body surface](/en/blog/tieu-hoa-va-ho-hap-o-dong-vat/).

Diffusion only works over short distances. In one dimension, $\langle x^2 \rangle = 2Dt$, where $D$ is the diffusion coefficient (Berg, 1993), so the time a molecule needs to travel a distance $x$ is roughly $t \approx x^2 / (2D)$. The code below compares everything to a reference distance, so you do not need to know $D$.

```python
# Diffusion time grows with the square of distance: t ≈ x² / (2D) (Berg, 1993).
# No need to know D: compare against a 0.1 mm reference distance.
ref = 0.1  # mm
for x in [0.1, 0.5, 1, 2, 5, 10]:          # distance from the surface to the deepest cell, mm
    print(f"{x:>5} mm  ->  {(x / ref) ** 2:>6.0f}x longer")
```

```text
  0.1 mm  ->       1x longer
  0.5 mm  ->      25x longer
    1 mm  ->     100x longer
    2 mm  ->     400x longer
    5 mm  ->    2500x longer
   10 mm  ->   10000x longer
```

In a cylindrical worm 10 mm across, oxygen takes 2,500 times longer to reach the central axis (5 mm deep) than to reach a cell 0.1 mm below the surface. A flat body solves the problem with shape: it can grow long and wide while staying thin.

### 2.2. Acoelomate, but not "primitive"

Flatworms are acoelomates. That trait, together with the blind gut, once placed the phylum among the "primitive" bilaterians; molecular phylogenetics has put flatworms deep inside Spiralia for more than a decade (Laumer et al., 2015). "No body cavity" is therefore a morphological feature, not evidence that the phylum branched off early.

### 2.3. A one-opening gut, and tapeworms with no gut at all

The flatworm gut is a blind gut: food goes in and waste comes out through the same opening (Laumer et al., 2015), because there is no hindgut and no anus. In planarians, and in the two morphologically similar orders Proseriata and Bothrioplanida, the pharynx sits in the middle of the ventral surface pointing backward, and the gut splits into three branches with many lateral pouches (Laumer et al., 2015). The branched gut reaches close to every region of the body, so it both digests food and delivers nutrients to cells without any blood vessels.

Tapeworms take this to the extreme: no gut, no head in the usual sense, no light-sensing organs. Their body surface (tegument) withstands the host's stomach acid and bile yet stays permeable enough to absorb nutrients, and tapeworm metabolism has narrowed to depend on nutrients taken from the host (Tsai et al., 2013).

### 2.4. Protonephridia and water balance

The flatworm excretory system consists of protonephridia: small tubules ending in flame cells, where beating cilia drive fluid into the tubule. In freshwater planarians this system regulates osmotic pressure. When the gene *Smed-TTBK-d* is knocked down by RNAi, the epidermal cilia fail and the osmoregulatory function of the protonephridia also declines (Magley & Rouhana, 2019). In fresh water, water keeps seeping into the body and has to be pumped out.

In intertidal marine planarians, which face fluctuating salinity, water balance is also controlled by a vasopressin–oxytocin family peptide (platytocin) acting like an antidiuretic hormone (Kobayashi et al., 2022). How much the protonephridia contribute to nitrogen excretion in each group still needs more data.

```mermaid
flowchart TB
    A["Dorsoventrally flattened body"] --> B["Every cell lies<br/>close to the surface"]
    B --> C["O2 and CO2 diffuse<br/>fast enough"]
    C --> D["No need for respiratory<br/>or circulatory systems"]
    E["Blind, branched gut"] --> F["Nutrients reach<br/>nearly every cell"]
    F --> D
    G["Protonephridia,<br/>flame cells"] --> H["Excess water pumped out<br/>(osmoregulation)"]
```

**Figure 1.** The flatworm body plan as a chain of cause and effect, compiled from Berg (1993), Laumer et al. (2015), Kobayashi et al. (2022), and Magley & Rouhana (2019).

## 3. From four classes to Neodermata: the modern tree

### 3.1. The four-class system

Zoology textbooks commonly divide flatworms into four classes: Turbellaria (free-living flatworms), Trematoda (digenean flukes and their relatives), Monogenea (monogeneans), and Cestoda (tapeworms). The three parasitic classes are real branches of the evolutionary tree, whereas "Turbellaria" is just the collection of every free-living flatworm (Table 1).

**Table 1.** The four-class system and its place on the modern tree

| Class in the old system | Includes | Position on the modern tree |
| --- | --- | --- |
| Turbellaria | all free-living flatworms | spread across many branches (Catenulida, Macrostomorpha, Polycladida, Tricladida, Bothrioplanida…) → paraphyletic |
| Monogenea | ectoparasites with one host | within Neodermata; includes Polyopisthocotylea and Monopisthocotylea |
| Trematoda | Aspidogastrea and Digenea | within Neodermata |
| Cestoda | parasites of the vertebrate gut | within Neodermata |

Sources: Egger et al. (2015); Laumer et al. (2015).

### 3.2. The tree from genomic data

Egger et al. (2015) analyzed a matrix of more than 107,000 amino acids from 27 flatworm taxa in 11 orders. Platyhelminthes splits into two clades, Catenulida and Rhabditophora; within Rhabditophora, the earliest-branching lineage is Macrostomorpha, not Polycladida. Tricladida, Bothrioplanida, and Neodermata form one group, and this group appears to have lost both spiral cleavage and centrosomes.

The headline result is the closest free-living sister group of Neodermata: the order Bothrioplanida (Egger et al., 2015). Laumer et al. (2015), working with hundreds of nuclear genes, independently reached the same conclusion: every concatenated analysis they ran recovered Bothrioplanida + Neodermata with maximal support.

![A simplified flatworm phylogeny, redrawn from Egger et al](/vault-assets/bv-02-nganh-giun-dep-1-en-5042aaa6.webp)

**Figure 2.** A simplified flatworm phylogeny, redrawn from Egger et al. (2015) and Laumer et al. (2015); some small orders are omitted. The three branches of Neodermata are drawn as a polytomy because their relationships are not settled.

### 3.3. Where the two trees disagree: Cercomeromorpha

Egger et al. (2015) found tapeworms closer to digenean flukes than to monogeneans, which rejects the group Cercomeromorpha (Monogenea + Cestoda). In Laumer et al. (2015), the ASTRAL species tree also gave Cestoda + Trematoda, but Bayesian analysis under the CAT+GTR model and maximum-likelihood analysis of a BMGE-filtered matrix supported Cercomeromorpha. The question remains open. If Cercomeromorpha holds, the monogeneans' ectoparasitic, single-host life cycle could be the ancestral state for Neodermata, with the invertebrate intermediate hosts of flukes and tapeworms added later (Laumer et al., 2015).

### 3.4. A paraphyletic Turbellaria and the neodermis

A group is paraphyletic when it contains a common ancestor but leaves out some of its descendants. "Turbellaria" excludes Neodermata, even though Neodermata arose from among the free-living lineages (Egger et al., 2015). On Figure 2, gathering every blue branch means cutting out the red branch nested inside them.

Neodermata, by contrast, is firmly monophyletic, thanks to shared traits such as a secondary, syncytial, non-ciliated epidermis (Egger et al., 2015). This covering, the neodermis, is a tegument that helps the worm attach to the host, take up nutrients, and evade the immune system (Laumer et al., 2015). Before they acquire the neodermis, most neodermatans hatch as ciliated larvae (the miracidium in digeneans, the oncomiracidium in monogeneans) that swim freely for a few minutes to a few hours in search of a host (Laumer et al., 2015).

### 3.5. Did parasitism evolve once or many times?

Because Neodermata is monophyletic and all its members are obligate parasites, the simplest explanation is that this lifestyle arose once, in the group's common ancestor. That statement only applies to Neodermata: almost every "turbellarian" lineage includes a few symbiotic members, and flatworm parasitism peaks in a single clade (Laumer et al., 2015). Rohde (1997) proposed that symbiotic turbellarians have few species because they are "stuck" in their own ecological niches, not because Neodermata outcompeted them.

## 4. Three life cycles, three strategies: Fasciola, Dibothriocephalus, and Taenia

### 4.1. The large liver fluke *Fasciola* (Digenea)

Adult flukes live in the bile ducts of ruminants and humans. Eggs leave in the feces unembryonated, develop in fresh water for about two weeks, and hatch into a ciliated larva (miracidium). The miracidium penetrates a snail of the family Lymnaeidae and passes through the sporocyst, redia, and tailed cercaria stages. Cercariae leave the snail and encyst as metacercariae on aquatic plants; people and livestock become infected by eating plants carrying the cysts, such as watercress (Centers for Disease Control and Prevention [CDC], 2019a).

The cysts excyst in the duodenum, and the young flukes cross the intestinal wall into the peritoneal cavity, burrow through the liver parenchyma, and enter the bile ducts to mature. In humans this usually takes 3–4 months, possibly a little longer for *F. gigantica* (CDC, 2019a), and no eggs appear in the stool in the meantime. Since the stage infective to humans sits on plants, the disease is tied to raw vegetables, not raw meat.

### 4.2. The fish tapeworm *Dibothriocephalus latus* (Diphyllobothriidea)

In 2008 the order Pseudophyllidea was suppressed and split into Bothriocephalidea and Diphyllobothriidea (Kuchta et al., 2008). A phylogenetic analysis of 30 species showed that the genus *Diphyllobothrium* in its old sense was polyphyletic, and the main human fish tapeworm, formerly *Diphyllobothrium latum*, now belongs to the genus *Dibothriocephalus* (Waeschenbach et al., 2017; CDC, 2019b).

Unembryonated eggs pass in the feces and, after 18–20 days, hatch into ciliated coracidia that swim in the water. Copepods eat the coracidia, and the larvae become procercoids; small fish eat the copepods, and the procercoids move into fish tissue to become plerocercoids, the stage infective to the definitive host. Larger predatory fish can act as paratenic hosts, and people become infected by eating undercooked fish. Eggs appear in the stool 5–6 weeks after infection; adults measure 2–15 m, and the scolex always carries two sucking grooves (bothria) instead of four suckers (CDC, 2019b). Up to about 20 million people worldwide may be infected with fish tapeworms (Scholz et al., 2009).

### 4.3. The pork and beef tapeworms *Taenia* (Cyclophyllidea)

Eggs or gravid proglottids pass in the feces. Cattle or pigs ingest grass or feed contaminated with eggs; in the gut, the six-hooked embryo (oncosphere) hatches, crosses the intestinal wall, reaches striated muscle, and develops into a cysticercus that can survive for years. People eat raw or undercooked meat, and within about 2 months the cysticercus becomes an adult attached to the small intestine by its scolex (CDC, 2024a).

The *Taenia* scolex has four large suckers; *T. solium* (pork tapeworm) also has a rostellum armed with two rows of hooks, while *T. saginata* (beef tapeworm) does not. *T. solium* measures 2–7 m; *T. saginata* is usually 5 m or less but can reach 25 m (CDC, 2024a). So four suckers are a trait of Cyclophyllidea, not of every tapeworm.

The most important difference: people can swallow *T. solium* **eggs** and become an intermediate host, carrying cysticerci in their tissues (cysticercosis) (CDC, 2024a; García et al., 2003). When the cysts lodge in the central nervous system, the disease is called neurocysticercosis, a leading cause of epilepsy in many low-income countries (Garcia et al., 2014).

### 4.4. Comparing the three life cycles

**Table 2.** Life cycles of *Fasciola*, *Dibothriocephalus latus*, and *Taenia* compared

| Feature | *Fasciola* | *D. latus* | *Taenia* |
| --- | --- | --- | --- |
| Intermediate host | Lymnaeidae snails | copepods → small fish | cattle, pigs |
| Larval stages | miracidium → sporocyst → redia → cercaria → metacercaria | coracidium → procercoid → plerocercoid | oncosphere → cysticercus |
| Human infection through | eating vegetables, aquatic plants | eating undercooked fish | eating undercooked meat; *T. solium*: also swallowing eggs |
| Role of humans | definitive host | definitive host | definitive host; for *T. solium* also intermediate host |
| Time to maturity in humans | 3–4 months | eggs in stool after 5–6 weeks | about 2 months |

Sources: CDC (2019a, 2019b, 2024a).

```mermaid
flowchart TB
    subgraph F["Fasciola"]
        F1["Eggs in feces<br/>reach water"] --> F2["Miracidium<br/>enters Lymnaeidae snail"]
        F2 --> F3["Sporocyst → redia<br/>→ cercaria"]
        F3 --> F4["Metacercaria<br/>on aquatic plants"]
        F4 --> F5["People, livestock eat plants<br/>fluke reaches bile ducts"]
    end
    subgraph D["Dibothriocephalus latus"]
        D1["Eggs in feces<br/>reach water"] --> D2["Free-swimming coracidium"]
        D2 --> D3["Procercoid<br/>in copepod"]
        D3 --> D4["Plerocercoid<br/>in fish"]
        D4 --> D5["People eat raw fish<br/>worm in intestine"]
    end
    subgraph T["Taenia"]
        T1["Eggs, gravid proglottids<br/>in feces"] --> T2["Cattle, pigs swallow eggs"]
        T2 --> T3["Oncosphere<br/>crosses gut wall"]
        T3 --> T4["Cysticercus<br/>in muscle"]
        T4 --> T5["People eat raw meat<br/>worm in intestine"]
    end
```

**Figure 3.** The three life cycles side by side, compiled from CDC (2019a, 2019b, 2024a).

The fish tapeworm keeps a ciliated larva and two aquatic intermediate hosts; *Taenia* drops the free-swimming stage altogether. Monogeneans differ from both: they are ectoparasites with a single vertebrate host in their life cycle and are often highly host-specific (Laumer et al., 2015).

## 5. Reading a liver fluke slide: which *Fasciola*?

### 5.1. The slide and how to read it

The specimen is a whole-mount stained slide from an invertebrate zoology teaching lab. The photo was taken through the eyepiece, with no scale bar and no record of magnification or origin. To avoid reading more into the image than it shows, each structure gets one of three labels: clearly visible, inferred, or undetermined.

![Whole-mount stained fluke, cropped from a photo taken through the eyepiece](/vault-assets/bv-02-nganh-giun-dep-2-en-ba572864.webp)

**Figure 4.** Whole-mount stained fluke, cropped from a photo taken through the eyepiece. The cyan outline is the color-segmentation mask; the dashed line is the long axis and the dotted line the maximum width.

**Clearly visible.** A flat, leaf-shaped body stained orange-red, with one rounded end and one tapered end. At the rounded end sits a dark round structure; along the middle of the body runs a dark branched structure covering most of its length, shifted toward the tapered end.

**Inferred.** The dark round structure fits an oral sucker; if so, the rounded end is the anterior end. The branched structure could be branched testes or branched caeca; the resolution is too low to choose.

**Undetermined.** No cephalic cone, the cone-shaped anterior region characteristic of *Fasciola* (CDC, 2019a), is clearly visible. The ventral sucker, ovary, and vitelline glands cannot be identified.

### 5.2. Measuring the length-to-width ratio from a photo

The body length-to-width ratio (BL/BW) is one of three measurements that separated *F. hepatica* from *F. gigantica* in geographically separate populations (Periago et al., 2006). A photo without a scale bar still yields this ratio because the pixel units cancel out: segment the specimen into a binary mask by color, find the main axis with principal component analysis (PCA), then measure the length and the maximum width. The code below was tested on a 2:1 ellipse.

```python
import numpy as np

def bl_bw(mask):
    """Length/width ratio of the object in a binary mask, measured along the principal axis (PCA)."""
    ys, xs = np.nonzero(mask)
    p = np.column_stack([xs, ys]).astype(float)
    p -= p.mean(axis=0)
    _, vec = np.linalg.eigh(np.cov(p.T))          # last column = long axis
    length, width = p @ vec[:, 1], p @ vec[:, 0]
    bl = length.max() - length.min()
    # maximum width, measured perpendicular to the long axis across 60 slices
    sl = np.digitize(length, np.linspace(length.min(), length.max(), 60))
    bw = max(width[sl == i].max() - width[sl == i].min()
             for i in np.unique(sl) if (sl == i).sum() > 5)
    return bl / bw

# Test on a synthetic ellipse: semi-axes of 200 and 100 pixels, rotated 40°
yy, xx = np.mgrid[-300:300, -300:300]
g = np.radians(40)
u = xx * np.cos(g) + yy * np.sin(g)
v = -xx * np.sin(g) + yy * np.cos(g)
ellipse = (u / 200) ** 2 + (v / 100) ** 2 <= 1
print(f"BL/BW of a 2:1 ellipse = {bl_bw(ellipse):.2f}")
```

```text
BL/BW of a 2:1 ellipse = 2.00
```

On the slide photo, with a red-to-green channel ratio threshold of 1.35 (a mask that hugs the outline, as in Figure 4), the body is 644 pixels long and 328 pixels wide, giving BL/BW ≈ 1.96. Raising the threshold to 1.5 makes the mask miss part of the tapered end, and the ratio drops to 1.87. The result should be reported as "about 1.9–2.0, measured in pixels, dependent on the segmentation threshold"; a photo taken through an eyepiece may also be distorted at the edges.

### 5.3. Size: the easily overlooked clue

The whole fluke fits inside the field of view: body length is about 0.44 of the diameter of the bright circle (about 1,480 pixels, from a circle fitted to the upper edge of the field). Field-of-view diameter equals the eyepiece field number (FN) divided by the objective magnification (Nikon Instruments, n.d.). With FN = 20 mm, an **assumed** value for illustration, and a 4× objective, the field is about 5 mm wide, so the fluke would be only about 2.2 mm long. By comparison, adult *F. hepatica* reaches 30 mm and *F. gigantica* 75 mm (CDC, 2019a).

The 2.2 mm figure rests on two assumptions, the FN and the objective, so it is only a test calculation. If the assumptions hold, the specimen is not an adult liver fluke and may be a juvenile or a smaller fluke species. If the photo was instead taken through a stereo microscope at much lower magnification, the field would be wider and the true size could still match an adult *Fasciola*. Knowing the magnification is all it takes to tell these two cases apart.

### 5.4. What the length-to-width ratio can tell you

Periago et al. (2006) used a computer image analysis system (CIAS) to measure egg-producing adults of *F. hepatica* from Europe and *F. gigantica* from Burkina Faso: most measurements overlapped, and only the distance from the ventral sucker to the posterior end, body roundness, and BL/BW separated the species. In Gilan, Iran, where both species occur, these same measurements overlapped because of intermediate forms (Ashrafi et al., 2006).

The maximum sizes from CDC (2019a) help picture the difference in shape: *F. hepatica* up to 30 × 15 mm (a ratio of about 2), *F. gigantica* up to 75 × 15 mm (about 5). A ratio near 2 therefore sits closer to the short, broad shape of *F. hepatica*. But Periago et al. (2006) measured egg-producing adults, under an allometric growth model, so their values cannot be applied to a specimen that may not be mature; and in Vietnam, even textbook morphology cannot replace molecular markers.

### 5.5. In Vietnam, "looks like *F. hepatica*" is not necessarily *F. hepatica*

Nguyen et al. (2018) classified 4,725 large liver flukes from livestock in 18 provinces and cities: 6% small form, 13% intermediate form, 81% large form. Every representative specimen carried *F. gigantica* mtDNA; most small-form flukes, the ones that look like *F. hepatica*, carried *F. hepatica* rDNA (introgression) or rDNA of both species (hybridization). Of 14 samples from humans, 9 were pure *F. gigantica*, 3 were introgressed forms, and 2 were hybrids. These results agree with earlier studies in buffalo, cattle, and humans (Le et al., 2008) and in goats (Nguyen et al., 2009). In Laos, where livestock is traded across borders, Calvani et al. (2020) needed SNP genotyping assays to tell *Fasciola* species apart directly in the feces of 153 cattle from 27 villages.

### 5.6. Telling it apart from other large flukes

Before calling a slide *Fasciola*, you need to rule out two other flukes common in Asia (Table 3).

**Table 3.** Criteria for distinguishing four fluke species

| Species | Adult size | Shape, anterior end | Humans infected by eating |
| --- | --- | --- | --- |
| *Fasciola hepatica* | up to 30 × 15 mm | flat and broad; cone-shaped anterior end | vegetables, aquatic plants |
| *Fasciola gigantica* | up to 75 × 15 mm | as above, longer | vegetables, aquatic plants |
| *Fasciolopsis buski* (giant intestinal fluke) | 20–75 × 8–20 mm | poorly developed oral and ventral suckers | aquatic plants |
| *Clonorchis sinensis* (Chinese liver fluke) | 10–25 × 3–5 mm | lancet-shaped; two testes behind the ovary | raw, salted, pickled, or smoked freshwater fish |

Sources: CDC (2019a, 2024b, 2024c).

*Clonorchis* is much narrower than the specimen in Figure 4, so it is easy to rule out. *Fasciolopsis* is harder. Its size range overlaps that of *Fasciola*, it is also transmitted through aquatic plants, and Figure 4 does not show a cephalic cone, the detail that would tip the balance firmly toward *Fasciola*. Eggs do not separate the two *Fasciola* species either: they measure 130–150 µm long and 60–90 µm wide in both (CDC, 2019a).

### 5.7. Conclusion for the slide

The label that fits the evidence is "fluke of the family Fasciolidae, possibly *Fasciola* sp.; not identified to species." Going further requires the magnification or a scale bar, a clear image of the anterior end, and, if the specimen was collected in Vietnam, rDNA and mtDNA sequencing.

## 6. Fascioliasis in Vietnam and lymnaeid snails

### 6.1. An unprecedented spread

Before the outbreak, human fascioliasis appeared only sporadically in Vietnam, and liver fluke disease was usually blamed on *Clonorchis sinensis*. De et al. (2024) compiled patient records from hospitals in all 63 provinces and cities, from the first outbreak in 1995 to nationwide coverage in 2019: 53,109 patients, starting on the central coast, mostly adults and mostly women. Bui et al. (2016) likewise identified *F. gigantica* as the main species in Vietnam, highly endemic in the central region. From Table 5 of De et al. (2024), you can recompute the total number of cases, the share of women, and the peak month yourself.

```python
import pandas as pd

# Table 5 in De et al. (2024): patients by month of detection, 1995–2019
cases = pd.DataFrame({
    "month": range(1, 13),
    "female": [1425, 2035, 2642, 3145, 3943, 4825, 4261, 3478, 2972, 2537, 1925, 1492],
    "male":   [787, 1103, 1448, 1656, 2089, 2528, 2187, 1843, 1567, 1364, 1055, 802],
})
cases["total"] = cases["female"] + cases["male"]
print("Total:", cases["total"].sum(), "| female share:", round(cases["female"].sum() / cases["total"].sum() * 100, 1), "%")
peak = cases.loc[cases["total"].idxmax()]
print("Peak month:", peak["month"], "with", peak["total"], "cases")
print("May–August share:", round(cases.query("5 <= month <= 8")["total"].sum() / cases["total"].sum() * 100, 1), "%")
```

```text
Total: 53109 | female share: 65.3 %
Peak month: 6 with 7353 cases
May–August share: 47.4 %
```

![Human fascioliasis patients in Vietnam by month of detection, pooled over 1995–2019, redrawn from Table 5 of De et al](/vault-assets/bv-02-nganh-giun-dep-3-en-5f73013b.webp)

**Figure 5.** Human fascioliasis patients in Vietnam by month of detection, pooled over 1995–2019, redrawn from Table 5 of De et al. (2024).

Women made up 65.3% of patients, a share that barely changed across age groups or months. June is the peak, linked to vegetable consumption (De et al., 2024); the four months from May to August account for almost half of the year's cases.

### 6.2. Why the disease spread across the country

De et al. (2024) ruled out two hypotheses: hybrid flukes accompanying *F. gigantica*, and climate change (assessed through correlation with risk indices). According to the authors, flukes and snails spread along with human transport of livestock. The decisive link is the snail *Radix viridis*, an efficient vector that also colonizes new habitats very quickly. Livestock grazing on irrigated fields, where the snails live in high densities, does the rest. Livestock is a major reservoir: in Binh Dinh, a province on the central coast that is hyperendemic for human fascioliasis, 54.9% of cattle shed fluke eggs and 72.2% were seropositive (Nguyen et al., 2011).

### 6.3. The snail vectors

Dung et al. (2013) combined morphology and ITS2 sequences to identify three lymnaeid snail species in Vietnam: *Austropeplea viridis*, *Radix auricularia*, and *Radix rubiginosa* (a new record for the country). Only *A. viridis* was infected with *Fasciola*; it is common in all three regions of the country and lives in rice paddies, ditches, small canals, and flooded vegetable fields.

The name of the main snail species is not settled. De et al. (2024) write *Radix (Austropeplea) viridis*, treating *Austropeplea* as a subgenus of *Radix*, and their snail sequences match *R. (A.) viridis* sequences from Vietnam in GenBank. When reading the literature, you need to recognize both names. Nor should you assume that any freshwater snail is a liver fluke host; snail identification is a separate task, as covered in the article on [snails](/en/blog/nganh-than-mem-mollusca-oc/) in this series.

### 6.4. Risky vegetables and prevention

De et al. (2024) list several vegetables common in Vietnamese meals whose ecology suits them to carry metacercarial cysts, such as watercress, rau đắng (bitter herb), and rau răm (Vietnamese coriander); the irrigation canals of vegetable fields also give snails a route from one field to the next. Prevention therefore comes down to two things: not eating aquatic vegetables raw, and controlling flukes in livestock, along with how livestock is moved and grazed, under the One Health approach the authors propose.

## 7. Conclusion

Flatworms do without circulatory and respiratory systems because the flat body keeps every cell near the surface, the branched gut carries nutrients everywhere, and protonephridia maintain water balance. On the phylogenetic tree, the three parasitic classes form the clade Neodermata, sister to Bothrioplanida and nested among the turbellarian lineages. In Vietnam, a liver fluke that "looks like *F. hepatica*" can still carry *F. gigantica* mtDNA, so species identification needs molecular markers.

If you photograph a fluke slide, three small habits make the image far more useful: record the magnification or include a scale bar, record where the slide came from, and get a clear shot of the anterior end and the ventral sucker. The next article in the series moves on to [ribbon worms (Nemertea)](/en/blog/nganh-giun-voi-nemertea/), where the digestive tract gains an anus.

## References

Ashrafi, K., Valero, M. A., Panova, M., Periago, M. V., Massoud, J., & Mas-Coma, S. (2006). Phenotypic analysis of adults of *Fasciola hepatica*, *Fasciola gigantica* and intermediate forms from the endemic region of Gilan, Iran. *Parasitology International, 55*(4), 249–260. https://doi.org/10.1016/j.parint.2006.06.003

Berg, H. C. (1993). *Random walks in biology* (Expanded ed.). Princeton University Press. https://press.princeton.edu/books/paperback/9780691000640/random-walks-in-biology

Bui, T. D., Doanh, P. N., Saegerman, C., & Losson, B. (2016). Current status of fasciolosis in Vietnam: An update and perspectives. *Journal of Helminthology, 90*(5), 511–522. https://doi.org/10.1017/S0022149X15000929

Calvani, N. E. D., Ichikawa-Seki, M., Bush, R. D., Khounsy, S., & Šlapeta, J. (2020). Which species is in the faeces at a time of global livestock movements: Single nucleotide polymorphism genotyping assays for the differentiation of *Fasciola* spp. *International Journal for Parasitology, 50*(2), 91–101. https://doi.org/10.1016/j.ijpara.2019.12.002

Centers for Disease Control and Prevention. (2019a). *Fascioliasis* [DPDx – Laboratory identification of parasites of public health concern]. Retrieved December 25, 2026, from https://www.cdc.gov/dpdx/fascioliasis/index.html

Centers for Disease Control and Prevention. (2019b). *Diphyllobothriasis* [DPDx – Laboratory identification of parasites of public health concern]. Retrieved December 25, 2026, from https://www.cdc.gov/dpdx/diphyllobothriasis/index.html

Centers for Disease Control and Prevention. (2024a). *Taeniasis* [DPDx – Laboratory identification of parasites of public health concern]. Retrieved December 25, 2026, from https://www.cdc.gov/dpdx/taeniasis/index.html

Centers for Disease Control and Prevention. (2024b). *Fasciolopsiasis* [DPDx – Laboratory identification of parasites of public health concern]. Retrieved December 25, 2026, from https://www.cdc.gov/dpdx/fasciolopsiasis/index.html

Centers for Disease Control and Prevention. (2024c). *Clonorchiasis* [DPDx – Laboratory identification of parasites of public health concern]. Retrieved December 25, 2026, from https://www.cdc.gov/dpdx/clonorchiasis/index.html

De, N. V., Minh, P. N., Le, T. H., Dung, D. T., Duong, T. T., Tuan, B. V., Dong, L. T., Chau, N. V. V., Cuervo, P. F., Bargues, M. D., Valero, M. A., Gabrielli, A. F., Montresor, A., & Mas-Coma, S. (2024). A multidisciplinary analysis of over 53,000 fascioliasis patients along the 1995–2019 countrywide spread in Vietnam defines a new epidemiological baseline for One Health approaches. *One Health, 19*, 100869. https://doi.org/10.1016/j.onehlt.2024.100869

Dung, B. T., Doanh, P. N., The, D. T., Loan, H. T., Losson, B., & Caron, Y. (2013). Morphological and molecular characterization of lymnaeid snails and their potential role in transmission of *Fasciola* spp. in Vietnam. *The Korean Journal of Parasitology, 51*(6), 657–662. https://doi.org/10.3347/kjp.2013.51.6.657

Egger, B., Lapraz, F., Tomiczek, B., Müller, S., Dessimoz, C., Girstmair, J., Škunca, N., Rawlinson, K. A., Cameron, C. B., Beli, E., Todaro, M. A., Gammoudi, M., Noreña, C., & Telford, M. J. (2015). A transcriptomic-phylogenomic analysis of the evolutionary relationships of flatworms. *Current Biology, 25*(10), 1347–1353. https://doi.org/10.1016/j.cub.2015.03.034

García, H. H., Gonzalez, A. E., Evans, C. A. W., & Gilman, R. H. (2003). *Taenia solium* cysticercosis. *The Lancet, 362*(9383), 547–556. https://doi.org/10.1016/S0140-6736(03)14117-7

Garcia, H. H., Nash, T. E., & Del Brutto, O. H. (2014). Clinical symptoms, diagnosis, and treatment of neurocysticercosis. *The Lancet Neurology, 13*(12), 1202–1215. https://doi.org/10.1016/S1474-4422(14)70094-8

Kobayashi, A., Hamada, M., Yoshida, M., Kobayashi, Y., Tsutsui, N., Sekiguchi, T., Matsukawa, Y., Maejima, S., Gingell, J. J., Sekiguchi, S., Hamamoto, A., Hay, D. L., Morris, J. F., Sakamoto, T., & Sakamoto, H. (2022). Vasopressin-oxytocin–type signaling is ancient and has a conserved water homeostasis role in euryhaline marine planarians. *Science Advances, 8*(9), eabk0331. https://doi.org/10.1126/sciadv.abk0331

Kuchta, R., Scholz, T., Brabec, J., & Bray, R. A. (2008). Suppression of the tapeworm order Pseudophyllidea (Platyhelminthes: Eucestoda) and the proposal of two new orders, Bothriocephalidea and Diphyllobothriidea. *International Journal for Parasitology, 38*(1), 49–55. https://doi.org/10.1016/j.ijpara.2007.08.005

Laumer, C. E., Hejnol, A., & Giribet, G. (2015). Nuclear genomic signals of the 'microturbellarian' roots of platyhelminth evolutionary innovation. *eLife, 4*, e05503. https://doi.org/10.7554/eLife.05503

Le, T. H., De, N. V., Agatsuma, T., Thi Nguyen, T. G., Nguyen, Q. D., McManus, D. P., & Blair, D. (2008). Human fascioliasis and the presence of hybrid/introgressed forms of *Fasciola hepatica* and *Fasciola gigantica* in Vietnam. *International Journal for Parasitology, 38*(6), 725–730. https://doi.org/10.1016/j.ijpara.2007.10.003

Magley, R. A., & Rouhana, L. (2019). Tau tubulin kinase is required for spermatogenesis and development of motile cilia in planarian flatworms. *Molecular Biology of the Cell, 30*(17), 2155–2170. https://doi.org/10.1091/mbc.e18-10-0663

Nguyen, T. B. N., De, N. V., Nguyen, T. K. L., Quang, H. H., Doan, H. T. T., Agatsuma, T., & Le, T. H. (2018). Distribution status of hybrid types in large liver flukes, *Fasciola* species (Digenea: Fasciolidae), from ruminants and humans in Vietnam. *The Korean Journal of Parasitology, 56*(5), 453–461. https://doi.org/10.3347/kjp.2018.56.5.453

Nguyen, T. G. T., Le, T. H., Dao, T. H. T., Tran, T. L. H., Praet, N., Speybroeck, N., Vercruysse, J., & Dorny, P. (2011). Bovine fasciolosis in the human fasciolosis hyperendemic Binh Dinh province in Central Vietnam. *Acta Tropica, 117*(1), 19–22. https://doi.org/10.1016/j.actatropica.2010.09.003

Nguyen, T. G. T., Van De, N., Vercruysse, J., Dorny, P., & Le, T. H. (2009). Genotypic characterization and species identification of *Fasciola* spp. with implications regarding the isolates infecting goats in Vietnam. *Experimental Parasitology, 123*(4), 354–361. https://doi.org/10.1016/j.exppara.2009.09.001

Nikon Instruments. (n.d.). *Field of view (FOV)*. Glossary of microscopy terms. Retrieved December 24, 2026, from https://www.microscope.healthcare.nikon.com/resources/glossary/field-of-view

Periago, M. V., Valero, M. A., Panova, M., & Mas-Coma, S. (2006). Phenotypic comparison of allopatric populations of *Fasciola hepatica* and *Fasciola gigantica* from European and African bovines using a computer image analysis system (CIAS). *Parasitology Research, 99*(4), 368–378. https://doi.org/10.1007/s00436-006-0174-3

Reddien, P. W. (2018). The cellular and molecular basis for planarian regeneration. *Cell, 175*(2), 327–345. https://doi.org/10.1016/j.cell.2018.09.021

Rohde, K. (1997). The origins of parasitism in the Platyhelminthes: A summary interpreted on the basis of recent literature. *International Journal for Parasitology, 27*(6), 739–746. https://doi.org/10.1016/S0020-7519(97)00014-3

Scholz, T., Garcia, H. H., Kuchta, R., & Wicht, B. (2009). Update on the human broad tapeworm (genus *Diphyllobothrium*), including clinical relevance. *Clinical Microbiology Reviews, 22*(1), 146–160. https://doi.org/10.1128/CMR.00033-08

Tsai, I. J., Zarowiecki, M., Holroyd, N., Garciarrubio, A., Sánchez-Flores, A., Brooks, K. L., Tracey, A., Bobes, R. J., Fragoso, G., Sciutto, E., Aslett, M., Beasley, H., Bennett, H. M., Cai, J., Camicia, F., Clark, R., Cucher, M., De Silva, N., Day, T. A., … Berriman, M. (2013). The genomes of four tapeworm species reveal adaptations to parasitism. *Nature, 496*(7443), 57–63. https://doi.org/10.1038/nature12031

Waeschenbach, A., Brabec, J., Scholz, T., Littlewood, D. T. J., & Kuchta, R. (2017). The catholic taste of broad tapeworms – multiple routes to human infection. *International Journal for Parasitology, 47*(13), 831–843. https://doi.org/10.1016/j.ijpara.2017.06.004
