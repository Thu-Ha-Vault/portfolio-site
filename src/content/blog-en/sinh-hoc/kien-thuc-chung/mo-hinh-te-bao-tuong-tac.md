---
title: >-
  Animal and Plant Cells: Reading Diagrams Correctly, Building an Interactive
  Model
type: article
tags:
  - article
  - biology
  - cell-biology
  - biology-education
  - scientific-visualization
section: Sinh học
folder: Sinh học / Kiến thức chung
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Sinh học/BV - Mô hình tế bào tương tác
  (EN).md
url: /en/blog/mo-hinh-te-bao-tuong-tac/
topic: biology
updated: '2026-12-09'
date: '2026-12-09'
status: draft
lang: en
translationUrl: /blog/mo-hinh-te-bao-tuong-tac/
translationTitle: 'Tế bào động vật và thực vật: đọc đúng hình sơ đồ, dựng mô hình tương tác'
description: >-
  Animal vs. plant cells by microscopy evidence, what cell diagrams leave out,
  and how to build an interactive cell model that helps students remember.
isIndex: false
---
Animal cells and plant cells are both eukaryotic cells. The familiar differences (a cellulose wall, chloroplasts, a large central vacuole, centrosomes) hold only as "usually true," and a few of the shorthand labels on cell diagrams need a qualifier. For instance, the human mitochondrial ribosome has 80 proteins, 36 of which exist only in mitochondria (Amunts et al., 2015), and centrioles are found in every major eukaryotic group, lost only in certain lineages such as flowering plants (Carvalho-Santos et al., 2011). Below, the diagram is set next to 4 nm/voxel electron microscopy data and cryo-ET to show what the drawing leaves out. The second half explains how to build an interactive cell model (SVG + JSON) around principles such as retrieval practice and segmenting. It is written for advanced high school biology students, first-year undergraduates, and teachers who want to build digital learning materials; the end of the article has Python code for measuring the effect with normalized gain.

<div class="callout callout-note">
<p class="callout-title">Quick summary</p>

- Animal–plant comparisons need conditions attached: "flowering plants lack centrioles," not "only animals have centrosomes."
- A cell diagram is an argument about "who does what," not a photograph: it leaves out molecular density, motion, and true scale.
- From a ribosome (20–30 nm) to a cell (about 30 µm) is roughly three orders of magnitude; a log scale bar helps learners see that.
- A "hide labels" mode only works as self-testing when the tooltips and the list don't give the names away either.

</div>

## 1. What an interactive cell model is and how it's built

An interactive cell model is a cell diagram that learners can click: hover over an organelle to see its name, click to open a detailed cross-section, read a description of its structure and function, then follow a link to the full lesson. Unlike a printed figure, the model separates the **picture** from the **text**, so you can fix a label without redrawing anything.

The simplest build has three layers. The picture layer is a set of SVG files; each clickable part carries a `data-part="<key>"` attribute, and the group of text labels carries a `data-labels` attribute so they can all be hidden at once. The content layer is a single `data.json` file: each "view" (the whole cell or one cross-section) has a list of parts, and each part has a Vietnamese name, an English name, a 1–3 line description, an `open` key pointing to the cross-section it opens, and a `note` key pointing to the source lesson. The control layer is a bit of JavaScript that builds the tabs, the breadcrumb trail, the hover tooltip, the description panel, the list of chips, and the hide-labels button.

```mermaid
flowchart TB
    A["SVG: picture, each part has data-part"] --> C["JavaScript engine"]
    B["data.json: names, descriptions, cross-sections, links"] --> C
    C --> D["Animal / plant tabs"]
    C --> E["Tooltip, panel, chips"]
    C --> F["Cross-sections and breadcrumb"]
```

Here is the scale of one sample model built on this architecture.

| Component | Count |
|---|---|
| Views (2 whole-cell views + 13 cross-sections) | 15 |
| Clickable parts | 135 (13 in each whole-cell view) |
| Description lines | 257 |
| "Open cross-section" links | 28 |
| SVG files | 15 |

*Table 1. Size of a sample interactive cell model, counted from `data.json` and the SVG folder.*

Moving the content into JSON has one very practical payoff: a machine can check it. The Python snippet below counts views, parts, and description lines, and finds "open cross-section" links that point to a view that doesn't exist yet, a common bug as a model grows.

