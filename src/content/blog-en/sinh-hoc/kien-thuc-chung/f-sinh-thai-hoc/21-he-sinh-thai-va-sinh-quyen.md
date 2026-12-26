---
title: >-
  Ecosystems and the Biosphere: The 10% Rule, Ecological Pyramids, Carbon and
  Nitrogen
type: article
tags:
  - article
  - biology
  - ecology
  - ecosystem-energetics
  - biogeochemical-cycles
section: Sinh học
folder: Sinh học / Kiến thức chung / F - Sinh thái học
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Sinh học/BV - 21 - Hệ sinh thái và sinh
  quyển (EN).md
url: /en/blog/he-sinh-thai-va-sinh-quyen/
topic: biology
updated: '2026-12-07'
date: '2026-12-07'
status: draft
order: 21
lang: en
translationUrl: /blog/he-sinh-thai-va-sinh-quyen/
translationTitle: >-
  Hệ sinh thái và sinh quyển: quy tắc 10%, tháp sinh thái và chu trình carbon,
  nitrogen
description: >-
  Ecosystems and the biosphere: why the 10% rule is only an average, how to
  compute transfer efficiency, inverted pyramids, 2025 CO₂ and nitrogen.
isIndex: false
---
An ecosystem is a biological community together with the habitat it lives in; the biosphere is the sum of all ecosystems on Earth, where energy flows one way and matter cycles. The "10% rule" says each trophic level passes only about a tenth of its energy to the level above. That figure is a rounded average, and the efficiencies measured in real ecosystems vary considerably (Eddy et al., 2021). This article explains the energy budget of a single trophic level, the three kinds of ecological pyramid, and the carbon and nitrogen cycles through actual measurements, such as global CO₂ of 425.63 ppm in 2025 (preliminary) versus about 278 ppm in 1750, with practice calculations and working Python code.

<div class="callout callout-note">
<p class="callout-title">Quick summary</p>

- Energy ingested I = A + F (assimilation + feces); A = R + P (respiration + production).
- Transfer efficiency = consumption × assimilation × production efficiency; "10%" is an average, not a constant.
- An energy pyramid measures a flow, so it always has a wide base; biomass and number pyramids measure standing stock, so they can be inverted.
- Atmospheric CO₂ rose from 338.91 ppm (1980) to 425.63 ppm (2025, preliminary); humans now produce about half of the newly fixed nitrogen each year.

</div>

## 1. What ecosystems and the biosphere are

An **ecosystem** consists of a biological community plus its **biotope**, the nonliving environment the community occupies. A fishpond, a forest, or a rice field is an ecosystem: each has organisms, an environment, and exchanges between the two. The community side (species composition, interactions between species, succession) is covered in [Biological communities](/en/blog/quan-xa-sinh-vat/). This article moves on to energy and matter.

The components of an ecosystem fall into two groups:

- **Abiotic components**: light, temperature, water, soil, minerals, gases (CO₂, O₂, N₂), and dead organic matter such as carcasses, leaf litter, and humus.
- **Biotic components**, made up of three functional groups:
	- **Producers**: autotrophs. Most photosynthesize (plants, algae, cyanobacteria); some bacteria get their energy from oxidizing inorganic compounds, a process called **chemosynthesis**, as nitrifying bacteria do.
	- **Consumers**: heterotrophs, including herbivores, carnivores, and parasites.
	- **Decomposers**: bacteria, fungi, and some invertebrates, which turn dead bodies and waste back into inorganic matter.

The **biosphere** is every part of Earth that supports life, including all ecosystems and their exchanges with the atmosphere, hydrosphere, and lithosphere (Odum & Barrett, 2004). In terms of matter, the biosphere is nearly closed. In terms of energy, it is open: it takes in sunlight and radiates heat into space.

If you remember only one sentence, make it this: **energy flows one way, matter goes around**. Producers capture light energy, which passes up the trophic levels and leaves as heat, never to return. Carbon, nitrogen, phosphorus, and water, by contrast, are taken from the environment and given back, forming **biogeochemical cycles**.

