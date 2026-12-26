---
title: >-
  The Real Cost of Assisted Natural Regeneration: Four Cost Groups and How to
  Track Them
type: article
tags:
  - article
  - biology
  - forest-restoration
  - restoration-economics
  - cost-analysis
section: Sinh học
folder: >-
  Sinh học / Assisted Natural Regeneration Practitioner Training Course 2026 /
  Week 5 Assessing the costs and benefits of ANR implementation
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Sinh học/BV - Lesson 9 Assessing the costs
  of ANR (EN).md
url: /en/blog/assessing-the-costs-of-anr/
topic: biology
updated: '2026-12-26'
date: '2026-12-26'
status: draft
lang: en
translationUrl: /blog/assessing-the-costs-of-anr/
translationTitle: >-
  Chi phí thực của tái sinh tự nhiên có trợ giúp (ANR): bốn nhóm chi phí và cách
  ghi chép
description: >-
  What ANR costs include, what the US$257/ha figure means, why opportunity costs
  can outweigh implementation costs, and a per-unit cost log template.
isIndex: false
---
The costs of assisted natural regeneration (ANR) fall into four groups: establishment, maintenance, opportunity costs and transaction costs. The figure most often quoted, an average of US$257/ha (range about US$20–579/ha), covers only first-year establishment in the tropics and comes from a small number of studies (Shono et al., 2020). In Brazil, ANR cost an average of US$344/ha at December 2018 prices, less than one sixth of full-site seedling planting (US$2,328/ha), and half of that money went into the maintenance phase (Brancalion et al., 2019). If you study silviculture or ecology, or you are budgeting a forest restoration project, what follows shows how to separate the cost groups, read a US$/ha figure correctly and record costs by unit, with Python code.

<div class="callout callout-note">
<p class="callout-title">Quick summary</p>

- **Four cost groups**: establishment (years 1–3), maintenance (from year 3), opportunity (over the life of the project), transaction (mostly before any field work).
- **Read figures in scope**: US$257/ha is a year-1 cost; maintenance runs US$31–213/ha/yr (years 1–5) and US$14–17/ha/yr (years 5–15), with no average given (Shono et al., 2020).
- **Opportunity costs** in Brazil's Atlantic Forest run about US$1,200–2,700/ha/yr, and their cumulative total matches ANR's one-off savings after roughly 1.6–3.5 years (calculated from Crouzeilles et al., 2020).
- **What follows from this**: ask about the cost per unit of outcome at each site, and record costs in workdays and hectares from day one.

</div>

## 1. What does ANR cost? Three questions to ask before any US$/ha figure

Restoration costs are usually split into three types: up-front direct costs (one-time investment in restoration activities), operating costs for yearly management and monitoring, and opportunity costs, meaning the economic benefits forgone from other uses of the same land (ANR Practitioner Training Program, 2026). ANR is cheap on the first type because it cuts or eliminates the cost of propagating, raising and planting seedlings (Shono et al., 2007). A review of six restoration options by Pacheco et al. (2024) also ranks natural regeneration as the cheapest, followed by plantations, with agroforestry the most expensive because of its large up-front capital needs.

The hard part is the data. According to Bodin et al. (2022), restoration finance falls short partly because consistent cost and benefit data are missing: projects vary too much and there is no shared collection standard. Before you use any US$/ha figure, ask three questions:

1. **Which items are counted?** Only weeding and protection labor, or also baseline surveys, village meetings, monitoring, management salaries, permit fees, forgone income from the land, and volunteer labor?
2. **Over what period, and in which year's prices?** The first year, three years or fifteen? A 2011 dollar is not a 2018 dollar.
3. **Compared with what, on what kind of land?** "50% cheaper" than full-site planting on *Imperata* grassland is not the same as "cheaper" than leaving abandoned land next to a forest to recover on its own.

## 2. Four cost groups and two ways to classify them

The classification and timeline in this section follow ANR Practitioner Training Program (2026).

### 2.1. Establishment costs (years 1–3)

Establishment costs have four components:

- **Baseline survey and site selection** (mostly fixed): maps, GPS, cameras, field visits, soil tests, local guides; see the article on [biophysical baseline assessments](/en/blog/conducting-biophysical-assessments-at-site-and-landscape-scale/).
- **Community engagement** (fixed and variable): village meetings, workshops, leaflets, drafting local rules, salaries for field staff.
- **ANR interventions** (mostly variable): weeding around natural regenerants, soil treatment, firebreaks, livestock fencing, protective gear, tools.
- **Enrichment planting if needed** (mostly variable): seedlings, nursery supplies, transport, digging holes, planting, aftercare.

