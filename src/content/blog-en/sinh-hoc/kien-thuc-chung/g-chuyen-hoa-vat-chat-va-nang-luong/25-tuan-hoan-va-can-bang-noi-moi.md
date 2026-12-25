---
title: Is the Four-Chambered Heart the Peak? Comparative Circulation and Homeostasis
type: article
tags:
  - article
  - biology
  - animal-physiology
  - comparative-physiology
  - homeostasis
section: Sinh học
folder: Sinh học / Kiến thức chung / G - Chuyển hoá vật chất và năng lượng
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Sinh học/BV - 25 - Tuần hoàn và cân bằng
  nội môi (EN).md
url: /en/blog/tuan-hoan-va-can-bang-noi-moi/
topic: biology
updated: '2026-12-08'
date: '2026-12-08'
status: draft
order: 25
lang: en
translationUrl: /blog/tuan-hoan-va-can-bang-noi-moi/
translationTitle: Tim bốn ngăn có phải đỉnh cao? Tuần hoàn so sánh và cân bằng nội môi
description: >-
  Four-chambered hearts evolved twice, reptile shunts, why blood slows in
  capillaries, and the feedback loops that hold water, Na⁺, glucose and pH
  steady.
isIndex: false
---
Birds and mammals evolved their four-chambered hearts independently, from ancestors with three-chambered hearts, so the sequence "fish 2 chambers → amphibians and reptiles 3 → birds and mammals 4" describes several solutions built on one cardiac blueprint, not a ladder (Clark et al., 2018; Jensen et al., 2013, 2014). Crocodilians have four chambers yet keep a shortcut that lets blood bypass the lungs; when physiologists surgically closed that shortcut, young alligators still grew almost normally (Eme et al., 2010). In humans, blood moves at about 0.27 m/s in the aorta but only about 0.33 mm/s in a capillary, because the combined cross-section of billions of capillaries is hundreds of times larger (Urone & Hinrichs, 2022). This review is written for advanced high school biology students, first-year undergraduates and teachers: Part A compares circulatory systems across animal groups, and Part B places the mechanisms that stabilize water, Na⁺, glucose and blood pH (7.35–7.45) into a single negative feedback loop.

<div class="callout callout-note">
<p class="callout-title">Quick summary</p>

- Mixed blood in amphibians and reptiles is not the same thing as inefficiency; the adaptive meaning of cardiac shunts is still debated.
- Heart muscle contracts as a single unit because its cells are coupled by gap junctions, yet the force of contraction still changes with fiber stretch and sympathetic input.
- Blood is slowest in the capillaries because $v = Q/A$, where $A$ is the **total** cross-sectional area.
- Homeostasis is a control loop with a set point: sensor → control center → effector → the variable returns close to the set point.

</div>

## Part A – Comparative circulation

## 1. Circulatory systems: open or closed, single or double

A circulatory system has three parts: a circulating fluid (blood, or a mix of blood and tissue fluid), a heart that pumps it, and vessels that carry it.

In an **open circulatory system**, blood is not fully contained in vessels. It is pumped into a body cavity called the hemocoel, bathes the organs directly, and returns to the heart through small openings (ostia). Arthropods, including insects, and most mollusks have open systems. An open system costs little energy but limits how much blood reaches highly active tissues (Clark et al., 2018). Insects make up for this with a tracheal system that delivers air straight to their cells (see [digestion and respiration in animals](/en/blog/tieu-hoa-va-ho-hap-o-dong-vat/)), so their circulating fluid carries little of the O₂ load.

In a **closed circulatory system**, blood always stays inside vessels, and exchange with cells happens across capillary walls. Vertebrates, earthworms ([annelids](/en/blog/nganh-giun-dot-annelida-giun-dat/)) and the most active mollusks, such as squid, have closed systems (Clark et al., 2018).

Closed systems come in two kinds: single in fish, and double from amphibians onward, with a pulmonary circuit separate from the systemic circuit (Clark et al., 2018).

| | Open | Closed – single | Closed – double |
|---|---|---|---|
| Examples | Insects, shrimp, snails, clams | Fish | Amphibians, reptiles, birds, mammals |
| Path of blood | Heart → hemocoel → ostia → heart | Heart → gills → body → heart | Heart → lungs → heart → body → heart |
| Capillaries | No | Yes | Yes |
| Consequence | Low energy cost, hard to deliver blood quickly to active tissue | One heartbeat must push blood through both gills and body | The systemic circuit gets a second push from the heart |

