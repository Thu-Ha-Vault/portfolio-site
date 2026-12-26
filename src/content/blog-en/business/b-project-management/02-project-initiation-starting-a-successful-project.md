---
title: 'From SMART to OKRs: Setting Goals and Measuring Success at Project Kickoff'
type: article
tags:
  - article
  - business
  - project-management
  - goal-setting
  - okr
section: Business
folder: Business / B - Project Management
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Kinh doanh/BV - 02 - Project Initiation -
  Starting a Successful Project (EN).md
url: /en/blog/project-initiation-starting-a-successful-project/
topic: business
updated: '2026-11-30'
date: '2026-11-30'
status: draft
order: 2
lang: en
translationUrl: /blog/project-initiation-starting-a-successful-project/
translationTitle: 'Từ SMART đến OKR: đặt mục tiêu và đo thành công khi khởi tạo dự án'
description: >-
  SMART, OKRs, or learning goals? Goal-setting theory, stretch goals, project
  success criteria, HEART, RACI, and discounted ROI, with a checklist.
isIndex: false
---
SMART and OKRs are the two most common goal frameworks at project kickoff, and they pull in opposite directions: SMART asks for achievable goals, while Google's OKR guidance accepts that aspirational OKRs average only 0.7 on a 1.0 scale. Locke and Latham's goal-setting theory, built from hundreds of studies over more than half a century, tells you when hard goals help and when a learning goal should replace a performance goal. Two numbers anchor this review: specific, difficult group goals produce an effect of d = 0.80 compared with nonspecific goals (Kleingeld et al., 2011), and finishing on time, on budget, and on scope correlates only r = 0.6 with overall success across 1,386 projects (Serrador & Turner, 2015). It is written for new PMs, product owners, founders, and people studying for the CAPM, and it includes a table for choosing a goal type, a discounted-ROI example, and a one-page checklist.

<div class="callout callout-note">
<p class="callout-title">Quick summary</p>

- **Specific, difficult** goals usually beat "do your best," but the effect weakens on complex tasks; for new work, a learning goal may do better.
- SMART keeps "specific, measurable, time-bound"; the "A" tends to pull goals toward the easy end.
- OKRs come in two kinds: **committed** (expected score 1.0) and **aspirational** (expected average 0.7). Stretch goals spread results out; they do not raise the average.
- Project success means "landing" (users get value), not just "launching" (delivering on time).
- The power–interest grid, RACI, and ROI thresholds are coordination conventions with almost no empirical evidence of effectiveness.

</div>

## 1. Goal-setting theory: what has been shown

Whether a good goal should be a sure thing or a hard one is a question evidence can answer. Edwin Locke and Gary Latham's goal-setting theory is the yardstick for every tool in the sections that follow.

### 1.1. The core finding

Locke and Latham's (2002) 35-year review pulls together the theory's core findings, mechanisms, moderators, and limits. The central finding: people given specific, difficult goals put in more effort and persist longer than people with easy goals or people simply told to "do your best." How large the effect is gets answered in numbers by the two meta-analyses in sections 1.3 and 1.4.

Locke and Latham's (2019) half-century retrospective stresses two points. First, the theory was built **inductively**: researchers synthesized hundreds of studies before generalizing, rather than deducing from a single premise. Second, the results replicate across many kinds of participants, tasks, countries, study designs, and levels of analysis, from individuals to groups, business units, and whole organizations.

### 1.2. Mechanisms and moderators

Goals work through several mechanisms (mediators): they direct attention to relevant activity, mobilize effort, extend persistence, and push people to find better task strategies (Locke & Latham, 2002). The fourth mechanism matters a lot for projects. Seijts and Latham (2001) found that the number of suitable strategies participants discovered correlated positively with performance.

How strong the effect is depends on moderators. Locke and Latham (2002) name three main ones: goal commitment, which rises when the outcome matters to the person and when they believe in their own ability (self-efficacy); feedback on progress; and task complexity.

```mermaid
flowchart TB
    G["Specific, difficult goal"] --> M["Mechanisms: attention, effort,<br/>persistence, strategy"]
    M --> P["Performance"]
    C["Moderators: commitment (raised by importance,<br/>self-efficacy) and feedback"] -.-> M
    T["Task complexity"] -.-> P
```
*Figure 1. A simplified model of goal-setting theory: goals affect performance through mechanisms, more or less strongly depending on moderators. Drawn from Locke and Latham (2002) and Wood et al. (1987).*

In project practice, many familiar habits are moderators in disguise: publishing OKRs to the whole team (commitment), assigning an owner to each key result (commitment), and holding regular check-ins (feedback). The moderator people mention least is task complexity.

### 1.3. When hard goals don't help: task complexity and learning goals