### 2.2. Maintenance costs (from year 3)

Maintenance covers operating costs, donor reporting, site protection, repeat weeding, monitoring and adaptive management; the ideal timeframe runs to year 30. Reality is much shorter. In Brazil, where most projects plant trees, nearly 80% of projects ended maintenance within 30 months. Contracts with restoration companies usually last only until the canopy shades out the grass, while in many places degraded soil and grass competition keep the trees from growing fast enough (Brancalion et al., 2019). An ANR budget should include a contingency for the unexpected and state clearly who pays for maintenance after year three.

### 2.3. Opportunity costs (over the life of the project)

Opportunity cost is the income forgone when land goes to restoration instead of crops, livestock or harvesting. It never appears on the project's spending sheet, but it is real for whoever holds the land (see section 5).

### 2.4. Transaction costs

Transaction costs are the administrative costs of getting a project running: time and legal fees to negotiate land-use agreements, project design, permits, stakeholder consultation, fees for joining a carbon market or verifying credits. Most of them arise before any intervention in the field. For environmental policy in general, Coggan et al. (2010) show that transaction costs appear at every stage, from design and contracting to monitoring and enforcement. How large they are depends on the nature of the environmental good, the parties involved and the institutions. For ANR projects specifically, no figures have been published.

### 2.5. Fixed and variable costs

The second classification cuts across the four groups. **Fixed costs** do not change with the amount of work: office rent, insurance, taxes, management salaries. **Variable costs** rise and fall with scale: materials, transport, daily labor.

When the fixed share is large, the cost per hectare drops as the project grows. A hypothetical fixed cost of 100 million Vietnamese dong (VND) spread over 10 ha is 10 million VND/ha; over 100 ha it is only 1 million VND/ha. That makes US$/ha figures from small and large projects hard to compare, especially when only one of them counts management salaries.

**Table 1.** The four cost groups of ANR

| Group | Timing | Who bears it | Measured in |
| --- | --- | --- | --- |
| Establishment | years 1–3 | project, donor | labor, materials, equipment |
| Maintenance | from year 3 | project, community | workdays/ha/yr |
| Opportunity | life of the project | households, landowners, businesses, government | net income forgone/ha/yr |
| Transaction | before intervention, then periodically | project, signatories | staff hours, fees |

![The four cost groups of ANR over time](/vault-assets/bv-lesson-9-assessing-the-costs-of-anr-1-en-64811c98.webp)

**Figure 1.** The four cost groups of ANR over time. Timeline follows ANR Practitioner Training Program (2026); the dashed line marks month 30, by which nearly 80% of Brazilian projects had stopped maintenance (Brancalion et al., 2019). Original figure.

## 3. The figures in circulation: reading them in scope

### 3.1. US$257/ha is a first-year cost

The most widely quoted ANR cost comes from Table 1 of Shono et al. (2020) in FAO's journal *Unasylva*. The table gives direct costs of ANR in the tropics: year-1 establishment averages US$257/ha (range about 20–579); maintenance and monitoring run US$31–213/ha/yr for years 1–5 and US$14–17/ha/yr for years 5–15, both with no average. The data come from case studies, expert opinion, cost models and trials in Australia, Brazil, Malaysia, Niger, the Philippines and South Africa. They include weeding and protection against fire, grazing and fuelwood collection; enrichment planting and fencing add to the cost. Put simply, US$257/ha is the first-year cost of basic ANR, drawn from a small sample.

The top of the range, US$579/ha, matches the estimate by Dugan (2011) for ANR in the Philippines, as cited in FAO (2019, pp. 42–43). That estimate assumes cogon grassland (*Imperata cylindrica*) with about 800 natural regenerants/ha, 1,000 m² of firebreak per hectare and a three-year implementation period. When two documents attach the same number to two different timeframes, that is the moment to open the original source before putting it in a budget.

### 3.2. Brazil: the most systematic comparison

Brancalion et al. (2019) is the most systematic national-scale assessment of restoration costs: 58 project surveys across the Amazon, Atlantic Forest and Cerrado, with unit costs drawn from follow-up questionnaires, market quotes and 27 budget spreadsheets, all converted to December 2018 prices (US$1 = R$3.87). Three main findings:

