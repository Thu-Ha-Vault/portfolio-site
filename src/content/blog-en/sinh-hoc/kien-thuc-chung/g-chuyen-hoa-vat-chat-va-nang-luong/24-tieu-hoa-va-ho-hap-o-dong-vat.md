---
title: 'Animal Digestion and Respiration: Sac or Tube, Countercurrent or Cross-Current'
type: article
tags:
  - article
  - biology
  - animal-physiology
  - comparative-physiology
  - gas-exchange
section: Sinh học
folder: Sinh học / Kiến thức chung / G - Chuyển hoá vật chất và năng lượng
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Sinh học/BV - 24 - Tiêu hoá và hô hấp ở
  động vật (EN).md
url: /en/blog/tieu-hoa-va-ho-hap-o-dong-vat/
topic: biology
updated: '2026-12-08'
date: '2026-12-08'
status: draft
order: 24
lang: en
translationUrl: /blog/tieu-hoa-va-ho-hap-o-dong-vat/
translationTitle: 'Tiêu hoá và hô hấp ở động vật: túi hay ống, ngược dòng hay dòng chéo'
description: >-
  Fick's law and flow patterns explain gut sacs and tubes, the rumen,
  countercurrent gills and cross-current bird lungs, with a Python model and
  cited data.
isIndex: false
---
Guts, gills and lungs all solve the same problem: moving material across a thin surface. By Fick's law, the rate of that transfer rises with surface area and with the partial pressure difference, and falls with the thickness of the surface (Binks, n.d.). What separates the organs most is the flow pattern: a one-opening sac or a one-way tube; countercurrent as in fish gills, cross-current as in bird lungs, a uniformly ventilated pool as in mammal lungs, or an infinite pool as in amphibian skin (Piiper & Scheid, 1975). In the simple linear model in section 1 (N = 3, blood flow equal to medium flow), blood leaving a countercurrent surface reaches 75% of the maximum partial pressure difference, cross-current 61%, and a ventilated pool 49%. In real animals these gaps are much narrower. This review is written for advanced high school biology students, first-year undergraduates and teachers who want the "why" behind the standard chapter on animal digestion and respiration.

<div class="callout callout-note">
<p class="callout-title">Quick summary</p>

- Every exchange surface follows Fick's law: large area, thin barrier, and a partial pressure difference that is kept high.
- A one-way gut lets each segment specialize in one job; a one-opening sac has to work in batches.
- Salivary amylase keeps working in the stomach for a while (Fried et al., 1987); starch shields the enzyme at acidic pH.
- Cattle ferment grass *before* the small intestine, so they can digest microbial protein; rabbits ferment *after* it, so they have to eat their soft feces.
- Countercurrent fish gills have the highest maximum efficiency among designs with a finite medium flow. Cross-current bird lungs come second, yet they are the most efficient air-breathing organ.
- One-way airflow is not unique to birds: alligators, monitor lizards and iguanas have it too.

</div>

An American alligator has no bird-style air sacs, yet air still flows one way through the tubes in its lungs (Farmer & Sanders, 2010). One-way airflow, then, is not a bird privilege. The question running through this article is how much the shape of an organ and the direction of flow through it decide how well it exchanges material.

## 1. The toolkit: Fick's law and four flow patterns

### Fick's law

The volume of gas that diffuses across a membrane per unit time is proportional to the membrane area and to the partial pressure difference across it, and inversely proportional to membrane thickness (Binks, n.d.):

$$\dot{V} \propto \frac{A}{T}\cdot D\cdot (P_1 - P_2)$$

Here $A$ is area, $T$ is thickness, $D$ is the diffusion constant and $P_1 - P_2$ is the partial pressure difference. The four familiar "features of a gas exchange surface" are simply these terms:

| Commonly listed feature | Term in Fick's law | Note |
|---|---|---|
| Large surface area | $A$ increases | What has to be large is exchange area **relative to body mass and metabolic demand**, not the S/V ratio of the organ itself |
| Thin | $T$ decreases | |
| Moist | precondition for $D$ | Gas must dissolve in a water layer before it can diffuse through cells |
| Rich capillary supply, ventilated | keeps $P_1 - P_2$ large | Blood flow and medium flow keep carrying material away on both sides |

*Table 1. The four features of a gas exchange surface mapped onto Fick's law.*

Hsia and colleagues (2013) point out that skin, gills, tracheae and lungs look very different, yet they evolved in the same direction: larger diffusion surfaces and thinner barriers. The gut absorbs nutrients on the same logic, using folds and villi.

### Two-way sacs and one-way tubes

