---
title: 'French Moods and the Timeline: A One-Page Map and Counts from 33,000 Verbs'
type: article
tags:
  - article
  - french
  - grammar
  - moods
section: Tiếng Pháp
folder: Tiếng Pháp / Grammar / F - Trang tổng hợp cuối sổ
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Tiếng Pháp/BV - 26 - Les modes et la ligne
  du temps (EN).md
url: /en/blog/les-modes-et-la-ligne-du-temps-cac-thuc-va-truc-thoi-gian/
topic: french
updated: '2026-12-24'
date: '2026-12-24'
status: draft
order: 26
lang: en
translationUrl: /blog/les-modes-et-la-ligne-du-temps-cac-thuc-va-truc-thoi-gian/
translationTitle: >-
  Các thức và trục thời gian tiếng Pháp: bản đồ một trang và số liệu từ 33.000
  động từ
description: >-
  How many moods French has, how compound tenses work, when to use subjonctif or
  infinitif, and how often each mood appears in 33,423 finite verbs.
isIndex: false
---
French has five moods according to the Office québécois de la langue française (OQLF): indicatif, subjonctif, impératif, infinitif, and participe. Many textbooks add conditionnel and gérondif to get seven. This article fits the whole verb system onto two axes, mood (does the speaker present the event as real, possible, or as an order?) and time (before, at the same time, or after?), plus one rule: a compound tense is the auxiliary in the matching simple tense plus the participe passé, and it marks an event that happened earlier. A count of 33,423 finite verbs in three Universal Dependencies corpora shows the indicatif at 94.8–97.2% and the subjonctif at only 1.1–1.5%. The article is written for Vietnamese learners of French at A2–B2, especially those used to mapping French tenses onto English ones, and it also compares French with how Vietnamese marks time.

<div class="callout callout-summary">
<p class="callout-title">Quick summary</p>

- Mood answers "how does the speaker view the event?"; tense answers "where does the event sit on the timeline?"
- Every simple tense has a compound partner, built with the auxiliary in that same simple tense; the compound tense marks something completed earlier.
- Same subject: use the infinitif or gérondif. Different subject: you need a *que* clause.
- In real texts, about 19 out of 20 finite verbs are in the indicatif; the subjonctif clusters after a few triggers such as *il faut que*.

</div>

## 1. Two questions behind every finite verb

Conjugating a French verb means answering two questions at once. First: does the speaker treat the event as real, as something wished for or possible, or as a command? That is **mood** (mode). Second: does the event happen before, at the same time as, or after some reference point? That is **tense** (temps). *Il faut que tu viennes* takes the subjonctif because *il faut* turns "you come" into a demand that has not happened yet. *Quand il sera réveillé, je lui parlerai* takes the futur antérieur because waking up has to be finished before the talking starts.

If you learn one tense per chapter, French can seem to have more than twenty unrelated "tenses." Most of them are really combinations of a few moods with two series of tenses, simple and compound. The difference between mood, tense, aspect, and voice is covered in detail in [Tense, aspect, mood and voice](/en/blog/temps-aspect-mode-et-voix-thi-the-thuc-va-dang/).

Sections 2 and 4 deal with mood, sections 3 and 5 with time. Section 6 uses corpus data to see how often each mood and tense actually shows up, and section 7 turns those numbers into a study order.

## 2. How many moods does French have?

### 2.1. What a mood is

The OQLF's *Grand dictionnaire terminologique* defines mood as the property of a verb that shows how an action or state is presented relative to the communicative intent of the sentence; mood can express doubt, wish, possibility, reality, or command (Office québécois de la langue française [OQLF], 2025). Boularès and Frérot (1997, p. 62) put it more simply for learners: when the speaker sees something as *actually happening*, they use the indicatif; when they see it as *possibly happening*, they use the subjonctif.

### 2.2. Five, six, or seven moods

Sources disagree on three items: conditionnel, gérondif, and participe. Every source includes indicatif, subjonctif, impératif, and infinitif. A six-mood list is just another way of grouping those three disputed items.

- **Five moods (OQLF)**: three personal moods (personnels), indicatif, subjonctif, and impératif; two impersonal moods (impersonnels), infinitif and participe (OQLF, 2025).
- **Seven moods**: the count common in schools, which adds conditionnel to the personal group and gérondif to the impersonal group (see [Moods and sentence structure](/en/blog/modes-et-structure-de-la-phrase-thuc-va-cau-truc-cau/)).

