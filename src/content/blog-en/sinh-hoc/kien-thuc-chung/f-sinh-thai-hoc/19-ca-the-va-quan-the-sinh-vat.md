---
title: 'Individuals and Populations: Tolerance Limits, the Niche and the Allee Effect'
type: article
tags:
  - article
  - biology
  - ecology
  - population-ecology
section: Sinh học
folder: Sinh học / Kiến thức chung / F - Sinh thái học
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Sinh học/BV - 19 - Cá thể và quần thể sinh
  vật (EN).md
url: /en/blog/ca-the-va-quan-the-sinh-vat/
topic: biology
updated: '2026-12-07'
date: '2026-12-07'
status: draft
order: 19
lang: en
translationUrl: /blog/ca-the-va-quan-the-sinh-vat/
translationTitle: 'Cá thể và quần thể sinh vật: giới hạn sinh thái, ổ sinh thái và hiệu ứng Allee'
description: >-
  Tolerance limits, the niche, variance-to-mean ratio, the Allee effect and J/S
  growth: five core ideas in population ecology, with sources and code.
isIndex: false
---
Population ecology rests on five core ideas: tolerance limits, the ecological niche, population characteristics, minimum population size, and growth along J- and S-shaped curves. Checked against the original research, all five hold up qualitatively, but each needs a condition attached. In terrestrial ectotherms, thermal tolerance breadth widens with latitude mostly because the cold limit drops, while the heat limit barely moves (Addo-Bediako et al., 2000; Sunday et al., 2011). There is no single "minimum size" that fits every species: a synthesis of 212 species found a median of 4,169 individuals, with very wide variation (Traill et al., 2007). This article is written for students in specialized high school biology programs (in Vietnam, selective "chuyên" schools), first-year university students and teachers, and includes a worked example that measures dispersion from weevil counts in 18 cups, plus Python code.

## 1. Five core ideas

Habitats are usually grouped into four kinds: soil, water, land, and other organisms. Ecological factors fall into an abiotic group, such as temperature, light and humidity, and a biotic group made up of other living things. The five ideas in this article sit on two levels: the individual and its environment, then the population.

```mermaid
flowchart TB
    A["Individual and environment"] --> B["Tolerance limits (section 2)"]
    A --> C["Ecological niche (section 3)"]
    B --> D["Population"]
    C --> D
    D --> E["Density, dispersion, age (section 4)"]
    D --> F["Minimum size (section 5)"]
    D --> G["J/S growth (section 6)"]
```

Each section covers the definition, where the idea came from, the evidence, and then a fuller statement. Two data sets run through the article: a sampling exercise with 275 weevils split among 26 cups (→ [weevil-counting exercise](/en/blog/phuong-phap-lay-mau/)) and a sampling-plot design for the Phù Long mangrove forest on Cát Bà Island in northern Vietnam (→ [Phù Long sampling plots](/en/blog/co-so-sinh-thai-hoc-o-tieu-chuan-va-chi-so-da-dang/)).

## 2. Tolerance limits: from a "law" to thermal performance curves

### 2.1. Definition

An ecological tolerance range is the span of values of a factor within which an organism can survive and function steadily. The middle of the range is the optimal zone. On either side lie zones of stress, where life processes are suppressed, and beyond the limits the organism dies (Mai Sỹ Tuấn & Cù Huy Quảng, n.d.). A common textbook example is tilapia in Vietnam, which survives between 5.6 and 41.5 °C (Mai Sỹ Tuấn & Cù Huy Quảng, n.d., p. 8). That figure comes from a Vietnamese textbook for specialized high school biology and has not been matched to an original physiology study, so treat it as an illustration only.

The idea that each species lives only within a tolerance range is often called the law of tolerance and is usually credited to Shelford (1913). Today it is measured with a **thermal performance curve**: temperature on the x-axis, and a performance measure such as sprint speed or growth rate on the y-axis. The two ends of the curve are the **critical thermal minimum** (CTmin) and the **critical thermal maximum** (CTmax). The span between them is the **thermal tolerance breadth**.

