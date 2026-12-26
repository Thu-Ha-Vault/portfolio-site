---
title: >-
  Monitoring ANR: baselines, control sites and reference ecosystems for proving
  impact
type: article
tags:
  - article
  - biology
  - natural-regeneration
  - study-design
  - ecological-monitoring
section: Sinh học
folder: >-
  Sinh học / Assisted Natural Regeneration Practitioner Training Course 2026 /
  Week 7 Monitoring and assessment of ANR
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Sinh học/BV - Lesson 13 Monitoring ANR,
  part 1 -  Establishing baseline, control and reference sites and data
  management (EN).md
url: >-
  /en/blog/monitoring-anr-part-1-establishing-baseline-control-and-reference-sites-and-data/
topic: biology
updated: '2026-12-26'
date: '2026-12-26'
status: draft
lang: en
translationUrl: >-
  /blog/monitoring-anr-part-1-establishing-baseline-control-and-reference-sites-and-data/
translationTitle: >-
  Giám sát ANR: baseline, ô đối chứng và hệ sinh thái tham chiếu để chứng minh
  tác động
description: >-
  Designing monitoring for assisted natural regeneration (ANR): baselines,
  control sites, BACI, pseudoreplication, reference ecosystems and data QA/QC,
  with code.
isIndex: false
---
To show that a forest grew back because of assisted natural regeneration (ANR), and not because of a wet year or ordinary succession, a monitoring plan needs three comparisons: against the **baseline** (before the work), against a **control site** (no intervention) and against a **reference ecosystem** (the target). In the field, the strongest design you can realistically run is BACI (Before–After–Control–Impact) with several control sites. In simulations by Christie et al. (2019), BACI gave estimates 3.8–5.6 times more accurate than a control–impact comparison alone, and 2.9–4.1 times more accurate than a before–after comparison alone. The sections below are for students and project staff who have to write the monitoring methods for a proposal: choosing a baseline, placing control plots, avoiding pseudoreplication, building a reference model and managing the data, with Python code that runs.

<div class="callout callout-note">
<p class="callout-title">Quick summary</p>

- The **baseline** tells you "before," the **control** tells you "what if we had done nothing," and the **reference** tells you "where we are heading." Drop one and the matching question goes unanswered.
- **BACI with multiple controls, measured over several years**, is the strongest feasible design; a bigger sample cannot rescue a biased design (Christie et al., 2019).
- **The replicate is the site, not the plot**: 40 plots in one pair of sites is still n = 1 per group (Hurlbert, 1984).
- **Data**: permanent plots with coordinates, a standardized protocol, calibrated field teams, partial remeasurement, metadata.

</div>

## 1. Three questions, three comparisons

A project in the Philippines shows why "the forest came back" is not yet evidence. Oluwajuwon et al. (2026) set up 50 plots of 0.05 ha in Bohol (20 plots) and Zambales (30 plots), split equally between ANR areas (weeding and firebreaks since 2017) and natural regeneration areas with the same history but no intervention. After seven years, the effect of ANR on diversity, structure and biomass depended strongly on the site. In Bohol it was clear; in Zambales it was weak or inconsistent. Without control plots, both places could easily have been reported as successes, because trees came back everywhere.

That is why ANR monitoring needs three comparisons (Figure 1). The **baseline** is the condition of the restoration site just before the intervention; without it you cannot assess site-level trends or attribute change to the intervention (Oluwajuwon & Giles, 2026). A **control site** sits inside or near the project, receives no intervention, and is used to estimate what would have happened if nothing had been done. A **reference ecosystem** is a little-degraded area used to build a model of the target (Gann et al., 2019).

```mermaid
flowchart TB
    Q["Does ANR have an effect,<br/>and how far from the target?"] --> B["Before vs. after<br/>against the baseline"]
    Q --> C["With vs. without<br/>against the control site"]
    Q --> R["Against the target<br/>reference ecosystem"]
    B --> B1["Removes initial<br/>differences"]
    C --> C1["Removes shared change<br/>over time"]
    R --> R1["Measures recovery<br/>against goals"]
```

*Figure 1. The three questions of ANR monitoring and the matching comparisons (drawn after Oluwajuwon & Giles, 2026).*

The three comparisons cannot stand in for one another. An ANR site can double its tree density relative to the baseline and still do no better than the control; in that case, natural regeneration did the job on its own. The reverse also happens: an ANR site can far outpace its control and still be a long way from the reference forest.

Missing controls also cause bias at the level of synthesis. Meta-analyses comparing natural regeneration with tree planting carry a positive **site selection bias**, because natural regeneration tends to be studied where secondary forest was already present (Reid et al., 2018). The ANR cases described earlier in terms of outcomes (→ [ANR cases without enrichment planting](/en/blog/case-studies-of-anr-part-1-without-enrichment-planting/)) are revisited here in terms of design.

