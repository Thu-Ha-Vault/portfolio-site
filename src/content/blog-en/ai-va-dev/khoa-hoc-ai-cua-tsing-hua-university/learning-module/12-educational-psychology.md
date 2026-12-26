---
title: >-
  Self-Regulated Learning: Metacognition, Zimmerman's Cycle, and Study Methods
  That Work
type: article
tags:
  - article
  - ai-development
  - educational-psychology
  - self-regulated-learning
  - evidence-based-education
section: AI và DEV
folder: AI và DEV / Khoá học AI của Tsing Hua University / Learning Module
vaultPath: >-
  Projects/Portfolio Website/Bài viết/AI và DEV/BV - 12 - Educational Psychology
  (EN).md
url: /en/blog/educational-psychology/
topic: ai-development
updated: '2026-12-26'
date: '2026-12-26'
status: draft
order: 12
lang: en
translationUrl: /blog/educational-psychology/
translationTitle: >-
  Học tập tự điều chỉnh: siêu nhận thức, chu trình Zimmerman và cách học có bằng
  chứng
description: >-
  What self-regulated learning (SRL) is: three strategy groups, metacognition,
  Zimmerman's cycle, and what meta-analyses say works, including with AI.
isIndex: false
---
Self-regulated learning (SRL) is the process in which learners set their own goals, choose strategies, monitor how well they understand, and change how they study when needed (Zimmerman, 2002). The framework answers a practical question: of the dozens of familiar study methods, which ones have evidence behind them? Dunlosky et al. (2013) rate practice testing and distributed practice as high utility and rereading and highlighting as low; learner-generated highlighting in particular helps memory (0.36) but not comprehension (0.20) (Ponce et al., 2022). This article is for students, teachers, instructional designers, and people building EdTech.

<div class="callout callout-note">
<p class="callout-title">Quick summary</p>

- SRL draws on three groups of strategies: cognitive, metacognitive, and resource management. The grouping is by function, not by effectiveness.
- Practice testing and spaced practice have the strongest evidence. Rereading and learner highlighting are weak, or useful only under narrow conditions.
- Monitoring is the learner's weakest link: the feeling that "this reads smoothly" is easily mistaken for "I understand it."
- SRL training works, at 0.69 in primary and secondary school (Dignath & Büttner, 2008) and g = 0.36 at university (Theobald, 2021), but the effect shrinks when programs move from researchers to regular teachers.
- Generative AI without guardrails can raise practice scores while lowering scores on unassisted work.

</div>

## 1. What self-regulated learning is, and why hard-working students still pick the wrong methods

Zimmerman (1990) describes self-regulated learners as metacognitively, motivationally, and behaviorally active participants in their own learning. His 2002 overview spells it out further. Knowing a skill is not enough; learners also need the self-awareness, self-motivation, and behavioral skill to apply that knowledge where it fits (Zimmerman, 2002). Someone can list many study methods and still fail to self-regulate, because they don't know when to use which, or don't notice that they're learning poorly.

In this article, a **learning strategy** is a way of processing information and managing study that a learner deliberately chooses to reach a goal. This working definition has three parts: a conscious choice, a goal, and steps that can be described. "Rereading chapter 3 out of habit" is a habit. "Rereading chapter 3 after a self-test in which I missed two questions on the same concept" is a strategy.

The trouble is that learners tend to choose by feel. Karpicke et al. (2009) surveyed 177 college students: most reread their notes or textbook repeatedly, and very few tested themselves when studying alone. The authors call this an illusion of competence. Material read several times looks familiar, and familiarity gets mistaken for mastery. Bjork et al. (2013) conclude that learners often hold faulty mental models of how they learn and remember, which leads them to misjudge and mismanage their own learning. Diligent students don't lack effort. What they lack is a reliable measure of how much they actually understand.

## 2. A map of learning strategies: cognitive, metacognitive, and resource management

The familiar three-way split in educational psychology is usually traced to *Teaching and Learning in the College Classroom*, a research review by McKeachie, Pintrich, Lin, and Smith at the University of Michigan (McKeachie et al., 1986). The authors note that many classification schemes exist and that they chose a general one. **Cognitive** strategies cover acquiring, encoding, and retrieving material. **Metacognitive** strategies cover planning, monitoring, and regulating cognition. **Resource management** strategies handle time, effort, and outside support. Table 1 summarizes Table 2 of the report.

**Table 1.** Three groups of learning strategies (after McKeachie et al., 1986, p. 26)

