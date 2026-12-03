# The 15 practices

The practices map onto Toyota's 5S housekeeping cycle, which is where the word "housekeeping" comes from in this repository: **Sort** (archive what is dead: empty, obsolete, untouched files) · **Set in order** (practices 1–3) · **Shine** (the seven hygiene checks, part of practice 9) · **Standardize** (practices 5, 12, 13, 14) · **Sustain** (practices 1, 4, 10, 15 and the monthly audit itself). Robert C. Martin opens *Clean Code* with the same five words.

Each practice is a question. The audit answers **yes / partial / no** and names the file that proves it. Anything that is not "yes" goes to the backlog. Level 1 before 2, 2 before 3.

Format for each: the question · why it matters · what it looks like when you do not write code · the usual way to fix it.

---

## Level 1 · Without these there is no system, only improvisation

### 1. Version control
**Question.** Does every rule, prompt, template and state file live in a folder with history (git), so you can see what changed and go back?
**Why.** Without history, a change by you or by the AI leaves no trace. You cannot compare, you cannot undo, you cannot show your work.
**Without code.** Your folder becomes a repository. Each time you finish a block of work, you take a snapshot (a "commit") with one plain sentence saying what changed. Media (video, images, audio) stays out of the history.
**Fix.** Initialize git in the folder; add a `.gitignore` for media and secrets; make the first commit before changing anything.

### 2. A "read me first" per folder
**Question.** Does each top-level folder have a short index saying what it is, who it is for, where things are and what to read first?
**Why.** It is what makes the folder readable by a person who arrives cold and by an AI that starts a new session with no memory.
**Without code.** One file, under 40 lines, with a table: folder · what it is · read first.
**Fix.** Write it; keep it short; the detail lives in the files it points to.

### 3. Instructions ≠ data ≠ outputs
**Question.** Are the rules (how to do things), the raw inputs (transcripts, exports, scraped lists) and the finished work (deliverables, posts) in separate, named folders?
**Why.** Mixing the three is where slop starts: the AI reads a transcript as if it were a rule, or an old draft as if it were the current one.
**Without code.** Three kinds of folder. Nothing new at the root.
**Fix.** Move files; name folders by kind; put the rule in the read-me-first.

## Level 2 · What prevents debt and slop

### 4. Small reviewed changes
**Question.** Do changes to rules and prompts enter one at a time, described in plain words, and approved before they take effect?
**Why.** A big rewrite cannot be reviewed; a small one can. This is what "pull request" means in engineering.
**Without code.** "I changed the outreach rule from X to Y because Z." One change, one sentence, one yes.
**Fix.** Commit small; write the sentence; review form and reasoning, not the diff itself.

### 5. Evals
**Question.** For every kind of work you repeat, is there a fixed list of yes/no questions the output answers before it ships?
**Why.** Quality stops depending on the mood of the day. Think of a gauge on a factory line: nothing ships without fitting it.
**Without code.** A file per family of work (public text, outreach message, client deliverable), 6 to 12 questions each. Written before the work, not after. Rule of thumb: done three times, write the eval.
**Fix.** Start with the two families you produce every week. Template in `templates/EVAL.md`.

### 6. Reviewer separate from producer
**Question.** Does whoever generates the work not grade it, and does the reviewer see only the result and the eval, never the process?
**Why.** A producer grading itself finds what it meant to do, not what it did.
**Without code.** A second chat, or a second assistant, that receives only the text and the eval and answers yes/no per question, quoting the failing passage.
**Fix.** Prompt in `templates/REVIEWER-PROMPT.md`.

### 7. Logs and traceability
**Question.** Does each output know where it came from: source, prompt, version, date, who approved?
**Why.** When something is wrong, you can find out why. When someone asks "did AI write this?", you can answer precisely.
**Without code.** A log section at the end of each state file, one line per event: `date · who · what · source`.
**Fix.** Add the section; keep the line format; never rewrite history, append.

