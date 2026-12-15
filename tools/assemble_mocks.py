#!/usr/bin/env python3
"""Assemble the 8 mock papers and the task-bank files from chunk JSON.
Usage: python3 assemble_mocks.py   (reads texts/source/, writes texts/07_FULL_MOCK_TESTS/ and texts/06_TEF_TASK_BANK/)
Also writes a combined checker copy to MOCK_CHECK_DIR when set in the environment."""
import json, os, re, random, math
REPO=os.path.expanduser("~/code/french-tef-curriculum"); SRC=f"{REPO}/texts/source"
OUT7=f"{REPO}/texts/07_FULL_MOCK_TESTS"; OUT6=f"{REPO}/texts/06_TEF_TASK_BANK"
CHK=os.environ.get("MOCK_CHECK_DIR")
os.makedirs(OUT7,exist_ok=True); os.makedirs(OUT6,exist_ok=True)
def jl(name): return json.load(open(f"{SRC}/{name}_final.json",encoding="utf-8"))
def seq_ok(seq):
    n=len(seq)
    for p in range(2,9):
        if sum(seq[i]==seq[i-p] for i in range(p,n))/(n-p)>0.38: return False
    if max(len(m.group(0)) for m in re.finditer(r"(.)\1*","".join(seq)))>3: return False
    for step in range(1,5):
        if sum(seq[i]=="ABCD"[(i//step)%4] for i in range(n))/n>0.40: return False
    return True
# ---------------- bank ----------------
TASKS={"SA":("Speaking section A","speaking-a.md"),"SB":("Speaking section B","speaking-b.md"),"WA":("Writing section A","writing-a.md"),"WB":("Writing section B","writing-b.md")}
bank={}
for t in TASKS:
    P=jl(f"{t}_prompts")["prompts"]; S=jl(f"{t}_s1")["samples"]+jl(f"{t}_s2")["samples"]
    bank[t]=(sorted(P,key=lambda p:p["num"]),S)
def prompt_block(t,p):
    if t=="SA": return f"**Advertisement you read:**\n\n{p['ad']}\n\n**Task:** You telephone to get more information. Formal register (vous). About ten questions, at least one clarification request. 5 minutes. Record yourself.\n"
    if t=="SB": return f"**Document:**\n\n{p['document']}\n\n**Task:** Present this document to a friend (tu) and convince the friend to take part. Expect objections and answer them. 10 minutes. Record yourself.\n\n**For your partner or tutor, who plays the friend:** raise these two objections in your own words.\n"+"".join(f"\n- {o}" for o in p["objections"])+"\n"
    if t=="WA": return f"**Article opening:**\n\n**{p['title']}**\n\n{p['opening']}\n\n**Task:** Continue the article. Write at least 80 words in several paragraphs. 25 minutes.\n"
    if t=="WB": return f"**Statement in the newspaper:**\n\n{p['statement']}\n\n**Task:** Answer in an argumentative text. A letter to the newspaper is fine but not required, and a letter layout earns no points. Take a clear position and give at least three arguments. At least 200 words. 35 minutes.\n"
def sample_block(t,s):
    lab="B1 sample (not yet enough for NCLC 7)" if s["level"]=="B1" else "B2 sample (a strong answer)"
    if t=="WB":
        body=s["body"].strip(); txt=((s.get("salutation") or "").strip()+"\n\n" if (s.get("salutation") or "").strip() else "")+body+(("\n\n"+s["closing"].strip()) if (s.get("closing") or "").strip() else "")
    else: txt=s["text"].strip()
    if t in("SA","SB"): txt="\n\n".join(l for l in txt.split("\n") if l.strip())
    mv="\n".join(f"- {m['move']}: \"{m['quote']}\"" for m in s["moves"])
    return f"#### {lab}\n\n{txt}\n\n**Moves:**\n\n{mv}\n"
for t,(label,fname) in TASKS.items():
    P,S=bank[t]; out=[f"# {label}: 25 prompts, with model samples for prompts 1 to 10\n\nThese prompts and samples are original practice material, not official TEF, TCF or CCI items. Names, prices and phone numbers are fictional. Prompts 11 to 18 are used in the full mock tests, so keep them fresh. Use RUBRIC.md to mark your own answer, and have a tutor mark it as well.\n"]
    for p in P:
        out.append(f"## Prompt {p['num']:02d}"+(f". {p['title']}" if p.get('title') else "")+f"\n\n**Topic:** {p['topic']}\n\n"+prompt_block(t,p))
        for lv in ("B1","B2"):
            for s in S:
                if s["num"]==p["num"] and s["level"]==lv: out.append(sample_block(t,s))
    open(f"{OUT6}/{fname}","w",encoding="utf-8").write("\n".join(out)+"\n")
# ---------------- rubric ----------------
OFF={ "speaking":{10:(393,450),9:(371,392),8:(349,370),7:(310,348),6:(271,309),5:(226,270),4:(181,225)},
      "listening":{10:(316,360),9:(298,315),8:(280,297),7:(249,279),6:(217,248),5:(181,216),4:(145,180)},
      "reading":{10:(263,300),9:(248,262),8:(233,247),7:(207,232),6:(181,206),5:(151,180),4:(121,150)},
      "writing":{10:(393,450),9:(371,392),8:(349,370),7:(310,348),6:(271,309),5:(226,270),4:(181,225)}}
MAXS={"reading":300,"listening":360,"writing":450,"speaking":450}
def band(skill,score):
    for n in range(10,3,-1):
        lo,hi=OFF[skill][n]
        if score>=lo: return f"NCLC {n}" if n<10 else "NCLC 10"
    return "below NCLC 4"
def est(skill,raw): return round(MAXS[skill]*raw/40)
rub=["# Self-marking rubric for writing and speaking\n","This rubric follows the two families of criteria that CCI Paris Ile-de-France publishes for the TEF: the quality and effectiveness of the text or speech, and the richness and control of the language. CCI does not publish the full band-by-band grid for TEF Canada, so the descriptors below are this packet's own planning scale. They are not official. Mark yourself, then ask a tutor to mark the same answer, and trust the lower mark.\n",
"## How to score\n","Give each family a mark from 0 to 6 and add them for a total out of 12. Convert with the table at the end. Apply the caps first.\n",
"## Family 1: quality and effectiveness (0 to 6)\n","- **6:** The answer fits the task and the situation fully. The organization is clear without announcing itself. Every point is developed with a detail, an example or a consequence, and the answer qualifies a point where it should (a concession, a condition, a nuance).\n- **5:** The answer fits the task. The organization is clear. Most points are developed.\n- **4:** The answer fits with minor gaps. The organization is visible. Some points are developed and others are only stated.\n- **3:** The answer fits in part. Points are stated, not developed. The reader or listener sometimes has to guess.\n- **2:** Weak fit with the task. The organization is hard to follow. The answer is short.\n- **1:** The answer barely addresses the task.\n- **0:** Off topic, or nothing to mark.\n",
"## Family 2: richness and control of the language (0 to 6)\n","- **6:** Wide, precise vocabulary. Varied and complex structures (relative clauses, subjunctive, conditional, passive, reported speech) used correctly. Errors are rare and never hinder meaning. Speaking: clear pronunciation and natural rhythm.\n- **5:** Good range. Complex structures appear and are mostly correct. Occasional errors.\n- **4:** Adequate range. Complex structures often contain errors, but the meaning stays clear. Speaking: some pronunciation slips.\n- **3:** Limited range. Mostly simple sentences. Frequent errors in tense, agreement or word choice.\n- **2:** Very limited range. Errors often hinder meaning.\n- **1:** Isolated words and phrases.\n- **0:** Nothing to mark.\n",
"## Caps (apply before you add)\n","- **Memorized text:** If you recited a prepared introduction, conclusion or whole answer, mark family 1 at 3 or lower. CCI says generic introductions and conclusions are ignored, and the French center FEI scores a memorized text at the lowest level.\n- **Too short:** Writing A under 80 words, or writing B under 200 words, caps the total at 6.\n- **Task not done:** Writing B with fewer than three arguments, or speaking with fewer than eight questions in section A, caps family 1 at 4. In speaking B, not answering an objection caps family 1 at 4.\n- **Time not used:** In speaking, stopping before 80 percent of the time caps family 1 at 4.\n",
"## Convert to an estimated old-scale score\n","Estimated old-scale score = 450 x total / 12. This is a planning estimate, not an official conversion. NCLC 7 on writing and speaking starts at 310, which is 9 points out of 12 (337 estimated). Self-marking runs high, so treat 10 points or more, confirmed by a tutor, as safe, and 9 as borderline.\n","| Total /12 | Estimated old-scale score | Official NCLC band for that score |\n|---|---|---|\n"]
for pts in range(0,13): sc=round(450*pts/12); rub.append(f"| {pts} | {sc} | {band('writing',sc)} |\n")
open(f"{OUT6}/RUBRIC.md","w",encoding="utf-8").write("".join(rub))
readme=["# TEF Canada task bank\n\nFour tasks, 25 original prompts each, and model samples at B1 and B2 for prompts 1 to 10 of each task. A B1 sample shows what is not yet enough for NCLC 7. A B2 sample shows what a strong answer does. Each sample lists its moves, so you can see what every part is for.\n\n| File | Task | Time | What the candidate does |\n|---|---|---|---|\n| speaking-a.md | Speaking A | 5 minutes | Telephone about an advertisement, formal, about ten questions, one clarification |\n| speaking-b.md | Speaking B | 10 minutes | Informal conversation: present a document and convince a friend, answering objections |\n| writing-a.md | Writing A | 25 minutes | Continue a newspaper article, 80 words or more, several paragraphs |\n| writing-b.md | Writing B | 35 minutes | Argumentative text answering a statement, 200 words or more, three arguments |\n\n**How to use it:** Study the samples for prompts 1 to 10 in the order B1, then B2, and compare the moves. Then write or record your own answer to prompts 11 to 25 under time, and mark it with RUBRIC.md. Prompts 11 to 18 are reserved for the eight full mock tests.\n\n**What the official pages say:** CCI Paris Ile-de-France publishes the task shapes and two criteria families (see RUBRIC.md). Check the current pages before the sitting, because the TEF Canada format and the IRCC score table can change.\n"]
open(f"{OUT6}/README.md","w",encoding="utf-8").write("".join(readme))
# ---------------- mocks ----------------
LV={1:"A2 and B1",2:"A2 and B1",3:"B1",4:"B1",5:"B1",6:"B1 and B2",7:"B1 and B2",8:"B2"}
WK={1:25,2:28,3:32,4:35,5:38,6:41,7:44,8:46}
def items_of(chunk):
    return [(t,q) for t in chunk["texts"] for q in t["questions"]]
def render_mock(m):
    R=jl(f"M{m}R"); L=jl(f"M{m}L")
    its=items_of(R)+items_of(L); n=len(its); assert n==80,(m,n)
    base=list("ABCD"*20)
    for seed in range(1,200000):
        rr=random.Random(m*1000+seed); s=base[:]; rr.shuffle(s)
        if seq_ok(s): break
    else: raise SystemExit("no seed")
    rr=random.Random(m*77+seed); k=0
    def qlines(q,num):
        nonlocal k
        L_=s[k]; k+=1; d=q["distractors"][:]; rr.shuffle(d); it=iter(d)
        o={x:(q["key"] if x==L_ else next(it)) for x in "ABCD"}
        return f"{num}. {q['stem'].strip()}\n"+"\n".join(f"{x}. {o[x]}" for x in "ABCD")+"\n", f"{num}. {L_}. {q['key']}. {q['reason'].strip()}"
    sit=[f"# Mock {m}\n\n**Level:** {LV[m]}\n**Schedule week:** {WK[m]}\n**One sitting, in this order:** reading 60 minutes, listening 40, writing 60 (A 25 minutes, B 35), speaking 15 (A 5, B 10). Take one short break before writing if you need it.\n**You need:** a timer, a partner or a text-to-speech voice for the listening scripts (in mock-0{m}-scripts.md), and a recorder for speaking.\n**Do not open** the scripts file or the key file until the sitting is over.\n"]
    scripts=[f"# Mock {m}: listening scripts\n\nPlay or read each script once, in order. Before each script, read its five questions for about 30 seconds. Answer after the script ends. Do not replay.\n"]
    keys=[f"# Mock {m}: answer key\n\nReading is questions 1 to 40. Listening is questions 41 to 80. Score with SCORING.md. Open this only after the whole sitting.\n"]
    comb_sit=list(sit); comb_keys=[]
    num=0; sit.append("## Reading (60 minutes, questions 1 to 40)\n"); comb_sit.append("## Reading (60 minutes, questions 1 to 40)\n")
    for t in R["texts"]:
        h=f"### Text {t['num']}. {t['title']}\n\n{t['body'].strip()}\n"; sit.append(h); comb_sit.append(h)
        for q in t["questions"]:
            num+=1; ql,al=qlines(q,num); sit.append(ql); comb_sit.append(ql); keys.append(al); comb_keys.append(al)
    sit.append("## Listening (40 minutes, questions 41 to 80)\n\nPlay each script once, in order.\n"); comb_sit.append("## Listening (40 minutes, questions 41 to 80)\n")
    for t in L["texts"]:
        sit.append(f"### Script {t['num']}\n"); comb_sit.append(f"### Script {t['num']}. {t['title']}\n\n{t['body'].strip()}\n")
        scripts.append(f"## Script {t['num']}. {t['title']}\n\n**Type:** {t['kind'].lower()}\n**Read-aloud note:** {t['note']}\n\n{t['body'].strip()}\n")
        for q in t["questions"]:
            num+=1; ql,al=qlines(q,num); sit.append(ql); comb_sit.append(ql); keys.append(al); comb_keys.append(al)
    pa=bank["WA"][0][10+m-1]; pb=bank["WB"][0][10+m-1]; sa=bank["SA"][0][10+m-1]; sb=bank["SB"][0][10+m-1]
    w=["## Writing (60 minutes)\n",f"### Writing A (25 minutes)\n\n{prompt_block('WA',pa)}",f"### Writing B (35 minutes)\n\n{prompt_block('WB',pb)}","## Speaking (15 minutes)\n",f"### Speaking A (5 minutes)\n\n{prompt_block('SA',sa)}",f"### Speaking B (10 minutes)\n\n{prompt_block('SB',sb).split('**For your partner')[0]}","The objections for the friend are in speaking-b.md, prompt %02d, for a partner or tutor. Do not read them before you speak.\n"%(10+m)]
    sit+=w; comb_sit+=w
    open(f"{OUT7}/mock-0{m}.md","w",encoding="utf-8").write("\n".join(sit)+"\n")
    open(f"{OUT7}/mock-0{m}-scripts.md","w",encoding="utf-8").write("\n".join(scripts)+"\n")
    open(f"{OUT7}/mock-0{m}-key.md","w",encoding="utf-8").write("\n".join(keys)+"\n")
    if CHK:
        os.makedirs(f"{CHK}/07_FULL_MOCK_TESTS",exist_ok=True)
        open(f"{CHK}/07_FULL_MOCK_TESTS/mock-0{m}.md","w",encoding="utf-8").write("\n".join(comb_sit)+"\n\n## Answer key\n\n"+"\n".join(comb_keys)+"\n")
    return seed
for m in range(1,9): print("mock",m,"seed",render_mock(m))
# ---------------- scoring + readme ----------------
sc=["# Scoring the mock tests\n\n**Everything here is a planning estimate.** The real TEF scores reading and listening on a scale that adjusts for the difficulty of the form. This packet has no official raw-to-score table, so it uses a simple proportional scale: estimated old-scale score = maximum score x raw / 40, with a maximum of 300 for reading and 360 for listening. The band is then read from the official IRCC table for TEF Canada (the \"Equivalence ancien score\" column, canada.ca language test page dated 16 October 2026). Never enter an estimate in an Express Entry profile.\n\n## Reading and listening: raw to estimate\n\n| Raw /40 | Reading estimate | Reading band | Listening estimate | Listening band |\n|---|---|---|---|---|\n"]
for raw in range(40,-1,-1): r=est("reading",raw); l=est("listening",raw); sc.append(f"| {raw} | {r} | {band('reading',r)} | {l} | {band('listening',l)} |\n")
sc.append("\n**Booking gate:** Raw 29 or more on both reading and listening estimates 218 and 261, which clears the plan's mock targets of 215 and 260. Mocks are written by this packet and may run easier or harder than the real test, so use two mocks in a row at 29 or more, not one.\n\n## Writing and speaking\n\nMark with the rubric in `../06_TEF_TASK_BANK/RUBRIC.md`, convert the total out of 12 with its table, and have a tutor confirm. The booking gate for each productive skill is 10 or more out of 12, confirmed by a tutor, on two mocks in a row. A single ability under NCLC 7 loses the 50 French bonus points and the category, so the weakest skill decides.\n\n## Score sheet\n\nCopy this into your tracker for each sitting.\n\n```text\nMock number:\nDate:\nReading raw /40:\nReading estimate and band:\nListening raw /40:\nListening estimate and band:\nWriting total /12 (self, tutor):\nSpeaking total /12 (self, tutor):\nWeakest skill:\nBooking gate met (two mocks in a row):\n```\n")
open(f"{OUT7}/SCORING.md","w",encoding="utf-8").write("".join(sc))
rd=["# Full mock tests\n\nEight original sittings. Each has 40 reading questions in 8 texts and 40 listening questions in 8 scripts, plus the four productive tasks. Every text and question is new: none comes from the practice texts in `04_` and `05_`, and no mock reuses another mock's items. Mock 1 is the easiest and mock 8 the hardest.\n\n| Mock | Level | Planned week | Notes |\n|---|---|---|---|\n"]
notes={1:"First full sitting.",2:"",3:"",4:"",5:"",6:"Mixed B1 and B2.",7:"Mostly B2.",8:"Full B2 with many inference items."}
for m in range(1,9): rd.append(f"| {m} | {LV[m]} | {WK[m]} | {notes[m]} |\n")
rd.append("\nFiles per mock: `mock-0N.md` is the paper (read this), `mock-0N-scripts.md` holds the listening scripts for a partner or a text-to-speech voice, and `mock-0N-key.md` is the answer key. Writing and speaking use prompts 11 to 18 of the task bank. Score with `SCORING.md`.\n\n**How to sit:** One sitting. Reading 60 minutes, listening 40 (each script once), writing 60 (A 25, B 35), speaking 15 (A 5, B 10). Do not open the scripts or the key until the sitting is over.\n")
open(f"{OUT7}/README.md","w",encoding="utf-8").write("".join(rd))
print("done")