| Group | Sub-strategy | Example when learning from text |
|---|---|---|
| Cognitive | Rehearsal | copying, verbatim note-taking, underlining |
| | Elaboration | paraphrasing, summarizing, comparing, answering questions |
| | Organization | selecting main ideas, outlining, diagramming |
| Metacognitive | Planning | setting goals, skimming, generating questions before reading |
| | Monitoring | self-testing, tracking attention |
| | Regulating | adjusting reading speed, rereading, reviewing |
| Resource management | Time and environment | scheduling; a fixed, quiet study place |
| | Effort | attributing success to effort, self-talk, persistence |
| | Support from others | asking the teacher, asking peers, group study |

A handy metaphor: cognitive strategies are the tools, metacognition is the foreman who picks the tool, and resource management is the logistics.

```mermaid
flowchart TB
  A["Learning strategies"] --> B["Cognitive<br/>rehearsal · elaboration · organization"]
  A --> C["Metacognitive<br/>planning · monitoring · regulating"]
  A --> D["Resource management<br/>time · environment · effort · help from others"]
```

**Figure 1.** Three groups of learning strategies according to McKeachie et al. (1986).

Two details in the original table are easy to skim past. First, self-testing sits under monitoring, while rereading sits under regulating. Section 5 will show that self-testing is also the strongest memory strategy, which makes it both a cognitive tool and a monitoring tool. Second, the authors themselves admit that the line between cognitive and metacognitive is often hard to draw, and they keep the distinction for its theoretical and heuristic value (McKeachie et al., 1986, p. 28).

So the three-group framework is a **functional** one. It tells you what a strategy does, not how well it works. Elaboration includes both self-explanation (moderate utility) and the keyword mnemonic (low) (Dunlosky et al., 2013). Reading Table 1 as a ranking is a common mistake.

The framework found its way into the most widely used instrument on study motivation and strategies, the Motivated Strategies for Learning Questionnaire (MSLQ) by Pintrich et al. (1993). Pintrich (2004) used it as the framework for assessing SRL in college students, and the MSLQ's reliability has been pooled in a meta-analysis (Credé & Phillips, 2011). The catch is that the MSLQ, like most SRL scales, is **self-report**: learners say what they usually do; nobody watches them do it. Dent and Koenka (2016) found that the type of SRL measure is one of the factors that changes the correlation between SRL and achievement. Self-report data also carry every quality problem that surveys have (→ [Statistics and regression](/en/blog/statistic-and-regression/)).

## 3. Metacognition: knowing what you know

Flavell (1979) laid the groundwork for metacognition and cognitive monitoring as a new research area. In Flavell's account, metacognitive knowledge involves three kinds of variables: **person** (knowing you read fast or write poorly), **task** (knowing which tasks are hard), and **strategy** (knowing which strategies exist and how to use them), as restated by McKeachie et al. (1986, p. 27).

Later authors usually split metacognition into two sides, knowledge and control; McKeachie et al. (1986) cite Brown et al. (1983) and Flavell (1979) for this split. Schraw and Dennison (1994) turned it into a measurement tool. The Metacognitive Awareness Inventory (MAI) has 52 items grouped into eight subcomponents under two headings, knowledge of cognition and regulation of cognition. Two experiments supported the two-factor model (α = 0.90; correlation between the factors r = 0.54). One detail is easy to miss. The knowledge factor was related to reading comprehension scores but **not** to monitoring accuracy. Knowing a lot about how to learn doesn't mean you can judge how much you've actually learned.

Nelson and Narens (1990) offer a compact model. Cognition has two levels. The object level is the work at hand, such as reading, remembering, or solving problems; the meta level holds a model of that work. Information flowing up is called monitoring; commands flowing down, such as "slow down," are called control. The planning → monitoring → regulating loop is that same model expressed as study behavior.

```mermaid
flowchart TB
  P["Planning<br/>set goals, choose strategies"] --> M["Monitoring<br/>self-questioning, self-testing"]
  M --> R["Regulating<br/>change method, slow down, review"]
  R -- "adjustments feed back into the plan" --> P
```

**Figure 2.** The metacognitive control loop. Following Nelson and Narens (1990), the flow from the learning activity up to the learner's model is monitoring; the flow back down is control.

<div class="callout callout-example">
<p class="callout-title">Example: studying the history of the First Sino-Japanese War</p>

A student reviews by rereading and marking key points (planning). When they try to compare the wars and the treaties, they notice they keep mixing up the terms of different treaties (monitoring). They switch to writing short essay questions for themselves and answering them without the book (regulating). Without the monitoring step, they would never have known to switch.

</div>

