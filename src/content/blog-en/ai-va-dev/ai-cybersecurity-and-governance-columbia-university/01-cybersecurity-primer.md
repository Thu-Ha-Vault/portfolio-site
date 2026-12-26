---
title: 'Eight Mega-Breaches, 2013–2021: Root Causes and Lessons for AI Security'
type: article
tags:
  - article
  - ai-development
  - cybersecurity
  - data-breach
  - ai-governance
section: AI và DEV
folder: AI và DEV / AI Cybersecurity and Governance (Columbia University)
vaultPath: >-
  Projects/Portfolio Website/Bài viết/AI và DEV/BV - 01 - Cybersecurity Primer
  (EN).md
url: /en/blog/cybersecurity-primer/
topic: ai-development
updated: '2026-12-26'
date: '2026-12-26'
status: draft
order: 1
lang: en
translationUrl: /blog/cybersecurity-primer/
translationTitle: 'Tám mega-breach 2013–2021: nguyên nhân gốc và bài học cho an ninh AI'
description: >-
  Eight major data breaches from 2013–2021, read from primary sources: recurring
  root causes (MFA, patching, third parties) and lessons for AI agents.
isIndex: false
---
A mega-breach is a data breach that exposes anywhere from tens of millions to billions of records. The eight largest U.S.-linked cases from 2013 to 2021 (Target, JPMorgan Chase, OPM, Yahoo, Equifax, Capital One, SolarWinds, Colonial Pipeline) have more in common than not. Read through congressional reports, regulators, courts, and SEC filings, most of them came in through well-known "hygiene" gaps: credentials without multi-factor authentication (MFA), patches that were never applied, vendors with overly broad access, and unencrypted data. Management's failure to execute has primary-source evidence in 6 of the 8 cases. At Equifax, the vulnerability was disclosed on March 7, 2017; the attackers got in on May 13, 2017, and stayed for 76 days. This review is for cybersecurity students, product managers, and leaders rolling out AI agents, because the same doors are opening again in AI systems.

<div class="callout callout-note">
<p class="callout-title">Quick summary</p>

- Eight cases re-read from primary sources and coded against 9 root causes adapted from Daswani and Elbayadi (2021).
- Most frequent codes: management execution failure (6/8 cases with primary evidence), compromised credentials or missing MFA (4/8), third parties and malware (3/8 each).
- Breach size is heavy-tailed: mega-breaches tell you about mechanisms, not frequency.
- Every old pattern has a counterpart in AI: third-party libraries and models, agents holding credentials, untrusted data flowing into context.

</div>

## 1. What a mega-breach is and why primary sources matter

"Mega-breach" has no legal definition. The term simply means a breach with an unusually large number of exposed records. The United States documents these cases most thoroughly because the law requires disclosure, and California went first: SB 1386, signed on September 25, 2002, and effective July 1, 2003, now sits at Civil Code § 1798.82 and requires businesses to notify residents when their personal data has been exposed (Cal. Civ. Code § 1798.82, 2022). Three years later, the Federal Trade Commission (FTC) settled with CardSystems Solutions, a payment processor accused of exposing "tens of millions" of card numbers; the company had to undergo independent security audits every other year for 20 years (Federal Trade Commission [FTC], 2006).

Mega-breach numbers get repeated wrong all the time. Capital One's 2019 breach affected about 100 million people in the U.S., but the number of exposed Social Security numbers (SSNs) was about 140,000 (Capital One Financial Corp., 2019). In SolarWinds' 2020 incident, fewer than 18,000 customers may have installed the trojanized Orion update; the company later estimated that fewer than 100 customers were actually exploited (SolarWinds Corporation, 2020, 2021). Get the number wrong and you learn the wrong lesson. SolarWinds was a selective campaign: the backdoor landed in many places but was used against only a handful of targets.

**Table 1.** Eight mega-breaches according to primary sources

| Case | Occurred / disclosed | Confirmed scale | Initial vector |
| --- | --- | --- | --- |
| Target | 2013 / 12/2013 | ~40 million cards; contact data for up to 70 million people | HVAC contractor's credentials |
| JPMorgan Chase | 2014 / 10/2014 | 76 million households + 7 million small businesses | no primary source yet |
| OPM | 2014–2015 / 2015 | 21.5 million background-investigation records; 5.6 million fingerprints | contractor KeyPoint's credentials |
| Yahoo | 2013 and 2014 / 2016–2017 | all ~3 billion accounts (2013 breach) | no primary source yet |
| Equifax | 2017 / 2017 | ~147–148 million people | unpatched Apache Struts |
| Capital One | 2019 / 7/2019 | ~100 million (U.S.) + 6 million (Canada); ~140,000 SSNs | cloud misconfiguration |
| SolarWinds | from 3/2020 / 12/2020 | < 18,000 may have installed; < 100 exploited | trojanized Orion update |
| Colonial Pipeline | 2021 / 2021 | pipeline supplying 45% of East Coast fuel (stated at a hearing) | legacy VPN with password only |

*Sources: sections 3.1–3.8.*

These cases are worth re-reading now because organizations are handing AI agents credentials, tool-calling rights, and read access to internal data. Those are exactly the surfaces that were exploited in the mega-breaches (→ risks of agentic AI). Section 2 lays out the reading and coding method, section 3 walks through each case, section 4 compares them, section 5 puts them in statistical context, and section 6 turns to AI.

## 2. Method: case selection, source hierarchy, and codebook

### 2.1. Case selection

The eight cases are a convenience sample. They are the breaches most often cited in introductory cybersecurity material, they are large, and they were investigated publicly. That selection creates selection bias, so every count in this article describes this eight-case sample and nothing more.

### 2.2. Source hierarchy

Tier 1 is government and legal documents: reports from the U.S. Congress and the Government Accountability Office (GAO); releases from the FTC, the Securities and Exchange Commission (SEC), the Office of the Comptroller of the Currency (OCC), and the Department of Justice (DOJ); CISA advisories; SEC filings (8-K, 10-K); Executive Order 14028; and hearing transcripts. Tier 2 is scholarly books and peer-reviewed papers. Tier 3 is journalism, used only when the first two tiers are missing and always labeled. The three congressional reports on Target, OPM, and Equifax were written by Majority Staff (staff of the party holding the committee majority), so they may lean one way.

