# -*- coding: utf-8 -*-
"""Round 2 for every lab task (Aya, 2026-12-16): the same skill as the task, with a new goal, audience and scenario.
The trainer runs it if time allows; fast finishers can start it early. They render in the lab page's "Extra exercises"
section (before the older extras) and on the staff answer key. Labels read "Exercise 1.1 · Round 2"."""
import data as D
from data import kwd
from content_demos import FILE_REPORT, FILE_BAD, FILE_BRIEF, FILE_STORY, FILE_DECK, FILE_WALLET, FILE_KPI

DG, W = D.DIGI, D.WALLET
ROUNDS = {
 1: [
  {"task": "t11", "n": "1.1 · Round 2", "title": "Same report, a different room: the branch staff", "tool": "A blank PowerPoint deck, no AI", "minutes": 10, "files": [FILE_REPORT],
   "steps": [f"Use {FILE_REPORT} again. This time you speak to the Salmiya branch team at their Sunday meeting, not to {D.AREA_MGR_SHORT}.",
             "Plan 3 slides: what happened, what it means for their customers, and one thing each person does this week.",
             "Type each title on a blank slide. No AI."],
   "hint": "Staff do not decide budgets. Ask: what will change in their work on Sunday?", "after": f"Compare your slide 1 with your slide 1 for {D.AREA_MGR_SHORT}. What changed?",
   "answer": [("ul", [f"Slide 1: Salmiya deposits fell {D.SALMIYA_PCT}% while the branch was closed for the {D.REFIT_WEEKS}-week refit.",
                      f"Slide 2: our customers waited the longest in Q3 ({D.WAIT_Q3['Salmiya']} minutes on average), and some moved money elsewhere.",
                      "Slide 3: one action, for example each person calls 10 customers who moved deposits during the refit.",
                      "The topic is the same as Task 1.1. The message and the ask change with the room."])]},
  {"task": "t14", "n": "1.3 · Round 2", "title": "From a staff slide to a customer screen", "tool": "PowerPoint, with Copilot if you like", "minutes": 12, "files": [FILE_BAD],
   "steps": [f"Open slide 1 of {FILE_BAD} (the wall of bullets on digital banking).",
             "Rebuild it as one slide for the screen in the branch hall. The audience is customers who wait in line.",
             "One headline a customer cares about, one picture, at most 8 more words. Remove anything only staff should see."],
   "hint": "Which bullets would a customer care about? Which ones should never be on a public screen?", "after": "Show it to a neighbor for 5 seconds. Can they say what it asks them to do?",
   "answer": [("ul", ["Headline close to “Open your account online, no visit needed”.", "One picture of the app or a phone, and one action: scan a QR code or ask a teller.",
                      "Removed: the 14 IT incidents, staff training and marketing plans. They are internal, so they never go on a public screen.",
                      "Same skill as Task 1.3 (cut, then one message), but the reader and the data rules changed."])]},
  {"task": "t15", "n": "1.4 · Round 2", "title": "A storyline for a yes or no decision", "tool": "Copilot, or Claude if your account is ready", "minutes": 15, "files": [FILE_BRIEF],
   "steps": [f"Download {FILE_BRIEF}. The reader is the Retail committee. They must approve or reject the {DG['name']} pilot.",
             "Ask the tool for 5 headline titles, answer first, using only the brief. Ask it to mark NOT IN SOURCE for anything missing.",
             "Edit the titles until slide 1 says the decision you want and the last slide says the risk you accept."],
   "hint": "In Task 1.4 you reported a result. Here you ask for a decision. What must slide 1 say?", "after": "Read only your 5 titles to a neighbor. Would they vote yes?",
   "answer": [("ul", [f"Slide 1: approve a {DG['name']} pilot in {DG['where'].split(',')[0]}, opening {DG['open']}, for {kwd(DG['cost'], 0)}.",
                      f"Evidence: {DG['accounts_6m']:,} new accounts in 6 months, a {DG['wait_target']}-minute wait target, {DG['staff']} staff, payback in {DG['payback_months']} months.",
                      f"Risks slide: {DG['risks'][0].lower()}; {DG['risks'][1].lower()}; {DG['risks'][2].lower()}.",
                      "Last slide: the decision and the date. Any number not in the brief is marked NOT IN SOURCE."])]},
  {"task": "t16", "n": "1.5 · Round 2", "title": "One slide, a new judge", "tool": "Your strongest tool from Task 1.5", "minutes": 12, "files": [FILE_BRIEF],
   "steps": ["Pick the tool that scored best on your scorecard in Task 1.5.", f"Build only the numbers slide from {FILE_BRIEF}: one chart, one headline title.",
             "Put it next to a neighbor's numbers slide from another tool. Score both on one question only: can the committee see the payback in 10 seconds?"],
   "hint": "Judge the tool on one job, not on the whole deck.", "after": "Say in one line which tool you would now pick for a numbers slide, and why.",
   "answer": [("ul", [f"A good slide shows the cost ({kwd(DG['cost'], 0)}) and the payback ({DG['payback_months']} months) with one highlighted number.",
                      "Typical: Gamma looks best but may add numbers; Claude gets the title right; Copilot keeps the template. Check every number in all three.",
                      "The point: the best tool depends on the job, so test it on the job you have."])]},
  {"task": "t17", "n": "1.6 · Round 2", "title": "One slide the CEO can read alone", "tool": "Your chosen tool", "minutes": 15, "files": [FILE_STORY, FILE_KPI],
   "steps": [f"{D.AREA_MGR_SHORT} wants to forward one slide from your deck v1 to the CEO, who will read it without you in the room.",
             "Build that one slide: a headline title, 3 numbers that prove it, and the ask with its cost and date.",
             "Check every number against your source."],
   "hint": "A slide read alone must work without your voice. Is the ask clear without you?", "after": "Swap with a neighbor. Can they say the ask in one breath?",
   "answer": [("ul", [f"Title close to “{D.KEY_HEADLINE}”.", f"Numbers: {kwd(D.SALMIYA_LOSS)} million lost, {D.SALMIYA_PCT}% down, every other branch up.",
                      f"Ask: {D.ASK} ({kwd(D.WINBACK_COST, 0)}, target {kwd(D.WINBACK_TARGET)} million back by end of Q1 2027)."])]},
  {"task": "t13", "n": "1.7 · Round 2", "title": "Clean a message before you ask AI", "tool": "Word or Notepad, no AI", "minutes": 8, "files": [],
   "steps": ["A colleague wants AI to turn this note into a slide. Copy it into a blank document:",
             "“Mr. Yousef Al-Saleh (civil ID 288041700123, mobile 6655 0192) complained on 3 November that the Jahra ATM kept his card. His salary of KWD 1,450 was paid the same day. Please add this to the service slide.”",
             "Remove or replace every personal item. Then write one line: which tool may see the clean version, and why."],
   "hint": "Count the items that point to one person, or are private. There are 4.", "after": "Compare your count with a neighbor.",
   "answer": [("ul", ["The 4 items: the name, the civil ID, the mobile number and the salary.",
                      "Clean version: “A customer complained in November that the Jahra ATM kept a card.”",
                      "Which tool: the clean line is amber at most (internal), so only a bank-approved tool such as Copilot in the bank's Microsoft 365. All of this text is fictional."])]},
 ],
 2: [
  {"task": "t21", "n": "2.1 · Round 2", "title": "Hot seat: the branch team asks", "tool": "Claude + a partner", "minutes": 15, "files": [FILE_DECK],
   "steps": [f"Your partner now plays a Salmiya teller, not {D.CFO.split()[0]}. Use your deck v1 or {FILE_DECK}.",
             "Ask Claude for the 3 questions a worried teller would ask about the win-back campaign. Do not answer yet.",
             "Your partner asks them one at a time. Answer in plain words, with no finance terms."],
   "hint": "A teller asks: what changes for me, who does the calls, and what happens if it fails?", "after": "Which answer was harder: the CFO's money question or the teller's work question?",
   "answer": [("ul", ["Typical questions: will I have targets, who calls the customers and when, what if customers complain about the calls.",
                      "Good answers are short, name an owner and a date, and use no finance words.", "Same skill as Task 2.1, but the audience wants clarity, not proof."])]},
  {"task": "t22", "n": "2.2 · Round 2", "title": "A hook and a close for the wallet", "tool": "Claude", "minutes": 12, "files": [FILE_WALLET],
   "steps": [f"Use {FILE_WALLET}. The audience is the Executive Committee. You have 3 minutes.",
             "Write 3 opening lines under 20 words: a number, a question, a short customer story. Use only facts from the memo.",
             "Write one closing line: one ask and a date."],
   "hint": "Which number in the memo surprises a senior manager most?", "after": "Read your best hook to a neighbor without notes.",
   "answer": [("ul", [f"Number hook: built on the survey: {W['survey'].split(', ', 1)[1]}.",
                      f"Close: approve the {W['name']} staff pilot for {W['pilot']}, ahead of the launch on {W['launch']}.",
                      "Different from Task 2.2: a new product and a new audience, the same hook and close skills."])]},
  {"task": "t23", "n": "2.3 · Round 2", "title": "Trio round with an interruption", "tool": "Your deck and a timer", "minutes": 15, "files": [],
   "steps": ["Same trios, new roles. Present for 3 minutes.", "At minute 2, one listener interrupts with one hard question.",
             "Answer in under 20 seconds, then go back to your story. The feedback is only about the interruption: did you recover?"],
   "hint": "Answer, then bridge back: “That is why the next slide matters.”", "after": "Write one line: your sentence for getting back on track.",
   "answer": [("ul", ["Good recovery: a short answer, a number if you have one, then a bridge back to the main message.",
                      "Weak recovery: a long answer, losing the ask, or skipping to the end.", "Same skill as Task 2.3 (practice with feedback), with a new goal: handling the room."])]},
  {"task": "t24", "n": "2.4 · Round 2", "title": "Cold brief 2: the board version", "tool": "Any tool", "minutes": 15, "files": [FILE_BRIEF],
   "steps": [f"New material: {FILE_BRIEF}. The audience is the board. They have 5 minutes and care most about risk.",
             "Build 3 slides only: the decision, the risk and how you control it, the cost and the payback.", "Check every number against the brief."],
   "hint": "A board asks first: is it safe? Lead the risk slide with your answer, not the list.", "after": "One volunteer pitches in 90 seconds. The room says what the board would ask first.",
   "answer": [("ul", [f"Slide 1: approve a {DG['name']} pilot, opening {DG['open']}.",
                      f"Slide 2: the 3 risks from the brief, each with a control (for example daily cash checks on the machines).",
                      f"Slide 3: {kwd(DG['cost'], 0)}, payback in {DG['payback_months']} months.",
                      "Same skill as Task 2.4 (new material, fast), with a new audience and a new source."])]},
 ],
}
# Day 2 rebuild (Aya, 2026-12-16): the Day 2 copies of Tasks 1.5, 1.4, 1.6 and 1.7 get the same Round 2, renumbered.
# The kept Day 2 tasks move to 2.4 and 2.5. The trios and the cold brief are cut, so their Round 2 goes too.
import copy as _copy
from content_demos import renum, DAY2_NUM, DAY2_OLD
_by = {r["task"]: r for r in ROUNDS[1]}
_old2 = {r["task"]: r for r in ROUNDS[2]}
def _d2(src, new):
    r = renum(_copy.deepcopy(_by[src]), dict(DAY2_NUM, **{src_n: dst for src_n, dst in (("1.5 · Round 2", "2.1 · Round 2"), ("1.4 · Round 2", "2.2 · Round 2"),
                                                                                        ("1.6 · Round 2", "2.3 · Round 2"), ("1.7 · Round 2", "2.6 · Round 2"))}))
    r["task"] = new
    return r