Ecosystems are divided into **natural** ones (forests, deserts, rivers and lakes, mangroves such as [Phu Long](/en/blog/co-so-sinh-thai-hoc-o-tieu-chuan-va-chi-so-da-dang/) in northern Vietnam) and **artificial** ones (farm fields, aquaculture ponds, cities). Artificial systems usually have few species and short food chains, and they need people to add fertilizer, feed, and fuel.

## 2. The energy budget of one trophic level

To see where "10%" comes from, you need to follow the energy inside **a single** trophic level. The energy budget has five quantities, expressed as energy per area per unit of time, for example kcal/m²/yr (Odum & Barrett, 2004): energy eaten (**ingestion, I**), the part passed in feces because it was never absorbed (**egestion, F**), the part absorbed (**assimilation, A**), the part burned in cellular respiration and lost as heat (**respiration, R**), and secondary production, meaning new biomass from growth and reproduction (**production, P**). Two equations link them:

$$I = A + F \qquad A = R + P$$

```mermaid
flowchart TB
    I["Energy ingested (I)"] --> A["Assimilation (A)"]
    I --> F["Egested in feces (F)"]
    A --> R["Respiration (R), lost as heat"]
    A --> P["Production (P)"]
    P --> N["Eaten by the next level"]
    P --> D["Carcasses, shed material: detrital chain"]
    F --> D
```

*Energy budget of one trophic level. Feces and carcasses do not vanish; they become food for decomposers and detritivores.*

Nitrogenous wastes such as urea, ammonia, or uric acid are not the same as feces. They come from material that **has** been absorbed, so they belong to A. Some textbooks lump them into F for simplicity, so when you work a problem, check which convention your source uses.

### Three efficiencies and how to compute transfer efficiency

Multiply three efficiencies derived from these quantities and you get **trophic transfer efficiency (TE)**, which introductory textbooks often call ecological efficiency:

$$TE = \frac{P_{n+1}}{P_n} = \underbrace{\frac{I_{n+1}}{P_n}}_{\text{consumption}} \times \underbrace{\frac{A_{n+1}}{I_{n+1}}}_{\text{assimilation}} \times \underbrace{\frac{P_{n+1}}{A_{n+1}}}_{\text{production}}$$

**Consumption efficiency** is the share of the lower level's production that the upper level eats. This is where ecosystems differ most. A synthesis by Cyr and Pace (1993) found that aquatic herbivores consume on average 51% of annual primary production, about three times the share in terrestrial systems. Single-celled algae are eaten almost entirely, while wood is hard to digest. Cebrian (1999) added a pattern: the more nutritious the plants, the more of their production goes to herbivores and the less goes into the detrital chain.

**Assimilation efficiency** is the share of food that gets absorbed. Animal flesh is close in composition to the predator's own body, so it is usually easy to digest. Plants contain a lot of cellulose and lignin, so herbivores usually pass a larger share in their feces.

**Production efficiency** is the share of assimilated energy that becomes new biomass. Birds and mammals spend a lot of energy keeping warm, so what is left for growth and reproduction is usually smaller than in ectotherms such as insects and fish. Humphreys (1979) compiled production–respiration relationships across many animal populations; there is no single respiration ratio that fits every species.

### Rereading a simplified diagram

When studying, you may come across this summary: "a level's energy = 70% respiration + 10% excretion + 10% litter + 10% passed up." It is easy to remember, but it adds together four different kinds of quantity. Table 1 sets each part next to the standard quantity.

**Table 1.** The simplified diagram and the matching standard quantities

