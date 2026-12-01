---
title: >-
  Why Projects Run Late: The Planning Fallacy, the Critical Path, and
  Evidence-Based Estimates
type: article
tags:
  - article
  - business
  - project-management
  - planning-fallacy
  - risk-management
section: Business
folder: Business / B - Project Management
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Kinh doanh/BV - 03 - Project Planning -
  Putting It All Together (EN).md
url: /en/blog/project-planning-putting-it-all-together/
topic: business
updated: '2026-11-30'
date: '2026-11-30'
status: draft
order: 3
lang: en
translationUrl: /blog/project-planning-putting-it-all-together/
translationTitle: >-
  Vì sao dự án trễ hạn: planning fallacy, đường găng và cách ước lượng có bằng
  chứng
description: >-
  What the planning fallacy is, why projects run late and over budget, how
  reference class forecasting helps, and how to compute a CPM critical path in
  Python.
isIndex: false
---
The planning fallacy is the tendency to believe your own task will finish on schedule even though you know most similar tasks in the past ran late (Buehler et al., 1994). In the classic experiment, students writing a thesis predicted about 34 days on average and actually took about 55; on real projects, 86% of 258 transportation infrastructure projects went over budget, by 28% on average (Flyvbjerg et al., 2002). The best-supported fix is to take the outside view, which means placing your project inside the distribution of outcomes for similar projects; the critical path tells you which tasks will delay the whole project if they slip, but it cannot repair an estimate that is already biased. This third review in the *Evidence-Based Project Management* series is written for new project managers, people studying for the CAPM or PMP, and developers who keep getting asked "how long will this take?". The Python code in the article lets you compute a critical path yourself.

<div class="callout callout-note">
<p class="callout-title">Quick summary</p>

- Time and cost estimates are biased **systematically** toward optimism; even the worst case people imagine for themselves is not bad enough.
- The causes include the inside view, memories that understate how long past tasks took, and, on large projects competing for approval, deliberate understatement (strategic misrepresentation).
- Evidence-based fixes: a reference class, real logs instead of memory, and listing subtasks. Size buffers and reserves from data, not from a fixed percentage.
- The critical path is the **longest** path through the task network; float = LS − ES. A deterministic schedule is still optimistic at merge points.
- The probability–impact matrix is fine for screening and communication, not for allocating a budget.

</div>

## 1. What the planning fallacy is and where the idea came from

### 1.1. The original definition: beliefs about completion time

Buehler, Griffin, and Ross (1994) describe the planning fallacy as the tendency to hold an optimistic belief that your own project will go as planned, while knowing that most similar projects have run late. The definition puts two beliefs inside the same person. People **know** about the past, but they do not **apply** that knowledge to the prediction in front of them. The original definition is about completion time, not about cost or risk.

The broader scope came later. As Flyvbjerg (2006) summarizes it, Lovallo and Kahneman (2003) used the name planning fallacy for the tendency to underestimate the costs, completion times, and risks of planned actions while overestimating their benefits. The "time, cost, and risk" version that many project management texts use today is this extended one.

### 1.2. Three milestones of the same work

Daniel Kahneman and Amos Tversky were psychologists; their work belongs to the psychology of judgment and decision-making, and was only later filed under behavioral economics. The original idea was published in three steps:

- **1977**: the technical report *Intuitive prediction: Biases and corrective procedures* from Decision Research, funded by DARPA (Kahneman & Tversky, 1977).
- **1979**: the version printed in *TIMS Studies in Management Science*, volume 12. This is the version Buehler et al. (1994) cite when they attach the term planning fallacy to the two authors. This article does not cite the 1979 version directly; its ideas are quoted here through Flyvbjerg (2006).
- **1982**: a reprint as a chapter in the book *Judgment under uncertainty: Heuristics and biases* (Kahneman & Tversky, 1982).

So saying the concept dates from 1977 is correct if you mean the year of the technical report; in the academic literature, the version usually cited is the 1979 one or the 1982 book chapter.

### 1.3. A fix was there from the start

The report's title has two halves: biases and corrective procedures. According to Flyvbjerg (2006), Kahneman and Tversky argued that neglecting or ignoring distributional information is perhaps the biggest source of error in forecasting, and that analysts should frame the problem so that all available distributional information can be used. Their corrective procedure starts by choosing a reference class of similar cases, then pulls the intuitive estimate toward the class average and widens the confidence interval to match the spread of that class (Kahneman & Tversky, 1979, as cited in Flyvbjerg, 2006).

In the same passage Flyvbjerg quotes, the two authors note that knowing a cognitive illusion exists does not by itself make perception more accurate. For people who run projects, that has a direct consequence. A reminder like "be realistically optimistic" touches the right problem, but it is not a procedure. You need a concrete step that forces the estimator to look at data from outside the project.

### 1.4. Inside view and outside view

Kahneman and Lovallo (1993) named two ways of forecasting. The **inside view** relies on the project's own plan and scenario: the steps, the resources, the obstacles you can see coming. The **outside view** sets those details aside and asks: how did projects of the same kind turn out? According to the two authors, overly optimistic forecasts come from the inside view, because it anchors the prediction on the plan and the scenario.

