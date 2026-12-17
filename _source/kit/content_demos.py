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
BLOCK = {1: (1, "Opener"), 2: (1, "Block 1 · The 15-minute deck"), 3: (1, "Block 2 · The science of slides"),
         4: (1, "Block 3 · Story before slides"), 5: (1, "Block 4 · Tool face-off"),
         6: (1, "Block 5 · Build sprint"), 7: (1, "Block 6 · Safe AI use in a bank"),
         12: (2, "Block 1 · Meet Gamma"), 13: (2, "Block 2 · Meet Claude"), 14: (2, "Block 3 · Know your data and chart it"), 16: (2, "Block 7 · Your final project"),
         8: (2, "Block 4 · Know your audience"), 9: (2, "Block 5 · Openings and closes"), 15: (2, "Block 6 · Safe AI use in a bank")}

DEMOS = {}
def demo(did, **kw):
    kw.setdefault("stretch", []); kw.setdefault("stretch_prompts", []); kw.setdefault("files", []); kw.setdefault("prompts", [])
    kw["card"] = ("Task " if kw.get("hands_on") else "Demo ") + kw["skill"]
    DEMOS[did] = kw
def tbl(head, rows): return ("table", [head] + [list(r) for r in rows])
def joined(parts): return " ".join(v for _k, v in parts)

# ===================================================================== the briefs: Goal, Context, Source, Expectations (Microsoft's four elements)
# Plain sentences, any order. Each part is what only the presenter knows; the tool guesses the rest.
STORY_P = [["Goal", "Build a storyline for my Q3 branch update: 6 to 10 slide titles, each a full sentence that states one finding."],
           ["Context", f"I present to {D.AREA_MGR}, the area manager. She has 10 minutes and must decide what to do next, so she needs the main message first."],
           ["Source", "Use only the attached Q3 branch report. If something is not in the report, write NOT IN SOURCE."],
           ["Expectations", "Slide 1 is the main message, then the evidence, then the ask. Keep each title under 15 words. After the list, quote the line in the report behind each title."]]
BRIEF_P = [["Goal", f"Build a 5-slide deck on {D.DIGI['name']}: the problem, the idea, the numbers, the risks and the decision we need."],
           ["Context", f"It goes to the Retail Banking committee at {D.BANK}: five senior managers with 5 minutes, who must approve or reject the pilot."],
           ["Source", "Use only the attached brief. Do not add numbers or images that are not in it."],
           ["Expectations", "One message per slide, written as a full-sentence title. Little text and one chart for the numbers. Use the bank's template if you can."]]
CHART_P = [["Goal", "Make one chart that shows how Salmiya deposits moved from June to September 2026 compared with the other five branches."],
           ["Context", "Senior managers will look at it for about 10 seconds. They must see the drop at once."],
           ["Source", f"Use the attached file {FILE_KPI}. Use code to read it, and show me the numbers you used."],
           ["Expectations", "Salmiya in one strong color and the other branches in gray. The title is a full sentence that states the finding."]]
CFO_P = [["Goal", "Give me the 5 hardest questions about the attached deck before I present it."],
         ["Context", f"Answer as {D.CFO}, the chief financial officer of {D.BANK}: skeptical and careful with money. I will present to him and must defend every number."],
         ["Source", "Use only the attached deck. Focus on the numbers, the risks and who owns the result."],
         ["Expectations", "A numbered list of 5 short questions. After each, name the slide it challenges. Do not answer them."]]
HOOK_P = [["Goal", "Write 3 different opening lines for my 3-minute talk."],
          ["Context", f"My main message is: {D.KEY_MESSAGE}. The audience is senior managers who have heard many branch reviews this week."],
          ["Source", "Use only facts from the attached storyline."],
          ["Expectations", "Under 20 words each: one starts with a number, one with a question, one with a short customer story. No customer names. No greetings."]]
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
TOOL_TABLE = [["", "PowerPoint with Copilot", "Gamma", "Claude"],   # Aya, 2026-12-16: PowerPoint first, then Gamma, then Claude
              ["Best at", "Works in the bank's template and Microsoft 365", "A polished visual draft in minutes", "Storyline, critique, hard questions, editable slides"],
              ["Weak at", "Generic first drafts; needs a license", "Brand control; PowerPoint export loses some styling", "Plain design without a template; prompt quality matters"],
              ["Data", "Stays inside the bank's Microsoft 365", "Third-party web tool: green data only", "Outside account: green data only unless approved"]]

# ===================================================================== DAY 1
demo("d0", day=1, skill="1.0", sec=1, title="A vague ask and a briefed ask", tool="Claude", files=[FILE_REPORT], kind="showcase",
 setup=["[T] Open claude.ai in two browser windows. Attach the branch report in both.", "[T] Paste the vague ask in one window and the briefed ask in the other."],
 prompts=[("Vague ask", WEAK_P), ("Briefed ask: goal, context, source, expectations", joined(STORY_P))],
 expected=f"Vague: six topic titles (Overview, Deposits, Accounts...) and no main message. Briefed: slide 1 says {D.KEY_HEADLINE}, then the evidence, then the ask.",
 say="Same tool, same report. I did not use magic words. I gave it what only I know.",
 point="AI is fast, not smart. You are the editor: you decide the message.",
 backup=[("h", "Vague ask: typical titles"), ("ul", D.AI_DRAFT_TITLES), ("h", "Briefed ask: typical storyline"), ("ul", D.STORYLINE)],
 fallback="Play the opener in the deck.",
 hint="Read only the titles. Which list tells you what to do?")

