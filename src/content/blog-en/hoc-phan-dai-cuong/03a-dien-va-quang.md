---
title: >-
  The Cell Membrane as a Capacitor: From Gauss's Law to 0.9 µF/cm² and the
  Neuron's RC Circuit
type: article
tags:
  - article
  - university-courses
  - electromagnetism
  - biophysics
  - neurophysiology
section: Học phần đại cương
folder: Học phần đại cương
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Học phần đại cương/BV - 03a - Điện và
  Quang (EN).md
url: /en/blog/dien-va-quang-chep-tu-anh-chup-bang-lop-vat-ly-dai-cuong/
topic: university-courses
updated: '2026-12-27'
date: '2026-12-27'
status: draft
order: 3
lang: en
translationUrl: /blog/dien-va-quang-chep-tu-anh-chup-bang-lop-vat-ly-dai-cuong/
translationTitle: >-
  Màng tế bào là một tụ điện: từ định lý Gauss đến 0,9 µF/cm² và mạch RC của
  neuron
description: >-
  Estimate membrane capacitance with the parallel-plate formula ε0εr/d, compare
  it with 0.9 µF/cm² measured in neurons, then derive ion counts, field and RC
  time.
isIndex: false
---
The lipid bilayer of a cell membrane behaves like a parallel-plate capacitor: a hydrocarbon core about 2.5–3.0 nm thick is the dielectric, and the conducting salt solutions on either side are the plates. Plug a dielectric constant of 2.1–2.2 into the parallel-plate formula $c = \varepsilon_0\varepsilon_r/d$ and you get 0.6–0.8 µF/cm², the same order of magnitude as the 0.9 µF/cm² measured on the somata of cortical, spinal cord and hippocampal neurons (Gentet et al., 2000). Two consequences follow from that number: charging the membrane by another 100 mV takes only about 5,600 monovalent ions per µm², and the membrane time constant $\tau = R_mC_m$ is on the order of a millisecond. This article is written for biology and pre-med students. It walks from Gauss's law to neuron physiology and includes Python code so you can redo every calculation.

<div class="callout callout-summary">
<p class="callout-title">Quick summary</p>

- Specific membrane capacitance: $c = \varepsilon_0\varepsilon_r/d$. It depends only on the insulating material and its thickness.
- Measured on neuron somata: 0.9 µF/cm² (Gentet et al., 2000). Estimated from lipid data: 0.6–0.8 µF/cm², 13–33% lower.
- Shifting the membrane potential by 100 mV takes about 5,600 ions/µm². For a soma 20 µm across, that is about two parts in a hundred thousand (2·10⁻⁵) of the K⁺ inside.
- $\tau_m = R_mC_m$ does not depend on area; 1000 Ω·cm² × 0.9 µF/cm² ≈ 0.9 ms.
- The current "through" the membrane capacitor is a displacement current: ions pile up on both faces of the membrane and never cross the lipid core.

</div>

## 1. The cell membrane is a capacitor: the core idea

A capacitor is two conductors separated by an insulating layer. In a cell, the extracellular fluid and the cytoplasm are both salt solutions and conduct well. Between them sits the hydrophobic core of the lipid bilayer, which ions can barely cross. When there is a voltage across the membrane, positive ions gather on one face and negative ions on the other, just like the charges $+q$ and $-q$ on the two plates of a capacitor (Figure 1).

![The lipid bilayer and its equivalent parallel-plate capacitor](/vault-assets/bv-03a-ien-va-quang-1-en-2722fb4d.webp)
*Figure 1. The lipid bilayer and its equivalent parallel-plate capacitor. The polar head-group region and the water next to the membrane conduct well and act roughly as the plates; the hydrocarbon core is the dielectric. Thickness and dielectric constant from Dilger and Benz (1985) and Montal and Mueller (1972). Schematic drawn for this article, not to scale.*

Physiology textbooks draw the membrane as a circuit: a capacitor $C_m$ in parallel with ion-conducting branches, each branch a resistor in series with a battery. That is the equivalent circuit Hodgkin and Huxley (1952) used for the squid axon. Current injected into a patch of membrane splits in two: one part charges or discharges the capacitor, the other passes through channel proteins.

```mermaid
flowchart TB
    A["Current entering a membrane patch"] --> B["Capacitive current<br/>C_m · dV/dt"]
    A --> C["Ionic current through channels<br/>Na⁺, K⁺, leak"]
    B --> D["Charge piles up on both faces<br/>(no ion crosses the lipid core)"]
    C --> E["Ions pass through channel proteins<br/>(resistor in series with a battery)"]
```

The anchor number for this article comes from Gentet et al. (2000): 0.9 µF/cm² for cortical pyramidal neurons, spinal cord neurons and hippocampal neurons alike. According to the authors, specific capacitance affects synaptic efficacy and sets how fast signals spread along dendrites and unmyelinated axons. At the time its value was still debated, and they proposed treating it as close to a "biological constant."

The question here is simple: take the parallel-plate formula, fill in measured lipid properties, and do you get 0.9 µF/cm²? Section 2 builds the formula, Section 3 picks the dielectric layer, Section 4 compares the estimate with measurements, Section 5 uses $Q = CV$, and Section 6 moves on to the RC circuit and displacement current.