### 2.3. Codebook

Daswani and Elbayadi (2021) split the root causes of breaches into two layers. The management layer has three failures: not prioritizing security, not investing in security, and not executing on security initiatives already in place. The technical layer has six causes: phishing, malware, software vulnerabilities, compromised or abused third parties, unencrypted data, and inadvertent employee mistakes. This article uses that framework with one adjustment: code T1 widens "phishing" to "compromised or abused credentials." The reason is that in many cases the primary sources confirm only that a valid credential was used, not how it leaked.

**Table 2.** Nine-code codebook (definitions paraphrased, adapted from Daswani & Elbayadi, 2021)

| Code | Root cause | What to look for in investigation documents |
| --- | --- | --- |
| T1 | Compromised or abused credentials (account takeover, including phishing and missing MFA) | attacker logs in with a valid account; password-only account |
| T2 | Malware (including ransomware, backdoors) | malicious software installed or distributed |
| T3 | Unpatched software vulnerability | published CVE, patch available but not applied |
| T4 | Compromised or abused third party | contractor or software vendor is the way in |
| T5 | Unencrypted data or credentials | sensitive data or passwords stored in plaintext |
| T6 | Inadvertent employee error (including misconfiguration) | misconfiguration, misdelivery, accidental exposure |
| M1 | Failure to prioritize security | leadership neglect, organizational culture |
| M2 | Failure to invest | budget shortfall, legacy systems never replaced |
| M3 | Failure to execute | tools or processes exist but are not used |

Each cell of the matrix gets one of three values: P (primary evidence), S (secondary sources only), or blank (not enough evidence). The coding is this article's interpretation, done by a single coder in a single pass; you can check every cell against the sources in section 3. Two biases are worth keeping in mind. One is hindsight bias: after an incident, every signal looks like something that "should have been caught." The other is that a more thoroughly investigated case will collect more P cells.

<div class="callout callout-example">
<p class="callout-title">Applying the codebook to a sentence from an investigation report</p>

The sentence "background-investigation data was not encrypted" in the OPM report yields cell T5 at level P. The sentence "OPM had not implemented OMB's MFA requirement" yields two cells: T1 (password-only accounts) and M3 (a requirement existed but was not executed). The sentence "according to press reports, one server lacked 2FA" at JPMorgan Chase yields only cell T1 at level S.

</div>

One case can carry several technical codes because a breach is a chain of steps (get in with a credential, install malware, escalate privileges, exfiltrate data), the same "kill chain" view used in the Senate report on Target. Management codes are assigned only when the investigation documents describe decisions, processes, or culture inside the victim organization itself.

## 3. Eight cases, re-read from primary sources

Each case follows the same frame: timing, scale, initial vector, point of failure, consequences, root-cause codes.

### 3.1. Target (2013)

The Senate Commerce Committee's "kill chain" analysis (Majority Staff) concludes that the attackers entered Target's network with credentials stolen from HVAC contractor Fazio Mechanical Services, then installed malware on point-of-sale systems (U.S. Senate Committee on Commerce, Science, and Transportation, 2014). According to the report, Target might have stopped the attack at the first step if it had required two-factor authentication for vendors. The report also cites Bloomberg Businessweek to say that the FireEye intrusion detection system raised alerts that the security team did not act on. That detail is something the congressional report took from the press.

On December 19, 2013, Target confirmed that about 40 million card accounts had been exposed; on January 10, 2014, it disclosed that contact information for up to 70 million people had also been taken (Target Corporation, 2014). The two sets may partly overlap. By January 31, 2015, cumulative breach-related expenses stood at $252 million, less $90 million in expected insurance recoveries, for $162 million net (Target Corporation, 2015).

An HVAC contractor has no reason to touch a payment system. The lesson from Target: third-party access should be narrow and protected by MFA, and an alert is only worth something when someone is assigned to handle it.

Codes: T1, T4, T2 (P); M3 (P, ignored alerts and no 2FA requirement for vendors).

### 3.2. JPMorgan Chase (2014)

The Form 8-K filed on October 2, 2014, reported that the names, addresses, phone numbers, and email addresses of about 76 million households and 7 million small businesses had been exposed; the bank found no evidence that account numbers, passwords, dates of birth, or SSNs were compromised (JPMorgan Chase & Co., 2014). According to press reports, the attackers got in through a server that lacked 2FA; no primary source confirms this. Because the exposed data was contact information, the most obvious risk is targeted phishing aimed at the bank's real customers. That is why JPMorgan Chase has just one cell, at level S. The M3 cell is left blank: no source yet shows that the bank had a process in place and failed to follow it.

Codes: T1 (S).

### 3.3. OPM (2014–2015)

The House Oversight Committee's report (Majority Staff, September 7, 2016) is the most detailed investigation in the sample (U.S. House Committee on Oversight and Government Reform, 2016). Credentials belonging to background-investigation contractor KeyPoint were the initial vector; the attackers later escalated to domain administrator privileges. Background-investigation data was not encrypted, and the Office of Personnel Management (OPM) had not implemented the Office of Management and Budget's (OMB) long-standing requirement for MFA for employees and contractors. The report concludes that this was a failure of "culture and leadership, not technology."

Scale: background-investigation records for 21.5 million people; fingerprints for 5.6 million people, a figure OPM raised from about 1.1 million on September 23, 2015 (U.S. Office of Personnel Management, 2015); and a separate incident involving 4.2 million personnel records. The report says the intelligence value of the stolen data "cannot be overstated, nor will it ever be fully known."

OPM matches more codes in the codebook than any other case. A leaked credit card number can be replaced with a new card; security clearance files and fingerprints cannot be "reissued" at all.

Codes: T1, T4, T5, M1, M3 (P). M2 is left blank because there is no evidence about budget.

### 3.4. Yahoo (2013 and 2014, disclosed 2016–2017)

