---
title: >-
  Does More Schooling Pay Off Through Skills or the Diploma? The Evidence on
  Returns
type: article
tags:
  - article
  - ai-development
  - economics-of-education
  - causal-inference
  - labor-economics
section: AI và DEV
folder: AI và DEV / Khoá học AI của Tsing Hua University / Learning Module
vaultPath: >-
  Projects/Portfolio Website/Bài viết/AI và DEV/BV - 04 - Economics of Education
  (EN).md
url: /en/blog/economics-of-education/
topic: ai-development
updated: '2026-12-26'
date: '2026-12-26'
status: draft
order: 4
lang: en
translationUrl: /blog/economics-of-education/
translationTitle: >-
  Học thêm tăng lương vì kỹ năng hay vì tấm bằng? Bằng chứng về lợi suất giáo
  dục
description: >-
  Returns to schooling average about 9% a year. Human capital or signaling? A
  review of sheepskin effects, the Mincer equation and employer learning.
isIndex: false
---
The return to education is the earnings gain associated with one more year of schooling; a synthesis of 1,120 estimates from 139 countries over 1950–2014 puts the average at about 9% per year of schooling (Psacharopoulos & Patrinos, 2018). That number fits all three main theories: human capital (schooling raises productivity), signaling (the diploma certifies ability a person already had) and labor market segmentation (credentials open the door to a high-paying sector). Telling productivity apart from signaling takes research designs that separate the diploma from the skills, and this review sorts eight empirical approaches into five groups according to what each design holds fixed. The results are mixed: in the United States the signaling value of a high school diploma is small and employers learn quickly, at one Colombian university a cut in coursework lowered wages, and some evidence from China and from an elite university in Colombia points to a larger signaling role, though those estimates are less certain (the Chinese study puts the signaling share at 5.5 percentage points against 4.0 for human capital, with no confidence interval for either).

<div class="callout callout-note">
<p class="callout-title">Key takeaways</p>

- The average private return is about 9% per year of schooling; returns to higher education have risen over time, and women earn higher average returns than men (Psacharopoulos & Patrinos, 2018).
- A good causal estimate (instrumental variables, twins) tells you whether more schooling raises an individual's pay, not why.
- To separate human capital from signaling, a design has to hold skills fixed and change the diploma, hold the diploma fixed and change skills, or change how much information employers have.
- U.S. evidence points to a small or short-lived signaling role. Some evidence from China and from an elite Colombian university suggests a larger signaling role, but those estimates are less certain; the balance depends on institutions.
- For an individual decision, the mechanism matters little. For education policy, it decides whether to expand credentials or improve hiring information.

</div>

## 1. What the return to education is and why the mechanism matters

The return to education is usually measured as the percentage increase in earnings when a person completes one more year of school, compared with someone similar on observed characteristics. In the synthesis of 1,120 estimates from 139 countries over 1950–2014 by Psacharopoulos and Patrinos (2018), the average private return is about 9% per year of schooling. The private return to higher education has risen, and women earn higher average returns than men. The "private" return is what the student gets after subtracting the costs they pay; the "social" return also counts public costs and benefits to other people.

Say you are weighing a master's degree. The practical question is whether the cost pays for itself. The cost includes tuition plus the earnings you give up while studying (the opportunity cost). The benefit is the higher pay in the working years that follow. Money today and money thirty years from now are not worth the same, so the flows have to be discounted back to the present, which gives the net present value (NPV).

<div class="callout callout-example">
<p class="callout-title">Hypothetical example: is a two-year master's degree worth it?</p>

Assumptions (not real data): tuition of 100 million VND (Vietnamese dong) a year and forgone earnings of 150 million VND a year, both paid at the start of the first and second years; after graduation, pay is 60 million VND a year higher for 30 years. Total nominal cost is 500 million VND.

</div>

```python
import pandas as pd

# Hypothetical example: 2-year master's program (unit: million VND)
tuition = 100          # tuition per year, paid at the start of the year (t = 0, 1)
forgone_earnings = 150 # earnings given up per year while studying (t = 0, 1)
wage_gain = 60         # yearly wage premium after graduation
years_working = 30     # years the premium is earned (t = 2 ... 31)

cash_flows = [-(tuition + forgone_earnings)] * 2 + [wage_gain] * years_working

def npv(r, cf):
    return sum(c / (1 + r) ** t for t, c in enumerate(cf))

def irr(cf, lo=-0.99, hi=1.0, tol=1e-7):
    # find r such that NPV = 0 by bisection (NPV decreases in r)
    for _ in range(200):
        mid = (lo + hi) / 2
        if npv(mid, cf) > 0:
            lo = mid
        else:
            hi = mid
        if hi - lo < tol:
            break
    return (lo + hi) / 2

table = pd.DataFrame({"discount_rate": [0.03, 0.06, 0.10]})
table["NPV_million_VND"] = table["discount_rate"].apply(lambda r: round(npv(r, cash_flows), 1))
print(table.to_string(index=False))
print("Total cost:", 2 * (tuition + forgone_earnings), "million VND")
print("IRR ≈", round(irr(cash_flows) * 100, 2), "%")
```

The NPV is 649.1 million VND at a 3% discount rate, 293.3 million at 6% and only 36.9 million at 10%; the internal rate of return (IRR) is about 10.87%. Costs are concentrated in the first two years while benefits are spread over thirty, so the answer shifts a lot with the discount rate. The calculation also **does not need to know** why pay is higher. The graduate collects the extra 60 million a year whether the employer is paying for new skills or for the diploma.

