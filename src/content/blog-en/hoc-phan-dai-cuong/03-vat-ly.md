---
title: 'Measurement Uncertainty with the GUM: Free-Fall g and Biology Lab Reports'
type: article
tags:
  - article
  - university-courses
  - physics
  - metrology
  - measurement-uncertainty
section: Học phần đại cương
folder: Học phần đại cương
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Học phần đại cương/BV - 03 - Vật lý
  (EN).md
url: /en/blog/vat-ly-dai-cuong-co-nhiet-dien-quang/
topic: university-courses
updated: '2026-12-26'
date: '2026-12-26'
status: draft
order: 3
lang: en
translationUrl: /blog/vat-ly-dai-cuong-co-nhiet-dien-quang/
translationTitle: >-
  Sai số và độ không đảm bảo đo theo GUM: đo g bằng rơi tự do, áp dụng cho Sinh
  học
description: >-
  Type A, Type B and propagated uncertainty per the GUM, worked through a
  free-fall g measurement, then applied to enzyme reports: SD, SE, U and k.
isIndex: false
---
To write "result ± error" correctly in a lab report, you need three tools from the Guide to the Expression of Uncertainty in Measurement (GUM, JCGM 100:2008): Type A evaluation with $s/\sqrt n$, Type B evaluation with $a/\sqrt3$, and the propagation law that adds components in quadrature (Joint Committee for Guides in Metrology [JCGM], 2008a). When you measure the acceleration due to gravity by free fall, $g = 2h/t^2$, the exponent 2 makes time account for almost all of the variance: 10 simulated drops from 1.000 m give $g = 9.711$ m/s², a standard uncertainty of 0.024 m/s², and time contributes 98.6 %. The result sits more than three standard uncertainties away from GRS80 normal gravity at the latitude of Hanoi (9.787 m/s²). That comparison is what exposes a 2 ms trigger delay that the ± figure cannot capture on its own. This article is for biology and pharmacy students writing lab reports: it walks through 6 steps on the $g$ example, then applies them to amylase and lipase assays.

<div class="callout callout-summary">
<p class="callout-title">Quick summary</p>

- Error (result minus true value) cannot be known; uncertainty can be calculated.
- Type A: $u(\bar q) = s/\sqrt n$ with $n - 1$ degrees of freedom. Type B: if you only know bounds $\pm a$, $u = a/\sqrt3$; for a resolution $\delta x$, $u \approx 0.29\,\delta x$.
- Power-law products $y = c\,x_1^{p_1}x_2^{p_2}\cdots$: add the terms $p_i\,u(x_i)/x_i$ in quadrature.
- Report $y \pm U$ together with $k$; with only 3 replicates, the 95 % value of $k$ is 4.30, not 2.
- $\pm U$ contains only the sources you listed; compare with a reference value to catch systematic error.

</div>

## 1. Error, uncertainty and the words people mix up

**Error**, in the GUM, is the result of a measurement minus the true value of the measurand (JCGM, 2008a, B.2.19). The International Vocabulary of Metrology (VIM) restates it as measured value minus a **reference value** (JCGM, 2012, 2.16). **Measurement uncertainty** is a non-negative parameter characterizing the dispersion of the values attributed to the measurand, based on the information used (JCGM, 2012, 2.26). Error is a specific number that cannot be known. Uncertainty is the width of the range the value is believed to lie in, and it can be calculated.

The GUM handles **systematic error** and **random error** in its own way. A known systematic effect, such as a balance whose zero is off by 0.02 g, must be **corrected**: subtract 0.02 g. Only the remaining doubt about that correction goes into the uncertainty (JCGM, 2008a, 3.2). Instrument resolution leaves nothing to subtract: the true value lies somewhere within one scale division, so it is an uncertainty component, evaluated as Type B (section 4).

**Type A** and **Type B** are two *methods of evaluation*, not two *kinds of error* (JCGM, 2008a, 3.3.4). Type A uses statistics on repeated readings; Type B uses every other kind of information. Both produce a standard uncertainty, that is, a standard deviation.

Three more words describe the quality of a measurement: **precision** is how close repeated readings are to each other, **trueness** is how close the mean of infinitely many readings is to a reference value, and **accuracy** is how close a single measured value is to the true value (JCGM, 2012, 2.13–2.15). A tight cluster of arrows that misses the bullseye is precise but not true, like the $g$ example in section 6.

## 2. The 6-step procedure

