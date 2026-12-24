---
title: 'French Prepositions Through a 72-Row Table: 24 Rules and the Example Column'
type: article
tags:
  - article
  - french
  - grammar
  - prepositions
section: Tiếng Pháp
folder: Tiếng Pháp / Grammar / G - Từ spreadsheet
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Tiếng Pháp/BV - 34 - Parties du discours -
  prépositions (EN).md
url: /en/blog/parties-du-discours-prepositions-tu-loai-gioi-tu/
topic: french
updated: '2026-12-24'
date: '2026-12-24'
status: draft
order: 34
lang: en
translationUrl: /blog/parties-du-discours-prepositions-tu-loai-gioi-tu/
translationTitle: 'Giới từ tiếng Pháp qua một bảng 72 dòng: 24 quy tắc và cột ví dụ không nên bỏ'
description: >-
  French prepositions of time and place: dès vs depuis, sur vs au-dessus, and
  why you learn près de and loin de rather than près and loin.
isIndex: false
---
The French preposition table on Lingolia's *Prepositions in French* page has a row that looks harmless: *près – near – physical proximity*, with the example *J'habite près de la gare*. The *de* appears only in the example column. Drop that column and a learner remembers *près* = near, then writes *près la gare*. The table has 72 rows and 39 prepositions; checked against dictionaries and grammar books, most of its 24 rules hold up, except for four wrong meanings and 12 entries that are complete only in their examples. This article is written from the point of view of Vietnamese learners of French at A2–B1 level, but it works for anyone who wants to copy a preposition table without losing the grammar along the way.

<div class="callout callout-note">
<p class="callout-title">Quick summary</p>

- **Wrong meaning (4 rules)**: *dès* does not "continue until now"; *sur* is not "over"; *à* does not mark material; *entre* is not limited to two people or things.
- **Partly correct (7)**: *avant*, *jusque*, *vers*, *sous/au-dessous*, country names, *dans* + transport, "except bicycle".
- **Correct (11)**: *à* + clock time, *en* + month, *chez*, passive *par*, and the rest.
- **Formal errors (2)**: 12 entries such as *près, loin, au-dessus, jusque* show *de* or *à* only in the example; the example for the repetition rule is actually a partitive article.

</div>

## 1. The 72-row preposition table: source and grading

The source page has a short introduction and three tables: time (15 rows), place (31 rows), and "other important prepositions" (26 rows), each with four columns, French, English, Usage, Example (Lingolia, n.d.). Its content matches the Wayback Machine copy of February 18, 2025 and was unchanged as of December 24, 2026; only the page title differs.

Say you copy the table into Excel or Notion and drop the Example column to keep it tidy:

```mermaid
flowchart TB
    A["Source table: French, English, Usage, Example"] --> B["Trimmed copy: Example column dropped"]
    B --> C["de, à lost after près, loin, jusque"]
    B --> D["English column becomes a one-to-one dictionary"]
    B --> E["No examples left to expose wrong rows"]
```

*Diagram 1. Three consequences of dropping the example column, tested in sections 2, 5 and 6.*

The table breaks down into 24 rules (codes R1–R24, for lookup in Table 3), each graded on four levels: **correct**; **partly correct** (needs an added condition); **wrong**; **formal error** (missing words, or an example that illustrates something else). The reference sources are the *Dictionnaire de l'Académie française*, the TLFi, the OQLF's Banque de dépannage linguistique (all free to consult), and two volumes of *Grammaire progressive du français*, advanced level (Boularès & Frérot, 1997) and intermediate level (Grégoire & Thiévenaz, 2013).

## 2. The table as a dataset: a many-to-many French–English mapping

Counted with Python, the three tables contain 39 preposition forms (treating *excepté/sauf* as one): 10 in the time table, 23 in the place table, 15 in "other." *À, de, en* appear in all three tables; *dans, contre, par* in two. *À* takes up 9 rows, *en* 6, *dans* 5, *de* 5, and *par* and *pour* 4 each. Those four alone, *à, en, dans, de*, account for 25 of the 72 rows, about 35%.