Wood, Mento, and Locke (1987) pooled 125 studies from 1966 to 1985. Goal effects were strongest on simple tasks such as reaction time or brainstorming (d = 0.76) and weakest on complex tasks such as business simulations, scientific and engineering work, and faculty research productivity (d = 0.42). Goals still help with complex work, but the effect shrinks to roughly half.

Kanfer and Ackerman (1989) ran three experiments with 1,010 U.S. Air Force trainees learning an air traffic control task. They varied when goals were set (early or late in practice) within a framework that ties motivation to attentional resources. The usual takeaway: early in learning a complex skill, a performance goal can eat up attention that should go to learning.

Seijts and Latham (2001) tested this directly with 96 people working on a class-scheduling task, the kind of task you have to learn how to do. A specific, difficult outcome goal led to **lower** performance than "do your best," while a specific, difficult learning goal (for example, "find N strategies") led to **higher** performance than "do your best." Goal commitment was also higher in the learning-goal group. Locke and Latham (2019) count the question of when to set a learning goal instead of a performance goal among the theory's new findings since 1990.

For projects, the implication is this. If the team doesn't yet know how to do the work (new technology, new product), setting a very hard outcome goal from day one can backfire. Discovery phases call for learning goals; switch to hard outcome goals once the approach is clear. The same idea shows up in educational psychology, where goal setting is part of self-regulated learning ([Educational Psychology](/en/blog/educational-psychology/)).

<div class="callout callout-example">
<p class="callout-title">What a learning goal looks like</p>

Outcome goal: "cut API response time to 200 ms this sprint." The matching learning goal for a team that has never optimized this system: "within two weeks, measure and rank the three biggest sources of latency, and try at least two fixes for each." The learning goal is still specific, time-bound, and hard. The only difference is that it measures **understanding and strategy**, not an output number.

</div>

### 1.4. At the group level

Projects are team efforts, so Kleingeld, van Mierlo, and Arends (2011) is closer to real life. Their meta-analysis found that specific, difficult group goals raised group performance well above nonspecific goals (d = 0.80; k = 23 effect sizes); across all types of group goals, d = 0.56 (k = 49). The biggest numbers in the meta-analysis, though, belong to individual goals in interdependent groups: "egocentric" goals (maximize your own performance) had a very large negative effect, d = −1.75 (k = 6), while "groupcentric" goals (maximize your contribution to the group) had d = 1.20 (k = 4).

![Effect sizes of goals in two meta-analyses](/vault-assets/bv-02-project-initiation-starting-a-success-2-en-b7e51ea8.webp)
*Figure 2. Effect sizes of goals in two meta-analyses. Data from the abstracts of Wood et al. (1987) and Kleingeld et al. (2011).*

The group level differs from the individual level in one respect: Kleingeld et al. found no moderating effect of task complexity, whereas Wood et al. found a clear one for individuals. The authors also note how few recent field studies of group goals in organizations exist. So extending lab findings to project-level goals is a reasonable extrapolation, not a settled conclusion.

**Table 1. Goal-setting theory in brief for project people**

| Finding | Evidence | Limits | Use at project kickoff |
|---|---|---|---|
| Specific + difficult > "do your best" or easy | 35- and 50-year reviews; d = 0.80 at group level | Mostly lab experiments, short tasks | Write goals with a number and a deadline |
| Commitment and feedback are needed | Theory reviews | Real commitment is hard to measure | Publish goals, hold regular check-ins |
| Weaker effect on complex tasks | d = 0.76 vs 0.42 (individual) | No moderation found at group level | Use learning goals in new phases |
| Individual goals must tie to the group | d = −1.75 vs 1.20 | Small k (6 and 4) | Individual KRs measure contribution to project results |

## 2. SMART, OKRs, or learning goals: which kind of goal to pick

The four goal types below differ mainly in **expected difficulty** and **how you read the result**.

**Table 2. Four goal types at project kickoff**

| Type | Difficulty | Scoring | Use when | Risk |
|---|---|---|---|---|
| SMART | Achievable | Met / not met | Familiar work, customer commitments | Set low to be safe |
| Committed OKR | Must hit | Expect 1.0 | Contract milestones, fixed budget | Too little ambition |
| Aspirational OKR | Looks out of reach | Average 0.7 is good | Portfolio of many projects, cheap failure | High variance, gaming if tied to bonuses |
| Learning goal | Hard in terms of understanding | Strategies found, hypotheses tested | New work, approach unknown | Hard to link to business results |

The choice comes down to four questions:

1. Does the team already know how to do this? If not, start with a learning goal (Seijts & Latham, 2001).
2. Does anyone outside depend on the result (a customer, a contract, another department)? If so, use SMART or a committed OKR.
3. Can the organization tolerate missing many times? Only then add aspirational OKRs (Sitkin et al., 2011).
4. Are OKR scores tied to individual rewards or penalties? If so, don't give that person aspirational OKRs (Ordóñez et al., 2009).

