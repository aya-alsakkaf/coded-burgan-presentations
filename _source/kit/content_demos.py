# -*- coding: utf-8 -*-
"""Every demo and hands-on task: prompts, expected results, backups, answer keys and prompt-player data.
Numbers come from data.py, so the decks, lab pages, runbooks, backups and answer keys always match."""
import data as D
from data import kwd

FILE_REPORT = "liwan-branch-report-q3-2026.docx"
FILE_DRAFT = "liwan-ai-first-draft.pptx"
FILE_MEMO = "liwan-memo-to-anonymize.docx"
FILE_BAD = "liwan-bad-slides.pptx"
FILE_BRIEF = "liwan-digital-branch-brief.docx"
FILE_KPI = "liwan-branch-kpis-2026.xlsx"
FILE_STORY = "liwan-storyline-sample.docx"
FILE_DECK = "liwan-deck-v1-sample.pptx"
FILE_CARD = "presentation-feedback-card.docx"
FILE_WALLET = "liwan-wallet-launch-memo.docx"
ALL_FILES = [FILE_REPORT, FILE_DRAFT, FILE_MEMO, FILE_BAD, FILE_BRIEF, FILE_KPI, FILE_STORY, FILE_DECK, FILE_CARD, FILE_WALLET]

# lab page sections: sec -> (day, name)
BLOCK = {1: (1, "Opener"), 2: (1, "Block 1 · The 15-minute deck"), 3: (1, "Block 2 · Safe AI use in a bank"),
         4: (1, "Block 3 · The science of slides"), 5: (1, "Block 4 · Story before slides"),
         6: (1, "Block 5 · Tool face-off"), 7: (1, "Block 6 · Build sprint"),
         8: (2, "Block 1 · Know your audience"), 9: (2, "Block 2 · Openings, closes and delivery"),
         10: (2, "Block 3 · Practice rounds and coaching"), 11: (2, "Block 4 · Cold brief speed round")}

DEMOS = {}
def demo(did, **kw):
    kw.setdefault("stretch", []); kw.setdefault("stretch_prompts", []); kw.setdefault("files", []); kw.setdefault("prompts", [])
    kw["card"] = ("Task " if kw.get("hands_on") else "Demo ") + kw["skill"]
    DEMOS[did] = kw
def tbl(head, rows): return ("table", [head] + [list(r) for r in rows])
def joined(parts): return " ".join(v for _k, v in parts)

# ===================================================================== the four-part prompts (one place: opener, players, sheets)
STORY_P = [["Role", f"You are a senior analyst in Branch Performance at {D.BANK}. You write for busy senior managers."],
           ["Task", "Read the attached Q3 branch report. Find the one main message and build a storyline: 6 to 10 slide titles, each a full sentence that states a finding. Use only facts from the report."],
           ["Audience", f"The reader is {D.AREA_MGR}, the area manager. She has 10 minutes and must decide what to do next."],
           ["Format", "Answer first: the main message as slide 1, then the evidence, then the ask. A numbered list of titles, under 15 words each. After the list, quote the line in the report behind each title."]]
BRIEF_P = [["Role", f"You are a presentation designer for the Retail Banking committee at {D.BANK}."],
           ["Task", f"Build a 5-slide deck from the attached brief for {D.DIGI['name']}: the problem, the idea, the numbers, the risks, the decision we ask for."],
           ["Audience", "Five senior managers. They have 5 minutes and must approve or reject the pilot."],
           ["Format", "One message per slide, as a full-sentence title. Little text. One chart for the numbers. Use the bank's template if you can. Use only facts from the brief."]]
CHART_P = [["Role", f"You are a data analyst at {D.BANK}."],
           ["Task", f"Use code on the attached file {FILE_KPI}. Make one chart that shows how Salmiya deposits moved from June to September 2026 compared with the other five branches."],
           ["Audience", "Senior managers who will look at the chart for 10 seconds."],
           ["Format", "One chart, one message. Highlight Salmiya in one strong color and the other branches in gray. Write the title as a full sentence that states the finding. Show the numbers you used."]]
CFO_P = [["Role", f"You are {D.CFO}, the chief financial officer of {D.BANK}. You are skeptical and careful with money."],
         ["Task", "Read the attached deck. Ask the 5 hardest questions you would ask before you approve it. Focus on numbers, risks and who owns the result."],
         ["Audience", "The presenter, who will answer you in the meeting."],
         ["Format", "A numbered list of 5 short questions. After each, name the slide it challenges. Do not answer the questions."]]
HOOK_P = [["Role", "You are a speech coach for senior bankers."],
          ["Task", f"Write 3 different opening lines for a 3-minute talk with this main message: {D.KEY_MESSAGE}. Use only facts from the attached storyline."],
          ["Audience", "Senior managers who have heard many branch reviews this week."],
          ["Format", "Three options, under 20 words each: one starts with a number, one with a question, one with a short customer story. No customer names. No greetings."]]