<div class="callout callout-note">
<p class="callout-title">Terms</p>

- **Planning fallacy**: believing your own task will finish on time even though you know similar tasks usually run late (Buehler et al., 1994).
- **Optimism bias / unrealistic optimism**: believing you are less likely than others to experience bad events and more likely to experience good ones (Weinstein, 1980).
- **Inside view / outside view**: forecasting from the project's own scenario / from the results of similar projects (Kahneman & Lovallo, 1993).
- **Strategic misrepresentation**: deliberately presenting low costs and high benefits so a project gets approved (Flyvbjerg et al., 2002).
- **Reference class**: a set of completed projects similar enough to the one under consideration to compare against (Flyvbjerg, 2006).

</div>

## 2. The experimental evidence: how people misestimate, and why

### 2.1. The five studies of Buehler, Griffin, and Ross (1994)

The most cited research on the planning fallacy consists of five experiments testing three hypotheses: people underestimate completion times; they focus on future scenarios rather than on the past; and they explain past delays in ways that make the past seem irrelevant.

**Study 1** surveyed 37 senior psychology students at the University of Waterloo who were writing their honors theses. Each gave three predictions: a "best guess," a scenario where everything goes smoothly, and a scenario where everything goes as badly as possible. Among the 33 who submitted, the average prediction was 33.9 days and the actual time was 55.5 days; only 29.7% finished by their own predicted date. The smooth scenario averaged 27.4 days (10.8% made it). The worst-case scenario averaged 48.6 days, **still earlier than reality**, and only 48.7% finished by that date (Figure 1).

![bv-03-project-planning-putting-it-all-toget-1-en](/vault-assets/bv-03-project-planning-putting-it-all-toget-1-en-bffbe50e.webp)
*Figure 1. Predicted and actual thesis completion times in Study 1. Data: Buehler et al. (1994); the actual value is based on the 33 students who submitted.*

Even the "worst case" a person comes up with is built from the inside, out of their own plan. That is why it is not bad enough.

**Studies 2 and 3** reproduced the bias across many kinds of academic and non-academic tasks. When asked to think aloud while making predictions, participants talked mostly about future plans and rarely mentioned past experience. When asked about earlier delays, they attributed them to external, temporary, and specific causes, along the lines of "I was sick that week," so they did not see the past as saying anything about this time.

**Study 4** (123 students, a computer assignment with a one- or two-week deadline) tested an intervention. The group asked to **connect** past experience to the current prediction lost the optimistic bias: 60.0% finished by their predicted date, compared with 38.1% and 29.3% in the other two groups. Merely recalling the past without connecting it was not enough. One detail is often overlooked: this group's predictions were **less biased but not more accurate**, meaning their absolute error was no different from the other groups'.

**Study 5** compared actors with observers. Observers predicted that someone else's task would finish later than the actors themselves predicted, and they used past information more. But the absolute error of the two sides did not differ significantly: 1.8 days for actors, 2.7 days for observers, p > .10. Actors lean optimistic, outsiders lean pessimistic, and neither side is automatically more accurate.

### 2.2. Later reviews: two mechanisms and a statistical illusion

Halkjelsvik and Jørgensen (2012) reviewed research on predictions of task performance time, from folding origami to software development. Three of their findings are worth remembering. First, in the engineering and management literature, underestimation is reported more often than overestimation; in the psychology literature, that is not the case. Second, the familiar claim that "small tasks get overestimated and large tasks get underestimated" may be partly a statistical illusion caused by random error. Third, many studies do not separate predictions of **performance time** (for example, hours of work) from predictions of **completion time** (for example, a delivery date). In project management, that pair corresponds to effort estimation and time estimation.

Roy, Christenfeld, and McKenzie (2005) offer a different explanation that may hold alongside that of Buehler et al. In their view, people **do** rely on memory when predicting, but their memory of how long past tasks took is also systematically too short. The practical consequence is concrete: replace memory with recorded data such as timesheets, commit logs, or ticket history.

### 2.3. How optimism bias differs from the planning fallacy

Weinstein (1980) asked 258 students to estimate their own chances of experiencing 42 life events compared with their classmates. On average, they rated their own chances above average for positive events and below average for negative events. Weinstein called this unrealistic optimism.

The two concepts are related but not the same. Optimism bias is a bias about the **likelihood** of events; the planning fallacy is a bias about the **completion time** of your own work. Buehler et al. (1994) deliberately did not explain the planning fallacy through individual differences in optimistic personality, looking instead for cognitive processes everyone shares. Saying the planning fallacy happens "because of optimism bias" lumps them together too quickly.

### 2.4. What this means for "just ask the person doing the work"

The usual advice is to let the person assigned to a task estimate it, because they understand it best. In terms of **information**, that is right: the person doing the work knows the steps, the tools, and the hard parts. But Study 5 shows they are also the most optimistic about their own work. An approach that fits the evidence better combines three sources: the person doing the work lists the steps; past data supplies the durations; and an outsider estimates in parallel for comparison.

