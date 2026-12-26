---
title: >-
  Personalized Learning Systems and AI Tutors: Architecture, Knowledge Tracing,
  Evidence
type: article
tags:
  - article
  - ai-development
  - ai-in-education
  - knowledge-tracing
  - intelligent-tutoring-systems
section: AI và DEV
folder: AI và DEV / Khoá học AI của Tsing Hua University / Learning Module
vaultPath: >-
  Projects/Portfolio Website/Bài viết/AI và DEV/BV - 13 - Artificial
  Intelligence in Education (EN).md
url: /en/blog/artificial-intelligence-in-education/
topic: ai-development
updated: '2026-12-26'
date: '2026-12-26'
status: draft
order: 13
lang: en
translationUrl: /blog/artificial-intelligence-in-education/
translationTitle: >-
  Hệ thống học tập cá nhân hoá và gia sư AI: kiến trúc, knowledge tracing và
  bằng chứng
description: >-
  A personalized learning system has three models. A review of BKT, DKT, ITS
  meta-analyses and GPT-4 tutor RCTs: when AI actually helps students learn.
isIndex: false
---
A personalized learning system is built from three models: a knowledge model that answers "what to learn," a student model that estimates "where the student is now," and an instructional model that picks "what support comes next." The best evidence on intelligent tutoring systems (ITS) comes from meta-analyses: VanLehn (2011) found that ITS reach d = 0.76 compared with no tutoring, close to human tutors (d = 0.79). With GPT-4 tutors, design decides the outcome: a ChatGPT-style interface raised practice scores by 48% but left students 17% worse on exams once the tool was taken away (Bastani et al., 2025), while an AI tutor with pedagogical scaffolding reached an effect size of 0.63 in a college physics course (Kestin et al., 2025). This article is for teachers trying chatbots in class, education students, people working in EdTech, and data science learners.

<div class="callout callout-note">
<p class="callout-title">Quick summary</p>

- The three models are linked by an evidence – decision – feedback loop, and teachers keep the right to overrule at all three points.
- In meta-analyses, ITS effects range from 0.32 to 0.76 depending on scope and comparison group.
- DKT was first reported at an AUC of 0.86 versus 0.67 for BKT; recomputed fairly, BKT with forgetting reaches 0.83.
- LLM tutors help when they withhold ready-made answers and walk students through each step; without that, students tend to lean on them.
- The 9-question checklist in section 8 lets you score a specific tool.

</div>

## 1. What a personalized learning system is: three models and one loop

A question bank with a hint button is not yet a personalized learning system. A real system is a loop that turns teaching goals into actions for each student: set a goal, gather evidence, adjust the support. This article splits such a system into three models.

- **Knowledge model** answers "what to learn, in what order, and is the coverage complete?" It holds concepts, skills, objectives and the relations among them.
- **Student model** answers "how far has this student gotten?" It estimates the student's state from answers, work processes and products.
- **Instructional model** answers "what support comes next?" It proposes content, a sequence or an intervention.

The three models are joined by an **evidence – decision – feedback** loop. A student's answer creates new evidence, the student model updates its estimate, the instructional model changes its recommendation, and the student keeps working. Every link has to match the course goals and the teacher's judgment: estimates rest on partial evidence, so they are not a full diagnosis, and recommendations have to account for what is happening in the classroom.

```mermaid
flowchart TB
  K["Knowledge model<br/>what to learn, in what order?"] --> S["Student model<br/>where is the student now?"]
  S --> I["Instructional model<br/>what support comes next?"]
  I --> H["Student works, answers"]
  H -->|new evidence| S
  T["Teacher: accept, edit or reject"] -.-> K
  T -.-> S
  T -.-> I
```

**Figure 1.** The evidence – decision – feedback loop among the three models. Dashed lines mark where the teacher steps in.

The framework has clear roots in the literature. The "typical" ITS architecture has four parts: a domain model that stores subject knowledge, a student model that tracks each learner's state so the system can choose suitable work, a tutor model that decides when and how to intervene, and a user interface (Nwana, 1990, as cited in Alkhatlan & Kalita, 2018). The same survey notes that two ITSs with the same architecture are rare; what they share is behavior. In VanLehn's account, an ITS has an **outer loop** that picks the next task and an **inner loop** that follows each solution step to give feedback and hints (as cited in Alkhatlan & Kalita, 2018).

**Table 1.** The three models of a personalized learning system

| Model | Output | Common implementations | Who reviews it | Main risk |
|---|---|---|---|---|
| Knowledge | concept graph, content library | expert rules, knowledge graph, RAG | subject experts | wrong relations, outdated content |
| Student | estimate with uncertainty | BKT, DKT, logistic models | analysts, teachers | flawed evaluation, hard to interpret |
| Instructional | recommended tasks, sequence, hints | rules, model-based optimization, dialogue | teachers | hands out answers, cannot be overruled |

What differs from the classic architecture is where people sit. The system here is not an automatic tutor; teachers are present in all three models. The argument of this article goes like this: an accurate student model and a capable language model are necessary but not sufficient. Learning gains also need a knowledge model built on reviewed sources, a student model that is evaluated correctly and can be interpreted, and an instructional model that keeps students doing the cognitive work.

