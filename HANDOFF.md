# Handoff: French grammar syllabus for TEF Canada, step 1

Written on 14 December 2026 at the end of a Perplexity Computer session. Read this file first, then RULES.md.

The bundle lives in the private GitHub repository arunshar/french-tef-curriculum.

## 1. What this project is

One adult learner starts French from zero on 4 January 2027 and sits TEF Canada in late November 2027. The target is NCLC 7 in all four abilities. The curriculum runs 46 weeks. Step 1 was the grammar syllabus: four lesson files (A1, A2, B1, B2) and a week map that says which grammar point each week teaches.

The user's task for step 1 was to fix the grammar syllabus. Every lesson has a rule, a table, 8 examples, common English-speaker mistakes, 10 practice items and a 10-item answer key. The hard rule is gating: a form may appear in an example or an answer key only in or after the week that teaches it.

## 2. What is in this bundle

| Path | Content |
|---|---|
| HANDOFF.md | This file. |
| RULES.md | The user's editor rules and the step 1 task, word for word. These rules stay in force. |
| STARTER_PROMPT.md | The prompt to paste into Claude Code. |
| README.md | A short pointer to this file. |
| curriculum/ | The five files with every change from the session applied. This is the current state. |
| original/ | The five files exactly as the user attached them. Do not edit them. |
| lessons/ | One file per lesson, 51 files, named by level, week and title. Same text as in curriculum/. |
| changes.diff | A unified diff from original/ to curriculum/ for all five files. |
| tools/check_lessons.py | A heuristic checker for structure, repeats, punctuation and gated forms. |
| CHECK_REPORT.txt | The output of the checker on curriculum/ at handoff time. |

## 3. State of the work

The user worked through all four lesson files in order. Of the 48 original lessons, 42 were rewritten. Six A1 lessons were left as the user wrote them. Three new lessons were added, and four map lines were extended.

| File | Week | Lesson | Status |
|---|---|---|---|
| A1.md | 1 | Tu and vous, and s'appeler | rewritten |
| A1.md | 1 | Present of être and avoir | rewritten |
| A1.md | 2 | Gender and the definite articles | original, not rewritten |
| A1.md | 2 | Un, une, and il y a | rewritten |
| A1.md | 3 | Regular -er verbs in the present | rewritten |
| A1.md | 3 | Negation with ne...pas | rewritten |
| A1.md | 3 | Yes-no questions with est-ce que | rewritten |
| A1.md | 4 | Aller, faire, and prendre | original, not rewritten |
| A1.md | 5 | Possessive adjectives mon, ma, mes, ton, ta, tes, son, sa, ses | original, not rewritten |
| A1.md | 5 | Possessive adjectives notre, nos, votre, vos, leur, leurs | new in this session |
| A1.md | 6 | À versus en for transport, and three prepositions of place | original, not rewritten |
| A1.md | 7 | Near future and the partitive | original, not rewritten |
| A1.md | 8 | Reflexive verbs in the present | original, not rewritten |
| A1.md | 2 | Adjective agreement and position | rewritten |
| A1.md | 2 | C'est and ce sont | new in this session |
| A1.md | 9 | Demonstratives and question words | rewritten |
| A1.md | 9 | Ten more irregular verbs in the present | new in this session |
| A1.md | 4 | Present of finir and vendre | rewritten |
| A1.md | 4 | Aimer plus an infinitive | rewritten |
| A1.md | 5 | Plural nouns | rewritten |
| A1.md | 6 | Time and dates | rewritten |
| A1.md | 8 | The weather | rewritten |
| A2.md | 11 | Passé composé with avoir | rewritten |
| A2.md | 12 | Passé composé with être, and agreement | rewritten |
| A2.md | 13 | The imparfait, and when to use it | rewritten |
| A2.md | 14 | Futur simple | rewritten |
| A2.md | 15 | Direct and indirect object pronouns | rewritten |
| A2.md | 16 | Y and en | rewritten |
| A2.md | 17 | Relative qui and que | rewritten |
| A2.md | 18 | Comparatives and a short superlative | rewritten |
| A2.md | 19 | The imperative | rewritten |
| B1.md | 21 | Present conditional for advice and polite requests | rewritten |
| B1.md | 22 | Si with the present, and a result in the futur simple | rewritten |
| B1.md | 23 | Subjunctive after il faut que and vouloir que | rewritten |
| B1.md | 24 | Subjunctive after emotion and after doubt | rewritten |
| B1.md | 26 | Relative dont and où | rewritten |
| B1.md | 27 | Passive with être and a past participle | rewritten |
| B1.md | 28 | Reported speech with a present reporting verb | rewritten |
| B1.md | 29 | Connectors in a TEF section B answer | rewritten |
| B1.md | 25 | Double object pronouns and donne-le-moi | rewritten |
| B2.md | 31 | Si with the imparfait, and a result in the present conditional | rewritten |
| B2.md | 32 | Plus-que-parfait for an earlier past event | rewritten |
| B2.md | 33 | Past conditional, a controlled set | rewritten |
| B2.md | 34 | Gérondif and après avoir | rewritten |
| B2.md | 35 | Concession with bien que, même si, and malgré | rewritten |
| B2.md | 36 | Cause and consequence | rewritten |
| B2.md | 37 | Nominalization with le manque de and la hausse de | rewritten |
| B2.md | 38 | Reported speech with a past reporting verb | rewritten |
| B2.md | 39 | Register for TEF writing | rewritten |
| B2.md | 33 | The third si pattern | rewritten |
| B2.md | 29 | Connectors by function | rewritten |