| Part of the simplified diagram | Standard quantity | Note |
|---|---|---|
| 70% respiration | R | R is usually expressed relative to A, not to the level's total energy; the ratio differs between endotherms and ectotherms |
| 10% excretion | F (feces) and nitrogenous waste | Feces were never absorbed; urea and ammonia were absorbed and then excreted. These are two different flows |
| 10% litter | Part of P (shed leaves, hair, carcasses) | Not lost from the system: it enters the detrital food chain |
| 10% passed up | TE = P₍ₙ₊₁₎ / Pₙ | A ratio between two levels, not a share on equal footing with the other three |

Read "70/10/10/10" as **an illustrative example** that is easy to remember, not as a measured law.

### Exercise: same 10%, many routes

The code below multiplies three **hypothetical** efficiencies (for practice only) to show that TE can come out at 5%, 10%, or 20% depending on the combination.

```python
# Transfer efficiency = consumption efficiency × assimilation efficiency × production efficiency
# The values below are HYPOTHETICAL, for illustration only, not measured in a real ecosystem.
combos = {
    "A": (0.25, 0.80, 0.25),
    "B": (0.50, 0.50, 0.40),
    "C": (0.50, 0.80, 0.50),
    "D": (0.10, 0.50, 0.10),
}
for name, (ce, ae, pe) in combos.items():
    te = ce * ae * pe
    print(f"Combination {name}: CE={ce:.0%}, AE={ae:.0%}, PE={pe:.0%} -> TE={te:.1%}")

# Energy reaching level 5 when level 1 has 1,000,000 kcal/m²/yr
for te in (0.05, 0.10, 0.15, 0.20):
    print(f"TE={te:.0%}: level 5 receives {1_000_000 * te**4:,.0f} kcal/m²/yr")
```

Results: A gives 5.0%, B 10.0%, C 20.0%, and D only 0.5%. Combination A assimilates 80% yet still ends at 5%, because both the share eaten and the share turned into biomass are low. Any weak step drags the whole product down. Two common mistakes: adding the efficiencies instead of multiplying them, and dividing the ingestion of one level by the ingestion of the other.

## 3. The "10% rule" meets the data

### From Cedar Bog Lake to a rounded number

In 1942 the journal *Ecology* published Raymond Lindeman's "The trophic-dynamic aspect of ecology." The paper drew on years of work at Cedar Bog Lake, a shallow lake in Minnesota. Lindeman (1942) proposed viewing an ecosystem as **energy compartments** arranged by trophic level, and compared each level's production with the level just below. That ratio is now called Lindeman efficiency, the forerunner of the TE in section 2.

"10%" is not a constant Lindeman discovered. It is an average rounded off over many later studies. Pauly and Christensen (1995) assigned trophic levels to groups of harvested fish based on 48 published trophic models of aquatic ecosystems, re-estimated from them a mean transfer efficiency of 10%, and then worked backward to the primary production needed to sustain the fish catch. The result: upwelling zones, continental shelves, and fresh waters need a much larger share of their primary production than the open ocean. Here 10% is **an average for large-scale estimates**, not the efficiency of any particular system.

### What the data say about variation

A review by Eddy et al. (2021) on energy flow through marine ecosystems reaches the opposite of the "constant" picture: transfer efficiency is highly variable. The authors make three points:

1. TE is hard to measure directly because it is an emergent property of the whole food web.
2. TE varies across biomes, is altered by fishing, and may decline as the climate warms.
3. Small differences at each level compound across many levels, with large effects on food for top predators and on fisheries.

You can check the third point with simple arithmetic. If level 1 has 1,000,000 kcal/m²/yr and the efficiency stays the same over four transfers, level 5 receives 1,000,000 × TE⁴.

**Table 2.** Energy reaching level 5 by transfer efficiency (illustrative calculation)

| Efficiency per level | Share reaching level 5 | Energy reaching level 5 (kcal/m²/yr) |
|---|---|---|
| 5% | 0.000625% | 6 |
| 10% | 0.01% | 100 |
| 15% | 0.0506% | 506 |
| 20% | 0.16% | 1,600 |

