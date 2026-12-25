---
title: 'The lac operon and gene regulation: from Jacob and Monod to allolactose'
type: article
tags:
  - article
  - biology
  - genetics
  - gene-regulation
  - molecular-biology
section: Sinh học
folder: Sinh học / Kiến thức chung / B - Cơ chế di truyền và biến dị
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Sinh học/BV - 05 - Điều hoà hoạt động gen
  (EN).md
url: /en/blog/dieu-hoa-hoat-dong-gen/
topic: biology
updated: '2026-12-03'
date: '2026-12-03'
status: draft
order: 5
lang: en
translationUrl: /blog/dieu-hoa-hoat-dong-gen/
translationTitle: >-
  Operon lac và điều hoà hoạt động gen: từ thí nghiệm Jacob–Monod đến
  allolactose
description: >-
  What the lac operon is, how allolactose and CAP–cAMP control it, and how Jacob
  and Monod's experiments built the model. A sourced explainer.
isIndex: false
---
Gene regulation is how a cell decides which genes get transcribed and translated, and how much. In the bacterium *Escherichia coli*, the textbook example is the lac operon, a cluster of three genes (lacZ, lacY, lacA) that lets the cell use the sugar lactose. The operon is locked by the repressor protein LacI, and the molecule that unlocks it inside the cell is allolactose, not lactose itself: about half of the lactose molecules that react with β-galactosidase are converted into allolactose (Juers et al., 2012). This piece is written for advanced high school biology students and first-year undergraduates. It walks through the on–off mechanism, the experiments by Jacob and Monod (Nobel Prize, 1965) behind the diagram, the roles of glucose and CAP–cAMP, bistability, and regulation in eukaryotes.

<div class="callout callout-note">
<p class="callout-title">Quick summary</p>

- The **lac operon** consists of a promoter, an operator, and three genes (lacZ, lacY, lacA) transcribed into **a single mRNA**; the regulatory gene lacI sits outside the operon.
- **Negative lock:** the LacI repressor binds the operator; **allolactose** binds LacI and makes it let go.
- **Positive key:** CAP–cAMP helps RNA polymerase start transcription; glucose holds the operon down mainly by keeping the inducer out of the cell.
- The model was deduced from mutants and partial diploids before anyone had seen the repressor, then confirmed by biochemistry and crystal structures.

</div>

## 1. What gene regulation is and what the lac operon contains

Nearly every cell in a multicellular organism carries the same genome, yet only a small fraction of its genes are active at any given moment. Which genes are on depends on the cell type, the developmental stage, and [environmental conditions](/en/blog/di-truyen-ngoai-nhan-moi-truong-va-bien-di/). A cell can tune a gene's output at several levels: chromosome, transcription, post-transcription, translation, and post-translation. In bacteria the main level is **transcription**, meaning whether RNA polymerase starts making mRNA from a stretch of DNA at all (for a refresher, see [DNA replication, transcription, and translation](/en/blog/nhan-doi-dna-phien-ma-va-dich-ma/)).

For *E. coli*, the problem is very concrete. With no lactose around, don't waste energy making enzymes to break it down; once lactose shows up, have those enzymes fast. The solution is the **operon**: a group of adjacent structural genes controlled by a single operator and transcribed into one shared mRNA (Jacob, 1965).

**Table 1.** Components of the lac operon and its regulatory gene

| Component | Nature | Function |
|---|---|---|
| lacI (regulatory gene, labeled R) | gene outside the operon, with its own promoter | encodes the LacI repressor, transcribed constantly |
| P (promoter) | DNA sequence | where RNA polymerase recognizes and binds |
| O (operator) | DNA sequence | where the repressor binds |
| lacZ | structural gene | β-galactosidase: hydrolyzes lactose, makes allolactose |
| lacY | structural gene | lactose permease: brings lactose into the cell |
| lacA | structural gene | galactoside acetyltransferase: physiological role unclear |

Two details often get skipped. First, lacI is **not part of the operon**. It has its own promoter, a weak one, and is transcribed constantly at a low level, so the cell always has some repressor on hand (Calos, 1978). Second, the three structural genes do not all "break down lactose." Only LacZ cleaves lactose; LacY is a transporter; and the biological role of LacA is still an open question (Roderick, 2005).

## 2. How the lac operon turns on and off