Try the four questions on two projects starting in the same quarter. The first moves customer data into a new CRM: the team has done similar work, the sales department depends on the cutover date, and a slip is expensive. The answers point to SMART or a committed OKR, such as "migrate 100% of active customer records before March 31, with data errors below 0.5%." The second tests an AI recommendation feature for the product: the team doesn't know which model fits the data, nobody depends on the result yet, and failure costs a few weeks. The answers point to a learning goal for the first month, then aspirational OKRs once a prototype exists. Same team, same quarter, two projects that need two different kinds of goals.

Sections 3 and 4 look at each tool closely: what SMART is worth keeping, and what OKRs and stretch goals actually do to results.

## 3. SMART under the microscope

SMART is the best-known acronym in management: Specific, Measurable, Attainable or Achievable, Relevant, Time-bound. The "A" and "R" come in many variants (achievable, actionable, assignable, realistic, relevant), and that drift in meaning shows SMART is a practitioner convention, not a standardized model.

Example: "grow revenue 5% this year, after 3% growth last year." The goal is specific, measurable, and time-bound. It is achievable if split evenly into about 1.25% per quarter (about 1.23% per quarter with compounding) and the market stays fairly stable.

### 3.1. Where SMART fits the theory

S and M match the core of goal-setting theory: a specific goal with a measure gives you feedback, and feedback lets people adjust their effort (Locke & Latham, 2002). T creates checkpoints. These three letters are the part worth keeping.

### 3.2. Where SMART goes wrong

Swann et al. (2023) wrote a critical review of SMART goals in physical activity promotion. They concluded that SMART is not grounded in scientific theory, is inconsistent with empirical evidence, ignores goal type, is applied inconsistently, lacks detailed guidance, has overlapping criteria, is not used as originally intended, and risks causing harm. This evidence comes from health; carrying it over to project management is an argument by analogy, not direct evidence.

Two letters are the most worrying in a project setting:

- **A (Attainable)**, and **R** when read as realistic, pull goals toward the easy side, the opposite of the finding that harder goals bring higher performance when commitment is present. Someone who knows they'll be judged met/not met has every reason to pick a safe target.
- **M (Measurable)** pushes attention toward whatever is easy to measure. Kerr (1975) described reward systems that "pay" for behavior A while the people paying actually hope for behavior B. Campbell (1979) stated what is often called Campbell's law: the more a quantitative indicator is used for social decision-making, the more it is subject to corruption pressures and the more apt it is to distort the very process it is meant to monitor. Measuring "meetings per week" is meaningless; switching to "features per engineer" means more, but it invites splitting features into smaller pieces.

### 3.3. Using SMART well

Keep S, M, and T as a clear filter. Replace "is it achievable?" with two questions: "is this an outcome goal or a learning goal?" and "is the task complex, or new to the team?" For M, always add a counter-metric to catch people gaming the number.

## 4. OKRs, stretch goals, and the number 0.7

### 4.1. What OKRs are and who created them

An OKR (Objectives and Key Results) has a qualitative, inspiring **objective** and usually 2–3 measurable **key results** that show how far the objective has been reached. Cycles typically run from a quarter to half a year, and each key result is scored from 0.0 to 1.0.

Andy Grove developed the method at Intel; John Doerr learned it from Grove, named it "OKRs," and introduced it to Google's founders in 1999 (What Matters, n.d.; Doerr, 2018). Grove described Intel's approach to management by objectives in *High Output Management* (Grove, 1983).

### 4.2. Committed and aspirational OKRs

The advice "an average of 0.6–0.7 is good; hitting 1.0 means you set it too low" is often repeated as a general rule. Google's OKR guidance draws a sharper line (Google, n.d.):

- **Committed OKRs**: the team agrees to deliver them and adjusts schedules and resources to do so; the expected score is 1.0, and anything less needs an explanation.
- **Aspirational OKRs**: they express what the team wants to achieve even without knowing how or having the resources yet; the expected average score is 0.7, with high variance.

So the 0.7 mark applies only to the second kind. Applying it to a contractual delivery milestone is a category error.

<div class="callout callout-warning">
<p class="callout-title">A common OKR scoring mistake</p>

A team has three key results: KR1 is committed (ship version 2.0 on time) and scores 0.6; KR2 and KR3 are aspirational and score 0.8 and 0.7. The 0.7 average looks "right on target," but it hides the fact that KR1, the thing customers are waiting for, slipped. Averaging the two kinds of OKRs together erases the most important signal. A safer approach is to report them separately: committed OKRs as met/not met with reasons, aspirational OKRs as scores plus lessons learned.