## 2. Do intelligent tutors work? Evidence from Bloom to meta-analyses

### 2.1. The benchmark: the 2 sigma problem

Bloom (1984) summarized dissertations by Anania and Burke at the University of Chicago. Students were randomly assigned to three conditions: **conventional instruction**, about 30 students per teacher; **mastery learning**, the same class plus formative tests, feedback and corrective work; and **tutoring**, one tutor for one student (or two or three), also with tests and corrections. The study was repeated with four samples of students in grades 4, 5 and 8, in two subjects, probability and cartography, each time for 11 periods over three weeks.

Measured in standard deviations of the conventional class, the average tutored student scored about **2 standard deviations** higher, above 98% of the conventional class; the mastery learning group scored about 1 standard deviation higher, above 84% (Bloom, 1984, p. 4). Bloom did not conclude "give every student a tutor," because tutoring is too expensive to scale. He posed the problem of finding group instruction that comes close to tutoring. ITS and LLM tutors are technological answers to that problem. These were short experiments in only two subjects. The 2 sigma figure is the gap those studies tended to find, not a constant of education.

### 2.2. Four meta-analyses

VanLehn (2011) revisited the widely held belief that human tutors reach d = 2.0 and ITS about d = 1.0. The numbers were far more modest: human tutors d = 0.79, ITS d = 0.76, both compared with no tutoring. ITS come close to human tutors, but both fall well short of 2 sigma.

Kulik and Fletcher (2016) pooled 50 controlled evaluations and found a median effect of 0.66 standard deviations, enough to move a student from the 50th to the 75th percentile. Effects were much larger on locally developed tests than on standardized ones; six evaluations with unusual control groups and four with flawed implementations all produced small effects.

Ma et al. (2014) combined 107 effect sizes from 14,321 participants. ITS did better than large-group teacher-led instruction (g = 0.42), non-ITS computer-based instruction (g = 0.57), and textbooks or workbooks (g = 0.35). Compared with human tutoring (g = −0.11) or small-group instruction (g = 0.05), the differences were not statistically significant. Steenbergen-Hu and Cooper (2014) looked only at college students: 39 studies, 22 types of ITS, g = 0.32 to 0.37. ITS trailed human tutors but beat the other comparisons, and older studies reported larger effects than newer ones.

**Table 2.** Four meta-analyses of ITS

| Study | Scope, size | Main result | Reading note |
|---|---|---|---|
| VanLehn (2011) | several school levels | ITS d = 0.76; human tutors d = 0.79 | vs. no tutoring |
| Kulik & Fletcher (2016) | 50 evaluations | median 0.66 SD | depends on test, control group, implementation |
| Ma et al. (2014) | 107 ES, 14,321 participants | g = 0.42 vs. teacher-led class | on par with human tutors, small groups |
| Steenbergen-Hu & Cooper (2014) | college, 39 studies | g = 0.32–0.37 | older studies show larger effects |

![Effect sizes from four reviews, shown side by side and not pooled, because control groups, inclusion criteria and test types differ](/vault-assets/bv-13-artificial-intelligence-in-education-3-en-90c3929f.webp)

**Figure 2.** Effect sizes from four reviews, shown side by side and not pooled, because control groups, inclusion criteria and test types differ.

### 2.3. A large RCT: effects take time

Pane et al. (2014) ran a randomized controlled trial (RCT) under real conditions with Cognitive Tutor Algebra I, in middle and high schools across seven US states. Schools were matched in pairs and then randomly assigned. The first year showed no effect. In the second year the effect was positive and statistically significant in high school but not in middle school, enough to move the median student up about eight percentiles. Eight percentiles is far smaller than the 50-to-75 shift in the meta-analysis. Schools need time to fold a tool into their teaching routines, and real-world effects are usually smaller than in controlled experiments.

### 2.4. How to read the numbers

A meta-analytic effect size does not carry over directly to your school. Control groups and implementation quality change results (Kulik & Fletcher, 2016), implementation takes time (Pane et al., 2014), and newer studies find smaller effects (Steenbergen-Hu & Cooper, 2014). The baselines differ, too: VanLehn's d is against "no tutoring," while Ma et al.'s g is against "teacher-led class." That is why Figure 2 has no "overall average" bar. Cluster-randomized RCTs are covered in [Causal Inference](/en/blog/causal-inference/); how to read effect sizes is in [Statistics and Regression](/en/blog/statistic-and-regression/).

## 3. The knowledge model: knowledge graphs, prerequisites and RAG

The knowledge model turns a curriculum into a structure you can check. Three common implementations are expert rules, a **knowledge graph**, and a reviewed content library. Each one needs curriculum experts to check the content relations and update them when the subject changes.

### 3.1. Knowledge graphs and prerequisite relations

A knowledge graph represents concepts as nodes and relations as edges. Three edge types come up often: **prerequisite** (A must be known before B), **containment** (B is part of A), and **easily confused**.

```mermaid
flowchart TB
  A["Addition"] -->|prerequisite| B["Multiplication"]
  N["Number sense"] -->|prerequisite| B
  B -->|prerequisite| C["Fractions"]
  C -.-|easily confused| D["Ratios"]
```

