# AI-Powered Presentations for Professionals

CODED × Burgan Bank workshop site, CODED Professionals. Burgan WS6, the closing workshop of the Digital and Data Enablement Academy.
Two days, Wed 16 and Thu 17 December 2026, 08:00-14:00, CODED campus. 20 participants. Instructor: Aya.
Tools: PowerPoint with Copilot, Claude and Gamma. All sample data is about **Liwan Bank**, a fictional bank.

Live site: https://coded-burgan-presentations.vercel.app (the whole site is `noindex`).

## Pages

| Page | Address |
|---|---|
| Program home | `/coded-burgan-presentations` (also `/`) |
| Day 1 and Day 2 pages | `/coded-burgan-presentations-day-1`, `-day-2` (short: `/day1`, `/day2`) |
| Decks | `/coded-burgan-presentations-day-1-deck`, `-day-2-deck` |
| Prompt sheets | `/coded-burgan-presentations-prompt-sheet-day-1`, `-day-2` |
| Labs | `/coded-burgan-presentations-lab-day-1`, `-day-2` |
| Cheat sheet, safe-use card, take-home guide | `-cheat-sheet`, `-safe-use-card`, `-take-home-guide` |
| Sample files | `/liwan-*.docx`, `.pptx`, `.xlsx`, `/presentation-feedback-card.docx` |
| Trainer pages (password) | `/staff`: lesson plan, notes, answer keys, lab keys, runbooks, backups, facilitator kit, presenter decks |

## MAP tests and survey (CODED portal)

| | Short link | Portal |
|---|---|---|
| Pre-MAP (Day 1 · 08:10) | `/pre` | https://platform.joincoded.com/sv/coded-burgan-ai-powered-presentations-map-test-pre-day-1 |
| Post-MAP (Day 2 · 13:35) | `/post` | https://platform.joincoded.com/sv/coded-burgan-ai-powered-presentations-map-test-post-day-2 |
| Final survey (Day 2 · 13:45) | `/survey` | https://platform.joincoded.com/sv/coded-burgan-ai-powered-presentations-final-survey |

Cohort `BURWS6-Dec/Dec-26`. The answer key is in the portal description and on the staff pages only.

## Build

The site in `public/` is generated. Never hand-edit it (except sample files).

```bash
bash _source/build/build.sh      # must end with "PROBLEMS: 0"
```

Edit the kit in `_source/kit/` (content.py, content_demos.py, build_deck.py, data.py, gen_files.py), rebuild, validate, then push.
`_source/build/` is the shared CODED engine: do not edit it.

## Deploy

Vercel project `coded-burgan-presentations` (team aya-3248) is linked to this repo. A push to `main` deploys production.
Framework Other, no build command, output directory `public` (from `vercel.json`).

**Staff password:** Vercel → project → Settings → Environment Variables → add `STAFF_PASSWORD` (Production) → redeploy.
Without it, `/staff` stays locked. Never commit the password or post it in Slack.
