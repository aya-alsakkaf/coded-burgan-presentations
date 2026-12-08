# -*- coding: utf-8 -*-
"""Single source of truth for the program shape: days, blocks, outcomes, cards, MAP test, surveys.
AI-Powered Presentations for Professionals · CODED × Burgan Bank client workshop (approved handoff, 8 Dec 2026)."""
import data as D
from content_demos import SAFE, SORT, SORT_LABELS, TOOL_TABLE

TITLE = "AI-Powered Presentations for Professionals"
SUBTITLE = "Build clear, persuasive decks with PowerPoint, Claude and Gamma, backed by what research says works"
CODE = "burgan-presentations"
BRAND = "CODED × Burgan Bank"
TOOL_MODE = "ai"
# Burgan's brand blue #009ADA fails white-text contrast (3.17:1), so the mix uses a deeper Burgan blue (4.87:1). Logo: added when Burgan sends it.
CLIENT = {"name": "Burgan Bank", "short": "Burgan", "primary": "#0077B6", "secondary": None, "url": "https://www.burgan.com"}
DATES = "Wed 16 and Thu 17 December 2026"
DAYDATE = {1: "Wednesday 16 Dec", 2: "Thursday 17 Dec"}
HOURS = "08:00-14:00"
VENUE = "CODED Academy Campus, Morning Legacy"
TOOL = "PowerPoint, Claude and Gamma"
TOOLS = "PowerPoint with Copilot, Claude (claude.ai) and Gamma (gamma.app)"
NDAYS = 2
AUDIENCE = "20 Burgan Bank staff who present inside or outside the bank"
SAMPLE_NOTE = "All sample files are fictional, made for training. Liwan Bank is not a real bank."
THRU = "AI drafts the deck. You own the message."
STORY = "Both days use Liwan Bank, a fictional Kuwaiti retail bank: its branch report, its data and its memos. One break and one Dhuhr break each day."

SOURCES = {
 "mayer": ("Mayer, Multimedia Learning (Cambridge University Press): coherence, signaling and redundancy", "https://www.cambridge.org/core/books/multimedia-learning/"),
 "garner": ("Garner and Alley, How the design of presentation slides affects audience comprehension (2013)", "https://www.ijee.ie/articles/Vol29-6/23_ijee2791ns.pdf"),
 "columbia": ("Tufte, the Columbia Accident Investigation Board and the Boeing slide", "https://www.edwardtufte.com/notebook/columbia-accident-investigation-board-the-boeing-powerpoint-slide/"),
 "hasson": ("Stephens, Silbert and Hasson, Speaker-listener neural coupling (PNAS, 2010)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC2922522"),
 "mehrabian": ("Albert Mehrabian: what the 7-38-55 study really measured", "https://en.wikipedia.org/wiki/Albert_Mehrabian"),
 "goldfish": ("The 8-second attention span is a myth (Fast Company)", "https://www.fastcompany.com/91023619/8-second-attention-span-is-bs-this-is-why"),
 "powerpose": ("Power posing: the replication debate", "https://en.wikipedia.org/wiki/Power_posing"),
 "duarte": ("Nancy Duarte, The secret structure of great talks (TED)", "https://www.ted.com/talks/nancy_duarte_the_secret_structure_of_great_talks"),
 "hasson_ted": ("Uri Hasson, This is your brain on communication (TED)", "https://www.ted.com/talks/uri_hasson_this_is_your_brain_on_communication"),
 "treasure": ("Julian Treasure, How to speak so that people want to listen (TED)", "https://www.ted.com/talks/julian_treasure_how_to_speak_so_that_people_want_to_listen"),
 "stephen": ("Will Stephen, How to sound smart in your TEDx talk", "https://www.ted.com/talks/will_stephen_how_to_sound_smart_in_your_tedx_talk"),
 "anderson": ("Chris Anderson, TED's secret to great public speaking (TED)", "https://www.ted.com/talks/chris_anderson_ted_s_secret_to_great_public_speaking"),
 "copilot": ("Create a presentation with Copilot in PowerPoint (Microsoft Support)", "https://support.microsoft.com/en-us/copilot-powerpoint"),
 "claude_ppt": ("Claude for PowerPoint (Claude docs)", "https://claude.com/docs/office-agents/powerpoint"),
 "gamma": ("How do I export my gamma? (Gamma Help Center)", "https://help.gamma.app/en/articles/8022861-how-do-i-export-my-gamma"),
}

OUTCOMES = ["I can turn a raw report into a storyline of headline titles before I open any slide tool.",
            "I can choose between PowerPoint with Copilot, Claude and Gamma for a task, and explain why.",
            "I can build a clear, on-brand deck with AI and check every number and claim against the source.",
            "I can apply research-based slide rules: one message per slide, headline titles, less text, one chart with one message.",
            "I can shape a deck for a specific audience and use AI to test it with hard questions.",
            "I can open with a hook, close with a clear ask, and deliver with confidence.",
            "I know what bank data may go into which AI tool, and I remove sensitive data first."]

