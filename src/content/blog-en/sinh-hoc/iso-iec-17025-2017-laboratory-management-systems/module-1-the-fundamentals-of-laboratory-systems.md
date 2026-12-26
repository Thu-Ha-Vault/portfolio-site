---
title: >-
  ISO/IEC 17025:2017 for Biology Labs: Requirements, Risk, and the Value of
  Accreditation
type: article
tags:
  - article
  - biology
  - laboratory-quality
  - iso-17025
  - accreditation
section: Sinh học
folder: Sinh học / ISO IEC 17025 2017 Laboratory Management Systems
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Sinh học/BV - Module 1 The Fundamentals of
  Laboratory Systems (EN).md
url: /en/blog/the-fundamentals-of-laboratory-systems/
topic: biology
updated: '2026-12-26'
date: '2026-12-26'
status: draft
lang: en
translationUrl: /blog/the-fundamentals-of-laboratory-systems/
translationTitle: >-
  ISO/IEC 17025:2017 cho phòng thí nghiệm sinh học: yêu cầu, rủi ro và giá trị
  công nhận
description: >-
  What ISO/IEC 17025:2017 covers: scope, shall vs. should, Clauses 4–8,
  risk-based thinking, and what the evidence says about lab accreditation.
isIndex: false
---
ISO/IEC 17025:2017 is the international standard that sets general requirements for the competence, impartiality, and consistent operation of laboratories that test, calibrate, or sample; this article is for biology, biochemistry, and microbiology students and technicians who want to read the standard the right way. The third edition was published in November 2017, replaced the 2005 edition, and puts all of its requirements in five clauses, Clauses 4 through 8. It introduces risk-based thinking, which lets some prescriptive requirements give way to performance-based ones. Across 44 laboratories in Saudi Arabia, the number of nonconformities fell by 41–46% between the initial assessment and the surveillance assessment, but most of the evidence on what accreditation is worth still comes from before-and-after studies with no control group.

<div class="callout callout-note">
<p class="callout-title">Quick summary</p>

- **Scope:** testing, calibration, and sampling associated with them (definition 3.6).
- **How to read it:** only sentences with *shall* are requirements.
- **Structure:** Clause 4 (impartiality, confidentiality) → 5 (structure) → 6 (resources) → 7 (processes) → 8 (management system).
- **Versus 2005:** risk-based thinking, more flexible procedures, a new definition of "laboratory."
- **Evidence:** accreditation goes along with fewer nonconformities, but it does not guarantee correct results on its own.

</div>

## 1. Five numbers, one protocol

In a biochemistry teaching lab, five student groups measured salivary α-amylase activity with the Wohlgemuth method, using the same protocol and the same reagents. They reported 16, 8, 16, 16, and 4 Wohlgemuth units/mL. The data source does not say whether the groups shared one saliva sample or each used saliva from a different person. If it was the same sample, a fourfold spread is a good topic for the end-of-class discussion. In a testing lab that receives samples from clients, it is a question that has to be answered before anyone signs the report: which number goes out, and on what basis should anyone trust it?

ISO/IEC 17025:2017 answers with specific requirements. Who is authorized to perform the measurement? Is the equipment calibrated and traceable? Has the method been validated? Are the records good enough to repeat the measurement? How is the reliability of results monitored? This is the first article in a series on the standard as it applies to biology labs. Sections 2–5 explain the standard from the official text, Section 6 reviews the evidence on accreditation, and Section 7 uses the five numbers above as a teaching example.

## 2. What ISO/IEC 17025:2017 is and what it is for

ISO/IEC 17025:2017 (*General requirements for the competence of testing and calibration laboratories*) was prepared by the ISO Committee on Conformity Assessment (CASCO) and approved by both ISO and IEC. It is the third edition, published in November 2017, and it replaces ISO/IEC 17025:2005 (ISO/IEC, 2017a).

**Scope and purpose.** The standard sets general requirements for the competence, impartiality, and consistent operation of laboratories. It applies to every organization that performs laboratory activities, regardless of the number of personnel. According to the Introduction, its aim is to promote confidence in the operation of laboratories and to help them demonstrate that they operate competently and can generate valid results. It also helps harmonize procedures and supports the acceptance of results between countries (ISO/IEC, 2017a).