### 2.1. When there is no lactose

The lacI gene is transcribed and translated into the **repressor** protein LacI. The repressor binds the operator, which sits just downstream of the promoter, so RNA polymerase cannot transcribe lacZ, lacY, and lacA.

Even so, the operon is never completely off. By tracking single fluorescently tagged permease molecules, Choi and colleagues (2008) found that uninduced cells still carry a few permeases in their membranes, because the repressor occasionally partly lets go of the DNA. This basal level is the "door" that lets lactose in when it appears. If the operon were shut off completely, lactose could not get in to unlock the very operon that imports it.

### 2.2. When lactose is present: allolactose is the real key

Lactose enters the cell through the few LacY molecules already present. The small amount of β-galactosidase on hand then does one of two things. It either hydrolyzes lactose into glucose and galactose, or it transfers the galactose to the O6 position of the glucose it has just released, producing **allolactose**. About 50% of the lactose molecules that react with the enzyme take this second route (Juers et al., 2012). Lactose and allolactose are both made of galactose and glucose and differ only in the linkage (β-1,4 versus β-1,6). It is allolactose that binds the repressor.

When allolactose binds, the repressor changes shape (an allosteric change) and its affinity for the operator drops (Lewis, 2005). It leaves the DNA, RNA polymerase transcribes lacZ, lacY, and lacA into one mRNA, and ribosomes translate three proteins. More LacY pulls in more lactose, and more LacZ makes more allolactose. That is a positive feedback loop, and section 6 comes back to it.

Lactose on its own is not enough to unlock the operon. A strain with a fully broken lacZ still makes LacY when grown with IPTG, but not when grown with lactose (Juers et al., 2012). Back in the 1950s, when Monod's group compared many galactosides, they saw that lactose was a good substrate for the enzyme but had no inducing activity of its own (Monod, 1965). The answer came in 1972, when Jobe and Bourgeois identified the natural inducer as allolactose (Jobe & Bourgeois, 1972).

**IPTG** (isopropyl-β-D-thiogalactoside) is a "gratuitous" inducer: it binds the repressor but is not broken down by β-galactosidase, so its concentration stays steady (Lewis et al., 1996). From 1954 on, Monod's group used thiogalactosides this way to separate induction from sugar metabolism (Monod, 1965). Today IPTG is used to switch on the expression of recombinant proteins.

```mermaid
flowchart TB
    A[No lactose] --> B[LacI binds the operator]
    B --> C[lacZ, lacY, lacA transcribed only at basal level]
    D[Lactose present] --> E[LacZ converts some lactose into allolactose]
    E --> F[Allolactose binds LacI, LacI leaves the operator]
    F --> G[RNA polymerase transcribes lacZ, lacY, lacA into one mRNA]
```

### 2.3. How often Z, Y, A and lacI are transcribed

Z, Y, and A sit on one mRNA, so every time the operon opens, all three are transcribed together: they are transcribed the same number of times. Early genetic evidence for this was that every mutation making the operon constitutive, whether in the regulatory gene or the operator, affected all three proteins **at the same time and to the same degree** (Jacob, 1965).

lacI and Z, Y, A all sit on the bacterial chromosome, so they are replicated the same number of times. But lacI has its own promoter, so the number of times it is transcribed is generally **different** from Z, Y, A and does not depend on lactose. One more caveat: being transcribed the same number of times does not mean equal amounts of protein, because protein levels also depend on translation efficiency and on how stable each protein is.

## 3. How the model was deduced: the logic of Jacob and Monod's experiments

Jacob and Monod worked out the diagram in section 2 before anyone had purified the repressor. Their only tools were mutants, bacterial conjugation, and genetic logic.

### 3.1. From "adaptive enzymes" to two classes of mutants

Around 1940, Monod noticed that *E. coli* grown on certain pairs of sugars showed a two-phase growth curve separated by a pause, a phenomenon called **diauxie**. André Lwoff suggested it had to do with "adaptive enzymes," enzymes that appear only when their substrate is present (Monod, 1965). By the 1950s, two kinds of mutants were known: one lost the active enzyme, and the other made the enzyme even without an inducer, a state called **constitutive** expression (Jacob, 1965).

### 3.2. The PaJaMo experiment: "inhibiting an inhibitor"

