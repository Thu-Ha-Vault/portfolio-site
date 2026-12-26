---
title: 'AI Agents on GitHub: The Plan → Act → Evaluate Loop and Human Oversight'
type: article
tags:
  - article
  - ai-development
  - agentic-ai
  - software-engineering
  - github
section: AI và DEV
folder: AI và DEV / GitHub / Developing in Agentic AI Systems
vaultPath: >-
  Projects/Portfolio Website/Bài viết/AI và DEV/BV - 2. Foundations of Agentic
  AI in GitHub (EN).md
url: /en/blog/foundations-of-agentic-ai-in-github/
topic: ai-development
updated: '2026-12-26'
date: '2026-12-26'
status: draft
order: 2
lang: en
translationUrl: /blog/foundations-of-agentic-ai-in-github/
translationTitle: >-
  AI agent trên GitHub: vòng lặp plan → act → evaluate và vai trò giám sát của
  con người
description: >-
  How AI coding agents on GitHub differ from code assistants, how plan → act →
  evaluate runs through branches, PRs, and CI, and what the evidence shows.
isIndex: false
---
An AI coding agent differs from a code-suggestion assistant in one way: it creates branches, edits files, commits, and opens pull requests (PRs) on its own, working in a plan → act → evaluate loop. On GitHub, Copilot cloud agent can push to only one branch, cannot approve or merge its own PR, and by default the workflows on its PR run only after someone with write access approves them (GitHub, n.d.-b). The strongest productivity evidence available is the RCT by Peng et al. (2023): 55.8% faster, but it measured code suggestions only. Closer to agents, METR found that experienced developers got 19% slower (Becker et al., 2025), and PRs opened by agents were accepted 15–40 percentage points less often than PRs by humans (Li et al., 2025). This article is for programming learners, data analysts, and project managers who want to know: when AI acts on its own inside a repo, who reviews it, and on what evidence?

<div class="callout callout-note">
<p class="callout-title">Quick summary</p>

- **The assistant/agent line** is not about whether AI is involved, but about which functions are automated and who keeps the veto.
- **The plan → act → evaluate loop** has an academic basis (ReAct, Reflexion, Self-Refine); on GitHub, each phase leaves an artifact: the PR description, the branch and commits, the checks and reviews.
- **Productivity evidence** mostly measures assistant mode; evidence on agents is thin and mixed.
- **A 6-point checklist** at the end helps you review PRs opened by agents.

</div>

## 1. Assistants and agents: where the line falls

### 1.1. Two modes of work

Microsoft Learn's training module *Foundations of Agentic AI in GitHub* splits AI tools into two modes (Microsoft, 2026). **Assistant-based** mode is *reactive*: it suggests code, explains output, summarizes changes, and then hands control back to the user. The person decides and carries out each step. **Agent-based** mode is *goal-driven*: it holds a goal across multiple steps and picks the intermediate actions itself. It uses tools (the GitHub API, CI workflows, write operations on the repo) to create durable artifacts such as branches, commits, and PRs, then iterates on signals from checks, reviews, and scans.

Take an example: a security alert asks you to bump a dependency version. An assistant returns the command, a list of risks, and suggested code; you create the branch, edit the files, and open the PR. An agent creates the branch, updates the dependency and the lockfile, opens a PR with a plan, and then waits for CI and a human reviewer.

**Table 1.** Assistants and agents across the software development lifecycle (SDLC)

| | Assistant-based | Agent-based |
|---|---|---|
| Mode of operation | Reactive: answers, then hands control back | Goal-driven: holds a goal across many steps |
| How to recognize it | Offers suggestions and explanations; does not act on the repo; a person does each step | Decides intermediate steps; uses tools; creates or edits branches, commits, PRs; iterates on feedback |
| Functions automated (interpreted after Parasuraman et al., 2000) | Information analysis; decision suggestions | Adds action implementation, confined to one branch |
| Who makes the final call | A person, at every step | A person, at the gates: running workflows, review, merge |

*Sources: Microsoft (2026); GitHub (n.d.-b); the functions row is this article's interpretation.*

### 1.2. The "types and levels of automation" framework

