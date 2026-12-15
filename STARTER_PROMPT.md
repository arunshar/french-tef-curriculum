# Starter prompt for Claude Code

Paste everything in the block below as your first message in Claude Code.

```text
You are taking over a French curriculum project from an earlier session in another tool. Everything from that session is in a private GitHub repository. Do the steps below in order.

1. Fetch the work.
   - If the current folder is not already the repository, run: gh repo clone arunshar/french-tef-curriculum
   - Then work inside french-tef-curriculum.

2. Read before you do anything else.
   - Read HANDOFF.md in full. It lists what was done, what was verified, what is UNVERIFIED, and the open items.
   - Read RULES.md in full. These are my editor rules. They are binding for every reply in this project, including the limits per reply, the self-check, the NEXT: line, and the style rules for English.
   - Skim curriculum/grammar_week_map.md, then curriculum/A1.md.

3. Confirm the state.
   - Run: python3 tools/check_lessons.py curriculum/A1.md curriculum/A2.md curriculum/B1.md curriculum/B2.md
   - Compare the output with CHECK_REPORT.txt. It should show 12 flags, all in A1.md. If it does not match, stop and tell me what differs.

4. Report back in a short list, before any edit.
   - How many lessons are in each file, and how many were rewritten, added, or left as I wrote them.
   - The 12 flags in one line each.
   - The items HANDOFF.md marks UNVERIFIED.

5. Ask me the next-step questions, then wait for my answers. Do not edit a file until I answer.
   - Confirm the first task. I already chose it: fix the six flagged A1 lessons named in HANDOFF.md section 8, item 1.
   - Ask whether I want each rewritten lesson printed in chat as a fenced block, written straight into curriculum/A1.md, or both.
   - Ask which open item from HANDOFF.md section 8 comes after the first task.
   - Ask for my decision on the forms that no lesson teaches (HANDOFF.md section 5).
   - Ask for my decision on the letter question for writing section B (HANDOFF.md section 6).
   - Ask me to confirm the titles and week numbers of the three new A1 lessons.

6. When I confirm the first task, work like this.
   - At most 3 lessons per reply.
   - Change only what the flag requires: the answer, its practice item, and an example or table row only if there is no other way. Keep everything else in the lesson word for word.
   - Every new French sentence may use only forms taught in that lesson's week or earlier. HANDOFF.md section 5 lists what each week makes available and which forms are banned.
   - Edit files in curriculum/ only. Never edit original/. Keep lessons/ in step with curriculum/.
   - After each chunk, run the checker again and print the self-check from RULES.md, including the French sentences you are less than sure of. End with NEXT: and the exact next chunk, then wait for me to type "continue".
   - Commit after each chunk with a message that names the lessons changed. Do not push unless I ask.

Rules that always apply: never invent a price, score, date, lesson title, URL or quotation. Mark anything you cannot confirm as UNVERIFIED. Write all teaching content yourself.
```

## If you prefer not to clone

Download the repository as a zip from GitHub, unzip it, open Claude Code in that folder, and delete step 1 from the prompt.