- Natural regeneration and assisted regeneration were about an order of magnitude cheaper but appeared in fewer than 15% of projects; 60–90% of surveys still reported planting or sowing across the whole site.
- For ANR, total cost was split evenly between implementation and maintenance; for the other methods, most of it fell in the implementation phase.
- Natural regeneration cost only protection; ANR cost mainly weeding; methods that introduce plants cost mainly sowing or planting.

![Mean cost (± standard deviation) of five restoration methods in Brazil, US/ha at December 2018 prices, log scale](/vault-assets/bv-lesson-9-assessing-the-costs-of-anr-2-en-7276e92f.webp)

**Figure 2.** Mean cost (± standard deviation) of five restoration methods in Brazil, US$/ha at December 2018 prices, log scale. Redrawn from Table 1 of Brancalion et al. (2019).

According to Table 1, ANR cost US$344 ± 156/ha, about 7 times unfenced natural regeneration (US$49/ha) and about 15% of full-site seedling planting (US$2,328 ± 465/ha); enrichment planting sat in between at US$789 ± 478/ha. The ranking between methods is not fixed: the standard deviation for direct seeding (± US$991/ha) is larger than the gap between it and seedling planting, and direct seeding in the Amazon was cheaper than in the other biomes.

### 3.3. FAO and the Atlantic Forest: two other comparisons

An FAO project launched in 2006 in the Philippines concluded that ANR cost about half as much as conventional planting (FAO, 2019, p. 8). Ong (2011) estimated US$70–100/ha for ANR in degraded forest in Malaysia, mostly for cutting climbers and liberating target trees. Dugan (2011) and Ong (2011) both put the cost of tree planting at about US$1,000/ha, making ANR at least 50% cheaper (FAO, 2019, p. 43).

Crouzeilles et al. (2020) estimated that 18.8 million ha of the Atlantic Forest could be restored through assisted regeneration, plus 2.8 million ha regenerating on its own by 2035, cutting implementation costs by US$90.6 billion (77%) compared with tree planting. That 77% is a model output, not a cost measured in the field. It belongs to the maximum of four scenarios, at 2018 exchange rates. The most conservative scenario includes only land with an opportunity cost below US$1,289/ha/yr, covering 0.89 million ha and saving US$3.7 billion (see section 5).

### 3.4. When restoration is anything but cheap: Hole-in-the-Donut

Hole-in-the-Donut is a 6,600-acre (about 2,670 ha) wetland inside Everglades National Park (Florida, USA). After more than 50 years of farming, the land was abandoned in 1975 and taken over by Brazilian pepper (*Schinus terebinthifolius*). Starting in 1997, bulldozers cleared nearly half of the pepper stands, but the trees resprouted from roots and seed; the decisive step was scraping the soil down to bedrock. By July 2007, 4,000 acres had been scraped, about 7 million tons of soil removed, and many native plants had come back on their own. Total cost was estimated at about US$90–120 million, mostly funded by selling wetland mitigation credits to developers (National Park Service, n.d.).

Dividing that figure by 6,600 acres gives roughly US$34,000–45,000/ha, more than ten times seedling planting in Brazil. The fact sheet gives no currency year, so the division only conveys the order of magnitude. The example does not show that "ANR is expensive." It shows that when the barrier to regeneration is the soil itself, the cost of removing that barrier drives the total; natural regeneration only does the cheap work afterward.

**Table 2.** Profile of the cost figures

| Figure | Source | Scope and unit |
| --- | --- | --- |
| US$257/ha (20–579) | Shono et al., 2020 | year-1 establishment, tropics |
| US$31–213; 14–17/ha/yr | Shono et al., 2020 | maintenance years 1–5; 5–15 |
| US$344 ± 156/ha | Brancalion et al., 2019 | whole project, Brazil, Dec 2018 prices |
| US$579/ha | Dugan, 2011, as cited in FAO, 2019 | 3-year period, Philippines |
| US$90.6 billion (77%) | Crouzeilles et al., 2020 | modeled savings, maximum scenario |
| US$90–120 million | National Park Service, n.d. | whole Everglades project |

## 4. What drives costs up

The figures in section 3 differ by a factor of ten or more. Most of the gap comes from a few factors you can measure before spending anything. The factors below follow ANR Practitioner Training Program (2026).

