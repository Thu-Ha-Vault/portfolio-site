---
title: >-
  The cell membrane: from the fluid mosaic model to lipid rafts, aquaporins and
  ion pumps
type: article
tags:
  - article
  - biology
  - cell-biology
  - membrane-biology
  - membrane-transport
section: Sinh học
folder: Sinh học / Kiến thức chung / A - Sinh học tế bào
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Sinh học/BV - 02 - Màng tế bào và trao đổi
  chất qua màng (EN).md
url: /en/blog/mang-te-bao-va-trao-doi-chat-qua-mang/
topic: biology
updated: '2026-12-02'
date: '2026-12-02'
status: draft
order: 2
lang: en
translationUrl: /blog/mang-te-bao-va-trao-doi-chat-qua-mang/
translationTitle: 'Màng tế bào: từ mô hình khảm động đến lipid raft, aquaporin và bơm ion'
description: >-
  The cell membrane and the fluid mosaic model: key experiments 1925–2018, lipid
  rafts, membrane viscosity, aquaporins, the Na⁺/K⁺ pump and four transport
  routes.
isIndex: false
---
The cell membrane (plasma membrane) is a phospholipid bilayer with proteins embedded in it and carbohydrates attached to its outer face, as described by Singer and Nicolson's fluid mosaic model of 1972. The bilayer blocks ions and polar solutes, so everything that crosses it takes one of four routes: diffusion through the bilayer, passage through a channel or transporter, active transport, or exocytosis and endocytosis. That separation has a price: in mammals, the Na⁺/K⁺ pump alone uses about 19–28% of the oxygen consumption coupled to ATP synthesis (Rolfe & Brown, 1997). This article walks through the original experiments from 1925 to 2018 and is written for advanced high school biology students, first-year undergraduates and teachers who want a sourced background reading.

<div class="callout callout-note">
<p class="callout-title">Key points</p>

- The core of the fluid mosaic model still holds after more than 50 years: a lipid bilayer, embedded proteins, and molecules that move within the plane of the membrane (Nicolson, 2014).
- The membrane is not a uniform "lipid sea." It is divided into compartments by the cytoskeleton beneath it and contains domains rich in cholesterol and sphingolipids called lipid rafts, a concept that is still debated.
- Membrane fluidity is a quantity the cell regulates (homeoviscous adaptation), and it even affects the rate of respiration.
- Aquaporins are selective water channels; in plants they are gated and close when cells run short of O₂ or water.
- Primary active transport uses ATP directly; secondary active transport uses ion gradients built by pumps.

</div>

## 1. What the cell membrane is: the fluid mosaic model on one page

Every cell is surrounded by a plasma membrane that encloses its cytoplasm. In eukaryotic cells, internal membranes also divide the cytoplasm into compartments and organelles so that reactions run in an orderly way (see [the article on the cytoplasm, organelles and nucleus](/en/blog/te-bao-chat-bao-quan-va-nhan-te-bao/)). The plasma membrane and organelle membranes are together called biological membranes, and they share the same basic architecture.

The plasma membrane has four groups of components (Singer & Nicolson, 1972; Alberts et al., 2002):

1. **Phospholipids** form a bilayer, with their hydrophilic heads facing the water on both sides and their hydrophobic tails facing inward. This is the framework of the membrane and its main barrier.
2. **Proteins** sit within the bilayer or attach to either face of it and carry out most of its functions: transport, enzymatic activity, receptors, anchoring the membrane to the cytoskeleton, and joining cells together.
3. **Cholesterol** lies between phospholipid molecules in animal cell membranes and affects fluidity and permeability.
4. **Carbohydrates** occur only on the outer face, bound to lipids as glycolipids or to proteins as glycoproteins.

![The fluid mosaic model of the plasma membrane: a phospholipid bilayer, integral and peripheral proteins, cholesterol, and carbohydrates on the outer face](/vault-assets/bv-02-mang-te-bao-va-trao-oi-chat-qua-mang-3-en-aba15355.svg)

*Figure 1. The fluid mosaic model of the plasma membrane: a phospholipid bilayer, integral and peripheral proteins, cholesterol, and carbohydrates on the outer face.*

The name has two parts. "Mosaic" refers to proteins scattered through the lipid layer like tiles set into a background. Singer and Nicolson (1972) divided membrane proteins into two kinds. **Integral proteins** insert deeply into or span the bilayer and can be removed only by disrupting the lipid layer. **Peripheral proteins** are loosely attached to the surface. "Fluid" means that lipids and many proteins can move within the plane of the membrane, like objects floating on a two-dimensional liquid.