### 2.2. Do temperate organisms have wider thermal limits?

High school textbooks often say that temperate regions have large temperature swings, so organisms living there tolerate a wider range than tropical ones. The idea goes back to Janzen (1967). Tropical seasons vary little in temperature, so tropical species tolerate a narrow range, and a tropical mountain pass is a bigger barrier than a pass of the same height in the temperate zone. Ghalambor et al. (2006) revisited this hypothesis.

Data from many species make the picture more specific. Addo-Bediako et al. (2000) compiled lethal temperatures for insects: upper limits change little with geography, while lower limits fall toward high latitudes. Sunday et al. (2011) extended the analysis to ectotherms worldwide. Thermal tolerance breadth generally increases with latitude, but the reason differs by environment. On land, most of the increase comes from lower limits dropping, while upper limits stay nearly flat. In the ocean, both limits decline toward the poles.

![Qualitative schematic of thermal limits in terrestrial ectotherms across latitude, drawn from the descriptions in Addo-Bediako et al](/vault-assets/bv-19-ca-the-va-quan-the-sinh-vat-1-en-dd069fa1.webp)
*Figure 1. Qualitative schematic of thermal limits in terrestrial ectotherms across latitude, drawn from the descriptions in Addo-Bediako et al. (2000) and Sunday et al. (2011); not data.*

The flat upper limit has a consequence. Tropical species live where it is hot year-round, so they already sit closer to their upper limit. Deutsch et al. (2008) combined temperature-dependent fitness curves with climate projections to show that tropical insects live near their thermal optimum and are therefore more vulnerable to warming.

The fuller statement: **in ectotherms, thermal tolerance breadth generally increases with latitude; on land, the increase comes mainly from a wider cold limit, while the heat limit stays nearly constant.** A wider range does not mean better heat tolerance. The result also does not carry over directly to endotherms.

## 3. Habitat and niche: from "ecological space" to an n-dimensional hypervolume

### 3.1. Habitat, niche and the Hutchinsonian hypervolume

A habitat is the place where an organism lives, such as a forest or a tidal flat. An ecological niche is the combination of conditions and resources under which a species can persist over the long term. Two species can share a habitat yet occupy different niches: on one large tree, one bird species eats caterpillars on the leaves while another picks insects from under the bark (Mai Sỹ Tuấn & Cù Huy Quảng, n.d., p. 32).

Hutchinson (1957) gave the niche a geometric form. Each factor is an axis, and the tolerance range on each axis is a segment. Put n axes together, and the region where every factor falls within its tolerated range is an n-dimensional "hypervolume." The textbook definition of the niche as an "ecological space" is this same idea. Hutchinson separated the **fundamental niche**, the region a species could occupy with no interference from other species, from the **realized niche**, the part it actually occupies under competition, which is usually smaller.

![A niche on two axes, temperature and humidity (illustration): the realized niche sits inside the fundamental niche and avoids the zone where a competitor…](/vault-assets/bv-19-ca-the-va-quan-the-sinh-vat-2-en-6f21d69a.webp)
*Figure 2. A niche on two axes, temperature and humidity (illustration): the realized niche sits inside the fundamental niche and avoids the zone where a competitor dominates.*

Holt (2009) tied the concept to population dynamics. In his framing, the niche is the region of environmental space where a population can sustain itself, meaning births at least match deaths without immigration. Outside the niche, a population may still show up thanks to immigrants, but on its own it declines. This makes the niche measurable in births and deaths.

### 3.2. Evidence: *Chthamalus* barnacles on a Scottish shore