*Table 1. Types of circulatory systems (after Clark et al., 2018).*

## 2. The 2 → 3 → 4 chamber ladder: a story worth retelling

According to the review by Jensen and colleagues (2013), every vertebrate heart develops from the same building plan: a primitive heart tube loops and forms chambers under the control of T-box transcription factors that are conserved from lampreys to humans. The electrocardiograms of different groups are also similar, even though the number of chambers differs.

"Two-chambered fish heart" counts the two main chambers: one atrium and one ventricle. Upstream of the atrium sits the sinus venosus, which Jensen and colleagues (2014) treat as the first cardiac chamber. Dissect a carp ([carp anatomy](/en/blog/giai-phau-ca-chep-va-ca-ro-phi/)) and you will see more than two parts.

The fully divided four-chambered hearts of birds and mammals (such as the heart of the [laboratory mouse](/en/blog/giai-phau-chuot-bach/)) are not successive steps on one path. The two groups evolved four chambers **independently**, from different three-chambered ancestors, an example of convergent evolution (Clark et al., 2018; Jensen et al., 2014).

```mermaid
flowchart TB
    A[Common ancestor: heart with atrium and ventricle] --> B[Fish: 1 atrium, 1 ventricle, single circuit]
    A --> C[Tetrapod ancestor]
    C --> D[Modern amphibians: 2 atria, 1 ventricle]
    C --> E[Mammal lineage: complete ventricular septum]
    C --> F[Reptile–bird lineage]
    F --> G[Squamates: incomplete ventricular septum]
    F --> H[Crocodilians: 4 chambers + foramen of Panizza]
    F --> I[Birds: 4 chambers]
```
*Diagram 1. A fully divided heart appeared independently in the mammal and bird lineages (simplified from Jensen et al., 2013, 2014; Clark et al., 2018).*

Modern amphibians are not the ancestors of reptiles or mammals. They are a parallel branch, and their three-chambered heart goes with a way of life that uses both lungs and skin for breathing.

Why do birds and mammals need four chambers? Both are endotherms. A meta-analysis by Hillman and Hedrick (2015) found that during activity, endotherms have higher cardiac output and stroke work than ectotherms. In principle, once the two halves of the heart are fully separated, the pulmonary and systemic circuits can run at different pressures. But high pressure is not exclusive to four-chambered hearts: pythons and monitor lizards reach blood pressures close to those of mammals even though their ventricle is not fully divided (Jensen et al., 2014). The number of chambers says more about a lineage's history than about its "level."

<div class="callout callout-note">
<p class="callout-title">Verdict</p>

The 2–3–4 chamber classification is **correct** anatomically. Reading it as a ladder of progress **needs revising**: the four-chambered heart is one solution to high metabolic demand, and it arose at least twice.

</div>

## 3. Mixed blood: defect or strategy?

### Amphibians

A frog heart ([frog anatomy](/en/blog/giai-phau-ech-dong/)) has two atria and one ventricle, so O₂-rich blood from the lungs and O₂-poor blood from the body mix to some degree in the ventricle. A muscular ridge in the ventricle reduces that mixing (Clark et al., 2018). More important, amphibians exchange gases through their skin in a pulmocutaneous circuit, so blood heading to the lungs and skin has more than one place to pick up O₂.

### Squamate reptiles

In lizards and snakes, the ventricle has an incomplete septum, and muscular ridges divide it into several interconnected compartments (Clark et al., 2018; Jensen et al., 2014). This structure allows **shunting** (redirecting blood flow inside the heart): a right-to-left shunt sends some blood returning from the body back into the systemic circuit without passing through the lungs, and a left-to-right shunt sends already oxygenated blood back to the lungs.

If you look only at the O₂ content of arterial blood, a right-to-left shunt looks like a defect, because the blood entering the systemic circuit carries less O₂. A better question is what the animal gains and loses in each state, for example at rest and during digestion.

Hicks (2002) summarized three explanations for shunting: it is a beneficial trait favored by selection, an ancestral condition that has been retained, or an embryonic remnant.