The gérondif is *en* + participe présent (*en marchant*) (Boularès & Frérot, 1997, pp. 80–81). Since it is built from the participe présent, the tidiest option is to file it under participe; the OQLF's five-mood list has no separate entry for it. A list that drops participe but keeps gérondif leaves out the very form the gérondif is made from.

<div class="callout callout-note">
<p class="callout-title">Conditionnel: mood or tense?</p>

Traditional grammar treats the conditionnel as a mood. Many grammarians today treat it as a tense of the indicatif, or of the subjonctif in its passé 2e forme (Académie française, 2015). The OQLF (2025) notes that most recent grammars place the conditionnel in the indicatif, and its guidance page on the conditionnel (OQLF, n.d.-a) calls it a tense of the indicatif mood. There are two reasons. In form, the conditionnel takes the futur stem plus the imparfait endings, as in *chanter-ait* (Boularès & Frérot, 1997, pp. 66–67). In meaning, it is the future seen from the past, as in *Il a dit qu'il viendrait* (Académie française, 2015; Boularès & Frérot, 1997, pp. 66–67). Table 1 still gives the conditionnel its own row, with a note.

</div>

### 2.3. A map of moods and tenses

**Table 1.** Map of French moods and tenses

| Mood | Type | Simple tenses | Compound tenses | Notes |
|---|---|---|---|---|
| Indicatif | personal | présent, imparfait, passé simple, futur simple | passé composé, plus-que-parfait, passé antérieur, futur antérieur | passé simple and passé antérieur mostly in writing |
| Conditionnel (mood, or tense of the indicatif) | personal | présent | passé (1re forme) | *passé 2e forme* has the same form as the subjonctif plus-que-parfait |
| Subjonctif | personal | présent, imparfait | passé, plus-que-parfait | imparfait and plus-que-parfait almost out of use |
| Impératif | personal | présent | passé | *Ayez fini…* |
| Infinitif | impersonal | présent (*chanter*) | passé (*avoir chanté*) | infinitif passé marks an earlier event |
| Participe | impersonal | présent (*chantant*) | passé (*chanté*) | gérondif = *en* + participe présent |

Sources: OQLF (2025; n.d.-b; n.d.-c; n.d.-d); Académie française (2015); Boularès & Frérot (1997).

A few cells in Table 1 deserve a closer look. The passé antérieur marks an event that came before another past event, usually after *quand, dès que, lorsque*, and it shows up mainly in formal writing (OQLF, 2022a). The imparfait and plus-que-parfait of the subjonctif have nearly dropped out of use, even in literature (OQLF, n.d.-c). The impératif passé is rare but real: *Ayez fini votre travail avant que la cloche sonne* (OQLF, n.d.-d). The infinitif passé is the auxiliary in the infinitif plus the participe passé, and it marks an earlier event (OQLF, n.d.-b). Each cell is covered in more detail in [The impératif](/en/blog/l-imperatif-thuc-menh-lenh/), [The subjonctif](/en/blog/le-subjonctif-thuc-gia-dinh/), [Si clauses and the conditionnel](/en/blog/les-phrases-avec-si-et-le-conditionnel-cau-dieu-kien-si-va-thuc-dieu-kien/), and [Pronominal, modal and impersonal verbs and the infinitif](/en/blog/verbes-pronominaux-modaux-impersonnels-et-infinitif-dong-tu-phan-than-khuyet-thi/).

## 3. The simple-to-compound rule and the word *quand*

### 3.1. Two parallel series

The OQLF (n.d.-e) describes the French verb system as two parallel series that run through every mood: a simple series and a compound series. A compound form is *avoir* or *être* plus the participe passé, and the auxiliary stands in **the same tense as the matching simple form**. So once you know the simple tenses of *avoir* and *être*, you can build every compound tense:

- présent *tu as* → passé composé *tu as conjugué*;
- imparfait *tu avais* → plus-que-parfait *tu avais conjugué*;
- passé simple *tu eus* → passé antérieur *tu eus conjugué*;
- futur *tu auras* → futur antérieur *tu auras conjugué*;
- conditionnel *tu aurais* → conditionnel passé *tu aurais conjugué*;
- subjonctif *que tu aies* → subjonctif passé *que tu aies conjugué*;
- infinitif *avoir* → infinitif passé *avoir conjugué*;
- impératif *aie* → impératif passé *aie conjugué*.

