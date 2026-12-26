---
title: >-
  Valuing the Benefits of ANR: Ecosystem Services, Discounting and NPV for One
  Hectare
type: article
tags:
  - article
  - biology
  - natural-regeneration
  - ecosystem-services
  - environmental-economics
section: Sinh học
folder: >-
  Sinh học / Assisted Natural Regeneration Practitioner Training Course 2026 /
  Week 5 Assessing the costs and benefits of ANR implementation
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Sinh học/BV - Lesson 10 Assessing the
  benefits of ANR and modeling financial flows over time (EN).md
url: /en/blog/assessing-the-benefits-of-anr-and-modeling-financial-flows-over-time/
topic: biology
updated: '2026-12-26'
date: '2026-12-26'
status: draft
lang: en
translationUrl: /blog/assessing-the-benefits-of-anr-and-modeling-financial-flows-over-time/
translationTitle: >-
  Định giá lợi ích của ANR: dịch vụ hệ sinh thái, chiết khấu và NPV cho 1 ha
  rừng tái sinh
description: >-
  How to value the benefits of assisted natural regeneration (ANR), discount
  cash flows and compute NPV, BCR and IRR for one hectare, with runnable Python.
isIndex: false
---
The benefits of assisted natural regeneration (ANR) are real, but they arrive late: Neotropical secondary forests gain an average of 122 Mg of biomass per hectare in their first 20 years, yet need a median of 66 years to reach 90% of old-growth biomass (Poorter et al., 2016). The costs come early and fall on the landholder, so a cost-benefit analysis (CBA) of ANR has to discount cash flows and keep the implementer's financial view separate from society's economic view (Pacheco et al., 2024). In a hypothetical one-hectare cash flow, the net present value (NPV) is +268 USD at a 10% discount rate but −563 USD at 30%, and the internal rate of return (IRR) is about 12.6%. This guide is for students and project staff who need to value ecosystem services and report NPV, the benefit-cost ratio (BCR) and IRR in a funding proposal; the Python code lets you swap in your own project's numbers and rerun it.

<div class="callout callout-note">
<p class="callout-title">Quick summary</p>

- **Benefits** of ANR include income (timber, non-timber forest products, payments for services) and services that are harder to price (carbon, water, biodiversity); most arrive after 5–20 years or longer.
- **Valuation** methods fall into four groups: market prices, stated willingness to pay, replacement cost, and integrated approaches or benefit transfer.
- **Discounting** decides the verdict: in the hypothetical one-hectare example in section 7, NPV is positive at 5–10% and negative at 20–50%.
- **What follows**: report both the financial and the economic view, with sensitivity to the discount rate; size payments for services to the recipient's discount rate.

</div>

## 1. What counts as a benefit of ANR

ANR relies on regeneration that is already on site, so its direct costs are usually lower than those of tree planting (→ [What ANR is](/en/blog/introduction-to-anr/)). The catch is that people keep a regenerating area safe from fire, cattle and axes only if they themselves get something out of it. The ANR practitioner training program treats community benefits as a condition for success, with the goal of building natural capital, human capital and social capital at the same time (ANR Practitioner Training Program, 2026).

Benefits are usually split into two groups. **Tangible benefits** can be measured in money: income from timber and non-timber forest products (NTFPs), savings from less erosion and flooding, higher soil productivity, jobs (weeding, fire prevention, patrols), and payments for ecosystem services (PES). **Intangible benefits** include biodiversity, climate change mitigation, hydrological services, resilience to pests and disease, cultural value and traditional knowledge (ANR Practitioner Training Program, 2026).

Intangible does not mean impossible to value. Carbon can be priced at voluntary market prices or at the social cost of carbon (Naime et al., 2020). To avoid missing benefits or counting them twice, map each one onto the **total economic value** (TEV) framework: direct use value, indirect use value, option value and non-use value (Trung tâm Bảo tồn Đa dạng Sinh học & Viện Chiến lược, Chính sách Tài nguyên và Môi trường, 2021).

**Table 1.** ANR benefits, service categories and TEV components

| Benefit | Service category | TEV component | Common method |
| --- | --- | --- | --- |
| Timber, bamboo, NTFPs, fodder | Provisioning | Direct use | Market price |
| Erosion control, flood regulation, water filtration | Regulating | Indirect use | Replacement or avoided cost |
| Carbon uptake and storage | Regulating | Indirect use | Carbon price, social cost of carbon |
| Ecotourism, scenery | Cultural | Direct use | Market price |
| Biodiversity, rare species | Supporting, cultural | Option, non-use | Willingness-to-pay survey |

