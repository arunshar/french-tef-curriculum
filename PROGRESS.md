# Progress log

Last updated 15 December 2026. Nothing here is pushed unless the git log on origin says so.

## Done

- **Grammar syllabus (curriculum/ and lessons/):** 51 lessons. The six flagged A1 lessons are fixed, the six untouched A1 lessons are reviewed, and no answer is within one word of an example. Every B1 and B2 lesson has 5 Mistakes items. `python3 tools/check_lessons.py curriculum/A1.md curriculum/A2.md curriculum/B1.md curriculum/B2.md` reports 1 flag, the identical answers in the mon, ton, son lesson, which are on purpose.
- **Texts (texts/):** 40 listening scripts and 40 reading passages, 520 multiple-choice items, rebuilt under RULES.md. `python3 tools/check_french_packet.py texts` reports 0 FAIL and 0 WARN.
  - Keys are placed by a seeded shuffle in `tools/assemble_texts.py` from the JSON in `texts/source/`. Running it reproduces the four files exactly.
  - `tools/selfcheck_chunk.py` checks a chunk JSON before assembly.
  - Each chunk went through write, verify and revise passes. A second review had 8 agents answer all 520 items blind, with no key (520 of 520 matched the key), and 8 agents proofread the French (12 of 15 proposed fixes applied, 3 judged not to be errors).

## Not done

- No native speaker has reviewed any lesson or text. The vocabulary has no schedule to check against (UNVERIFIED).
- The eight full mock tests (reading 40 and listening 40 each, writing, speaking) and the TEF task bank (25 prompts per task with B1 and B2 samples) are not rebuilt.
- Original files are in original/ and original/texts/ for the diff.