The membrane is also **asymmetric**: its two lipid layers differ in composition. Phosphatidylserine, for example, sits almost entirely in the inner layer, and phospholipid translocators (flippases) maintain this distribution (Alberts et al., 2002). Carbohydrates face only outward, so the side facing the environment and the side facing the cytoplasm are very different. Section 3 shows that this asymmetry lasts because phospholipids very rarely flip on their own from one layer to the other.

## 2. Four ways across the membrane

The core of the bilayer is a thin layer of hydrocarbon chains. Ions carry a charge and are surrounded by water, so they can hardly enter this layer at all: synthetic bilayers are about 10⁹ times more permeable to water than to Na⁺ or K⁺ (Alberts et al., 2002). Only small nonpolar molecules such as O₂ and CO₂, or lipid-soluble substances, diffuse straight through the bilayer. Everything else needs a protein, or needs the membrane itself to bend around it.

### Channels and transporters: two different kinds of protein

Membrane transport proteins come in two kinds that work differently (Alberts et al., 2002):

- **Channels** form a water-filled pore across the membrane. Solutes pass through the pore without binding tightly to the protein, and selection depends mainly on size and charge. Channels let substances through very quickly. Ion channels and aquaporins belong to this group.
- **Transporters (carriers)** bind a specific solute and then change shape to move it to the other side. Each cycle moves only one or a few molecules, so they are much slower than channels.

Glucose enters most animal cells passively through a **transporter**, not a channel (Alberts et al., 2002). Because a transporter has to bind each molecule, it can become saturated at high solute concentrations, much as an enzyme becomes saturated with substrate.

### The electrochemical gradient

For an uncharged substance such as glucose, diffusion is driven by the concentration difference. For an ion, the driving force is the **electrochemical gradient**: the combined effect of the concentration difference and the membrane potential (Alberts et al., 2002). The inner face of the plasma membrane is usually more negative than the outer face. A cation such as Na⁺ is therefore pulled into the cell by both forces, while for K⁺ the two forces point in opposite directions. "Downhill" and "uphill" have to be judged by the electrochemical gradient, not by concentration alone.

The diagram below summarizes how to work out which route a substance takes.

```mermaid
flowchart TB
    A["Substance to cross the membrane"] --> B{"Small and nonpolar<br/>or lipid-soluble?"}
    B -->|Yes| C["Diffusion through the bilayer<br/>O₂, CO₂"]
    B -->|No| D{"Macromolecule<br/>or large particle?"}
    D -->|Yes| E["Exocytosis / endocytosis<br/>membrane deforms, uses energy"]
    D -->|No| F{"Moving down its<br/>electrochemical gradient?"}
    F -->|Yes| G["Passive transport<br/>via channel or transporter"]
    F -->|No| H["Active transport<br/>primary or secondary"]
```

*Figure 2. Choosing a route across the membrane by size, polarity and the direction of the electrochemical gradient.*

**Table 1.** Four routes across the plasma membrane

| | Diffusion through the bilayer | Passive, via protein | Active transport | Exocytosis and endocytosis |
|---|---|---|---|---|
| Driving force | Concentration difference | Concentration or electrochemical gradient | ATP (primary), ion gradient (secondary), light | Cellular energy, membrane deformation |
| Direction | Down the gradient | Down the gradient | Against the gradient | Independent of gradients |
| Substances | Small, nonpolar, lipid-soluble | Ions, small polar solutes, water | Ions, small molecules | Macromolecules, particles, droplets of fluid |
| Proteins | None needed | Channel or transporter | Pump, symporter or antiporter | Vesicle proteins, receptors |
| Examples | O₂, CO₂ | K⁺ through channels; glucose via transporters; water through aquaporins | Na⁺/K⁺ pump; Na⁺/glucose symport | Phagocytosis, pinocytosis, protein secretion |

*Source: compiled from Alberts et al. (2002).*

The table answers how substances cross. The next section takes up a harder question: what evidence shows the membrane is built this way?

## 3. How the model was built: 1925–1972

![Research milestones mentioned in this article, 1925–2018](/vault-assets/bv-02-mang-te-bao-va-trao-oi-chat-qua-mang-1-en-b4a631e4.webp)

*Figure 3. Research milestones mentioned in this article, 1925–2018.*

### Two layers, not one

In 1925, Gorter and Grendel extracted lipids from red blood cell membranes, spread them on water as a single-molecule layer, and compared the area of that monolayer with the total surface area of the cells they had used. The lipid layer covered roughly twice the cell surface, so they concluded that membrane lipids are arranged in **two layers** (Gorter & Grendel, 1925). The measurements of the day were crude, so the "twice" ratio is only an estimate. The qualitative conclusion about a bilayer, though, has held up through every experiment since.