When you build the table, watch for double counting: if water filtration is already valued as avoided treatment cost, do not add "cleaner water" on top for the same downstream users.

## 2. Putting benefits on a timeline: discounting, NPV, BCR and IRR

### 2.1. Discounting

A benefit $B_t$ received in year $t$ has a present value (PV) of

$$PV = \frac{B_t}{(1+r)^t}$$

where $r$ is the discount rate. Discounting reflects the time value of money, inflation and the risk of long-term investment (ANR Practitioner Training Program, 2026); CBA textbooks add the opportunity cost of capital as an explanation (Boardman et al., 2018). Inflation should be handled only once. Cash flows in real prices (with inflation removed) go with a real discount rate; cash flows in nominal prices go with a nominal rate (Boardman et al., 2018). The example in section 7 uses real prices, so every rate in it is a real rate.

At $r = 10\%$, one dollar received in 30 years is worth only $1/1.1^{30} \approx 0.057$ dollars today. A 1,000 USD timber harvest in year 30 is therefore equivalent to just 57 USD in year 0.

### 2.2. Four indicators

Let $B_t$ and $C_t$ be benefits and costs in year $t$, and $T$ the time horizon. For ANR, a 20–30 year horizon is appropriate (ANR Practitioner Training Program, 2026).

$$NPV = \sum_{t=0}^{T} \frac{B_t - C_t}{(1+r)^t} \qquad BCR = \frac{\sum_{t=0}^{T} B_t/(1+r)^t}{\sum_{t=0}^{T} C_t/(1+r)^t}$$

The BCR uses **discounted** values in both numerator and denominator. The IRR is the discount rate at which NPV equals zero. The fourth indicator, ecosystem service value gain (ESV gain), is the change in the value of services in USD/ha/yr relative to the pre-restoration baseline.

**Table 2.** The four indicators and their common traps

| Indicator | How to read it | Common trap |
| --- | --- | --- |
| NPV | > 0: the project creates value at the chosen discount rate | Reports only one value of r |
| BCR | > 1: PV of benefits exceeds PV of costs | Dividing two undiscounted totals |
| IRR | Compare with the decision maker's discount rate | Ranking projects of different size; multiple solutions when cash flows change sign more than once |
| ESV gain | Added service value per year | Adding it straight into NPV without discounting |

An undiscounted BCR flatters projects whose benefits come late: in the section 7 example, the undiscounted BCR is 2.27 while the BCR at r = 10% is only 1.19. As for IRR, a small project with a 25% IRR is not necessarily better than a large one with 15%; when choosing between mutually exclusive options, NPV at a common discount rate is the indicator to compare (Boardman et al., 2018).

### 2.3. Financial CBA versus economic CBA

A financial CBA takes the point of view of whoever carries out the project: a farm household, a company, an organization, an investor. It counts only that party's cash in and cash out and ignores externalities. An economic CBA takes the point of view of society as a whole and usually includes the monetary value of ecosystem services, at market prices where they exist and otherwise through the valuation methods in section 4 (Pacheco et al., 2024). Not every service can be valued, so an economic CBA is still an underestimate.

Take a household that protects regenerating forest in a watershed. A steadier water supply for a downstream hydropower plant is not income for that household unless someone pays for it; for society, it is a real benefit. The same patch of forest can have a positive NPV in the economic CBA and a negative one in the financial CBA, and that gap is the reason PES exists (Figure 1).

```mermaid
flowchart TB
    A["Early costs<br/>borne by the landholder"] --> C["Financial CBA<br/>household view"]
    B["Late benefits<br/>spread downstream and to the climate"] --> D["Economic CBA<br/>society's view"]
    C --> E["Gap between<br/>the two views"]
    D --> E
    E --> F["Bridges: early NTFPs,<br/>enrichment planting, PES"]
```

**Figure 1.** The timing mismatch and the beneficiary mismatch in a CBA of ANR.

## 3. How ecosystem services recover over time

A CBA of ANR needs 20–30 years because services do not come back all at once. Table 3 summarizes recovery in forests, wetlands and grasslands at three milestones; the milestones are approximate, and some services arrive earlier or later (ANR Practitioner Training Program, 2026).

**Table 3.** Service recovery at three milestones