```python
import json

# A tiny data.json: 2 views; each part has a name, description, and cross-section (if any)
data = json.loads("""
{"start": "animal",
 "views": {
  "animal": {"title": "Animal cell", "parts": {
     "nucleus": {"name": "Nucleus", "vi": "Nhân tế bào", "desc": ["Double membrane with nuclear pores.", "Contains DNA."], "open": "nucleus"},
     "mitochondrion": {"name": "Mitochondrion", "vi": "Ti thể", "desc": ["Double membrane; folded inner membrane."], "open": "mitochondrion"},
     "membrane": {"name": "Plasma membrane", "vi": "Màng sinh chất", "desc": ["Phospholipid bilayer."]}}},
  "nucleus": {"title": "Nucleus cross-section", "parts": {
     "pore": {"name": "Nuclear pore", "vi": "Lỗ nhân", "desc": ["Controls traffic between nucleus and cytoplasm."]}}}
 }}
""")

views = data["views"]
parts = [(v, k, p) for v, view in views.items() for k, p in view["parts"].items()]
print("Views:", len(views))
print("Parts:", len(parts))
print("Description lines:", sum(len(p.get("desc", [])) for _, _, p in parts))
print("Cross-section links:", sum(1 for _, _, p in parts if "open" in p))
# Check: every "open" key must point to a view that exists
missing = [(v, k, p["open"]) for v, k, p in parts if "open" in p and p["open"] not in views]
print("Missing cross-sections:", missing)
```

Output: 2 views, 4 parts, 5 description lines, 2 cross-section links, and one bug caught: `('animal', 'mitochondrion', 'mitochondrion')`, meaning the "open mitochondrion cross-section" button has no target view. In a real model, a few other structural bugs are worth checking on a schedule: a `data-part` key in the SVG that isn't in the JSON (clicking it shows nothing), a key in the JSON that isn't in the SVG (its description never appears), and a `note` link pointing to a section that has been renamed. All three can be caught with the same kind of key-set comparison.

Checking structure by machine is the easy part. Checking the **content** of 257 description lines is harder, and that is the job of section 2.

## 2. Comparing animal and plant cells, and the labels that need precise wording

### 2.1. A comparison table with conditions

Both cells have a nucleus wrapped in a double membrane, endoplasmic reticulum, a Golgi apparatus, mitochondria, peroxisomes, ribosomes, a plasma membrane, and a cytoskeleton. Each organelle is covered in detail in [Cytoplasm, organelles, and the nucleus](/en/blog/te-bao-chat-bao-quan-va-nhan-te-bao/); membrane structure is in [The cell membrane and membrane transport](/en/blog/mang-te-bao-va-trao-doi-chat-qua-mang/). The table below lists only the differences, with the condition each one needs.

| Feature | Animal cell | Plant cell | Condition worth stating |
|---|---|---|---|
| Cellulose cell wall | No | Yes | – |
| Chloroplasts | No | Yes, in photosynthetic cells | Not every plant cell photosynthesizes |
| Large central vacuole | Usually not | Usually, in mature cells | – |
| Centrioles, basal bodies | Yes | Absent in flowering plants | Centrioles occur in every major eukaryotic group (Carvalho-Santos et al., 2011) |
| Typical lysosomes | Yes | Usually not drawn as in animals | The digestive role is usually assigned to the vacuole |
| Cytoskeleton | Yes | **Yes** | Often left out of plant drawings |

*Table 2. Animal and plant cells compared, with the conditions worth stating in a label.*

### 2.2. Shorthand labels that need more precise wording

A label on a diagram gets one line, so it is easy to shorten it until it's wrong. The table below lists shorthand phrasings that tend to show up on cell diagrams, next to wording that follows the evidence.

| Shorthand | More precise wording | Source |
|---|---|---|
| "Mitochondrial ribosomes are 70S, like bacteria's" | Mitochondrial ribosomes differ between groups of organisms; in humans they are very different from bacterial ribosomes, with 80 proteins, 36 of them specific to mitochondria | Amunts et al. (2015) |
| "The nuclear envelope can't repair itself" | The nuclear envelope can rupture in interphase when a cell squeezes through tight spaces, and it is repaired by ESCRT III | Raab et al. (2016) |
| "Humans and primates lack urate oxidase" | Urate oxidase activity was lost in hominoids (humans and apes) | Oda et al. (2002) |
| "Only animal cells have centrosomes" | Centrioles/basal bodies occur in every major eukaryotic group; they were lost in flowering plants, some fungi, and some amoebas | Carvalho-Santos et al. (2011) |
| "Mitochondrial and chloroplast DNA is naked and circular" | Mammalian mitochondrial DNA is packed into nucleoids of about 100 nm; most chloroplast DNA in the cell is not in genome-sized circles | Kukat et al. (2011); Bendich (2004) |
| "Rough ER near the nucleus, smooth ER farther out" | The ER is one continuous membrane system with sheet and tubule domains; the peripheral ER is mostly a dense, fast-moving tubular matrix | Shibata et al. (2006); Nixon-Abell et al. (2016) |