Pardee, Jacob, and Monod (1959) used conjugation. A donor cell transferred a chromosome segment carrying lac alleles into a recipient carrying mutant alleles, creating a temporary diploid zygote. The PaJaMo experiment produced two surprising results (Monod, 1965):

1. The newly introduced z gene began making β-galactosidase almost immediately and at full speed, one of the roots of the short-lived mRNA hypothesis.
2. The "inducible" allele of the i gene was dominant over the "constitutive" allele, but the dominance showed up only slowly.

The second result makes sense if the i gene makes a **cytoplasmic product** that blocks enzyme synthesis and takes time to build up. The group called it the **repressor**; the inducer does not order the enzyme to be made but instead **inhibits an inhibitor** (Monod, 1965).

### 3.3. Partial diploids and the cis/trans test

If there is a repressor, there must be a place on the DNA that receives it. Jacob (1965) explained this with an image of two doors, each with a receiver, and two transmitters both sending the signal "close the door." If one transmitter breaks, the other still transmits and both doors stay shut: a broken transmitter is **recessive**. If one receiver breaks, only its own door opens: a broken receiver is **dominant**, but it acts only in **cis** (on the same DNA molecule), not in **trans** (on another molecule).

The test required bacteria that were stably diploid for the lac region. Jacob's group isolated an F episome that had picked up a neighboring piece of the chromosome; bacteria carrying this episome (F′ lac) were stable **partial diploids** in which any combination of alleles could be assembled. The constitutive mutants fell into exactly two groups, as predicted (Jacob, 1965):

- A **recessive** group, defining the "transmitter": the regulatory gene i (now lacI), with mutants labeled i⁻.
- A **dominant** group that made only genes on the same chromosome (cis) constitutive, defining the "receiver": the **operator**, with mutants labeled o^c.

Table 2 sums up this logic with a few illustrative genotypes, reconstructed from the descriptions in Jacob (1965) and Monod (1965).

**Table 2.** The cis/trans test: is β-galactosidase made?

| Genotype (F′ / chromosome) | No inducer | With inducer | Conclusion |
|---|---|---|---|
| i⁺ o⁺ z⁺ (wild type) | no | yes | inducible |
| i⁻ o⁺ z⁺ | yes | yes | constitutive |
| F′ i⁺ o⁺ z⁻ / i⁻ o⁺ z⁺ | no | yes | i⁺ dominant, product acts in trans |
| F′ i⁺ o^c z⁺ / i⁺ o⁺ z⁻ | yes | yes | o^c makes the z⁺ on the same molecule constitutive |
| F′ i⁺ o^c z⁻ / i⁺ o⁺ z⁺ | no | yes | o^c does not affect the other molecule: acts in cis |
| F′ i^s o⁺ z⁺ / i⁺ o⁺ z⁺ | no | no | i^s dominant, uninducible |

The definitions in Table 1 therefore rest on experiments: the regulatory gene makes a diffusible product (trans), and the operator is a stretch of DNA that makes no product (cis). lacI⁻ and lacO^c are also classic examples of regulatory mutations, the kind that does not break an enzyme but gets the timing and level of expression wrong (see [gene mutations](/en/blog/dot-bien-gen/)).

### 3.4. The i^s mutant: a prediction that came true

Monod (1965) reasoned that the repressor must recognize two things: the inducer and the operator. Losing the ability to recognize the operator gives the i⁻ type. If a mutation instead removed the ability to recognize the inducer while keeping operator binding, the bacterium would **never be inducible**. In a diploid, that mutation would be dominant both in cis and in trans, because the "deaf" repressor would still lock the operators on both DNA molecules. The group isolated exactly such mutants, now labeled i^s (super-repressor).

### 3.5. The promoter and the 1965 Nobel Prize

The 1961 model (Jacob & Monod, 1961) focused on the regulatory gene, the repressor, and the operator. By his 1965 Nobel lecture, Jacob's map of the lactose region had gained a **p (promoter)** between the i gene and the operator (Jacob, 1965). The familiar R – P – O – Z – Y – A diagram is the product of years of accumulated work, not the drawing from any single paper.

The 1965 Nobel Prize in Physiology or Medicine went to François Jacob, André Lwoff, and Jacques Monod for their discoveries concerning genetic control of enzyme and virus synthesis (Nobel Prize Outreach, n.d.). The "virus" part refers to lysogeny in phages, studied in Lwoff's laboratory, a system that also relies on a regulatory gene and a repressor (Jacob, 1965).