## 2. A causal inference framework for field practitioners

The effect of ANR at a site is the difference between what happens with ANR and what *would have* happened at that same site without it. The second term is the **counterfactual**, which can never be observed, so it has to be estimated from another group or another point in time (→ Causal inference: counterfactuals and confounding). Each design is one way of estimating it, with its own source of bias (Table 1).

**Table 1.** Three main sources of bias and the designs that address them

| Source of bias | Example in ANR | Design that addresses it |
| --- | --- | --- |
| Initial differences | The ANR site has more living stumps to begin with | Baseline; compare change rather than final values |
| Shared change over time | A wet year, ordinary succession | A control measured at the same time |
| Self-selection of sites | The project picks land near forest, where success is easy | Record selection criteria, use several controls, randomize where possible (Reid et al., 2018) |

Clinical trials named these ideas long ago. A **parallel control** is a separate group. It has to resemble the treatment group from the start, so that the result cannot be put down to initial differences. A **self-control** uses the subjects themselves before treatment as the comparison, and a meaningful change after treatment is still not enough to credit the treatment (Indrayan, n.d.). In ANR, a paired control corresponds to a parallel control, comparing the baseline with later surveys corresponds to a self-control, and BACI combines the two.

The big difference is that ANR sites are almost never chosen by lottery. They are picked because land is available, the landowner agrees and a source of regeneration is already there. ANR monitoring is therefore usually a **quasi-experiment**, and it has to make up for the lack of randomization with a baseline, simultaneous controls and many replicate sites (→ [Statistics and regression](/en/blog/statistic-and-regression/)).

## 3. Baselines: direct, retrospective and proxy

A baseline covers both ecological and social attributes; a baseline inventory is used to set goals, build the reference model and choose treatments (Gann et al., 2019; Oluwajuwon & Giles, 2026). Baseline monitoring collects reference-point data for measuring change after restoration (Nelson et al., 2024). The guiding principles are to measure multiple ecological and social indicators that match the project goals and the set to be measured later, to collect pilot data to set sample size, and to sample both the future ANR areas and the future control areas (Oluwajuwon & Giles, 2026).

There are three ways to get a baseline, in decreasing order of reliability (Oluwajuwon & Giles, 2026):

1. **Direct** (primary): measured on site, quantitatively and systematically, before the intervention. The most accurate option, and the one every project should aim for.
2. **Retrospective** (reconstructed): rebuilt after the work has started, from satellite images, aerial photos, records and local knowledge. Less accurate and potentially biased, but usable for projects already under way.
3. **Proxy**: a nearby area under similar disturbance, which has to match soil, climate, land-use history and degree of degradation.

A project that started without measuring anything still has the retrospective option. At Numinbah, Australia, the baselines of all sites were reconstructed from historical aerial photographs, vegetation maps and restoration records (Oluwajuwon & Giles, 2026, describing the study by Uebel et al., 2017; see section 9). The price is resolution. Aerial photos show canopy cover, but they cannot count seedlings or identify species. So a retrospective baseline suits landscape-level indicators such as NDVI (section 5) better than species-composition indicators. The same logic applies to Vietnam's *khoanh nuôi xúc tiến tái sinh*, a state-supported practice of protecting and assisting regeneration on enclosed forest plots that is close to ANR (→ [What ANR is](/en/blog/introduction-to-anr/)), when a plot has satellite images and records going back several years. With a proxy baseline, a proxy area on a different soil, or one burned more often, brings the "initial differences" bias right back.

Two common mistakes: changing the indicator set between the baseline and later surveys, and measuring the baseline in a different season from the monitoring rounds. Measure at the same time each year, for example at the end of the growing season, at the baseline, 6–12 months, 1–3 years and 5 or more years after the intervention (Oluwajuwon & Giles, 2026).

## 4. Control sites: where, how similar, how far

Control sites let you quantify the rate of recovery against unassisted regeneration, calculate cost-effectiveness and avoid overstating results (Oluwajuwon & Giles, 2026; → [the costs of ANR](/en/blog/assessing-the-costs-of-anr/)). A good control site resembles the ANR site ecologically and socioeconomically at baseline, lies outside the influence of the intervention, yet is close enough to experience the same natural variation, such as weather (Stewart-Oaten et al., 1986).

### Distance: a suggestion, not a standard

There is no "perfect" control distance. For a small site that is uniform in soil, topography and disturbance history, 50–100 m may be ideal; in a large or heterogeneous landscape, 100–500 m may be needed to keep sites similar while avoiding **spillover** (Oluwajuwon & Giles, 2026). This is practical guidance; no peer-reviewed source sets a general threshold.

Spillover travels by several routes: seeds dispersing across, livestock fenced out of the ANR site crowding into the control, fire or weeds crossing the boundary. Seeds make the control look better and hide part of the effect, while displaced livestock make the control worse and inflate the effect (Figure 2).