</div>

This distinction also explains why SMART and OKRs conflict less than they seem to. SMART is close to a committed OKR: a goal other people rely on. An aspirational OKR is a different kind of goal, one that deliberately allows for falling short.

### 4.3. Stretch goals in theory

Sitkin et al. (2011) define stretch goals as goals that seem "impossible" to the organization and build a contingency framework around two questions: which organizations are positioned to benefit from such extreme goals, and which pursue them most often. The answer is a paradox: stretch goals are most attractive to the very organizations least able to bear their risks.

On this article's reading, Google treating 0.7 as a good score for aspirational OKRs can be seen as a way to lower the cost of failure: falling short doesn't count as failing.

### 4.4. The experimental evidence: variance, not the mean

Gary et al. (2017) ran two experiments in which participants managed a business simulation with either a moderate goal or a stretch goal. Compared with moderate goals, stretch goals helped a few people reach very high results, but many abandoned the stretch goal for a lower self-set goal, or switched to a "survival" goal when facing bankruptcy. The result was higher performance variance, a right-skewed distribution, and **no positive main effect** on performance. Large gaps between goal and performance led participants to take more risks, lowered their commitment, and produced lower risk-adjusted performance.

![Concept figure with simulated data (5,000 points per group, same mean): stretch goals make the distribution of results wider and right-skewed](/vault-assets/bv-02-project-initiation-starting-a-success-1-en-488c7004.webp)
*Figure 3. Concept figure with simulated data (5,000 points per group, same mean): stretch goals make the distribution of results wider and right-skewed. It illustrates what the abstract of Gary et al. (2017) describes and does not use the paper's data.*

The implication: aspirational OKRs suit a portfolio of many projects, where a few big wins make up for many misses and misses are cheap. For a single project with a fixed budget and a hard deadline, use committed OKRs.

### 4.5. OKRs in research

Direct academic evidence on OKRs is still thin. Stray et al. (2022) studied two teams in a large-scale distributed agile program, observing meetings and interviewing 17 people. OKRs helped with knowledge sharing, goal alignment across teams, and cross-team visibility; the hard part was writing key results that both aligned and motivated. This review found no controlled trial of OKR effectiveness; practitioner books such as Doerr (2018) rely mainly on company stories.

## 5. When goals "go wild": side effects and the debate

Ordóñez et al. (2009) argued that the benefits of goal setting have been overstated and its systematic harms ignored. They listed six side effects: narrow focus that neglects areas without goals, distorted risk preferences, more unethical behavior, inhibited learning, a corroded organizational culture, and reduced intrinsic motivation. They proposed treating goals like a prescription drug that needs dosing and monitoring.

Experimental evidence for the third side effect comes from Schweitzer et al. (2004): people with unmet goals were more likely to cheat than people told to do their best, with or without financial rewards, and most of all when they had **nearly** reached the goal.

Locke and Latham (2009) pushed back hard: Ordóñez et al. relied on anecdotes and unrepresentative citations, and most of the pitfalls had already been published by Locke and Latham themselves. Latham and Locke (2006) wrote a separate paper on how to get more benefit from goal setting while avoiding its pitfalls.

Set the methodological dispute aside and both sides agree that goals are powerful, so misusing them causes harm. For project OKRs, that leads to four rules:

1. Don't tie aspirational OKR scores to individual reviews or bonuses.
2. Choose key results that are **outcomes**, not just outputs.
3. Pair each key result with a counter-metric: higher adoption with the error rate, faster delivery with the rework rate.
4. For new work, set a learning goal first.

## 6. From "launch" to "land": project success criteria

"Launch" means delivering the product; "land" means users actually get value from it. Success criteria need to measure both.

### 6.1. The triple constraint and its limits

The triple constraint covers scope, time, and cost, with quality often placed in the middle; in agile, time and cost are usually fixed while scope flexes ([Agile Project Management](/en/blog/agile-project-management/)). Atkinson (1999) called cost, time, and quality "two best guesses and a phenomenon" and urged the field to accept other criteria.

Research on project success separates two ideas: **project management success** (on time, on budget, on scope) and **project success** (the product creates value). Jugdev and Müller (2005) describe how the field's understanding shifted from the execution phase to the whole project and product life cycle; Ika (2009) analyzed articles in PMJ and IJPM from 1986 to 2004 and found the research diverse in every respect except epistemology and methodology. Shenhar et al. (2001) describe success as a multidimensional, strategic concept.

### 6.2. Success over time and by stakeholder

Turner and Zolin (2012) showed that different stakeholders judge success differently, and that their judgments change over time, sometimes months or years after delivery. Working with 152 managers of large projects, they developed two scales for success factors and seven scales for stakeholder satisfaction as leading indicators that go beyond the triple constraint. This is the theoretical basis for "landing."