## 2. From Gauss's law to a parallel-plate capacitor with a dielectric

### 2.1. An isolated charged plane: E = σ/2ε₀

Gauss's law says the electric flux through a closed surface equals the enclosed charge divided by $\varepsilon_0$:

$$\oint \vec E\cdot d\vec A = \frac{q_{in}}{\varepsilon_0}$$

The law only lets you solve for $E$ when the Gaussian surface matches the symmetry of the problem. For an infinite plane with uniform charge density $\sigma$, the Gaussian surface is a cylinder that **pierces** the plane, with its axis perpendicular to the plane and each end cap of area $A$.

By symmetry, $\vec E$ is perpendicular to the plane and points away from it on both sides (for $\sigma > 0$). The curved side of the cylinder is parallel to $\vec E$, so no flux passes through it. Both end caps are perpendicular to $\vec E$ and both carry outward flux, $EA$ each. The charge inside the cylinder is $\sigma A$. So:

$$2EA = \frac{\sigma A}{\varepsilon_0} \quad\Rightarrow\quad E = \frac{\sigma}{2\varepsilon_0}$$

The result does not depend on distance from the plane (Griffiths, 2012), and it matches the limit of the on-axis field of a charged disk as the observation point approaches the disk.

### 2.2. Two oppositely charged plates: E = σ/ε₀ and C = ε₀A/d

Now place two parallel planes, one at $+\sigma$ and one at $-\sigma$, a distance $d$ apart. Each plane produces a field of $\sigma/2\varepsilon_0$. Between the plates the two fields point the same way (from the positive plate to the negative one), so they add to $E = \sigma/\varepsilon_0$. Outside the plates they point in opposite directions and cancel, giving $E = 0$. That is why $\sigma/\varepsilon_0$ is the right formula between the plates of a capacitor, while $\sigma/2\varepsilon_0$ is right for a plane standing alone.

Capacitance then follows in three familiar steps:

1. Charge on the positive plate: $q = \sigma A$.
2. Field between the plates: $E = \sigma/\varepsilon_0 = q/(\varepsilon_0 A)$.
3. Voltage: $V = Ed = qd/(\varepsilon_0 A)$, so $C = q/V = \varepsilon_0 A/d$.

### 2.3. Adding a dielectric: C = ε₀εᵣA/d

When the gap between the plates holds an insulator instead of vacuum, its molecules polarize: positive charge in each molecule shifts slightly toward the negative plate and negative charge toward the positive plate. The result is two layers of bound charge on the faces of the dielectric. They produce an opposing field that cuts the total field by a factor of $\varepsilon_r$ for the same free charge on the plates. The voltage drops with it, so capacitance rises by a factor of $\varepsilon_r$ (Griffiths, 2012):

$$C = \frac{\varepsilon_0\varepsilon_r A}{d}, \qquad c = \frac{C}{A} = \frac{\varepsilon_0\varepsilon_r}{d}$$

The quantity $c$ is the **specific capacitance**, capacitance per unit area, in F/m². Physiology uses µF/cm²: 1 F/m² = 100 µF/cm² (1 m² = 10⁴ cm², 1 F = 10⁶ µF). Specific capacitance does not care whether a cell is large or small. It depends only on the insulator and its thickness.

### 2.4. Spherical cells, cylindrical axons: still a parallel-plate capacitor

Cells are not flat, so is the parallel-plate formula allowed? Take a spherical capacitor with an inner plate of radius $a$ and an outer plate of radius $b > a$. The field between the plates is $E = q/(4\pi\varepsilon_0\varepsilon_r r^2)$, so

$$V = \int_a^b E\,dr = \frac{q}{4\pi\varepsilon_0\varepsilon_r}\left(\frac1a - \frac1b\right) \quad\Rightarrow\quad C = \frac{4\pi\varepsilon_0\varepsilon_r\,ab}{b-a}$$

Because $b > a$, $1/a - 1/b > 0$ and the denominator is $b - a$, not $a - b$; flip it and you get a negative capacitance. Let $d = b - a$ be the membrane thickness. When $d \ll a$, $ab \approx a^2$ and

$$C \approx \frac{\varepsilon_0\varepsilon_r\,4\pi a^2}{d}$$

which is exactly a parallel-plate capacitor with the area of the sphere, $4\pi a^2$. The exact ratio between the spherical capacitor and the flat approximation is $b/a = 1 + d/a$. For a cell of radius 10 µm and a 3 nm membrane, the relative error is only $3\cdot10^{-4}$.

An axon is closer to a cylindrical capacitor, with capacitance per meter $2\pi\varepsilon_0\varepsilon_r/\ln(b/a)$. When $d \ll a$, $\ln(1 + d/a) \approx d/a$, and the result again reduces to a parallel-plate capacitor whose area is circumference times length, with an error of about $d/2a = 1.5\cdot10^{-4}$.

The membrane is thousands of times thinner than the cell's radius, so specific capacitance needs just two numbers: the thickness of the insulating layer and its dielectric constant.

