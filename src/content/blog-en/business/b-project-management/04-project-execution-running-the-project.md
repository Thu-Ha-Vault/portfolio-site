---
title: >-
  Psychological Safety and the Tuckman Model: The Evidence Behind Effective
  Project Teams
type: article
tags:
  - article
  - business
  - project-management
  - psychological-safety
  - team-development
section: Business
folder: Business / B - Project Management
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Kinh doanh/BV - 04 - Project Execution -
  Running the Project (EN).md
url: /en/blog/project-execution-running-the-project/
topic: business
updated: '2026-12-01'
date: '2026-12-01'
status: draft
order: 4
lang: en
translationUrl: /blog/project-execution-running-the-project/
translationTitle: 'An toàn tâm lý và mô hình Tuckman: bằng chứng đằng sau nhóm dự án hiệu quả'
description: >-
  What psychological safety is, whether Tuckman's stages hold up, and the
  evidence for Project Aristotle and retrospectives, plus a PM checklist.
isIndex: false
---
Psychological safety is a shared belief within a team that the team is safe for interpersonal risk-taking, such as admitting a mistake, asking about something you don't know, or pushing back on an idea (Edmondson, 1999). Of the team tools usually taught to project managers, it has the strongest evidence base: one meta-analysis pooled 136 independent samples covering more than 22,000 individuals and nearly 5,000 teams (Frazier et al., 2017), although most of the data are correlational. The other tools sit at very different levels. Tuckman's 1965 model had only four stages; the fifth was added in 1977, at a point when just one of the 22 studies reviewed had directly tested the model. Google's Project Aristotle is an internal report that was never peer reviewed. Debriefs, a close relative of retrospectives, have a meta-analysis showing an average performance gain of roughly 20–25%.

This is the fourth review in the *Evidence-Based Project Management* series. It is written for new PMs, team leads, and anyone preparing for the CAPM or PMP, and it comes with an A–E evidence scale and a six-item checklist.

<div class="callout callout-note">
<p class="callout-title">Quick summary</p>

- Psychological safety is **associated with** learning behavior and team performance across many studies, but most of those studies are observational. Say "associated with," not "causes."
- Interventions to raise psychological safety have produced mixed results; a single workshop is unlikely to be enough.
- Tuckman is a useful shared vocabulary, not a law. Cite it correctly: Tuckman (1965) for the four stages, Tuckman & Jensen (1977) for adjourning.
- Project Aristotle is one company's internal evidence. Its findings point the same way as peer-reviewed research, but they can't replace it.
- Structured, facilitated retrospectives with action items are the part with the best quantitative data.

</div>

## 1. What psychological safety is

### 1.1. Two levels of definition

There are two ways to define psychological safety, and they live at different levels. At the **individual level**, it is a person's perception of the consequences of taking interpersonal risks at work (Edmondson & Lei, 2014). Google's re:Work site uses nearly the same wording when it presents the Project Aristotle results (re:Work Editorial Team, 2015). At the **team level**, Edmondson (1999) defines team psychological safety as a **shared** belief among members that the team is safe for interpersonal risk-taking.

The distinction has practical consequences. If psychological safety is a property of the team, a PM has to look at shared norms and at how the whole team reacts when someone admits a mistake. Asking each person "Do you feel comfortable?" isn't enough. Frazier et al. (2017) tested exactly this question with a homology assumption, comparing the size of the effects of antecedents and outcomes at the individual level with those at the team level.

The idea isn't new. According to Edmondson and Lei's (2014) review, organizational scholars discussed psychological safety as early as the 1960s in connection with organizational change; the concept then saw a "renaissance" starting in the 1990s and has been studied at the individual, team, and organizational levels. Kahn (1990) is a landmark for the individual-level line of work, placing psychological safety among the psychological conditions of personal engagement at work.

### 1.2. The original study: 51 teams in a manufacturing company

Edmondson (1999) built a model of team learning and tested it in a multimethod field study of 51 work teams in a manufacturing company, measuring antecedent, process, and outcome variables. Three main findings:

1. Team psychological safety was associated with **learning behavior**: seeking input, asking for feedback, experimenting, and discussing errors.
2. **Team efficacy** (the belief that the team can do the job) was not associated with learning behavior once psychological safety was controlled for.
3. Learning behavior **mediated** the relationship between psychological safety and team performance.

The paper also showed that team structures, such as context support and team leader coaching, together with shared beliefs, shape team outcomes.

```mermaid
flowchart TB
    A[Context support] --> C[Team psychological safety]
    B[Team leader coaching] --> C
    C --> D[Learning behavior]
    D --> E[Team performance]
    F[Team efficacy] -.->|not associated once PS is controlled| D
```