## 3. Outside the lab: cost overruns on real projects

### 3.1. 258 transportation infrastructure projects

The most cited evidence from real projects is the study by Flyvbjerg, Holm, and Buhl (2002) of 258 transportation infrastructure projects worth a combined 90 billion USD, spanning many project types, regions, and historical periods. Estimated costs were taken **at the time of the decision to build**, and actual costs at completion. The results:

- The probability that actual cost exceeds the estimate is 86%, meaning almost 9 in 10 projects went over.
- Actual costs were on average 28% higher than estimated (standard deviation 39).
- By project type: rail 44.7%, bridges and tunnels 33.8%, roads 20.4%; the differences between types are statistically significant.
- Underestimation has not decreased over time: across 111 projects with data on the year of the decision to build, the error today is about the same size as 10, 30, and 70 years ago.

The last line is the one that deserves thought. If the error were only a matter of inexperience, the industry should have learned something in 70 years. The authors conclude that the error cannot be explained by random error and is best explained by **strategic misrepresentation**: project promoters deliberately present low costs so the project gets approved.

### 3.2. Bias or lying: an unresolved debate

Love and Ahiaga-Dagbui (2018) criticize that method and conclusion. In their view, framing the problem as "error or lie" is a false dichotomy that does not match how large infrastructure is procured, and early-stage cost estimating should rest on evidence-based research. Flyvbjerg and 13 co-authors (2018) responded with five points: define and measure cost overrun consistently, without mixing different baselines; collect enough valid data; recognize that the distribution of cost overruns is fat-tailed; treat behavioral bias as the root cause rather than scope changes or complexity; and debias with reference class forecasting.

This article does not take sides. The practical point for a project manager is that **the baseline determines the "percent over budget" figure**. Take a hypothetical project: against the estimate made when seeking approval, it might be 40% over; against a budget that was re-baselined after the contract was signed, it might be only 5% over. When you read a cost overrun report, the first question is: compared with which baseline?

### 3.3. Software and digital products

Flyvbjerg's data come from infrastructure projects and do not transfer directly to office or software projects. But the review by Halkjelsvik and Jørgensen (2012) shows that in the engineering and management literature, including software effort estimation, underestimation is more common than overestimation. As discussed in [article 01](/en/blog/foundations-of-project-management/), PMI's "x% of projects run late" figures are self-reported survey numbers; data measured on real projects, like Flyvbjerg's, carry more weight as evidence.

**Table 1.** Three explanations for optimistic estimates

| Explanation | Mechanism | Main evidence | Strongest when | Matching fix |
| --- | --- | --- | --- | --- |
| Inside view, planning fallacy | Relying on the project's scenario, blaming past delays on outside causes | Buehler et al. (1994); Kahneman & Lovallo (1993) | Individual work, small teams | Connect to the past, outside view |
| Biased memory | Remembering past durations as shorter than they were | Roy et al. (2005) | Repeated work with no log | Use logs, timesheets |
| Strategic misrepresentation | Deliberately understating to win approval | Flyvbjerg et al. (2002) | Large projects competing for budget | Independent review, reference class forecasting |

## 4. Evidence-based fixes and where buffers and reserves fit

### 4.1. The outside view and reference class forecasting

Flyvbjerg (2006, 2008) turned the outside view into a three-step procedure called reference class forecasting:

1. Choose a **reference class** of completed projects, broad enough to be statistically meaningful but narrow enough to be truly comparable.
2. Build a **probability distribution** of the outcome (for example, cost overrun) for that class, from reliable data on enough projects.
3. Place the project at hand in that distribution to find the most likely outcome and the contingency that matches the level of risk you are willing to accept.

A story Kahneman liked to tell, which Flyvbjerg (2006) retells from Lovallo and Kahneman (2003), shows the difference between the two views. A team writing a new high school curriculum in Israel estimated it would need 18 to 30 months. When asked how long similar teams had taken, the team's own expert recalled that about 40% of them never finished, and the rest took seven to ten years. The team carried on with its original plan and finished eight years later. Same person, two different questions, two answers years apart.

According to Flyvbjerg (2006), this method does not try to forecast each uncertain event that might hit the project; it places the project in the distribution of outcomes for its class. Because it does not ask forecasters to build scenarios or judge their own abilities, it sidesteps both optimism bias and strategic misrepresentation.

The 2006 paper gives figures from the first application, for the UK Department for Transport. For roads, the reference class contained 172 completed projects: 40% overran by at most 10%, and 80% overran by at most 32%. From this the authors derived an uplift to add to the budget: accepting a 50% risk of cost overrun, roads needed a 15% uplift; accepting only a 10% risk, they needed 45%. For rail, the corresponding figures were 40% and 68%. The Department for Transport typically accepts a 20% risk of cost overrun, which means using the 80th percentile (Flyvbjerg, 2006).

The first real-world application was the Edinburgh Tram Line 2. The project's business case put the base cost at 255 million pounds, plus 64 million pounds (25%) for contingency and optimism bias. Applying the Department's uplifts, the reviewers put the total cost at 400 million pounds at the 80th percentile and 357 million pounds at the 50th percentile, well above the business case figure (Flyvbjerg, 2006). The method was later used on larger projects, including the 15-billion-pound Crossrail (Flyvbjerg, 2008).