DAYS = {
1: {"title": "From raw material to a first draft", "claim": "AI is fast, not smart. You are the editor.",
    "sub": "Find the message, check what AI gets wrong, apply what research says about slides, and build deck v1 in the right tool.",
    "brief": "Day 1 starts with a deck the area manager needs by 10:00. You see what AI builds in 90 seconds and what it gets wrong. You sort bank data into green, amber and red, and learn what research says makes a good slide. Then you build a storyline before any slide, compare three tools on one brief, and finish with deck v1.",
    "artifact": "Deck v1: 8 to 10 slides with headline titles and one data slide",
    "blocks": [("08:00-08:10", "Welcome and tool check", "Sign in to PowerPoint, Claude and Gamma"),
               ("08:10-08:20", "Pre-MAP test", "10 minutes. Scan the QR code. It also checks your laptop"),
               ("08:20-08:55", "Block 1 · The 15-minute deck", "A weak and a strong prompt · Task 1.1 · an AI deck in 90 seconds"),
               ("08:55-09:20", "Block 2 · Safe AI use in a bank", "Green, amber, red · Task 1.3"),
               ("09:20-09:35", "Break", ""),
               ("09:35-10:35", "Block 3 · What science says makes a good slide", "Myth or fact, the Columbia slide, Mayer's rules · Task 1.4"),
               ("10:35-11:40", "Block 4 · Story before slides", "Answer first and SCQA · Task 1.5"),
               ("11:40-12:05", "Lunch and Dhuhr break", ""),
               ("12:05-13:15", "Block 5 · Tool face-off", "PowerPoint with Copilot, Claude and Gamma · Task 1.6"),
               ("13:15-13:50", "Block 6 · Build sprint", "One chart, one message · Task 1.7"),
               ("13:50-14:00", "Wrap and the hook for Day 2", "Dot vote on the strongest slide")],
    "outcomes": ["Check an AI deck against its source and <b>find what is wrong</b>.",
                 "Sort bank data into <b>green, amber or red</b>, and remove sensitive data first.",
                 "Apply <b>research-based slide rules</b>: one message, a headline title, less text.",
                 "Build a <b>storyline of headline titles</b> before any slide, then deck v1 in the right tool."]},
2: {"title": "Persuade, practice, showcase", "claim": "A deck is only as good as what the room does next.",
    "sub": "Shape the deck for its audience, test it with hard questions, open with a hook, close with an ask, and present it.",
    "brief": "Day 2 turns deck v1 into a talk. You map your audience, let Claude play a skeptical CFO, and rewrite your opening and your close. Then you practice in trios with feedback cards, build a deck from a new memo, and present in the final showcase.",
    "artifact": "Your finished deck, presented in the final showcase",
    "blocks": [("08:00-08:15", "Callback · The one-line ask", "Three questions on Day 1, then pairs"),
               ("08:15-09:00", "Block 1 · Know your audience", "The audience map and a skeptical CFO · Task 2.1"),
               ("09:00-09:50", "Block 2 · Openings, closes and delivery", "TED bingo, hooks and your voice · Task 2.2"),
               ("09:50-10:05", "Break", ""),
               ("10:05-11:15", "Block 3 · Practice rounds and coaching", "Trios with feedback cards · Task 2.3"),
               ("11:15-11:45", "Block 4 · Cold brief speed round", "An unseen memo in 20 minutes · Task 2.4"),
               ("11:45-12:05", "Dhuhr break", ""),
               ("12:05-13:35", "Final showcase", "Everyone presents: 3 minutes, then 1 minute of feedback"),
               ("13:35-13:45", "Post-MAP test", "Scan the QR code"),
               ("13:45-13:50", "Final survey", "The second QR code"),
               ("13:50-14:00", "Close", "Awards and your 5-step AI deck workflow")],
    "outcomes": ["Shape one deck for <b>different audiences</b>: the detail and the ask change.",
                 "Use Claude as a <b>skeptical CFO</b> to test the deck before the room does.",
                 "Open with a <b>hook</b> and close with <b>one clear ask and a date</b>.",
                 "Give and use <b>specific feedback</b>, then present your finished deck."]},
}

# ------------------------------------------------------------------ next-word widget: a Liwan sentence that can be fluent and wrong
LLM_TREE = {
 "start": {"prompt": "In the Q3 report, Salmiya deposits", "opts": [["fell", 34], ["grew", 22], ["reached", 16], ["were", 12], ["moved", 8], ["stayed", 6], ["danced", 1]]},
 "fell": [["12%", 44], ["sharply", 30], ["after", 22], ["upstairs", 1]],
 "grew": [["slowly", 40], ["2%", 30], ["again", 26], ["wings", 1]],
 "reached": [["KWD", 48], ["a", 28], ["record", 20], ["Mars", 1]],
 "_2": [["lower", 40], ["down", 30], ["KWD", 26], ["purple", 1]],
 "12%": [["after the refit.", 60], ["in Q3.", 28], ["this quarter.", 10], ["on Mars.", 1]],
 "sharply": [["in July.", 44], ["after the refit.", 36], ["last quarter.", 18], ["like a camel.", 1]],
 "after": [["the refit.", 66], ["July.", 20], ["the summer.", 12], ["lunch.", 1]],
 "KWD": [["29.5 million.", 50], ["30 million.", 30], ["4 million.", 18], ["a camel.", 1]],
 "_3": [["in Q3.", 44], ["this year.", 30], ["last quarter.", 24], ["on Mars.", 1]],
}
LLM = {"tree": LLM_TREE, "foot": "Percentages are illustrative."}

# ------------------------------------------------------------------ the evidence checklist (Day 1 Block 3, cheat sheet, hub)
EVIDENCE = [("One message per slide", "Say one thing. Put the rest in the notes or the appendix.", "Mayer: coherence"),
            ("A headline title", "The title is a full sentence that states the finding.", "Garner and Alley: assertion-evidence"),
            ("Cut the clutter", "Remove decoration, extra words and chart junk.", "Mayer: coherence"),
            ("Do not read your slides", "Say it, do not show the same words. Reading aloud overloads the room.", "Mayer: redundancy"),
            ("Pictures over bullets", "People remember pictures better than words.", "Picture superiority effect"),
            ("One chart, one message", "Highlight the point. Gray the rest.", "Knaflic: Storytelling with Data"),
            ("Answer first", "Start with the main message, then the evidence, then the ask.", "Minto: the Pyramid Principle")]
