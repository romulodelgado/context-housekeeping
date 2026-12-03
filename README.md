# Context Housekeeping

![The 5S cycle around a folder: Sort, Set in order, Shine, Standardize, Sustain](assets/cover.png)

Your AI assistant gets worse as your notes folder grows. Nobody told you that, and nobody reviews the folder.

**Is this for you?** If you already use an AI assistant for your work, and you keep files and folders it reads before answering (your rules, your prompts, your notes, your "about me", your project state), then you have what this repository calls *context* (the field calls the practice of managing it *context engineering*), and this repository is for you.

**Not sure what "context" means?** It is everything the assistant reads before it replies: your instructions, the files you connected, the history of the chat. The more of it, and the messier, the worse the answers. A plain-language explanation, no technical background needed: [Harvard Advanced Learning Academy: what is a context window](https://hsph.harvard.edu/advanced-learning-academy/news/context-window/). Read it, then come back.

**The problem.** That folder of `.md` files keeps growing: rules, prompts, notes, drafts, old plans. Nobody reviews it. The assistant reads all of it, gets confused, and you no longer know what is current and what is stale.

**What you will find here.** A monthly cleaning routine for that folder, in three parts:
- a **checklist of 15 practices** borrowed from software engineering, rewritten for people who do not code;
- a **skill** your assistant runs to inspect the folder and list what needs attention;
- **templates** so each round leaves a record and each fix has a shape.

Nothing is moved or deleted without your approval. If you can open a folder and paste a prompt, you can run it.

---

## What you need

- A folder with your `.md` (Markdown) files. Any folder: an Obsidian vault, a Notion export, a project folder, the files your AI assistant reads.
- An AI assistant that can read that folder (Claude desktop or Claude Code are the tested path; any assistant that reads local files works with the standalone prompt).
- No account, no API key, no package to install, no terminal. The optional script at the end is for people who want it.

## Install (3 steps)

1. **Get the files.** Click the green **Code** button above → **Download ZIP**, and unzip it. (If you use GitHub, fork it instead.)
2. **Add the skill to your assistant.** Copy the folder `skill/context-housekeeping/` into the place where your assistant keeps skills:
   - Claude desktop app: *Settings → Skills → Add folder*, or drop it into your project's skills folder.
   - Claude Code: copy it to `.claude/skills/context-housekeeping/` inside the folder you want audited (or `~/.claude/skills/` for all folders).
   - Other assistants: skip the skill and use `AUDIT-PROMPT.md` (step 3 below, alternative).
3. **Point it at your folder.** Open your assistant with that folder connected (Claude desktop: *Add folder*; Claude Code: open it there) and say: **"Run the context housekeeping audit."**

Alternative without a skill: open `AUDIT-PROMPT.md`, paste it into any assistant that can read your folder, and send.

## What comes out

A report in the chat, in this order:

1. **Inventory**: how many text files, which folders, which ones are read at the start of every session (the "always loaded" layer).
2. **Seven hygiene checks**: empty files · files marked obsolete · always-loaded files over 60 lines · files untouched for 45+ days · paragraphs duplicated across files · broken internal links · perishable facts without a year.
3. **The 15-practice checklist**, answered yes / partial / no, each with the file that proves it.
4. **A backlog of at most 5 items**, ordered by level (foundations first), each with an estimated cost in minutes.
5. **One question**: "Approve this backlog as is, or add/remove something?"

See a real, anonymized example in [`examples/sample-report.md`](examples/sample-report.md).

## What to do with it

Approve the backlog, or edit it. Then fix the items yourself, or ask the assistant to do them one at a time, each as a small change you can see. The assistant never deletes; it proposes, you decide. Save the report in your folder (template in `templates/REPORT.md`) so the next round can compare.

Run it again on the first of each month, or whenever the folder feels heavy.

## The 15 practices

They follow a cycle that factories have used since the 1960s, Toyota's **5S**, the most widely taught housekeeping method there is: **Sort** (what stays, what leaves) · **Set in order** (a place for everything) · **Shine** (inspect while you clean) · **Standardize** (write the rule down) · **Sustain** (every month, in git). Practices 1 to 3 are Set in order; the seven hygiene checks are Shine; evals, conventions and decision records are Standardize; the monthly audit and version control are Sustain; archiving dead files is Sort. The cover image is that cycle.

Three levels. Level 1 before 2, 2 before 3. Full text, with "why it matters" and "what it looks like without code", in [`CHECKLIST.md`](CHECKLIST.md).

| # | Practice | One line |
|---|---|---|
| **Level 1 · Without these there is no system** |||
| 1 | Version control | Every rule, prompt and template has a history you can roll back |
| 2 | A "read me first" per folder | What this is, who it is for, what to read first |
| 3 | Instructions ≠ data ≠ outputs | Rules, raw inputs and finished work live in different folders |
| **Level 2 · What prevents debt and slop** |||
| 4 | Small reviewed changes | One change at a time, described in plain words, approved |
| 5 | Evals | A fixed list of yes/no questions every repeated output answers before it ships |
| 6 | Reviewer separate from producer | Whoever generates does not grade; the reviewer sees only the result |
| 7 | Logs and traceability | Every output knows its source, prompt, version, date, approver |
| 8 | Explicit human approval | A defined point where nothing passes without a human yes |
| 9 | Minimal always-loaded context | Short files that point to detail instead of containing it |
| **Level 3 · Long-term reliability** |||
| 10 | Idempotent automation | Running a routine twice does not duplicate anything |
| 11 | Secrets outside the files | Keys live in `.env`, never in a `.md`, a chat or a script |
| 12 | Regression | Every failure that slipped through becomes a new eval question |
| 13 | Decision records | One short note per decision: context, options, choice, consequences |
| 14 | Conventions | Same naming, same front matter, same commit style everywhere |
| 15 | Observability | You can see what ran, what failed and what it cost without opening the chat |

## Templates

In `templates/`: `READ-ME-FIRST.md` (folder index), `DECISION.md` (decision record), `EVAL.md` (an eval for one family of work), `REVIEWER-PROMPT.md` (the separate reviewer), `REPORT.md` (audit report).

## Optional: run the checks without AI

`script/audit.py` does the seven hygiene checks deterministically (same input, same output, every time). It only reads; it never writes. On a Mac, open Terminal in your folder and run:

```
python3 path/to/audit.py .
```

Windows needs Python installed first (python.org, 2 minutes). If this step is not for you, skip it: the skill does the same checks.

## FAQ

**Do I need to know how to code?** No. The skill and the prompt do the work; the checklist is in plain language.

**I use Obsidian / Notion / plain folders. Does it apply?** Yes. Anything that ends up as `.md` files in a folder. Notion needs an export first.

**Does the audit change my files?** Never. It reads and proposes. Changes happen only when you approve them, one at a time.

**Can I schedule it?** Yes. In Claude you can create a scheduled task with the prompt from `AUDIT-PROMPT.md`; the report arrives on the first of the month. Or put a reminder in your calendar and run it by hand.

**Why 15 practices and not 5?** Because the first 3 are enough to start, and the other 12 are what you will need once the system is alive. The checklist tells you which level you are at; you do not have to do everything.

**Where does this come from?** From software engineering practice (version control, code review, tests, decision records) and from the people who studied how AI assistants degrade when their instruction files bloat. References at the end of `CHECKLIST.md`.

## Who made this

I am Romulo Delgado, a marketer, not a programmer. I built this for my own folder after three months of AI threads that did not talk to each other, and ran it on that folder before publishing it (the example report is that run). More at [romulodelgado.com.br](https://www.romulodelgado.com.br) · [GitHub profile](https://github.com/romulodelgado).

## License

MIT. Use it, fork it, adapt it. If you improve it, a pull request is welcome.