In meaning, the compound form mainly expresses something **completed** or **earlier** (OQLF, n.d.-e). The partner simple tense sets the reference point for "earlier": the passé composé is before now, the plus-que-parfait is before a past point, and the futur antérieur is before a future point.

### 3.2. After *quand, dès que, après que, une fois que, aussitôt que*

When the event in the *quand* clause happens **before** the event in the main clause, the *quand* clause takes the compound partner of the main clause's tense. Boularès and Frérot (1997, pp. 50–51) give four pairs:

1. Present: passé composé + présent. *Une fois qu'elle a accompagné les enfants à l'école, elle va au bureau.*
2. Past habit: plus-que-parfait + imparfait. *Dès que nous étions arrivés à la mer, nous nous jetions dans l'eau.*
3. Narrative: passé antérieur + passé simple. *Aussitôt qu'ils eurent dépassé la frontière, ils remarquèrent…*
4. Future: futur antérieur + futur. *Quand il sera réveillé, je lui parlerai.*

When the two events happen **at the same time**, both clauses use the same simple tense: *Quand il pleut, je prends le bus.*

<div class="callout callout-warning">
<p class="callout-title">Passé composé with future meaning</p>

The passé composé can take on the value of a futur antérieur to stress that something will be done very soon: *Attends-nous, nous avons fini dans cinq minutes* (OQLF, n.d.-f). The following is this article's advice, not an OQLF rule: after *quand* and *dès que*, learners are safer sticking with the futur antérieur + futur pair.

</div>

### 3.3. The English trap

In English, a *when* clause about the future uses the present simple or present perfect, not *will*: *When the new park opens, I'll go there every day* (Cambridge Dictionary, n.d.). French does the opposite: a *quand* clause about the future must be in the futur. *When I arrive, I'll call you* is *Quand j'arriverai, je t'appellerai*, not *Quand j'arrive…*.

Reichenbach's (1947) three points help here: speech time, reference time, and event time. In *Quand il sera réveillé, je lui parlerai*, speech time is now, the reference point is the future moment of talking, and waking up sits before that point. Comrie (1985) calls tenses that locate an event relative to a point other than speech time relative tenses. The plus-que-parfait reads the same way: in *Il était déjà parti quand je suis arrivé*, the reference point is when the speaker arrived (in the past), and his leaving lies before it.

## 4. Same subject or different subject: infinitif, subjonctif, gérondif

### 4.1. Same subject, no *que*

After *pour que, afin que, avant que, sans que, de peur que, de crainte que, en attendant que*, if both clauses share the same subject, you **must** turn the subjonctif clause into an infinitif (Boularès & Frérot, 1997, pp. 76–77): *Je suis venu pour te voir*, not *pour que je te voie*. Verbs of wanting work the same way: *Je veux partir* (same subject) but *Je veux que tu partes* (different subject).

The infinitif **can** also replace an indicatif clause when the subject is the same, and the sentence then sounds more formal: *J'espère recevoir bientôt de vos nouvelles* (Boularès & Frérot, 1997, pp. 76–77).

### 4.2. *Avant de* and *après* + infinitif passé

The *avant de* / *après* pair shows that the simple-to-compound rule works in the infinitif too. For something that happens later, use *avant de* + infinitif présent: *avant de partir*. For something already finished, use *après* + infinitif passé: *après avoir vu le film*, *après être partie*. The infinitif passé marks an earlier event (OQLF, n.d.-b), and the exercises in Boularès and Frérot (1997, pp. 92–93) drill exactly this structure: *Après (voir) le film…* → *Après avoir vu le film…*.

### 4.3. Gérondif

The gérondif is *en* + participe présent, and its subject **must match** the subject of the main verb (Boularès & Frérot, 1997, pp. 80–81). It expresses simultaneity, cause, manner, condition, or contrast: *Elle prend son café en écoutant les informations.*

### 4.4. Different subjects: indicatif or subjonctif?