Fick's law describes one slice of a surface. The next question is how fresh material gets delivered to it. In a **two-way sac**, a single opening serves as both entrance and exit: the gastrovascular cavity of hydra, the alveoli of mammals. New material mixes with old, so the concentration difference at the surface never reaches that of the outside environment. In a **one-way tube**, material enters at one end and leaves at the other: the digestive tract, fish gills, the small air tubes of a bird lung. One-way flow opens up two possibilities a sac lacks: specialization by segment, and the option to arrange the medium flow relative to the blood flow.

### Four design principles

Piiper and Scheid (1975) classified the respiratory organs of vertebrates by how the medium (water or air) flows relative to capillary blood. They described four principles: **countercurrent** (fish gills), **cross-current** (bird lungs), **ventilated pool** (mammal lungs) and **infinite pool** (amphibian skin). Add **concurrent** flow as a control and you get five models. Models of maximum efficiency for fish gills, bird lungs and mammal lungs already appeared in Piiper and Scheid (1972). The 1975 paper stressed one point: maximum efficiencies differ clearly between models, but the efficiencies measured in dogfish, domestic fowl, dogs and lungless salamanders differ far less.

You can compute the theoretical ranking yourself with the simplest linear model, which treats the dissociation curve as a straight line. The quantity calculated is the relative O₂ partial pressure of the outgoing blood, $(P_a - P_v)/(P_I - P_v)$. A value of 1 means the blood reaches exactly the partial pressure of the incoming water or air.

```python
import numpy as np

def efficiency(arrangement, N=2.0, R=1.0, n=400):
    """(Pa - Pv) / (PI - Pv). N = diffusing capacity / blood flow,
    R = blood flow / medium flow. PI = 1, Pv = 0."""
    if arrangement == "infinite pool":     # medium always stays at PI
        return 1 - np.exp(-N)
    if arrangement == "ventilated pool":   # one well-mixed gas compartment
        k = 1 - np.exp(-N)
        return k / (1 + R * k)
    if arrangement == "cross-current":     # gas passes n segments in series, blood crosses them
        Pm, Pa = 1.0, 0.0
        for _ in range(n):
            Pb = Pm * (1 - np.exp(-N))
            Pm -= R * Pb / n
            Pa += Pb / n
        return Pa
    if arrangement == "concurrent":
        return (1 - np.exp(-N * (1 + R))) / (1 + R)
    if arrangement == "countercurrent":
        if abs(R - 1) < 1e-9:
            return N / (1 + N)
        e = np.exp(-N * (1 - R))
        return (1 - e) / (1 - R * e)

for k in ["countercurrent", "cross-current", "ventilated pool", "concurrent", "infinite pool"]:
    print(f"{k:16s} N=1: {efficiency(k, 1):.2f}   N=3: {efficiency(k, 3):.2f}")
# countercurrent   N=1: 0.50   N=3: 0.75
# cross-current    N=1: 0.47   N=3: 0.61
# ventilated pool  N=1: 0.39   N=3: 0.49
# concurrent       N=1: 0.43   N=3: 0.50
# infinite pool    N=1: 0.63   N=3: 0.95
```

![Efficiency of five flow arrangements as a function of N, with blood flow equal to medium flow (R = 1)](/vault-assets/bv-24-tieu-hoa-va-ho-hap-o-ong-vat-1-en-4591a3d2.webp)
*Figure 1. Efficiency of five flow arrangements as a function of N, with blood flow equal to medium flow (R = 1). Simulated from the linear model in this article, not measured.*

For the same surface (same N), countercurrent comes first, cross-current second, and the ventilated pool and concurrent flow end up roughly tied at the bottom. The infinite pool "wins" only because it assumes the medium never runs low on O₂. That is a property of the environment, not of the design.

## Part A – Digestion

## 2. From digestive sac to one-way tube

Digestion turns food into molecules small enough to cross an absorptive surface. In single-celled animals, food is enclosed in a food vacuole, the vacuole fuses with a lysosome, and breakdown happens inside the cell.

In hydra and flatworms, digestion moves outside the cells but still happens inside a sac. The gastrovascular cavity has a single opening that takes in food and expels waste (Clark et al., 2018). Enzymes secreted into the cavity cut food into small pieces, and cells lining the cavity then engulf those pieces and finish digestion inside.

Penry and Jumars (1987) proposed treating the gut as a chemical reactor. A batch reactor is loaded, reacts, and is emptied before the next batch. A plug-flow reactor moves the mixture one way along a tube, with each segment at a different stage of the reaction. A continuous-flow stirred-tank reactor takes material in and lets it out at the same time while mixing its contents evenly. A one-opening sac runs much like a batch reactor: to load a new batch, the old one has to go. In Penry and Jumars's model, animals that digest food with their own enzymes are predicted to do best with a plug-flow gut, because it gives the most product in the least time and volume.