_final_r2 = {"task": "u17", "n": "2.3 · Round 2", "title": "Your story in 60 seconds", "tool": "Your deck and a timer", "minutes": 8, "files": [],
   "steps": ["Start a 60-second timer.", "Tell your story with only three slides: the lesson, the one number, and what a bank should do.", "Do it again and cut one sentence each time until it fits."],
   "hint": "If the lesson does not fit in one breath, it is not clear yet.", "after": "Tell it to a neighbor. Can they say the lesson back to you?",
   "answer": [("ul", ["A good 60-second version has the lesson, one checked number and one action.", "Same skill as Task 2.3, with a new goal: the shortest possible version."])]}
ROUNDS[2] = [_d2("t16", "u16"), _d2("t15", "u15"), _final_r2,
             dict(renum(_old2["t21"], dict(DAY2_OLD, **{"2.1 · Round 2": "2.4 · Round 2"})), task="t21"),
             dict(renum(_old2["t22"], dict(DAY2_OLD, **{"2.2 · Round 2": "2.5 · Round 2"})), task="t22"),
             _d2("t13", "u13")]
ROUNDS[2][1]["tool"] = "Claude"
ROUNDS[2][0]["steps"] = [x.replace("Pick the tool that scored best", "Pick the tool that scored best (Gamma, Claude or PowerPoint with Copilot)") for x in ROUNDS[2][0]["steps"]]