The next question was whether the bilayer forms by itself or has to be assembled by the cell. In 1964, Bangham and Horne put phospholipids in water and examined them by negative-stain electron microscopy: the phospholipids formed closed, multilayered membrane structures on their own (Bangham & Horne, 1964). This is the basis of liposomes. The reason is the hydrophobic effect: hydrocarbon tails cluster together to avoid water while the polar heads face outward, as described in [the article on the chemical composition of the cell](/en/blog/thanh-phan-hoa-hoc-cua-te-bao/).

So **phospholipids alone are enough to make a membrane**. But such a membrane is only a barrier, with no receptors and no enzymes. Every "living" function of the membrane, from taking up glucose to receiving hormone signals, needs proteins.

### Proteins can move

In 1970, Frye and Edidin fused mouse cells with human cells to make hybrid cells. They labeled the surface antigens of each species with fluorescent antibodies of different colors. Right after fusion, the two kinds of antigen sat on opposite halves of the cell; a short time later they were mixed over the whole surface (Frye & Edidin, 1970). Membrane proteins, then, are not fixed in place: they undergo **lateral diffusion** within the plane of the membrane.

In 1971, Kornberg and McConnell attached spin labels to phospholipids in artificial vesicles and measured how fast molecules moved from the outer layer to the inner one (Kornberg & McConnell, 1971). This movement, called **flip-flop**, is far slower than lateral diffusion. A phospholipid can wander all over its own layer but rarely switches layers, which is why the asymmetry between the two layers persists.

### 1972: the fluid mosaic model

Singer and Nicolson (1972) brought this evidence together as the fluid mosaic model, published in *Science*. The lipid bilayer is treated as a two-dimensional solvent; integral proteins sit within it and can move; peripheral proteins are loosely attached to the surface. Vietnamese textbooks call it the "khảm động" model, literally the "moving mosaic" model.

## 4. A nonuniform membrane: compartments and lipid rafts

More than 40 years later, Nicolson (2014) himself reviewed the model. Its basic framework still holds, but real membranes are more organized than the 1972 drawing: proteins are held in place by the cytoskeleton and the extracellular matrix, and lipids and proteins gather into domains.

### The membrane is compartmentalized

Kusumi and colleagues (2005) followed individual lipid and protein molecules in the membranes of living cells using high-speed single-molecule tracking. At high enough time resolution, the molecules do not diffuse evenly as they do in artificial bilayers. They stay confined in a small compartment for a while, then "hop" into the next one. The compartment boundaries are a "fence" of actin cytoskeleton just beneath the membrane, together with transmembrane proteins anchored to that network like pickets. The authors describe this as a shift from a "two-dimensional continuum fluid" to a "partitioned fluid" (Kusumi et al., 2005).

This ties in with a familiar function of membrane proteins: **anchoring**. Proteins on the inner face link the membrane to the actin-rich cell cortex just beneath it. This lets the cell hold its shape, such as the biconcave disk of a red blood cell, and keeps many proteins from drifting at random (Alberts et al., 2002).

### Lipid rafts

In 1997, Simons and Ikonen proposed that sphingolipids and cholesterol cluster into small membrane domains called **lipid rafts**, and that these domains take part in membrane trafficking and signaling (Simons & Ikonen, 1997). Lingwood and Simons (2010) later described rafts as a principle of membrane organization: the capacity of lipids and proteins to gather into domains, not fixed "rafts."

The concept is still debated. Sezgin and colleagues (2017) reviewed the evidence on raft composition, regulation and function, then listed the open questions: how large rafts are, how long they last, and how much of what is observed comes from the observation methods themselves. The reasonable reading is to treat rafts as a model still being tested.

## 5. Regulated fluidity: fatty acids, temperature and cholesterol

### Saturated and unsaturated fatty acids, and temperature

Membrane fluidity depends first on the fatty acid tails. Straight saturated chains pack closely and have many Van der Waals contacts, so membranes rich in saturated fatty acids are dense and less mobile. A *cis* double bond puts a kink in the chain that makes the tails harder to pack, so membranes rich in unsaturated fatty acids are more fluid (Alberts et al., 2002). Temperature works in the same direction: warmer molecules move more, and the membrane becomes more fluid.

If that were the whole story, a bacterium living at both low and high temperatures would have a membrane that is too stiff in the cold and too runny in the heat. In 1974, Sinensky grew *Escherichia coli* at a range of temperatures and analyzed its membrane lipids. At higher growth temperatures, the bacteria raised the proportion of saturated and longer fatty acids. When the viscosity of the phospholipids was measured with spin labels (ESR), each sample measured at its own growth temperature gave almost the same value. Sinensky named this **homeoviscous adaptation**: adaptation that keeps membrane viscosity steady (Sinensky, 1974).