**Degradation and weeds.** Compacted soil or dense grass cover takes more labor. Weeding is usually the largest ANR cost in the tropics, and the Brazilian data show the same (Brancalion et al., 2019). Technique matters too: cutting grass with a machete can take up to 12 workdays/ha, while grass pressing needs only 5–6 workdays/ha because one person can press about 2,000 m² a day (FAO, 2019, p. 42; Shono et al., 2007).

**Seed sources and land-use history.** Land near remnant forest regenerates quickly and cheaply because seeds arrive on their own. Isolated, degraded land has to be sown or planted. Formerly intensive farmland takes more time and money than abandoned land at the forest margin. These two factors decide whether enrichment planting is needed. FAO (2019, p. 9) treats about 800 natural regenerants/ha as the minimum for ANR to work; with about 3,000/ha, the canopy closes in two to three years. Below that threshold, enrichment planting pushes costs up: in Brazil, US$789/ha versus US$344/ha for ANR (Brancalion et al., 2019). Field examples are in the article on [ANR with enrichment planting](/en/blog/case-studies-of-anr-part-2-with-enrichment-planting/).

**A baseline survey prevents overspending.** One site may need several levels of intervention, so measure first and plant only where regeneration falls short. In the hills of Yên Mô district (Ninh Bình province, northern Vietnam), measured regenerant densities were 29,500–41,000 stems/ha; the authors recommended mainly area closure for natural regeneration, with enrichment planting or plantation only in some stands (Vũ Quang Nam & Đào Ngọc Chương, 2017). The study did not estimate costs, but it shows the right approach: measure first, then choose the intervention plot by plot.

**Protection from fire, livestock and illegal harvesting.** This is a long-running maintenance cost. Building firebreaks takes about 16 extra workdays/ha, and in years two and three the firebreaks are recleared twice a year (FAO, 2019, p. 42).

**Governance, social factors and economic pressure.** Lack of long-term funding, weak supporting policy and high community engagement costs all raise the total. The more fertile the land, the more it costs to take it out of production. See the article on [socioeconomic and policy barriers](/en/blog/socio-economic-and-policy-barriers-and-enabling-factors-for-assisted-natural-reg/).

Brancalion et al. (2019) sum up that restoration costs vary with labor prices, length of maintenance and degree of degradation. Holl and Aide (2011) advise that before choosing a restoration approach, you estimate the likely outcome of natural regeneration from the ecosystem's resilience, land-use history and surrounding landscape, then weigh it against your goals and resources. At a larger scale, identifying and modeling where ecological and economic conditions make natural regeneration viable is a major research priority (Chazdon & Guariguata, 2016).

**Table 3.** Cost drivers and the variables to measure in a baseline survey

| Factor | Cost group it raises | Variable to measure at baseline |
| --- | --- | --- |
| Degradation, weeds | establishment, maintenance | grass cover, soil compaction |
| Seed sources | establishment (enrichment planting) | distance to forest, regenerant density |
| Land-use history | establishment, maintenance | years farmed, time since abandonment |
| Fire, livestock | maintenance | burn scars, grazing signs |
| Governance, social | transaction, maintenance | land tenure status, level of consensus |
| Economic pressure | opportunity | net income from current land use |

## 5. Opportunity cost: the biggest item usually missing from the budget

Each party bears opportunity costs differently: smallholders lose net income from farmland and also jobs; landowners lose crop and livestock profits; businesses lose profits from construction or mining; local governments lose tax revenue and budget that could have gone to other programs (ANR Practitioner Training Program, 2026). Naidoo et al. (2006) argue that when planning brings the spatial distribution of costs together with biological benefits, a limited budget achieves substantially more.

Table 1 of Crouzeilles et al. (2020) shows how large this item can be. The first three scenarios include only land with at least a 50% probability of natural regeneration and an opportunity cost below US$1,289, 2,577 or 5,155/ha/yr; the maximum scenario includes all land with a regeneration probability above 0.5. Each scenario has a one-off saving relative to tree planting and a yearly opportunity cost. The code below converts both to per-hectare values and calculates how many years it takes for cumulative opportunity costs to equal the savings.