The misunderstandings come from the English → French direction. Split the English column on commas and slashes, remove anything in parentheses, and 9 English glosses map to two or more French prepositions. *By* maps to four (*à, de, en, par*). *For* (*depuis, pendant, pour*), *in* (*à, dans, en*) and *to* (*à, en, chez*) map to three. *At, since, through, near, according to* map to two. The code below runs the split on 9 sample rows; run on all 72 rows, it produces Figure 1.

```python
import re
from collections import defaultdict

# Part of the table: (preposition, English column)
table = [("à", "at"), ("à", "in, to"), ("dans", "in, into"), ("en", "in, to"),
         ("depuis", "since, for"), ("dès", "since"), ("pendant", "during, for…"),
         ("pour", "for"), ("chez", "at/to (someone's place)")]

glosses = defaultdict(set)
for prep, en in table:
    en = re.sub(r"\(.*?\)", "", en).replace("…", "")   # drop text in parentheses
    for s in re.split(r"[,/]", en):
        if s.strip():
            glosses[s.strip()].add(prep)

for s, preps in sorted(glosses.items()):
    if len(preps) > 1:
        print(s, "→", ", ".join(sorted(preps)))
# at → chez, à
# for → depuis, pendant, pour
# in → dans, en, à
# since → depuis, dès
# to → chez, en, à
```