For a PM, the practical meaning is in the middle arrow. Psychological safety doesn't produce results directly. It opens the way for the learning behaviors a project team needs: flagging risks early, admitting an estimate was wrong, asking when a requirement is unclear.

<div class="callout callout-example">
<p class="callout-title">Learning behavior on a project (hypothetical scenario)</p>

In week three of a software rollout, an engineer realizes the payment-integration module will take twice as long as estimated. On a team with low psychological safety, that person might stay quiet and work overtime, hoping to catch up; the PM finds out only when the delivery milestone has already slipped. On a team with high psychological safety, the problem comes up at the next day's stand-up, and the team discusses cutting scope or reordering work. The two teams may be equally strong technically. The difference is how fast bad news travels upward.

</div>

### 1.3. The synthesized evidence

Frazier et al. (2017) pooled 136 independent samples, representing more than 22,000 individuals and nearly 5,000 teams, to map how psychological safety relates to its antecedents and outcomes. The paper also extends the literature in four directions: it compares effect sizes across antecedents; tests whether psychological safety predicts task performance and organizational citizenship behavior (OCB) beyond good relationships with leaders and work engagement; checks whether study design and national culture change the results; and compares the individual and team levels. The specific correlation coefficients are in the full text; this article doesn't repeat any figure it hasn't checked against the original tables.

Newman, Donohue, and Eva (2017) published a systematic review the same year, a sign that the literature had grown large enough to be synthesized both quantitatively and systematically.

One study close to the project setting is Bradley et al. (2012), with 117 project teams. Their finding: psychological safety climate **moderates** the relationship between task conflict (disagreement about the work) and performance. When psychological safety is high, task conflict is positively related to performance. Arguing about how to do the work can help. The condition is that people on the team aren't afraid of being punished for arguing.

### 1.4. Interventions: the evidence is still mixed

The next question is whether psychological safety can be raised at all. O'Donovan and McAuliffe (2020) systematically reviewed 14 interventions aimed at improving psychological safety, speaking up, and voice behavior in health care. The interventions fell into five groups, from education through simulation, video, case studies, and workshops to non-educational formats such as facilitation, forum play, and action research. Results were mixed; many studies lacked objective measures; and education alone struggled to change deeply ingrained speaking-up behavior. The authors recommend long-term, multi-component interventions. The review covers health care only, so applying it to corporate project teams is an extrapolation.

### 1.5. Reading the evidence at the right strength: bias, confounding, chance

Before treating an association between an "exposure" and an "outcome" as causal, a reader of observational research has to consider three other explanations: bias, confounding, and chance. Chance should be considered last, because bias can produce highly significant results that are still false (Grimes & Schulz, 2002). A confounder must meet all three criteria: it is associated with the outcome, it is associated with the exposure, and it is not an effect of the exposure, meaning it is not on the causal pathway (Jager et al., 2008).

Applied to project teams: **leader quality** could both raise psychological safety and directly raise performance. If you don't measure or control for it, psychological safety and performance will move together even though there is no causal link between them. The code below simulates that situation.

```python
import numpy as np
import pandas as pd

rng = np.random.default_rng(42)
n = 200  # 200 simulated project teams

# Leader quality (confounder): 0 = average, 1 = strong
leader = rng.integers(0, 2, n)
# A strong leader raises psychological safety (1–7 scale)...
ps = 4.0 + 1.2 * leader + rng.normal(0, 0.7, n)
# ...and raises performance directly. PS has NO effect of its own in this simulation.
perf = 60 + 10 * leader + rng.normal(0, 5, n)

df = pd.DataFrame({"leader": leader, "ps": ps, "perf": perf})

print("Raw PS–performance correlation:", round(df.ps.corr(df.perf), 2))
for g, sub in df.groupby("leader"):
    print(f"Within leader={g}: r =", round(sub.ps.corr(sub.perf), 2))

# Ordinary least squares regression
X1 = np.column_stack([np.ones(n), df.ps])
X2 = np.column_stack([np.ones(n), df.ps, df.leader])
b1 = np.linalg.lstsq(X1, df.perf, rcond=None)[0]
b2 = np.linalg.lstsq(X2, df.perf, rcond=None)[0]
print("PS coefficient, leader not controlled:", round(b1[1], 2))
print("PS coefficient, leader controlled:    ", round(b2[1], 2))

# Output:
# Raw PS–performance correlation: 0.48
# Within leader=0: r = 0.09
# Within leader=1: r = -0.1
# PS coefficient, leader not controlled: 3.69
# PS coefficient, leader controlled:     -0.05
```