Policy is a different matter. If schooling mainly raises productivity (human capital), the social return is no lower than the private return, and expanding education raises output. If schooling is mainly a signal, part of the private return is just a reshuffling of positions between people with and without the credential; the social return may be lower, and once everyone holds the credential it stops distinguishing anyone, which can lead to credential inflation. That is a logical implication of the model (section 2.2), not a measured number. And if the labor market is segmented, schooling is a ticket into the good sector, so policy should target the barriers between sectors (Doeringer & Piore, 1971; Reich et al., 1973).

The sections that follow compare the predictions of the three theories (section 2), explain why ordinary wage regressions cannot settle the question (section 3), sort the empirical approaches by what they hold fixed (sections 4 and 5) and discuss the limits of "years of schooling" as a measure (section 6). This is a narrative review, not a systematic review or meta-analysis: studies were chosen because they are the classic work in each line of research or rare evidence for China and Colombia, and many are summarized from their published abstracts.

## 2. Three theories and their different predictions

### 2.1. Human capital: schooling raises productivity

Human capital theory treats education as an investment in people themselves. Schultz (1961) made the case in his presidential address to the American Economic Association. Becker (1962) gave a theoretical analysis of investment in human capital. Mincer (1958) used the idea to explain the distribution of personal income and later (1974) introduced the earnings function that bears his name. Schultz shared the 1979 Nobel Prize in economics with Arthur Lewis for research on economic development; Becker won in 1992 (NobelPrize.org, n.d.).

The logic is cost–benefit at the margin. Each additional year of school has a declining marginal rate of return (MRR): later years tend to cost more because forgone earnings are larger, and less working time remains to collect the payoff. The marginal cost of funds (MC) is the interest rate the student pays or forgoes. The student stops at the number of years $S^*$ where MRR = MC (Figure 1). People with higher ability or access to cheaper credit choose a larger $S^*$.

![The marginal rule for schooling investment: the student stops where the marginal return equals the marginal cost of funds](/vault-assets/bv-04-economics-of-education-1-en-8bf3d96d.webp)
*Figure 1. The marginal rule for schooling investment: the student stops where the marginal return equals the marginal cost of funds. Illustrative curves, not data.*

The theory makes three distinctive predictions. More schooling raises productivity even without an extra credential. An unfinished year of school is worth nearly as much as a completed one. The social return is no lower than the private return.

### 2.2. Signaling and screening: the diploma certifies existing ability

Signaling theory starts from asymmetric information: workers know their own ability, employers do not. Spence (1973) showed that education can work as a signal even if it does not raise productivity at all, on one condition: the cost of acquiring the signal has to differ enough across senders. Employers can identify high-productivity workers only if schooling is cheaper for them, cheap enough that low-productivity workers choose less of it (Royal Swedish Academy of Sciences, 2001).

Figure 2 illustrates a separating equilibrium with simple numbers. A low-productivity worker produces 1 unit, a high-productivity worker produces 2. The cost of education e is e for the low type and e/2 for the high type. The employer pays 2 to anyone with at least $e^*$ of education and 1 to everyone else. The low type does not imitate if $2 - e^* \le 1$, that is, $e^* \ge 1$; the high type wants the education if $2 - e^*/2 \ge 1$, that is, $e^* \le 2$. Any threshold between 1 and 2 sustains separation, and in this model schooling makes no one more capable. If nobody acquires the signal, the employer pays everyone the same wage, equal to average productivity. That is a pooling equilibrium.

![Separating equilibrium in the Spence model](/vault-assets/bv-04-economics-of-education-2-en-2c3790b6.webp)
*Figure 2. Separating equilibrium in the Spence model. With a threshold of e\* = 1.5, the low type skips school because the cost (1.5) exceeds the wage gain (1); the high type gets the education because it costs only 0.75. Illustrative numbers.*

Arrow (1973) described higher education as a filter, and Stiglitz (1975) developed the theory of screening and its consequences for the income distribution. The two ideas differ in who moves first. A signal is sent by the party with the information. Screening is designed by the party without it, for example by offering a menu of contracts and letting workers sort themselves (Royal Swedish Academy of Sciences, 2001). Akerlof, Spence and Stiglitz shared the 2001 Nobel Prize for their analyses of markets with asymmetric information (NobelPrize.org, n.d.).

If signaling is the main mechanism, we should see pay jump in the year a degree is completed (the sheepskin effect), the role of the diploma fade as employers observe actual productivity (employer learning), and a private return that can exceed the social return. The core idea, as Weiss (1995) puts it, is that firms infer unobserved worker characteristics from schooling, experience or direct measures of job performance.

### 2.3. Labor market segmentation: the credential as a ticket to a good sector

Segmentation theory holds that the labor market is not a single competitive market. Doeringer and Piore (1971) described the internal labor market, where pay and promotion follow the firm's own rules. They distinguished a primary market (stable jobs, high pay, career ladders) from a secondary market (insecure, low-paid work). Reich, Gordon and Edwards (1973) proposed a broader theory of segmentation.

Under this theory, returns to schooling differ across segments, moving between segments is hard, and people with the same education earn different amounts depending on industry, region and ownership type. In China, household registration (hukou) creates exactly this kind of boundary. Meng and Zhang (2001) used two surveys in Shanghai; the migrant survey alone covered 6,609 people, 5,614 of them from rural areas. They found large occupational and wage gaps between rural migrants and urban residents, mostly not explained by differences in productivity.

### 2.4. A bridge: distributive human capital

Wang (2009) proposed classifying human capital along two dimensions: productive or distributive, and private or collective. The idea of "distributive human capital" is close to the signaling argument. Some abilities help a person claim a bigger slice of the pie without making the pie any bigger.