That is exactly what a digestive tract is: a tube with a mouth at one end and an anus at the other (Clark et al., 2018). Because food travels one way, each segment can hold its own environment. The mouth grinds food and mixes in saliva, the stomach keeps the pH low, and the small intestine is neutral, with pancreatic enzymes and an enormous absorptive surface. In birds, the muscular stomach (the gizzard) grinds food in place of teeth (Clark et al., 2018).

The comparison also explains why digestive sacs show up only in small, fairly inactive animals that eat discrete meals. When energy demand is high and food arrives continuously, a reactor that must stop between batches becomes a bottleneck. The reactor is an idealized model. A real gut has peristalsis and back-mixing, so the model is a way to pose quantitative questions, not a literal description. At the level of a grade 11 biology course (the year Vietnamese students meet this chapter), the point to keep is simple: one opening means batch work, two openings allow an assembly line.

## 3. Salivary amylase after swallowing

Salivary amylase is usually described as "active in the mouth, then inactivated in the stomach." The reality is less clear-cut.

### A pH experiment

In a familiar biochemistry lab exercise, diluted saliva is mixed with starch in phosphate buffer at several pH values, and every few minutes a drop is placed on a porcelain spot plate with Lugol's iodine. Intact starch stains blue-black; as it is broken down, the color shifts to brown, orange, then yellow. Figure 2 shows one run at seven pH levels from 5.3 to 8.4 (full protocol: [the pH, temperature and ion experiment with amylase](/en/blog/xac-dinh-mot-so-tinh-chat-cua-enzyme/)).

![Lugol color over time at seven pH levels, coded on an ad hoc ordinal scale: 0 = blue-black, 1 = dark brown, 2 = brown, 3 = yellow-brown or orange, 4 = yellow](/vault-assets/bv-24-tieu-hoa-va-ho-hap-o-ong-vat-3-en-15018461.webp)
*Figure 2. Lugol color over time at seven pH levels, coded on an ad hoc ordinal scale: 0 = blue-black, 1 = dark brown, 2 = brown, 3 = yellow-brown or orange, 4 = yellow. Blank cell: not tested at minute 13. One tube per pH.*

The pH 6.8 tube changed color first (brown from minute 6) and was fully yellow by minute 17. The pH 6.2 tube was slower and only reached yellow-brown at minute 17. The 5.6 and 7.2 tubes only began to turn brown at minute 17. The three tubes at 5.3, 7.7 and 8.4 stayed blue-black. Activity peaks near neutral and drops off quickly on either side.

The result has three limits. Each pH had only one tube, so error cannot be estimated. The color scale is assigned by an observer rather than measured with a spectrophotometer. And the most acidic tube was pH 5.3, so the experiment says nothing about how long amylase survives at pH 3.

### What the literature says about the human stomach

Fried and colleagues (1987) measured amylase in the jejunum of 6 volunteers after liquid meals. Salivary amylase did make it through the stomach, accounting for 13.8 ± 3.9% (mean ± SEM) of total jejunal amylase. In vitro, amylase in gastric juice was inactivated as the pH dropped from 3.8 to 3.3.

Rosenblum and colleagues (1988) added a second piece: at pH 3 and 37 °C, with 1% starch present, 56% of activity remained after 60 minutes; without starch, only 6% remained. Starch and glucose oligosaccharides protect the enzyme.

Putting the two results together (this is an inference, not a direct measurement in the stomach): food takes time to mix with gastric juice, and the starch in a bolus protects amylase, so the enzyme most likely keeps cutting starch in the esophagus and in the stomach until the pH falls to around 3–4. The pH experiment above is consistent with that picture but cannot measure the inactivation threshold.

The stomach does not secrete pepsin directly either. Chief cells secrete pepsinogen, an inactive proenzyme; hydrochloric acid from parietal cells is needed to convert pepsinogen into pepsin (Betts et al., 2022).

| | pH experiment (one run) | Fried et al. (1987) | Rosenblum et al. (1988) |
|---|---|---|---|
| Subjects | Diluted saliva, starch, phosphate buffer | 6 people, liquid meals | Salivary-type amylase in vitro |
| Main result | Strongest at pH 6.8; almost no color change at 5.3 after 17 minutes | 13.8 ± 3.9% of jejunal amylase is salivary; inactivated as pH falls 3.8 → 3.3 | pH 3, 60 minutes: 56% remains with 1% starch, 6% without |
| Limits | Qualitative, 1 tube per pH, no pH below 5.3 | Liquid meals, small sample | In vitro |