Every example in this article follows the same procedure, condensed from sections 4–7 of the GUM (JCGM, 2008a).

```mermaid
flowchart TB
    A["1. Write the measurement model<br/>y = f(x₁, …, x_N)"] --> B["2. List the sources<br/>of uncertainty"]
    B --> C["3. Type A<br/>u = s/√n"]
    C --> D["4. Type B<br/>u = a/√3 or 0.29·δx"]
    D --> E["5. Propagate<br/>u_c, U = k·u_c"]
    E --> F["6. Report and compare<br/>y ± U, k, n, SI units"]
```

Step 1 is often rushed, yet the measurement model decides which quantities appear and with which exponents. Step 6 means writing the result and comparing it with a reference value when one exists. Sections 3–5 cover steps 3–5; section 6 puts everything together in one experiment.

## 3. Type A evaluation: from repeated readings

Take $n$ independent readings of a quantity $q$; the best estimate is the mean $\bar q$. The spread of the individual readings is the **experimental standard deviation**

$$s(q_k) = \sqrt{\frac{1}{n-1}\sum_{k=1}^{n}(q_k - \bar q)^2},$$

and the standard uncertainty of the mean is

$$u(\bar q) = \frac{s(q_k)}{\sqrt n}, \qquad \nu = n - 1$$

(JCGM, 2008a, 4.2.1–4.2.3, 4.2.6). $u(\bar q)$ is exactly the standard error of the mean (SE) (Farrance & Frenkel, 2012).

The SD tells you how much a single reading varies; the SE tells you how well the mean is pinned down. Take more readings and the SD stays about the same, while the SE shrinks with $\sqrt n$. Figure 1 shows three ways of writing ± for the same 10 simulated fall-time readings: ± SD is the widest, ± SE the narrowest, ± U in between. That is why a figure caption has to say what the error bars are and what $n$ is (Cumming et al., 2007).

![The same 10 fall-time readings from 1.000 m (simulated data), three ways to write ±](/vault-assets/bv-03-vat-ly-1-en-b358c42e.webp)
*Figure 1. The same 10 fall-time readings from 1.000 m (simulated data), three ways to write ±. SD = 1.73 ms; SE = 0.55 ms; U = 1.24 ms with $k = t_{95}(9) = 2.26$.*

High-school physics in Vietnam teaches a different calculation: take the **mean absolute deviation** $\overline{\Delta A} = \frac1n\sum|A_i - \bar A|$, add the instrument error, and write $A = \bar A \pm \Delta A$ (Tuyensinh247, n.d.). This number is not divided by $\sqrt n$, so it barely shrinks whether you take 10 readings or 100: it is a cautious bound for a single reading, not the uncertainty of the mean.

When $n$ is small, the degrees of freedom set the coverage factor. With 3 replicates, $\nu = 2$ and the $t$ value for a 95 % interval is 4.30 (JCGM, 2008a, Table G.2), more than double the familiar 2; with 10 readings, $t_{95}(9) = 2.26$. See also [confidence interval estimation](/en/blog/3-dac-trung-thong-ke-cua-mot-mau-va-uoc-luong-tham-so-cua-tong-the/).

## 4. Type B evaluation: when you cannot repeat the reading

Measuring the drop height once with a ruler is enough; what you need to know is how far the ruler can be trusted. Information for Type B can come from calibration certificates, manufacturer specifications, resolution, earlier measurement data, or knowledge of the instrument (JCGM, 2008a, 4.3.1; Taylor & Kuyatt, 1994).

When all you know is that the value lies within $\pm a$ of the reading, with no reason to think any point is more likely, assume a **rectangular distribution** and

$$u = \frac{a}{\sqrt3}$$

(JCGM, 2008a, 4.3.7). A digital display with resolution $\delta x$ puts the true value within $\pm\delta x/2$, so $u = \delta x/\sqrt{12} \approx 0.29\,\delta x$ (JCGM, 2008a, F.2.2.1).

The Vietnamese high-school convention "take the instrument error as half the smallest division, or one smallest division" (Tuyensinh247, n.d.) is really a choice of the bound $a$. The GUM goes on to divide by $\sqrt3$ to get a standard deviation, which can then be combined with the Type A $s/\sqrt n$.

A rule that is easy to forget: **do not count a source twice**. If an effect already shows up in the spread of the repeated readings, do not add a separate Type B component for it (JCGM, 2008a, 4.3.10).