Connell (1961) ran his experiment at Millport on the Isle of Cumbrae, Scotland. On that shore, the barnacle *Chthamalus stellatus* lives in the upper intertidal band and *Balanus balanoides* lives lower down. *Chthamalus* larvae still settle in the lower band, which means its fundamental niche is wider than the band it usually holds. When Connell removed *Balanus* from some rock patches, *Chthamalus* survived in the lower band. Where *Balanus* remained, it grew fast and smothered, crushed or pried off young *Chthamalus*. The lower boundary of *Chthamalus* is set by competition, not by physiological limits.

### 3.3. Niche partitioning: five warbler species

MacArthur (1958) studied five warbler species that live together in the coniferous forests of northeastern North America and all eat insects. He divided each tree into zones by height and by distance from the trunk to the branch tips, then recorded where each species fed. Each species concentrated in a different part of the canopy. Same habitat, different feeding positions: that is **niche partitioning**.

The more two niches overlap, the stronger the competition, but only when the shared resource is limited. Interactions between species are covered in the article on [biological communities](/en/blog/quan-xa-sinh-vat/).

## 4. Population characteristics: age, density and dispersion

A population is a group of individuals of the same species that live in a defined space at a defined time and can interbreed to produce a new generation.

### 4.1. Sex ratio, age structure and density

The sex ratio (males to females) varies with species, life stage and environment. Age structure divides a population into pre-reproductive, reproductive and post-reproductive groups, which form three pyramid shapes: **growing** (wide base), **stable** (moderate base) and **declining** (narrow base). In a declining pyramid the pre-reproductive group is small and cannot replace the deaths, so numbers fall. Age structure shifts with day–night cycles, with the seasons and with environmental change (Mai Sỹ Tuấn & Cù Huy Quảng, n.d., p. 42).

Density is the number of individuals per unit of area or volume, $D = N/S$. Density bears directly on competition, reproduction and mortality: as density rises, each individual gets less food and space, and disease spreads more easily. How to estimate density by sampling, with sample sizes and confidence intervals, is covered in the article on [sample statistics and parameter estimation](/en/blog/3-dac-trung-thong-ke-cua-mot-mau-va-uoc-luong-tham-so-cua-tong-the/).

### 4.2. Dispersion: measured with the variance-to-mean ratio

Individuals are spread out in one of three patterns. **Clumped** dispersion is the most common and shows up when resources are patchy or individuals live in groups. **Uniform** dispersion appears with intense competition or territorial behavior. **Random** dispersion occurs when the environment is homogeneous and individuals neither attract nor repel each other. Random is not a "middle ground" between the other two; it has its own quantitative definition.

Divide the area into equal sampling units and count the individuals in each one. If individuals are placed randomly and independently, the counts follow a Poisson distribution, whose variance equals its mean. From this (Lloyd, 1967; Taylor, 1961): s²/x̄ ≈ 1 means random; s²/x̄ > 1 means clumped; s²/x̄ < 1 means uniform. A uniform pattern does **not** require s² = 0, only that s² is smaller than x̄. s² = 0 happens only when every unit holds exactly the same number of individuals.

To tell whether a departure from 1 is meaningful or just chance:

1. Compute x̄ and the sample variance s² (dividing by n − 1).
2. Compute χ² = (n − 1)·s²/x̄ and compare it with a chi-square distribution with n − 1 degrees of freedom.
3. Use the lower-tail p to test for a shift toward uniform, and the upper-tail p to test for a shift toward clumped.
4. Interpret with the sample size in mind: with small n, "not significant" does not mean "definitely random."

To compare populations with different densities, you can also use Lloyd's (1967) mean crowding index or Taylor's power law, which says that variance grows as a power function of the mean (Taylor, 1961).

### 4.3. Case study: weevils in 26 cups

The exercise uses 275 weevils in 26 cups, a true mean of μ ≈ 10.57 weevils per cup. Round 1 sampled 10 cups at random and counted 11, 13, 15, 9, 16, 12, 10, 11, 16 and 9 weevils. Round 2 sampled 8 cups and counted 12, 7, 10, 11, 9, 13, 11 and 13. Table 4.1 shows the results of the four steps above (code in the appendix).