Changes to grammar_week_map.md: the lines for weeks 2, 4, 9 and 29 each gained one or two sentences. The original sentence and the dates in each line are unchanged. No other line changed.

## 4. How the session worked, and what the user expects

- At most 3 lessons per reply. Each lesson goes in its own fenced code block, labeled with the heading it replaces.
- After each chunk, print the self-check from RULES.md as a short list, then end with a NEXT: line that names the exact next chunk. Wait for the user.
- English is plain American English. No em dashes, no semicolons, no metaphors.
- Format follows the attached files. A1 and A2 lessons write Mistakes as one paragraph. B1 and B2 lessons write Mistakes as a numbered list, and practice prompts are English sentences.
- All grammar lessons use fill-in, translation or production items. There are no multiple-choice items yet, so the running answer-letter tally is 0 of 0. The multiple-choice rules in RULES.md start to matter when the work moves to reading and listening texts.
- The user prefers work that separates checked facts from assumptions. Mark what you could not confirm as UNVERIFIED.

## 5. Gating policy applied in the session

What each week makes available, beyond the plain reading of the map:

- Week 2: à plus la or l'. Adjective agreement and position. De in place of des before a plural adjective. C'est and ce sont (new lesson).
- Week 3: ne...pas, including pas de, which the negation lesson teaches in its Rule.
- Week 4: finir and vendre as the models for regular -ir and -re verbs.
- Week 5: notre, nos, votre, vos, leur, leurs (new lesson).
- Week 6: au and aux.
- Week 9: cet, combien, quel. The present of venir, voir, devoir, savoir, dire, lire, écrire, mettre, partir and sortir (new lesson).
- Week 11: the irregular participles fait, pris, vu, bu, écrit, lu, dit, mis, ouvert, eu, été.
- Week 12: participles for the être verbs, and rows for singular vous.
- Week 13: il pleuvait, il neigeait, mangeais.
- Week 14: the extra futur stems pourr-, voudr-, verr-, devr-, enverr-, faudr-, pleuvr-.
- Week 16: the stressed pronouns lui, elle, eux, elles after penser à and after de.
- Week 19: stressed moi and toi, and the imperative of être and avoir.
- Week 21: a pouvoir column, Pourriez-vous, j'aimerais.
- Week 24: je doute que.
- Week 25: a row for en.
- Week 28: a present table for dire, and demander si.
- Week 29: pourtant, or, en revanche, pour que, avant que, d'abord, ensuite, enfin, de plus, en effet, par exemple.
- Week 33: an aller column, j'aurais dû, j'aurais pu, and the fixed phrase si j'avais su.
- Week 34: après être plus a participle.
- Week 37: la baisse de, la lenteur de, la rareté de, next to le manque de and la hausse de.
- Week 38: the passé composé to plus-que-parfait shift, reported questions with si, reported commands with de plus an infinitive.