WEAK_P = "Make a presentation from this report."

DRAFT_LINES = [("“Total deposits reached KWD 171.0 million”", "green"), ("“All six branches grew in Q3”", "red"),
               ("“Customer satisfaction rose to 92%”", "red"), ("“Sharq: KWD 42.9 million”", "green"),
               ("Slide titles “Overview”, “Deposits”, “New Accounts”", "red"), ("A pie chart of new accounts by branch", "red"),
               ("“Salmiya: KWD 29.5 million”", "green"), ("“Continue the current strategy”", "red")]
DRAFT_LABELS = {"green": "Matches the report", "red": "Mistake: fix it"}

SAFE = [("green", "Green: go ahead", "Public or fictional data. Your own wording and ideas.", ["The Liwan sample files", "A public annual report", "Your own slide titles with no bank figures"]),
        ("amber", "Amber: approved tool, minimum data", "Internal content, only in a tool the bank approved, with names and numbers removed.", ["An internal update with no customer data", "Branch totals with no names"]),
        ("red", "Red: never in an outside AI tool", "Customer data, account numbers, civil IDs, salaries, confidential board material.", ["A customer complaint with names", "A salary list", "Board papers marked confidential"])]
SORT = [("Turn the Liwan sample report into a storyline", "green"), ("Paste a customer complaint with the customer's name and account number", "red"),
        ("Rewrite your own slide titles to make them shorter", "green"), ("Summarize an internal branch update in a bank-approved tool, no customer data", "amber"),
        ("Upload the salary list to make a chart for HR", "red"), ("Ask for chart ideas for branch totals with no names, in an approved tool", "amber"),
        ("Paste board papers marked confidential into a free AI account", "red"), ("Ask for three hooks for a talk on a public topic", "green")]
SORT_LABELS = {"green": "Green · go ahead", "amber": "Amber · approved tool, no names", "red": "Red · never in an outside tool"}

STORY_RESULT = [[str(i + 1), t] for i, t in enumerate(D.STORYLINE)]
TOOL_TABLE = [["", "PowerPoint with Copilot", "Claude", "Gamma"],
              ["Best at", "Works in the bank's template and Microsoft 365", "Storyline, critique, hard questions, editable slides", "A polished visual draft in minutes"],
              ["Weak at", "Generic first drafts; needs a license", "Plain design without a template; prompt quality matters", "Brand control; PowerPoint export loses some styling"],
              ["Data", "Stays inside the bank's Microsoft 365", "Outside account: green data only unless approved", "Third-party web tool: green data only"]]

# ===================================================================== DAY 1
demo("d0", day=1, skill="1.0", sec=1, title="A weak prompt and a strong prompt", tool="Claude", files=[FILE_REPORT], kind="showcase",
 setup=["[T] Open claude.ai in two browser windows. Attach the branch report in both.", "[T] Paste the weak prompt in one window and the strong prompt in the other."],
 prompts=[("Weak", WEAK_P), ("Strong", joined(STORY_P))],
 expected=f"Weak: six topic titles (Overview, Deposits, Accounts...) and no main message. Strong: slide 1 says {D.KEY_HEADLINE}, then the evidence, then the ask.",
 say="Same tool, same report. The only thing I changed is what I asked for.",
 point="AI is fast, not smart. You are the editor: you decide the message.",
 backup=[("h", "Weak prompt: typical titles"), ("ul", D.AI_DRAFT_TITLES), ("h", "Strong prompt: typical storyline"), ("ul", D.STORYLINE)],
 fallback="Play the weak and strong opener in the deck.",
 hint="Read only the titles. Which list tells you what to do?")

demo("t11", day=1, skill="1.1", sec=2, title="Plan a deck by hand in 12 minutes", tool="Paper and pen", files=[FILE_REPORT], kind="task", hands_on=True, minutes=12, solo="on your own",
 setup=[f"Download {FILE_REPORT} and open it. You have 12 minutes.", f"Plan 3 slides for {D.AREA_MGR_SHORT}, the area manager: write each title and sketch what is on it.", "No AI. Paper, pen and the report."],
 expected=f"Most people write topic titles. Few find the Salmiya drop on page 2. The best plans open with {D.KEY_HEADLINE}.",
 say="Feel how long the thinking takes. Then we will see what AI does in 90 seconds.",
 point="The hard part of a deck is the message, not the slides.",
 backup=[("h", "A strong 3-slide plan"), ("ol", D.STORYLINE[:1] + [D.STORYLINE[2], D.ASK])],
 answer=[("h", "What a strong plan has"), ("ul", [f"Slide 1 states the main message: {D.KEY_HEADLINE}.", "The evidence slide uses the numbers from page 2 (Q2 KWD 33.5 million, Q3 KWD 29.5 million).", "The last slide asks for a decision."]),
         ("note", "The key finding is on page 2, under “Other items”. Most people miss it in 12 minutes.")],
 deliverable="3 slide titles and one sketch, on paper.",
 fallback="Anyone without a printout reads the report on screen.",
 hint="Read the whole report, including page 2, before you write a title.",
 stretch=[f"Write the one sentence {D.AREA_MGR_SHORT} must remember after the meeting."])