```mermaid
flowchart TB
    A["Kickoff: write success criteria<br/>by stakeholder and time frame"] --> B["Launch: delivery<br/>(time, budget, scope)"]
    B --> C["Weeks later: adoption,<br/>task success"]
    C --> D["Months later: retention,<br/>user satisfaction"]
    D --> E["Years later: business<br/>and strategic benefits"]
```
*Figure 4. From launch to land: each time frame has its own criteria and its own judges. Drawn from Turner and Zolin (2012).*

### 6.3. How much execution efficiency explains

Serrador and Turner (2015) surveyed 1,386 projects: execution efficiency correlated with overall success at r = 0.6, R² = 0.36. Efficiency matters, but it explains only about a third of the variance; the remaining two-thirds or so lies in things a "launch" doesn't measure. The data are self-reported, so read them with care.

### 6.4. Happiness, adoption, engagement: where HEART comes from

The happiness, adoption, and engagement metrics often used as success criteria for digital products come from the HEART framework that Rodden, Hutchinson, and Fu (2010) developed at Google. It has five categories: **H**appiness, **E**ngagement, **A**doption, **R**etention, **T**ask success. It comes with a **Goals – Signals – Metrics** process: write the goal, pick the behavioral signals that show the goal is being met, and only then choose metrics. Drop retention and you lose the metric that directly answers "do users come back?"

**Table 3. Launch and land across dimensions of success**

| Milestone | Example criteria | Dimension of success |
|---|---|---|
| Launch | On time, on budget, full scope | Execution efficiency (Serrador & Turner, 2015) |
| Short-term land | Adoption, task success | Impact on users (Shenhar et al., 2001) |
| Mid-term land | Retention, satisfaction | Judgments of multiple stakeholders (Turner & Zolin, 2012) |
| Long-term land | Revenue, market position | Project success, not just project management success (Jugdev & Müller, 2005) |

### 6.5. One source of truth for criteria

Suppose the project proposal says "80% of customers satisfied after 3 months" while the project charter says "90% after 6 months." In month three, the team can't tell whether the project has succeeded. Success criteria should live in one place, signed off by the sponsor, with every other document pointing back to it.

Goals – Signals – Metrics keeps the criteria in that single place tidy. Take a recurring office-plant delivery service as an example:

1. **Goal**: office customers find the service worth keeping.
2. **Signal**: customers renew their contracts; few requests to replace dead plants.
3. **Metric**: renewal rate after 12 months (retention); replacement requests per 100 plants per quarter (inverse task success); quarterly satisfaction survey score (happiness).

Each metric needs three more facts: who measures it, how often, and what threshold counts as success. Without them, success criteria are just a wish list.

## 7. Stakeholder grids, RACI, and ROI: practitioner conventions, thin evidence

### 7.1. The power–interest grid

The power–interest matrix sorts stakeholders into four boxes by power and interest. It is usually credited to Mendelow (1981), but the original conference paper describes a contingency model linking the scope and techniques of environmental scanning to **environmental dynamism** and **stakeholder power**; the "interest" axis appears in later versions. Mitchell, Agle, and Wood (1997) offered a fuller framework: stakeholder salience based on three attributes, power, legitimacy, and urgency. Bryson (2004) compiled many techniques for identifying and analyzing stakeholders in the public sector.

The 2×2 grid is useful as a first pass: it forces the team to list who is affected and who could block the project. Its limit is that it treats stakeholder positions as fixed, while the salience framework reminds you that a low-power group can suddenly become urgent. Revisit the grid at each major milestone.

### 7.2. RACI

RACI (Responsible, Accountable, Consulted, Informed) assigns roles for each task. McGrath and Whitty (2018) separate **responsibility** (the duty to perform a task well) from **accountability** (the liability for ensuring the task is done well), and resolve a difficulty in applying accountability to RACI charts. That is the conceptual basis for the rule of one "A" per task. This review found no empirical study of RACI's effectiveness. On small projects with few people, a full RACI easily becomes paperwork for its own sake.

### 7.3. ROI: the number needs a time frame

ROI = (gain − cost) / cost. Example: an upfront cost of 6,000 USD plus a 25 USD monthly fee for 12 months comes to 6,300 USD; the gain is 10,000 USD; ROI = 3,700 / 6,300 ≈ 58.7%. The threshold "ROI above 10% is good" ignores the time frame, the time value of money, risk, and opportunity cost.

