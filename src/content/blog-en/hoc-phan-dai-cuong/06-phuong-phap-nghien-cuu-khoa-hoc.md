---
title: 'From Research Question to Paper: IMRaD and How to Write an Abstract'
type: article
tags:
  - article
  - university-courses
  - research-methods
  - scientific-writing
  - imrad
section: Học phần đại cương
folder: Học phần đại cương
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Học phần đại cương/BV - 06 - Phương pháp
  nghiên cứu khoa học (EN).md
url: /en/blog/phuong-phap-nghien-cuu-khoa-hoc-quy-trinh-7-buoc-va-cau-truc-bai-bao/
topic: university-courses
updated: '2026-12-27'
date: '2026-12-27'
status: draft
order: 6
lang: en
translationUrl: /blog/phuong-phap-nghien-cuu-khoa-hoc-quy-trinh-7-buoc-va-cau-truc-bai-bao/
translationTitle: 'Từ câu hỏi nghiên cứu đến bài báo: IMRaD và cách viết abstract'
description: >-
  How to map an engineering paper outline onto IMRaD and write an abstract with
  design, sample size, and key numbers, plus two worked cases and a checklist.
isIndex: false
---
An original research article in the experimental sciences is almost always organized as IMRaD: Introduction, Methods, Results and Discussion. The format lays out a study in an order readers can verify, and it hands the writer a list of slots that must be filled. In a sample of four major medical journals from 1935 to 1985, IMRaD accounted for about 80% of original articles in the 1970s and became the only format in use by the 1980s (Sollaci & Pereira, 2004). This guide is for biology and biotechnology students writing lab reports, term papers, or a first research paper.

<div class="callout callout-summary">
<p class="callout-title">Key points</p>

- IMRaD answers four questions in order: why the study was done, how it was done, what was found, and what it means.
- The engineering outline "proposed method → performance assessment" follows the same logic but lacks two things a biology report needs: a hypothesis and a sampling design.
- The abstract of an original research article should state the design, sample size, key numbers, and conclusion; the list of required headings was settled in 1990.
- Abstracts that don't match the body are common: across six medical journals, the share of abstracts with data that were inconsistent with or absent from the body ranged from 18% to 68% (Pitkin et al., 1999).

</div>

Writing guides tend to present two parallel outlines for a research paper. The first is IMRaD. The second, familiar from engineering and computer science, numbers five sections: Introduction, Background and related works, Proposed methods, Performance assessment, Conclusions. Both follow the same thread: problem, gap, solution, evidence. Pick the wrong one, though, and a lab report loses exactly the parts it needs most. The sections below set the two outlines side by side, then apply them to two real cases: a paper in *Scientific Reports* and a toxicity test on fish embryos.

## 1. IMRaD: four sections, four questions

IMRaD is not an arbitrary layout convention. According to the International Committee of Medical Journal Editors (ICMJE, n.d.), the structure mirrors the process of scientific discovery itself. Each section answers one question, and the order of those questions is the order a reader needs to judge the results independently.

- **Introduction**: why. What the field already knows, what is missing, and what this study asks.
- **Methods**: how. Enough detail for someone else to repeat the work.
- **Results**: what was found. Data and analysis output, without interpretation.
- **Discussion**: what it means. The results set against the literature, the limitations, and the questions still open.

```mermaid
flowchart TB
    A["Introduction<br/>Why?"] --> B["Methods<br/>How?"]
    B --> C["Results<br/>What was found?"]
    C --> D["Discussion<br/>What does it mean?"]
```
*Figure 1. The four sections of IMRaD and the question each one must answer.*

The quantitative evidence for how widespread the format is comes from a survey by Sollaci and Pereira (2004). They randomly sampled articles from *BMJ*, *JAMA*, *The Lancet*, and the *New England Journal of Medicine* published between 1935 and 1985. IMRaD first appeared in the 1940s, reached about 80% of original articles in the 1970s, and by the 1980s was the only format for original research in their sample. Read that figure within its scope: four journals, one field, half a century. It gives no basis for estimating the share in biology or computer science journals.

In practice, IMRaD rarely shows up as four headings with those exact names. Reports and papers written in Vietnamese often merge the last two into a single "Results and Discussion" section, especially when each result needs comment right away. Many international journals also rearrange the order. The paper by Salcedo et al. (2023) in *Scientific Reports*, used as the example in Section 5, has no "Introduction" heading and places Methods after Discussion. The underlying structure is still IMRaD; only the printed order follows each journal's house rules.

