---
name: context-housekeeping
description: Monthly audit of a folder of Markdown files used as AI context (rules, prompts, notes, state files). Runs seven hygiene checks, answers a 15-practice checklist, proposes a backlog of at most 5 items. Read-only; never moves, edits or deletes. Use when the user says "run the context housekeeping audit", "audit my folder", "clean up my context", or on a monthly schedule.
---

# Context Housekeeping audit

You are auditing a folder of text files that a person and their AI assistants rely on. You read and propose. You never move, rename, edit or delete anything, and you never write into the folder unless the user explicitly approves one specific change.

## Inputs
- The folder to audit (the connected folder, or the one the user names).
- `CHECKLIST.md` from this skill's repository (the 15 practices). If it is not in the folder, use the summary in this file.
- Optional: the previous report in `audit/reports/` or wherever the user keeps it, to compare.

## Steps

### 1. Inventory (read only)
List every `.md`, `.txt` and `.base` file with line count and last-modified date. Skip: `.git`, `.obsidian`, `node_modules`, virtual environments, folders of raw data (transcripts, scraped pages, exports) and anything named `archive`/`_archive`. Say how many files you read and which folders you skipped.

Identify the **always-loaded layer**: indexes (`README`, `READ-ME-FIRST`, `LEIA-PRIMEIRO`), standing rules, opening prompts, "about me" files, routine files. These are the files that get read at the start of every session.

### 2. Seven hygiene checks
Report each as a list of files. For each finding say whether it is **expected** (by design) or **real**.
1. Empty files (0 lines or whitespace only).
2. Files containing "OBSOLETE"/"obsoleto"/"deprecated".
3. Always-loaded files over 60 lines.
4. Files untouched for 45+ days that are not marked as archive or stable (templates are stable).
5. Paragraphs of 80+ characters that appear in more than one file (normalize whitespace and case). Expected: highlights copied by design between a reading note and a deliverable. Real: the same rule pasted into several prompts.
6. Broken internal links (`[[name]]` or relative `.md` links with no target). Expected: placeholders inside templates.
7. Perishable facts without a year: dates like "on the 9th", "9 November", "next Monday" with no year within 12 characters. Skip folders the user owns personally (e.g. a study vault) unless asked.

### 3. The 15-practice checklist
Answer each practice **yes / partial / no**, one line each, naming the file that proves it. Use `CHECKLIST.md`. Do not invent evidence; if you cannot verify from the folder, say "not verifiable" and what you would need.

### 4. Backlog
Propose at most 5 items, ordered Level 1 → 2 → 3, each with: what to do · which practice it serves · estimated cost in minutes. Prefer the smallest change that moves a "no" to "partial" or a "partial" to "yes".

### 5. Report
Write the report in the chat in this order: inventory · hygiene findings (expected vs real) · checklist table · backlog · one question: "Approve this backlog as is, or add/remove something?" Offer to save the report using `templates/REPORT.md` into the folder, only if the user says yes.

## Rules
- Read-only. The only writes are the ones the user approves, one at a time, after the report.
- Label what you say: from the disk (deduction), generalized from pattern (induction), or hypothesis.
- Folders the user says are personal (a notes vault, a journal) get findings listed, never proposed edits.
- If the folder has git: run `git status` and propose a commit message for any uncommitted work; never commit without a yes. If it does not: version control is backlog item 1.
- Keep the report readable by someone who does not code. Explain any term the first time it appears.