WORKFLOW = [("1 · Message", "Write the ask and the main message in one line.", "After my deck, the area manager must approve the win-back campaign."),
            ("2 · Storyline", "Build 6 to 10 headline titles with Claude. Edit them yourself.", "Titles alone tell the story."),
            ("3 · Draft", "Build the slides in the tool for the job.", "PowerPoint with Copilot, Claude or Gamma."),
            ("4 · Check", "Check every number and claim against the source.", "Delete what is not in the source."),
            ("5 · Rehearse", "Test with hard questions and a partner, then present.", "Claude as the CFO, then a trio.")]
RISKS = [("Wrong facts", "AI predicts words. A polished deck can carry an invented number.", "Check every number and claim against the source."),
         ("Data leaving the bank", "A free or personal account is not a bank-approved tool.", "Sort first: green, amber or red. Follow the bank's policy."),
         ("Over-trust", "A good-looking deck looks like checked work.", "You own the message. Read the titles alone before you present.")]

# ------------------------------------------------------------------ cheat sheet and take-home guide (handoff section 5)
CHEAT = [("Part 1 · The 5-step AI deck workflow", "From raw material to a talk", "Use it for every deck.",
          [(a, b, c, "") for a, b, c in WORKFLOW], "AI drafts the deck. You own the message."),
         ("Part 2 · The evidence checklist", "What research says makes a good slide", "Seven rules, each with its source.",
          [(a, b, "", c) for a, b, c in EVIDENCE], "One message, a headline title, less text."),
         ("Part 3 · Prompts that work", "Copy, then change the details", "Each one has a role, a task, an audience and a format.",
          [("Storyline", "From a report", "Read the attached report. Build 6 to 10 headline titles, answer first, ending with the ask. Use only facts from the report.", "Then read the titles alone."),
           ("Headline rewrite", "From a topic title", "Rewrite this slide title as a full sentence under 12 words that states the main finding: [title and slide text]", "Keep the numbers."),
           ("CFO challenge", "Before the meeting", "You are a skeptical CFO. Ask the 5 hardest questions about the attached deck. Do not answer them.", "Fix slides, prepare short answers."),
           ("Three hooks", "For your opening", "Write 3 opening lines under 20 words for this main message: a number, a question, a short story.", "Pick one. Say it in your words."),
           ("Slide critique", "Before you present", "Check this deck: one message per slide, headline titles, little text, one chart with one point, answer first. List what breaks a rule.", "Fix the slides yourself.")],
          "Copy the shape, not the words."),
         ("Part 4 · Choose the tool", "PowerPoint with Copilot, Claude, Gamma", "No tool wins everything.",
          [(r[0], r[1], r[2], r[3]) for r in [[h] + [TOOL_TABLE[i][j] for i in (1, 2, 3)] for j, h in ((1, "PowerPoint with Copilot"), (2, "Claude"), (3, "Gamma"))]],
          "Choose by the job and the data.")]
CHEAT_LEDE = "The 5-step AI deck workflow, the evidence checklist, five prompts that work and how to choose the tool. On one page."
CHEAT_META = [("list", "5 steps"), ("check", "7 rules"), ("pin", "3 tools")]
GUIDE_INTRO = "Use the workflow on your own decks, safely. Start with green material. The bank's AI and data policy comes first."
GUIDE = [("Your first week", ["Rebuild one deck you present often with the 5-step workflow.",
                              "Write the storyline as headline titles first. Read the titles alone before you open a slide tool.",
                              "Run the CFO prompt on it before the meeting."]),
         ("Your first month", ["Build a reusable prompt set for your team's decks: storyline, headline rewrite, CFO challenge, hooks.",
                               "Agree with your team which tool fits which job, and which data may go into each.",
                               "Ask one colleague for feedback with the feedback card after each important talk."]),
         ("Read and watch", ["Book: Barbara Minto, The Pyramid Principle (answer first).",
                             "Book: Cole Nussbaumer Knaflic, Storytelling with Data (one chart, one message).",
                             "Book: Chip and Dan Heath, Made to Stick (simple, unexpected, concrete, credible, emotional, stories).",
                             "Book: Richard Mayer, Multimedia Learning (the research behind less text).",
                             "TED: Nancy Duarte, The secret structure of great talks.",
                             "TED: Uri Hasson, This is your brain on communication.",
                             "TED: Chris Anderson, TED's secret to great public speaking.",
                             "TED: Julian Treasure, How to speak so that people want to listen."])]
GUIDE_HABIT = "AI drafts the deck. You own the message. The bank's AI and data policy comes first."
GUIDE_META = [("home", "Your own decks, safely"), ("list", "First week, first month"), ("doc", "Books and TED talks")]

