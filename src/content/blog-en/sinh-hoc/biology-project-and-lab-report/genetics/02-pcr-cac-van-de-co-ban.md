---
title: >-
  PCR from Principle to Variants: Taq, Efficiency, Master Mix and Contamination
  Control
type: article
tags:
  - article
  - biology
  - molecular-biology
  - pcr
  - genetics
section: Sinh học
folder: Sinh học / Biology Project and Lab Report / Genetics
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Sinh học/BV - 02 - PCR - Các vấn đề cơ bản
  (EN).md
url: /en/blog/cac-van-de-co-ban-polymerase-chain-reaction/
topic: biology
updated: '2026-12-25'
date: '2026-12-25'
status: draft
order: 2
lang: en
translationUrl: /blog/cac-van-de-co-ban-polymerase-chain-reaction/
translationTitle: 'PCR từ nguyên lý đến biến thể: Taq, hiệu suất, master mix và chống ngoại nhiễm'
description: >-
  What PCR is, why 2ⁿ is only an upper bound, Taq's 80 °C optimum, a 25 µl
  master mix, dUTP/UNG, nested, touchdown, hot-start and RT-PCR.
isIndex: false
---
PCR (polymerase chain reaction) copies a defined stretch of DNA in a tube through repeated three-step temperature cycles: denaturation at about 94 °C, primer annealing usually at 55–65 °C, and extension at about 72 °C. After n cycles the maximum number of copies is N₀·2ⁿ. A real reaction only reaches N₀·(1+E)ⁿ, with an efficiency E below 1, and then levels off in the plateau phase; 30 cycles at E = 0.9 give about 4.7 times fewer copies than theory predicts. Each later improvement to PCR fixed one specific problem: a heat-stable polymerase so no enzyme had to be added after every denaturation, dUTP/UNG to destroy old product, hot-start and touchdown to block mispriming, and RT-PCR for RNA targets. This article is written for second- and third-year students in biology, medicine and pharmacy, and for anyone new to a molecular biology lab.

<div class="callout callout-summary">
<p class="callout-title">Quick summary</p>

- 2ⁿ is an upper bound: at E = 0.8, thirty cycles yield about 24 times fewer copies than 2³⁰.
- The DNA polymerase of *Thermus aquaticus* has a temperature optimum of 80 °C; 72 °C is the conventional extension temperature and sits inside the 70–80 °C range.
- dUTP/UNG cuts carry-over contamination but does not fully destroy 250 copies under the recommended conditions; a negative control is still mandatory.

</div>

## 1. What PCR is and what happens in one cycle

A PCR contains template DNA carrying the target region, two primers (oligonucleotides that bind the two ends of the target on opposite strands), the four dNTPs, Mg²⁺ ions, a buffer and a heat-stable DNA polymerase (Lorenz, 2012). A thermal cycler repeats three steps:

1. **Denaturation**, about 94 °C: the two DNA strands separate.
2. **Annealing**, usually 55–65 °C: the primers pair with the two ends of the target.
3. **Extension**, about 72 °C: the polymerase adds dNTPs to the 3′ end of each primer and builds a new strand in the 5′→3′ direction, just as in [DNA replication](/en/blog/nhan-doi-dna-phien-ma-va-dich-ma/) inside the cell.

```mermaid
flowchart TB
    A["Denaturation ~94 °C<br/>strands separate"] --> B["Annealing 55–65 °C<br/>primers bind the template"]
    B --> C["Extension ~72 °C<br/>polymerase adds dNTPs to the 3′ end"]
    C -->|"repeat 25–40 cycles"| A
```

The polymerase can only extend a primer whose 3′-end nucleotide is correctly paired with the template, so the primers decide which region gets amplified. If a primer binds a near-matching site, or binds the other primer, the reaction still runs but makes unwanted products; sections 4 and 6 cover ways to prevent that.

In the first cycle, a new strand copied from genomic DNA has no fixed stopping point, so it runs past the target. Only when that strand serves as a template for the other primer is the new product cut off exactly at the two primer ends. From then on, products of defined length grow exponentially while the long products grow only linearly, so after ten or so cycles almost every copy of the target region is the segment between the two primers.

## 2. Why 2ⁿ is only an upper bound

### 2.1. The efficiency model

If every cycle doubled every target molecule, n cycles would give N = N₀·2ⁿ copies. In a real tube, some molecules are not primed in time or are not fully extended. The model N = N₀·(1+E)ⁿ, with 0 ≤ E ≤ 1, wraps that into one number: E is the fraction of molecules copied per cycle. "After n cycles you get 2ⁿ copies" is just the special case E = 1. The gap between E = 1 and E = 0.9 sounds small, but it gets raised to the 30th power (Table 1).

**Table 1.** Copies made from one template molecule after 30 cycles