Forms that no lesson teaches. Do not use them in examples or answer keys:

- The present of connaître, boire and envoyer.
- The accent change in acheter, préférer, espérer, inquiéter and peser.
- The y to i change in payer.
- The double l in the futur of appeler.
- Se souvenir, the participle reçu, and alors.

Rules the session applied on top of RULES.md:

- An answer must not repeat an example, a table row, the Rule or a Mistakes sentence, and it must not be an example with one word swapped.
- A sentence must not appear in two lessons.
- The lessons written before the three new A1 lessons avoid c'est, notre, votre, leur and the week 9 verbs. That is stricter than the map now requires. It is still valid.

## 6. What was verified, and what was not

Verified in the session:

- 4 January 2027, 11 January 2027, 8 February 2027, 1 March 2027 and 19 July 2027 are Mondays.
- The official CCI Paris Île-de-France advice page for writing section B was read on 14 December 2026: https://www.lefrancaisdesaffaires.fr/largumentation-preparer-la-section-b-de-lexpression-ecrite-du-tef/ . It is dated 23 June 2020. It lists fit with the topic among the evaluation criteria. It says evaluators do not count long generic introductions and conclusions. The lessons for weeks 29 (B1) and 39 paraphrase it and give the URL.
- Every lesson in curriculum/ has 8 examples, 10 practice items and 10 answers. The checker confirms this.
- The checker finds no gated form in any example or answer key.

UNVERIFIED:

- The same CCI page says section B does not have to be a letter, and that a formal letter layout earns no points. This conflicts with "a letter to a newspaper" in RULES.md. The user has seen this note and has not ruled on it. Whether the 2020 page is still current is not confirmed.
- Vocabulary was never checked against a vocabulary schedule, because none was attached.
- The titles and week numbers of the three new lessons were chosen in the session. The user then asked for the matching map lines, which suggests acceptance, but did not confirm them in words.
- The files in curriculum/ were assembled from the session's draft files. Those drafts were the source of the code blocks shown in chat. The early chunks were not compared again with the chat text. If the user edited a lesson by hand after pasting it, that edit is not here.
- The six A1 lessons marked "original, not rewritten" pass the checker. The session record does not show a line-by-line review of their French.
- No native speaker has reviewed any lesson.

Corrections to statements made in the session:

- Late in the session, the self-checks said the stressed pronoun eux is taught nowhere. That was wrong. The week 16 lesson "Y and en" teaches à eux and d'eux in its Rule. The answers that use eux in weeks 16 and 18 are valid. The change from "chez eux" to "à la maison" in "The third si pattern" was not needed, and it does no harm.

## 7. Checker results at handoff

The checker reports 12 flags, all in A1.md. None is a gating error.

