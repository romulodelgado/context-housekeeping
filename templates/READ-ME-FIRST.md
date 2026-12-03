---
type: folder index (always-loaded layer)
updated: YYYY-MM-DD
rule: keep this file under 40 lines; the detail lives in the files it points to
---

# <Folder name>: what each part is and what to read first

One sentence on what this folder is for and who uses it.

| Folder | What it is | Read first |
|---|---|---|
| `rules/` | Standing instructions for people and AI | `rules/README.md` |
| `inputs/` | Raw material: transcripts, exports, lists. Data, not reading | nothing unless the task needs it |
| `outputs/` | Finished work | nothing unless asked |
| `decisions/` | One note per decision that changed the system | `decisions/README.md` |
| `audit/` | Checklist, reports of each housekeeping round | `audit/CHECKLIST.md` |
| `_archive/` | Dead files, kept for history. Not read in current work | nothing |

## Conventions
- Instructions ≠ data ≠ outputs. Nothing new at the root.
- Every perishable fact carries a date with a year. Dead files go to `_archive/`, not to the trash.
- Git at the root: small commit at the end of each block of work, message in plain words. Media and `.env` stay out.
- Housekeeping audit on the 1st of each month. Nothing moves without approval.

## Actions that always wait for a human yes
sending messages · publishing · paying · deleting · writing into <personal notes folder>