| E | N/N₀ after 30 cycles | Fewer than 2³⁰ by |
| --- | --- | --- |
| 1.00 | 1.07×10⁹ | 1× |
| 0.95 | 5.0×10⁸ | 2.1× |
| 0.90 | 2.3×10⁸ | 4.7× |
| 0.80 | 4.6×10⁷ | 24× |

```python
n = 30
for E in [1.0, 0.95, 0.9, 0.8]:
    N = (1 + E) ** n          # N0 = 1 template copy
    print(f"E = {E:.2f}: {N:.2e} copies, {2**n / N:.1f} times fewer than 2^30")
```

You can also work backward. Saiki et al. (1985), the first PCR publication, reported that the β-globin segment was amplified about 220,000-fold. From N/N₀ = (1+E)ⁿ it follows that E = (N/N₀)^(1/n) − 1. The paper's abstract does not state the number of cycles, so the code below only shows how E shifts with the assumption: 20 cycles give E ≈ 0.85, 25 cycles give E ≈ 0.64. To get the actual E, you need the cycle number from the methods section of the full text.

```python
fold = 220_000                 # Saiki et al. (1985)
for n in [20, 25, 30]:
    E = fold ** (1 / n) - 1
    print(f"If {n} cycles: E = {E:.2f}")
```

### 2.2. The plateau phase

In late cycles the amount of product barely changes. That is the plateau phase. Kainz (2000) spiked reactions with a 1 kb double-stranded DNA fragment to mimic the end of a run: once the fragment outnumbered the polymerase molecules about 30-fold, Taq, Tfl and Pwo were all completely inhibited. Adding fresh polymerase to a mix that had already gone through many cycles brought activity back substantially. The author concluded that the main cause of the plateau is the polymerase binding to its own amplification product.

![Copies per cycle starting from 100 copies, for E = 1, 0.9 and 0.8, plus an E = 0.9 curve with a plateau](/vault-assets/bv-02-pcr-cac-van-e-co-ban-1-en-9ad0785a.webp)
*Figure 1. Copies per cycle starting from 100 copies, for E = 1, 0.9 and 0.8, plus an E = 0.9 curve with a plateau. Data simulated from the formula; the 10¹¹-copy ceiling of the plateau curve is arbitrary.*

The practical consequence: in end-point PCR, band intensity after 35 cycles reflects the plateau level more than the starting amount of template. If you want to quantify, you have to measure during the exponential phase.

### 2.3. Estimating E in real-time PCR

Real-time PCR measures fluorescence after every cycle. The threshold cycle, Ct, is the cycle at which the signal crosses a threshold; Ct falls linearly with log₁₀N₀, with a slope of −1/log₁₀(1+E). A slope of −3.32 corresponds to E = 1, and a slope of −3.6 to E ≈ 0.9.

```python
for slope in [-3.32, -3.45, -3.6]:
    E = 10 ** (-1 / slope) - 1
    print(f"slope = {slope}: E = {E:.2f}")
```

E can come from a dilution standard curve or from the log-linear phase of each sample; errors in baseline subtraction carry straight over into E (Ruijter et al., 2009). The MIQE guidelines require reporting the efficiency and how it was estimated (Bustin et al., 2009). Quantifying gene expression continues in [transcriptomics](/en/blog/transcriptomics-rna-seq-va-single-cell/).

## 3. Taq polymerase: why extension runs at 72 °C

The 1985 reaction used DNA polymerase from *Escherichia coli* (Saiki et al., 1985). That enzyme is destroyed at every denaturation step, so someone had to open the tube and add fresh enzyme after each cycle. The fix came from *Thermus aquaticus*, an extreme thermophile described by Brock and Freeze (1969). Chien et al. (1976) purified this species' DNA polymerase and measured a temperature optimum of 80 °C. The enzyme strictly requires a divalent cation (Mg²⁺ works well, Mn²⁺ less so), has a pH optimum of 8.0 in Tris-HCl buffer, a molecular weight of about 63,000–68,000, and no single-strand exonuclease activity.

Saiki et al. (1988) brought this enzyme into PCR. Nobody had to open the tube to add enzyme anymore, and because annealing and extension could run at higher temperatures, specificity, yield, sensitivity and product length all went up. A single-copy sequence was amplified more than 10 million-fold, and segments up to 2,000 bp amplified easily. A year later, Lawyer et al. (1989) cloned the 2,499 bp polymerase gene, which encodes 832 amino acids, and expressed it in *E. coli*, opening the way to recombinant Taq.

So why not extend at 80 °C? That 80 °C figure was measured on activated calf thymus DNA under enzyme assay conditions, not in a PCR cycle with short primers that have just annealed to the template (Chien et al., 1976). Lorenz (2012) gives Taq's optimal extension range as 70–80 °C, and 72 °C falls inside it. Taq needs about 1 minute for the first 2 kb, plus 1 minute for each additional kb: a 1.25 kb product needs 1 minute, a 4 kb product about 3 minutes. When the product is headed for cloning or sequencing, Pfu is the choice for high fidelity; it extends best at 75 °C and is slower, at about 2 minutes per kb (Lorenz, 2012).