## 3. Which layer of the membrane is the dielectric?

In 1925, Gorter and Grendel extracted lipids from red blood cells, spread them as a monolayer, and proposed that red cells are wrapped in a fatty layer two molecules thick (Gorter & Grendel, 1925). That same year, Fricke estimated membrane thickness from capacitance (Section 4.5). Later membrane models are covered in the [article on cell membranes](/en/blog/mang-te-bao-va-trao-doi-chat-qua-mang/).

The layer that acts as the dielectric is the **hydrocarbon core** (the acyl tails), not the full thickness of the membrane. The polar head-group region holds phosphate groups, ester groups, bound water and ions. It conducts far better than the core, so it belongs, roughly speaking, to the plates.

**Dielectric constant of the core.** Huang and Levitt (1977) calculated the dielectric constant of a bilayer from the polarizability of C–C and C–H bonds. They found that the value perpendicular to the membrane differs by only a few percent from that of bulk liquid hydrocarbon. Dilger and Benz (1985) worked with thin monoolein membranes, combining optical reflectance (which gives thickness) with capacitance (which gives $\varepsilon_r/d$). Most membrane systems gave $\varepsilon_r$ near 2.2, like pure hydrocarbon; only membranes formed with 1-chlorodecane or 1-bromodecane as solvent gave 2.8–2.9. Montal and Mueller (1972) assumed 2.1 when they calculated thickness from capacitance.

**Core thickness.** In the same study, the hydrocarbon thickness of five monoolein membrane systems fell between 2.5 and 3.0 nm (Dilger & Benz, 1985). That figure was measured independently, by optics. Waldbillig and Szabo (1979) reported dielectric thicknesses of 2.0–3.3 nm for solvent-free membranes made from monoglycerides, rising steeply with chain length from 16 to 24 carbons. X-ray scattering shows that phosphatidylcholine bilayer thickness increases linearly with acyl chain length (Lewis & Engelman, 1983).

<div class="callout callout-warning">
<p class="callout-title">Don't use capacitance-derived thickness to predict capacitance</p>

The 2.0–3.3 nm thicknesses of Waldbillig and Szabo (1979) were back-calculated from capacitance with an assumed $\varepsilon_r$; plug them back into $c = \varepsilon_0\varepsilon_r/d$ and they are guaranteed to match. Independent inputs are thicknesses measured by optics (Dilger & Benz, 1985) or X-rays (Lewis & Engelman, 1983).

</div>

**A low dielectric constant is also an ion barrier.** Dilger et al. (1979) raised the dielectric constant of phospholipid bilayers and saw permeability to perchlorate and thiocyanate rise roughly 1,000-fold, consistent with the Born equation: moving an ion from water into a low-$\varepsilon_r$ medium costs a great deal of energy. Dilger and Benz (1985) also found that lipophilic anions crossed high-$\varepsilon_r$ membranes 20–50 times faster than thickness alone would predict. The property that makes the membrane a good capacitor (low $\varepsilon_r$) also makes it a good barrier to ions.

## 4. Estimating specific capacitance and comparing it with measurements

### 4.1. The calculation

With $\varepsilon_0 = 8.854\cdot10^{-12}$ F/m, all you do is substitute into $c = \varepsilon_0\varepsilon_r/d$. Take the second row of Table 1: $8.854\cdot10^{-12}\times2.2/(3.0\cdot10^{-9}) = 6.49\cdot10^{-3}$ F/m², or 0.65 µF/cm².

**Table 1.** Specific capacitance estimated from dielectric constant and core thickness

| $\varepsilon_r$ | $d$ (nm) | $c$ (µF/cm²) | Source of inputs |
| --- | --- | --- | --- |
| 2.2 | 3.0 | 0.65 | Dilger & Benz (1985), upper thickness |
| 2.2 | 2.5 | 0.78 | Dilger & Benz (1985), lower thickness |
| 2.1 | 3.1 | 0.60 | Fettiplace et al. (1971), see note below |
| 2.1 | 2.07 | 0.90 | solved backward from the 0.9 µF/cm² measurement |

The first two rows are genuine predictions: dielectric constant and thickness measured independently on the same membrane system, giving 0.65–0.78 µF/cm². The third row uses two numbers from Fettiplace et al. (1971): membranes made with n-hexadecane, nearly solvent-free, with a capacitance of about 0.6 µF/cm² and a core of about 31 Å. Those two numbers correspond almost exactly to $\varepsilon_r = 2.10$, which suggests the thickness may have been derived from capacitance. The abstract doesn't say, so this row is only a reference point.

The last row runs in reverse: to reach 0.9 µF/cm² with $\varepsilon_r = 2.1$, the effective insulating layer must be only $d = \varepsilon_0\varepsilon_r/c \approx 2.07$ nm thick. Montal and Mueller (1972) reported a "dielectric thickness" of 22 Å for the same calculation; the 0.1 nm gap is probably rounding.

### 4.2. Measurements on artificial and real membranes

**Table 2.** Measured specific capacitance