LEVEL_ROUND = {r["task"]: r["n"] for d in ROUNDS.values() for r in d}

# PowerPoint with Copilot set (Aya, 2026-12-16): the five kinds of PowerPoint exercise she wants, as extras on Day 1 (Exercise P1 to P5).
from content_demos import FILE_DRAFT
_MENU_NOTE = "Menu names can differ by Office version. If you cannot find it, ask Copilot in its pane, for example “Visualize this slide”."
PPT = [
  {"n": "P1", "title": "PowerPoint: from a document to a deck", "tool": "PowerPoint with Copilot", "minutes": 12, "files": [FILE_REPORT],
   "steps": [f"Save {FILE_REPORT} to your OneDrive. Copilot can only open files saved there or in SharePoint.",
             "In PowerPoint, choose New presentation, open Copilot and pick “Create a presentation from file”. Choose the report.",
             "Read only the titles. Rewrite each topic title as a headline, and check every number against the report."],
   "hint": "Does slide 1 say the Salmiya drop, or only “Overview”?", "after": "Count how many titles you had to rewrite.",
   "answer": [("ul", ["Copilot usually builds topic titles (Overview, Deposits, Next Steps) and may miss the main message.",
                      f"Fix: slide 1 close to “{D.KEY_HEADLINE}”, then the evidence, then the ask.",
                      "Any number not in the report is deleted. Copilot saves time on structure, not on the message."])]},
  {"n": "P2", "title": "PowerPoint: from a prompt to a deck", "tool": "PowerPoint with Copilot", "minutes": 12, "files": [FILE_BRIEF],
   "steps": [f"Open a new presentation. In Copilot, type a one-line prompt: “Create a presentation about {DG['name']}.” Look at the result.",
             f"Start again with a briefed prompt: the goal (approve a pilot), the context (the Retail committee, 5 minutes), the source (paste the key facts from {FILE_BRIEF}) and what good looks like (5 slides, headline titles).",
             "Put the two decks side by side. Which one could you present after 5 minutes of edits?"],
   "hint": "Without a source, Copilot fills the gaps with general text. Check for numbers that are not in the brief.", "after": "Write one line: what did the briefed prompt change most?",
   "answer": [("ul", ["One-line prompt: a general deck about digital branches, generic titles, possibly invented numbers.",
                      f"Briefed prompt: the decision on slide 1, the brief's numbers ({kwd(DG['cost'], 0)}, {DG['accounts_6m']:,} accounts, payback in {DG['payback_months']} months), titles closer to findings.",
                      "Same lesson as the morning: brief it like a colleague."])]},
  {"n": "P3", "title": "PowerPoint: fix a deck with Copilot's help", "tool": "PowerPoint with Copilot", "minutes": 12, "files": [FILE_DRAFT, FILE_REPORT],
   "steps": [f"Open {FILE_DRAFT} in PowerPoint and attach or open {FILE_REPORT} next to it.",
             "Ask Copilot: “Rewrite each slide title as a full sentence that states the finding.” Keep the titles you agree with.",
             "Then fix the facts yourself: Copilot cannot know which numbers are wrong unless you check them against the report."],
   "hint": "Copilot can improve the wording. Only you can catch the invented 92%.", "after": "Which fix did Copilot do well, and which did you have to do yourself?",
   "answer": [("ul", ["Copilot rewrites the topic titles well but often keeps “All six branches grew” and the invented 92%.",
                      f"You fix the facts: Salmiya fell {D.SALMIYA_PCT}%, the report has no satisfaction score, and the pie chart becomes highlighted bars.",
                      "The point: AI fixes form fast, you own the facts."])]},
  {"n": "P4", "title": "PowerPoint: Designer for a cleaner slide", "tool": "PowerPoint Designer", "minutes": 10, "files": [FILE_DECK],
   "steps": [f"Open your deck v1, or {FILE_DECK}. Pick one slide with a title and 3 lines of text.",
             "Go to Design, then Designer (Design Ideas). Look at at least 3 ideas.",
             "Choose the one that keeps your headline clear and adds the least clutter. Remove any stock picture that does not support the message."],
   "hint": "A pretty layout that hides the headline is worse than a plain slide. Ask: where does the eye go first?", "after": "Show a neighbor the before and after for 5 seconds each.",
   "answer": [("ul", ["A good choice keeps the headline big, uses one picture or icon that supports it, and does not add decoration.",
                      "Watch for: stock photos with people who are not bank staff, icons that add no meaning, and text made too small.",
                      "Designer works best on slides that already have one message."])]},
  {"n": "P5", "title": "PowerPoint: Copilot slide tools (visualize and review)", "tool": "PowerPoint with Copilot", "minutes": 12, "files": [FILE_BAD],
   "steps": [f"Open {FILE_BAD} and go to slide 1, the wall of bullets.",
             "Select the text and ask Copilot to visualize this slide, for example as a diagram or a timeline. Keep or undo the result.",
             "Then ask Copilot to analyze or review the slide: “What is the main message, and what should I cut?” Compare its advice with Mayer's rules.",
             _MENU_NOTE],
   "hint": "A visual only helps if it shows the one message. Seven bullets as seven boxes is still seven bullets.", "after": "Write one line: which Copilot tool would you use on your own deck tomorrow?",
   "answer": [("ul", ["Visualize: Copilot turns the bullets into a diagram. Good if you first cut to the 2 or 3 points that matter.",
                      "Review: Copilot often finds the missing headline and the extra text. Check that its suggested headline is true to the content.",
                      "Headline for this slide: “Online account opening launched in August and app downloads grew”. Cut the IT incidents and the training line."])]},
]
ROUNDS[1] = ROUNDS[1] + PPT    # listed after the Day 1 Round 2 exercises