Doubling the efficiency from 5% to 10% multiplies the energy reaching level 5 by 16. Going from 10% to 20% multiplies it by 16 again. Figure 1 plots the same calculation on a log scale.

![Share of producer energy reaching each level at four fixed efficiencies](/vault-assets/bv-21-he-sinh-thai-va-sinh-quyen-1-en-00475845.webp)
*Figure 1. Share of producer energy reaching each level at four fixed efficiencies. This is an illustrative calculation, not measurements from a specific system.*

### Consequences of rapid energy loss

This multiplication has three consequences. First, **food chains are usually short**, rarely more than 4–5 levels, because the top levels have too little energy left. Second, **eating lower on the chain takes less primary production**: eating grain uses less plant production than eating meat from animals fed on grain. Third, **fish stocks are sensitive to efficiency**. If marine TE falls as the climate changes, the catchable fish decline even if primary production stays the same (Eddy et al., 2021).

So the sentence "each level gets only 10% of the energy of the level below" is better put as: **transfer efficiency between two levels averages about 10% and varies considerably among ecosystems and groups of organisms**.

## 4. Ecological pyramids: why only the energy pyramid always stands upright

An ecological pyramid stacks trophic levels with producers at the base, each tier's width proportional to some quantity. There are three kinds, and the key difference is the **unit**:

| Pyramid type | What it measures | Example unit | Can it be inverted? |
|---|---|---|---|
| Pyramid of numbers | Number of individuals at one point in time | individuals/ha | Yes |
| Pyramid of biomass | Mass of living matter at one point in time (standing stock) | g/m² dry mass | Yes |
| Pyramid of energy | Energy passing through each level over a period (a flow) | kcal/m²/yr | No, unless the system receives energy from outside |

The unit of an energy pyramid must include **both area and time**. Write "calories" without "/m²/yr" and you are left with the energy stored at one moment, which is essentially a biomass pyramid.

### Inverted pyramids of numbers

The idea of a "pyramid of numbers" was introduced by Elton (1927) in describing animal communities: prey tend to be small and many, predators large and few. But counting individuals ignores size. One old tree feeds thousands of caterpillars, so the pyramid has a narrow base and a wide middle. Parasite chains invert it even more clearly, because one host supports many parasites.

### Inverted biomass pyramids in the ocean

Gasol et al. (1997) compiled biomass data on marine plankton. In nutrient-poor waters, heterotrophic biomass (bacteria, protists, zooplankton) can exceed autotrophic biomass, producing an inverted pyramid; in nutrient-rich waters, the pyramid stands upright. This does not violate the rules of energy flow. Phytoplankton are small, reproduce quickly, and are eaten almost as soon as they are produced, so their standing stock at any moment is low. The total they produce over a year is still larger than what the level above needs.

![Three pyramid shapes: an energy pyramid (a flow), an upright biomass pyramid, and an inverted biomass pyramid typical of nutrient-poor seas](/vault-assets/bv-21-he-sinh-thai-va-sinh-quyen-2-en-bc943e57.webp)
*Figure 2. Three pyramid shapes: an energy pyramid (a flow), an upright biomass pyramid, and an inverted biomass pyramid typical of nutrient-poor seas. Illustration, not to scale.*

### Body size and the 3/4 power law

Trebilco et al. (2013) used a size-spectrum framework to explain pyramid shapes. Energy is lost at each level, and predators are usually larger than their prey, so **bottom-heavy** pyramids should dominate. Faced with a "top-heavy" pyramid, the authors suggest checking whether predator biomass was overestimated, or whether the system receives an energy subsidy from outside.

Hatton et al. (2015) compiled data from 2260 communities, from large mammals to invertebrates, plants, and plankton. Predator biomass grows more slowly than prey biomass, following a power law with an exponent near 3/4. If prey biomass rises 10-fold, predator biomass rises only about 10^0.75 ≈ 5.6-fold. The richer the system in biomass, the more "bottom-heavy" its pyramid, on land and in water alike.

## 5. The carbon cycle in numbers