| Membrane system | $c$ (µF/cm²) | Source |
| --- | --- | --- |
| Somata of cortical, spinal cord and hippocampal neurons | 0.9 | Gentet et al. (2000) |
| Bilayer formed from two monolayers, solvent-free | 0.9 (mean) | Montal & Mueller (1972) |
| Bilayer containing hydrocarbon solvent | 0.45 (mean) | Montal & Mueller (1972) |
| Solvent-free monoolein | 0.745 | Benz et al. (1975) |
| Pure lipids, solvent-free | 0.586–0.957 | Waldbillig & Szabo (1979) |
| Membrane formed with n-hexadecane | about 0.6 | Fettiplace et al. (1971) |

Solvent is the biggest variable. Membranes with hydrocarbon solvent trapped in the core reach only 0.45 µF/cm², half the value of membranes formed from two monolayers (Montal & Mueller, 1972). Solvent-free monoolein membranes likewise have nearly twice the capacitance of membranes made with decane (Benz et al., 1975). Solvent thickens the core, and a core twice as thick has half the $c$. According to Montal and Mueller (1972), the 0.9 µF/cm² of solvent-free membranes is close to that of biological membranes.

![Specific capacitance versus dielectric thickness for varepsilon_r = 2.1 and 2.2 (curves computed from c = varepsilon_0varepsilon_r/d)](/vault-assets/bv-03a-ien-va-quang-2-en-b4e48fed.webp)
*Figure 2. Specific capacitance versus dielectric thickness for $\varepsilon_r$ = 2.1 and 2.2 (curves computed from $c = \varepsilon_0\varepsilon_r/d$). Red band: measurement on neuron somata (Gentet et al., 2000). Blue band: core thickness measured by optical reflectance (Dilger & Benz, 1985). Colored lines and bar: artificial-membrane measurements from Table 2. Open circle: the Fettiplace et al. (1971) pair, whose thickness may not be independent of capacitance.*

### 4.3. Reading the result: right order of magnitude, 13–33% low

The parallel-plate formula with two measured lipid properties gives 0.6–0.8 µF/cm². That is the same order of magnitude as 0.9 µF/cm², and lower by 13% (0.78) to 33% (0.60). In Figure 2, the optically measured thickness band lies to the right of the point where the curve meets the red band: a pure lipid core is thicker than it would need to be to reach 0.9 µF/cm². The literature offers two explanations, and neither has been settled:

- **A "wetter" core near the edges.** Montal and Mueller (1972) noted that the 22 Å dielectric thickness is about 6–10 Å smaller than the hydrocarbon thickness measured by X-ray diffraction in bilayers and cell membranes. They suggested that water partly penetrates the hydrocarbon region near the ester groups, making that zone more conductive and narrowing the true insulating layer.
- **A thinner core in biological membranes.** Fettiplace et al. (1971) proposed that the hydrocarbon region in biological membranes is usually thinner than in pure lipid films. In that case each polar head group must occupy more area, exposing hydrocarbon, and nonpolar residues of proteins could bind to those exposed patches and stabilize them.

So the 13–33% gap tells you something about the structure of the insulating layer.

### 4.4. A two-layer series model and the role of proteins

The simplest model of a layered membrane puts the core (thickness $d_c$, low $\varepsilon_c$) in series with two head-group regions (each $d_h$, high $\varepsilon_h$). Capacitors in series add as reciprocals:

$$\frac1c = \frac{d_c}{\varepsilon_0\varepsilon_c} + \frac{2d_h}{\varepsilon_0\varepsilon_h}$$

There are no measured values for $\varepsilon_h$ and $d_h$ behind this article, so the model is run only with **assumed** parameters. A 3.0 nm core with $\varepsilon_c = 2.1$ gives 0.62 µF/cm². Add two head-group regions of 0.8 nm each with $\varepsilon_h$ = 10, 30 or 80, and capacitance drops to 0.56, 0.60 and 0.61 µF/cm², respectively. A high-$\varepsilon$ layer contributes very little to $1/c$. More to the point, adding layers in series can only **lower** $c$. To explain a measurement higher than the estimate, the core has to get thinner; extra layers won't do it.

What about proteins? Gentet et al. (2000) compared HEK-293 cells before and after transfection to overexpress glycine receptor channels. Specific capacitance was indistinguishable, so differences in the amount of transmembrane protein did not noticeably affect $C_m$. The inference drawn here (not a measured result) is that the lipid fraction sets the capacitance.

### 4.5. History: measuring capacitance to infer thickness

This formula is also how membrane thickness was first estimated. Fricke (1925) measured the capacitance of dog red blood cell suspensions from 800 Hz to 4.5 MHz and calculated the static capacitance per cm² of membrane; the value stayed constant across frequencies and suspending solutions. Using a "probable" value for the dielectric constant, he arrived at a thickness of $3.3\cdot10^{-7}$ cm, or 3.3 nm: the same formula as Table 1, solved for $d$.

### 4.6. Measuring capacitance in neurons today