The weak point of the loop is the monitoring arrow. Learners' judgments of how much they've learned are driven by fluency and by performance during study (Bjork et al., 2013). Roediger and Karpicke (2006) showed the gap. The restudy group was more confident, yet after 2 days and after 1 week the self-testing group remembered clearly more; only at the 5-minute mark did restudying come out slightly ahead. That makes self-testing a more accurate monitoring tool than the feeling of "I get it."

## 4. Zimmerman's three-phase cycle

Metacognition describes the control loop within a single study session. Zimmerman's model places that loop inside a longer cycle that includes motivation, with three recurring phases (Zimmerman, 2002; Panadero, 2017):

- **Forethought**: task analysis (goal setting, strategic planning) and self-motivation beliefs (self-efficacy, outcome expectations, intrinsic interest, learning goal orientation).
- **Performance**: self-control, such as imagery or self-instruction, and self-observation of one's own study behavior.
- **Self-reflection**: self-judgment (self-evaluation against the goal, causal attribution) and self-reaction (feelings about the result, decisions to adjust).

```mermaid
flowchart TB
  F["1. Forethought<br/>task analysis · self-motivation beliefs"] --> P["2. Performance<br/>self-control · self-observation"]
  P --> S["3. Self-reflection<br/>self-judgment · self-reaction"]
  S -- "adjust for the next session" --> F
```

**Figure 3.** Zimmerman's three-phase cycle, after Zimmerman (2002) and Panadero (2017).

In the forethought phase, two concepts often get confused: self-efficacy and outcome expectations. Bandura (1977) drew the line clearly. An efficacy expectation is the belief that you can carry out the behavior required; an outcome expectancy is the estimate that the behavior will lead to a given outcome. Efficacy expectations determine whether people start at all, how much effort they put in, and how long they persist when they hit obstacles. "Believing that effort leads to success" is closer to an outcome expectation and to attributing success to effort. Self-efficacy is "believing I can do this."

A meta-analysis of 241 data sets by Richardson et al. (2012) offers indirect evidence for the forethought phase. Among 50 variables, performance self-efficacy was the strongest correlate of university GPA; academic self-efficacy, grade goals, and effort regulation showed medium correlations. These are correlations. They don't show that raising belief will raise grades.

Panadero (2017) compared six SRL models (Zimmerman; Boekaerts; Winne and Hadwin; Pintrich; Efklides; Hadwin, Järvelä, and Miller) and noted that Zimmerman's model had been tested in a series of four studies. He concluded that the models' impact differs by developmental stage and educational level. No single SRL model fits both elementary school students and university students.

## 5. Evidence strategy by strategy

Within each group, which strategies actually help people remember longer and understand more deeply?

### 5.1. The Dunlosky et al. (2013) rating scheme

Dunlosky et al. (2013) evaluated 10 techniques: elaborative interrogation (asking yourself "why?"), self-explanation, summarization, highlighting, the keyword mnemonic, imagery for text, rereading, practice testing, distributed practice, and interleaved practice (mixing different problem types). The criterion was whether the benefits generalize across four categories of variables: learning conditions, student characteristics, materials, and criterion tasks. Practice testing and distributed practice were rated high utility. Elaborative interrogation, self-explanation, and interleaved practice were rated moderate; the other five were rated low. "Low" means the benefits don't generalize widely, not that the technique is useless under every condition.

### 5.2. Rehearsal: rereading and highlighting

Rereading usually yields limited benefit after the first read (Karpicke et al., 2009). It makes the material look familiar, and the monitoring signal reports "understood" too early. For highlighting, the meta-analysis by Ponce et al. (2022) of 36 papers (1938–2019) and 85 effect sizes found that learner-generated highlighting improved memory (0.36) but not comprehension (0.20). The authors concluded that it worked for college students (0.39) but not for K-12 students (0.24), a level they did not count as effective. When the instructor highlights in advance, the effect is 0.44 for both memory and comprehension (college 0.41, K-12 0.48). The difference comes down to **choosing what to highlight**. Picking out main ideas is an organizational skill, and younger learners aren't good at it yet. The typical mistake is highlighting nearly the whole page. Miyatsu et al. (2018) reviewed five study strategies students favor and reached a similar conclusion: you don't necessarily have to drop them, but you need to use them the right way.

### 5.3. Self-testing: the strategy that bridges two groups

Roediger and Karpicke (2006) had students read prose passages and then either recall them 1 or 3 times without feedback or reread them; on the delayed test, the self-testing groups remembered more. Rowland (2014) found a larger effect when the initial test required recall rather than recognition. In other words, the effort of retrieval is what produces the benefit. Adesope et al. (2017) found that taking practice tests beat restudying and every other comparison condition. In real classrooms, Yang et al. (2021) pooled 222 studies with 48,478 students: g = 0.499, moderated by corrective feedback, the number of tests, and how closely the format of practice matched the final exam.