![Nine English glosses in the table that map to two or more French prepositions (counted over 72 rows](/vault-assets/bv-34-parties-du-discours-prepositions-1-en-25ffb508.webp)
*Figure 1. Nine English glosses in the table that map to two or more French prepositions (counted over 72 rows; the number in parentheses is the number of prepositions).*

Look up "in = ?" and you get three answers, and the clearest way to choose is the example. Without examples, the table turns into a one-to-one dictionary, even though the source page itself warns that prepositions "can't be translated literally" (Lingolia, n.d.). Spang-Hanssen (1963) called prepositions with very faint meaning *prépositions incolores*, "colorless prepositions"; the group is usually understood to be *à, de, en*, whose meaning depends more on the structure around them than on the word itself.

## 3. The introduction: *à, de, en*, *avant/devant* and *il y a*

**Simple prepositions and prepositional phrases (R1)** → **correct**. Phrases like *près de, à côté de* are called *locutions prépositives*; Adler (2001) discusses how to define this group. The OQLF offers a practical test: a preposition must be followed by a complement. *Il marche devant elle* uses a preposition. *Il marche devant* has no complement, so *devant* is an adverb here (OQLF, n.d.-c). This test comes back in section 5.

**Repeating *à, de, en* before each item in a list (R2)** → **correct rule, misplaced example**. The OQLF confirms the rule, allows dropping the repetition when the complements form a single unit of meaning, and requires it after *excepté, sauf* (OQLF, n.d.-g). The source page gives two examples: *Elle a donné un mouchoir à Pierre et à Zoé* and *Il faut de l'eau, de la farine et du sel*. Only the first is a preposition; *de l', de la, du* in the second are partitive articles (articles partitifs), repeated under a different rule. An example that fits: *Posez vos questions à l'agence ou au propriétaire.*

**Contractions *au, aux, du, des* (R3)** → **correct**; the full table is in [the article on nouns and articles](/en/blog/parties-du-discours-noms-et-articles-tu-loai-danh-tu-va-mao-tu/).

***Avant* for time, *devant* for space (R4)** → **partly correct**. The TLFi also gives *avant* a spatial meaning, order along a route: *la maison située juste avant le bois* (TLFi, n.d.-a). The easiest way to remember it: *devant* is "in front of," *avant* is "before, in sequence" (*Tournez juste avant le pont*). See also Vandeloise (1998).

***À/a*, *sur/sûr* (R5)** → **correct**: *Il a pris froid* / *Il est allé à Reims*.

***Il y a* = ago (R6)** → **correct**. The example on the source page has a typo, *Il es parti*; the correct sentence is *Il est parti il y a une heure*. The *il y a… que* pattern and the *depuis / pendant / pour* contrast are covered in [the article on French prepositions](/en/blog/les-prepositions-gioi-tu/).

## 4. The time table: *dès* is not *depuis*, and *jusque* never stands alone

***À* + clock time, age, era; *au printemps* (R7)** → **correct**: *se lever à six heures*, *à l'âge de vingt ans* (Académie française, n.d.-a). Seasons take *en*, except spring, which is *au printemps* (Académie française, n.d.-b). The source's example *au XXème siècle* should be written *au XXe siècle* (OQLF, n.d.-a).

***En* + month, season (except spring), year (R8)** → **correct**: *en février, en été* (Académie française, n.d.-b). For years, the OQLF gives *Les Jeux olympiques d'Atlanta ont eu lieu en 1996* (OQLF, n.d.-b).

***Dès* = "since… starting at a certain point and continuing until now" (R9)** → **wrong**. The Usage text for *dès* is identical to the *depuis* row. The TLFi defines *dès* as a starting point, "à partir de, aussitôt après," often with a sense of earliness: *dès l'aube*, *dès le berceau* (TLFi, n.d.-b), with no continuation up to the present. *Dès 8 heures* means "from 8 o'clock on." Translating it as "since" leads straight to the wrong sentence *J'habite ici dès 2020*. The correct one is *J'habite ici depuis 2020*.

**Table 1.** *Dès*, *depuis* and *à partir de* (original examples)

| Preposition | Meaning | Example |
| --- | --- | --- |
| *dès* | from (a starting point, often early) | *La boulangerie ouvre dès 6 heures.* |
| *depuis* | since… up to now; for (how long) | *J'apprends le français depuis 2023.* |
| *à partir de* | starting from (a point onward, neutral) | *Le tarif change à partir du 1er janvier.* |

***Jusque* = until (R10)** → **partly correct**. The TLFi states at the very top of the entry that *jusque* never stands alone, except in regional French, and always pairs with another preposition or an adverb: *jusqu'à la nuit, jusque vers la plage, jusqu'ici* (TLFi, n.d.-d). The source's example *jusqu'en février* includes the *en*; only the French column lists bare *jusque*.

***Depuis, pendant, dans* + a length of time (R11)** → **correct**. Which tense goes with each is covered in [the article on prepositions](/en/blog/les-prepositions-gioi-tu/).

## 5. The place table: 12 prepositions lose their *de*, and *sur* is not "over"

**12 entries missing *de* or *à* (R12)** → **formal error**. Eleven place entries (*à côté, à droite, à gauche, au-delà, au-dessous, au-dessus, en dehors, en face, hors, loin, près*) and *jusque* are listed in bare form. The examples are complete: *à côté de la voiture, au-delà des montagnes, loin de la gare, en face de chez moi* (Lingolia, n.d.), so the gap only does damage once the examples are gone.

The TLFi classifies *près* as an adverb and *près de* as a locution prépositive; *près* placed directly before a noun survives only in administrative and legal language (*expert près les tribunaux*) or in old-fashioned usage (TLFi, n.d.-f). By the test in section 3, *Il habite tout près* is an adverb; once there is a complement, it has to be *près de* (OQLF, n.d.-c). The intermediate grammar book puts the *de* right in parentheses: « AU-DESSUS (de) », « À CÔTÉ (de) », « LOIN (de) » (Grégoire & Thiévenaz, 2013, p. 46). *Hors* is the exception: it goes directly before the noun in some fixed phrases (*hors service, hors saison*) and becomes *hors de* elsewhere (*hors de la ville, hors de question*) (TLFi, n.d.-c).

**Table 2.** The 12 entries in full form (original examples)

| Full form | Without a complement | Example |
| --- | --- | --- |
| *à côté de* | *à côté* | *La pharmacie est à côté de la banque.* |
| *à droite de* / *à gauche de* | *à droite* / *à gauche* | *Le café est à droite de la poste.* |
| *au-delà de* | *au-delà* | *Le village est au-delà du fleuve.* |
| *au-dessous de* | *au-dessous* | *Il fait cinq degrés au-dessous de zéro.* |
| *au-dessus de* | *au-dessus* | *L'avion vole au-dessus de la ville.* |
| *en dehors de* | *dehors* | *Le marché est en dehors du centre.* |
| *en face de* | *en face* | *L'arrêt de bus est en face de l'école.* |
| *hors de*; *hors* + fixed phrase | *dehors* | *L'ascenseur est hors service.* |
| *loin de* | *loin* | *Mon bureau est loin du métro.* |
| *près de* | *près* | *L'hôtel est près de la plage.* |
| *jusqu'à, jusqu'en* | none | *Le musée est ouvert jusqu'à 18 heures.* |

Vietnamese says *ở gần* ("nearby") and *ở gần nhà ga* ("near the station") with no linking word like *de*. That may be why Vietnamese learners tend to drop the *de*, but this is only a guess.

***Sur* = over (R13)** → **wrong meaning**. The source's own example, *sur la tête*, means "on the head," with contact, like a hat. The grammar book draws the line clearly: *sur* goes with a surface, while *au-dessus (de)* means at a higher level: *Nous volons au-dessus de l'Atlantique* (Grégoire & Thiévenaz, 2013, p. 46). "Over" in the no-contact sense is *au-dessus de*.

***Vers* = near, with the example *Versailles se trouve vers Paris* (R14)** → **partly correct**. The TLFi lists the meaning "du côté de, aux environs de" when there is no movement, alongside direction and approximate time (*vers le soir*) (TLFi, n.d.-g). But to say Versailles is near Paris, the grammar book uses *Versailles est près de Paris* (Grégoire & Thiévenaz, 2013, p. 46). There is no corpus data at hand to judge the *vers* sentence, so for location, *près de* is the safer choice.

***Sous* "directly under," *au-dessous* "not immediately beneath" (R15)** → **partly correct**. The grammar book notes that *sous* can also mean *au-dessous de* (Grégoire & Thiévenaz, 2013, p. 46), so the "direct / not direct" boundary is too rigid. No authoritative source for that boundary turned up; Vandeloise (1986) is the place to read further.

***À* + masculine country, *en* + feminine country (R16)** → **partly correct**. Masculine countries that start with a vowel also take *en* (*en Iran*); *au* is only for masculine countries starting with a consonant (*au Vietnam*) (OQLF, n.d.-e). The full table is in [the article on prepositions](/en/blog/les-prepositions-gioi-tu/).

***Dans* + transport (R17)** → **partly correct, missing the contrast**. The table has both *dans le train* and *en train* without saying how they differ. The advanced grammar book draws the distinction: *en* + a noun without an article gives a general sense, *dans* + a noun with a determiner gives a specific place (Boularès & Frérot, 1997). Applied to transport (an inference, with no dedicated source): *aller à Lyon en train* describes how you travel, while *Je suis dans le train* (Grégoire & Thiévenaz, 2013, p. 46) describes where you are on a particular train.

***Chez* + person, + a professional's place of work (R18)** → **correct**. The OQLF gives *aller chez le boucher*; most grammarians regard *aller au coiffeur, au médecin* as casual speech (OQLF, n.d.-d). The table leaves out media: *sur Internet* but *à la radio* (Grégoire & Thiévenaz, 2013, p. 46).

## 6. The "other" table: "material," "except bicycle," and *entre*

***À* = material, purpose (R19)** → **wrong "material" label**. The Académie française describes *à* as marking a characteristic ingredient (*un gâteau au chocolat*) and a purpose (*une tasse à thé, une machine à coudre*) (Académie française, n.d.-a). The advanced grammar book likewise separates *tarte aux fraises* (ingredient) from *tasse à thé* (purpose) (Boularès & Frérot, 1997). Material takes *en*, with *de* as a competitor: *une table en marbre* (Académie française, n.d.-b), *une bague en or* (Boularès & Frérot, 1997). The source's example *le gâteau au chocolat* is an ingredient, so the fix is simply to delete the word "material."

***À* + on foot, by bicycle; *en* + transport "except bicycle" (R20)** → **partly correct**. The Académie française lists *à bicyclette* and *à moto* as the exceptions (Académie française, n.d.-b), not just the bicycle. The OQLF gives a test: *à* when the rider sits on top (*à cheval*), *en* when the passenger sits inside (*en train*); with *vélo, moto, skis*, both are used today, though some books criticize *en* (OQLF, n.d.-f). *À vélo* is standard; *en vélo* is common and accepted.

***Entre* only "between two mentioned people or objects" (R21)** → **wrong (too narrow)**. The source's own example is *entre les arbres*. The Académie française gives *entre* for relations within a group (*Entre amis, pas de cérémonie*) and the meaning "among" (*plusieurs d'entre nous*) (Académie française, n.d.-c), so the rule "*entre* for two, *parmi* for three or more" doesn't hold.