**Table 1.** Three theories, their distinguishing predictions and the designs that test them

| | Human capital | Signaling / screening | Segmentation |
| --- | --- | --- | --- |
| What schooling does | raises productivity | certifies existing ability | opens the door to a good sector |
| Founding authors | Schultz, Becker, Mincer | Spence, Arrow, Stiglitz | Doeringer & Piore; Reich, Gordon & Edwards |
| Schooling–wage correlation | positive | positive | positive |
| Distinguishing prediction | unfinished years have value; less skill means lower pay | pay jumps at the degree year; diploma's role fades with experience | returns differ by sector; hard to switch sectors |
| Social vs. private return | no lower | can be lower | depends on barriers |
| Test design | hold diploma, change skills | hold skills, change diploma; employer learning | compare sectors, job match |

## 3. The Mincer equation and the identification problem

The Mincer earnings function is the most widely used empirical tool in the economics of education (Mincer, 1974):

$$\ln w_i = \beta_0 + \beta_1 S_i + \beta_2 X_i + \beta_3 X_i^2 + u_i$$

where $w$ is the wage, $S$ is years of schooling and $X$ is years of experience. The coefficient $\beta_1$ is usually read as "the return to a year of schooling." That reading rests on two assumptions. First, $\beta_1$ equals the internal rate of return only under certain assumptions about functional form, tuition, taxes, and schooling not interacting with experience; relax them and the IRR estimate changes (Heckman et al., 2006). Second, $\beta_1$ is a causal effect only if years of schooling are uncorrelated with $u$.

The second assumption rarely holds. People with higher ability ($A$) both stay in school longer and get paid more. If $A$ is omitted, the omitted variable bias formula (see the [causal inference article](/en/blog/causal-inference/)) says the OLS coefficient converges to $\beta_1 + \gamma\,\mathrm{Cov}(S,A)/\mathrm{Var}(S)$, where $\gamma$ is the effect of ability on wages. The result is upward bias (ability bias). In the other direction, self-reported schooling contains errors, and random error pulls the coefficient toward zero (attenuation bias, see the [statistics and regression article](/en/blog/statistic-and-regression/)). The two biases push in opposite directions. The small simulation below shows they can nearly cancel out.

```python
import numpy as np
import pandas as pd

rng = np.random.default_rng(2026)
n = 200_000
A = rng.normal(0, 1, n)                      # ability, unobserved
S = 12 + 1.5 * A + rng.normal(0, 2, n)       # true years of schooling, correlated with ability
lnw = 1.0 + 0.08 * S + 0.10 * A + rng.normal(0, 0.4, n)   # true return = 8 %
S_reported = S + rng.normal(0, 1.2, n)       # self-reported schooling, with error

def ols_slope(y, x):
    x = x - x.mean()
    return float((x * (y - y.mean())).sum() / (x ** 2).sum())

# OLS using only S (A omitted): biased upward per the OVB formula
b_ovb = ols_slope(lnw, S)
ovb_theory = 0.08 + 0.10 * np.cov(S, A)[0, 1] / S.var()
# OLS using self-reported S: adds attenuation
b_both = ols_slope(lnw, S_reported)
# If A were observed: multiple regression lnw ~ S + A
X = np.column_stack([np.ones(n), S, A])
b_full = np.linalg.lstsq(X, lnw, rcond=None)[0][1]

print(pd.Series({
    "true return": 0.08,
    "OLS controlling for A": round(b_full, 4),
    "OLS omitting A": round(b_ovb, 4),
    "OVB formula": round(ovb_theory, 4),
    "OLS omitting A + reported S": round(b_both, 4),
}).to_string())
```

With a true return of 8%, the regression that omits ability gives 0.1041 (the formula gives 0.1039). Add reporting error and the coefficient falls to 0.0847. That is close to the truth, but only because the two errors offset each other, not because the model is right.

There is a harder problem than either bias. Suppose a design removes both. What it recovers is **the causal return to more schooling for the individual**. In the signaling model, more schooling also raises individual pay causally, because employers pay for the diploma. Riley (1979) spells this out: the correlation between earnings, schooling and ability is also consistent with education being used as a screen. So instrumental variables and twin studies cannot, on their own, decide between human capital and signaling.

```mermaid
flowchart TB
    A[Innate ability] --> S[Years of schooling]
    A --> W[Wage]
    S --> K[Skills]
    S --> D[Diploma]
    K --> W
    D --> I[Employer beliefs]
    I --> W
```
*Figure 3. Two paths from schooling to wages. Human capital runs through skills; signaling runs through the diploma and employer beliefs. A causal estimate of S on wages combines both paths.*

## 4. Eight empirical approaches, sorted into five groups

The empirical literature is usually told as eight lines of research: sheepskin effects, screened versus unscreened sectors, education–job match, twins, policy shocks, employer learning, hiring channels and hiring tests. That framing mixes the question "does it raise pay?" with the question "through which path?", so here the approaches are regrouped by what the design holds fixed (Figure 4).

```mermaid
flowchart TB
    Q[What does the design hold fixed?] --> P[Directly tests the mechanism]
    Q --> N["Does not test it directly: A. causal return (quarter of birth, twins, compulsory schooling laws); E. sector comparison, job match"]
    P --> B["B. Hold skills, change the diploma (sheepskin, exam-cutoff RD, GED)"]
    P --> C["C. Hold the diploma, change skills (school-system reform, curriculum reform)"]
    P --> D["D. Change employer information (employer learning, hiring tests)"]
```
*Figure 4. Five groups of designs, split by whether the design directly distinguishes human capital from signaling. Only B, C and D do.*

