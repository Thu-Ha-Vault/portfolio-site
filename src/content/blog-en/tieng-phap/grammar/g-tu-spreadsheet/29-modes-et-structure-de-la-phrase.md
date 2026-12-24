---
title: 'French Word Order and Emphasis: c''est… qui/que, Dislocation, and Inversion'
type: article
tags:
  - article
  - french
  - grammar
  - syntax
section: Tiếng Pháp
folder: Tiếng Pháp / Grammar / G - Từ spreadsheet
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Tiếng Pháp/BV - 29 - Modes et structure de
  la phrase (EN).md
url: /en/blog/modes-et-structure-de-la-phrase-thuc-va-cau-truc-cau/
topic: french
updated: '2026-12-24'
date: '2026-12-24'
status: draft
order: 29
lang: en
translationUrl: /blog/modes-et-structure-de-la-phrase-thuc-va-cau-truc-cau/
translationTitle: >-
  Trật tự từ và cách nhấn mạnh trong câu tiếng Pháp: c'est… qui/que, câu tách,
  đảo ngữ
description: >-
  French word order and emphasis: c'est… qui/que, ce qui… c'est, Moi, je…
  dislocation, inversion after peut-être, with corpus counts and exercises.
isIndex: false
---
In a French declarative sentence, the subject comes **before the verb**, not necessarily at the start of the sentence. The neutral order is subject – verb – direct object (COD) – indirect object (COI), while object pronouns sit in front of the verb in a fixed order. To put weight on one element, French has the cleft *c'est… qui/que*, the pseudo-cleft *ce qui/ce que…, c'est*, dislocation with a resumptive pronoun (*Moi, je…*, *Ce film, je l'ai vu*), and subject–verb inversion after *peut-être, sans doute, aussi, à peine* at the head of the sentence. Across three syntactically annotated corpora from the Universal Dependencies project, dislocation appears 69.7 times per 10,000 tokens in speech but only 1.9 times in writing. Noun subjects make up just 7.7% of subjects in speech, against 57.6% in writing. The article is written from the point of view of Vietnamese speakers learning French at A2–B2, especially those preparing for DELF B1–B2. It covers the rules as given by the Office québécois de la langue française (OQLF), the corpus counts, one rewritten paragraph, and 8 self-check questions.

<div class="callout callout-note">
<p class="callout-title">Quick summary</p>

- The subject goes before the verb; an adverbial at the start (*Hier, Léa a…*) is perfectly fine.
- Two objects: COD before COI by default, and the longer element is pushed to the end.
- Writing emphasizes with clefts, pseudo-clefts, and inversion; speech mostly with dislocation.
- Stressed pronouns of every person can open a sentence: *Moi, je…*, *Lui, il…*.

</div>

## 1. Declarative sentences: the subject precedes the verb, but need not come first

A neutral declarative sentence runs subject – verb – object: *Léa a prêté son vélo à son frère* (Léa lent her bike to her brother). The subject's position is defined **relative to the verb**, not relative to the start of the sentence. An adverbial, a prepositional phrase, or a whole subordinate clause can come before it: *Hier soir, Léa a prêté son vélo à son frère*; *Quand il pleut, nous restons à la maison.*

### When does the subject follow the verb?

There are four familiar cases of inversion:

1. Inverted questions: *Viendras-tu demain ?* (see the article on [questions](/en/blog/l-interrogation-cau-hoi/)).
2. After certain adverbs at the head of the sentence, such as *peut-être, sans doute, aussi, à peine* (section 7).
3. In a clause after *que* (for example after a cleft), a noun subject **can** follow the verb in writing: *C'est en bleu que sera peinte ma chambre* (an example from the Office québécois de la langue française [OQLF], 2018a); *…que ma chambre sera peinte* is also correct.
4. Reporting clauses inserted in quoted speech: *« Je reviens », dit-il.*

Leaving questions aside, post-verbal subjects account for only 2.3% of subjects in the written GSD corpus (519/22,393) and 1.1% in the spoken corpus (79/7,168); the counting method is in section 9.

### Speech hardly uses noun subjects

| Corpus | Total subjects | Nouns, proper nouns | Pronouns |
|---|---|---|---|
| Written (GSD) | 22,797 | 13,130 (57.6%) | 9,318 (40.9%) |
| Spoken (Rhapsodie + ParisStories) | 7,567 | 579 (7.7%) | 6,969 (92.1%) |

*Table 1. Subjects in three French UD treebanks (counted December 24, 2026).*

![Share of noun and pronoun subjects in written and spoken French](/vault-assets/bv-29-modes-et-structure-de-la-phrase-1-en-4170b9a4.webp)
*Figure 1. Share of noun and pronoun subjects in written and spoken French.*

A sentence with a full noun subject belongs mainly to writing. In speech, French speakers tend to move the noun outside the clause and pick it up again with a pronoun: *Léa, elle a prêté son vélo à son frère.* According to the abstract of Knutson (2012), the basic S–V–O order has been shown to be very rare in French conversation. The alternative structure, dislocation, is discussed in section 6.

Vietnamese also follows subject – verb – object order. For Vietnamese learners, then, the hard part is probably inversion and dislocation rather than the neutral sentence (this is a guess based on comparing the two structures, not something research has tested).

## 2. Two objects after the verb: short first, long last

A direct object (complément d'objet direct, COD) attaches straight to the verb: *Léa achète **un vélo***. In *Je mange **du** pain*, *du* is a partitive article, not a preposition, so *du pain* is still a COD (see the article on [determiners](/en/blog/les-determinants-tu-han-dinh/)). An indirect object (complément d'objet indirect, COI) is usually a prepositional phrase, and according to the OQLF it can take many different prepositions, not just *à* and *de*: *Je téléphone **à** ma mère*, *Toutes les responsabilités reposeront **sur** tes épaules* (OQLF, n.d.-c).

When both objects are noun phrases, the default order is COD before COI. When the COD is long, especially when it contains a relative clause, the COI often moves up front:

- *Léa a prêté **à son frère** le vélo qu'elle avait acheté à Lyon l'été dernier.*
- *Léa a prêté son vélo **à un voisin qu'elle connaît à peine**.* (the COI is long, so it goes last)

The sentence-completion experiment by Faghiri and Thuilier (2018) shows that the order of post-verbal complements depends on "weight," meaning length and syntactic complexity, with complexity having the stronger effect. Whether the referent is given or new also matters, but much less. According to the abstract of Thuilier (2012), the verb itself and its semantic class affect this order as well. Counts from the GSD corpus line up with those findings:

| COD and *à*-COI both nouns, after the verb | Pairs | COI first |
|---|---|---|
| All | 389 | 86 (22.1%) |
| COD longer than COI (words) | 154 | 79 (51.3%) |
| Same length | 75 | 4 (5.3%) |
| COI longer than COD | 160 | 3 (1.9%) |
| COD contains a relative clause | 9 | 8 |

*Table 2. COD–COI order in UD French-GSD. The spoken corpora have only 28 pairs (27 with COD first), because objects in speech are usually pronouns.*

A longer COI almost never comes first (1.9%). A longer COD splits the two orders roughly evenly. The working rule: **COD before COI by default; if the COD is long or contains a clause, move the COI forward so the heavy part ends the sentence.**

## 3. Object pronouns: five slots before the verb

When an object is a pronoun, it goes **before** the conjugated verb (or before the infinitive it depends on), in this order:

| Slot 1 | Slot 2 | Slot 3 | Slot 4 | Slot 5 | |
|---|---|---|---|---|---|
| me, te, se, nous, vous | le, la, les | lui, leur | y | en | + verb |

Examples: *Il **me le** donne*, *Je **vous en** parle*, *Il **y en** a*. According to Boularès and Frérot (1997), in compound tenses the pronoun goes before the **auxiliary** (*Elle le lui a prêté*), and in a negative sentence it sits between *ne* and the verb (*Elle ne le lui a pas prêté*). With an infinitive: *Je vais le lui prêter.* The affirmative imperative is the exception, with pronouns after the verb (*Prête-le-lui !*); see the article on the [imperative](/en/blog/l-imperatif-thuc-menh-lenh/). Some combinations are ruled out, such as *me* with *lui*; details are in the article on [personal pronouns, y and en](/en/blog/les-pronoms-personnels-y-et-en-dai-tu-nhan-xung-y-va-en/).

## 4. The cleft *c'est… qui / c'est… que*: emphasizing almost any element

A cleft sentence (phrase clivée) expresses the content of one clause with a two-clause syntax: the *c'est X* part places the focus, the new or contrasted information, on X; the *qui/que…* part carries the rest (Lambrecht, 1994, 2001). *Léa a prêté son vélo* is neutral; *C'est Léa qui a prêté son vélo* means "it was Léa, nobody else."

### *Qui* for the subject, *que* for every complement

According to the OQLF (2018a), use *c'est… qui* when the emphasized element is the subject and *c'est… que* when it is a complement of any kind: object, time, place, manner. If the complement has a preposition, the preposition moves up with it: the OQLF writes *C'est de ce film que je te parle depuis longtemps*, not *c'est ce film que je te parle*. No comma goes before *qui* or *que*.

| Element | Structure | Example |
|---|---|---|
| Subject | *c'est… qui* | *C'est Léa qui a prêté son vélo.* |
| Pronoun subject | *c'est* + *moi, toi, lui…* + *qui* | *C'est nous qui avons organisé la fête.* |
| COD | *c'est… que* | *C'est son vélo que Léa a prêté.* |
| COI | *c'est* + preposition… *que* | *C'est à son frère que Léa a prêté son vélo.* |
| Time, place | *c'est… que* | *C'est demain que nous partons. C'est à Lyon qu'elle l'a acheté.* |
| Cause | *c'est… que* | *C'est pour cette raison que j'ai refusé.* |
| Plural noun | *ce sont… qui/que* | *Ce sont mes parents qui m'ont appris à nager.* |

*Table 3. Clefts by the function of the emphasized element (examples written for this article, rules from the OQLF, 2018a, n.d.-b).*

The verb after *qui* agrees with the emphasized element: the OQLF (2018a) writes *C'est moi qui retournerai à l'université*, not *qui retournera*. Likewise, *C'est toi qui **as** raison*, *C'est nous qui **avons** gagné*.

### *C'est* or *ce sont*?

According to the OQLF (n.d.-b): before a plural noun, *ce sont* is preferred, while *c'est* is accepted but more informal and best avoided in formal writing; before *eux, elles*, the plural is preferred, though the singular is common; before *nous, vous*, the singular is required (*C'est nous…*); and in *c'est… que*, when the element after *c'est* has a preposition, *ce sont* is not used (*C'est de ces décisions qu'il sera question*). A safe rule for writing: *ce sont* for a plural noun or *eux, elles* without a preposition, *c'est* everywhere else.