***Par*: means, passive agent, distribution (R22)** → **correct**: *envoyer par avion*, *Ce tableau a été peint par mon père*, *deux fois par semaine*; add *commencer par, finir par* (Boularès & Frérot, 1997). See also [the article on the passive voice](/en/blog/la-voix-passive-the-bi-dong/).

***Pour*: reason, purpose, recipient, support (R23)** → **correct**. The grammar book lists reason (*fermé pour travaux*), purpose, and intended duration (Boularès & Frérot, 1997); the "in favor of" sense is in the TLFi: *être pour qqn*, "être en sa faveur" (TLFi, n.d.-e).

***Avec, contre, d'après, de, excepté/sauf, grâce à, malgré, parmi, sans, selon* (R24)** → **correct**. One addition: after *excepté, sauf*, the preposition must be repeated (OQLF, n.d.-g).

The table still misses three common groups: *à* for the recipient (*donner une bague à sa femme*; Académie française, n.d.-a), *sur* meaning "about" (*un sondage sur le logement*), and phrases such as *à cause de, afin de, au lieu de*.

## 7. Testing the table on 12 sample sentences

How much does the table help when you write on your own? Here is a test with 12 original B1 sentences about housing and getting around a big city:

1. *J'habite à Hanoï depuis 2019, dans un petit appartement près de la gare.*
2. *Le matin, je vais au bureau à vélo, mais en hiver je prends le bus.*
3. *Pendant les heures de pointe, il faut parfois une heure pour traverser le pont.*
4. *À cause des embouteillages, beaucoup de familles s'installent loin du centre.*
5. *Avant de signer un bail, demandez conseil à l'agence ou au propriétaire.*
6. *Il est difficile de trouver un logement dans un quartier agréable à vivre sans passer par une agence.*
7. *Selon un sondage récent sur le logement, les habitants veulent plus de parcs.*
8. *On en parle beaucoup sur les réseaux sociaux.*
9. *La ville pourrait commencer par élargir les trottoirs afin d'aider les piétons à se déplacer.*
10. *Grâce à ces travaux, les enfants pourraient aller à l'école à pied, malgré la chaleur en été.*
11. *Si je gagnais au loto, je donnerais une partie de l'argent à ma famille.*
12. *Je voyagerais aussi en France pendant deux mois pour découvrir la culture.*