**Figure 3.** A small knowledge graph for an arithmetic strand. Solid arrows are prerequisite relations; the dashed line is an easily confused pair.

Prerequisite relations suggest an order and reduce gaps. They do not by themselves produce an optimal path for every student. A sensible use is to confirm the relations against the curriculum first, then combine them with each student's evidence to propose the next step; the teacher accepts, edits or rejects it depending on goals and time. The "easily confused" edge serves another purpose: when a student gets ratios wrong, the system should check fractions again instead of just assigning more ratio problems.

Graphs can also be inferred from data. Piech et al. (2015) defined an influence measure $J_{ij}$ between two exercises from DKT predictions (section 4.3), built a graph for 69 types of eighth-grade math problems on Khan Academy, and argued that it recovered prerequisite relations more clearly than two baseline graphs built from transition probabilities and conditional probabilities. But the topic cluster labels were assigned by hand by the authors, and a data-derived graph is still a hypothesis until experts check it against the curriculum.

### 3.2. RAG: retrieve first, generate second

When a knowledge model meets an LLM, the technique mentioned most is **retrieval-augmented generation** (RAG). Lewis et al. (2020) combined parametric memory (knowledge in the weights of a pretrained seq2seq model) with non-parametric memory (a dense vector index of text); one motivation was to provide provenance for answers and to update knowledge without retraining. In a classroom, two rules keep RAG in the service of learning: retrieve only from reviewed course material, and keep the sources so teachers can check them.

```mermaid
flowchart TB
  Q["Student question"] --> R["Retrieve relevant passages<br/>from the reviewed content library"]
  R --> G["LLM writes an explanation<br/>based on the retrieved passages"]
  G --> V["Check: faithful to the source?<br/>does it answer the whole question?"]
  V --> O["Answer with sources<br/>for teacher review"]
```

**Figure 4.** RAG in education: retrieve, generate, then check.

RAG does not guarantee that an answer stays faithful to its source: the model can still misread a retrieved passage or fill in missing parts on its own. Outputs still need checks for faithfulness and for coverage of the question. Kestin et al. (2025) did something similar by hand: instead of letting GPT-4 solve the physics problems itself, the team put step-by-step solutions written by instructors into the prompt to improve accuracy.

## 4. The student model: from BKT to DKT, and a lesson about evaluation

### 4.1. What knowledge tracing is

**Knowledge tracing** is the task of predicting a student's next response from the sequence of their past interactions; each interaction is usually a pair (exercise or skill, correct or incorrect) (Piech et al., 2015). This article compares BKT and DKT. For logistic models and newer approaches, see the reviews by Pelánek (2017) and Abdelrahman et al. (2023).

### 4.2. Bayesian Knowledge Tracing (BKT)

BKT goes back to Corbett and Anderson (1995). Each skill gets its own model; for each skill, the student is in one of two hidden states, "mastered" or "not yet." Formally this is a hidden Markov model with four parameters (Khajah et al., 2016): $P(L_0)$, the initial probability of mastery; $P(T)$, the probability of moving to mastery after each practice opportunity; $P(G)$, the probability of guessing correctly without mastery; and $P(S)$, the probability of slipping despite mastery. Classic BKT also assumes **no forgetting**: once mastered, always mastered (Piech et al., 2015; Khajah et al., 2016).

After each response, BKT updates with Bayes' theorem and then adds the chance of learning:

$$P(L_t \mid \text{correct}) = \frac{P(L_t)\,(1-P(S))}{P(L_t)\,(1-P(S)) + (1-P(L_t))\,P(G)}$$

$$P(L_t \mid \text{incorrect}) = \frac{P(L_t)\,P(S)}{P(L_t)\,P(S) + (1-P(L_t))\,(1-P(G))}$$

$$P(L_{t+1}) = P(L_t \mid \text{observation}) + \big(1 - P(L_t \mid \text{observation})\big)\,P(T)$$

The prediction before seeing the response at trial $t$:

$$P(\text{correct}_t) = P(L_t)\,(1-P(S)) + (1-P(L_t))\,P(G)$$

Figure 5 runs these formulas on a simulated sequence of eight trials with $P(L_0) = 0.2$, $P(T) = 0.15$, $P(G) = 0.2$, $P(S) = 0.1$. The first two wrong answers pull the probability of mastery down to about 0.17. The correct third answer lifts it to 0.56, but the wrong fourth answer drops it back to 0.27, because with $P(S) = 0.1$ a student who has mastered the skill rarely slips. After four correct answers in a row, the probability passes 0.99.

![BKT updates the probability of mastery after each response (simulated data)](/vault-assets/bv-13-artificial-intelligence-in-education-1-en-29e89f10.webp)

**Figure 5.** BKT updates the probability of mastery after each response (simulated data).

Every BKT parameter has a teaching meaning: a teacher can make sense of "a guess rate of 0.2" or "each practice opportunity carries a 15% chance of learning the skill." The price is simple assumptions: one model per skill, no forgetting, and no differences in ability between students.

### 4.3. Deep Knowledge Tracing (DKT)