A tape measure marked in 1 mm, read to the nearest mark: $a = 0.5$ mm, $u = 0.5/\sqrt3 \approx 0.29$ mm. A hand stopwatch that displays 0.01 s: the resolution component is only about 0.003 s, far smaller than the scatter caused by the timer's reaction. That is the case for a photogate or a phone sensor; Vogt and Kuhn (2012) describe how to analyze free fall with a smartphone accelerometer in the classroom.

## 5. The law of propagation of uncertainty

An indirect measurement computes $y$ from a model $y = f(x_1, \dots, x_N)$. When the inputs are uncorrelated, the **combined standard uncertainty** is

$$u_c^2(y) = \sum_{i=1}^{N}\left(\frac{\partial f}{\partial x_i}\right)^2 u^2(x_i)$$

(JCGM, 2008a, 5.1.2). The partial derivatives are called **sensitivity coefficients**. Correlated inputs add covariance terms (JCGM, 2008a, 5.2).

Most laboratory models are power-law products $y = c\,x_1^{p_1}x_2^{p_2}\cdots x_N^{p_N}$, and the formula reduces to a relative form

$$\left[\frac{u_c(y)}{y}\right]^2 = \sum_{i=1}^{N}\left[p_i\,\frac{u(x_i)}{x_i}\right]^2$$

(JCGM, 2008a, 5.1.6; Farrance & Frenkel, 2012). This is the quadrature version of the high-school rule "the relative error of a product or quotient equals the sum of the relative errors" (Tuyensinh247, n.d.). A quantity raised to the power 2 counts double.

Why add in quadrature? For independent inputs, variances add and standard deviations do not; equation 5.1.2 is simply a sum of variances. A linear sum corresponds to every component deviating by its maximum in the same direction, which rarely happens when they are independent (Taylor, 1997, section 3.5); since $\sqrt{a^2 + b^2} \le a + b$, it is an upper bound. Figure 2 shows the size of the gap. When one component dominates, the two sums are almost equal; when the two components are equal, the linear sum is $\sqrt2 \approx 1.41$ times larger.

![Ratio of the linear sum to the quadrature sum of two components a ge b, as a function of b/a](/vault-assets/bv-03-vat-ly-3-en-fd141a5c.webp)
*Figure 2. Ratio of the linear sum to the quadrature sum of two components $a \ge b$, as a function of $b/a$. Red dot: the $g$ example in section 6, where the height component is only 0.12 times the time component.*

To report an interval with a higher coverage probability, multiply by a **coverage factor** $k$ to get the **expanded uncertainty** $U = k\,u_c$. The usual choice is $k = 2$, which gives an interval of roughly 95 % when the distribution of $y$ is close to normal and the effective degrees of freedom are large enough (JCGM, 2008a, 6.2–6.3). When a Type A component with few degrees of freedom dominates, compute the **effective degrees of freedom** with the Welch–Satterthwaite formula and take $k = t_{95}(\nu_{eff})$ (JCGM, 2008a, G.4).

The GUM allows two ways to write the result: $g = (9.711 \pm 0.053)$ m/s² with a note saying which $k$ gives $U$, or $g = 9.711(24)$ m/s², where the number in parentheses is the standard uncertainty in units of the last two digits (JCGM, 2008a, 7.2.2, 7.2.4; Bureau International des Poids et Mesures [BIPM], 2019, §5.4.5). Keep at most two significant digits in the uncertainty and round the result to the same decimal place (JCGM, 2008a, 7.2.6). For strongly nonlinear models, the whole distribution can be propagated with a Monte Carlo method (JCGM, 2008b).

## 6. Worked example: measuring $g$ by free fall

The example uses **simulated** data from the code in the appendix: the true $g$ is 9.787 m/s², each fall time varies randomly with a standard deviation of 2 ms, and the timer has a fixed 2 ms trigger delay that the experimenter does not know about.

**Step 1, measurement model.** An object released from rest, ignoring air resistance, falls a distance $h = \tfrac12 g t^2$, so $g = 2h/t^2$. This is a power-law product with $p_h = 1$, $p_t = -2$.

**Step 2, list the sources.** Height: ruler resolution. Time: scatter, timer resolution, trigger delay. Model: air resistance, initial velocity. The delay and the model terms are systematic effects; if they cannot be estimated, discuss them in the report.