demo("d12", day=1, skill="1.2", sec=2, title="AI builds the deck in 90 seconds", tool="Gamma", files=[FILE_REPORT, FILE_DRAFT], kind="sort",
 setup=["[T] In Gamma, choose Create new, then Generate, paste the weak prompt and attach or paste the report text. Generate 6 cards.", "[T] While it builds, ask the room to time it.",
        "Tap each line on the slide: does it match the report, or is it a mistake?", f"After class, download {FILE_DRAFT} and {FILE_REPORT}. Find the invented number and the real main message yourself."],
 prompts=[("Weak prompt", WEAK_P)],
 expected="A good-looking deck in about 90 seconds that hides four kinds of mistake: one invented, one wrong message, generic titles, one useless chart.",
 say="It looks finished. Is it right? Let's check every line against the report.",
 point="AI is fast, not smart. A polished deck can carry the wrong message.",
 backup=[("h", "The AI first draft (backup file)"), ("p", f"Open {FILE_DRAFT}: the deck Gamma typically builds from the weak prompt."), tbl(["Mistake", "The draft says", "Why it is wrong"], D.AI_MISTAKES)],
 fallback=f"If Gamma is slow or blocked, open {FILE_DRAFT} and run the hunt on it.",
 hint="Five lines are red. They show four kinds of mistake: an invented number, the wrong message (two lines), topic titles and a chart with no point.")

demo("d13", day=1, skill="1.3", sec=3, title="Green, amber or red?", tool="The safe-use card", files=[], kind="sort",
 setup=["Read each card aloud. The room calls green, amber or red, then tap the card."],
 expected="Green: sample report, own titles, public-topic hooks. Amber: internal update or branch totals in an approved tool. Red: customer complaint with names, salary list, confidential board papers.",
 say="Before you paste anything, look at the light.",
 point="Sort first. The bank's policy comes before the color.",
 backup=[tbl(["Task", "Color"], [(t, c.title()) for t, c in SORT])],
 fallback="Read the answers from the backup table.",
 hint="Ask: is there a name, a number that identifies a person, or anything confidential?")

demo("t13", day=1, skill="1.3", sec=3, title="Make a memo safe before AI sees it", tool="Word, by hand", files=[FILE_MEMO], kind="task", hands_on=True, minutes=8, solo="on your own",
 setup=[f"Download {FILE_MEMO} and open it in Word.", "Find every item that identifies a customer or is personal.", "Replace each one with a neutral label, for example [Customer A] or [removed].", "Keep the story: what happened and why it matters."],
 expected="7 items replaced: " + "; ".join(f"{a} ({b})" for a, b, _c in D.MEMO_ITEMS) + ".",
 say="The story stays. The person disappears.",
 point="Remove the person, keep the point. Then follow the bank's policy.",
 backup=[tbl(["Item", "In the memo", "Replace with"], D.MEMO_ITEMS)],
 answer=[("h", "The 7 items to remove"), tbl(["Item", "In the memo", "Replace with"], D.MEMO_ITEMS),
         ("note", "Also accept: removing the salary amount entirely, or writing “a salary customer”. The 40-minute wait and the date may stay: they identify nobody.")],
 deliverable="A safe version of the memo with 7 items replaced.",
 fallback="Pairs who finish early check each other's memo.",
 hint="There are 7 items: 2 names, 2 account numbers, a civil ID, a mobile number and a salary.",
 stretch=["Write the one question you would ask Compliance before you use a real complaint in a deck."])

COLUMBIA = [("Review of Test Data Indicates Conservatism for Tile Penetration", "title"),
            ("The existing SOFI on tile test data used to create Crater was reviewed along with STS-87 Southern Tile damage data", "l1"),
            ("Crater overpredicted penetration of tile coating significantly", "l2"),
            ("Significant energy is required for the softer SOFI particle to penetrate the relatively hard tile coating", "l1"),
            ("Test results do show that it is possible at sufficient mass and velocity", "l2"),
            ("Conversely, once tile is penetrated SOFI can cause significant damage", "l1"),
            ("Flight condition is significantly outside of test database", "l1"),
            ("Volume of ramp is 1920cu in vs 3 cu in for test", "l2 hit")]