At a small scale, the principle is the same. A software team with a history of 30 shipped features can compute the ratio of actual time to original estimate for each feature, then use the median or the 80th percentile of that ratio to adjust new estimates. The more detailed quantitative side (three-point estimates, simulation) is covered in [article 06](/en/blog/capstone-applying-project-management-in-the-real-world/).

### 4.2. Unpacking: list the subtasks

Kruger and Evans (2004) showed that asking people to list the components of a task (unpacking) reduces the planning fallacy. Try a made-up example: "build a customer list" sounds like a one-day job. Break it into gathering sources, cleaning, deduplicating, and checking with the sales team, and you can see at once that it is four tasks, not one. That is why the work breakdown structure (WBS) feeds both estimation and CPM.

Do not treat breaking work down as a cure-all. Halkjelsvik and Jørgensen (2012) list task decomposition among many factors that affect predictions, alongside anchoring, group estimation, and question framing. Breaking work down keeps you from missing tasks, but the duration of each subtask can still be underestimated.

### 4.3. Real logs and an outside observer

Study 4 and Study 5 (Buehler et al., 1994) and Roy et al. (2005) suggest two habits. Before you commit to an estimate, ask "how long did the last similar task take, **according to the log**?", not according to memory. And have an outsider estimate in parallel, then treat the gap as a signal to discuss, not something to average away.

### 4.4. Task buffers, project buffers, and critical chain

A buffer is a block of contingency time. A task buffer sits after an individual task whose risk lies outside your control (waiting for approval, waiting for a supplier); a project buffer is a shared block placed at the end of the project. The idea of pooling contingency into a shared buffer comes from Critical Chain Project Management (CCPM), a method that originated in Goldratt's (1997) business novel *Critical chain*.

Two academic assessments of CCPM are worth reading before you adopt it. Raz, Barnes, and Dvir (2003) analyzed CCPM's principles (cutting duration estimates, sizing buffers, reporting task completion, measuring progress, setting priorities) and concluded that the method has many valuable ideas but is not a complete solution, and that organizations should be cautious about abandoning traditional techniques. Herroelen and Leus (2001) ran experiments on a standard set of benchmark problems and found that the 50% rule for buffer sizing can seriously overestimate the protection needed; frequently updating the baseline schedule and the critical chain gave the best interim estimates and the shortest project durations.

The practical takeaway: placing buffers in the right spots (at the end of the critical chain, before merge points, after tasks that depend on outside parties) makes sense; the **size** of a buffer should come from reference class data, not from gut feel or a fixed percentage.

### 4.5. Contingency reserve and management reserve

In project cost management terminology, the **contingency reserve** usually covers identified risks listed in the risk register, while the **management reserve** covers risks that have not been identified and is usually controlled by a higher level of management. Many organizations set these reserves at a fixed percentage of the budget. The studies reviewed in this article provide no empirical basis for a single percentage that would apply to every type of project.

The logic of reference class forecasting suggests another way: the reserve should come from the cost overrun distribution of the reference class and the level of risk you are willing to accept. The figures in section 4.1 show how large the difference can be: at the same 50% acceptable risk, roads need a 15% uplift and rail needs 40% (Flyvbjerg, 2006). Those are infrastructure numbers; what you should take back to your own project is the method, not the figures.

**Table 2.** Familiar advice and a better-supported version

| Familiar advice | What the evidence says | Better version |
| --- | --- | --- |
| Ask the person assigned to the task | The person doing the work understands it best but is also the most optimistic (Buehler et al., 1994) | The person doing the work lists the steps; logs supply durations; an outsider estimates in parallel |
| Break it into subtasks | Unpacking reduces the planning fallacy (Kruger & Evans, 2004) | Break it down, then still check against past data |
| Add a buffer | The 50% rule can overestimate (Herroelen & Leus, 2001) | Place it in the right spot, size it from data, update it often |
| Set reserves at a fixed percentage | The amount needed varies widely by project type (Flyvbjerg, 2006) | Take it from the reference class distribution |
| Consult historical data when budgeting | That is the outside view (Kahneman & Lovallo, 1993) | Use it for time too, not just cost |
| "Be realistically optimistic" | Knowing about a bias does not correct it (Kahneman & Tversky, 1979, as cited in Flyvbjerg, 2006) | Replace it with concrete steps: reference class, logs, independent review |

## 5. Worked example: the critical path for a 10-task house

### 5.1. Where CPM came from

The Critical Path Method (CPM) was presented by Kelley and Walker (1959) at the Eastern Joint IRE-AIEE-ACM Computer Conference in December 1959; Kelley (1961) published its mathematical basis two years later. PERT, a technique that uses three estimates for each task, appeared at the same time; that part is left for [article 06](/en/blog/capstone-applying-project-management-in-the-real-world/).

### 5.2. Data and calculation

The example uses ten tasks for building a small house, and every dependency is finish-to-start (the next task can start only after the previous one finishes):