Piech et al. (2015) treated knowledge tracing as a sequence prediction problem and used recurrent neural networks (RNNs). The original paper tested two kinds, a plain RNN with sigmoid units and an **LSTM**; the headline results come from the LSTM with 200 hidden units.

- **Input** $x_t$: a one-hot encoding of the pair (exercise, correct/incorrect), a vector of length $2M$ where $M$ is the number of exercises; when $M$ is large, the authors compress it with random Gaussian vectors, an idea from compressed sensing.
- **Hidden state** $h_t$: a summary of the response history up to trial $t$, a continuous vector with no per-skill meaning.
- **Output** $y_t$: a vector as long as the number of exercises, where each element is the **probability of answering that exercise correctly on the next trial**. Talking about "mastery" takes extra interpretation.

```mermaid
flowchart TB
  X["Input x_t<br/>one-hot (exercise, correct/incorrect), length 2M"] --> H["Hidden state h_t<br/>RNN or LSTM, also takes h_(t-1)"]
  H --> Y["Output y_t<br/>probability of a correct answer on each exercise next trial"]
  H -->|to trial t+1| H
```

**Figure 6.** The three layers of DKT, redrawn from the description in Piech et al. (2015).

On ASSISTments, a public dataset from a math practice platform, DKT reached an AUC of 0.86, compared with 0.67 for BKT and 0.69, the best BKT result the authors cited from the literature. On Khan Academy data, DKT reached 0.85 versus 0.68 (Piech et al., 2015). The authors also named a drawback: RNNs need a lot of data, which suits large online platforms better than small classrooms. The paper's results on using DKT for curriculum design come from simulation; a controlled experiment with Khan Academy was only planned.

### 4.4. The rebuttal: "How deep is knowledge tracing?"

Khajah, Lindsey and Mozer (2016) reran BKT on exactly the train/test splits Piech et al. had used. On ASSISTments, classic BKT reached an AUC of **0.73**, not 0.67; on the simulated Synthetic dataset it reached 0.62 instead of 0.54.

Khajah et al. say plainly that they are not sure why the numbers differ, and they offer a hypothesis. The "best BKT, 0.69" figure came from a study that computed AUC **averaged per skill**, while the DKT code **pooled all responses** and computed a single AUC. The first method gives every skill equal weight, including skills with little data that are hard to predict, so it drags the score down; 0.67 is also close to what Khajah et al. got when they computed AUC per skill and then averaged.

By their analysis, about 31.6% of the reported gap between DKT and BKT appears to come from how AUC was computed. Another 50.6% disappears once BKT is allowed to forget: BKT+F reaches 0.83 on ASSISTments. Adding skill discovery and latent student ability, extended BKT performs on average **indistinguishably** from DKT across four datasets (ASSISTments, Synthetic, Statics, Spanish); on ASSISTments alone, extended BKT still trails DKT by about 0.03 AUC. The team's conclusion: DKT's advantage comes from **flexibility**, not from a new representation of knowledge, while extended BKT keeps parameters with psychological meaning, such as forgetting rate and student ability.

![AUC on ASSISTments. The gray bar is the figure reported in 2015; the other three are computed over all trials pooled (Piech et al., 2015; Khajah et al., 2016).](/vault-assets/bv-13-artificial-intelligence-in-education-2-en-939bbe80.webp)

**Figure 7.** AUC on ASSISTments. The gray bar is the figure reported in 2015; the other three are computed over all trials pooled (Piech et al., 2015; Khajah et al., 2016).

**Table 3.** BKT, extended BKT and DKT

| Criterion | Classic BKT | Extended BKT (Khajah et al., 2016) | DKT (Piech et al., 2015) |
|---|---|---|---|
| Assumptions | one HMM per skill, no forgetting | adds forgetting, skill discovery, student ability | RNN/LSTM learns from sequences |
| Output | P(mastered), P(correct) | same as BKT | P(correct) for every exercise on the next trial |
| Data needed, interpretability | low; high | moderate; high | high; low |
| AUC on ASSISTments | 0.67 (reported 2015); 0.73 (recomputed) | 0.83 (forgetting only, BKT+F) | 0.86 |

### 4.5. Hands-on: one metric, two ways to compute it

The code below implements BKT with the four formulas from section 4.2 and computes AUC two ways on simulated data for three skills that differ in difficulty and number of students. **AUC** here has a simple meaning: pick one correct trial and one incorrect trial at random; AUC is the probability that the model gives the correct one a higher prediction. AUC = 0.5 is guessing, AUC = 1 is a perfect ranking. The code needs only `numpy` and `pandas`.