The three-group framework places self-testing under monitoring. The evidence shows it is also the strongest cognitive strategy, so Table 2 lists it in both groups. The method is simple: close the book, write down everything you remember about a section, then open the book, compare, and mark what you missed.

### 5.4. Spaced practice

Cepeda et al. (2006) synthesized 839 assessments from 317 experiments (184 articles) and found that the optimal gap between study sessions grows as the retention interval grows. To remember something for next week's quiz, the review sessions can be close together. To remember it until the end of the semester, they need to be spread further apart. This is where cognitive strategy meets time management: if you start reviewing the night before the exam, there is no room left to space anything.

### 5.5. Elaboration: self-explanation, summarizing, mnemonics

Elaborative interrogation and self-explanation are rated moderate; summarization, the keyword mnemonic, and imagery are rated low (Dunlosky et al., 2013). Fiorella and Mayer (2016), on the other hand, list summarizing and imagining among eight generative learning activities, along with concept mapping, drawing, self-testing, self-explaining, teaching, and enacting. The two assessments don't necessarily conflict. One rates how far the benefits generalize; the other collects activities that help when done well. Summarizing helps when learners pick the ideas themselves and put them in their own words, and it does poorly when it's just shortened copying. The keyword mnemonic suits vocabulary and lists. McKeachie et al. (1986) also note that students aren't good at generating their own keyword links, and results tend to be better when the teacher or textbook supplies them.

### 5.6. Organization: outlines and concept maps

Schroeder et al. (2018) pooled 142 effect sizes (n = 11,814) on concept maps: g = 0.58, with **constructing** maps (0.72) more beneficial than **studying** ready-made maps (0.43). Ponce et al. (2023) found that learner-generated outlining while reading reached g = 0.59 for memory, 0.59 for comprehension, and 0.52 for writing. Instructor-provided outlines reached 0.61 for memory but only 0.34 for comprehension. The pattern matches Section 5.2: ready-made versions help memory as much or more, while generating your own tends to help comprehension more, provided the learner has the skill to produce a correct version.

**Table 2.** Common learning strategies and the strength of their evidence

| Strategy | Functional group | Dunlosky et al. (2013) | Dedicated meta-analysis | Recommendation |
|---|---|---|---|---|
| Self-testing | cognitive and monitoring | high | g = 0.499 in classrooms (Yang et al., 2021) | use often, with recall and feedback |
| Spaced practice | cognitive and time | high | optimal gap grows with the retention interval (Cepeda et al., 2006) | schedule reviews from the start of term |
| Self-explanation | elaboration | moderate | — | use when learning concepts |
| Rereading | rehearsal, regulating | low | — | don't use as the main method |
| Learner highlighting | rehearsal | low | memory 0.36, comprehension 0.20 (Ponce et al., 2022) | highlight sparingly, then self-test |
| Summarizing | elaboration | low | — | practice the skill of summarizing first |
| Keyword mnemonic | elaboration | low | — | for vocabulary and lists |
| Learner outlining | organization | not rated | 0.59 / 0.59 / 0.52 (Ponce et al., 2023) | make your own instead of just reading one |
| Constructing concept maps | organization | not rated | 0.72 vs. 0.43 (Schroeder et al., 2018) | draw your own, check against the source |

A dash in the dedicated meta-analysis column means this article doesn't cite a separate meta-analysis for that strategy.

## 6. Evidence on SRL as a whole

Do self-regulated learners do better, and does teaching SRL help? These two questions call for two different kinds of evidence: correlational and interventional.

### 6.1. Correlations

Dent and Koenka (2016) ran two meta-analyses on elementary and secondary students. The overall correlations with achievement were small: r = 0.20 for metacognitive processes and r = 0.11 for cognitive strategies, varying by subject, grade level, type of SRL measure, and achievement measure. Numbers this small suggest that *reporting* strategy use explains only a small share of the differences in grades.

### 6.2. Interventions

**Table 3.** Four meta-analyses of learning strategy and SRL training

| Source | Population | Scope | Effect | Main moderators |
|---|---|---|---|---|
| Hattie et al. (1996) | multiple levels | 51 studies | not cited here | in context, same domain as the content |
| Dignath & Büttner (2008) | primary, secondary | 49 + 35 studies, 357 effect sizes | 0.69 | researchers > teachers; math > reading and writing |
| Donker et al. (2014) | primary, secondary | 58 studies | not cited here | teaching metacognitive knowledge helps in every domain |
| Theobald (2021) | university | 32 studies, 4,106 participants, 182 effect sizes | g = 0.36 | feedback, cooperative learning |