*Table 2. Salivary amylase: the pH experiment and two studies.*

## 4. Eating grass: a fermentation vat before or after the small intestine?

Cellulose is a large energy source but hard to break down. Herbivorous vertebrates rely on symbiotic microbes. Stevens and Hume (1998) summarize three main contributions: fermenting carbohydrate into short-chain fatty acids (SCFA), converting nitrogen-containing compounds into ammonia and microbial protein, and synthesizing B vitamins.

### The rumen: foregut fermentation

The ruminant stomach has four chambers: the rumen, reticulum, omasum and abomasum (Clark et al., 2018). The first two hold bacteria and protists that can digest cellulose, and the animal regurgitates boluses from the reticulum to chew them again.

```mermaid
flowchart TB
    A["Mouth: initial chewing, swallowing"] --> B["Rumen: microbial fermentation"]
    B --> C["Reticulum"]
    C -->|"regurgitate, chew cud"| A
    C --> D["Omasum"]
    D --> E["Abomasum: gastric juice"]
    E --> F["Small intestine: digests microbes, absorbs amino acids"]
```

The microbes travel with the food into the abomasum and small intestine, where they are digested as a protein source. In dairy cows, microbial protein supplies a large share of the amino acids reaching the small intestine (Clark et al., 1992), and estimates of microbial protein synthesis are a key component of metabolizable protein models (Firkins et al., 2006).

This answers the old puzzle of how cattle and water buffalo get enough protein from grass. Grass is low in protein, but rumen microbes use ammonia and simple nitrogen compounds to build their own protein (Stevens & Hume, 1998). When the whole microbial mass flows down into the abomasum, the animal digests it as if it had eaten a protein-rich meal.

Not all ruminants are alike. Hofmann (1989) compared the digestive anatomy of 65 species and sorted them into three feeding types: concentrate selectors (young leaves, shoots, fruit), grass and roughage eaters, and intermediate mixed feeders. The "four-chambered stomach" is a general framework with many variations.

According to Penry and Jumars (1987), animals that ferment hard-to-digest material are predicted to use a continuous stirred-tank reactor followed by a plug-flow reactor, unless food passes through very slowly. The rumen and small intestine fit that template: the rumen holds food a long time and mixes it so the microbes have time to work, and the small intestine takes in the fermented mixture and absorbs along its length.

### The cecum: hindgut fermentation

Horses and rabbits ferment in the cecum and large intestine. SCFA are absorbed there. But the microbes sit after the small intestine, so the protein in their cells is hard to use. According to Stevens and Hume (1998), only foregut fermenters, and hindgut fermenters that eat their feces, gain access to this protein. Rabbits solve the problem by passing soft feces made of cecal contents and eating them (cecotrophy), which sends the microbial fraction through the small intestine a second time (Hörnicke, 1981). In rabbits, both the small intestine and the cecum are large, giving plant food more time to be digested (Clark et al., 2018).

So the statement "simple nutrients are absorbed through the cecum" holds for SCFA, but not for amino acids unless the animal eats its feces.

| | Foregut fermentation | Hindgut fermentation |
|---|---|---|
| Site | Rumen, reticulum | Cecum, large intestine |
| Examples | Cattle, water buffalo, sheep | Horses, rabbits |
| SCFA | Absorbed | Absorbed |
| Microbial protein | Digested in abomasum and small intestine | Lost in feces unless soft feces are eaten |

*Table 3. Two locations for the fermentation vat.*

### In fish: gut length and the stomach

The common carp belongs to the Cyprinidae, a group without a true stomach; the front of the intestine is enlarged but secretes neither acid nor pepsin. The stomach has been lost many times independently in jawed vertebrates, and stomach loss goes along with loss of stomach genes such as pepsinogen (Castro et al., 2014). Gut length in fish is linked to diet and habitat: species that eat plants and algae tend to have longer guts than carnivores, though the dietary groups overlap a lot (Duque-Correa et al., 2024). When the guts of a tilapia and a carp are laid side by side at dissection, the tilapia gut usually has more coils. A single pair of specimens like this is only a hint, not enough to draw a conclusion (see [carp and tilapia anatomy](/en/blog/giai-phau-ca-chep-va-ca-ro-phi/)).

## Part B – Respiration

## 5. Body surface, skin and tracheae