```python
import pandas as pd

# Table 1 of Crouzeilles et al. (2020), Atlantic Forest
sc = pd.DataFrame({
    "scenario": ["Low", "Medium", "High", "Maximum"],
    "area_mha": [0.89, 7.97, 15.7, 21.6],
    "savings_bn_usd": [3.7, 33.6, 65.6, 90.6],       # one-off
    "opp_cost_bn_usd_yr": [1.07, 16.4, 41.7, 49.1],  # per year
})
sc["savings_usd_ha"] = sc.savings_bn_usd * 1e9 / (sc.area_mha * 1e6)
sc["opp_usd_ha_yr"] = sc.opp_cost_bn_usd_yr * 1e9 / (sc.area_mha * 1e6)
sc["breakeven_yr"] = sc.savings_bn_usd / sc.opp_cost_bn_usd_yr   # undiscounted
print(sc.round(1).to_string(index=False))
```

Result: the savings come to about US$4,200/ha in all four scenarios, while opportunity costs are about US$1,200/ha/yr in the low scenario and US$2,100–2,700/ha/yr in the other three. Summed without discounting, opportunity costs equal the savings after about 3.5 years in the low scenario and after 1.6–2.0 years in the others.

![Implementation cost savings (one-off) and opportunity costs (per year) in four Atlantic Forest scenarios](/vault-assets/bv-lesson-9-assessing-the-costs-of-anr-3-en-970f409d.webp)

**Figure 3.** Implementation cost savings (one-off) and opportunity costs (per year) in four Atlantic Forest scenarios. The number above each pair of bars is the time for cumulative, undiscounted opportunity costs to equal the savings. Drawn from Table 1 of Crouzeilles et al. (2020).

Two caveats from the authors themselves belong next to these numbers. The opportunity costs they report are high-end estimates, because they leave out profits from sustainable forestry, forest products and payments for environmental services. And the shift from farming to sustainably managed forest can take 20 years or more, so livelihoods need support in the meantime (Crouzeilles et al., 2020). Even so, in agricultural landscapes opportunity costs can overtake ANR's savings within a few years.

That makes where you put ANR as important as how you do it. Molin et al. (2018) compared a cost-reduction scenario with prioritizing legally required riparian restoration in three Atlantic Forest landscapes. Counting both implementation and opportunity costs, the scenario saved the most (20.9%) in the mechanized agricultural landscape; counting implementation costs alone, the highest saving (38.4%) went to the most forested landscape, where regeneration potential was highest.

When high-opportunity-cost land cannot be avoided, there are four groups of compensation mechanisms: payments for ecosystem services (PES), carbon finance, land-tenure support, and ANR models that generate livelihoods, such as agroforestry, non-timber forest products or rotational grazing (ANR Practitioner Training Program, 2026); see the article on [integrating ANR with production](/en/blog/integrating-anr-with-crop-timber-or-livestock-production/). In Vietnam, the national payment for forest environmental services program (PFES, known locally as DVMTR) collected VND 16,746 billion between 2011 and 2020 (Trung tâm Bảo tồn Đa dạng Sinh học & Viện Chiến lược, Chính sách Tài nguyên và Môi trường, 2021). PFES only pays for areas that already meet the legal definition of forest (Quốc hội, 2017; Chính phủ, 2018), so during the first years of area closure the people holding the land bear the opportunity cost without this compensation.

## 6. Cheaper does not necessarily mean equivalent results

If ANR were cheaper and delivered the same results as planting, there would be nothing to debate. The evidence is more complicated. A meta-analysis of 133 tropical forest studies by Crouzeilles et al. (2017) found that restoration success under natural regeneration exceeded active restoration by 34–56% for biodiversity and 19–56% for vegetation structure, after controlling for forest cover, rainfall, time since restoration and past disturbance.

Reid et al. (2018) pointed out a positive site selection bias in meta-analyses like this one. Natural regeneration studies tend to be done where secondary forest already exists, while planting studies cover all sorts of conditions, including bare land that might never regenerate on its own, so the natural regeneration side starts with a near-guaranteed level of success. Paired experiments on the same sites reach a different conclusion: natural regeneration varies widely, and the two approaches complement each other. The claim that "ANR is x% cheaper with equivalent results" therefore has no general basis yet.

When the outcome is measured in carbon, the answer depends on location. Busch et al. (2024) estimated the abatement cost (US$/tCO2) of natural regeneration and plantations in 138 low- and middle-income countries, including implementation costs, opportunity costs and carbon stored in wood products. Natural regeneration was cheaper on 46% of suitable land and plantations on the other 54%; mainland Southeast Asia and the Philippines were among the places where plantations came out ahead. Choosing the cheaper option at each location gave a potential of 31.4 GtCO2 at under US$50/tCO2, 44% more than natural regeneration alone.