```python
# Simple ROI and NPV at a 10%/year discount rate
upfront, monthly, months, gain = 6000, 25, 12, 10000
cost = upfront + monthly * months
roi = (gain - cost) / cost
print(f"Cost = {cost} USD; simple ROI = {roi:.1%}")

r_year = 0.10
r_month = (1 + r_year) ** (1/12) - 1          # monthly discount rate
pv_cost = upfront + sum(monthly / (1 + r_month) ** m for m in range(1, months + 1))
print(f"PV of cost ≈ {pv_cost:,.0f} USD")
for years in (1, 3):
    pv_gain = gain / (1 + r_year) ** years
    npv = pv_gain - pv_cost
    print(f"Gain arrives after {years} year(s): NPV ≈ {npv:,.0f} USD; NPV/PV of cost ≈ {npv/pv_cost:.1%}")
print(f"58.7% over 3 years ≈ {(1+roi)**(1/3)-1:.1%}/year (compound); {roi/3:.1%}/year (simple split)")
```

Output: PV of cost ≈ 6,285 USD. If the 10,000 USD arrives after 1 year, NPV ≈ 2,806 USD (≈ 44.6% of the PV of cost); after 3 years, NPV ≈ 1,228 USD (≈ 19.5%). The same 58.7% ROI spread over 3 years works out to only about 16.7% per year compounded. Graham and Harvey (2001) surveyed 392 CFOs and found that most firms use NPV and IRR to evaluate projects, while smaller firms rely more on the payback period.

Spell out the three assumptions in the code when you present to a sponsor: a 10% annual discount rate, monthly fees paid at the end of each month, and the gain arriving in a single lump at the end. Change any of them and the NPV changes too. ROI is still handy for a quick comparison of two options of similar size over the same time frame; it shouldn't be the only number in a business case. ROI for marketing campaigns, with metrics like ROAS, is a different problem ([Marketing Analytics](/en/blog/assess-for-success-marketing-analytics-and-measurement/)).

## 8. Case study: writing goals for the Dictionaire app

Dictionaire is a dictionary app for English learners built by a solo developer. Its product plan states the problem: help learners see exactly where they mispronounce a word, understand words deeply enough to use them correctly, and save them for long-term use. The plan has an MVP, scope assumptions (English only, tested with real users, no expansion yet), a week-by-week Phase 0–5 schedule, and a one-person team. That is **scope** and **deliverables**; the next step is to add measurable goals and "land" criteria.

**Table 4. From plan to goals (an illustrative proposal, not real data)**

| Component | Current plan | Rewritten |
|---|---|---|
| Phase 3: recording and IPA comparison | Task list | Learning goal: try at least 3 phoneme-alignment methods on a test word set and pick one with acceptable results |
| Phase 5: user testing | Timeline milestone | Objective "learners trust the pronunciation feedback"; KR1 (committed) 20 test users complete 5 lessons; KR2 (aspirational) 60% return after 7 days; KR3 (aspirational) satisfaction score ≥ 4/5 |
| Success criteria | None yet | Land: 30-day retention, export rate to Anki/CSV, measured monthly |
| RACI | One owner | List only C (test users) and I (project followers) |

Each row traces back to an earlier section. Phase 3 is the newest work technically: comparing a learner's recording with an IPA transcription means choosing a phoneme-alignment method the developer has never used. Setting a goal like "90% accuracy" at this point means a hard outcome goal on a complex task, exactly the situation in which Seijts and Latham (2001) found outcome goals did worse than "do your best." A learning goal measures the methods tried and the selection criteria, so it still gives feedback without forcing a number that has no basis yet.

Phase 5 is different: the approach is clear, and the question is whether users get value. Here OKRs help, with one committed KR (enough testers to draw a conclusion) and two aspirational KRs based on HEART (Rodden et al., 2010). Splitting KR types the way Google does (Google, n.d.) makes the results readable: a missed KR1 is a planning problem, while KR2 at 0.6 is information about the product.

"Land" success criteria are measured after release, when there's no deadline left to anchor them, so who measures and how often must be written down in advance. A full RACI for a solo developer would be nothing but Rs and As; keeping C and I is enough. The way project charter goals are written in the capstone article ([Capstone](/en/blog/capstone-applying-project-management-in-the-real-world/)) follows the same logic.

## 9. Conclusion and checklist

**Table 5. Tool – underlying theory – strength of evidence**

| Tool | Underlying theory | Strength of evidence |
|---|---|---|
| SMART | Goal-setting theory (the S, M, T part) | Moderate for S, M; weak for the acronym as a whole |
| OKRs | Goal-setting theory, feedback | Practice and case studies only |
| Stretch goals | Sitkin et al.; Gary et al. | Moderate (experiments) |
| Triple constraint | Project management success | Moderate |
| Success criteria / HEART | Turner & Zolin; Rodden et al. | Moderate |
| Power–interest grid | Mendelow; Mitchell et al. | Practice only |
| RACI | McGrath & Whitty | Practice only |
| ROI | Corporate finance | Strong for NPV; weak for the 10% threshold |