Flatworms, roundworms and cnidarians exchange gases across the body surface. By Fick's law, this only works while diffusion distances are short; direct exchange across the surface membrane is efficient for organisms less than about 1 mm in diameter (Clark et al., 2018). As a body grows in every dimension, its volume (and O₂ demand) rises faster than its skin area, and the path from skin to the deepest cell gets longer. Earthworms still breathe through their skin thanks to a dense capillary network just beneath it (Clark et al., 2018), where continuous blood flow keeps the partial pressure difference up.

Frog skin is thin, moist and has many capillaries just underneath (see [frog anatomy](/en/blog/giai-phau-ech-dong/)). Piiper and Scheid (1975) placed amphibian skin in the infinite pool model: the water or air around the skin is so large that its partial pressure hardly changes as blood takes up O₂. In some salamanders, skin, gills and lungs all work together (Hsia et al., 2013). The limits of this kind of breathing are that $A$ cannot exceed the area of the skin, and the skin must stay moist.

Insects take a completely different route. Instead of bringing blood to a surface, they bring air to the cells through a branching tracheal system that opens to the outside through spiracles. Beyond pumping movements of the abdomen, Westneat and colleagues (2003) used synchrotron X-ray imaging of live insects and found another mechanism: tracheae in the head and thorax of beetles, crickets and ants compress and expand rhythmically and rapidly, in a way that body movements or hemolymph circulation cannot explain.

## 6. Fish gills: why countercurrent?

Fish have to pull O₂ from a much harder medium than air: air is about 21% O₂, while the concentration of O₂ dissolved in water is far lower (Clark et al., 2018).

Dissect a carp and you will find four pairs of gills under the operculum, each with a gill arch, gill rakers and gill filaments (see [carp and tilapia anatomy](/en/blog/giai-phau-ca-chep-va-ca-ro-phi/)). Water enters the mouth, passes over the filaments and leaves through the gill slits. The mouth and operculum work together like two pumps, driving a nearly continuous, one-way flow of **water** (not air) across the gills.

One-way flow makes the next step possible: inside the gill lamellae, blood flows opposite to the water. Piiper and Scheid (1975) classified fish gills as a countercurrent system and analyzed gas exchange data from a dogfish. Figure 3 shows what that means.

![O₂ partial pressure of water and blood along the exchange surface for concurrent flow (left) and countercurrent flow (right)](/vault-assets/bv-24-tieu-hoa-va-ho-hap-o-ong-vat-2-en-a1c2b573.webp)
*Figure 3. O₂ partial pressure of water and blood along the exchange surface for concurrent flow (left) and countercurrent flow (right). Simulated from the linear model, N = 3, R = 1; hypothetical values.*

With concurrent flow (left), blood picks up O₂ quickly at the inlet, but the two curves soon run parallel. The back half of the surface is nearly useless, and blood cannot rise above the partial pressure of the outgoing water (50%). With countercurrent flow (right), blood about to leave the gill meets water that has just come in. At every point the blood meets water with a partial pressure higher by a nearly constant margin, so the whole length does work and the outgoing blood reaches 75%.

"Efficiency" here means the relative O₂ partial pressure of outgoing blood in a model with assumed parameters, not a measurement on a real fish. The advantage of countercurrent flow only becomes large when the surface is big enough (high N, Figure 1). Efficiency measured in the dogfish is lower than the theoretical maximum, and the gap between real organs is narrower than the gap between models (Piiper & Scheid, 1975).

Gills do much more than this. Evans and colleagues (2005) describe the fish gill as the main site of gas exchange, osmoregulation, acid–base balance and excretion of nitrogenous waste. Following Fick's law, a broad, thin surface that suits O₂ should in principle also let water and ions through more easily, so gill design is a multi-objective problem, not just a matter of maximizing gas exchange. The countercurrent principle also turns up in other systems of the body, covered in [the article on circulation and homeostasis](/en/blog/tuan-hoan-va-can-bang-noi-moi/).

## 7. Lungs: sacs, cross-current and one-way airflow

### The mammal lung: a ventilated pool

Mammalian alveoli are dead-end sacs; air goes in and out by the same path. With each breath, fresh air mixes with residual air left in the lungs, so alveolar O₂ partial pressure is always lower than that of outside air. Blood in the alveolar capillaries can only approach the partial pressure of alveolar gas, not that of the atmosphere. This is the ventilated pool model (Piiper & Scheid, 1975).

### The bird lung: tubes, air sacs and cross-current

