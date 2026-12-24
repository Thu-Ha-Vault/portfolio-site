---
title: 'A Summary Table of Basic French Tenses: Six Tenses, Three Stems, Common Traps'
type: article
tags:
  - article
  - french
  - grammar
  - tenses
section: Tiếng Pháp
folder: Tiếng Pháp / Grammar / G - Từ spreadsheet
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Tiếng Pháp/BV - 28 - Tableau récapitulatif
  des temps (EN).md
url: /en/blog/tableau-recapitulatif-des-temps-bang-tong-hop-cac-thi/
topic: french
updated: '2026-12-24'
date: '2026-12-24'
status: draft
order: 28
lang: en
translationUrl: /blog/tableau-recapitulatif-des-temps-bang-tong-hop-cac-thi/
translationTitle: >-
  Bảng tổng hợp các thì tiếng Pháp cơ bản: sáu thì, ba gốc và các công thức dễ
  nhầm
description: >-
  A summary table of the six basic French tenses for Vietnamese learners: three
  stems, common traps, real corpus frequencies and an 8-question self-test.
isIndex: false
---
The *présent, passé composé, imparfait, futur simple, futur proche* and *passé récent* are the six tenses beginners in French usually gather into one summary table. In three annotated corpora from the Universal Dependencies project, these six tenses account for 88.37% of finite verbs in written text and 93.40–93.50% in speech. A table like this only works if every cell is a rule that produces the right verb form: the imparfait stem comes from the *nous* form of the présent minus *-ons* (*nous finissons* → *je finissais*), while adding imparfait endings to the infinitive gives you the conditional (*parlerais*). The article is written for Vietnamese learners of French at the A1–A2 level, though most of it applies to any learner, and it ends with an 8-question self-test.

<div class="callout callout-note">
<p class="callout-title">Quick summary</p>

- The six basic tenses cover almost 9 in 10 finite verbs in three French corpora.
- Three stems generate the six tenses: the présent stem, the *nous* stem minus *-ons*, and the infinitive or *-r-* stem.
- *Être* is the most frequent verb in both the imparfait and the futur simple, so learn it first.
- After the six tenses, learn the plus-que-parfait and the conditionnel présent.

</div>

## 1. The summary table: three stems, six tenses

A cell in a tense table is only useful if it tells you which stem to take, which ending to add and what the exceptions are. Arranged that way, the six tenses need just three stems, plus the présent of four verbs: *aller, venir, avoir, être*.

```mermaid
flowchart TB
    A["Présent stem<br/>parl-, finiss-, part-"] --> P["présent"]
    B["Nous stem minus -ons<br/>parl-, finiss-, ét-"] --> I["imparfait"]
    C["Infinitive / -r- stem<br/>parler-, vendr-, ser-"] --> F["futur simple"]
    P -->|reused| Q["présent of aller, venir,<br/>avoir / être"]
    Q --> FP["futur proche<br/>aller + infinitive"]
    Q --> PR["passé récent<br/>venir de + infinitive"]
    Q --> PC["passé composé<br/>avoir / être + past participle"]
```

Get the présent of these four verbs down and you have three tenses. Table 1 brings together the formula, an example, a common trap and the frequency of each tense (the counting method is in section 2).