![An ANR site with a buffer zone where no plots are placed, one near control and one far control](/vault-assets/bv-lesson-13-monitoring-anr-part-1-establis-2-en-b52ef4a8.webp)

*Figure 2. An ANR site with a buffer zone where no plots are placed, one near control and one far control; red arrows are possible spillover routes (schematic, no real data).*

Three common mistakes are a control on a different soil type or with a different land-use history, a control placed so close that it is affected, and losing controls over time when land use changes (Oluwajuwon & Giles, 2026). The last risk shrinks if you have a written agreement with the landowner and select a few spare controls. Put together, choosing controls takes four steps:

1. List the variables that could make the ANR site different from the start: soil, slope, aspect, distance to forest, fire and grazing history.
2. Mark out candidates outside the buffer zone, within the same landscape unit, and measure their baseline with the same protocol and in the same season as the ANR site.
3. Keep the candidates most similar to the ANR site; if there are more than you need, pick at random.
4. Record why each candidate was kept or dropped in the metadata.

The most suitable control is unassisted natural regeneration. In tropical dry forest in Mexico, Méndez-Toribio et al. (2019) laid out six 25 m² blocks on each abandoned pasture (3 pastures): three blocks had climbers removed and the soil plowed, three were left alone, and all were measured before and after the intervention.

Several controls are better than one. A bird study at grazing exclusions in Burkina Faso used two kinds of control, "woody" (tree cover similar to the fenced sites) and "open" (more open habitat), with passive acoustic recording across the dry and wet seasons (Quintas et al., 2025; Oluwajuwon & Giles, 2026). Underwood (1994) argued that a single control can fluctuate for reasons of its own. He proposed an asymmetric design with one impact site and many control sites. You can then estimate the natural variation among sites and ask whether the ANR site falls outside that range.

## 5. Paired controls and BACI

### 5.1. Paired controls

In a paired control design, each ANR plot is matched with a nearby control plot. In Burkina Faso, Marcacci et al. (2025) studied 27 farmer-managed grazing exclusions of 3 ha each, chosen along a gradient of 6–18 years since fencing (Oluwajuwon & Giles, 2026). Each site had one circular plot with a 50 m radius, paired with a control plot of the same size directly to the north. Every tree with a diameter at breast height (DBH) of 5 cm or more was identified; diversity was computed with Hill numbers and analyzed with generalized linear mixed-effects models (GLMM) and PERMANOVA (Oluwajuwon & Giles, 2026). Fenced sites had 121 % higher tree species richness, 360 % higher density and a different species composition, and the differences grew over time (Marcacci et al., 2025). In the Philippines, measuring remnant trees, distance to forest fragments, soil and aspect helped explain why the effect differed between the two regions (Oluwajuwon et al., 2026).

If every control plot sits in the same direction, a directional gradient (slope, a livestock trail) can get mixed into the effect; drawing lots for the direction is a cheap way to get interspersion, which Hurlbert (1984) treats as a condition of good design. The biggest weakness of a paired control is still the missing "before" measurement. If the fenced site was chosen because its soil was better, it will differ from the plot next door even if the fence does nothing at all.

### 5.2. BACI

BACI measures both the ANR site and the control site before and after the intervention:

$$\text{BACI} = (\bar{y}_{\text{ANR, after}} - \bar{y}_{\text{ANR, before}}) - (\bar{y}_{\text{control, after}} - \bar{y}_{\text{control, before}})$$

In a statistical model, that is the Period × Treatment interaction term, the same logic as difference-in-differences in econometrics (Figure 3); Stewart-Oaten et al. (1986) was one of the first papers to discuss repeated sampling over time for a pair of impact and control sites.

![Interaction plot of a BACI design on simulated data (6 ANR sites, 6 control sites)](/vault-assets/bv-lesson-13-monitoring-anr-part-1-establis-3-en-46144d78.webp)

*Figure 3. Interaction plot of a BACI design on simulated data (6 ANR sites, 6 control sites). The dotted line is the ANR trajectory if it had changed only as much as the controls.*

In the Figure 3 simulation, natural regeneration raises every site by about 8 stems/100 m² over 5 years, and ANR adds another 6. The ANR sites rise from 11.8 to 26.0, so a before–after comparison reports an effect of 14.2, nearly twice the true value, because it lumps in the trees that came up on their own. Subtracting the rise at the controls (10.2 to 19.9), BACI estimates 4.5. Comparing after values only (6.1) happens to land closer to the true value this time, but that is luck. The simulated ANR sites start 1 stem/100 m² higher than the controls, so over many repetitions the after-only comparison gives about 7, while BACI gives exactly 6. The 4.5 is off only because of random noise with 6 sites per group.