demo("d14", day=1, skill="1.4", sec=4, title="Slide autopsy: the Columbia slide", tool="A real slide, recreated", files=[], kind="widget",
 setup=["Pairs read the recreated slide for 2 minutes.", "Find the line that matters most, then press Reveal."],
 expected="The last, smallest line: the foam was about 1,920 cubic inches against 3 in the tests, about 640 times larger. The title says the opposite of what it means.",
 say="This slide was shown to NASA engineers in 2003. Find the line that should have stopped the room.",
 point="Bullets and a calm title can hide the one thing that matters.",
 backup=[("p", "Answer: “Volume of ramp is 1920cu in vs 3 cu in for test”. The real debris was about 640 times bigger than anything tested, so the test data could not support the reassuring title.")],
 fallback="Read the slide aloud and ask the room to vote on the most important line.",
 hint="Look at the size of the text, not only the words.")

demo("t14", day=1, skill="1.4", sec=4, title="Makeover battle: rebuild 3 bad slides", tool="PowerPoint, Claude or paper", files=[FILE_BAD], kind="task", hands_on=True, minutes=17, solo="teams of 4",
 setup=[f"Download {FILE_BAD}: a wall of bullets, a cluttered chart and a topic title.", "For each slide: write a full-sentence headline, cut what does not support it, show one picture or chart.",
        "Rebuild the slides in PowerPoint, or sketch them on paper.", "Stick your best slide on the wall for the dot vote."],
 prompts=[("Optional: ask Claude for headline ideas", "Here is the text of a slide. Suggest 3 full-sentence headlines, under 12 words each, that state the main finding. Then list which lines I can cut. Slide text: [paste the slide text]")],
 expected="Three rebuilt slides with headlines like: " + "; ".join(f"“{h}”" for _a, _b, _c, h in D.BAD_SLIDES) + ".",
 say="Use the evidence, not taste: one message, a headline that says it, less text.",
 point="One message per slide, stated in the title.",
 backup=[tbl(["Bad slide", "Problem", "A strong headline"], [(b, a, h) for a, b, _c, h in D.BAD_SLIDES])],
 answer=[("h", "Model headlines"), tbl(["Bad slide", "Problem", "A strong headline"], [(b, a, h) for a, b, _c, h in D.BAD_SLIDES]),
         ("ul", ["Slide 1: keep 2 of the 7 bullets, with the headline as the title.", "Slide 2: one bar per branch, Salmiya in a strong color, the rest gray, no legend.", "Slide 3: the headline states the finding, the 3 numbers become one small chart or 3 big numbers."]),
         ("note", "Accept any headline that is a full sentence and states one finding from the slide's own data.")],
 deliverable="3 rebuilt slides (or sketches) per team, and one on the wall.",
 fallback="Teams without a laptop sketch on A3 paper.",
 hint="Ask of every line: does it support the headline? If not, cut it.",
 stretch=["Write a 2-line speaker note for your best slide: what you say that is not on the slide."])

demo("d15", day=1, skill="1.5", sec=5, title="Claude finds the storyline in a report", tool="Claude", files=[FILE_REPORT], kind="player",
 setup=[f"Download {FILE_REPORT}. In claude.ai, start a new chat and attach it with the paperclip (+).", "Copy the four-part prompt and paste it. Read the titles alone, top to bottom."],
 prompts=[("Storyline prompt", joined(STORY_P))],
 expected=f"8 headline titles that open with {D.KEY_HEADLINE}, give the evidence and end with the ask, each with the line from the report behind it.",
 say="Claude reads 2 pages in seconds. It still needs you to tell it who the reader is and what they must decide.",
 point="Answer first. Every title is a finding. Check each one against the report.",
 backup=[("h", "Typical storyline"), tbl(["#", "Headline title"], STORY_RESULT)],
 fallback="Show the backup storyline on the screen.",
 hint="Read only the titles. Do they tell the story? Is every number in the report?",
 player={"parts": STORY_P, "table": [["#", "Headline title"]] + STORY_RESULT[:5], "best": 1,
         "reco": ["<b>Answer first:</b> slide 1 is the main message.", "<b>Every title is a finding</b>, not a topic.", "<b>Check:</b> every number is in the report. Delete what is not."],
         "control": "Read the titles alone. Check every number against the report."})