### Crocodilians: a four-chambered heart that can still shunt

Crocodilians have a four-chambered heart with a complete ventricular septum, but their two aortic arches are connected through the foramen of Panizza. The left aortic arch is the route by which blood from the right side of the heart enters the systemic circuit, so crocodilians can still shunt right to left (Eme et al., 2010). That makes them a good model for testing whether shunting is beneficial.

<div class="callout callout-example">
<p class="callout-title">Two experiments on juvenile American alligators, two conclusions</p>

| | Farmer et al. (2008) | Eme et al. (2010) |
|---|---|---|
| Intervention | Surgically occluded the left aortic arch | Surgically eliminated the right-to-left shunt |
| Result | Lower gastric acid secretion, slower bone digestion | Growth rate not clearly lower than controls; enlarged ventricle |
| Authors' interpretation | The shunt serves digestion (delivers CO₂ to the stomach) | The shunt may persist because selection has not removed it, not necessarily because it helps |

</div>

The two conclusions do not rule each other out. Farmer's experiment measured one specific function, digestion; Eme's measured the overall effect on growth. A trait can support one function and still make no measurable difference to growth. The enlarged ventricle in the alligators without a shunt also suggests that the heart had to adjust once this bypass was gone (Eme et al., 2010).

<div class="callout callout-note">
<p class="callout-title">Verdict</p>

"Mixed blood" is **correct** as a description. "Inefficient" **needs revising** to: a different strategy, with mixing that varies by state and an adaptive value that is still debated.

</div>

## 4. Heart muscle and the "all-or-none" law

Cardiac muscle cells are joined by intercalated discs, which contain many gap junctions that let ions pass between cells and help synchronize contraction (Betts et al., 2022). Rohr (2004) showed that gap junctions determine the speed and safety of action potential propagation in cardiac tissue. As a result, a stimulus that reaches threshold spreads through the whole muscle mass. Vietnam's high school curriculum phrases this as the "all-or-none" law: below threshold the heart muscle does not contract, at threshold it contracts maximally, and raising the stimulus above threshold does not make it contract harder.

The law does **not** mean the heart's force of contraction is fixed. It only says that force does not depend on the strength of the electrical stimulus. Under the Frank–Starling mechanism, within physiological limits, the more the ventricular fibers are stretched, the more forcefully they contract; sympathetic stimulation also increases contractility (Betts et al., 2022). When you run, more venous blood returns to the heart, so the ventricles fill more, while sympathetic input makes the heart beat harder and faster. Each impulse from the sinoatrial node still activates the entire muscle mass. What changes is the state of the muscle fibers, not the strength of the electrical impulse.

Cardiac muscle also has a very long refractory period, long enough to prevent tetany, which would stop the heart from pumping (Betts et al., 2022).

The heart beats on its own thanks to its conduction system:

```mermaid
flowchart TB
    A[Sinoatrial node: sets the rhythm] --> B[Atrial muscle contracts]
    B --> C[Atrioventricular node: delay of about 100 ms]
    C --> D[Bundle of His]
    D --> E[Purkinje fibers]
    E --> F[Ventricular muscle contracts]
```
*Diagram 2. The cardiac conduction system (delay value from Betts et al., 2022).*

The delay at the atrioventricular node lets the atria finish contracting before the ventricles start. Intrinsic pacemaker systems also exist in invertebrates and have been conserved through evolution (Burkhard et al., 2017).

## 5. The cardiac cycle and heart rate across species

The familiar diagram splits the cardiac cycle into atrial systole of 0.1 s, ventricular systole of 0.3 s and a shared diastole of 0.4 s. That adds up to 0.8 s, or 60 / 0.8 = 75 beats per minute. These are illustrative values for a resting adult. Betts and colleagues (2022) give similar numbers: atrial systole about 100 ms, ventricular systole about 270 ms, ventricular diastole about 430 ms; the resting adult heart rate ranges from 60 to 100 beats per minute, averaging about 75.

Those three numbers time the atria and the ventricles separately, so you should not simply add them into one cycle. What they show is that ventricular diastole takes up the largest share. As heart rate rises, the time the heart spends in diastole shrinks, and the ventricles have less time to fill (Betts et al., 2022).