When the two clauses have different subjects, you need a *que* clause, and the trigger decides the mood. Opinion verbs such as *penser que, croire que, trouver que* take the **indicatif** in the affirmative: *Je pense que le train a du retard.* In the negative, the event shifts from "real" to "possible," so the subjonctif is common: *Je ne crois pas qu'ils viennent* (Boularès & Frérot, 1997, pp. 62–63). Triggers that always require the subjonctif express wanting, ordering, emotion, doubt, and possibility, such as *vouloir que, il faut que, avoir peur que, douter que, il est possible que* (Boularès & Frérot, 1997, pp. 62–63).

```mermaid
flowchart TB
    A{"Same subject in both clauses?"} -->|Yes| B["Infinitif<br/>Je veux partir"]
    A -->|No| C{"Trigger expresses wish, emotion,<br/>doubt, possibility, necessity?"}
    C -->|Yes| D["que + subjonctif<br/>Je veux que tu partes"]
    C -->|No| E{"Opinion verb in the negative?"}
    E -->|No| F["que + indicatif<br/>Je pense qu'il vient"]
    E -->|Yes| G["usually que + subjonctif<br/>Je ne pense pas qu'il vienne"]
```

In everyday speech, the meaning-based rule is overridden by something else. Corpus research on spoken Quebec French shows that the subjonctif clusters after a small number of governing verbs, and that the governor itself, more than the meaning of the sentence, decides whether the subjonctif appears (Poplack et al., 2013). The figures in section 6 show a similar pattern in two spoken corpora from France.

## 5. The French, English, and Vietnamese timeline

### 5.1. The indicatif timeline

In Figure 1, simple tenses (circles) are the anchors; compound tenses (squares) sit just before the anchor of their partner simple tense. The two phrases *venir de* + infinitif (passé récent) and *aller* + infinitif (futur proche) sit right on either side of the present.

![Timeline of the indicatif tenses](/vault-assets/bv-26-les-modes-et-la-ligne-du-temps-1-en-292556db.webp)
*Figure 1. Timeline of the indicatif tenses. Arrows link each simple tense to its compound partner.*

**Table 2.** French tenses and their closest English and Vietnamese equivalents

| French | Form | Closest English | Closest Vietnamese | Notes |
|---|---|---|---|---|
| plus-que-parfait | *avoir/être* (imparfait) + p. passé | had + past participle | *đã* … (before that) | before a past point |
| imparfait | simple tense | was/were V-ing; used to V; past simple | *đang* (at that time), *hay*, *thường* (habitually) | *C'était fermé* = *It was closed* |
| passé composé | *avoir/être* (présent) + p. passé | past simple; present perfect | *đã* | only *depuis* + présent matches *have been* |
| passé simple | simple tense | past simple | *đã* | writing, narrative |
| passé récent | *venir de* + inf. | have just + past participle | *vừa*, *mới* (just) | a verb phrase, not a tense |
| présent | simple tense | present simple; present continuous | (unmarked), *đang* | no "présent progressif" |
| futur proche | *aller* + inf. | be going to V | *sắp* (about to) | a verb phrase |
| futur antérieur | *avoir/être* (futur) + p. passé | will have + past participle | *sẽ* … *xong* (will have finished) | before a future point |
| futur simple | simple tense | will V | *sẽ* | futur still used after *quand* |
| conditionnel présent | futur stem + imparfait endings | would V | *sẽ* (seen from the past) | *Il a dit qu'il viendrait* |

### 5.2. Five places where the equivalents break down

**The imparfait is not just *used to* or *was V-ing*.** With state verbs and in descriptions, English usually uses the past simple: *c'était fermé* is *it was closed*, *il y avait des arbres* is *there were trees* (BBC Bitesize, 2024; Blyth et al., n.d.). Telling the imparfait from the passé composé is a matter of aspect, covered in [The imparfait and the plus-que-parfait](/en/blog/l-imparfait-et-le-plus-que-parfait-qua-khu-chua-hoan-thanh-va-qua-khu-hoan-thanh/).

**The passé composé covers two English tenses.** It is the past simple when reporting a finished event (*Hier, j'ai vu Paul* = *I saw Paul yesterday*) and close to the present perfect when stressing that something is done as of now (OQLF, n.d.-e, n.d.-f). But not every present perfect becomes a passé composé: for something that started in the past and is still going on, French uses the **présent** + *depuis*. *Paul vit dans le Midi depuis plusieurs années* is *Paul has been living in the South of France for several years* (L'Huillier, 1999, ch. 6).