*Table 3. Shorthand phrasings and evidence-based wording.*

**Mitochondrial ribosomes.** The "70S like bacteria" line comes from endosymbiotic theory: mitochondria descend from bacteria, so their ribosomes are pictured as bacterial ones. A 3.5 Å cryo-EM structure of the human mitochondrial ribosome shows a "highly divergent" machine: 80 extensively interconnected proteins, 36 of them found only in mitochondria, three rRNA molecules, and many intersubunit bridges not seen in bacteria (Amunts et al., 2015). It makes just 13 proteins, all of them parts of the oxidative phosphorylation complexes. That study describes the human mitochondrial ribosome; for other organelles or other species, a label should name what was actually measured rather than give one sedimentation coefficient for every "organelle ribosome."

**The nuclear envelope.** This double membrane normally breaks down only temporarily, during mitosis. Raab et al. (2016) found that it also opens frequently in mammalian cells migrating during interphase, when the nucleus is squeezed through narrow gaps. Nuclear proteins leak out, cytoplasmic proteins get in, and the tear is quickly sealed by an ESCRT-dependent mechanism. The ruptures coincide with DNA double-strand breaks, so cells survive well only when both the envelope repair machinery and DNA repair work efficiently. The line "can't repair itself" should go.

**Urate oxidase in peroxisomes.** Oda et al. (2002) compared urate oxidase (Uox) gene sequences across many primate species. In the human and great ape clade, the gene was inactivated by a nonsense mutation in exon 2; in the gibbon lineage, it was inactivated by a different, independent mutation. Other primates still carry a working Uox gene, so "humans and primates" is too broad. The right label is "hominoids."

**Centrosomes and centrioles.** Centrioles and basal bodies are cylindrical organelles built from microtubules that form centrosomes, cilia, and flagella. They are ancestral and present in every major eukaryotic group (Carvalho-Santos et al., 2011). In the full text, the authors give angiosperms (flowering plants) as an example of organisms that lost centrioles and cilia entirely, along with some fungi and amoebas. Not every plant is like that: in ferns, the cells that become flagellated sperm still build basal bodies from scratch (de novo), with tight control over their number and timing (Carvalho-Santos et al., 2011). So the accurate line is "flowering plant cells lack centrioles," and flowering plant cells divide perfectly well without them.

**Mitochondrial and chloroplast DNA.** Both "naked" and "circular" need qualifiers. Mitochondrial DNA has no histones, but it isn't bare in the matrix. In mammals it sits in nucleoids of fairly uniform size, about 100 nm, which hold on average about 1.4 mtDNA molecules packed with the protein TFAM (Kukat et al., 2011). For chloroplasts, Bendich (2004) argues that only a small fraction of chloroplast DNA is in genome-sized circles; most of it forms branched, multigenome structures, and in maize linear forms are the most common. According to Bendich, the "circular chromosome" image mostly comes from gene maps, and a map can't tell a circle from a line. This is the view of an essay, so a safe label reads: "DNA without histones, packed into nucleoids; the gene map is circular."

**The endoplasmic reticulum.** Splitting the ER into "rough near the nucleus, smooth farther out" is easy to draw, but the ER is one continuous membrane system; flat sheets usually carry ribosomes and tubules are usually smooth (Shibata et al., 2006). Super-resolution imaging with high temporal resolution shows that many peripheral structures that look like "sheets" are actually very dense, fast-moving tubular matrices (Nixon-Abell et al., 2016). The label can stay, but it should gain one line: "rough and smooth are two domains of the same membrane system."

### 2.3. An easily missed similarity: the plant cytoskeleton