| Tense | Formula | Example | Common trap | GSD / ParisStories / Rhapsodie (%) |
|---|---|---|---|---|
| présent | présent stem + *-e, -es, -e, -ons, -ez, -ent* (group 1); *-is… -issent* (group 2) | *Je parle français.* | *-issons* belongs to group 2 only (*nous partons*) | 66.07 / 44.87 / 68.01 |
| passé composé | *avoir / être* in the présent + past participle | *Elle est tombée malade hier.* | An *-ir* participle is not always *-i* (*venu*) | 11.69 / 17.89 / 10.16 |
| imparfait | *nous* stem minus *-ons* + *-ais, -ais, -ait, -ions, -iez, -aient*; *être* → *ét-* | *Il faisait beau.* | Adding the endings to the infinitive gives the conditional | 6.79 / 29.22 / 10.14 |
| futur simple | infinitive (*-re* drops the *e*) or irregular stem + *-ai, -as, -a, -ons, -ez, -ont* | *Il pleuvra demain.* | The "*avoir* endings" trick fails for *nous, vous* | 3.37 / 0.12 / 2.08 |
| futur proche | *aller* in the présent + infinitive | *Tu vas rencontrer mes amis.* | Not always "more certain" than the futur simple | 0.37 / 1.31 / 2.85 |
| passé récent | *venir* in the présent + *de* + infinitive | *Je viens de manger.* | No fixed time window | 0.08 / 0 / 0.25 |

*Table 1. Summary of the six tenses. Last column: share of finite verbs in UD French-GSD (written), ParisStories and Rhapsodie (spoken).*

<div class="callout callout-note">
<p class="callout-title">Irregular verbs to learn first</p>

Ranked by frequency in the futur simple and imparfait across the three corpora in section 2: *être, avoir, faire, pouvoir*, the *venir / tenir* family, *voir, devoir, savoir, aller, vouloir*. This order comes from three specific corpora, not from a general standard.

</div>

Full présent tables are in the articles on [regular verbs in the présent](/en/blog/les-verbes-introduction-et-verbes-reguliers-au-present-dong-tu-gioi-thieu-va-chi/) and [irregular verbs in the présent](/en/blog/les-verbes-irreguliers-au-present-dong-tu-bat-quy-tac-o-thi-hien-tai/).

## 2. How much real French do the six tenses cover?

### Data and counting method

Three French treebanks from the Universal Dependencies project (de Marneffe et al., 2021), all under a CC BY-SA 4.0 license, were recounted: **UD French-GSD**, written web text (blogs, news, reviews, wiki), with morphological tags assigned automatically and then corrected by hand (de Marneffe et al., n.d.; Guillaume et al., 2019); **UD French-ParisStories**, speech from the Paris region with many storytelling passages (Gerdes et al., n.d.-a); and **UD French-Rhapsodie**, speech across many genres (Gerdes et al., n.d.-b; Lacheret et al., 2014). The data were downloaded on December 24, 2026 (commits 7110d46, 5294111, 38a8ce7), with train, dev and test combined.

Each verb or auxiliary tagged `VerbForm=Fin` counts as one finite verb group; disfluent stretches of speech (`reparandum`) were dropped. Auxiliaries of compound tenses (`aux:tense`) are classified by their own tense: présent for the passé composé, imparfait for the plus-que-parfait. *Aller* in the présent with an infinitive complement counts as futur proche; *venir* in the présent with an infinitive complement introduced by *de* counts as passé récent.

### Results

| Tense | GSD (written) | ParisStories (spoken) | Rhapsodie (spoken) |
|---|---|---|---|
| présent | 66.07% | 44.87% | 68.01% |
| passé composé | 11.69% | 17.89% | 10.16% |
| imparfait | 6.79% | 29.22% | 10.14% |
| futur simple | 3.37% | 0.12% | 2.08% |
| futur proche | 0.37% | 1.31% | 2.85% |
| passé récent | 0.08% | 0% | 0.25% |
| **Six tenses combined** | **88.37%** | **93.40%** | **93.50%** |
| passé simple | 6.37% | 0% | 0.05% |
| plus-que-parfait | 1.27% | 3.24% | 0.84% |
| conditionnel présent | 1.30% | 0.91% | 1.91% |
| subjonctif présent | 1.30% | 1.12% | 1.35% |
| impératif | 0.55% | 0.70% | 1.63% |
| other | 0.84% | 0.63% | 0.74% |
| n | 24,878 | 4,288 | 3,936 |

*Table 2. Share of each tense among finite verbs. "Other" covers rare compound tenses, the imparfait forms of aller + infinitive and venir de + infinitive, and a few untagged tokens.*