### 8. Explicit human approval
**Question.** Is there a defined point where nothing passes without a human yes (sending, publishing, paying, deleting, writing into your own notes)?
**Why.** Automation without a gate turns one mistake into many.
**Without code.** A written rule listing the actions that always wait for you, and the assistant knows it.
**Fix.** Write the list in the read-me-first and in every prompt that can trigger those actions.

### 9. Minimal always-loaded context
**Question.** Is what loads at the start of every session (indexes, standing rules, opening prompts) short, 60 lines or less, pointing to detail instead of containing it?
**Why.** Instruction files that grow past about 150 lines cost more than they help; the assistant follows fewer of them, not more. Known as "progressive disclosure": small index, detail on demand.
**Without code.** Opening prompts of 30 to 60 lines; an index under 40; everything else read only when the task asks.
**Fix.** Extract repeated blocks into one shared file and point to it; move examples and history out of the always-loaded files.

## Level 3 · Long-term reliability

### 10. Idempotent automation
**Question.** If a scheduled routine runs twice, does it leave things exactly as if it had run once?
**Why.** Routines rerun by accident. One that duplicates rows, messages or files is worse than none.
**Without code.** Every routine checks "did I already do this?" before doing it, and the rule is written in its prompt.
**Fix.** Add the check; test by running twice on purpose.

### 11. Secrets outside the files
**Question.** Do API keys, passwords and tokens live only in a `.env` file ignored by git, never in a `.md`, a chat message or a script?
**Why.** A key in a text file ends up in a screenshot, a repository or an AI context.
**Without code.** One file named `.env`, listed in `.gitignore`. Never paste terminal output that contains `export` lines.
**Fix.** Move keys; add to `.gitignore`; search the folder for key-shaped strings.

### 12. Regression
**Question.** When something slips through, does it become a new question in the eval so it cannot slip silently again?
**Why.** Fixing the instance fixes today; fixing the eval fixes the pattern.
**Without code.** Each eval file has a "Regressions" section with date and the new question.
**Fix.** Add the section; use it.

### 13. Decision records
**Question.** Does each decision that changes how the system works have a short note: context, options considered, choice, consequences, who decided, date?
**Why.** Six months from now, you (or a colleague, or an AI) will ask "why is it like this?" The note answers. Known in engineering as ADR, architecture decision record.
**Without code.** One file per decision, 20 lines or less, in a `decisions/` folder. A reversed decision is not deleted; it gets a line "superseded by".
**Fix.** Template in `templates/DECISION.md`.

### 14. Conventions
**Question.** Do all files follow the same naming, the same front matter (type, updated date) and the same commit style?
**Why.** Consistency is what lets a person or an AI find things without asking. It is also what makes a folder look cared for.
**Without code.** `lowercase-with-hyphens.md`; three lines of front matter at the top; commit messages in plain sentences.
**Fix.** Rename; add front matter; write the convention in the read-me-first.

### 15. Observability
**Question.** Can you see what ran, what failed and what it cost without opening the chat?
**Why.** A system you cannot see is a system you cannot trust.
**Without code.** A state file per routine (last run, result, next step) or a simple table/dashboard.
**Fix.** Start with one state file per scheduled routine.

---

## Hygiene checks (part of practice 9, run by the skill or the script)

- empty files · files marked obsolete · always-loaded files over 60 lines · files untouched for 45+ days with no "archive" mark · paragraphs duplicated across files · broken internal links · perishable facts without a year

Some findings are expected, not problems. The audit says which: a highlight pasted from a reading note into a deliverable is a duplicate by design; a `[[Author]]` link inside a template is a placeholder, not a broken link.

## References

- Progressive disclosure for AI instruction files: alexop.dev, "Stop bloating your CLAUDE.md"
- Pruning agent instruction files: camnangai.com, "Audit your agent files"
- Agent memory engineering (index + detail, decay, consolidation): Nicolas Bustamante, "Agent Memory Engineering"
- Stale instruction files: dev.to/wolfejam, "Your AGENTS.md is already stale"
- Ongoing maintenance of agent-readable docs: Mintlify, "Agent-friendly docs: ongoing maintenance"
- Architecture Decision Records: adr.github.io
- Keep a Changelog: keepachangelog.com