## 4. From black box to molecules: repressor, operators, and DNA loops

In 1966, Gilbert and Müller-Hill purified the lac repressor, turning a genetic concept into a protein that could be measured (Gilbert & Müller-Hill, 1966). Thirty years later, Lewis and colleagues (1996) published its crystal structure in three states: alone, bound to IPTG, and bound to a 21-base-pair symmetric operator fragment. The lac repressor is a **tetramer**, and the lac operon has **three sites** that it recognizes within about 500 base pairs. One tetramer can bind two sites at once, bending the DNA between them into a loop.

The "O" in the diagram is actually the main operator O1, accompanied by two auxiliary operators, O2 and O3. Oehler and colleagues (1990) knocked out the operators on the chromosome one by one and found:

- Losing O2 or O3: repression dropped about 2–3-fold.
- Losing both: repression dropped more than 50-fold.
- With only O1 left: the repressor managed only about 20-fold repression; a dimeric form, unable to form a loop, repressed just as weakly.

The group concluded that the cooperation between operators comes from the DNA loop formed by the tetramer.

```mermaid
flowchart TB
    T[One LacI tetramer has two DNA-binding ends] --> A[One end binds O1]
    T --> B[The other end binds O2 or O3]
    A --> L[DNA between the two operators bends into a loop]
    B --> L
    L --> K[Repression much stronger than with O1 alone]
```

The DNA loop also explains the basal level from section 2.1: the tetramer releases one operator but stays attached to the DNA, and in that brief window a little mRNA gets made (Choi et al., 2008). After fifty years of genetic, biochemical, and structural testing, the principles of the operon model and of allosteric switching have stayed essentially unchanged (Lewis, 2013).

## 5. Positive control: CAP–cAMP and the glucose story

### 5.1. CAP–cAMP, the positive key

The repressor answers only one question: is lactose present? When glucose is also available, bacteria use glucose first and switch to lactose afterward, producing two-phase growth. Glucose suppressing the use of other carbon sources is called carbon catabolite repression, and bacteria have many mechanisms for it (Görke & Stülke, 2008).

Zubay, Schwartz, and Beckwith (1970) used a cell-free system that synthesized β-galactosidase and found that cAMP was needed to start mRNA synthesis. cAMP and a protein that binds it, **CAP** (also called CRP), form a **positive control system**. According to the review by Busby and Ebright (1999), at **class I** promoters CAP binds upstream of RNA polymerase and contacts the C-terminal domain of the α subunit, helping the enzyme bind the promoter; at **class II** promoters CAP also contacts the N-terminal domain of the α subunit, helping the complex shift into the "open" state. At an introductory level: CAP–cAMP helps RNA polymerase bind and start transcription more efficiently. The lac promoter is the classic example of a promoter under both positive control by CRP and negative control by LacI (Borukhov & Lee, 2005).

**Table 3.** State of the lac operon by glucose and lactose

| Glucose | Lactose | Repressor | CAP–cAMP | lacZYA transcription |
|---|---|---|---|---|
| yes | no | bound to operator | low in the older model (see 5.2) | basal |
| no | no | bound to operator | high | basal |
| yes | yes | mostly still bound, since little inducer gets in | low in the older model (see 5.2) | low |
| no | yes | off the operator | high | high |

### 5.2. An update: glucose blocks the entrance

The popular model explains the third row with cAMP: when glucose is present, cAMP is low and CAP is not activated. Inada, Kimata, and Aiba (1996) tested this directly during glucose–lactose diauxie:

1. cAMP and CRP levels in the lactose phase were **no higher** than in the glucose phase.
2. Adding cAMP from outside abolished the two-phase growth but **did not** abolish glucose's repression of β-galactosidase.
3. Knocking out lacI or adding IPTG made the glucose repression disappear.

Conclusion: glucose holds down β-galactosidase mainly through **inducer exclusion**. While the phosphoenolpyruvate-dependent sugar transport system (PTS) is bringing glucose in, it blocks LacY activity, so less lactose enters, less allolactose forms, and the repressor stays on the operator. Kimata and colleagues (1997) found that strongly increasing the amount of LacY made the glucose effect disappear. They added that CRP–cAMP is still needed for diauxie, but indirectly: it activates the ptsG gene, which encodes the main glucose transporter.