Yahoo had two separate breaches. The August 2013 breach was disclosed on December 14, 2016, as affecting more than 1 billion accounts; on October 3, 2017, Yahoo (then part of Oath, a Verizon subsidiary) determined that all of the roughly 3 billion accounts that existed in 2013 had been affected (Yahoo/Oath, 2017). The 2014 breach led to DOJ indictments on March 15, 2017: two officers of Russia's FSB and two co-conspirators copied the User Database around November–December 2014, then used that data to "mint" authentication cookies and access at least 6,500 accounts (U.S. Attorney's Office, Northern District of California, 2017).

For Yahoo, the financial fallout is better documented than the technical details. Verizon cut its price for Yahoo's operating business by $350 million, to about $4.48 billion (Verizon Communications Inc., 2017). The SEC fined Altaba (the new name for what remained of Yahoo) $35 million for failing to disclose the breach to investors (U.S. Securities and Exchange Commission, 2018). 2016 was the year of disclosure, not the year of the breach. That three-year gap is exactly what the fine was about: a public company is also accountable to investors when it is slow to disclose a breach.

Codes: T1 (P, cookie forgery in the 2014 breach, which happened after the database had already been taken); M3 (P, disclosure). The initial vector of both breaches has no primary source.

### 3.5. Equifax (2017)

The House Oversight Committee's report (Majority Staff, December 2018) reconstructs the timeline (U.S. House Committee on Oversight and Government Reform, 2018). The Apache Struts vulnerability CVE-2017-5638 was disclosed on March 7, 2017; an internal alert called for patching within 48 hours, but the ACIS system was not patched. The attack began on May 13, 2017, and lasted 76 days. The attackers found a file containing unencrypted credentials, which let them move beyond the ACIS environment. The device monitoring ACIS traffic had been inactive for 19 months because of an expired certificate. The report concludes the breach was "entirely preventable." GAO summarized four factors based on Equifax's own investigation: identification, detection, segmenting of access to databases, and data governance (U.S. Government Accountability Office [GAO], 2018).

The scale differs by source: the House report says 148 million, the FTC uses about 147 million, and GAO says at least 145.5 million. The number moved because Equifax first announced 143 million and then revised it over time, so "about 147–148 million" is the safe way to put it. On July 22, 2019, Equifax settled with the FTC, the Consumer Financial Protection Bureau (CFPB), and 50 states and territories for at least $575 million and potentially up to $700 million (FTC, 2019).

Equifax is the clearest example of the gap between knowing and doing. The patch was available, the internal alert had gone out, the monitoring device was in place. None of those steps was carried through.

Codes: T3, T5, M3 (P).

### 3.6. Capital One (2019)

According to the July 29, 2019, press release, the breach affected about 100 million people in the U.S. and 6 million in Canada; the exposed data included about 140,000 SSNs, 80,000 linked bank account numbers, and about 1 million Canadian Social Insurance Numbers (SINs); expected costs were $100–150 million in 2019 (Capital One Financial Corp., 2019). DOJ describes the attacker as using a self-built tool to scan for misconfigured Amazon Web Services cloud accounts, then downloading data from more than 30 organizations, Capital One among them (U.S. Attorney's Office, Western District of Washington, 2022).

On August 6, 2020, the OCC fined the bank $80 million for failing to establish effective risk assessment processes before migrating significant IT operations to the public cloud (Office of the Comptroller of the Currency, 2020). A jury convicted the attacker in June 2022 on seven federal counts; on October 4, 2022, the sentence was time served plus 5 years of probation with location and computer monitoring. The U.S. Attorney's Office said it was "very disappointed" with the sentence (U.S. Attorney's Office, Western District of Washington, 2022).

The bank was not fined for using the cloud. It was fined for moving to the cloud before it had a risk assessment process to match. A misconfiguration is one team's mistake; having no process to catch it is the whole organization's.

Codes: T6 (P, misconfiguration), M3 (P). The attacker was not a Capital One employee, so no insider code is assigned.

### 3.7. SolarWinds (2020)

CISA issued advisory AA20-352A on December 17, 2020, and last revised it on April 15, 2021: the intrusion activity began no later than March 2020, and the revision attributes it to the SVR, Russia's foreign intelligence service (Cybersecurity and Infrastructure Security Agency, 2021). SolarWinds' Form 8-K of December 14, 2020, said about 33,000 Orion customers had been notified and fewer than 18,000 may have installed the compromised version; the 8-K of May 7, 2021, estimated that fewer than 100 customers were actually exploited through SUNBURST (SolarWinds Corporation, 2020, 2021).

The policy response was Executive Order 14028, signed on May 12, 2021 (Exec. Order No. 14028, 2021). Section 4 called for guidance on software supply chain security, including vendors providing a software bill of materials (SBOM) to purchasers (Sec. 4(e)(vii)); NTIA was to publish the minimum elements of an SBOM (Sec. 4(f)); Sec. 10(j) defines the SBOM and compares it to the ingredient list on food packaging. Sec. 3(d) required federal agencies to adopt MFA and data encryption within 180 days. The order does not directly require every purchased piece of software to come with an SBOM.

At Target, one small contractor led to one victim. SolarWinds ran the other way: compromise one vendor to gain a foothold in thousands of organizations at once, through an official update that had been trojanized. Peisert et al. (2021) gather the perspectives of many researchers on the incident.

Codes: T4, T2 (P). The victims' management codes are left blank for lack of sources.

### 3.8. Colonial Pipeline (2021)

At a Senate Homeland Security Committee hearing on June 8, 2021, CEO Joseph Blount testified that the attackers came in through a legacy VPN profile that was no longer in use and had only single-factor authentication; he said the password was not a simple one and that how it leaked was still under investigation by Mandiant (U.S. Senate Committee on Homeland Security and Governmental Affairs, 2021). A senator at the hearing noted that Colonial supplies 45% of the East Coast's fuel.

Colonial reported to the FBI that it had paid about 75 bitcoin. On June 7, 2021, DOJ seized 63.7 bitcoin, worth about $2.3 million at the time of seizure, from the DarkSide group (U.S. Department of Justice, 2021).