Comparing accuracy takes thousands of repetitions, which is what Christie et al. (2019) did (Table 2). They also found that a larger sample makes BACI more accurate. For simple designs, it only makes the biased estimates cluster more tightly. A moderate increase in replicate sites in both groups helps more than a large increase in one group.

**Table 2.** Comparison of monitoring designs (accuracy from Christie et al., 2019)

| Design | Requires | Controls for | Relative to BACI |
| --- | --- | --- | --- |
| After-only | post-intervention survey | nothing | 6.8–10.8 times less accurate |
| Before–After | baseline | initial differences | 2.9–4.1 times less accurate |
| Control–Impact | control | change over time | 3.8–5.6 times less accurate |
| Randomized Control–Impact (RCT) | control, sites assigned by lottery | change over time, self-selection | 1.1–1.5 times less accurate |
| BACI | baseline + control | initial differences, change over time | reference point |

BACI has its limits too. In a 9-year BACI experiment by Smokorowski and Randall (2017), BACI detected an impact that Before–After and Control–Impact missed, but the conclusion shifted with the number of years and which post-impact years went into the analysis. Wauchope et al. (2021) showed that comparing before and after means can miss cases where the intervention changes a trend. For ANR, that means several post-intervention surveys on the schedule in section 3.

In Senegal, Meroni et al. (2017) built a BACI design from NDVI derived from MODIS (250 m) and Landsat (30 m), with multiple controls chosen at random from pixels whose cover matched the intervention site before the work began. Of 15 interventions, only about a third improved significantly, which agreed with an independent field assessment.

The code below computes BACI on a small table, with the site as the unit of analysis. This is a separate dataset (3 + 3 sites), not the data behind Figure 3.

```python
import io
import pandas as pd
from scipy import stats

# Illustrative (simulated) data: mean density of regenerating trees per site, stems/100 m²
csv = """site,treatment,period,density
A1,ANR,before,12.1
A1,ANR,after,27.4
A2,ANR,before,10.8
A2,ANR,after,24.9
A3,ANR,before,13.0
A3,ANR,after,26.2
C1,control,before,11.5
C1,control,after,20.3
C2,control,before,9.9
C2,control,after,18.1
C3,control,before,12.4
C3,control,after,21.0
"""
df = pd.read_csv(io.StringIO(csv))

# 1) 2 × 2 table of means: Period × Treatment
print(df.pivot_table(index="treatment", columns="period", values="density").round(2))

# 2) Before → after change at each site (the unit of analysis is the SITE, not the plot)
wide = df.pivot(index=["site", "treatment"], columns="period", values="density").reset_index()
wide["change"] = wide["after"] - wide["before"]
anr = wide.loc[wide.treatment == "ANR", "change"]
ctl = wide.loc[wide.treatment == "control", "change"]

# 3) BACI estimate = (change at ANR sites) − (change at control sites)
baci = anr.mean() - ctl.mean()
t = stats.ttest_ind(anr, ctl)          # compares change between the two groups of sites, n = 3 each
print(f"BACI = {baci:.2f} stems/100 m²; t = {t.statistic:.2f}, p = {t.pvalue:.4f}")
```

Result: BACI = 5.67 stems/100 m² (t = 8.95; p = 0.0009). The test uses 3 change values per group, that is, the number of sites, not the number of plots or trees (section 6).

## 6. Pseudoreplication and sampling at the right unit

Hurlbert (1984) defined **pseudoreplication** as using inferential statistics to test for treatment effects when treatments are not replicated (even if samples are) or when replicates are not independent. He reviewed 176 experimental studies and found the error in 27 % of them, or 48 % of the studies that used inferential statistics. In ANR, the textbook case is one ANR site and one control site with 20 plots each. You have 40 plots, but each treatment has only one replicate. The difference between the two sites may come from location rather than from ANR (Figure 4).

![Left: 40 plots in one pair of sites (true n = 1 per group)](/vault-assets/bv-lesson-13-monitoring-anr-part-1-establis-4-en-96bb90bd.webp)

*Figure 4. Left: 40 plots in one pair of sites (true n = 1 per group). Right: 10 site pairs with 4 plots per site (true n = 10 pairs).*

The usual sampling schemes are random (reduces bias from surveyors picking their own spots), systematic (easy to relocate), stratified (heterogeneous landscapes) and nested, for example trees in 20 × 20 m plots with saplings and seedlings in 5 × 5 m subplots (Oluwajuwon & Giles, 2026; → [sampling methods](/en/blog/phuong-phap-lay-mau/)). These schemes make estimates precise *within* a site; generalizing the effect of ANR requires many replicate sites.

The simulation below shows what happens. Regenerating tree density per plot equals 20 stems/plot plus random effects for the pair (SD 3), the site (SD 2.5) and the plot (SD 5). **ANR has no true effect.** Repeat 5,000 times, then count the share of runs with p < 0.05.