Cell diagrams usually draw the cytoskeleton in the animal cell and leave it out of the plant cell, because the plant drawing is already crowded with the wall, chloroplasts, and vacuole. Learners easily conclude that plant cells have no cytoskeleton. The opposite is true. In leaf cells of *Nicotiana clevelandii*, Golgi stacks move quickly along the cortical ER network, following actin bundles whose shape matches the ER network, and the movement stops when an actin inhibitor is applied (Boevink et al., 1998). Plant Golgi, then, is not one fixed block near the nucleus as in the animal drawing, but many small mobile stacks. An interactive model should add a cytoskeleton view to the plant tab, with at least the actin bundles.

### 2.4. Numbers in labels need sources

Organelle labels often carry numbers like the width of the perinuclear space, the percentage of protein in the inner mitochondrial membrane, or how much the cristae increase surface area. Numbers feel precise, but if they can't be traced to a source, learners don't know which cell type they apply to or how they were measured. A practical rule: every number in `data.json` comes with a source field, and any number without a source is dropped. Well-sourced figures, such as the 25 nm diameter of microtubules (Choi et al., 2009) or the 20–30 nm diameter of ribosomes (National Institute of General Medical Sciences [NIGMS], 2021), can be used to build the scale bar in section 3.

## 3. What a cell diagram simplifies

Fixing labels is a text job. What's left is the drawing itself, which simplifies the cell along at least five dimensions.

**Quantity.** The animal view in the sample model from Table 1 draws 3 mitochondria, 2 peroxisomes, 10 lysosomes, and about 20 free ribosomes. Real data live on a different scale. Heinrich et al. (2021) imaged whole cells by FIB-SEM at near-isotropic 4 nm/voxel resolution, annotated up to 35 classes of organelles and structures, from ER to microtubules and ribosomes, and trained deep learning models to segment them automatically. The results allow direct measurement of things that couldn't be measured before, such as spatial interactions between organelles, and they are shared openly through the OpenOrganelle repository. Put a diagram next to a dataset like that, and learners immediately see that "3 mitochondria" is a symbol, not a count.

**Shape and motion.** Mitochondria are usually drawn as stationary beans. In many cell types they form a branched network that constantly fuses and divides, and their shape changes with the cell's energy needs (Friedman & Nunnari, 2014). The peripheral ER moves so fast that long exposures make dense tubules look like sheets (Nixon-Abell et al., 2016). Plant Golgi rides on actin tracks (Boevink et al., 1998). A still image can't show any of this, and Iwasa (2010) names exactly that limitation: model figures often struggle to convey the motion, structure, and location of molecules.

**Molecular density.** On the diagram, the cytoplasm is a smooth single-color background. In a real cell, the interior is packed with macromolecules, and this macromolecular crowding has surprisingly large effects on both the rates and the equilibria of interactions between macromolecules (Ellis, 2001). Ellis also points out that most of these reactions are studied outside cells, in dilute buffer; an empty-looking diagram reinforces exactly that habit of mind. Goodsell et al. (2020) show another way to draw: combining structural data, proteomics, and microscopy to paint the cell at the mesoscale, where each molecule has roughly the right shape and relative size.

**Scale.** On a cell diagram, ribosomes, microtubules, and mitochondria are often drawn at nearly the same size so they're visible. Figure 1 puts them on a log scale.

![Typical sizes of several cell components on a log scale](/vault-assets/bv-mo-hinh-te-bao-tuong-tac-1-en-97bb8f0a.webp)
*Figure 1. Typical sizes of several cell components on a log scale. Blue bars show ranges; red dots show geometric means. Data: NIGMS (2021) for the cell, nucleus, mitochondrion, and ribosome; Choi et al. (2009) for microtubules; Kukat et al. (2011) for mitochondrial nucleoids.*

From a 20–30 nm ribosome to a cell with an average diameter of about 30 µm is roughly three orders of magnitude. Drawn to scale in a 600 px figure, with the cell filling the frame, a ribosome would be only about half a pixel. An interactive model can handle this with a scale bar that changes with zoom level, or with a separate "true scale" mode.

**Molecular-level images of intact cells.** Cryo-electron tomography (cryo-ET) images cells that have been rapidly frozen, without staining or chemical fixation. Mahamid et al. (2016) used it on the region around the nucleus of HeLa cells and could see ribosomes, nuclear pores, nucleosome chains, and the lamina in their actual positions. This is the closest "photograph" to the picture a diagram is trying to summarize.

**The composite cell.** The "animal cell" in a diagram isn't any real cell type: it gathers organelles from many cell types into one outline. Muscle cells, liver cells, and lymphocytes differ clearly in how much ER and how many mitochondria they have, just as mitochondria change with the cell's needs (Friedman & Nunnari, 2014). The label should say so: "typical animal cell (composite diagram)."