The carbon cycle has five main flows. **Photosynthesis** moves CO₂ into organic matter (see [Photosynthesis and respiration in plants](/en/blog/quang-hop-va-ho-hap-o-thuc-vat/)). **Respiration** and **decomposition** return CO₂ to the environment. Some carbon is **buried** over geological time as coal, oil, natural gas, and limestone. Finally there is **atmosphere–ocean exchange**, as CO₂ dissolves into seawater and escapes again. Humans add a sixth flow: **burning fossil fuels and changing land use**, which returns carbon buried for millions of years to the atmosphere within a few centuries.

### The scale of global photosynthesis

Field et al. (1998) combined terrestrial and ocean production models and estimated the biosphere's **net primary production (NPP)** at about 104.9 Pg C/yr (1 Pg = 10¹⁵ g = 1 billion metric tons), with land and ocean contributing roughly equal shares.

### Atmospheric CO₂ concentration

According to the global annual mean series from the NOAA Global Monitoring Laboratory (2026), CO₂ stood at 338.91 ppm in 1980, 422.79 ppm in 2024, and 425.63 ppm in 2025 (preliminary, subject to revision). The Global Carbon Budget 2025 report gives matching figures (422.8 ppm in 2024; 425.6 ppm in 2025) and states that the 2025 level is about 53% above the preindustrial level of about 278 ppm in 1750 (Friedlingstein et al., 2026).

