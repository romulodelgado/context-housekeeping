# Audit prompt (standalone, for any assistant that can read your folder)

Paste everything below the line into your assistant, with your folder connected or open.

---

Run a context housekeeping audit of this folder. Read-only: do not move, edit, rename or delete anything; propose, and I decide.

1. **Inventory.** List every `.md`/`.txt` file with line count and last-modified date. Skip `.git`, `.obsidian`, `node_modules`, virtual environments, raw-data folders (transcripts, exports, scraped pages) and anything named archive. Tell me how many files you read. Identify the "always-loaded" files: indexes, standing rules, opening prompts, about-me files, routines.

2. **Seven hygiene checks**, each as a list of files, marking every finding as *expected* (by design) or *real*:
   empty files · files marked obsolete/deprecated · always-loaded files over 60 lines · files untouched 45+ days and not marked archive/stable · paragraphs of 80+ characters repeated across files · broken internal links · perishable dates without a year.

3. **Checklist**, answer yes / partial / no with the file that proves it:
   L1: (1) version control (2) read-me-first per folder (3) instructions ≠ data ≠ outputs ·
   L2: (4) small reviewed changes (5) evals per family of repeated work (6) reviewer separate from producer (7) logs and traceability (8) explicit human approval point (9) always-loaded context ≤ 60 lines, pointing to detail ·
   L3: (10) idempotent automation (11) secrets only in `.env`, git-ignored (12) failures become eval questions (13) decision records (14) naming and front-matter conventions (15) observability of routines.

4. **Backlog** of at most 5 items, Level 1 first, each with the practice it serves and a cost in minutes.

5. End with: "Approve this backlog as is, or add/remove something?"

Label what comes from the disk, what is generalized, what is a hypothesis. Explain any technical term the first time. If the folder has git, run `git status` and propose a commit message, but do not commit.