**Relationship with ISO 9001.** A laboratory that conforms to ISO/IEC 17025 will generally also operate in line with the principles of ISO 9001 (ISO/IEC, 2017a), but it does not need ISO 9001 certification. The reverse does not hold. Annex B states that a management system conforming to ISO 9001 does not, by itself, demonstrate the competence to produce technically valid results; that competence is demonstrated through Clauses 4–7.

**Three kinds of activity.** Definition 3.6 describes a "laboratory" as a body that performs one or more of the following: testing, calibration, and sampling associated with subsequent testing or calibration (ISO/IEC, 2017a). Sampling stands alongside the other two because no amount of measurement accuracy can rescue a badly taken sample. A water bottle filled at the wrong spot gives a correct number for the bottle and a wrong one for the water source.

```mermaid
flowchart TB
    L["Laboratory (definition 3.6)"] --> T["Testing<br/>e.g., enumerating Salmonella<br/>in food"]
    L --> C["Calibration<br/>e.g., calibrating micropipettes,<br/>spectrophotometers"]
    L --> S["Sampling associated with<br/>testing/calibration<br/>e.g., collecting water for analysis"]
```

*Figure 1. The three laboratory activities in definition 3.6 of ISO/IEC 17025:2017, with biology examples.*

**Accreditation is not certification.** A laboratory is not certified to ISO 17025; it is accredited. An accreditation body assesses technical competence against ISO/IEC 17025 for a defined scope of tests or calibrations, and that body must itself meet ISO/IEC 17011:2017 (ISO/IEC, 2017b). In Vietnam, the Bureau of Accreditation (BoA), the national accreditation body, runs the VILAS program. According to BoA, the program is built on ISO/IEC 17011, uses ISO/IEC 17025 to assess testing and calibration laboratories, has been a signatory to the APAC and ILAC mutual recognition arrangements (MRA) since 2000, and has accredited more than 1,000 laboratories (BoA, n.d.). The application and assessment steps are procedures of the accreditation body, not requirements of 17025. On the laboratory side, Macchi Silva and Ribeiro (2019) propose a model of the activities needed to obtain accreditation, centered on selecting and validating methods, the topic of a later article.

## 3. Reading the standard correctly: shall, should, may, can

Each verb form in a standard carries its own level of obligation, following the conventions of the ISO/IEC Directives, Part 2 (ISO/IEC, 2021). The Introduction to ISO/IEC 17025:2017 restates the four forms (Table 1).

**Table 1.** The four verbal forms in ISO/IEC 17025:2017

| Form | Meaning | Paraphrased example from the standard |
|---|---|---|
| shall | requirement | The laboratory must identify risks to its impartiality on an ongoing basis (4.1.4). |
| should | recommendation | Measurement uncertainty should be considered during verification (Note 1 to 3.8). |
| may | permission | The object of verification may be a process, a material, or a measuring system (Note 2 to 3.8). |
| can | possibility | Validation techniques can include interlaboratory comparison (NOTE 2 to 7.2.2.1). |

The upshot is that only sentences with "shall" are requirements a laboratory has to show it meets. Annexes A and B are labeled "informative," meaning they are there to explain.

<div class="callout callout-example">
<p class="callout-title">Try classifying these</p>

1. "The laboratory shall be able to demonstrate how it eliminates or minimizes risks to impartiality." → requirement (shall, 4.1.5).
2. "Relationships of personnel do not necessarily present a risk to impartiality." → explanation, not a requirement (4.1.4).
3. "Documents can be in paper or digital form." → possibility (can, note to 8.3.1).

</div>

## 4. The five requirement clauses: Clauses 4–8

Clauses 1–3 cover scope, normative references, and terms. The requirements sit in Clauses 4–8. You can read them as five questions in a row, where each one only makes sense once the previous one has been answered (Figure 2).

```mermaid
flowchart TB
    A["Clause 4 – General requirements<br/>Are we impartial and confidential?"] --> B["Clause 5 – Structural requirements<br/>Are organization and responsibilities clear?"]
    B --> C["Clause 6 – Resource requirements<br/>Enough people, facilities, equipment, traceability?"]
    C --> D["Clause 7 – Process requirements<br/>Do our processes give valid results?"]
    D --> E["Clause 8 – Management system requirements<br/>Does the system catch its own errors and improve?"]
```

*Figure 2. The five requirement clauses of ISO/IEC 17025:2017 and the question each one answers.*

### 4.1. Clause 4: impartiality and confidentiality