```python
import numpy as np
import pandas as pd

def bkt_predict(correct, L0, T, G, S):
    """Predict P(correct) before each trial for a 0/1 sequence
    (one student, one skill) with four-parameter BKT."""
    pL, preds = L0, []
    for c in correct:
        preds.append(pL * (1 - S) + (1 - pL) * G)       # prediction for this trial
        if c:                                            # posterior update
            post = pL * (1 - S) / (pL * (1 - S) + (1 - pL) * G)
        else:
            post = pL * S / (pL * S + (1 - pL) * (1 - G))
        pL = post + (1 - post) * T                       # may learn, never forgets
    return preds

def auc(y, p):
    """AUC = probability that a correct trial is ranked above an incorrect one (Mann-Whitney)."""
    y = np.asarray(y)
    r = pd.Series(p).rank().to_numpy()
    n1, n0 = y.sum(), len(y) - y.sum()
    return (r[y == 1].sum() - n1 * (n1 + 1) / 2) / (n1 * n0)

# Simulated data: three skills with different difficulty and different numbers of students
rng = np.random.default_rng(13)
skills = {  # name: (L0, T, G, S, number of students, trials per student)
    "fractions": (0.60, 0.20, 0.25, 0.10, 200, 8),
    "equations": (0.30, 0.10, 0.20, 0.10, 60, 8),
    "functions": (0.10, 0.05, 0.15, 0.15, 20, 8),
}
rows = []
for name, (L0, T, G, S, n_st, n_q) in skills.items():
    for st in range(n_st):
        known = rng.random() < L0
        seq = []
        for _ in range(n_q):
            p_correct = 1 - S if known else G
            seq.append(int(rng.random() < p_correct))
            known = known or (rng.random() < T)
        for c, p in zip(seq, bkt_predict(seq, L0, T, G, S)):
            rows.append({"skill": name, "correct": c, "pred": p})
df = pd.DataFrame(rows)

pooled = auc(df["correct"], df["pred"])
per_skill = df.groupby("skill").apply(lambda d: auc(d["correct"], d["pred"]), include_groups=False)
print(df.groupby("skill")["correct"].agg(["size", "mean"]).round(2))
print("AUC pooled over all trials:", round(pooled, 3))
print("AUC per skill:             ", per_skill.round(3).to_dict())
print("Mean of per-skill AUCs:    ", round(per_skill.mean(), 3))

# Output (pandas 3.0, numpy seed 13):
#            size  mean
# equations   480  0.55
# fractions  1600  0.76
# functions   160  0.28
# AUC pooled over all trials: 0.813
# AUC per skill:              {'equations': 0.788, 'fractions': 0.771, 'functions': 0.67}
# Mean of per-skill AUCs:     0.743
```

Same model, same data: the pooled AUC is 0.813 and the mean per-skill AUC is 0.743. The 0.07 gap comes from the measurement. When trials are pooled, AUC also earns credit for telling an easy skill (fractions, 76% correct) apart from a hard one (functions, 28% correct). When per-skill scores are averaged, functions, with only 160 trials, weighs as much as fractions with 1,600, and it is also the hardest to predict. That is the mechanism Khajah et al. (2016) proposed to explain the gap between 0.67 and 0.73. To repeat this on real data, you can use the ASSISTments 2009–2010 skill builder data, the public dataset both studies used: fit parameters per skill, split train and test by student, and read the terms of use before publishing.

### 4.6. What this means for system designers

The BKT – DKT story leaves four lessons. First, good prediction is not the same as explanation; a student model has to be validated on held-out data and interpreted in educational terms. Second, an AUC report that does not say how the AUC was computed cannot be compared with other reports. Third, the student model's output is an **estimate with uncertainty**: "P(mastered) = 0.92" depends on how skills are defined and on model assumptions; it is one piece of evidence, not a verdict. Fourth, data decides reproducibility: Khajah et al. (2016) could not get access to the Khan Academy data, so they could replicate only two of the three original datasets (ASSISTments, Synthetic), and they added two new ones, Statics and Spanish (section 7).

## 5. The instructional model: hints, sequencing and conversational tutors

The instructional model connects the student model's estimates to teaching actions. Its recommendations usually fall into three types:

1. **Content recommendation**: materials, examples and practice matched to the current goal; the techniques are close to the recommender systems covered in [Data Mining](/en/blog/data-mining/).
2. **Sequence suggestion**: a learning order based on prerequisite relations and evidence.
3. **Instructional intervention**: hints, feedback, extra explanations, extension tasks.

The general rule: recommendations must be **explainable and overridable**. Teachers need to know why the system chose this task, and they need to be able to turn it down without breaking the system.

### 5.1. Optimizing on the model is not the same as working on people

Piech et al. (2015) used DKT to choose exercises: an expectimax strategy picked exercises that maximized the model's "predicted knowledge," compared with two classic rules, **blocking** (doing exercises of the same type back to back) and **mixing** (interleaving). Evaluation with a particle filter on the trained model itself showed blocking beating mixing, and expectimax looking 8 steps ahead yielding higher predicted knowledge than both. The catch is that this was optimization on the model, not measured on real students. An instructional model can get very good at maximizing a number predicted by its own student model.

### 5.2. AutoTutor and the granularity of interaction

**AutoTutor** is the classic example of a conversational tutor. Graesser et al. (2005) describe it as an ITS that simulates a human tutor through natural-language dialogue in which either side can take the initiative, with animated agents and 3D simulations, grounded in constructivist theory; evaluations report learning gains of about 0.8 sigma, depending on the measure and the comparison condition. AutoTutor's moves include positive, neutral and negative feedback plus pumps (drawing out more), prompts (asking for a missing word), hints, elaborations, and splices/corrections (repairing and rejoining the answer) (Graesser et al., 1999, as cited in Alkhatlan & Kalita, 2018).