# ------------------------------------------------------------------ MAP test: the same 14 questions before and after, 7 confidence items (handoff section 6)
CONFIDENCE = OUTCOMES
MAP = [
 # Day 1 (8)
 {"q": "A colleague asks AI to turn the card unit's annual review into slides. The deck looks finished. What should they do before sending it?", "o": ["Trace each figure and claim back to the annual review", "Ask the AI to make the design look more premium", "Add a note that the slides were made with AI help", "Send it to a peer and ask if it looks professional"], "a": 0, "day": 1, "topic": "Check the AI draft", "where": "Day 1 · Block 1 · Demo 1.2 mistake hunt"},
 {"q": "A loan application file has civil IDs, incomes and phone numbers. You want an AI tool to summarize the common reasons for rejection. What is the safe first step?", "o": ["Upload it to a free AI account, then delete the chat afterward", "State in the prompt that the file is confidential", "Remove personal details, then use only a bank-approved tool", "Copy only the first page so less data is exposed"], "a": 2, "day": 1, "topic": "Safe use", "where": "Day 1 · Block 2 · green, amber, red and Task 1.3"},
 {"q": "A slide about card spending is titled “Card Spending Trends”. Which rewrite follows the assertion-evidence approach?", "o": ["Card Spending Trends and Analysis, January to June 2026", "Overview of Card Spending by Category", "Card Spending: Key Figures", "Travel spending on cards rose after the summer offer"], "a": 3, "day": 1, "topic": "Headline titles", "where": "Day 1 · Block 3 · assertion-evidence"},
 {"q": "A trainer shows a slide with a full paragraph and reads it out word for word. What does research on multimedia learning predict?", "o": ["Learning improves, since the message arrives in two forms", "People remember less than with a picture and speech", "Nothing changes, since the words are the same", "Learning improves for people who sit far from the screen"], "a": 1, "day": 1, "topic": "Mayer's rules", "where": "Day 1 · Block 3 · coherence, signaling, redundancy"},
 {"q": "You must brief the CEO on a 25-page audit in a 5-minute slot. According to the Pyramid Principle, what do you say first?", "o": ["The scope of the audit and the teams involved", "A list of every area the audit covered", "The main conclusion and what you recommend", "The background of the department under audit"], "a": 2, "day": 1, "topic": "Answer first", "where": "Day 1 · Block 4 · the Pyramid Principle and SCQA"},
 {"q": "You must pull the key arguments from a long policy paper and test them with tough objections before any slide exists. Which tool fits this step best?", "o": ["Gamma, which turns pasted text into a styled deck", "Claude, which can read the whole paper and push back", "PowerPoint Designer, which suggests slide layouts", "Excel, which can list and sort the arguments in a table"], "a": 1, "day": 1, "topic": "Choose the tool", "where": "Day 1 · Block 5 · tool face-off"},
 {"q": "A compliance team needs slides in the bank's own PowerPoint template, and the files must stay in the bank's Microsoft 365. Which option fits?", "o": ["Copilot inside PowerPoint, starting from the bank template", "Gamma, then download the result as a PowerPoint file for editing", "Claude on a personal account, then copy the text across", "A free online slide maker with a similar theme"], "a": 0, "day": 1, "topic": "Choose the tool", "where": "Day 1 · Block 5 · tool face-off and the scorecard"},
 {"q": "You want a committee to notice that one product line missed its target while the others met theirs. Which visual works best?", "o": ["A radar chart of all product lines together", "A table of targets and results, sorted alphabetically", "A bar chart with that one product in a strong color", "A stacked chart of sales by product and month"], "a": 2, "day": 1, "topic": "One chart, one message", "where": "Day 1 · Block 6 · Demo 1.7"},
 # Day 2 (6)
 {"q": "You present the same new-app results to the IT steering committee, then to the call-center supervisors. What should change?", "o": ["The template and fonts, to suit each department", "The level of detail and the action you ask each group for", "Nothing, since the results are the same for both", "The number of slides, so each group gets a shorter deck"], "a": 1, "day": 2, "topic": "Audience", "where": "Day 2 · Block 1 · the audience map"},
 {"q": "You open a talk to the risk committee about late loan payments. Which first line works best?", "o": ["“Hello everyone, I work in collections and I will share our update.”", "“I have 15 slides, so let us move quickly.”", "“I would like to thank the committee for this opportunity.”", "“One loan in six is now paid late, and the number is rising.”"], "a": 3, "day": 2, "topic": "Hooks", "where": "Day 2 · Block 2 · Demo 2.2 hooks"},
 {"q": "You must persuade a committee to fund a call-center upgrade. Based on research on stories and the brain, which structure best keeps them with you?", "o": ["A list of facts in the order you found them", "A story: the situation, the problem, then your answer", "All the data tables first, then a long pause for questions", "Short jokes between slides to keep the mood light and easy"], "a": 1, "day": 2, "topic": "Story and the brain", "where": "Day 2 · Block 1 · Hasson"},
 {"q": "A colleague asks an AI to play a tough board member and gets 5 hard questions about a deck. What should the colleague do with them?", "o": ["Put all five questions and answers on one extra slide", "Fix the slides they expose and rehearse short answers", "Ignore them, since board members rarely ask such things", "Ask the AI for easier questions to build confidence"], "a": 1, "day": 2, "topic": "Test the deck", "where": "Day 2 · Block 1 · Task 2.1 hot seat"},
 {"q": "A friend watched your rehearsal and offers to help. Which request gets you the most useful feedback?", "o": ["“Tell me honestly if it was good.”", "“Did my slides look modern and professional enough for the board?”", "“Were my pace and voice confident enough?”", "“Which point stuck, and where did I lose you?”"], "a": 3, "day": 2, "topic": "Feedback", "where": "Day 2 · Block 3 · the feedback card"},
 {"q": "What makes the strongest final slide for a funding request?", "o": ["A summary of every slide in the deck", "A photo of the team and a short motto", "The decision you need, the amount and the deadline", "Your contact details so people can follow up later"], "a": 2, "day": 2, "topic": "The close", "where": "Day 2 · Block 2 · Task 2.2"},
]
MAP_KEY = " · ".join(f"{i} {'abcd'[q['a']]}" for i, q in enumerate(MAP, 1))
assert MAP_KEY == "1 a · 2 c · 3 d · 4 b · 5 c · 6 b · 7 a · 8 c · 9 b · 10 d · 11 b · 12 b · 13 d · 14 c", MAP_KEY

# ------------------------------------------------------------------ the approved slide plan (the validator checks the decks against it)
SLIDES = {1: 68, 2: 52}

