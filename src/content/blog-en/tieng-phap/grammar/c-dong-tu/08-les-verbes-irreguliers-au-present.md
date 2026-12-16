---
title: >-
  French Irregular Verbs in the Present: être, avoir, aller, faire and Learning
  by Stems
type: article
tags:
  - article
  - french
  - grammar
  - irregular-verbs
section: Tiếng Pháp
folder: Tiếng Pháp / Grammar / C - Động từ
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Tiếng Pháp/BV - 08 - Les verbes
  irréguliers au présent (EN).md
url: /en/blog/les-verbes-irreguliers-au-present-dong-tu-bat-quy-tac-o-thi-hien-tai/
topic: french
updated: '2026-12-11'
date: '2026-12-11'
status: draft
order: 8
lang: en
translationUrl: /blog/les-verbes-irreguliers-au-present-dong-tu-bat-quy-tac-o-thi-hien-tai/
translationTitle: >-
  Động từ bất quy tắc tiếng Pháp thì hiện tại: être, avoir, aller, faire và cách
  học theo gốc
description: >-
  French irregular verbs in the present: être, avoir, aller, faire, venir,
  savoir vs connaître, avoir idioms, IPA and Lexique frequency data.
isIndex: false
---
French irregular verbs in the present tense, such as *être, avoir, aller, faire, dire, savoir, voir, venir*, are a small group that covers a large share of everyday speech. Counting in the Lexique 3.83 lexical database, regular -er verbs make up 88.7% of all verbs but only 30.6% of verb uses in film subtitles, while the top 10 verbs, none of them -er verbs, account for 53.7%. Most of that "irregularity" still follows patterns: each verb has only one to three spoken stems, arranged in the same "boot" layout you already know from regular verbs. Only *être* and *aller* have stems that look nothing alike (suppletion); together with *avoir* and *faire*, they are the four verbs worth memorizing outright. This article is written for Vietnamese learners of French at the A1–A2 level who already know English. It covers IPA transcriptions, liaison, idioms with *avoir* and *faire*, how to choose between *savoir* and *connaître*, and ends with a 12-item self-check.

<div class="callout callout-note">
<p class="callout-title">Quick summary</p>

- The 10 most frequent French verbs are all irregular and account for roughly half of all verb uses.
- *Être, avoir, aller, faire*: learn them like vocabulary. All four have an *ils* form ending in *-ont*: *ont, sont, vont, font*.
- For every other verb, ask "how many spoken stems, and which side does *ils* go with?" *Voir, croire* have 2 stems; *venir, boire* have 3; *savoir, dire, lire, écrire* have 2.
- Only *êtes, faites, dites* (plus derivatives of *faire* and *redire*) do not end in *-ez* in the *vous* form.
- *Savoir* takes a clause or an infinitive; *connaître* takes people, places and things.

</div>

## 1. What irregular verbs are, and why so few do so much

French school grammar sorts verbs into three groups. Group 1 is the regular -er verbs like *parler*; group 2 is the -ir verbs with *-iss-* like *finir*; group 3 collects everything else. *Être* and *avoir* often stand apart because they are both ordinary verbs and auxiliaries. When textbooks talk about "irregular verbs," they usually mean group 3 plus *être* and *avoir*: verbs you cannot conjugate by taking the infinitive stem and adding one fixed set of endings. The article [on regular verbs](/en/blog/les-verbes-introduction-et-verbes-reguliers-au-present-dong-tu-gioi-thieu-va-chi/) introduced the three groups and the boot pattern; this one picks up with the verbs that fall outside the -er mold.

The paradox shows up in the very first sentences a learner says: *Je suis Lan. J'ai vingt ans. Je vais bien.* Three sentences, three verbs, all three irregular. That is no accident: the verbs people need most to introduce themselves, give their age, say how they feel, talk about work and getting around are also the most frequently used verbs, and they have the strangest forms.

The article runs in this order: frequency data first (section 2), the reasons behind it (section 3), a stem-based way of looking at conjugation (section 4), then the verbs group by group (sections 5–10), and finally common mistakes and a self-check (section 11).

## 2. Data box: which verbs are actually used most?

Lexique 3.83 is an open lexical database of French (New et al., 2004; Open Lexicon, n.d.). The `freqlemfilms2` column gives the frequency of each lemma (the dictionary form; *être*, for example, groups *suis, es, est, sommes, êtes, sont*…), measured in occurrences per million words in a film-subtitle corpus. Subtitle frequencies predict word recognition speed better than frequencies from books (New et al., 2007), and they are closer to spoken language.