**"Présent progressif" is not a tense.** French has no separate progressive tense. To stress "in the middle of," speakers use *être en train de* + infinitif, a verbal periphrasis (périphrase) for progressive aspect, in the same family as *aller* + infinitif and *venir de* + infinitif (Laca, 2004). Traditional grammar calls verbs placed before an infinitif in this way semi-auxiliaries (semi-auxiliaire) (OQLF, 2022b). Normally the présent is enough: *Je mange* is both *I eat* and *I'm eating*.

***Quand* + futur.** As in section 3.3, a *quand* clause about the future takes the futur, not the present as in English.

**Passé récent and futur proche are phrases, not tenses.** They are worth learning early, but they are not among the eight tenses of the indicatif; see [Présent, passé récent and passé composé](/en/blog/present-passe-recent-et-passe-compose-hien-tai-qua-khu-gan-va-passe-compose/) and [Futur proche and futur simple](/en/blog/le-futur-proche-et-le-futur-simple-tuong-lai-gan-va-tuong-lai-don/).

### 5.3. Vietnamese: no verb conjugation

Vietnamese has no inflectional tense: verbs never change form. Time is shown with words such as *đã* (already/past), *đang* (in progress), *sẽ* (will), *vừa* (just), *sắp* (about to), or simply by context. Phan (2023) argues that even without inflectional tense, Vietnamese still has tense at the syntactic level, and that *đã* can carry past or perfect meaning depending on context. The key point: *Hôm qua tôi đi Huế* ("Yesterday I go to Huế") is complete without *đã*, while French **requires** a tense choice for every finite verb. The Vietnamese column in Table 2 is a memory aid, not a one-to-one translation. For backshifting in reported speech, see [Reported speech](/en/blog/le-discours-rapporte-cau-tuong-thuat/); the full tense chart is in [Summary table of tenses](/en/blog/tableau-recapitulatif-des-temps-bang-tong-hop-cac-thi/).

## 6. How much of real text does each mood take up?

The map shows what exists; this section counts what actually gets used.

### 6.1. Data and method

Three syntactically annotated corpora (treebanks) from the Universal Dependencies project (Nivre et al., 2020), all under the CC BY-SA 4.0 license:

- **UD French-GSD**: online writing (blogs, news, product reviews, wikis), 16,342 sentences; morphological features assigned automatically and then corrected by hand (de Marneffe et al., n.d.; Guillaume et al., 2019).
- **UD French-Rhapsodie**: speech, 3,209 sentences (Gerdes et al., n.d.-b).
- **UD French-ParisStories**: speech, monologues and conversations by residents of the Paris area, recorded 2017–2021, 2,776 sentences (Gerdes et al., n.d.-a).

A verb counts as "finite" when its part-of-speech tag is VERB or AUX and it has the feature `VerbForm=Fin`; mood is read from the `Mood` field. Compound tenses are identified through an *avoir/être* auxiliary with the `aux:tense` relation. The code below is the core of the count:

```python
from collections import Counter

def count_moods(conllu_text):
    """Count the Mood of finite verbs (VERB/AUX, VerbForm=Fin) in CoNLL-U text."""
    counts = Counter()
    for line in conllu_text.splitlines():
        if not line or line.startswith("#"):
            continue
        cols = line.split("\t")
        if "-" in cols[0] or "." in cols[0]:      # skip multiword tokens such as "du" = de + le
            continue
        if cols[3] in ("VERB", "AUX") and cols[5] != "_":
            feats = dict(kv.split("=", 1) for kv in cols[5].split("|"))
            if feats.get("VerbForm") == "Fin":
                counts[feats.get("Mood")] += 1
    return counts
```

The data were downloaded from the three treebanks' GitHub repositories on December 24, 2026 (GSD commit 7110d46, Rhapsodie 38a8ce7, ParisStories 5294111), with the train, dev, and test splits combined. The fourth source is the lexical database Lexique 3.83 (*Lexique 3.83*, n.d.; New et al., 2004), which gives each word form's frequency per million words in books (`freqlivres`) and in film subtitles (`freqfilms2`; New et al., 2007). The `infover` column lists every possible mood–tense–person analysis of a form. Since there is no context, only forms that belong to **a single mood** are counted.

### 6.2. Results

**Table 3.** Share of moods among finite verbs (computed December 24, 2026)