### 4.1. Group A: estimating the causal return

**Quarter-of-birth instruments.** Angrist and Krueger (1991) used quarter of birth as an instrument. Compulsory schooling laws are based on age, so people born early in the year may legally drop out after less schooling. About 25% of potential dropouts stayed in school because of the law, and the IV estimate is close to OLS. Bound, Jaeger and Baker (1995) showed that when an instrument explains very little of the variation in schooling, finite-sample IV estimates are biased toward OLS; they used quarter of birth itself as the example.

**Twins.** Identical twins share genes and family, so within-pair differences remove shared ability and background. Ashenfelter and Krueger (1994) found that omitted ability does not bias the return upward while reporting error biases it downward; after correcting for error, each year of schooling raises pay by about 12–16%. Ashenfelter and Rouse (1998), with about 700 identical twins, estimated an average return of 9%, slightly higher for less able individuals; ordinary cross-sectional estimates are only slightly biased upward. Bound and Solon (1999) warned that which twin gets more schooling may not be random (birth-weight differences are linked to differences in schooling and IQ), and that measurement error is amplified by within-pair differencing. Twin estimates can therefore be as inconsistent as cross-sectional ones.

**Policy shocks.** Card (2001) reviewed studies that use compulsory schooling laws, distance to school and other supply-side features as instruments. IV estimates are usually equal to or larger than OLS. One explanation: the low-schooling group, which is the group these reforms affect, has a high marginal return.

The evidence in group A supports a positive causal return. But as section 3 showed, this group cannot tell the mechanisms apart.

### 4.2. Group B: hold skills fixed, change the diploma

**Sheepskin effects.** If pay reflected only skills, the 12th year of school would have no reason to be worth much more than the 11th. Layard and Psacharopoulos (1974) once rejected the screening hypothesis because returns for dropouts were no lower than for completers. Hungerford and Solon (1987) found substantial, statistically significant sheepskin effects, but noted they could be explained without screening. Jaeger and Page (1996) used March 1991–1992 CPS data containing both years of schooling and degrees actually received. Sheepskin effects for high school and college degrees were substantially larger than estimates based on years of schooling alone, and differed little by race and sex. The common threat in this line of work: degree completers may differ from dropouts in ability, persistence or unobserved circumstances.

**Regression discontinuity around exam cutoffs.** Clark and Martorell (2014) compared students who barely passed and barely failed a high school exit exam. The two groups are nearly identical in skills and differ only in the diploma. They found little evidence that a high school diploma has signaling value.

**The GED.** Tyler, Murnane and Willett (2000) used differences in GED passing thresholds across states. The signaling value raised earnings by 10–19% for young white male dropouts but was not statistically significant for minorities.

**Equilibrium tests.** Lang and Kropp (1986) used a different prediction. Under screening, compulsory schooling laws lead even people not bound by the law to stay in school longer to preserve the signaling gap; they found enrollment rising in age groups the law did not directly affect. Bedard (2001) found that high school dropout rates are higher where a university is available, consistent with signaling and at odds with pure human capital.

In group B, the signaling value varies with the type of diploma, the population and the design.

### 4.3. Group C: hold the diploma fixed, change skills

**School-system reform in China.** Guan and Sun (2020) exploit the fact that some places in China use a 5-year primary plus 3-year lower secondary system (5-3) while others use 6-3. With the same lower secondary diploma, students in the 6-3 system get an extra year of primary school. The data come from the 2012 China Labor-force Dynamics Survey (CLDS), ages 23–42, with a total sample of 2,393 and an employed sample of 1,452. The school system is inferred from respondents' self-reported start and end years of schooling. The authors use the school system as an instrument for years of schooling, combined with propensity score matching, and note themselves that the system was not randomly assigned but varies selectively by region.

The decomposition works like this (Figure 5). The 6-3 system raises years of schooling by about 1.39 years: one year of primary school plus some additional schooling later on. The return to a year of schooling is 9.5%. If every year of school carried both human capital and a signal, pay should rise by 1.39 × 9.5 ≈ 13.2%. The actual effect of the 6-3 system is only about 7.7%. The extra primary year does not change the diploma, so the shortfall of 13.2 − 7.7 = 5.5 is attributed to signaling, and the remaining 9.5 − 5.5 = 4.0 to human capital.

![The Guan and Sun (2020) decomposition](/vault-assets/bv-04-economics-of-education-3-en-690b4091.webp)
*Figure 5. The Guan and Sun (2020) decomposition. The numbers are point estimates; the paper reports no confidence interval for the signaling or the human capital component.*

This result needs careful reading, for three reasons. First, it is a subtraction between point estimates with no standard errors for the two components; saying signaling "dominates" goes further than the evidence allows. Second, the decomposition rests on two assumptions the authors state themselves: the human capital effect of every year of school is the same (a primary year equals a university year), and the signal of each level above lower secondary is proportional to the number of years at that level. If a primary year has a lower skill return than a year at a higher level, the "signaling" share is inflated. Third, inferring the school system from self-reported years introduces measurement error from repeated or skipped grades.

**Colombia.** Arteaga (2018) exploits a reform at Universidad de los Andes that cut coursework by about 20% in economics and 14% in business while the degree stayed the same. Wages fell by about 16% and 13%; the probability of being hired by Colombia's central bank fell by 17 percentage points. The result supports human capital. Also in Colombia, Barrera-Osorio and Bayona-Rodríguez (2019) used a regression discontinuity around the admission cutoff of a highly selective private university. Admission raised the probability of graduating by 7 percentage points, employment by 7.4 points and earnings by 4.6 points, but did not improve standardized exit-exam scores. The authors conclude that the elite university mainly works as a source of signaling.