| System | ~1–5 years | ~5–20 years | > 20 years |
| --- | --- | --- | --- |
| Forest | Seedlings grow, birds bring in seeds; more infiltration, less erosion; NTFPs | Rapid carbon accumulation; microclimate; timber harvest | Species and functional diversity gradually recover |
| Wetland | Invasive plants removed; sediment settles; gabions and small check dams reduce erosion | Hydrological regime returns; flood storage; nitrogen and phosphorus filtering | Specialist species return; soils store organic carbon |
| Grassland, savanna | Overgrazing and frequent burning stopped; grass cover increases quickly | Perennial grasses, scattered trees; better soil infiltration | Deep soil carbon builds up over decades |

The measured evidence shows two things. First, recovery is fast at the start but slow to finish. Across 45 sites and about 1,500 plots in the Neotropics, secondary forests reached an average of 122 Mg/ha after 20 years but needed a median of 66 years to reach 90% of old-growth biomass, with faster recovery where water was more available (Poorter et al., 2016). Second, rates vary enormously from place to place. Based on 13,112 measurements, carbon accumulation rates in naturally regrowing forests differed more than 100-fold between regions, and the IPCC default rates may underestimate actual rates by 32% on average (Cook-Patton et al., 2020). A single carbon rate applied to every site is therefore likely to be wrong, in either direction.

Recovery also rarely reaches 100%. A meta-analysis of 621 wetland sites found that even a century after restoration, biological structure and biogeochemical function remained on average 26% and 23% below reference ecosystems (Moreno-Mateos et al., 2012). Assuming benefits reach a full 100% will inflate NPV.

For the modeler, this means each service needs its own recovery curve. A curve may plateau early, follow an S shape (logistic) or start only after a threshold, and its ceiling should sit below the reference system (Figure 2). In a spreadsheet, multiply the curve by the full value of the service to get the benefit in each year.

![Three hypothetical recovery curve shapes](/vault-assets/bv-lesson-10-assessing-the-benefits-of-anr-1-en-2295108a.webp)

**Figure 2.** Three hypothetical recovery curve shapes. Simulated data for illustration, not measurements.

## 4. Four groups of valuation methods

Once you know which service arrives when, the next step is to put a price on it, using one of four groups of methods (ANR Practitioner Training Program, 2026).

**Market-based valuation** uses observed prices for timber, NTFPs, fish and crops, so it suits provisioning services. Use the forest-gate price, net of harvesting and transport costs, and add a low-price scenario, because forest product prices swing.

**Stated preference** methods, including contingent valuation and discrete choice experiments, ask people about their willingness to pay through hypothetical scenarios. This is the only group that can measure non-use value, such as the value of knowing that a species still exists. Results are sensitive to how questions are framed; Johnston et al. (2017) offer a set of practice recommendations for these studies.

**Cost-based** methods estimate value from the cost of an engineered substitute: a water treatment plant, a flood levee, a seawall. They are often used for regulating services. Read the results with care: replacement cost tells you what society would pay to get an equivalent service, not directly how much users value that service.

**Integrated approaches and benefit transfer** combine several methods with spatial analysis and scenario modeling. Benefit transfer takes values from a studied site and applies them to a similar one. It is cheap and fast but remains controversial, and practice in policy analysis often departs from academic recommendations (Johnston & Rosenberger, 2010).

**Table 4.** Choosing a method by service

| Method | Suited to | Data needed | Main weakness |
| --- | --- | --- | --- |
| Market | Timber, NTFPs, fodder | Prices, yields, harvesting costs | Misses services without a market |
| Stated preference | Biodiversity, scenery | Carefully designed survey | Sensitive to question framing |
| Replacement cost | Water filtration, flood control | Cost of engineered works | Does not measure willingness to pay |
| Benefit transfer | Quick screening | Similar primary studies | Errors when the two sites differ |

In Vietnam, the National Ecosystem Assessment report compiled representative ecosystem service valuation studies within the TEV framework (Trung tâm Bảo tồn Đa dạng Sinh học & Viện Chiến lược, Chính sách Tài nguyên và Môi trường, 2021). It is a starting point if you need benefit transfer for a project in the country.

## 5. Case study: tropical dry forest in Mexico