![Share of 11 tenses in three French UD treebanks](/vault-assets/bv-28-tableau-recapitulatif-des-temps-1-en-90871c7a.webp)

*Figure 1. Share of 11 tenses in three French UD treebanks; the ● marks the six basic tenses (CC BY-SA 4.0).*

The présent makes up nearly two thirds of finite verbs in GSD and Rhapsodie. Genre shifts the ranking: ParisStories is full of stories, so the imparfait climbs to 29.22%, above the passé composé. The passé simple accounts for 6.37% of written text but is almost absent from speech (2 tokens in Rhapsodie, 0 in ParisStories).

Of all futur proche and futur simple combined, the futur proche makes up only 9.8% in GSD (91/929), but 57.7% in Rhapsodie (112/194) and 91.8% in ParisStories (56/61). This points the same way as the ESLO spoken corpus from Orléans, where the futur proche rose from about 42% to 72% over roughly forty years (Abouda & Skrovec, 2017); the two studies count differently, so only the direction can be compared. The passé récent is very rare: 20 occurrences in GSD, 10 in Rhapsodie, and none in the présent form in ParisStories.

### Discussion

The six tenses are what speech and writing have in common. A seventh row depends on your goal: for reading newspapers and books, add the [passé simple](/en/blog/le-passe-simple-et-le-passe-anterieur-qua-khu-don-va-qua-khu-truoc/) so you can recognize it; for storytelling, add the plus-que-parfait; for polite requests and instructions, add the conditionnel présent and the impératif.

These numbers have limits. GSD is web text, not literature. The two spoken corpora are small, and the Rhapsodie README lists the original morphological features as "not available" (Gerdes et al., n.d.-b), so tags may be wrong for homographic forms. *Aller* + infinitive is sometimes an idiom (*ça va aller*). Read the figures as a ranking, then, and not as frequencies for French in general.

## 3. Tense by tense: the correct formula and where people slip

### 3.1 Présent

The présent covers what is happening now, habits (*Je me lève à 7 heures et demie tous les jours*), general truths (*Le ciel est bleu*), current states and even future events. Boularès and Frérot (1997, pp. 38–39) write that the présent can express a future action seen as certain, paired with an adverb of near or distant future: *On s'installe en Suède l'année prochaine*. What matters is certainty, not closeness in time.

The biggest trap is assuming every verb ending in *-ir* belongs to group 2. The endings *-is, -is, -it, -issons, -issez, -issent* belong only to group 2, that is, *-ir* verbs with a present participle in *-issant*, like *finir*. The OQLF classifies *courir, ouvrir, sentir, tenir* as irregular (Office québécois de la langue française [OQLF], n.d.-e). Compare *nous finissons* with *nous partons, nous dormons*.

As for pronunciation, with *-er* verbs the endings for *je, tu, il, ils* are all silent; only *nous* and *vous* have pronounced endings (Grégoire & Thiévenaz, 2013, p. 74). *Il parle* and *ils parlent* sound the same.

### 3.2 Passé récent

The passé récent is *venir* in the présent, then *de* and an infinitive: *Ma sœur vient de terminer son devoir*. Only *venir* changes with the subject; the verb after *de* always stays in the infinitive.

The passé récent has no fixed time window, such as a few hours or a few weeks. Vetters (1989) argues that the maximum distance between the event and the reference point is set by pragmatic rules; even *récemment* is not always "recent" enough to go with the passé récent. The safest reading is an event the speaker feels has just happened. The abstract of Vetters (1989) also lists three restrictions: it is not used in compound tenses or the passé simple, it does not take stative verbs as complements, and it sits awkwardly with negation.

The past version of the passé récent is *venir* in the imparfait + *de* + infinitive: *Il venait de partir*. It comes back in section 4; more examples are in the article on [the présent, passé récent and passé composé](/en/blog/present-passe-recent-et-passe-compose-hien-tai-qua-khu-gan-va-passe-compose/).