Kimball et al. (2015) proposed a more direct metric: outcome per dollar. Across 120 restoration methods, they calculated percent native plant cover per dollar and found that the method giving the highest cover was often not the one that restored the most area for the same budget. Cost reports should therefore come with an outcome indicator such as regenerants/ha, canopy cover or tons of CO2; measurement methods are covered in the article on [assessing outcomes and adaptive management](/en/blog/monitoring-anr-part-2-assessing-outcomes-and-adaptive-management/).

## 7. Recording costs by unit: a template for small projects

Usable cost data exist only if they are recorded from day one. The most important habit is to record unit costs and quantities, not just totals: the wage for one workday of grass pressing, the area treated per day, how many workdays on how many hectares. Four principles go with it (ANR Practitioner Training Program, 2026):

1. Keep implementation costs separate from opportunity costs, and direct costs (fencing, weeding) separate from program-level costs (monitoring, staff); mark each as fixed or variable.
2. Put a money value on volunteer or unpaid labor, because labor can be the largest cost in ANR.
3. Record plot characteristics (area, regenerant density, grass cover), the main source of cost variation.
4. Use a standard template so projects can be compared, for example the TEER framework (The Economics of Ecosystem Restoration) of Bodin et al. (2022).

FAO (2019, p. 42) offers a set of productivity benchmarks: ring weeding around regenerants covers about 1,000 m²/day; a team of three finishes grass pressing and ring weeding on 1 ha in 5 days; maintenance needs about half the establishment labor; in total, about 49 workdays/ha in the first year and 31 workdays/ha per year in years two and three (Friday et al., 1999, as cited in FAO, 2019).

**Table 4.** Activity-based cost log template (hypothetical data; four rows of the log used in the code below; wages in Vietnamese dong)

| Date | Plot | Activity | Group | Workers × days | Wage (VND/workday) | Ha | Plot notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Mar 3 | A | grass pressing | establishment, variable | 3 × 2 | 250,000 | 1.2 | cogon grass 80%, 900 regenerants/ha |
| Mar 5 | A | ring weeding | establishment, variable | 3 × 3 | 250,000 | 1.2 | |
| Mar 10 | A | firebreak | establishment, variable | 4 × 4 | 250,000 | 1.2 | materials VND 300,000 |
| Mar 12 | C | grass pressing | establishment, variable | 3 × 1 | 250,000 | 0.6 | 3,500 regenerants/ha |

From this log you can derive workdays/ha and VND/ha for each plot:

```python
import pandas as pd

# Hypothetical activity log for a 3-plot ANR project (illustrative numbers)
log = pd.DataFrame({
    "plot":       ["A", "A", "A", "B", "B", "C"],
    "activity":   ["grass pressing", "ring weeding", "firebreak",
                   "grass pressing", "ring weeding", "grass pressing"],
    "group":      ["establishment"] * 6,
    "workers":    [3, 3, 4, 3, 2, 3],
    "days":       [2, 3, 4, 3, 5, 1],
    "wage":       [250_000] * 6,            # VND per workday
    "ha_treated": [1.2, 1.2, 1.2, 1.5, 1.5, 0.6],
    "materials":  [0, 0, 300_000, 0, 0, 0],  # VND
})
log["workdays"] = log.workers * log.days
log["cost"] = log.workdays * log.wage + log.materials
log["workdays_ha"] = log.workdays / log.ha_treated

by_plot = log.groupby("plot").agg(workdays=("workdays", "sum"), cost=("cost", "sum"),
                                  ha=("ha_treated", "max"))
by_plot["workdays_ha"] = by_plot.workdays / by_plot.ha
by_plot["vnd_ha"] = by_plot.cost / by_plot.ha
print(log[["plot", "activity", "workdays", "workdays_ha"]].round(1).to_string(index=False))
print(by_plot.round({"workdays_ha": 1, "vnd_ha": 0}).to_string())
```

In the example, plot A takes 25.8 workdays/ha (about 6.7 million VND/ha) because it also needs a firebreak, while plot C takes only 5 workdays/ha (1.25 million VND/ha) because regeneration is dense and grass pressing is enough. Grass pressing on plot A alone takes 5 workdays/ha, in line with the 5–6 workdays/ha reported by FAO (2019). Put workdays/ha next to the baseline survey data and you can explain why one plot costs more than another.