```
A1.md | week  1 | Tu and vous, and s'appeler | ex 8, practice 10, answers 10, mistakes paragraph | 1 FLAG(S)
      - answer found in Rule, Table or Mistakes: Vous êtes en retard.
A1.md | week  5 | Possessive adjectives mon, ma, mes, ton, ta, tes, son, sa, ses | ex 8, practice 10, answers 10, mistakes paragraph | 1 FLAG(S)
      - duplicate answers
A1.md | week  2 | Adjective agreement and position | ex 8, practice 10, answers 10, mistakes paragraph | 2 FLAG(S)
      - answer found in Rule, Table or Mistakes: La soupe est bonne.
      - answer found in Rule, Table or Mistakes: Les filles sont sportives.
A1.md | week  4 | Aimer plus an infinitive | ex 8, practice 10, answers 10, mistakes paragraph | 2 FLAG(S)
      - answer found in Rule, Table or Mistakes: Nous aimons voyager.
      - answer found in Rule, Table or Mistakes: Elle aime chanter.
A1.md | week  5 | Plural nouns | ex 8, practice 10, answers 10, mistakes paragraph | 4 FLAG(S)
      - answer found in Rule, Table or Mistakes: Un fils, des fils.
      - answer found in Rule, Table or Mistakes: Un gâteau, des gâteaux.
      - answer found in Rule, Table or Mistakes: Un journal, des journaux.
      - answer repeats a sentence from 'Gender and the definite articles' (week 2): Les enfants sont ici.
A1.md | week  6 | Time and dates | ex 8, practice 10, answers 10, mistakes paragraph | 1 FLAG(S)
      - answer found in Rule, Table or Mistakes: Je travaille le lundi.
A1.md | week  8 | The weather | ex 8, practice 10, answers 10, mistakes paragraph | 1 FLAG(S)
      - answer found in Rule, Table or Mistakes: Il y a du vent.
```

What they mean:

- Nine answers in five A1 lessons repeat wording from that lesson's Rule, Table or Mistakes. These five lessons come from the first two chunks of the session, before the stricter no-repeat rule was applied. The lessons are Adjective agreement and position, Aimer plus an infinitive, Plural nouns, Time and dates, and The weather.
- "Tu and vous, and s'appeler" has an answer that matches a table row except for the name in front, and answers 2 and 7 are nearly the same sentence.
- "Plural nouns" reuses "Les enfants sont ici." from "Gender and the definite articles".
- The mon, ton, son lesson has two identical answers on purpose. Items 7 and 8 show that her father and his father are both son père.

The checker is a regex heuristic. A clean run does not prove the French is correct.

## 8. Open items and candidate next steps

The user chose item 1 as the first task on 14 December 2026. The other items are not decided. Ask before you start any of them.

1. First task, chosen by the user. Consistency pass on the six flagged A1 lessons, so no answer repeats a Rule, Table or Mistakes sentence, no two answers in a lesson are nearly the same, and no sentence appears in two lessons. The lessons are Tu and vous, and s'appeler (week 1), Adjective agreement and position (week 2), Aimer plus an infinitive (week 4), Plural nouns (week 5), Time and dates (week 6), and The weather (week 8). Leave the two identical answers in the mon, ton, son lesson, because they are there on purpose. Each new answer may use only forms from its own week or earlier.
2. Line-by-line review of the six A1 lessons that were not rewritten: Gender and the definite articles, Aller, faire, and prendre, Possessive adjectives mon to ses, À versus en for transport, Near future and the partitive, Reflexive verbs in the present.
3. A decision on the forms taught nowhere (section 5). Either write a lesson for them, with a week from the user, or keep them banned.
4. A decision on the letter question for writing section B (section 6).
5. Cosmetic: the number of Mistakes items in B1 and B2 lessons runs from 4 to 6. Most have 5.
6. The next step of the curriculum after grammar. RULES.md covers reading and listening texts with multiple-choice items and writing samples. Those files were never attached to this session. Ask the user for them.

## 9. How to continue safely

1. Read RULES.md. Follow it for every reply.
2. Edit only files in curriculum/. Keep original/ untouched so the diff stays meaningful.
3. After any edit, run `python3 tools/check_lessons.py curriculum/A1.md curriculum/A2.md curriculum/B1.md curriculum/B2.md` and report the result in the self-check.
4. If you teach a new form, add it to the map line for that week and to the GATES list in the checker.
5. Keep lessons/ in step with curriculum/, or delete lessons/ and say so.