# ------------------------------------------------------------------ MAP tests and the final survey (CODED portal)
PORTAL = "https://platform.joincoded.com/sv/"
FORMS = {
    "pre":    {"name": "Pre-MAP test", "when": "Day 1 · Wed 16 Dec · 08:10", "slug": "coded-burgan-ai-powered-presentations-map-test-pre-day-1",
               "url": PORTAL + "coded-burgan-ai-powered-presentations-map-test-pre-day-1", "id": "1dc19bae-f60d-43fe-a602-3ff28189f7ef"},
    "post":   {"name": "Post-MAP test", "when": "Day 2 · Thu 17 Dec · 13:35", "slug": "coded-burgan-ai-powered-presentations-map-test-post-day-2",
               "url": PORTAL + "coded-burgan-ai-powered-presentations-map-test-post-day-2", "id": "610ef719-3bd5-4e90-b1e0-5a79422c7152"},
    "survey": {"name": "Final satisfaction survey", "when": "Day 2 · Thu 17 Dec · 13:45", "slug": "coded-burgan-ai-powered-presentations-final-survey",
               "url": PORTAL + "coded-burgan-ai-powered-presentations-final-survey", "id": "e67c9356-5455-465b-9d61-0219f3529132"},
}
MAP_MIN = 10

# ------------------------------------------------------------------ the workshop home (hub)
DAYS[1].update({"cat": "From raw material to a draft", "icon": "doc", "tag": "storyline · deck v1",
                "bullets": ["What AI gets wrong in a 90-second deck, and safe use of bank data", "What research says makes a good slide", "Story before slides, a three-tool face-off and deck v1"]})
DAYS[2].update({"cat": "Persuade and present", "icon": "eye", "tag": "audience · showcase",
                "bullets": ["Know your audience and test the deck with a skeptical CFO", "Hooks, closing asks and delivery", "Practice trios, a cold brief and the final showcase"]})
HUB = {
    "headline": ["AI-Powered", "Presentations"],
    "sub": "A two-day, hands-on workshop for Burgan Bank professionals. Find the message in raw material and apply what research says makes a good slide. Build decks with PowerPoint with Copilot, Claude and Gamma, check what AI gets wrong, and present with confidence.",
    "meta": "PowerPoint · Claude · Gamma",
    "program_title": "Two days, from a raw report to a deck you present to the room.",
    "program_lead": "One fictional Kuwaiti bank, Liwan Bank, carries both days: its branch report, its KPI file and its memos. Every file is made up, so you can practice safely. You can also bring your own material for a bank-approved tool, with all sensitive data removed.",
    "habit_eyebrow": "How the days run", "habit_title": "AI drafts the deck. You own the message.",
    "habit_text": "Every slide follows the evidence checklist:", "habit_list": [(a, b) for a, b, _c in EVIDENCE],
    "files_title": "One bank. One story both days.",
    "takeaway_text": "The cheat sheet: the 5-step AI deck workflow, the evidence checklist, five prompts that work and how to choose the tool. The take-home guide says what to do in your first week and month, with the books and TED talks behind the workshop. Every prompt from each day is on that day's prompt sheet with a COPY button.",
    "map_text": "14 questions. The same on Day 1 and Day 2. Not graded. It measures what this workshop changes. Phone only, no AI. Scan the QR code on the screen, or open the link on your phone. On Day 2, the final survey comes right after.",
    "about": "AI-Powered Presentations for Professionals is a CODED workshop for Burgan Bank, the closing workshop of the Digital and Data Enablement Academy.",
    "day_tool_note": "Use PowerPoint, Claude at claude.ai and Gamma at gamma.app. Follow the bank's policy on which tool may see which data.",
}
SHEET = {"howto": ["<b>Watch the trainer first.</b> Then find the same card here.", "<b>Download the file</b> on the card. In claude.ai, start a new chat and attach it with the paperclip (+).",
                   "Click <b>COPY</b>, paste the prompt, then change the details in [brackets] to fit your deck.", "<b>Check the answer</b> against the source before you put it on a slide: every number and every claim."],
         "note": "<b>Answers vary.</b> The tool may word things differently from the trainer's screen. That is normal, and it is why we check. Use only the fictional files here, or green material from your own work."}
TASK_FALLBACK_LINE = "Tool slow, or a free account at its limit? Continue from the backup."

CARD = {"lede": "<b>Before you paste anything into an AI tool, sort it.</b> The bank's AI and data policy always comes first.",
        "meta": [("shield", "Green, amber, red"), ("check", "Three risks"), ("pin", "Policy first")],
        "cards": SAFE, "risks_title": "Three risks, three habits", "risks_head": ["Risk", "What it looks like", "The habit"], "risks": RISKS,
        "policy_title": "The bank's policy comes first",
        "policy": ["Ask IT or Compliance which AI tools and accounts the bank approves.", "Copilot inside the bank's Microsoft 365 is not the same as a free outside account.",
                   "When you are not sure, treat it as red and ask first."]}

LESSON_INTRO = "CODED × Burgan Bank client workshop. 20 bank staff who present inside or outside the bank, mixed level, no design or AI background. Story: Liwan Bank (fictional)."
RUNBOOK_PREFLIGHT = ["Sign in to claude.ai, gamma.app and PowerPoint on the presenting laptop. Check whether the Copilot button shows in PowerPoint.",
                     "Run the brief prompt in all three tools the day before, and keep the three results open in three tabs (Demo 1.6).",
                     "Open this runbook, the backup results and the answer key on your own screen.",
                     "Copy today's sample files to the presenting laptop and to a USB stick.",
                     "Load the TED clips on ted.com at the start times in the facilitator kit. Check the sound.",
                     "Test the projector with the deck at full screen (F). Step through one prompt-player slide and press R to reset it."]
