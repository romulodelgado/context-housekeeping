#!/usr/bin/env python3
"""Context Housekeeping: the seven hygiene checks, read-only, deterministic.
Usage: python3 audit.py <folder>
It never writes. It prints findings for a person (or an AI assistant) to decide on."""
import sys, os, re, hashlib, time
from collections import defaultdict
root = sys.argv[1] if len(sys.argv) > 1 else "."
SKIP = (".obsidian", ".git", "node_modules", "venv", "/archive/", "/_archive/", "/arquivo/", "/_arquivo/", "/transcripts/", "/transcricoes/", "/raw/")
ALWAYS = ("README", "READ-ME-FIRST", "LEIA-PRIMEIRO", "/prompts/", "about-me", "routine", "rutina", "rules", "regras")
MAX_ALWAYS_LINES, STALE_DAYS, MIN_PARA = 60, 45, 80
now = time.time(); files = []
for dp, dn, fn in os.walk(root):
    for f in fn:
        p = os.path.join(dp, f); rel = os.path.relpath(p, root)
        if any(s in p for s in SKIP) or not f.endswith((".md", ".txt", ".base")): continue
        try: txt = open(p, encoding="utf-8", errors="ignore").read()
        except Exception: continue
        files.append((rel, txt, (now - os.path.getmtime(p)) / 86400))
def sec(t): print(f"\n## {t}")
sec("1. Empty files"); [print(f"- {r}") for r, t, d in files if not t.strip()]
sec("2. Marked obsolete / deprecated"); [print(f"- {r}") for r, t, d in files if re.search(r"\b(OBSOLET[EO]|obsolet[eo]|deprecated|DEPRECATED)\b", t)]
sec(f"3. Always-loaded files over {MAX_ALWAYS_LINES} lines"); [print(f"- {r} ({t.count(chr(10))+1} lines)") for r, t, d in files if any(s in r for s in ALWAYS) and t.count("\n") + 1 > MAX_ALWAYS_LINES]
sec(f"4. Untouched for {STALE_DAYS}+ days (archive candidates or stable files)"); [print(f"- {r} ({int(d)} d)") for r, t, d in sorted(files, key=lambda x: -x[2]) if d > STALE_DAYS]
sec(f"5. Paragraphs ({MIN_PARA}+ chars) repeated across files")
seen = defaultdict(set)
for r, t, d in files:
    for para in re.split(r"\n\s*\n", t):
        n = re.sub(r"\s+", " ", para.strip().lower())
        if len(n) >= MIN_PARA: seen[hashlib.md5(n.encode()).hexdigest()].add(r)
dups = [v for v in seen.values() if len(v) > 1]
for v in dups[:40]: print(f"- {sorted(v)}")
print(f"(total: {len(dups)} repeated paragraphs)")
sec("6. Broken internal links ([[name]] with no file of that name)")
md = [(r, t) for r, t, d in files if r.endswith(".md")]
names = {os.path.splitext(os.path.basename(r))[0] for r, t in md}
for r, t in md:
    for l in set(re.findall(r"\[\[([^\]|#]+)", t)):
        if l.strip() not in names: print(f"- {r} -> [[{l}]]")
sec("7. Perishable dates without a year (e.g. 'on the 9th', '9 November', '9 de noviembre')")
months = "january|february|march|april|may|june|july|august|september|october|november|december|janeiro|fevereiro|março|abril|maio|junho|julho|agosto|setembro|outubro|novembro|dezembro|enero|febrero|marzo|mayo|junio|julio|septiembre|octubre|noviembre|diciembre"
pat = re.compile(rf"\b(on the \d{{1,2}}(st|nd|rd|th)|dia \d{{1,2}}|\d{{1,2}} (de )?({months}))\b(?![^\n]{{0,12}}20\d\d)", re.I)
for r, t, d in files:
    n = len(pat.findall(t))
    if n: print(f"- {r}: {n} occurrence(s)")
sec("Summary"); print(f"- {len(files)} text files read (archive, transcripts and raw-data folders skipped)")
print("- Expected vs real: a highlight copied by design, or a [[placeholder]] inside a template, is not a problem. Decide with the checklist.")
