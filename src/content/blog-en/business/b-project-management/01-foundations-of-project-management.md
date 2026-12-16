---
title: 'Evidence-Based Project Management: Failure Rates, Matrix Structures, and PMOs'
type: article
tags:
  - article
  - business
  - project-management
  - evidence-based-management
  - project-failure
section: Business
folder: Business / B - Project Management
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Kinh doanh/BV - 01 - Foundations of
  Project Management (EN).md
url: /en/blog/foundations-of-project-management/
topic: business
updated: '2026-11-29'
date: '2026-11-29'
status: draft
order: 1
lang: en
translationUrl: /blog/foundations-of-project-management/
translationTitle: 'Quản lý dự án dựa trên bằng chứng: tỷ lệ thất bại, cấu trúc ma trận và PMO'
description: >-
  Where does "48% of projects are late" come from? An evidence review of project
  failure rates, the value of project management, matrix structures, and PMOs.
isIndex: false
---
The trio "48% of projects finish late, 43% go over budget, 31% miss their goals" matches the Project Management Institute's (PMI) *Pulse of the Profession 2018* survey, not any dataset measured on projects. Those figures are the complements of average rates that 4,455 practitioners **estimated** for the projects in their own organizations (PMI, 2018), so they reflect how the profession perceives itself more than actual failure rates. This review sets that trio beside peer-reviewed research on the CHAOS figures, on the value of project management, on matrix structures (546 projects), and on project management offices (500 PMOs). It is written for people new to project management or studying for the CAPM, for new PMs, and for data analysts; the Python and SQL code lets you check an "on-time" metric yourself.

<div class="callout callout-note">
<p class="callout-title">Key takeaways</p>

- 48/43/31 are the complements of 52% on time, 57% within budget, and 69% meeting goals in Pulse 2018: respondents' average estimates, not measurements of projects.
- "87.7 million people" is a model projection for 11 countries through 2027, and it includes jobs where project management is only part of the work.
- There is evidence that project management creates value, but that value is multidimensional and depends on context; no general figure like "saves X%" exists.
- "Matrix" covers a whole range of structures: the project matrix is linked to good outcomes, the functional matrix to weaker ones.
- PMOs vary enormously; researchers have not reached consensus on what PMOs do or what they are worth.

</div>

## 1. Definitions: projects, programs, portfolios, and the project life cycle

### 1.1. Projects, programs, and portfolios

According to PMI (2021), a project is a **temporary** endeavor undertaken to create a **unique** product, service, or result. "Temporary" means it has a start and an end, not that it is short: a bridge that takes years to build is still a temporary endeavor. "Unique" separates projects from operations, which repeat on a cycle. Building version 1.0 of an app is a project; fixing bugs every week after launch is operations. Project management is the application of knowledge, skills, tools, and techniques to project activities to meet project requirements.

Two larger concepts often get mixed up with projects: programs and portfolios. A project aims at an output, a program aims at benefits, and a portfolio aims at strategy.

**Table 1.** Projects, programs, and portfolios as PMI (2021) uses the terms

| Level | What it is | Main objective | Example |
|---|---|---|---|
| Project | A temporary endeavor that creates a unique output | Deliver the output | Launch a dictionary app |
| Program | Related projects and activities managed in a coordinated way | Benefits that managing them separately would not achieve | A suite of language-learning apps sharing one account |
| Portfolio | Projects, programs, and operations managed as a group | The organization's strategic objectives | All of a company's product investments for the year |

### 1.2. The project life cycle and PMBOK 7

Many introductory materials use a four-phase life cycle: initiate, plan, execute, and close. Editions of the PMBOK Guide before the seventh organized knowledge into five process groups, with monitoring and controlling running alongside the others. The seventh edition (PMI, 2021) changed the approach. Instead of processes, it sets out 12 principles and 8 performance domains, and it treats the life cycle as a choice that depends on the development approach: predictive, adaptive, or hybrid. According to PMI's overview page (PMI, n.d.), the newer eighth edition keeps the framework of principles and domains but trims their number; this article uses the seventh edition because that is the one most existing research cites.

### 1.3. Project success has many dimensions

Drawing on data from 127 projects in Israel, Shenhar et al. (2001) proposed at least four dimensions of project success: project efficiency (on time, on budget), impact on the customer, direct business and organizational success, and preparing for the future. The authors treat defining success as a strategic decision, because the weight of each dimension shifts with the type of project and the point in time when it is assessed. A product that ships three months late but wins the market can be more successful than one that ships on time and that nobody uses. Keep this in mind for Section 2: "late" and "over budget," however well measured, only touch the first dimension.