For Hattie et al. (1996) and Donker et al. (2014), this article uses only their conclusions about moderators, not their overall effect sizes.

Theobald (2021) broke the effect down by outcome: metacognitive strategies 0.39, motivation 0.38, achievement 0.37, resource management 0.34, cognitive strategies 0.25. By the strategy being taught, effects ranged from 0.23 (organization, rehearsal) to 0.55 (planning, goal setting). Hattie et al. (1996) drew a practical conclusion: except for simple mnemonics, study skills training should be embedded in context and use tasks from the same domain as the content to be learned.

![Mean effect sizes reported in six meta-analyses](/vault-assets/bv-12-educational-psychology-1-en-c7b22a2b.webp)

**Figure 4.** Mean effect sizes reported in six meta-analyses; each bar is a number taken directly from one source (Dignath & Büttner, 2008; Ponce et al., 2022, 2023; Schroeder et al., 2018; Theobald, 2021; Yang et al., 2021).

<div class="callout callout-warning">
<p class="callout-title">Don't read Figure 4 as a ranking</p>

These meta-analyses differ in population, comparison group, outcome test, and how effect sizes were computed. A 0.69 bar standing taller than a 0.36 bar does not prove that SRL training in school is twice as effective as at university.

</div>

### 6.3. Having a strategy vs. using it at the right time

The correlations are small, yet interventions show moderate effects. One explanation: self-report scales measure whether learners **have** strategies, while interventions act on whether they **use** them at the right time and for the right task, which is exactly what Zimmerman (2002) stresses. Two methodological cautions apply. Effect sizes from different designs can't be compared directly. And effects shrink when programs move from researchers to regular teachers (Dignath & Büttner, 2008), a familiar scale-up problem when generalizing from trials to practice (→ [Causal inference](/en/blog/causal-inference/)).

### 6.4. Effort management and mindset

Effort regulation correlates moderately with university GPA (Richardson et al., 2012). The strategy of "attributing success to effort and using self-talk" is often linked to growth mindset, but the evidence is more modest than the idea's popularity. Sisk et al.'s (2018) two meta-analyses, one on correlations (k = 273, N = 365,915) and one on interventions (k = 43, N = 57,155), both found weak overall effects, though students from low socioeconomic backgrounds or at academic risk may benefit. Yeager et al. (2019) tested an online intervention of less than an hour in a nationally representative sample of U.S. students. It improved grades among lower-achieving students and increased enrollment in advanced math across the whole sample. The effect on grades, however, held only in schools where peer norms supported the intervention's message.

## 7. SRL in the age of generative AI

Training SRL for computer-based learning is nothing new. Azevedo and Cromley (2004) randomly assigned 131 college students and found that 30 minutes of SRL training produced greater shifts in mental models when learning with hypermedia than in the control group. The new question runs the other way: when the machine can do so much of the work, do learners still self-regulate?

Fan et al. (2025) ran a randomized experiment with 117 college students writing essays, split into four support conditions: ChatGPT, a human expert, a writing analytics tool, and no tool. The groups didn't differ in intrinsic motivation, but they did differ in the frequency and sequence of SRL processes. The ChatGPT group improved essay scores the most, yet showed no difference in knowledge gained or transfer. The authors warn of "metacognitive laziness."

Bastani et al. (2025) ran an experiment with nearly 1,000 high school math students. Using GPT-4 during practice raised practice scores by 48% with GPT Base and by 127% with GPT Tutor, which had pedagogical guardrails. Once the tool was taken away, students who had used GPT Base did 17% worse than students who never had access. GPT Tutor's guardrails removed most of that harm.

Viewed through Zimmerman's cycle, AI without guardrails takes over the Performance phase: learners don't observe how they solve a problem, because the machine has already solved it. It also blurs the Self-reflection phase, since work that looks good thanks to the tool makes it hard to know what you actually know. A tutor with guardrails keeps both phases intact by making the learner do the core work (→ [AI in education](/en/blog/artificial-intelligence-in-education/)).

## 8. The constructivist foundation: why the learner sits at the center

The SRL framework rests on one premise: learners build knowledge themselves rather than receiving it passively. Moshman (1982) distinguished three readings of "constructivism." Exogenous constructivism stems from a mechanistic metaphor and stresses reconstructing structures that already exist in the environment. Endogenous constructivism stems from an organismic metaphor and stresses coordinating the person's existing structures. Dialectical constructivism stems from a contextualist metaphor and stresses new structures that emerge from interaction between person and environment. The three can be placed alongside information-processing theory, Piaget, and Vygotsky, although Moshman himself proposed a metatheory that integrates all three, drawing mainly on Piaget's ideas. Vygotsky (1978) is the classic source for the view that higher mental functions develop through social interaction. Wittrock (1974) proposed a generative model of learning with understanding, the theoretical root of the elaboration strategies in Section 5.5.