Naime et al. (2020) valued four services along the natural regeneration of tropical dry forest on Mexico's Pacific coast. Two were provisioning services, forest products and fodder for calves; two were regulating services, carbon stock and carbon sink. The four stages were pasture, young secondary forest (0–12 years of regrowth), intermediate forest (12–25 years) and old forest (over 25 years or primary forest). Provisioning services were valued in two ways, direct market prices and contingent valuation; carbon was valued at the voluntary carbon market price and at the social cost of carbon.

The study had three main results. First, in the early stages there was a clear trade-off between regulating and provisioning services: pasture supplied fodder, young forest supplied carbon. As the forest aged, provisioning services recovered and the trade-off turned into synergy. Second, the ranking depended on the method: by market price, young forest had the lowest value of the four stages; by contingent valuation, landholders valued young forest the highest because they could turn it back into pasture. Third, a PES program aimed at climate regulation should target the carbon sink capacity of young and intermediate forests, where additionality and mitigation effectiveness are highest (Naime et al., 2020).

The second result is a lesson in method: asking a landholder "what is this young forest worth?" also measures the value of the right to clear it. Use only one valuation method and you see only one ranking. The third result leads straight into section 7: young forest is where a landholder is most likely to go back to grazing, so it is also where each dollar of payment buys the most additional carbon.

## 6. Discount rates: who uses what

![Discount factor by year at five values of r](/vault-assets/bv-lesson-10-assessing-the-benefits-of-anr-2-en-95a536ea.webp)

**Figure 3.** Discount factor by year at five values of r. At r = 10%, one dollar in year 30 is worth about 0.057 dollars.

Choosing r is close to choosing the conclusion: at 3%, a benefit in year 20 keeps more than half its value; at 30%, almost nothing.

For long-term public projects, social discount rates tend to be low. A survey of more than 200 experts by Drupp et al. (2018) found a mean recommended rate of 2.27%, and more than three quarters of the experts were comfortable with the median of 2%. Arrow et al. (2013) urged governments to consider a different approach when the future is uncertain, one in which the discount rate declines with the length of the horizon. The syntheses cited here use 2% and 8% (de Groot et al., 2013) or 5% (Busch et al., 2024); an economic CBA of ANR should therefore be run at a low rate, with a higher-rate scenario alongside.

Farm households are another matter. Holden et al. (1998) measured the rate of time preference of rural households in Indonesia, Zambia and Ethiopia with hypothetical questions about present and future consumption. The measured rates were generally very high; being asset-poor or short of cash went with higher rates; and the authors concluded that poor people are less likely to invest in conservation. At r = 50%, a benefit in year 8 is worth only about 4% of its face value.

The decision to stay in school follows the same logic: the costs come now (tuition, forgone earnings) and the benefits come years later (→ [Economics of Education](/en/blog/economics-of-education/)).

## 7. Hands-on: a cash-flow model for one hectare

<div class="callout callout-warning">
<p class="callout-title">Hypothetical data</p>

The example below was built for this article to illustrate the method. The numbers are assumptions and do not come from any study.

</div>

Assumptions for one hectare of ANR with enrichment planting, in real-price USD, over a 20-year horizon:
- Year 0: establishment cost of 400 (firebreaks, fencing, ring weeding, enrichment seedlings).
- Years 1–5: maintenance of 80/yr; years 6–20: patrols and fire prevention at 30/yr (for a breakdown of cost items: → [the costs of ANR](/en/blog/assessing-the-costs-of-anr/)).
- Opportunity cost (lost grazing income) of 60/yr from year 0 through year 20, because grazing stops in year 0.
- Benefits: NTFPs (fruit, fodder) of 150/yr in years 4–7 and 300/yr in years 8–20; selective timber and bamboo harvests of 600 in year 15 and year 20.

```python
import numpy as np

years = np.arange(0, 21)                      # year 0 through year 20
cost = np.zeros(21)
benefit = np.zeros(21)
cost[0] += 400                                # establishment
cost[1:6] += 80                               # maintenance, years 1–5
cost[6:] += 30                                # patrols, fire prevention, years 6–20
cost += 60                                    # opportunity cost, years 0–20
benefit[4:8] += 150                           # NTFPs, years 4–7
benefit[8:] += 300                            # NTFPs, years 8–20
benefit[[15, 20]] += 600                      # selective harvests

def pv(x, r):
    return np.sum(x / (1 + r) ** years)

def irr(net, lo=0.0, hi=1.0):
    for _ in range(100):                      # bisect the interval [lo, hi]
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if pv(net, mid) > 0 else (lo, mid)
    return mid

for r in [0, 0.05, 0.10, 0.20, 0.30, 0.50]:
    pc, pb = pv(cost, r), pv(benefit, r)
    print(f"r={r:>4.0%}  PVC={pc:6.0f}  PVB={pb:6.0f}  NPV={pb-pc:6.0f}  BCR={pb/pc:.2f}")

net = benefit - cost
print(f"IRR = {irr(net):.1%}")
pes = np.where((years >= 1) & (years <= 10), 50.0, 0.0)
print(f"NPV at r=30% with PES of 50/yr: {pv(net + pes, 0.30):.0f}")
```

