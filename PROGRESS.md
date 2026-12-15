# Progress log

Last updated 15 December 2026. Nothing here is pushed unless the git log on origin says so.

## Done

- **Grammar syllabus (curriculum/ and lessons/):** 51 lessons. The six flagged A1 lessons are fixed, the six untouched A1 lessons are reviewed, and no answer is within one word of an example. Every B1 and B2 lesson has 5 Mistakes items. `python3 tools/check_lessons.py curriculum/A1.md curriculum/A2.md curriculum/B1.md curriculum/B2.md` reports 1 flag, the identical answers in the mon, ton, son lesson, which are on purpose.
- **Texts (texts/):** 40 listening scripts and 40 reading passages, 520 multiple-choice items, rebuilt under RULES.md. `python3 tools/check_french_packet.py texts` reports 0 FAIL and 0 WARN.
  - Keys are placed by a seeded shuffle in `tools/assemble_texts.py` from the JSON in `texts/source/`. Running it reproduces the four files exactly.
  - `tools/selfcheck_chunk.py` checks a chunk JSON before assembly.
  - Each chunk went through write, verify and revise passes. A second review had 8 agents answer all 520 items blind, with no key (520 of 520 matched the key), and 8 agents proofread the French (12 of 15 proposed fixes applied, 3 judged not to be errors).

- **Full mock tests (texts/07_FULL_MOCK_TESTS/):** 8 original sittings. Each has 40 reading questions in 8 texts and 40 listening questions in 8 scripts, plus the four productive tasks (prompts 11 to 18 of the task bank). Files per mock: `mock-0N.md` (the paper), `mock-0N-scripts.md` (listening scripts for a partner or text-to-speech voice) and `mock-0N-key.md`. `SCORING.md` holds the raw-to-estimate tables, which are planning estimates only. 640 items in all. Mock 1 is A2 and B1, mocks 2 to 5 are B1, and mocks 6 to 8 move up to full B2.
  - The checker reads each mock by joining the paper, scripts and key: every mock has 20 of each answer letter, no key rotation, and the key is the longest option in 11 to 25 percent of items.
  - Two replacement texts were written after an overlap check found duplicate scenarios (a flu-vaccine FAQ and a permit-renewal FAQ).
- **TEF task bank (texts/06_TEF_TASK_BANK/):** 4 tasks, 25 original prompts each, B1 and B2 samples for prompts 1 to 10 with annotated moves, `RUBRIC.md` and a README. Each B2 sample is written to be a different answer from its B1 sample, not the same text made longer.
- **Review of the mocks and bank:** 16 agents solved all 640 mock items blind (640 of 640 matched the key; two items flagged as possibly having a second answer were fixed). 20 agents proofread the French and proposed 65 fixes (64 applied by script, 1 by hand, plus 2 manual item fixes). 8 agents rated all 80 bank samples blind: B1 samples averaged NCLC 4.7 to 5.6, and B2 samples 7.3 to 8.5. One weak B2 sample (speaking A, prompt 9) was rewritten and then rated NCLC 9 by two fresh raters. A final blind re-solve of all 16 mock files was run after the fixes.

## Not done

- No native speaker has reviewed any lesson, text, mock or sample. The vocabulary has no schedule to check against (UNVERIFIED).
- The raw-to-score conversions in `SCORING.md` and `RUBRIC.md` are this packet's own planning estimates. TEF scores adjust for difficulty and CCI does not publish its full grid.
- Original files are in original/ and original/texts/ for the diff.