There is also a counterargument. Kirschner et al. (2006) argue that minimally guided instruction is less effective, and that the advantage of guidance fades only once learners have high prior knowledge. Constructivism is a theory of **how people learn**; it doesn't automatically become a method of **teaching** with little guidance. SRL also has to be taught explicitly (→ [Major schools of educational theory](/en/blog/the-major-schools-of-educational-theory/)).

## 9. Practical implications

The three-group framework still works well if each strategy carries an evidence label, as in Table 2, and spaced and interleaved practice are added. If you're a learner, you can use a checklist built on Zimmerman's three phases:

1. **Forethought**: set a specific goal ("solve 5 type-X problems without looking at the solutions" instead of "review chapter 4") and schedule spaced reviews from the start of the term (Theobald, 2021; Cepeda et al., 2006).
2. **Performance**: replace part of your rereading time with self-testing plus feedback (Dunlosky et al., 2013; Yang et al., 2021); make your own outline or concept map (Ponce et al., 2023; Schroeder et al., 2018).
3. **Self-reflection**: write down a predicted score before each test, then compare it with the real score to see how far off your monitoring signal is (Roediger & Karpicke, 2006; Bjork et al., 2013).

Step 3 only takes a small spreadsheet. The code below uses simulated data from six tests, three weeks of rereading and three weeks of self-testing, to compute calibration bias.

```python
import pandas as pd

# Simulated data: predicted score before each test and actual score (10-point scale)
log = pd.DataFrame({
    "week":      [1, 2, 3, 4, 5, 6],
    "method":    ["rereading", "rereading", "rereading", "self-testing", "self-testing", "self-testing"],
    "predicted": [8.5, 8.0, 8.5, 7.0, 7.5, 7.5],
    "actual":    [6.0, 6.5, 6.0, 7.0, 7.0, 8.0],
})
log["bias"] = log["predicted"] - log["actual"]    # > 0: overconfident
summary = log.groupby("method").agg(
    mean_bias=("bias", "mean"),                            # mean bias
    abs_error=("bias", lambda s: s.abs().mean()),          # calibration error
    mean_score=("actual", "mean"),
).round(2)
print(summary)
```

With this simulated data, the three rereading weeks show a mean bias of 2.17 points (predictions higher than actual scores), while the three self-testing weeks show a bias of 0.00 and an absolute error of 0.33. These numbers illustrate the calculation; they are not evidence. The useful move is to log your own real data for a few weeks and see whether the bias shrinks.

If you're a teacher: teach strategies inside the subject rather than in a stand-alone "study skills" course (Hattie et al., 1996); teach explicitly which strategy to use when and why (Donker et al., 2014); and expect the effect to shrink when the program is rolled out at scale (Dignath & Büttner, 2008).

This article has limits. Most of the research comes from North America and Europe, and studies from Vietnam have rarely been synthesized. Many results rely on short-term memory tests, and SRL data are mostly self-report. This is a selective narrative review, not a systematic review.

## 10. Bottom line

The three-group framework and Zimmerman's cycle are functional maps, not rankings. If you change only one habit this week, swap part of your rereading time for self-testing with feedback, and write your predicted score next to your actual one. The first uses the strategy with the strongest evidence; the second repairs the weakest link, monitoring. And for any AI tool you study with, the question worth asking is how much you can still do on your own once you switch it off.

## References

Adesope, O. O., Trevisan, D. A., & Sundararajan, N. (2017). Rethinking the use of tests: A meta-analysis of practice testing. *Review of Educational Research, 87*(3), 659–701. https://doi.org/10.3102/0034654316689306

Azevedo, R., & Cromley, J. G. (2004). Does training on self-regulated learning facilitate students' learning with hypermedia? *Journal of Educational Psychology, 96*(3), 523–535. https://doi.org/10.1037/0022-0663.96.3.523

Bandura, A. (1977). Self-efficacy: Toward a unifying theory of behavioral change. *Psychological Review, 84*(2), 191–215. https://doi.org/10.1037/0033-295X.84.2.191

Bastani, H., Bastani, O., Sungu, A., Ge, H., Kabakcı, Ö., & Mariman, R. (2025). Generative AI without guardrails can harm learning: Evidence from high school mathematics. *Proceedings of the National Academy of Sciences, 122*(26), Article e2422633122. https://doi.org/10.1073/pnas.2422633122