**Step 3, Type A for $t$.** Ten drops from $h = 1.000$ m give (ms): 452.5; 454.5; 450.3; 456.8; 455.3; 453.5; 453.4; 454.7; 453.5; 453.6. Mean $\bar t = 453.81$ ms, $s = 1.73$ ms, $u(\bar t) = 1.73/\sqrt{10} = 0.546$ ms, $\nu = 9$. The timer's 0.1 ms resolution already shows up in the scatter, so it is not added again.

**Step 4, Type B for $h$.** Ruler marked in 1 mm: $u(h) = 0.5\ \text{mm}/\sqrt3 = 0.29$ mm.

**Step 5, propagate.**

$$\frac{u_c(g)}{g} = \sqrt{\left[\frac{u(h)}{h}\right]^2 + \left[2\,\frac{u(\bar t)}{\bar t}\right]^2} = \sqrt{(2.9\times10^{-4})^2 + (2.41\times10^{-3})^2} = 2.43\times10^{-3}.$$

With $g = 2 \times 1.000/0.453\,81^2 = 9.711$ m/s², $u_c(g) = 0.024$ m/s². Table 1 collects the numbers into an **uncertainty budget**.

**Table 1.** Uncertainty budget for $g = 2h/t^2$ (simulated data)

| Quantity | Value | Evaluation | $u(x_i)$ | $p_i$ | $\lvert p_i\rvert u(x_i)/x_i$ | Share |
| --- | --- | --- | --- | --- | --- | --- |
| $h$ | 1.000 m | Type B, rectangular, $a = 0.5$ mm | 0.29 mm | 1 | $2.9\times10^{-4}$ | 1.4 % |
| $\bar t$ | 453.81 ms | Type A, $n = 10$ | 0.546 ms | −2 | $2.41\times10^{-3}$ | 98.6 % |
| $g$ | 9.711 m/s² | Combined | 0.024 m/s² | | $2.43\times10^{-3}$ | 100 % |

To measure $g$ better, improve the timing; a better ruler would hardly help. The effective degrees of freedom are about 9.3, almost all from $t$, so $k = t_{95}(9) \approx 2.26$ and

$$g = (9.711 \pm 0.053)\ \text{m/s}^2,\quad k = 2.26,\ \text{coverage probability approximately 95 \%}.$$

**Compared with other ways of combining.** A linear sum gives 0.026 m/s², only 11 % more than the quadrature sum because one component dominates (red dot in Figure 2). The high-school method, which takes the mean absolute deviation of 1.21 ms plus one division of the timer (1 ms) and of the ruler (1 mm), gives $\Delta g = 0.104$ m/s², twice $U$.

**Step 6, compare with a reference value.** $g_n = 9.806\,65$ m/s² is **standard acceleration of gravity**, a conventional value that is exact by definition (National Institute of Standards and Technology [NIST], n.d.-b; Thompson & Taylor, 2008), not $g$ at any particular place. The GRS80 reference system gives normal gravity on the ellipsoid as a function of latitude $\varphi$ through Somigliana's formula

$$\gamma(\varphi) = \gamma_e\,\frac{1 + k_s\sin^2\varphi}{\sqrt{1 - e^2\sin^2\varphi}},$$

with $\gamma_e = 9.780\,326\,7715$ m/s², $k_s = 0.001\,931\,851\,353$, $e^2 = 0.006\,694\,380\,022\,90$ (Moritz, 2000). At Hanoi's latitude of about 21.03° N, $\gamma \approx 9.787$ m/s², about 0.02 m/s² below $g_n$. This is the value on the ellipsoid, without corrections for elevation or local gravity anomalies.

The test: is $|g_{meas} - g_{ref}| \le U$? Here $|9.711 - 9.787| = 0.076$ m/s², larger than $U = 0.053$ m/s² and about 3.2 times $u_c$. The result is precise but not true. The 2 ms delay makes $\bar t$ longer, and because $g \propto t^{-2}$, the relative deviation in $g$ is twice the relative deviation in $t$. More repeats will not reveal the delay, since every drop carries the same delay: it shifts the mean without increasing $s$. Only a comparison with an independent value catches it, and that value has to be the local $g$, not $g_n$.