## 4. Primers, annealing temperature and a 25 µl master mix

### 4.1. Primer design and choosing Ta

Common primer design rules: 15–30 nucleotides long; Tm of 52–58 °C; Tm values of the two primers within 5 °C of each other; a G or C at the 3′ end; and 3′ ends that are not complementary to each other or to another part of the same primer, which avoids primer dimers and hairpins (Lorenz, 2012). Tm depends on length and G + C content; the nearest-neighbor model gives a more accurate calculation (SantaLucia, 1998).

Ta is usually set about 5 °C below Tm (Lorenz, 2012), but that is only a starting point. Rychlik et al. (1990) showed that the optimal Ta depends on the Tm of the less stable primer–template pair and on the Tm of the product, with calculated values matching experiments within about 0.7 °C. A Ta either below or above the optimum can produce unwanted products and lower the yield. When a new primer pair gives several bands, the usual move is to run a Ta gradient or switch to touchdown (section 6.2).

### 4.2. Calculating a master mix for one 25 µl reaction

Table 2 is a volume-calculation exercise for a 25 µl reaction, made of 20 µl master mix and 5 µl sample, with dUTP and UNG added for contamination control (section 5). Volumes follow C₁V₁ = C₂V₂, with V₂ = 25 µl. The table shows how to do the math; it is not a recipe to copy as is. Take the dUTP/dTTP ratio and the UNG dose from your kit's instructions (sections 5.1 and 5.2).

**Table 2.** Example master mix calculation for a 25 µl reaction (20 µl mix + 5 µl sample); the dUTP and UNG rows only illustrate the calculation

| Component | Stock concentration | Final concentration or amount | µl/reaction | µl/100 reactions |
| --- | --- | --- | --- | --- |
| PCR buffer | 10× | 1× | 2.5 | 250 |
| MgCl₂ | 50 mM | 1.5 mM | 0.75 | 75 |
| dNTP | 25 mM each | 200 µM each | 0.2 | 20 |
| Forward primer | 100 µM (100 pmol/µl) | 0.4 µM (10 pmol) | 0.1 | 10 |
| Reverse primer | 100 µM (100 pmol/µl) | 0.4 µM (10 pmol) | 0.1 | 10 |
| dUTP | 100 mM | 200 µM | 0.05 | 5 |
| Taq polymerase | 5 U/µl | 1.25 U | 0.25 | 25 |
| UNG | 1 U/µl | 1 U | 1.0 | 100 |
| Deionized water | – | – | 15.05 | 1,505 |
| **Total mix** | | | **20.0** | **2,000** |

```python
import pandas as pd

V_RXN, V_MIX, N_RXN = 25, 20, 100   # µl reaction, µl mix, number of reactions
mix = pd.DataFrame([
    ("PCR buffer", 10, 1),            # ×
    ("MgCl2 (mM)", 50, 1.5),
    ("dNTP each (mM)", 25, 0.2),
    ("Forward primer (µM)", 100, 0.4),   # 100 pmol/µl = 100 µM
    ("Reverse primer (µM)", 100, 0.4),
    ("dUTP (mM)", 100, 0.2),
], columns=["component", "stock", "final"])
mix["ul_1"] = mix["final"] * V_RXN / mix["stock"]       # C1·V1 = C2·V2
# enzymes are calculated by units: V = units needed / (U/µl)
enz = pd.DataFrame([("Taq (5 U/µl), 1.25 U", 1.25 / 5),
                    ("UNG (1 U/µl), 1 U", 1 / 1)], columns=["component", "ul_1"])
tab = pd.concat([mix[["component", "ul_1"]], enz], ignore_index=True)
tab.loc[len(tab)] = ["Water", V_MIX - tab["ul_1"].sum()]
tab["ul_100"] = tab["ul_1"] * N_RXN
print(tab.round(2).to_string(index=False))
print("Total/reaction:", round(tab["ul_1"].sum(), 2), "µl")   # 20.0
```

When you read Table 2, watch four things:

- **Primer units.** 10 pmol in 25 µl is 0.4 µM. Lorenz (2012) uses 20–50 pmol of each primer per 50 µl, which is 0.4–1 µM. When a protocol gives "pmol", convert to µM before comparing.
- **Mg²⁺ may already be there.** Some 10× buffers already contain 15 mM MgCl₂, which is 1.5 mM at 1× (Lorenz, 2012); add another 0.75 µl of 50 mM MgCl₂ and the final Mg²⁺ becomes 3 mM. Adjusting Mg²⁺ and adjusting Ta are the two tweaks most often needed when optimizing PCR (Lorenz, 2012).
- **dNTPs.** PCR tolerates 20–200 µM of each; too much dNTP actually inhibits the reaction (Lorenz, 2012).
- **Volumes under 1 µl.** Six of the nine rows are below 1 µl, one of them only 0.05 µl, so you need to make master mix for many reactions at once, counting the controls and extra for pipetting loss.