<div class="callout callout-warning">
<p class="callout-title">Common mistakes when recording costs</p>

- Recording only totals per disbursement, without workdays or area.
- Leaving out the labor of volunteers or of staff paid from other budgets.
- Lumping enrichment planting into "ANR costs," so the figures can't be compared with Shono et al. (2020).
- Not recording the year and currency, so the figures can't be converted a few years later.

</div>

## 8. Conclusion

Asking "is ANR cheap?" is not enough. The question to ask is: what is the cost per unit of outcome, at this particular site, which items does it include, over what period and compared with which alternative. Each figure available today holds only within its own scope: US$257/ha is year one, US$344/ha is Brazil, 77% is a model. None of them includes opportunity costs.

For an upcoming project, three things are a good start: a baseline survey to find out which plots need enrichment planting, an estimate of the land's net income before closing it off, and a labor log following the template in section 7. Global data on ANR costs are still thin, and Vietnam has no published dataset specific to *khoanh nuôi xúc tiến tái sinh*, the country's official term for assisted regeneration through area closure. A small project that logs labor by plot and activity, along with regenerant density, can already help fill that gap. The next article sets these costs against benefits, discounts cash flows and calculates NPV: [valuing the benefits of ANR](/en/blog/assessing-the-benefits-of-anr-and-modeling-financial-flows-over-time/).

## References

ANR Practitioner Training Program. (2026). *Lesson 9: Assessing the costs of ANR* [Lecture slides; R. Soriaga, P. Durst, & R. Chazdon, contributors]. Learning for Nature. https://www.learningfornature.org/wp-content/uploads/2020/09/ERIP-ANR-Lesson-9-English.pdf

Bodin, B., Garavaglia, V., Pingault, N., Ding, H., Wilson, S., Meybeck, A., Gitz, V., d'Andrea, S., & Besacier, C. (2022). A standard framework for assessing the costs and benefits of restoration: Introducing The Economics of Ecosystem Restoration. *Restoration Ecology, 30*(3), e13515. https://doi.org/10.1111/rec.13515

Brancalion, P. H. S., Meli, P., Tymus, J. R. C., Lenti, F. E. B., Benini, R. M., Silva, A. P. M., Isernhagen, I., & Holl, K. D. (2019). What makes ecosystem restoration expensive? A systematic cost assessment of projects in Brazil. *Biological Conservation, 240*, 108274. https://doi.org/10.1016/j.biocon.2019.108274

Busch, J., Bukoski, J. J., Cook-Patton, S. C., Griscom, B., Kaczan, D., Potts, M. D., Yi, Y., & Vincent, J. R. (2024). Cost-effectiveness of natural forest regeneration and plantations for climate mitigation. *Nature Climate Change, 14*(9), 996–1002. https://doi.org/10.1038/s41558-024-02068-1

Chazdon, R. L., & Guariguata, M. R. (2016). Natural regeneration as a tool for large-scale forest restoration in the tropics: Prospects and challenges. *Biotropica, 48*(6), 716–730. https://doi.org/10.1111/btp.12381

Chính phủ. (2018). *Nghị định 156/2018/NĐ-CP quy định chi tiết thi hành một số điều của Luật Lâm nghiệp* [Decree 156/2018/ND-CP detailing the implementation of the Law on Forestry] (November 16, 2018). https://vnuf.edu.vn/wp-content/uploads/documents/10180/11263474/11263476_Nghi%20dinh_156-2018-N%C4%90-CP..pdf

Coggan, A., Whitten, S. M., & Bennett, J. (2010). Influences of transaction costs in environmental policy. *Ecological Economics, 69*(9), 1777–1784. https://doi.org/10.1016/j.ecolecon.2010.04.015

Crouzeilles, R., Beyer, H. L., Monteiro, L. M., Feltran-Barbieri, R., Pessôa, A. C. M., Barros, F. S. M., Lindenmayer, D. B., Lino, E. D. S. M., Grelle, C. E. V., Chazdon, R. L., Matsumoto, M., Rosa, M., Latawiec, A. E., & Strassburg, B. B. N. (2020). Achieving cost-effective landscape-scale forest restoration through targeted natural regeneration. *Conservation Letters, 13*(3), e12709. https://doi.org/10.1111/conl.12709