The average heart rate also allows a quick check. Cardiac output equals heart rate times stroke volume, $CO = HR \times SV$; Betts and colleagues (2022) give an average resting cardiac output of about 5.25 L/min for a 70 kg person. Divided by 75 beats per minute, each ventricular contraction ejects about 70 mL of blood.

Across species, heart rate falls as body mass rises, but not in inverse proportion, $f \propto 1/M$. Lindstedt and Schaeffer (2002) summarize that biological rhythms such as heart rate and breathing rate in mammals scale with roughly $M^{-1/4}$, while cardiac output scales with roughly $M^{3/4}$.

![Two functional forms of heart rate versus body mass, normalized to 1 at 1 kg](/vault-assets/bv-25-tuan-hoan-va-can-bang-noi-moi-1-en-8deb7b7f.webp)
*Figure 1. Two functional forms of heart rate versus body mass, normalized to 1 at 1 kg. An illustration of functional form, not measured data.*

From 10 g to 10 tonnes, body mass increases $10^6$-fold. If $f \propto 1/M$, heart rate would drop a millionfold; under $M^{-1/4}$ it drops only $10^{6/4} \approx 31.6$-fold. Figure 1 shows the difference: on log axes, the two assumptions are straight lines with slopes of −1 and −1/4. Bigger animals do have slower hearts, but the decline follows the −1/4 power of body mass, which is far gentler than inverse proportion.

## 6. Blood pressure and blood velocity

Blood pressure is the force blood exerts on vessel walls; a typical systolic value (when the ventricles contract) is about 120 mmHg, and a typical diastolic value (when they relax) is about 80 mmHg (Betts et al., 2022). Blood flows from higher to lower pressure; flow is proportional to the pressure difference and inversely proportional to resistance, $Q = \Delta P / R$. Resistance rises when blood is more viscous or vessels are longer, and it rises sharply when vessels narrow, because $R$ is inversely proportional to the fourth power of the radius: halve the radius and resistance increases 16-fold. Blood pressure rises and falls with cardiac output and blood volume (Betts et al., 2022). Pressure drops along the path, most steeply in the arterioles, where resistance is greatest.

Velocity is not the same as flow. Flow $Q$ is the volume of blood passing through one tier of vessels per unit time; in steady state, $Q$ is the same in the aorta, across all capillaries together and in the venae cavae. Average velocity is $v = Q/A$, where $A$ is the **total** cross-sectional area of that tier (Urone & Hinrichs, 2022).

```python
import math

# Example values from OpenStax College Physics 2e, section 12.1
Q = 5.0e-3 / 60          # resting cardiac output: 5.0 L/min -> m³/s
r_aorta = 10e-3          # aortic radius: 10 mm
v_cap = 0.33e-3          # blood speed in capillaries: 0.33 mm/s
d_cap = 8.0e-6           # diameter of one capillary: 8.0 µm

A_aorta = math.pi * r_aorta**2
v_aorta = Q / A_aorta                 # v = Q / A
A_cap_total = Q / v_cap               # total capillary cross-section required
A_one_cap = math.pi * (d_cap / 2)**2
n_cap = A_cap_total / A_one_cap

print(f"Speed in the aorta: {v_aorta:.2f} m/s")
print(f"Total capillary cross-section: {A_cap_total*1e4:.0f} cm²  (aorta: {A_aorta*1e4:.1f} cm²)")
print(f"Estimated number of capillaries: {n_cap:.1e}")
print(f"Total cross-section {A_cap_total/A_aorta:.0f} times larger, speed {v_aorta/v_cap:.0f} times slower")
# Speed in the aorta: 0.27 m/s
# Total capillary cross-section: 2525 cm²  (aorta: 3.1 cm²)
# Estimated number of capillaries: 5.0e+09
# Total cross-section 804 times larger, speed 804 times slower
```

Each capillary is tiny, but about 5 billion of them add up to a total cross-section of about 2,500 cm², roughly 800 times that of the aorta, so blood slows down about 800-fold. Slow flow in the capillaries gives substances more time to be exchanged (Betts et al., 2022).

## Part B – Homeostasis

## 7. Homeostasis: from Cannon to the negative feedback loop