## 2. The five-section engineering outline and how to translate it into IMRaD

The five-section outline common in computer science and engineering arranges a paper as: title, abstract, 1. Introduction, 2. Background and related works, 3. Proposed methods, 4. Performance assessment, 5. Conclusions, References. "Five sections" means the five numbered ones; the abstract and references don't count.

The difference from IMRaD lies not in the number of sections but in what is being studied. An engineering paper studies **a method the authors built themselves**, such as an algorithm, an architecture, or a protocol. The method is both the tool and the result. So it is presented as a proposal and then evaluated with performance metrics on benchmark datasets. An experimental biology paper studies **a natural system that already exists**. The method is only a way of approaching that system, and the results are whatever the system shows. The section structure of computer science papers has itself been studied as a distinct genre (Posteguillo, 1999; Hyppönen & Paganuzzi, 2010).

**Table 1.** Mapping the five-section outline onto IMRaD, and what to write in a biology report

| Engineering outline section | IMRaD equivalent | What a lab report should contain |
| --- | --- | --- |
| 1. Introduction | Introduction (opening) | Problem, why it matters, research question |
| 2. Background and related works | Introduction (literature review) | What is known, what gap remains |
| 3. Proposed methods | Methods | Hypothesis, experimental design, materials, sample size, analysis plan |
| 4. Performance assessment | Results + start of Discussion | Observed data, statistics, comparison with controls |
| 5. Conclusions | Discussion + Conclusion | Interpretation, limitations, next steps |

The two middle rows need the most careful translation.

In a biology report, "Proposed methods" does **not** mean "the method we propose." It means the hypothesis plus the design used to test it. Concretely: the independent variable and its range, the experimental unit, the number of independent replicates, negative and positive controls, the response variables, and the time points. Most lab reports are weakest right here, because the five-section outline has no slot that forces the writer to declare a sample size.

In a biology paper, "Performance assessment" is Results, and only Results. An engineering paper compares its newly proposed method against a baseline, so this section naturally reads as comparison and verdict. A biology paper splits it in two: numbers and tests go in Results, their meaning goes in Discussion. Mixing the two is a common reason Results sections grow longer while still missing data.

As for the Introduction, both outlines name the section without saying how to write it. Swales's (1990) CARS model describes a paper's opening in three moves: establish the research territory, point out a gap in that territory, then occupy the gap with the present study. That is the engineering outline's "importance → challenge → proposal" sequence, played out at the paragraph level.

## 3. Seven working steps, and the two that get skipped

A paper outline describes the finished product. Behind the product is a process. The seven steps below work for lab reports and student research papers alike:

1. **Define the research problem.** Narrow a broad topic to a question that data can answer within the time and budget available.
2. **Review the literature.** Find out whether the question has been answered, and if so, with what design. An organized reading list such as the biology reading library shortens this step considerably.
3. **State a hypothesis.** A claim that could turn out false, with a concrete prediction: what the data would look like if the hypothesis holds, and what they would look like if it doesn't.
4. **Design the study and the sampling.** Choose the experimental unit, the number of replicates, the randomization scheme, and the controls, and decide in advance which model will be used for analysis.
5. **Collect the data.** Follow the written protocol and record any deviations from the plan.
6. **Analyze and test.** Apply the model chosen in step 4; if you switch models, say why.
7. **Write, submit, and revise after peer review.** Return to step 6 whenever reviewers ask for more analysis.

```mermaid
flowchart TB
    A["1. Problem → 2. Literature review"] --> B["3. Hypothesis → 4. Design and sample size"]
    B --> C["5. Data collection → 6. Analysis"]
    C --> D["7. Write, submit, revise after review"]
    D -->|more analysis requested| C
```
*Figure 2. The seven steps and the loop between peer review and analysis.*

Steps 3 and 4 are the ones most often missing from lab reports, and they tend to go missing together. Without an explicit hypothesis, there is no way to know how many observational units are needed. Without a sampling design, the hypothesis can't be tested. The damage only surfaces at step 6, once the data are collected and can no longer be fixed. The worked case in Section 6 shows how.

Step 7 is also worth preparing for in advance. Journal decisions usually fall into a few categories: acceptance with little or no change, minor revision, major revision with a second round of review, rejection with detailed comments, or an early desk rejection by the editors because the paper falls outside the journal's scope. In every case except a desk rejection, the rules for responding are the same: answer each point separately, say which lines were changed, and when you disagree, give reasons and evidence instead of ignoring the comment.

