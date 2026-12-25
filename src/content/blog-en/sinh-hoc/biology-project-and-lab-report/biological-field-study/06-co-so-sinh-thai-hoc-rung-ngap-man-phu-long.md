---
title: >-
  Quadrats and Diversity Indices in the Phu Long Mangrove: Calculations and
  Limits
type: article
tags:
  - article
  - biology
  - ecology
  - biodiversity-index
  - mangrove
section: Sinh học
folder: Sinh học / Biology Project and Lab Report / Biological Field Study
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Sinh học/BV - 06 - Cơ sở sinh thái học -
  Rừng ngập mặn Phù Long (EN).md
url: /en/blog/co-so-sinh-thai-hoc-o-tieu-chuan-va-chi-so-da-dang/
topic: biology
updated: '2026-12-25'
date: '2026-12-25'
status: draft
order: 6
lang: en
translationUrl: /blog/co-so-sinh-thai-hoc-o-tieu-chuan-va-chi-so-da-dang/
translationTitle: 'Ô tiêu chuẩn và chỉ số đa dạng ở rừng ngập mặn Phù Long: cách tính và giới hạn'
description: >-
  How to lay out quadrats and compute density, the association coefficient V,
  Margalef, Shannon–Wiener and Sørensen in mangroves, with Python and caveats.
isIndex: false
---
Quadrats and five indices (density, the association coefficient V, Margalef, Shannon–Wiener and Sørensen) are the basic toolkit for describing a plant community such as the Phu Long mangrove in Cat Hai district, Hai Phong, on the coast of northern Vietnam. This tutorial works through each index by hand and in Python, using illustrative data built on species actually recorded at Phu Long. The two most common mistakes: Margalef uses ln N and is not capped at 1 (10 species and 100 individuals give 1.95), and V ≈ 0.41 over 10 quadrats is still not statistically significant. It is written for biology and environmental science students heading into field courses and for anyone new to quadrat-based plant surveys.

<div class="callout callout-note">
<p class="callout-title">Quick summary</p>

- Choose quadrat size by **absolute error** when the true count is known, and by the product of **variance × cost** when it is not.
- V is the φ coefficient of a 2×2 table; always test it ($\chi^2 = nV^2$ or Fisher) before calling two species "associated."
- Margalef: $(S-1)/\ln N$, not bounded by 1, and it shifts with N.
- Shannon: state nats or bits, and report $e^H$ and evenness J alongside it.
- Sørensen is sensitive to rare species that get missed.

</div>

<div class="callout callout-warning">
<p class="callout-title">Illustrative data</p>

The count tables use made-up numbers, not field counts. The only real data are two environmental readings from July 1, 2023 (section 8) and published figures.

</div>

## 1. Quadrats and the five indices: what each one answers

A quadrat is a frame of known area laid on the ground. Inside it, the surveyor counts or measures every individual of the target organism, then scales up the counts from many quadrats to estimate for the whole area.

A count table can answer five questions, one index per question (Table 1). Do not use one index to answer another's question: a high Shannon value does not necessarily mean many species, and a high Sørensen value does not mean similar densities.

**Table 1.** Five indices used with quadrat data

| Index | Question | Data needed |
| --- | --- | --- |
| Density | How many individuals per unit area? | counts per quadrat |
| V (φ) | Do two species tend to share quadrats? | presence/absence per quadrat |
| Margalef | How many species relative to individuals? | S, N |
| Shannon–Wiener | Richness and evenness combined | counts per species |
| Sørensen | How similar are two sites in species composition? | species lists |

The first two steps of the workflow below determine the quality of every number that follows.

```mermaid
flowchart TB
  A[Divide the area into zones from the waterline to the dike] --> B[Lay out trial quadrats in three sizes]
  B --> C[Choose a quadrat size]
  C --> D[Calculate how many quadrats you need]
  D --> E[Count by species in each quadrat, keep the raw table]
  E --> F1[Density and confidence interval]
  E --> F2[V and significance test]
  E --> F3[S, Margalef, Shannon, Sørensen]
```

## 2. Sampling design: quadrat size, number of quadrats and error

### 2.1. Three quadrat sizes and relative error

A design often used in field courses: try three quadrat sizes, five quadrats each, compute $\bar{x}$, extrapolate to the plot total $\hat{N}$, and pick the size with the smallest error. The error has to be an absolute value:

$$\text{Relative error} = \frac{|\hat{N} - N|}{N} \times 100\%$$

If you write $(1 - \hat{N}/N) \times 100\%$ instead, an overestimate comes out negative, and "pick the smallest number" then picks exactly the size that overestimates the most. Table 2 illustrates this on a 50 × 20 m plot (1,000 m²) assumed to hold exactly 300 *Kandelia candel* trees.

**Table 2.** Three quadrat sizes × five quadrats (illustrative data; true N = 300 trees)

| Quadrat | Counts in 5 quadrats | $\bar{x}$ | $s$ | $C_v$ | $\hat{N}$ | Absolute error | $1-\hat{N}/N$ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 2 × 2 m | 0, 3, 1, 0, 1 | 1.0 | 1.22 | 122% | 250 | 16.7% | +16.7% |
| 5 × 5 m | 9, 6, 11, 5, 8 | 7.8 | 2.39 | 31% | 312 | 4.0% | −4.0% |
| 10 × 10 m | 41, 22, 35, 30, 37 | 33.0 | 7.31 | 22% | 330 | 10.0% | −10.0% |

$\hat{N} = \bar{x}/a \times 1{,}000$; for example, 7.8/25 × 1,000 = 312 trees. By absolute error, the 5 × 5 m quadrat wins. With the signed version, the 10 × 10 m quadrat "wins" at −10% even though it is off by two and a half times as much. Data from a class exercise counting stored-grain beetles show the same thing: 26 cups held exactly 275 beetles, counting 10 cups gave an estimate of 317.2, an error of +15.3%, while the signed formula reports −15.3% ([sampling methods](/en/blog/phuong-phap-lay-mau/)).

### 2.2. When the true count is unknown

In the field almost nobody knows the true N, unless a small plot has been counted in full as a benchmark. Without a benchmark, Wiegert (1962), as presented by Krebs (1999), proposed choosing the size with the smallest product of (relative variance) × (relative cost), each scaled by the smallest value in the set. Variance has to be put on the same area basis ($s^2/a^2$), because for a fixed time budget the variance of mean density is proportional to $(s^2/a^2) \times$ (time per quadrat).

**Table 3.** Wiegert's criterion applied to Table 2 (time per quadrat is illustrative)

| Quadrat | $s^2/a^2$ | Relative variance | Min/quadrat | Relative cost | Product |
| --- | --- | --- | --- | --- | --- |
| 2 × 2 m | 0.0938 | 17.5 | 4 | 1 | 17.5 |
| 5 × 5 m | 0.0091 | 1.7 | 10 | 2.5 | 4.3 |
| 10 × 10 m | 0.0054 | 1 | 35 | 8.75 | 8.75 |

The 5 × 5 m quadrat has the smallest product. Small quadrats are cheap but noisy, since most of them are empty or hold a single tree ($C_v$ = 122%). Large quadrats are stable but slow, especially among prop roots. As the title of his paper shows, Wiegert built the criterion for grassland (grasses and forbs), so in a mangrove borrow only the principle and time your own trial quadrats.

### 2.3. How many quadrats you need

Five quadrats is a classroom convention, not a calculated sample size. The number of quadrats needed for a 95% confidence interval of about ± D (as a fraction of $\bar{x}$) is roughly:

$$n = \frac{4s^2}{D^2\bar{x}^2}$$

The 4 is 1.96² rounded. With D = 0.2, the 2 × 2 m quadrat needs 150 quadrats, the 5 × 5 m needs 10 and the 10 × 10 m needs 5. Multiplied by the time per quadrat, that is 600, 100 and 175 minutes, the same ranking as Table 3. When n is small, recheck with the t distribution and always round up.

### 2.4. What makes mangroves different

Mangrove trees grow in zones running from the waterline back to the dike, so quadrats should be stratified by zone or placed along transects perpendicular to the shore. The prop roots of *Rhizophora* make it hard to define "one individual": the main stem may stand outside the quadrat while the roots fall inside. Where quadrats cannot be laid out, the point-centred quarter method (PCQM) is an alternative, with the rules for ambiguous cases given by Dahdouh-Guebas and Koedam (2006). For structure, biomass or carbon, follow the CIFOR protocol (Kauffman & Donato, 2012). The 2008 survey at Phu Long used 10 × 10 m quadrats (Nguyễn Thị Minh Huyền et al., 2013).

## 3. Density and confidence interval