Ernst, Ejsing and Antonny (2016) reviewed the 40-plus years of research that followed: this kind of adaptation occurs in bacteria, fungi and cold-blooded animals such as fish and reptiles. Cells have proteins that sense membrane properties (for example, Mga2 in yeast) and adjust lipid synthesis in response. Membrane fluidity is therefore a controlled quantity, like body temperature or blood pH.

That viscosity has concrete functional consequences. Budin and colleagues (2018) changed the lipid composition of *E. coli* to vary its membrane viscosity over about a 10-fold range and found that the rate of respiration changed with it. The proposed reason: the electron transport chain depends on quinones diffusing through the membrane between complexes, and the more viscous the membrane, the slower the quinones move. Membrane fluidity thus sets the speed of reactions that take place in the membrane, including the respiration that makes ATP.

These experiments were done in bacteria, whose membranes contain almost no cholesterol, so there the main adjustment tool is fatty acid composition. Cholesterol is characteristic of animal cell plasma membranes (Alberts et al., 2002).

### Cholesterol: where it stiffens and where it loosens

Cholesterol is often summed up as something that "stabilizes the membrane." A review by Subczynski and colleagues (2017) gives a more detailed picture, based on spin-label measurements at each depth of the bilayer. Cholesterol's OH group sits among the polar heads of the phospholipids. Its flat, rigid sterol ring reaches down to about the level of carbons 9–10 of the fatty acid chains. Its short tail lies in the middle of the membrane. As a result:

- **Near the surface**, down to the depth of the sterol ring, cholesterol makes the fatty acid chains more ordered and slower moving: the membrane becomes stiffer.
- **In the middle of the bilayer**, below the sterol ring, molecular packing is looser, and the ends of the fatty acid chains actually move faster than in a membrane without cholesterol.
- These effects increase with cholesterol content up to a ratio of about 1 cholesterol to 1 phospholipid, then level off.

Cholesterol also raises the barrier to both polar substances and small nonpolar molecules such as O₂, which makes the plasma membrane tighter. Unsaturated fatty acids soften cholesterol's stiffening effect. Mitochondrial membranes show why this matters: they need high fluidity for quinones to move, so they contain very little cholesterol and are instead rich in cardiolipin, a highly unsaturated phospholipid (Subczynski et al., 2017). Cholesterol also promotes the formation of distinct phases and domains in the membrane, which links directly to the lipid raft concept in Section 4.

## 6. Water and aquaporins

### How water crosses the membrane

Water molecules are small, so they can diffuse through the bilayer, but slowly. In red blood cells and kidney tubule cells, water crosses the membrane much faster than that, so there had to be another route.

In 1992, Peter Agre's group had a red blood cell membrane protein of unknown function called CHIP28. They injected RNA encoding CHIP28 into *Xenopus* frog eggs, cells that are normally very poorly permeable to water. Eggs expressing CHIP28 showed a sharp rise in osmotic water permeability, and the effect was reversibly inhibited by HgCl₂ (Preston et al., 1992). Put simply: with CHIP28, water crosses the membrane much faster, mercury blocks that flow, and the block can be undone. CHIP28 was later renamed aquaporin-1 (AQP1). Agre recounted the discovery in his lecture for the 2003 Nobel Prize in Chemistry (Agre, 2004).

In 2000, Murata and colleagues built an atomic model of AQP1 by electron crystallography at 3.8 Å resolution. The pore has a constriction only about 3 Å wide, just enough for a single water molecule, and this structure explains why the channel is selective for water (Murata et al., 2000). Water moves through aquaporins down its water potential gradient, which is **osmosis** in the strict sense. Aquaporins do not pump water; they only make osmotic flow faster.

### Are aquaporins always open?

In plants, no: plasma membrane aquaporins (the PIP group) have real gates.

Tournaire-Roux and colleagues (2003) studied roots deprived of O₂, the situation in waterlogged soil. Lack of O₂ lowers cytoplasmic pH, and low pH closes PIP aquaporins, so the roots conduct less water. This result explains a paradox: roots standing in water can end up conducting water poorly.

Törnroth-Horsefield and colleagues (2006) solved the structure of the spinach aquaporin SoPIP2;1 in its closed (2.1 Å) and open (3.9 Å) forms. The channel closes by two mechanisms: when certain serine residues are dephosphorylated, as under drought, and when a histidine residue is protonated as pH falls, as under flooding. A review by Maurel and colleagues (2015) shows that plant aquaporins come in many isoforms and are regulated by pH, Ca²⁺, reactive oxygen species (ROS) and many other signals. These mechanisms connect directly to [water and mineral exchange in plants](/en/blog/trao-doi-nuoc-va-khoang-o-thuc-vat/). A water channel, at least in plants, is a controlled valve rather than a hole that is always open.

## 7. Active transport and its energy cost

### The Na⁺/K⁺ pump