## 4. Abstracts: three frameworks and what they share

The abstract is the most-read part of a paper and often the most hastily written. There are at least three common frameworks, and setting them side by side shows right away where the gaps tend to be.

**The five-part engineering framework**: importance of the problem → challenge → proposed solution → main contribution → results. The logic is tidy. But it has no slot for design or sample size, and the "contribution" and "results" slots easily end up saying the same thing.

**The structured abstract** was created to fix exactly that gap. In 1987, the Ad Hoc Working Group for Critical Appraisal of the Medical Literature proposed a more informative abstract format for clinical articles. The 1990 revision listed the required headings for original research: objective, design, setting, patients, interventions, main outcome measures, results, and conclusions (Haynes et al., 1990). Hartley's (2004) review found that structured abstracts tend to be longer than traditional ones, but readers rate them as more informative and easier to use.

ICMJE (n.d.) recommends that an abstract state the context or background, the basic procedures, the main findings, and the principal conclusions, and says original research articles should use a structured format. CONSORT for Abstracts (Hopewell et al., 2008a, 2008b) goes further, with a minimum checklist for abstracts of randomized trials: the trial design, the number of participants randomized and the number actually analyzed, and the primary outcome with its effect estimate. The general lesson fits in three words: **design, n, numbers**.

**The *Nature* summary paragraph** (Nature, 2019) offers a very specific sentence map. It opens with one or two sentences introducing the field at a level a non-specialist can follow, then two or three sentences of more detailed background and one sentence stating the general problem. Next comes a "here we show" sentence giving the main result, two or three sentences comparing it with previous knowledge, and one or two sentences placing it in a broader context. Two or three more sentences on wider significance are optional, in which case the paragraph can run up to 300 words.

Table 2 lines up seven information elements, following the heading list of Haynes et al. (1990) and the sentence map of Nature (2019).

**Table 2.** Three abstract frameworks and where each one puts each information element

| Element | Five-part engineering framework | Structured abstract (Haynes et al., 1990) | *Nature* summary paragraph (2019) |
| --- | --- | --- | --- |
| Background, importance | Importance of the problem | No separate heading | 1–2 intro sentences, 2–3 background sentences |
| Gap, question | Challenge | Objective | One sentence stating the general problem |
| Study design | No slot | Design; setting | No dedicated sentence |
| Subjects, sample size | No slot | Patients | No dedicated sentence |
| Intervention, measures | Proposed solution | Interventions; main outcome measures | No dedicated sentence |
| Results | Results (easily overlaps with contribution) | Results | "Here we show" sentence, 2–3 comparison sentences |
| Conclusion, significance | Main contribution | Conclusions | 1–2 broader-context sentences |

Only the structured abstract has dedicated headings for design and subjects. The engineering framework has no slot for either. The *Nature* sentence map doesn't give them a sentence of their own, so if you want to include them, they have to be folded into the "here we show" sentence. For a lab report, the safe choice is the middle column: state the design and n explicitly, even when the abstract is a single paragraph without subheadings.

Any framework is only as good as the match between abstract and body. Pitkin et al. (1999) examined abstracts from six medical journals in 1996–1997. The share of "deficient" abstracts, meaning those with data that differed from the body or did not appear in it at all, ranged from 18% to 68% depending on the journal. ICMJE (n.d.) flags this problem specifically. Writers can catch this kind of error on their own, simply by checking every number against the body.

## 5. Case 1: dissecting an abstract from *Scientific Reports*

Salcedo et al. (2023) studied how cicadas expand their wings after molting, using *Magicicada septendecim* from Brood X. The abstract is a single paragraph with no headings. Labeled with the five-part framework, it fits almost sentence by sentence.

<div class="callout callout-example">
<p class="callout-title">The abstract labeled with the five-part framework</p>

- **Importance**: insect wings must be flexible, light, and durable at once; they are unfolded by hemolymph pressure.
- **Challenge**: it was unclear how much hemolymph is moved into the wings and where it goes afterward.
- **Method**: 200 nymphs were collected, dissected, and their wings weighed and photographed at time points over roughly two hours.
- **Results**: the wings were fully expanded in about 40 minutes, wing mass reached about 16% of body mass, then dropped sharply over the following 80 minutes or so; the adult wings ended up lighter than the original wing pads.
- **Contribution**: cicadas pump hemolymph into the wings and then withdraw it, which gives them wings that are strong yet light.

</div>