```mermaid
flowchart TB
    G[Glucose] --> P[PTS glucose transport system]
    L[Lactose] --> Y[LacY permease]
    C[cAMP binds CAP] --> R[CAP activates RNA polymerase]
    P -- inducer exclusion --> Y
    Y --> A[Allolactose makes LacI leave the operator]
    A --> M[Transcription of lacZ, lacY, lacA]
    R --> M
```

CAP–cAMP is still an activator the operon needs for strong expression. But "glucose lowers cAMP, so the operon shuts off" tells only half the story. In the glucose–lactose system, the main block sits at the entrance for the inducer.

## 6. An on–off switch: bistability and hysteresis

The positive feedback loop from section 2.2 has a consequence that a two-state diagram does not show. As early as 1957, Novick and Weiner titled their paper "Enzyme induction as an all-or-none phenomenon": enzyme induction is an **all-or-none** phenomenon (Novick & Weiner, 1957).

Ozbudak and colleagues (2004) built a **phase diagram** of the lactose utilization network and showed that the wild-type network is **bistable**, with **hysteresis**: a cell's state depends on whether it was already switched on. The group also converted the hysteretic response into a graded one and stressed that positive feedback by itself **does not guarantee** multistability. Choi and colleagues (2008) found the deciding event. At intermediate inducer concentrations, a genetically identical population splits into two phenotypes. The basal level comes from the tetramer **partially** letting go, while the rare moments when it leaves the DNA **completely** produce a large burst of permease that pushes the cell into the on state.

You can get an intuition for hysteresis from a toy model. Let x be the amount of LacY (normalized to 0–1) and u the external inducer concentration; the inducer inside the cell is proportional to u·x:

$$\frac{dx}{dt} = a_0 + (1 - a_0)\,\frac{(u x)^n}{K^n + (u x)^n} - x$$

The parameters are chosen by hand ($a_0 = 0.01$, $K = 1$) and not fitted to real data; full quantitative models are reviewed in Santillán and Mackey (2008). The code below sweeps u up and then down and records the steady state:

```python
import numpy as np

a0, K = 0.01, 1.0                        # basal level and threshold (chosen)

def steady_state(x, u, n, dt=0.05, steps=4000):
    """Run dx/dt = a0 + (1 - a0)·s^n/(K^n + s^n) - x to steady state, with s = u·x."""
    for _ in range(steps):
        s = u * x                        # inducer entering the cell scales with LacY
        x += dt * (a0 + (1 - a0) * s**n / (K**n + s**n) - x)
    return x

us = np.linspace(0.3, 7, 135)            # external inducer concentration
for n in (2, 1):
    going_up, x = [], a0                 # sweep up, starting from the "off" state
    for u in us:
        x = steady_state(x, u, n); going_up.append(x)
    going_down, x = [], 1.0              # sweep down, starting from the "on" state
    for u in us[::-1]:
        x = steady_state(x, u, n); going_down.append(x)
    going_up, going_down = np.array(going_up), np.array(going_down[::-1])
    print(f"n = {n}: switches on at u ≈ {us[np.argmax(going_up > 0.5)]:.2f}, "
          f"switches off at u ≈ {us[np.argmax(going_down > 0.5)]:.2f}")
# n = 2: switches on at u ≈ 5.10, switches off at u ≈ 2.00
# n = 1: switches on at u ≈ 2.00, switches off at u ≈ 2.00
```

![Illustrative simulation (chosen parameters, not measured data)](/vault-assets/bv-05-ieu-hoa-hoat-ong-gen-1-en-36b46c14.webp)
*Figure 1. Illustrative simulation (chosen parameters, not measured data). Left: with n = 2, a cell that is off switches on only when u exceeds about 5.1, while a cell that is on switches off only when u drops below about 2.0. Right: with n = 1, the same positive feedback loop, but no hysteresis.*

Figure 1 gives an intuitive picture of two points from Ozbudak and colleagues (2004): positive feedback can create a switch with "memory," but it does not always do so.

## 7. From prokaryotes to eukaryotes

The lac operon is an **inducible** system: a metabolite inactivates the repressor to turn genes on. Bacteria also have **repressible** systems such as the tryptophan biosynthesis operon, where the end product activates the repressor to turn genes off once there is enough (Jacob, 1965; Monod, 1965). Both use the same trio of regulatory gene, repressor, and operator; only the direction of the signal is reversed.

