# CLAUDE.md · coded-burgan-presentations

CODED × Burgan Bank, "AI-Powered Presentations for Professionals" (Burgan WS6), 16-17 Dec 2026. Built with the coded-workshop-builder skill.

## How to change anything

1. Edit the kit in `_source/kit/`. Never hand-edit `public/` (except sample files). Never edit the engine in `_source/build/`.
2. `bash _source/build/build.sh` (about 5 minutes) must end with `25 pages checked · PROBLEMS: 0`.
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

- Theme: CODED and Burgan mixed theme, Burgan primary `#0077B6`. Logo: `_source/kit/burgan-logo.png`, rendered from a public Burgan Bank SVG with the dark-blue parts white for the navy ground. Swap in Burgan's official file if Aya sends one.
- One lab page per day (Aya, 2026-12-09): `SHEET` is renamed "Lab" with slug `lab`, so the old prompt sheet now lives at `-lab-day-N` and holds every trainee task with steps, prompts and files (demos left off since 2026-12-15). `LABS = {}`: the two old browser labs were folded into the Demo 1.2 and Task 2.4 cards. Each task step names the file to download and where to paste. Day pages have no "Your turn" section (`DAY_TASKS = False`): tasks live only on the lab page.
- Engine patch (approved by Aya 2026-12-09, the one exception to "never edit the engine"): `_source/build/pages.py` daypage() reads `opt("DAY_TASKS", True)` and leaves out "Your turn" when it is False. One trainer note in deck.py still says "prompt sheet" (staff only).
- Engine patch 2 (approved by Aya 2026-12-14, "Build all of it"): tasks carry `levels` [(label, text)] (wk.py default). The lab page shows "Basic · you hand in" and a "Level up" list; the task slide shows only "Spicy and Boss levels are on your lab page."; the staff runbook and lesson plan list the levels. `EXTRAS` in content.py (day → list of exercises with n, title, tool, minutes, files, steps, hint, after, answer) renders an "Extra exercises" section at the end of each lab page and an "Extra exercises" tab on the staff answer key.
- Prompting frame (Aya, 2026-12-14): "brief it like a colleague", Microsoft's Goal, Context, Source, Expectations. No "weak vs strong prompt", no Role/Task/Audience/Format. The opener widget's labels "Weak prompt"/"Strong prompt" are engine text.
- Day 1 order (Aya, 2026-12-14): Safe AI use is Block 6 at 13:25-13:50, after the tools. Internal section ids keep `b2` for it; only order and labels changed.
- AI basics (Aya, 2026-12-14): Day 1 Block 1 opens with 7 AI-basics slides (b1ai0 to b1aipres, with b1llm) before the opener demo. Block 1 08:20-09:05, Block 2 09:05-09:55.
- No quick checks (Aya, 2026-12-14): never add `check()` slides, except the four myth-or-fact items in Day 1 Block 2.
- Digital only (Aya, 2026-12-14): nothing on paper, nothing printed, no dot stickers. Votes are raised hands; planning and feedback cards are on laptops.
- Engine patch 3 (approved by Aya 2026-12-15, "Yes, edit the engine"): `SHEET_TASKS_ONLY = True` in content.py. pages.py leaves demos off the lab page (only `hands_on` tasks) and validate_site.py counts COPY buttons the same way. Demos live only on the staff runbook and the decks.
- Visuals (Aya, 2026-12-15): `_source/kit/visuals.py` holds drawn SVG pictures with CSS animations that start when a slide becomes active. `picture()` builds the slide from engine parts (no engine change). Used on b1ailayers (nested circles), b3an (shop windows), b4duarte (what is / what could be), b4an (newspaper front page), b6charts (pie, 17 bars, highlighted bars), b2an (counter, office, vault), c1an (tailor), c1hasson (brain sync), c2curve (new: primacy and recency curve).
- Columbia video (Aya, 2026-12-15): slide b3vid before b3col embeds YouTube IgQ3ekcvyRA (youtube-nocookie) with the PBS NOVA clip as the fallback link. Aya tests it in the room before class.
- AI first draft (Aya, 2026-12-15): liwan-ai-first-draft.pptx is drawn in a Gamma-like style (dark gradient, cards, icons, styled pie) by gen_files.py. The 4 planted mistakes and the topic titles stay.
- Tool order (Aya, 2026-12-16): PowerPoint with Copilot first, then Gamma (free account), then Claude last, to buy time for Claude accounts. Everywhere tools are listed they follow this order. The 08:00 tool check opens only PowerPoint and Gamma; Task 1.3 and Task 1.4 use Copilot (Claude if the account is ready); everyone signs in to Claude at Block 4 (11:40). Trainer demos 1.0, 1.4 and 1.6 still run in Aya's own Claude.
- Round 2 (Aya, 2026-12-16): every lab task has a Round 2 exercise in `_source/kit/rounds.py` (same skill, new goal, audience and scenario). Aya wants each Round 2 right after its own task, so content.py adds it to the task as a "Round 2" level plus a `stretch_prompts` box with the steps (kit-only), and its answer to the task's answer key. `rounds.PPT` (P1 to P5, Aya 2026-12-16) covers her five PowerPoint exercise types: doc to deck, prompt to deck, fix a deck, Designer, Copilot slide tools; they are Day 1 extras.
- No teams (Aya, 2026-12-16): everyone works alone and uses every tool. Task 1.5 runs the same brief in all three tools, about 6 minutes each. Tasks 1.3 and 2.4 are solo; pitches and demos use volunteers. Pairs and trios for feedback stay.
- Day 2 rebuild (Aya, 2026-12-16, after Day 1 ran late: Block 3 skipped, Gamma and Claude never introduced, access problems on bank and personal laptops): Day 2 = login check (Gamma account, CODED Claude sign-in) 08:00, Block 1 Meet Gamma and Claude 08:15, Block 2 Story 09:00, break 09:45, Block 3 Deck v1 10:00, Block 4 Audience 10:35, Block 5 Openings and closes 11:00, Block 6 Safe AI 11:20, Dhuhr 11:40, pair rehearsal 12:00, showcase 12:10 (2.5 min + 1 min feedback), post-MAP 13:25. Day 2 cards are copies of Day 1 cards (ids e* demos, u* tasks, `day2_copy` in content_demos.py) so the Day 1 pages stay as delivered: Tasks 2.1 Gamma and Claude face-off, 2.2 storyline in Claude, 2.3 deck v1, 2.4 CFO hot seat (15 min), 2.5 opening and close (10 min), 2.6 memo safe. Cut: TED bingo, trios (old 2.3), cold brief (old 2.4, now Day 2 extra 8), the Hasson clip. Deck topic ids g1, g2, g3, c1, c2, g6, c5, c6.
- Day 2 restructure (Aya, 2026-12-17 07:46 Kuwait): B1 Meet Gamma (demo, Task 2.1 in Gamma), B2 Meet Claude (demo, Task 2.2 in Claude, scorecard), B3 Know your data and chart it (Task 2.3, u18), B4 audience, B5 openings, B6 safety, B7 final project 11:50-12:45 (Task 2.7, any tool), showcase 12:45. No mistake hunt, no opener, no story block, no pair rehearsal. 08:03 update: Blocks 4 to 6 are demos only (10:15-10:55, no Task 2.4, 2.5, 2.6 slides; the cards stay on the lab page); the project runs 10:55-12:45 around Dhuhr and includes the CFO test and the hook and close.
- Final project (Aya, 2026-12-17, Day 2 morning; class is 28 people): Block 7 is "Your final project". `_source/kit/stories.py` holds 16 real, famous world banking stories (title, when, what happened, the question, facts to check for staff). Task 2.3 (u17) builds a 6 to 8 slide talk on one story; Aya picks one presenter per story for the showcase (16 × 3.5 min). New slide g3types (chart chooser: 8 chart types) from `visuals.CHART_TYPES`. Real public stories are allowed here; Liwan Bank stays the fictional bank everywhere else. The validator blocks the words "Gulf bank" (a real bank name).
- Tools: PowerPoint with Copilot, Claude (CODED may provide accounts), Gamma (participants create their own accounts).
- MAP: 14 transfer-scenario questions (Day 1: 8, Day 2: 6), key `1 a · 2 c · 3 d · 4 b · 5 c · 6 b · 7 a · 8 c · 9 b · 10 d · 11 b · 12 b · 13 d · 14 c` (asserted in content.py). Scenarios are new bank situations, not repeats of slide examples.
- Engine-fixed, accepted: the final survey says "program" and has no q_4, q_5, q_ai or q_safe; the hub lists all sample files; the task note "Ask each pair what they found so far" comes from the engine; the pre-MAP sits in the opening.
- python-pptx cannot write 3D charts, so the bad-slides chart is "bad" through 17 bars and clutter, not 3D.
- `KPI_ACC` comes from `_acc()` so Jul-Sep add up to `NEW_ACC_Q3` (asserted). Storyline uses report facts only.
- The memo sample was renamed to `liwan-memo-to-anonymize.docx` before release.

## QA history

Independent audits (levels 5-8 by a fresh agent): 8.1 → 8.9 → 7.4 → 8.9 → 9.6 (Tasks floor fail) → **9.7 PASS** (all dimensions ≥ 9.0, Language at 9.0).