**Variant: measuring at several heights.** If the delay $\delta$ is constant, the measured time is $t = \delta + \sqrt{2/g}\,\sqrt h$, linear in $\sqrt h$. Fit a straight line of $t$ against $\sqrt h$ by least squares (see [correlation and regression](/en/blog/tuong-quan-va-hoi-quy/) and the linear algebra part of [Mathematics](/en/blog/toan-hoc-dai-so-tuyen-tinh-giai-tich-xac-suat-thong-ke/)): the slope gives $g = 2/(\text{slope})^2$ and the intercept gives the delay. With 8 heights from 0.25 to 2.00 m and 10 drops at each (simulated), the regression gives $g = (9.805 \pm 0.067)$ m/s² with $k = 2$ ($\nu = 78$, so $k = 2$ is adequate) and a delay of $2.7 \pm 0.8$ ms (Figure 3). This time $|9.805 - 9.787| = 0.018$ m/s², within $U$. The price is a larger $U$, because one more parameter has to be estimated. Fitting $h$ against $t^2$ through the origin does not fix the delay: the same data give $g = 9.711$ m/s².

![Fall time against sqrt h at 8 heights, 10 drops each (simulated data)](/vault-assets/bv-03-vat-ly-2-en-76d9b53e.webp)
*Figure 3. Fall time against $\sqrt h$ at 8 heights, 10 drops each (simulated data). The intercept estimates the trigger delay; the slope gives $g$. The ± SD bars are smaller than the markers.*

**Simple pendulum.** The model $g = 4\pi^2L/T^2$ also has an exponent of −2 on the period. Timing 20 consecutive periods and dividing by 20 cuts the uncertainty from starting and stopping the clock by a factor of 20; period-to-period variation does not shrink that way. If the bob is a solid sphere of radius $r$, the pendulum is really a physical pendulum and needs a small systematic correction, on the order of $10^{-4}$ relative for $r = 2$ cm and $L = 1$ m.

## 7. SI units and how to write quantity values

According to the SI Brochure, the value of a quantity is the product of a number and a unit, so a space separates the number from the unit symbol (BIPM, 2019, §5.4.3). The decimal marker is either a point or a comma on the line, under Resolution 10 of the 22nd General Conference on Weights and Measures (CGPM) in 2003; long numbers are grouped in threes with thin spaces, never with points or commas (BIPM, 2019, §5.4.4). Hence "101 325 Pa" and "6 894.757 Pa". Unit symbols are lowercase unless the unit is named after a person (BIPM, 2019, §5.2): kg, not Kg, but Pa because the unit is named after Pascal.

Pressure shows the non-SI unit problem clearly. The bar appears in Table 8 of the SI Brochure (BIPM, 2019); the standard atmosphere, technical atmosphere, torr and psi are not SI units, and their conversion factors come from NIST Special Publication 811 (Thompson & Taylor, 2008). Table 2 gives each unit in Pa; to convert between any two units, divide one value by the other, for example 1 atm = 101 325/133.322 ≈ 760 torr.

**Table 2.** Some pressure units expressed in pascals

| Unit | Symbol | Value in Pa | SI unit |
| --- | --- | --- | --- |
| pascal | Pa | 1 (= 1 N/m²) | Yes |
| bar | bar | $10^5$ (= 0.1 MPa) | No, accepted for use with the SI |
| technical atmosphere | at (kgf/cm²) | 98 066.5 | No |
| standard atmosphere | atm | 101 325 | No |
| torr | Torr | 101 325/760 ≈ 133.322 | No |
| pound-force per square inch | psi | ≈ 6 894.757 | No |

The torr and the millimeter of mercury (mmHg) are often treated as equal, but they are only **approximately equal**. The torr is 1/760 atm (≈ 133.322 368 Pa), while the conventional mmHg is derived from a conventional density of mercury and $g_n$. NIST SP 811 lists both as 1.333 224 × 10² Pa (Thompson & Taylor, 2008); they differ only beyond the seventh significant digit, by less than one part per million. Physiology uses mmHg for blood pressure; chemistry uses atm, bar or kPa for partial pressures in $K_p$ (see [Chemistry](/en/blog/hoa-hoc-hoa-dai-cuong-hoa-phan-tich-hoa-huu-co/)).

The parentheses notation is easy to spot in physical constants: the CODATA 2022 Newtonian constant of gravitation is $G = 6.674\,30(15)\times10^{-11}$ m³ kg⁻¹ s⁻² (NIST, n.d.-a); the $6.67\times10^{-11}$ in textbook problems is a rounded value. By contrast, $g_n = 9.806\,65$ m/s² has no parentheses because it is exact by convention.

## 8. Applying this to biology lab reports

The two examples below have no reference value, so the focus is on steps 2–5: putting each source where it belongs.