The release does not state the dollar value of the ransom. The primary sources also do not answer how the VPN password leaked. What is clear is that an account nobody used anymore could still open a door into the network, and that door had only one lock.

Codes: T1, T2 (P); M3 (P, legacy VPN account never disabled).

The diagram below summarizes the chain from way in to consequence for the three clearest cases, based on the sources in sections 3.1, 3.5, and 3.8.

```mermaid
flowchart TB
  subgraph A["Target 2013"]
    A1["HVAC contractor's credentials"] --> A2["Into internal network, no vendor 2FA"]
    A2 --> A3["Malware on point-of-sale systems"]
    A3 --> A4["Alerts not acted on"]
    A4 --> A5["~40 million cards"]
  end
  subgraph B["Equifax 2017"]
    B1["CVE-2017-5638 unpatched"] --> B2["Into ACIS from May 13, 2017"]
    B2 --> B3["Unencrypted credential file"]
    B3 --> B4["Monitoring already off for 19 months, so nothing detected"]
    B4 --> B5["~147–148 million people"]
  end
  subgraph C["Colonial 2021"]
    C1["Legacy VPN password"] --> C2["Single-factor authentication only"]
    C2 --> C3["Ransomware"]
    C3 --> C4["~75 BTC ransom"]
  end
```
*Figure 1. Intrusion paths of three cases: initial vector → point of failure → consequence.*

## 4. Comparison matrix and cross-case patterns

**Table 3.** Coding matrix

| Case | T1 | T2 | T3 | T4 | T5 | T6 | M1 | M2 | M3 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Target | P | P |  | P |  |  |  |  | P |
| JPMorgan Chase | S |  |  |  |  |  |  |  |  |
| OPM | P |  |  | P | P |  | P |  | P |
| Yahoo | P |  |  |  |  |  |  |  | P |
| Equifax |  |  | P |  | P |  |  |  | P |
| Capital One |  |  |  |  |  | P |  |  | P |
| SolarWinds |  | P |  | P |  |  |  |  |  |
| Colonial | P | P |  |  |  |  |  |  | P |

![Root-cause coding matrix](/vault-assets/bv-01-cybersecurity-primer-1-en-d62cd4c8.webp)
*Figure 2. Root-cause coding matrix. Data: Table 3.*

Counting by column, execution failure (M3) has primary evidence in 6 of 8 cases. Compromised or abused credentials (T1) come second with 4 cases (5 if JPMorgan Chase is counted on secondary sources). For Yahoo, T1 is a later step (cookie forgery), not the initial way in. Malware (T2) and third parties (T4) each appear in 3 cases; unencrypted data (T5) in 2; unpatched vulnerabilities (T3), misconfiguration (T6), and failure to prioritize (M1) in 1 each; M2 in none. These are counts within the sample, not rates across the population of breaches.

Three patterns stand out in the matrix. First, credentials travel with third parties. Target and OPM were entered with contractors' credentials, Colonial with a valid VPN account protected only by a password; at the first step, the attackers did not need any sophisticated technical exploit. Second, patching and configuration: Equifax and Capital One broke down in day-to-day operations. Third, execution stands out far more than prioritization or investment. Alerts went unhandled at Target, OMB's MFA requirement went unimplemented at OPM, and a monitoring device sat dead for 19 months at Equifax. SolarWinds is a partial exception (a nation-state adversary), but the vector was still a third party.