```mermaid
flowchart TB
  A["Tutor asks a question"] --> B["Student answers"]
  B --> C["System evaluates the answer<br/>and gives feedback (+, 0, −)"]
  C --> D["Next move: pump, prompt, hint,<br/>elaboration, splice/correction"]
  D --> B
  C --> E["Design proposal: teacher reviews<br/>dialogue logs (not part of the original AutoTutor)"]
```

**Figure 8.** An AutoTutor-style dialogue cycle. The last box is a teacher-review step this article proposes; it is not a component of the original system.

VanLehn (2011) classifies systems by the granularity of interaction: answer-based (grading only the final answer), step-based (feedback on each step) and substep-based (going into each small inference within a step); most ITS are step-based or substep-based. LLMs can hold a substep-level dialogue in natural language, something AutoTutor took great effort to build. The hard part is pedagogical discipline: asking guiding questions instead of handing over the answer. The theory behind that discipline, scaffolding and self-regulated learning, is covered in [Educational Psychology](/en/blog/educational-psychology/).

## 6. The LLM era: what changes in the three models?

LLMs do not change the three models evenly. The knowledge model changes through RAG. The instructional model changes most, because open-ended dialogue has become cheap. The student model changes least: estimating a student's state from evidence is still the same old problem. The technical foundations of LLMs are in Towards AGI; this section looks only at LLMs as tutors.

### 6.1. The prompt as a testable specification

Typing a single line like "design a warm-up activity" usually gets you something generic, because the model has to guess which grade, which lesson, how long. A more disciplined approach treats the prompt as a **task specification** with acceptance criteria, in four parts:

- **Background**: grade 8, lesson "How sound is produced."
- **Task**: a 3-minute warm-up activity using objects already in the classroom.
- **Standard**: acceptance criteria and limits; for example, "if you are unsure about the phenomenon, say so."
- **Format**: the teacher's guiding questions and the phenomenon students will observe.

A good request is one you can observe: a clear audience, product and acceptance criterion. Extraction and summarization tasks need tight constraints; brainstorming tasks need loose ones. A clear prompt makes the output more specific and lowers the risk of made-up information, but it does not remove that risk. To improve a prompt, treat it like software testing:

1. Set the standard: what output counts as a pass.
2. Run it on a sample set with easy, common and error-prone cases.
3. Compare the results with the standard.
4. Save versions; change only **one** factor per version.

When the vendor upgrades the model or you move the prompt to another class, rerun the whole sample set. Never put students' identifying information into a public model.

For a tutor that teaches a whole lesson, a good prompt is still not enough. Kestin et al. (2025) wrote the system prompt around principles of active learning, cognitive load management and growth mindset, but found that the system prompt alone could not reliably guide students through a multi-part problem; the team had to build a platform that led students through each part in order. Writing the prompt for one lesson took a few days; building the platform took a few months.

### 6.2. Two RCTs, two outcomes

Bastani et al. (2025) ran an experiment with nearly a thousand high school students learning math, using two versions of GPT-4: **GPT Base**, a ChatGPT-style interface, and **GPT Tutor**, with prompts designed to protect learning (guardrails). During practice sessions, GPT Base raised scores by 48% and GPT Tutor by 127%. When access was taken away, the group that had used GPT Base did 17% worse than the group that never had it; GPT Tutor's guardrails removed most of this negative effect. The authors argue that students had used GPT-4 as a crutch.

Kestin et al. (2025) studied the PS2 physics course at Harvard University in fall 2023 with a crossover design: each student experienced both conditions in two different lessons; 194 of 233 students were eligible for analysis. Studying at home with a pedagogically designed AI tutor was compared with an in-class active learning session. The median post-test score was 4.5 versus 3.5; the median time spent with the AI tutor was 49 minutes. The effect size was 0.63 by linear regression and 0.73 to 1.3 standard deviations by quantile regression, used because many students hit the score ceiling. Students also reported feeling more engaged and motivated. The authors stress that they do not claim a structured AI tutor will win in every setting.

**Table 4.** Three studies of AI in teaching in the LLM era

| Study | Setting, design | Intervention | Main result | Limits |
|---|---|---|---|---|
| Bastani et al. (2025) | nearly 1,000 high school students, math; field experiment | GPT Base and GPT Tutor during practice | practice +48% / +127%; tool removed: GPT Base −17% | one subject, one school level |
| Kestin et al. (2025) | 194 physics students, Harvard; crossover | scaffolded AI tutor vs. active learning | median 4.5 vs. 3.5; ES 0.63 | two lessons, one course |
| Wang et al. (2024) | 900 tutors, 1,800 K-12 students; preregistered RCT | AI suggestions for human tutors | +4 percentage points; +9 for lower-rated tutors | preprint |