Bjork, R. A., Dunlosky, J., & Kornell, N. (2013). Self-regulated learning: Beliefs, techniques, and illusions. *Annual Review of Psychology, 64*, 417–444. https://doi.org/10.1146/annurev-psych-113011-143823

Cepeda, N. J., Pashler, H., Vul, E., Wixted, J. T., & Rohrer, D. (2006). Distributed practice in verbal recall tasks: A review and quantitative synthesis. *Psychological Bulletin, 132*(3), 354–380. https://doi.org/10.1037/0033-2909.132.3.354

Credé, M., & Phillips, L. A. (2011). A meta-analytic review of the Motivated Strategies for Learning Questionnaire. *Learning and Individual Differences, 21*(4), 337–346. https://doi.org/10.1016/j.lindif.2011.03.002

Dent, A. L., & Koenka, A. C. (2016). The relation between self-regulated learning and academic achievement across childhood and adolescence: A meta-analysis. *Educational Psychology Review, 28*(3), 425–474. https://doi.org/10.1007/s10648-015-9320-8

Dignath, C., & Büttner, G. (2008). Components of fostering self-regulated learning among students. A meta-analysis on intervention studies at primary and secondary school level. *Metacognition and Learning, 3*(3), 231–264. https://doi.org/10.1007/s11409-008-9029-x

Donker, A. S., de Boer, H., Kostons, D., Dignath van Ewijk, C. C., & van der Werf, M. P. C. (2014). Effectiveness of learning strategy instruction on academic performance: A meta-analysis. *Educational Research Review, 11*, 1–26. https://doi.org/10.1016/j.edurev.2013.11.002

Dunlosky, J., Rawson, K. A., Marsh, E. J., Nathan, M. J., & Willingham, D. T. (2013). Improving students' learning with effective learning techniques: Promising directions from cognitive and educational psychology. *Psychological Science in the Public Interest, 14*(1), 4–58. https://doi.org/10.1177/1529100612453266

Fan, Y., Tang, L., Le, H., Shen, K., Tan, S., Zhao, Y., Shen, Y., Li, X., & Gašević, D. (2025). Beware of metacognitive laziness: Effects of generative artificial intelligence on learning motivation, processes, and performance. *British Journal of Educational Technology, 56*(2), 489–530. https://doi.org/10.1111/bjet.13544

Fiorella, L., & Mayer, R. E. (2016). Eight ways to promote generative learning. *Educational Psychology Review, 28*(4), 717–741. https://doi.org/10.1007/s10648-015-9348-9

Flavell, J. H. (1979). Metacognition and cognitive monitoring: A new area of cognitive–developmental inquiry. *American Psychologist, 34*(10), 906–911. https://doi.org/10.1037/0003-066X.34.10.906

Hattie, J., Biggs, J., & Purdie, N. (1996). Effects of learning skills interventions on student learning: A meta-analysis. *Review of Educational Research, 66*(2), 99–136. https://doi.org/10.3102/00346543066002099

Karpicke, J. D., Butler, A. C., & Roediger, H. L., III. (2009). Metacognitive strategies in student learning: Do students practise retrieval when they study on their own? *Memory, 17*(4), 471–479. https://doi.org/10.1080/09658210802647009

Kirschner, P. A., Sweller, J., & Clark, R. E. (2006). Why minimal guidance during instruction does not work: An analysis of the failure of constructivist, discovery, problem-based, experiential, and inquiry-based teaching. *Educational Psychologist, 41*(2), 75–86. https://doi.org/10.1207/s15326985ep4102_1

McKeachie, W. J., Pintrich, P. R., Lin, Y.-G., & Smith, D. A. F. (1986). *Teaching and learning in the college classroom: A review of the research literature*. National Center for Research to Improve Postsecondary Teaching and Learning, University of Michigan. ERIC ED314999. https://eric.ed.gov/?id=ED314999

Miyatsu, T., Nguyen, K., & McDaniel, M. A. (2018). Five popular study strategies: Their pitfalls and optimal implementations. *Perspectives on Psychological Science, 13*(3), 390–407. https://doi.org/10.1177/1745691617710510

Moshman, D. (1982). Exogenous, endogenous, and dialectical constructivism. *Developmental Review, 2*(4), 371–384. https://doi.org/10.1016/0273-2297(82)90019-3

Nelson, T. O., & Narens, L. (1990). Metamemory: A theoretical framework and new findings. *Psychology of Learning and Motivation, 26*, 125–173. https://doi.org/10.1016/S0079-7421(08)60053-5