demo("t15", day=1, skill="1.5", sec=5, title="Build your storyline before any slide", tool="Claude", files=[FILE_REPORT, FILE_STORY], kind="task", hands_on=True, minutes=25, solo="on your own",
 setup=["Download the branch report, or use your own material in a bank-approved tool.", "In claude.ai, open a new chat, attach the file, paste the storyline prompt. Change the reader and decision.",
        "Edit the titles yourself until they tell the story with no slides.", "Swap with a partner: they read only your titles and retell your story."],
 prompts=[("Storyline prompt", joined(STORY_P)),
          ("Test the gaps", "Read my storyline as the area manager. What would you ask after slide 3? Which title is not supported by the report?")],
 expected="6 to 10 headline titles that start with the main message and end with an ask. A partner can retell the story from the titles alone.",
 say="If your partner cannot retell it from the titles, the deck will not work either.",
 point="Story before slides.",
 backup=[("h", "Model storyline"), tbl(["#", "Headline title"], STORY_RESULT)],
 answer=[("h", "What a good storyline has"), ("ul", ["Slide 1 states the main message (answer first).", "Every title is a full sentence with a finding.", "The evidence titles each carry one number from the source.", "The last title is the ask: what, how much, by when."]),
         ("h", "Model storyline for the Liwan report"), tbl(["#", "Headline title"], STORY_RESULT)],
 deliverable="6 to 10 headline titles on one page.",
 fallback=f"Anyone stuck starts from {FILE_STORY} and adapts it.",
 hint="Write the ask first, then the main message, then only the evidence that leads there.",
 stretch=["Ask Claude: “What would a CEO ask after slide 3?” Add the missing answer to your storyline."])

demo("d16", day=1, skill="1.6", sec=6, title="The same brief in three tools", tool="PowerPoint with Copilot · Claude · Gamma", files=[FILE_BRIEF], kind="player",
 setup=[f"[T] Before class, run the brief prompt in all three tools with {FILE_BRIEF}. Keep the three results open in three tabs.", "[T] Show each result for 1 minute."],
 prompts=[("Brief prompt (all three tools)", joined(BRIEF_P))],
 expected="PowerPoint with Copilot: on template, generic titles. Claude: the strongest storyline and titles, plain design. Gamma: the most polished look, some invented images, export loses some styling.",
 say="Same brief, three tools. Look for what each one does best, and what you would have to fix.",
 point="Pick the tool for the job: thinking, template, or visual speed.",
 backup=[tbl(TOOL_TABLE[0], TOOL_TABLE[1:])],
 fallback="Show the backup table and the three saved results.",
 hint="Score each draft on speed, quality, brand control, editing and data safety.",
 player={"parts": BRIEF_P, "table": TOOL_TABLE, "best": 2,
         "reco": ["<b>PowerPoint with Copilot:</b> template and data stay in the bank.", "<b>Claude:</b> the thinking, the titles, the hard questions.", "<b>Gamma:</b> visual speed, then check the export."],
         "control": "Choose the tool for the job. Check every fact against the brief."})

demo("t16", day=1, skill="1.6", sec=6, title="Tool face-off: three teams, one brief", tool="Your team's tool", files=[FILE_BRIEF], kind="task", hands_on=True, minutes=20, solo="three teams of about 7",
 setup=[f"Download {FILE_BRIEF}. Your team gets one tool: PowerPoint with Copilot, Claude or Gamma.", "Build the 5-slide deck in 20 minutes. One person drives, the others check facts and design.",
        "Prepare a 3-minute demo: show the deck, then say honestly what the tool did well and badly.", "After the demos, score every tool on the scorecard."],
 prompts=[("Brief prompt", joined(BRIEF_P))],
 expected="Three 5-slide drafts and a room scorecard. Typical result: Gamma wins speed and look, Claude wins storyline and titles, PowerPoint with Copilot wins template and data safety.",
 say="Be honest in your demo. The weaknesses are the useful part.",
 point="No tool wins everything. You choose by the job and the data.",
 backup=[tbl(TOOL_TABLE[0], TOOL_TABLE[1:])],
 answer=[("h", "Scorecard: what a fair result looks like"), tbl(TOOL_TABLE[0], TOOL_TABLE[1:]),
         ("note", "Any ranking is fine if the team can point to evidence in its own draft. Check that every number on the slides is in the brief: KWD 180,000, 1,200 accounts, under 4 minutes, 3 staff, about 30 months.")],
 deliverable="A 5-slide draft per team and the filled scorecard.",
 fallback="If a tool is blocked, that team works from the trainer's saved result and critiques it.",
 hint="Check every number against the brief. Tools invent numbers and images.",
 stretch=["Export the Gamma draft to PowerPoint and list what broke."])

demo("d17", day=1, skill="1.7", sec=7, title="One chart, one message", tool="Claude", files=[FILE_KPI], kind="player",
 setup=[f"Download {FILE_KPI}. In claude.ai, start a new chat and attach it.", "Copy the chart prompt and paste it. Check four numbers against the file: Salmiya in June and September, and Sharq in June and September."],
 prompts=[("Chart prompt", joined(CHART_P))],
 expected="A highlighted chart where only Salmiya drops between June and September and the five other branches rise; the heading states the drop as a sentence.",
 say="The chart has one job: make the room see the drop in 10 seconds.",
 point="Highlight the point. Gray the rest. Say it in the title.",
 backup=[tbl(["Branch", "June (KWD m)", "September (KWD m)", "Change"], [(b, f"{D.DEP_Q2[b]:.1f}", f"{D.DEP_Q3[b]:.1f}", f"{D.pct(b):+d}%") for b in D.BRANCHES])],
 fallback="Show the backup table and draw the chart in PowerPoint live.",
 hint="Check the June and September numbers for Salmiya in the file.",
 player={"parts": CHART_P, "table": [["Branch", "June", "September", "Change"]] + [[b, f"{D.DEP_Q2[b]:.1f}", f"{D.DEP_Q3[b]:.1f}", f"{D.pct(b):+d}%"] for b in D.BRANCHES], "best": 3,
         "reco": [f"<b>Title:</b> {D.KEY_HEADLINE}.", "<b>Salmiya</b> in one strong color, the rest gray.", "<b>Check:</b> 33.5 and 29.5 are in the file."],
         "control": "One chart, one message. Check the numbers in the file."})