The coding framework has weak spots too. It has no dedicated code for asset and account inventory (Colonial's legacy VPN), for cloud misconfiguration (which has to be folded into T6), or for disclosure obligations (Yahoo). An empty M2 column does not mean these organizations invested enough; investigation documents rarely publish security budgets, so M2 is the hardest code to observe.

Why do management failures keep recurring? Anderson and Moore (2006) point to misaligned incentives: the party deciding on security investment is often not the party that bears the loss when a breach happens, just as people with records at Equifax never chose Equifax. Gordon and Loeb (2002) modeled the optimal level of investment and showed that, for the classes of breach probability functions they studied, it never exceeds about 37% (1/e) of the expected loss; not every risk is worth eliminating at any price.

## 5. Checking against empirical evidence: frequency, cost, and heavy tails

### 5.1. Breach size is heavy-tailed

Edwards, Hofmeyr, and Forrest (2016) applied Bayesian models to a public breach dataset: breach size follows a log-normal distribution, and the daily number of breaches follows a negative binomial. They found no upward trend in size or frequency over the decade studied; the attention-grabbing "spikes" are explained by the heavy tail. Wheatley, Maillart, and Sornette (2016), using 2000–2015 data, instead found a truncated Pareto distribution whose tail exponent fell from 0.57 in 2007 to 0.37 in 2015, meaning the tail got heavier. Earlier, Maillart and Sornette (2010) had reported a stable power-law tail with b ≈ 0.7. The groups agree that the tail is very heavy but have not settled the trend over time. That question remains open.

### 5.2. Cost: typical is not the same as average

Romanosky (2016) analyzed more than 12,000 cyber events: the cost of a typical incident was under $200,000, about 0.4% of a firm's annual revenue. Eling and Wirfs (2019) used extreme value theory to separate everyday risk from extreme risk.

Industry reports produce much bigger numbers. IBM's 2025 report, conducted by the Ponemon Institute, surveyed 600 organizations breached between March 2024 and February 2025: the global average cost was $4.44 million, and $10.22 million in the U.S. (IBM, 2025). The two figures do not contradict each other. One is the typical level across all incidents; the other is an average over a sample of confirmed breaches, pulled upward by a few enormous ones.

The Verizon Data Breach Investigations Report (DBIR) 2025 analyzed more than 22,000 incidents, including 12,195 confirmed breaches: credential abuse (22%) and vulnerability exploitation (20%) led the initial vectors; breaches involving a third party doubled to 30%; ransomware was present in 44% of breaches (Verizon, 2025). The DBIR 2026 executive summary shows vulnerability exploitation rising to the most common initial vector (31%), credential abuse falling to 13%, third-party involvement reaching 48%, and ransomware 48% (Verizon, 2026). The DBIR sample is not random and its definitions can change from year to year, so a two-year comparison should be read only as a trend. Even so, both years point to the same three vectors seen in the eight cases: credentials, vulnerabilities, and third parties.

**Table 4.** Five quantitative studies of breach size and cost

| Study | Data | Method | Main finding |
| --- | --- | --- | --- |
| Maillart & Sornette (2010) | identity-loss events | tail analysis | stable power-law tail, b ≈ 0.7 |
| Edwards et al. (2016) | public breaches, ~one decade | Bayesian GLM | log-normal size, negative binomial frequency, no upward trend |
| Wheatley et al. (2016) | breaches 2000–2015 | truncated Pareto | tail exponent 0.57 (2007) → 0.37 (2015), heavier tail |
| Romanosky (2016) | more than 12,000 cyber events | incident costs and causes | typical cost < $200,000, ~0.4% of revenue |
| Eling & Wirfs (2019) | cyber risk loss events | extreme value theory (peaks-over-threshold) | separates everyday and extreme risk; human behavior is the main source |

### 5.3. Reading the statistics correctly

With a heavy-tailed distribution, the mean is a misleading measure. The median and percentiles hold up better against outliers (Bruce & Bruce, 2017), and a few very large observations are enough to drag the mean far from what usually happens (Wheelan, 2013). Figure 3 illustrates this with simulated data (see also [the article on descriptive statistics](/en/blog/data-exploration-using-descriptive-statistics/)).

![Simulated data: 10,000 events drawn from a log-normal distribution (σ = 2, illustrative parameters, not real breach data)](/vault-assets/bv-01-cybersecurity-primer-2-en-00e1d4fe.webp)
*Figure 3. Simulated data: 10,000 events drawn from a log-normal distribution (σ = 2, illustrative parameters, not real breach data). Median ≈ 10,401 records, mean ≈ 71,331; the largest 1% of events account for ≈ 37% of all records.*

```python
import numpy as np
import pandas as pd

# Coding matrix from Table 3: P = primary evidence, S = secondary sources only, "" = insufficient evidence
codes = ["T1", "T2", "T3", "T4", "T5", "T6", "M1", "M2", "M3"]
m = pd.DataFrame({
    "Target":         ["P", "P", "",  "P", "",  "",  "",  "", "P"],
    "JPMorgan Chase": ["S", "",  "",  "",  "",  "",  "",  "", ""],
    "OPM":            ["P", "",  "",  "P", "P", "",  "P", "", "P"],
    "Yahoo":          ["P", "",  "",  "",  "",  "",  "",  "", "P"],
    "Equifax":        ["",  "",  "P", "",  "P", "",  "",  "", "P"],
    "Capital One":    ["",  "",  "",  "",  "",  "P", "",  "", "P"],
    "SolarWinds":     ["",  "P", "",  "P", "",  "",  "",  "", ""],
    "Colonial":       ["P", "P", "",  "",  "",  "",  "",  "", "P"],
}, index=codes).T

summary = pd.DataFrame({
    "primary_only": (m == "P").sum(),      # count only cells with primary evidence
    "incl_secondary": (m != "").sum(),     # also count cells backed by secondary sources only
})
print(summary.sort_values("primary_only", ascending=False))

# Heavy tail: 10,000 SIMULATED "events" from a log-normal (illustrative parameters, not real data)
rng = np.random.default_rng(2026)
x = rng.lognormal(mean=np.log(10_000), sigma=2.0, size=10_000)
top1 = np.sort(x)[::-1][:100].sum() / x.sum()
print(f"median {np.median(x):,.0f} | mean {x.mean():,.0f} | "
      f"P99 {np.percentile(x, 99):,.0f} | top 1% share of total {top1:.0%}")
```

Mega-breaches are points in the tail. They show which mechanisms are possible, not how likely they are. The fact that "having flaw X" goes together with "being breached" in a set of cases is not causal evidence either (Wheelan, 2013; → [causal inference](/en/blog/causal-inference/)).

## 6. From mega-breaches to AI: predicting the weak spots

This section is reasoning by analogy, not evidence of AI breaches that have already happened (real incidents are covered in the article on breaches on and with AI). If eight cases ran through a small set of root causes, where would those causes show up in an AI agent system?

**Table 5.** Mapping classic root causes to AI attack surfaces

| Code and example cases | Corresponding surface in an AI system | Suggested control | Sources |
| --- | --- | --- | --- |
| T4 third party (Target, OPM, SolarWinds) | model weights, datasets, ML libraries, third-party tools and servers the agent calls | AI-BOM; supply chain risk management | Bennet et al., 2025; Boyens et al., 2022; Souppaya et al., 2022 |
| T1 credentials, missing MFA (Target, OPM, Colonial) | agent holding tokens, steered through indirect prompt injection | least privilege; isolate untrusted data; human approval for high-risk actions | Greshake et al., 2023; Beurer-Kellner et al., 2025 |
| T3 unpatched vulnerability (Equifax) | agent frameworks and runtimes, ML libraries | version inventory, patch by deadline | Verizon, 2026; Vassilev et al., 2025 |
| T5 unencrypted (OPM, Equifax) | prompt logs, vector stores, config files holding API keys | encryption at rest; no plaintext secrets | Exec. Order No. 14028, 2021 |
| T2 ransomware (Colonial) | training data, vector stores, agent configuration | backups isolated from the main network, tested restores | Oz et al., 2022 |
| M3 execution (6/8 cases) | unclear who owns the agent, who approves its permissions, who reads the logs | Govern function | National Institute of Standards and Technology, 2024; Tabassi, 2023 |

### 6.1. Supply chain: from SBOM to AI-BOM

In an AI system there are far more third parties: models downloaded from public hubs, datasets labeled by someone else, open-source ML libraries, and the tools and servers an agent is allowed to call. Attacks on the open-source supply chain have been classified in detail, from injecting malicious code into popular packages to registering look-alike package names (Ohm et al., 2020; Ladisa et al., 2023). An SBOM tells you which components a piece of software contains, although adoption still faces real problems with tooling and data quality (Xia et al., 2023; Stalnaker et al., 2024). The AI extension is the AI bill of materials (AI-BOM): SPDX 3.0 already has profiles for AI and datasets (Bennet et al., 2025), and the community is building an open AI-BOM standard (Rajbahadur et al., 2025). Regulation is discussed further in the article on AI governance and regulation.

### 6.2. Credentials and MFA: when the attacker doesn't need a password

MFA is the right control for the credential problem: in Google's data, device-based login challenges blocked more than 94% of account takeovers that started with phishing (Doerfler et al., 2019), and 7–25% of exposed passwords matched the victim's Google account (Thomas et al., 2017). With AI agents, the problem moves. The agent is already logged in and already holds the token. An attacker only has to plant instructions in data the agent will read (a web page, an email, a document) to get the agent to use its own permissions; Greshake et al. (2023) call this indirect prompt injection and demonstrate it on real applications built on large language models. MFA protects the moment a human logs in. It does not check each action the agent takes afterward. Proposed design patterns separate the part that processes untrusted data from the part that has permission to act (Beurer-Kellner et al., 2025); high-risk actions such as moving money, sending data outside, or deleting still need human approval (→ risks of agentic AI).

### 6.3. Patching and governance

The Equifax lesson carries over unchanged to agent frameworks and runtimes, now that vulnerability exploitation leads the initial vectors (Verizon, 2026). AI systems also face their own attack types, such as data poisoning, model extraction, and prompt injection, which NIST has catalogued (Vassilev et al., 2025).

The AI version of code M3 is an agent deployed with no owner, no one reviewing its permissions, and no one reading its logs. Cybersecurity Framework 2.0 adds a Govern function (National Institute of Standards and Technology, 2024), and the AI Risk Management Framework makes Govern a cross-cutting function alongside Map, Measure, and Manage (Tabassi, 2023). In IBM's 2025 survey, 13% of organizations reported breaches involving AI models or applications, and 97% of those lacked proper AI access controls (IBM, 2025). These are self-reported figures from a non-random sample, so they are only a signal.

## 7. Limitations and conclusion

In this eight-case sample, root causes cluster around a small group of security hygiene failures, and execution failure shows up in nearly every case with a full public investigation. That conclusion has limits: the sample is small and chosen for notoriety, the sources are almost entirely American, the three congressional reports were written by Majority Staff, there was a single coder, and the initial vectors at Yahoo and JPMorgan Chase still lack primary sources. This article does not claim that MFA prevents breaches. What it can say is that missing MFA is common to many cases in the sample, and that in independent data, device-based MFA blocked most phishing-driven account takeovers (Doerfler et al., 2019). Nor does it predict that AI agents will be exploited along exactly the paths described, only that those paths already exist. The step you can take right now is to answer the five questions below before granting an agent access.

<div class="callout callout-note">
<p class="callout-title">Five questions to ask before giving an AI agent access</p>

1. Which third-party models, libraries, tools, and servers does the agent use, and is that list (the AI-BOM) updated when it changes?
2. Which credentials does the agent hold, is their scope as narrow as possible, and do tokens expire and can they be revoked?
3. Is untrusted data (web pages, email, files sent by outsiders) kept separate from the part that can take actions?
4. Which actions require human approval, and who reads the agent's action logs?
5. Who owns the agent, and who reviews its permissions and shuts down agents or accounts that are no longer in use?

</div>

### Frequently asked questions

**Did SolarWinds get 18,000 organizations hacked?** No. Fewer than 18,000 customers may have installed the trojanized Orion version; fewer than 100 were actually exploited (SolarWinds Corporation, 2020, 2021).

**Does MFA protect AI agents?** MFA protects the step where a human logs in. An agent steered through prompt injection uses its own valid session, so you also need architectural controls and human approval for high-risk actions (Greshake et al., 2023; Beurer-Kellner et al., 2025).

## References

Anderson, R., & Moore, T. (2006). The economics of information security. *Science, 314*(5799), 610–613. https://doi.org/10.1126/science.1130992

Bennet, K., Rajbahadur, G. K., Suriyawongkul, A., & Stewart, K. (2025). *Implementing AI bill of materials (AI BOM) with SPDX 3.0: A comprehensive guide to creating AI and dataset bill of materials* (arXiv:2504.16743) [Preprint]. arXiv. https://arxiv.org/abs/2504.16743

Beurer-Kellner, L., Buesser, B., Creţu, A.-M., Debenedetti, E., Dobos, D., Fabian, D., Fischer, M., Froelicher, D., Grosse, K., Naeff, D., Ozoani, E., Paverd, A., Tramèr, F., & Volhejn, V. (2025). *Design patterns for securing LLM agents against prompt injections* (arXiv:2506.08837) [Preprint]. arXiv. https://arxiv.org/abs/2506.08837

Boyens, J., Smith, A., Bartol, N., Winkler, K., Holbrook, A., & Fallon, M. (2022). *Cybersecurity supply chain risk management for systems and organizations* (NIST SP 800-161r1). National Institute of Standards and Technology. https://doi.org/10.6028/NIST.SP.800-161r1

Bruce, P., & Bruce, A. (2017). *Practical statistics for data scientists*. O'Reilly Media.

Cal. Civ. Code § 1798.82 (2022). https://law.justia.com/codes/california/2022/code-civ/division-3/part-4/title-1-81/section-1798-82/

Capital One Financial Corp. (2019, July 29). *Capital One announces data security incident* [Press release; Exhibit 99.1 to Form 8-K]. https://www.sec.gov/Archives/edgar/data/927628/000092762819000262/exhibit991-pressrelease72919.htm

Cybersecurity and Infrastructure Security Agency. (2021). *Advanced persistent threat compromise of government agencies, critical infrastructure, and private sector organizations* (Alert AA20-352A; original release December 17, 2020; revised April 15, 2021). https://www.cisa.gov/news-events/cybersecurity-advisories/aa20-352a

Daswani, N., & Elbayadi, M. (2021). *Big breaches: Cybersecurity lessons for everyone*. Apress. https://doi.org/10.1007/978-1-4842-6655-7

Doerfler, P., Thomas, K., Marincenko, M., Ranieri, J., Jiang, Y., Moscicki, A., & McCoy, D. (2019). Evaluating login challenges as a defense against account takeover. In *The World Wide Web Conference* (pp. 372–382). ACM. https://doi.org/10.1145/3308558.3313481

Edwards, B., Hofmeyr, S., & Forrest, S. (2016). Hype and heavy tails: A closer look at data breaches. *Journal of Cybersecurity, 2*(1), 3–14. https://doi.org/10.1093/cybsec/tyw003

Eling, M., & Wirfs, J. (2019). What are the actual costs of cyber risk events? *European Journal of Operational Research, 272*(3), 1109–1119. https://doi.org/10.1016/j.ejor.2018.07.021

Exec. Order No. 14028, 86 Fed. Reg. 26633 (May 17, 2021). https://www.govinfo.gov/content/pkg/FR-2021-05-17/html/2021-10460.htm

Federal Trade Commission. (2006, February 23). *CardSystems Solutions settles FTC charges* [Press release]. http://web.archive.org/web/2009/http://www.ftc.gov/opa/2006/02/cardsystems_r.shtm

Federal Trade Commission. (2019, July 22). *Equifax to pay $575 million as part of settlement with FTC, CFPB, and states related to 2017 data breach* [Press release]. https://www.ftc.gov/news-events/news/press-releases/2019/07/equifax-pay-575-million-part-settlement-ftc-cfpb-states-related-2017-data-breach

Gordon, L. A., & Loeb, M. P. (2002). The economics of information security investment. *ACM Transactions on Information and System Security, 5*(4), 438–457. https://doi.org/10.1145/581271.581274

Greshake, K., Abdelnabi, S., Mishra, S., Endres, C., Holz, T., & Fritz, M. (2023). Not what you've signed up for: Compromising real-world LLM-integrated applications with indirect prompt injection. In *Proceedings of the 16th ACM Workshop on Artificial Intelligence and Security* (pp. 79–90). ACM. https://doi.org/10.1145/3605764.3623985

IBM. (2025, July 30). *IBM report: 13% of organizations reported breaches of AI models or applications, 97% of which reported lacking proper AI access controls* [Press release]. https://newsroom.ibm.com/2025-07-30-ibm-report-13-of-organizations-reported-breaches-of-ai-models-or-applications,-97-of-which-reported-lacking-proper-ai-access-controls

JPMorgan Chase & Co. (2014, October 2). *Form 8-K*. U.S. Securities and Exchange Commission. https://www.sec.gov/Archives/edgar/data/19617/000119312514362173/d799478d8k.htm

Ladisa, P., Plate, H., Martinez, M., & Barais, O. (2023). SoK: Taxonomy of attacks on open-source software supply chains. In *2023 IEEE Symposium on Security and Privacy (SP)* (pp. 1509–1526). IEEE. https://doi.org/10.1109/SP46215.2023.10179304

Maillart, T., & Sornette, D. (2010). Heavy-tailed distribution of cyber-risks. *The European Physical Journal B, 75*(3), 357–364. https://doi.org/10.1140/epjb/e2010-00120-8

National Institute of Standards and Technology. (2024). *The NIST Cybersecurity Framework (CSF) 2.0* (NIST CSWP 29). https://doi.org/10.6028/NIST.CSWP.29

Office of the Comptroller of the Currency. (2020, August 6). *OCC assesses $80 million civil money penalty against Capital One* (News Release 2020-101). https://www.occ.gov/news-issuances/news-releases/2020/nr-occ-2020-101.html

Ohm, M., Plate, H., Sykosch, A., & Meier, M. (2020). Backstabber's knife collection: A review of open source software supply chain attacks. In *Detection of Intrusions and Malware, and Vulnerability Assessment (DIMVA 2020)* (pp. 23–43). Springer. https://doi.org/10.1007/978-3-030-52683-2_2

Oz, H., Aris, A., Levi, A., & Uluagac, A. S. (2022). A survey on ransomware: Evolution, taxonomy, and defense solutions. *ACM Computing Surveys, 54*(11s), 1–37. https://doi.org/10.1145/3514229

Peisert, S., Schneier, B., Okhravi, H., Massacci, F., Benzel, T., Landwehr, C., Mannan, M., Mirkovic, J., Prakash, A., & Michael, J. B. (2021). Perspectives on the SolarWinds incident. *IEEE Security & Privacy, 19*(2), 7–13. https://doi.org/10.1109/MSEC.2021.3051235

Rajbahadur, G. K., Gallaba, K., Rashno, E., Suriyawongkul, A., Bennet, K., Stewart, K., & Hassan, A. E. (2025). *Building an open AIBOM standard in the wild* (arXiv:2510.07070) [Preprint]. arXiv. https://arxiv.org/abs/2510.07070

Romanosky, S. (2016). Examining the costs and causes of cyber incidents. *Journal of Cybersecurity, 2*(2), 121–135. https://doi.org/10.1093/cybsec/tyw001

SolarWinds Corporation. (2020, December 14). *Form 8-K*. U.S. Securities and Exchange Commission. https://www.sec.gov/Archives/edgar/data/1739942/000162828020017451/swi-20201214.htm

SolarWinds Corporation. (2021, May 7). *Form 8-K*. U.S. Securities and Exchange Commission. https://www.sec.gov/Archives/edgar/data/1739942/000173994221000076/swi-20210507.htm

Souppaya, M., Scarfone, K., & Dodson, D. (2022). *Secure Software Development Framework (SSDF) version 1.1* (NIST SP 800-218). National Institute of Standards and Technology. https://doi.org/10.6028/NIST.SP.800-218

Stalnaker, T., Wintersgill, N., Chaparro, O., Di Penta, M., German, D. M., & Poshyvanyk, D. (2024). BOMs away! Inside the minds of stakeholders: A comprehensive study of bills of materials for software systems. In *Proceedings of the IEEE/ACM 46th International Conference on Software Engineering* (pp. 1–13). ACM. https://doi.org/10.1145/3597503.3623347

Tabassi, E. (2023). *Artificial Intelligence Risk Management Framework (AI RMF 1.0)* (NIST AI 100-1). National Institute of Standards and Technology. https://doi.org/10.6028/NIST.AI.100-1

Target Corporation. (2014, January 10). *Target provides update on data breach and financial performance* [Press release]. https://corporate.target.com/press/release/2014/01/target-provides-update-on-data-breach-and-financial-performance

Target Corporation. (2015, March 13). *Form 10-K for the fiscal year ended January 31, 2015*. U.S. Securities and Exchange Commission. https://www.sec.gov/Archives/edgar/data/27419/000002741915000012/tgt-20150131x10k.htm

Thomas, K., Li, F., Zand, A., Barrett, J., Ranieri, J., Invernizzi, L., Markov, Y., Comanescu, O., Eranti, V., Moscicki, A., Margolis, D., Paxson, V., & Bursztein, E. (2017). Data breaches, phishing, or malware? Understanding the risks of stolen credentials. In *Proceedings of the 2017 ACM SIGSAC Conference on Computer and Communications Security* (pp. 1421–1434). ACM. https://doi.org/10.1145/3133956.3134067

U.S. Attorney's Office, Northern District of California. (2017, March 15). *U.S. charges Russian FSB officers and their criminal conspirators for hacking Yahoo and millions of email accounts* [Press release]. https://www.justice.gov/usao-ndca/pr/us-charges-russian-fsb-officers-and-their-criminal-conspirators-hacking-yahoo-and

U.S. Attorney's Office, Western District of Washington. (2022, October 4). *Former hacker sentenced for stealing computer power to mine cryptocurrency and stealing the personal information of more than 100 million people* [Press release]. https://www.justice.gov/usao-wdwa/pr/former-hacker-sentenced-stealing-computer-power-mine-cryptocurrency-and-stealing

U.S. Department of Justice, Office of Public Affairs. (2021, June 7). *Department of Justice seizes $2.3 million in cryptocurrency paid to the ransomware extortionists DarkSide* [Press release]. https://www.justice.gov/archives/opa/pr/department-justice-seizes-23-million-cryptocurrency-paid-ransomware-extortionists-darkside

U.S. Government Accountability Office. (2018, August 30). *Data protection: Actions taken by Equifax and federal agencies in response to the 2017 breach* (GAO-18-559). https://www.gao.gov/products/gao-18-559

U.S. House Committee on Oversight and Government Reform, Majority Staff. (2016, September 7). *The OPM data breach: How the government jeopardized our national security for more than a generation*. https://oversight.house.gov/wp-content/uploads/2016/09/The-OPM-Data-Breach-How-the-Government-Jeopardized-Our-National-Security-for-More-than-a-Generation.pdf

U.S. House Committee on Oversight and Government Reform, Majority Staff. (2018, December). *The Equifax data breach*. https://oversight.house.gov/wp-content/uploads/2018/12/Equifax-Report.pdf

U.S. Office of Personnel Management. (2015, September 23). *Statement by OPM Press Secretary Sam Schumach on background investigations incident*. http://web.archive.org/web/20150925082506/https://www.opm.gov/news/releases/2015/09/cyber-statement-923/

U.S. Securities and Exchange Commission. (2018, April 24). *Altaba, formerly known as Yahoo!, charged with failing to disclose massive cybersecurity breach; agrees to pay $35 million* (Press Release 2018-71). https://www.sec.gov/newsroom/press-releases/2018-71

U.S. Senate Committee on Commerce, Science, and Transportation, Majority Staff. (2014, March 26). *A "kill chain" analysis of the 2013 Target data breach*. https://www.commerce.senate.gov/services/files/24d3c229-4f2f-405d-b8db-a3a67f183883

U.S. Senate Committee on Homeland Security and Governmental Affairs. (2021, June 8). *Threats to critical infrastructure: Examining the Colonial Pipeline cyberattack* (S. Hrg. 117-429). https://www.govinfo.gov/content/pkg/CHRG-117shrg46569/html/CHRG-117shrg46569.htm

Vassilev, A., Oprea, A., Fordyce, A., Anderson, H., Davies, X., & Hamin, M. (2025). *Adversarial machine learning: A taxonomy and terminology of attacks and mitigations* (NIST AI 100-2e2025). National Institute of Standards and Technology. https://doi.org/10.6028/NIST.AI.100-2e2025

Verizon. (2025, April 23). *2025 Data Breach Investigations Report* [Press release]. https://www.verizon.com/about/news/2025-data-breach-investigations-report

Verizon. (2026). *2026 Data Breach Investigations Report: Executive summary*. https://www.verizon.com/business/resources/executivebriefs/2026-dbir-executive-summary.pdf

Verizon Communications Inc. (2017, February 21). *Form 8-K*. U.S. Securities and Exchange Commission. https://www.sec.gov/Archives/edgar/data/732712/000119312517049434/d331353d8k.htm

Wheatley, S., Maillart, T., & Sornette, D. (2016). The extreme risk of personal data breaches and the erosion of privacy. *The European Physical Journal B, 89*(1), Article 7. https://doi.org/10.1140/epjb/e2015-60754-4

Wheelan, C. (2013). *Naked statistics: Stripping the dread from the data*. W. W. Norton & Company.

Xia, B., Bi, T., Xing, Z., Lu, Q., & Zhu, L. (2023). An empirical study on software bill of materials: Where we stand and the road ahead. In *2023 IEEE/ACM 45th International Conference on Software Engineering (ICSE)* (pp. 2630–2642). IEEE. https://doi.org/10.1109/ICSE48619.2023.00219

Yahoo/Oath. (2017, October 3). *Yahoo provides notice to additional users affected by previously disclosed 2013 data theft* [Press release; Exhibit 99.1 to Verizon Communications Inc. Form 8-K]. https://www.sec.gov/Archives/edgar/data/732712/000073271217000003/a2017_10x3xoathxexhibitx991.htm