Density is the number of individuals per unit area: $\hat{D} = \bar{x}/a$, where $a$ is the area of one quadrat. The 5 × 5 m quadrat in Table 2 gives 7.8/25 = 0.312 trees/m², or 3,120 trees/ha. Report it with a 95% confidence interval: $\bar{x} \pm t_{0.975;\,n-1} \cdot s/\sqrt{n}$, with $s$ computed using n − 1 in the denominator. With n = 5 and t = 2.776, that gives 7.8 ± 2.96 trees per quadrat, or 3,120 ± 1,186 trees/ha ([parameter estimation](/en/blog/3-dac-trung-thong-ke-cua-mot-mau-va-uoc-luong-tham-so-cua-tong-the/)). The interval spans nearly ± 40%, so five quadrats are enough only for a rough description.

Three common mistakes: lumping seedlings with mature trees, not recording the diameter threshold that counts as "one tree," and forgetting to multiply by 10,000 when converting m² to hectares.

## 4. Association between two species: V is φ

### 4.1. The 2×2 table and the formula

For n quadrats, count how many fall into each of four cases: a (both A and B present), b (B only), c (A only), d (neither).

| | B present | B absent |
| --- | --- | --- |
| **A present** | a | c |
| **A absent** | b | d |

$$V = \frac{ad - bc}{\sqrt{(a+b)(c+d)(a+c)(b+d)}}, \quad -1 \le V \le 1$$

This is the φ correlation coefficient for two binary variables. V > 0 when the two species co-occur more often than chance would predict, and V < 0 when they avoid each other. Cole (1949) reviewed the ways of measuring interspecific association built on this table.

### 4.2. Test before you conclude

V ties directly to the $\chi^2$ test. From the algebraic definition of φ for a 2×2 table, $\chi^2 = nV^2$ with 1 degree of freedom. Illustrative example: 10 quadrats with a = 4, b = 1, c = 2, d = 3 give V = 0.408 and $\chi^2$ = 1.667 (p = 0.197), below the 3.84 threshold. The smallest expected frequency is only 2 (under 5), so use Fisher's exact test: p = 0.524. V is positive, but there is no evidence that the two species are associated ([hypothesis testing](/en/blog/kiem-dinh-gia-thiet-thong-ke-trong-nghien-cuu-sinh-hoc/)).

Setting $nV^2 \ge 3.84$ gives the critical V as $\sqrt{3.84/n}$: 0.876 for 5 quadrats, 0.620 for 10, 0.506 for 15 and 0.358 for 30.

### 4.3. Limits of V

According to Hurlbert (1969), the maximum value of association coefficients of this kind depends on how often each species occurs; he proposed a correction coefficient. In Figure 1, when species A occurs in 5 of 10 quadrats, V can reach 1 only if species B also occurs in exactly 5. If B occurs in just 2 quadrats, V can be at most 0.50, below the 0.620 threshold.

![Maximum V by the number of quadrats containing species B (n = 10, species A in 5 quadrats), computed from the formula](/vault-assets/bv-06-co-so-sinh-thai-hoc-rung-ngap-man-phu-1-en-50834f6b.webp)
**Figure 1.** Maximum V by the number of quadrats containing species B (n = 10, species A in 5 quadrats), computed from the formula. Dashed line: critical V at α = 0.05.

V also depends on the extent of the survey. Keep a, b and c the same and add 10 empty quadrats (d = 13), and V rises from 0.408 to 0.630 while Fisher's p drops to 0.014. Co-occurrence has not changed at all; the result turns "significant" only because more quadrats were placed where neither species lives. Quadrat size affects V too, so compare V across studies only when they used the same quadrat size and the same way of choosing where quadrats go.

## 5. Richness: the Margalef index

$$D_{Mg} = \frac{S - 1}{\ln N}$$

S is the number of species, N the total number of individuals in the sample and ln the natural logarithm. The index is non-negative and undefined when N ≤ 1 (Bittinger, 2020). It has no upper bound of 1: 10 species and 100 individuals give 9/ln 100 = 9/4.605 = 1.95. Using log₁₀ instead of ln gives 9/2 = 4.5, larger by a factor of ln 10 ≈ 2.303, and no longer comparable with studies that use ln.

The bigger problem is the dependence on N. Figure 2a simulates random draws from a hypothetical community of 30 species and 1,002 individuals, 1,000 times for each sample size. Mean $D_{Mg}$ is 2.94 at N = 10, rises to 5.16 at N = 100, then falls to 4.60 at N = 500 as the observed species count approaches 30 while ln N keeps growing. The community never changes, yet the mean index varies by a factor of almost 1.8.