**Why diagrams are still needed.** None of these limitations is a reason to drop cell diagrams. Iwasa (2010) describes the model figure as the way cell biologists compress knowledge and hypotheses into a picture that's easy to communicate. The risk is that visual conventions, over time, turn into ways of thinking: a workshop on depicting condensates in cells concluded that existing drawing conventions can skew how researchers interpret their results (Liu et al., 2023). For learners, the safe approach is to let the picture say outright that it is a diagram.

## 4. Designing the interface with learning science

Each feature of an interactive model should be tied to a learning principle with evidence behind it, and each principle has a common way of getting it wrong.

| Feature | Principle | Source | Pitfall | What to do |
|---|---|---|---|---|
| Hide labels for self-testing | Retrieval practice, testing effect | Roediger & Karpicke (2006); Karpicke & Blunt (2011); Dunlosky et al. (2013) | Tooltips and chips still show the names | In test mode, every place a name appears becomes "?" until the learner clicks "Show answer" |
| Labels near the picture, panel beside it | Spatial contiguity | Ginns (2006); Mayer (2008) | Touchscreens have no hover | First tap shows the name, second tap opens the cross-section |
| Drill down from whole cell to cross-section | Segmenting, learner control | Mayer & Chandler (2001); Mayer & Moreno (2003) | The panel gets crammed with text | Keep 1–3 lines per part; put detail in the linked lesson |
| Two tabs, animal / plant | Multiple representations | Ainsworth (2006) | The same organelle has different colors in the two tabs | Consistent colors; a "show differences only" mode |

*Table 4. Features, principles, pitfalls, and what to do.*

**Hiding labels for self-testing.** Roediger and Karpicke (2006) had students read passages and then either take a recall test or reread. On a final test after 5 minutes, rereading did better; after 2 days and after 1 week, the group that had taken the test remembered much more, even though the rereading group felt more confident about their memory. Karpicke and Blunt (2011) showed that retrieval practice produced deeper understanding than studying with concept maps, even when the final test was itself drawing a concept map. Dunlosky et al.'s (2013) review of ten learning techniques rated practice testing and distributed practice as high utility.

Hiding labels is how retrieval practice gets into the model: look at the picture, recall the name, then check the answer. The pitfall is hiding only the SVG label group with a line of CSS like `.ix-nolabels [data-labels] { display: none; }` while the hover tooltip and the panel chips still pull `part.name` for display. A learner hovers and sees the name right away, with nothing to recall. The fix is to route every place a name appears through a single function:

```javascript
// Text shown in tooltips and chips: in self-test mode, never reveal the name
function labelFor(part, quizMode, revealed) {
  if (!quizMode || revealed.has(part.key)) return part.name;
  return "?";
}

// Quick test
const mito = { key: "mitochondrion", name: "Mitochondrion" };
const revealed = new Set();
console.log(labelFor(mito, false, revealed)); // Mitochondrion
console.log(labelFor(mito, true, revealed));  // ?
revealed.add("mitochondrion");                 // learner clicks "Show answer"
console.log(labelFor(mito, true, revealed));  // Mitochondrion
```

**Labels near the picture.** Ginns's (2006) meta-analysis of 50 independent studies found that placing related information close together in space or time helps novices, especially with complex material. Mayer (2008) includes this principle among his 10 principles of multimedia design. A tooltip beside the organelle and a panel right next to the picture apply it directly. One limitation: phones have no hover, so a touch convention has to stand in for it.

**Drilling down layer by layer.** Clicking a mitochondrion to open its cross-section, with a breadcrumb showing where you are, is segmenting plus learner control of pacing. Mayer and Chandler (2001) let learners control the pace of a narrated animation; that group did better on a transfer test, though not on a recall test. Mayer and Moreno (2003) list segmenting among the ways to reduce cognitive overload, based on the assumption that each channel for processing pictures and words has limited capacity, within the line of cognitive load theory going back to Sweller (1988).

```mermaid
flowchart TB
    A["Whole cell: identify organelles"] --> B["Cross-section: structure of each part"]
    B --> C["Linked lesson: detailed function"]
    C --> D["Go back, hide labels, self-test"]
```