```python
import numpy as np
from scipy import stats

rng = np.random.default_rng(2026)
N_SIM = 5000
MU, SD_PAIR, SD_SITE, SD_PLOT = 20.0, 3.0, 2.5, 5.0   # regenerating tree density / plot

def simulate(n_pairs, plots_per_site):
    """Array (n_pairs, 2, plots): [:,0] = ANR, [:,1] = control; true ANR effect = 0."""
    pair = rng.normal(0, SD_PAIR, (n_pairs, 1, 1))
    site = rng.normal(0, SD_SITE, (n_pairs, 2, 1))
    plot = rng.normal(0, SD_PLOT, (n_pairs, 2, plots_per_site))
    return MU + pair + site + plot

fp = {"A: 1 site pair, t-test on 40 plots": 0,
      "B1: 10 site pairs, t-test on 80 plots": 0,
      "B2: 10 site pairs, paired t-test on site means": 0}
for _ in range(N_SIM):
    a = simulate(1, 20)
    fp["A: 1 site pair, t-test on 40 plots"] += stats.ttest_ind(a[0, 0], a[0, 1]).pvalue < 0.05
    b = simulate(10, 4)
    fp["B1: 10 site pairs, t-test on 80 plots"] += stats.ttest_ind(b[:, 0].ravel(), b[:, 1].ravel()).pvalue < 0.05
    m = b.mean(axis=2)
    fp["B2: 10 site pairs, paired t-test on site means"] += stats.ttest_rel(m[:, 0], m[:, 1]).pvalue < 0.05

for k, v in fp.items():
    p = v / N_SIM
    se = (p * (1 - p) / N_SIM) ** 0.5
    print(f"{k}: {p:.3f} (±{1.96*se:.3f})")
```

The false-positive rate is 42.0 % with one site pair and a t-test on 40 plots, 7.5 % with 10 site pairs but the 80 plots still treated as independent, and 4.5 % when the analysis uses the correct unit (Figure 5).

![False-positive rates in 5,000 simulations with no true ANR effect](/vault-assets/bv-lesson-13-monitoring-anr-part-1-establis-5-en-f6813b25.webp)

*Figure 5. False-positive rates in 5,000 simulations with no true ANR effect.*

<div class="callout callout-warning">
<p class="callout-title">This is a simulation</p>

The rates depend on the standard deviations chosen and only illustrate the statistical mechanism; they are not field results.

</div>

Design A fails badly because two sites always differ by location, and a t-test on 40 plots reads that difference as the effect of ANR. Adding plots only makes the wrong conclusion look more certain. B1 still exceeds the 5 % level because it treats plots within a site as independent. Only B2, which analyzes site means and keeps the pair structure, holds the Type I error rate where it should be. Mixed-effects models with random effects for site or pair, plots nested within sites and repeated measures over time are the more general approach (Bolker et al., 2009).

On sample size, collect pilot data to decide how many plots you need; split a highly variable site into smaller units by their own attributes and take a separate baseline for each (Oluwajuwon & Giles, 2026). Pilot data also tell you how variation among sites compares with variation among plots. If sites differ a lot, adding sites pays off more than adding plots. If you can only afford one pair of sites, report it as a descriptive case study and do not attach a p-value to "the effect of ANR."

## 7. Reference ecosystems, reference models and chronosequences

A control tells you how much ANR contributed, not how far the forest has recovered. A reference site is a real place used to build a **reference model**; it is better to use several reference sites combined with other information (Gann et al., 2019). Reference sites should match in vegetation type, soil, topography and hydrology, have little recent disturbance and lie in the same landscape unit (Oluwajuwon & Giles, 2026).

A reference model describes six attributes: absence of threats, physical conditions, species composition, structural diversity, ecosystem function and external exchanges (Gann et al., 2019). When no primary forest remains near the project, the model is built from several similar but less degraded sites, supplemented with historical records and local knowledge.

In Uganda, Ssekuubwa et al. (2023) measured trees in 63 plots of 2,000 m² in a secondary forest restored through ANR (16–22 years old) and in five plots in an old-growth forest, in 2011, 2014 and 2017. After 16–22 years, the secondary forest had not reached old-growth values for most functional attributes or for aboveground biomass. A reference does not prove that ANR works. It shows how far the forest still is from the target. That said, five plots in a single old-growth forest is a small sample for describing "the target"; the more reference sites, the better.

For rehabilitation and FMNR, the aim is to improve certain attributes rather than restore the full ecosystem, so a paired control or BACI may be enough; a natural reference model is still worth having to represent optimal conditions for biodiversity (Oluwajuwon & Giles, 2026; → [FMNR](/en/blog/integrating-anr-with-crop-timber-or-livestock-production/)).

### How far a chronosequence can take you