| Source | Text type | Finite verbs | Indicatif | Conditionnel | Subjonctif | Impératif |
|---|---|---|---|---|---|---|
| UD French-GSD | written | 24,878 | 96.19% | 1.73% | 1.52% | 0.55% |
| UD French-Rhapsodie | spoken | 4,074 | 94.80% | 2.18% | 1.42% | 1.60% |
| UD French-ParisStories | spoken | 4,471 | 97.18% | 1.05% | 1.07% | 0.69% |
| Lexique 3.83, books | unambiguous forms | 85,743.7 per million words | 93.11% | 4.53% | 2.33% | 0.04% |
| Lexique 3.83, subtitles | unambiguous forms | 103,345.9 per million words | 93.33% | 4.72% | 1.86% | 0.09% |

![Share of four moods among finite verbs in five sources](/vault-assets/bv-26-les-modes-et-la-ligne-du-temps-2-en-c441373a.webp)
*Figure 2. Share of four moods among finite verbs in five sources. Top: 100% stacked bars. Bottom: conditionnel, subjonctif, and impératif only. Data: UD French-GSD, Rhapsodie, ParisStories, and Lexique 3.83 (CC BY-SA 4.0).*

Across all five sources, the indicatif accounts for 93% to 97% of finite verbs, roughly 19 out of 20. The subjonctif ranges from 1.07% to 2.33%, roughly 1 in 40 to 1 in 100.

**Table 4.** Indicatif tenses as a percentage of all finite verbs

| Tense | GSD (written) | Rhapsodie (spoken) | ParisStories (spoken) |
|---|---|---|---|
| présent | 65.90% | 71.18% | 45.38% |
| passé composé | 12.31% | 10.38% | 18.85% |
| imparfait | 6.85% | 10.19% | 29.39% |
| passé simple | 6.37% | 2 verbs | 0 |
| futur simple | 3.36% | 2.01% | 0.11% |
| plus-que-parfait | 1.29% | 0.83% | 3.40% |
| futur antérieur | 0.07% | 2 verbs | 0 |
| passé antérieur | 7 verbs | 0 | 0 |

Compound tenses are counted by their auxiliary: an auxiliary in the présent counts as a passé composé, not as a présent.

Two more numbers. *Falloir* (*il faut que…*) introduces 26 of the 106 subjonctif verbs in the two spoken corpora, about a quarter. As for the participe présent, in speech it mostly appears as a gérondif: 43/62 in Rhapsodie and 17/24 in ParisStories, compared with 368/1,705 in GSD. Compound forms outside the indicatif are rare too: all of GSD has only 115 conditionnel passé, 51 subjonctif passé, and 3 subjonctif plus-que-parfait.

### 6.3. Discussion and limitations

The subjonctif matters for grammar but is rare in frequency, and most of its uses fall after a few familiar triggers. Text type shifts tense more than mood. In ParisStories (monologues and conversations), the imparfait makes up 29.39% of finite verbs; in GSD it is only 6.85%. The passé simple goes the other way: 6.37% in writing, almost absent in speech.

These figures have limits. GSD is online text and does not represent literature. The two spoken corpora are small, and the Rhapsodie README lists the original morphological features as "not available" (Gerdes et al., n.d.-b), so mood labels may be wrong for homographs. Lexique counts word forms out of context, so a form like *parle* (indicatif, subjonctif, or impératif) is excluded. Forms ambiguous across moods make up 17.86% (books) and 33.12% (subtitles) of all finite-verb tokens, and the impératif is heavily undercounted. Read the numbers as a ranking, not as exact values.

## 7. A study order for Vietnamese learners

Putting the map and the numbers together, you can study in four steps:

1. Indicatif présent, passé composé, and imparfait, plus the futur proche: the first three tenses alone make up 85.06% of finite verbs in GSD, 91.75% in Rhapsodie, and 93.62% in ParisStories (Table 4).
2. Futur simple, plus-que-parfait, conditionnel présent, and impératif.
3. The subjonctif présent after required triggers, learned as a list of triggers (*il faut que, vouloir que, avoir peur que, avant que, pour que, bien que*); the infinitif passé after *après*; the gérondif.
4. Recognition when reading: passé simple, conditionnel passé, subjonctif passé.

A study that followed 29 British students of French through nine months in France found that they already used the subjonctif to some extent before leaving, but made very limited progress during their stay, and used it more in writing than in speech (McManus & Mitchell, 2015). Living in a French-speaking environment is not enough for the subjonctif to come on its own; it needs deliberate practice, trigger by trigger.