**Table 5.** Results of the one-hectare example (USD/ha)

| Discount rate | PV of costs | PV of benefits | NPV | BCR |
| --- | --- | --- | --- | --- |
| 0% | 2,510 | 5,700 | 3,190 | 2.27 |
| 5% | 1,798 | 2,977 | 1,179 | 1.66 |
| 10% | 1,416 | 1,684 | 268 | 1.19 |
| 20% | 1,048 | 659 | −389 | 0.63 |
| 30% | 880 | 317 | −563 | 0.36 |
| 50% | 727 | 108 | −619 | 0.15 |

The IRR is about 12.6%: the project is worth doing for anyone whose discount rate is below that. The cumulative cash flow bottoms out at −880 USD in year 3, turns positive again in year 11 without discounting, and in year 13 (r = 5%) or year 16 (r = 10%) with discounting (Figure 4). The first three years are a loss the household has to carry on its own.

![Annual net cash flow (bars) and undiscounted cumulative cash flow (line) for the one-hectare example](/vault-assets/bv-lesson-10-assessing-the-benefits-of-anr-3-en-fb8725bd.webp)

**Figure 4.** Annual net cash flow (bars) and undiscounted cumulative cash flow (line) for the one-hectare example.

Even a small assumption moves the numbers: if the opportunity cost starts in year 1 instead of year 0, NPV at 10% becomes 328 and the IRR about 13.4%. State this assumption in the report.

Figure 5 is the main point of the whole example. At the 5% rate a donor might use, NPV is close to 1,200 USD/ha; at the 30–50% rates of a farm household, the same project loses 560–620 USD/ha. There are two ways to close the gap: move benefits earlier, with fast NTFPs or enrichment planting of valuable species (→ [ANR combined with production](/en/blog/integrating-anr-with-crop-timber-or-livestock-production/)), or pay in the early years.

![NPV of the one-hectare example by discount rate, with and without PES of 50 USD/yr in years 1–10](/vault-assets/bv-lesson-10-assessing-the-benefits-of-anr-4-en-79690dee.webp)

**Figure 5.** NPV of the one-hectare example by discount rate, with and without PES of 50 USD/yr in years 1–10. The shaded band marks 20–50%.

Adding PES of 50 USD/yr in years 1–10 raises NPV at r = 10% to about 575 and the IRR to about 16.3%, but at r = 30% NPV is still negative (about −409). Breaking even at 30% takes about 182 USD/yr over the first 10 years, which is 563 divided by the 10-year annuity factor at 30% (about 3.09). Payments have to be sized to the recipient's discount rate, not the donor's.

Extension exercise: add carbon value to turn this into an economic CBA, using two price scenarios as in Naime et al. (2020) and the logistic curve in Figure 2 instead of a fixed amount of carbon.

<div class="callout callout-warning">
<p class="callout-title">Computing NPV in Excel or Google Sheets</p>

The `NPV` function treats the first value in the range as falling at the end of year 1. With year 0 in cell B2 and years 1–20 in B3:B22, write `=B2 + NPV(0.1, B3:B22)`; writing `=NPV(0.1, B2:B22)` discounts everything by one extra year. `IRR(B2:B22)`, by contrast, takes year 0 as is.

</div>

## 8. A quick consistency check on NPV, BCR and costs

When you read the financial report of a restoration model, you can check in about a minute whether its numbers fit together. The two definitions in section 2.2 give

$$PV_C = \frac{NPV}{BCR - 1}, \qquad PV_B = BCR \cdot PV_C$$

In addition, if all costs are non-negative, fall between year 0 and year $T$, and $r > 0$, then every discount factor is at least $1/(1+r)^T$, so $PV_C \ge \text{total nominal cost}/(1+r)^T$.