The raw correlation is 0.48, enough to support a headline like "psychologically safe teams perform better." Once you split by leader quality, the correlation within each stratum is close to zero, and the regression coefficient for psychological safety drops from 3.69 to −0.05.

![Simulated data for 200 teams: the dashed line is the pooled relationship](/vault-assets/bv-04-project-execution-running-the-project-3-en-7e6798f6.webp)
*Figure 3. Simulated data for 200 teams: the dashed line is the pooled relationship; within each leader group, the relationship is nearly flat.*

The simulation doesn't claim that real studies are confounded this way. Edmondson (1999) did measure leader coaching, and Frazier et al. (2017) tested effects beyond the relationship with leaders. It only shows why you should ask "what was controlled for?" before reading a correlation. The second issue is cross-sectional design. Temporal sequence is one criterion that supports a causal link (Grimes & Schulz, 2002), but when both variables are measured at the same time, you can't tell which came first. A team that performs well may feel safe **because** it performs well. The third issue is that most of this research is observational rather than randomized, and intervention studies are few, with mixed results (O'Donovan & McAuliffe, 2020). So the claim at the right strength is "teams with high psychological safety **tend to** show more learning behavior and higher performance," not "psychological safety **increases** performance."

### 1.6. What a PM can do

The current evidence points in three directions. First, leader coaching and context support go together with psychological safety (Edmondson, 1999), so time spent coaching is part of a PM's job, not a side task. Second, invite disagreement about the work, paired with ground rules for respect, because task conflict is positively related to performance only when psychological safety is high (Bradley et al., 2012). Third, building psychological safety is long-term, multi-component work (O'Donovan & McAuliffe, 2020).

In practice, the small moves usually recommended include asking "Who sees a gap in this plan?" instead of "Everyone agree?"; having the PM be the first to name where they're unsure or were wrong; talking one-on-one before a meeting with people who rarely speak up, so they have time to prepare their views; and shielding the team from outside pressure when it reports bad news. These fit the mechanism in Edmondson's (1999) model, but this review found no controlled studies testing each one on its own. Treat them as hypotheses to try, then watch whether bad news starts surfacing faster.

Psychological safety also doesn't mean being lenient. Edmondson's (1999) definition is about the interpersonal risk of speaking up; it says nothing about lowering work standards. A team can be safe to speak up and still be held to high standards for results. Without the second, a team gets comfortable without improving; without the first, it works under pressure but hides mistakes. Edmondson (2018) wrote a practitioner book on the topic; it is level E on the scale below, more useful for ideas than for evidence.

## 2. The evidence scale used in this article

"Research shows" statements in project management materials often don't say which research. This article uses five levels:

| Level | Type of source | Examples in this article |
| --- | --- | --- |
| A | Meta-analysis or systematic review | Frazier et al. (2017); Newman et al. (2017); Tannenbaum & Cerasoli (2013); O'Donovan & McAuliffe (2020) |
| B | Peer-reviewed empirical study | Edmondson (1999); Gersick (1988); Bradley et al. (2012); Woolley et al. (2010) |
| C | Narrative review or theoretical model | Tuckman (1965); Tuckman & Jensen (1977); Bonebright (2010); Edmondson & Lei (2014) |
| D | Internal corporate report, press coverage | re:Work (2015) on Project Aristotle |
| E | Practitioner books and articles | Conger (1998); Bacon (2011); Edmondson (2018); the postmortem chapter of the SRE book |

The scale is a reading tool, not a ranking of truth. A meta-analysis that pools only cross-sectional studies still carries every limitation of cross-sectional studies, and a practitioner article can contain good advice. This article is a narrative review, not a systematic review: sources were chosen deliberately, with priority given to classic papers and reviews, and were verified through Crossref, OpenAlex, and the original pages.

## 3. The Tuckman model: four stages, then five

### 3.1. The original 1965 paper

Tuckman (1965) published a review of about 50 articles on small-group development in *Psychological Bulletin*, organized by setting: therapy groups, T-groups (human relations training groups), natural groups, and laboratory groups. From that review he proposed four stages: forming, storming, norming, and performing. It is a model drawn from a literature review, not the result of a study that followed project teams. Most of the groups in the reviewed papers were therapy groups and T-groups.

### 3.2. The 1977 revisit and the adjourning stage

Twelve years later, Tuckman and Jensen (1977) reviewed 22 studies published after the 1965 paper. Only one of them set out to directly test the four-stage hypothesis. After the review, the two authors added a fifth stage, **adjourning**, and called for more empirical research. So when you refer to "Tuckman's five stages," the correct citation is Tuckman (1965) for the first four and Tuckman and Jensen (1977) for adjourning.