Maina (2006) calls the lung–air sac system of birds the most structurally complex and functionally most efficient respiratory apparatus among air-breathing vertebrates. The lung is rigid and keeps an almost constant volume, so the exchange tissue can be subdivided very finely, creating a large respiratory surface. The blood–gas barrier is very thin. And the lung (where exchange happens) is separate from the air sacs (the bellows), so the lung is ventilated continuously and in one direction through small air tubes (parabronchi), during both inhalation and exhalation. This is what "double breathing" means: in each breathing cycle, air passes through the lung in the same direction twice.

In the bird lung, blood capillaries cross the air tubes at right angles. Air moves along a tube and gradually loses O₂; each capillary segment meets the air at only one position, and blood from all segments then mixes to form arterial blood. Piiper and Scheid (1975) called this a cross-current system. Scheid and Piiper (1972) tested the model by reversing airflow through the parabronchi of ducks. In a countercurrent system, reversal would turn it into a concurrent one and clearly lower efficiency; with cross-current flow, direction should not matter. The result: gas and blood partial pressures did not depend on the direction of airflow (Scheid & Piiper, 1972), just as the cross-current model predicts. Maina (2006) also describes countercurrent components and "multicapillary serial arterialization" (blood picking up O₂ across many capillaries in series), so it is not accurate to say the bird lung has "no countercurrent element at all."

So is the bird lung "the most efficient"? Among air-breathing animals, yes (Maina, 2006), and it outperforms the mammal lung in theory as well. Next to a fish gill, though, cross-current flow has a lower maximum efficiency than countercurrent (Figure 1). Birds do not need countercurrent exchange the way fish do, because air holds far more O₂ than water.

### One-way airflow is not only found in birds

One-way airflow used to be tied to air sacs and to flight. Three studies on reptiles changed that view.

| Group | Species | Bird-style air sacs? | Finding | Source |
|---|---|---|---|---|
| Crocodilians | American alligator (*Alligator mississippiensis*) | No | Air flows one way through parabronchi | Farmer & Sanders (2010) |
| Lizards | Savannah monitor (*Varanus exanthematicus*) | No | Regional one-way flow in the lung | Schachner et al. (2014) |
| Lizards | Green iguana (*Iguana iguana*) | No | One-way flow despite a simple lung structure | Cieri et al. (2014) |

*Table 4. One-way airflow recorded outside birds.*

Farmer and Sanders (2010) suggested that one-way flow may already have been present in the ancestral archosaur, the group that includes crocodilians, dinosaurs and birds. Schachner and colleagues (2014) offered two scenarios for the monitor lizard: one-way flow evolved independently, or it dates back to the common ancestor of Diapsida. The iguana finding (Cieri et al., 2014) shows that one-way flow does not require a complex lung. What the three studies share is that one-way airflow appears in ectothermic animals that do not fly, so the demands of flight alone cannot explain it. Its origin is still debated.

### Breathing movements: force pumps and suction pumps

How air gets into the lungs varies too. Frogs use a buccal pump: they lower the floor of the mouth to draw air into the mouth cavity through the nostrils, then raise it to push air into the lungs (Witzmann et al., 2019). That is a positive-pressure pump; frogs have no diaphragm. Mammals do the opposite: the diaphragm and intercostal muscles expand the chest, creating negative pressure that draws air in. "Reptiles contract and relax their breathing muscles" is too general a description, and crocodilians are the clearest example. In the American alligator, the ischiopubis and ischiotruncus muscles are active during inhalation, rotating the pubic bones downward to enlarge the abdominal cavity and supporting a diaphragm-like breathing mechanism (Farmer & Carrier, 2000).

## 8. Synthesis: one table for guts, gills and lungs

| Organ | Sac or tube | Flow pattern | How the gradient is maintained |
|---|---|---|---|
| Digestive sac (hydra) | One-opening sac | Batch reactor | Load, digest, empty, one batch at a time |
| Digestive tract | Tube | Plug-flow reactor | Food moves one way, each segment has its own environment |
| Rumen + small intestine | Chamber + tube | Stirred tank, then plug flow | Holds food long for microbes, then absorbs along the tube |
| Amphibian skin | External surface | Infinite pool | Large medium that barely runs low on O₂ |
| Insect tracheae | Branching tubes | Diffusion + compression and expansion | Air delivered straight to tissues |
| Fish gill | One-way flow | Countercurrent | Blood always meets water at higher partial pressure |
| Mammal lung | Sac | Ventilated pool | Very large area makes up for mixed air |
| Bird lung | Tubes + air sacs | Cross-current (with countercurrent components) | Continuous one-way airflow |

*Table 5. Sacs, tubes and flow patterns at a glance.*

The table yields three design lessons: (1) a good surface always raises $A$ and lowers $T$, whether as intestinal villi, gill filaments or the air capillaries of birds; (2) a gradient only holds when there is continuous flow on **both sides**; (3) one-way flow is the biggest leap, because it enables both segment specialization and countercurrent or cross-current arrangements.

