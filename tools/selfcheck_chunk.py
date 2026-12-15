#!/usr/bin/env python3
"""Self-check for a chunk JSON: python3 selfcheck.py chunks/NAME_draft.json
Schema: {"chunk": str, "texts": [{"num","title","level","kind","topic","note","body",
 "questions":[{"stem","hint","key","distractors":[3],"reason","qtype"}]}]}"""
import json, re, sys, collections
EL = re.compile(r"(?<![-\w])(le|la|de|que|ne|je|me|te|se|ce|jusque|lorsque|puisque)\s+(?=[aeiouyàâäéèêëîïôöûüœ]|h(?!a(?:ll|ut|ss|ch|ine|nd|ïr|rd|mp|nche|bit|ie|ricot|bleur|sard)|â(?:te)|au(?:sse|t)|o(?:nte|rs|mard|ckey|llande)|é(?:ros)|u(?:it|tte|rl))[a-z])", re.I)
def norm(s):
    s=s.lower().replace("’","'"); s=re.sub(r"[«»\"“”.,;:!?()]"," ",s); return s.split()
def run(opt,src):
    o,s=norm(opt),norm(src)
    for n in range(len(o),0,-1):
        g={tuple(s[i:i+n]) for i in range(len(s)-n+1)}
        if any(tuple(o[i:i+n]) in g for i in range(len(o)-n+1)): return n
    return 0
d=json.load(open(sys.argv[1],encoding="utf-8")); T=d["texts"]
bad=[]; UL=US=V4=N=0
for t in T:
    lv=t["level"]; q=t["questions"]; n=len(q)
    want=d.get("qpt") or {"A1":6,"A2":6,"B1":7,"B2":7}[lv]
    if n!=want: bad.append(f"text {t['num']}: {n} questions, need {want}")
    nonfact=sum(1 for x in q if x["qtype"]!="fact")
    need=({"A1":0,"A2":1,"B1":2,"B2":3} if d.get("qpt")==5 else {"A1":0,"A2":1,"B1":3,"B2":4})[lv]
    if nonfact<need: bad.append(f"text {t['num']}: {nonfact} non-fact questions, need {need} at {lv}")
    if lv=="B2" and sum(1 for x in q if x["qtype"]=="fact")>2: bad.append(f"text {t['num']}: more than 2 fact questions at B2")
    stems=collections.Counter(" ".join(norm(x["stem"])) for x in q)
    if any(v>1 for v in stems.values()): bad.append(f"text {t['num']}: repeated stem")
    words=len(t["body"].split())
    lo,hi={"A1":(60,170),"A2":(110,260),"B1":(180,380),"B2":(250,470)}[lv]
    if not lo<=words<=hi: bad.append(f"text {t['num']}: {words} words, expected {lo}-{hi} at {lv}")
    for i,x in enumerate(q,1):
        opts=[x["key"]]+x["distractors"]
        if len(x["distractors"])!=3 or len({o.strip().lower() for o in opts})!=4: bad.append(f"text {t['num']} q{i}: options not 4 distinct")
        if (lv=="A1")!=bool(x["hint"].strip()): bad.append(f"text {t['num']} q{i}: hint must be present at A1 only")
        L=[len(o) for o in opts]; N+=1
        if L[0]==max(L) and L.count(max(L))==1: UL+=1
        if L[0]==min(L) and L.count(min(L))==1: US+=1
        r=run(x["key"],t["body"])
        if r>=4: V4+=1; bad.append(f"text {t['num']} q{i}: key shares a {r}-word run with the text: {x['key']}")
        if re.search(r"\b(le|la|les|de|des|du|que|qui|car|et|pour|avec|dans|sur|un|une|à|au|aux|en)\s*$", x["key"].strip().rstrip(".").lower()): bad.append(f"text {t['num']} q{i}: key ends on a dangling word: {x['key']}")
        for o in opts:
            if "—" in o or "—" in x["stem"]: bad.append(f"text {t['num']} q{i}: em dash")
    if "—" in t["body"] or ";" in t["body"] and False: bad.append(f"text {t['num']}: em dash in body")
    for m in EL.finditer(t["body"]+" "+" ".join(x["stem"]+" "+x["key"]+" "+" ".join(x["distractors"]) for x in q)):
        bad.append(f"text {t['num']}: elision? ...{m.group(0)}...")
print(f"{len(T)} texts, {N} items. key unique-longest {UL}/{N} = {100*UL/N:.0f}%, unique-shortest {US}/{N} = {100*US/N:.0f}%, 4-word-run keys {V4}/{N}")
if UL/N>0.25: bad.append("key is the unique longest option too often (cap 25%)")
if US/N>0.25: bad.append("key is the unique shortest option too often (cap 25%)")
if V4/N>0.05: bad.append("too many keys copy 4+ words from the text (cap 5%)")
kinds=collections.Counter(x["qtype"] for t in T for x in t["questions"]); print("qtypes",dict(kinds))
print("\n".join("PROBLEM "+b for b in bad) or "SELFCHECK OK"); sys.exit(1 if bad else 0)