With verbs that take *de*, you can say either *C'est de ce projet que je voudrais parler* or *C'est ce projet dont je voudrais parler*. The first follows the "preposition moves up" rule the OQLF illustrates, so use it when in doubt.

### How common are clefts?

![Clefts and dislocations per 10,000 tokens: written (UD French-GSD) vs](/vault-assets/bv-29-modes-et-structure-de-la-phrase-2-en-bd4c4ae9.webp)
*Figure 2. Clefts and dislocations per 10,000 tokens: written (UD French-GSD) vs. spoken (UD French-Rhapsodie and ParisStories). Part of the gap may come from differences in annotation between treebanks (section 9).*

The written corpus has 212 clefts (5.3 per 10,000 tokens) and the spoken corpus 118 (13.6), a frequency about 2.6 times higher. Dufter (2008) discusses the claim that *c'est*-clefts are more frequent in modern French than in other Romance languages and in earlier stages of French.

| Focus | Written | Spoken |
|---|---|---|
| Noun | 91 | 30 |
| Prepositional phrase | 64 | 29 |
| Adverb | 27 | 3 |
| Pronoun | 20 | 50 |
| Other | 10 | 6 |

*Table 4. Type of focus in clefts (classified automatically from syntactic labels, not hand-checked; includes fixed phrases such as* c'est alors que, c'est pour ça que*).*