![Sampling simulation (1,000 draws per N) from a hypothetical community of 30 species and 1,002 individuals](/vault-assets/bv-06-co-so-sinh-thai-hoc-rung-ngap-man-phu-2-en-2d6e9b15.webp)
**Figure 2.** Sampling simulation (1,000 draws per N) from a hypothetical community of 30 species and 1,002 individuals. (a) $D_{Mg}$ and observed species; (b) plug-in Shannon H, Chao–Shen corrected H and true H. Shaded bands: middle 95% of simulated values.

Gotelli and Colwell (2001) recommend comparing richness with species accumulation curves and rarefaction, which brings samples down to the same number of individuals; Hurlbert (1971) gave the formula for expected species number used to do this. If rarefaction is not an option, report S together with N, and use Margalef only when sites have similar N.

## 6. Diversity: the Shannon–Wiener index

$$H = -\sum_{i=1}^{S} p_i \ln p_i, \quad p_i = n_i/N$$

H is the entropy from Shannon's (1948) theory of communication. It measures how hard it is to guess the species of a randomly drawn individual. The unit is nats with ln and bits with log₂ (H in bits equals H in nats divided by ln 2). Pielou's evenness $J = H/\ln S$ runs from 0 to 1 and shows how evenly individuals are spread across species.

**Table 4.** Two illustrative sites, species names from the Phu Long mangrove plant list (Nguyễn Thị Minh Huyền et al., 2013); counts are hypothetical

| | Site A | Site B |
| --- | --- | --- |
| Counts | *Kandelia candel* 40, *Rhizophora stylosa* 25, *Aegiceras corniculatum* 20, *Avicennia lanata* 10, *Acanthus ilicifolius* 5 | *K. candel* 30, *R. stylosa* 30, *Sonneratia caseolaris* 10, *A. corniculatum* 10 |
| S; N | 5; 100 | 4; 80 |
| H (nats) | 1.415 | 1.255 |
| $e^H$ | 4.12 | 3.51 |
| J | 0.88 | 0.91 |
| $D_{Mg}$ | 0.87 | 0.69 |

For site A, $p$ = 0.40, 0.25, 0.20, 0.10, 0.05, so H = 0.367 + 0.347 + 0.322 + 0.230 + 0.150 = 1.415 nats (each term is $-p_i \ln p_i$), or 2.041 bits.

Jost (2006) argued that an entropy such as H is not itself "diversity" and should be converted into an effective number of species; for Shannon, that number is $e^H$. Site A has $e^H$ = 4.12, meaning it is as diverse as a community of 4.12 equally abundant species. Read this way, A is about 17% more diverse than B, while H differs by only 13%. B has the higher J despite its lower H: more even, but with fewer species. That is why S, H, $e^H$ and J should be reported together.

The second trap is small samples. Plug-in H, computed directly from observed frequencies, is biased low when some species have not been seen yet; Chao and Shen (2003) proposed a corrected estimator based on sample coverage. In Figure 2b the true H is 3.03 nats. Mean plug-in H is only 2.38 at N = 20 (about 21% low), 2.89 at N = 100 and 3.02 at N = 500, while Chao–Shen stays between 3.01 and 3.05 at every N.

## 7. Similarity between two sites: the Sørensen index

$$SI = \frac{2C}{A + B}$$

A and B are the numbers of species at each site, and C is the number they share. The two sites in Table 4 have 5 and 4 species with 3 in common, so SI = 6/9 = 0.67. SI runs from 0 (no shared species) to 1 (identical lists).

SI uses presence/absence only, so a rare species weighs as much as a dominant one, and missing a single rare species hits the result directly. If *Acanthus ilicifolius* actually grew at site B but the team did not find it, the true SI would be 2 × 4/(5 + 5) = 0.80 rather than 0.67. The chance of missing a species falls as more quadrats are added, so SI depends on sampling effort just as species richness does (Gotelli & Colwell, 2001): compare SI only between sites sampled with the same number and size of quadrats.

## 8. The Phu Long mangrove: context and two environmental readings