Section 4.1 (Impartiality) requires management to commit to impartiality and not to let commercial, financial, or other pressures compromise it. The laboratory must identify risks to impartiality on an ongoing basis, including risks arising from the relationships of its personnel, and be able to show how it eliminates or minimizes them (ISO/IEC, 2017a).

Section 4.2 (Confidentiality) asks for more than keeping results private. The laboratory manages all information obtained or created during its work through legally enforceable commitments. Information it intends to make public has to be disclosed to the client in advance. Information about the client obtained from other sources must also be kept confidential (ISO/IEC, 2017a).

### 4.2. Clause 5: structure

The laboratory must be a legal entity or a defined part of one; a government laboratory is deemed a legal entity. The laboratory must also identify the management with overall responsibility, define and document the range of its activities, define its organization, responsibilities, and authorities, and have personnel with the authority and resources to maintain the management system (ISO/IEC, 2017a).

### 4.3. Clause 6: resources

Clause 6 has six sections: 6.1 general; 6.2 personnel (competence, training, supervision, authorization); 6.3 facilities and environmental conditions, with a note listing microbial contamination, dust, humidity, and temperature; 6.4 equipment, including software, reference materials, reagents, and consumables; 6.5 metrological traceability; and 6.6 externally provided products and services (ISO/IEC, 2017a). Traceability means a measurement result can be related to a reference through an unbroken chain of calibrations. Annex A explains the concept further. ILAC's current policy is ILAC P10:07/2020, in effect since July 2021 (ILAC, 2020).

### 4.4. Clause 7: processes

Clause 7 is the longest, with 11 sections: 7.1 review of requests, tenders, and contracts; 7.2 selection, verification, and validation of methods; 7.3 sampling; 7.4 handling of test or calibration items; 7.5 technical records; 7.6 evaluation of measurement uncertainty; 7.7 ensuring the validity of results; 7.8 reporting of results; 7.9 complaints; 7.10 nonconforming work; and 7.11 control of data and information management (ISO/IEC, 2017a).

Reading Clause 7 takes a few definitions from Clause 3. Verification (3.8) is the provision of objective evidence that an item fulfills specified requirements. Validation (3.9) is verification where those requirements are adequate for an intended use. A decision rule (3.7) describes how measurement uncertainty is accounted for when stating conformity with a requirement; ILAC G8:09/2019 gives guidance on setting one (ILAC, 2019). An interlaboratory comparison (3.3) takes place between two or more laboratories under predetermined conditions. Proficiency testing (3.5) evaluates participant performance against pre-established criteria by means of interlaboratory comparisons. An intralaboratory comparison (3.4) is the same kind of exercise within a single laboratory (ISO/IEC, 2017a).

### 4.5. Clause 8: management system

Clause 8 offers two options. Option A lists at least eight elements: management system documentation (8.2), control of documents (8.3), control of records (8.4), actions to address risks and opportunities (8.5), improvement (8.6), corrective actions (8.7), internal audits (8.8), and management reviews (8.9). Option B is for laboratories that already run a management system under ISO 9001 that can support the consistent fulfillment of Clauses 4–7; such a system meets at least the intent of 8.2–8.9 (ISO/IEC, 2017a). For internal audits, the standard points to ISO 19011 for guidance. The current edition is ISO 19011:2026, the fourth edition (ISO, 2026).

## 5. What changed from the 2005 edition

The Foreword lists three main changes. First, risk-based thinking allows some prescriptive requirements to be reduced and replaced by performance-based requirements. Second, there is more flexibility in the requirements for processes, procedures, documented information, and organizational responsibilities. Third, the standard adds a definition of "laboratory" (ISO/IEC, 2017a). The Introduction adds that it is up to the laboratory itself to decide which risks and opportunities need to be addressed.

Section 5.5 c is one example of the shift. Instead of listing mandatory procedures, it requires procedures to be documented to the extent necessary to ensure consistent application and valid results. The standard also never uses the phrase "quality manual." Option A only requires that policies, objectives, and related documentation be included in, referenced from, or linked to the management system (8.2). A small lab can keep all of that in one document; a large center can split it across many.

**Table 2.** What to know when moving to the 2017 edition