**Table 4.1.** Variance-to-mean ratio of weevils per cup

| Data set | n | x̄ | s² | s²/x̄ | χ² (df) | Lower-tail p |
| --- | --- | --- | --- | --- | --- | --- |
| Round 1 | 10 | 12.20 | 7.29 | 0.60 | 5.38 (9) | 0.20 |
| Round 2 | 8 | 10.75 | 4.21 | 0.39 | 2.74 (7) | 0.09 |
| Both rounds pooled | 18 | 11.56 | 6.14 | 0.53 | 9.04 (17) | 0.06 |

All three ratios are below 1: the number of weevils per cup varies less than a Poisson distribution would predict. In Figure 3, the observed bars bunch between 9 and 16 weevils, narrower than the Poisson curve with the same mean. Even so, none of the data sets reaches p < 0.05. The pooled set comes closest (p ≈ 0.06), and it is only valid if both rounds drew from the same 26 cups and can be treated as independent observations.

![Weevils per cup across 18 counts (gray bars) compared with the number of cups expected if weevils were placed at random, following a Poisson distribution with…](/vault-assets/bv-19-ca-the-va-quan-the-sinh-vat-3-en-91338bf9.webp)
*Figure 3. Weevils per cup across 18 counts (gray bars) compared with the number of cups expected if weevils were placed at random, following a Poisson distribution with the same mean of 11.56 (red line).*

Weevils in cups are an artificial population. People divided them up, so the counts per cup may be fairly even, and the "lean toward uniform" reflects how they were split, not territorial behavior.

The example also exposes a weakness of hand calculation. Variance is often computed with the shortcut formula s² = [Σx² − (Σx)²/n]/(n − 1). For round 1, Σx = 122 and the correct Σx² is 1,554. Suppose one addition in the x² column slipped and gave 1,891. Then s² = 44.73 instead of 7.29, s²/x̄ = 3.67, χ² = 33.0 (df 9), and the upper-tail p ≈ 0.0001. The conclusion flips from "leaning uniform, not significant" to "strongly clumped." The fix: compute s² two ways or by computer, and look at a chart before trusting a number.

### 4.4. Sampling plots in the field

At Phù Long, the survey design uses three plot sizes, five plots per size, to estimate density and pick the plot size with the smallest error. To also measure dispersion, you need to record everything in Table 4.2.

**Table 4.2.** Suggested protocol for measuring dispersion from sampling plots

| Item | What to record | Used for |
| --- | --- | --- |
| Plot size | Side length and area (m²) for each size | Converting to density |
| Counts | Number of individuals of each species **in each plot** | Computing x̄, s², s²/x̄ |
| Number of plots | 10 or more per size if possible | More statistical power |
| Plot location | Coordinates, how plots were chosen | Checking independence |
| Environment | Salinity with units (‰ or PSU), pH, tide stage | Explaining the pattern |

Dispersion also depends on plot size, so compute s²/x̄ separately for each size.

## 5. Population size: minimum, maximum and the Allee effect

### 5.1. The balance equation and minimum size

Population size is the total number of individuals (or biomass) in a population, and it changes according to:

$$N_t = N_0 + B - D + I - E$$

where B is births, D deaths, I immigrants and E emigrants. Maximum size is the ceiling that the environment's resources can support. Minimum size is the smallest number of individuals a population needs to persist and grow; below it, the population easily declines toward extinction. The Javan rhino, the Sumatran rhino, the kouprey, the tiger and the silver pheasant are the Vietnamese examples given in the specialized biology textbook (Mai Sỹ Tuấn & Cù Huy Quảng, n.d., pp. 38–39). So why is simply having few individuals dangerous?

### 5.2. The Allee effect