demo("t11", day=1, skill="1.1", sec=2, title="Plan a deck without AI in 12 minutes", tool="A blank PowerPoint deck, no AI", files=[FILE_REPORT], kind="task", hands_on=True, minutes=12, solo="on your own",
 setup=[f"Download {FILE_REPORT} and open it. You have 12 minutes.", f"Plan 3 slides for {D.AREA_MGR_SHORT}, the area manager: type each title on a blank slide and add a rough sketch: a shape, a chart or 3 words.", "No AI. Only you, the report and a blank deck."],
 expected=f"Most people write topic titles. Few find the Salmiya drop on page 2. The best plans open with {D.KEY_HEADLINE}.",
 say="Feel how long the thinking takes. Then we will see what AI does in 90 seconds.",
 point="The hard part of a deck is the message, not the slides.",
 backup=[("h", "A strong 3-slide plan"), ("ol", D.STORYLINE[:1] + [D.STORYLINE[2], D.ASK])],
 answer=[("h", "What a strong plan has"), ("ul", [f"Slide 1 states the main message: {D.KEY_HEADLINE}.", "The evidence slide uses the numbers from page 2 (Q2 KWD 33.5 million, Q3 KWD 29.5 million).", "The last slide asks for a decision."]),
         ("note", "The key finding is on page 2, under “Other items”. Most people miss it in 12 minutes.")],
 deliverable="3 slide titles and one rough sketch, in a blank PowerPoint deck.",
 fallback="If PowerPoint will not open, type the 3 titles in a Word page or in a new note on your laptop.",
 hint="Read the whole report, including page 2, before you write a title.")

demo("d12", day=1, skill="1.2", sec=2, title="AI builds the deck in 90 seconds", tool="Gamma", files=[FILE_REPORT, FILE_DRAFT], kind="sort",
 setup=["[T] In Gamma, choose Create new, then Generate, paste the vague ask and attach or paste the report text. Generate 6 cards.", "[T] While it builds, ask the room to time it.",
        "Tap each line on the slide: does it match the report, or is it a mistake?", f"After class, download {FILE_DRAFT} and {FILE_REPORT}. Find the invented number and the real main message yourself."],
 prompts=[("Vague ask", WEAK_P)],
 expected="A good-looking deck in about 90 seconds that hides four kinds of mistake: one invented, one wrong message, generic titles, one useless chart.",
 say="It looks finished. Is it right? Let's check every line against the report.",
 point="AI is fast, not smart. A polished deck can carry the wrong message.",
 backup=[("h", "The AI first draft (backup file)"), ("p", f"Open {FILE_DRAFT}: the deck Gamma typically builds from the vague ask."), tbl(["Mistake", "The draft says", "Why it is wrong"], D.AI_MISTAKES)],
 fallback=f"If Gamma is slow or blocked, open {FILE_DRAFT} and run the hunt on it.",
 hint="Five lines are red. They show four kinds of mistake: an invented number, the wrong message (two lines), topic titles and a chart with no point.")

demo("d14", day=1, skill="1.3", sec=3, title="Slide autopsy: the Columbia slide", tool="A real slide, recreated", files=[], kind="widget",
 setup=["Pairs read the recreated slide for 2 minutes.", "Find the line that matters most, then press Reveal."],
 expected="The last, smallest line: the foam was about 1,920 cubic inches against 3 in the tests, about 640 times larger. The title says the opposite of what it means.",
 say="This slide was shown to NASA engineers in 2003. Find the line that should have stopped the room.",
 point="Bullets and a calm title can hide the one thing that matters.",
 backup=[("p", "Answer: “Volume of ramp is 1920cu in vs 3 cu in for test”. The real debris was about 640 times bigger than anything tested, so the test data could not support the reassuring title.")],
 fallback="Read the slide aloud and ask the room to vote on the most important line.",
 hint="Look at the size of the text, not only the words.")

demo("t14", day=1, skill="1.3", sec=3, title="Makeover battle: rebuild 3 bad slides", tool="PowerPoint, with Copilot if you like", files=[FILE_BAD], kind="task", hands_on=True, minutes=17, solo="on your own",
 setup=[f"Download {FILE_BAD}: a wall of bullets, a cluttered chart and a topic title.", "For each slide: write a full-sentence headline, cut what does not support it, show one picture or chart.",
        "Rebuild the slides in PowerPoint.", "Leave your best slide full screen on your laptop for the gallery vote."],
 prompts=[("Optional: ask Copilot for headline ideas", "Here is the text of a slide. Suggest 3 full-sentence headlines, under 12 words each, that state the main finding. Then list which lines I can cut. Slide text: [paste the slide text]")],
 expected="Three rebuilt slides with headlines like: " + "; ".join(f"“{h}”" for _a, _b, _c, h in D.BAD_SLIDES) + ".",
 say="Use the evidence, not taste: one message, a headline that says it, less text.",
 point="One message per slide, stated in the title.",
 backup=[tbl(["Bad slide", "Problem", "A strong headline"], [(b, a, h) for a, b, _c, h in D.BAD_SLIDES])],
 answer=[("h", "Model headlines"), tbl(["Bad slide", "Problem", "A strong headline"], [(b, a, h) for a, b, _c, h in D.BAD_SLIDES]),
         ("ul", ["Slide 1: keep 2 of the 7 bullets, with the headline as the title.", "Slide 2: one bar per branch, Salmiya in a strong color, the rest gray, no legend.", "Slide 3: the headline states the finding, the 3 numbers become one small chart or 3 big numbers."]),
         ("note", "Accept any headline that is a full sentence and states one finding from the slide's own data.")],
 deliverable="3 rebuilt slides, and your best one full screen for the gallery vote.",
 fallback="Anyone with a laptop problem works next to a neighbor.",
 hint="Ask of every line: does it support the headline? If not, cut it.")