How the count works: take every row tagged VER or AUX, take the frequency once for each lemma + part-of-speech pair, then add the VER and AUX values together (since *être* and *avoir* have both). That gives 6,400 verb lemmas. Automatic lemmatization has one big flaw here: the form *suis* is both *je suis* from *être* (I am) and *je suis* from *suivre* (I follow), and Lexique assigns *suivre* a *suis* row with a frequency of 1,819.44 out of a lemma total of 2,090.54. Left uncorrected, *suivre* ranks 12th. The code below subtracts that row; after the fix, *suivre* drops to 88th.

```python
import pandas as pd

def frequency(lex):
    """Frequency of each verb (occurrences per million words, film subtitles)."""
    vb = lex[lex.cgram.isin(["VER", "AUX"])]
    # take each lemma + part-of-speech pair once; être, avoir add VER and AUX
    tok = vb.groupby(["lemme", "cgram"]).freqlemfilms2.first().groupby("lemme").sum()
    # the "suis" row assigned to suivre is mostly "je suis" from être: subtract it
    wrong = vb[(vb.lemme == "suivre") & (vb.ortho == "suis")].freqfilms2.sum()
    if "suivre" in tok:
        tok["suivre"] -= wrong
    return tok.sort_values(ascending=False)

def share(tok, group):
    """% of verbs (types) and % of uses (tokens) for a group of lemmas."""
    return round(len(group) / len(tok) * 100, 1), round(float(tok[group].sum() / tok.sum() * 100), 1)

# Small sample data; for the real data use:
# lex = pd.read_csv("Lexique383.tsv", sep="\t", keep_default_na=False)
lex = pd.DataFrame({
    "ortho": ["est", "suis", "ai", "vais", "parle", "aime", "suis", "suit"],
    "lemme": ["être", "être", "avoir", "aller", "parler", "aimer", "suivre", "suivre"],
    "cgram": ["AUX", "VER", "AUX", "VER", "VER", "VER", "VER", "VER"],
    "freqlemfilms2": [30000.0, 10310.7, 32131.6, 9992.8, 1970.6, 1655.1, 2090.5, 2090.5],
    "freqfilms2": [0, 0, 0, 0, 0, 0, 1819.4, 120.0],
})
tok = frequency(lex)
print(tok.round(1))
er = [l for l in tok.index if l.endswith("er") and l != "aller"]
print("-er: % types, % tokens =", share(tok, er))
```

![The 20 highest-frequency verbs in Lexique 3.83 (freqlemfilms2 column, VER and AUX combined, with the "suis" row assigned to suivre removed)](/vault-assets/bv-08-les-verbes-irreguliers-au-present-1-en-74acbb25.webp)
*Figure 1. The 20 highest-frequency verbs in Lexique 3.83 (`freqlemfilms2` column, VER and AUX combined, with the "suis" row assigned to suivre removed).*

The top 10 verbs are *être, avoir, aller, faire, dire, pouvoir, vouloir, savoir, voir, devoir*; together they account for 53.7% of verb uses. Not one of them is an -er verb. The first -er verb is *parler*, in 12th place. The nineteen verbs this article covers (*être, avoir, aller, faire, venir, devenir, revenir, tenir, boire, croire, voir, savoir, connaître, dire, lire, écrire, conduire, décrire, inscrire*) account for 51.1%.

*Table 1. Number of verbs (types) and uses (tokens) by infinitive ending, Lexique 3.83, 6,400 lemmas.*

| Infinitive ending | Verbs | % types | % tokens |
|---|---|---|---|
| -er (excluding *aller*) | 5,677 | 88.7 | 30.6 |
| *aller* | 1 | 0.0 | 4.5 |
| -ir | 398 | 6.2 | 6.3 |
| -re (excluding *être*) | 254 | 4.0 | 14.8 |
| *être* | 1 | 0.0 | 18.1 |
| -oir (excluding *avoir*) | 41 | 0.6 | 11.4 |
| *avoir* | 1 | 0.0 | 14.4 |
| other (odd entries in the data) | 27 | 0.4 | 0.0 |