The mangrove forest of Phu Long commune lies at the mouth of the Lach Huyen estuary. A 2008–2009 survey found fairly high biodiversity, but both the area and the condition of the forest had declined sharply (Nguyễn Thị Minh Huyền et al., 2013). In 2008 the site covered 302 ha, of which 263.4 ha of forest had been enclosed in aquaculture ponds and 38.6 ha was natural forest. Before 1991 Phu Long had about 1,175 ha of mangroves; by 2003 only 431.8 ha remained, mostly because forest was cleared for ponds.

That study recorded 20 mangrove plant species, dominated by *K. candel* and *R. stylosa*. In stem and branch biomass, *Rhizophora* accounted for 47.3%, *Kandelia* 30.0%, *Avicennia lanata* 11.7% and *A. corniculatum* 11.0%. Local residents value the forest too: a survey of 235 households in 4 villages found a mean willingness to pay of about VND 327,792 per household per year for 5 mangrove environmental services (Pham et al., 2024).

A morning survey on July 1, 2023 (7:00–9:30 a.m., sunny), part of a field course on Cat Ba Island ([field course overview](/en/blog/tong-quan-thuc-tap-thien-nhien-cat-ba-2023/)), recorded two environmental readings (Table 5).

**Table 5.** Two environmental readings in the Phu Long mangrove, July 1, 2023

| Parameter | Value | Missing information |
| --- | --- | --- |
| Salinity | 1.2–1.3 | unit, instrument, location, tide stage |
| pH | 5.8 | water or soil, number of replicates |

Do not convert the salinity value on your own. The Practical Salinity Scale PSS-78 defines salinity through a conductivity ratio against a standard KCl solution (Lewis, 1980) and has no unit (IOC et al., 2011), whereas ‰ means parts per thousand by mass. A refractometer, a conductivity meter and a total dissolved solids (TDS) pen give numbers that differ in kind. Without the instrument and unit, 1.2–1.3 cannot be checked, and the 2013 paper did not publish salinity or pH for comparison.

A pH of 5.8 is slightly acidic, but it is unclear whether it was measured in tidal water, pore water or soil, so it only describes conditions at the time of the survey.

## 9. A minimal protocol for a mangrove survey

1. Stratify by zone from the waterline to the shore and record coordinates for every quadrat.
2. Record the threshold for "one individual" (diameter, height) and count seedlings separately.
3. Choose the quadrat size by absolute error or by Wiegert's criterion, then keep it fixed.
4. Calculate the number of quadrats from trial quadrats instead of defaulting to five.
5. Save the raw counts in long format (site, quadrat, species, individuals) as a CSV file.
6. Report S, N, H (nats or bits), $e^H$ and J; test V; record instrument, unit, location, depth, time, tide stage and number of replicates for every environmental reading.

The code below computes the indices from sections 4–7 from a long-format count table; the output matches Table 4 and the example in section 4.

```python
import math
import pandas as pd
from scipy.stats import fisher_exact

# Long-format count table: one row = one species at one site (illustrative data)
counts = pd.DataFrame({
    "site": ["A"] * 5 + ["B"] * 4,
    "species": ["Kandelia candel", "Rhizophora stylosa", "Aegiceras corniculatum",
                "Avicennia lanata", "Acanthus ilicifolius",
                "Kandelia candel", "Rhizophora stylosa", "Sonneratia caseolaris",
                "Aegiceras corniculatum"],
    "individuals": [40, 25, 20, 10, 5, 30, 30, 10, 10],
})

def indices(n):
    n = n[n > 0]
    N, S = n.sum(), len(n)
    p = n / N
    H = -(p * p.apply(math.log)).sum()          # nats (natural log)
    return pd.Series({"S": S, "N": N, "H": H, "e^H": math.exp(H),
                      "J": H / math.log(S), "D_Mg": (S - 1) / math.log(N)})

print(counts.groupby("site")["individuals"].apply(indices).unstack().round(3))

spp_A = set(counts.loc[counts.site == "A", "species"])
spp_B = set(counts.loc[counts.site == "B", "species"])
C = len(spp_A & spp_B)
print("Sørensen:", round(2 * C / (len(spp_A) + len(spp_B)), 3))

# Association of two species over 10 quadrats: a = both, b = B only, c = A only, d = neither
a, b, c, d = 4, 1, 2, 3
n = a + b + c + d
V = (a * d - b * c) / math.sqrt((a + b) * (c + d) * (a + c) * (b + d))
print("V =", round(V, 3), "| chi2 = n*V^2 =", round(n * V**2, 3),
      "| Fisher p =", round(fisher_exact([[a, c], [b, d]])[1], 3))
```

