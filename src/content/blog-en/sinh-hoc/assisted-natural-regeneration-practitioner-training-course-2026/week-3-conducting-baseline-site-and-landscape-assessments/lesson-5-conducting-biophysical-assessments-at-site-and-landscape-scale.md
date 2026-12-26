---
title: >-
  Baseline surveys for assisted natural regeneration: from quadrats to remote
  sensing
type: article
tags:
  - article
  - biology
  - natural-regeneration
  - restoration-ecology
  - field-methods
section: Sinh học
folder: >-
  Sinh học / Assisted Natural Regeneration Practitioner Training Course 2026 /
  Week 3 Conducting baseline site and landscape assessments
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Sinh học/BV - Lesson 5 Conducting
  biophysical assessments at site and landscape scale (EN).md
url: /en/blog/conducting-biophysical-assessments-at-site-and-landscape-scale/
topic: biology
updated: '2026-12-26'
date: '2026-12-26'
status: draft
lang: en
translationUrl: /blog/conducting-biophysical-assessments-at-site-and-landscape-scale/
translationTitle: 'Khảo sát nền cho tái sinh tự nhiên có trợ giúp: từ ô dạng bản đến viễn thám'
description: >-
  Designing an ANR baseline survey: what to measure, regeneration quadrats,
  sample size, metadata and remote sensing, with Vietnam cases and Python QC
  code.
isIndex: false
---
A baseline biophysical assessment for assisted natural regeneration (ANR) is a targeted measurement of a site's starting conditions: regenerating plants, soil, signs of disturbance and the surrounding landscape, all recorded before any intervention. It tells you whether the site can regenerate on its own, which barriers need to come down, and what you will compare against when monitoring later. FAO's ANR manual (2019, p. 13) puts the minimum for effective ANR at about 800 regenerants per hectare; at 3,000 per hectare or more, the canopy can close within two rainy seasons without supplementary planting. This article walks through a six-step workflow for forestry and ecology students and forest restoration project staff, with examples from Vũ Quang, Yên Mô and Lang Biang in Vietnam and Python code for density, sample size and data checks.

<div class="callout callout-note">
<p class="callout-title">Quick summary</p>

- An ANR baseline measures indicators that predict regeneration; it is not a general biodiversity inventory.
- Stratify the site first, then lay out nested plots: a large plot for trees, small quadrats for regenerating seedlings and saplings.
- The number of plots depends on variance: clumped regeneration needs far more plots.
- Every plot needs coordinates, date, observer and units; a plot that was not measured is recorded as NA, not 0.
- Remote sensing gives landscape context and priority areas; field plots give regeneration density and barriers that imagery cannot see.

</div>

## 1. What an ANR baseline is and why you measure it

In the international standards of the Society for Ecological Restoration (SER), the baseline is **the condition of the site at the start of restoration**. A baseline inventory describes the biotic and abiotic components present and the external threats, and those same attributes are remeasured after implementation to show whether the project met its goals (Gann et al., 2019). The standards use six key attributes: absence of threats, physical conditions, species composition, structural diversity, ecosystem function and external exchanges with the wider landscape.

ANR narrows that question. Shono et al. (2007) describe ANR as accelerating natural succession by removing or reducing barriers such as degraded soil, competing weeds, fire, grazing and logging. You cannot know which barriers to remove without measuring them (see [the article on regeneration barriers](/en/blog/biophysical-barriers-and-enabling-factors-for-assisted-natural-regeneration/)). The 2026 ANR practitioner training materials list three factors that decide success: ecological potential, the ability to protect the site, and favorable social conditions (Ford et al., 2026). This article covers the first factor and the disturbance-control part of the second; social conditions are covered in [the article on the social landscape](/en/blog/conducting-assessments-of-the-social-landscape/).

A baseline helps you choose a restoration approach for each part of the site, decide where to start, set up monitoring from day one and save money (Ford et al., 2026). It also keeps later comparisons fair. Reid et al. (2018) showed that meta-analyses comparing natural regeneration with tree planting suffer from **positive site selection bias**: natural regeneration studies tend to be done where secondary forest already exists, while planting studies also cover sites where nothing is growing. So the baseline has to record starting conditions at every point, including places where "nothing grows."

Figure 1 summarizes the six steps, based on the summary slide in Ford et al. (2026) and rearranged into working order.

```mermaid
flowchart TB
    A["1. Desk work: maps, satellite imagery, land history"] --> B["2. Stratify the site"]
    B --> C["3. Design plots, transects, sample size"]
    C --> D["4. Measure indicators in plots"]
    D --> E["5. GPS, metadata, data checks"]
    E --> F["6. Link plots to remote sensing and landscape"]
    F --> G["Choose a restoration approach for each zone"]
    E -.->|"pilot shows too few plots"| C
```

*Figure 1. The six steps of a baseline biophysical assessment for ANR. Dashed arrow: pilot data may force a redesign of the sample size.*

## 2. Step 1: Desk analysis