The first two RCTs both used GPT-4. They differ in design: whether the system hands out ready-made answers, whether it has reviewed solutions, whether it guides step by step. With the same model, the outcome followed the pedagogical design. Bastani et al. also measured performance both **with** and **without** the tool, so they caught a harm that studies measuring only with the tool would miss. Crossover designs are explained in [Causal Inference](/en/blog/causal-inference/); quantile regression in [Statistics and Regression](/en/blog/statistic-and-regression/).

### 6.3. Human–AI: supporting teachers rather than replacing them

A third approach puts AI next to the person teaching. Tutor CoPilot (Wang et al., 2024) gives human tutors suggestions in real time. A preregistered RCT covered 900 tutors and 1,800 K-12 students from underserved communities. Students whose tutors had the tool were 4 percentage points more likely to master a topic, 9 points more with lower-rated tutors, at a cost of about $20 per tutor per year. An analysis of more than 550,000 messages showed tutors asking more guiding questions and giving away fewer answers; tutors also said the suggestions sometimes did not fit the students' grade level. The study is a preprint and has not been peer reviewed.

This approach fits the **teacher-in-the-loop** model: the teacher acts as a director, setting goals and evidence first, letting AI generate several structured options, then vetting them at three checkpoints: **subject accuracy**, **risk** (bias, copyright, personal data) and **pedagogical fit**. Kestin et al. (2025) also recommend using the AI tutor before class in a flipped-classroom format, so class time goes to higher-order skills, not as a replacement for in-person teaching.

### 6.4. The risk of cognitive offloading

**Cognitive offloading** is when learners let a tool do thinking they should be doing themselves. The −17% result from Bastani et al. (2025) is direct experimental evidence of this risk; Kestin et al. (2025) also advise against using AI where students can easily use it to sidestep critical thinking. The design consequence: AI supplies material to compare or critical questions, students explain for themselves why they accept or reject a suggestion, and the question-and-answer history is saved so teachers can see the process, not just the product.

## 7. Privacy, governance and the role of teachers

AI tutors handle a school's most sensitive data: each student's work, mistakes and learning pace. UNESCO issued guidance on generative AI in education and research in 2023 (Miao & Holmes, 2023). According to the press release that accompanied it, the guidance calls on governments to adopt data protection and privacy standards, set an age limit of 13 for using AI tools in the classroom, and train teachers; the release also says the education sector is largely unprepared to integrate these tools ethically and pedagogically (UNESCO, 2023). More detailed requirements are in the full text of the guidance.

Three working rules follow. Do not upload personally identifiable information (PII) or sensitive student work to public AI platforms. AI only recommends; it does not make independent decisions in high-stakes tasks such as grading exams, psychological assessment or academic guidance, where teachers review and carry final responsibility. Keep a record of which data went where, so you can trace back when something goes wrong.

Privacy also collides with reproducibility. The Khan Academy data in Piech et al. (2015) was anonymized and available only to the authors under a privacy agreement, which is right for students. The consequence is that Khajah et al. (2016) could not check the 0.85 figure. Public datasets such as ASSISTments, or simulated data shipped with source code, are a middle path. Broader AI governance frameworks, such as the EU AI Act, are covered in AI Governance and Regulation.

## 8. A design checklist and the gaps that remain

Three questions sum up the whole article: do the content relations pass curriculum review; what evidence are the estimates about students based on, and how uncertain are they; do teachers understand, adjust and take responsibility for the recommendations? Table 5 breaks these into nine questions you can use to score a tool you already use or plan to buy.

**Table 5.** A 9-question checklist for a personalized learning system

| Model | Question to check | Sign of a pass |
|---|---|---|
| Knowledge | 1. Who reviews the content and concept relations? | subject experts, an update date |
| | 2. Do answers come with traceable sources? | links to a specific passage of course material |
| | 3. Is faithfulness to the source checked? | a regular checking process |
| Student | 4. Has the model been evaluated on held-out data? | a report on data not used for training |
| | 5. How is AUC or accuracy computed? | states whether trials are pooled or averaged per skill |
| | 6. Can teachers see how uncertain the estimates are? | supporting evidence is shown |
| Instructional | 7. Does the system hand out ready-made answers? | guiding questions, step-by-step hints |
| | 8. Can teachers edit or reject recommendations? | a reject action with a reason field |
| | 9. Is impact measured when students do **not** use the tool? | a test taken without AI |

Question 9 is the one most often skipped. The results of Bastani et al. (2025) show why it should not be: a tool that sends practice scores soaring may be doing the work for students.

The current evidence has three gaps. Long-term RCTs of LLM tutors are still very rare: the Kestin et al. (2025) study covered only two lessons, while for ITS, Pane et al. (2014) saw effects only in the second year. Measuring learning after the tool is removed should be the default, not the exception. And the settings are still narrow: one college physics course, high school students learning math, online K-12 tutoring. The results cannot yet be generalized to every subject, every age group, or classrooms in Vietnam, where class sizes, curricula and infrastructure differ.

## 9. Conclusion

More than forty years after the 2 sigma problem, the technology has moved from expert rules to neural networks to LLMs, but the question is the same: how can every student get support close to what a good tutor provides? The answer does not lie in how deep or how large the model is. Measured fairly, DKT is not as far ahead of BKT as first reported; GPT-4 helps or harms depending on whether it has guardrails. What decides the outcome is whether the evidence – decision – feedback loop keeps the learning goals, stays explainable, and leaves teachers with the final say.