**Two tabs and multiple representations.** The whole-cell picture, the cross-sections, the descriptions, and the linked lessons are four representations of the same content. Ainsworth's (2006) DeFT framework, as it is commonly summarized, distinguishes three functions of multiple representations: complementing each other, constraining each other's interpretation, and helping learners build deeper understanding by drawing out what they share; the cost is that learners have to translate between them. With animal and plant tabs, that translation is easier when the same organelle has the same color and the same relative position in both.

## 5. A small pre/post evaluation

A good-looking model doesn't necessarily help anyone learn. The cheapest way to find out is a small pre/post measurement.

**Design.** Have 10–20 volunteer students take a 12–15 question test before studying, study with the model for 15 minutes, and take an equivalent test 1 week later. Measure at 1 week rather than right after the session because, as Roediger and Karpicke (2006) showed, immediate and delayed results can point in opposite directions.

| Question type | Example |
|---|---|
| Identification | On the unlabeled picture, what is structure number 4? |
| Function | What mechanism repairs ruptures in the nuclear envelope during interphase? (answer: the ESCRT III complex) |
| Shorthand misconceptions | True or false: "No plant cell has centrioles." |
| Scale | A mitochondrion 1–2 µm long is roughly how many times the diameter of a ribosome? |

*Table 5. Sample questions.*

**The metric.** Hake (1998) proposed normalized gain ⟨g⟩ = (post score − pre score) / (100 − pre score), computed from the class-average percentage scores. In a survey of 62 introductory physics courses with 6,542 students, traditionally taught courses averaged ⟨g⟩ = 0.23 ± 0.04, while courses that made heavy use of interactive-engagement methods averaged 0.48 ± 0.14. The code below computes ⟨g⟩ on **simulated** data:

```python
import pandas as pd

# SIMULATED data: scores (%) for 8 learners before and 1 week after studying with the model
df = pd.DataFrame({
    "learner": ["A", "B", "C", "D", "E", "F", "G", "H"],
    "pre":     [40, 55, 30, 65, 50, 45, 70, 35],
    "post":    [70, 75, 50, 80, 60, 70, 85, 55],
})

df["g"] = (df["post"] - df["pre"]) / (100 - df["pre"])   # each learner's gain

# Hake (1998) computes <g> from the class-average scores
pre, post = df["pre"].mean(), df["post"].mean()
g_class = (post - pre) / (100 - pre)

print(df.round(2).to_string(index=False))
print(f"Pre: {pre:.1f}%  Post: {post:.1f}%  Group <g>: {g_class:.2f}")
print(f"Mean of individual g: {df['g'].mean():.2f}")
```

With this simulated data, the average score rises from 48.8% to 68.1%, the group's ⟨g⟩ is 0.38, and the mean of the individual g values is 0.39.

The two numbers are close here, but they won't always be. Hake's ⟨g⟩ is computed from the group's average scores. An individual g, on the other hand, is very sensitive for someone with a high pre score, because the denominator 100 − pre is small: a difference of a few points swings g a lot and pulls the mean of individual g away from ⟨g⟩. When you report results, say which one you used. It also helps to split scores by the question types in Table 5: a model might be great for identifying organelles and do almost nothing for the scale questions, and that is exactly what you need to know to improve it. For anyone whose pre score is close to 100%, g means almost nothing; leave them out of the per-learner calculation or report them separately.

**Limitations.** The sample is small, there's no randomized control group, and the pretest is itself a round of retrieval practice (the testing effect at work). The results are descriptive only.

**Ethics.** Participants give consent, no personal information is collected, and only aggregate numbers are reported.

## 6. Conclusion

A cell diagram is an argument about "who does what" inside the cell, not a photograph. That argument is useful when viewers know what it has left out: molecular density, motion, true scale, and the differences between cell types. For someone building an interactive model, a sensible order of priorities is:

1. Fix the labels first. Changing a line of text costs less than redrawing a picture, and most of the distortions live in the text: mitochondrial ribosomes, centrioles in plants, organelle DNA, the nuclear envelope.
2. Mark every whole-cell view as a "composite diagram."
3. Add a scale bar, or a true-scale mode.
4. Add the cytoskeleton to the plant cell.
5. Make a self-test mode that really tests: no tooltips or chips that give away the name.
6. Measure with a small pre/post test, with the delayed test one week later.

## Frequently asked questions

**Do plant cells have centrosomes?** Flowering plant cells have no centrioles, so they have no centrosome in the sense of a centriole pair; they still divide normally. Centrioles and basal bodies occur in every major eukaryotic group and were lost only in certain lineages; the flagellated sperm of ferns still build basal bodies (Carvalho-Santos et al., 2011).