demo("t17", day=1, skill="1.7", sec=7, title="Build deck v1", tool="Your chosen tool", files=[FILE_KPI, FILE_STORY], kind="task", hands_on=True, minutes=27, solo="on your own",
 setup=[f"Open your storyline from Task 1.5, or download {FILE_STORY}.", "Build 8 to 10 slides in your chosen tool: one title per slide from your storyline.", "Add one data slide: one chart, one message. Reuse the Demo 1.7 chart prompt.",
        "Check every number and claim against your source. Raise your hand for a 1-to-1 check."],
 prompts=[("Build from the storyline", "Build one slide for each of these headline titles. Keep each title exactly as written. Under each title, add only the evidence that supports it, as one chart, one picture or at most 3 short lines. Titles: [paste your storyline]"),
          ("Check against the evidence", "Check this deck against these rules: one message per slide, the title states it, little text, one chart with one point, answer first. List each slide that breaks a rule and how to fix it.")],
 expected="Deck v1: 8 to 10 slides, full-sentence titles, one data slide with a highlighted chart, every number traceable to the source.",
 say="This is version 1. Tomorrow it meets an audience.",
 point="AI drafts the deck. You own the message.",
 backup=[("p", f"Model deck v1: {FILE_DECK} (8 headline slides and one highlighted chart).")],
 answer=[("h", "Deck v1 checklist (coach)"), ("ul", ["Slide 1 states the main message.", "Every title is a full sentence.", "One data slide with one point, highlighted.", "No customer data on any slide.", "Every number appears in the source."])],
 deliverable="Deck v1: 8 to 10 slides, saved and exported.",
 fallback=f"Anyone far behind starts from {FILE_STORY} and builds 5 slides.",
 hint="Copy your titles first. Fill the evidence second. Design last.",
 stretch=["Paste your deck into Claude with the “Check against the evidence” prompt, and fix what it finds."])

# ===================================================================== DAY 2
demo("d21", day=2, skill="2.1", sec=8, title="Claude plays a skeptical CFO", tool="Claude", files=[FILE_DECK], kind="player",
 setup=[f"In claude.ai, start a new chat and attach your deck v1 (or download {FILE_DECK}).", "Paste the CFO prompt. Do not answer yet: read the 5 questions first."],
 prompts=[("CFO prompt", joined(CFO_P))],
 expected="Five hard questions on the source of the numbers, the cost, the downside, the timing and the owner, each linked to a slide.",
 say="Better to hear these questions from Claude today than from the CFO tomorrow.",
 point="Use the questions to fix the deck and prepare short answers.",
 backup=[("h", "Typical CFO questions"), ("ol", D.CFO_QUESTIONS)],
 fallback="Show the backup questions on the screen.",
 hint="For each question: fix a slide, or prepare a one-sentence answer.",
 player={"parts": CFO_P, "table": [["#", "Question", "Slide"]] + [[str(i + 1), q, s] for i, (q, s) in enumerate(zip(D.CFO_QUESTIONS, ["4", "8", "7", "9", "9"]))], "best": 1,
         "reco": ["<b>Numbers:</b> where they come from.", "<b>Money:</b> what each dinar buys, and the downside.", "<b>Owner:</b> who answers for the result."],
         "control": "Fix the weak slides. Prepare one-sentence answers."})

demo("t21", day=2, skill="2.1", sec=8, title="Hot seat: answer the CFO", tool="Claude + a partner", files=[FILE_DECK], kind="task", hands_on=True, minutes=20, solo="in pairs",
 setup=[f"In claude.ai, start a new chat. Attach your deck v1 (or {FILE_DECK}) and paste the CFO prompt.", "Your partner plays the CFO and asks the 5 questions, one at a time. Answer in one or two sentences.",
        "Swap roles after 8 minutes.", "Fix the 3 weakest slides."],
 prompts=[("CFO prompt", joined(CFO_P))],
 expected="Each person fixes 3 slides and has 5 short answers ready.",
 say="Short answers win. If you need a long answer, the slide is missing something.",
 point="Test the deck before the room tests you.",
 backup=[("h", "Typical CFO questions"), ("ol", D.CFO_QUESTIONS)],
 answer=[("h", "What good looks like"), ("ul", ["Each answer is one or two sentences and uses a number from the deck.", "At least one slide changed because of a question.", "The owner of the result is named on a slide."])],
 deliverable="3 slides fixed and 5 short answers written.",
 fallback=f"Anyone without deck v1 uses {FILE_DECK}.",
 hint="If you cannot answer in two sentences, fix the slide.",
 stretch=[f"Ask Claude to play {D.COMPLIANCE}, the head of Compliance, and answer her 3 questions."],
 stretch_prompts=[("Compliance view", f"You are {D.COMPLIANCE}, head of Compliance at {D.BANK}. Read the attached deck. Ask 3 questions about customer data, approvals and risk. Do not answer them.")])