| Task | Duration (days) | Predecessors |
| --- | --- | --- |
| A Excavation | 1 | – |
| B Foundation | 3 | A |
| C Framing | 15 | B |
| D Roof | 3 | C |
| E Plumbing | 4 | C |
| F HVAC (heating, ventilation, air conditioning) | 3 | C |
| G Electrical | 3 | C |
| H Insulation | 2 | D, E, F, G |
| I Drywall + Paint | 15 | H |
| J Flooring | 7 | I |

The **forward pass** computes the early start (ES) and early finish (EF) for **every** task, in order from start to finish:

$$ES_j = \max_{i \in \text{pred}(j)} EF_i, \qquad EF_j = ES_j + d_j$$

The **backward pass** works back from the project's finish date to compute the late start (LS) and late finish (LF):

$$LF_i = \min_{j \in \text{succ}(i)} LS_j, \qquad LS_i = LF_i - d_i$$

**Total float** is $LS - ES$: the number of days a task can slip without delaying the whole project. The critical path consists of the tasks with zero float, and it is the **longest** path through the network.

```python
import pandas as pd

# Ten house-building tasks; every dependency is finish-to-start
tasks = pd.DataFrame({
    "id":   list("ABCDEFGHIJ"),
    "name": ["Excavation", "Foundation", "Framing", "Roof", "Plumbing",
             "HVAC", "Electrical", "Insulation", "Drywall + Paint", "Flooring"],
    "dur":  [1, 3, 15, 3, 4, 3, 3, 2, 15, 7],
    "pred": ["", "A", "B", "C", "C", "C", "C", "D,E,F,G", "H", "I"],
})

def cpm(df):
    df = df.copy()
    pred = {r.id: [p for p in r.pred.split(",") if p] for r in df.itertuples()}
    dur = dict(zip(df.id, df.dur))
    order = list(df.id)                      # table is already in topological order
    ES, EF = {}, {}
    for t in order:                          # forward pass
        ES[t] = max((EF[p] for p in pred[t]), default=0)
        EF[t] = ES[t] + dur[t]
    end = max(EF.values())
    succ = {t: [s for s in order if t in pred[s]] for t in order}
    LS, LF = {}, {}
    for t in reversed(order):                # backward pass
        LF[t] = min((LS[s] for s in succ[t]), default=end)
        LS[t] = LF[t] - dur[t]
    df["ES"], df["EF"] = df.id.map(ES), df.id.map(EF)
    df["LS"], df["LF"] = df.id.map(LS), df.id.map(LF)
    df["float"] = df.LS - df.ES
    return df, end

result, total = cpm(tasks)
print(result[["id", "name", "dur", "ES", "EF", "LS", "LF", "float"]].to_string(index=False))
print("Project duration:", total, "days")
print("Critical path:", "-".join(result.loc[result["float"] == 0, "id"]))
```

Output:

| Task | Duration | ES | EF | LS | LF | Float |
| --- | --- | --- | --- | --- | --- | --- |
| A Excavation | 1 | 0 | 1 | 0 | 1 | 0 |
| B Foundation | 3 | 1 | 4 | 1 | 4 | 0 |
| C Framing | 15 | 4 | 19 | 4 | 19 | 0 |
| D Roof | 3 | 19 | 22 | 20 | 23 | 1 |
| E Plumbing | 4 | 19 | 23 | 19 | 23 | 0 |
| F HVAC | 3 | 19 | 22 | 20 | 23 | 1 |
| G Electrical | 3 | 19 | 22 | 20 | 23 | 1 |
| H Insulation | 2 | 23 | 25 | 23 | 25 | 0 |
| I Drywall + Paint | 15 | 25 | 40 | 25 | 40 | 0 |
| J Flooring | 7 | 40 | 47 | 40 | 47 | 0 |

The critical path is A-B-C-E-H-I-J, totaling 1 + 3 + 15 + 4 + 2 + 15 + 7 = **47 days**. D, F, and G each have 1 day of float, because H has to wait for E (4 days) to finish.

```mermaid
flowchart TB
  A["A Excavation · 1 day<br/>ES 0 · EF 1"] --> B["B Foundation · 3<br/>ES 1 · EF 4"]
  B --> C["C Framing · 15<br/>ES 4 · EF 19"]
  C --> D["D Roof · 3<br/>float 1"]
  C --> E["E Plumbing · 4<br/>critical"]
  C --> FG["F HVAC · 3 and G Electrical · 3<br/>float 1 each"]
  D --> H["H Insulation · 2<br/>ES 23 · EF 25"]
  E --> H
  FG --> H
  H --> I["I Drywall + Paint · 15<br/>ES 25 · EF 40"]
  I --> J["J Flooring · 7<br/>ES 40 · EF 47"]
```

![bv-03-project-planning-putting-it-all-toget-2-en](/vault-assets/bv-03-project-planning-putting-it-all-toget-2-en-8b8df6c5.webp)
*Figure 2. ES/EF schedule for the 10 tasks. Dark bars: critical path; light hatched bars: float for D, F, and G.*