Gentet et al. (2000) pulled a membrane patch containing the nucleus (a nucleated patch) from a neuron soma, applied a voltage step under voltage clamp, and analyzed the exponential decay of the capacitive current to get total capacitance, then divided by the area measured under the microscope. The method assumes the whole membrane sits at the same potential. Golowasch et al. (2009) measured crab stomatogastric ganglion neurons with three protocols and found that current clamp gave clearly higher capacitance than the two voltage-clamp protocols. Their computer models showed that current clamp can give accurate estimates, while voltage-clamp estimates degrade quickly the further a neuron is from being isopotential. When you see a $C_m$ value for a neuron with an elaborate dendritic tree, ask which protocol produced it.

## 5. Q = CV: field, energy and ion count

Once you know $c$, a few numbers that rarely get written down fall out. Illustrative values: a 3 nm insulating layer with $\varepsilon_r = 2.1$ and a potential of 70 mV, close to the neuron resting potential of about −70 mV (Betts et al., 2022).

<div class="callout callout-example">
<p class="callout-title">Work it out yourself</p>

1. **Field inside the membrane:** $E = V/d = 0.070/(3\cdot10^{-9}) \approx 2.3\cdot10^{7}$ V/m.
2. **Energy density:** $u = \tfrac12\varepsilon_0\varepsilon_r E^2 = \tfrac12\times8.854\cdot10^{-12}\times2.1\times(2.33\cdot10^{7})^2 \approx 5.1\cdot10^{3}$ J/m³.
3. **Energy per m² of membrane:** $U/A = \tfrac12 cV^2 = u\cdot d \approx 1.5\cdot10^{-5}$ J/m², with $c = 6.2\cdot10^{-3}$ F/m².
4. **Ions needed to shift 100 mV:** $Q = cV = 0.9\cdot10^{-6}\times0.100 = 9\cdot10^{-8}$ C/cm². Divide by the elementary charge $1.602\cdot10^{-19}$ C to get $5.6\cdot10^{11}$ ions/cm², or about **5,600 ions/µm²** (1 cm² = 10⁸ µm²).

</div>

A field of 23 million volts per meter can exist only because the insulating layer is a few nanometers thick. The two energy calculations ($\tfrac12cV^2$ and $u\cdot d$) agree, which makes a handy unit check.

The fourth calculation matters most for biology. Take a spherical soma 20 µm in diameter (an illustrative value). Its area is $4\pi(10\ \text{µm})^2 \approx 1257$ µm², so a 100 mV shift needs about $7\cdot10^{6}$ monovalent ions. The sphere's volume is $4.19\cdot10^{-12}$ L. At a typical mammalian intracellular K⁺ concentration of 130 mM (Neurotext, n.d.), it holds about $3.3\cdot10^{11}$ K⁺ ions. The ratio is $2\cdot10^{-5}$, about two parts in a hundred thousand.

So an action potential barely changes ion concentrations in the cytoplasm. Only a thin sheet of ions on either face of the membrane moves; the rest of the solution stays electrically neutral. This is where the physics meets [the Nernst equation in the general chemistry article](/en/blog/hoa-hoc-hoa-dai-cuong-hoa-phan-tich-hoa-huu-co/): Nernst gives the equilibrium potential from a concentration ratio, and $Q = CV$ tells you how much charge has to move to reach that potential, far too little to change the ratio itself.

## 6. The neuron's RC circuit and displacement current

### 6.1. The equation for a membrane patch

The RL circuit from introductory physics obeys $\mathcal{E} = RI + L\,dI/dt$. For a membrane patch, Kirchhoff's current law says that the injected current equals the capacitive charging current plus the leak current through the membrane resistance.

$$I = C_m\frac{dV}{dt} + \frac{V - E_{rest}}{R_m}$$

For a current step $I$ switched on at time 0, the solution is $V(t) - E_{rest} = IR_m\left(1 - e^{-t/\tau_m}\right)$, where the **membrane time constant** is $\tau_m = R_mC_m$. After one $\tau_m$, the voltage reaches 63% of its final value; switch the current off and it relaxes exponentially with the same $\tau_m$ (Figure 3).

If $R_m$ is in Ω·cm² and $C_m$ in F/cm², their product has units of Ω·F, which is seconds, and area cancels. A larger cell has a smaller total resistance but a proportionally larger total capacitance, so $\tau_m$ is a property of the membrane (see the unit analysis in the [article on units and measurement uncertainty](/en/blog/vat-ly-dai-cuong-co-nhiet-dien-quang/)).

### 6.2. Capacitance holds steady, resistance changes

Cole and Curtis (1939) measured the AC impedance of the squid giant axon as a nerve impulse passed. Membrane capacitance fell by only about 2%, while membrane resistance dropped from a resting value of 1000 Ω·cm² to an average of 25 Ω·cm². The original abstract calls this quantity "membrane conductance," but the unit Ω·cm² shows it is a resistance.

Pairing the squid's $R_m = 1000$ Ω·cm² with the mammalian neuron's $C_m = 0.9$ µF/cm² (two sources, two species, for order of magnitude only) gives $\tau_m \approx 0.9$ ms; at 25 Ω·cm², $\tau$ shrinks to about 22.5 µs. When a neuron fires, the resistance changes (channels open) while the capacitor stays almost the same.