Claude Bernard wrote about the "internal environment" (milieu intérieur); Walter Cannon coined the term homeostasis (Modell et al., 2015) and set it out systematically in a 1929 review (Cannon, 1929). Homeostasis is the maintenance of a relatively stable internal environment in the body.

Introductory textbooks use different terms and diagrams for this concept, so Modell and colleagues (2015) proposed a standard model. Betts and colleagues (2022) use these components:

- **Set point**: the physiological value around which the normal range fluctuates.
- **Normal range**.
- **Sensor** (receptor): monitors the value.
- **Control center**: compares the value with the normal range.
- **Effector**: produces the change that reverses the deviation.

```mermaid
flowchart TB
    A[Variable moves away from set point] --> B[Sensor detects the change]
    B --> C[Control center compares with set point]
    C --> D[Effector responds]
    D --> E[Variable returns close to set point]
    E -.->|negative feedback: reduces the original stimulus| B
```
*Diagram 3. A generic negative feedback loop.*

Betts and colleagues (2022) use blood glucose as the example: after a meal, pancreatic cells detect excess glucose and secrete insulin; cells take up glucose until its concentration returns to the normal range, and the signal for insulin secretion falls with it. Here the pancreas is both sensor and control center. One organ can play two roles, so ask "what is doing the sensing?" rather than looking for a separate organ for each role.

Negative feedback reduces a deviation. Positive feedback amplifies it: during childbirth, stretching of the cervix triggers oxytocin release, and oxytocin strengthens contractions until the baby is born; blood clotting is also self-amplifying (Betts et al., 2022).

## 8. Four feedback loops: water, Na⁺, glucose, pH

### Water: ADH

Osmoreceptors in the hypothalamus detect a rise in blood osmolality. The hypothalamus triggers thirst and causes the posterior pituitary to release ADH into the blood. ADH inserts aquaporins into the membranes of collecting duct cells, so more water is reabsorbed and urine becomes scant and concentrated (Betts et al., 2022). When osmolality falls, ADH falls, aquaporins are withdrawn from the membrane, and urine output increases.

### Na⁺ and volume: renin–angiotensin–aldosterone

When extracellular fluid volume drops, the kidneys secrete renin. Renin starts the chain that produces angiotensin II; angiotensin II constricts blood vessels, raises blood pressure and stimulates the adrenal cortex to secrete aldosterone. Aldosterone increases Na⁺ reabsorption in the renal tubules, and water follows Na⁺ (Betts et al., 2022). Aldosterone is also released when blood K⁺ rises.

The ADH loop tracks **osmolality**; the renin–angiotensin–aldosterone loop tracks **volume and blood pressure**.

With heavy sweating, if more water is lost than salt, osmolality rises and volume falls at the same time. Following the two loops above, both ADH and aldosterone go up. ADH falls only when osmolality drops without a drop in volume, for example after drinking far too much water.

### Glucose: insulin and glucagon

High blood glucose: pancreatic β cells secrete insulin; insulin increases glucose uptake into muscle and fat tissue via GLUT4 and promotes glycogen synthesis (Röder et al., 2016). Low blood glucose: α cells secrete glucagon; glucagon stimulates the liver to break down glycogen and carry out gluconeogenesis (Röder et al., 2016). Adrenaline and noradrenaline also make the liver and muscle break glycogen down into glucose; glucocorticoids such as cortisol help supply raw material for making more glucose (Betts et al., 2022).

### pH: three lines of defense

Arterial blood pH has a reference range of 7.35–7.45 (Betts et al., 2022). Three lines of defense keep pH in range: buffers, the lungs and the kidneys (Hamm et al., 2015).

Proteins account for about two-thirds of the buffering capacity of blood and most of the buffering inside cells; hemoglobin is the main protein buffer in red blood cells. The bicarbonate system is the main buffer of interstitial fluid; at normal pH, bicarbonate and carbonic acid are present in a 20 : 1 ratio. The lungs adjust pH within minutes by exhaling CO₂; the kidneys need hours to days (Betts et al., 2022).

Proteins have the largest buffering capacity. Bicarbonate matters in a different way: both of its components are regulated by the lungs and kidneys. The respiratory side is a true control loop. Chemoreceptors in the walls of the aorta and carotid arteries and in the brain detect changes in CO₂ and pH, and the respiratory center in the medulla oblongata adjusts breathing (Betts et al., 2022).