In 1957, Jens Skou described an ATP-hydrolyzing enzyme in crab peripheral nerves whose activity depended on Na⁺ and K⁺ together (Skou, 1957). That enzyme is Na⁺/K⁺-ATPase, one of the earliest ion pumps to be identified. In each cycle, the pump uses the energy of one ATP molecule to move 3 Na⁺ out and 2 K⁺ in, against the electrochemical gradients of both ions (Alberts et al., 2002). The result is high Na⁺ outside the cell, high K⁺ inside, and an inner face of the membrane that is more negative than the outer face.

### Primary, secondary and light-driven

Active transport comes in three forms that differ in their energy source (Alberts et al., 2002):

1. **ATP-driven** (primary active transport): pumps hydrolyze ATP directly, as Na⁺/K⁺-ATPase and Ca²⁺-ATPase do.
2. **Coupled** (secondary active transport): a transporter links the downhill flow of one ion to the uphill movement of another substance. If the two move in the same direction, it is a symport; if in opposite directions, an antiport.
3. **Light-driven**: found in some bacteria, which pump ions using light energy.

The clearest example of the second form is the Na⁺/glucose symporter in intestinal and kidney tubule epithelial cells. This protein does not hydrolyze ATP. It lets Na⁺ flow in down its electrochemical gradient and uses that flow to drag glucose in with it, even when glucose inside the cell is already higher than outside. The Na⁺ gradient, in turn, is built by the Na⁺/K⁺ pump.

```mermaid
flowchart TB
    A["ATP"] --> B["Na⁺/K⁺ pump<br/>3 Na⁺ out, 2 K⁺ in"]
    B --> C["Na⁺ gradient<br/>high outside, low inside"]
    C --> D["Na⁺/glucose symporter<br/>Na⁺ enters down its gradient"]
    D --> E["Glucose pulled in<br/>against its concentration gradient"]
```

*Figure 4. Secondary active transport: ATP is used indirectly, through the Na⁺ gradient.*

The statement "active transport uses ATP" is fully true only for the primary form. The secondary form still depends on ATP, but through an intermediate step. When the cell's energy metabolism stops, the pumps stop, the Na⁺ gradient runs down, and every active transport process that depends on that gradient stops too.

### How much energy do the pumps use?

Rolfe and Brown (1997) estimated the energy budget of mammals at standard metabolic rate. About 90% of the body's O₂ consumption takes place in mitochondria; of that, about 80% is coupled to ATP synthesis, and the rest is lost to proton leak across the inner mitochondrial membrane. Of the O₂ consumption coupled to ATP synthesis, Na⁺/K⁺-ATPase accounts for about 19–28%, second only to protein synthesis (25–30%).

![Share of the O₂ consumption coupled to ATP synthesis used by each process in mammals at standard metabolic rate](/vault-assets/bv-02-mang-te-bao-va-trao-oi-chat-qua-mang-2-en-cd65fec1.webp)

*Figure 5. Share of the O₂ consumption coupled to ATP synthesis used by each process in mammals at standard metabolic rate. Data: Rolfe and Brown (1997), summarized; each bar is an estimated range, not a measurement on a single individual.*

The 19–28% figure is a share of the **O₂ coupled to ATP**, not of total O₂. To convert it to a share of total O₂, multiply by the two factors of 90% and 80%:

$$\text{share of total O}_2 = 0.90 \times 0.80 \times \text{share of ATP-coupled O}_2$$

The code below does this calculation for the whole table.

```python
import pandas as pd

# Rolfe & Brown (1997), mammals, standard metabolic rate
mito_fraction = 0.90      # share of O2 consumed in mitochondria
atp_coupled = 0.80        # share of mitochondrial O2 coupled to ATP synthesis

budget = pd.DataFrame({
    "process": ["Protein synthesis", "Na+/K+-ATPase", "Gluconeogenesis",
                "Ca2+-ATPase", "Actinomyosin ATPase", "Ureagenesis"],
    "low": [25, 19, 7, 4, 2, 3],   # % of O2 coupled to ATP synthesis
    "high": [30, 28, 10, 8, 8, 3],
})

factor = mito_fraction * atp_coupled   # = 0.72
budget["low_total_O2"] = (budget["low"] * factor).round(1)
budget["high_total_O2"] = (budget["high"] * factor).round(1)
print(budget.to_string(index=False))
# Na+/K+-ATPase: 13.7 – 20.2 (% of total O2)
```

Result: the Na⁺/K⁺ pump corresponds to about 13.7–20.2% of the body's total O₂ consumption. This is a calculation from Rolfe and Brown's average figures, so it gives only an indicative range. It does not apply to every tissue or species, and it is not a direct measurement of ATP use.