### 8.1. Amylase activity by the Wohlgemuth method

The Wohlgemuth method uses a twofold dilution series and finds the most dilute tube that still clears the starch–iodine color (see [enzyme detection and amylase activity](/en/blog/dinh-tinh-va-xac-dinh-hoat-do-cua-enzyme/)). In one lab session, five groups on the same shift reported 16, 8, 16, 16 and 4 units: mean 12, SD ≈ 5.7 on the linear scale. The scale is geometric, so it is more natural to work on the $\log_2$ scale (number of dilution steps): 4, 3, 4, 4, 2; mean 3.4, SD ≈ 0.89 steps, SE ≈ 0.40 steps.

**The resolution is one dilution step.** The true endpoint lies somewhere between the last tube that clears and the next one, so the reported number is the lower bound of an interval exactly one step wide. A Type B evaluation with a rectangular distribution gives $u = 1/\sqrt{12} \approx 0.29$ steps (JCGM, 2008a, 4.3.7, F.2.2.1), a multiply-or-divide factor of $2^{0.29} \approx 1.22$. Because the reported number is always the lower bound, the best estimate is the center of the interval, half a step higher: a known systematic correction. If every group lands on the same tube, $s = 0$ but the uncertainty is still 0.29 steps. Once the groups are spread over several tubes, the scatter already contains part of that effect; adding it on mechanically risks counting it twice (JCGM, 2008a, 4.3.10).

**Blunders are not part of the uncertainty.** One group had a non-monotonic color series, with a more dilute tube giving colors out of order. That is a procedural mistake, not random variation, and uncertainty is not meant to account for such mistakes (JCGM, 2008a, 3.4.7). Record it, exclude it or repeat the run; do not fold it into the SD. Without that group, the other four have a mean of 3.75 steps, SD 0.50, SE 0.25, at most one step apart, exactly the resolution. Adding the half-step correction, the geometric mean is about $2^{4.25} \approx 19$ units.

**Systematic bias cannot be quantified by statistics.** The Wohlgemuth unit is defined at 37 °C, while the session incubated at 50 °C. No number of repeats tells you how far the result shifts because of that; it has to be raised in the discussion.

### 8.2. Lipase activity with p-NPP

The p-NPP method measures the p-nitrophenol released by lipase (see [lipase activity with p-NPP](/en/blog/hoat-do-enzyme/)). If the p-nitrophenol concentration is read from a standard curve with slope $m$ (absorbance per unit concentration), the activity is

$$\text{Activity} = \frac{\Delta A}{m}\cdot\frac{V_{total}\cdot D}{t\cdot V_{sample}},$$

where $\Delta A$ is the absorbance difference between sample and blank, $V_{total}$ the reaction volume, $D$ the dilution factor, $t$ the incubation time and $V_{sample}$ the volume of enzyme solution. If you use the molar absorption coefficient $\varepsilon$ instead of a standard curve, $m$ is replaced by $\varepsilon\,l$, where $l$ is the cuvette path length in the Beer–Lambert law; leave out $l$ or $V_{sample}$ and the result will not come out in µmol/min per mL of enzyme. Both forms are power-law products with exponents ±1, so GUM 5.1.6 applies directly (JCGM, 2008a; Farrance & Frenkel, 2012).

Table 3 uses **assumed** relative uncertainties, only to illustrate how the budget is built.

**Table 3.** Illustrative budget for lipase activity (assumed values)

| Input | Evaluation | $u(x_i)/x_i$ | Share |
| --- | --- | --- | --- |
| $\Delta A$ | Type A, 3 replicates | 2.5 % | 61 % |
| Slope $m$ | From standard-curve regression | 1.5 % | 22 % |
| $V_{sample}$ | Type B, pipette specification | 1.0 % | 10 % |
| $V_{total}$ | Type B, pipette specification | 0.8 % | 6 % |
| $t$ (30 min ± 10 s) | Type B, rectangular | 0.32 % | 1 % |
| Activity | Combined | 3.2 % | 100 % |

A linear sum of the same numbers gives 6.1 %, nearly double, because no component dominates. More replicates of $\Delta A$ pay off more than a better pipette. When you report an activity table as "mean ± …", state whether it is SD or SE, what $n$ is, and whether the 3 readings are technical replicates on one enzyme solution or 3 independent experiments (Cumming et al., 2007). These details belong in Materials and methods (see [research methods](/en/blog/phuong-phap-nghien-cuu-khoa-hoc-quy-trinh-7-buoc-va-cau-truc-bai-bao/)); the Eurachem/CITAC guide has many worked examples for analytical measurements (Ellison & Williams, 2012).