| Aspect | 2017 edition | Practical meaning |
|---|---|---|
| Structure | Clauses 4–8, aligned with other conformity assessment standards | reorganize existing documents |
| Risk | actions to address risks and opportunities (8.5) | the lab decides which risks to address |
| Procedures | documented "to the extent necessary" (5.5 c) | fewer mandatory procedures, more burden of proof |
| Definitions | 3.6 "laboratory" includes sampling | sampling falls within the scope of assessment |
| Terminology | harmonized with the International Vocabulary of Metrology (VIM) | use metrology terms correctly |
| Management system | Option A or B | a lab with ISO 9001 does not need a second system |

A testing laboratory at the IAEA describes a transition that began with a gap analysis between its existing system and the new standard, followed by document updates, staff training, internal audits, and participation in proficiency testing (Hajek et al., 2023). In Indonesia, the difficulties included staff who had not yet absorbed the new structure and old documents that had to be rewritten (Krismastuti & Habibie, 2022). The transition period was three years. According to the joint ISO–ILAC communiqué, accreditations to the 2005 edition ceased to be valid on November 30, 2020 (ILAC, 2018).

## 6. Is accreditation worth it? The empirical evidence

The studies below measure the effect of accreditation in different ways.

### 6.1. Benefits

In Nigeria, the drug-testing laboratory of NAFDAC, the national drug regulator, saw a statistically significant drop in nonconformities between assessments before and after accreditation over 2013–2017, both in number and in severity; those assessments were based on the 2005 edition (Okezue et al., 2020). In Saudi Arabia, a study of 44 laboratories accredited to the 2017 edition found that nonconformities fell by 46% in calibration labs and 41% in testing labs between the initial and surveillance assessments (Alomair et al., 2025). At Aga Khan University Hospital in Nairobi, most pre-analytical, analytical, and post-analytical quality indicators improved during the 2009–2012 accreditation process (Kibet et al., 2014). That study used ISO 15189, the standard for medical laboratories, so it is only indirect evidence.

### 6.2. Barriers

Financial cost and technical requirements are major hurdles in many low-income countries (Okezue et al., 2020). In Brazil, a survey of 28 forensic genetics laboratories found high compliance with the items that national regulations already made mandatory. Compliance dropped sharply for items that required buying outside services: 29% for calibration and 14% for proficiency testing from an accredited provider (Bezerra et al., 2025). In Indonesia, the hardest part was the resource requirements of Clause 6 (Krismastuti & Habibie, 2022). In Central Africa, a review of microbiology laboratories doing disease and antimicrobial-resistance surveillance in the ECCAS bloc from 2000 to 2021 found only three laboratories accredited to ISO/IEC 17025 in the entire subregion (Vounba et al., 2022).

### 6.3. University and research laboratories

At Mariano Gálvez University in Guatemala, building a quality system based on ISO 17025 and ISO 15189 in a teaching environment ran into specific obstacles but proved feasible (Solis-Rouzant, 2015). In Mexico, a laboratory accredited to the 2017 edition estimated measurement uncertainty while validating two SARS-CoV-2 antibody neutralization assays (TCID50 and FRNT). FRNT was more sensitive but showed greater variability between analysts, and the authors stressed analyst training and assay standardization (Reyna-Rosas et al., 2026).

### 6.4. The limits of accreditation

Doyle (2024) discusses the forensic DNA laboratory that came under inquiry in Queensland, Australia. In Doyle's view, conformance to ISO/IEC 17025:2017 is enough to assure quality if it is applied properly and treated as a tool for continual improvement; the laboratory in question had not truly conformed. Olson and Pridgen (2026) go further. Forensic cases in the UK and the US show that serious scientific errors can persist for years in accredited laboratories, and the authors call for more transparency and independent oversight. Both pieces are commentaries, but they agree that a certificate is no substitute for doing the work right every day.

### 6.5. Quality of the evidence

**Table 3.** Studies on the effects of and barriers to accreditation

| Study | Setting | Design | Main finding |
|---|---|---|---|
| Okezue et al. (2020) | Nigeria, drug testing | before–after, 2005 edition | significant drop in NCs |
| Alomair et al. (2025) | Saudi Arabia, 44 labs | initial vs. surveillance | NCs down 46% / 41% |
| Kibet et al. (2014) | Kenya, hospital lab | indicator tracking, ISO 15189 | most indicators improved |
| Bezerra et al. (2025) | Brazil, 28 forensic labs | cross-sectional survey | calibration 29%, PT 14% |
| Vounba et al. (2022) | Central Africa, microbiology | review | 3 accredited labs |
| Doyle (2024); Olson & Pridgen (2026) | forensics | commentary | accreditation is no guarantee |