![Key milestones in group development models, 1965–2010](/vault-assets/bv-04-project-execution-running-the-project-1-en-abed7142.webp)
*Figure 1. Key milestones in group development models, 1965–2010.*

### 3.3. Why the model caught on

Bonebright (2010) traces the model's 40-year history and shows that it became popular among human resource development (HRD) practitioners first and only later in academia. Its influence reflects the context: teams were becoming more important at work while applied research was scarce. The four words rhyme and are easy to draw as a staircase. That helped the model spread, but it doesn't make it any more accurate.

### 3.4. Gersick: teams with deadlines follow a different rhythm

Gersick (1988) followed 8 real teams with deadlines through their entire life cycles. The teams did not move through a universal sequence of stages. Instead, they followed a pattern of **punctuated equilibrium**: relatively inert phases broken up by sudden transitions. Progress was triggered more by the team's awareness of time and deadlines than by the amount of work completed.

![Conceptual illustration: Tuckman as a staircase of stages (adjourning added in 1977)](/vault-assets/bv-04-project-execution-running-the-project-2-en-6e905979.webp)
*Figure 2. Conceptual illustration: Tuckman as a staircase of stages (adjourning added in 1977); Gersick as two phases with a transition around the midpoint of the life cycle.*

For a PM, the concrete takeaway is that mid-project milestones and midpoint reviews are good moments to intervene. A retrospective placed at the middle of a project may coincide with the point when the team is most ready to change how it works.

### 3.5. Later measurement work

Miller (2003) developed a retrospective questionnaire to measure Tuckman's stages and reported evidence of reliability and content validity. It is a measurement tool, not evidence that every team goes through the stages in the prescribed order.

### 3.6. Using Tuckman at the right strength

Tuckman is useful as a **shared vocabulary** ("the team is storming") and as a **checklist** of what a PM should do at each point: clarify roles and goals when the team is new, deal with conflict when it shows up, standardize processes once the team settles, and wrap up and recognize contributions when the project closes. The model shouldn't be used to predict which stage a team will be in during which week. And storming isn't always bad: task conflict can be positively related to performance when psychological safety is high (Bradley et al., 2012).

<div class="callout callout-example">
<p class="callout-title">A 12-week project through two models (hypothetical scenario)</p>

A five-person team is building a website for a retail chain on a 12-week deadline. For the first two weeks, everyone is polite and asks a lot of questions about roles: a textbook picture of forming, and the PM's job is to make clear who decides what. In week four, the designer and the developer disagree about the scope of the product pages. If the PM treats this as "storming that has to be stamped out," a useful debate about the work may get pushed underground. By week six, right around the midpoint, the team realizes only half the time is left and changes course entirely: two features get cut and the work is redistributed. That shift matches Gersick's (1988) description better than a linear staircase. A midpoint review scheduled for week six helps the shift happen on purpose rather than in a panic.

</div>

A common mistake with Tuckman is labeling people ("he's storming") instead of the state of the team, and treating "not yet performing" as the PM's failure. Another is skipping adjourning: the project closes with no wrap-up and no recognition of contributions, so lessons never carry over to the next project.

## 4. Project Aristotle: what kind of evidence, at what level

### 4.1. What Google published

Most of the public information about Project Aristotle is on the re:Work page "Understand team effectiveness" (re:Work Editorial Team, 2015). The page says it was first published in 2015 and carries an editor's note explaining that the content is based on Project Oxygen (2011) and Project Aristotle (2016) and is kept as an archival record. According to the page:

- The sample was **180 teams**: 115 engineering project teams and 65 sales teams, including both high- and low-performing teams.
- Effectiveness was measured with **four measures**: ratings by senior executives, by team leads, and by team members, plus sales performance against quarterly quota. The page itself acknowledges that the qualitative ratings are subjective.
- The researchers ran **more than 35 statistical models** on hundreds of variables, drawing on interviews with leaders and more than 250 items from an internal survey.
- Five factors, in the order the page presents them: **psychological safety, dependability, structure and clarity, meaning,** and **impact**. A sample survey item for psychological safety: "If I make a mistake on our team, it is not held against me."
- Several variables were **not** significantly related to team effectiveness **at Google**: colocation, consensus-driven decision making, extroversion, individual performance, workload, seniority, team size, and tenure. The page notes they may matter elsewhere.

### 4.2. Rating the evidence