### 5.3. Three common mistakes when building the network

**A "dangling" task with no successor.** If you forget to link D (Roof) to H (Insulation), D is no longer a predecessor of anything, so its LF equals the project finish date and its float jumps to 25 days: the software will report that the roof can go on during days 44–47, after the walls are painted and the floors are laid. The critical path and the 47-day total do not change, which makes this mistake very hard to spot. The check: every task except the last one must have at least one successor; a task with unusually large float often signals a missing dependency.

**Confusing "required" with "critical."** The critical path is a scheduling concept, not a scope concept. F and G are both required (a house cannot go without electricity), but they have 1 day of float. A "nice-to-have" task may sit off the critical path, but the reason is its position in the network, not its priority.

**Mistaking the backward pass for finding the shortest path.** The forward pass is not "adding up the durations on the critical path," since you do not know the critical path before you compute it; it computes ES and EF for every task. The backward pass computes LS and LF. The critical path is the **result** of the two passes, and it is the **longest** path.

### 5.4. What happens to the schedule when an estimate is off

Because C (Framing) is on the critical path, if it slips 20% (15 becomes 18 days), the project stretches from 47 to **50 days**. If F (HVAC) slips 2 days, F uses up its 1 day of float and the project is **1 day** late (48 days); at that point F replaces E as a critical task.

```python
for task, new in [("C", 18), ("F", 5)]:
    t2 = tasks.copy(); t2.loc[t2.id == task, "dur"] = new
    r2, n2 = cpm(t2)
    print(task, "->", new, "days: project", n2, "days; critical path",
          "-".join(r2.loc[r2["float"] == 0, "id"]))
# C -> 18 days: project 50 days; critical path A-B-C-E-H-I-J
# F -> 5 days: project 48 days; critical path A-B-C-F-H-I-J
```

There is one more source of optimism, built into the structure of the network itself. H is a **merge point**: it waits for D, E, F, and G. When task durations are random, H's start time is the maximum of several random variables, and the expected value of a maximum is larger than the maximum of the expected values. Fulkerson (1962) showed that replacing each random duration with its expected value gives only a lower bound on the expected project duration, which means it leans optimistic; Schonberger (1981) used a manual simulation to show that a deterministic critical path underestimates the likely project duration.

A small simulation (simulated data) illustrates the point: let E vary uniformly from 2 to 6 days (mean 4), and F and G vary uniformly from 1 to 5 days (mean 3).

```python
import random, statistics
random.seed(1)
N = 100_000
# Simulation: E ~ U(2, 6) days (mean 4), F and G ~ U(1, 5) days (mean 3)
wait_H = [max(random.uniform(2, 6), random.uniform(1, 5), random.uniform(1, 5))
          for _ in range(N)]
print("Deterministic schedule: H starts after", max(4, 3, 3), "days")
print("Simulated mean:", round(statistics.mean(wait_H), 2), "days")
print("Share of runs where H waits more than 4 days:", round(sum(x > 4 for x in wait_H) / N, 2))
# Deterministic schedule: H starts after 4 days
# Simulated mean: 4.46 days
# Share of runs where H waits more than 4 days: 0.72
```

Even if every individual estimate is "right on average," the deterministic schedule still promises 4 days, while the simulated mean is about 4.5 days and in about 72% of runs H waits longer than 4 days. The behavioral biases from section 2 and this structural optimism **add up**. The full quantitative treatment (PERT, Monte Carlo for the whole network) is in [article 06](/en/blog/capstone-applying-project-management-in-the-real-world/).

### 5.5. From time to money: the total can hide the variance

<div class="callout callout-example">
<p class="callout-title">Home renovation budget by line item (hypothetical numbers)</p>

A home renovation project has 8 line items, a budget of 390 million VND (Vietnamese dong), and actual spending of 373.5 million VND: 4.2% under budget. But 5 of the 8 items went over, the median percentage variance is +4.5%, and the plants line went 80% over. All of the "savings" came from one item: plumbing repair (80 → 45 million). Take that item out, and the rest is **6.0% over** (Figure 3).

</div>

![bv-03-project-planning-putting-it-all-toget-3-en](/vault-assets/bv-03-project-planning-putting-it-all-toget-3-en-7550c9db.webp)
*Figure 3. Actual spending versus budget by line item. Hypothetical numbers, for illustration.*

```python
import pandas as pd
budget = pd.DataFrame({
    "item": ["Wall paint", "Wood floor", "Lighting", "Plants", "Curtains",
             "Kitchen appliances", "Plumbing repair", "Cleanup"],
    "budget": [30, 90, 20, 10, 25, 120, 80, 15],      # million VND, hypothetical
    "actual": [33, 94.5, 23, 18, 26, 120, 45, 14],
})
budget["var_pct"] = (budget.actual / budget.budget - 1) * 100
total = budget.actual.sum() / budget.budget.sum() - 1
print(f"Total: {budget.budget.sum()} -> {budget.actual.sum()} ({total:+.1%})")
print("Items over budget:", (budget.var_pct > 0).sum(), "/", len(budget))
print(f"Median variance: {budget.var_pct.median():+.1f}%")
rest = budget[budget.item != "Plumbing repair"]
print(f"Without plumbing: {rest.actual.sum() / rest.budget.sum() - 1:+.1%}")
# Total: 390 -> 373.5 (-4.2%)
# Items over budget: 5 / 8
# Median variance: +4.5%
# Without plumbing: +6.0%
```