The "Design" column shows the problem. Most studies are before-and-after comparisons at a single site with no control group, so they cannot separate the effect of accreditation from other changes happening at the same time. The most common outcome is the number of nonconformities, and that number is produced by the assessment process itself. A drop could mean the lab got better, or it could mean staff got used to how assessors ask questions. Among the verified sources, there is no quantitative cost–benefit study. Nor are there data comparing proficiency-testing results between accredited and non-accredited labs, even though that would come closest to measuring whether results are correct.

## 7. A trial gap analysis for a Wohlgemuth measurement

Student teaching labs do not seek accreditation, but running a familiar measurement through the 17025 framework is a quick way to see how the standard works. This is a teaching example, not a real assessment; the principle and calculations of the method are covered in [the article on the Wohlgemuth method](/en/blog/dinh-tinh-va-xac-dinh-hoat-do-cua-enzyme/).

**Table 4.** Gap-analysis checklist for measuring amylase activity by the Wohlgemuth method

| Clause | Question | Typical gap | Suggested action |
|---|---|---|---|
| 6.3, 7.2 | Is incubation at the temperature in the unit definition? | incubated at 50 °C, definition uses 37 °C | incubate at 37 °C or revalidate |
| 6.4, 6.5 | Are pipettes and thermometers calibrated? | not recorded | record equipment ID and calibration date |
| 7.4, 7.5 | Did the groups share one sample? | not recorded | record sample ID, donor, and collection time |
| 7.5 | Are records good enough to repeat the test? | operator and reagent lot missing | shared record form |
| 7.6 | Uncertainty? | a single number reported | report as an interval [A; 2A) |
| 7.7 | Is there an intralaboratory comparison? | five groups but no criteria | set criteria before the session |
| 7.10 | How are outliers handled? | group 5 is two steps off | investigate before use |

The first row is the gap most easily missed. The definition of the Wohlgemuth unit used in teaching protocols is tied to 37 °C, so incubating at 50 °C means using the method outside its original conditions. Section 7.2.2.1 requires validation of standard methods used outside their intended scope or otherwise modified. NOTE 2 to that section uses incubator temperature as its example when testing the robustness of a method (ISO/IEC, 2017a).

The third row decides how to read the whole data set. If all five groups measured the same sample, this is an intralaboratory comparison under definition 3.4, and section 7.7.1 lists intralaboratory comparisons, replicate tests, and blind samples among the ways to monitor the validity of results (ISO/IEC, 2017a). If each group used saliva from a different person, the spread includes person-to-person variation, and without sample IDs there is no way to separate the biological part from the technical part. The analysis below assumes the first case. Because the dilution series doubles at each step, it makes sense to work on a log₂ scale: 16, 8, 16, 16, and 4 become 4, 3, 4, 4, and 2. The code uses an example criterion: anything more than one dilution step from the median gets a closer look.

```python
import numpy as np
import pandas as pd

# Wohlgemuth results from five groups in the same session (units/mL of enzyme solution)
# Assumption: all groups measured the same saliva sample
df = pd.DataFrame({"group": [1, 2, 3, 4, 5], "units": [16, 8, 16, 16, 4]})

# Twofold dilution series: work on log2, one dilution step = 1 log2 unit
df["log2"] = np.log2(df["units"])
med = df["log2"].median()
df["steps_off"] = df["log2"] - med

# Range of the true value implied by the last yellow tube: [A; 2A)
df["range"] = df["units"].astype(str) + "–" + (2 * df["units"]).astype(str)

# Predefined criterion (example): more than 1 dilution step from the median -> review
df["needs_review"] = df["steps_off"].abs() > 1

print(df.to_string(index=False))
print(f"Median log2 = {med:.2f} (≈ {2**med:.0f} units/mL)")
print(f"Geometric mean = {2**df['log2'].mean():.1f} units/mL; SD log2 = {df['log2'].std():.2f}")
```

The code gives a median of 16 units/mL, a geometric mean of 10.6 units/mL, and a standard deviation of 0.89 on the log₂ scale. Group 2 is exactly one step off, which equals the resolution of the method. Only group 5 is two steps off and gets flagged (Figure 3).

![Five Wohlgemuth results from the same session on a log₂ axis](/vault-assets/bv-module-1-the-fundamentals-of-laboratory-1-en-69f4996f.webp)