![Membrane potential during a 20 ms injection of 1 µA/cm² into a membrane patch with C_m = 0.9 µF/cm², for three values of R_m (simulated from the analytical…](/vault-assets/bv-03a-ien-va-quang-3-en-546ab7c1.webp)
*Figure 3. Membrane potential during a 20 ms injection of 1 µA/cm² into a membrane patch with $C_m$ = 0.9 µF/cm², for three values of $R_m$ (simulated from the analytical solution; parameters chosen for illustration). The final voltage scales with $R_m$, and how fast it gets there is set by $\tau_m = R_mC_m$.*

**Table 3.** The RL circuit of introductory physics and the membrane's RC circuit

| | RL circuit | Membrane RC circuit |
| --- | --- | --- |
| Equation | $\mathcal{E} = RI + L\,dI/dt$ | $I = C_m\,dV/dt + (V - E_{rest})/R_m$ |
| Time constant | $L/R$ | $R_mC_m$ |
| Stored energy | $\tfrac12 LI^2$ in the magnetic field | $\tfrac12 CV^2$ in the membrane's electric field |

Add a threshold to the RC circuit and you have the integrate-and-fire neuron model. Louis Lapicque's 1907 paper on nerve excitability is often cited in connection with this model (Brunel & van Rossum, 2007).

### 6.3. Capacitive current is displacement current

The hydrocarbon core lets almost no ions through, yet a "current" $C\,dV/dt$ shows up whenever $V$ changes. How does it get across the core? It is a **displacement current**, a term in Maxwell's (1865) field equations. In the Ampère–Maxwell law, magnetic fields are produced both by conduction current $I_c$ and by a changing electric field (Griffiths, 2012):

$$\oint \vec B\cdot d\vec l = \mu_0 I_c + \mu_0\varepsilon_0\frac{d\Phi_E}{dt}$$

Inside a dielectric, $\varepsilon_0$ becomes $\varepsilon_0\varepsilon_r$. For a parallel-plate capacitor, $\Phi_E = EA = VA/d$, so the displacement current through the dielectric is $\varepsilon_0\varepsilon_r (A/d)\,dV/dt = C\,dV/dt$, exactly the capacitive current. Ions travel through the solution to the membrane surface and stop; inside the core there is only a changing electric field. This link is an interpretation offered here, based on standard electromagnetic theory.

### 6.4. Measuring capacitance to count membrane area

Because $c$ is nearly constant, measuring capacitance is a way to count membrane area: at 0.9 µF/cm², each femtofarad corresponds to about 0.11 µm². Neher and Marty (1982) used whole-cell patch clamp on bovine adrenal chromaffin cells and saw capacitance change in discrete steps. The upward steps matched individual secretory granules fusing with the plasma membrane during exocytosis; the downward steps matched endocytosis.

### 6.5. Myelin: many capacitors in series

Myelin consists of insulating layers of plasma membrane wrapped many times around an axon. It speeds conduction in small-diameter axons and evolved independently several times, in vertebrates, annelids and crustaceans (Hartline & Colman, 2007). The physics follows from Section 4.4: $n$ stacked membranes are $n$ capacitors in series, so capacitance per unit area falls about $n$-fold, from 0.62 µF/cm² to 0.062 µF/cm² with 10 layers (for a 3 nm core with $\varepsilon_r$ = 2.1). This is an illustrative calculation, not a measurement on real nerve fibers.

## 7. Common mix-ups

**Table 4.** Five common mix-ups when going from physics to the cell membrane

| Mix-up | Correct | Why |
| --- | --- | --- |
| An isolated charged plane has $E = \sigma/\varepsilon_0$ | $E = \sigma/2\varepsilon_0$ | Flux leaves through both end caps of the Gaussian surface; $\sigma/\varepsilon_0$ holds only between capacitor plates or right at a conductor's surface |
| Spherical capacitor $C = 4\pi\varepsilon_0ab/(a-b)$ | $4\pi\varepsilon_0ab/(b-a)$ with $b > a$ | $1/a - 1/b > 0$; check with the flat limit $C \to \varepsilon_0A/d$ |
| Using the full membrane thickness as $d$ | Only the hydrocarbon core, about 2.5–3.0 nm | The head-group region conducts and contributes little to $1/c$ |
| Capacitive current is ions crossing the lipid layer | Ions gather on or leave the two faces; inside the core it is displacement current | $C\,dV/dt$ is the $\varepsilon_0\varepsilon_r\,d\Phi_E/dt$ term |
| 1 F/m² = 1 µF/cm² | 1 F/m² = 100 µF/cm² | $10^6$ µF divided by $10^4$ cm² |

When reading older papers, a value labeled "conductance" but given in Ω·cm² is a resistance (Section 6.2); specific conductance has units of S/cm².

## 8. Conclusion

Membrane capacitance is one of the few biological quantities that introductory physics can predict with pencil and paper. Put in a dielectric constant of 2.1–2.2 and a core thickness of 2.5–3.0 nm measured on artificial membranes, and the formula gives 0.6–0.8 µF/cm², the same order of magnitude as the 0.9 µF/cm² measured on neuron somata (Gentet et al., 2000).

The 13–33% gap suggests that the effective insulating layer of a real membrane is thinner than a pure lipid core, perhaps because water penetrates the region near the ester groups (Montal & Mueller, 1972) or because the core of biological membranes is thinner to begin with (Fettiplace et al., 1971). From $Q = CV$, only about 5,600 ions/µm² are needed to shift the potential by 100 mV, so an action potential leaves ion concentrations nearly unchanged. From $\tau_m = R_mC_m$, the membrane responds on a millisecond scale; when a neuron fires, its resistance changes sharply while its capacitance barely moves (Cole & Curtis, 1939).

Further reading: the sections on dielectrics and displacement current in Griffiths (2012), Hille's (2001) book on ion channels, the two short papers by Montal and Mueller (1972) and Gentet et al. (2000), and then Hodgkin and Huxley (1952).

## Frequently asked questions

**What is the capacitance of a cell membrane?** On the somata of cortical, spinal cord and hippocampal neurons, the measured specific capacitance is 0.9 µF/cm² (Gentet et al., 2000). Fettiplace et al. (1971) describe the capacitance of biological membranes as close to 1 µF/cm². Values measured in neurons with complex morphology depend on the measurement protocol (Golowasch et al., 2009).

**Does the membrane time constant depend on cell size?** No, as long as the membrane is uniform. In $\tau_m = R_mC_m$, with $R_m$ in Ω·cm² and $C_m$ in F/cm², area cancels.

**Why do artificial membranes with solvent have lower capacitance?** Hydrocarbon solvent such as decane stays trapped in the core and thickens the insulating layer, and $c$ is inversely proportional to $d$. Solvent-containing membranes reach only about 0.45 µF/cm², half the value of membranes formed from two monolayers (Montal & Mueller, 1972). Solvent-free monoolein membranes likewise have nearly twice the capacitance of membranes made with decane (Benz et al., 1975).

**Does an action potential drain a cell of ions?** No. Shifting the potential by 100 mV takes only about 5,600 monovalent ions per µm² of membrane. For a spherical soma 20 µm across, that is about two parts in a hundred thousand of the K⁺ inside (Section 5).

## Appendix: Python code

The code below reproduces every number in Sections 2, 4, 5 and 6 (tested with Python 3 and pandas).

```python
import math
import pandas as pd

EPS0 = 8.854e-12   # electric constant, F/m
QE = 1.602e-19     # elementary charge, C
NA = 6.022e23      # Avogadro's number

def c_uF_cm2(eps_r, d_nm):
    """Specific capacitance c = eps0*eps_r/d, converted from F/m² to µF/cm² (×100)."""
    return EPS0 * eps_r / (d_nm * 1e-9) * 100

# Table 1: specific capacitance estimates
table1 = pd.DataFrame({"eps_r": [2.2, 2.2, 2.1], "d_nm": [3.0, 2.5, 3.1]})
table1["c_uF_cm2"] = [round(c_uF_cm2(e, d), 2) for e, d in zip(table1.eps_r, table1.d_nm)]
print(table1)
print("d for 0.9 µF/cm2, eps_r=2.1:", round(EPS0 * 2.1 / 0.9e-2 * 1e9, 2), "nm")

# Section 2.4: error of the parallel-plate approximation (a = 10 µm, d = 3 nm)
a, d = 10e-6, 3e-9
print("sphere:", (a + d) / a - 1, " cylinder:", (d / a) / math.log(1 + d / a) - 1)

# Section 5: field, energy, ion count
V, dm = 0.070, 3e-9
E = V / dm
u = 0.5 * EPS0 * 2.1 * E**2
print(f"E = {E:.2e} V/m, u = {u:.2e} J/m3, U/A = {u*dm:.2e} J/m2")
ion_um2 = 0.9e-6 * 0.100 / QE / 1e8
r = 10.0  # radius of the illustrative soma, µm
N = ion_um2 * 4 * math.pi * r**2
K = 0.130 * (4 / 3 * math.pi * r**3 * 1e-15) * NA
print(f"{ion_um2:.0f} ions/µm2; soma: {N:.1e} ions; K+: {K:.1e}; ratio {N/K:.0e}")

# Section 4.4: two layers in series (head-group parameters are assumed)
for eps_h in (10, 30, 80):
    inv = 3.0e-9 / (EPS0 * 2.1) + 2 * 0.8e-9 / (EPS0 * eps_h)
    print("eps_h =", eps_h, "->", round(100 / inv, 2), "µF/cm2")

# Section 6: time constant
for Rm in (1000, 25):  # Ω·cm²
    print(f"Rm = {Rm} Ω·cm2 -> tau = {Rm * 0.9e-6 * 1e3:.4f} ms")
```

## References

Benz, R., Fröhlich, O., Läuger, P., & Montal, M. (1975). Electrical capacity of black lipid films and of lipid bilayers made from monolayers. *Biochimica et Biophysica Acta (BBA) – Biomembranes, 394*(3), 323–334. https://doi.org/10.1016/0005-2736(75)90287-4

Betts, J. G., Young, K. A., Wise, J. A., Johnson, E., Poe, B., Kruse, D. H., Korol, O., Johnson, J. E., Womble, M., & DeSaix, P. (2022). *Anatomy and physiology* (2nd ed.). OpenStax. https://openstax.org/books/anatomy-and-physiology-2e/pages/12-4-the-action-potential

Brunel, N., & van Rossum, M. C. W. (2007). Lapicque's 1907 paper: From frogs to integrate-and-fire. *Biological Cybernetics, 97*(5–6), 337–339. https://doi.org/10.1007/s00422-007-0190-0

Cole, K. S., & Curtis, H. J. (1939). Electric impedance of the squid giant axon during activity. *Journal of General Physiology, 22*(5), 649–670. https://doi.org/10.1085/jgp.22.5.649

Dilger, J. P., & Benz, R. (1985). Optical and electrical properties of thin monoolein lipid bilayers. *The Journal of Membrane Biology, 85*(2), 181–189. https://doi.org/10.1007/BF01871270

Dilger, J. P., McLaughlin, S. G. A., McIntosh, T. J., & Simon, S. A. (1979). The dielectric constant of phospholipid bilayers and the permeability of membranes to ions. *Science, 206*(4423), 1196–1198. https://doi.org/10.1126/science.228394

Fettiplace, R., Andrews, D. M., & Haydon, D. A. (1971). The thickness, composition and structure of some lipid bilayers and natural membranes. *The Journal of Membrane Biology, 5*(3), 277–296. https://doi.org/10.1007/BF01870555

Fricke, H. (1925). The electric capacity of suspensions with special reference to blood. *Journal of General Physiology, 9*(2), 137–152. https://doi.org/10.1085/jgp.9.2.137

Gentet, L. J., Stuart, G. J., & Clements, J. D. (2000). Direct measurement of specific membrane capacitance in neurons. *Biophysical Journal, 79*(1), 314–320. https://doi.org/10.1016/S0006-3495(00)76293-X

Golowasch, J., Thomas, G., Taylor, A. L., Patel, A., Pineda, A., Khalil, C., & Nadim, F. (2009). Membrane capacitance measurements revisited: Dependence of capacitance value on measurement method in nonisopotential neurons. *Journal of Neurophysiology, 102*(4), 2161–2175. https://doi.org/10.1152/jn.00160.2009

Gorter, E., & Grendel, F. (1925). On bimolecular layers of lipoids on the chromocytes of the blood. *Journal of Experimental Medicine, 41*(4), 439–443. https://doi.org/10.1084/jem.41.4.439

Griffiths, D. J. (2012). *Introduction to electrodynamics* (4th ed.). Addison-Wesley. https://openlibrary.org/books/OL25840902M

Hartline, D. K., & Colman, D. R. (2007). Rapid conduction and the evolution of giant axons and myelinated fibers. *Current Biology, 17*(1), R29–R35. https://doi.org/10.1016/j.cub.2006.11.042

Hille, B. (2001). *Ion channels of excitable membranes* (3rd ed.). Sinauer Associates. https://openlibrary.org/books/OL8127152M

Hodgkin, A. L., & Huxley, A. F. (1952). A quantitative description of membrane current and its application to conduction and excitation in nerve. *The Journal of Physiology, 117*(4), 500–544. https://doi.org/10.1113/jphysiol.1952.sp004764

Huang, W., & Levitt, D. G. (1977). Theoretical calculation of the dielectric constant of a bilayer membrane. *Biophysical Journal, 17*(2), 111–128. https://doi.org/10.1016/S0006-3495(77)85630-0

Lewis, B. A., & Engelman, D. M. (1983). Lipid bilayer thickness varies linearly with acyl chain length in fluid phosphatidylcholine vesicles. *Journal of Molecular Biology, 166*(2), 211–217. https://doi.org/10.1016/S0022-2836(83)80007-2

Maxwell, J. C. (1865). A dynamical theory of the electromagnetic field. *Philosophical Transactions of the Royal Society of London, 155*, 459–512. https://doi.org/10.1098/rstl.1865.0008

Montal, M., & Mueller, P. (1972). Formation of bimolecular membranes from lipid monolayers and a study of their electrical properties. *Proceedings of the National Academy of Sciences, 69*(12), 3561–3566. https://doi.org/10.1073/pnas.69.12.3561

Neher, E., & Marty, A. (1982). Discrete changes of cell membrane capacitance observed under conditions of enhanced secretion in bovine adrenal chromaffin cells. *Proceedings of the National Academy of Sciences, 79*(21), 6712–6716. https://doi.org/10.1073/pnas.79.21.6712

Neurotext. (n.d.). Membrane transport. In *Cellular neurophysiology*. Stony Brook University Libraries. Retrieved December 26, 2026, from https://neurotext.library.stonybrook.edu/C1/C1_5/C1_5.html

Waldbillig, R. C., & Szabo, G. (1979). Planar bilayer membranes from pure lipids. *Biochimica et Biophysica Acta (BBA) – Biomembranes, 557*(2), 295–305. https://doi.org/10.1016/0005-2736(79)90328-6