In the series on metabolism and energy, this article sits between [photosynthesis and respiration in plants](/en/blog/quang-hop-va-ho-hap-o-thuc-vat/) (where O₂ is used) and [circulation](/en/blog/tuan-hoan-va-can-bang-noi-moi/) (how O₂ and nutrients are carried around the body).

## 9. Conclusions and an open question

Two questions account for most of the diversity in digestive and respiratory organs: how large and thin the surface is, and how the flow across it is arranged. Any claim that something is "most efficient" needs a scope and a criterion, because theoretical models and measurements on real animals do not line up.

<div class="callout callout-warning">
<p class="callout-title">Statements that need to be more precise</p>

- "Bird lungs have the highest gas exchange efficiency" → most efficient **among air-breathing animals** (Maina, 2006); the cross-current model still trails countercurrent in maximum efficiency.
- "Double breathing and one-way airflow are unique to birds" → one-way flow has been recorded in alligators, monitor lizards and iguanas.
- "Fish ventilate air using the mouth and operculum" → that flow is **water**.
- "Gas exchange surfaces have a large S/V ratio" → what matters is exchange area relative to the body's mass and metabolic demand.
- "Salivary amylase is inactivated as soon as it reaches the stomach" → the enzyme most likely stays active inside the bolus for a while; in vitro it is inactivated as pH falls to 3.8–3.3 (Fried et al., 1987), and starch protects it (Rosenblum et al., 1988).
- "Nutrients are absorbed through the cecum" → true for SCFA; microbial protein requires eating soft feces.

</div>

An open question for you: if countercurrent flow has the highest maximum efficiency, why didn't the bird lung evolve a countercurrent design? Hint: weigh the benefit of countercurrent exchange against the cost of building it when the medium is already as O₂-rich as air.

If you have access to a lab, you can extend the amylase experiment in section 3 along the lines of Rosenblum and colleagues (1988): incubate salivary amylase at pH 2–7 for a set time, with and without concentrated starch, and only then test activity at neutral pH. Run several tubes per condition.

## References

Betts, J. G., Young, K. A., Wise, J. A., Johnson, E., Poe, B., Kruse, D. H., Korol, O., Johnson, J. E., Womble, M., & DeSaix, P. (2022). *Anatomy and physiology 2e*. OpenStax. https://openstax.org/books/anatomy-and-physiology-2e/pages/23-4-the-stomach

Binks, A. (n.d.). Fick's law of diffusion. In *Pulmonary physiology for pre-clinical students*. LibreTexts Medicine. Retrieved December 8, 2026, from https://med.libretexts.org/Courses/Virginia_Tech_Carilion_School_of_Medicine/Pulmonary_Physiology_for_Pre-Clinical_Students_(Binks)/07%3A_Fundamentals_of_Gas_Exchange/7.02%3A_Fick's_law_of_diffusion

Castro, L. F. C., Gonçalves, O., Mazan, S., Tay, B.-H., Venkatesh, B., & Wilson, J. M. (2014). Recurrent gene loss correlates with the evolution of stomach phenotypes in gnathostome history. *Proceedings of the Royal Society B: Biological Sciences, 281*(1775), 20132669. https://doi.org/10.1098/rspb.2013.2669

Cieri, R. L., Craven, B. A., Schachner, E. R., & Farmer, C. G. (2014). New insight into the evolution of the vertebrate respiratory system and the discovery of unidirectional airflow in iguana lungs. *Proceedings of the National Academy of Sciences, 111*(48), 17218–17223. https://doi.org/10.1073/pnas.1405088111

Clark, J. H., Klusmeyer, T. H., & Cameron, M. R. (1992). Microbial protein synthesis and flows of nitrogen fractions to the duodenum of dairy cows. *Journal of Dairy Science, 75*(8), 2304–2323. https://doi.org/10.3168/jds.S0022-0302(92)77992-2

Clark, M. A., Douglas, M., & Choi, J. (2018). *Biology 2e*. OpenStax. https://openstax.org/books/biology-2e/pages/34-1-digestive-systems

Duque-Correa, M. J., Clements, K. D., Meloro, C., Ronco, F., Boila, A., Indermaur, A., Salzburger, W., & Clauss, M. (2024). Diet and habitat as determinants of intestine length in fishes. *Reviews in Fish Biology and Fisheries, 34*(3), 1017–1034. https://doi.org/10.1007/s11160-024-09853-3

