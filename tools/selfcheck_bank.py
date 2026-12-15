#!/usr/bin/env python3
"""Self-check for task-bank chunk JSON: python3 bank_selfcheck.py FILE.json
Prompts file: {"chunk","task":"WA|WB|SA|SB","prompts":[...]}
Samples file: {"chunk","task","samples":[{"num","level":"B1|B2",...}]}"""
import json,re,sys,collections
d=json.load(open(sys.argv[1],encoding="utf-8")); task=d["task"]; bad=[]
def words(s): return len(re.findall(r"[\wÀ-ÿ'’-]+",s))
def norm(s): return re.sub(r"[«»\"“”.,;:!?()]"," ",s.lower().replace("’","'")).split()
def run(a,b):
    a,b=norm(a),norm(b)
    for n in range(min(len(a),12),5,-1):
        g={tuple(b[i:i+n]) for i in range(len(b)-n+1)}
        if any(tuple(a[i:i+n]) in g for i in range(len(a)-n+1)): return n
    return 0
INDIRECT=re.compile(r"Pourriez-vous|Pouvez-vous|J'aimerais savoir|Serait-il possible|Je voudrais savoir|Auriez-vous|Sauriez-vous|J'aurais voulu|Je me demande|Est-ce que vous pourriez",re.I)
if "prompts" in d:
    P=d["prompts"]; print(task,"prompts",len(P))
    nums=[p["num"] for p in P]
    if len(set(nums))!=len(nums): bad.append("duplicate prompt numbers")
    topics=collections.Counter(p["topic"].lower() for p in P)
    if len(topics)<8: bad.append(f"only {len(topics)} distinct topics")
    for p in P:
        if "—" in json.dumps(p,ensure_ascii=False): bad.append(f"prompt {p['num']}: em dash")
        if task=="WA":
            w=words(p["opening"]); 
            if not 35<=w<=110 or "title" not in p: bad.append(f"WA {p['num']}: opening {w} words or no title")
        if task=="WB" and not re.search(r"«.+»",p["statement"]): bad.append(f"WB {p['num']}: statement not in guillemets")
        if task=="SA" and words(p["ad"])<40: bad.append(f"SA {p['num']}: ad too short")
        if task=="SB" and words(p["document"])<45: bad.append(f"SB {p['num']}: document too short")
else:
    S=d["samples"]; print(task,"samples",len(S))
    by=collections.defaultdict(set)
    for x in S:
        by[x["num"]].add(x["level"])
        t=x["text"] if "text" in x else (x.get("salutation","")+"\n"+x["body"]+"\n"+x.get("closing","")); lv=x["level"]; n=x["num"]
        for mv in x.get("moves",[]):
            if mv["quote"] not in t: bad.append(f"{task}{n}{lv}: move quote not in the text: {mv['quote'][:40]}")
        if len(x.get("moves",[]))<4: bad.append(f"{task}{n}{lv}: fewer than 4 moves")
        if "—" in json.dumps(x,ensure_ascii=False): bad.append(f"{task}{n}{lv}: em dash")
        if task=="WA":
            paras=[q for q in re.split(r"\n\s*\n",t.strip()) if q.strip()]; w=words(t)
            lo,hi=((85,140) if lv=="B1" else (140,230))
            if len(paras)<(2 if lv=="B1" else 3): bad.append(f"WA{n}{lv}: {len(paras)} paragraphs")
            if not lo<=w<=hi: bad.append(f"WA{n}{lv}: {w} words, want {lo}-{hi}")
            if x.get("opening") and run(t,x["opening"])>=6: bad.append(f"WA{n}{lv}: copies the opening")
        if task=="WB":
            body=x["body"]; w=words(body)
            lo,hi=((120,185) if lv=="B1" else (200,300))
            if not lo<=w<=hi: bad.append(f"WB{n}{lv}: body {w} words, want {lo}-{hi}")
            if x.get("arguments",0)<3: bad.append(f"WB{n}{lv}: fewer than 3 arguments declared")
        if task=="SA":
            cand=[l for l in t.split("\n") if l.startswith("Candidat")]
            q=sum(l.count("?") for l in cand); ind=sum(len(INDIRECT.findall(l)) for l in cand)
            if q<(6 if lv=="B1" else 8): bad.append(f"SA{n}{lv}: only {q} candidate questions")
            if lv=="B2" and ind<4: bad.append(f"SA{n}B2: only {ind} indirect or conditional questions")
            if re.search(r"\btu\b|\bt'",t,re.I) : bad.append(f"SA{n}{lv}: uses tu in a formal call")
            if not re.search(r"précis|clarifi|répéter|pardon|c'est-à-dire|vous voulez dire",t,re.I): bad.append(f"SA{n}{lv}: no clarification request")
        if task=="SB":
            cand=" ".join(l for l in t.split("\n") if l.startswith("Candidat")); w=words(cand)
            lo=250 if lv=="B1" else 450
            if w<lo: bad.append(f"SB{n}{lv}: candidate speaks {w} words, want {lo}+")
            obj=sum(1 for l in t.split("\n") if l.startswith("Ami"))
            if obj<2: bad.append(f"SB{n}{lv}: {obj} friend turns, want 2+ objections")
            if not re.search(r"\btu\b|\bt'|\bton\b|\bta\b|\btes\b",cand,re.I): bad.append(f"SB{n}{lv}: no tu in an informal conversation")
    for n,l in by.items():
        if l!={"B1","B2"}: bad.append(f"sample {n}: levels {sorted(l)}, need B1 and B2")
print("\n".join("PROBLEM "+b for b in bad) or "BANK SELFCHECK OK"); sys.exit(1 if bad else 0)