A chronosequence (space-for-time substitution) compares sites of different restoration ages at a single point in time. Johnson and Miyanishi (2008) report that in several classic studies, successional sequences inferred from chronosequences were refuted when checked against long-term permanent plots, pollen records and stand reconstructions. Walker et al. (2010) argue that chronosequences are appropriate only when there is evidence that the sites follow the same trajectory: they suit convergent succession with few species and little disturbance, and they suit species-rich, heavily disturbed systems poorly. Species richness, cover and structure are easier to study with chronosequences than species composition.

Species-rich, frequently disturbed tropical forests fall squarely into the difficult case. There, chronosequences are good for generating hypotheses, while testing them takes permanent plots measured repeatedly. If you use a chronosequence as a control, record the history of each site: the sites treated first may simply have been the easiest ones.

**Table 3.** Controls, references and chronosequences

| | Answers the question | Requires | Main bias |
| --- | --- | --- | --- |
| Control site | How much did ANR contribute? | A site similar to the ANR site at baseline, measured at the same time | Initial differences, spillover, loss of controls |
| Reference site | How far from the target? | A little-degraded site in the same landscape | No intact site left; one site is not representative |
| Chronosequence | What is the recovery trajectory over time? | Many sites of different ages | Sites do not share a trajectory |

## 8. Data management and QA/QC

However good the design, it loses its value if no one can find the plots in year five, or if a new field team measures DBH at a different height. Data quality assurance runs through six stages: planning, preparation, data collection, data management, analysis and reporting, and adaptive monitoring (Oluwajuwon & Giles, 2026). In practice: choose the design and level of replication at the planning stage; standardize the protocol and plot design; train and calibrate field teams against each other; mark and georeference permanent plots at every site type; remeasure a subset of plots, double-check data entry and record metadata.

A data table should follow a simple layout: one record per row, one field per column, a first row of variable names with units, treatment and control groups coded 1 and 0, and numbers entered as numbers (Indrayan, n.d.). For ANR, add site ID, pair ID, plot ID, site type, survey round, date, coordinates and observer (→ [metadata and data reliability](/en/blog/prepare-data-for-exploration/)). Long-term data should follow the FAIR principles (Wilkinson et al., 2016) and have a data management plan from the start of the project (Michener, 2015); the monitoring protocol of Brazil's Atlantic Forest Restoration Pact is an example of a standardized indicator set shared across many projects (Viani et al., 2017).

Part of QA/QC can be automated at data entry. The code below finds common errors in a five-row sample table.

```python
import io
import pandas as pd

# Sample monitoring table (each row = one tree measured in one plot on one survey round); illustrative data
csv = """plot_id,site_id,pair_id,site_type,visit,date,lat,lon,observer,species,dbh_cm,height_m,remeasure
A1-01,A1,P1,ANR,0,2026-11-20,11.7012,108.4521,NTH,Macaranga denticulata,6.2,5.5,0
A1-01,A1,P1,ANR,0,2026-11-20,11.7012,108.4521,NTH,Mallotus paniculatus,5.0,4.8,0
C1-01,C1,P1,control,0,2026-11-21,11.7031,108.4555,LVA,Macaranga denticulata,52,6.0,0
C1-01,C1,P1,control,0,2026-11-21,,108.4555,LVA,Mallotus paniculatus,4.1,3.9,0
R1-01,R1,,reference,0,2026-05-02,11.7102,108.4610,NTH,Castanopsis indica,35.5,18.0,0
"""
df = pd.read_csv(io.StringIO(csv), parse_dates=["date"])

checks = {
    "missing coordinates": df[["lat", "lon"]].isna().any(axis=1),
    "dbh below 5 cm threshold": df["dbh_cm"] < 5,
    "dbh implausible for height (> 5 cm per m)": df["dbh_cm"] / df["height_m"] > 5,
    "site_type not in code list": ~df["site_type"].isin(["ANR", "control", "reference"]),
    # reference sites are not paired, so pair_id is left blank; check only ANR and control plots
    "ANR/control plot missing pair_id": df["site_type"].isin(["ANR", "control"]) & df["pair_id"].isna(),
}
for name, mask in checks.items():
    if mask.any():
        print(f"[{name}] rows:", list(df.index[mask]))

# Measurements in the same survey round (visit) should fall in the same season: flag if they span > 60 days
span = df.groupby("visit")["date"].agg(lambda d: (d.max() - d.min()).days)
print("Days spanned by each survey round:", span.to_dict())
```

On the sample table, the code flags row index 3 (pandas counts from 0) for missing coordinates and a DBH of 4.1 cm below the threshold, row index 2 for a DBH of 52 cm on a tree 6 m tall (most likely 5.2 cm with a misplaced decimal point), and a baseline round that spans 203 days because the reference site was measured in May instead of November. The thresholds here are only examples; each project sets its own by species and survey schedule. The code only flags, it does not fix. The observer checks the field sheet before correcting anything, and logs the change.

## 9. The Numinbah case: a design with multiple controls