**Are mitochondrial ribosomes 70S or 80S?** It's better not to assign one shared number. Human mitochondrial ribosomes are very different from bacterial ones, with 80 proteins, 36 of them found only in mitochondria (Amunts et al., 2015). Ribosomes in the cytoplasm of eukaryotic cells are 80S.

**Do plant cells have a cytoskeleton?** Yes. A clear example is Golgi in leaf cells moving along actin bundles and stopping when actin is inhibited (Boevink et al., 1998).

**Why do diagrams often draw mitochondria as beans?** Because a diagram needs an easily recognized symbol. In many cells, mitochondria are a dynamic network that constantly fuses and divides (Friedman & Nunnari, 2014).

**What tools do you need to build an interactive cell model?** An SVG editor, a JSON file for the content, and a small piece of JavaScript to connect the two; section 1 has the data structure and the checking code.

## References

Ainsworth, S. (2006). DeFT: A conceptual framework for considering learning with multiple representations. *Learning and Instruction, 16*(3), 183–198. https://doi.org/10.1016/j.learninstruc.2006.03.001

Amunts, A., Brown, A., Toots, J., Scheres, S. H. W., & Ramakrishnan, V. (2015). The structure of the human mitochondrial ribosome. *Science, 348*(6230), 95–98. https://doi.org/10.1126/science.aaa1193

Bendich, A. J. (2004). Circular chloroplast chromosomes: The grand illusion. *The Plant Cell, 16*(7), 1661–1666. https://doi.org/10.1105/tpc.160771

Boevink, P., Oparka, K., Santa Cruz, S., Martin, B., Betteridge, A., & Hawes, C. (1998). Stacks on tracks: The plant Golgi apparatus traffics on an actin/ER network. *The Plant Journal, 15*(3), 441–447. https://doi.org/10.1046/j.1365-313x.1998.00208.x

Carvalho-Santos, Z., Azimzadeh, J., Pereira-Leal, J. B., & Bettencourt-Dias, M. (2011). Tracing the origins of centrioles, cilia, and flagella. *The Journal of Cell Biology, 194*(2), 165–175. https://doi.org/10.1083/jcb.201011152

Choi, M. C., Raviv, U., Miller, H. P., Gaylord, M. R., Kiris, E., Ventimiglia, D., Needleman, D. J., Kim, M. W., Wilson, L., Feinstein, S. C., & Safinya, C. R. (2009). Human microtubule-associated-protein tau regulates the number of protofilaments in microtubules: A synchrotron x-ray scattering study. *Biophysical Journal, 97*(2), 519–527. https://doi.org/10.1016/j.bpj.2009.04.047

Dunlosky, J., Rawson, K. A., Marsh, E. J., Nathan, M. J., & Willingham, D. T. (2013). Improving students' learning with effective learning techniques: Promising directions from cognitive and educational psychology. *Psychological Science in the Public Interest, 14*(1), 4–58. https://doi.org/10.1177/1529100612453266

Ellis, R. J. (2001). Macromolecular crowding: Obvious but underappreciated. *Trends in Biochemical Sciences, 26*(10), 597–604. https://doi.org/10.1016/s0968-0004(01)01938-7

Friedman, J. R., & Nunnari, J. (2014). Mitochondrial form and function. *Nature, 505*(7483), 335–343. https://doi.org/10.1038/nature12985

Ginns, P. (2006). Integrating information: A meta-analysis of the spatial contiguity and temporal contiguity effects. *Learning and Instruction, 16*(6), 511–525. https://doi.org/10.1016/j.learninstruc.2006.10.001

Goodsell, D. S., Olson, A. J., & Forli, S. (2020). Art and science of the cellular mesoscale. *Trends in Biochemical Sciences, 45*(6), 472–483. https://doi.org/10.1016/j.tibs.2020.02.010

Hake, R. R. (1998). Interactive-engagement versus traditional methods: A six-thousand-student survey of mechanics test data for introductory physics courses. *American Journal of Physics, 66*(1), 64–74. https://doi.org/10.1119/1.18809

Heinrich, L., Bennett, D., Ackerman, D., Park, W., Bogovic, J., Eckstein, N., Petruncio, A., Clements, J., Pang, S., Xu, C. S., Funke, J., Korff, W., Hess, H. F., Lippincott-Schwartz, J., Saalfeld, S., Weigel, A. V., & COSEM Project Team. (2021). Whole-cell organelle segmentation in volume electron microscopy. *Nature, 599*(7883), 141–146. https://doi.org/10.1038/s41586-021-03977-3