### 3.3 Passé composé

The passé composé is *avoir* or *être* in the présent plus a past participle. Boularès and Frérot (1997, pp. 44–45) give two uses: an action completed at a specific point in the past (*Ils sont arrivés à 8 heures*), and a just-completed action whose result is still present (*Il a trop mangé; il a mal à l'estomac*).

**Past participle.** *-er* verbs give *-é* (*mangé*), group 2 gives *-i* (*fini*). Some group 3 *-ir* verbs also give *-i* (*parti, dormi, sorti*), but many common ones do not: GSD has *venu, tenu, ouvert, offert, mort, couru*. The rule "*-ir* → *-i*" is safe only for group 2.

**Avoir or être.** Most verbs take *avoir*. *Être* is used with reflexive verbs (*Je me suis levé*), the passive, and some intransitive verbs of movement or change: *aller, arriver, devenir, entrer, mourir, naître, partir, rester, sortir, tomber, venir* (OQLF, n.d.-a). The OQLF summary table adds *décéder* and derivatives of *venir* such as *revenir, parvenir* (OQLF, n.d.-d).

What decides it is whether there is a direct object, not whether there is movement. The same verb takes *être* when intransitive and *avoir* when transitive: *Le soleil est sorti*, but *J'ai sorti le chien* (OQLF, n.d.-a). *Monter, passer, déménager, vieillir* can even take either auxiliary without an object: *avoir* stresses the action, *être* the resulting state (OQLF, n.d.-a). Sorace (2000) shows that across Western European languages, auxiliary selection is a gradient rather than two tidy groups, so any memorized list will have exceptions. A participle used with *être* agrees in gender and number with the subject: *Elle est partie*. The "house of *être*" memory trick is in the article on [reflexive and modal verbs](/en/blog/verbes-pronominaux-modaux-impersonnels-et-infinitif-dong-tu-phan-than-khuyet-thi/).

### 3.4 Futur proche

The futur proche is *aller* in the présent plus an infinitive: *Je vais manger*, *Ils vont venir demain*. Boularès and Frérot (1997, pp. 48–49) explain the futur proche in terms of continuity with the present and the futur simple in terms of a break, rather than "near" or "certain." Poplack and Dion (2009) compared grammar-book rules across five centuries with real speech and found that the reasons the books give barely match the factors that actually drive the choice. Going by section 2, use the futur proche when you speak; in writing, the futur simple is more common. A detailed comparison is in the article on [the futur proche and the futur simple](/en/blog/le-futur-proche-et-le-futur-simple-tuong-lai-gan-va-tuong-lai-don/).

### 3.5 Futur simple

The futur simple is used for predictions (*Il pleuvra demain*), plans (*Je voyagerai en Europe l'année prochaine*) and questions about the future (*Où iras-tu en vacances cet été ?*). The OQLF presents the endings as *-rai, -ras, -ra, -rons, -rez, -ront* added to the stem; Table 1 puts the *-r-* in the stem and then adds *-ai, -as…*. The two are the same rule: the *r* simply counts as part of the stem or part of the ending. *-re* verbs drop the *e* before the ending (OQLF, n.d.-c): *vendre* → *je vendrai*, not *\*vendrerai*.

The trick "infinitive + présent endings of *avoir*" works for only four persons (*-ai, -as, -a, -ont*); *nous* and *vous* take *-ons, -ez*, not *avons, avez*. Some verbs also change spelling in the stem: *j'appellerai, j'achèterai, j'emploierai* (OQLF, n.d.-c).

| Verb | Future stem | Tokens in GSD |
|---|---|---|
| être | ser- | 226 |
| avoir | aur- | 47 |
| faire | fer- | 41 |
| venir / tenir family | viendr-, deviendr-, tiendr-, obtiendr-… | 41 |
| pouvoir | pourr- | 28 |
| voir, devoir | verr-, devr- | 10 each |
| savoir, falloir | saur-, faudr- | 7 each |
| envoyer, recevoir, valoir | enverr-, recevr-, vaudr- | 3 each |
| aller | ir- | 1 |
| vouloir, pleuvoir | voudr-, pleuvr- | 0 |

*Table 3. Irregular future stems by frequency in UD French-GSD (855 future tokens, including auxiliaries of the futur antérieur).*

The sixteen verbs that typically appear in irregular-future tables (from *avoir, être* to *falloir, pleuvoir*, including *venir, maintenir*) account for 392 of the 855 future tokens in GSD (45.8%); *être* alone has 226 tokens (26.4%). Outside that group there are 41 more irregular-stem tokens, 35 of them from the *venir / tenir* family (*devenir* 9, *tenir* 6, *revenir* 6, *obtenir* 4…). Rather than memorizing *maintenir* separately, learn one rule: verbs ending in *-venir, -tenir* have the stems *-viendr-, -tiendr-*. The OQLF also lists irregular stems for *acquérir, courir, cueillir, mourir* (OQLF, n.d.-c).

One phrase that often goes with the future and is often misread is *sans doute*. The Académie française dictionary marks the sense "certainly" (*assurément*) as classical usage, now expressed by *sans aucun doute*; the modern sense is "probably" (*probablement*), with the example *Il viendra sans doute* (Académie française, n.d.). The future stem is also reused in the conditionnel présent, with imparfait endings added (Boularès & Frérot, 1997, pp. 66–67): *j'aurais, je serais, j'irais*. See the article on [si clauses and the conditional](/en/blog/les-phrases-avec-si-et-le-conditionnel-cau-dieu-kien-si-va-thuc-dieu-kien/).

### 3.6 Imparfait

The imparfait is used for past habits (*Quand j'étais enfant, je jouais souvent au badminton*), background and description (*Il faisait beau et les oiseaux chantaient*), and an action in progress when another one cut in (*Il étudiait lorsque je suis entré dans la salle*). Boularès and Frérot (1997, pp. 42–43) add hypothetical suggestions (*Si on lui offrait un sac de voyage ?*), reported speech and near misses (*Encore un peu et tu tombais*).

**Formula.** The stem is the *nous* form of the présent minus *-ons*; the endings are *-ais, -ais, -ait, -ions, -iez, -aient*; the only exception is *être*, with the stem *ét-* (OQLF, n.d.-b). Grégoire and Thiévenaz (2013, p. 4) give an alternative for self-learners: take the stem from the *vous* form (*vous prenez* → *je prenais*).

**The infinitive + endings trap.** Adding imparfait endings to the infinitive does not give the imparfait: *parler* + *-ais* = *parlerais*, which is the conditionnel présent. The two forms are one letter *r* apart, but they mean very different things: *je parlais* is "I was speaking / I used to speak," *je parlerais* is "I would speak (if…)." For group 2, the stem is *finiss-*, not *finir-*. The Python snippet below turns the rule into a function; it outputs *je finissais, je partais, je faisais, j'étais* and *parlerais*.

```python
# imparfait stem = "nous" form of the présent minus -ons (exception: être → ét-)
IMPARFAIT_ENDINGS = ["ais", "ais", "ait", "ions", "iez", "aient"]
PERSONS = ["je", "tu", "il", "nous", "vous", "ils"]

def join(person, form):
    # je → j' before a vowel or mute h
    return "j'" + form if person == "je" and form[0] in "aeiouyhéèê" else f"{person} {form}"

def imparfait(nous_present, infinitive=""):
    stem = "ét" if infinitive == "être" else nous_present.removesuffix("ons")
    return [join(p, stem + e) for p, e in zip(PERSONS, IMPARFAIT_ENDINGS)]

print(imparfait("finissons"))           # group 2
print(imparfait("partons"))             # group 3, -ir ending
print(imparfait("faisons"))             # group 3
print(imparfait("sommes", "être"))      # the only exception

# Adding imparfait endings to the infinitive gives the conditional, not the imparfait
print("parler" + "ais")                 # parlerais = conditionnel présent
```

The verbs often listed as "group 3 imparfait" (*aller, dire, faire, venir, pouvoir, partir, prendre, voir, vouloir*) actually all follow the *nous* rule: *nous voyons* → *je voyais*, *nous prenons* → *je prenais*. Only *être* has to be learned separately, and it is also the most frequent verb. Across the three corpora, *être* accounts for 38.6% (GSD), 42.5% (ParisStories) and 38.1% (Rhapsodie) of imparfait tokens, excluding auxiliaries of compound tenses; *avoir* accounts for 5.5%, 18.7% and 19.0% (Figure 2). In the two spoken corpora, roughly three in five imparfait verbs are *être* or *avoir*.

![Share of être, avoir and other verbs in the imparfait (n = 1,690 / 1,253 / 399](/vault-assets/bv-28-tableau-recapitulatif-des-temps-2-en-90ff8a89.webp)

*Figure 2. Share of être, avoir and other verbs in the imparfait (n = 1,690 / 1,253 / 399; CC BY-SA 4.0).*

Three spelling cases: *-ger* verbs keep the *e* before *a* (*je mangeais*), *-cer* verbs add a cedilla (*je commençais*), and stems ending in *i, y, ill, gn* still keep the *i* of *-ions, -iez* (*nous criions, vous croyiez*) (OQLF, n.d.-b). The imparfait is compared with the passé composé in the article on [the imparfait and the plus-que-parfait](/en/blog/l-imparfait-et-le-plus-que-parfait-qua-khu-chua-hoan-thanh-va-qua-khu-hoan-thanh/).

## 4. What to learn after the six tenses: the table's "past copy"

When you report someone's words with a reporting verb in the past (*il a dit que…*), the tenses shift back according to the sequence of tenses (*concordance des temps*). Boularès and Frérot (1997, pp. 96–97) set out this conversion table; Table 4 summarizes the part that concerns the six tenses.

| Direct speech | After *il a dit que…* | Example |
|---|---|---|
| présent | imparfait | « Je suis fatigué » → *qu'il était fatigué* |
| passé composé | plus-que-parfait | « J'ai fini » → *qu'il avait fini* |
| futur proche | *aller* in the imparfait + infinitive | « Je vais partir » → *qu'il allait partir* |
| passé récent | *venir* in the imparfait + *de* + infinitive | « Je viens d'arriver » → *qu'il venait d'arriver* |
| futur simple | conditionnel présent | « Je partirai » → *qu'il partirait* |

*Table 4. The "past copy" of the basic tenses in reported speech, after Boularès and Frérot (1997, pp. 96–97).*

The middle column is your roadmap. The imparfait is already one of the six; *allait* and *venait de* simply reuse *aller* and *venir* in the imparfait. That leaves only two new tenses: the **plus-que-parfait** (*avoir / être* in the imparfait + past participle) and the **conditionnel présent** (future stem + imparfait endings).

Table 2 supports this order: the plus-que-parfait is the most frequent tense outside the table in ParisStories, and the conditionnel présent shows up steadily in all three corpora. By contrast, *allait* + infinitive appears only 18 / 14 / 3 times and *venait de* + infinitive 4 / 4 / 0 times (GSD / ParisStories / Rhapsodie): you just need to recognize them when reading. Reported speech is covered in full in the article on [reported speech](/en/blog/le-discours-rapporte-cau-tuong-thuat/), and where every tense sits on the timeline in the article on [moods and the timeline](/en/blog/les-modes-et-la-ligne-du-temps-cac-thuc-va-truc-thoi-gian/).

## 5. Why a rule table helps, and the Vietnamese learner's view

Learning grammar through explicit rules has evidence behind it. Norris and Ortega (2000) synthesized 49 study samples published between 1980 and 1998 and found explicit instruction more effective than implicit instruction. Spada and Tomita (2010) analyzed 41 studies and found that this advantage holds for both simple and complex grammatical features, including when learners use the language spontaneously. The features studied were English ones, so this is general evidence, not specific to French. There is one condition: the rule has to be correct. A wrong formula learned thoroughly produces errors very consistently.

In the abstract of the paper, Vũ (2021) describes Vietnamese as a language with no notion of verb tense at all and proposes a contrastive grammar of tenses for Vietnamese learners.

That difference lets you predict a few traps, though this is still a teaching hypothesis: no verified error study exists yet for Vietnamese learners. One is dropping the auxiliary in the passé composé (*\*je mangé* instead of *j'ai mangé*), because the Vietnamese past marker "đã" is a separate word placed before an unchanged verb. Another is pronouncing the *-ent* ending of *ils parlent*. A third is confusing *-rai* (future) with *-rais* (conditional).

## 6. Conclusion and an 8-question self-test

If you can only remember three cells of the table, make it these: the imparfait stem comes from *nous* minus *-ons* (except *ét-*); the *-issons* ending belongs to group 2 only; and *être* versus *avoir* in the passé composé depends on whether the verb has a direct object.

When you build your own table, write the rule that produces the form (stem + ending) rather than just a label, then test each formula on *parler*, *finir* and *partir*. If it fails on one of them, fix the formula. Useful phrases for the DELF writing paper are in the article on expressions for written production.

1. *nous (finir)*, imparfait → ?
2. *je (être)*, imparfait → ?
3. *il (vendre)*, futur simple → ?
4. *elle (devenir)*, futur simple → ?
5. *J'(sortir) le chien*, passé composé → ?
6. *Elle (sortir) hier soir*, passé composé → ?
7. *Il viendra sans doute.* What does *sans doute* mean?
8. *nous (partir)*, présent → ?

<details class="callout callout-example">
<summary>Answers</summary>

1. *nous finissions* (stem *finiss-*).
2. *j'étais* (exception *ét-*).
3. *il vendra* (*-re* drops the *e*).
4. *elle deviendra* (*venir* family: *-viendr-*).
5. *J'ai sorti le chien* (direct object → *avoir*).
6. *Elle est sortie hier soir* (intransitive → *être*, participle agrees).
7. "Probably," not "certainly."
8. *nous partons* (not *\*partissons*).

</details>

## References

Abouda, L., & Skrovec, M. (2017). Du rapport micro-diachronique futur simple/futur périphrastique en français moderne. Étude des variables temporelles et aspectuelles. *Corela, HS-21*. https://doi.org/10.4000/corela.4804

Académie française. (n.d.). Doute. In *Dictionnaire de l'Académie française* (9e éd.). https://www.dictionnaire-academie.fr/article/A9D3162

Boularès, M., & Frérot, J.-L. (1997). *Grammaire progressive du français avec 400 exercices: Niveau avancé*. CLE International.

de Marneffe, M.-C., Guillaume, B., McDonald, R., Suhr, A., Nivre, J., Grioni, M., Dickerson, C., & Perrier, G. (n.d.). *UD_French-GSD* [Dataset; commit 7110d46]. Universal Dependencies. https://github.com/UniversalDependencies/UD_French-GSD

de Marneffe, M.-C., Manning, C. D., Nivre, J., & Zeman, D. (2021). Universal Dependencies. *Computational Linguistics, 47*(2), 255–308. https://doi.org/10.1162/coli_a_00402

Gerdes, K., Kahane, S., Mahamdi, M., & Guillaume, B. (n.d.-a). *UD_French-ParisStories* [Dataset; commit 5294111]. Universal Dependencies. https://github.com/UniversalDependencies/UD_French-ParisStories

Gerdes, K., Kahane, S., Nakhlé, M., Yan, C., Etienne, A., Courtin, M., & Guillaume, B. (n.d.-b). *UD_French-Rhapsodie* [Dataset; commit 38a8ce7]. Universal Dependencies. https://github.com/UniversalDependencies/UD_French-Rhapsodie

Grégoire, M., & Thiévenaz, O. (2013). *Grammaire progressive du français: Niveau intermédiaire* (3e éd.). CLE International.

Guillaume, B., de Marneffe, M.-C., & Perrier, G. (2019). Conversion et améliorations de corpus du français annotés en Universal Dependencies. *Traitement Automatique des Langues, 60*(2), 71–95. https://inria.hal.science/hal-02267418

Lacheret, A., Kahane, S., Beliao, J., Dister, A., Gerdes, K., Goldman, J.-P., Obin, N., Pietrandrea, P., & Tchobanov, A. (2014). Rhapsodie : un Treebank annoté pour l'étude de l'interface syntaxe-prosodie en français parlé. *SHS Web of Conferences, 8*, 2675–2689. https://doi.org/10.1051/shsconf/20140801305

Norris, J. M., & Ortega, L. (2000). Effectiveness of L2 instruction: A research synthesis and quantitative meta-analysis. *Language Learning, 50*(3), 417–528. https://doi.org/10.1111/0023-8333.00136

Office québécois de la langue française. (n.d.-a). AVOIR et ÊTRE : auxiliaires essentiels à la conjugaison. In *Banque de dépannage linguistique*. https://vitrinelinguistique.oqlf.gouv.qc.ca/24224/la-grammaire/le-verbe/auxiliaires/emploi-des-auxiliaires-avoir-et-etre

Office québécois de la langue française. (n.d.-b). Formes de l'imparfait. In *Vitrine linguistique*. https://vitrinelinguistique.oqlf.gouv.qc.ca/24195/la-grammaire/le-verbe/conjugaison/formes-de-limparfait

Office québécois de la langue française. (n.d.-c). Formes du futur simple. In *Vitrine linguistique*. https://vitrinelinguistique.oqlf.gouv.qc.ca/24655/la-grammaire/le-verbe/conjugaison/formes-du-futur-simple

Office québécois de la langue française. (n.d.-d). Tableau-synthèse de l'emploi des auxiliaires *avoir* et *être*. In *Banque de dépannage linguistique*. https://vitrinelinguistique.oqlf.gouv.qc.ca/24584/la-grammaire/le-verbe/auxiliaires/tableau-synthese-de-lemploi-des-auxiliaires-avoir-et-etre

Office québécois de la langue française. (n.d.-e). Verbes réguliers et irréguliers. In *Vitrine linguistique*. https://vitrinelinguistique.oqlf.gouv.qc.ca/24654/la-grammaire/le-verbe/conjugaison/verbes-reguliers-et-irreguliers

Poplack, S., & Dion, N. (2009). Prescription vs. praxis: The evolution of future temporal reference in French. *Language, 85*(3), 557–587. https://doi.org/10.1353/lan.0.0149

Sorace, A. (2000). Gradients in auxiliary selection with intransitive verbs. *Language, 76*(4), 859–890. https://doi.org/10.2307/417202

Spada, N., & Tomita, Y. (2010). Interactions between type of instruction and type of language feature: A meta-analysis. *Language Learning, 60*(2), 263–308. https://doi.org/10.1111/j.1467-9922.2010.00562.x

Vetters, C. (1989). Grammaticalité au passé récent. *Lingvisticæ Investigationes, 13*(2), 369–386. https://doi.org/10.1075/li.13.2.09vet

Vũ, T. M. (2021). Vers une grammaire contrastive des temps verbaux pour les apprenants vietnamiens du français langue étrangère (FLE). *Tạp chí Khoa học Trường Đại học Sư phạm TP. Hồ Chí Minh, 18*(1), 83. https://doi.org/10.54607/hcmue.js.18.1.2964(2021)