Project Aristotle is **level D**. No accompanying peer-reviewed paper, technical report, or public dataset could be found, and the page reports no effect sizes or confidence intervals. Three of the four effectiveness measures are subjective ratings by people inside the company, so they are open to the halo effect: a team seen as good may get high marks on everything. The sample is one company with a distinctive workforce. The page says the factors are listed "in order of importance" but doesn't state the statistical criterion used to rank them. The story has been retold widely in the press; popularity doesn't raise the level of evidence.

None of this means the findings are wrong. It means readers can't check the findings for themselves and don't know how far they hold outside Google. The list of eight "unrelated" variables is a clear example. Using it to conclude that "team size doesn't matter" for a construction crew or a hospital goes further than the data allow; the re:Work page itself makes the same caveat.

### 4.3. Comparing with peer-reviewed research

Google's findings point **in the same direction** as Edmondson (1999) and Frazier et al. (2017), so they can serve as convergent evidence as long as they're labeled at the right level. Woolley et al. (2010) supply another piece: in two studies with 699 people working in groups of two to five, the authors found a "collective intelligence" factor (the c factor) that explained group performance across many kinds of tasks. This factor was not strongly correlated with the average or highest intelligence of group members. It was correlated with average social sensitivity, equality in conversational turn-taking, and the proportion of women in the group. That is peer-reviewed evidence close to the idea that how a team works matters more than who is on it.

At the review level, Mathieu et al. (2008) surveyed team effectiveness research from 1997 to 2007 within an input–mediator–outcome framework that accounts for time. Kozlowski and Ilgen (2006) synthesized more than 50 years of research on teams' cognitive, motivational-affective, and behavioral processes, along with the "levers" for intervention, and concluded that a science of team effectiveness was taking shape. Hackman (2002) discusses the conditions that help teams work well in a book.

**Table 1. Project Aristotle's five factors and the closest peer-reviewed research**

| Factor (re:Work) | Closest peer-reviewed research | Level | Notes |
| --- | --- | --- | --- |
| Psychological safety | Edmondson (1999); Frazier et al. (2017); Bradley et al. (2012) | A–B | Mostly correlational |
| Dependability | No matching study checked in this article | D | re:Work source only |
| Structure and clarity | Team effectiveness reviews (Mathieu et al., 2008; Kozlowski & Ilgen, 2006) | C | No specific findings cited yet |
| Meaning | Not checked | D | re:Work source only |
| Impact | Not checked | D | re:Work source only |

## 5. Retrospectives and blameless culture

### 5.1. What a retrospective is

A retrospective is a session in which a team looks back on a period or an event to learn from it. A good retrospective serves three purposes: building the team, improving how people work together, and changing the process. It usually includes a timeline of events, lessons learned, and a list of action items, each with an owner. The [Agile Project Management](/en/blog/agile-project-management/) article covers the Sprint Retrospective in Scrum; this section covers the evidence.

### 5.2. The evidence: a meta-analysis of debriefs

In the research literature, the closest activity to a retrospective is the debrief, or after-action review. Tannenbaum and Cerasoli (2013) pooled 46 samples (N = 2,136) and found that, on average, debriefs improved effectiveness over control groups by about 25% (d = 0.67). Their conclusion: organizations can improve individual and team performance by roughly 20–25% with properly conducted debriefs. The effect was similar for teams and individuals, for simulated and real settings, and for medical and non-medical samples. It was stronger when there was **alignment** (a match among participants, focus, purpose, and level of measurement), and the authors noted the potential role of **facilitation** and **structure**.

An effect size of d = 0.67 can be translated into two numbers, assuming normal distributions:

```python
from math import erf, sqrt

def phi(x):
    """Cumulative distribution function of the standard normal distribution."""
    return 0.5 * (1 + erf(x / sqrt(2)))

d = 0.67
u3 = phi(d)              # share of the debrief group above the control-group mean
ps = phi(d / sqrt(2))    # probability a debriefed person outperforms a non-debriefed one
print(f"U3 = {u3:.2f}; probability of superiority = {ps:.2f}")
# Output: U3 = 0.75; probability of superiority = 0.68
```

About 75% of people or teams that debriefed scored above the control-group average, and if you pick a random pair, there's about a 68% chance the one that debriefed did better. Agile retrospectives and research debriefs are close but not identical, so applying this number to retrospectives is an extrapolation.

### 5.3. Blameless postmortems

The chapter "Postmortem Culture: Learning from Failure" in Google's *Site Reliability Engineering* book describes a blameless postmortem as one that identifies the contributing causes of an incident without blaming any individual or team, assuming that everyone had good intentions and did the right thing with the information they had at the time (Lunney & Lueder, 2016). The chapter notes that this culture originated in health care and aviation.