One terminology point worth remembering: cicadas are hemimetabolous insects, so their life cycle has no pupal stage. The juvenile stage that lives underground is the nymph, and that is the term the paper uses.

Put this abstract next to the *Nature* framework and it tracks the sentence map closely: introduction, background, question, main result, significance. What it leaves out is the statistics. The mixed-model ANOVA and Tukey HSD tests appear in Methods. For a single-paragraph abstract in a multidisciplinary journal, that is a reasonable choice, not an omission.

A more useful exercise is to check the abstract against the body, Pitkin et al. (1999) style. This paper has four inconsistencies. All four are minor presentation issues, and none of them undermines the main conclusion.

**Table 3.** Four inconsistencies between the abstract and the body

| Detail | Stated in abstract / Results | Stated elsewhere |
| --- | --- | --- |
| Sample size | 200 nymphs, i.e., about 800 wings if every animal had all four | Analysis included 100 females and 84 males; 16 males were excluded as part of a first-day pilot batch, i.e., at most 736 wings |
| Collection time | 4:30–7:00 pm (Results) | 6:30–7:30 pm (Methods) |
| "Time zero" | when the wings unfold out of the wing pads (Results) | when the animal flips forward to pull out its abdomen (figure caption); when all four wings have emerged from the wing pads (Methods) |
| Time window | sampling designed up to 120 minutes | Results mention a value at t = 150 minutes |

Three of the four rows are the same kind of error: one quantity defined in several sections, a little differently each time. The cheapest prevention is to define time points and sample size exactly once, in one place, and have every other mention point back to it.

## 6. Case 2: two ways to summarize the same embryo toxicity test

The second case is a fish embryo acute toxicity (FET) test of propylene glycol on zebrafish embryos. The design had six nominal concentrations (0, 10, 50, 150, 350, and 500 mg/L), 15 embryos per concentration, and survival and malformations recorded at 24, 48, 72, and 96 hours. The dataset is reanalyzed in detail in [a separate article](/en/blog/danh-gia-tac-dong-cua-propylene-glycol-pg-len-su-phat-trien-phoi-ca-ngua-van/). Here it serves only to compare two ways of summarizing the same results.

The first version is a common style of summary. It covers four of the five parts of the engineering framework: importance, challenge, proposal, results.

<div class="callout callout-example">
<p class="callout-title">A thin summary</p>

Propylene glycol is widely used in food, pharmaceuticals, and cosmetics, while data on early developmental stages remain scarce. The study used the zebrafish embryo model. From 150 mg/L most embryos became necrotic, at 350 and 500 mg/L all embryos died, and below 150 mg/L embryos survived well with no malformations.

</div>

After reading it, you still don't know how many embryos were used per concentration, when observations were made, what the LC50 was or how it was estimated, which tests were run, or what the conclusion is.

The second version keeps the same data and simply reorganizes it under five headings: Background, Objective, Methods, Results, Conclusion.

<div class="callout callout-example">
<p class="callout-title">The rewritten summary</p>

**Background.** Propylene glycol is a solvent and carrier widely used in food, pharmaceuticals, and cosmetics, yet data on early embryonic development are limited. **Objective.** To estimate the median lethal concentration (LC50) of propylene glycol in *Danio rerio* embryos over the first 96 hours. **Methods.** FET test with six nominal concentrations from 0 to 500 mg/L, 15 embryos per concentration housed together in one well of a 6-well plate, observed at 24, 48, 72, and 96 hours; mortality was fitted with a binomial model with a probit link on log concentration. **Results.** The LC50 was 77.2 mg/L at 24 hours (95% profile-likelihood confidence interval 53.6–107.0) and 71.6 mg/L from 48 hours onward (50.5–99.3). No embryos died at 50 mg/L, whereas at 150 mg/L 14 of 15 embryos died within the first 24 hours. Control survival at 96 hours was 80%. **Conclusion.** Under these test conditions there is a sharp threshold between 50 and 150 mg/L, but the control group did not meet the validity criterion commonly used for FET, so the LC50 should be read as preliminary.

</div>

The second version is longer, which is the known cost of a structured abstract (Hartley, 2004). In exchange, it states the design, the sample size, the observation times, the key numbers with confidence intervals, the estimation method, and a conclusion with its limits.

**Table 4.** Information elements in the two summaries

| Element | Thin summary | Rewritten summary |
| --- | --- | --- |
| Background and importance | yes | yes |
| Clearly stated objective | no | yes |
| Design and experimental unit | no | yes |
| Sample size | no | yes |
| Observation times | no | yes |
| Key numbers with uncertainty | no | yes |
| Analysis method | no | yes |
| Conclusion with limitations | no | yes |