*Être* and *avoir* alone account for 32.5% of uses, more than all 5,677 -er verbs combined. These shares differ slightly from article 07 (89.1% of verbs and 30.3% of uses for the -er group) because the denominator here is all 6,400 lemmas, including the 27 odd entries, and the *suis* row has been subtracted. The -oir group has only 41 verbs yet takes 11.4%, thanks to *pouvoir, vouloir, savoir, voir, devoir*.

Keep three limitations in mind. Film subtitles lean toward conversation, so *être, avoir, aller* may rank higher here than they would in written text. Lemma frequency pools every tense and does not isolate the present. And automatic lemmatization has other small errors besides *suis*, so read the figures at the rounded level.

## 3. Why are frequent verbs irregular?

The link between frequency and irregularity has been measured. Lieberman et al. (2007) tracked 177 irregular verbs of Old English across 1,200 years: 145 were still irregular in Middle English, and only 98 remain irregular today. How fast a verb gets regularized depends on its frequency: the half-life scales with the square root of usage frequency, so a verb used 100 times less often regularizes 10 times faster. Wu et al. (2019) measured irregularity as how predictable a word form is, across 28 languages, and found that it correlates with frequency.

A common explanation, though still a hypothesis: forms used very often are stored whole in memory, so speakers never need to "compute" them by rule, and the rule never gets a chance to flatten them. With rarely used verbs, speakers are unsure of the old form and tend to fall back on the most common pattern. Bybee (1995) adds the other side: a pattern with many verbs (high type frequency) is the one that stays productive, meaning it pulls in new verbs. The -er pattern has thousands of verbs; the patterns of *boire* or *aller* have exactly one.

If you know English, this will feel familiar: *be, have, go, do, say, see, come, know* are irregular English verbs and also the most frequently used ones. All eight have a counterpart in Figure 1 (*être, avoir, aller, faire, dire, voir, venir, savoir*), although Figure 1 also includes many others, such as *pouvoir, vouloir, devoir*.

This is a tendency, not a law. *Résoudre* (to solve) is irregular yet ranks only 406th; *parler* ranks 12th and is perfectly regular. For learners, the upshot is a pleasant one: the verbs that are hardest to remember are also the ones you will run into most often, so the effort of memorizing them pays off quickly.

## 4. Two kinds of irregularity: multiple stems and suppletion

In article 07, -er verbs had a single spoken stem: *parle, parles, parle, parlent* all sound the same, and only *nous* and *vous* add a sound at the end. Those four identical slots form the shape of a boot (the boot pattern). Most irregular verbs still fit this way of looking at things; they just have more stems. There are two kinds.

**Kind 1: multiple stems that follow a pattern.** The verb has 2–3 spoken stems spread over three zones: the singular, *nous/vous*, and *ils*. Bonami and Boyé (2002, 2003) describe French verb inflection with a "stem space," in which stems depend on one another, so knowing a few stems lets you predict the whole table; in their view, French verbs do not need to be divided into separate inflection classes. Kilani-Schoch and Dressler (2004) also analyze French verb inflection in terms of compositionality (compositionnalité) and iconicity (iconicité), weighing what can be computed against what has to be memorized.

**Kind 2: suppletion.** The stems are completely different and cannot be related by any sound rule. Corbett (2007) defines suppletion from a "canonical" perspective, with the English example *go ~ went*. In French, *aller* has *vais/va/vont* (stem *v-*), *allons/allez* (stem *all-*) and *irai* in the future (stem *ir-*). *Être* has *suis, es/est, sommes, êtes, sont*: nearly a different stem in every slot.

*Table 2. Spoken stems of the verbs in this article (IPA, checked against the `phon` column of Lexique 3.83).*