The most solid parts are "specific, measurable goals with feedback" and "success has many dimensions." The weakest are the grids and role charts, which help with coordination but whose effectiveness hasn't been measured.

<div class="callout callout-note">
<p class="callout-title">One-page checklist for project kickoff</p>

1. Every goal has clear S, M, and T: a number, a way to measure it, a deadline.
2. Ask "does the team know how to do this?" before asking "is it achievable?" If not, set a learning goal.
3. Mark each OKR as committed (expect 1.0) or aspirational (average 0.7); report the two kinds separately.
4. Don't tie aspirational OKR scores to individual reviews or bonuses.
5. Every key result has a counter-metric.
6. Success criteria cover both launch and land, by stakeholder and time frame, in a single document signed by the sponsor.
7. Revisit the stakeholder grid at each major milestone.
8. Use RACI only when there are enough people and tasks; one A per task.
9. Always give ROI a time frame; for multiyear projects, calculate NPV.

</div>

Hard goals easily turn into impossible goals when estimates are optimistic; that is the subject of the next article, on planning ([Project Planning](/en/blog/project-planning-putting-it-all-together/)). And for a team to report an OKR at 0.3 without fear, it needs the kind of work environment discussed in the article on project execution ([Project Execution](/en/blog/project-execution-running-the-project/)). The question "what is success?" here picks up from the series opener's question, "why do projects fail?" ([Foundations of Project Management](/en/blog/foundations-of-project-management/)).

## Frequently asked questions

**How are OKRs different from SMART?** SMART is a set of criteria for writing a single goal; OKRs organize goals into a qualitative objective and a few measurable key results, scored each cycle. A good key result usually meets S, M, and T as well. The biggest difference is difficulty: SMART asks for achievable, while aspirational OKRs deliberately reach beyond it.

**Do stretch goals work?** In the two experiments by Gary et al. (2017), stretch goals did not raise average performance above moderate goals; they spread results out, with a few people doing very well and many giving up or playing it safe. They fit organizations that run many experiments and can tolerate failure.

**What counts as a good ROI?** There's no universal threshold. An ROI figure only means something with a time frame attached, and it should be compared with the organization's cost of capital; for projects that run several years, NPV and IRR give a more accurate picture (Graham & Harvey, 2001).

## References

Atkinson, R. (1999). Project management: Cost, time and quality, two best guesses and a phenomenon, its time to accept other success criteria. *International Journal of Project Management, 17*(6), 337–342. https://doi.org/10.1016/S0263-7863(98)00069-6

Bryson, J. M. (2004). What to do when stakeholders matter: Stakeholder identification and analysis techniques. *Public Management Review, 6*(1), 21–53. https://doi.org/10.1080/14719030410001675722

Campbell, D. T. (1979). Assessing the impact of planned social change. *Evaluation and Program Planning, 2*(1), 67–90. https://doi.org/10.1016/0149-7189(79)90048-X

Doerr, J. (2018). *Measure what matters*. Portfolio/Penguin.

Gary, M. S., Yang, M. M., Yetton, P. W., & Sterman, J. D. (2017). Stretch goals and the distribution of organizational performance. *Organization Science, 28*(3), 395–410. https://doi.org/10.1287/orsc.2017.1131

Google. (n.d.). *Google's OKR playbook*. What Matters. https://www.whatmatters.com/resources/google-okr-playbook

Graham, J. R., & Harvey, C. R. (2001). The theory and practice of corporate finance: Evidence from the field. *Journal of Financial Economics, 60*(2–3), 187–243. https://doi.org/10.1016/S0304-405X(01)00044-7

Grove, A. S. (1983). *High output management*. Random House.

Ika, L. A. (2009). Project success as a topic in project management journals. *Project Management Journal, 40*(4), 6–19. https://doi.org/10.1002/pmj.20137

Jugdev, K., & Müller, R. (2005). A retrospective look at our evolving understanding of project success. *Project Management Journal, 36*(4), 19–31. https://doi.org/10.1177/875697280503600403

Kanfer, R., & Ackerman, P. L. (1989). Motivation and cognitive abilities: An integrative/aptitude-treatment interaction approach to skill acquisition. *Journal of Applied Psychology, 74*(4), 657–690. https://doi.org/10.1037/0021-9010.74.4.657

Kerr, S. (1975). On the folly of rewarding A, while hoping for B. *Academy of Management Journal, 18*(4), 769–783. https://doi.org/10.2307/255378

Kleingeld, A., van Mierlo, H., & Arends, L. (2011). The effect of goal setting on group performance: A meta-analysis. *Journal of Applied Psychology, 96*(6), 1289–1304. https://doi.org/10.1037/a0024315