## 10. Conclusion

The five indices are tools for comparison, not a score for a forest: two values are comparable only when they come from the same quadrat size, the same sampling effort, the same log base and the same species identification. To tell whether the Phu Long mangrove is recovering or still declining relative to its 2008 baseline, the next survey needs a raw count table by quadrat and environmental readings with clear units and instruments. Intertidal crustaceans from the same ecosystem are covered in [the article on crustaceans](/en/blog/dong-vat-khong-xuong-song-duoi-nuoc-giap-xac-cua/).

## References

Bittinger, K. (2020). *abdiv: Alpha and beta diversity measures* (R package version 0.2.0) [Computer software]. https://doi.org/10.32614/CRAN.package.abdiv

Chao, A., & Shen, T.-J. (2003). Nonparametric estimation of Shannon's index of diversity when there are unseen species in sample. *Environmental and Ecological Statistics, 10*(4), 429–443. https://doi.org/10.1023/A:1026096204727

Cole, L. C. (1949). The measurement of interspecific association. *Ecology, 30*(4), 411–424. https://doi.org/10.2307/1932444

Dahdouh-Guebas, F., & Koedam, N. (2006). Empirical estimate of the reliability of the use of the Point-Centred Quarter Method (PCQM): Solutions to ambiguous field situations and description of the PCQM+ protocol. *Forest Ecology and Management, 228*(1–3), 1–18. https://doi.org/10.1016/j.foreco.2005.10.076

Gotelli, N. J., & Colwell, R. K. (2001). Quantifying biodiversity: Procedures and pitfalls in the measurement and comparison of species richness. *Ecology Letters, 4*(4), 379–391. https://doi.org/10.1046/j.1461-0248.2001.00230.x

Hurlbert, S. H. (1969). A coefficient of interspecific association. *Ecology, 50*(1), 1–9. https://doi.org/10.2307/1934657

Hurlbert, S. H. (1971). The nonconcept of species diversity: A critique and alternative parameters. *Ecology, 52*(4), 577–586. https://doi.org/10.2307/1934145

IOC, SCOR, & IAPSO. (2011). *The International Thermodynamic Equation of Seawater – 2010: A summary for policy makers* (IOC/BRO/2010/7). UNESCO. https://unesdoc.unesco.org/ark:/48223/pf0000193020

Jost, L. (2006). Entropy and diversity. *Oikos, 113*(2), 363–375. https://doi.org/10.1111/j.2006.0030-1299.14714.x

Kauffman, J. B., & Donato, D. (2012). *Protocols for the measurement, monitoring and reporting of structure, biomass and carbon stocks in mangrove forests*. Center for International Forestry Research (CIFOR). https://doi.org/10.17528/cifor/003749

Krebs, C. J. (1999). *Ecological methodology* (2nd ed.). Benjamin/Cummings.

Lewis, E. L. (1980). The practical salinity scale 1978 and its antecedents. *IEEE Journal of Oceanic Engineering, 5*(1), 3–8. https://doi.org/10.1109/JOE.1980.1145448

Nguyễn Thị Minh Huyền, Nguyễn Thị Thu, Đỗ Mạnh Hào, Lê Thị Thanh, & Đỗ Văn Quân. (2013). Góp phần nghiên cứu thực trạng hệ sinh thái rừng ngập mặn Phù Long (Cát Hải – Hải Phòng) [Contribution to the study of the current state of the Phu Long mangrove ecosystem (Cat Hai, Hai Phong)]. *Tạp chí Khoa học và Công nghệ Biển, 13*(1), 41–50. https://doi.org/10.15625/1859-3097/13/1/3505

Pham, T. T., Nguyen, T. H., & Luu, Q. D. (2024). Households' willingness-to-pay for mangrove environmental services: Evidence from Phu Long, Northeast Vietnam. *Trees, Forests and People, 15*, 100474. https://doi.org/10.1016/j.tfp.2023.100474

Shannon, C. E. (1948). A mathematical theory of communication. *Bell System Technical Journal, 27*(3), 379–423. https://doi.org/10.1002/j.1538-7305.1948.tb01338.x

Wiegert, R. G. (1962). The selection of an optimum quadrat size for sampling the standing crop of grasses and forbs. *Ecology, 43*(1), 125–129. https://doi.org/10.2307/1932047