There is one more component that is not in the table: template quality. Inhibitors carried along with the DNA lower sensitivity and can cause false negatives (Schrader et al., 2012). For plant DNA, the article on [plant DNA extraction with CTAB](/en/blog/tach-chiet-dna-thuc-vat-bang-ctab-va-dien-di-gel-agarose/) covers how to assess template purity.

## 5. Contamination control: dUTP/UNG and negative controls

### 5.1. How dUTP/UNG works

According to Table 1, each template molecule can produce tens to hundreds of millions of copies of exactly the segment the next reaction will amplify. A trace of old product getting into a new tube is enough for a false positive. Longo et al. (1990) called this carry-over contamination and proposed two steps:

1. Put uracil into every PCR product, either by using dUTP in place of dTTP or by using uracil-containing primers.
2. Treat every newly assembled reaction with uracil DNA glycosylase (UDG, also called UNG) before cycling, then heat-inactivate the enzyme.

UNG removes uracil bases from U-containing DNA but leaves natural T-containing DNA alone. The resulting abasic site blocks the polymerase and is very easily hydrolyzed. UNG does not act on free dUTP and is inactivated during the first denaturation, so products of the new run are not destroyed (Longo et al., 1990).

The polymerase is not making a mistake here. dUTP is a substrate the polymerase accepts: uracil pairs with adenine just as thymine does, so the polymerase places U exactly opposite A. The product still has the correct sequence; the only difference is U sitting where T would be, and that chemical tag is what lets UNG recognize old product.

```mermaid
flowchart TB
    A["Previous PCR used dUTP<br/>product contains U"] --> B["Old product gets into a new tube"]
    B --> C["UNG removes U bases"]
    C --> D["Abasic sites<br/>polymerase cannot pass"]
    E["Sample template DNA<br/>contains T"] --> F["UNG has no effect"]
    D --> G["Denaturation 94 °C<br/>UNG inactivated, PCR starts"]
    F --> G
```

The method works when the contaminant carries uracil in place of thymine (Longo et al., 1990). Keeping the full dTTP and simply adding dUTP on top, as in Table 2, gives a product carrying both T and U in an uncontrolled ratio, so follow the dUTP/dTTP ratio in your kit's instructions.

### 5.2. Limits of UNG

Kleiboeker (2005) measured this by real-time RT-PCR: under the manufacturer's recommended conditions, samples containing 250 amplicon copies were not fully degraded. Doubling the UNG degraded the two lowest DNA levels, but Ct for RNA detection rose by 1.94 cycles, meaning sensitivity dropped. The optimal condition was 0.25 U UNG per 25 µl, incubated at 30 °C for 20 minutes before RT-PCR; under it, high-concentration DNA was degraded while the RNA Ct rose by only 1.2 cycles. According to Kleiboeker (2005), it is the availability of heat-labile UNG that makes this approach feasible for RT-PCR.

This result also explains why the 1 U of UNG in Table 2 is only a number for practicing the calculation. More UNG cleans up old product better but costs sensitivity, so the real dose should come from the kit or from your own testing. The 0.25 U per 25 µl above is the optimal condition for real-time RT-PCR in that study, not a general dose for every reaction.

Because UNG cuts any U-containing DNA, two situations need care. In one-tube RT-PCR, if the reverse transcription step uses dUTP, the cDNA also contains U and will be destroyed by any UNG still active. In two-tube nested PCR, if the outer round uses dUTP, the outer product, which is the template for the inner round, will be destroyed by UNG in the second tube.

### 5.3. Negative controls: data from one lab session

No other measure replaces the negative control, a tube with every component except template DNA; Lorenz (2012) recommends always including a negative control and, when possible, a positive control (see also Kwok & Higuchi, 1989). Table 3 shows results from one undergraduate PCR lab session: five groups, each with two negative controls, S− for single-primer-pair PCR and M− for multiplex, recording only whether a band was present.

**Table 3.** Bands in negative-control lanes for 5 groups in the same lab session

| Group | S− (single PCR) | M− (multiplex) |
| --- | --- | --- |
| 1 | no band | no band |
| 2 | 1 faint band | no band |
| 3 | 1 strong band | 1 strong band |
| 4 | no band | no band |
| 5 | 1 strong band | no band |