Part of the Table 4 check can be automated. The script below searches a summary for signs of a sample size, time points, numeric results, uncertainty, and a concluding sentence, then reports which elements it could not find. It doesn't judge content; it just flags gaps before submission.

```python
import re

REQUIRED = {
    "sample size": r"\b\d+\s*(embryos?|samples?|individuals?|participants?|animals?)\b",
    "time points": r"\b\d+[\d,\s and]*\s*(h|hours?|days?|weeks?|minutes?)\b",
    "numeric result": r"\b\d+\.\d+\b",
    "uncertainty": r"(confidence interval|CI|±|[–-]\s*\d+\.\d+)",
    "conclusion": r"(conclusion|conclude|suggest|should be read)",
}

def check_abstract(text, word_limit=250):
    """Return the word count, whether it fits the limit, and the missing elements."""
    n_words = len(text.split())
    missing = [name for name, pattern in REQUIRED.items()
               if not re.search(pattern, text, flags=re.IGNORECASE)]
    return n_words, n_words <= word_limit, missing

# The thin version (printed verbatim in the callout above)
thin = """Propylene glycol is widely used in food, pharmaceuticals, and cosmetics, while
data on early developmental stages remain scarce. The study used the zebrafish embryo model.
From 150 mg/L most embryos became necrotic, at 350 and 500 mg/L all embryos died, and below
150 mg/L embryos survived well with no malformations."""

# The rewritten version, condensed: section labels and a few details removed
condensed = """Propylene glycol is a widely used solvent and carrier, yet data on early
embryonic development are limited. The study estimated the LC50 of propylene glycol in Danio rerio
embryos over the first 96 h using the FET test with six nominal concentrations of 0-500 mg/L,
15 embryos per concentration, observed at 24, 48, 72, and 96 h; mortality was fitted with a
binomial model with a probit link. The LC50 was 77.2 mg/L at 24 h (95% confidence interval
53.6-107.0) and 71.6 mg/L from 48 h onward (50.5-99.3). Control survival at 96 h was 80%.
Conclusion: there is a sharp threshold between 50 and 150 mg/L, but the control group did not
meet the validity criterion, so the LC50 should be read as preliminary."""

for name, text in (("thin version", thin), ("rewritten (condensed)", condensed)):
    n_words, within_limit, missing = check_abstract(text)
    print(f"{name}: {n_words} words, within limit: {within_limit}, missing: {missing or 'none'}")
```

Output: the thin version runs 50 words and is missing all five elements; the rewritten version, in condensed form without section labels, runs 124 words and is missing none. Adapt the `REQUIRED` list to your field. A morphology report, for instance, needs the number of sections and the magnification rather than hours.

Two points about the calculations belong in Methods, not buried in the abstract. First, mortality is binomial data, so a probit or logit dose–response model fits it better than ANOVA on percentages; the `drc` package in R handles this neatly (Ritz & Streibig, 2005). Second, the four time points are repeated measurements on the same batch of embryos, and mortality is cumulative. The time points are therefore not independent of one another, and that design detail has to be stated among the limitations.

The limitations section is also where you openly state how far the design departs from the standard protocol. According to the OECD (2013) summary of the FET test, the standard design uses 20 embryos per concentration, one embryo per well, and requires control survival of at least 90%. This comparison has not been checked against the full text of the guideline, so verify it in the original document before citing it in a formal report. A design with 15 embryos sharing one well and 80% control survival at 96 hours falls short on both counts. For animal studies, the ARRIVE 2.0 checklist (Percie du Sert et al., 2020) is a handy self-check, even when the report is not meant for publication.

## 7. Pre-submission checklist

The ten items below pull together what the three frameworks and two worked cases have shown.

1. The research question or hypothesis is stated in one sentence at the end of the Introduction.
2. Methods state the experimental unit, sample size, number of independent replicates, and controls.
3. Methods are detailed enough for someone else to repeat the work without asking questions.
4. The statistical model is chosen to fit the type of data and fixed before looking at the results.
5. Results contain only data and analysis output; interpretation goes in the Discussion.
6. Every quantity, especially time points and sample size, is defined exactly once.
7. The abstract includes the design, n, key numbers with uncertainty, and a conclusion (Haynes et al., 1990; ICMJE, n.d.).
8. Every number in the abstract can be found in the body, down to the last digit (Pitkin et al., 1999).
9. The study's limitations get their own paragraph, including those that can no longer be fixed.
10. Before submitting, someone who has not read the draft reads it from start to finish.