## 2. Where do "48% late, 43% over budget, 31% missed goals" come from?

### 2.1. Tracing the source: Pulse 2018, not 2017

PMI publishes its *Pulse of the Profession* survey every year, and the 48/43/31 trio usually gets quoted without a year. The quickest way to find out which year it belongs to is to open each report's appendix and compute the complements. The 2017 and 2018 reports ask the same question, roughly: "In your estimation, what percentage of projects completed within your organization in the past 12 months…" met their goals, finished within budget, finished on time, experienced scope creep, or were deemed failures.

The Pulse 2017 appendix, labeled *Mean Percentages*: met goals 69%, within budget 57%, on time 51%, scope creep 49%, deemed failures 14% (PMI, 2017a, p. 20). The complement of "on time" is 49%, not 48%. The Pulse 2018 appendix, global total column: met goals 69%, within budget 57%, on time 52%, scope creep 52%, deemed failures 15%, and an average of 32% of the budget lost when a project fails (PMI, 2018, p. 25). The complements come out to exactly 31%, 43%, and 48%. The familiar trio belongs to **Pulse 2018**.

![Share of projects completed in the past 12 months, by respondents' average estimates, Pulse 2017 and 2018](/vault-assets/bv-01-foundations-of-project-management-1-en-d2375ff6.webp)
*Figure 1. Share of projects completed in the past 12 months, by respondents' average estimates, Pulse 2017 and 2018. Redrawn from the appendix tables (PMI, 2017a, p. 20; PMI, 2018, p. 25).*

### 2.2. What do these numbers actually measure?

**The unit of analysis is the respondent, not the project.** Each person estimates the rates for their own organization, and PMI reports the average of those estimates. Nobody counts projects.

**The sample is not a probability sample.** Pulse 2018 surveyed 4,455 project practitioners, 447 senior executives, and 800 PMO directors (PMI, 2018); Pulse 2017 surveyed 3,234, 200, and 510 (PMI, 2017a). The reports do not describe random sampling from a defined population. People who answer a professional association's survey tend to be interested in project management and part of the association's network, a textbook setup for selection bias.

**Sampling error is not the main problem.** Suppose this were a simple random sample with n = 4,455. The 95% margin of error for a proportion, in the worst case of p = 0.5, would be:

$$\text{MOE} = 1.96 \times \sqrt{\frac{0.5 \times 0.5}{4455}} \approx 0.0147$$

That is roughly ±1.5 percentage points. Such a small number feels precise, but the formula only holds when the sample is random and the measure is unbiased. A large sample shrinks random error; it does nothing to bias. If 4,455 people all estimate in the same skewed direction, the average is still skewed, just very "confidently" so.

```python
import math

n = 4455
moe = 1.96 * math.sqrt(0.5 * 0.5 / n)   # worst case p = 0.5
print(f"95% margin of error: ±{moe * 100:.2f} percentage points")   # ±1.47
```

**An average of estimates.** The mean is sensitive to extreme values, while the median is more robust (Bruce & Bruce, 2017). The mean tells you what the average respondent thinks, but nothing about the distribution: how many organizations almost always finish on time and how many almost always run late.

**There is no standard definition of "on time."** Against the original plan or a re-baselined one? Does one day late count as late? Are projects canceled midway included? Each respondent applies a personal definition. In Section 2.5, the choice of denominator alone pulls the on-time rate of a single project from 83% down to 33%.

**Conflict of interest.** PMI is a professional association and also issues the PMP and CAPM certifications. That does not make its numbers wrong, and PMI publishes both its questions and its sample sizes, but independent verification is still needed.

### 2.3. "Trillions of dollars wasted": a two-step extrapolation

Pulse 2018 estimates that 9.9% of every dollar invested in projects is wasted because of poor project performance, or $99 million for every $1 billion (PMI, 2018, p. 2). Scaled up to total global capital investment, the report arrives at roughly $2 trillion a year, with a note citing the Brightline Initiative as the source. The report also says the waste rate fell from 13.5% in 2013 to 9.9% (p. 3). Pulse 2017 used a figure of $97 million per $1 billion (PMI, 2017a).

So the $2 trillion is a rate estimated from a self-report survey, multiplied by a global investment total taken from another source. The report does not lay out the extrapolation in full, so the safe way to cite it is "a PMI estimate based on the Brightline Initiative," not as an economic statistic. The report attributes the waste to poor project performance in general; pinning all of it on "poor project management" is a further step of interpretation.

### 2.4. Lessons from the debate over the CHAOS report

The Standish Group's 1994 CHAOS report stated that only 16% of software projects succeeded and that costs overran by 189% on average, two figures that were quoted for years. Jørgensen and Moløkken-Østvold (2006) re-examined the 189% figure and concluded it was probably much too high to represent typical software projects of the 1990s; continuing to use it as a benchmark could lead to poor estimation decisions. Eveleens and Verhoef (2010) identified four problems with the Standish definition of success: it rests only on the accuracy of cost, time, and functionality estimates; the measure is one-sided; it encourages distorted estimates; and it aggregates data with unknown bias. Applying that definition to 5,457 forecasts from 1,211 real projects, they found that the Standish figures did not reflect reality. Glass (2006) asked bluntly whether the report really describes a "software crisis."

Change management offers a similar case. Hughes (2011) examined five sources that published the claim that "70% of organizational change initiatives fail" and found no valid, reliable empirical evidence for it. The pattern is the same: a round number that serves a crisis argument gets repeated so often that nobody goes back to the source.

None of this means projects don't run late or over budget. Flyvbjerg (2014) compiled data **measured on real projects** for megaprojects and called the recurring pattern the "iron law of megaprojects": over budget, over time, over and over again. The issue is the type of evidence. The question "how far off are projects?" needs measured data; a self-report survey only answers "how do people in the field perceive it?" Why projects run late is covered in depth in the article on [project planning](/en/blog/project-planning-putting-it-all-together/).

### 2.5. Worked example: one dataset, three denominators

The definitional problem that Eveleens and Verhoef raised shows up right on the schedule tracker of a small project. The example below uses **simulated data**: 12 tasks from an app project, with a data cutoff of March 1, 2026. Each task has a level (a *Main* milestone or a *Sub* task), a due date, a completion date (if any), and a status. What percentage of the project is "on time"? There are at least three reasonable answers:

1. **Method A**: count only finished tasks that have both dates. The most common choice, because it is easy to compute.
2. **Method B**: count every task that is already due, including unfinished ones (counted as late) and ones marked "done" but missing a completion date (which cannot be shown to be on time).
3. **Method C**: like B, but only for main milestones, because sponsors care more about milestones than subtasks.

```python
import io, sqlite3, unicodedata
import pandas as pd

# Simulated data: 12 tasks from a small project, data cutoff 2026-03-01
# Status values are in Vietnamese: "Đã hoàn thành" = done, "Đang thực hiện" = in progress, "Chưa bắt đầu" = not started
csv = """task,level,due,done,status
T01,Main,2026-01-10,2026-01-09,Ðã hoàn thành
T02,Sub,2026-01-15,2026-01-14,Ðã hoàn thành
T03,Sub,2026-01-20,2026-01-20,Ðã hoàn thành
T04,Sub,2026-01-25,2026-01-24,Ðã hoàn thành
T05,Main,2026-02-01,,Đang thực hiện
T06,Sub,2026-02-05,2026-02-04,Đã hoàn thành
T07,Sub,2026-02-10,2026-02-15,Đã hoàn thành
T08,Sub,2026-02-15,,Đã hoàn thành
T09,Main,2026-02-20,,Đang thực hiện
T10,Sub,2026-02-25,,Chưa bắt đầu
T11,Main,2026-03-10,,Chưa bắt đầu
T12,Sub,2026-03-15,,Chưa bắt đầu
"""
df = pd.read_csv(io.StringIO(csv), parse_dates=["due", "done"])

# Step 0: normalize status. "Ð" (U+00D0) looks like "Đ" (U+0110) but is a different character
print("Matches before normalizing:", (df["status"] == "Đã hoàn thành").sum())
df["status"] = (df["status"].str.replace("Ð", "Đ", regex=False)
                .map(lambda s: unicodedata.normalize("NFC", s).strip()))
print("Matches after normalizing:", (df["status"] == "Đã hoàn thành").sum())

cutoff = pd.Timestamp("2026-03-01")
on_time = df["done"].notna() & (df["done"] <= df["due"])

def rate(mask):
    n, d = int((on_time & mask).sum()), int(mask.sum())
    return f"{n}/{d} = {100 * n / d:.1f}%"

print("A. Finished tasks with both dates:", rate(df["done"].notna()))
print("B. All tasks already due:         ", rate(df["due"] <= cutoff))
print("C. Main milestones already due:   ", rate((df["due"] <= cutoff) & (df["level"] == "Main")))

# Method B in SQL (sqlite3 ships with Python)
con = sqlite3.connect(":memory:")
df.assign(due=df["due"].dt.date.astype(str),
          done=df["done"].dt.date.astype(str).where(df["done"].notna())).to_sql("tasks", con, index=False)
print(con.execute("""
    SELECT SUM(done IS NOT NULL AND done <= due) AS on_time,
           COUNT(*) AS due_tasks,
           ROUND(100.0 * SUM(done IS NOT NULL AND done <= due) / COUNT(*), 1) AS pct
    FROM tasks WHERE due <= '2026-03-01'
""").fetchone())
```

Output:

```text
Matches before normalizing: 3
Matches after normalizing: 7
A. Finished tasks with both dates: 5/6 = 83.3%
B. All tasks already due:          5/10 = 50.0%
C. Main milestones already due:    1/3 = 33.3%
(5, 10, 50.0)
```

![The "on-time" rate of the same project under three denominators, using simulated data for 12 tasks](/vault-assets/bv-01-foundations-of-project-management-2-en-42e70157.webp)
*Figure 2. The "on-time" rate of the same project under three denominators, using simulated data for 12 tasks.*

Same table, different denominator, and the on-time rate drops from 83% to 50% to 33%. Method A looks best because it ignores exactly the tasks that are in trouble. An overdue task that isn't finished has no completion date, so it quietly falls out of the denominator, a small-scale case of survivorship bias. Method C comes out lowest because two of the three main milestones are still open even though most subtasks are done; that is a question of the level of analysis. If a single project can be "83% on time" or "33% on time" depending on how you count, an average of thousands of respondents, each counting their own way, deserves even more caution.

<div class="callout callout-warning">
<p class="callout-title">An easy-to-miss data error</p>

Four rows in the sample data read "Ðã hoàn thành" (Vietnamese for "done") with Ð (U+00D0, the letter eth) instead of Đ (U+0110). The two look identical, so filtering on a hand-typed string matches 3 rows instead of 7. Normalize before you count, and document the normalization step; a documented cleaning workflow is covered in the article on [data cleaning](/en/blog/process-data-from-dirty-to-clean/).

</div>

## 3. "87.7 million": reading a labor market projection correctly

The second number that usually accompanies the "project management is short of people" argument comes from *Project Management Job Growth and Talent Gap 2017–2027*, prepared for PMI by Anderson Economic Group (AEG). It is the third such assessment, after the 2008 and 2012 editions, and it covers 11 countries: the United States and 10 other economies (PMI, 2017b, p. 8).

By 2027, employers will need 87.7 million people in project management-oriented roles (p. 2). In 2017 there were about 65.9 million (p. 6). That is a 33% increase (p. 4); the arithmetic checks out, since 87.7 / 65.9 ≈ 1.33, for a net gain of about 21.8 million people. Nearly 2.2 million new positions need to be filled each year (p. 6). The report also estimates that the talent gap could cost the surveyed countries $207.9 billion in GDP through 2027 (p. 2).

**87.7 million does not mean 87.7 million "project manager" job titles.** The report states that the figure includes jobs in which project management is a **full or partial** responsibility (p. 6). A construction coordination engineer or a marketing specialist running campaigns could both fall into this group. The number describes demand for a skill set, not open PM seats.

**This is a model projection, not a count.** The results depend on the model's assumptions, and the 8-page report does not lay out its methodology in full, so readers cannot test how sensitive the results are to those assumptions. Watch the arithmetic, too: 2.2 million a year is roughly 21.8 million spread evenly over 10 years. By that calculation, the two figures most likely describe the same net growth viewed per year, not two separate demands to be added together.

**Growth is uneven.** The report lists six sectors leading in project-oriented employment: manufacturing and construction; information services and publishing; finance and insurance; management and professional services; utilities; and oil and gas (p. 3). Healthcare in the United States is singled out with growth of 17%. The report has no figures for Vietnam, so using it to describe the Vietnamese job market stretches it beyond its scope.

## 4. What value does project management create? The academic evidence

The crisis argument follows a chain: many projects fail → waste is large → we need project management. Even if the first link holds, another link remains unproven: does project management actually **reduce** failure or **create** value? Familiar descriptions of the PM role, such as setting priorities, delegating, communicating with stakeholders, and clearing obstacles for the team, tell you what a PM does, not how much better the results are because of it.

### 4.1. Value that is hard to prove, even paradoxical

Thomas and Mullaly (2007) opened a large international research program on the value of project management with a blunt observation. Like total quality management (TQM), information systems, training, and human resource management, project management struggles to demonstrate concrete value to organizations, and that demonstration has so far proven elusive, even paradoxical. The paper presents the conceptual model and research design; the full results were published as a book by PMI itself (Thomas & Mullaly, 2008).

### 4.2. Linking project management performance to project success

Mir and Pinnington (2014) started from a paradox: project management processes, tools, and systems keep improving, yet according to the literature, project success has not improved much. They analyzed 154 questionnaires from project management practitioners at project-based organizations in the United Arab Emirates (UAE). Project management performance was measured with the PMPA framework (Project Management Performance Assessment); project success was measured with an adapted version of the multidimensional model of Shenhar et al. (2001). Correlation and multiple regression analysis showed that project management performance has a positive effect on project success.

This is supporting evidence, with clear limits. The sample comes from one country, and the authors themselves note the need for research elsewhere. Both variables were self-rated by the same respondents, which raises the risk of common method bias: someone who thinks their organization manages projects well is also inclined to see its projects as successful. A cross-sectional design does not support causal conclusions.

### 4.3. Value seen from several sides at once

Aubry and Hobbs (2011) did not look for a single value metric. They used the Competing Values Framework, a theoretical framework of organizational effectiveness, to analyze 11 case studies, and found multiple simultaneous, sometimes paradoxical, perspectives on how project management and PMOs contribute to organizational performance. The authors proposed a preliminary set of indicators to measure that contribution across several dimensions.

Putting it together: the evidence supports the view that project management **can** create value, and that this value is much broader than "on time, on budget" (Shenhar et al., 2001). But none of these studies yields a general figure like "project management saves X%." When you see a figure like that, ask: measured on which projects, compared with what control group?

## 5. Functional or matrix organization: which structure gives the PM authority?

### 5.1. A spectrum of options, not two boxes

The usual comparison puts two models side by side. In a functional organization, staff belong to specialist departments, the PM has little authority, and decisions go through the department heads' approval chain. In a matrix organization, staff report to both a department head and the PM, and the PM is said to have more autonomy.

In a classic *Business Horizons* article, Galbraith (1971) discussed matrix designs as a way to combine functional and project forms. According to the article's abstract, not every organization needs a pure matrix; the author describes options between the two poles and the factors that help choose among them. Later empirical research often uses five points along that spectrum:

```mermaid
flowchart TB
    A["Functional organization<br/>PM has almost no authority"] --> B["Functional matrix<br/>department head holds most authority, PM coordinates"]
    B --> C["Balanced matrix<br/>PM and department head share authority"]
    C --> D["Project matrix<br/>PM holds most authority, departments supply people"]
    D --> E["Project team<br/>dedicated project team, PM has full authority"]
```

*Figure 3. The spectrum of project organization structures and the PM's level of authority, synthesized from Galbraith (1971); the five points follow Larson and Gobeli (1989).*

### 5.2. Evidence from manager surveys

Larson and Gobeli (1987) observed that arguments for and against the matrix rested mostly on anecdote and often ignored the fact that there are many kinds of matrix. They surveyed 500 managers experienced in product development about the functional matrix, the balanced matrix, and the project matrix. The matrix was still the dominant approach, and the three types were used about equally, but **the project matrix was rated the most effective**.

Larson and Gobeli (1989) then ran a multivariate analysis of 546 development projects. Projects using a functional organization or a functional matrix were **less successful** than those using a balanced matrix, a project matrix, or a project team. The project matrix outperformed the balanced matrix on schedule and outperformed the project team on cost control.

Ford and Randolph (1992) reviewed the literature on cross-functional structures since 1976, bringing together the research streams on matrix organization and project management. They concluded that the advantages and disadvantages of these structures remain full of paradoxes and that the field badly needs more empirical research.

### 5.3. The upshot: ask "which kind of matrix?"

The statement "a matrix gives the PM more authority" is true only of the **project matrix**. In a **functional matrix**, the PM has little authority, has to request people from department heads, and gets weaker project results (Larson & Gobeli, 1989). This is also why the profession stresses influencing without authority: the skill compensates for a weak matrix rather than describing every matrix. Describing the matrix as both "giving the PM more autonomy" and "forcing the PM to negotiate with several managers" is contradictory unless you say which kind of matrix you mean.

This evidence has limits: it reflects the views of US managers in the late 1980s, and only for product development projects. Carrying those conclusions over wholesale to today's digital organizations, remote work, or product teams is not safe, and research on this topic since 2000 remains a gap.

## 6. PMOs: strategic hub or layer of bureaucracy?

### 6.1. What a PMO is, and why the question is hard

A project management office (PMO) is a unit within an organization responsible for standardizing and supporting project management. Popular descriptions assign PMOs strategic planning and governance, sharing best practices, setting common processes and tools, training, and directly supporting projects. That is a list of what PMOs should do, not necessarily what they actually do.

Hobbs and Aubry (2007) noted that PMOs had become a prominent feature of many organizations over the previous decade, yet understanding of the phenomenon was thin: there was **no consensus** on how PMOs are or should be structured, what functions they do or should perform, or what they are worth. Research on the topic was scarce, so the authors launched a three-phase research program.

### 6.2. Five hundred PMOs, many kinds

Hobbs and Aubry (2008) used a database describing 500 PMOs. The variety among PMOs was so great that it hindered the development of formal standards. They looked for the basis of a typology through statistical associations among PMO characteristics, organizational context, and PMO performance, and then integrated the results into a model.

Hobbs, Aubry, and Thuillier (2008) viewed the PMO as an **organizational innovation**, analyzing 11 organizational transformations centered on creating or reconfiguring a PMO. This view explains why PMOs rarely stand still: they are set up, expanded, scaled back, and merged with each wave of organizational change. To evaluate a PMO, you need to know where it is in that life cycle.

### 6.3. Do PMOs make projects better?

Dai and Wells (2004) explored PMO features and their relationship to project performance. According to the article's abstract, the results generally support the use of PMO features, with **project standards and methods** showing the highest correlation with performance in both sample groups.

Industry data points the same way. Pulse 2017 reports that organizations whose enterprise-wide PMO (EPMO) is highly aligned with strategy have 38% more projects meeting their goals and 33% fewer projects deemed failures (PMI, 2017a, pp. 3, 9). Among high-performing organizations ("champions"), 81% have a PMO, compared with 59% of low performers ("underperformers") (p. 9).

These figures are **correlations in a self-report survey**, not causal relationships. Well-resourced, well-governed organizations are more likely both to have a PMO and to have successful projects, so a PMO may be a result of organizational capability rather than its cause. On top of that, the goal-attainment rates here are still respondents' estimates, with all the limits laid out in Section 2.

**Table 2.** Five questions to ask when working in or with a PMO

| Question | Why ask it | Basis |
|---|---|---|
| Which functions does this PMO actually perform? | Actual functions vary widely | Hobbs & Aubry (2007, 2008) |
| Does the PMO have decision rights, or only a support role? | The same PMO label can mean a control unit or a service unit | Hobbs & Aubry (2008) |
| When and why was the PMO created or reconfigured? | PMOs change with waves of organizational transformation | Hobbs et al. (2008) |
| Are shared standards and methods actually used? | This feature correlates most strongly with performance | Dai & Wells (2004) |
| How is the PMO's value measured, and from whose perspective? | PMO contributions are seen from many, sometimes paradoxical, angles | Aubry & Hobbs (2011) |

"PMOs make projects better" is therefore true of some PMOs, in some contexts. Ranking any one function, such as strategic planning, as the most important for every PMO has no general evidence behind it.

## 7. Organizational culture and change management

### 7.1. "Culture eats strategy for breakfast" is not Drucker's

The line "culture eats strategy for breakfast" is often attributed to Peter Drucker. Quote Investigator (2017) traced the earliest close match to an article by two consultants, Bill Moore and Jerry Rose, in the paper industry magazine *PIMA's North American Papermaker* in September 2000, in which they cited a Giga Information Group headline from March 2000. Drucker, who died in 2005, does not appear in the earliest citations; his name was attached to the line only from around 2011. Quote Investigator also notes a precursor phrasing in Edgar Schein's 1985 book on organizational culture.

The accurate way to cite it: "a saying often attributed to Peter Drucker, without support."

### 7.2. Change management and the "70%" figure

Projects usually end in a change: a new system, a new process, a new product. Change management helps the organization actually use what the project delivers. The principles commonly taught, such as involving affected people early, choosing the right people to lead, and communicating continuously, are close to Kotter's (1996) eight-step model, which starts with creating a sense of urgency and ends with anchoring new approaches in the culture. This is a broad comparison, not a step-by-step mapping.

The figure "70% of change initiatives fail," a common opener for articles on this topic, has no valid evidence behind it (Hughes, 2011; see Section 2.4).

## 8. Discussion and conclusions

### 8.1. Answering the main question

How well does the evidence support the foundational claims commonly used to introduce the project management profession? Table 3 summarizes.

**Table 3.** Summary of the strength of evidence for each claim

| Common claim | Strength of evidence | How to phrase it |
|---|---|---|
| 48% late, 43% over budget, 31% miss goals | Low for the question of "actual rates" | "According to the average estimates of PMI Pulse 2018 respondents…" |
| Trillions of dollars wasted every year | Low; a two-step extrapolation | "PMI estimates about $2 trillion a year, based on Brightline" |
| 87.7 million people by 2027 | Moderate; a projection with a clear source | "A PMI projection for 11 countries, including roles where project management is only part of the job" |
| Project management creates value | Moderate; mostly correlational | "It can create value; this depends on context and how it is measured" |
| A matrix gives the PM more authority | Partly true | "A project matrix does; a functional matrix does not" |
| PMOs make projects better | Low to moderate | "Some PMO features, such as shared standards and methods, are linked to better performance" |
| "Culture eats strategy for breakfast" (Drucker) | No support for the attribution | "Often attributed to Drucker, without support" |
| 70% of organizational changes fail | No valid evidence | Do not use as a statistic |

Project management **does** have evidence of value, but that value is multidimensional, context-dependent, and hard to quantify (Aubry & Hobbs, 2011; Shenhar et al., 2001; Thomas & Mullaly, 2007). The irony is that the crisis figures most often used as openers are the weakest evidence for this point. This article does not claim that actual failure rates are high or low. What it claims is that the figures in circulation are not reliable enough to serve as a quantitative basis.

### 8.2. Four habits for project practitioners

1. **When you cite industry figures, include the year, the organization, and how it was measured.** "PMI Pulse 2018, respondents' average estimate" is longer than "48% of projects are late," but it is more accurate and harder to refute.
2. **Separate "on time" from "successful."** In project reports, state the denominator and the cutoff date as in Section 2.5, and report at least one dimension of success beyond time and cost.
3. **In a matrix organization, ask which kind of matrix it is.** Whether the PM or the department head holds staffing and budget decisions tells you where you sit on the spectrum in Figure 3.
4. **When you join a PMO, ask what it does and how its value is measured.** The five questions in Table 2 are a starting point.

### 8.3. Limitations and open questions

This is a narrative review without a systematic search protocol. Some sources were read only at the abstract level (Dai & Wells, 2004; Galbraith, 1971; Hobbs et al., 2008), so their descriptions stay at that level. The evidence on matrix structures is old and comes only from the United States. The example in Section 2.5 uses simulated data and serves only to illustrate how a metric is defined.

The biggest gap is the lack of **objective, independent, probability-sampled** data on the success rates of ordinary projects, outside megaprojects. Until that kind of data exists, the honest answer to "what percentage of projects fail?" is that nobody knows for sure, and the answer depends on how failure is defined.

Later articles in this series dig into each link in the chain: defining success and objectives in the article on [project initiation](/en/blog/project-initiation-starting-a-successful-project/), why projects run late in the article on [project planning](/en/blog/project-planning-putting-it-all-together/), teams and psychological safety in the article on [project execution](/en/blog/project-execution-running-the-project/), and Agile versus Waterfall in [Is Agile more effective than Waterfall?](/en/blog/agile-project-management/).

## References

Aubry, M., & Hobbs, B. (2011). A fresh look at the contribution of project management to organizational performance. *Project Management Journal, 42*(1), 3–16. https://doi.org/10.1002/pmj.20213

Bruce, P., & Bruce, A. (2017). *Practical statistics for data scientists: 50 essential concepts*. O'Reilly Media.

Dai, C. X., & Wells, W. G. (2004). An exploration of project management office features and their relationship to project performance. *International Journal of Project Management, 22*(7), 523–532. https://doi.org/10.1016/j.ijproman.2004.04.001

Eveleens, J. L., & Verhoef, C. (2010). The rise and fall of the Chaos report figures. *IEEE Software, 27*(1), 30–36. https://doi.org/10.1109/MS.2009.154

Flyvbjerg, B. (2014). What you should know about megaprojects and why: An overview. *Project Management Journal, 45*(2), 6–19. https://doi.org/10.1002/pmj.21409

Ford, R. C., & Randolph, W. A. (1992). Cross-functional structures: A review and integration of matrix organization and project management. *Journal of Management, 18*(2), 267–294. https://doi.org/10.1177/014920639201800204

Galbraith, J. R. (1971). Matrix organization designs: How to combine functional and project forms. *Business Horizons, 14*(1), 29–40. https://doi.org/10.1016/0007-6813(71)90037-1

Glass, R. L. (2006). The Standish report: Does it really describe a software crisis? *Communications of the ACM, 49*(8), 15–16. https://doi.org/10.1145/1145287.1145301

Hobbs, B., & Aubry, M. (2007). A multi-phase research program investigating project management offices (PMOs): The results of phase 1. *Project Management Journal, 38*(1), 74–86. https://doi.org/10.1177/875697280703800108

Hobbs, B., & Aubry, M. (2008). An empirically grounded search for a typology of project management offices. *Project Management Journal, 39*(S1), S69–S82. https://doi.org/10.1002/pmj.20061

Hobbs, B., Aubry, M., & Thuillier, D. (2008). The project management office as an organisational innovation. *International Journal of Project Management, 26*(5), 547–555. https://doi.org/10.1016/j.ijproman.2008.05.008

Hughes, M. (2011). Do 70 per cent of all organizational change initiatives really fail? *Journal of Change Management, 11*(4), 451–464. https://doi.org/10.1080/14697017.2011.630506

Jørgensen, M., & Moløkken-Østvold, K. (2006). How large are software cost overruns? A review of the 1994 CHAOS report. *Information and Software Technology, 48*(4), 297–301. https://doi.org/10.1016/j.infsof.2005.07.002

Kotter, J. P. (1996). *Leading change*. Harvard Business School Press.

Larson, E. W., & Gobeli, D. H. (1987). Matrix management: Contradictions and insights. *California Management Review, 29*(4), 126–138. https://doi.org/10.2307/41162135

Larson, E. W., & Gobeli, D. H. (1989). Significance of project management structure on development success. *IEEE Transactions on Engineering Management, 36*(2), 119–125. https://doi.org/10.1109/17.18828

Mir, F. A., & Pinnington, A. H. (2014). Exploring the value of project management: Linking project management performance and project success. *International Journal of Project Management, 32*(2), 202–217. https://doi.org/10.1016/j.ijproman.2013.05.012

Project Management Institute. (n.d.). *The standard for project management and PMBOK guide*. Retrieved November 29, 2026, from https://www.pmi.org/standards/pmbok

Project Management Institute. (2017a). *Pulse of the profession 2017: Success rates rise — Transforming the high cost of low performance*. https://www.pmi.org/-/media/pmi/documents/public/pdf/learning/thought-leadership/pulse/pulse-of-the-profession-2017.pdf

Project Management Institute. (2017b). *Project management job growth and talent gap 2017–2027*. https://www.pmi.org/-/media/pmi/documents/public/pdf/learning/job-growth-report.pdf

Project Management Institute. (2018). *Success in disruptive times: Expanding the value delivery landscape to address the high cost of low performance* (Pulse of the Profession 2018). https://www.pmi.org/-/media/pmi/documents/public/pdf/learning/thought-leadership/pulse/pulse-of-the-profession-2018.pdf

Project Management Institute. (2021). *A guide to the project management body of knowledge (PMBOK guide) – Seventh edition and The standard for project management*. Project Management Institute.

Quote Investigator. (2017, May 23). *Culture eats strategy for breakfast*. Updated April 17, 2025. https://quoteinvestigator.com/2017/05/23/culture-eats/

Shenhar, A. J., Dvir, D., Levy, O., & Maltz, A. C. (2001). Project success: A multidimensional strategic concept. *Long Range Planning, 34*(6), 699–725. https://doi.org/10.1016/S0024-6301(01)00097-8

Thomas, J., & Mullaly, M. (2007). Understanding the value of project management: First steps on an international investigation in search of value. *Project Management Journal, 38*(3), 74–89. https://doi.org/10.1002/pmj.20007

Thomas, J., & Mullaly, M. (2008). *Researching the value of project management*. Project Management Institute.