<div class="callout callout-example">
<p class="callout-title">Hypothetical example</p>

A report states NPV = 1,000 USD, BCR = 3, total cost of 20,000 USD over 30 years, r = 10%. From NPV and BCR, the PV of costs is 1,000/2 = 500 USD. But the lower bound is 20,000 × 0.057 ≈ 1,146 USD. The three numbers cannot all be right if they share the same units (USD, per hectare, same discounting).

</div>

The usual explanations are mixed units (per farm versus per hectare, local currency versus USD), a BCR computed on undiscounted totals, or a "total cost" that measures something else. Until you have seen the underlying cash-flow table, hold off on citing the numbers.

## 9. Cost-effectiveness: natural regeneration or plantations

CBA asks "is it worth doing?"; cost-effectiveness analysis asks "what is the cheapest way to reach the same goal?" Busch et al. (2024) estimated the abatement cost (USD/tCO2) of natural regeneration and of plantations across 138 low- and middle-income countries. The model includes implementation costs, the opportunity cost of land and carbon stored in harvested wood products, summed over 30 years and discounted at 5%/yr, in 2020 USD.

The result: natural regeneration was cheaper on 46% of the 593 million hectares suitable for reforestation, and plantations were cheaper on the remaining 54%. Natural regeneration had a clear edge in western Mexico, the Andes, West and Central Africa, India, southern China, Malaysia and Indonesia; plantations did better in Central America, Brazil, northern China, **mainland Southeast Asia** and the Philippines. Choosing the cheaper method in each place gave a mitigation potential of 31.4 GtCO2 at under 50 USD/tCO2, 44% more than natural regeneration alone (Busch et al., 2024).

The 46% figure is the share of suitable area where natural regeneration has the lower cost per tonne of CO2. It is not a cost reduction, nor 46% of the total land area of the 138 countries. Each method wins on roughly half the area, so the claim that "natural regeneration is always more cost-effective" does not hold. The study looked at natural regeneration in general, not ANR specifically. ANR adds intervention costs and aims to speed up recovery, so the results do not carry over directly. For project teams in Vietnam, the fact that mainland Southeast Asia falls in the group leaning toward plantations is a reason to run the numbers for each site rather than assume.

At the landscape scale, putting regeneration in the right places pays off clearly. In Brazil's Atlantic Forest, targeting natural and assisted regeneration to areas with high potential could cut implementation costs by 90.6 billion USD (77%) compared with planting (Crouzeilles et al., 2020); another landscape approach saved 20.9–38.4% depending on the landscape and how costs were counted (Molin et al., 2018). An FAO project in the Philippines concluded that ANR cost about half as much as conventional tree planting (FAO, 2019, p. 8).

On net benefits, de Groot et al. (2013) assumed benefits reach only 75% of the reference system after 20 years and found BCRs ranging from about 0.05:1 (coral reefs and coastal systems, worst case) to 35:1 (grasslands, best case) across 9 biomes. Gasparinetti et al. (2022) analyzed 12 restoration models in Brazil, Peru, Cambodia and Indonesia: start-up costs ranged from 104 to 7,736 USD/ha; the 9 models with economic goals had a median NPV of 1,548 USD/ha and a median IRR of 22% at r = 10%; purely ecological restoration was on average 42% cheaper than agroforestry but had a negative NPV because it produced no NTFP income. Cheaper does not mean profitable for the people doing the work.

## 10. Vietnam's context and a practitioner checklist

Vietnam already has a channel for closing the gap between financial and economic CBA: its payment for forest environmental services program (*chi trả dịch vụ môi trường rừng*, DVMTR), a national scheme in which downstream users such as hydropower and water companies pay forest owners. It began under Decree 99/2010/NĐ-CP and now operates under the 2017 Forestry Law and Decree 156/2018/NĐ-CP. Since 2010, total revenue has reached 16,746 billion VND; by the end of 2020, payments covered only 3 of the 5 service types, with no payments yet for carbon storage and sequestration (Trung tâm Bảo tồn Đa dạng Sinh học & Viện Chiến lược, Chính sách Tài nguyên và Môi trường, 2021, citing data from the Vietnam Forest Protection and Development Fund). Pham et al. (2013) describe the institutions, benefit-sharing arrangements and monitoring of DVMTR in its early phase. If carbon services are added to the program, the Mexico case in section 5 suggests giving priority to young and intermediate regenerating forest.