Something you can do now: pick one AI tool used in your class and score it against the nine questions in Table 5. If you only have time for one thing, add a short test that students take without AI, then compare it with their AI-assisted practice scores.

## References

Abdelrahman, G., Wang, Q., & Nunes, B. (2023). Knowledge tracing: A survey. *ACM Computing Surveys, 55*(11), 1–37. https://doi.org/10.1145/3569576

Alkhatlan, A., & Kalita, J. K. (2018). *Intelligent tutoring systems: A comprehensive historical survey with recent developments* (arXiv:1812.09628). arXiv. https://arxiv.org/abs/1812.09628

Bastani, H., Bastani, O., Sungu, A., Ge, H., Kabakcı, Ö., & Mariman, R. (2025). Generative AI without guardrails can harm learning: Evidence from high school mathematics. *Proceedings of the National Academy of Sciences, 122*(26), Article e2422633122. https://doi.org/10.1073/pnas.2422633122

Bloom, B. S. (1984). The 2 sigma problem: The search for methods of group instruction as effective as one-to-one tutoring. *Educational Researcher, 13*(6), 4–16. https://doi.org/10.3102/0013189X013006004

Corbett, A. T., & Anderson, J. R. (1995). Knowledge tracing: Modeling the acquisition of procedural knowledge. *User Modeling and User-Adapted Interaction, 4*(4), 253–278. https://doi.org/10.1007/BF01099821

Graesser, A. C., Chipman, P., Haynes, B. C., & Olney, A. (2005). AutoTutor: An intelligent tutoring system with mixed-initiative dialogue. *IEEE Transactions on Education, 48*(4), 612–618. https://doi.org/10.1109/TE.2005.856149

Kestin, G., Miller, K., Klales, A., Milbourne, T., & Ponti, G. (2025). AI tutoring outperforms in-class active learning: An RCT introducing a novel research-based design in an authentic educational setting. *Scientific Reports, 15*, Article 17458. https://doi.org/10.1038/s41598-025-97652-6

Khajah, M., Lindsey, R. V., & Mozer, M. C. (2016). *How deep is knowledge tracing?* (arXiv:1604.02416). arXiv. https://arxiv.org/abs/1604.02416

Kulik, J. A., & Fletcher, J. D. (2016). Effectiveness of intelligent tutoring systems: A meta-analytic review. *Review of Educational Research, 86*(1), 42–78. https://doi.org/10.3102/0034654315581420

Lewis, P., Perez, E., Piktus, A., Petroni, F., Karpukhin, V., Goyal, N., Küttler, H., Lewis, M., Yih, W., Rocktäschel, T., Riedel, S., & Kiela, D. (2020). *Retrieval-augmented generation for knowledge-intensive NLP tasks* (arXiv:2005.11401). arXiv. https://arxiv.org/abs/2005.11401

Ma, W., Adesope, O. O., Nesbit, J. C., & Liu, Q. (2014). Intelligent tutoring systems and learning outcomes: A meta-analysis. *Journal of Educational Psychology, 106*(4), 901–918. https://doi.org/10.1037/a0037123

Miao, F., & Holmes, W. (2023). *Guidance for generative AI in education and research*. UNESCO. https://doi.org/10.54675/EWZM9535

Pane, J. F., Griffin, B. A., McCaffrey, D. F., & Karam, R. (2014). Effectiveness of Cognitive Tutor Algebra I at scale. *Educational Evaluation and Policy Analysis, 36*(2), 127–144. https://doi.org/10.3102/0162373713507480

Pelánek, R. (2017). Bayesian knowledge tracing, logistic models, and beyond: An overview of learner modeling techniques. *User Modeling and User-Adapted Interaction, 27*(3–5), 313–350. https://doi.org/10.1007/s11257-017-9193-2

Piech, C., Spencer, J., Huang, J., Ganguli, S., Sahami, M., Guibas, L., & Sohl-Dickstein, J. (2015). *Deep knowledge tracing* (arXiv:1506.05908). arXiv. https://arxiv.org/abs/1506.05908

Steenbergen-Hu, S., & Cooper, H. (2014). A meta-analysis of the effectiveness of intelligent tutoring systems on college students' academic learning. *Journal of Educational Psychology, 106*(2), 331–347. https://doi.org/10.1037/a0034752

UNESCO. (2023, September 7). *UNESCO: Governments must quickly regulate generative AI in schools* [Press release]. https://www.unesco.org/en/articles/unesco-governments-must-quickly-regulate-generative-ai-schools

VanLehn, K. (2011). The relative effectiveness of human tutoring, intelligent tutoring systems, and other tutoring systems. *Educational Psychologist, 46*(4), 197–221. https://doi.org/10.1080/00461520.2011.611369

Wang, R. E., Ribeiro, A. T., Robinson, C. D., Loeb, S., & Demszky, D. (2024). *Tutor CoPilot: A human-AI approach for scaling real-time expertise* (arXiv:2410.03017). arXiv. https://arxiv.org/abs/2410.03017