Uebel et al. (2017) compared three site types at Numinbah (Queensland, Australia): grazed only (control), grazing removed, and grazing removed plus herbicide treatment of exotic grasses (ANR), with 5 replicate sites per type, each no more than 120 m from remnant forest. Tree and shrub cover was measured in 3 plots of 10 × 10 m along a 50 m transect, regenerating stems were counted in a 2.5 m strip on each side of the transect, and surveys were repeated over 2005–2013 (Oluwajuwon & Giles, 2026). The study compared recovery up to 10 years after grazing ended, with or without 4–6 years of ANR. ANR sites had three times the canopy cover, four times the richness of native trees and shrubs, and more than 40 times the density of native stems compared with unassisted sites; removing grazing alone was not enough, and several barriers had to be removed at once (Uebel et al., 2017).

Two levels of control separate the effect of each barrier. If you compare ANR only with grazed sites, you cannot tell whether the improvement came from fencing out livestock or from killing the grass. Five replicate sites per type allow generalization at the site level, and the 120 m limit to remnant forest keeps seed sources comparable across site types.

## 10. Conclusion and design checklist

Before you lay out the first plot, answer these ten questions:

1. Is there a direct baseline? If not, what sources will a retrospective baseline rely on?
2. Does the baseline indicator set match the set to be measured after the intervention and at the reference site?
3. Does the control site resemble the ANR site at baseline?
4. Is the control outside the spillover routes (seeds, livestock, fire, weeds)?
5. How many independent replicate sites does each group have, and is that number based on pilot data?
6. Is there more than one control, and is there a backup control?
7. What dates are on the survey schedule, and are all sites measured in the same season?
8. Is the unit of analysis the site, the pair or the plot, and does the statistical model reflect that?
9. Which sites and sources is the reference model built from?
10. Who holds the data and metadata, and could a successor find the plots again?

The sources above meet on one point: a weak design cannot be fixed by good analysis. With simple designs, a larger sample only tightens biased estimates (Christie et al., 2019), and 40 plots in one pair of sites is still a single replicate (Hurlbert, 1984). The next part of the series covers what to measure and how to use the results for adaptive management (→ [assessing outcomes and adaptive management](/en/blog/monitoring-anr-part-2-assessing-outcomes-and-adaptive-management/)).

## References

Bolker, B. M., Brooks, M. E., Clark, C. J., Geange, S. W., Poulsen, J. R., Stevens, M. H. H., & White, J.-S. S. (2009). Generalized linear mixed models: A practical guide for ecology and evolution. *Trends in Ecology & Evolution, 24*(3), 127–135. https://doi.org/10.1016/j.tree.2008.10.008

Christie, A. P., Amano, T., Martin, P. A., Shackelford, G. E., Simmons, B. I., & Sutherland, W. J. (2019). Simple study designs in ecology produce inaccurate estimates of biodiversity responses. *Journal of Applied Ecology, 56*(12), 2742–2754. https://doi.org/10.1111/1365-2664.13499

Gann, G. D., McDonald, T., Walder, B., Aronson, J., Nelson, C. R., Jonson, J., Hallett, J. G., Eisenberg, C., Guariguata, M. R., Liu, J., Hua, F., Echeverría, C., Gonzales, E., Shaw, N., Decleer, K., & Dixon, K. W. (2019). International principles and standards for the practice of ecological restoration. Second edition. *Restoration Ecology, 27*(S1). https://doi.org/10.1111/rec.13035

Hurlbert, S. H. (1984). Pseudoreplication and the design of ecological field experiments. *Ecological Monographs, 54*(2), 187–211. https://doi.org/10.2307/1942661

Indrayan, A. (n.d.). *Block 4: Clinical trials* (MSTE-003 Bio-Statistics-I). Indira Gandhi National Open University.

Johnson, E. A., & Miyanishi, K. (2008). Testing the assumptions of chronosequences in succession. *Ecology Letters, 11*(5), 419–431. https://doi.org/10.1111/j.1461-0248.2008.01173.x

Marcacci, G., Kaboré, R. R., Zongo, A. N., Zoubga, S. T., Diakité, B., Spaar, R., Kaguembèga-Müller, F., & Jacot, A. (2025). The potential of farmer-managed small-scale grazing exclusions as an adaptive management to restore degraded lands in arid regions. *Biological Conservation, 302*, 110949. https://doi.org/10.1016/j.biocon.2024.110949

Méndez-Toribio, M., Benítez-Malvido, J., Zermeño-Hernández, I. E., & Castillo-Mandujano, J. (2019). Removal of climbing plants and soil plowing as a strategy to enhance forest recovery in tropical dry forests old fields. *Ecological Restoration, 37*(2), 113–122. https://doi.org/10.3368/er.37.2.113