Practitioners do not have to run the discounting analysis themselves, but they do need to record enough data for the specialists, ask communities which benefits they value most and share benefits fairly (ANR Practitioner Training Program, 2026). The checklist below pulls together the points in this article:

1. State the point of view: household, implementing organization or society.
2. Record the **year** of every cost and every benefit, not just totals.
3. Count the opportunity cost from the year the previous land use stops.
4. Give each service its own recovery curve, with a ceiling below the reference system.
5. Report NPV at several discount rates (for example 3%, 5%, 10%, 30%) and the IRR.
6. Compute BCR on discounted values; check that NPV, BCR and costs agree.
7. Record the valuation method for each service and the source of every price.
8. Size payments to the recipient's discount rate and front-load them into the early years.

## 11. Conclusion

The benefits of ANR arrive late and spread downstream and into the atmosphere. The costs arrive early and sit on one household's land. A single NPV figure hides both facts.

If you are preparing a proposal for an ANR site, you can start from the code in section 7: replace the costs, opportunity cost and benefits with numbers for your site, and keep the year in which each item occurs. Then set the financial and economic views side by side, plot NPV as a curve over discount rates instead of a single point, and give each service a recovery curve with a ceiling below the reference system. When you cite someone else's results, first check that NPV, BCR and costs agree, and read the units of a percentage like "46%" carefully. And when the discussion turns to policy, the question to answer is not whether the project is profitable, but profitable for whom, from which year, and who pays the difference.

## References

ANR Practitioner Training Program. (2026). *Lesson 10: Assessing the benefits of ANR and modeling financial flows* [Lecture slides]. Learning for Nature. https://www.learningfornature.org/wp-content/uploads/2020/09/ERIP-ANR-Lesson-10-English-.pdf

Arrow, K., Cropper, M., Gollier, C., Groom, B., Heal, G., Newell, R., Nordhaus, W., Pindyck, R., Pizer, W., Portney, P., Sterner, T., Tol, R. S. J., & Weitzman, M. (2013). Determining benefits and costs for future generations. *Science, 341*(6144), 349–350. https://doi.org/10.1126/science.1235665

Boardman, A. E., Greenberg, D. H., Vining, A. R., & Weimer, D. L. (2018). *Cost-benefit analysis: Concepts and practice* (5th ed.). Cambridge University Press. https://doi.org/10.1017/9781108235594

Busch, J., Bukoski, J. J., Cook-Patton, S. C., Griscom, B., Kaczan, D., Potts, M. D., Yi, Y., & Vincent, J. R. (2024). Cost-effectiveness of natural forest regeneration and plantations for climate mitigation. *Nature Climate Change, 14*(9), 996–1002. https://doi.org/10.1038/s41558-024-02068-1

Cook-Patton, S. C., Leavitt, S. M., Gibbs, D., Harris, N. L., Lister, K., Anderson-Teixeira, K. J., Briggs, R. D., Chazdon, R. L., Crowther, T. W., Ellis, P. W., Griscom, H. P., Herrmann, V., Holl, K. D., Houghton, R. A., Larrosa, C., Lomax, G., Lucas, R., Madsen, P., Malhi, Y., … Griscom, B. W. (2020). Mapping carbon accumulation potential from global natural forest regrowth. *Nature, 585*(7826), 545–550. https://doi.org/10.1038/s41586-020-2686-x

Crouzeilles, R., Beyer, H. L., Monteiro, L. M., Feltran-Barbieri, R., Pessôa, A. C. M., Barros, F. S. M., Lindenmayer, D. B., Lino, E. D. S. M., Grelle, C. E. V., Chazdon, R. L., Matsumoto, M., Rosa, M., Latawiec, A. E., & Strassburg, B. B. N. (2020). Achieving cost-effective landscape-scale forest restoration through targeted natural regeneration. *Conservation Letters, 13*(3), e12709. https://doi.org/10.1111/conl.12709

de Groot, R. S., Blignaut, J., van der Ploeg, S., Aronson, J., Elmqvist, T., & Farley, J. (2013). Benefits of investing in ecosystem restoration. *Conservation Biology, 27*(6), 1286–1293. https://doi.org/10.1111/cobi.12158

Drupp, M. A., Freeman, M. C., Groom, B., & Nesje, F. (2018). Discounting disentangled. *American Economic Journal: Economic Policy, 10*(4), 109–134. https://doi.org/10.1257/pol.20160240