demo("d15", day=1, skill="1.4", sec=4, title="Claude finds the storyline in a report", tool="Claude", files=[FILE_REPORT], kind="player",
 setup=[f"Download {FILE_REPORT}. In claude.ai, start a new chat and attach it with the paperclip (+).", "Copy the storyline prompt and paste it. Read the titles alone, top to bottom."],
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

demo("t15", day=1, skill="1.4", sec=4, title="Build your storyline before any slide", tool="Copilot, or Claude if your account is ready", files=[FILE_REPORT, FILE_STORY], kind="task", hands_on=True, minutes=25, solo="on your own",
 setup=["Download the branch report, or use your own material in a bank-approved tool.", "Open Copilot Chat (in PowerPoint, Word or the Microsoft 365 app), attach the file and paste the storyline prompt. Change the reader and decision. If your Claude account is ready, you can use claude.ai instead.",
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
 hint="Write the ask first, then the main message, then only the evidence that leads there.")

demo("d16", day=1, skill="1.5", sec=5, title="The same brief in three tools", tool="PowerPoint with Copilot · Gamma · Claude", files=[FILE_BRIEF], kind="player",
 setup=[f"[T] Before class, run the brief prompt in all three tools with {FILE_BRIEF}. Keep the three results open in three tabs.", "[T] Show each result for 1 minute."],
 prompts=[("Brief prompt (all three tools)", joined(BRIEF_P))],
 expected="PowerPoint with Copilot: on template, generic titles. Gamma: the most polished look, some invented images, export loses some styling. Claude: the strongest storyline and titles, plain design.",
 say="Same brief, three tools. Look for what each one does best, and what you would have to fix.",
 point="Pick the tool for the job: thinking, template, or visual speed.",
 backup=[tbl(TOOL_TABLE[0], TOOL_TABLE[1:])],
 fallback="Show the backup table and the three saved results.",
 hint="Score each draft on speed, quality, brand control, editing and data safety.",
 player={"parts": BRIEF_P, "table": TOOL_TABLE, "best": 3,
         "reco": ["<b>PowerPoint with Copilot:</b> template and data stay in the bank.", "<b>Gamma:</b> visual speed, then check the export.", "<b>Claude:</b> the thinking, the titles, the hard questions."],
         "control": "Choose the tool for the job. Check every fact against the brief."})

demo("t16", day=1, skill="1.5", sec=5, title="Tool face-off: one brief, all three tools", tool="PowerPoint with Copilot, then Gamma, then Claude", files=[FILE_BRIEF], kind="task", hands_on=True, minutes=20, solo="on your own",
 setup=[f"Download {FILE_BRIEF}. Everyone uses all three tools, in this order: PowerPoint with Copilot, then Gamma, then Claude.", "Paste the same brief prompt in each tool. About 6 minutes per tool: build the 5-slide draft, then stop.",
        "For each tool, write one thing it did well and one thing you had to fix.", "Score every tool on the scorecard. Three volunteers show one draft each to the room."],
 prompts=[("Brief prompt", joined(BRIEF_P))],
 expected="Three 5-slide drafts per person, one from each tool, and a scorecard. Typical result: PowerPoint with Copilot wins template and data safety, Gamma wins speed and look, Claude wins storyline and titles.",
 say="Be honest in your demo. The weaknesses are the useful part.",
 point="No tool wins everything. You choose by the job and the data.",
 backup=[tbl(TOOL_TABLE[0], TOOL_TABLE[1:])],
 answer=[("h", "Scorecard: what a fair result looks like"), tbl(TOOL_TABLE[0], TOOL_TABLE[1:]),
         ("note", "Any ranking is fine if the person can point to evidence in their own drafts. Check that every number on the slides is in the brief: KWD 180,000, 1,200 accounts, under 4 minutes, 3 staff, about 30 months.")],
 deliverable="Three 5-slide drafts (one per tool) and your filled scorecard.",
 fallback="If a tool is blocked on a laptop, that person works from the trainer's saved result for that tool and critiques it.",
 hint="Check every number against the brief. Tools invent numbers and images.")

demo("d17", day=1, skill="1.6", sec=6, title="One chart, one message", tool="Claude", files=[FILE_KPI], kind="player",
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

demo("t17", day=1, skill="1.6", sec=6, title="Build deck v1", tool="Your chosen tool", files=[FILE_KPI, FILE_STORY], kind="task", hands_on=True, minutes=27, solo="on your own",
 setup=[f"Open your storyline from Task 1.4, or download {FILE_STORY}.", "Build 8 to 10 slides in your chosen tool: one title per slide from your storyline.", "Add one data slide: one chart, one message. Use the chart prompt on this card.",
        "Check every number and claim against your source. Raise your hand for a 1-to-1 check."],
 prompts=[("Build from the storyline", "Build one slide for each of these headline titles. Keep each title exactly as written. Under each title, add only the evidence that supports it, as one chart, one picture or at most 3 short lines. Titles: [paste your storyline]"),
          ("Chart prompt", f"Make one chart from the attached {FILE_KPI}: Salmiya deposits from June to September 2026 against the other five branches. Salmiya in one strong color, the rest gray. The title states the finding."),
          ("Check against the evidence", "Check this deck: one message per slide, the title states it, little text, one chart with one point, answer first. List each slide that breaks a rule and how to fix it.")],
 expected="Deck v1: 8 to 10 slides, full-sentence titles, one data slide with a highlighted chart, every number traceable to the source.",
 say="This is version 1. Tomorrow it meets an audience.",
 point="AI drafts the deck. You own the message.",
 backup=[("p", f"Model deck v1: {FILE_DECK} (8 headline slides and one highlighted chart).")],
 answer=[("h", "Deck v1 checklist (coach)"), ("ul", ["Slide 1 states the main message.", "Every title is a full sentence.", "One data slide with one point, highlighted.", "No customer data on any slide.", "Every number appears in the source."])],
 deliverable="Deck v1: 8 to 10 slides, saved and exported.",
 fallback=f"Anyone far behind starts from {FILE_STORY} and builds 5 slides.",
 hint="Copy your titles first. Fill the evidence second. Design last.")

demo("d13", day=1, skill="1.7", sec=7, title="Green, amber or red?", tool="The safe-use card", files=[], kind="sort",
 setup=["Read each card aloud. The room calls green, amber or red, then tap the card."],
 expected="Green: sample report, own titles, public-topic hooks. Amber: internal update or branch totals in an approved tool. Red: customer complaint with names, salary list, confidential board papers.",
 say="Before you paste anything, look at the light.",
 point="Sort first. The bank's policy comes before the color.",
 backup=[tbl(["Task", "Color"], [(t, c.title()) for t, c in SORT])],
 fallback="Read the answers from the backup table.",
 hint="Ask: is there a name, a number that identifies a person, or anything confidential?")

demo("t13", day=1, skill="1.7", sec=7, title="Make a memo safe before AI sees it", tool="Word, no AI", files=[FILE_MEMO], kind="task", hands_on=True, minutes=8, solo="on your own",
 setup=[f"Download {FILE_MEMO} and open it in Word.", "Find every item that identifies a customer or is personal.", "Replace each one with a neutral label, for example [Customer A] or [removed].", "Keep the story: what happened and why it matters."],
 expected="7 items replaced: " + "; ".join(f"{a} ({b})" for a, b, _c in D.MEMO_ITEMS) + ".",
 say="The story stays. The person disappears.",
 point="Remove the person, keep the point. Then follow the bank's policy.",
 backup=[tbl(["Item", "In the memo", "Replace with"], D.MEMO_ITEMS)],
 answer=[("h", "The 7 items to remove"), tbl(["Item", "In the memo", "Replace with"], D.MEMO_ITEMS),
         ("note", "Also accept: removing the salary amount entirely, or writing “a salary customer”. The 40-minute wait and the date may stay: they identify nobody.")],
 deliverable="A safe version of the memo with 7 items replaced.",
 fallback="Pairs who finish early check each other's memo.",
 hint="There are 7 items: 2 names, 2 account numbers, a civil ID, a mobile number and a salary.")

COLUMBIA = [("Review of Test Data Indicates Conservatism for Tile Penetration", "title"),
            ("The existing SOFI on tile test data used to create Crater was reviewed along with STS-87 Southern Tile damage data", "l1"),
            ("Crater overpredicted penetration of tile coating significantly", "l2"),
            ("Significant energy is required for the softer SOFI particle to penetrate the relatively hard tile coating", "l1"),
            ("Test results do show that it is possible at sufficient mass and velocity", "l2"),
            ("Conversely, once tile is penetrated SOFI can cause significant damage", "l1"),
            ("Flight condition is significantly outside of test database", "l1"),
            ("Volume of ramp is 1920cu in vs 3 cu in for test", "l2 hit")]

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
 hint="Your close should answer: what do you want, how much, by when?")

demo("t23", day=2, skill="2.3", sec=10, title="Practice trios with feedback cards", tool="Your deck and the feedback card", files=[FILE_CARD], kind="task", hands_on=True, minutes=25, solo="trios",
 setup=[f"Download {FILE_CARD} and open it on your laptop. Form a trio.", "Each person presents for 4 minutes. The other two type on their copy of the card, then send it to the presenter.", "4 minutes of feedback: one thing that worked, one thing to change, where you got lost.", "Rotate until all three have presented. Then revise for 20 minutes."],
 expected="Each person presents once and receives two filled cards. Most common fixes: a clearer opening, fewer words per slide, a sharper ask.",
 say="Feedback is a gift with a structure: what worked, what to change, where I got lost.",
 point="Rehearse with real people before the real room.",
 backup=[("p", f"Use {FILE_CARD}. Aya coaches one trio at a time.")],
 answer=[("h", "Coach checklist"), ("ul", ["Did the trio keep to 4 minutes?", "Is every card filled with a specific note, not “nice”?", "Did each presenter change at least one slide after feedback?"])],
 deliverable="Two filled feedback cards received, and a revised deck.",
 fallback="If a trio runs late, cut the feedback to 2 minutes each.",
 hint="Ask: what one message do you remember, and where did you get lost?")

demo("t24", day=2, skill="2.4", sec=11, title="Cold brief: a new memo, 20 minutes", tool="A tool you did not use for your deck", files=[FILE_WALLET], kind="task", hands_on=True, minutes=20, solo="on your own",
 setup=[f"Download {FILE_WALLET}. Read it fresh, as if it arrived on your desk today.", "Find the decision first: what does the memo ask for, how much, and by when?", "Build a 5-slide deck in a tool you did not use for your own deck: storyline first, then slides.", "Two volunteers pitch in 2 minutes."],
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
         ("note", "Check that nobody invents a market size, a fee or a launch city: none is in the memo.")],
 deliverable="A 5-slide deck.",
 fallback="If time is short, volunteers pitch the storyline only.",
 hint="Find the decision in the memo first. Build backwards from it.")

SHOWCASE = {
 "eyebrow": "Opener · the same report", "title": "Same tool. Same report. <span class=\"hl\">One brief.</span>", "tool": "Claude", "file": FILE_REPORT,
 "weak": WEAK_P,
 "weak_answer": ["1. Q3 Branch Performance", "2. Overview · 3. Deposits · 4. New Accounts", "5. Customer Experience · 6. Next Steps"],
 "weak_flags": ["Topics, not findings", "No main message", "Who decides what?"],
 "parts": STORY_P,
 "table": [["Part", "Vague ask", "Briefed ask"], ["Slide 1", "“Q3 Branch Performance”", f"“{D.KEY_HEADLINE}”"], ["Evidence", "Six branch totals", f"{kwd(D.SALMIYA_LOSS)} million moved"], ["Last slide", "“Next Steps”", "Approve the win-back campaign"]],
 "strong_answer": [f"<b>1.</b> {D.STORYLINE[0]}.", f"<b>3.</b> {D.STORYLINE[2]}.", f"<b>8.</b> {D.STORYLINE[7]}."],
 "strong_flags": ["Answer first", "Every title a finding", "Ends with an ask"],
 "score": [["Main message?", "Missing", "Slide 1"], ["Uses the report?", "Totals only", "Page 2 finding"], ["Ready to present?", "Start again", "After a check"]],
 "punch": "AI is fast, not smart.", "punch_sub": "No magic words. Give it the goal, the context, the source and what good looks like.",
}

# ===================================================================== levels: Basic (the steps above), Spicy and Boss, on every task (Aya, 2026-12-14)
LEVELS = {
 "t11": [("Spicy", f"Write the one sentence {D.AREA_MGR_SHORT} must remember after the meeting."),
         ("Boss", "Find the one number that changes the story, and build slide 1 around it.")],
 "t14": [("Spicy", "Turn the cluttered 17-bar chart into one clean chart with one highlighted point."),
         ("Boss", "Rebuild the same 3 slides in a second tool. Write 2 lines: which tool was faster, and which result was better.")],
 "t15": [("Spicy", "Start a new chat. Ask the tool to interview you first: “Before you write, ask me 3 questions about my audience and my goal.” Answer, then compare the two storylines."),
         ("Boss", "Make a 3-slide version for the CEO, who has only 2 minutes.")],
 "t16": [("Spicy", "Fix the 2 weakest slides yourself. Note what the tool got wrong."),
         ("Boss", "Brief the tool on a house style: navy titles, one accent color, one font. Report what it could not do.")],
 "t17": [("Spicy", "Ask the tool to list every number in your deck with the line in the source behind it. Then check its check against the file."),
         ("Boss", f"Add a 3-slide appendix that answers the 3 hardest questions {D.AREA_MGR_SHORT} could ask.")],
 "t13": [("Spicy", "Label each of the 7 items green, amber or red, and write why in a few words."),
         ("Boss", "Rewrite the memo so a colleague in another bank learns nothing about these customers, but the point stays.")],
 "t21": [("Spicy", f"Run the Compliance view prompt below. Then answer {D.COMPLIANCE}'s 3 questions in one or two sentences each."),
         ("Boss", f"Ask Claude for the one question that would make {D.CFO.split()[0]} say no. Change your deck so he never needs to ask it.")],
 "t22": [("Spicy", "Write the first 20 words you will say. Then cut them to 12."),
         ("Boss", "Write two closes for two audiences: the CFO and the branch staff. Same main message, different ask.")],
 "t23": [("Spicy", "Present again in 2 minutes, not 4. Keep the hook and the ask."),
         ("Boss", "Present again with no slides for the first minute.")],
 "t24": [("Spicy", "Add one native chart built from the memo's numbers."),
         ("Boss", "Find the weakest number in the memo. Write the question the Executive Committee will ask about it, and your answer.")],
}
LEVEL_KEYS = {
 "t11": [f"Spicy: one sentence close to “{D.KEY_MESSAGE}”, with no topic words.", f"Boss: the number is the Salmiya drop ({kwd(D.SALMIYA_LOSS)} million, {D.SALMIYA_PCT}%) on page 2. Slide 1 states it."],
 "t14": ["Spicy: one bar per branch or one line, Salmiya in a strong color, the rest gray, the title states the finding.", "Boss: any honest comparison. Most find Gamma faster and PowerPoint easier to control."],
 "t15": ["Spicy: the interview questions find the gaps: who decides, what they decide, how long they have. The second storyline is sharper.", f"Boss: slide 1 the main message, slide 2 the one number, slide 3 the ask ({D.ASK})."],
 "t16": ["Spicy: typical fixes are a topic title, an invented number and a chart with no point.", "Boss: most tools follow colors and fonts only in part. Gamma themes and Copilot need manual fixes."],
 "t17": ["Spicy: every number must match the KPI file or the storyline. Any number with no source line is cut.", f"Boss: likely questions: why Salmiya fell, what the win-back costs ({kwd(D.WINBACK_COST, 0)}), and when deposits come back ({kwd(D.WINBACK_TARGET)} million by end of Q1 2027)."],
 "t13": ["Spicy: names, account numbers, civil ID and mobile are red. The salary is red, or amber as a band. The complaint itself is amber once the person is removed.", "Boss: no names, numbers or details that point to one person. The point (the complaint and what it shows) stays."],
 "t21": [f"Spicy: {D.COMPLIANCE} asks about customer data on slides, who approved the numbers, and the risk of the campaign. Good answers name an owner and a check.", "Boss: the deal-breaker is usually the cost against the return. Add one slide with the cost, the target and the date."],
 "t22": ["Spicy: 12 words that start with the finding or a question, never a greeting.", "Boss: the CFO close asks for money and a date. The branch close asks for an action this week."],
 "t23": ["Spicy: the 2-minute version keeps the hook, one number and the ask.", "Boss: the first minute is a story or a number, said without notes."],
 "t24": ["Spicy: one simple chart, for example the survey result (64% of customers under 35) or the first-year budget. The title states the point.", f"Boss: the weakest number is the year-1 user forecast or the break-even in {D.WALLET['break_even']}: the memo shows no working behind either."],
}
for _k, _lv in LEVELS.items():
    DEMOS[_k]["levels"] = _lv
    DEMOS[_k]["answer"] = DEMOS[_k]["answer"] + [("h", "Spicy and Boss levels"), ("ul", LEVEL_KEYS[_k])]
assert all(v.get("levels") for v in DEMOS.values() if v.get("hands_on")), "every task has levels"

# ===================================================================== DAY 2 REBUILD (Aya, 2026-12-16, "Yes, rebuild Day 2")
# Day 1 ran late: Block 3 (story) was skipped and Gamma and Claude were never introduced. Day 2 now opens with Gamma and Claude,
# then the storyline, deck v1, the CFO, hooks and safety, then a pair rehearsal and the showcase. The Day 1 cards stay as delivered;
# Day 2 gets its own copies (ids e* for demos, u* for tasks), numbered 2.1 to 2.6 in the order they run.
import copy as _copy, re as _re
DAY2_NUM = {"Task 1.5": "Task 2.1", "Task 1.4": "Task 2.2", "Task 1.6": "Task 2.3", "Task 1.7": "Task 2.6",
            "Demo 1.2": "Demo 2.1", "Demo 1.0": "Demo 2.1", "Demo 1.5": "Demo 2.1", "Demo 1.4": "Demo 2.2", "Demo 1.6": "Demo 2.3", "Demo 1.7": "Demo 2.6"}
DAY2_OLD = {"Task 2.1": "Task 2.4", "Task 2.2": "Task 2.5", "Demo 2.1": "Demo 2.4", "Demo 2.2": "Demo 2.5"}
def renum(x, table):
    """Swap card numbers in every string of a nested structure, in one pass (no chained swaps)."""
    rx = _re.compile("|".join(_re.escape(k) for k in sorted(table, key=len, reverse=True)))
    if isinstance(x, str): return rx.sub(lambda m: table[m.group(0)], x)
    if isinstance(x, list): return [renum(v, table) for v in x]
    if isinstance(x, tuple): return tuple(renum(v, table) for v in x)
    if isinstance(x, dict): return {k: renum(v, table) for k, v in x.items()}
    return x
def day2_copy(src, new, skill, sec, **kw):
    v = renum(_copy.deepcopy(DEMOS[src]), DAY2_NUM)
    v.update(day=2, skill=skill, sec=sec, **kw)
    v["card"] = ("Task " if v.get("hands_on") else "Demo ") + skill
    DEMOS[new] = v
# Block 1 · Meet Gamma and Claude
day2_copy("d12", "e12", "2.1", 12)
day2_copy("d0", "e0", "2.1", 12)
day2_copy("t16", "u16", "2.1", 12, title="Meet Gamma and Claude: one brief, two tools", tool="Gamma, then Claude", minutes=20,
 setup=[f"Download {FILE_BRIEF}. Use Gamma first, then Claude.", "Paste the same brief prompt in each tool. 10 minutes per tool: build the 5-slide draft, then stop.",
        "For each tool, write one thing it did well and one thing you had to fix.", "Score both tools on the scorecard. Then score PowerPoint with Copilot from what you saw yesterday. Which tool would you pick for which job?"],
 expected="Two 5-slide drafts per person, one from Gamma and one from Claude, and a scorecard that also rates yesterday's PowerPoint with Copilot. Typical result: Gamma wins speed and look, Claude wins storyline and titles, PowerPoint with Copilot wins template and data safety.",
 deliverable="Two 5-slide drafts (Gamma and Claude) and your filled scorecard, with PowerPoint with Copilot scored from yesterday.",
 fallback="If Gamma or Claude will not open on a laptop, that person shares a neighbor's screen for that tool and fills their own scorecard.")
# Block 2 · Story before slides
day2_copy("d15", "e15", "2.2", 13)
day2_copy("t15", "u15", "2.2", 13, tool="Claude", minutes=20,
 setup=["Download the branch report, or use your own material with sensitive data removed.", "In claude.ai, start a new chat, attach the file and paste the storyline prompt. If you use your own material, change the reader and the decision.",
        "Edit the titles yourself until they tell the story with no slides.", "Swap with a partner: they read only your titles and retell your story."])
# Block 3 · Build deck v1
day2_copy("d17", "e17", "2.3", 14)
day2_copy("t17", "u17", "2.3", 14, tool="Claude, then the tool you pick", minutes=30)
# Final project (Aya, 2026-12-17): Task 2.3 builds a short talk on a real, famous banking story. Aya picks one presenter per story for the showcase.
import stories as _ST
FINAL_P = [["Goal", "Build a storyline for a 2.5-minute talk on [story title]: 6 to 8 slide titles, each a full sentence with one finding."],
           ["Context", "My audience is bank colleagues. They want the lesson for a bank today."],
           ["Source", "Use well-known public facts. Name a source for every number and date. Mark anything unsure with CHECK."],
           ["Expectations", "Slide 1 is the lesson. Then what happened, why, one number for a chart, and what our bank should do."]]
DEMOS["u17"].update(title="Final project: tell a famous banking story", files=[],
 setup=["Pick one story from the list below. Tell the trainer.", "In claude.ai, paste the storyline prompt with your story. Edit the titles yourself.",
        "Build 6 to 8 slides in any tool, with one chart that fits your point.", "Check every number in two public sources. Cut what you cannot check."],
 prompts=[("Storyline prompt", joined(FINAL_P)),
          ("Which chart?", "I want to show: [paste]. Which chart fits best: bar, line, pie, stacked bar, scatter, table or one big number? Say why in one line.")],
 stretch_prompts=[(f"The {_ST.N} stories", "\n".join(f"{i}. {t} ({w}). {q}" for i, (t, w, _x, q, _k) in enumerate(_ST.STORIES, 1)))],
 levels=[("Spicy", "Ask the tool to list every number in your deck with its source. Open two sources and check three of the numbers yourself."),
         ("Boss", "Add one slide: what this story means for a bank in the Gulf today, with one action and a date.")],
 expected="A 6 to 8 slide deck on one real banking story: slide 1 states the lesson, one chart with one point, a last slide with an action for a bank today, every number checked in two sources.",
 say="Real stories, real numbers. AI will mix up dates and amounts, so you check everything.",
 point="A real story makes the lesson stick. Check every fact.",
 backup=[("h", "The stories and the facts to check"), tbl(["#", "Story", "When and where", "Facts to check"], [(str(i), t, w, k) for i, (t, w, _x, _q, k) in enumerate(_ST.STORIES, 1)])],
 answer=[("h", "Coach checklist"), ("ul", ["Slide 1 states the lesson for a bank today, not the date or the name.", "Every number and date appears in two public sources.", "One chart, and the chart type fits the point.", "The last slide says what a bank should do."]),
         ("h", "The facts to check"), tbl(["#", "Story", "When and where", "Facts to check"], [(str(i), t, w, k) for i, (t, w, _x, _q, k) in enumerate(_ST.STORIES, 1)]),
         ("h", "Spicy and Boss levels"), ("ul", ["Spicy: at least three numbers match two sources. Any number the tool could not source is cut.", "Boss: the action fits a bank in Kuwait, has an owner and a date, and links back to the story's lesson."])],
 deliverable="Your final project deck: 6 to 8 slides on one banking story, ready to present.",
 fallback="Anyone who cannot reach the internet builds the Liwan deck v1 from liwan-storyline-sample.docx instead.",
 hint="Lead with the lesson, not the history. Every number needs a source.")
# Block 6 · Safe AI use
day2_copy("d13", "e13", "2.6", 15)
day2_copy("t13", "u13", "2.6", 15)
# Restructure (Aya, 2026-12-17 07:46 Kuwait): Gamma demo then a Gamma task, Claude demo then a Claude task, then data and charts,
# audience, openings and closes, safety, and the final project to the end of the day. No mistake hunt, no opener, no story block.
DEMOS["u16"].update(title="Meet Gamma: a deck from one brief", tool="Gamma", minutes=12,
 setup=[f"Download {FILE_BRIEF} and open it.", "In gamma.app, choose Create new, then Paste in text. Paste the brief prompt and the text of the brief.", "Generate 5 cards. Try one new theme.",
        "Write one thing Gamma did well and one thing you would fix."],
 deliverable="A 5-card Gamma deck and two notes: one thing it did well, one thing to fix.",
 expected="A good-looking 5-card deck in a few minutes. Some text is generic and some images are invented.")
DEMOS["u16c"] = dict(_copy.deepcopy(DEMOS["u16"]), skill="2.2", card="Task 2.2", sec=13, title="Meet Claude: the same brief", tool="Claude", minutes=12,
 setup=[f"In claude.ai, start a new chat and attach {FILE_BRIEF} with the paperclip (+).", "Paste the brief prompt. Read the 5 slide titles first.",
        "Ask: “Now make this a PowerPoint file I can download.” Open the file.", "Score Gamma and Claude on the scorecard. Which tool would you pick for which job?"],
 deliverable="Claude's 5-slide draft and your scorecard for Gamma and Claude.",
 expected="Claude writes the strongest titles and storyline. The design is plain. Gamma looks better; Claude reads better.",
 levels=[("Spicy", "Ask Claude: “Which of my 5 titles is weakest, and why?” Fix it."), ("Boss", "Ask Claude to interview you first: “Ask me 3 questions about my audience before you write.” Compare the two drafts."),
         ("Round 2", "Paste Gamma's slide titles into Claude and ask it to rewrite them as full-sentence findings.")])
DEMOS["u18"] = dict(_copy.deepcopy(DEMOS["u17"]), skill="2.3", card="Task 2.3", sec=14, title="Know your data, then chart it", tool="Claude or Excel", minutes=12, files=[FILE_KPI],
 setup=[f"Download {FILE_KPI}. Read the numbers first: what is the one point?", "Pick the chart type for that point: bar, line, pie, stacked bar, scatter or one big number.",
        "Paste the chart prompt in Claude, or build the chart in Excel.", "Check four numbers against the file. Write a title that states the point."],
 prompts=[("Chart prompt", joined(CHART_P))], stretch_prompts=[],
 levels=[("Spicy", "Build the same data as two chart types. Which one shows the point faster?"), ("Boss", "Remove everything that does not help: legend, grid lines, extra colors. Keep one highlight."),
         ("Round 2", "Make one big-number slide from the same file. Which number must the room remember?")],
 expected="One chart where Salmiya stands out in one color and the rest is gray, with a title that states the drop.",
 say="Know the point before you pick the chart.", point="The point decides the chart.",
 backup=[("p", "Salmiya fell from 33.5 to 29.5 (KWD million) between June and September. Every other branch grew.")],
 answer=[("h", "What good looks like"), ("ul", ["A line or bar chart with Salmiya highlighted and the other branches gray.", "The title states the finding.", "33.5 and 29.5 match the file."])],
 deliverable="One chart with a title that states the point.", fallback="Anyone stuck builds the chart in Excel from the file.", hint="Find the point first. Then pick the chart.")
DEMOS["u17"].update(skill="2.7", card="Task 2.7", sec=16, tool="The tool you pick: PowerPoint, Gamma or Claude", minutes=90)
DEMOS["u17"]["setup"] = [x.replace("Build 6 to 8 slides in any tool", "Build 6 to 8 slides in the tool you pick") for x in DEMOS["u17"]["setup"]]
# More project time (Aya, 2026-12-17 08:03): the CFO test and the hook and close happen inside the project.
DEMOS["u17"]["setup"] = DEMOS["u17"]["setup"][:3] + ["Check every number in two sources. Then run the CFO prompt from Task 2.4 on your deck.", "Write a hook for slide 1 and a close with one action and a date."]
DEMOS["e15"].update(sec=13); DEMOS["e17"].update(sec=14)
for _k in ("e0", "u15"): DEMOS.pop(_k)
# The Day 2 cards that stay, renumbered and shortened
for _k in ("d21", "t21", "d22", "t22"):
    DEMOS[_k] = renum(DEMOS[_k], DAY2_OLD)
DEMOS["d21"].update(skill="2.4", card="Demo 2.4"); DEMOS["t21"].update(skill="2.4", card="Task 2.4", minutes=15)
DEMOS["t21"]["setup"] = [x.replace("Swap roles after 8 minutes.", "Swap roles after 6 minutes.").replace("your deck v1", "your final project deck") for x in DEMOS["t21"]["setup"]]
DEMOS["d22"].update(skill="2.5", card="Demo 2.5"); DEMOS["t22"].update(skill="2.5", card="Task 2.5", minutes=10)
# Cut from Day 2: TED bingo, the trios and the cold brief (the wallet memo stays as a Day 2 extra exercise)
COLD_BRIEF = DEMOS.pop("t24")
for _k in ("d22b", "t23"): DEMOS.pop(_k)
# Day 2 runs in this order on the lab page and the runbook
for _k in ("e12", "u16", "e15", "u16c", "e17", "u18", "d21", "t21", "d22", "t22", "e13", "u13", "u17"):
    DEMOS[_k] = DEMOS.pop(_k)

AI_DEMOS = [k for k, v in DEMOS.items() if v.get("kind") in ("player", "showcase")]