Crouzeilles, R., Ferreira, M. S., Chazdon, R. L., Lindenmayer, D. B., Sansevero, J. B. B., Monteiro, L., Iribarrem, A., Latawiec, A. E., & Strassburg, B. B. N. (2017). Ecological restoration success is higher for natural regeneration than for active restoration in tropical forests. *Science Advances, 3*(11), e1701345. https://doi.org/10.1126/sciadv.1701345

FAO. (2019). *Restoring forest landscapes through assisted natural regeneration (ANR): A practical manual*. Food and Agriculture Organization of the United Nations. https://www.fao.org/3/ca4191en/ca4191en.pdf

Holl, K. D., & Aide, T. M. (2011). When and where to actively restore ecosystems? *Forest Ecology and Management, 261*(10), 1558–1563. https://doi.org/10.1016/j.foreco.2010.07.004

Kimball, S., Lulow, M., Sorenson, Q., Balazs, K., Fang, Y.-C., Davis, S. J., O'Connell, M., & Huxman, T. E. (2015). Cost-effective ecological restoration. *Restoration Ecology, 23*(6), 800–810. https://doi.org/10.1111/rec.12261

Molin, P. G., Chazdon, R., Frosini de Barros Ferraz, S., & Brancalion, P. H. S. (2018). A landscape approach for cost-effective large-scale forest restoration. *Journal of Applied Ecology, 55*(6), 2767–2778. https://doi.org/10.1111/1365-2664.13263

Naidoo, R., Balmford, A., Ferraro, P. J., Polasky, S., Ricketts, T. H., & Rouget, M. (2006). Integrating economic costs into conservation planning. *Trends in Ecology & Evolution, 21*(12), 681–687. https://doi.org/10.1016/j.tree.2006.10.003

National Park Service. (n.d.). *Hole-in-the-Donut restoration* [Fact sheet]. South Florida Natural Resources Center, Everglades National Park. https://training.ifas.ufl.edu/WaterQuality2011/106_PR_Serra/Hole_in_the_Donut_Fact_Sheet.pdf

Pacheco, P., Beatty, C., & Patel, J. (2024). An economic view on the costs and benefits of forest restoration. In P. Katila, C. J. Pierce Colfer, W. de Jong, G. Galloway, P. Pacheco, & G. Winkel (Eds.), *Restoring forests and trees for sustainable development* (pp. 238–260). Oxford University Press. https://doi.org/10.1093/9780197683958.003.0009

Quốc hội. (2017). *Luật Lâm nghiệp số 16/2017/QH14* [Law on Forestry No. 16/2017/QH14] (passed November 15, 2017; effective January 1, 2019). https://vnuf.edu.vn/wp-content/uploads/documents/10180/6215612/6215614_Luat%20Lam%20nghiep_16-2017-QH14..pdf

Reid, J. L., Fagan, M. E., & Zahawi, R. A. (2018). Positive site selection bias in meta-analyses comparing natural regeneration to active forest restoration. *Science Advances, 4*(5), eaas9143. https://doi.org/10.1126/sciadv.aas9143

Shono, K., Cadaweng, E. A., & Durst, P. B. (2007). Application of assisted natural regeneration to restore degraded tropical forestlands. *Restoration Ecology, 15*(4), 620–626. https://doi.org/10.1111/j.1526-100X.2007.00274.x

Shono, K., Chazdon, R., Bodin, B., Wilson, S., & Durst, P. (2020). Assisted natural regeneration: Harnessing nature for restoration. *Unasylva, 71*(252), 71–81. https://doi.org/10.4060/cb1600en

Trung tâm Bảo tồn Đa dạng Sinh học & Viện Chiến lược, Chính sách Tài nguyên và Môi trường. (2021). *Báo cáo đánh giá hệ sinh thái quốc gia* [National ecosystem assessment report] (BES-Net initiative). Hà Nội. https://files.ipbes.net/ipbes-web-prod-public-files/webform/impact_tracking_database/62518/202244%20Vietnams%20National%20Ecosystem%20Assessment.pdf

Vũ Quang Nam, & Đào Ngọc Chương. (2017). Một số đặc điểm tái sinh tự nhiên của các trạng thái thảm thực vật ở khu vực gò đồi huyện Yên Mô, tỉnh Ninh Bình [Natural regeneration characteristics of vegetation states in the hill area of Yên Mô district, Ninh Bình province]. *Tạp chí Khoa học và Công nghệ Lâm nghiệp*, (3), 36–45. https://journal.vnuf.edu.vn/vi/article/download/1072/975/1948