The share varies a lot between tissues. In rodent gray matter, Attwell and Laughlin (2001) estimated that about 47% of the energy spent on signaling goes to action potentials and about 34% to postsynaptic effects. In the authors' accounting, this cost is mostly the work of pumping back out the ions that flowed in during each round of signaling. Nervous tissue is therefore one of the places where ion pumping is most "expensive."

## 8. Exocytosis and endocytosis

Macromolecules such as proteins and polysaccharides, or even a whole bacterial cell, are too large to pass through any channel. Cells move them across by reshaping the membrane (Alberts et al., 2002):

- **Endocytosis**: the membrane folds inward, wraps around the material and pinches off as a vesicle in the cytoplasm. If the material is a large solid particle (a bacterium, debris from dead cells), the process is called **phagocytosis**; if it is a droplet of fluid, **pinocytosis**.
- **Exocytosis**: a vesicle carrying cargo, often from the Golgi apparatus, moves to the membrane, fuses with it and releases its contents outside. Gland cells secrete hormones and digestive enzymes this way, and neurons release neurotransmitters the same way.

Both processes use energy, and the membrane is constantly being removed and replaced.

If pinocytosis just "drinks" a droplet of fluid, how does a cell pick what it takes in? The answer is **receptor-mediated endocytosis**. The substance binds specifically to receptors on the membrane; the loaded receptors cluster in one region, which then folds in to form a vesicle. This lets the cell take up exactly what it needs, at a much higher concentration than random fluid uptake would give (Alberts et al., 2002).

## 9. Receptors, the glycocalyx and signaling across the membrane

The membrane also exchanges information. Signals can be chemical (hormones, neurotransmitters), physical (light) or come from other cells, and many chemical signals are received right at the membrane.

A **receptor** is a protein or glycoprotein in the membrane. When a signaling molecule (ligand) binds, the receptor changes shape, and that change triggers a response inside the cell. The largest group of receptors in animals is the G protein-coupled receptors (GPCRs). Structural studies show that when a ligand binds on the outside, a GPCR changes conformation and opens a site on its inner face where a G protein can bind and be activated (Hilger et al., 2018). The signal is "passed" across the membrane by a change in protein shape; the ligand never has to cross. The steps that follow inside the cell are beyond the scope of this article.

Membrane organization also affects signaling. Simons and Ikonen (1997) proposed that lipid rafts bring signaling proteins close together so they meet faster; this is still part of the raft model being tested.

The outer face of the membrane is coated with carbohydrates attached to glycoproteins and glycolipids, called the **glycocalyx**. These sugar chains are highly diverse and characteristic of each cell type, and they act as **markers** that let cells recognize each other and recognize foreign cells (Alberts et al., 2002; Varki, 2017). Inflammation offers an example. Endothelial cells lining blood vessels at an inflamed site switch on selectins, a kind of carbohydrate-binding protein (lectin). Selectins recognize sugar chains on the surface of white blood cells and hold them so that they can bind more firmly and then leave the bloodstream for the tissue (Alberts et al., 2002). Surface markers also explain why the body recognizes, and may reject, a graft from another person: the immune system reads surface molecules and tells "familiar" cells from "foreign" ones.

## 10. Structures outside the membrane

Besides the plasma membrane, many cells have an outer layer of structure.

The **cell wall** is made mainly of cellulose in plants and of chitin in fungi, a polysaccharide built from a sugar derivative, *N*-acetylglucosamine (Alberts et al., 2002). The cell wall keeps the cell's shape, resists mechanical stress, and pushes back when water flows in by osmosis and makes the cell swell. In insects, chitin is a component of the exoskeleton; most animal cells, however, have no cell wall. Plant cells are connected through their walls by plasmodesmata, covered in article 03.

The **extracellular matrix** (ECM) of animal cells is a network of polysaccharides and proteins such as collagen secreted by the cells. It helps bind cells together into tissues and influences how tissues develop (Alberts et al., 2002). Hynes (2009) stresses that the ECM is more than "scaffolding": it holds and presents growth factors and, through receptors in the membrane, regulates cell survival, migration and differentiation.

## 11. Conclusion: a model that lasts because it accepts revision

The fluid mosaic model of 1972 came out of a series of fairly simple experiments: spreading lipids on water, putting phospholipids in water, fusing two cells, attaching spin labels. More than 50 years later, its framework still holds. What has changed is the level of detail, as Table 2 shows.

**Table 2.** From the simplified picture to current understanding