## 9. Common pitfalls

1. Writing "± SD" without giving $n$, or counting technical replicates as $n$ (Cumming et al., 2007).
2. Too many digits: $g = 9.711\,38 \pm 0.053$ m/s². Keep at most two significant digits in the uncertainty and round the result to match (JCGM, 2008a, 7.2.6).
3. Counting a source twice, such as adding the timer resolution on top of a scatter that already includes it (JCGM, 2008a, 4.3.10).
4. Using $k = 2$ with only 3 replicates; $t_{95}(2) = 4.30$ (JCGM, 2008a, Table G.2).
5. Using $g_n = 9.806\,65$ m/s² as the local $g$.
6. Wrong unit symbols or a missing space: "9.8m/s2", "5 Kg", "101 325 pa" (BIPM, 2019).

## 10. Conclusion

The number after ± only means something when the reader knows whether it is SD, SE or $U$, and with which $k$ and $n$. In both examples the budget points to the part worth fixing: the timing for $g = 2h/t^2$, the dilution step for Wohlgemuth. The $g$ example also shows the limit of the method. The uncertainty contains only the sources you listed; the rest shows up only when you compare with an independent reference value.

For your next lab report, write the measurement model before calculating anything, build a budget like Table 1, and state what ± means along with $n$ and $k$. The next article in the series, [electricity and optics](/en/blog/dien-va-quang-chep-tu-anh-chup-bang-lop-vat-ly-dai-cuong/), reuses this procedure for cell membrane capacitance.

## Appendix: code that recomputes every number

The code below (Python 3, numpy, scipy) regenerates the simulated data and every number in sections 3, 6 and 8.1.

```python
import math
import numpy as np
from scipy import stats

# 1. Simulation: true g 9.787 m/s², 2 ms trigger delay, 2 ms SD per reading
rng = np.random.default_rng(2026)
G_TRUE, DELAY, SD_T = 9.787, 0.002, 0.002
h = 1.000                                   # m
t = np.round(np.sqrt(2*h/G_TRUE) + DELAY + rng.normal(0, SD_T, 10), 4)

# 2. Type A for t, Type B for h (1 mm ruler -> a = 0.5 mm)
n, tbar, s = len(t), t.mean(), t.std(ddof=1)
u_t = s / math.sqrt(n)
u_h = 0.0005 / math.sqrt(3)

# 3. Propagation for g = 2h/t^2 (GUM 5.1.6, exponent of h is 1, of t is -2)
g = 2*h / tbar**2
r_h, r_t = u_h/h, 2*u_t/tbar
u_c = g * math.hypot(r_h, r_t)
nu_eff = (r_h**2 + r_t**2)**2 / (r_t**4/(n - 1))   # Welch–Satterthwaite
print(f"mean t = {tbar*1000:.2f} ms, s = {s*1000:.2f} ms, u(t) = {u_t*1000:.3f} ms")
print(f"g = {g:.3f} m/s², u_c = {u_c:.3f}, U(k=2) = {2*u_c:.3f}")
print(f"variance share of t = {r_t**2/(r_h**2 + r_t**2):.1%}, nu_eff = {nu_eff:.1f}")
print(f"linear sum = {g*(r_h + r_t):.3f}")
# High-school method: mean absolute deviation + one division (1 ms timer, 1 mm ruler)
dt = np.mean(np.abs(t - tbar)) + 0.001
print(f"high-school method: Δt = {dt*1000:.2f} ms, Δg = {g*(0.001/h + 2*dt/tbar):.3f}")

# 4. Compare with GRS80 normal gravity at 21.03° N (Somigliana formula)
ge, k, e2 = 9.7803267715, 0.001931851353, 0.00669438002290
sphi2 = math.sin(math.radians(21.03))**2
g_ref = ge*(1 + k*sphi2) / math.sqrt(1 - e2*sphi2)
print(f"g_ref = {g_ref:.3f}, difference = {g - g_ref:+.3f} = {(g - g_ref)/u_c:+.1f} u_c")

# 5. Variant: 8 heights x 10 drops, regress t on sqrt(h); intercept = delay
hs = np.repeat([0.25, 0.50, 0.75, 1.00, 1.25, 1.50, 1.75, 2.00], 10)
tt = np.round(np.sqrt(2*hs/G_TRUE) + DELAY + rng.normal(0, SD_T, hs.size), 4)
fit = stats.linregress(np.sqrt(hs), tt)
g_fit = 2 / fit.slope**2
u_gfit = g_fit * 2 * fit.stderr / fit.slope
print(f"regression: g = {g_fit:.3f} ± {2*u_gfit:.3f} (k=2), "
      f"delay = {fit.intercept*1000:.1f} ± {fit.intercept_stderr*1000:.1f} ms")

# 6. t factors for a 95 % interval
print("t95(2) =", round(stats.t.ppf(0.975, 2), 2), "| t95(9) =", round(stats.t.ppf(0.975, 9), 2))

# 7. Wohlgemuth amylase on the log2 scale (number of dilution steps)
lg = np.array([4, 3, 4, 4, 2])
for name, d in [("5 groups", lg), ("group 5 dropped", lg[:4])]:
    print(name, d.mean(), round(d.std(ddof=1), 2), round(d.std(ddof=1)/math.sqrt(d.size), 2))
print("u from 1-step resolution =", round(1/math.sqrt(12), 2), "steps")
```