In theory, blamelessness is one way to institutionalize psychological safety: it lowers the interpersonal cost of reporting mistakes and so makes room for learning behavior (Edmondson, 1999; Edmondson & Lei, 2014). A small change in language, such as "We missed the testing step" instead of "You forgot to test," is a concrete example. The chapter itself is a practitioner source, level E.

### 5.4. Three common retrospective mistakes

The first mistake is **no action items**, or action items with no owner. The same problem then comes back at every session, and the team gradually treats the retrospective as a ritual. Tannenbaum and Cerasoli's (2013) finding on alignment suggests that a look-back session has to connect to action and to whatever gets measured afterward. One simple fix is to open each retrospective by reviewing the action items from the last one.

The second mistake is **no structure**: the meeting drifts wherever the loudest person takes it. A three-part template (what happened, in chronological order; why it happened, looking for contributing factors rather than someone to blame; what we'll do differently, who does it, and by when) already counts as structure in the meta-analysis's sense.

The third mistake is having **the facilitator also be the person who evaluates** team members. If the person running the session also writes everyone's year-end performance review, the cost of admitting a mistake goes up. For major incidents, bringing in a facilitator from outside the team is one way to lower that cost.

## 6. Influence and power

### 6.1. Conger and the art of persuasion

PMs often have to lead people who don't report to them. In "The Necessary Art of Persuasion" in *Harvard Business Review*, Conger (1998) argues that effective persuasion rests on four elements: establishing credibility, framing for common ground, providing vivid evidence, and connecting emotionally. The context of the article is that businesses increasingly run on cross-functional teams of peers, where unexplained orders are less and less accepted. It is a practitioner article (level E).

### 6.2. Research on influence tactics

The closest empirical research line is on influence tactics. Yukl and Falbe (1990) ran two studies with a new questionnaire, using reports from both agents and targets, and compared eight tactics by direction of influence: upward to bosses, downward to subordinates, and lateral to peers. Direction affected the **objective** of an influence attempt more than the tactic; how often the eight tactics were used was fairly similar across conditions, and consultation and rational persuasion were the two most used tactics in every direction.

Falbe and Yukl (1992) analyzed incidents from the **target's** point of view, coding nine tactics and classifying outcomes. Inspirational appeals and consultation were the most effective; pressure, legitimating, and coalition tactics were the least. Rational persuasion fell in between: used alone, it was moderately effective, and combined with "soft" tactics such as consultation, it did better (Falbe & Yukl, 1992). The most frequently used tactic isn't necessarily the most effective one.

**Table 2. Conger's four elements and the closest tactic**

| Conger (1998) | Closest tactic | Evidence status |
| --- | --- | --- |
| Establishing credibility | No direct tactic equivalent; close to expert power as a base of power | Inference |
| Framing for common ground | Consultation | Most used (Yukl & Falbe, 1990) |
| Providing vivid evidence | Rational persuasion | Most used (Yukl & Falbe, 1990); moderately effective alone, better combined with consultation (Falbe & Yukl, 1992) |
| Connecting emotionally | Inspirational appeal | Most effective (Falbe & Yukl, 1992) |

### 6.3. Sources of power

The classic framework is French and Raven's (1959) five bases of social power: reward, coercive, legitimate, referent, and expert. A PM without direct line authority usually lacks most of the first three and has to rely heavily on the last two: knowledge of the project and personal standing. Bacon's (2011) *The Elements of Power* is a practitioner book (level E) on power in leadership. When you come across lists of power sources in books like that, you can check them against French and Raven's framework to see which parts already rest on long-standing research.

<div class="callout callout-example">
<p class="callout-title">A request to a peer (hypothetical scenario)</p>

A PM needs the data team to prioritize a reporting dashboard before launch day. Instead of invoking "the boss already approved it" (legitimating) or sending reminder after reminder (pressure), the PM asks the data team lead how they would schedule things if two requests overlapped (consultation), shares numbers showing how many stores the dashboard will serve in the first week (rational persuasion), and spells out what an on-time launch means for both teams. This doesn't guarantee a yes. It matches the approach of pairing consultation with reasoned argument, which research shows works better than pressure or appeals to authority.

</div>

## 7. An effective-team checklist with evidence levels

**Table 3. Common claims and how to state them at the right strength**

| Common claim | More accurate version | Level | Source |
| --- | --- | --- | --- |
| "Tuckman proposed five stages" | Four stages in 1965; adjourning added in 1977 | C | Tuckman (1965); Tuckman & Jensen (1977) |
| "Every team goes through the stages" | Teams with deadlines may follow two phases and one transition | B | Gersick (1988) |
| "Google's research shows five factors" | Google's internal report on 180 teams, not peer reviewed | D | re:Work (2015) |
| "Psychological safety increases performance" | Psychological safety is associated with learning behavior and performance | A–B | Edmondson (1999); Frazier et al. (2017) |
| "One workshop is enough" | Interventions show mixed results; they should be long-term and multi-component | A | O'Donovan & McAuliffe (2020) |
| "Retrospectives are just a ritual" | Debriefs raise performance by roughly 20–25% on average | A | Tannenbaum & Cerasoli (2013) |

Six things for a PM to do:

1. At the start of the project, clarify roles and goals (Tuckman, 1965; re:Work Editorial Team, 2015).
2. Invite disagreement about the work, with ground rules for respect (Bradley et al., 2012).
3. Schedule a midpoint review as a turning point (Gersick, 1988).
4. Run structured, facilitated retrospectives with action items and named owners (Tannenbaum & Cerasoli, 2013; Lunney & Lueder, 2016).
5. Treat psychological safety as long-term work (O'Donovan & McAuliffe, 2020).
6. When you need to influence people outside your authority, lead with consultation combined with evidence-based reasoning; avoid pressure, appeals to authority, and coalitions (Yukl & Falbe, 1990; Falbe & Yukl, 1992).

Research gaps: there is little research on psychological safety in project teams in Vietnam and Southeast Asia, and few controlled intervention studies in corporate project settings.

## 8. Frequently asked questions

**Is the Tuckman model still valid?** It's a useful descriptive framework, not a tested law: of the 22 studies Tuckman and Jensen (1977) reviewed, only one directly tested the model. For teams with deadlines, Gersick's (1988) two-phase model is based on more direct observational data.

**Who added the adjourning stage?** Tuckman and Jensen (1977). The 1965 paper had only the first four stages.

**Does psychological safety mean being lenient?** No. The definition is only about the interpersonal risk of speaking up, not about lowering work standards (Edmondson, 1999).

**Can you measure psychological safety on your team?** Edmondson (1999) used a survey scale. If you want to measure it, use a published scale rather than writing your own questions, keep responses anonymous, and remember that a single cross-sectional survey only tells you where things stand at that moment.

**How often should you hold retrospectives?** The debrief research doesn't set a standard frequency. In Scrum, the Sprint Retrospective is the event that closes each Sprint (see [Agile Project Management](/en/blog/agile-project-management/)); outside Agile, the project midpoint and the aftermath of an incident are two moments with clear reasons behind them.

## 9. Conclusion

The familiar team toolkit of project management mixes very different levels of evidence but is usually presented as if they were all equal. Psychological safety has the firmest footing: a definition at two levels, a measurement scale, and a meta-analysis covering nearly 5,000 teams. The data are still mostly correlational, so the right phrasing is "associated with," not "causes." Tuckman is a shared vocabulary, not a law. Project Aristotle is one company's internal evidence; the next time you hear "Google's research shows," ask where that research was published.

If you do just one thing next week, pull up the notes from your team's most recent retrospective. Were there action items? Did each one have an owner's name on it? Did anyone revisit that list at the next session? Retrospectives, understood as debriefs, are the part of this article with the best quantitative data, and all three of those conditions are within a PM's control.

Other topics from the execution phase, such as quality management, DMAIC, and PDCA, are covered in [Foundations of Project Management](/en/blog/foundations-of-project-management/); project closing is covered in [Capstone](/en/blog/capstone-applying-project-management-in-the-real-world/).

## References

Bacon, T. R. (2011). *The elements of power: Lessons on leadership and influence*. AMACOM.

Bonebright, D. A. (2010). 40 years of storming: A historical review of Tuckman's model of small group development. *Human Resource Development International, 13*(1), 111–120. https://doi.org/10.1080/13678861003589099

Bradley, B. H., Postlethwaite, B. E., Klotz, A. C., Hamdani, M. R., & Brown, K. G. (2012). Reaping the benefits of task conflict in teams: The critical role of team psychological safety climate. *Journal of Applied Psychology, 97*(1), 151–158. https://doi.org/10.1037/a0024200

Conger, J. A. (1998, May–June). The necessary art of persuasion. *Harvard Business Review*. https://hbr.org/1998/05/the-necessary-art-of-persuasion

Edmondson, A. (1999). Psychological safety and learning behavior in work teams. *Administrative Science Quarterly, 44*(2), 350–383. https://doi.org/10.2307/2666999

Edmondson, A. C. (2018). *The fearless organization: Creating psychological safety in the workplace for learning, innovation, and growth*. Wiley.

Edmondson, A. C., & Lei, Z. (2014). Psychological safety: The history, renaissance, and future of an interpersonal construct. *Annual Review of Organizational Psychology and Organizational Behavior, 1*, 23–43. https://doi.org/10.1146/annurev-orgpsych-031413-091305

Falbe, C. M., & Yukl, G. (1992). Consequences for managers of using single influence tactics and combinations of tactics. *Academy of Management Journal, 35*(3), 638–652. https://doi.org/10.2307/256490

Frazier, M. L., Fainshmidt, S., Klinger, R. L., Pezeshkan, A., & Vracheva, V. (2017). Psychological safety: A meta-analytic review and extension. *Personnel Psychology, 70*(1), 113–165. https://doi.org/10.1111/peps.12183

French, J. R. P., Jr., & Raven, B. (1959). The bases of social power. In D. Cartwright (Ed.), *Studies in social power* (pp. 150–167). Institute for Social Research, University of Michigan. https://cdn.isr.umich.edu/pubFiles/historicPublications/THEBASESOFSOCIALPOWER_1565_.PDF

Gersick, C. J. G. (1988). Time and transition in work teams: Toward a new model of group development. *Academy of Management Journal, 31*(1), 9–41. https://doi.org/10.2307/256496

Grimes, D. A., & Schulz, K. F. (2002). Bias and causal associations in observational research. *The Lancet, 359*(9302), 248–252. https://doi.org/10.1016/S0140-6736(02)07451-2

Hackman, J. R. (2002). *Leading teams: Setting the stage for great performances*. Harvard Business School Press.

Jager, K. J., Zoccali, C., MacLeod, A., & Dekker, F. W. (2008). Confounding: What it is and how to deal with it. *Kidney International, 73*(3), 256–260. https://doi.org/10.1038/sj.ki.5002650

Kahn, W. A. (1990). Psychological conditions of personal engagement and disengagement at work. *Academy of Management Journal, 33*(4), 692–724. https://doi.org/10.2307/256287

Kozlowski, S. W. J., & Ilgen, D. R. (2006). Enhancing the effectiveness of work groups and teams. *Psychological Science in the Public Interest, 7*(3), 77–124. https://doi.org/10.1111/j.1529-1006.2006.00030.x

Lunney, J., & Lueder, S. (2016). Postmortem culture: Learning from failure. In B. Beyer, C. Jones, J. Petoff, & N. R. Murphy (Eds.), *Site reliability engineering: How Google runs production systems*. O'Reilly Media. https://sre.google/sre-book/postmortem-culture/

Mathieu, J., Maynard, M. T., Rapp, T., & Gilson, L. (2008). Team effectiveness 1997–2007: A review of recent advancements and a glimpse into the future. *Journal of Management, 34*(3), 410–476. https://doi.org/10.1177/0149206308316061

Miller, D. L. (2003). The stages of group development: A retrospective study of dynamic team processes. *Canadian Journal of Administrative Sciences, 20*(2), 121–134. https://doi.org/10.1111/j.1936-4490.2003.tb00698.x

Newman, A., Donohue, R., & Eva, N. (2017). Psychological safety: A systematic review of the literature. *Human Resource Management Review, 27*(3), 521–535. https://doi.org/10.1016/j.hrmr.2017.01.001

O'Donovan, R., & McAuliffe, E. (2020). A systematic review exploring the content and outcomes of interventions to improve psychological safety, speaking up and voice behaviour. *BMC Health Services Research, 20*, Article 101. https://doi.org/10.1186/s12913-020-4931-2

re:Work Editorial Team. (2015). *Understand team effectiveness*. Google re:Work. https://rework.withgoogle.com/intl/en/guides/understand-team-effectiveness

Tannenbaum, S. I., & Cerasoli, C. P. (2013). Do team and individual debriefs enhance performance? A meta-analysis. *Human Factors, 55*(1), 231–245. https://doi.org/10.1177/0018720812448394

Tuckman, B. W. (1965). Developmental sequence in small groups. *Psychological Bulletin, 63*(6), 384–399. https://doi.org/10.1037/h0022100

Tuckman, B. W., & Jensen, M. A. C. (1977). Stages of small-group development revisited. *Group & Organization Studies, 2*(4), 419–427. https://doi.org/10.1177/105960117700200404

Woolley, A. W., Chabris, C. F., Pentland, A., Hashmi, N., & Malone, T. W. (2010). Evidence for a collective intelligence factor in the performance of human groups. *Science, 330*(6004), 686–688. https://doi.org/10.1126/science.1193147

Yukl, G., & Falbe, C. M. (1990). Influence tactics and objectives in upward, downward, and lateral influence attempts. *Journal of Applied Psychology, 75*(2), 132–140. https://doi.org/10.1037/0021-9010.75.2.132