The first job happens in the office. Table 1 regroups the spatial data list in Ford et al. (2026) by what each layer is used for.

**Table 1.** Data to prepare before going to the field

| Data | Used to |
| --- | --- |
| Boundaries, adjacent land, zoning | draw the sampling frame |
| Climate, geology, soils | predict regeneration rate |
| Topography, aspect, elevation | define strata |
| Site history | predict on-site regeneration sources |
| Native vegetation | choose a reference ecosystem |
| Distance to other forest | estimate seed arrival |
| Disturbance history | identify barriers to check |

Land-use history is the layer most worth the effort. Jakovac et al. (2021) show that it plays a central role in steering successional pathways in tropical forests, depending on the intensity, extent, frequency and duration of use. Multi-date satellite imagery is the cheapest way to reconstruct that history; the global forest change map of Hansen et al. (2013), built from 30 m Landsat imagery for 2000–2012, is a starting point when no local map exists.

The biodiversity baseline survey of the Lang Biang Biosphere Reserve (Lâm Đồng province) is a Vietnamese example: vegetation maps for 1990, 2000, 2010 and 2017 were produced from SPOT and 30 m Landsat imagery, with 0.5 m Pleiades imagery as an interpretation key, and classified under FAO's LCCS system, in a report by the Southern Institute of Ecology (Viện Sinh thái học miền Nam, 2017). The same survey shows the limits of desk data. The 2014 forest status map showed mixed broadleaf–conifer forest at some locations, but in the field the team found only pine forest. A map is a hypothesis; every desk layer needs ground truthing before you use it for stratification.

## 3. Step 2: Stratify the site

ANR potential can vary across a large site (Ford et al., 2026). Spreading plots evenly over a heterogeneous site blends bare hills and forest edges into one average that describes no actual place. Stratification divides the site into relatively homogeneous units before plots go in, usually by vegetation state, slope, aspect, distance to forest and fire or grazing history. Each stratum needs enough plots to estimate its own variance, so a few clear strata are more useful than many strata with one or two plots each.

Three Vietnamese studies stratified in three different ways:

- In the hill country of Yên Mô district (Ninh Bình province), each vegetation state got one random survey transect, with 3 plots on each transect at 3 slope classes (Vũ Quang Nam & Đào Ngọc Chương, 2017).
- In Vũ Quang National Park (Hà Tĩnh province), each forest state IIIA1, IIIA2 and IIIB (classes in Loetschau's system, widely used to grade natural forest condition in Vietnam) got 2 temporary typical sample plots (Đỗ Hữu Huy et al., 2020).
- In Lang Biang, 80 plots were split evenly across 5 vegetation types, 16 per type, half in the core zone and half in the buffer zone (Viện Sinh thái học miền Nam, 2017).

How plots are placed within each stratum decides how far your conclusions generalize. Random or systematic (regular grid) plots let you estimate the stratum mean with an error. "Typical" plots chosen by the surveyor describe a forest state well but say nothing about how it varies across the site.

Choosing points for convenience is a very common mistake, and often hard to avoid because of cost. The Lang Biang report states plainly that accessible areas were chosen to cut logistics costs (Viện Sinh thái học miền Nam, 2017); saying so lets readers know which part of the landscape the data represent. For rapid surveys, the FAO manual recommends fixing a compass bearing and spacing between points in advance and sticking to that rule for the whole survey (FAO, 2019), so surveyors don't unconsciously dodge thickets or steep slopes.

## 4. Step 3: Design plots, transects and sample size

### 4.1. Nested plots and regeneration quadrats

Trees are sparse and large, regenerants dense and small, so the two groups need plots of different sizes. The usual answer is **nested plots**: trees are measured across the whole sample plot, and regenerants are counted in small fixed **regeneration subplots** (quadrats) inside it.

In Vũ Quang, each sample plot covers 5,000 m² (50 × 100 m), divided into 50 subplots of 100 m². A 2 × 2 m regeneration quadrat sits in each of 6 subplots, numbers 1, 5, 10, 41, 45 and 50, for 36 quadrats across 6 sample plots; regenerants are trees under 6 cm diameter at breast height (Đỗ Hữu Huy et al., 2020). Figure 2 redraws this layout.

![Nested sample plot as described by Đỗ Hữu Huy et al](/vault-assets/bv-lesson-5-conducting-biophysical-assessme-1-en-403a631a.webp)

*Figure 2. Nested sample plot as described by Đỗ Hữu Huy et al. (2020), redrawn; subplot numbering is assumed to run in rows of 10.*

In Yên Mô, the sample plot covers 1,000 m² (25 × 40 m), with 5 regeneration quadrats of 2 × 2 m, one at the center and one in each corner, for 30 quadrats in total (Vũ Quang Nam & Đào Ngọc Chương, 2017). In Lang Biang, plots are 5 × 100 m strips; each 1 km transect holds 4 plots 150 m apart, transects are at least 500 m apart, and plots are permanently marked with paint or string around large trees (Viện Sinh thái học miền Nam, 2017).

For rapid surveys, the FAO manual uses circular plots with a 5 m radius (about 78.5 m²), laid out with a bamboo stake and a 5 m cord, at least 10 plots along a transect, spaced at least 20 paces apart (FAO, 2019).

**Table 2.** Three published plot designs for regeneration

| Design | Large plot | Regeneration plots | Area counted for regeneration |
| --- | --- | --- | --- |
| Vũ Quang | 50 × 100 m | 6 quadrats of 2 × 2 m | 24 m² per large plot |
| Yên Mô | 25 × 40 m | 5 quadrats of 2 × 2 m | 20 m² per large plot |
| FAO, rapid survey | none | circular plot, r = 5 m | ≥ 785 m² for 10 plots |

Look at the last column. At the same density, say 9,375 trees/ha like the simulated sites in section 4.3, an estimate from 20 m² is far less certain than one from 785 m², so density should always be reported with the total area counted. The sizes in the table are examples, not recommended optima. In Vietnam, projects should also check Circular 33/2018/TT-BNNPTNT on forest survey, inventory and monitoring, a regulation issued by the Ministry of Agriculture and Rural Development (Bộ Nông nghiệp và Phát triển nông thôn, 2018b).

### 4.2. Transects and the line-intercept method

Shrubs and grasses are hard to count as individuals, so you measure cover instead. Canfield (1941) described the line interception method for measuring the density and composition of herbaceous and shrub vegetation, and suggested it could also be used for the regeneration layer in forests: stretch a tape, add up the lengths of the segments covered by plants, and divide by the total length.

In Yên Mô, the team ran a tape along both diagonals of each regeneration quadrat, summed the segments covered by shrubs and ground vegetation, divided by the diagonal length and averaged the two lines (Vũ Quang Nam & Đào Ngọc Chương, 2017). For example, the diagonal of a 2 × 2 m quadrat is about 2.83 m; if 1.70 m of it is covered, cover along that line is about 60%. In large plots, transects use 50–100 m tapes (Ford et al., 2026).

### 4.3. How many plots you need

The number of plots depends mainly on how variable the indicator is, not on the size of the site. To estimate the mean count per plot $\bar{x}$ with relative error $D$ at roughly 95% confidence, the number of plots needed is

$$N = \frac{t^2 s^2}{D^2 \bar{x}^2} \approx \frac{4 s^2}{D^2 \bar{x}^2} = \frac{4\,CV^2}{D^2},$$

where $s^2$ is the variance among plots, $CV = s/\bar{x}$ is the coefficient of variation and $t \approx 2$. The statistics behind the formula are in [the article on sample statistics](/en/blog/3-dac-trung-thong-ke-cua-mot-mau-va-uoc-luong-tham-so-cua-tong-the/) and [the article on sampling methods](/en/blog/phuong-phap-lay-mau/).

You don't know $s^2$ before measuring, so you need a **pilot**: count about 10–15 regeneration quadrats, compute $s^2$, and only then fix the number of plots. Regenerants often cluster around mother trees or in gaps, which drives variance up sharply. In Vũ Quang, regeneration was clumped in 4 of 6 sample plots by the index $s^2/\bar{x}$ (Đỗ Hữu Huy et al., 2020). The code below compares two simulated sites with the same total count (45 trees in 12 quadrats of 4 m², or 9,375 trees/ha) but different spatial patterns.

```python
import math
import pandas as pd

# SIMULATED data: seedling counts in 12 regeneration quadrats of 2 × 2 m (4 m²) at two pilot sites.
# Both sites have the same total count; only the spatial pattern differs.
pilot = pd.DataFrame({
    "site":  ["A_clumped"] * 12 + ["B_even"] * 12,
    "count": [0, 3, 1, 12, 0, 2, 7, 0, 1, 15, 4, 0,
              3, 4, 5, 2, 4, 3, 6, 4, 3, 5, 2, 4],
})
QUADRAT_AREA = 4  # m² per regeneration quadrat

def summarize(x: pd.Series) -> pd.Series:
    x_mean, s2 = x.mean(), x.var(ddof=1)
    return pd.Series({
        "trees_ha": 10_000 * x.sum() / (QUADRAT_AREA * len(x)),  # N/ha = 10,000 × n / S
        "x_mean": x_mean,
        "s2": s2,
        "s2_over_x": s2 / x_mean,                 # > 1: clumped
        "CV": math.sqrt(s2) / x_mean,
        "N_D30": math.ceil(4 * s2 / (0.3 ** 2 * x_mean ** 2)),  # N = 4 s² / (D² x̄²)
        "N_D20": math.ceil(4 * s2 / (0.2 ** 2 * x_mean ** 2)),
    })

print(pilot.groupby("site")["count"].apply(summarize).unstack().round(2))
#            trees_ha  x_mean     s2  s2_over_x    CV  N_D30  N_D20
# site
# A_clumped    9375.0    3.75  25.48       6.79  1.35   81.0  182.0
# B_even       9375.0    3.75   1.48       0.39  0.32    5.0   11.0
```

At the same density of 9,375 trees/ha, the evenly spread site needs about 5 regeneration quadrats to reach a 30% error, while the clumped site needs about 81 (Figure 3). When that number exceeds the budget, you have three options: accept a larger error and say so; stratify more finely to cut variance within each stratum; or spread many small plots over a wider area instead of a few large ones (an argument from sampling statistics, not an experimental result).

![Regeneration quadrats needed as a function of the coefficient of variation, computed from the formula (the curves are a function, not data)](/vault-assets/bv-lesson-5-conducting-biophysical-assessme-2-en-ae29d077.webp)

*Figure 3. Regeneration quadrats needed as a function of the coefficient of variation, computed from the formula (the curves are a function, not data); the two points are the simulated sites from the code.*

## 5. Step 4: What to measure in each plot

Ford et al. (2026) call the indicators that forecast regeneration **leading indicators**: naturally regenerating seedlings and saplings; an intact soil profile; a viable soil seed bank; nearby vegetation or isolated trees that serve as perches for seed-dispersing animals and as seed sources; and the ability to control ongoing threats. Each measurement below ties to at least one of them (summarized in Table 3).

### 5.1. Regeneration and trees

For each regenerant, the Vũ Quang study recorded species (unidentified species get a code and a voucher specimen), height, origin from seed or sprout, and quality as good, fair or poor (Đỗ Hữu Huy et al., 2020). The FAO manual uses four classes: trees with girth at breast height above 30 cm; saplings taller than 1.3 m with girth under 30 cm; seedlings 20 cm to 1.3 m tall; and living stumps with green sprouts (FAO, 2019). Living stumps are easy to miss because they don't look like "seedlings," so give them their own column on the field sheet.

Density is $N/\text{ha} = 10{,}000 \times n / S$, where $n$ is the number of plants counted and $S$ is the total quadrat area in m² (Đỗ Hữu Huy et al., 2020). In Yên Mô, 64 plants in 5 quadrats of 4 m² (20 m²) give 32,000 trees/ha; across the site, density ranged from 29,500 to 41,000 trees/ha (Vũ Quang Nam & Đào Ngọc Chương, 2017). In Vũ Quang, density was much lower: 2,500–10,833 trees/ha (Đỗ Hữu Huy et al., 2020).

A number only means something against a threshold. FAO (2019) takes about 800 regenerants/ha as the minimum for ANR; below that, supplementary planting or full reforestation is needed, and at 3,000/ha no extra planting is needed. Vietnam's Circular 29/2018/TT-BNNPTNT, the national rule on silvicultural measures, applies enclosure with assisted natural regeneration (*khoanh nuôi xúc tiến tái sinh*) when there are more than 500 target-species regenerants/ha taller than 0.5 m, and tending of natural forest when there are at least 500 target-species trees/ha taller than 1 m (Bộ Nông nghiệp và Phát triển nông thôn, 2018a); these are the thresholds in the 2018 version and should be checked against the current text. Because the thresholds depend on target species and height, the field sheet must record species and height for every plant. How to read results against thresholds is covered in [the article on ANR cases without enrichment planting](/en/blog/case-studies-of-anr-part-1-without-enrichment-planting/).

For trees, the Yên Mô study measured diameter at breast height (D1.3), total height and height to the first branch, and crown diameter along the east–west and north–south axes (Vũ Quang Nam & Đào Ngọc Chương, 2017); when you need biomass, the pantropical allometric model of Chave et al. (2014) is an option.

### 5.2. Shrubs, grasses and invasive species

Record the main species, cover and mean height of the shrub and ground layers (Vũ Quang Nam & Đào Ngọc Chương, 2017). Grass cover and height are a direct measure of the competition barrier and the basis for choosing between ring weeding and grass pressing (see [the article on ANR practices](/en/blog/modalities-and-practices-of-anr-in-the-context/)). For invasive species, record how invasive they are, how much they hinder regeneration and which species to control first (Ford et al., 2026).

### 5.3. Soil, terrain and seed bank

Each plot needs slope, aspect and elevation; soil samples taken with an auger, moisture and pH; and signs of erosion, compaction and litter buildup (Ford et al., 2026). In Lang Biang, temperature, humidity, soil pH and litter depth were measured in each plot three times a year (Viện Sinh thái học miền Nam, 2017).

The seed bank tells you whether the site still holds hidden regeneration sources even when nothing shows on the surface. The common method is to incubate soil samples and let seeds germinate (seedling emergence); ter Heerdt et al. (1996) improved it by sieving out much of the soil before incubation. According to Padonou et al.'s (2022) review of 97 papers from 2010–2020, 5 cm diameter cores or square samples from 10 × 10 to 25 × 25 cm are used most often, typical depths are 5 cm and 10 cm, and samples are usually incubated in a greenhouse.

### 5.4. Signs of disturbance and animals

Record erosion, compaction, inappropriate fire regimes, firewood collection, cultivation, trespass, altered hydrology and animal signs (Ford et al., 2026). The FAO manual marks "livestock" when there is dung, hoofprints or browse marks, and "fire" when there is ash or charring at the base of trees (FAO, 2019). There is no shared peer-reviewed scoring scale for these signs yet; this article suggests recording presence/absence with a short description and a geotagged photo.

For seed dispersal, camera traps, spotlighting with binoculars or ultrasonic recorders for bats all work, but two cheaper indicators are right inside the plot: large-fruited tree species in the regeneration layer show that dispersers are present, and browsed palatable species show the level of browsing (Ford et al., 2026).

**Table 3.** Measurements and the ANR question each one answers

| Measurement | ANR question |
| --- | --- |
| Regeneration density by species, height | enough plants that protection alone will do? |
| Seed/sprout origin, living stumps | regeneration from incoming seed or on site? |
| Grass cover and height | weeding or grass pressing needed? |
| Invasive species | which species to control first? |
| Soil, seed bank | regeneration sources and soil still there? |
| Signs of fire, livestock | firebreaks or fencing needed? |
| Seed-dispersing animals | can seed get here from the forest? |

## 6. Step 5: GPS, metadata and data quality control

A measurement only becomes a baseline when someone else can return to the same spot and read the numbers correctly. Minimum metadata for each plot are the plot and transect ID, coordinates with the coordinate reference system, elevation, slope, aspect, soil type, vegetation type, survey date and observer; environmental readings need units and the instrument used.

The FAO manual recommends taking four photos from the center stake in four directions and starting photo monitoring before any intervention (FAO, 2019). Pre-printed field sheets, or a tablet running a GIS app, keep everyone recording in the same format (Ford et al., 2026).

Checking data before analysis is the step most often skipped. Three published reports have values that deserve a second look:

- The Lang Biang report lists air temperatures of 57.75–60.60 °C in 4 plots on transect CF-C1 during the second round, 95.20 °C in one plot on transect EF-B2, and soil temperatures of 0.00 in several plots (Viện Sinh thái học miền Nam, 2017). These values are implausible for montane forest; in this article's assessment, they most likely come from data entry or blank cells recorded as 0.
- In Yên Mô, the mean slope of transect 1 is given as 30.5°, while the three values 6°, 24° and 31° average about 20.3°; transect 2 is given as 32°, while 11°, 19° and 34° average about 21.3° (recalculated from Vũ Quang Nam & Đào Ngọc Chương, 2017).
- In Vũ Quang, the share of poor-quality trees in plot 5 is listed as 48.0%, but 833 out of 10,417 trees/ha is only about 8%, which pushes the sum of shares past 100% (recalculated from Đỗ Hữu Huy et al., 2020).

None of these discrepancies changes the main conclusions, but they suggest three rules to run right after data entry: check value ranges, check totals and shares, and recompute means from their components. A plot that could not be measured stays blank (NA): 0 is a measurement, NA is the absence of one. The code below applies these rules to a simulated field sheet; the range limits are only examples.

```python
import numpy as np
import pandas as pd

# SIMULATED plot sheet after data entry; blank cells must stay blank (NA), never typed as 0
plots = pd.DataFrame({
    "plot_id":   ["T1-P1", "T1-P2", "T1-P3", "T2-P1"],
    "date":      ["2026-03-10", "2026-03-10", "2026-03-11", None],
    "lat":       [12.05, 12.06, 12.06, 21.30],
    "lon":       [108.45, 108.46, 108.47, 108.46],
    "slope_deg": [6, 24, 31, 95],
    "air_C":     [18.5, 58.2, 19.1, 17.9],
    "soil_C":    [16.2, 0.0, np.nan, 15.8],
    "pct_good":  [40.0, 35.0, 50.0, 30.0],
    "pct_fair":  [45.0, 40.0, 42.0, 36.0],
    "pct_poor":  [15.0, 25.0, 8.0, 48.0],
})

# Range rules: (column, minimum, maximum) based on what is known about the site
ranges = [("lat", 11.8, 12.3), ("lon", 108.3, 108.7),
          ("slope_deg", 0, 60), ("air_C", 0, 35), ("soil_C", 5, 30)]

issues = []
for col, lo, hi in ranges:
    bad = plots[(plots[col] < lo) | (plots[col] > hi)]
    issues += [(r.plot_id, f"{col} = {r[col]} outside [{lo}, {hi}]") for _, r in bad.iterrows()]

for _, r in plots[plots["date"].isna()].iterrows():
    issues.append((r.plot_id, "missing survey date"))

total = plots[["pct_good", "pct_fair", "pct_poor"]].sum(axis=1)
for pid, t in zip(plots["plot_id"], total):
    if abs(t - 100) > 1:
        issues.append((pid, f"quality shares sum to {t:.0f}%"))

# A reported mean must match its component values
reported_mean_slope = 30.5
recomputed_mean_slope = plots.loc[plots.plot_id.str.startswith("T1"), "slope_deg"].mean()
if abs(recomputed_mean_slope - reported_mean_slope) > 0.5:
    issues.append(("T1", f"reported mean slope {reported_mean_slope} ≠ recomputed {recomputed_mean_slope:.1f}"))

print(pd.DataFrame(issues, columns=["plot_id", "issue"]).to_string(index=False))
# plot_id                                      issue
#   T2-P1            lat = 21.3 outside [11.8, 12.3]
#   T2-P1             slope_deg = 95 outside [0, 60]
#   T1-P2               air_C = 58.2 outside [0, 35]
#   T1-P2               soil_C = 0.0 outside [5, 30]
#   T2-P1                        missing survey date
#   T2-P1                 quality shares sum to 114%
#      T1 reported mean slope 30.5 ≠ recomputed 20.3
```

Plot T1-P3 is left as NA, so it raises no flag. Here the fake 0 is caught by the range rule, but for indicators where 0 is a valid value (plant counts, cover), a 0 typed in place of a blank will slip into the mean unnoticed. The issue table is not for automatic correction: each row needs to be checked against the paper sheet, and every fix goes into a change log (see [the article on dirty data](/en/blog/process-data-from-dirty-to-clean/)).

At the scale of many projects, the next step is a standard protocol: the monitoring protocol of the Atlantic Forest Restoration Pact in Brazil was developed with more than 200 stakeholders so that projects can be compared with one another (Viani et al., 2017). Long-term databases, control plots and reference ecosystems are covered in [the article on baselines and controls](/en/blog/monitoring-anr-part-1-establishing-baseline-control-and-reference-sites-and-data/).

## 7. Step 6: From plots to the landscape

Regeneration potential depends on what surrounds the site. Ford et al. (2026) suggest analyzing landscape connectivity through four questions: is there a reference ecosystem of the same type nearby (several reference sites are better than one); do the size and spacing of forest patches allow seeds to move; which dispersal agents are active (birds, bats, wind, water, gravity, animal fur); and are there corridors, or can corridors be restored?

In Lang Biang, more than 550 GPS points, each representing about 2,500–7,000 m², were recorded with forest type, canopy layer, height and dominant species to build an interpretation key and to calibrate the image classification (Viện Sinh thái học miền Nam, 2017).

Drones (UAVs) fill the gap between plots and satellite imagery. In Costa Rica, Zahawi et al. (2015) used a lightweight UAV, a consumer camera and 3D reconstruction software (the Ecosynth method) over restoration plots 7–9 years old. Canopy height from the UAV correlated closely with field measurements (R² ≥ 0.85), as did biomass (R² ≥ 0.81) and canopy openness (R² = 0.82); canopy roughness was weaker (R² = 0.53). The authors recommend using UAVs together with field calibration plots.

At the regional scale, natural regeneration potential maps already exist. In Brazil's Atlantic Forest, 2.7 million ha regenerated naturally between 1996 and 2015, another 2.8 million ha could regenerate by 2035, and a further 18.8 million ha could be restored through assisted regeneration (Crouzeilles et al., 2020). The 30 m pantropical model of Williams et al. (2024) estimates 215 million ha with natural regeneration potential in deforested tropical regions. Models learn from past regeneration, so in this article's assessment, they struggle to see local barriers such as dense grass, grazing or fire. A map points to where to survey first; field plots tell you which parcels can go to ANR.

The last step is choosing a restoration approach. Ford et al. (2026) use a decision tree developed by Jen Ford and Terry Harper (TerraForm Design) for Australia; Figure 4 paraphrases it.

```mermaid
flowchart TB
    Q1{"Native vegetation still present?"}
    Q1 -->|No| N["Soil substantially altered? No: partial or full reintroduction. Yes: reclamation"]
    Q1 -->|Yes| Q2{"Similar to the original ecosystem type?"}
    Q2 -->|Yes| Q3{"Is degradation blocking regeneration?"}
    Q2 -->|No| Q4{"Can native species regenerate on their own, e.g. from the seed bank?"}
    Q3 -->|No| R1["Unassisted regeneration"]
    Q3 -->|Yes| R2["ANR"]
    Q4 -->|Yes| R2
    Q4 -->|No| R3["ANR with enrichment planting"]
```

*Figure 4. Choosing a restoration approach from baseline data, paraphrased from Ford et al. (2026). Moving from unassisted regeneration toward reclamation, the site's capacity to recover on its own declines.*

Each question in the tree maps to a group of measurements in section 5 (native vegetation, regeneration density, seed bank, soil, disturbance); if a group is missing, that question can only be answered by guesswork. The framework is close to the question posed by Holl and Aide (2011): when and where to restore actively. Ford et al. (2026) also cite the Numinbah reserve (Queensland, Australia), 598 ha, where careful analysis allowed natural regeneration or ANR on more than 92% of the area; this figure has not yet appeared in peer-reviewed literature.

## 8. Conclusion and field checklist

A good ANR baseline doesn't need a long list of measurements. It measures the indicators that forecast regeneration, on enough plots to know the error, and records them carefully enough that another team can find the plots years later and measure again.

**Before you go:** maps and multi-date imagery; stratum layer; plot placement rule with the reasoning written down; pre-printed sheets with a units column; GPS, tapes, stakes and soil kit checked.

**At each plot:** plot ID, coordinates, elevation, slope, aspect, date, observer; four-direction photos; plot marking; regenerants by species, height and origin; grass and shrub cover; signs of fire and livestock.

**Back at base:** enter data the same day; check ranges, totals and shares; NA for unmeasured plots; back up the originals; compute $s^2$ from the pilot to decide whether you need more plots.

If you only have time for one thing before the main survey, count 10–15 pilot quadrats and compute $s^2$: that number sets the plot count, the field days and the error you will have to report. The next article in the series covers assessing the social landscape.

## Frequently asked questions

**How many regenerants per hectare do you need for ANR?** The FAO manual takes about 800 trees/ha as the minimum and 3,000 trees/ha as the level at which no supplementary planting is needed (FAO, 2019). Vietnam's Circular 29/2018 uses a threshold of more than 500 target-species regenerants/ha taller than 0.5 m for enclosure with assisted natural regeneration (Bộ Nông nghiệp và Phát triển nông thôn, 2018a).

**Can drones or satellite imagery replace field plots?** Not yet. UAVs measure canopy height and openness well (Zahawi et al., 2015), but they cannot count seedlings under grass or see livestock signs; regeneration density still has to be counted in plots.

## References

Bộ Nông nghiệp và Phát triển nông thôn. (2018a). *Thông tư 29/2018/TT-BNNPTNT quy định về các biện pháp lâm sinh* (ngày 16/11/2018). https://english.luatvietnam.vn/circular-no-29-2018-tt-bnnptnt-dated-november-16-2018-of-the-ministry-of-agriculture-and-rural-development-on-silvicultural-measures-169543-doc1.html

Bộ Nông nghiệp và Phát triển nông thôn. (2018b). *Thông tư 33/2018/TT-BNNPTNT quy định về điều tra, kiểm kê và theo dõi diễn biến rừng* (ngày 16/11/2018; sửa đổi, bổ sung bởi Thông tư 16/2023/TT-BNNPTNT). https://thuvienphapluat.vn/van-ban/tai-nguyen-moi-truong/thong-tu-33-2018-tt-bnnptnt-kiem-ke-theo-doi-dien-bien-rung-402802.aspx

Canfield, R. H. (1941). Application of the line interception method in sampling range vegetation. *Journal of Forestry, 39*(4), 388–394. https://doi.org/10.1093/jof/39.4.388

Chave, J., Réjou-Méchain, M., Búrquez, A., Chidumayo, E., Colgan, M. S., Delitti, W. B. C., Duque, A., Eid, T., Fearnside, P. M., Goodman, R. C., Henry, M., Martínez-Yrízar, A., Mugasha, W. A., Muller-Landau, H. C., Mencuccini, M., Nelson, B. W., Ngomanda, A., Nogueira, E. M., Ortiz-Malavassi, E., … Vieilledent, G. (2014). Improved allometric models to estimate the aboveground biomass of tropical trees. *Global Change Biology, 20*(10), 3177–3190. https://doi.org/10.1111/gcb.12629

Crouzeilles, R., Beyer, H. L., Monteiro, L. M., Feltran-Barbieri, R., Pessôa, A. C. M., Barros, F. S. M., Lindenmayer, D. B., Lino, E. D. S. M., Grelle, C. E. V., Chazdon, R. L., Matsumoto, M., Rosa, M., Latawiec, A. E., & Strassburg, B. B. N. (2020). Achieving cost-effective landscape-scale forest restoration through targeted natural regeneration. *Conservation Letters, 13*(3), e12709. https://doi.org/10.1111/conl.12709

Đỗ Hữu Huy, Cao Thị Thu Hiền, & Nguyễn Thúy Hồng. (2020). Một số đặc điểm tái sinh tự nhiên của 3 trạng thái rừng tại Vườn Quốc gia Vũ Quang, tỉnh Hà Tĩnh. *Tạp chí Khoa học và Công nghệ Lâm nghiệp*, (4), 28–36. https://journal.vnuf.edu.vn/vi/article/download/649/569/1134

FAO. (2019). *Restoring forest landscapes through assisted natural regeneration (ANR) – A practical manual*. FAO. https://openknowledge.fao.org/handle/20.500.14283/ca4191en

Ford, J., Forbes, A., & Chazdon, R. (2026). *Lesson 5: Conducting baseline site and landscape assessments* [Slide bài giảng, ANR Practitioner Training Program 2026]. Learning for Nature. https://www.learningfornature.org/wp-content/uploads/2020/09/ERIP-ANR-Lesson-5-English.pdf

Gann, G. D., McDonald, T., Walder, B., Aronson, J., Nelson, C. R., Jonson, J., Hallett, J. G., Eisenberg, C., Guariguata, M. R., Liu, J., Hua, F., Echeverría, C., Gonzales, E., Shaw, N., Decleer, K., & Dixon, K. W. (2019). International principles and standards for the practice of ecological restoration. Second edition. *Restoration Ecology, 27*(S1). https://doi.org/10.1111/rec.13035

Hansen, M. C., Potapov, P. V., Moore, R., Hancher, M., Turubanova, S. A., Tyukavina, A., Thau, D., Stehman, S. V., Goetz, S. J., Loveland, T. R., Kommareddy, A., Egorov, A., Chini, L., Justice, C. O., & Townshend, J. R. G. (2013). High-resolution global maps of 21st-century forest cover change. *Science, 342*(6160), 850–853. https://doi.org/10.1126/science.1244693

Holl, K. D., & Aide, T. M. (2011). When and where to actively restore ecosystems? *Forest Ecology and Management, 261*(10), 1558–1563. https://doi.org/10.1016/j.foreco.2010.07.004

Jakovac, C. C., Junqueira, A. B., Crouzeilles, R., Peña-Claros, M., Mesquita, R. C. G., & Bongers, F. (2021). The role of land-use history in driving successional pathways and its implications for the restoration of tropical forests. *Biological Reviews, 96*(4), 1114–1134. https://doi.org/10.1111/brv.12694

Padonou, E. A., Akakpo, B. A., Tchigossou, B., & Djossa, B. (2022). Methods of soil seed bank estimation: A literature review proposing further work in Africa. *iForest – Biogeosciences and Forestry, 15*(2), 121–127. https://doi.org/10.3832/ifor3850-015

Reid, J. L., Fagan, M. E., & Zahawi, R. A. (2018). Positive site selection bias in meta-analyses comparing natural regeneration to active forest restoration. *Science Advances, 4*(5), eaas9143. https://doi.org/10.1126/sciadv.aas9143

Shono, K., Cadaweng, E. A., & Durst, P. B. (2007). Application of assisted natural regeneration to restore degraded tropical forestlands. *Restoration Ecology, 15*(4), 620–626. https://doi.org/10.1111/j.1526-100X.2007.00274.x

ter Heerdt, G. N. J., Verweij, G. L., Bekker, R. M., & Bakker, J. P. (1996). An improved method for seed-bank analysis: Seedling emergence after removing the soil by sieving. *Functional Ecology, 10*(1), 144–151. https://doi.org/10.2307/2390273

Viani, R. A. G., Holl, K. D., Padovezi, A., Strassburg, B. B. N., Farah, F. T., Garcia, L. C., Chaves, R. B., Rodrigues, R. R., & Brancalion, P. H. S. (2017). Protocol for monitoring tropical forest restoration: Perspectives from the Atlantic Forest Restoration Pact in Brazil. *Tropical Conservation Science, 10*, 1940082917697265. https://doi.org/10.1177/1940082917697265

Viện Sinh thái học miền Nam. (2017). *Khảo sát cơ sở về đa dạng sinh học cho Dự án Quản lý tài nguyên thiên nhiên bền vững (Hợp phần 3)* [Báo cáo cuối cùng]. JICA, Dự án SNRM. https://www.jica.go.jp/project/vietnamese/vietnam/037/materials/c8h0vm0000bky6nr-att/leaflet_31.pdf

Vũ Quang Nam, & Đào Ngọc Chương. (2017). Một số đặc điểm tái sinh tự nhiên của các trạng thái thảm thực vật ở khu vực gò đồi huyện Yên Mô, tỉnh Ninh Bình. *Tạp chí Khoa học và Công nghệ Lâm nghiệp*, (3), 36–45. https://journal.vnuf.edu.vn/vi/article/download/1072/975/1948

Williams, B. A., Beyer, H. L., Fagan, M. E., Chazdon, R. L., Schmoeller, M., Sprenkle-Hyppolite, S., Griscom, B. W., Watson, J. E. M., Tedesco, A. M., Gonzalez-Roglich, M., Daldegan, G. A., Bodin, B., Celentano, D., Wilson, S. J., Rhodes, J. R., Alexandre, N. S., Kim, D.-H., Bastos, D., & Crouzeilles, R. (2024). Global potential for natural regeneration in deforested tropical regions. *Nature, 636*(8041), 131–137. https://doi.org/10.1038/s41586-024-08106-4

Zahawi, R. A., Dandois, J. P., Holl, K. D., Nadwodny, D., Reid, J. L., & Ellis, E. C. (2015). Using lightweight unmanned aerial vehicles to monitor tropical forest recovery. *Biological Conservation, 186*, 287–295. https://doi.org/10.1016/j.biocon.2015.03.031