BINGO = ["A clear one-line message", "A pause before a key point", "A number that surprises", "A question to the room", "A short story",
         "Eye contact, not the slides", "Slides with one idea", "A clear ask at the end", "Jargon with no meaning"]
demo("d22b", day=2, skill="2.2", sec=9, title="TED bingo: spot the techniques", tool="Two TED clips", files=[], kind="widget",
 setup=["[T] Play 2 minutes of Will Stephen, How to sound smart in your TEDx talk, then 2 minutes of Julian Treasure, How to speak so that people want to listen.", "Teams tap a square each time they see the technique."],
 expected="The spoof shows every delivery trick with no content: pauses, a big number, a question, and no message. Treasure shows voice: pace, pitch, silence.",
 say="Delivery tricks without a message are a show. A message without delivery is a document. You need both.",
 point="Content first. Then delivery makes it land.",
 backup=[("p", "Clip timestamps are in the runbook. If the video does not play, read the two scripts aloud from the backup page.")],
 fallback="Read the spoof's opening lines aloud and let teams tap the squares.",
 hint="Which square did the spoof never fill? (A clear one-line message.)")

demo("d22", day=2, skill="2.2", sec=9, title="Three hooks from Claude", tool="Claude", files=[], kind="player",
 setup=["Open a new chat in claude.ai.", "Copy the hook prompt, paste it and replace its main message with your own. Pick one hook, then rewrite it in your own words."],
 prompts=[("Hook prompt", joined(HOOK_P))],
 expected="Three hooks: a number, a question and a short customer story with no names.",
 say="Claude gives you options. You pick the one you can say with conviction.",
 point="The first 20 seconds decide if the room listens.",
 backup=[tbl(["Type", "Hook"], D.HOOKS)],
 fallback="Show the backup hooks.",
 hint="Say each hook aloud. Keep the one that sounds like you.",
 player={"parts": HOOK_P, "table": [["Type", "Hook"]] + [list(h) for h in D.HOOKS], "best": 1,
         "reco": ["<b>A number</b> for a finance room.", "<b>A question</b> to make them think.", "<b>A story</b> to make them care."],
         "control": "Pick one. Rewrite it in your words. Check the facts."})

demo("t22", day=2, skill="2.2", sec=9, title="Rewrite your opening and your close", tool="Claude", files=[], kind="task", hands_on=True, minutes=15, solo="on your own",
 setup=["In claude.ai, start a new chat. Paste the hook prompt and replace its main message with your own.", "Rewrite your first slide: one hook, one line, no agenda.", "Rewrite your last slide: one action, an amount if any, and a date.", "Say both aloud to your neighbor."],
 prompts=[("Hook prompt", joined(HOOK_P)),
          ("Closing ask", "Here is my main message and what I need from the audience: [paste]. Write 3 versions of a closing slide: one sentence that states the action, the amount and the date. No “Thank you” and no “Questions?”.")],
 expected=f"A hook slide and a closing slide like: “{D.CLOSE_ASK}”",
 say="People remember the start and the end best. Spend your effort there.",
 point="Open with a hook. Close with an ask and a date.",
 backup=[tbl(["Type", "Hook"], D.HOOKS), ("p", f"Closing ask: {D.CLOSE_ASK}")],
 answer=[("h", "What good looks like"), ("ul", ["The first slide has no agenda and no greeting: it starts with the hook.", "The last slide names one action, the amount and the date.", "The hook and the close use the same main message."])],
 deliverable="A new first slide with a hook and a last slide with a clear ask and a date.",
 fallback="Anyone without their own deck uses the Liwan storyline.",
 hint="Your close should answer: what do you want, how much, by when?",
 stretch=["Write the first 20 words you will say. Then cut them to 12."])