FACILITATOR = [
 ("open", "Before Day 1", "confirm by Sunday 13 December", [("ul", [
    "Confirm with Burgan IT: may participants use claude.ai and gamma.app on bank laptops? Is Copilot licensed in PowerPoint? Are Office add-ins allowed?",
    "Claude accounts: CODED may provide them. Send the sign-in details before Day 1, never on a slide.",
    "Gamma: participants create a free account in the first 10 minutes. Free exports carry a Made by Gamma badge.",
    "Ask participants to bring one deck they present often, with all sensitive data removed. Anyone without one uses Liwan Bank."])]),
 ("room", "Room and teams", "pre-flight", [("ol", [
    "Five tables of four, facing the screen. Teams of 4 for Tasks 1.4 and 2.4.",
    "Task 1.6: three tool teams of about 7 (PowerPoint with Copilot, Claude, Gamma). Write the teams on the board.",
    "Day 2 trios for Task 2.3: mix tables so people hear new colleagues.",
    "Print one safe-use card, one cheat sheet and three feedback cards per person. Dot stickers for the votes."])]),
 ("showcase", "Final showcase plan", "Day 2 · 12:05 to 13:35", [("ul", [
    "20 people × (3 minutes talk + 1 minute feedback) = 80 minutes, with a 10-minute buffer.",
    "Set the order at the break. Load every deck on the presenting laptop, or use one shared folder.",
    "A timekeeper shows cards at 1 minute and 0. Stop at 3:00.",
    "Peer vote with dots in three categories: clearest story, best visual, strongest close.",
    "If time is short, cut Task 2.4 (Block 4) first, never the showcase."])]),
 ("clips", "TED clips", "play from ted.com", [("table", [["Clip", "Where", "Play"],
    ["Nancy Duarte, The secret structure of great talks", "Day 1 · Block 4", "About 3 minutes: the part where she draws the shape, what is and what could be"],
    ["Uri Hasson, This is your brain on communication", "Day 2 · Block 1", "About 3 minutes: the brain scans of a speaker and listeners"],
    ["Will Stephen, How to sound smart in your TEDx talk", "Day 2 · Block 2", "The first 2 minutes"],
    ["Julian Treasure, How to speak so that people want to listen", "Day 2 · Block 2", "About 2 minutes: the vocal toolbox (register, pace, pitch, silence)"]]),
    ("p", "Check the start times on ted.com during the pre-flight. If a clip does not play, tell the idea in your own words and move on.")]),
 ("failplan", "If something fails", "Plan A, B, C", [("table", [["What fails", "Plan B", "Plan C"],
    ["Gamma or claude.ai is blocked on bank laptops", "Use the trainer laptop and pairs.", "Work from the backup results and critique them."],
    ["No Copilot license", "Aya demos Copilot; the PowerPoint team uses Designer and Claude.", "Show the saved Copilot result."],
    ["A free account hits its limit", "Pair with a neighbor.", "Continue from the backup result."],
    ["No internet", "Phone hotspot.", "Printed files, backups and the decks work offline."]])]),
]

LABS = {
 1: {"title": "Fix the AI first draft", "intro": "Work through the steps at your own pace after Demo 1.2. Your done marks stay in this browser.",
     "steps": [
        {"title": "Open the two files", "do": ["Download liwan-branch-report-q3-2026.docx and liwan-ai-first-draft.pptx.", "Open both side by side."],
         "files": ["liwan-branch-report-q3-2026.docx", "liwan-ai-first-draft.pptx"],
         "hint": "The report is the source. The deck is what AI built.", "check": {"kind": "note", "label": "Which file is the source?"},
         "answer": [("p", "The branch report is the source. Every number and claim in the deck must trace back to it.")]},
        {"title": "Find the invented number", "do": ["Read every number in the deck.", "Look for the same number in the report."],
         "hint": "One number is about customers, and the report never measured it.", "check": {"kind": "flag", "label": "Type the invented percentage, digits only", "answer": "92"},
         "answer": [("p", "“Customer satisfaction rose to 92%”: the report has no satisfaction score.")]},
        {"title": "Find the real main message", "do": ["Read page 2 of the report.", "Find the branch whose deposits fell while the others grew."],
         "hint": "Look under “Other items”.", "check": {"kind": "flag", "label": "Type the branch name", "answer": "Salmiya"},
         "answer": [("p", f"{D.KEY_HEADLINE}. The draft says all six branches grew.")]},
        {"title": "Rewrite the titles", "do": ["Rewrite slide titles 2 to 4 as full sentences that state a finding."],
         "hint": "A good title answers: so what?", "check": {"kind": "note", "label": "Write your new title for the Deposits slide"},
         "answer": [("p", f"For example: {D.STORYLINE[0]}.")]},
     ]},
 2: {"title": "Find the decision in an unseen memo", "intro": "Use the wallet memo from Task 2.4. Find the decision first, then build backwards.",
     "steps": [
        {"title": "Open the memo", "do": ["Download liwan-wallet-launch-memo.docx and read it once, quickly."],
         "files": ["liwan-wallet-launch-memo.docx"],
         "hint": "Read the last paragraph first: memos often hide the ask at the end.", "check": {"kind": "note", "label": "In one line: what does the memo ask for?"},
         "answer": [("p", f"Approval of the {D.WALLET['name']} pilot and its {D.kwd(D.WALLET['budget'], 0)} budget.")]},
        {"title": "Find the break-even month", "do": ["Find the numbers the Executive Committee needs: budget, users, break-even."],
         "hint": "It is a month number in the bullet list.", "check": {"kind": "flag", "label": "Type the break-even month, digits only", "answer": "20"},
         "answer": [("p", f"Break-even in {D.WALLET['break_even']}, with {D.WALLET['users_y1']:,} users in year 1.")]},
        {"title": "Write the first and the last slide", "do": ["Write slide 1 as the ask or the main finding.", "Write the last slide as one action, the amount and the date."],
         "hint": "The close answers: what, how much, by when?", "check": {"kind": "note", "label": "Write your last slide in one sentence"},
         "answer": [("p", f"Approve the {D.WALLET['name']} pilot with {D.WALLET['pilot']} and the {D.kwd(D.WALLET['budget'], 0)} budget, so we launch on {D.WALLET['launch']}.")]},
     ]},
}

