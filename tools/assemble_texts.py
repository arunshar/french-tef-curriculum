#!/usr/bin/env python3
"""Assemble the four text files from chunk JSON. Usage: python3 assemble.py [--parse-existing]"""
import json, os, re, random, sys, glob
REPO=os.path.expanduser("~/code/french-tef-curriculum"); G=os.path.dirname(os.path.abspath(__file__))
def parse_existing():
    p=f"{REPO}/texts/04_LISTENING_SCRIPTS_AND_QUESTIONS/scripts-01-20.md"
    t=open(p,encoding="utf-8").read(); texts=[]
    for b in re.split(r"(?m)^## ",t)[1:]:
        head=b.split("\n",1)[0]; m=re.match(r"Script (\d+)\. (.*)",head)
        def f(n):
            mm=re.search(r"\*\*%s:\*\*\s*(.*)"%n,b); return mm.group(1).strip() if mm else ""
        body=b.split("**Read-aloud note:**",1)[1].split("\n",1)[1].split("**Questions:**")[0].strip()
        qpart,apart=b.split("**Questions:**",1)[1].split("**Answers:**")
        qs=[];cur=None
        for line in qpart.split("\n"):
            mq=re.match(r"^(\d+)\.\s+(.*)",line); mo=re.match(r"^([A-D])\.\s+(.*)",line)
            if mq: cur={"stem":mq.group(2),"opts":{}}; qs.append(cur)
            elif mo and cur is not None: cur["opts"][mo.group(1)]=mo.group(2).strip()
        keys={}
        for line in apart.split("\n"):
            ma=re.match(r"^(\d+)\.\s+([A-D])\.\s+(.*)",line)
            if ma: keys[int(ma.group(1))]=(ma.group(2),ma.group(3))
        Q=[]
        for i,q in enumerate(qs,1):
            L,rest=keys[i]; key=q["opts"][L]
            reason=rest[len(key)+1:].strip() if rest.startswith(key) else rest
            stem,hint=(q["stem"].split(" Hint: ",1)+[""])[:2]
            Q.append({"stem":stem,"hint":hint,"key":key,"distractors":[v for k,v in q["opts"].items() if k!=L],"reason":reason,"qtype":"fact"})
        texts.append({"num":int(m.group(1)),"title":m.group(2),"level":f("Level"),"kind":f("Type"),"topic":f("Topic"),"note":f("Read-aloud note"),"body":body,"questions":Q})
    json.dump({"chunk":"S01-05","texts":texts},open(f"{REPO}/texts/source/S01-05_final.json","w"),ensure_ascii=False,indent=1)
    print("parsed",len(texts),"texts")
if "--parse-existing" in sys.argv: parse_existing(); sys.exit()
def seq_ok(seq):
    n=len(seq)
    for p in range(2,9):
        if sum(seq[i]==seq[i-p] for i in range(p,n))/(n-p)>0.36: return False
    if max(len(m.group(0)) for m in re.finditer(r"(.)\1*","".join(seq)))>3: return False
    for step in range(1,5):
        if sum(seq[i]=="ABCD"[(i//step)%4] for i in range(n))/n>0.40: return False
    return True
def load(kind):
    texts=[]
    for p in sorted(glob.glob(f"{REPO}/texts/source/{kind}*_final.json")):
        texts+=json.load(open(p,encoding="utf-8"))["texts"]
    return sorted(texts,key=lambda t:t["num"])
def preface(src):
    s=open(f"{REPO}/original/texts/{src}",encoding="utf-8").read()
    return s.split("\n## ",1)[0].rstrip()+"\n"
def render(texts,kind,pref):
    n=sum(len(t["questions"]) for t in texts)
    base=list("ABCD"*(n//4))+list("ABCD"[:n%4])
    for seed in range(1,100000):
        r=random.Random(seed); s=base[:]; r.shuffle(s)
        if seq_ok(s): break
    else: raise SystemExit("no seed")
    r=random.Random(seed*13+5); k=0; out=[pref]
    for t in texts:
        if kind=="S":
            head=f"## Script {t['num']:02d}. {t['title']}\n\n**Level:** {t['level']}\n**Type:** {t['kind'].lower()}\n**Topic:** {t['topic'].lower()}\n**Read-aloud note:** {t['note']}\n\n{t['body'].strip()}\n\n**Questions:**\n"
        else:
            head=f"## Passage {t['num']:02d}. {t['title']}\n\n**Level:** {t['level']}\n**Form:** {t['kind']}\n**Topic:** {t['topic']}\n\n{t['body'].strip()}\n\n**Questions:**\n"
        out.append(head); ans=[]
        for i,q in enumerate(t["questions"],1):
            L=s[k]; k+=1; d=q["distractors"][:]; r.shuffle(d); it=iter(d)
            opts={x:(q["key"] if x==L else next(it)) for x in "ABCD"}
            stem=q["stem"].strip()+(f" Hint: {q['hint'].strip()}" if q["hint"].strip() else "")
            out.append(f"{i}. {stem}\n"+"\n".join(f"{x}. {opts[x]}" for x in "ABCD")+"\n")
            ans.append(f"{i}. {L}. {q['key']}. {q['reason'].strip()}")
        out.append("**Answers:**\n\n"+"\n".join(ans)+"\n")
    return "\n".join(out)+"\n",seed
for kind,fname,lo,hi,src,subdir in [("S","scripts-01-20.md",1,20,"scripts-01-20.md","04_LISTENING_SCRIPTS_AND_QUESTIONS"),("S","scripts-21-40.md",21,40,"scripts-21-40.md","04_LISTENING_SCRIPTS_AND_QUESTIONS"),("P","passages-01-20.md",1,20,"passages-01-20.md","05_READING_PASSAGES_AND_QUESTIONS"),("P","passages-21-40.md",21,40,"passages-21-40.md","05_READING_PASSAGES_AND_QUESTIONS")]:
    texts=[t for t in load(kind) if lo<=t["num"]<=hi]
    if not texts: continue
    if kind=="S" and lo==1: pref=open(f"{REPO}/texts/{subdir}/scripts-01-20.md",encoding="utf-8").read().split("\n## ",1)[0].rstrip()+"\n" if os.path.exists(f"{G}/.pref_s1") is False else ""
    pref=preface(src)
    os.makedirs(f"{REPO}/texts/{subdir}",exist_ok=True)
    md,seed=render(texts,kind,pref)
    open(f"{REPO}/texts/{subdir}/{fname}","w",encoding="utf-8").write(md)
    print(fname,len(texts),"texts, seed",seed)