Four of the ten negative-control lanes had a band (S− in 3 of 5 groups, M− in 1 of 5), so sample results run alongside these controls cannot be treated as clean. Each group ran only once, so the contamination source cannot be identified. Possibilities include cross-contamination during pipetting, carry-over of earlier PCR product, and plasmid DNA contamination, since the session also included a plasmid extraction step (see [molecular biology lab results](/en/blog/bao-cao-tong-ket-thuc-hanh-sinh-hoc-phan-tu-phan-tich-ket-qua/)). Band size helps tell them apart: primer dimers run below 100 bases near the bottom of the lane (Lorenz, 2012), while a strong band at the exact product size in a negative control almost certainly means target DNA got into the tube.

## 6. PCR variants and the problem each one solves

**Table 4.** Five PCR variants by the problem they target

| Variant | Problem | Principle | Drawback | Source |
| --- | --- | --- | --- | --- |
| Multiplex | Many targets at once | Several primer pairs in one tube | Primers interact, targets amplify unevenly | Chamberlain et al. (1988) |
| Nested | Few copies, many unwanted products | Two nested primer pairs, two rounds | Tube opened between rounds | Lorenz (2012) |
| Touchdown | Mispriming in early cycles | Ta starts above Tm, then steps down | Longer program | Don et al. (1991) |
| Hot-start | Mispriming during room-temperature setup | Block the polymerase or hold back one component until hot | Extra step or pricier enzyme | Chou et al. (1992) |
| RT-PCR | Target is RNA | Reverse-transcribe to cDNA, then PCR | RNA degrades easily | Myers & Gelfand (1991) |

### 6.1. Multiplex and nested PCR

Multiplex PCR puts several primer pairs in one tube. Chamberlain et al. (1988) used it to screen for deletions in the Duchenne muscular dystrophy (DMD) gene: partial gene deletions account for more than 50% of DMD lesions, and amplifying several widely separated segments of the gene at once detected most deletions, for both prenatal and postnatal diagnosis. The hard part is that every primer pair has to work at the same Ta and not bind to the others. The lab session in section 5.3 shows this: in the multiplex lanes, all 5 groups had the 1.25 kb band, only 1 group also had the correctly sized 500 bp band, and all 5 had a faint, wrongly sized band at about 3 kb.

Nested PCR uses two primer pairs for the same region. The outer pair runs for 20–30 cycles and often gives a not-yet-specific product; about 5 µl of that first 50 µl reaction becomes the template for another 20–30 cycles with the inner pair, which binds inside the outer one (Lorenz, 2012). A side product would have to match both primer pairs, so specificity rises sharply, especially when the genome has many paralogous genes or the target has very few copies. Semi-nested PCR reuses one outer primer for the inner round. The price is opening a tube that holds billions of copies, exactly what section 5 warns against.

### 6.2. Touchdown and hot-start

Touchdown PCR (Don et al., 1991) starts with a Ta above the expected Tm and lowers it over successive cycles. In each cycle, the Tm difference between correct and incorrect priming gives the correct product a twofold advantage, so by the time Ta drops to where primers could misprime, the correct product already dominates (Korbie & Mattick, 2008). A sample program from Lorenz (2012): start at Tm + 10 °C, drop 1 °C every two cycles until about Tm, then run 20–25 cycles at Tm − 5 °C (Figure 2).

![Annealing temperature per cycle for a touchdown program compared with standard PCR at 55 °C](/vault-assets/bv-02-pcr-cac-van-e-co-ban-2-en-19caf00b.webp)
*Figure 2. Annealing temperature per cycle for a touchdown program compared with standard PCR at 55 °C. Tm = 60 °C is an assumed value.*

Hot-start blocks errors that arise while the mix is set up at room temperature, when primers can already misprime and the polymerase can still extend them. Chou et al. (1992) defined hot-start as withholding at least one component until the tube reaches 60–80 °C, here with an AmpliWax layer that melts during the first heating. This sharply reduced misprimed products and primer dimers, with the clearest benefit when the target had fewer than about 10³ copies. Kellogg et al. (1994) replaced the wax with a monoclonal antibody that reversibly blocks Taq.

### 6.3. RT-PCR and real-time PCR

When the target is RNA, it must be reverse-transcribed into cDNA by a reverse transcriptase before PCR. Myers and Gelfand (1991) showed that recombinant DNA polymerase from *Thermus thermophilus* (Tth) reverse-transcribes very efficiently in the presence of MnCl₂ and then amplifies the cDNA as well; in coupled RT/PCR, Tth was more than 100 times more efficient than Taq and detected as few as 100 copies of cRNA.

RT-PCR (reverse transcription) is not the same as real-time PCR (monitoring as the reaction runs). Real-time PCR measures product after every cycle (Higuchi et al., 1992); one detection system uses Taq's 5′→3′ exonuclease activity to cleave a probe bound to the product and generate a signal (Holland et al., 1991). Combining the two gives real-time RT-PCR, as in section 5.2.

## 7. History: the documented milestones

PCR is often told as one person's invention in one year, but the documented history has more layers. Lorenz (2012) notes that Kleppe and colleagues had sketched the process in theory as early as 1971 (Kleppe et al., 1971), 14 years before the complete procedure was described at Cetus Corporation.

