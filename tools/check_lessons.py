#!/usr/bin/env python3
"""Heuristic checker for the French grammar lesson files.

Usage: python3 tools/check_lessons.py curriculum/A1.md curriculum/A2.md curriculum/B1.md curriculum/B2.md

It checks structure (8 examples, 10 practice items, 10 answers), answers that repeat
an example, a table row, the Rule or the Mistakes text, sentences repeated across
lessons, punctuation rules, and a list of forms that may not appear in Examples or
Answers before the week that teaches them. The gating list is a regex heuristic.
A clean run does not prove the French is correct. A flag is a prompt to look.
"""
import re, sys

# form regex -> first week in which it may appear in Examples or Answers. 99 = taught nowhere.
GATES = [
    (r"\bc'est\b|\bce sont\b", 2, "c'est, ce sont"),
    (r"\bn'|\bne\b", 3, "negation"),
    (r"\best-ce qu", 3, "est-ce que"),
    (r"\b(vais|vas|allons|allez|vont|fais|faisons|faites|font|prends|prend|prenons|prenez|prennent|veux|veut|voulons|voulez|veulent|peux|peut|pouvons|pouvez|peuvent)\b", 4, "aller, faire, prendre, vouloir, pouvoir"),
    (r"\b(mon|ma|mes|ton|ta|tes|son|sa|ses|notre|nos|votre|vos|leurs)\b", 5, "possessives"),
    (r"\b(au|aux)\b", 6, "au, aux"),
    (r"\b(cet|cette|ces|quel|quelle|quels|quelles|combien)\b", 9, "demonstratives, quel, combien"),
    (r"\b(viens|vient|venons|venez|viennent|vois|voit|voyons|voyez|voient|dois|doit|devons|devez|doivent|sais|sait|savons|savez|savent|dis|dit|disons|dites|disent|lis|lisons|lisez|lisent|écris|écrit|écrivons|écrivez|écrivent|mets|mettons|mettez|mettent|pars|partons|partez|partent|sors|sortons|sortez|sortent)\b", 9, "week 9 irregular present"),
    (r"\beux\b", 16, "stressed eux, taught in the Y and en lesson"),
    (r"\b(moi|toi|sois|soyons|soyez|aie|ayons|ayez)\b", 19, "stressed moi, toi, and the imperative of être and avoir"),
    (r"\b(soit|soient|aies|ait|aient|aille|ailles|aillent|fasse|fasses|fassent|puisse|puisses|puissent|sache|veuille)\b", 23, "subjunctive"),
    (r"\bdont\b", 26, "dont"),
    (r"\b(pourtant|en revanche|pour qu|avant qu|en effet)", 29, "week 29 connectors"),
    (r"\b(bien qu|même si|même s'|malgré)", 35, "concession"),
    (r"\b(puisqu|par conséquent|car)\b", 36, "cause and consequence"),
    (r"\b(connais|connaît|connaissons|connaissez|connaissent|bois|boit|buvons|buvez|boivent|envoie|envoies|envoient|achète\w*|préfère\w*|espère\w*|inquiète\w*|alors)\b", 99, "taught nowhere"),
]

def block(text, name, nxt):
    m = re.search(r"\*\*%s:\*\*(.*?)(?=\*\*(?:%s):\*\*|\Z)" % (name, nxt), text, re.S)
    return m.group(1) if m else ""

def items(b):
    return re.findall(r"(?m)^\d+\. (.*)$", b)

def norm(s):
    return re.sub(r"\s+", " ", s.strip().lower()).rstrip(".?! ")

def main(paths):
    seen = {}
    total_flags = 0
    for path in paths:
        text = open(path, encoding="utf-8").read()
        for sec in re.split(r"(?m)^(?=## )", text)[1:]:
            title = sec.splitlines()[0][3:]
            wk = re.search(r"\*\*Week:\*\* (\d+)", sec)
            week = int(wk.group(1)) if wk else -1
            ex = items(block(sec, "Examples", "Mistakes"))
            mi_block = block(sec, "Mistakes", "Practice")
            pr = items(block(sec, "Practice", "Answers"))
            an = items(block(sec, "Answers", "ZZZ"))
            head = sec.split("**Examples:**")[0] + mi_block
            flags = []
            if week < 0: flags.append("no Week line")
            for label in ("Rule", "Table", "Examples", "Mistakes", "Practice", "Answers"):
                if "**%s:**" % label not in sec: flags.append("missing block " + label)
            if len(ex) != 8: flags.append("examples = %d" % len(ex))
            if len(pr) != 10: flags.append("practice = %d" % len(pr))
            if len(an) != 10: flags.append("answers = %d" % len(an))
            if len(set(an)) != len(an): flags.append("duplicate answers")
            if len(set(pr)) != len(pr): flags.append("duplicate practice items")
            exn = {norm(e) for e in ex}
            for a in an:
                if norm(a) in exn: flags.append("answer equals an example: " + a)
                elif len(a.split()) >= 3 and norm(a) in norm(head): flags.append("answer found in Rule, Table or Mistakes: " + a)
            for kind, lines in (("example", ex), ("answer", an)):
                for l in lines:
                    key = norm(l)
                    if len(l.split()) >= 4 and key in seen and seen[key][0] != title:
                        flags.append("%s repeats a sentence from '%s' (week %d): %s" % (kind, seen[key][0], seen[key][1], l))
                    seen.setdefault(key, (title, week))
                    if re.search(r"[^\s_]\?", l): flags.append("no space before ?: " + l)
                    for rx, first, name in GATES:
                        m = re.search(rx, l, re.I)
                        if m and week < first:
                            flags.append("gated form '%s' (%s, week %s) in %s: %s" % (m.group(0), name, "none" if first == 99 else first, kind, l))
            if ";" in sec: flags.append("semicolon")
            if "\u2014" in sec or "\u2013" in sec: flags.append("em or en dash")
            mist = "list of %d" % len(items(mi_block)) if items(mi_block) else "paragraph"
            print("%s | week %2d | %s | ex %d, practice %d, answers %d, mistakes %s | %s" % (
                path.split("/")[-1], week, title, len(ex), len(pr), len(an), mist, "OK" if not flags else "%d FLAG(S)" % len(flags)))
            for f in flags: print("      - " + f)
            total_flags += len(flags)
    print("\nTotal flags: %d" % total_flags)

if __name__ == "__main__":
    main(sys.argv[1:])