## 8. Conclusion and 10 self-check questions

The whole map comes down to three things: the mood axis (real, possible or wished for, command, plus the impersonal forms), the time axis (before, same time, after), and the rule compound tense = auxiliary in the partner simple tense + participe passé. Three common learner mistakes: *penser que* in the affirmative takes the indicatif; French has no "présent progressif" tense; *quand* about the future takes the futur. To go deeper into individual cells of the map, continue with [The passé simple and the passé antérieur](/en/blog/le-passe-simple-et-le-passe-anterieur-qua-khu-don-va-qua-khu-truoc/) for narrative and [The passive voice](/en/blog/la-voix-passive-the-bi-dong/) for passive forms.

<div class="callout callout-example">
<p class="callout-title">10 self-check questions</p>

1. *Quand tu (finir), appelle-moi.*
2. *Je ne crois pas qu'il (venir).*
3. *(Après / voir) le film, nous sommes allés dîner.*
4. *Je pense que le train (avoir) du retard.*
5. *Il faut que tu (faire) attention.*
6. *Je veux (partir).* / *Je veux que tu (partir).*
7. *Elle prend son café (écouter) la radio.*
8. *Il a dit qu'il (venir) le lendemain.*
9. *Dès que nous (arriver) à la mer, nous nous jetions dans l'eau.*
10. Translate: *When I arrive, I'll call you.*

</div>

<details class="callout callout-success">
<summary>Answers</summary>

1. *auras fini* (futur antérieur: finished first). 2. *vienne*. 3. *Après avoir vu*. 4. *a*. 5. *fasses*. 6. *partir* / *partes*. 7. *en écoutant*. 8. *viendrait*. 9. *étions arrivés*. 10. *Quand j'arriverai, je t'appellerai.*

</details>

## References

Académie française. (2015, novembre). Le conditionnel est-il un mode ou un temps qui fait partie de l'indicatif ? In *Courrier des internautes*. https://www.dictionnaire-academie.fr/article/QR_0169

BBC Bitesize. (2024). *Using the imperfect tense in French*. https://www.bbc.co.uk/bitesize/articles/zn4c7v4

Blyth, C., Kelton, K., Myers, L., Delyfer, C., Munn, Y., & Lippmann, J. (n.d.). Imparfait: States of being, habitual actions. In *Tex's French grammar*. Français interactif, COERLL, The University of Texas at Austin. https://laits.utexas.edu/tex/gr/tap6.html

Boularès, M., & Frérot, J.-L. (1997). *Grammaire progressive du français avec 400 exercices: Niveau avancé*. CLE International.

Cambridge Dictionary. (n.d.). When. In *English grammar today*. Cambridge University Press. https://dictionary.cambridge.org/grammar/british-grammar/when

Comrie, B. (1985). *Tense*. Cambridge University Press. https://doi.org/10.1017/CBO9781139165815

de Marneffe, M.-C., Guillaume, B., McDonald, R., Suhr, A., Nivre, J., Grioni, M., Dickerson, C., & Perrier, G. (n.d.). *UD_French-GSD* [Dataset; commit 7110d46]. Universal Dependencies. https://github.com/UniversalDependencies/UD_French-GSD

Gerdes, K., Kahane, S., Mahamdi, M., & Guillaume, B. (n.d.-a). *UD_French-ParisStories* [Dataset; commit 5294111]. Universal Dependencies. https://github.com/UniversalDependencies/UD_French-ParisStories

Gerdes, K., Kahane, S., Nakhlé, M., Yan, C., Etienne, A., Courtin, M., & Guillaume, B. (n.d.-b). *UD_French-Rhapsodie* [Dataset; commit 38a8ce7]. Universal Dependencies. https://github.com/UniversalDependencies/UD_French-Rhapsodie

Guillaume, B., de Marneffe, M.-C., & Perrier, G. (2019). Conversion et améliorations de corpus du français annotés en Universal Dependencies. *Traitement Automatique des Langues, 60*(2), 71–95. https://inria.hal.science/hal-02267418

Laca, B. (2004). Les catégories aspectuelles à expression périphrastique : une interprétation des apparentes « lacunes » du français. *Langue française, 141*(1), 85–98. https://doi.org/10.3917/lf.141.0085