**Table 5.** PCR timeline by publication

| Year | Event | Source |
| --- | --- | --- |
| 1969 | *Thermus aquaticus* described | Brock & Freeze (1969) |
| 1971 | Theoretical outline of copying short synthetic DNA with polymerase | Kleppe et al. (1971) |
| 1976 | *T. aquaticus* polymerase purified, 80 °C optimum | Chien et al. (1976) |
| 1985 | First PCR publication: β-globin amplified 220,000-fold, prenatal diagnosis of sickle cell anemia | Saiki et al. (1985) |
| 1986 | Presented at the Cold Spring Harbor Symposium | Mullis et al. (1986) |
| 1987 | Methods paper in *Methods in Enzymology*, vol. 155 | Mullis & Faloona (1987) |
| 1988 | PCR with a heat-stable polymerase, over 10⁷-fold amplification | Saiki et al. (1988) |
| 1989 | Taq polymerase gene cloned | Lawyer et al. (1989) |
| 1990 | Mullis's recollection in *Scientific American* | Mullis (1990) |
| 1993 | Mullis receives half of the Nobel Prize in Chemistry | NobelPrize.org (n.d.) |

The first scientific publication on PCR was the diagnostic application paper by Saiki et al. (1985) in *Science*; the detailed methods paper came out in 1987. The 1990 *Scientific American* article (vol. 262, no. 4) is a recollection of where the idea came from, not where the invention was published. Anecdotes about rejected manuscripts or exactly when the idea took shape currently appear only in secondary accounts; if you want to cite them, read Mullis's memoir (Mullis, 1998) or Rabinow's book (Rabinow, 1996). Nor did the 1993 Nobel Prize go entirely to PCR: the other half went to Michael Smith (NobelPrize.org, n.d.).

## 8. From DNA template to diagnosis

PCR's first application was a genetic test: Saiki et al. (1985) amplified the β-globin segment and then distinguished the βᴬ and βˢ alleles with a restriction enzyme, genotyping in less than a day from under 1 µg of DNA. The βˢ allele is a [point mutation](/en/blog/dot-bien-gen/); the hemoglobin story continues in the article on [human cytogenetics and hemoglobin](/en/blog/di-truyen-te-bao-nguoi-bang-nst-karyotype-va-hemoglobin/) and in [medical genetics](/en/blog/di-truyen-hoc-nguoi-va-di-truyen-y-hoc/).

A calculation that comes up often in diagnostics is converting DNA mass to copy number: multiply the mass (g) by Avogadro's number and divide by length times the mass of one base pair. Calculated from the chemical formulas of the nucleotide residues, one base pair weighs about 618 g/mol (A·T 617.4; G·C 618.4); the code also runs the rounded value of 650 g/mol. The *Mycobacterium tuberculosis* H37Rv genome is 4,411,529 bp long (Cole et al., 1998), so one genome copy weighs about 4.5–4.8 fg. That means 1 fg of tuberculosis DNA holds only about one fifth of a genome, and 1 ng holds about 2.1–2.2×10⁵ genome copies.

```python
NA = 6.022e23                     # Avogadro's number
L = 4_411_529                     # bp, M. tuberculosis H37Rv (Cole et al., 1998)
for mbp in [618, 650]:            # g/mol per base pair
    g = L * mbp / NA              # mass of one genome (g)
    print(f"{mbp} g/mol/bp: 1 genome = {g*1e15:.2f} fg; 1 ng = {1e-9/g:.2e} genomes")

def copies(ng, bp, mbp=650):
    """Number of double-stranded DNA copies in `ng` nanograms, `bp` base pairs long."""
    return ng * 1e-9 * NA / (bp * mbp)

print(f"Plasmid 3,000 bp, 1 ng: {copies(1, 3000):.2e} copies")   # 3.09e+08
```

## 9. Conclusion and a checklist for one PCR

PCR is not hard because of the three temperature steps. It is hard because of the small numbers that come with them: E below 1, Ta about 5 °C under Tm, Mg²⁺ that may already be in the buffer, U standing in for T. The nine items below pull those numbers together so you can check them before you press start.

1. Measure template concentration and purity; remove ethanol and inhibitors left from extraction.
2. Check the primers: Tm values within 5 °C of each other, 3′ ends not complementary; set Ta about 5 °C below Tm, then optimize with a gradient.
3. Convert every concentration to its final value in the reaction volume before comparing with another protocol.
4. Read the buffer composition; if it already contains MgCl₂, don't add more.
5. Make master mix for the number of reactions plus controls plus extra.
6. Set extension time by product length and polymerase type.
7. Run a negative control, and a positive control if possible, in every run.
8. Pick the variant by the problem: many stray bands, try touchdown or hot-start; few copies, nested; RNA target, RT-PCR.
9. Record cycle number, Ta, polymerase and, if quantifying, the efficiency E and how it was estimated.