The criteria were set before counting. **Found**: the table has the right meaning in full form. **Partly found**: the meaning is there but words or conditions are missing (it has *avant*, not *avant de* + infinitive). **Not in the table**: the meaning is absent. *De* as an article, *de* inside quantity expressions (*beaucoup de*) and the pronoun *en* were not counted.

Result: 36 tokens, 17 found, 7 partly found, 12 not in the table. The numbers depend on which sentences you pick; what matters more is which group lands under which label. Figure 2 splits the tokens into two groups: **concrete relations** (prepositions that carry their own meaning of time, place or transport: *à Hanoï, en hiver*) and **grammatical prepositions** (required by a verb, adjective or fixed phrase: *difficile de, aider à*).

![Testing the 72-row table on 36 preposition tokens in 12 original sample sentences](/vault-assets/bv-34-parties-du-discours-prepositions-2-en-c2379d40.webp)
*Figure 2. Testing the 72-row table on 36 preposition tokens in 12 original sample sentences. Green: concrete relations; orange: grammatical prepositions.*

All 17 found tokens are concrete relations: cities, countries, seasons, time, buildings, transport, plus *grâce à, malgré, selon*. Of the 7 partly found, two lost their *de* (*près de la gare, loin du centre*), and five use a preposition from the table in a different structure (*pour, avant de, sans* + infinitive; *passer par une agence*). All 12 missing tokens are grammatical prepositions: *à* for the recipient (*à ma famille*), verb or adjective + preposition + infinitive (*difficile de trouver, aider à*), *gagner au loto*, *sur* = about, *à cause de*, *afin de*.

The source page gives the same advice: look things up in a dictionary, read a lot, and memorize the important prepositional phrases (Lingolia, n.d.). Assiakh (2021) found that the preposition and locution prépositive errors of French learners in Algeria include both kinds: errors where the mother tongue interferes (interlingual) and errors that arise within French itself (intralingual). The 12-sentence test is only an illustration and says nothing about error rates among Vietnamese learners.