Eukaryotes use the same principle, but add several levels of regulation that bacteria lack or use less.

**Table 4.** Levels of gene regulation

| Level | Eukaryotes (examples) | Prokaryotes (examples) |
|---|---|---|
| Chromosome | histone modification, DNA methylation | minor role |
| Transcription | transcription factors, enhancers | main level: LacI, CAP–cAMP |
| Post-transcription | alternative splicing, mRNA export from the nucleus | transcription and translation share one compartment |
| Translation | control of translation initiation | present, less prominent in the lac system |
| Post-translation | protein modification and degradation | control of protein activity, e.g., PTS inhibiting LacY (inducer exclusion) |

In animal embryos, gene regulation also serves as a "memory" that keeps a cell's fate through many divisions; histones, DNA methylation, and splicing are covered in [Cell commitment and the regulation of gene expression](/en/blog/cell-commitment-and-differential-gene-expression/). Hysteresis in the lac operon is a kind of memory too, but through an entirely different mechanism.

## 8. Five common misconceptions

**Table 5.** The simplified statement and a more accurate one

| Simplified statement | More accurate | Source |
|---|---|---|
| Lactose binds the repressor | Allolactose, made from lactose by β-galactosidase, binds the repressor | Jobe & Bourgeois (1972); Juers et al. (2012) |
| The regulatory gene R is part of the operon | lacI lies outside the operon and has its own promoter | Calos (1978) |
| Z, Y, and A are all lactose-digesting enzymes | Only LacZ breaks lactose down; LacY transports it; LacA's role is unclear | Roderick (2005) |
| Without lactose, Z, Y, and A are not transcribed at all | There is very low basal transcription, which induction depends on | Choi et al. (2008) |
| Glucose represses the lac operon by lowering cAMP | In glucose–lactose diauxie, it is mainly inducer exclusion | Inada et al. (1996); Kimata et al. (1997) |

When answering a mechanism question on an exam, you can write "lactose (in fact allolactose, an isomer of lactose) binds the repressor." That keeps the familiar phrasing while staying accurate at the molecular level.

## Conclusion

After more than sixty years, the core of the Jacob–Monod model still stands: a diffusible repressor acting in trans locks a DNA sequence acting in cis, and the inducer unlocks it by changing the repressor's shape. What has changed is the detail. The real key is allolactose, the lock has three operators and a DNA loop, the operon also needs the positive key CAP–cAMP, and glucose blocks it mainly at the entrance. The lacI⁻, lacO^c, and i^s mutants that helped build the model also lead into the next article, on [gene mutations](/en/blog/dot-bien-gen/).

## References

Borukhov, S., & Lee, J. (2005). RNA polymerase structure and function at lac operon. *Comptes Rendus Biologies, 328*(6), 576–587. https://doi.org/10.1016/j.crvi.2005.03.007

Busby, S., & Ebright, R. H. (1999). Transcription activation by catabolite activator protein (CAP). *Journal of Molecular Biology, 293*(2), 199–213. https://doi.org/10.1006/jmbi.1999.3161

Calos, M. P. (1978). DNA sequence for a low-level promoter of the lac repressor gene and an 'up' promoter mutation. *Nature, 274*(5673), 762–765. https://doi.org/10.1038/274762a0

Choi, P. J., Cai, L., Frieda, K., & Xie, X. S. (2008). A stochastic single-molecule event triggers phenotype switching of a bacterial cell. *Science, 322*(5900), 442–446. https://doi.org/10.1126/science.1161427

Gilbert, W., & Müller-Hill, B. (1966). Isolation of the lac repressor. *Proceedings of the National Academy of Sciences, 56*(6), 1891–1898. https://doi.org/10.1073/pnas.56.6.1891

Görke, B., & Stülke, J. (2008). Carbon catabolite repression in bacteria: Many ways to make the most out of nutrients. *Nature Reviews Microbiology, 6*(8), 613–624. https://doi.org/10.1038/nrmicro1932

Inada, T., Kimata, K., & Aiba, H. (1996). Mechanism responsible for glucose-lactose diauxie in *Escherichia coli*: Challenge to the cAMP model. *Genes to Cells, 1*(3), 293–301. https://doi.org/10.1046/j.1365-2443.1996.24025.x