## Frequently asked questions

### What is the optimal temperature for Taq polymerase?

Chien et al. (1976) measured an optimum of 80 °C under enzyme assay conditions. In PCR, the optimal extension range is 70–80 °C (Lorenz, 2012), and 72 °C is the default.

### How do nested PCR and touchdown PCR differ?

Nested PCR adds a second primer pair and a second round of PCR, so the tube has to be opened and contamination is more likely. Touchdown keeps a single primer pair and only changes the temperature program: anneal hot first, then step down.

## References

- Brock, T. D., & Freeze, H. (1969). *Thermus aquaticus* gen. n. and sp. n., a nonsporulating extreme thermophile. *Journal of Bacteriology, 98*(1), 289–297. https://doi.org/10.1128/jb.98.1.289-297.1969
- Bustin, S. A., Benes, V., Garson, J. A., Hellemans, J., Huggett, J., Kubista, M., Mueller, R., Nolan, T., Pfaffl, M. W., Shipley, G. L., Vandesompele, J., & Wittwer, C. T. (2009). The MIQE guidelines: Minimum information for publication of quantitative real-time PCR experiments. *Clinical Chemistry, 55*(4), 611–622. https://doi.org/10.1373/clinchem.2008.112797
- Chamberlain, J. S., Gibbs, R. A., Ranier, J. E., Nguyen, P. N., & Caskey, C. T. (1988). Deletion screening of the Duchenne muscular dystrophy locus via multiplex DNA amplification. *Nucleic Acids Research, 16*(23), 11141–11156. https://doi.org/10.1093/nar/16.23.11141
- Chien, A., Edgar, D. B., & Trela, J. M. (1976). Deoxyribonucleic acid polymerase from the extreme thermophile *Thermus aquaticus*. *Journal of Bacteriology, 127*(3), 1550–1557. https://doi.org/10.1128/jb.127.3.1550-1557.1976
- Chou, Q., Russell, M., Birch, D. E., Raymond, J., & Bloch, W. (1992). Prevention of pre-PCR mis-priming and primer dimerization improves low-copy-number amplifications. *Nucleic Acids Research, 20*(7), 1717–1723. https://doi.org/10.1093/nar/20.7.1717
- Cole, S. T., Brosch, R., Parkhill, J., Garnier, T., Churcher, C., Harris, D., Gordon, S. V., Eiglmeier, K., Gas, S., Barry, C. E., III, Tekaia, F., Badcock, K., Basham, D., Brown, D., Chillingworth, T., Connor, R., Davies, R., Devlin, K., Feltwell, T., … Barrell, B. G. (1998). Deciphering the biology of *Mycobacterium tuberculosis* from the complete genome sequence. *Nature, 393*(6685), 537–544. https://doi.org/10.1038/31159
- Don, R. H., Cox, P. T., Wainwright, B. J., Baker, K., & Mattick, J. S. (1991). 'Touchdown' PCR to circumvent spurious priming during gene amplification. *Nucleic Acids Research, 19*(14), 4008. https://doi.org/10.1093/nar/19.14.4008
- Higuchi, R., Dollinger, G., Walsh, P. S., & Griffith, R. (1992). Simultaneous amplification and detection of specific DNA sequences. *Bio/Technology, 10*(4), 413–417. https://doi.org/10.1038/nbt0492-413
- Holland, P. M., Abramson, R. D., Watson, R., & Gelfand, D. H. (1991). Detection of specific polymerase chain reaction product by utilizing the 5′→3′ exonuclease activity of *Thermus aquaticus* DNA polymerase. *Proceedings of the National Academy of Sciences of the USA, 88*(16), 7276–7280. https://doi.org/10.1073/pnas.88.16.7276
- Kainz, P. (2000). The PCR plateau phase – towards an understanding of its limitations. *Biochimica et Biophysica Acta – Gene Structure and Expression, 1494*(1–2), 23–27. https://doi.org/10.1016/S0167-4781(00)00200-1
- Kellogg, D. E., Rybalkin, I., Chen, S., Mukhamedova, N., Vlasik, T., Siebert, P. D., & Chenchik, A. (1994). TaqStart Antibody: "Hot start" PCR facilitated by a neutralizing monoclonal antibody directed against Taq DNA polymerase. *BioTechniques, 16*(6), 1134–1137. https://pubmed.ncbi.nlm.nih.gov/8074881/
- Kleiboeker, S. B. (2005). Quantitative assessment of the effect of uracil-DNA glycosylase on amplicon DNA degradation and RNA amplification in reverse transcription-PCR. *Virology Journal, 2*, 29. https://doi.org/10.1186/1743-422X-2-29
- Kleppe, K., Ohtsuka, E., Kleppe, R., Molineux, I., & Khorana, H. G. (1971). Studies on polynucleotides. XCVI. Repair replications of short synthetic DNA's as catalyzed by DNA polymerases. *Journal of Molecular Biology, 56*(2), 341–361. https://doi.org/10.1016/0022-2836(71)90469-4
- Korbie, D. J., & Mattick, J. S. (2008). Touchdown PCR for increased specificity and sensitivity in PCR amplification. *Nature Protocols, 3*(9), 1452–1456. https://doi.org/10.1038/nprot.2008.133
- Kwok, S., & Higuchi, R. (1989). Avoiding false positives with PCR. *Nature, 339*(6221), 237–238. https://doi.org/10.1038/339237a0
- Lawyer, F. C., Stoffel, S., Saiki, R. K., Myambo, K., Drummond, R., & Gelfand, D. H. (1989). Isolation, characterization, and expression in *Escherichia coli* of the DNA polymerase gene from *Thermus aquaticus*. *Journal of Biological Chemistry, 264*(11), 6427–6437. https://doi.org/10.1016/S0021-9258(18)83367-1
- Longo, M. C., Berninger, M. S., & Hartley, J. L. (1990). Use of uracil DNA glycosylase to control carry-over contamination in polymerase chain reactions. *Gene, 93*(1), 125–128. https://doi.org/10.1016/0378-1119(90)90145-H
- Lorenz, T. C. (2012). Polymerase chain reaction: Basic protocol plus troubleshooting and optimization strategies. *Journal of Visualized Experiments, 63*, e3998. https://doi.org/10.3791/3998
- Mullis, K. (1998). *Dancing naked in the mind field*. Pantheon Books.
- Mullis, K., Faloona, F., Scharf, S., Saiki, R., Horn, G., & Erlich, H. (1986). Specific enzymatic amplification of DNA in vitro: The polymerase chain reaction. *Cold Spring Harbor Symposia on Quantitative Biology, 51*, 263–273. https://doi.org/10.1101/SQB.1986.051.01.032
- Mullis, K. B. (1990). The unusual origin of the polymerase chain reaction. *Scientific American, 262*(4), 56–65. https://doi.org/10.1038/scientificamerican0490-56
- Mullis, K. B., & Faloona, F. A. (1987). Specific synthesis of DNA in vitro via a polymerase-catalyzed chain reaction. *Methods in Enzymology, 155*, 335–350. https://doi.org/10.1016/0076-6879(87)55023-6
- Myers, T. W., & Gelfand, D. H. (1991). Reverse transcription and DNA amplification by a *Thermus thermophilus* DNA polymerase. *Biochemistry, 30*(31), 7661–7666. https://doi.org/10.1021/bi00245a001
- NobelPrize.org. (n.d.). *The Nobel Prize in Chemistry 1993*. Retrieved December 2026, from https://www.nobelprize.org/prizes/chemistry/1993/summary/
- Rabinow, P. (1996). *Making PCR: A story of biotechnology*. University of Chicago Press.
- Ruijter, J. M., Ramakers, C., Hoogaars, W. M. H., Karlen, Y., Bakker, O., van den Hoff, M. J. B., & Moorman, A. F. M. (2009). Amplification efficiency: Linking baseline and bias in the analysis of quantitative PCR data. *Nucleic Acids Research, 37*(6), e45. https://doi.org/10.1093/nar/gkp045
- Rychlik, W., Spencer, W. J., & Rhoads, R. E. (1990). Optimization of the annealing temperature for DNA amplification in vitro. *Nucleic Acids Research, 18*(21), 6409–6412. https://doi.org/10.1093/nar/18.21.6409
- Saiki, R. K., Gelfand, D. H., Stoffel, S., Scharf, S. J., Higuchi, R., Horn, G. T., Mullis, K. B., & Erlich, H. A. (1988). Primer-directed enzymatic amplification of DNA with a thermostable DNA polymerase. *Science, 239*(4839), 487–491. https://doi.org/10.1126/science.2448875
- Saiki, R. K., Scharf, S., Faloona, F., Mullis, K. B., Horn, G. T., Erlich, H. A., & Arnheim, N. (1985). Enzymatic amplification of β-globin genomic sequences and restriction site analysis for diagnosis of sickle cell anemia. *Science, 230*(4732), 1350–1354. https://doi.org/10.1126/science.2999980
- SantaLucia, J., Jr. (1998). A unified view of polymer, dumbbell, and oligonucleotide DNA nearest-neighbor thermodynamics. *Proceedings of the National Academy of Sciences, 95*(4), 1460–1465. https://doi.org/10.1073/pnas.95.4.1460
- Schrader, C., Schielke, A., Ellerbroek, L., & Johne, R. (2012). PCR inhibitors – occurrence, properties and removal. *Journal of Applied Microbiology, 113*(5), 1014–1026. https://doi.org/10.1111/j.1365-2672.2012.05384.x