Parasuraman, Sheridan, and Wickens (2000) proposed a model for deciding which functions to automate and how far. Automation can apply to four classes of function: information acquisition, information analysis, decision and action selection, and action implementation. Within each class, the level of automation runs on a continuum from fully manual to fully automatic. A system can automate all four classes, each at a different level.

The 2000 paper does not discuss large language models. Placing assistants and agents on this framework is this article's interpretation, but it makes the boundary fairly clear (Table 2). Autocomplete and chat automate heavily at the information-analysis stage. At decision selection they stop at suggestions, and action implementation is left entirely to the person. A coding agent working through PRs automates action implementation too, but only within one branch; the merge decision stays with a human (GitHub, n.d.-b).

**Table 2.** Four function classes and the estimated automation level of three modes (this article's interpretation)

| Function class | IDE autocomplete | Chat assistant | Coding agent via PR |
|---|---|---|---|
| Information acquisition | Low: reads the open file | Medium: reads the context it is given | High: browses the repo, issues, logs on its own |
| Information analysis | Medium | High | High |
| Decision and action selection | Suggests a line or a block | Suggests several options | Picks intermediate steps; a person decides on merge |
| Action implementation | A person clicks accept | A person copies and runs | The agent commits within one branch |

### 1.3. What criteria set the level of automation

The Parasuraman et al. (2000) model takes the consequences for human performance as its primary evaluative criterion. Automation reliability and the costs of decision or action consequences are secondary criteria. For coding agents, the two secondary criteria are very concrete: a PR that fixes documentation is cheap to get wrong, while a PR that changes a deploy workflow is expensive. The primary criterion is a reminder that automation also changes the work left to the humans (Section 4.5).

## 2. The plan → act → evaluate loop

### 2.1. Academic roots

The loop is grounded in research on agents built on large language models (LLMs). **ReAct** interleaves *reasoning traces* and *actions*: reasoning helps create, track, and update a plan, while actions pull in more information from the environment. On ALFWorld and WebShop, ReAct beat imitation learning and reinforcement learning methods by an absolute 34 and 10 percentage points in success rate, respectively (Yao et al., 2022). **Reflexion** has the agent reflect verbally on feedback signals and store those reflections in episodic memory for the next attempt, without updating model weights. This approach reached 91% pass@1 on HumanEval (Shinn et al., 2023). **Self-Refine** has a single LLM generate output, give itself feedback, and revise, improving performance by about 20 percentage points on average across 7 tasks (Madaan et al., 2023).

At the survey level, Wang et al. (2024) propose a unified framework with four modules: profiling (the agent's role), memory, planning, and action. Liu et al. (2026) review 124 papers on LLM agents for software engineering.

One point needs to be clear. "Iteration" here means iterating within a single task based on feedback signals (Microsoft, 2026); the model does not learn anything new. Even Reflexion only stores verbal reflections.

### 2.2. Plan

In a good system, the plan is a structured artifact that anyone can inspect, not a hidden internal state of the model (Microsoft, 2026). It can live in the PR description, a linked issue, or a checklist. It should have three parts: **scope**, **success criteria**, and a **rollback or escalation path**. This is the work of turning a vague request into a task with acceptance criteria and a stopping condition (→ [AI in Education](/en/blog/artificial-intelligence-in-education/)).

### 2.3. Act

Actions are contained within the repo: create a branch, edit files, push commits, open or update a PR, revise in response to review. Changes go through a PR instead of being written straight to the default branch (Microsoft, 2026). How the agent's command interface is designed, known as the agent-computer interface (ACI), has a large effect on results. SWE-agent, with purpose-built commands for editing files, navigating the repo, and running tests, reached 12.5% pass@1 on SWE-bench at publication (Yang et al., 2024).

Copilot cloud agent has specific constraints (GitHub, n.d.-b). Only users with write access can trigger it; comments from users without write access never reach the agent. The agent pushes to one branch only: either a newly created `copilot/…` branch or, when invoked from a PR, that PR's branch. That branch is still subject to branch protection and required checks. The agent can perform only simple push operations and cannot directly run `git push` or any other Git command.

### 2.4. Evaluate

Evaluation signals include workflow runs and status checks (build, test, lint), reviews (approve, request changes), and security signals (code scanning, secret scanning, dependency alerts). Rulesets and branch protection can require checks to pass before merging, which turns evaluation into an enforced gate (Microsoft, 2026). Microsoft Learn puts it plainly: evaluation must be "grounded in system signals, not in the agent's confidence."

By default, Copilot cloud agent runs CodeQL, checks new dependencies against the GitHub Advisory Database, runs secret scanning, and asks Copilot code review for a second opinion before finishing a PR (GitHub, n.d.-b). That evaluation comes from the vendor itself. It does not replace human review.

Self-Refine relies on internal feedback (Madaan et al., 2023), the GitHub workflow demands external feedback such as tests and reviews, and Reflexion can use both (Shinn et al., 2023). Even the Peng et al. (2023) RCT used a suite of 12 tests, run through GitHub Classroom on every push, to determine when a task was done. The limit is test quality: with weak tests, wrong patches get through. SWE-Bench+ found that 31.08% of "passing" patches were suspicious because the tests were inadequate (Aleithan et al., 2024).

### 2.5. When the loop stops

The loop stops when the criteria are met. If checks still fail or risk remains, the agent revises the plan, adjusts the change, or hands off to a human (Microsoft, 2026). Not every problem needs an agent that decides its own next step. Agentless uses a fixed three-phase process (localization, repair, patch validation) and reached 32.00% on SWE-bench Lite at a cost of $0.70 (Xia et al., 2025).

```mermaid
flowchart TB
  A["Issue: goal"] --> B["Plan: PR description<br/>scope, criteria, rollback"]
  B --> C["Act: agent's branch + commits"]
  C --> D["Evaluate: checks, scans, review"]
  D -->|passes| E["Human merges"]
  D -->|not yet| B
  D -->|high risk| F["Hand off to a human"]
```
*Figure 1. The plan → act → evaluate loop mapped to GitHub artifacts.*

### 2.6. SWE-bench: a bridge between research and GitHub

SWE-bench contains 2,294 problems drawn from real issues and PRs in 12 popular Python repos; the model has to edit the codebase to resolve the issue. At publication, the best model, Claude 2, solved only 1.96% (Jimenez et al., 2023). Because it is built from real issues and PRs, SWE-bench is closer to what a coding agent does on GitHub than isolated programming exercises are. It has limits of its own, covered in Section 3.4.

## 3. Empirical evidence: what was measured, and in which mode

### 3.1. Peng et al. (2023): an RCT of code suggestions

The study recruited 95 programmers through Upwork and randomly assigned them to a Copilot group (45) or a control group (50). Both groups wrote the same HTTP server in JavaScript, between May 15 and June 20, 2022 (Peng et al., 2023). Among those who finished, the Copilot group was 55.8% faster (71.17 vs. 160.89 minutes; 95% confidence interval 21–89%; p = 0.0017). The completion rate was 7 percentage points higher but not statistically significant. Participants estimated their own productivity gain at about 35%, below what was measured.

```python
t_copilot = 71.17   # minutes, Copilot group mean
t_control = 160.89  # minutes, control group mean
reduction = (t_control - t_copilot) / t_control
print(f"Time reduction: {reduction:.1%}")   # 55.8%
```

The 21–89% confidence interval is very wide, so 55.8% is a point estimate, not a constant. The design's strength is randomization: stronger programmers or early adopters could not select themselves into the Copilot group, so the result is not confounded by self-selection (→ [Causal Inference](/en/blog/causal-inference/)).

The authors acknowledge their limits: a standardized task rather than a large collaborative project, and no measure of code quality. The sample was freelancers; three of the four authors were affiliated with Microsoft Research or GitHub. Most important, the study measured the 2022 version of Copilot, a code-suggesting "AI pair programmer," just before the product's general release. The 55.8% figure says nothing about agents that open PRs.

### 3.2. METR (Becker et al., 2025): an RCT with experienced developers

In METR's study, 16 open-source developers completed 246 tasks in repos they had contributed to for an average of 5 years (Becker et al., 2025). Each task was randomly assigned to allow or forbid AI. The main tool was Cursor Pro with Claude 3.5/3.7 Sonnet, and on most AI-allowed tasks developers used Cursor's agent or chat mode. The result: allowing AI increased completion time by 19%. Beforehand, developers forecast a 24% reduction; afterward, they estimated a 20% reduction. Economics and ML experts forecast reductions of 39% and 38% (Figure 2).

![Expectations vs. measured results in METR's RCT. Data: Becker et al. (2025).](/vault-assets/bv-2-foundations-of-agentic-ai-in-github-1-en-9f41fdd8.webp)
*Figure 2. Expectations vs. measured results in METR's RCT. Data: Becker et al. (2025).*

The effect was estimated with a log-linear regression that controlled for each developer's time forecast for the task, made before randomization. The clearest lesson is the gap between *perceived* and *measured* productivity: even after finishing, participants still believed AI had sped them up. The result is also tied to its setting: large repos, high quality standards, and developers who knew the codebase extremely well. Among the sources in this article, this is the evidence closest to agent mode. Still, it was an agent inside the IDE under the developer's eye, not an agent opening PRs on its own.

### 3.3. AIDev (Li et al., 2025): observational data on agent PRs

AIDev records 456,535 PRs created by 5 agents across 61,453 repos and 47,303 developers, with data through June 22, 2025 (Li et al., 2025). The AIDev-pop subset (repos with ≥ 500 stars) holds 7,122 agent PRs across 856 repos, alongside 6,628 human PRs. Agent PRs were accepted 15–40 percentage points less often than human PRs; acceptance rates were 64% (Codex), 49% (Devin), and 35% (Copilot). The gap was widest for PRs that add features, fix bugs, and improve performance. Copilot completed half its PRs within 13 minutes. 42.2% of Copilot's PRs were bug fixes, possibly because Copilot is tightly integrated with GitHub issues.

Another finding bears on the audit trail. Devin, Copilot, and Cursor record the agent's authorship explicitly in commit metadata. Codex and Claude Code attribute contributions to the user instead, which makes it hard to tell later which lines an agent wrote.

AIDev's limits: it is observational data, so the gap may come from the type of task, the type of repo, or the person assigning the work, not only from the agent. Task-type labels were assigned by GPT-4.1-mini. PRs were identified by branch name or a "Co-Authored-By" string. And the data were collected only a few months after the agents launched.

### 3.4. Benchmarks and how far to trust them

SWE-bench scores rose quickly, from 1.96% at publication (Jimenez et al., 2023) to 12.5% with SWE-agent (Yang et al., 2024). These numbers do not translate directly into effectiveness in real repos, though. SWE-Bench+ found that 32.67% of "successful" patches had the solution leaked in the issue or its comments. After filtering out the problematic cases, SWE-agent + GPT-4 dropped from 12.47% to 3.97%. More than 94% of the issues predate the models' knowledge cutoff (Aleithan et al., 2024).

![(a) PR acceptance rates in AIDev-pop (Li et al., 2025)](/vault-assets/bv-2-foundations-of-agentic-ai-in-github-2-en-8e35de73.webp)
*Figure 3. (a) PR acceptance rates in AIDev-pop (Li et al., 2025). (b) SWE-agent + GPT-4 before and after filtering (Aleithan et al., 2024).*

### 3.5. Putting it together

**Table 3.** Empirical evidence and the AI mode measured

| Study | Design | Sample | AI mode | Main result | Limitations |
|---|---|---|---|---|---|
| Peng et al. (2023) | Lab RCT | 95 freelancers | Code suggestions (2022) | 55.8% faster | One standardized task; quality not measured |
| Becker et al. (2025) | Field RCT | 16 devs, 246 tasks | Agent/chat in the IDE | 19% slower | Small sample; developers very familiar with repos |
| Li et al. (2025) | Observational | 456,535 PRs | Agent opening PRs | Acceptance 15–40 points below humans | Not randomized; automated labels |
| Jimenez et al. (2023) | Benchmark | 2,294 issues | Model editing code | 1.96% | At publication |
| Aleithan et al. (2024) | Benchmark analysis | SWE-bench | Agent | 12.47% → 3.97% | Preprint |

Read down the "AI mode" column and the picture looks very different from how these numbers are usually quoted. The strongest causal evidence (RCTs) measures code suggestions or an agent inside the IDE. The data on agents that open PRs are observational. Benchmarks measure models on prepared problems. Among the sources reviewed for this article, no RCT measures agents opening PRs on GitHub specifically.

## 4. Audit trails and human intervention points

### 4.1. GitHub as the system of record

Microsoft (2026) describes GitHub in two roles. The first is the **system of record**. Repos and branches hold the state of the code; commits and PRs record changes and their rationale; issues and discussions keep context and intent; workflow runs and artifacts serve as evidence; review history records human decisions. These artifacts support everyday development, and they also let you reconstruct an agent's behavior after the fact. When a change causes a bug, you can trace back from the commit to the PR, to the plan and the original issue, and on to the person who approved it.

### 4.2. GitHub as the control plane

The second role is the **control plane**, where intervention points live. The main mechanisms are pull requests, required reviews, required status checks, CODEOWNERS (which names who must review when a path changes), rulesets and branch protection, and environments (which require approval before a deploy or before a job can access secrets). These mechanisms only take effect once configured, usually by an admin (Microsoft, 2026). The principle of **least privilege** applies directly to agents: keep the default permissions of the workflow token low and raise them only for the jobs that need them, because "what can the agent do" usually comes down to "what can the tool's token and credentials do."

GitHub (n.d.-b) adds a few rules specific to Copilot cloud agent. The person who asked the agent to create a PR cannot approve that PR. If the repo requires at least one approval, a PR opened under the agent's identity needs one more; this rule is on by default in rulesets. Commits are authored by Copilot, with the person who assigned the task as co-author. They are signed, show as "Verified," and link to the session log.

### 4.3. A minimal audit trail

Microsoft (2026) lays out a minimal chain of evidence for every piece of agent work:

1. A clear goal, stated in an issue or PR.
2. A reviewable plan.
3. A bounded changeset: branch and commits.
4. Automated evidence: workflow runs and artifacts.
5. Human judgment: review and approval.
6. A clear outcome: merge, revert, or escalate to a human.

```mermaid
flowchart TB
  A["Issue: goal"] --> B["Plan in the PR description"]
  B --> C["Agent's branch + commits"]
  C --> D{"Human allows workflows to run"}
  D --> E["CI checks + security scans"]
  E -->|fail| B
  E --> F{"Review + CODEOWNERS"}
  F -->|changes requested| B
  F -->|approve| G["Merge"]
  G --> H{"Environment approval"}
  H --> I["Deploy"]
```
*Figure 4. Points where a human must decide (diamonds) on the path from issue to deploy.*

### 4.4. The contributor model

Microsoft (2026) suggests treating the agent as a contributor: its PRs are held to the same standard as a human's. This avoids two symmetric errors. One is **excessive skepticism**, rejecting a good PR just because "AI wrote it." The other is **excessive trust**, accepting a weak PR because "the machine did it." Bacchelli and Bird (2013), studying code review at Microsoft, found that finding defects remains the main motivation, but actual reviews are less about defects than expected. The benefits also include knowledge transfer, team awareness, and alternative solutions, and understanding the change is the core of it. An agent PR that nobody on the team understands costs the team those benefits, even if the code works.

### 4.5. The ironies of supervision

Bainbridge (1983) identified an irony of industrial automation that still holds for coding agents. Designers who try to eliminate the operator end up leaving them the tasks that could not be automated, mostly monitoring and taking over when something goes wrong. Skills decay without use, so someone who used to be good may struggle at exactly the moment they need to take over. People also find it hard to stay effectively vigilant for more than about half an hour on a source of information that rarely changes. And when a machine is brought in because it outperforms people, the human can only monitor at a higher level: whether the machine's decisions are "acceptable." Lee and See (2004) add the angle of trust. People rely on automation to the degree they trust it, and good design aims for reliance that matches actual reliability.

Li et al. (2025) note that the fast-growing volume of agent PRs makes human review effort a bottleneck, and they suggest triaging PRs by risk. The code below illustrates that idea on simulated data: PRs that touch sensitive paths get pushed to a stricter review level.

```python
import pandas as pd

# Simulated data: 4 PRs, the files each one touches, check results
prs = pd.DataFrame({
    "pr": [101, 102, 103, 104],
    "author": ["copilot", "copilot", "dev-a", "copilot"],
    "files": [
        ["src/api.py", "tests/test_api.py"],
        [".github/workflows/ci.yml"],
        ["infra/main.tf", "README.md"],
        ["package.json", "package-lock.json"],
    ],
    "checks_passed": [True, True, False, True],
})

SENSITIVE = (".github/workflows/", "infra/")

def review_level(row):
    if any(f.startswith(SENSITIVE) for f in row["files"]):
        return "CODEOWNERS + second reviewer"
    if not row["checks_passed"]:
        return "send back: checks failed"
    return "standard review"

prs["review"] = prs.apply(review_level, axis=1)
print(prs[["pr", "author", "review"]].to_string(index=False))
#  pr  author                       review
# 101 copilot              standard review
# 102 copilot CODEOWNERS + second reviewer
# 103   dev-a CODEOWNERS + second reviewer
# 104 copilot              standard review
```

Look at PR 103: its checks failed, but because it touches `infra/`, it hits the sensitive-path branch first. The order of the conditions in the function is itself a policy decision.

## 5. Risks and limitations

### 5.1. Data contamination and leaked solutions in benchmarks

A high leaderboard score is not necessarily general capability (Section 3.4; Aleithan et al., 2024). Read benchmarks alongside an analysis of data cleanliness, and try the agent on your own repo's issues before scaling up.

### 5.2. Prompt injection through issues, comments, or tool output

Greshake et al. (2023) describe **indirect prompt injection**: an attacker plants instructions in data that an LLM-integrated application will retrieve at run time, blurring the line between data and instructions. The authors demonstrated working attacks on real systems such as Bing Chat and code-completion tools. For a coding agent, that data could be an issue, a PR comment, or tool output. AgentDojo tested agents on untrusted data with 97 tasks and 629 security test cases and found that more capable agents tended to be easier to attack. Tool filtering cut the attack success rate to about 7% with GPT-4o, but it fails when the tools needed for the task are themselves enough to carry out the attack (Debenedetti et al., 2024). The OWASP Gen AI Security Project (2025) separates direct and indirect prompt injection, and its mitigations include requiring human approval for high-risk actions.

GitHub (n.d.-b) applies several layers of mitigation: it filters hidden characters, does not pass content inside HTML comments to the agent, forwards only comments from users with write access, and restricts internet access with a firewall. These layers reduce the risk; they do not remove it.

### 5.3. Write access to the repo

Microsoft (2026) names the anti-pattern *over-permissioned agents*. The matching controls are a least-privilege `GITHUB_TOKEN`, environments with required reviewers, and CODEOWNERS for sensitive paths such as `.github/workflows/` and `infra/`. A PR that edits a workflow file can change the very checks used to evaluate it. By default, GitHub does not run workflows on an agent's PR until someone with write access clicks "Approve and run workflows" (GitHub, n.d.-b).

### 5.4. Automation bias and shallow review

Microsoft (2026) lists four anti-patterns: planless execution, over-permissioned agents, hidden reasoning, and blind trust in automation. It adds a reminder that a passing CI run proves only what the checks were designed to catch. The last anti-pattern is the software version of what Bainbridge (1983) and Lee and See (2004) describe: when the machine is usually right, people stop checking.

### 5.5. Fast-changing products

Product names and behavior change constantly. GitHub Docs now calls the agent Copilot cloud agent and already offers a "Copilot in the cloud" experience; each session running on GitHub Actions is capped at 59 minutes (GitHub, n.d.-a). Product descriptions in this article are accurate as of the access date, December 26, 2026.

**Table 4.** Risks, how they show up on GitHub, and controls (compiled from Sections 5.1–5.5)

| Risk | How it shows up on GitHub | Controls |
|---|---|---|
| Leaked benchmark solutions | High scores, real PRs rejected | Test on the repo's own issues |
| Prompt injection | Hidden instructions in issues, comments, tool output | Filter hidden characters; accept only comments from users with write access; firewall |
| Excess permissions | Agent edits workflows, infra, secrets | Minimal token; CODEOWNERS; environments |
| Blind trust | Merging because CI is green | Review with a checklist; second reviewer for risky PRs |
| Fast-changing products | Outdated descriptions, new limits | Record access dates; update the article |

Each of these risks has a counterpart at the organizational level (→ Agentic AI Risks).

## 6. Conclusion and a checklist for reviewing agent PRs

The current evidence is not enough to trust agents by default: the strongest RCT covers code suggestions, and for agents, METR found a 19% slowdown and AIDev found that agent PRs were accepted less often than human PRs. So when an agent-opened PR is waiting for your review, six questions based on Microsoft's (2026) rubric help you hold it to the same standard as a human PR:

1. **Intent**: Does the PR address the goal stated in the issue?
2. **Scope**: Does the change stay within the plan's scope, or spill into unrelated files?
3. **Evidence**: Which checks, tests, and scans show it is correct, and are those checks strong enough?
4. **Ownership**: Who on the team understands this change and owns it after merge?
5. **Policy**: Does it touch sensitive paths, permissions, secrets, or repo rules?
6. **Fallback**: If it breaks, how do you revert, and who does it escalate to?

Three questions remain open: an RCT of agents that open PRs, a way to measure the cost of human review, and an uncontaminated benchmark. An agent on GitHub does not replace the development process. It enters the process as a contributor, and how safe it is depends on the gates you have configured and the people who click approve. A good first step is to open your repo settings and check whether required reviews, required checks, and CODEOWNERS for `.github/workflows/` are turned on. See also agent architecture in the SDLC (Designing Agent Architecture) and tools, MCP, and execution environments (Tooling, MCP, and Agent Execution).

## References

Aleithan, R., Xue, H., Mohajer, M. M., Nnorom, E., Uddin, G., & Wang, S. (2024). *SWE-Bench+: Enhanced coding benchmark for LLMs* (arXiv:2410.06992). arXiv. https://doi.org/10.48550/arXiv.2410.06992

Bacchelli, A., & Bird, C. (2013). Expectations, outcomes, and challenges of modern code review. In *2013 35th International Conference on Software Engineering (ICSE)* (pp. 712–721). IEEE. https://doi.org/10.1109/ICSE.2013.6606617

Bainbridge, L. (1983). Ironies of automation. *Automatica, 19*(6), 775–779. https://doi.org/10.1016/0005-1098(83)90046-8

Becker, J., Rush, N., Barnes, E., & Rein, D. (2025). *Measuring the impact of early-2025 AI on experienced open-source developer productivity* (arXiv:2507.09089). arXiv. https://doi.org/10.48550/arXiv.2507.09089

Debenedetti, E., Zhang, J., Balunović, M., Beurer-Kellner, L., Fischer, M., & Tramèr, F. (2024). *AgentDojo: A dynamic environment to evaluate prompt injection attacks and defenses for LLM agents* (arXiv:2406.13352). arXiv. https://doi.org/10.48550/arXiv.2406.13352

GitHub. (n.d.-a). *GitHub Copilot on GitHub.com and GitHub Mobile*. GitHub Docs. Retrieved December 26, 2026, from https://docs.github.com/en/copilot/concepts/copilot-surfaces/copilot-on-github

GitHub. (n.d.-b). *Risks and mitigations for GitHub Copilot cloud agent*. GitHub Docs. Retrieved December 26, 2026, from https://docs.github.com/en/copilot/concepts/security-governance-and-network-settings/risks-and-mitigations

Greshake, K., Abdelnabi, S., Mishra, S., Endres, C., Holz, T., & Fritz, M. (2023). Not what you've signed up for: Compromising real-world LLM-integrated applications with indirect prompt injection. In *Proceedings of the 16th ACM Workshop on Artificial Intelligence and Security* (pp. 79–90). ACM. https://doi.org/10.1145/3605764.3623985

Jimenez, C. E., Yang, J., Wettig, A., Yao, S., Pei, K., Press, O., & Narasimhan, K. (2023). *SWE-bench: Can language models resolve real-world GitHub issues?* (arXiv:2310.06770). arXiv. https://doi.org/10.48550/arXiv.2310.06770

Lee, J. D., & See, K. A. (2004). Trust in automation: Designing for appropriate reliance. *Human Factors, 46*(1), 50–80. https://doi.org/10.1518/hfes.46.1.50_30392

Li, H., Zhang, H., & Hassan, A. E. (2025). *The rise of AI teammates in software engineering (SE) 3.0: How autonomous coding agents are reshaping software engineering* (arXiv:2507.15003). arXiv. https://doi.org/10.48550/arXiv.2507.15003

Liu, J., Wang, K., Chen, Y., Peng, X., Chen, Z., Zhang, L., & Lou, Y. (2026). Large language model-based agents for software engineering: A survey. *ACM Transactions on Software Engineering and Methodology*. https://doi.org/10.1145/3796507

Madaan, A., Tandon, N., Gupta, P., Hallinan, S., Gao, L., Wiegreffe, S., Alon, U., Dziri, N., Prabhumoye, S., Yang, Y., Gupta, S., Majumder, B. P., Hermann, K., Welleck, S., Yazdanbakhsh, A., & Clark, P. (2023). *Self-Refine: Iterative refinement with self-feedback* (arXiv:2303.17651). arXiv. https://doi.org/10.48550/arXiv.2303.17651

Microsoft. (2026, April 24). *Foundations of agentic AI in GitHub* [Training module]. Microsoft Learn. Retrieved December 26, 2026, from https://learn.microsoft.com/en-us/training/modules/foundations-agentic-ai/

OWASP Gen AI Security Project. (2025). *LLM01:2025 Prompt injection*. OWASP. Retrieved December 26, 2026, from https://genai.owasp.org/llmrisk/llm01-prompt-injection/

Parasuraman, R., Sheridan, T. B., & Wickens, C. D. (2000). A model for types and levels of human interaction with automation. *IEEE Transactions on Systems, Man, and Cybernetics – Part A: Systems and Humans, 30*(3), 286–297. https://doi.org/10.1109/3468.844354

Peng, S., Kalliamvakou, E., Cihon, P., & Demirer, M. (2023). *The impact of AI on developer productivity: Evidence from GitHub Copilot* (arXiv:2302.06590). arXiv. https://doi.org/10.48550/arXiv.2302.06590

Shinn, N., Cassano, F., Berman, E., Gopinath, A., Narasimhan, K., & Yao, S. (2023). *Reflexion: Language agents with verbal reinforcement learning* (arXiv:2303.11366). arXiv. https://doi.org/10.48550/arXiv.2303.11366

Wang, L., Ma, C., Feng, X., Zhang, Z., Yang, H., Zhang, J., Chen, Z., Tang, J., Chen, X., Lin, Y., Zhao, W. X., Wei, Z., & Wen, J. (2024). A survey on large language model based autonomous agents. *Frontiers of Computer Science, 18*(6), Article 186345. https://doi.org/10.1007/s11704-024-40231-1

Xia, C. S., Deng, Y., Dunn, S., & Zhang, L. (2025). Demystifying LLM-based software engineering agents. *Proceedings of the ACM on Software Engineering, 2*(FSE), 801–824. https://doi.org/10.1145/3715754

Yang, J., Jimenez, C. E., Wettig, A., Lieret, K., Yao, S., Narasimhan, K., & Press, O. (2024). SWE-agent: Agent-computer interfaces enable automated software engineering. In *Advances in Neural Information Processing Systems 37* (pp. 50528–50652). https://doi.org/10.52202/079017-1601

Yao, S., Zhao, J., Yu, D., Du, N., Shafran, I., Narasimhan, K., & Cao, Y. (2022). *ReAct: Synergizing reasoning and acting in language models* (arXiv:2210.03629). arXiv. https://doi.org/10.48550/arXiv.2210.03629