Latham, G. P., & Locke, E. A. (2006). Enhancing the benefits and overcoming the pitfalls of goal setting. *Organizational Dynamics, 35*(4), 332–340. https://doi.org/10.1016/j.orgdyn.2006.08.008

Locke, E. A., & Latham, G. P. (2002). Building a practically useful theory of goal setting and task motivation: A 35-year odyssey. *American Psychologist, 57*(9), 705–717. https://doi.org/10.1037/0003-066X.57.9.705

Locke, E. A., & Latham, G. P. (2009). Has goal setting gone wild, or have its attackers abandoned good scholarship? *Academy of Management Perspectives, 23*(1), 17–23. https://doi.org/10.5465/amp.2009.37008000

Locke, E. A., & Latham, G. P. (2019). The development of goal setting theory: A half century retrospective. *Motivation Science, 5*(2), 93–105. https://doi.org/10.1037/mot0000127

McGrath, S. K., & Whitty, S. J. (2018). Accountability and responsibility defined. *International Journal of Managing Projects in Business, 11*(3), 687–707. https://doi.org/10.1108/IJMPB-06-2017-0058

Mendelow, A. L. (1981). Environmental scanning: The impact of the stakeholder concept. In *ICIS 1981 Proceedings* (Article 20). Association for Information Systems. https://aisel.aisnet.org/icis1981/20

Mitchell, R. K., Agle, B. R., & Wood, D. J. (1997). Toward a theory of stakeholder identification and salience: Defining the principle of who and what really counts. *Academy of Management Review, 22*(4), 853–886. https://doi.org/10.2307/259247

Ordóñez, L. D., Schweitzer, M. E., Galinsky, A. D., & Bazerman, M. H. (2009). Goals gone wild: The systematic side effects of overprescribing goal setting. *Academy of Management Perspectives, 23*(1), 6–16. https://doi.org/10.5465/amp.2009.37007999

Rodden, K., Hutchinson, H., & Fu, X. (2010). Measuring the user experience on a large scale: User-centered metrics for web applications. In *Proceedings of the SIGCHI Conference on Human Factors in Computing Systems* (pp. 2395–2398). ACM. https://doi.org/10.1145/1753326.1753687

Schweitzer, M. E., Ordóñez, L., & Douma, B. (2004). Goal setting as a motivator of unethical behavior. *Academy of Management Journal, 47*(3), 422–432. https://doi.org/10.2307/20159591

Seijts, G. H., & Latham, G. P. (2001). The effect of distal learning, outcome, and proximal goals on a moderately complex task. *Journal of Organizational Behavior, 22*(3), 291–307. https://doi.org/10.1002/job.70

Serrador, P., & Turner, R. (2015). The relationship between project success and project efficiency. *Project Management Journal, 46*(1), 30–39. https://doi.org/10.1002/pmj.21468

Shenhar, A. J., Dvir, D., Levy, O., & Maltz, A. C. (2001). Project success: A multidimensional strategic concept. *Long Range Planning, 34*(6), 699–725. https://doi.org/10.1016/S0024-6301(01)00097-8

Sitkin, S. B., See, K. E., Miller, C. C., Lawless, M. W., & Carton, A. M. (2011). The paradox of stretch goals: Organizations in pursuit of the seemingly impossible. *Academy of Management Review, 36*(3), 544–566. https://doi.org/10.5465/amr.2008.0038

Stray, V., Moe, N. B., Vedal, H., & Berntzen, M. (2022). Using objectives and key results (OKRs) and Slack: A case study of coordination in large-scale distributed agile. In *Proceedings of the 55th Hawaii International Conference on System Sciences*. https://doi.org/10.24251/hicss.2022.883

Swann, C., Jackman, P. C., Lawrence, A., Hawkins, R. M., Goddard, S. G., Williamson, O., Schweickle, M. J., Vella, S. A., Rosenbaum, S., & Ekkekakis, P. (2023). The (over)use of SMART goals for physical activity promotion: A narrative review and critique. *Health Psychology Review, 17*(2), 211–226. https://doi.org/10.1080/17437199.2021.2023608

Turner, R., & Zolin, R. (2012). Forecasting success on large projects: Developing reliable scales to predict multiple perspectives by multiple stakeholders over multiple time frames. *Project Management Journal, 43*(5), 87–99. https://doi.org/10.1002/pmj.21289

What Matters. (n.d.). *OKR meaning, definition & examples*. https://www.whatmatters.com/faqs/okr-meaning-definition-example

Wood, R. E., Mento, A. J., & Locke, E. A. (1987). Task complexity as a moderator of goal effects: A meta-analysis. *Journal of Applied Psychology, 72*(3), 416–425. https://doi.org/10.1037/0021-9010.72.3.416