Meroni, M., Schucknecht, A., Fasbender, D., Rembold, F., Fava, F., Mauclaire, M., Goffner, D., Di Lucchio, L. M., & Leonardi, U. (2017). Remote sensing monitoring of land restoration interventions in semi-arid environments with a before–after control-impact statistical design. *International Journal of Applied Earth Observation and Geoinformation, 59*, 42–52. https://doi.org/10.1016/j.jag.2017.02.016

Michener, W. K. (2015). Ten simple rules for creating a good data management plan. *PLOS Computational Biology, 11*(10), e1004525. https://doi.org/10.1371/journal.pcbi.1004525

Nelson, C. R., Hallett, J. G., Romero Montoya, A. E., et al. (2024). *Standards of practice to guide ecosystem restoration – A contribution to the United Nations Decade on Ecosystem Restoration 2021–2030*. FAO, SER & IUCN CEM. https://doi.org/10.4060/cc9106en

Oluwajuwon, T. V., Chazdon, R. L., Ota, L., Gregorio, N., & Herbohn, J. (2026). Early ecological outcomes of assisted natural regeneration are strongly site-dependent: Evidence from the Philippines. *Environmental Challenges, 22*, 101433. https://doi.org/10.1016/j.envc.2026.101433

Oluwajuwon, T., & Giles, A. (2026). *Lesson 13: Monitoring ANR, part 1: Establishing baseline and control sites, data management* [Lecture slides]. ANR Practitioner Training Program 2026, Learning for Nature. https://www.learningfornature.org/wp-content/uploads/2020/09/ERIP-ANR-Lesson-13-English-.pdf

Quintas, I., Marcacci, G., Zongo, A. N., Korner, P., Kuttnig, A., Spaar, R., Diakité, B., Kaguembèga-Müller, F., & Jacot, A. (2025). Seasonal effects of farmer-managed livestock grazing exclusions on bird communities in Burkina Faso. *Ecological Applications, 35*(8), e70160. https://doi.org/10.1002/eap.70160

Reid, J. L., Fagan, M. E., & Zahawi, R. A. (2018). Positive site selection bias in meta-analyses comparing natural regeneration to active forest restoration. *Science Advances, 4*(5), eaas9143. https://doi.org/10.1126/sciadv.aas9143

Smokorowski, K. E., & Randall, R. G. (2017). Cautions on using the Before-After-Control-Impact design in environmental effects monitoring programs. *FACETS, 2*, 212–232. https://doi.org/10.1139/facets-2016-0058

Ssekuubwa, E., van Goor, W., Snoep, M., Riemer, K., Wanyama, F., Waiswa, D., Yikii, F., & Tweheyo, M. (2023). Tree functional composition, functional diversity, and aboveground biomass show dissimilar trajectories in a tropical secondary forest restored through assisted natural regeneration. *Ecology and Evolution, 13*(3), e9870. https://doi.org/10.1002/ece3.9870

Stewart-Oaten, A., Murdoch, W. W., & Parker, K. R. (1986). Environmental impact assessment: "Pseudoreplication" in time? *Ecology, 67*(4), 929–940. https://doi.org/10.2307/1939815

Uebel, K., Wilson, K. A., & Shoo, L. P. (2017). Assisted natural regeneration accelerates recovery of highly disturbed rainforest. *Ecological Management & Restoration, 18*(3), 231–238. https://doi.org/10.1111/emr.12277

Underwood, A. J. (1994). On beyond BACI: Sampling designs that might reliably detect environmental disturbances. *Ecological Applications, 4*(1), 3–15. https://doi.org/10.2307/1942110

Viani, R. A. G., Holl, K. D., Padovezi, A., Strassburg, B. B. N., Farah, F. T., Garcia, L. C., Chaves, R. B., Rodrigues, R. R., & Brancalion, P. H. S. (2017). Protocol for monitoring tropical forest restoration: Perspectives from the Atlantic Forest Restoration Pact in Brazil. *Tropical Conservation Science, 10*, 1940082917697265. https://doi.org/10.1177/1940082917697265

Walker, L. R., Wardle, D. A., Bardgett, R. D., & Clarkson, B. D. (2010). The use of chronosequences in studies of ecological succession and soil development. *Journal of Ecology, 98*(4), 725–736. https://doi.org/10.1111/j.1365-2745.2010.01664.x

Wauchope, H. S., Amano, T., Geldmann, J., Johnston, A., Simmons, B. I., Sutherland, W. J., & Jones, J. P. G. (2021). Evaluating impact using time-series data. *Trends in Ecology & Evolution, 36*(3), 196–205. https://doi.org/10.1016/j.tree.2020.11.001

Wilkinson, M. D., Dumontier, M., Aalbersberg, I. J., et al. (2016). The FAIR Guiding Principles for scientific data management and stewardship. *Scientific Data, 3*, 160018. https://doi.org/10.1038/sdata.2016.18