Using the same "hold the diploma, change skills" logic, group C reaches different conclusions depending on the level of schooling, the market and how certain the estimates are.

### 4.4. Group D: change employer information

If a credential is a signal, its value should fall once employers can observe actual productivity. Farber and Gibbons (1996) built a model of learning about worker ability. It predicts that variables correlated with ability but unseen by employers, such as scores on certain tests, become increasingly correlated with wages as experience accumulates. Altonji and Pierret (2001) used NLSY79 data. The coefficient on schooling (easy to observe) falls and the coefficient on AFQT scores (hard to observe) rises with experience, consistent with statistical discrimination based on schooling at labor market entry.

Lange (2007) measured how fast employers learn. Errors in employers' initial expectations fall by about half within three years, so signaling accounts for less than 25% of the gains from schooling for most parameter values. That figure is an upper bound and depends on the discount rate.

Information that substitutes for the diploma can also come from hiring tests. Autor and Scarborough (2008) studied a retail chain with 1,363 stores that switched from informal screening to a job test. Hires stayed on the job 10% or more longer, and minority hiring did not fall. The study does not measure the value of credentials, but it shows that better hiring information makes screening more accurate.

Group D shows that signaling matters most at labor market entry and fades as productivity is revealed.

### 4.5. Group E: comparing sectors and job match

Riley (1979) compared "screened" and "unscreened" occupations and found differences consistent with the screening hypothesis. The threat here is that people do not end up in occupations at random.

The second line of work is education–job match. Hartog (2000) reviewed the literature on overeducation and earnings. Jones, Kaya and Nan (2025) used longitudinal data from the China Family Panel Studies (CFPS) on university graduates. Field of study and cognitive and noncognitive skills explain only a small part of the wage penalty for overeducation. When time-invariant individual heterogeneity is controlled for, the penalty shrinks and in some cases loses statistical significance. The penalty in job satisfaction, by contrast, holds across several measures of overeducation.

Group E sits closer to segmentation theory. It shows how jobs are allocated rather than directly measuring the value of the signal.

**Table 2.** Summary of studies by design group

| Group | Study | Country, data | Main finding | Main threat |
| --- | --- | --- | --- | --- |
| A | Angrist & Krueger (1991) | U.S., census | quarter-of-birth IV close to OLS | weak instrument |
| A | Ashenfelter & Krueger (1994) | U.S., twins | 12–16% after error correction | within-pair schooling endogenous |
| A | Ashenfelter & Rouse (1998) | U.S., ~700 twins | 9% | same as above |
| A | Li, Liu & Zhang (2012) | China, urban twins | 8.4% → 2.7% → 3.8% | same as above |
| A | Fang et al. (2012) | China, 1986 law | ~20%/year | working paper |
| B | Jaeger & Page (1996) | U.S., CPS 1991–92 | larger sheepskin effects with actual degrees | selection of completers |
| B | Clark & Martorell (2014) | U.S., exam-cutoff RD | little signaling | high school diploma only |
| B | Tyler et al. (2000) | U.S., GED | 10–19% for white men | limited generalizability |
| B | Lang & Kropp (1986); Bedard (2001) | U.S. | support screening | indirect predictions |
| C | Guan & Sun (2020) | China, CLDS 2012 | 4.0 human capital + 5.5 signaling | no CI; two assumptions |
| C | Arteaga (2018) | Colombia, Los Andes | less coursework → lower wages | one university |
| C | Barrera-Osorio & Bayona-Rodríguez (2019) | Colombia, admission RD | elite university as a signal | one university |
| D | Altonji & Pierret (2001) | U.S., NLSY79 | schooling falls, AFQT rises with experience | model-based |
| D | Lange (2007) | U.S. | signaling < 25% of gains | upper bound, depends on discount rate |
| E | Riley (1979) | screened vs. unscreened occupations | consistent with screening | nonrandom occupation choice |
| E | Jones et al. (2025) | China, CFPS | penalty shrinks with individual heterogeneity controlled | correlational |

## 5. The case of China: returns, signaling and segmentation

China deserves a closer look because its labor market has been shifting from planned allocation to markets, and because its education system relies on many selective exams, exactly the kind of setting where signaling theory predicts the diploma matters.

**Causal returns: two numbers far apart.** Li, Liu and Zhang (2012) used data on urban twins. OLS gives a return of 8.4% per year of schooling. The within-twin estimate drops to 2.7%, and 3.8% after correcting for measurement error. The authors conclude that most of the conventionally estimated return reflects omitted ability or family effects. They also argue that the selective exam system explains why the true return is low: academic high school mainly screens students for university and has a low direct return, while vocational schools and universities have large returns, comparable to U.S. levels. Fang and coauthors (2012) used differences in when provinces implemented the 1986 Compulsory Education Law as an instrument. The law raised average schooling by about 0.8 years, and the return to a year of schooling over 1997–2006 was about 20%. That result is still a working paper.

The figures of 3.8% and 20% do not necessarily contradict each other. They measure returns for two different groups: urban twins, and people who stayed in school longer because of the compulsory law, mostly in places where schooling had been low. Card (2001) noted with data from other countries that IV estimates based on supply-side reforms tend to reflect the marginal return for the low-schooling group, and that return can be high. When you see a figure for "the return to education in China," the first thing to ask is: whose return is it?

**Separating the mechanisms.** Guan and Sun (2020) is one of the few studies to quantify both components for China. As section 4.3 discussed, the result points the same way as the screening role of academic high school, but it depends on two strong assumptions and has no confidence interval.