Panadero, E. (2017). A review of self-regulated learning: Six models and four directions for research. *Frontiers in Psychology, 8*, Article 422. https://doi.org/10.3389/fpsyg.2017.00422

Pintrich, P. R. (2004). A conceptual framework for assessing motivation and self-regulated learning in college students. *Educational Psychology Review, 16*(4), 385–407. https://doi.org/10.1007/s10648-004-0006-x

Pintrich, P. R., Smith, D. A. F., Garcia, T., & McKeachie, W. J. (1993). Reliability and predictive validity of the Motivated Strategies for Learning Questionnaire (MSLQ). *Educational and Psychological Measurement, 53*(3), 801–813. https://doi.org/10.1177/0013164493053003024

Ponce, H. R., Mayer, R. E., & Méndez, E. E. (2022). Effects of learner-generated highlighting and instructor-provided highlighting on learning from text: A meta-analysis. *Educational Psychology Review, 34*(2), 989–1024. https://doi.org/10.1007/s10648-021-09654-1

Ponce, H. R., Mayer, R. E., & Méndez, E. E. (2023). Effects of learner-generated outlining and instructor-provided outlining on learning from text: A meta-analysis. *Educational Research Review, 39*, Article 100538. https://doi.org/10.1016/j.edurev.2023.100538

Richardson, M., Abraham, C., & Bond, R. (2012). Psychological correlates of university students' academic performance: A systematic review and meta-analysis. *Psychological Bulletin, 138*(2), 353–387. https://doi.org/10.1037/a0026838

Roediger, H. L., III, & Karpicke, J. D. (2006). Test-enhanced learning: Taking memory tests improves long-term retention. *Psychological Science, 17*(3), 249–255. https://doi.org/10.1111/j.1467-9280.2006.01693.x

Rowland, C. A. (2014). The effect of testing versus restudy on retention: A meta-analytic review of the testing effect. *Psychological Bulletin, 140*(6), 1432–1463. https://doi.org/10.1037/a0037559

Schraw, G., & Dennison, R. S. (1994). Assessing metacognitive awareness. *Contemporary Educational Psychology, 19*(4), 460–475. https://doi.org/10.1006/ceps.1994.1033

Schroeder, N. L., Nesbit, J. C., Anguiano, C. J., & Adesope, O. O. (2018). Studying and constructing concept maps: A meta-analysis. *Educational Psychology Review, 30*(2), 431–455. https://doi.org/10.1007/s10648-017-9403-9

Sisk, V. F., Burgoyne, A. P., Sun, J., Butler, J. L., & Macnamara, B. N. (2018). To what extent and under which circumstances are growth mind-sets important to academic achievement? Two meta-analyses. *Psychological Science, 29*(4), 549–571. https://doi.org/10.1177/0956797617739704

Theobald, M. (2021). Self-regulated learning training programs enhance university students' academic performance, self-regulated learning strategies, and motivation: A meta-analysis. *Contemporary Educational Psychology, 66*, Article 101976. https://doi.org/10.1016/j.cedpsych.2021.101976

Vygotsky, L. S. (1978). *Mind in society: The development of higher psychological processes* (M. Cole, V. John-Steiner, S. Scribner, & E. Souberman, Eds.). Harvard University Press.

Wittrock, M. C. (1974). Learning as a generative process. *Educational Psychologist, 11*(2), 87–95. https://doi.org/10.1080/00461527409529129

Yang, C., Luo, L., Vadillo, M. A., Yu, R., & Shanks, D. R. (2021). Testing (quizzing) boosts classroom learning: A systematic and meta-analytic review. *Psychological Bulletin, 147*(4), 399–435. https://doi.org/10.1037/bul0000309

Yeager, D. S., Hanselman, P., Walton, G. M., Murray, J. S., Crosnoe, R., Muller, C., Tipton, E., Schneider, B., Hulleman, C. S., Hinojosa, C. P., Paunesku, D., Romero, C., Flint, K., Roberts, A., Trott, J., Iachan, R., Buontempo, J., Yang, S. M., Carvalho, C. M., . . . Dweck, C. S. (2019). A national experiment reveals where a growth mindset improves achievement. *Nature, 573*(7774), 364–369. https://doi.org/10.1038/s41586-019-1466-y

Zimmerman, B. J. (1990). Self-regulated learning and academic achievement: An overview. *Educational Psychologist, 25*(1), 3–17. https://doi.org/10.1207/s15326985ep2501_2

Zimmerman, B. J. (2002). Becoming a self-regulated learner: An overview. *Theory Into Practice, 41*(2), 64–70. https://doi.org/10.1207/s15430421tip4102_2