Iwasa, J. H. (2010). Animating the model figure. *Trends in Cell Biology, 20*(12), 699–704. https://doi.org/10.1016/j.tcb.2010.08.005

Karpicke, J. D., & Blunt, J. R. (2011). Retrieval practice produces more learning than elaborative studying with concept mapping. *Science, 331*(6018), 772–775. https://doi.org/10.1126/science.1199327

Kukat, C., Wurm, C. A., Spåhr, H., Falkenberg, M., Larsson, N.-G., & Jakobs, S. (2011). Super-resolution microscopy reveals that mammalian mitochondrial nucleoids have a uniform size and frequently contain a single copy of mtDNA. *Proceedings of the National Academy of Sciences, 108*(33), 13534–13539. https://doi.org/10.1073/pnas.1109263108

Liu, D., Riggi, M., Lee, H. O., Currie, S. L., Goodsell, D. S., Iwasa, J. H., & Rog, O. (2023). Depicting a cellular space occupied by condensates. *Molecular Biology of the Cell, 34*(10), tp2. https://doi.org/10.1091/mbc.E22-11-0519

Mahamid, J., Pfeffer, S., Schaffer, M., Villa, E., Danev, R., Kuhn Cuellar, L., Förster, F., Hyman, A. A., Plitzko, J. M., & Baumeister, W. (2016). Visualizing the molecular sociology at the HeLa cell nuclear periphery. *Science, 351*(6276), 969–972. https://doi.org/10.1126/science.aad8857

Mayer, R. E. (2008). Applying the science of learning: Evidence-based principles for the design of multimedia instruction. *American Psychologist, 63*(8), 760–769. https://doi.org/10.1037/0003-066X.63.8.760

Mayer, R. E., & Chandler, P. (2001). When learning is just a click away: Does simple user interaction foster deeper understanding of multimedia messages? *Journal of Educational Psychology, 93*(2), 390–397. https://doi.org/10.1037/0022-0663.93.2.390

Mayer, R. E., & Moreno, R. (2003). Nine ways to reduce cognitive load in multimedia learning. *Educational Psychologist, 38*(1), 43–52. https://doi.org/10.1207/S15326985EP3801_6

National Institute of General Medical Sciences. (2021, March 17). *Take a tour of your cells' organelles!* Biomedical Beat Blog. https://www.nigms.nih.gov/node/145551

Nixon-Abell, J., Obara, C. J., Weigel, A. V., Li, D., Legant, W. R., Xu, C. S., Pasolli, H. A., Harvey, K., Hess, H. F., Betzig, E., Blackstone, C., & Lippincott-Schwartz, J. (2016). Increased spatiotemporal resolution reveals highly dynamic dense tubular matrices in the peripheral ER. *Science, 354*(6311), aaf3928. https://doi.org/10.1126/science.aaf3928

Oda, M., Satta, Y., Takenaka, O., & Takahata, N. (2002). Loss of urate oxidase activity in hominoids and its evolutionary implications. *Molecular Biology and Evolution, 19*(5), 640–653. https://doi.org/10.1093/oxfordjournals.molbev.a004123

Raab, M., Gentili, M., de Belly, H., Thiam, H. R., Vargas, P., Jimenez, A. J., Lautenschlaeger, F., Voituriez, R., Lennon-Duménil, A. M., Manel, N., & Piel, M. (2016). ESCRT III repairs nuclear envelope ruptures during cell migration to limit DNA damage and cell death. *Science, 352*(6283), 359–362. https://doi.org/10.1126/science.aad7611

Roediger, H. L., & Karpicke, J. D. (2006). Test-enhanced learning: Taking memory tests improves long-term retention. *Psychological Science, 17*(3), 249–255. https://doi.org/10.1111/j.1467-9280.2006.01693.x

Shibata, Y., Voeltz, G. K., & Rapoport, T. A. (2006). Rough sheets and smooth tubules. *Cell, 126*(3), 435–439. https://doi.org/10.1016/j.cell.2006.07.019

Sweller, J. (1988). Cognitive load during problem solving: Effects on learning. *Cognitive Science, 12*(2), 257–285. https://doi.org/10.1207/s15516709cog1202_4