**Institutional segmentation.** The hukou boundary from section 2.3 is the clearest example. If a university graduate with rural hukou and one with urban hukou earn different returns for the same degree, that gap is neither human capital nor a signal of ability; it is an institutional barrier. The state and private sectors, or regions at different levels of development, may be boundaries of the same kind; this is still a hypothesis, without direct evidence for each boundary. On the other hand, the wage penalty for working below one's education level also shrinks once time-invariant individual heterogeneity is taken into account (Jones et al., 2025; section 4.5), so not every gap comes from market structure.

## 6. Discussion: the limits of the Mincer equation and of "years of schooling"

The Mincer equation is still a useful descriptive tool: easy to estimate, easy to compare across countries and periods, and the foundation of the 1,120-estimate synthesis in section 1. But Heckman, Lochner and Todd (2006) tested its own assumptions on U.S. census data. The assumptions fit the 1940 and 1950 census data but not the data from later decades. Once tuition, taxes, nonlinearity in years of schooling and interactions between schooling and experience are taken into account, IRR estimates change considerably. When uncertainty about the payoff resolves gradually over time, students have option value (continue or stop after learning more), and the IRR is no longer a good guide for policy.

Returns are not uniform either. They differ by level of schooling and sex (Psacharopoulos & Patrinos, 2018), by segment (Doeringer & Piore, 1971; Reich et al., 1973) and by which group a reform affects (Card, 2001). A single average hides all of these differences.

"Years of schooling" also treats every year as equal and human capital as one-dimensional. Heckman (2006) stresses that skill formation is a dynamic process in which early inputs strongly affect the productivity of later inputs, and uses this to discuss investment in disadvantaged children. Heckman, Stixrud and Urzua (2006) show that a small vector of cognitive and noncognitive skills explains a wide range of outcomes. Noncognitive skills strongly affect schooling decisions and still affect wages given schooling. Weiss (1995) goes further: estimates of the social return to secondary schooling largely measure differences in traits such as persistence, formed in primary school or at home. If so, a "year of school" stands in for a bundle of traits, and the human capital versus signaling debate is partly a debate about where that bundle is formed.

**Table 3.** Policy implications by dominant mechanism

| If the main mechanism is | Social vs. private return | Sensible policy |
| --- | --- | --- |
| Human capital | no lower | invest in teaching quality; expand access, especially for groups with high marginal returns |
| Signaling | can be lower | improve hiring information (skills tests, competency certificates) to reduce the credential race |
| Segmentation | depends on barriers | lower the barriers between sectors (residence registration, public-sector hiring) |

Table 3 does not force you to pick one column, because the evidence in section 4 shows all three mechanisms at work. If signaling matters mainly for elite university degrees (Barrera-Osorio & Bayona-Rodríguez, 2019) while skills matter in specialized programs (Arteaga, 2018), sensible policy is to invest in programs and make hiring information more transparent at the same time.

One open question is whether new skill-assessment tools, including AI-based ones, will reduce the signaling value of credentials. The logic of group D suggests they will, because when employers have better information from the start, the diploma is less necessary. But this is a hypothesis, not a finding (see also [AI in education](/en/blog/artificial-intelligence-in-education/)).

## 7. Box: school quality capitalized into house prices

Parents do not just pay tuition; many pay for a good school through the price of a home. Tiebout (1956) modeled households choosing where to live among localities with different packages of taxes and public spending. That such packages show up in house prices is a separate, tested implication, for example by Oates (1969).

Black (1999) introduced a design that became widely used: compare houses on opposite sides of an attendance-zone boundary within the same district. These houses differ mainly in which elementary school a child can attend, so differences in neighborhood, taxes and school spending drop out. Parents were willing to pay 2.5% more for a home for test scores 5% higher. Black and Machin (2011) review this line of research.

Beijing has a rule that makes the design cleaner: only homeowners can enroll their children in the assigned neighborhood school; renters cannot. Zheng, Hu and Wang (2016) paired resale and rental data from the same housing complexes. Rents reflect neighborhood amenities but carry no school rights, so the gap between the two prices helps control for unobserved neighborhood characteristics. They estimate a premium of about 2,266 yuan/m² for homes in the zone of a key elementary school.

House prices tell you how much parents value a good school, but not whether they are paying for the skills their child will learn, for the school's name as a signal, or for the network of classmates. Those three reasons correspond to the three theories in section 2.

## 8. Conclusion

All three theories predict a positive correlation between schooling and wages, so the correlation alone settles nothing. Instrumental variables and twins tell you whether more schooling raises individual pay; to learn why, you need the designs in groups B, C and D. Those designs have not produced a single answer on the balance: signaling is small for the U.S. high school diploma, skills show up clearly in the Los Andes program, and signaling appears larger for elite universities and exam systems, with less certainty.

Three cautions when reading a result on returns to education:

1. A high return does not prove that schooling raises productivity; in the signaling model, the private return is high too.
2. A sheepskin effect does not prove signaling; completers may differ from dropouts in unobserved ways.
3. A difference between point estimates, without a confidence interval, does not prove that either component dominates.

If you are deciding whether to study further, the NPV calculation in section 1 is still the right tool, and it does not need to know the mechanism. If you work in policy, the mechanism decides whether to expand credentials or improve hiring information. This review has not synthesized evidence for Vietnam; three questions worth starting with are: has any reform changed the length or content of schooling while keeping the diploma the same; does any exam cutoff create a "barely passed versus barely failed" comparison; and do labor force surveys track wages by experience well enough to test employer learning?