So track planned versus actual line by line, not just in total. And do not take "under budget" as proof that the estimate was good.

## 6. The probability–impact matrix: useful, within limits

A probability–impact matrix places each risk on two axes, usually at three levels (low, medium, high), then colors the cells to decide which risks to handle first. It is popular because it is easy to draw and easy to explain to stakeholders.

Cox (2008) identifies four mathematical limitations. **Poor resolution**: a typical matrix can correctly and unambiguously compare only a small fraction of randomly chosen pairs of risks (for example, under 10%), and it assigns the same rating to risks that are quantitatively very different. **Errors**: a matrix can rank a quantitatively smaller risk higher; when frequency and severity are negatively correlated, it can be worse than useless, performing below even a random ranking. **Suboptimal resource allocation**: you cannot rely on the cells to divide a risk-reduction budget. **Ambiguous inputs and outputs**: severity cannot be categorized objectively when consequences are uncertain. Cox also notes that standards such as MIL-STD-882C and AS/NZS 4360:1999 promote the use of matrices, while very little research has tested how well they work.

Thomas, Bratvold, and Bickel (2014) examined 30 papers from the Society of Petroleum Engineers (SPE) and several risk management standards in the oil and gas industry. They concluded that risk matrices produce arbitrary decisions, that the problem lies in the structure itself and cannot be fixed by adjusting cells, and recommended risk analysis and decision analysis instead.

**Table 3.** Three hypothetical risks on a 3 × 3 matrix (thresholds: probability low below 10%, medium 10–40%, high above 40%; loss low below 50, medium 50–300, high above 300 million VND)

| Risk | Probability | Loss (million VND) | Matrix cell | Expected loss (million VND) |
| --- | --- | --- | --- | --- |
| R1 | 38% | 290 | medium – medium | 110.2 |
| R2 | 11% | 55 | medium – medium | 6.05 |
| R3 | 9% | 3,000 | low – high | 270 |

R1 and R2 share a cell, but their expected losses differ by a factor of about 18. R3 sits in the "low probability" row and is easy to rank below R1, even though its expected loss is twice R1's and a single occurrence could be enough to stop the project.

Recommended practice: use the matrix for **initial screening** and communication; for the top risks, estimate quantitatively (probability times loss, or a range of values), then connect that to the reserve levels in section 4.5.

## 7. A five-step process, limitations, and conclusions

**Table 4.** Summary of the strength of evidence

| Claim | Strength of evidence | A more accurate way to say it |
| --- | --- | --- |
| Everyone falls for the planning fallacy | Strong, replicated many times, mostly with students | A widespread phenomenon; evidence from team projects is still limited |
| The cause is optimism bias | Partial | Inside view, biased memory, and strategic misrepresentation on large projects |
| Real projects overrun costs systematically | Strong for infrastructure (258 projects) | How to measure it is still debated; always ask about the baseline |
| Outside view, reference class forecasting | Theoretical basis and policy applications | Depends on the quality of the reference class data |
| Breaking work down improves estimates | Yes, but not a cure-all | Use it together with past data |
| Buffers at a fixed percentage | Weak | Size from data, update often |
| CPM shows which tasks drive the schedule | Strong (mathematical) | The deterministic schedule is optimistic at merge points |
| Risk matrices for decision-making | Weak | Only for screening and communication |

Based on the evidence above, here is a compact process for a new project manager:

1. The person doing the work **lists** the subtasks (Kruger & Evans, 2004).
2. Look up the **logs** for similar tasks instead of relying on memory (Buehler et al., 1994; Roy et al., 2005).
3. Build a **reference class** for the time and cost of the whole project (Flyvbjerg, 2006, 2008).
4. Build the CPM network; place buffers at the end of the critical chain and before merge points, sized from data (Kelley & Walker, 1959; Herroelen & Leus, 2001; Schonberger, 1981).
5. Use the risk matrix for screening, then quantify the top risks (Cox, 2008; Thomas et al., 2014).

For projects that compete for approval, add an **independent review** and accountability for whoever supplies the numbers (Flyvbjerg et al., 2002; Flyvbjerg, 2006).

This article is a narrative review, not a systematic review or a meta-analysis. Most planning fallacy experiments were run with students on individual tasks; Flyvbjerg's cost overrun data come from transportation infrastructure. Evidence on contracted team projects in developing countries, including Vietnam, is still lacking.

Plans usually run late not because the planner is bad but because they look at the project from the inside. The next time someone asks "how long will this take?", before you answer, open the logs for a few recent similar tasks and see how long they actually took. Then build the task network so you know where the float sits. Tracking these numbers during execution is the subject of [article 04](/en/blog/project-execution-running-the-project/).

## References