| Verb | Singular stem | *nous/vous* stem | *ils* stem | Stems, pattern |
|---|---|---|---|---|
| *être* | /sɥi/, /ɛ/ | /sɔm/, /ɛt/ | /sɔ̃/ | suppletion |
| *avoir* | /e/, /a/ | /av/ | /ɔ̃/ | 3 stems, separate *ils* |
| *aller* | /vɛ/, /va/ | /al/ | /vɔ̃/ | suppletion, boot |
| *faire* | /fɛ/ | /fəz/, *vous* /fɛt/ | /fɔ̃/ | 3 stems + *faites* |
| *venir* (*tenir*, *devenir*, *revenir*) | /vjɛ̃/ | /vən/ | /vjɛn/ | 3 stems |
| *boire* | /bwa/ | /byv/ | /bwav/ | 3 stems |
| *croire* | /kʁwa/ | /kʁwaj/ | /kʁwa/ | 2 stems, boot |
| *voir* | /vwa/ | /vwaj/ | /vwa/ | 2 stems, boot |
| *savoir* | /sɛ/ | /sav/ | /sav/ | 2 stems |
| *connaître* | /kɔnɛ/ | /kɔnɛs/ | /kɔnɛs/ | 2 stems |
| *dire* | /di/ | /diz/, *vous* /dit/ | /diz/ | 2 stems + *dites* |
| *lire* | /li/ | /liz/ | /liz/ | 2 stems |
| *écrire* (*décrire*, *s'inscrire*) | /ekʁi/ | /ekʁiv/ | /ekʁiv/ | 2 stems |
| *conduire* | /kɔ̃dɥi/ | /kɔ̃dɥiz/ | /kɔ̃dɥiz/ | 2 stems |

The table shows three distribution patterns. With *croire, voir* (and *aller*), the *ils* slot goes with the singular: a true boot. With *savoir, connaître, dire, lire, écrire, conduire*, the *ils* slot goes with *nous/vous*: one stem for the singular, one for the plural. With *venir, boire*, *ils* has a stem of its own.

![Three distributions of spoken stems: venir and boire have three stems, voir has two in the boot pattern](/vault-assets/bv-08-les-verbes-irreguliers-au-present-2-en-ea6d985b.webp)
*Figure 2. Three distributions of spoken stems: venir and boire have three stems, voir has two in the boot pattern.*

```mermaid
flowchart TB
    A["New verb in the present tense"] --> B{"Is it être, avoir,<br/>aller, faire?"}
    B -->|Yes| C["Memorize the whole table"]
    B -->|No| D["Learn 2 forms: il ... and nous ..."]
    D --> E{"Does ils match the singular?"}
    E -->|Yes| F["Boot pattern:<br/>voir, croire"]
    E -->|No| G{"Does ils match nous?"}
    G -->|Yes| H["2 stems: savoir, dire,<br/>lire, écrire"]
    G -->|No| I["3 stems: venir, boire"]
```

## 5. The four core verbs: être, avoir, aller, faire

The four verbs at the top of Figure 1 are best learned like vocabulary: memorize all six slots, along with their pronunciation.

| Person | *être* | *avoir* | *aller* | *faire* |
|---|---|---|---|---|
| je | suis /sɥi/ | ai /e/ (j'ai) | vais /vɛ/ | fais /fɛ/ |
| tu | es /ɛ/ | as /a/ | vas /va/ | fais /fɛ/ |
| il/elle/on | est /ɛ/ | a /a/ | va /va/ | fait /fɛ/ |
| nous | sommes /sɔm/ | avons /avɔ̃/ | allons /alɔ̃/ | faisons /fəzɔ̃/ |
| vous | êtes /ɛt/ | avez /ave/ | allez /ale/ | faites /fɛt/ |
| ils/elles | sont /sɔ̃/ | ont /ɔ̃/ | vont /vɔ̃/ | font /fɔ̃/ |

**Être** expresses identity, profession, nationality and characteristics: *Je suis étudiante. Il est vietnamien.* To introduce someone or something, French uses *c'est* with a singular noun and *ce sont* with a plural one: *C'est mon frère. Ce sont mes parents.* *Être* is also the auxiliary for some verbs in the compound past (→ [passé composé](/en/blog/present-passe-recent-et-passe-compose-hien-tai-qua-khu-gan-va-passe-compose/)).

**Avoir** means "to have," and it is how you give your age: *Il a huit ans*, not *il est huit*. *Avoir* is the auxiliary for most verbs in the passé composé.

**Aller** means "to go," and it is the verb of greetings: *Ça va ? – Ça va bien.* *Aller* + infinitive forms the near future (→ [futur proche](/en/blog/le-futur-proche-et-le-futur-simple-tuong-lai-gan-va-tuong-lai-don/)).

**Faire** means "to do, to make": *Qu'est-ce que tu fais ?* The *ai* in *faisons* is pronounced /ə/, not /ɛ/.

### Liaison: ils‿ont or ils sont?

Liaison between a subject pronoun and its verb is mandatory (OQLF, n.d.-c). When the verb starts with a vowel, the silent *-s* of *nous, vous, ils, elles* is pronounced /z/ and linked to the verb: *nous‿avons* /nu.za.vɔ̃/, *vous‿allez* /vu.za.le/ (Côté, 2011). That *-s* belongs to the pronoun, not to *aller*. This is what separates *ils‿ont* /il.zɔ̃/ (they have) from *ils sont* /il.sɔ̃/ (they are): one has a voiced /z/, the other a voiceless /s/. When listening, this sound is the main cue that tells them apart.

<div class="callout callout-note">
<p class="callout-title">Four -ont forms</p>

In the *ils* form, all four core verbs end in *-ont*: *ils ont, ils sont, ils vont, ils font*. Every other verb has an *ils* form ending in a silent *-ent*.

</div>

<div class="callout callout-note">
<p class="callout-title">Three vous forms in -tes</p>

Almost every verb has a *vous* form ending in *-ez*. The exceptions are *vous êtes, vous faites, vous dites*. Derivatives of *faire* (*refaites, défaites, satisfaites*) and *redire* (*redites*) also take *-tes*, while *contredire, dédire, interdire, médire, prédire* take *-ez*: *vous contredisez, vous interdisez* (OQLF, n.d.-d). A scan of all 2,043 present-tense *vous* forms in Lexique 3.83 likewise finds *-tes* only in *êtes, dites* and the *faire* family.

</div>

## 6. Avoir and faire in idioms

Many states that English expresses with *to be*, and Vietnamese with an adjective, are expressed in French with *avoir* + a noun, without an article.

*Table 3. Idioms with avoir.*

| French | English | Vietnamese |
|---|---|---|
| avoir faim | to be hungry | đói |
| avoir soif | to be thirsty | khát |
| avoir chaud / froid | to be hot / cold | nóng / lạnh (as a feeling) |
| avoir sommeil | to be sleepy | buồn ngủ |
| avoir raison / tort | to be right / wrong | đúng / sai |
| avoir peur (de) | to be afraid (of) | sợ |
| avoir honte (de) | to be ashamed (of) | xấu hổ |
| avoir … ans | to be … years old | … tuổi |
| avoir besoin de | to need | cần |
| avoir envie de | to feel like | muốn, thèm |
| avoir mal à la tête | to have a headache | đau đầu |

*Avoir mal à* takes the definite article and a body part: *J'ai mal au dos, mal aux dents.*

**Il y a** means "there is / there are": *Il y a un café près d'ici.* In the negative, the article changes to *de/d'*: *Il n'y a pas de café* (→ [negation](/en/blog/la-negation-phu-dinh/), [articles](/en/blog/les-determinants-tu-han-dinh/)).

**Faire and the weather.** The question is *Quel temps fait-il ?* You answer with impersonal *il fait*: *Il fait beau* (it's nice out), *il fait chaud, il fait froid, il fait frais, il fait mauvais* (the weather's bad). Some weather has its own verb: *il pleut* (it's raining), *il neige* (it's snowing); some uses *il y a*: *il y a du vent, il y a des nuages*.

**Faire with sports and chores.** *Faire du ski, faire de la natation, faire du vélo*; *faire la vaisselle, faire le ménage, faire les courses*. For games and musical instruments, French uses *jouer à* (*jouer au football*) and *jouer de* (*jouer du piano*).

<div class="callout callout-warning">
<p class="callout-title">Il fait chaud or j'ai chaud?</p>

*Il fait chaud* is about the weather (it's hot out). *J'ai chaud* is about how a person feels (I feel hot). *Je suis chaud* does not mean "I feel hot"; to say your body feels hot or cold, use *avoir*.

</div>

## 7. Venir and its family

*Venir* has three spoken stems: *viens, viens, vient* /vjɛ̃/; *venons, venez* /vən/; *viennent* /vjɛn/. The singular stem has the nasal vowel /ɛ̃/; the *ils* stem is not nasal and has a clearly pronounced /n/. To be precise: the stem loses its nasal vowel in the plural, but the *-ons* ending of *venons* is still the nasal vowel /ɔ̃/.

Same pattern: *devenir, revenir, se souvenir*, and the *tenir* family: *tenir, obtenir, appartenir, contenir, retenir*. *Il devient médecin. Je reviens demain. Ils obtiennent leur diplôme.* Lexique 3.83 gives the same set of stems: *obtenons* /ɔptənɔ̃/, *obtiennent* /ɔptjɛn/.

*Venir de* + infinitive expresses something that has just happened (→ [passé récent](/en/blog/present-passe-recent-et-passe-compose-hien-tai-qua-khu-gan-va-passe-compose/)).

## 8. Boire, croire, voir

These three verbs share the same singular sound (/-wa/) and all change stem in *nous/vous*; where they differ is the *ils* slot. *Croire* and *voir* have two stems: *crois/croit/croient* /kʁwa/ and *croyons/croyez* /kʁwaj/; *vois/voit/voient* /vwa/ and *voyons/voyez* /vwaj/. The *ils* slot goes with the singular, a true boot. *Boire*, on the other hand, has three stems because *ils* carries its own: *bois/boit* /bwa/, *buvons/buvez* /byv/, *boivent* /bwav/.

Spelling tip: the *-y-* appears only in the *nous/vous* forms of *croire, voir*; *ils croient, ils voient* have no *-y-*.

## 9. Savoir or connaître?

| Person | *savoir* | *connaître* |
|---|---|---|
| je / tu | sais /sɛ/ | connais /kɔnɛ/ |
| il | sait /sɛ/ | connaît /kɔnɛ/ |
| nous | savons /savɔ̃/ | connaissons /kɔnɛsɔ̃/ |
| vous | savez /save/ | connaissez /kɔnɛse/ |
| ils | savent /sav/ | connaissent /kɔnɛs/ |

Both have two stems. According to the OQLF (n.d.-a), the two verbs share the meaning "to know," and the boundary is often blurry. *Connaître* means being aware that something exists, recognizing it, being familiar with it; *savoir* means understanding something in depth, knowledge gained through learning.

*Table 4. Choosing savoir or connaître by what follows.*

| Followed by | Verb | Example |
|---|---|---|
| a *que* clause | savoir | *Je sais qu'il est malade.* |
| a question word (*où, quand, si, comment*) | savoir | *Tu sais où elle habite ?* |
| an infinitive (know how to) | savoir | *Elle sait nager.* |
| a person | connaître | *Je connais Paul.* |
| a place | connaître | *Vous connaissez Lyon ?* |
| a thing, work or field | connaître | *Je connais ce film.* |

A paired example: *Je connais la règle de grammaire* (I know the rule exists), *je sais faire l'exercice* (I can do the exercise). *Savoir* + noun does exist, when it means knowing something by heart: the OQLF gives the example *savoir sa table de multiplication par cœur*, and contrasts *ces enfants connaissent la fable* (they know the story) with *ces enfants savent la fable* (they can recite it).

**Connaît or connait?** Both are correct. The Académie française dictionary lists *connaître* as written "connaître or connaitre" under the 1990 spelling reform (Académie française, n.d.-a). The reform allows the circumflex on *i* and *u* to be dropped, except in verb endings, in a few words like *dû, mûr, sûr, jeûne*, and in forms of *croître* that could be confused with *croire*, such as *croît* (Académie française, n.d.-b). In traditional spelling, the circumflex in *connaître* is kept only when the *i* comes before a *t*: *il connaît* but *je connais* (OQLF, n.d.-b). For more on the circumflex, see [the article on accents and pronunciation](/en/blog/alphabet-accents-et-prononciation-bang-chu-cai-dau-va-phat-am/).

## 10. Dire, lire, écrire, conduire

In the singular, these four verbs behave alike: endings *-s, -s, -t*, with a stem that sounds like the infinitive minus *-re*: *dis, lis, écris, conduis*. In the plural, each verb reveals a stem consonant: *dire, lire, conduire* take /z/ (*disons, lisons, conduisons*), while *écrire* takes /v/ (*écrivons, écrivent*). So there is no single "-sons" ending for the whole group.

*Vous dites* is the exception (section 5); *vous lisez, vous écrivez, vous conduisez* follow the *-ez* rule.

*Conduire* stands for the *-uire* verbs: *traduire, construire, détruire, cuire*. *Vous traduisez. Ils construisent une maison.* *Décrire* and *s'inscrire* conjugate like *écrire*: *nous décrivons, ils s'inscrivent*.

*Dire* means "to say (something)," *parler* means "to talk, to speak (a language)." Two handy sentences: *Comment dit-on « merci » en vietnamien ?* and *Qu'est-ce que ça veut dire ?* (→ [questions](/en/blog/l-interrogation-cau-hoi/)).

## 11. Where learners go wrong, and a self-check

Psycholinguistic research offers a somewhat surprising result. Meunier and Marslen-Wilson (2004) found that in French, a conjugated form helps listeners recognize the infinitive faster (priming) for all four verb types, from regular verbs to *vont/aller*; this differs from English, where irregular verbs do not produce that kind of priming. Estivalet and Meunier (2020) did find a difference between the two types in a lexical decision task, but explained it through a single mechanism that splits stem from ending. So the brain does not necessarily process French irregular verbs along a separate route. Children acquiring French distinguish regular, subregular and irregular patterns, although that data concerns past participles and adjectives (Royle et al., 2012).

For adult learners, Prévost and White (2000) showed that learners sometimes use uninflected forms even when they have underlying knowledge of tense and agreement. Bartning and Schlyter (2004) describe six developmental stages in the grammar of L2 French among Swedish speakers.

The common mistakes below are predictions based on how the verbs are built; there is no dedicated study of Vietnamese learners yet:
- *vous disez, vous faisez*: applying *-ez* to the three *-tes* verbs. Fix: memorize the trio *êtes, faites, dites* on its own.
- mishearing *ils sont* and *ils ont*. Fix: practice hearing the linking /z/ (have) versus /s/ (are).
- *je sais Paris* instead of *je connais Paris*. Places and people always take *connaître*.
- *je suis froid* (translated from *I am cold*) instead of *j'ai froid*. Bodily sensations take *avoir*.
- *nous boivons* instead of *nous buvons*: borrowing the *ils* stem for *nous*. *Ils croyent* instead of *ils croient*: putting *-y-* into the *ils* slot.

**Self-check.** Conjugate the verb in parentheses.

1. Nous (être) ___ à Hanoï.
2. Vous (faire) ___ du sport ?
3. Ils (avoir) ___ deux enfants.
4. Elles (aller) ___ au cinéma.
5. Tu (savoir) ___ nager ?
6. Je (connaître) ___ bien ce quartier.
7. Nous (boire) ___ du thé.
8. Ils (voir) ___ la mer.
9. Vous (dire) ___ la vérité.
10. Elle (venir) ___ de Huế.
11. Nous (écrire) ___ une lettre.
12. Il (faire) ___ froid ; j'(avoir) ___ froid.

<details class="callout callout-example">
<summary>Answers</summary>

1. sommes · 2. faites · 3. ont · 4. vont · 5. sais · 6. connais · 7. buvons · 8. voient · 9. dites · 10. vient · 11. écrivons · 12. fait ; ai

</details>

## Conclusion

French irregular verbs are few in number but make up about half of all verb uses. A sensible way to learn them: memorize *être, avoir, aller, faire* like vocabulary; for every other verb, learn the *il* and *nous* forms, then ask which side the *ils* slot goes with. The idioms with *avoir* and *faire* help the meanings stick. The next article covers *pouvoir, vouloir, devoir*, three more verbs from the top 10 (→ [article 09](/en/blog/verbes-pronominaux-modaux-impersonnels-et-infinitif-dong-tu-phan-than-khuyet-thi/)).

## Frequently asked questions

**How many irregular verbs does French have?** It depends on how you count. Using the grouping from article 07 (6,373 verbs in Lexique 3.83, not counting the 27 odd entries), group 3 has 502 verbs, or 7.9%, and most of them are rare. The 20 or so verbs in Figure 1 are enough for most conversation.

**Vous faites or vous faisez?** *Vous faites*. *Faisez* does not exist; likewise it is *vous dites*, never *disez*.

**Il connaît or il connait?** Both are correct: *connaît* follows traditional spelling, *connait* follows the 1990 reform.

## References

Académie française. (n.d.-a). Connaître. In *Dictionnaire de l'Académie française* (9e éd.). https://www.dictionnaire-academie.fr/article/A9C3636

Académie française. (n.d.-b). *Les rectifications de l'orthographe*. Dictionnaire de l'Académie française. https://www.dictionnaire-academie.fr/annexes/rectifications-orthographe.html

Bartning, I., & Schlyter, S. (2004). Itinéraires acquisitionnels et stades de développement en français L2. *Journal of French Language Studies, 14*(3), 281–299. https://doi.org/10.1017/S0959269504001802

Bonami, O., & Boyé, G. (2002). Suppletion and dependency in inflectional morphology. *Proceedings of the 8th International Conference on Head-Driven Phrase Structure Grammar*, 51–70. https://doi.org/10.21248/hpsg.2001.4

Bonami, O., & Boyé, G. (2003). Supplétion et classes flexionnelles. *Langages, 37*(152), 102–126. https://doi.org/10.3406/lgge.2003.2441

Bybee, J. (1995). Regular morphology and the lexicon. *Language and Cognitive Processes, 10*(5), 425–455. https://doi.org/10.1080/01690969508407111

Corbett, G. G. (2007). Canonical typology, suppletion, and possible words. *Language, 83*(1), 8–42. https://doi.org/10.1353/lan.2007.0006

Côté, M.-H. (2011). French liaison. In M. van Oostendorp, C. J. Ewen, E. Hume, & K. Rice (Eds.), *The Blackwell companion to phonology*. Wiley-Blackwell. https://doi.org/10.1002/9781444335262.wbctp0112

Estivalet, G. L., & Meunier, F. (2020). Morphological operations in French verbal inflection: Automatic, atomic, and obligatory. *Lingua, 240*, 102839. https://doi.org/10.1016/j.lingua.2020.102839

Kilani-Schoch, M., & Dressler, W. U. (2004). Compositionnalité et iconicité dans la flexion du verbe français : Une approche de morphologie naturelle. *Verbum, 26*(4), 421–437. https://doi.org/10.3406/verbu.2004.1791

Lieberman, E., Michel, J.-B., Jackson, J., Tang, T., & Nowak, M. A. (2007). Quantifying the evolutionary dynamics of language. *Nature, 449*(7163), 713–716. https://doi.org/10.1038/nature06137

Meunier, F., & Marslen-Wilson, W. (2004). Regularity and irregularity in French verbal inflection. *Language and Cognitive Processes, 19*(4), 561–580. https://doi.org/10.1080/01690960344000279

New, B., Brysbaert, M., Véronis, J., & Pallier, C. (2007). The use of film subtitles to estimate word frequencies. *Applied Psycholinguistics, 28*(4), 661–677. https://doi.org/10.1017/S014271640707035X

New, B., Pallier, C., Brysbaert, M., & Ferrand, L. (2004). Lexique 2: A new French lexical database. *Behavior Research Methods, Instruments, & Computers, 36*(3), 516–524. https://doi.org/10.3758/BF03195598

Office québécois de la langue française. (n.d.-a). *Différence entre savoir et connaître*. Vitrine linguistique. https://vitrinelinguistique.oqlf.gouv.qc.ca/22416/le-vocabulaire/nuances-semantiques/difference-entre-savoir-et-connaitre

Office québécois de la langue française. (n.d.-b). *L'accent circonflexe dans les formes verbales*. Vitrine linguistique. https://vitrinelinguistique.oqlf.gouv.qc.ca/23701/lorthographe/accents-trema-et-cedille/accent-circonflexe/laccent-circonflexe-dans-les-formes-verbales

Office québécois de la langue française. (n.d.-c). *Prononciation : contextes où la liaison est obligatoire*. Vitrine linguistique. https://vitrinelinguistique.oqlf.gouv.qc.ca/index.php?id=23549

Office québécois de la langue française. (n.d.-d). *Terminaison des verbes réguliers et irréguliers au présent de l'indicatif*. Vitrine linguistique. https://vitrinelinguistique.oqlf.gouv.qc.ca/24213/la-grammaire/le-verbe/conjugaison/terminaison-des-verbes-des-2e-et-3e-groupes-au-present-de-lindicatif

Open Lexicon. (n.d.). *Lexique 3.83* [Data set]. http://www.lexique.org/databases/Lexique383/

Prévost, P., & White, L. (2000). Missing surface inflection or impairment in second language acquisition? Evidence from tense and agreement. *Second Language Research, 16*(2), 103–133. https://doi.org/10.1191/026765800677556046

Royle, P., Beritognolo, G., & Bergeron, E. (2012). Regularity, sub-regularity and irregularity in French acquisition. In T. Stolz, H. Otsuka, A. Urdze, & J. van der Auwera (Eds.), *Irregularity in morphology (and beyond)* (pp. 227–250). Akademie Verlag. https://doi.org/10.1524/9783050059587.227

Wu, S., Cotterell, R., & O'Donnell, T. (2019). Morphological irregularity correlates with frequency. In *Proceedings of the 57th Annual Meeting of the Association for Computational Linguistics* (pp. 5117–5126). Association for Computational Linguistics. https://doi.org/10.18653/v1/P19-1505
