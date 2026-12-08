# CLAUDE.md · coded-burgan-presentations

CODED × Burgan Bank, "AI-Powered Presentations for Professionals" (Burgan WS6), 16-17 Dec 2026. Built with the coded-workshop-builder skill.

## How to change anything

1. Edit the kit in `_source/kit/`. Never hand-edit `public/` (except sample files). Never edit the engine in `_source/build/`.
2. `bash _source/build/build.sh` (about 5 minutes) must end with `29 pages checked · PROBLEMS: 0`.
3. Deck check: `node qa.cjs decks public /tmp/qa-rN` (from the coded-workshop-qa skill). Keep shots small and delete them after.
4. Push `main`. Vercel redeploys.
5. MAP changes: the engine writes `_source/surveys/pre.json` and `post.json` (identical). `survey_update` with `questions` replaces the whole list: always send the full list. Never edit another program's surveys. Never create a cohort.

## Rules

- Plain English for Gulf ESL readers, American spelling, no em dashes. Money in KWD.
- Site and decks English only. Only the portal surveys are bilingual.
- Fictional data only: the bank is **Liwan Bank**. Never put Burgan's name on fake data.
- Participant pages give hints, never answers. Public pages never link to `/staff`.
- Sample file names never change once released.
- Never choose, ask for, store or print the staff password. Aya sets `STAFF_PASSWORD` in Vercel.
- Every slide fits 1440 × 810.

## Decisions

- Theme: CODED and Burgan mixed theme, Burgan primary `#0077B6`. The Burgan logo is still to come from Aya; the CODED logo stands in.
- Tools: PowerPoint with Copilot, Claude (CODED may provide accounts), Gamma (participants create their own accounts).
- MAP: 14 transfer-scenario questions (Day 1: 8, Day 2: 6), key `1 a · 2 c · 3 d · 4 b · 5 c · 6 b · 7 a · 8 c · 9 b · 10 d · 11 b · 12 b · 13 d · 14 c` (asserted in content.py). Scenarios are new bank situations, not repeats of slide examples.
- Engine-fixed, accepted: the final survey says "program" and has no q_4, q_5, q_ai or q_safe; the hub lists all sample files; the task note "Ask each pair what they found so far" comes from the engine; the pre-MAP sits in the opening.
- python-pptx cannot write 3D charts, so the bad-slides chart is "bad" through 17 bars and clutter, not 3D.
- `KPI_ACC` comes from `_acc()` so Jul-Sep add up to `NEW_ACC_Q3` (asserted). Storyline uses report facts only.
- The memo sample was renamed to `liwan-memo-to-anonymize.docx` before release.

## QA history

Independent audits (levels 5-8 by a fresh agent): 8.1 → 8.9 → 7.4 → 8.9 → 9.6 (Tasks floor fail) → **9.7 PASS** (all dimensions ≥ 9.0, Language at 9.0).