## Frequently asked questions

**Does more schooling raise pay?** Yes, according to most causal evidence from instrumental variables and twin studies (Ashenfelter & Krueger, 1994; Card, 2001). The size varies widely, from 2.7–3.8% for urban twins in China (Li et al., 2012) to 12–16% for U.S. twins, and twin estimates have their own limitations (Bound & Solon, 1999). The global average of about 9% per year is a conditional correlation, not a causal effect (Psacharopoulos & Patrinos, 2018).

**What is the sheepskin effect?** It is the jump in pay in the year a degree is completed, larger than the gain from other years of school. It is consistent with signaling theory but has other possible explanations (Hungerford & Solon, 1987).

**Is the Mincer coefficient the rate of return to investing in education?** Only under strong assumptions about functional form, tuition, taxes and schooling not interacting with experience. On top of that, OLS estimates are biased by omitted ability and measurement error (Heckman et al., 2006).

## References

Altonji, J. G., & Pierret, C. R. (2001). Employer learning and statistical discrimination. *The Quarterly Journal of Economics, 116*(1), 313–350. https://doi.org/10.1162/003355301556329

Angrist, J. D., & Krueger, A. B. (1991). Does compulsory school attendance affect schooling and earnings? *The Quarterly Journal of Economics, 106*(4), 979–1014. https://doi.org/10.2307/2937954

Arrow, K. J. (1973). Higher education as a filter. *Journal of Public Economics, 2*(3), 193–216. https://doi.org/10.1016/0047-2727(73)90013-3

Arteaga, C. (2018). The effect of human capital on earnings: Evidence from a reform at Colombia's top university. *Journal of Public Economics, 157*, 212–225. https://doi.org/10.1016/j.jpubeco.2017.10.007

Ashenfelter, O., & Krueger, A. B. (1994). Estimates of the economic returns to schooling from a new sample of twins. *The American Economic Review, 84*(5), 1157–1173. https://ideas.repec.org/a/aea/aecrev/v84y1994i5p1157-73.html

Ashenfelter, O., & Rouse, C. (1998). Income, schooling, and ability: Evidence from a new sample of identical twins. *The Quarterly Journal of Economics, 113*(1), 253–284. https://doi.org/10.1162/003355398555577

Autor, D. H., & Scarborough, D. (2008). Does job testing harm minority workers? Evidence from retail establishments. *The Quarterly Journal of Economics, 123*(1), 219–277. https://doi.org/10.1162/qjec.2008.123.1.219

Barrera-Osorio, F., & Bayona-Rodríguez, H. (2019). Signaling or better human capital: Evidence from Colombia. *Economics of Education Review, 70*, 20–34. https://doi.org/10.1016/j.econedurev.2019.02.006

Becker, G. S. (1962). Investment in human capital: A theoretical analysis. *Journal of Political Economy, 70*(5, Part 2), 9–49. https://doi.org/10.1086/258724

Bedard, K. (2001). Human capital versus signaling models: University access and high school dropouts. *Journal of Political Economy, 109*(4), 749–775. https://doi.org/10.1086/322089

Black, S. E. (1999). Do better schools matter? Parental valuation of elementary education. *The Quarterly Journal of Economics, 114*(2), 577–599. https://doi.org/10.1162/003355399556070

Black, S. E., & Machin, S. (2011). Housing valuations of school performance. In *Handbook of the economics of education* (Vol. 3, pp. 485–519). Elsevier. https://doi.org/10.1016/B978-0-444-53429-3.00010-7

Bound, J., Jaeger, D. A., & Baker, R. M. (1995). Problems with instrumental variables estimation when the correlation between the instruments and the endogenous explanatory variable is weak. *Journal of the American Statistical Association, 90*(430), 443–450. https://doi.org/10.1080/01621459.1995.10476536

Bound, J., & Solon, G. (1999). Double trouble: On the value of twins-based estimation of the return to schooling. *Economics of Education Review, 18*(2), 169–182. https://doi.org/10.1016/S0272-7757(98)00048-X

Card, D. (2001). Estimating the return to schooling: Progress on some persistent econometric problems. *Econometrica, 69*(5), 1127–1160. https://doi.org/10.1111/1468-0262.00237

Clark, D., & Martorell, P. (2014). The signaling value of a high school diploma. *Journal of Political Economy, 122*(2), 282–318. https://doi.org/10.1086/675238

Doeringer, P. B., & Piore, M. J. (1971). *Internal labor markets and manpower analysis*. Heath.

Fang, H., Eggleston, K., Rizzo, J., Rozelle, S., & Zeckhauser, R. (2012). *The returns to education in China: Evidence from the 1986 compulsory education law* (NBER Working Paper No. 18189). National Bureau of Economic Research. https://doi.org/10.3386/w18189

Farber, H. S., & Gibbons, R. (1996). Learning and wage dynamics. *The Quarterly Journal of Economics, 111*(4), 1007–1047. https://doi.org/10.2307/2946706

Guan, Z., & Sun, Z. (2020). Jiaoyu shouyi zhong de renli ziben yu xinhao xiaoying guji: Jiyu xuezhi gaige de zhengju [Estimation of human capital and signaling effect in the return to education: Evidence from school system reform]. *Laodong Jingji Yanjiu [Studies in Labor Economics], 8*(4), 3–20. https://sle.ajcass.com/Admin/UploadFile/Issue/z3djvvvq.pdf

Hartog, J. (2000). Over-education and earnings: Where are we, where should we go? *Economics of Education Review, 19*(2), 131–147. https://doi.org/10.1016/S0272-7757(99)00050-3