| Simplified picture | Current understanding | Key evidence |
|---|---|---|
| The lipid bilayer is the framework | Unchanged; the bilayer self-assembles through the hydrophobic effect | Gorter & Grendel (1925); Bangham & Horne (1964) |
| Proteins form a mosaic and can move | Unchanged, but many proteins are anchored or confined to compartments | Frye & Edidin (1970); Kusumi et al. (2005) |
| The membrane is uniformly "fluid" | It has compartments, domains (rafts, still debated) and asymmetry | Simons & Ikonen (1997); Sezgin et al. (2017) |
| Fluidity depends on composition and temperature | Fluidity is regulated by the cell and affects respiration | Sinensky (1974); Budin et al. (2018) |
| Cholesterol stabilizes the membrane | It stiffens the region near the surface, loosens the middle, and raises the permeability barrier | Subczynski et al. (2017) |
| Water diffuses through the bilayer | In many cells, water moves much faster through aquaporins; in plants the channels are gated | Preston et al. (1992); Törnroth-Horsefield et al. (2006) |
| Active transport uses ATP | Primary uses ATP, secondary uses ion gradients | Skou (1957); Rolfe & Brown (1997) |

Each addition in the table came from a new technique, from electron microscopy and spin labels to single-molecule tracking and crystallography, not from overturning the old model. To keep going, the next article in the series, [the cytoplasm, organelles and nucleus](/en/blog/te-bao-chat-bao-quan-va-nhan-te-bao/), moves inside the membrane: how internal membranes divide the cell into compartments.

## Frequently asked questions

**How do channel proteins differ from transporters?** A channel opens a water-filled pore and lets substances through without tight binding, so it is very fast and always passive. A transporter has to bind each molecule and then change shape, so it is slower, can saturate, and can be coupled to an energy source to carry out active transport (Alberts et al., 2002).

**Does cholesterol make the membrane stiffer or more fluid?** Both, depending on where you look. The sterol ring makes the region near the surface stiffer and more ordered, while the middle of the bilayer becomes more mobile than in a membrane without cholesterol (Subczynski et al., 2017). Taken across the whole membrane, cholesterol makes it less permeable and acts as a "fluidity buffer."

**Are aquaporins always open?** Not in every organism. Plant plasma membrane aquaporins close when cytoplasmic pH falls (O₂ shortage, waterlogging) or when they are dephosphorylated (drought) (Tournaire-Roux et al., 2003; Törnroth-Horsefield et al., 2006).

**How much ATP does active transport use?** There is no single figure. In mammals at standard metabolic rate, the Na⁺/K⁺ pump alone uses about 19–28% of the O₂ consumption coupled to ATP synthesis, or roughly 14–20% of the body's total O₂ consumption (calculated from Rolfe & Brown, 1997). In nervous tissue the share is higher (Attwell & Laughlin, 2001).

## References

Agre, P. (2004). Aquaporin water channels (Nobel lecture). *Angewandte Chemie International Edition, 43*(33), 4278–4290. https://doi.org/10.1002/anie.200460804

Alberts, B., Johnson, A., Lewis, J., Raff, M., Roberts, K., & Walter, P. (2002). *Molecular biology of the cell* (4th ed.). Garland Science. https://www.ncbi.nlm.nih.gov/books/NBK21054/

Attwell, D., & Laughlin, S. B. (2001). An energy budget for signaling in the grey matter of the brain. *Journal of Cerebral Blood Flow & Metabolism, 21*(10), 1133–1145. https://doi.org/10.1097/00004647-200110000-00001

Bangham, A. D., & Horne, R. W. (1964). Negative staining of phospholipids and their structural modification by surface-active agents as observed in the electron microscope. *Journal of Molecular Biology, 8*(5), 660–668. https://doi.org/10.1016/S0022-2836(64)80115-7

Budin, I., de Rond, T., Chen, Y., Chan, L. J. G., Petzold, C. J., & Keasling, J. D. (2018). Viscous control of cellular respiration by membrane lipid composition. *Science, 362*(6419), 1186–1189. https://doi.org/10.1126/science.aat7925

Ernst, R., Ejsing, C. S., & Antonny, B. (2016). Homeoviscous adaptation and the regulation of membrane lipids. *Journal of Molecular Biology, 428*(24), 4776–4791. https://doi.org/10.1016/j.jmb.2016.08.013

Frye, L. D., & Edidin, M. (1970). The rapid intermixing of cell surface antigens after formation of mouse-human heterokaryons. *Journal of Cell Science, 7*(2), 319–335. https://doi.org/10.1242/jcs.7.2.319

Gorter, E., & Grendel, F. (1925). On bimolecular layers of lipoids on the chromocytes of the blood. *Journal of Experimental Medicine, 41*(4), 439–443. https://doi.org/10.1084/jem.41.4.439

Hilger, D., Masureel, M., & Kobilka, B. K. (2018). Structure and dynamics of GPCR signaling complexes. *Nature Structural & Molecular Biology, 25*(1), 4–12. https://doi.org/10.1038/s41594-017-0011-7