FAO. (2019). *Restoring forest landscapes through assisted natural regeneration (ANR): A practical manual*. Food and Agriculture Organization of the United Nations. https://www.fao.org/3/ca4191en/ca4191en.pdf

Gasparinetti, P., Brandão, D. O., Maningo, E. V., Khan, A., Cabanillas, F., Farfan, J., Román-Dañobeytia, F., Bahri, A. D., Ponlork, D., Lentini, M., Alexandre, N., & Araújo, V. da S. (2022). Economic feasibility of tropical forest restoration models based on non-timber forest products in Brazil, Cambodia, Indonesia, and Peru. *Forests, 13*(11), 1878. https://doi.org/10.3390/f13111878

Holden, S. T., Shiferaw, B., & Wik, M. (1998). Poverty, market imperfections and time preferences: Of relevance for environmental policy? *Environment and Development Economics, 3*(1), 105–130. https://doi.org/10.1017/S1355770X98000060

Johnston, R. J., Boyle, K. J., Adamowicz, W., Bennett, J., Brouwer, R., Cameron, T. A., Hanemann, W. M., Hanley, N., Ryan, M., Scarpa, R., Tourangeau, R., & Vossler, C. A. (2017). Contemporary guidance for stated preference studies. *Journal of the Association of Environmental and Resource Economists, 4*(2), 319–405. https://doi.org/10.1086/691697

Johnston, R. J., & Rosenberger, R. S. (2010). Methods, trends and controversies in contemporary benefit transfer. *Journal of Economic Surveys, 24*(3), 479–510. https://doi.org/10.1111/j.1467-6419.2009.00592.x

Molin, P. G., Chazdon, R., Frosini de Barros Ferraz, S., & Brancalion, P. H. S. (2018). A landscape approach for cost-effective large-scale forest restoration. *Journal of Applied Ecology, 55*(6), 2767–2778. https://doi.org/10.1111/1365-2664.13263

Moreno-Mateos, D., Power, M. E., Comín, F. A., & Yockteng, R. (2012). Structural and functional loss in restored wetland ecosystems. *PLoS Biology, 10*(1), e1001247. https://doi.org/10.1371/journal.pbio.1001247

Naime, J., Mora, F., Sánchez-Martínez, M., Arreola, F., & Balvanera, P. (2020). Economic valuation of ecosystem services from secondary tropical forests: Trade-offs and implications for policy making. *Forest Ecology and Management, 473*, 118294. https://doi.org/10.1016/j.foreco.2020.118294

Pacheco, P., Beatty, C., & Patel, J. (2024). An economic view on the costs and benefits of forest restoration. In P. Katila, C. J. Pierce Colfer, W. de Jong, G. Galloway, P. Pacheco, & G. Winkel (Eds.), *Restoring forests and trees for sustainable development* (pp. 238–260). Oxford University Press. https://doi.org/10.1093/9780197683958.003.0009

Pham, T. T., Bennett, K., Vu, T. P., Brunner, J., Le, N. D., & Nguyen, D. T. (2013). *Payments for forest environmental services in Vietnam: From policy to practice* (CIFOR Occasional Paper). Center for International Forestry Research. https://doi.org/10.17528/cifor/004247

Poorter, L., Bongers, F., Aide, T. M., Almeyda Zambrano, A. M., Balvanera, P., Becknell, J. M., Boukili, V., Brancalion, P. H. S., Broadbent, E. N., Chazdon, R. L., Craven, D., de Almeida-Cortez, J. S., Cabral, G. A. L., de Jong, B. H. J., Denslow, J. S., Dent, D. H., DeWalt, S. J., Dupuy, J. M., Durán, S. M., … Rozendaal, D. M. A. (2016). Biomass resilience of Neotropical secondary forests. *Nature, 530*(7589), 211–214. https://doi.org/10.1038/nature16512

Trung tâm Bảo tồn Đa dạng Sinh học & Viện Chiến lược, Chính sách Tài nguyên và Môi trường [Center for Biodiversity Conservation & Institute of Strategy and Policy on Natural Resources and Environment]. (2021). *Báo cáo đánh giá hệ sinh thái quốc gia* [National ecosystem assessment report] (BES-Net initiative). Hanoi. https://files.ipbes.net/ipbes-web-prod-public-files/webform/impact_tracking_database/62518/202244%20Vietnams%20National%20Ecosystem%20Assessment.pdf
