---
type: audit report (example, anonymized)
date: 2026-12-03
round: zero
---
# Context housekeeping audit, example from a real folder

A personal "operating system" folder: job search, a master's degree, a side project, a personal brand. About 130 text files, three months old, no git, built by several AI threads that did not talk to each other.

## Inventory
127 text files read (raw data folders skipped: scraped LinkedIn pages, video transcripts). Always-loaded layer: a folder index, an "about me" file (124 lines), five opening prompts (35–49 lines), a per-course state file.

## Hygiene findings
| Check | Expected (by design) | Real |
|---|---|---|
| Empty files | — | 4 empty notes in the personal vault (owner's call) |
| Obsolete | — | 1 file marked OBSOLETE still at the root |
| Always-loaded > 60 lines | "about me" is the owner's master file; stays | a brand README at 232 lines read as an index |
| Untouched 45+ days | templates (stable) | 13 "foundation" documents from month one, never read since |
| Repeated paragraphs | highlights copied from reading notes into deliverables | **the same 4 rule paragraphs pasted into 5 prompts** |
| Broken links | `[[Author]]` placeholders in templates | — |
| Dates without year | — | 26 in the foundation documents, 3 in prompts |

## Checklist (before → after this round)
| # | Practice | Before | After |
|---|---|---|---|
| 1 | Version control | no | **yes** (git at root, media ignored, 1.6 MB history) |
| 2 | Read-me-first per folder | partial | **yes** |
| 3 | Instructions ≠ data ≠ outputs | partial | **yes** (7 loose files moved from root) |
| 4 | Small reviewed changes | partial | partial (first commits today) |
| 5 | Evals | partial | partial → yes for 3 families |
| 6 | Reviewer separate | no | **yes** (prompt exists; not yet used) |
| 7 | Logs | partial | partial |
| 8 | Human approval | yes | yes |
| 9 | Minimal context | no | **partial** (prompts 32–42 lines after extracting the shared block) |
| 10 | Idempotent automation | partial | partial |
| 11 | Secrets outside | yes | yes |
| 12 | Regression | no | **partial** (section exists, empty) |
| 13 | Decision records | no | **yes** (3 records) |
| 14 | Conventions | partial | **yes** (front matter on 100%, lowercase-hyphen names) |
| 15 | Observability | partial | partial |

Score: 5 yes · 7 partial · 3 no → 9 yes · 6 partial · 0 no, in one afternoon, 8 small commits.

## Backlog approved (all 5)
1. `decisions/` folder with a template and the 3 decisions made today · practice 13 · 20 min
2. `evals/` with the general rule plus two evals (public text, outreach) · practice 5 · 45 min
3. Reviewer prompt · practice 6 · 15 min
4. Front matter on every file; rename 8 files to lowercase-hyphen · practice 14 · 25 min
5. Git in the second folder (scripts) · practice 1 · 5 min

## Pending for the owner (not for the AI)
- 4 empty notes in the personal vault.
- Whether to slim the 124-line "about me".

## Next round
First of next month. Watch: did commits become a habit (4)? did any eval gain a regression (12)? are routines visible (10, 15)?