The first answer is the Allee effect. At low density, the population growth rate, or some component of individual fitness, **rises** as density rises, the opposite of ordinary density dependence. Courchamp et al. (1999) call this inverse density dependence and stress that it raises the extinction risk of small populations.

Stephens et al. (1999) distinguish two levels. A **component Allee effect** is a positive relationship between one component of individual fitness, such as the chance of finding a mate, and density. A **demographic Allee effect** is a positive relationship between the per capita growth rate of the whole population and density. A component effect does not necessarily produce a demographic one, because other fitness components may fall with density and offset it.

The mechanisms include difficulty finding mates, the loss of group defense or group hunting, and poor pollination in sparse plants (Courchamp et al., 2008). The "group effect" in cooperative interactions within a species is the positive side of the same mechanism: when the group is large enough, individuals benefit, and when it is too small, they lose that benefit.

![Per capita growth rate versus N in three simulated models (K = 100): the logistic declines steadily](/vault-assets/bv-19-ca-the-va-quan-the-sinh-vat-4-en-914d77f2.webp)
*Figure 4. Per capita growth rate versus N in three simulated models (K = 100): the logistic declines steadily; the weak Allee is low at small N but stays positive; the strong Allee turns negative below a threshold (≈ 16.5 in this simulation).*

With a strong Allee effect, a population below the threshold shrinks on its own even when resources are plentiful. That threshold is the most precise form of a "minimum size" (the value of 16.5 comes only from the simulation parameters).

### 5.3. Random risk and minimum viable population

Shaffer (1981) listed four sources of uncertainty that threaten small populations: **demographic stochasticity** (chance in the births and deaths of individuals), **environmental stochasticity** (good years and bad years), **natural catastrophes**, and **genetic stochasticity** (loss of variation through genetic drift and inbreeding; see [evidence and mechanisms of evolution](/en/blog/bang-chung-va-co-che-tien-hoa/) and [population genetics](/en/blog/di-truyen-hoc-quan-the/)). From these he defined the minimum viable population (MVP): the smallest isolated population with a 99% chance of persisting for 1,000 years despite all four sources of uncertainty. The 99% and 1,000-year figures were tentative choices; an MVP always comes with a probability and a time frame.

Is there a universal number? Traill et al. (2007) pooled 30 years of MVP estimates from 141 sources covering 212 species: the median was 4,169 individuals (95% confidence interval: 3,577–5,129), but the spread across species and contexts was very large, and no rule of thumb can replace a species-specific estimate. Flather et al. (2011) challenged a proposed universal threshold of about 5,000 adults, arguing that neither the data nor theory supports a "magic number."

The fuller statement: **minimum size is specific to each species and context, estimated with survival models that set a probability and a time frame; the mechanisms are the Allee effect and the random risks faced by small populations.**

## 6. J/S growth and population regulation

### 6.1. Two models and their assumptions

When resources are unlimited, a population grows according to the **exponential model** $dN/dt = rN$, where r is the intrinsic rate of increase; the graph is a J-shaped curve. When resources are limited, growth slows as N approaches the carrying capacity K, following the **logistic model**:

$$\frac{dN}{dt} = rN\,\frac{K - N}{K}$$

and the graph is an S-shaped curve. Pearl and Reed (1920) used the logistic curve to describe the US population since 1790. The logistic model assumes a constant K, an instant response to density, identical individuals and no age structure (Begon et al., 2005; Krebs, 2009).

### 6.2. When the S-curve does not appear

In many species, today's density affects births only after a time lag τ (Figure 5). With rτ = 1.2, the population overshoots K and then settles in damped oscillations. With rτ = 2.0, the oscillations persist: numbers climb to nearly 290 and then fall below 10.

![Simulated logistic growth without and with a time lag (r = 1, K = 100, N₀ = 5)](/vault-assets/bv-19-ca-the-va-quan-the-sinh-vat-5-en-30a16a83.webp)
*Figure 5. Simulated logistic growth without and with a time lag (r = 1, K = 100, N₀ = 5); not data from any species.*