Hynes, R. O. (2009). The extracellular matrix: Not just pretty fibrils. *Science, 326*(5957), 1216–1219. https://doi.org/10.1126/science.1176009

Kornberg, R. D., & McConnell, H. M. (1971). Inside-outside transitions of phospholipids in vesicle membranes. *Biochemistry, 10*(7), 1111–1120. https://doi.org/10.1021/bi00783a003

Kusumi, A., Nakada, C., Ritchie, K., Murase, K., Suzuki, K., Murakoshi, H., Kasai, R. S., Kondo, J., & Fujiwara, T. (2005). Paradigm shift of the plasma membrane concept from the two-dimensional continuum fluid to the partitioned fluid: High-speed single-molecule tracking of membrane molecules. *Annual Review of Biophysics and Biomolecular Structure, 34*, 351–378. https://doi.org/10.1146/annurev.biophys.34.040204.144637

Lingwood, D., & Simons, K. (2010). Lipid rafts as a membrane-organizing principle. *Science, 327*(5961), 46–50. https://doi.org/10.1126/science.1174621

Maurel, C., Boursiac, Y., Luu, D.-T., Santoni, V., Shahzad, Z., & Verdoucq, L. (2015). Aquaporins in plants. *Physiological Reviews, 95*(4), 1321–1358. https://doi.org/10.1152/physrev.00008.2015

Murata, K., Mitsuoka, K., Hirai, T., Walz, T., Agre, P., Heymann, J. B., Engel, A., & Fujiyoshi, Y. (2000). Structural determinants of water permeation through aquaporin-1. *Nature, 407*(6804), 599–605. https://doi.org/10.1038/35036519

Nicolson, G. L. (2014). The fluid-mosaic model of membrane structure: Still relevant to understanding the structure, function and dynamics of biological membranes after more than 40 years. *Biochimica et Biophysica Acta (BBA) – Biomembranes, 1838*(6), 1451–1466. https://doi.org/10.1016/j.bbamem.2013.10.019

Preston, G. M., Carroll, T. P., Guggino, W. B., & Agre, P. (1992). Appearance of water channels in *Xenopus* oocytes expressing red cell CHIP28 protein. *Science, 256*(5055), 385–387. https://doi.org/10.1126/science.256.5055.385

Rolfe, D. F., & Brown, G. C. (1997). Cellular energy utilization and molecular origin of standard metabolic rate in mammals. *Physiological Reviews, 77*(3), 731–758. https://doi.org/10.1152/physrev.1997.77.3.731

Sezgin, E., Levental, I., Mayor, S., & Eggeling, C. (2017). The mystery of membrane organization: Composition, regulation and roles of lipid rafts. *Nature Reviews Molecular Cell Biology, 18*(6), 361–374. https://doi.org/10.1038/nrm.2017.16

Simons, K., & Ikonen, E. (1997). Functional rafts in cell membranes. *Nature, 387*(6633), 569–572. https://doi.org/10.1038/42408

Sinensky, M. (1974). Homeoviscous adaptation—A homeostatic process that regulates the viscosity of membrane lipids in *Escherichia coli*. *Proceedings of the National Academy of Sciences, 71*(2), 522–525. https://doi.org/10.1073/pnas.71.2.522

Singer, S. J., & Nicolson, G. L. (1972). The fluid mosaic model of the structure of cell membranes. *Science, 175*(4023), 720–731. https://doi.org/10.1126/science.175.4023.720

Skou, J. C. (1957). The influence of some cations on an adenosine triphosphatase from peripheral nerves. *Biochimica et Biophysica Acta, 23*(2), 394–401. https://doi.org/10.1016/0006-3002(57)90343-8

Subczynski, W. K., Pasenkiewicz-Gierula, M., Widomska, J., Mainali, L., & Raguz, M. (2017). High cholesterol/low cholesterol: Effects in biological membranes: A review. *Cell Biochemistry and Biophysics, 75*(3–4), 369–385. https://doi.org/10.1007/s12013-017-0792-7

Törnroth-Horsefield, S., Wang, Y., Hedfalk, K., Johanson, U., Karlsson, M., Tajkhorshid, E., Neutze, R., & Kjellbom, P. (2006). Structural mechanism of plant aquaporin gating. *Nature, 439*(7077), 688–694. https://doi.org/10.1038/nature04316

Tournaire-Roux, C., Sutka, M., Javot, H., Gout, E., Gerbeau, P., Luu, D.-T., Bligny, R., & Maurel, C. (2003). Cytosolic pH regulates root water transport during anoxic stress through gating of aquaporins. *Nature, 425*(6956), 393–397. https://doi.org/10.1038/nature01853

Varki, A. (2017). Biological roles of glycans. *Glycobiology, 27*(1), 3–49. https://doi.org/10.1093/glycob/cww086