*Figure 3. Five Wohlgemuth results from the same session on a log₂ axis. Dots are the reported values (lower bounds), gray bars are the range of the true value [A; 2A), and the blue band is ±1 step around the median. Data from a biochemistry teaching lab (teaching example; it is not known whether the groups shared a sample).*

Under 7.10, a flagged result is not deleted but evaluated: how far off it is, whether it affects other results, and whether the work needs to be redone. That takes technical records. Section 7.5.1 requires original observations to be recorded at the time they are made, with the date and the person responsible; 7.5.2 requires every amendment to be traceable to the original (ISO/IEC, 2017a). If the color of each tube was recorded, the series can be reread. The article on the Wohlgemuth method shows that group 5's color series is not monotonic, and the two possible readings give 4 or 16 units/mL. Without the original observations, the 4 can only be kept or dropped on gut feeling.

On uncertainty, section 7.6.3 allows an estimate based on the principles of the method when a rigorous evaluation is not possible (ISO/IEC, 2017a). The last yellow tube only gives a lower bound A, so by the logic of a dilution series the true value lies in [A; 2A); the uncertainty is at least one step. Coskun et al. (2022) propose a way for clinical laboratories to estimate uncertainty from internal quality-control data accumulated over time. For a measurement that only reports results in twofold steps, such data are very coarse. A photometric assay that gives continuous values, such as the [p-NPP assay for lipase](/en/blog/hoat-do-enzyme/), suits that approach better. The Eurachem validation guide (Cantwell, 2025) is the next thing to read.

## 8. Conclusion

ISO/IEC 17025:2017 does not ask how many records a laboratory keeps. It asks whether the number it reports deserves trust, and why. Clauses 4–8 answer in order: impartiality, organization, resources, processes, and then a system that catches its own errors. Accreditation goes along with improvement, but the evidence is still weak, and the forensic cases show it cannot replace a quality culture. For the five numbers from the teaching lab, the fix starts small: record the sample ID and the actual incubation temperature, keep the original observations, and set comparison criteria before measuring.

The next article covers method validation and measurement uncertainty. The third discusses nonconforming work and corrective action.

## Glossary (with the Vietnamese terms used in the Vietnamese edition)

- **accreditation**: công nhận (assessment of competence for a defined scope).
- **certification**: chứng nhận (as with ISO 9001).
- **impartiality**: tính khách quan.
- **metrological traceability**: truy nguyên đo lường.
- **measurement uncertainty**: độ không đảm bảo đo.
- **decision rule**: quy tắc quyết định.
- **proficiency testing**: thử nghiệm thành thạo.
- **verification** / **validation**: kiểm tra xác nhận / xác nhận giá trị sử dụng.
- **nonconformity**: điểm không phù hợp.

## References

Alomair, A., Alfayez, M., Abuhaimed, M., & Alrabeh, M. (2025). Impact of SAAC accreditation on laboratories in Saudi Arabia according to ISO/IEC 17025:2017. *Scientific Reports, 16*(1), 589. https://doi.org/10.1038/s41598-025-30089-z

Bezerra, L. S. de A., Souza-Neto, A. C. de, Chaves, P. B., & Poltronieri, C. F. (2025). Implementation of ISO/IEC 17025 in forensic genetics laboratories in Brazil. *Forensic Science International, 371*, 112489. https://doi.org/10.1016/j.forsciint.2025.112489

Bureau of Accreditation (BoA). (n.d.). *VILAS*. Retrieved December 26, 2026, from https://boa.gov.vn/en/vilas

Cantwell, H. (Ed.). (2025). *Eurachem guide: The fitness for purpose of analytical methods – A laboratory guide to method validation and related topics* (3rd ed.). Eurachem. https://eurachem.org/index.php/publications/guides/mv

Coskun, A., Theodorsson, E., Oosterhuis, W. P., & Sandberg, S. (2022). Measurement uncertainty for practical use. *Clinica Chimica Acta, 531*, 352–360. https://doi.org/10.1016/j.cca.2022.04.1003

Doyle, S. (2024). QHFSS DNA laboratory – ISO/IEC 17025 conformance and accreditation. *Forensic Science International: Synergy, 8*, 100449. https://doi.org/10.1016/j.fsisyn.2023.100449