In writing, prepositional phrases and adverbs account for 91 of 212 clefts (42.9%), for example *C'est sur sa liste qu'il sera réélu en 2005*. Many are linking phrases such as *c'est alors que* and *c'est ainsi que*, which you can learn as ready-made connectors. In speech, the focus is typically a pronoun (*c'est moi qui…*) or the phrase *c'est pour ça que*.

### What clefts mean, and what learners do with them

According to the abstract of Destruel et al. (2019), earlier research focused mainly on the exhaustive meaning of clefts (nobody but X); their experiments on French *c'est*-clefts and English *it*-clefts show that clefts sound more natural when they push back against what the listener currently believes: *Non, c'est Léa qui a prêté son vélo* (not Paul, as you think).

Learners can acquire this structure. Donaldson (2012) compared 10 near-native English-speaking learners with native speakers and found that they used *c'est*-clefts and *avoir*-clefts (*J'ai un ami qui…*) in similar ways. The second type, along with *il y a… qui*, introduces a new person into the conversation: *Il y a quelqu'un qui t'attend en bas* sounds more natural than *Quelqu'un t'attend en bas* when the listener does not yet know who it is.

## 5. The pseudo-cleft *ce qui / ce que / ce dont / ce à quoi…, c'est*

A pseudo-cleft (phrase pseudo-clivée) puts the known part first, in the form *ce qui / ce que…*, and saves the important part for the end, after *c'est*. The OQLF (2018a) lists the forms *ce que… c'est*, *ce qui… c'est*, *ce dont… c'est*, and *ce à quoi… c'est*. The verb decides which one you need:

| Verb | Form | Example |
|---|---|---|
| Element is the subject (*X m'inquiète*) | *ce qui…, c'est* | *Ce qui m'inquiète, c'est la pollution.* |
| Takes a COD (*proposer qqch*) | *ce que…, c'est* | *Ce que je propose, c'est un réseau de pistes cyclables.* |
| Takes *de* (*avoir besoin de*) | *ce dont…, c'est* | *Ce dont la ville a besoin, c'est de transports fiables.* |
| Takes *à* (*penser à*) | *ce à quoi…, c'est* | *Ce à quoi je pense, c'est l'avenir de nos enfants.* |

*Table 5. Pseudo-clefts by verb construction (examples written for this article).*

Boularès and Frérot (1997) also teach *ce à quoi* in their chapter on relative pronouns (see the article on [relative pronouns](/en/blog/pronoms-indefinis-demonstratifs-possessifs-et-relatifs-dai-tu-bat-dinh-chi-dinh/)). In an argumentative essay, a pseudo-cleft works well to open a paragraph (*Ce qui me semble essentiel, c'est…*) or to conclude (*Ce que je retiens de ce débat, c'est que…*). Once or twice per essay is enough; use it in every paragraph and the examiner will see a formula. More set phrases are in the article on phrases for written expression.

## 6. Dislocation and stressed pronouns: *Moi, je…*, *Lui, il…*

Dislocation (dislocation, or détachement avec reprise pronominale) moves an element to the start or end of the sentence, sets it off with a comma, and picks it up again with a pronoun. The OQLF (2018b) describes two positions: detached at the start and resumed by a pronoun before the verb, or announced by a pronoun with the element placed at the end; the comma is always required. The structure works for subjects (*Ces montagnes, elles paraissaient imposantes*), CODs (*La guitariste, je la connais très bien*), COIs (*Cet incident, elle hésite à en discuter*), and at the end of the sentence (*Elle l'adore, cette ville*). Unlike a cleft, which marks focus, dislocation usually sets up the **topic**, what the sentence is about: *Le vélo, je l'utilise tous les jours* means "as for the bike, I use it every day."

### Where do stressed pronouns go?

Stressed pronouns (*moi, toi, lui, elle, nous, vous, eux, elles*) of **every person** can open a sentence, before the subject pronoun: *Moi, je préfère le train*, *Toi, tu restes ici*, *Lui, il habite à Lyon* (the article on [pronouns and determiners](/en/blog/parties-du-discours-pronoms-et-determinants-tu-loai-dai-tu-va-tu-han-dinh/) has the example *Lui, il est très gentil*). When the subject is a noun, the stressed pronoun often comes right after the noun to mark a contrast: *Mes voisins, eux, prennent la voiture*. It can also go at the end: *Je ne sais pas, moi.*

| Dislocated stressed pronoun | Sentence start | Sentence end |
|---|---|---|
| 1st person (*moi, nous*) | 127 | 10 |
| 2nd person (*toi, vous*) | 5 | 3 |
| 3rd person (*lui, elle, eux, elles*) | 20 | 3 |

*Table 6. Position of stressed pronouns labeled as dislocated in the spoken corpora. The 2nd- and 3rd-person counts are small and only illustrative.*

Reading each of the 20 third-person cases at the start, at least 9 follow the pattern stressed pronoun + subject pronoun, such as *mais lui, il était vraiment très gentil* or *moi je voulais du couscous et lui il voulait des frites*. Most of the rest have the pronoun right after a noun (*le Gâtinais, lui, c'est…*), a pronoun standing for an object (*elle, euh, je l'ai rencontrée*), or an unfinished utterance with no verb (*ouais, lui, non*). In other words, the third person works just like the first and second.

### Dislocation belongs to speech

The spoken corpus has 606 dislocations (69.7 per 10,000 tokens); the written corpus has only 75 (1.9), as Figure 2 shows. In speech, 87.5% of dislocations are left dislocations (530/606). De Cat (2007) argues that in spoken French topics must be dislocated, and treats dislocation as a hallmark of spoken French. This also explains Table 1: in speech, nouns rarely serve as subjects because they have already been moved to the front.

Learners can acquire dislocation too. Donaldson (2011a) analyzed 8.5 hours of conversation between 10 near-native learners and native speakers and found that the learners' use of left dislocation to set up topics converged with native use; a study of right dislocation found similar results (Donaldson, 2011b). Knutson (2012), according to the abstract, sorts cleft and dislocated structures in conversation into eight functional groups, most of them not explained in textbooks, and recommends teaching them at every level.

In the DELF or TCF speaking test, dislocation makes an answer sound more natural: *Le télétravail, moi, je trouve que c'est une bonne idée.* In writing, be more sparing: the OQLF (2018b) classes a sentence like *Ça l'enthousiasme beaucoup, cette fête* as informal. Clefts and pseudo-clefts are the safer choice for an argumentative essay.

## 7. Adverb position and inversion after *peut-être, sans doute, aussi, à peine*

Where an adverb goes depends on what it modifies: before an adjective (*très grand*), after the verb in simple tenses (*Il parle bien*), between the auxiliary and the participle in compound tenses (*Il a bien parlé*); sentence adverbs are more mobile (Boularès & Frérot, 1997). Details are in the article on [adverbs](/en/blog/les-adverbes-trang-tu/).

When *peut-être* opens a sentence, the OQLF (n.d.-d) describes three options:

- Pronoun subject: inversion, *Peut-être pourras-tu un jour lui pardonner.* This inversion is typical of writing and does not always happen in speech.
- Noun subject: complex inversion, where the noun stays in place and a pronoun is added after the verb, *Peut-être Martin est-il allé voir sa cousine.*
- With *peut-être que*: no inversion, *Peut-être que Bertrand acceptera de t'accompagner.*

Many other sentence-initial adverbs also trigger inversion, among them *ainsi, aussi, à peine, au moins, du moins, encore, en vain, tout au plus, sans doute* (*Sans doute faudra-t-il attendre*). *Aussi* triggers inversion only when it opens a clause with the meaning "therefore" (c'est pourquoi): *Il y a une tempête ; aussi la réunion a-t-elle été annulée*, with no comma after *aussi* (OQLF, 2024). In the sense of "also," *aussi* comes after the verb and has nothing to do with inversion.

Here the line between writing and speech is very clear. GSD has 11 sentences starting with one of the four adverbs *peut-être, sans doute, aussi, à peine*; read one by one, 7 of them have inversion (*À peine avait-il distribué les armes…*, *Aussi est-il recommandé de…*, and complex inversion in *Peut-être Hendrix aurait-il remplacé…*). The spoken corpus has 6 such sentences: none inverts, and 3 use *peut-être que*.

| Phrasing | Register | Corpus |
|---|---|---|
| *Il viendra peut-être.* | Neutral | — |
| *Peut-être qu'il viendra.* | Common in speech | Spoken: 3/6 sentences use *peut-être que* |
| *Peut-être viendra-t-il.* | Written, formal | Written: 7/11 sentences invert |

*Table 7. Three ways to say the same thing with* peut-être *(corpus: sentences starting with the four adverbs above).*

A common mistake is mixing the two structures: *Peut-être qu'il viendra-t-il* is wrong. Either use *que* and keep normal order, or drop *que* and invert.

## 8. Negation and mood

*Ne… pas* wraps around the conjugated verb (*Elle ne prête pas son vélo*); in compound tenses, it wraps around the auxiliary (*Elle n'a pas prêté son vélo*). *Ne* becomes *n'* before a vowel and a silent *h*, including before *y*: *Il n'y a pas de bus.* After *ne… pas* or *ne… plus*, indefinite and partitive articles before a direct object usually reduce to *de* (OQLF, n.d.-e): *Je bois du café* → *Je ne bois pas de café*. They keep their full form when a contrast follows (*Nicole ne boira pas du vin ce soir, mais de la bière*) or when the noun is an attribute after *être*. *Aucun* is normally singular; the forms *aucuns, aucunes* are used only with nouns that are always plural, such as *frais, fiançailles* (*Aucuns frais ne seront remboursés*) (OQLF, n.d.-a). Other forms of negation are covered in the article on [negation](/en/blog/la-negation-phu-dinh/).

Tense (temps) tells you when; mood (mode) tells you how the speaker views the event. Books count moods differently: the OQLF terminology entry (2025) counts five moods (*indicatif, subjonctif, impératif, infinitif, participe*) and notes that most recent books treat the *conditionnel* as a tense of the *indicatif*. See also [moods and the timeline](/en/blog/les-modes-et-la-ligne-du-temps-cac-thuc-va-truc-thoi-gian/) and [tense, aspect, mood, and voice](/en/blog/temps-aspect-mode-et-voix-thi-the-thuc-va-dang/).

## 9. How the numbers in this article were counted

The figures come from three French treebanks in Universal Dependencies (UD), a shared syntactic annotation standard used for many languages (de Marneffe et al., 2021): **UD French-GSD**, written web text (news, Wikipedia, blogs, reviews), 16,342 sentences, 400,203 tokens (Universal Dependencies, 2026a); **UD French-Rhapsodie** (Lacheret-Dujour et al., 2019; Universal Dependencies, 2026c) and **UD French-ParisStories** (Universal Dependencies, 2026b), spoken French, together 5,985 sentences, 87,006 tokens. The data were downloaded on December 24, 2026 (commits `7110d46`, `38a8ce7`, `5294111`), with train, dev, and test merged. Labels used: `advcl:cleft` (clefts), labels starting with `dislocated` (dislocations), `nsubj` (subjects), `obj` together with `iobj` or `obl:arg` with the preposition *à* (COD/COI pairs). Sentences starting with an adverb were read by hand. The counting principle, on a two-sentence CoNLL-U sample:

```python
# Count clefts and dislocations in a small CoNLL-U sample
# (columns: ID FORM LEMMA UPOS XPOS FEATS HEAD DEPREL DEPS MISC)
sample = """# text = Moi, je pense.
1	Moi	moi	PRON	_	_	3	dislocated	_	_
2	,	,	PUNCT	_	_	1	punct	_	_
3	je	il	PRON	_	_	4	nsubj	_	_
4	pense	penser	VERB	_	_	0	root	_	_
5	.	.	PUNCT	_	_	4	punct	_	_

# text = C'est demain qu'il part.
1	C'	ce	PRON	_	_	3	expl	_	_
2	est	être	AUX	_	_	3	cop	_	_
3	demain	demain	ADV	_	_	0	root	_	_
4	qu'	que	SCONJ	_	_	6	mark	_	_
5	il	il	PRON	_	_	6	nsubj	_	_
6	part	partir	VERB	_	_	3	advcl:cleft	_	_
7	.	.	PUNCT	_	_	3	punct	_	_
"""
tokens = clefts = dislocations = 0
for line in sample.splitlines():
    if not line or line.startswith("#"):
        continue
    cols = line.split("\t")
    tokens += 1
    if cols[7] == "advcl:cleft":
        clefts += 1
    elif cols[7].startswith("dislocated"):
        dislocations += 1
print(f"{tokens} tokens, {clefts} cleft, {dislocations} dislocation")
print(f"dislocations per 10,000 tokens: {dislocations * 10000 / tokens:.0f}")
# Output: 12 tokens, 1 cleft, 1 dislocation
#         dislocations per 10,000 tokens: 833
```

Three limits: the treebanks come from different annotation traditions (ParisStories was annotated directly in SUD, a scheme close to UD; Gerdes et al., 2018), so part of the written–spoken gap may come from labeling; GSD mixes many genres; and the spoken corpus is small, so the smaller numbers are only illustrative.

## 10. Putting it to work: rewriting a DELF B2 paragraph

The paragraph below is grammatically correct but flat: every sentence starts with a noun subject, and nothing signals which idea matters most.

<div class="callout callout-example">
<p class="callout-title">Original</p>

*Les enfants passent trop de temps devant les écrans. Les parents ont un rôle important. Les écoles doivent aussi agir. Les enfants liront peut-être davantage.*

</div>

<div class="callout callout-example">
<p class="callout-title">Rewritten</p>

*Ce qui m'inquiète le plus aujourd'hui, c'est le temps que les enfants passent devant les écrans. Ce sont d'abord les parents qui peuvent changer la situation. Mais c'est aussi à l'école que les enfants doivent apprendre à se déconnecter. Peut-être liront-ils alors davantage.*

</div>

Each sentence uses one structure: a pseudo-cleft to announce the main problem, *ce sont… qui* with a plural noun, *c'est… que* with a prepositional phrase, and *peut-être* with inversion. To make the same point in the speaking test, dislocation sounds more natural: *Les écrans, moi, je trouve que c'est un vrai problème.*

```mermaid
flowchart TB
    A["You want to emphasize an element"] --> B{"Writing or speech?"}
    B -->|"Speech"| D["Dislocation<br/>Moi, je… / Ce film, je l'ai vu"]
    B -->|"Writing"| C{"What are you emphasizing?"}
    C -->|"Subject"| E["c'est… qui"]
    C -->|"Complement"| F["c'est… que<br/>(preposition moves up)"]
    C -->|"Main idea of the paragraph"| G["ce qui / ce que…, c'est"]
```

*Choosing an emphasis structure by register.*

## 11. Conclusion and 8 self-check questions

French word order is easier to remember if you learn it in terms of information rather than as a list of structures: known and light elements come first; new and heavy elements come last. To put one element in the spotlight, writing uses clefts or pseudo-clefts and speech uses dislocation. When you learn a rule, remember the qualifiers that come with it (*usually*, *in writing*), because that is where the rule stops applying.

| Point | Rule | Example |
|---|---|---|
| Subject | Before the verb, not necessarily first | *Hier, Léa a prêté son vélo.* |
| Two objects | COD → COI; long COD lets the COI move up | *Elle a prêté à son frère le vélo qu'elle avait acheté.* |
| Object pronouns | me… → le… → lui/leur → y → en, before the auxiliary | *Elle ne le lui a pas prêté.* |
| Cleft | *qui* for the subject, *que* for complements, preposition moves up | *C'est de ce film que je te parle.* |
| Pseudo-cleft | *ce qui / ce que / ce dont / ce à quoi…, c'est* | *Ce à quoi je pense, c'est…* |
| Dislocation | Comma plus resumptive pronoun; mostly in speech | *Ce film, je l'ai vu.* |
| Inversion after adverbs | Writing; no inversion after *peut-être que* | *Peut-être viendra-t-il.* |

*Table 8. Summary of the main rules.*

**Self-check.** Correct or complete the following sentences.

1. *Hier, mon frère a réparé mon vélo.* Is the word order right or wrong?
2. *C'est moi qui (a / ai) raison.*
3. *C'est ce film que je te parle.*
4. *(Ce sont / C'est) nous qui avons gagné.*
5. *Peut-être qu'il viendra-t-il demain.*
6. Replace both objects with pronouns: *Il a donné le livre à Marie.*
7. Rewrite as a left dislocation: *Je connais bien cette ville.*
8. Rewrite as a pseudo-cleft that emphasizes *l'avenir*: *Je pense à l'avenir.*

<details class="callout callout-example">
<summary>Answers</summary>

1. Right: the subject *mon frère* comes before the verb; *hier* at the start is normal.
2. *C'est moi qui **ai** raison* (the verb agrees with *moi*).
3. *C'est **de** ce film que je te parle* (the preposition of *parler de* moves up).
4. *C'est nous qui avons gagné* (the singular is required before *nous*).
5. *Peut-être qu'il viendra demain* or *Peut-être viendra-t-il demain*.
6. *Il **le lui** a donné.*
7. *Cette ville, je **la** connais bien.*
8. *Ce à quoi je pense, c'est l'avenir.*

</details>

## References

Boularès, M., & Frérot, J.-L. (1997). *Grammaire progressive du français: Niveau avancé*. CLE International.

De Cat, C. (2007). *French dislocation: Interpretation, syntax, acquisition*. Oxford University Press. https://doi.org/10.1093/oso/9780199230471.001.0001

de Marneffe, M.-C., Manning, C. D., Nivre, J., & Zeman, D. (2021). Universal Dependencies. *Computational Linguistics, 47*(2), 255–308. https://doi.org/10.1162/coli_a_00402

Destruel, E., Beaver, D. I., & Coppock, E. (2019). It's not what you expected! The surprising nature of cleft alternatives in French and English. *Frontiers in Psychology, 10*, 1400. https://doi.org/10.3389/fpsyg.2019.01400

Donaldson, B. (2011a). Left dislocation in near-native French. *Studies in Second Language Acquisition, 33*(3), 399–432. https://doi.org/10.1017/S0272263111000039

Donaldson, B. (2011b). Nativelike right-dislocation in near-native French. *Second Language Research, 27*(3), 361–390. https://doi.org/10.1177/0267658310395866

Donaldson, B. (2012). Syntax and discourse in near-native French: Clefts and focus. *Language Learning, 62*(3), 902–930. https://doi.org/10.1111/j.1467-9922.2012.00701.x

Dufter, A. (2008). On explaining the rise of c'est-clefts in French. In U. Detges & R. Waltereit (Eds.), *The paradox of grammatical change: Perspectives from Romance* (pp. 31–56). John Benjamins. https://doi.org/10.1075/cilt.293.03duf

Faghiri, P., & Thuilier, J. (2018). Ordre des compléments postverbaux en français : poids et accessibilité discursive. *SHS Web of Conferences, 46*, 14008. https://doi.org/10.1051/shsconf/20184614008

Gerdes, K., Guillaume, B., Kahane, S., & Perrier, G. (2018). SUD or Surface-Syntactic Universal Dependencies: An annotation scheme near-isomorphic to UD. In *Proceedings of the Second Workshop on Universal Dependencies (UDW 2018)* (pp. 66–74). Association for Computational Linguistics. https://doi.org/10.18653/v1/W18-6008

Knutson, E. M. (2012). The beauty of chunks: Clefting and dislocation in French conversation. *The French Review, 86*(1), 94–105. https://doi.org/10.1353/tfr.2012.0006

Lacheret-Dujour, A., Kahane, S., & Pietrandrea, P. (Eds.). (2019). *Rhapsodie: A prosodic and syntactic treebank for spoken French*. John Benjamins. https://doi.org/10.1075/scl.89

Lambrecht, K. (1994). *Information structure and sentence form: Topic, focus, and the mental representations of discourse referents*. Cambridge University Press. https://doi.org/10.1017/CBO9780511620607

Lambrecht, K. (2001). A framework for the analysis of cleft constructions. *Linguistics, 39*(3), 463–516. https://doi.org/10.1515/ling.2001.021

Office québécois de la langue française. (2018a). *C'EST… QUI et C'EST… QUE : mise en évidence*. Banque de dépannage linguistique. https://vitrinelinguistique.oqlf.gouv.qc.ca/25318/la-syntaxe/la-mise-en-evidence/mise-en-evidence-avec-cest-qui-et-cest-que

Office québécois de la langue française. (2018b). *Détachement avec reprise pronominale : mise en évidence*. Banque de dépannage linguistique. https://vitrinelinguistique.oqlf.gouv.qc.ca/25428/la-syntaxe/la-mise-en-evidence/mise-en-evidence-grace-au-detachement-avec-reprise-pronominale

Office québécois de la langue française. (2024). *AUSSI : emploi et particularités*. Banque de dépannage linguistique. https://vitrinelinguistique.oqlf.gouv.qc.ca/21095/la-grammaire/ladverbe/emplois-de-aussi-comme-adverbe-et-comme-conjonction

Office québécois de la langue française. (2025). *Mode* [Fiche terminologique]. Grand dictionnaire terminologique. https://vitrinelinguistique.oqlf.gouv.qc.ca/fiche-gdt/fiche/26559707/mode

Office québécois de la langue française. (n.d.-a). *AUCUN : accord du déterminant indéfini*. Banque de dépannage linguistique. https://vitrinelinguistique.oqlf.gouv.qc.ca/21440/la-grammaire/les-determinants/determinants-indefinis/accord-du-determinant-indefini-aucun

Office québécois de la langue française. (n.d.-b). *C'EST et CE SONT : accord et emploi*. Banque de dépannage linguistique. https://vitrinelinguistique.oqlf.gouv.qc.ca/21603/la-grammaire/le-verbe/accord-du-verbe-avec-le-sujet/cas-particuliers-daccord-du-verbe/accord-et-emploi-de-cest-et-ce-sont

Office québécois de la langue française. (n.d.-c). *Le complément indirect*. Banque de dépannage linguistique. https://vitrinelinguistique.oqlf.gouv.qc.ca/24277/la-grammaire/la-grammaire-actuelle/les-fonctions-et-roles-syntaxiques/le-complement-indirect

Office québécois de la langue française. (n.d.-d). *PEUT-ÊTRE et autres adverbes entraînant l'inversion sujet-verbe*. Banque de dépannage linguistique. https://vitrinelinguistique.oqlf.gouv.qc.ca/23472/la-syntaxe/le-sujet-dans-la-phrase/inversion-sujet-verbe-apres-des-adverbes-comme-peut-etre-en-tete-de-phrase

Office québécois de la langue française. (n.d.-e). *DE : emploi dans une phrase négative*. Banque de dépannage linguistique. https://vitrinelinguistique.oqlf.gouv.qc.ca/23514/la-grammaire/les-determinants/determinants-indefinis/de-dans-une-phrase-negative

Thuilier, J. (2012). Lemme verbal et classe sémantique dans l'ordonnancement des compléments postverbaux. *SHS Web of Conferences, 1*, 2451–2469. https://doi.org/10.1051/shsconf/20120100172

Universal Dependencies. (2026a). *UD_French-GSD* (commit 7110d46) [Data set]. GitHub. https://github.com/UniversalDependencies/UD_French-GSD

Universal Dependencies. (2026b). *UD_French-ParisStories* (commit 5294111) [Data set]. GitHub. https://github.com/UniversalDependencies/UD_French-ParisStories

Universal Dependencies. (2026c). *UD_French-Rhapsodie* (commit 38a8ce7) [Data set]. GitHub. https://github.com/UniversalDependencies/UD_French-Rhapsodie