| Variable | Sensor | Control center | Effector | Signal | Direction |
|---|---|---|---|---|---|
| Osmolality | Hypothalamic osmoreceptors | Hypothalamus | Collecting duct; drinking behavior | ADH, thirst | Negative |
| Volume, Na⁺ | Juxtaglomerular apparatus | Kidney, adrenal cortex | Renal tubules, blood vessels | Renin → angiotensin II → aldosterone | Negative |
| Glucose | Pancreatic α and β cells | Pancreas | Liver, muscle, fat tissue | Insulin, glucagon | Negative |
| pH (respiratory side) | Chemoreceptors in aorta, carotid arteries, brain | Respiratory center in the medulla oblongata | Lungs (minutes); kidneys add compensation (hours–days) | CO₂, H⁺, HCO₃⁻ | Negative |

*Table 2. Four negative feedback loops. Buffers are not part of the control loop: they neutralize H⁺ instantly, before the sensors can respond (after Betts et al., 2022; Hamm et al., 2015).*

## 9. The zebrafish embryo heart: a readout of life

According to the staging series by Kimmel and colleagues (1995), at 28.5 °C a zebrafish embryo already has a heartbeat by the Prim-5 stage, about 24 hours after fertilization, and hatches during the 48–72 hour period. Bakkers (2011) reviews why zebrafish became a model for studying heart development and human heart disease.

In toxicology, heartbeat serves as a "readout" of life. The OECD 236 fish embryo acute toxicity test lists the absence of a heartbeat among the criteria for embryo death (OECD, 2013). You can see how this criterion is applied in a specific experiment in [propylene glycol toxicity in zebrafish embryos](/en/blog/danh-gia-tac-dong-cua-propylene-glycol-pg-len-su-phat-trien-phoi-ca-ngua-van/).

The criterion yields only yes/no data; counting the heart rate of each embryo from short videos gives a quantitative variable that can be compared across concentrations with [hypothesis testing](/en/blog/kiem-dinh-gia-thiet-thong-ke-trong-nghien-cuu-sinh-hoc/).

## 10. Conclusion

<div class="callout callout-warning">
<p class="callout-title">Statements that need more precision</p>

- "The heart evolved from 2 to 3 to 4 chambers" → the four-chambered heart arose independently in birds and mammals.
- "Mixed blood is inefficient" → the degree of mixing varies by state; the adaptive meaning of shunts is still debated.
- "Above threshold, the heart contracts harder" → above threshold it still contracts maximally; force changes with stretch and sympathetic input.
- "Heart rate is inversely proportional to body mass" → roughly $M^{-1/4}$.
- "Blood velocity is inversely proportional to the cross-section of a vessel segment" → to the **total** cross-section.
- "Proteins are the strongest buffer" → strongest in capacity; bicarbonate matters because the lungs and kidneys regulate it.

</div>

The four-chambered heart is one solution to high metabolic demand, and it arose at least twice; a heart with shunts is another solution, and its value is still being tested experimentally. Homeostasis, too, is better learned as a control loop with a set point than as a list of hormones. When you meet a new situation, such as blood loss or a salty meal, ask three questions: which variable has shifted, which loop detects it, and which way does the response push it?

This review does not go deep into electrophysiology or pathology. Read next: [review and exam tips](/en/blog/tong-on-va-meo-lam-bai/), or [water and mineral transport in plants](/en/blog/trao-doi-nuoc-va-khoang-o-thuc-vat/) to compare with a transport system that needs no heart.

## References

Bakkers, J. (2011). Zebrafish as a model to study cardiac development and human cardiac disease. *Cardiovascular Research, 91*(2), 279–288. https://doi.org/10.1093/cvr/cvr098

Betts, J. G., Young, K. A., Wise, J. A., Johnson, E., Poe, B., Kruse, D. H., Korol, O., Johnson, J. E., Womble, M., & DeSaix, P. (2022). *Anatomy and physiology 2e*. OpenStax. https://openstax.org/books/anatomy-and-physiology-2e/pages/1-introduction (sections 1.5, 17.6, 19.2, 19.3, 19.4, 20.2, 25.8, 26.2, 26.3, 26.4, 26.5)