## 8. Conclusion: copying a grammar table without losing the grammar

The example column itself exposes two of the wrong meanings: *sur la tête* is not "over," and *entre les arbres* is not "between two." The table covers concrete relations well, but it can't replace learning the prepositions that follow verbs, adjectives and fixed phrases.

**Table 3.** The 24 rules by grade

| Grade | Rules |
| --- | --- |
| Correct (11) | definition of a preposition (R1); *au, aux, du, des* (R3); *à/a, sur/sûr* (R5); *il y a* (R6); *à* + clock time, age (R7); *en* + month, season, year (R8); *depuis, pendant, dans* (R11); *chez* (R18); *par* (R22); *pour* (R23); the ten remaining prepositions (R24) |
| Partly correct (7) | *avant/devant* (R4); *jusque* (R10); *vers* (R14); *sous/au-dessous* (R15); *à/en* + country names (R16); *dans* + transport (R17); *à/en* + transport, "except bicycle" (R20) |
| Wrong (4) | *dès* (R9); *sur* = over (R13); *à* = material (R19); *entre* = between two (R21) |
| Formal error (2) | example for repeating *à, de, en* (R2); twelve entries missing *de/à* (R12) |

Three rules for copying a grammar table:

1. **Keep the example column**, because the examples carry forms the other columns leave out (*de*, *à*, articles).
2. **Write prepositions in full form**: *près de*, *jusqu'à*, *hors de*.
3. **Replace the English translation column with a usage-condition column** whenever several prepositions share one meaning.

**Table 4.** A four-column template (6 rows filled in, original examples)

| Full preposition | Meaning | When to use | Example |
| --- | --- | --- | --- |
| *près de* | near | with a complement; without one, *près* | *près de la plage* |
| *dès* | from (the start) | starting point; does not replace *depuis* | *dès 6 heures* |
| *sur* / *au-dessus de* | on / above | touching a surface / no contact | *sur la table* / *au-dessus de la ville* |
| *à* / *en* + transport | by | riding on top / sitting inside; both *à vélo* and *en vélo* are used | *à moto*, *en train* |
| *à* + recipient | to | after *donner, demander, écrire* | *Il écrit à sa sœur.* |
| *entre* | between, among | two or more | *entre les arbres* |

Related articles in this series: [nouns and articles](/en/blog/parties-du-discours-noms-et-articles-tu-loai-danh-tu-va-mao-tu/), [pronouns and determiners](/en/blog/parties-du-discours-pronoms-et-determinants-tu-loai-dai-tu-va-tu-han-dinh/), and [adjectives and adverbs](/en/blog/parties-du-discours-adjectifs-et-adverbes-tu-loai-tinh-tu-va-trang-tu/). Prepositions governed by structure are covered in [the article on prepositions](/en/blog/les-prepositions-gioi-tu/); replacing prepositional phrases with *y* and *en* is covered in [the article on *y* and *en*](/en/blog/les-pronoms-personnels-y-et-en-dai-tu-nhan-xung-y-va-en/).

## References

Académie française. (n.d.-a). À, préposition. In *Dictionnaire de l'Académie française* (9e éd.). https://www.dictionnaire-academie.fr/article/A9A0004

Académie française. (n.d.-b). En [I], préposition. In *Dictionnaire de l'Académie française* (9e éd.). https://www.dictionnaire-academie.fr/article/A9E1238

Académie française. (n.d.-c). Entre [I], préposition. In *Dictionnaire de l'Académie française* (9e éd.). https://www.dictionnaire-academie.fr/article/A9E1924

Adler, S. (2001). Les locutions prépositives : questions de méthodologie et de définition. *Travaux de linguistique, 42–43*(1), 157–170. https://doi.org/10.3917/tl.042.157

Assiakh, S. (2021). Constructions prépositionnelles et usage des prépositions chez les apprenants algériens : approches linguistique et contrastive. *Multilinguales, 16*. https://doi.org/10.4000/multilinguales.6557

Boularès, M., & Frérot, J.-L. (1997). *Grammaire progressive du français: Niveau avancé*. CLE International.

Grégoire, M., & Thiévenaz, O. (2013). *Grammaire progressive du français: Niveau intermédiaire* (3e éd.). CLE International.