![Global annual mean CO₂ concentration, 1979–2025, plotted from NOAA GML's co2_annmean_gl.txt file (downloaded December 7, 2026)](/vault-assets/bv-21-he-sinh-thai-va-sinh-quyen-3-en-997ad59d.webp)
*Figure 3. Global annual mean CO₂ concentration, 1979–2025, plotted from NOAA GML's co2_annmean_gl.txt file (downloaded December 7, 2026). The 2025 value is preliminary.*

You can download the data and redo the calculation with pandas (comment lines in the file start with `#`):

```python
import pandas as pd

url = "https://gml.noaa.gov/webdata/ccgg/trends/co2/co2_annmean_gl.txt"
co2 = pd.read_csv(url, comment="#", sep=r"\s+", names=["year", "ppm", "unc"])

first, last = co2.iloc[0], co2.iloc[-1]
print(f"{int(first.year)}: {first.ppm:.2f} ppm | {int(last.year)}: {last.ppm:.2f} ppm")
print(f"Increase of {last.ppm - first.ppm:.2f} ppm over {int(last.year - first.year)} years")

# Average annual increase by decade
# (the 1970s row is dropped: only 1979 is available, so no increase can be computed)
co2["increase"] = co2.ppm.diff()
co2["decade"] = (co2.year // 10) * 10
print(co2.groupby("decade").increase.mean().dropna().round(2))
```

With the file downloaded on December 7, 2026, the code reports an increase of 88.78 ppm from 1979 (336.85 ppm) to 2025. The average annual increase was 1.59 ppm in the 1980s, 1.50 in the 1990s, 1.87 in the 2000s, 2.36 in the 2010s, and 2.59 ppm over 2020–2025. CO₂ is rising faster and faster. If you download the file again, the latest years may differ because NOAA revises preliminary data.

### The carbon budget: where emitted CO₂ goes

The Global Carbon Budget tracks each year how much carbon humans emit and where it ends up. Table 3 uses the 2024 figures.

**Table 3.** Global carbon budget, 2024 (Friedlingstein et al., 2026)

| Component | GtC/yr |
|---|---|
| Fossil fuel emissions | 10.3 |
| Land-use change emissions | 1.3 |
| Atmospheric growth | 7.9 |
| Ocean sink | 3.4 |
| Land sink | 1.9 |
| Budget imbalance | −1.7 |

Total emissions were 11.6 GtC. The atmosphere kept 7.9 GtC; the ocean and land absorbed 5.3 GtC. The budget imbalance is the part where independent estimates do not yet agree, which means these figures carry uncertainty. Worked out, the ocean absorbed nearly 30% of total 2024 emissions (3.4 of 11.6 GtC). The report also estimates that fossil fuel emissions in 2025 rose about 1.0% over 2024.

Because the biosphere takes back a sizable share of emitted CO₂, forest restoration is seen as one way to increase carbon storage (see [assisted natural regeneration (ANR)](/en/blog/introduction-to-anr/)).

## 6. The nitrogen cycle: microbes are the gatekeepers

Nitrogen is part of amino acids, proteins, and nucleic acids. The largest nitrogen reservoir is N₂ gas in the atmosphere, but most organisms cannot use N₂ directly. They need more accessible forms such as ammonium (NH₄⁺) and nitrate (NO₃⁻) (Kuypers et al., 2018). Breaking the strong triple bond of N₂ is something only certain microbes can do.

### Nitrogen fixation

**Nitrogen-fixing** microbes have the enzyme **nitrogenase**, which reduces N₂ to NH₃ (Kuypers et al., 2018). Three groups come up most often:

- **Rhizobium**, symbiotic in the root nodules of legumes.
- **Frankia**, an actinomycete that lives in symbiosis with some non-legume plants, forming actinorhizal nodules.
- **Free-living bacteria** in soil and water, along with cyanobacteria in rice paddies and the ocean.

### The nitrogen transformation network

Kuypers et al. (2018) describe nitrogen transformations as **a network of reactions** carried out by many groups of microbes, not a simple loop. The main steps:

1. **Fixation**: N₂ → NH₃/NH₄⁺.
2. **Nitrification**: NH₄⁺ → NO₂⁻ → NO₃⁻, carried out by chemosynthetic bacteria and archaea.
3. **Assimilation**: plants take up NH₄⁺ and NO₃⁻ to build amino acids (see [Water and mineral exchange in plants](/en/blog/trao-doi-nuoc-va-khoang-o-thuc-vat/)).
4. **Ammonification**: decomposers convert organic nitrogen in dead matter and waste back to NH₄⁺.
5. **Denitrification**: under low oxygen, NO₃⁻ is reduced to N₂O and N₂, returning nitrogen to the atmosphere.
6. **Anammox**: NH₄⁺ reacts with NO₂⁻ to form N₂ in low-oxygen environments.

```mermaid
flowchart TB
    N2["Atmospheric N₂"] -->|"Fixation: Rhizobium, Frankia, cyanobacteria"| NH4["NH₄⁺"]
    NH4 -->|"Nitrification: bacteria, archaea"| NO3["NO₂⁻ → NO₃⁻"]
    NH4 --> ORG["Organic N in organisms"]
    NO3 -->|"Assimilation by plants"| ORG
    ORG -->|"Ammonification: decomposers"| NH4
    NO3 -->|"Denitrification, anammox"| N2
```

*Simplified nitrogen cycle. In reality the anammox arrow uses both NH₄⁺ and NO₂⁻.*

### Humans and the global nitrogen flow

Fowler et al. (2013) estimated total global nitrogen fixation at about 413 Tg N per year, of which about 210 Tg N, or nearly half, comes from human activity. Biological fixation in the ocean alone is about 140 Tg N/yr. Galloway et al. (2008) called this a transformation of the nitrogen cycle at an unprecedented pace. It brings many environmental problems, while many regions of the world still lack enough nitrogen fertilizer for crops. Canfield et al. (2010) placed this change in the long evolutionary history of the nitrogen cycle, which microbes have shaped.

### Gaseous and sedimentary cycles

Biogeochemical cycles are often divided into two types (Odum & Barrett, 2004). **Gaseous cycles**, such as carbon and nitrogen, have their main reservoir in the atmosphere or ocean, so they turn over relatively quickly. **Sedimentary cycles**, such as phosphorus, have their main reservoir in rocks and sediments, with almost no gas phase. Phosphorus that settles on the seafloor takes geological time to return to land. The water cycle links these cycles, since water carries dissolved substances throughout the biosphere.

## 7. Natural resources and ecosystem restoration

**Table 4.** Three kinds of natural resources, by capacity for self-renewal

| Resource type | Examples | Sensible use |
|---|---|---|
| Nonrenewable | Fossil fuels, metals, minerals | Limit use, extract on a plan, recycle |
| Renewable | Clean water, soil, forests, fish stocks | Harvest more slowly than the rate of recovery |
| Perpetual | Solar, wind, tidal energy | Prioritize over fossil fuels, accounting for the land and materials needed to harness them |

"Renewable" resources renew only if harvested more slowly than they recover: overfished stocks or clear-cut forests may not come back on their own.

Ecosystem restoration brings renewable resources back to a self-sustaining state. The assisted natural regeneration guidance from Learning for Nature (2026) stresses that many degraded systems can still recover on their own once the barriers to regeneration are removed, with the aim of restoring structure, function, and species diversity at the landscape scale (see [ANR and ecosystem restoration](/en/blog/integrating-anr-with-ecosystem-restoration-and-biodiversity-conservation/)). Coastal mangroves are a familiar example in Vietnam ([Phu Long](/en/blog/co-so-sinh-thai-hoc-o-tieu-chuan-va-chi-so-da-dang/)).

## 8. Conclusion: how to learn "10%" correctly

Three points to take away:

1. **10% is an average, not a constant.** It works for quick estimates; comparing two systems requires measurements from each.
2. **An energy pyramid is a flow, a biomass pyramid is a standing stock**, so only biomass and number pyramids can be inverted.
3. **Study the carbon and nitrogen cycles with numbers and microbes**, because humans are changing both on a global scale.

Next time you meet an ecological efficiency problem, write out the three efficiencies and multiply them, and check a pyramid's units before deciding whether it is "upright" or "inverted."

The next article moves from the scale of the biosphere down to a single plant: how it takes up water, NH₄⁺, and NO₃⁻, in [Water and mineral exchange in plants](/en/blog/trao-doi-nuoc-va-khoang-o-thuc-vat/).

## Frequently asked questions

**Why do food chains usually have only 4–5 levels?** Because energy declines geometrically. At 10% efficiency, level 5 receives only 0.01% of the producers' energy, not enough to support another population above it.

**What is the current CO₂ concentration?** The 2025 global average was 425.63 ppm (NOAA, preliminary), up from 338.91 ppm in 1980.

## References

Canfield, D. E., Glazer, A. N., & Falkowski, P. G. (2010). The evolution and future of Earth's nitrogen cycle. *Science, 330*(6001), 192–196. https://doi.org/10.1126/science.1186120

Cebrian, J. (1999). Patterns in the fate of production in plant communities. *The American Naturalist, 154*(4), 449–468. https://doi.org/10.1086/303244

Cyr, H., & Pace, M. L. (1993). Magnitude and patterns of herbivory in aquatic and terrestrial ecosystems. *Nature, 361*(6408), 148–150. https://doi.org/10.1038/361148a0

Eddy, T. D., Bernhardt, J. R., Blanchard, J. L., Cheung, W. W. L., Colléter, M., du Pontavice, H., Fulton, E. A., Gascuel, D., Kearney, K. A., Petrik, C. M., Roy, T., Rykaczewski, R. R., Selden, R., Stock, C. A., Wabnitz, C. C. C., & Watson, R. A. (2021). Energy flow through marine ecosystems: Confronting transfer efficiency. *Trends in Ecology & Evolution, 36*(1), 76–86. https://doi.org/10.1016/j.tree.2020.09.006

Elton, C. S. (1927). *Animal ecology*. Sidgwick & Jackson.

Field, C. B., Behrenfeld, M. J., Randerson, J. T., & Falkowski, P. (1998). Primary production of the biosphere: Integrating terrestrial and oceanic components. *Science, 281*(5374), 237–240. https://doi.org/10.1126/science.281.5374.237

Fowler, D., Coyle, M., Skiba, U., Sutton, M. A., Cape, J. N., Reis, S., Sheppard, L. J., Jenkins, A., Grizzetti, B., Galloway, J. N., Vitousek, P., Leach, A., Bouwman, A. F., Butterbach-Bahl, K., Dentener, F., Stevenson, D., Amann, M., & Voss, M. (2013). The global nitrogen cycle in the twenty-first century. *Philosophical Transactions of the Royal Society B: Biological Sciences, 368*(1621), 20130164. https://doi.org/10.1098/rstb.2013.0164

Friedlingstein, P., O'Sullivan, M., Jones, M. W., Andrew, R. M., Bakker, D. C. E., Hauck, J., Landschützer, P., Le Quéré, C., Li, H., Luijkx, I. T., Peters, G. P., Peters, W., Pongratz, J., Schwingshackl, C., Sitch, S., Canadell, J. G., Ciais, P., Aas, K., Alin, S. R., . . . Zeng, J. (2026). Global Carbon Budget 2025. *Earth System Science Data, 18*(5), 3211–3288. https://doi.org/10.5194/essd-18-3211-2026

Galloway, J. N., Townsend, A. R., Erisman, J. W., Bekunda, M., Cai, Z., Freney, J. R., Martinelli, L. A., Seitzinger, S. P., & Sutton, M. A. (2008). Transformation of the nitrogen cycle: Recent trends, questions, and potential solutions. *Science, 320*(5878), 889–892. https://doi.org/10.1126/science.1136674

Gasol, J. M., del Giorgio, P. A., & Duarte, C. M. (1997). Biomass distribution in marine planktonic communities. *Limnology and Oceanography, 42*(6), 1353–1363. https://doi.org/10.4319/lo.1997.42.6.1353

Hatton, I. A., McCann, K. S., Fryxell, J. M., Davies, T. J., Smerlak, M., Sinclair, A. R. E., & Loreau, M. (2015). The predator-prey power law: Biomass scaling across terrestrial and aquatic biomes. *Science, 349*(6252), aac6284. https://doi.org/10.1126/science.aac6284

Humphreys, W. F. (1979). Production and respiration in animal populations. *Journal of Animal Ecology, 48*(2), 427–453. https://doi.org/10.2307/4171

Kuypers, M. M. M., Marchant, H. K., & Kartal, B. (2018). The microbial nitrogen-cycling network. *Nature Reviews Microbiology, 16*(5), 263–276. https://doi.org/10.1038/nrmicro.2018.9

Learning for Nature. (2026). *Lesson 12: Integrating ANR with ecosystem restoration and biodiversity conservation*. https://www.learningfornature.org/en/topic/lesson-12-integrating-anr-with-ecosystem-restoration-and-biodiversity-conservation/

Lindeman, R. L. (1942). The trophic-dynamic aspect of ecology. *Ecology, 23*(4), 399–417. https://doi.org/10.2307/1930126

NOAA Global Monitoring Laboratory. (2026). *Global annual mean CO₂* [Data set, file co2_annmean_gl.txt, created November 19, 2026, accessed December 7, 2026]. https://gml.noaa.gov/webdata/ccgg/trends/co2/co2_annmean_gl.txt

Odum, E. P., & Barrett, G. W. (2004). *Fundamentals of ecology* (5th ed.). Brooks Cole.

Pauly, D., & Christensen, V. (1995). Primary production required to sustain global fisheries. *Nature, 374*(6519), 255–257. https://doi.org/10.1038/374255a0

Trebilco, R., Baum, J. K., Salomon, A. K., & Dulvy, N. K. (2013). Ecosystem ecology: Size-based constraints on the pyramids of life. *Trends in Ecology & Evolution, 28*(7), 423–431. https://doi.org/10.1016/j.tree.2013.03.008