Burkhard, S., van Eif, V., Garric, L., Christoffels, V. M., & Bakkers, J. (2017). On the evolution of the cardiac pacemaker. *Journal of Cardiovascular Development and Disease, 4*(2), 4. https://doi.org/10.3390/jcdd4020004

Cannon, W. B. (1929). Organization for physiological homeostasis. *Physiological Reviews, 9*(3), 399–431. https://doi.org/10.1152/physrev.1929.9.3.399

Clark, M. A., Douglas, M., & Choi, J. (2018). *Biology 2e*. OpenStax. https://openstax.org/books/biology-2e/pages/40-1-overview-of-the-circulatory-system

Eme, J., Gwalthney, J., Owerkowicz, T., Blank, J. M., & Hicks, J. W. (2010). Turning crocodilian hearts into bird hearts: Growth rates are similar for alligators with and without right-to-left cardiac shunt. *Journal of Experimental Biology, 213*(15), 2673–2680. https://doi.org/10.1242/jeb.042051

Farmer, C. G., Uriona, T. J., Olsen, D. B., Steenblik, M., & Sanders, K. (2008). The right-to-left shunt of crocodilians serves digestion. *Physiological and Biochemical Zoology, 81*(2), 125–137. https://doi.org/10.1086/524150

Hamm, L. L., Nakhoul, N., & Hering-Smith, K. S. (2015). Acid-base homeostasis. *Clinical Journal of the American Society of Nephrology, 10*(12), 2232–2242. https://doi.org/10.2215/CJN.07400715

Hicks, J. W. (2002). The physiological and evolutionary significance of cardiovascular shunting patterns in reptiles. *News in Physiological Sciences, 17*(6), 241–245. https://doi.org/10.1152/nips.01397.2002

Hillman, S. S., & Hedrick, M. S. (2015). A meta-analysis of in vivo vertebrate cardiac performance: Implications for cardiovascular support in the evolution of endothermy. *Journal of Experimental Biology, 218*(8), 1143–1150. https://doi.org/10.1242/jeb.118372

Jensen, B., Moorman, A. F. M., & Wang, T. (2014). Structure and function of the hearts of lizards and snakes. *Biological Reviews, 89*(2), 302–336. https://doi.org/10.1111/brv.12056

Jensen, B., Wang, T., Christoffels, V. M., & Moorman, A. F. M. (2013). Evolution and development of the building plan of the vertebrate heart. *Biochimica et Biophysica Acta – Molecular Cell Research, 1833*(4), 783–794. https://doi.org/10.1016/j.bbamcr.2012.10.004

Kimmel, C. B., Ballard, W. W., Kimmel, S. R., Ullmann, B., & Schilling, T. F. (1995). Stages of embryonic development of the zebrafish. *Developmental Dynamics, 203*(3), 253–310. https://doi.org/10.1002/aja.1002030302

Lindstedt, S. L., & Schaeffer, P. J. (2002). Use of allometry in predicting anatomical and physiological parameters of mammals. *Laboratory Animals, 36*(1), 1–19. https://doi.org/10.1258/0023677021911731

Modell, H., Cliff, W., Michael, J., McFarland, J., Wenderoth, M. P., & Wright, A. (2015). A physiologist's view of homeostasis. *Advances in Physiology Education, 39*(4), 259–266. https://doi.org/10.1152/advan.00107.2015

OECD. (2013). *Test No. 236: Fish embryo acute toxicity (FET) test*. OECD Guidelines for the Testing of Chemicals, Section 2. OECD Publishing. https://doi.org/10.1787/9789264203709-en

Röder, P. V., Wu, B., Liu, Y., & Han, W. (2016). Pancreatic regulation of glucose homeostasis. *Experimental & Molecular Medicine, 48*(3), e219. https://doi.org/10.1038/emm.2016.6

Rohr, S. (2004). Role of gap junctions in the propagation of the cardiac action potential. *Cardiovascular Research, 62*(2), 309–322. https://doi.org/10.1016/j.cardiores.2003.11.035

Urone, P. P., & Hinrichs, R. (2022). *College physics 2e*. OpenStax. https://openstax.org/books/college-physics-2e/pages/12-1-flow-rate-and-its-relation-to-velocity