Hajek, M., Bavio, M. A., Benesch, T. N., Suárez, R. C., Hamel, N., Pinak, M., Tucker, D. M., & Wilding, A. (2023). Experiences in transitioning a testing laboratory to the new ISO/IEC 17025:2017 standard. *Radiation Protection Dosimetry, 199*(15–16), 1670–1673. https://doi.org/10.1093/rpd/ncac209

International Laboratory Accreditation Cooperation. (2018, January 5). *Joint ISO and ILAC 17025:2017 transition communiqué published*. https://ilac.org/latest_ilac_news/joint-iso-and-ilac-170252017-transition-communique-published/

International Laboratory Accreditation Cooperation. (2019). *Guidelines on decision rules and statements of conformity* (ILAC-G8:09/2019). https://ilac.org/latest_ilac_news/revised-ilac-g8-published/

International Laboratory Accreditation Cooperation. (2020). *ILAC policy on metrological traceability of measurement results* (ILAC-P10:07/2020). https://ilac.org/latest_ilac_news/revised-ilac-p10-published/

International Organization for Standardization. (2026). *Guidelines for auditing management systems* (ISO Standard No. 19011:2026, 4th ed.). https://www.iso.org/standard/88984.html

International Organization for Standardization & International Electrotechnical Commission. (2017a). *General requirements for the competence of testing and calibration laboratories* (ISO/IEC Standard No. 17025:2017, 3rd ed.). https://www.iso.org/standard/66912.html

International Organization for Standardization & International Electrotechnical Commission. (2017b). *Conformity assessment — Requirements for accreditation bodies accrediting conformity assessment bodies* (ISO/IEC Standard No. 17011:2017). https://anab.ansi.org/standard/iso-iec-17011/

International Organization for Standardization & International Electrotechnical Commission. (2021). *ISO/IEC Directives, Part 2: Principles and rules for the structure and drafting of ISO and IEC documents* (9th ed.). https://www.iso.org/directives

Kibet, E., Moloo, Z., Ojwang, P. J., Sayed, S., Mbuthia, A., & Adam, R. D. (2014). Measurement of improvement achieved by participation in international laboratory accreditation in sub-Saharan Africa: The Aga Khan University Hospital Nairobi experience. *American Journal of Clinical Pathology, 141*(2), 188–195. https://doi.org/10.1309/AJCPV8A9MRWHGXEF

Krismastuti, F. S. H., & Habibie, M. H. (2022). Complying with the resource requirements of ISO/IEC 17025:2017 in Indonesian calibration and testing laboratories: Current challenges and future directions. *Accreditation and Quality Assurance, 27*(6), 359–367. https://doi.org/10.1007/s00769-022-01523-w

Macchi Silva, V. V., & Ribeiro, J. L. D. (2019). Obtaining laboratory accreditation – required activities. *International Journal of Health Care Quality Assurance, 32*(1), 71–83. https://doi.org/10.1108/IJHCQA-10-2017-0191

Okezue, M. A., Adeyeye, M. C., Byrn, S. J., Abiola, V. O., & Clase, K. L. (2020). Impact of ISO/IEC 17025 laboratory accreditation in sub-Saharan Africa: A case study. *BMC Health Services Research, 20*(1), 1065. https://doi.org/10.1186/s12913-020-05934-8

Olson, A., & Pridgen, B. (2026). The limits of accreditation: Monopoly, insularity, and the need for openness in forensic science. *Forensic Science International: Synergy, 12*, 100671. https://doi.org/10.1016/j.fsisyn.2026.100671

Reyna-Rosas, E., Nieto-Ponce, M., Palencia-Reyes, A., Blancas-Ruíz, C., Carranza, C., Torres, M., & Zamudio-Meza, H. (2026). Associated uncertainty estimation during the validation process of TCID50 and FRNT neutralization assays against SARS-CoV-2 variants, used in population surveillance research and correlates of protection. *Frontiers in Immunology, 17*, 1768395. https://doi.org/10.3389/fimmu.2026.1768395

Solis-Rouzant, P. (2015). Experience of implementing ISO 15189 accreditation at a university laboratory. *EJIFCC, 26*(4), 270–273. https://pmc.ncbi.nlm.nih.gov/articles/PMC4975363/

Vounba, P., Loul, S., Tamadea, L. F., & Siawaya, J. F. D. (2022). Microbiology laboratories involved in disease and antimicrobial resistance surveillance: Strengths and challenges of the central African states. *African Journal of Laboratory Medicine, 11*(1), 1570. https://doi.org/10.4102/ajlm.v11i1.1570