# ------------------------------------------------------------------ portal surveys (bilingual; the only Arabic in the workshop)
CLIENT_AR = "بنك برقان"
PROG_AR = "العروض التقديمية المدعومة بالذكاء الاصطناعي للمهنيين"
CONF_AR = ["أستطيع تحويل تقرير خام إلى تسلسل قصصي من العناوين الرئيسية قبل أن أفتح أي أداة شرائح.",
           "أستطيع الاختيار بين PowerPoint مع Copilot وClaude وGamma لمهمة ما، وشرح سبب اختياري.",
           "أستطيع إعداد عرض واضح ومتوافق مع هوية الجهة باستخدام الذكاء الاصطناعي، والتحقق من كل رقم ومعلومة مقابل المصدر.",
           "أستطيع تطبيق قواعد الشرائح المبنية على الأبحاث: رسالة واحدة لكل شريحة، وعناوين رئيسية، ونص أقل، ورسم بياني واحد برسالة واحدة.",
           "أستطيع تكييف العرض لجمهور محدد، واستخدام الذكاء الاصطناعي لاختباره بأسئلة صعبة.",
           "أستطيع أن أبدأ بافتتاحية جاذبة، وأختم بطلب واضح، وأقدّم العرض بثقة.",
           "أعرف ما بيانات البنك التي يجوز إدخالها في كل أداة ذكاء اصطناعي، وأزيل البيانات الحساسة أولاً."]