The three frameworks above don't compete. The engineering outline supplies the **logic**: problem, gap, solution, evidence. IMRaD supplies the **form**: what goes where, and in what order, so readers can check the conclusions. The structured abstract supplies the **completeness**: the minimum list of information that must appear in the abstract itself. Next time you write a report, build the logic first, pour it into the IMRaD structure, then check the abstract against items 7 and 8 of the checklist.

## References

Ad Hoc Working Group for Critical Appraisal of the Medical Literature. (1987). A proposal for more informative abstracts of clinical articles. *Annals of Internal Medicine, 106*(4), 598–604. https://doi.org/10.7326/0003-4819-106-4-598

Hartley, J. (2004). Current findings from research on structured abstracts. *Journal of the Medical Library Association, 92*(3), 368–371. https://pmc.ncbi.nlm.nih.gov/articles/PMC442180/

Haynes, R. B., Mulrow, C. D., Huth, E. J., Altman, D. G., & Gardner, M. J. (1990). More informative abstracts revisited. *Annals of Internal Medicine, 113*(1), 69–76. https://doi.org/10.7326/0003-4819-113-1-69

Hopewell, S., Clarke, M., Moher, D., Wager, E., Middleton, P., Altman, D. G., & Schulz, K. F. (2008a). CONSORT for reporting randomised trials in journal and conference abstracts. *The Lancet, 371*(9609), 281–283. https://doi.org/10.1016/S0140-6736(07)61835-2

Hopewell, S., Clarke, M., Moher, D., Wager, E., Middleton, P., Altman, D. G., Schulz, K. F., & the CONSORT Group. (2008b). CONSORT for reporting randomized controlled trials in journal and conference abstracts: Explanation and elaboration. *PLoS Medicine, 5*(1), e20. https://doi.org/10.1371/journal.pmed.0050020

Hyppönen, K., & Paganuzzi, V. M. (2010). Computer science research articles: The locations of different section types, and a proposal for standardization in the structure. *Scientometrics, 84*(1), 199–220. https://doi.org/10.1007/s11192-009-0089-8

International Committee of Medical Journal Editors. (n.d.). *Preparing a manuscript for submission to a medical journal*. https://www.icmje.org/recommendations/browse/manuscript-preparation/preparing-for-submission.html

Nature. (2019). *How to construct a Nature summary paragraph*. https://www.nature.com/documents/nature-summary-paragraph.pdf

OECD. (2013). *Test No. 236: Fish embryo acute toxicity (FET) test*. OECD Guidelines for the Testing of Chemicals, Section 2. OECD Publishing. https://doi.org/10.1787/9789264203709-en

Percie du Sert, N., Hurst, V., Ahluwalia, A., Alam, S., Avey, M. T., Baker, M., Browne, W. J., Clark, A., Cuthill, I. C., Dirnagl, U., … Würbel, H. (2020). The ARRIVE guidelines 2.0: Updated guidelines for reporting animal research. *PLOS Biology, 18*(7), e3000410. https://doi.org/10.1371/journal.pbio.3000410

Pitkin, R. M., Branagan, M. A., & Burmeister, L. F. (1999). Accuracy of data in abstracts of published research articles. *JAMA, 281*(12), 1110–1111. https://doi.org/10.1001/jama.281.12.1110

Posteguillo, S. (1999). The schematic structure of computer science research articles. *English for Specific Purposes, 18*(2), 139–160. https://doi.org/10.1016/S0889-4906(98)00001-5

Ritz, C., & Streibig, J. C. (2005). Bioassay analysis using R. *Journal of Statistical Software, 12*(5), 1–22. https://doi.org/10.18637/jss.v012.i05

Salcedo, M. K., Ellis, T. E., Sáenz, Á. S., Lu, J., Worrell, T., Madigan, M. L., & Socha, J. J. (2023). Transient use of hemolymph for hydraulic wing expansion in cicadas. *Scientific Reports, 13*, 6298. https://doi.org/10.1038/s41598-023-32533-4

Sollaci, L. B., & Pereira, M. G. (2004). The introduction, methods, results, and discussion (IMRAD) structure: A fifty-year survey. *Journal of the Medical Library Association, 92*(3), 364–367. https://pmc.ncbi.nlm.nih.gov/articles/PMC442179/

Swales, J. M. (1990). *Genre analysis: English in academic and research settings*. Cambridge University Press.