Evans, D. H., Piermarini, P. M., & Choe, K. P. (2005). The multifunctional fish gill: Dominant site of gas exchange, osmoregulation, acid-base regulation, and excretion of nitrogenous waste. *Physiological Reviews, 85*(1), 97–177. https://doi.org/10.1152/physrev.00050.2003

Farmer, C. G., & Carrier, D. R. (2000). Pelvic aspiration in the American alligator (*Alligator mississippiensis*). *Journal of Experimental Biology, 203*(11), 1679–1687. https://doi.org/10.1242/jeb.203.11.1679

Farmer, C. G., & Sanders, K. (2010). Unidirectional airflow in the lungs of alligators. *Science, 327*(5963), 338–340. https://doi.org/10.1126/science.1180219

Firkins, J. L., Hristov, A. N., Hall, M. B., Varga, G. A., & St-Pierre, N. R. (2006). Integration of ruminal metabolism in dairy cattle. *Journal of Dairy Science, 89*(Suppl. 1), E31–E51. https://doi.org/10.3168/jds.S0022-0302(06)72362-1

Fried, M., Abramson, S., & Meyer, J. H. (1987). Passage of salivary amylase through the stomach in humans. *Digestive Diseases and Sciences, 32*(10), 1097–1103. https://doi.org/10.1007/BF01300195

Hofmann, R. R. (1989). Evolutionary steps of ecophysiological adaptation and diversification of ruminants: A comparative view of their digestive system. *Oecologia, 78*(4), 443–457. https://doi.org/10.1007/BF00378733

Hörnicke, H. (1981). Utilization of caecal digesta by caecotrophy (soft faeces ingestion) in the rabbit. *Livestock Production Science, 8*(4), 361–366. https://doi.org/10.1016/0301-6226(81)90054-3

Hsia, C. C. W., Schmitz, A., Lambertz, M., Perry, S. F., & Maina, J. N. (2013). Evolution of air breathing: Oxygen homeostasis and the transitions from water to land and sky. *Comprehensive Physiology, 3*, 849–915. https://doi.org/10.1002/cphy.c120003

Maina, J. N. (2006). Development, structure, and function of a novel respiratory organ, the lung-air sac system of birds: To go where no other vertebrate has gone. *Biological Reviews, 81*(4), 545–579. https://doi.org/10.1017/S1464793106007111

Penry, D. L., & Jumars, P. A. (1987). Modeling animal guts as chemical reactors. *The American Naturalist, 129*(1), 69–96. https://doi.org/10.1086/284623

Piiper, J., & Scheid, P. (1972). Maximum gas transfer efficacy of models for fish gills, avian lungs and mammalian lungs. *Respiration Physiology, 14*(1–2), 115–124. https://doi.org/10.1016/0034-5687(72)90022-9

Piiper, J., & Scheid, P. (1975). Gas transport efficacy of gills, lungs and skin: Theory and experimental data. *Respiration Physiology, 23*(2), 209–221. https://doi.org/10.1016/0034-5687(75)90061-4

Rosenblum, J. L., Irwin, C. L., & Alpers, D. H. (1988). Starch and glucose oligosaccharides protect salivary-type amylase activity at acid pH. *American Journal of Physiology, 254*(5 Pt 1), G775–G780. https://doi.org/10.1152/ajpgi.1988.254.5.G775

Schachner, E. R., Cieri, R. L., Butler, J. P., & Farmer, C. G. (2014). Unidirectional pulmonary airflow patterns in the savannah monitor lizard. *Nature, 506*(7488), 367–370. https://doi.org/10.1038/nature12871

Scheid, P., & Piiper, J. (1972). Cross-current gas exchange in avian lungs: Effects of reversed parabronchial air flow in ducks. *Respiration Physiology, 16*(3), 304–312. https://doi.org/10.1016/0034-5687(72)90060-6

Stevens, C. E., & Hume, I. D. (1998). Contributions of microbes in vertebrate gastrointestinal tract to production and conservation of nutrients. *Physiological Reviews, 78*(2), 393–427. https://doi.org/10.1152/physrev.1998.78.2.393

Westneat, M. W., Betz, O., Blob, R. W., Fezzaa, K., Cooper, W. J., & Lee, W.-K. (2003). Tracheal respiration in insects visualized with synchrotron X-ray imaging. *Science, 299*(5606), 558–560. https://doi.org/10.1126/science.1078008

Witzmann, F., Brainerd, E. L., & Konow, N. (2019). Eye movements in frogs and salamanders—Testing the palatal buccal pump hypothesis. *Integrative Organismal Biology, 1*(1), obz011. https://doi.org/10.1093/iob/obz011