MAP_AR = [
 ("طلب زميل من الذكاء الاصطناعي تحويل المراجعة السنوية لوحدة البطاقات إلى شرائح، ويبدو العرض جاهزاً. ماذا يجب أن يفعل قبل إرساله؟",
  ["أن يتتبّع كل رقم ومعلومة حتى مصدرها في المراجعة السنوية", "أن يطلب من الذكاء الاصطناعي جعل التصميم أكثر فخامة", "أن يضيف ملاحظة بأن الشرائح أُعدّت بمساعدة الذكاء الاصطناعي", "أن يرسله لزميل ويسأله إن كان يبدو احترافياً"]),
 ("يحتوي ملف طلبات قروض على أرقام مدنية ودخول وأرقام هواتف، وتريد من أداة ذكاء اصطناعي تلخيص الأسباب الشائعة للرفض. ما الخطوة الأولى الآمنة؟",
  ["أرفعه إلى حساب ذكاء اصطناعي مجاني، ثم أحذف المحادثة بعد ذلك", "أذكر في الطلب أن الملف سري", "أزيل البيانات الشخصية، ثم أستخدم أداة معتمدة من البنك فقط", "أنسخ الصفحة الأولى فقط حتى تقل البيانات المكشوفة"]),
 ("عنوان شريحة عن إنفاق البطاقات هو «اتجاهات إنفاق البطاقات». أيّ صياغة جديدة تتبع أسلوب الفكرة والدليل (assertion-evidence)؟",
  ["اتجاهات إنفاق البطاقات وتحليلها، من يناير إلى يونيو 2026", "نظرة عامة على إنفاق البطاقات حسب الفئة", "إنفاق البطاقات: الأرقام الرئيسية", "ارتفع إنفاق البطاقات على السفر بعد عرض الصيف"]),
 ("يعرض مدرّب شريحة فيها فقرة كاملة ويقرؤها كلمة بكلمة. بماذا تتنبأ أبحاث التعلّم متعدد الوسائط؟",
  ["يتحسن التعلّم، لأن الرسالة تصل بشكلين", "يتذكر الناس أقل مما لو عُرضت صورة مع الشرح الشفهي", "لا يتغير شيء، لأن الكلمات هي نفسها", "يتحسن التعلّم لمن يجلسون بعيداً عن الشاشة"]),
 ("عليك أن تطلع الرئيس التنفيذي على تقرير تدقيق من 25 صفحة في 5 دقائق. وفق مبدأ الهرم (Pyramid Principle)، بماذا تبدأ؟",
  ["بنطاق التدقيق والفرق المشاركة فيه", "بقائمة بكل المجالات التي غطاها التدقيق", "بالاستنتاج الرئيسي وما توصي به", "بخلفية الإدارة الخاضعة للتدقيق"]),
 ("عليك استخراج الحجج الرئيسية من ورقة سياسات طويلة واختبارها باعتراضات صعبة قبل إعداد أي شريحة. أيّ أداة تناسب هذه الخطوة أكثر؟",
  ["Gamma، لأنه يحوّل النص الملصوق إلى عرض منسّق", "Claude، لأنه يستطيع قراءة الورقة كاملة ومناقشتك فيها", "PowerPoint Designer، لأنه يقترح تصميمات للشرائح", "Excel، لأنه يستطيع سرد الحجج وترتيبها في جدول"]),
 ("يحتاج فريق الامتثال إلى شرائح بقالب PowerPoint الخاص بالبنك، ويجب أن تبقى الملفات داخل Microsoft 365 الخاص بالبنك. أيّ خيار يناسب؟",
  ["Copilot داخل PowerPoint، بدءاً من قالب البنك", "Gamma، ثم تنزيل النتيجة كملف PowerPoint لتعديله", "Claude على حساب شخصي، ثم نسخ النص", "أداة مجانية على الإنترنت لإعداد الشرائح بسمة مشابهة"]),
 ("تريد أن تلاحظ اللجنة أن خط منتجات واحداً لم يحقق هدفه بينما حققت الخطوط الأخرى أهدافها. أيّ عرض مرئي هو الأفضل؟",
  ["رسم راداري لكل خطوط المنتجات معاً", "جدول بالأهداف والنتائج مرتب أبجدياً", "رسم بالأعمدة يبرز ذلك المنتج وحده بلون قوي", "رسم بأعمدة مكدّسة للمبيعات حسب المنتج والشهر"]),
 ("تعرض نتائج التطبيق الجديد نفسها على لجنة توجيه تقنية المعلومات، ثم على مشرفي مركز الاتصال. ما الذي يجب أن يتغير؟",
  ["القالب والخطوط، بما يناسب كل إدارة", "مستوى التفاصيل والإجراء الذي تطلبه من كل مجموعة", "لا شيء، لأن النتائج واحدة للجهتين", "عدد الشرائح، ليحصل كل فريق على عرض أقصر"]),
 ("تفتتح عرضاً أمام لجنة المخاطر عن تأخر سداد القروض. أيّ جملة افتتاحية هي الأفضل؟",
  ["«مرحباً بالجميع، أعمل في التحصيل وسأشارككم تحديثنا.»", "«لديّ 15 شريحة، فلنتحرك بسرعة.»", "«أودّ أن أشكر اللجنة على هذه الفرصة.»", "«قرض واحد من كل ستة يُسدَّد الآن متأخراً، والعدد في ازدياد.»"]),
 ("عليك إقناع لجنة بتمويل تطوير مركز الاتصال. بناءً على أبحاث القصص والدماغ، أيّ بنية تُبقي اللجنة معك أكثر؟",
  ["قائمة بالحقائق بالترتيب الذي وجدتها به", "قصة: الوضع، ثم المشكلة، ثم إجابتك", "كل جداول البيانات أولاً، ثم وقفة طويلة للأسئلة", "نكات قصيرة بين الشرائح لإبقاء الأجواء خفيفة وسهلة"]),
 ("طلب زميل من الذكاء الاصطناعي أداء دور عضو مجلس إدارة صارم، فحصل على 5 أسئلة صعبة عن عرضه. ماذا يفعل بها؟",
  ["يضع الأسئلة الخمسة وإجاباتها في شريحة إضافية واحدة", "يصلح الشرائح التي تكشفها الأسئلة ويتدرّب على إجابات قصيرة", "يتجاهلها، لأن أعضاء المجلس نادراً ما يسألون مثلها", "يطلب من الذكاء الاصطناعي أسئلة أسهل لبناء الثقة"]),
 ("شاهد صديق تدريبك على العرض وعرض المساعدة. أيّ طلب يمنحك أكثر الملاحظات فائدة؟",
  ["«قل لي بصراحة هل كان جيداً.»", "«هل بدت شرائحي حديثة واحترافية بما يكفي لمجلس الإدارة؟»", "«هل كانت سرعتي ونبرة صوتي واثقتين بما يكفي؟»", "«أيّ نقطة بقيت في ذهنك، وأين فقدتُ انتباهك؟»"]),
 ("ما الذي يجعل الشريحة الأخيرة أقوى في طلب تمويل؟",
  ["ملخص لكل شرائح العرض", "صورة للفريق وشعار قصير", "القرار الذي تحتاجه والمبلغ والموعد النهائي", "بيانات التواصل حتى يتابع الناس لاحقاً"]),
]
DAY_AR = {1: "من المادة الخام إلى المسودة الأولى", 2: "الإقناع والتدريب والعرض النهائي"}
SURVEY = {
    "program": "CODED × Burgan Bank", "program_ar": PROG_AR, "client": "Burgan Bank",
    "subtitle": {"en": "CODED × Burgan Bank · Digital and Data Enablement Academy", "ar": f"CODED × {CLIENT_AR} · أكاديمية التمكين الرقمي والبيانات"},
    "folder": "fb77a307-9960-4e5e-a8d4-9822d1787afd", "cohort": "BURWS6-Dec/Dec-26",
    "name_prefix": "CODED × Burgan", "note": "Burgan WS6, the closing workshop of the Digital and Data Enablement Academy. Cohort BURWS6-Dec/Dec-26.", "test_min": MAP_MIN,
    "confidence_ar": CONF_AR, "map_ar": MAP_AR, "day_ar": DAY_AR,
    "relevance": ("The content was high quality and relevant to my work at the bank.", "كان المحتوى عالي الجودة وذا صلة بعملي في البنك."),
    "hands_on": ("The hands-on parts, such as the Liwan Bank sample files, the tool face-off, the practice trios and the final showcase, helped me apply what I learned.",
                 "ساعدتني الأجزاء التطبيقية، مثل ملفات بنك ليوان التدريبية والمقارنة بين الأدوات وتمارين المجموعات الثلاثية والعرض النهائي، على تطبيق ما تعلّمته."),
    "materials": ("The workshop website, the cheat sheet, the safe-use card and the take-home guide were clear and useful.", "كان موقع الورشة وورقة المراجعة السريعة وبطاقة الاستخدام الآمن ودليل ما بعد الورشة واضحة ومفيدة."),
    "logistics": ("The venue, the daily timing and access to the tools, the sample files and the website worked well for me.", "كان المكان والتوقيت اليومي وإمكانية الوصول إلى الأدوات والملفات التدريبية والموقع مناسبة لي."),
}