Jacob, F. (1965). *Genetics of the bacterial cell* [Nobel lecture]. NobelPrize.org. https://www.nobelprize.org/uploads/2018/06/jacob-lecture.pdf

Jacob, F., & Monod, J. (1961). Genetic regulatory mechanisms in the synthesis of proteins. *Journal of Molecular Biology, 3*(3), 318–356. https://doi.org/10.1016/S0022-2836(61)80072-7

Jobe, A., & Bourgeois, S. (1972). lac repressor-operator interaction. VI. The natural inducer of the lac operon. *Journal of Molecular Biology, 69*(3), 397–408. https://doi.org/10.1016/0022-2836(72)90253-7

Juers, D. H., Matthews, B. W., & Huber, R. E. (2012). LacZ β-galactosidase: Structure and function of an enzyme of historical and molecular biological importance. *Protein Science, 21*(12), 1792–1807. https://doi.org/10.1002/pro.2165

Kimata, K., Takahashi, H., Inada, T., Postma, P., & Aiba, H. (1997). cAMP receptor protein-cAMP plays a crucial role in glucose-lactose diauxie by activating the major glucose transporter gene in *Escherichia coli*. *Proceedings of the National Academy of Sciences, 94*(24), 12914–12919. https://doi.org/10.1073/pnas.94.24.12914

Lewis, M. (2005). The lac repressor. *Comptes Rendus Biologies, 328*(6), 521–548. https://doi.org/10.1016/j.crvi.2005.04.004

Lewis, M. (2013). Allostery and the lac operon. *Journal of Molecular Biology, 425*(13), 2309–2316. https://doi.org/10.1016/j.jmb.2013.03.003

Lewis, M., Chang, G., Horton, N. C., Kercher, M. A., Pace, H. C., Schumacher, M. A., Brennan, R. G., & Lu, P. (1996). Crystal structure of the lactose operon repressor and its complexes with DNA and inducer. *Science, 271*(5253), 1247–1254. https://doi.org/10.1126/science.271.5253.1247

Monod, J. (1965, December 11). *From enzymatic adaptation to allosteric transitions* [Nobel lecture]. NobelPrize.org. https://www.nobelprize.org/uploads/2018/06/monod-lecture.pdf

Nobel Prize Outreach. (n.d.). *The Nobel Prize in Physiology or Medicine 1965*. NobelPrize.org. https://www.nobelprize.org/prizes/medicine/1965/summary/

Novick, A., & Weiner, M. (1957). Enzyme induction as an all-or-none phenomenon. *Proceedings of the National Academy of Sciences, 43*(7), 553–566. https://doi.org/10.1073/pnas.43.7.553

Oehler, S., Eismann, E. R., Krämer, H., & Müller-Hill, B. (1990). The three operators of the lac operon cooperate in repression. *The EMBO Journal, 9*(4), 973–979. https://doi.org/10.1002/j.1460-2075.1990.tb08199.x

Ozbudak, E. M., Thattai, M., Lim, H. N., Shraiman, B. I., & van Oudenaarden, A. (2004). Multistability in the lactose utilization network of *Escherichia coli*. *Nature, 427*(6976), 737–740. https://doi.org/10.1038/nature02298

Pardee, A. B., Jacob, F., & Monod, J. (1959). The genetic control and cytoplasmic expression of "inducibility" in the synthesis of β-galactosidase by *E. coli*. *Journal of Molecular Biology, 1*(2), 165–178. https://doi.org/10.1016/S0022-2836(59)80045-0

Roderick, S. L. (2005). The lac operon galactoside acetyltransferase. *Comptes Rendus Biologies, 328*(6), 568–575. https://doi.org/10.1016/j.crvi.2005.03.005

Santillán, M., & Mackey, M. C. (2008). Quantitative approaches to the study of bistability in the lac operon of *Escherichia coli*. *Journal of the Royal Society Interface, 5*(Suppl. 1), S29–S39. https://doi.org/10.1098/rsif.2008.0086.focus

Zubay, G., Schwartz, D., & Beckwith, J. (1970). Mechanism of activation of catabolite-sensitive genes: A positive control system. *Proceedings of the National Academy of Sciences, 66*(1), 104–110. https://doi.org/10.1073/pnas.66.1.104