Lingolia. (n.d.). *Prepositions in French*. Retrieved December 24, 2026, from https://francais.lingolia.com/en/grammar/prepositions (archived February 18, 2025: https://web.archive.org/web/20250218095854/https://francais.lingolia.com/en/grammar/prepositions)

Office québécois de la langue française. (n.d.-a). *Abréviation de l'adjectif ordinal*. Banque de dépannage linguistique. https://vitrinelinguistique.oqlf.gouv.qc.ca/24271/les-abreviations-et-les-symboles/les-abreviations/cas-particuliers-dabreviations/abreviation-de-ladjectif-numeral-ordinal

Office québécois de la langue française. (n.d.-b). *Écriture des années*. Banque de dépannage linguistique. https://vitrinelinguistique.oqlf.gouv.qc.ca/21606/la-typographie/nombres/ecriture-des-annees

Office québécois de la langue française. (n.d.-c). *La préposition et le groupe prépositionnel : mode d'emploi*. Banque de dépannage linguistique. https://vitrinelinguistique.oqlf.gouv.qc.ca/24327/la-grammaire/la-grammaire-actuelle/les-classes-de-mots-et-les-groupes/la-preposition-et-le-groupe-prepositionnel

Office québécois de la langue française. (n.d.-d). *Prépositions à employer après le verbe aller*. Banque de dépannage linguistique. https://vitrinelinguistique.oqlf.gouv.qc.ca/22018/la-syntaxe/les-prepositions/preposition-apres-un-verbe/prepositions-a-employer-apres-le-verbe-aller

Office québécois de la langue française. (n.d.-e). *Les prépositions devant un nom de pays*. Banque de dépannage linguistique. https://vitrinelinguistique.oqlf.gouv.qc.ca/23897/la-syntaxe/les-prepositions/preposition-devant-un-nom/les-prepositions-devant-un-nom-de-pays

Office québécois de la langue française. (n.d.-f). *Les prépositions introduisant un moyen de transport*. Banque de dépannage linguistique. https://vitrinelinguistique.oqlf.gouv.qc.ca/24306/la-syntaxe/les-prepositions/preposition-devant-un-nom/les-prepositions-introduisant-un-moyen-de-transport

Office québécois de la langue française. (n.d.-g). *Répétition des prépositions : obligatoire, facultative ou omise?* Banque de dépannage linguistique. https://vitrinelinguistique.oqlf.gouv.qc.ca/21101/la-syntaxe/les-prepositions/preposition-devant-un-nom/repetition-des-prepositions-obligatoire-facultative-ou-omise

Spang-Hanssen, E. (1963). *Les prépositions incolores du français moderne*. G.E.C. Gad.

Trésor de la langue française informatisé. (n.d.-a). Avant, préposition. In *TLFi*. ATILF – CNRS & Université de Lorraine. https://www.cnrtl.fr/definition/avant/préposition

Trésor de la langue française informatisé. (n.d.-b). Dès. In *TLFi*. ATILF – CNRS & Université de Lorraine. https://www.cnrtl.fr/definition/dès

Trésor de la langue française informatisé. (n.d.-c). Hors. In *TLFi*. ATILF – CNRS & Université de Lorraine. https://www.cnrtl.fr/definition/hors

Trésor de la langue française informatisé. (n.d.-d). Jusque, préposition. In *TLFi*. ATILF – CNRS & Université de Lorraine. https://www.cnrtl.fr/definition/jusque/préposition

Trésor de la langue française informatisé. (n.d.-e). Pour. In *TLFi*. ATILF – CNRS & Université de Lorraine. https://www.cnrtl.fr/definition/pour

Trésor de la langue française informatisé. (n.d.-f). Près. In *TLFi*. ATILF – CNRS & Université de Lorraine. https://www.cnrtl.fr/definition/près

Trésor de la langue française informatisé. (n.d.-g). Vers, préposition. In *TLFi*. ATILF – CNRS & Université de Lorraine. https://www.cnrtl.fr/definition/vers/préposition

Vandeloise, C. (1986). *L'espace en français: Sémantique des prépositions spatiales*. Seuil.

Vandeloise, C. (1998). Les domaines des prépositions *avant/après*. *Verbum, 20*(4), 383–394. https://doi.org/10.3406/verbu.1998.1593