## References

Bureau International des Poids et Mesures. (2019). *The International System of Units (SI)* (9th ed.). BIPM. https://doi.org/10.59161/AUEZ1291

Cumming, G., Fidler, F., & Vaux, D. L. (2007). Error bars in experimental biology. *The Journal of Cell Biology*, *177*(1), 7–11. https://doi.org/10.1083/jcb.200611141

Ellison, S. L. R., & Williams, A. (Eds.). (2012). *Eurachem/CITAC guide: Quantifying uncertainty in analytical measurement* (3rd ed.). Eurachem. https://www.eurachem.org/index.php/publications/guides/quam

Farrance, I., & Frenkel, R. (2012). Uncertainty of measurement: A review of the rules for calculating uncertainty components through functional relationships. *The Clinical Biochemist Reviews*, *33*(2), 49–75. https://pmc.ncbi.nlm.nih.gov/articles/PMC3387884/

Joint Committee for Guides in Metrology. (2008a). *Evaluation of measurement data — Guide to the expression of uncertainty in measurement* (JCGM 100:2008). BIPM. https://doi.org/10.59161/JCGM100-2008E

Joint Committee for Guides in Metrology. (2008b). *Evaluation of measurement data — Supplement 1 to the "Guide to the expression of uncertainty in measurement" — Propagation of distributions using a Monte Carlo method* (JCGM 101:2008). BIPM. https://doi.org/10.59161/JCGM101-2008

Joint Committee for Guides in Metrology. (2012). *International vocabulary of metrology — Basic and general concepts and associated terms (VIM)* (3rd ed., JCGM 200:2012). BIPM. https://doi.org/10.59161/JCGM200-2012

Moritz, H. (2000). Geodetic Reference System 1980. *Journal of Geodesy*, *74*(1), 128–133. https://doi.org/10.1007/s001900050278

National Institute of Standards and Technology. (n.d.-a). *Newtonian constant of gravitation* [CODATA 2022 recommended value]. https://physics.nist.gov/cgi-bin/cuu/Value?bg

National Institute of Standards and Technology. (n.d.-b). *Standard acceleration of gravity* [CODATA 2022 recommended value]. https://physics.nist.gov/cgi-bin/cuu/Value?gn

Taylor, B. N., & Kuyatt, C. E. (1994). *Guidelines for evaluating and expressing the uncertainty of NIST measurement results* (NIST Technical Note 1297). National Institute of Standards and Technology. https://doi.org/10.6028/NIST.TN.1297

Taylor, J. R. (1997). *An introduction to error analysis: The study of uncertainties in physical measurements* (2nd ed.). University Science Books.

Thompson, A., & Taylor, B. N. (2008). *Guide for the use of the International System of Units (SI)* (NIST Special Publication 811). National Institute of Standards and Technology. https://doi.org/10.6028/NIST.SP.811e2008

Tuyensinh247. (n.d.). *Lý thuyết và phương pháp giải các dạng bài tập động học chất điểm* [Theory and problem-solving methods for particle kinematics; Grade 10 physics review material].

Vogt, P., & Kuhn, J. (2012). Analyzing free fall with a smartphone acceleration sensor. *The Physics Teacher*, *50*(3), 182–183. https://doi.org/10.1119/1.3685123