Buehler, R., Griffin, D., & Ross, M. (1994). Exploring the "planning fallacy": Why people underestimate their task completion times. *Journal of Personality and Social Psychology, 67*(3), 366–381. https://doi.org/10.1037/0022-3514.67.3.366

Cox, L. A. (2008). What's wrong with risk matrices? *Risk Analysis, 28*(2), 497–512. https://doi.org/10.1111/j.1539-6924.2008.01030.x

Flyvbjerg, B. (2006). From Nobel Prize to project management: Getting risks right. *Project Management Journal, 37*(3), 5–15. https://doi.org/10.1177/875697280603700302

Flyvbjerg, B. (2008). Curbing optimism bias and strategic misrepresentation in planning: Reference class forecasting in practice. *European Planning Studies, 16*(1), 3–21. https://doi.org/10.1080/09654310701747936

Flyvbjerg, B., Ansar, A., Budzier, A., Buhl, S., Cantarelli, C., Garbuio, M., Glenting, C., Holm, M. S., Lovallo, D., Lunn, D., Molin, E., Rønnest, A., Stewart, A., & van Wee, B. (2018). Five things you should know about cost overrun. *Transportation Research Part A: Policy and Practice, 118*, 174–190. https://doi.org/10.1016/j.tra.2018.07.013

Flyvbjerg, B., Holm, M. S., & Buhl, S. (2002). Underestimating costs in public works projects: Error or lie? *Journal of the American Planning Association, 68*(3), 279–295. https://doi.org/10.1080/01944360208976273

Fulkerson, D. R. (1962). Expected critical path lengths in PERT networks. *Operations Research, 10*(6), 808–817. https://doi.org/10.1287/opre.10.6.808

Goldratt, E. M. (1997). *Critical chain: A business novel*. North River Press.

Halkjelsvik, T., & Jørgensen, M. (2012). From origami to software development: A review of studies on judgment-based predictions of performance time. *Psychological Bulletin, 138*(2), 238–271. https://doi.org/10.1037/a0025996

Herroelen, W., & Leus, R. (2001). On the merits and pitfalls of critical chain scheduling. *Journal of Operations Management, 19*(5), 559–577. https://doi.org/10.1016/S0272-6963(01)00054-7

Kahneman, D., & Lovallo, D. (1993). Timid choices and bold forecasts: A cognitive perspective on risk taking. *Management Science, 39*(1), 17–31. https://doi.org/10.1287/mnsc.39.1.17

Kahneman, D., & Tversky, A. (1977). *Intuitive prediction: Biases and corrective procedures* (Technical report). Decision Research. https://apps.dtic.mil/sti/pdfs/ADA047747.pdf

Kahneman, D., & Tversky, A. (1982). Intuitive prediction: Biases and corrective procedures. In D. Kahneman, P. Slovic, & A. Tversky (Eds.), *Judgment under uncertainty: Heuristics and biases* (pp. 414–421). Cambridge University Press. https://doi.org/10.1017/CBO9780511809477.031

Kelley, J. E., Jr. (1961). Critical-path planning and scheduling: Mathematical basis. *Operations Research, 9*(3), 296–320. https://doi.org/10.1287/opre.9.3.296

Kelley, J. E., Jr., & Walker, M. R. (1959). Critical-path planning and scheduling. In *Papers presented at the December 1–3, 1959, Eastern Joint IRE-AIEE-ACM Computer Conference* (pp. 160–173). Association for Computing Machinery. https://doi.org/10.1145/1460299.1460318

Kruger, J., & Evans, M. (2004). If you don't want to be late, enumerate: Unpacking reduces the planning fallacy. *Journal of Experimental Social Psychology, 40*(5), 586–598. https://doi.org/10.1016/j.jesp.2003.11.001

Love, P. E. D., & Ahiaga-Dagbui, D. D. (2018). Debunking fake news in a post-truth era: The plausible untruths of cost underestimation in transport infrastructure projects. *Transportation Research Part A: Policy and Practice, 113*, 357–368. https://doi.org/10.1016/j.tra.2018.04.019

Raz, T., Barnes, R., & Dvir, D. (2003). A critical look at critical chain project management. *Project Management Journal, 34*(4), 24–32. https://doi.org/10.1177/875697280303400404

Roy, M. M., Christenfeld, N. J. S., & McKenzie, C. R. M. (2005). Underestimating the duration of future events: Memory incorrectly used or memory bias? *Psychological Bulletin, 131*(5), 738–756. https://doi.org/10.1037/0033-2909.131.5.738

Schonberger, R. J. (1981). Why projects are "always" late: A rationale based on manual simulation of a PERT/CPM network. *Interfaces, 11*(5), 66–70. https://doi.org/10.1287/inte.11.5.66

Thomas, P., Bratvold, R. B., & Bickel, J. E. (2014). The risk of using risk matrices. *SPE Economics & Management, 6*(2), 56–66. https://doi.org/10.2118/166269-PA

Weinstein, N. D. (1980). Unrealistic optimism about future life events. *Journal of Personality and Social Psychology, 39*(5), 806–820. https://doi.org/10.1037/0022-3514.39.5.806