Hassell et al. (1976) showed that, depending on the strength of density dependence, the same single-species model framework can produce a stable equilibrium, regular cycles or chaotic fluctuations. That is what the models can do, not how often it happens in nature.

The Canadian snowshoe hare and lynx cycle (Mai Sỹ Tuấn & Cù Huy Quảng, n.d., p. 57) is an interaction between two species and belongs in the article on communities. An example of non-cyclic fluctuation appears in the article on [natural selection in Darwin's finches](/en/blog/chon-loc-tu-nhien-va-tien-hoa-loai-chim-se-darwin/).

### 6.3. How common is density dependence?

Brook and Bradshaw (2006) examined abundance time series for 1,198 species. Using multimodel inference, the median support for density-dependent models was 74.7–92.2%. Using classical hypothesis tests, density dependence was detected in only 32.6–49.8% of the series. When you cite this study, give both figures, because the result depends on the method.

### 6.4. Abiotic/biotic and density dependence are two different classifications

A common shortcut pairs abiotic factors with "density-independent" and biotic factors with "density-dependent." The classic example of the first group is a long, harsh winter that kills many insect-eating birds, rodents, reptiles and amphibians (Mai Sỹ Tuấn & Cù Huy Quảng, n.d., p. 58), at roughly the same death rate whether the population is large or small. Examples of the second group are competition within the species, cannibalism, parasitism and disease.

The pairing holds for the classic examples but is wrong in principle. Herrando-Pérez et al. (2012) describe density dependence as the way changes in population size affect demographic rates such as births and deaths, reflecting interactions like competition, cooperation, parasitism and predation; they counted more than 60 terms that have been used for this concept. Density dependence is a property of **how a factor acts**, not of **what kind of factor** it is. When food is plentiful, it has little effect on mortality; when it is scarce, each added individual shrinks everyone else's share, and the effect **grows with density**. Conversely, if there are only so many shelters from the cold, the denser the population, the higher the winter death rate: an abiotic factor can act in a density-dependent way too.

The fuller statement: **a factor acts in a density-dependent way when the birth or death rate it causes changes with population size; abiotic factors usually, but not always, act independently of density.**

## 7. Summary table and conclusion

**Table 7.1.** Five core ideas: the short version and a fuller statement

| Concept | Short version | Fuller statement | Main sources |
| --- | --- | --- | --- |
| Tolerance limits | Temperate → wider thermal range | In ectotherms, breadth increases with latitude; on land, mainly through the cold limit | Addo-Bediako et al. (2000); Sunday et al. (2011) |
| Ecological niche | Ecological space where a species persists | n-dimensional hypervolume; realized niche inside fundamental niche | Hutchinson (1957); Connell (1961) |
| Dispersion | Random is the middle ground | s²/x̄ ≈ 1, > 1, < 1; χ² test with sample size in mind | Lloyd (1967); Taylor (1961) |
| Minimum size | Below the minimum → extinction | Allee effect and random risk; MVP specific to each species | Shaffer (1981); Traill et al. (2007); Flather et al. (2011) |
| Population regulation | Abiotic = density-independent | Density dependence describes how a factor acts | Herrando-Pérez et al. (2012) |

All five short versions have a true core. What gets lost in the shortening is the condition: which organisms, which environment, which limit, what probability and what time frame. If you have plot counts from a real population, the code in the appendix gives you s²/x̄ and p in seconds; compare the result with a chart before you write a biological conclusion.

This article stops at single-species populations. Competition between species, predators and prey, and succession belong to [biological communities](/en/blog/quan-xa-sinh-vat/); energy flow and nutrient cycles belong to [ecosystems and the biosphere](/en/blog/he-sinh-thai-va-sinh-quyen/).

## Appendix: code to reproduce the numbers

The code below (Python 3, pandas, scipy) computes Table 4.1, the Σx² sensitivity check and the three growth curves in Figure 4. Replace the two count lists with plot counts to get the dispersion for each plot size.

```python
import math
import pandas as pd
from scipy import stats

# Weevils counted in each cup
round1 = [11, 13, 15, 9, 16, 12, 10, 11, 16, 9]
round2 = [12, 7, 10, 11, 9, 13, 11, 13]

def dispersion(x):
    """Variance-to-mean ratio and chi-square test."""
    s = pd.Series(x)
    n, m, v = len(s), s.mean(), s.var(ddof=1)   # sample s², divides by n - 1
    chi2 = (n - 1) * v / m
    return {"n": n, "x̄": m, "s²": v, "s²/x̄": v / m, "χ²": chi2, "df": n - 1,
            "p lower": stats.chi2.cdf(chi2, n - 1),   # tests for a shift toward uniform
            "p upper": stats.chi2.sf(chi2, n - 1)}    # tests for a shift toward clumped

table = pd.DataFrame({"Round 1": dispersion(round1), "Round 2": dispersion(round2),
                      "Pooled": dispersion(round1 + round2)}).T
print(table.round(3))

# Sensitivity: s² from the shortcut formula when Σx² is mis-added as 1891
n, total, total_sq = 10, 122, 1891
s2 = (total_sq - total**2 / n) / (n - 1)
print("Σx² = 1891 → s² =", round(s2, 2), "; s²/x̄ =", round(s2 / (total / n), 2))

# Per capita growth rate: logistic (c = 0), weak Allee (0 < c < 1), strong Allee (c > 1)
def g(N, r=0.5, K=100, c=0.0, d=15):
    return r * (1 - N / K) * (1 - c * math.exp(-N / d))

for N in (5, 20, 50, 100):
    print(N, round(g(N), 3), round(g(N, c=0.6), 3), round(g(N, c=3), 3))
print("Strong Allee threshold:", round(15 * math.log(3), 1))
```

## References

Addo-Bediako, A., Chown, S. L., & Gaston, K. J. (2000). Thermal tolerance, climatic variability and latitude. *Proceedings of the Royal Society of London. Series B: Biological Sciences, 267*(1445), 739–745. https://doi.org/10.1098/rspb.2000.1065

Begon, M., Townsend, C. R., & Harper, J. L. (2005). *Ecology: From individuals to ecosystems* (4th ed.). Blackwell Publishing.

Brook, B. W., & Bradshaw, C. J. A. (2006). Strength of evidence for density dependence in abundance time series of 1198 species. *Ecology, 87*(6), 1445–1451. https://doi.org/10.1890/0012-9658(2006)87[1445:SOEFDD]2.0.CO;2

Connell, J. H. (1961). The influence of interspecific competition and other factors on the distribution of the barnacle *Chthamalus stellatus*. *Ecology, 42*(4), 710–723. https://doi.org/10.2307/1933500

Courchamp, F., Berec, L., & Gascoigne, J. (2008). *Allee effects in ecology and conservation*. Oxford University Press. https://doi.org/10.1093/acprof:oso/9780198570301.001.0001

Courchamp, F., Clutton-Brock, T., & Grenfell, B. (1999). Inverse density dependence and the Allee effect. *Trends in Ecology & Evolution, 14*(10), 405–410. https://doi.org/10.1016/S0169-5347(99)01683-3

Deutsch, C. A., Tewksbury, J. J., Huey, R. B., Sheldon, K. S., Ghalambor, C. K., Haak, D. C., & Martin, P. R. (2008). Impacts of climate warming on terrestrial ectotherms across latitude. *Proceedings of the National Academy of Sciences, 105*(18), 6668–6672. https://doi.org/10.1073/pnas.0709472105

Flather, C. H., Hayward, G. D., Beissinger, S. R., & Stephens, P. A. (2011). Minimum viable populations: Is there a 'magic number' for conservation practitioners? *Trends in Ecology & Evolution, 26*(6), 307–316. https://doi.org/10.1016/j.tree.2011.03.001

Ghalambor, C. K., Huey, R. B., Martin, P. R., Tewksbury, J. J., & Wang, G. (2006). Are mountain passes higher in the tropics? Janzen's hypothesis revisited. *Integrative and Comparative Biology, 46*(1), 5–17. https://doi.org/10.1093/icb/icj003

Hassell, M. P., Lawton, J. H., & May, R. M. (1976). Patterns of dynamical behaviour in single-species populations. *Journal of Animal Ecology, 45*(2), 471–486. https://doi.org/10.2307/3886

Herrando-Pérez, S., Delean, S., Brook, B. W., & Bradshaw, C. J. A. (2012). Density dependence: An ecological Tower of Babel. *Oecologia, 170*(3), 585–603. https://doi.org/10.1007/s00442-012-2347-3

Holt, R. D. (2009). Bringing the Hutchinsonian niche into the 21st century: Ecological and evolutionary perspectives. *Proceedings of the National Academy of Sciences, 106*(Suppl. 2), 19659–19665. https://doi.org/10.1073/pnas.0905137106

Hutchinson, G. E. (1957). Concluding remarks. *Cold Spring Harbor Symposia on Quantitative Biology, 22*, 415–427. https://doi.org/10.1101/SQB.1957.022.01.039

Janzen, D. H. (1967). Why mountain passes are higher in the tropics. *The American Naturalist, 101*(919), 233–249. https://doi.org/10.1086/282487

Krebs, C. J. (2009). *Ecology: The experimental analysis of distribution and abundance* (6th ed.). Pearson Benjamin Cummings.

Lloyd, M. (1967). 'Mean crowding'. *Journal of Animal Ecology, 36*(1), 1–30. https://doi.org/10.2307/3012

MacArthur, R. H. (1958). Population ecology of some warblers of northeastern coniferous forests. *Ecology, 39*(4), 599–619. https://doi.org/10.2307/1931600

Mai Sỹ Tuấn (Chủ biên), & Cù Huy Quảng. (n.d.). *Tài liệu chuyên Sinh học THPT: Sinh thái học* [Specialized high school biology: Ecology] (Tái bản lần thứ năm). Nhà xuất bản Giáo dục Việt Nam.

Pearl, R., & Reed, L. J. (1920). On the rate of growth of the population of the United States since 1790 and its mathematical representation. *Proceedings of the National Academy of Sciences, 6*(6), 275–288. https://doi.org/10.1073/pnas.6.6.275

Shaffer, M. L. (1981). Minimum population sizes for species conservation. *BioScience, 31*(2), 131–134. https://doi.org/10.2307/1308256

Shelford, V. E. (1913). *Animal communities in temperate America*. University of Chicago Press. https://openlibrary.org/works/OL255457W

Stephens, P. A., Sutherland, W. J., & Freckleton, R. P. (1999). What is the Allee effect? *Oikos, 87*(1), 185–190. https://doi.org/10.2307/3547011

Sunday, J. M., Bates, A. E., & Dulvy, N. K. (2011). Global analysis of thermal tolerance and latitude in ectotherms. *Proceedings of the Royal Society B: Biological Sciences, 278*(1713), 1823–1830. https://doi.org/10.1098/rspb.2010.1295

Taylor, L. R. (1961). Aggregation, variance and the mean. *Nature, 189*(4766), 732–735. https://doi.org/10.1038/189732a0

Traill, L. W., Bradshaw, C. J. A., & Brook, B. W. (2007). Minimum viable population size: A meta-analysis of 30 years of published estimates. *Biological Conservation, 139*(1–2), 159–166. https://doi.org/10.1016/j.biocon.2007.06.011