demo("t23", day=2, skill="2.3", sec=10, title="Practice trios with feedback cards", tool="Your deck and the feedback card", files=[FILE_CARD], kind="task", hands_on=True, minutes=25, solo="trios",
 setup=[f"Download {FILE_CARD}, then print it or open it. Form a trio.", "Each person presents for 4 minutes. The other two fill the card.", "4 minutes of feedback: one thing that worked, one thing to change, where you got lost.", "Rotate until all three have presented. Then revise for 20 minutes."],
 expected="Each person presents once and receives two filled cards. Most common fixes: a clearer opening, fewer words per slide, a sharper ask.",
 say="Feedback is a gift with a structure: what worked, what to change, where I got lost.",
 point="Rehearse with real people before the real room.",
 backup=[("p", f"Use {FILE_CARD}. Aya coaches one trio at a time.")],
 answer=[("h", "Coach checklist"), ("ul", ["Did the trio keep to 4 minutes?", "Is every card filled with a specific note, not “nice”?", "Did each presenter change at least one slide after feedback?"])],
 deliverable="Two filled feedback cards received, and a revised deck.",
 fallback="If a trio runs late, cut the feedback to 2 minutes each.",
 hint="Ask: what one message do you remember, and where did you get lost?",
 stretch=["Rehearse your opening without looking at the slides."])

demo("t24", day=2, skill="2.4", sec=11, title="Cold brief: a new memo, 20 minutes", tool="A tool you did not use for your deck", files=[FILE_WALLET], kind="task", hands_on=True, minutes=20, solo="teams of 4",
 setup=[f"Download {FILE_WALLET}. Read it fresh, as if it arrived on your desk today.", "Find the decision first: what does the memo ask for, how much, and by when?", "Build a 5-slide deck in a tool you did not use for your own deck: storyline first, then slides.", "Two teams pitch in 2 minutes."],
 prompts=[("Storyline first", f"Read the attached memo about {D.WALLET['name']}. Write a 5-slide storyline for the Executive Committee: each title a full sentence with one finding, answer first, last slide the decision. Use only facts from the memo.")],
 expected=f"5 slides that open with the ask or the main finding ({D.WALLET['survey'].split(', ')[1]}) and end with the decision: approve the pilot and {kwd(D.WALLET['budget'], 0)}.",
 say="New material, same method. This is how you know you can do it alone.",
 point="Storyline, then slides, then check. On any material.",
 backup=[("h", "A model storyline"), ("ol", [f"Approve the {D.WALLET['name']} pilot and the {kwd(D.WALLET['budget'], 0)} budget today",
          "64% of customers under 35 would use a wallet each week", "Two competitors launched wallets in 2026", f"{D.WALLET['users_y1']:,} users in year 1, break-even in {D.WALLET['break_even']}",
          "Fraud controls and approval come first, then the launch on 1 March 2027"])],
 answer=[("h", "Model storyline"), ("ol", [f"Approve the {D.WALLET['name']} pilot and the {kwd(D.WALLET['budget'], 0)} budget today",
          "64% of customers under 35 would use a wallet each week", "Two competitors launched wallets in 2026", f"{D.WALLET['users_y1']:,} users in year 1, break-even in {D.WALLET['break_even']}",
          "Fraud controls and approval come first, then the launch on 1 March 2027"]),
         ("note", "Check that no team invents a market size, a fee or a launch city: none is in the memo.")],
 deliverable="A 5-slide deck per team.",
 fallback="If time is short, teams pitch the storyline only.",
 hint="Find the decision in the memo first. Build backwards from it.",
 stretch=["Add one native chart from the memo's numbers."])

SHOWCASE = {
 "eyebrow": "Opener · the same report", "title": "Same tool. Same report. <span class=\"hl\">Two prompts.</span>", "tool": "Claude", "file": FILE_REPORT,
 "weak": WEAK_P,
 "weak_answer": ["1. Q3 Branch Performance", "2. Overview · 3. Deposits · 4. New Accounts", "5. Customer Experience · 6. Next Steps"],
 "weak_flags": ["Topics, not findings", "No main message", "Who decides what?"],
 "parts": STORY_P,
 "table": [["Part", "Weak deck", "Strong deck"], ["Slide 1", "“Q3 Branch Performance”", f"“{D.KEY_HEADLINE}”"], ["Evidence", "Six branch totals", f"{kwd(D.SALMIYA_LOSS)} million moved"], ["Last slide", "“Next Steps”", "Approve the win-back campaign"]],
 "strong_answer": [f"<b>1.</b> {D.STORYLINE[0]}.", f"<b>3.</b> {D.STORYLINE[2]}.", f"<b>8.</b> {D.STORYLINE[7]}."],
 "strong_flags": ["Answer first", "Every title a finding", "Ends with an ask"],
 "score": [["Main message?", "Missing", "Slide 1"], ["Uses the report?", "Totals only", "Page 2 finding"], ["Ready to present?", "Start again", "After a check"]],
 "punch": "AI is fast, not smart.", "punch_sub": "Same tool, same report. You decide the message.",
}

AI_DEMOS = [k for k, v in DEMOS.items() if v.get("kind") in ("player", "showcase")]