L'Huillier, M. (1999). *Advanced French grammar*. Cambridge University Press. https://doi.org/10.1017/CBO9780511800221

*Lexique 3.83* [Database]. (n.d.). Lexique.org. https://www.lexique.org/databases/Lexique383/Lexique383.tsv

McManus, K., & Mitchell, R. (2015). Subjunctive use and development in L2 French: A longitudinal study. *Language, Interaction and Acquisition, 6*(1), 42–73. https://doi.org/10.1075/lia.6.1.02mcm

New, B., Brysbaert, M., Veronis, J., & Pallier, C. (2007). The use of film subtitles to estimate word frequencies. *Applied Psycholinguistics, 28*(4), 661–677. https://doi.org/10.1017/S014271640707035X

New, B., Pallier, C., Brysbaert, M., & Ferrand, L. (2004). Lexique 2: A new French lexical database. *Behavior Research Methods, Instruments, & Computers, 36*(3), 516–524. https://doi.org/10.3758/BF03195598

Nivre, J., de Marneffe, M.-C., Ginter, F., Hajič, J., Manning, C. D., Pyysalo, S., Schuster, S., Tyers, F., & Zeman, D. (2020). Universal Dependencies v2: An evergrowing multilingual treebank collection. In *Proceedings of the Twelfth Language Resources and Evaluation Conference* (pp. 4034–4043). European Language Resources Association. https://aclanthology.org/2020.lrec-1.497/

Office québécois de la langue française. (2022a). Passé antérieur. In *Grand dictionnaire terminologique*. https://vitrinelinguistique.oqlf.gouv.qc.ca/fiche-gdt/fiche/26559787/passe-anterieur

Office québécois de la langue française. (2022b). Verbe auxiliaire. In *Grand dictionnaire terminologique*. https://vitrinelinguistique.oqlf.gouv.qc.ca/fiche-gdt/fiche/26559633/verbe-auxiliaire

Office québécois de la langue française. (2025). Mode. In *Grand dictionnaire terminologique*. https://vitrinelinguistique.oqlf.gouv.qc.ca/fiche-gdt/fiche/26559707/mode

Office québécois de la langue française. (n.d.-a). Généralités sur le conditionnel. In *Banque de dépannage linguistique*. https://vitrinelinguistique.oqlf.gouv.qc.ca/24136/la-grammaire/le-verbe/temps-grammaticaux/conditionnel/generalites-sur-le-conditionnel

Office québécois de la langue française. (n.d.-b). Généralités sur l'infinitif. In *Banque de dépannage linguistique*. https://vitrinelinguistique.oqlf.gouv.qc.ca/24205/la-grammaire/le-verbe/modes/infinitif/generalites-sur-linfinitif

Office québécois de la langue française. (n.d.-c). Généralités sur le subjonctif. In *Banque de dépannage linguistique*. https://vitrinelinguistique.oqlf.gouv.qc.ca/24236/la-grammaire/le-verbe/modes/subjonctif/generalites-sur-le-subjonctif

Office québécois de la langue française. (n.d.-d). Temps grammaticaux de l'impératif. In *Banque de dépannage linguistique*. https://vitrinelinguistique.oqlf.gouv.qc.ca/24204/la-grammaire/le-verbe/modes/imperatif/temps-grammaticaux-de-limperatif

Office québécois de la langue française. (n.d.-e). Temps simples et temps composés. In *Banque de dépannage linguistique*. https://vitrinelinguistique.oqlf.gouv.qc.ca/24658/la-grammaire/le-verbe/temps-grammaticaux/temps-simples-et-temps-composes

Office québécois de la langue française. (n.d.-f). Généralités sur le passé composé. In *Banque de dépannage linguistique*. https://vitrinelinguistique.oqlf.gouv.qc.ca/24218/la-grammaire/le-verbe/temps-grammaticaux/passe/generalites-sur-le-passe-compose

Phan, T. (2023). *The syntax of Vietnamese tense, aspect, and negation*. Routledge. https://doi.org/10.4324/9781003388180

Poplack, S., Lealess, A., & Dion, N. (2013). The evolving grammar of the French subjunctive. *Probus, 25*(1), 139–195. https://doi.org/10.1515/probus-2013-0005

Reichenbach, H. (1947). *Elements of symbolic logic*. Macmillan.