Heckman, J. J. (2006). Skill formation and the economics of investing in disadvantaged children. *Science, 312*(5782), 1900–1902. https://doi.org/10.1126/science.1128898

Heckman, J. J., Lochner, L. J., & Todd, P. E. (2006). Earnings functions, rates of return and treatment effects: The Mincer equation and beyond. In *Handbook of the economics of education* (Vol. 1, pp. 307–458). Elsevier. https://doi.org/10.1016/S1574-0692(06)01007-5

Heckman, J. J., Stixrud, J., & Urzua, S. (2006). The effects of cognitive and noncognitive abilities on labor market outcomes and social behavior. *Journal of Labor Economics, 24*(3), 411–482. https://doi.org/10.1086/504455

Hungerford, T., & Solon, G. (1987). Sheepskin effects in the returns to education. *The Review of Economics and Statistics, 69*(1), 175–177. https://doi.org/10.2307/1937919

Jaeger, D. A., & Page, M. E. (1996). Degrees matter: New evidence on sheepskin effects in the returns to education. *The Review of Economics and Statistics, 78*(4), 733–740. https://doi.org/10.2307/2109960

Jones, M., Kaya, E., & Nan, J. (2025). Overeducation, earnings and job satisfaction among graduates in China. *China Economic Review, 93*, Article 102448. https://doi.org/10.1016/j.chieco.2025.102448

Lang, K., & Kropp, D. (1986). Human capital versus sorting: The effects of compulsory attendance laws. *The Quarterly Journal of Economics, 101*(3), 609–624. https://doi.org/10.2307/1885699

Lange, F. (2007). The speed of employer learning. *Journal of Labor Economics, 25*(1), 1–35. https://doi.org/10.1086/508730

Layard, R., & Psacharopoulos, G. (1974). The screening hypothesis and the returns to education. *Journal of Political Economy, 82*(5), 985–998. https://doi.org/10.1086/260251

Li, H., Liu, P. W., & Zhang, J. (2012). Estimating returns to education using twins in urban China. *Journal of Development Economics, 97*(2), 494–504. https://doi.org/10.1016/j.jdeveco.2011.05.009

Meng, X., & Zhang, J. (2001). The two-tier labor market in urban China: Occupational segregation and wage differentials between urban residents and rural migrants in Shanghai. *Journal of Comparative Economics, 29*(3), 485–504. https://doi.org/10.1006/jcec.2001.1730

Mincer, J. (1958). Investment in human capital and personal income distribution. *Journal of Political Economy, 66*(4), 281–302. https://doi.org/10.1086/258055

Mincer, J. (1974). *Schooling, experience, and earnings*. National Bureau of Economic Research; Columbia University Press.

NobelPrize.org. (n.d.). *All prizes in economic sciences*. Nobel Prize Outreach. Retrieved December 26, 2026, from https://www.nobelprize.org/prizes/lists/all-prizes-in-economic-sciences/

Oates, W. E. (1969). The effects of property taxes and local public spending on property values: An empirical study of tax capitalization and the Tiebout hypothesis. *Journal of Political Economy, 77*(6), 957–971. https://doi.org/10.1086/259584

Psacharopoulos, G., & Patrinos, H. A. (2018). Returns to investment in education: A decennial review of the global literature. *Education Economics, 26*(5), 445–458. https://doi.org/10.1080/09645292.2018.1484426

Reich, M., Gordon, D. M., & Edwards, R. C. (1973). A theory of labor market segmentation. *The American Economic Review, 63*(2), 359–365. https://ideas.repec.org/a/aea/aecrev/v63y1973i2p359-65.html

Riley, J. G. (1979). Testing the educational screening hypothesis. *Journal of Political Economy, 87*(5, Part 2), S227–S252. https://doi.org/10.1086/260830

Royal Swedish Academy of Sciences. (2001). *The 2001 Prize in Economic Sciences: Popular information*. NobelPrize.org. https://www.nobelprize.org/prizes/economic-sciences/2001/popular-information/

Schultz, T. W. (1961). Investment in human capital. *The American Economic Review, 51*(1), 1–17. https://www.jstor.org/stable/1818907

Spence, M. (1973). Job market signaling. *The Quarterly Journal of Economics, 87*(3), 355–374. https://doi.org/10.2307/1882010

Stiglitz, J. E. (1975). The theory of "screening," education, and the distribution of income. *The American Economic Review, 65*(3), 283–300. https://ideas.repec.org/a/aea/aecrev/v65y1975i3p283-300.html

Tiebout, C. M. (1956). A pure theory of local expenditures. *Journal of Political Economy, 64*(5), 416–424. https://doi.org/10.1086/257839

Tyler, J. H., Murnane, R. J., & Willett, J. B. (2000). Estimating the labor market signaling value of the GED. *The Quarterly Journal of Economics, 115*(2), 431–468. https://doi.org/10.1162/003355300554818

Wang, R. (2009). Guojia yu gonggong jiaoyu: Xin renli ziben lilun de fenxi kuangjia [State and public education: A new human capital theory framework]. *Beijing Daxue Jiaoyu Pinglun [Peking University Education Review], 7*(3), 84–98.

Weiss, A. (1995). Human capital vs. signalling explanations of wages. *Journal of Economic Perspectives, 9*(4), 133–154. https://doi.org/10.1257/jep.9.4.133

Zheng, S., Hu, W., & Wang, R. (2016). How much is a good school worth in Beijing? Identifying price premium with paired resale and rental data. *The Journal of Real Estate Finance and Economics, 53*(2), 184–199. https://doi.org/10.1007/s11146-015-9513-4
