# -*- coding: utf-8 -*-
"""The slides of AI-Powered Presentations for Professionals, day by day: the kit's slide source. The engine's deck.py renders every call.
One helper call is one slide. Every note is written as N(...) parts and never repeats the slide text.
The engine adds the close slide of each day from CLOSE."""
from deck import *
import content as C
import content_demos as CD
from content_demos import DEMOS
import data as D
import visuals as V
import stories as ST
from visuals import picture, video

HL = lambda t: f'<span class="hl">{t}</span>'

SECTIONS = {
 1: [("Opening", "g-mark", ["open"]), ("Blocks 1-2", "g-code", ["b1", "b3"]), ("Block 3", "g-frame", ["b4"]), ("Block 4", "g-impact", ["b5"]), ("Blocks 5-6", "g-progress", ["b6", "b2", "close"])],
 2: [("Opening", "g-mark", ["open"]), ("Blocks 1-2", "g-code", ["g1", "g2"]), ("Blocks 3-4", "g-frame", ["g3", "c1"]), ("Blocks 5-6", "g-impact", ["c2", "g6"]), ("Showcase", "g-progress", ["c5", "c6", "close"])],
}
FLOW = {
 1: (["B1", "B2", "B3", "B4", "B5", "B6"], {"b1": 0, "b3": 1, "b4": 2, "b5": 3, "b6": 4, "b2": 5}),
 2: (["B1", "B2", "B3", "B4", "B5", "B6", "Show"], {"g1": 0, "g2": 1, "g3": 2, "c1": 3, "c2": 4, "g6": 5, "c5": 6}),
}
COVER_NOTES = {
 1: N(do="Welcome. Introduce yourself and CODED in one minute. This is the last workshop of the Academy series.",
      more=["Housekeeping: break at 09:55, lunch and Dhuhr at 11:15. Prayer room and toilets.", "Tool check: every laptop opens PowerPoint and gamma.app. Anyone new to Gamma creates a free account now. Claude comes later (accounts may still be in setup)."],
      say="By 2 pm today you will have a first deck you are proud of.", silent="ask who presented something at work this month."),
 2: N(do="Welcome back. Today starts with logins: everyone creates a Gamma account and signs in to Claude.", more=["Today ends with the showcase: everyone presents for 2.5 minutes.", "Housekeeping: break at 09:45, Dhuhr at 11:40."],
      say="Yesterday you met Copilot. Today you meet Gamma and Claude, build your own deck and present it.", silent="ask who used Copilot after class yesterday."),
}
OUTCOMES_NOTES = {d: N(do="Read the four outcomes. Ask which one people need most at the bank.", expect="Most choose the one tied to their next real deck.",
                       say="Four things you will do yourself today.", silent="pick the one you would use this week and say why.") for d in (1, 2)}
ROAD = {d: {"title": "One bank. <span class=\"hl\">One story both days.</span>",
            "n": N(do="Point to the breaks: the cup button starts the break clock.", say="Liwan Bank is made up, so you can practice safely. Your own material is welcome in a bank-approved tool, with sensitive data removed.")} for d in (1, 2)}
CLOSE = {
 1: {"big": "AI is fast. <span class=\"hl\">You are the editor.</span>", "next": "Tomorrow: you present deck v1 to a room that does not care yet.",
     "n": N(do="Recap the day in one line.", more=["Ask everyone to save deck v1 where they can open it tomorrow."], say="Thank you. See you tomorrow at 08:00.")},
 2: {"big": "AI drafts the deck. <span class=\"hl\">You own the message.</span>", "next": "Thank you, and congratulations on finishing the Academy.",
     "n": N(do="Thank the group and Burgan. Point to the take-home guide.", say="Use the workflow on one real deck this week.")},
}

# ------------------------------------------------------------------ the kit's own topic demos: the Columbia slide and TED bingo
EXTRA_CSS = V.CSS + """
.lw-col{display:grid;grid-template-columns:1.25fr .9fr;gap:28px;align-items:start;margin-top:6px}
.lw-paper{background:#F4F1E8;color:#1A1A1A;border-radius:10px;padding:22px 26px;font-family:Georgia,serif;box-shadow:0 10px 30px rgba(0,0,0,.25)}
.lw-paper h4{font-size:21px;margin:0 0 12px;color:#1A1A1A;font-weight:700;line-height:1.25}
.lw-paper button{display:block;width:100%;text-align:left;background:none;border:0;border-radius:6px;padding:5px 8px;margin:2px 0;color:#1A1A1A;font:inherit;cursor:pointer}
.lw-paper .l1{font-size:16px}.lw-paper .l2{font-size:13.5px;padding-left:30px}
.lw-paper button.on{background:#FFE08A}.lw-paper.done .hit{background:#F6B3B3;outline:2px solid #C0392B}
.lw-side{display:flex;flex-direction:column;gap:12px}
.lw-btn{align-self:flex-start;background:var(--cd-accent-deep);color:#FFFFFF;border:0;border-radius:999px;padding:10px 20px;font:700 15px var(--cd-font-sans);cursor:pointer}
.lw-ans{display:none;background:var(--cd-surf-2);border-radius:12px;padding:14px 16px;font-size:16px;line-height:1.45}
.lw-col.done .lw-ans{display:block}
.lw-cap{font-size:12px;opacity:.7}
.lw-bingo{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin-top:8px}
.lw-bingo button{min-height:86px;border-radius:12px;border:1px solid var(--cd-line);background:var(--cd-surf);color:inherit;font:600 17px var(--cd-font-sans);padding:10px;cursor:pointer}
.lw-bingo button.on{background:var(--cd-accent-deep);color:#FFFFFF;border-color:transparent}
"""
EXTRA_JS = """
document.addEventListener('click',function(ev){
  var b=ev.target.closest('.lw-paper button');
  if(b){b.classList.toggle('on');return;}
  var r=ev.target.closest('.lw-reveal');
  if(r){var c=r.closest('.lw-col');c.classList.add('done');c.querySelector('.lw-paper').classList.add('done');return;}
  var g=ev.target.closest('.lw-bingo button');
  if(g){g.classList.toggle('on');}
});
"""
COL_HTML = ('<div class="lw-col"><div class="lw-paper">'
            + "".join(f'<h4>{t}</h4>' if k == "title" else f'<button type="button" class="{k}">{t}</button>' for t, k in CD.COLUMBIA)
            + '</div><div class="lw-side"><p>Tap the line you think matters most. Then reveal.</p><button type="button" class="lw-btn lw-reveal">Reveal</button>'
            '<div class="lw-ans"><b>The smallest line.</b> The foam block was about 1,920 cubic inches. The tests used about 3. That is 640 times bigger, so the reassuring title was not supported.</div>'
            '<p class="lw-cap">Recreated from the Columbia Accident Investigation Board report, volume 1, page 191.</p></div></div>')
BINGO_HTML = '<div class="lw-bingo">' + "".join(f'<button type="button">{t}</button>' for t in CD.BINGO) + '</div>'

# ------------------------------------------------------------------ Day 1 · From raw material to a first draft
def day1():
    opener = [
        listslide("b0tools", "open", "Welcome · tool check", f"Two tools open {HL('before we start.')}",
             ["<b>PowerPoint:</b> open a blank deck. Look for the Copilot button.", "<b>Gamma:</b> open gamma.app and create a free account.", "<b>Claude:</b> later today. We tell you when to sign in.", "<b>The site:</b> open today's lab page. Use only the Liwan files until Block 6."],
             "Raise your hand if one does not open.", n=N(do="Walk the room while people sign in. Note who has no Copilot button.", expect="Some laptops block one tool.", fallback="People with a blocked tool pair with a neighbor.", time="08:00-08:08")),
        rule("b0worst", "open", "Welcome · 08:00", f"The worst slide you ever {HL('sat through.')}",
             "Think of one. What made it so bad?", n=N(do="Ask five people to call out one word each. Write the words on the board.", expect="Too much text, tiny charts, read aloud, no point.", silent="Give your own worst slide in one sentence.", time="2 min"))
    ]
    s = opening(1, opener=opener)
    # Block 1 · AI basics (Aya, 2026-12-14): the foundation before any tool or task
    s.append(rule("b1ai0", "b1", "Block 1 · AI basics", f"Before the tools: {HL('what is AI, really?')}",
        "Ten minutes on what AI is, how a large language model writes, and what that means for your slides.",
        n=N(do="Ask: where did you use AI this week, without thinking about it?", expect="Phone face unlock, maps, a card fraud text, a chatbot.", silent="Give one of your own: the bank's fraud alert on your card.", time="08:20-08:32")))
    s.append(term("b1aidef", "b1", "Block 1 · AI basics", f"AI learns patterns {HL('from data.')}", "Artificial intelligence",
        "Computer systems that do tasks that usually need human thinking: <b>recognize</b>, <b>predict</b>, <b>decide</b> and <b>create</b>.",
        "Old software follows rules a person writes…", "…AI learns the patterns itself, from many examples.", "Same idea, more data: that is most of modern AI.",
        n=N(do="Read the four verbs. Ask for one bank example of each.", expect="Recognize a cheque, predict fraud, decide on a credit limit, create a letter.", time="2 min")))
    s.append(cards3("b1aiex", "b1", "Block 1 · AI basics", f"You already use AI {HL('every day.')}",
        [("Recognize", "Face unlock and cheque scanning", "It matches a new image to patterns it learned.", "Classic AI"),
         ("Predict", "Card fraud alerts", "It flags a payment that does not fit your usual pattern.", "Machine learning"),
         ("Create", "Copilot, Gamma and Claude", "They write new text, slides and images from your request.", "Generative AI")],
        "The first two choose an answer. The third makes something new.",
        n=N(do="Ask who got a fraud text from their bank. That was AI.", expect="Most hands go up.", silent="Point at the last card: that is today's subject.", time="2 min")))
    s.append(picture("b1ailayers", "b1", "Block 1 · AI basics", f"Four words, {HL('one inside the other.')}", "",
        "Each circle sits inside the one before it.", V.LAYERS_SVG, wide=True,
        n=N(do="Point at each circle, from the outside in.", say="Everything inside the big circle is AI. Large language models like ChatGPT and Claude are the most specific kind, right in the middle.", expect="People mix up AI and generative AI. That is the point of this slide.", time="2 min")))
    s.append(llmslide("b1llm", "b1", "Block 1 · AI basics · how an LLM writes", f"It writes by guessing {HL('the next word.')}",
        "At each step, every possible next word gets a score. The model picks one and repeats.", "It predicts <b>likely</b> words. It does not check if they are <b>true</b>.",
        n=N(do="Read the start of the sentence. Let the room choose each word.", more=["Pick grew, then 2%: fluent, and wrong for Salmiya.", "The percentages are illustrative."],
            say="It does not look facts up when it writes. It predicts. Keep this in mind for the whole day.", silent="ask one person to choose for the room.", time="3 min")))
    s.append(listslide("b1aihow", "b1", "Block 1 · AI basics", f"How an LLM {HL('learns to write.')}",
             ["<b>Training:</b> it reads a huge amount of text and learns which words tend to follow which.", "<b>Tokens:</b> it reads and writes in small pieces of words, one piece at a time.",
              "<b>Tuning:</b> people then teach it to follow instructions and answer helpfully.", "<b>Your chat:</b> it works from its training, plus what you type and attach. It does not know your bank."],
             "It knows patterns, not your facts.",
             n=N(do="Read the four lines. Stop on the last one.", more=["Some tools can also search the web or your company files when this is switched on. Even then, check the result."],
                 say="It has read more than any of us, but it has never read your report until you attach it.", time="1 min")))
    s.append(cards3("b1aipres", "b1", "Block 1 · AI basics", f"What this means {HL('for your deck.')}",
        [("Great at", "Drafting and structure", "A first storyline, titles, rewording, a summary in seconds.", "Use it"),
         ("Weak at", "Facts it was not given", "It can invent a number that sounds right.", "Check it"),
         ("Cannot know", "Your audience and your message", "Who decides, what matters to them, what you want them to do.", "Brief it")],
        "AI drafts. You decide the message and check the facts.",
        n=N(do="Read the three cards. Say: the rest of today trains these three habits.", say="Use it, check it, brief it. Now let's see what a brief changes.", time="1 min")))
    # Block 1 · The 15-minute deck
    s.append(story("b0story", "b1", "Block 1 · the Monday deck", "Monday, 08:20",
              f"{D.AREA_MGR}, the area manager at {D.BANK}, needs a deck on the Q3 branch report <b>by 10:00</b>. {D.ANALYST} opens an AI tool and types one short line.",
              f"Same tool. Same report. {HL('Watch what one request changes.')}", "See what decides the quality of an AI deck.",
              n=N(do="Read the story aloud. Ask: what would you type?", expect="“Make a presentation from this report.”", silent="Say what most people type: one short line.")))
    s.append(showcase("ws", "b1", CD.SHOWCASE, n=N(do="Press → for each step.",
            more=["Step 1: the same report in both windows.", "Steps 2 and 3: the vague ask and its titles. Read the red flags aloud.",
                  "Steps 4 to 7: Goal, Context, Source, Expectations, one per press. Say: no magic words, just what only you know.", "Step 8: the briefed storyline. Point at slide 1.",
                  "Step 9: the scorecard. Step 10: the lesson, full screen."],
            silent="ask before step 4: would you present this deck to the area manager?", say="Same tool, same report. Only the brief changed.", time="7 min")))
    s.append(listslide("b1brief", "b1", "Block 1 · brief it like a colleague", f"No magic words. {HL('Give it what only you know.')}",
             ["<b>Goal:</b> what you need, in one line.", "<b>Context:</b> who it is for, and what they must decide.", "<b>Source:</b> the file or facts to use, and nothing else.",
              "<b>Expectations:</b> what good looks like: length, tone, format."],
             "Then keep talking: the first answer is a draft.",
             n=N(do="Read the four words. Say: plain sentences, any order, leave out what the tool can guess.",
                 more=["These are the four elements in Microsoft's guide to writing a good Copilot prompt. Claude's guidance says the same: be clear, give context and the reason, then iterate.",
                       "Two habits to add: ask it to interview you first (“Ask me 3 questions before you start”), and allow “NOT IN SOURCE” so it does not invent."],
                 silent="ask what the vague ask left out. (All four.)", time="3 min")))
    s.append(listslide("b1talk", "b1", "Block 1 · keep the conversation going", f"The first answer {HL('is a draft.')}",
             ["<b>Let it interview you:</b> “Before you start, ask me the 3 questions you need answered.”", "<b>Say why:</b> “Keep it to 6 slides, because I have 10 minutes.”",
              "<b>Allow “I don't know”:</b> “If the report does not say it, write NOT IN SOURCE.”", "<b>Follow up:</b> narrow it, ask why, ask it to check its numbers."],
             "You still check every number yourself.",
             n=N(do="Pick one habit and show it live in the same chat as the opener.", expect="The interview questions surprise people: they find the gaps in the brief.",
                 say="Prompting is not a formula any more. It is a conversation with a fast assistant.", time="3 min")))
    s.append(story("b1story", "b1", "Block 1 · The 15-minute deck", "Monday, 08:25",
        f"The report is two pages. The key finding is <b>buried on page 2</b>. {D.AREA_MGR_SHORT} has 10 minutes in her meeting and must decide what to do next.",
        f"Find the message {HL('before you make a slide.')}", "Plan a deck without AI, then check what AI builds.",
        n=N(do="Ask everyone to download the report, but not open it yet.", expect="People want to start on slides at once.", silent="Ask: what is the first thing you do with a report like this?", time="08:40-09:05")))
    s.append(task("b1task", "b1", "t11"))
    s.append(timer_slide("b1race", "b1", "Demo 1.2 · the race", f"AI builds the same deck. {HL('Time it.')}",
        "Gamma gets the vague ask and the report. Watch the clock. Then we check every line.", 2,
        n=N(do="Start Gamma on the trainer laptop. Start the timer at the same moment.", expect="A good-looking 6-card deck in about 90 seconds.", fallback="If Gamma is slow, open liwan-ai-first-draft.pptx.", say="Twelve minutes for you, about ninety seconds for the machine. Now: is it right?")))
    s.append(sortslide("b1hunt", "b1", "Demo 1.2 · the mistake hunt", f"Matches the report, {HL('or a mistake?')}", CD.DRAFT_LINES, CD.DRAFT_LABELS, did="d12",
        n=N(do="Read each line. Tables call out “match” or “mistake”, then tap.", time="5 min")))
    s.append(tslide("b1four", "b1", "Demo 1.2 · debrief", f"Four kinds of mistake in {HL('a polished deck.')}", ["Mistake", "The draft says", "Why it is wrong"],
        [[f"<b>{a}</b>", b, c] for a, b, c in D.AI_MISTAKES], "It looks finished. It is not checked.",
        n=N(do="Ask which mistake would hurt most in front of the area manager.", expect="The wrong main message.", silent="Point at the invented 92%: it is in no file.", time="5 min")))
    s.append(listslide("b1res", "b1", "Block 1 · the research", f"Looks right {HL('is not the same as right.')}",
             ["<b>2026:</b> students rated AI-made lecture slides as good as human ones, and could not tell which were AI. One tool's slides were very incomplete.",
              "<b>2025:</b> 40% of 1,150 desk workers got low-effort AI work in one month. Each case took about 2 hours to fix.",
              "About half then saw the sender as <b>less capable and reliable</b>."],
             "Unchecked AI work costs time and trust.",
             n=N(do="Read the two findings. Ask: who has received a deck like this?", more=["Leinonen, Hellas and Zhang, AI-Generated Slides: Are They Good? Can Students Tell? (2026).", "Stanford Social Media Lab and BetterUp Labs, the “workslop” survey (2025)."],
                 say="Your name is on the deck, not the tool's.", time="2 min")))
    s.append(term("b1t1", "b1", "Block 1 · the risk", f"Fluent {HL('and wrong.')}", "Hallucination",
        "When AI writes something that <b>sounds right but is not true</b>: a number, a name, a source or a main message.",
        "A likely next word…", "…is not always a <b>true</b> one. Nothing checks it for you.", "You are the editor: check every number and claim.",
        n=N(do="Link back to the invented 92%.", expect="Hallucination means confident and wrong.", silent="Ask: who in the bank would notice a wrong number first?")))
    # Block 2 · What science says makes a good slide
    s.append(rule("b3myth", "b3", "Block 2 · myth or fact?", f"What does research {HL('really say?')}",
        "Four claims you have heard about presentations. Vote: myth or fact.",
        n=N(do="Everyone stands. Hands up for fact, hands down for myth.", say="You will hear these in every presentation course. Some are false.", time="09:05-09:55", more=["Block 2 is 50 minutes. If you run late, play only two of the four myths."])))
    s.append(check("b3m1", "b3", "“Our attention span is now 8 seconds, shorter than a goldfish.” <b>Myth or fact?</b>",
        [("Fact", 0, "No study measured this. The number came from a marketing report with no source."), ("Myth", 1, "Right. Attention depends on the task, not a fixed number of seconds.")]))
    s.append(check("b3m2", "b3", "“93% of communication is body language and voice, only 7% is words.” <b>Myth or fact?</b>",
        [("Fact", 0, "Mehrabian studied single words about feelings, not presentations."), ("Myth", 1, "Right. Mehrabian himself says it does not apply to talks. Words matter.")]))
    s.append(check("b3m3", "b3", "“A slide should hold everything you say, so people can read it later.” <b>Myth or fact?</b>",
        [("Fact", 0, "That is a document, not a slide. Send the detail as a handout."), ("Myth", 1, "Right. The slide supports the talk. The detail goes in a handout or the notes.")]))
    s.append(check("b3m4", "b3", "“People remember pictures better than words.” <b>Myth or fact?</b>",
        [("Fact", 1, "Right. It is called the picture superiority effect."), ("Myth", 0, "This one is well tested: pictures are remembered better.")]))
    s.append(video("b3vid", "b3", "Block 2 · what happened", f"Columbia, {HL('February 2003.')}", "https://www.youtube-nocookie.com/embed/IgQ3ekcvyRA?rel=0",
        "At launch, a piece of foam hit the left wing. Sixteen days later, Columbia broke up on its way home. Seven crew died. Watch what the engineers saw.",
        "https://www.pbs.org/video/the-failure-that-led-to-the-columbia-tragedy-o3mjlb/", "Open the PBS clip (1:35)", "The engineers knew. The slide hid it.",
        n=N(do="Play the first 2 minutes with sound. Then go to the next slide.", fallback="If the video is blocked, open the PBS link. If both fail, tell the story: foam hit the wing at launch, engineers asked for photos, the slide said it was probably fine.", say="Engineers saw a slide about this during the flight. Let us look at it.", time="3 min")))
    s.append(widget("b3col", "b3", "d14", "Demo 1.3 · slide autopsy", f"Find the line {HL('that mattered.')}", COL_HTML,
        "Bullets and a calm title can hide the one thing that matters.", time="10 min",
        n=N(more=["In February 2003 the Space Shuttle Columbia broke up on its way home. Foam had hit the wing at launch.", "Engineers saw this slide during the flight."])))
    s.append(rule("b3caib", "b3", "Block 2 · the lesson", f"The danger {HL('was hidden')} in a bullet.",
        "The Columbia accident board found that a manager reading the key slide would not see it described a life-threatening situation. The fact sat in a small bullet under a reassuring title.",
        n=N(do="Let the quote land. Ask: where could this happen in a bank?", expect="Risk reports, audit findings, credit committees.", silent="Name one: a risk buried in bullet 7 of a credit memo.")))
    s.append(picture("b3an", "b3", "Block 2 · the picture", f"A crowded shop window {HL('sells nothing.')}",
        "When everything is on show, the eye finds nothing. One product, well lit, sells.", "One point per slide, well lit.", V.SHOP,
        n=N(do="Ask: which shop windows do you remember?", expect="Simple ones with one item.", say="A slide is a shop window. Mayer's research says the same thing.")))
    s.append(cards3("b3mayer", "b3", "Block 2 · Mayer's rules", f"Three rules from {HL('multimedia research.')}",
        [("Coherence", "Cut what does not help", "Extra words, pictures and decoration lower what people learn.", "Cut the clutter"),
         ("Signaling", "Point to what matters", "Highlight the key word, number or bar so the eye goes there first.", "One color for the point"),
         ("Redundancy", "Do not read the slide", "Words on screen plus the same words spoken overload the listener.", "Say it, show a picture")],
        "Less on the slide. More in your voice.", src="Mayer (2024), Educational Psychology Review: 15 principles from 200+ experiments. A 2025 meta-analysis confirms them.",
        n=N(do="Give one bank example for each rule.", expect="People admit they read their slides.", silent="Ask: which rules did the Columbia slide break? (Coherence and signaling.)")))
    s.append(term("b3t1", "b3", "Block 2 · the idea", f"The title {HL('states the finding.')}", "Assertion-evidence",
        "The title is a <b>full sentence</b> that says what the slide proves. The body is the <b>evidence</b>: a chart, a picture, a number. Not bullets.",
        "“Q3 Deposits”…", f"…“{D.KEY_HEADLINE}”, with one chart below it.", "Topic titles name. Headline titles tell.",
        n=N(do="Read both titles. Ask which one a busy manager prefers.", expect="The headline: it saves them the work.", more=["Garner and Alley (2013) found students understood more from slides built this way. It is still the main direct test of headline slides, and later studies agree for complex ideas."], silent="Ask: what does the reader learn from “Q3 Deposits”?")))
    s.append(tslide("b3swap", "b3", "Block 2 · topic to headline", f"From a topic {HL('to a finding.')}", ["Topic title", "Headline title"],
        [["Staffing", "Jahra still has one teller post open"], ["Jabriya Branch", "Jabriya grew fastest after the August savings campaign"], ["Facilities", "Salmiya's new counters and self-service area are complete"]],
        "Pictures over bullets: people remember pictures better.",
        n=N(do="Read the left column, then the right. Ask what changed.", expect="The right column has a number and a verb.", silent="Ask someone to rewrite the agenda slide of their last deck.")))
    s.append(term("b3t2", "b3", "Block 2 · the evidence", f"A picture {HL('beats a bullet.')}", "Picture superiority",
        "People remember <b>pictures</b> better than the same idea in words, days later.",
        "Seven bullets about the branches…", "…one chart where the Salmiya drop stands out.", "Show the evidence. Say the words.",
        n=N(do="Ask: which slide from yesterday's meetings do you still see in your head?", expect="One with a picture or a big number.", silent="Show a slide with one big number.")))
    s.append(task("b3task", "b3", "t14"))
    s.append(timer_slide("b3vote", "b3", "Block 2 · gallery vote", f"Walk the room. {HL('Vote with your hands.')}",
        "Everyone's best slide is full screen on their laptop. Walk past each one. Then vote for the slide you understood fastest.", 5,
        n=N(do="After the walk, people raise a hand for the two slides they understood fastest. Read the winning headline aloud.", expect="The winner has the shortest headline and one picture.", say="The winner is the slide you understood fastest.")))
    # Block 3 · Story before slides
    s.append(story("b4story", "b4", "Block 3 · Story before slides", "Monday, 09:40",
        f"{D.ANALYST} has 30 findings and 10 minutes with {D.AREA_MGR_SHORT}. Last quarter he started with the method. <b>She stopped him on slide 4</b> and asked: “So what do you want from me?”",
        f"Lead with the answer. {HL('Then prove it.')}", "Build a storyline of headline titles before any slide.",
        n=N(do="Ask: who has been stopped on slide 4?", expect="Several hands.", silent="Tell your own story of being stopped.", time="10:10-11:15")))
    s.append(picture("b4duarte", "b4", "Block 3 · clip · Nancy Duarte", f"Move between {HL('what is and what could be.')}",
        "Great talks contrast today with a better future, again and again, then end with a call to act.", "Watch the shape, not the speaker.", V.DUARTE,
        n=N(do="Play about 3 minutes of Duarte's TED talk (timestamps in the facilitator kit).", fallback="If the clip fails, trace the line on this slide: it rises and falls, then ends high.", say="Watch the shape, not the speaker.", time="5 min")))
    s.append(picture("b4an", "b4", "Block 3 · the picture", f"A newspaper puts the news {HL('in the headline.')}",
        "You read the headline and know the story. The detail comes after, for those who want it.", "Your slide title is the headline.", V.NEWSPAPER,
        n=N(do="Point at the headline, then the columns. Ask: which part did you read first?", expect="The headline gives the result, not the method.", say="Your slide titles should read like headlines.")))
    s.append(term("b4t1", "b4", "Block 3 · the idea", f"Start with {HL('the answer.')}", "The Pyramid Principle",
        "Barbara Minto's rule: put the <b>main answer first</b>, then the few points that support it, then the detail.",
        "Like the newspaper headline…", "…slide 1 is <b>the answer</b>. The evidence follows.", "Answer first. Then prove it.",
        n=N(do="Draw a pyramid: one box on top, three below.", expect="People see that the method goes to the appendix.", silent="Ask: what is the answer in the Liwan report?")))
    s.append(tslide("b4scqa", "b4", "Block 3 · SCQA", f"Four steps {HL('to the answer.')}", ["Step", "What it does", "Liwan Bank"],
        [["<b>Situation</b>", "What everyone agrees on", "Five branches grew in Q3."], ["<b>Complication</b>", "What changed", f"Salmiya fell {D.SALMIYA_PCT}% after the refit."],
         ["<b>Question</b>", "What the reader now asks", "How do we win the deposits back?"], ["<b>Answer</b>", "Your recommendation", "A 90-day win-back campaign from 4 January."]],
        "Situation, Complication, Question, Answer.",
        n=N(do="Read each row. Ask the room to fill the Liwan column before you reveal it.", expect="They find the complication on page 2.", silent="Give the situation, ask for the complication.")))
    s.append(player("b4pp", "b4", "d15"))
    s.append(tslide("b4cmp", "b4", "Block 3 · two storylines", f"Topics, or {HL('a story?')}", ["Topic titles", "Headline titles"],
        [[a, b] for a, b in zip(D.AI_DRAFT_TITLES[1:], D.STORYLINE[:5])], "Read the right column alone: it tells the story.", cls="tight",
        n=N(do="Cover the right column, then reveal it.", expect="The right column can be presented with no slides.", silent="Read the right column aloud as one paragraph.")))
    s.append(task("b4task", "b4", "t15"))
    s.append(timer_slide("b4swap", "b4", "Block 3 · headline swap", f"Swap storylines. {HL('Retell the story.')}",
        "Give your titles to a partner. They retell your story from the titles alone. Where they get lost, fix the title.", 10,
        n=N(do="Pairs swap pages. Start the timer.", expect="Most people fix one or two titles.", silent="Model it: retell the Liwan storyline from its titles.")))
    s.append(listslide("b4deb", "b4", "Block 3 · debrief", f"What a strong storyline {HL('always has.')}",
        ["<b>Slide 1</b> states the main message.", "<b>Every title</b> is a full sentence with a finding.", "<b>Each evidence title</b> carries one number from the source.", "<b>The last title</b> is the ask: what, how much, by when."],
        "Story before slides.", n=N(do="Ask two people to read their best title.", expect="Titles with a number and a verb.", silent="Read a strong title from the Liwan storyline.", time="8 min")))
    # Block 4 · Tool face-off
    s.append(story("b5story", "b5", "Block 4 · Tool face-off", "Monday, 11:40",
        f"The Retail committee wants a 5-slide deck on <b>{D.DIGI['name']}</b>, a small digital branch. Three colleagues build it in three tools. <b>Who wins?</b>",
        f"No tool wins everything. {HL('Choose by the job.')}", "Choose between PowerPoint with Copilot, Gamma and Claude, and explain why.",
        n=N(do="Everyone uses all three tools on their own laptop: about 6 minutes each, PowerPoint first, then Gamma, then Claude.", expect="People ask which tool is best.", silent="Start the timer and say: PowerPoint first.", time="11:40-12:50")))
    s.append(tslide("b5three", "b5", "Block 4 · three tools", f"Three tools, {HL('three strengths.')}", CD.TOOL_TABLE[0], [[f"<b>{r[0]}</b>"] + r[1:] for r in CD.TOOL_TABLE[1:]],
        "Check every fact in every tool.", cls="tight",
        n=N(do="Read the Best at row only. Teams discover the weaknesses themselves.", more=["Copilot needs a license; Gamma's free plan adds a badge to exports; Claude for PowerPoint needs a paid plan.", "Everyone signs in to claude.ai now with the accounts they were given, ready for the third round."], silent="Ask who has used each tool.")))
    s.append(player("b5pp", "b5", "d16"))
    s.append(task("b5task", "b5", "t16"))
    s.append(timer_slide("b5demos", "b5", "Block 4 · show and tell", f"Three minutes each. {HL('Be honest.')}",
        "Show your deck. Then say one thing the tool did well and one thing you had to fix.", 10,
        n=N(do="Three volunteers, one per tool. Run the timer for each. Stop at 3 minutes.", expect="Copilot fits the template, Gamma looks best, Claude reads best.", say="The weaknesses are the useful part.")))
    s.append(tslide("b5score", "b5", "Block 4 · the scorecard", f"Score every tool {HL('on five things.')}", ["Criterion", "The question"],
        [["<b>Speed</b>", "How fast to a usable draft?"], ["<b>Quality</b>", "Are the titles findings, and are the facts right?"], ["<b>Brand control</b>", "Can it use the bank's template?"],
         ["<b>Editing</b>", "How easy to change one slide?"], ["<b>Data safety</b>", "Where does the material go?"]],
        "Vote 1 to 5 on each. Data safety can veto.", cls="tight",
        n=N(do="Vote by hands for each tool and criterion. Write the totals on the board.", expect="No tool wins all five.", silent="Start the vote with data safety.", time="10 min")))
    s.append(listslide("b5facts", "b5", "Block 4 · know before you choose", f"Four facts {HL('that decide the tool.')}",
        ["<b>Copilot in PowerPoint</b> needs a Microsoft 365 Copilot license. It can start from the bank's template and a Word file.", "<b>Gamma's free plan</b> adds a Made by Gamma badge to exports.",
         "<b>Gamma's PowerPoint export</b> has a blank slide master: some styling falls back.", "<b>Claude for PowerPoint</b> is an add-in for paid Claude plans only."],
        "Check the license and the policy before you choose.",
        n=N(do="Read each fact. Ask which one changes their choice at the bank.", expect="The license and the policy.", more=["Sources: Microsoft Support, Claude docs, Gamma Help Center (links on the cheat sheet)."], silent="Ask: who has a Copilot license today?")))
    s.append(timer_slide("b5own", "b5", "Block 4 · your own draft", f"Pick your tool. {HL('Start your deck.')}",
        "Open your storyline from Task 1.4. Choose the tool for your job and build the first slides.", 20,
        n=N(do="Walk the room. Ask each person why they chose their tool.", expect="Most pick Claude for titles and PowerPoint for the template.", fallback="Anyone with no storyline starts from liwan-storyline-sample.docx.")))
    # Block 5 · Build sprint
    s.append(rule("b6rule", "b6", "Block 5 · Build sprint", f"One chart, {HL('one message.')}",
        "Highlight the point in one strong color. Gray the rest. Say the finding in the title. For change over time, use a line.",
        n=N(do="Show the Salmiya bar in red next to five gray bars.", say="Cole Knaflic's rule from Storytelling with Data: if they need to search, the chart failed.", time="12:50-13:25")))
    s.append(picture("b6charts", "b6", "Block 5 · three charts", f"Same data. {HL('One clear chart.')}", "",
        "Highlight the point. Gray the rest.", V.CHARTS, wide=True,
        n=N(do="Ask which chart answers the question “which branch fell?”", expect="The highlighted bars.", silent="Cover the titles and ask again.")))
    s.append(player("b6pp", "b6", "d17"))
    s.append(listslide("b6list", "b6", "Block 5 · deck v1 checklist", f"Before you call it {HL('version 1.')}",
        ["<b>Slide 1</b> states the main message.", "<b>Every title</b> is a full sentence.", "<b>One data slide</b> with one point, highlighted.", "<b>No customer data</b>, and every number is in the source."],
        "Raise your hand for a 1-to-1 check.", n=N(do="Leave this on screen during the sprint start.", expect="People keep the list open in a second tab.", silent="Ask: which line will you fail first?")))
    s.append(task("b6task", "b6", "t17"))
    # Block 6 · Safe AI use in a bank
    s.append(story("b2story", "b2", "Block 6 · Safe AI use in a bank", "Monday, 13:25",
        f"{D.ANALYST} wants a slide on a customer complaint. He copies the memo, <b>with two customer names and an account number</b>, into a free AI account. Then he stops.",
        f"The slide might be good. {HL('The decision is wrong.')}", "Sort any material into green, amber or red before you use AI.",
        n=N(do="Ask: why did he stop?", expect="Customer data, a free outside account.", more=["You have used three tools today. Now decide what each one may see."], silent="Ask what the bank's policy says about customer data.", time="13:25-13:50")))
    s.append(picture("b2an", "b2", "Block 6 · the picture", f"The front counter and {HL('the back office.')}",
        "Some things you show any visitor. Some stay behind the door. Some never leave the vault.", "AI tools are visitors.", V.COUNTER,
        n=N(do="Ask: what do you show a visitor at the counter? What never leaves the vault?", expect="Brochures at the counter; customer files in the back.", say="AI tools are visitors. Decide what they may see.")))
    s.append(term("b2t1", "b2", "Block 6 · the idea", f"Sort the data {HL('before you paste.')}", "Data classification",
        "Every piece of material has a level: <b>public, internal or confidential</b>. The level decides which tool may see it.",
        "Like the counter, the office and the vault…", "…green, amber and red tell you <b>which tool, if any</b>.", "The bank's policy comes first.",
        n=N(do="Map counter, office and vault to green, amber and red.", expect="People connect red with customer data.", silent="Ask: where does a salary list belong?")))
    s.append(cards3("b2cards", "b2", "Block 6 · the safe-use card", f"Green, amber, red: {HL('sort before you type.')}",
        [(k, h.split(":")[0], h.split(": ", 1)[1][0].upper() + h.split(": ", 1)[1][1:], p, " · ".join(ex_)) for k, h, p, ex_ in CD.SAFE], "When you are not sure, treat it as red.",
        n=N(do="Read one example from each card.", expect="Questions about Copilot inside Microsoft 365: amber, if the bank approves it.", silent="Ask where a board paper marked confidential goes.")))
    s.append(sortslide("b2sort", "b2", "Demo 1.7 · the sort", f"Green, amber or red? {HL('Tap a card.')}", CD.SORT, CD.SORT_LABELS, did="d13",
        n=N(time="5 min")))
    s.append(task("b2task", "b2", "t13"))
    s.append(tslide("b2deb", "b2", "Task 1.7 · debrief", f"Seven items. {HL('All gone.')}", ["Item", "Replace with"],
        [[a, c] for a, _b, c in D.MEMO_ITEMS], "Remove the person. Keep the point.", cls="tight",
        n=N(do="Ask who found all seven.", expect="Most miss the mobile number or the salary.", silent="Point at the civil ID line.", time="2 min")))
    s.append(wrap("w1", "close", f"From raw report to {HL('deck v1.')}",
        [("Built", "Deck v1", "8 to 10 slides with headline titles and one data slide."), ("Found", "4 kinds of mistake", "Every AI line checked against the source."), ("The habit", "You are the editor", "AI is fast, not smart.")],
        "Tomorrow: you present this to a room that does not care yet.",
        n=N(do="Gallery walk: every deck open on its laptop. One raised hand for the strongest slide in the room.", say="Tomorrow the deck meets an audience.", time="13:50-14:00")))
    s.append(rule("w1hook", "close", "The hook for Day 2", f"Tomorrow, a room that {HL('does not care yet.')}",
        "Bring deck v1. You will test it, sharpen the opening and the close, and present it to everyone.",
        n=N(do="Let the line land. Ask everyone to save deck v1 in a place they can open tomorrow.", say="Caring is your job, not theirs.")))
    return s

# ------------------------------------------------------------------ Day 2 · Persuade, practice, showcase
def day2():
    # Day 2 rebuild (Aya, 2026-12-16): Day 1 ran late, so Gamma and Claude come first, then story, deck v1, audience, hooks, safety, rehearsal, showcase.
    opener = [
        listslide("c0login", "open", "Welcome · login check", f"Two accounts {HL('before we start.')}",
             ["<b>Gamma:</b> open gamma.app and create a free account with any email.", "<b>Claude:</b> open claude.ai and sign in with the CODED account you were given.",
              "<b>PowerPoint:</b> keep yesterday's work open. We compare with it later.", "<b>The site:</b> open today's lab page."],
             "Blocked? Sit with a neighbor and share a screen.",
             n=N(do="Walk the room while people sign in. Note who is blocked on which tool.", more=["Yesterday some personal laptops could not reach work accounts, and some work laptops could not be used on campus. Gamma and the CODED Claude accounts work on any laptop with a browser.", "Send Claude sign-in details privately, never on a slide."],
                 expect="A few people need help with the Claude sign-in.", fallback="Anyone still blocked at 08:15 pairs with a neighbor and works on the neighbor's screen.", time="08:00-08:15")),
        rule("c0rule", "open", "Welcome · Day 2", f"Yesterday: PowerPoint with Copilot. {HL('Today: two more tools.')}",
             "First Gamma and Claude. Then your storyline, your deck, a hard audience and the showcase.",
             n=N(do="Ask: what did Copilot do well yesterday, and what did you have to fix?", expect="It keeps the template. The text needed work.", say="Today you meet the two tools you have not used yet, then build your own deck.", time="1 min"))]
    s = opening(2, opener=opener)
    # Block 1 · Meet Gamma and Claude
    s.append(story("g1story", "g1", "Block 1 · Meet Gamma and Claude", "Tuesday, 08:15",
        f"{D.ANALYST} has the Q3 branch report and two new tools. <b>One makes slides fast. One writes and thinks.</b> Which one does he open first?",
        f"Two tools, {HL('two different jobs.')}", "See what Gamma and Claude do well, and what you must check.",
        n=N(do="Ask: who has used Gamma or Claude before?", expect="Very few hands.", silent="Say: in 45 minutes you will have used both.", time="08:15-09:00")))
    s.append(tslide("g1three", "g1", "Block 1 · three tools", f"Three tools, {HL('three strengths.')}", CD.TOOL_TABLE[0], [[f"<b>{r[0]}</b>"] + r[1:] for r in CD.TOOL_TABLE[1:]],
        "Check every fact in every tool.", cls="tight",
        n=N(do="Read the Best at row only. People find the weaknesses themselves in Task 2.1.", more=["Copilot needs a license; Gamma's free plan adds a badge to exports; Claude for PowerPoint needs a paid plan."], silent="Ask who used Copilot yesterday.")))
    s.append(timer_slide("g1race", "g1", "Demo 2.1 · the race", f"Gamma builds a deck. {HL('Time it.')}",
        "Gamma gets the vague ask and the report. Watch the clock. Then we check every line.", 2,
        n=N(do="Start Gamma on the trainer laptop. Start the timer at the same moment.", expect="A good-looking 6-card deck in about 90 seconds.", fallback="If Gamma is slow, open liwan-ai-first-draft.pptx.", say="About ninety seconds for the machine. Now: is it right?")))
    s.append(sortslide("g1hunt", "g1", "Demo 2.1 · the mistake hunt", f"Matches the report, {HL('or a mistake?')}", CD.DRAFT_LINES, CD.DRAFT_LABELS, did="e12",
        n=N(do="Read each line. The room calls out “match” or “mistake”, then tap.", time="5 min")))
    s.append(tslide("g1four", "g1", "Demo 2.1 · debrief", f"Four kinds of mistake in {HL('a polished deck.')}", ["Mistake", "The draft says", "Why it is wrong"],
        [[f"<b>{a}</b>", b, c] for a, b, c in D.AI_MISTAKES], "It looks finished. It is not checked.",
        n=N(do="Ask which mistake would hurt most in front of the area manager.", expect="The wrong main message.", silent="Point at the invented 92%: it is in no file.", time="3 min")))
    s.append(showcase("g1ws", "g1", CD.SHOWCASE, n=N(do="Now Claude. Press → for each step.",
            more=["Step 1: the same report in both windows.", "Steps 2 and 3: the vague ask and its titles. Read the red flags aloud.",
                  "Steps 4 to 7: Goal, Context, Source, Expectations, one per press. Say: no magic words, just what only you know.", "Step 8: the briefed storyline. Point at slide 1.",
                  "Step 9: the scorecard. Step 10: the lesson, full screen."],
            silent="ask before step 4: would you present this deck to the area manager?", say="Same tool, same report. Only the brief changed.", time="7 min")))
    s.append(task("g1task", "g1", "u16"))
    s.append(tslide("g1score", "g1", "Block 1 · the scorecard", f"Score Gamma and Claude {HL('against PowerPoint.')}", ["Criterion", "The question"],
        [["<b>Speed</b>", "How fast to a usable draft?"], ["<b>Quality</b>", "Are the titles findings, and are the facts right?"], ["<b>Brand control</b>", "Can it use the bank's template?"],
         ["<b>Editing</b>", "How easy to change one slide?"], ["<b>Data safety</b>", "Where does the material go?"]],
        "Vote 1 to 5 on each. Data safety can veto.", cls="tight",
        n=N(do="Vote by hands for each tool and criterion, PowerPoint with Copilot included. Write the totals on the board.", expect="No tool wins all five.", silent="Start the vote with data safety.", time="5 min")))
    # Block 2 · Story before slides
    s.append(story("g2story", "g2", "Block 2 · Story before slides", "Tuesday, 09:00",
        f"{D.ANALYST} has 30 findings and 10 minutes with {D.AREA_MGR_SHORT}. Last quarter he started with the method. <b>She stopped him on slide 4</b> and asked: “So what do you want from me?”",
        f"Lead with the answer. {HL('Then prove it.')}", "Build a storyline of headline titles before any slide.",
        n=N(do="Ask: who has been stopped on slide 4?", expect="Several hands.", silent="Tell your own story of being stopped.", time="09:00-09:45")))
    s.append(picture("g2an", "g2", "Block 2 · the picture", f"A newspaper puts the news {HL('in the headline.')}",
        "You read the headline and know the story. The detail comes after, for those who want it.", "Your slide title is the headline.", V.NEWSPAPER,
        n=N(do="Point at the headline, then the columns. Ask: which part did you read first?", expect="The headline gives the result, not the method.", say="Your slide titles should read like headlines.")))
    s.append(term("g2t1", "g2", "Block 2 · the idea", f"Start with {HL('the answer.')}", "The Pyramid Principle",
        "Barbara Minto's rule: put the <b>main answer first</b>, then the few points that support it, then the detail.",
        "Like the newspaper headline…", "…slide 1 is <b>the answer</b>. The evidence follows.", "Answer first. Then prove it.",
        n=N(do="Draw a pyramid: one box on top, three below.", expect="People see that the method goes to the appendix.", silent="Ask: what is the answer in the Liwan report?")))
    s.append(tslide("g2scqa", "g2", "Block 2 · SCQA", f"Four steps {HL('to the answer.')}", ["Step", "What it does", "Liwan Bank"],
        [["<b>Situation</b>", "What everyone agrees on", "Five branches grew in Q3."], ["<b>Complication</b>", "What changed", f"Salmiya fell {D.SALMIYA_PCT}% after the refit."],
         ["<b>Question</b>", "What the reader now asks", "How do we win the deposits back?"], ["<b>Answer</b>", "Your recommendation", "A 90-day win-back campaign from 4 January."]],
        "Situation, Complication, Question, Answer.",
        n=N(do="Read each row. Ask the room to fill the Liwan column before you reveal it.", expect="They find the complication on page 2.", silent="Give the situation, ask for the complication.")))
    s.append(player("g2pp", "g2", "e15"))
    s.append(task("g2task", "g2", "u15"))
    s.append(listslide("g2deb", "g2", "Block 2 · debrief", f"What a strong storyline {HL('always has.')}",
        ["<b>Slide 1</b> states the main message.", "<b>Every title</b> is a full sentence with a finding.", "<b>Each evidence title</b> carries one number from the source.", "<b>The last title</b> is the ask: what, how much, by when."],
        "Story before slides.", n=N(do="Ask two people to read their best title.", expect="Titles with a number and a verb.", silent="Read a strong title from the Liwan storyline.", time="3 min")))
    # Block 3 · Your final project (Aya, 2026-12-17): a famous banking story, the right chart
    s.append(rule("g3rule", "g3", "Block 3 · Your final project", f"A real bank. {HL('A real lesson.')}",
        f"Pick one of {ST.N} famous banking stories from around the world. Build a short talk: the lesson first, one chart, and what a bank should do today.",
        n=N(do="Say: these are real, public stories, so every number must be checked in two sources. AI mixes up dates and amounts.", more=["28 people, 16 stories: two people may share a story. At the showcase, pick one presenter per story."], say="A real story makes a lesson stick. Your job is to find the lesson for a bank today.", time="10:00-10:35")))
    for part, lo, hi in (("1 to 8", 0, 8), ("9 to 16", 8, 16)):
        s.append(tslide(f"g3st{lo}", "g3", f"Block 3 · the stories, {part}", f"Pick a story. {HL('Find the lesson.')}" if lo == 0 else f"More stories. {HL('Same method.')}", ["#", "Story", "The question to answer"],
            [[str(k + 1), f"<b>{t}</b> · {w}", q] for k, (t, w, _x, q, _k) in list(enumerate(ST.STORIES))[lo:hi]], "Lesson first. Then prove it.", cls="tight",
            n=N(do="Read the titles fast. Ask people to call out their pick. Write the names next to the stories on the board.", expect="The crisis stories go first. Push a few people to the innovation stories.", silent="Assign stories by table if nobody picks.")))
    s.append(picture("g3types", "g3", "Block 3 · which chart?", f"Pick the chart {HL('for the job.')}", "",
        "The point decides the chart. Highlight the point. Gray the rest.", V.CHART_TYPES, wide=True,
        n=N(do="Walk through the eight tiles. For each, give one bank example.", more=["Bar: deposits by branch. Line: deposits month by month. Pie: share of three products, never ten. Stacked bar: the deposit mix in each branch. Scatter: branch size against new accounts. Waterfall: how profit moved from last year to this year. Big number: 12%. Table: the exact rates."],
            expect="People default to pie charts. Ask: is it parts of one total, with 4 parts or fewer?", silent="Ask: which chart for SVB's deposits leaving in one day? (A line or one big number.)", time="4 min")))
    s.append(picture("g3charts", "g3", "Block 3 · three charts", f"Same data. {HL('One clear chart.')}", "",
        "Highlight the point. Gray the rest.", V.CHARTS, wide=True,
        n=N(do="Ask which chart answers the question “which branch fell?”", expect="The highlighted bars.", silent="Cover the titles and ask again.")))
    s.append(player("g3pp", "g3", "e17", n=N(fallback="If you run late, skip this playback and go straight to the task.")))
    s.append(task("g3task", "g3", "u17"))
    # Block 4 · Know your audience
    s.append(story("c1story", "c1", "Block 4 · Know your audience", "Tuesday, 10:35",
        f"{D.ANALYST} presents the same deck to the board, then to his own team. <b>The board asks about risk. The team asks who does what.</b> The deck answered neither.",
        f"One deck, {HL('two rooms.')}", "Shape a deck for its audience and test it with hard questions.",
        n=N(do="Ask: who presents the same deck to different groups?", expect="Most people.", silent="Ask what a board asks that a team does not.", time="10:35-11:00")))
    s.append(picture("c1an", "c1", "Block 4 · the picture", f"A tailor, {HL('not a shop rack.')}",
        "The same cloth, cut to fit each person. The same facts, cut to fit each room.", "Measure the room before you cut the deck.", V.TAILOR,
        n=N(do="Ask: what does a tailor ask before cutting?", expect="Measurements, the occasion.", say="Ask the same of your audience: who are they, and what must they decide?")))
    s.append(cards3("c1map", "c1", "Block 4 · the audience map", f"Four rooms, {HL('four questions.')}",
        [("Board", "Is it safe and worth it?", "Risk, return, one decision.", "3 slides"), ("Senior management", "What do you need from me?", "The answer, the cost, the date.", "5 slides"),
         ("Client", "What is in it for me?", "Benefit, price, next step.", "No internal data"), ("Team", "Who does what?", "Owners, dates, how.", "Detail is fine")],
        "The detail and the ask change. The message stays.",
        n=N(do="Ask each table to pick one room and say what it needs.", expect="Boards want risk; teams want owners.", silent="Start with the board.", time="3 min")))
    s.append(player("c1pp", "c1", "d21"))
    s.append(task("c1task", "c1", "t21"))
    # Block 5 · Openings and closes
    s.append(story("c2story", "c2", "Block 5 · Openings and closes", "Tuesday, 11:00",
        "A second meeting starts. The presenter says: <b>“Good morning, today I will present our Q3 results.”</b> Three people open their email.",
        f"The first 20 seconds {HL('decide if they listen.')}", "Open with a hook and close with one clear ask.",
        n=N(do="Ask: what do you do when a talk starts like that?", expect="Check the phone.", silent="Admit you do it too.", time="11:00-11:20")))
    s.append(picture("c2curve", "c2", "Block 5 · the picture", f"The middle {HL('fades.')}",
        "People remember the first and the last things best. Memory drops in the middle.", "Put your hook first and your ask last.", V.UCURVE,
        n=N(do="Trace the curve with your hand. Ask: where does your usual summary slide sit?", more=["This is the primacy and recency effect."], expect="At the end, where the ask should be.", silent="Point at the right end of the curve: that is where the ask goes.")))
    s.append(player("c2pp", "c2", "d22"))
    s.append(task("c2task", "c2", "t22"))
    s.append(rule("c2close", "c2", "Block 5 · the close", f"End with {HL('an action and a date.')}",
        D.CLOSE_ASK, n=N(do="Ask three people to read their new last slide.", expect="Some still end with Thank you. Push for a date.", silent="Read the Liwan close twice: once fast, once slow.")))
    # Block 6 · Safe AI use in a bank
    s.append(story("g6story", "g6", "Block 6 · Safe AI use in a bank", "Tuesday, 11:20",
        f"{D.ANALYST} wants a slide on a customer complaint. He copies the memo, <b>with two customer names and an account number</b>, into a free AI account. Then he stops.",
        f"The slide might be good. {HL('The decision is wrong.')}", "Sort any material into green, amber or red before you use AI.",
        n=N(do="Ask: why did he stop?", expect="Customer data, a free outside account.", more=["You have now used all three tools. Decide what each one may see."], silent="Ask what the bank's policy says about customer data.", time="11:20-11:40")))
    s.append(picture("g6an", "g6", "Block 6 · the picture", f"The front counter and {HL('the back office.')}",
        "Some things you show any visitor. Some stay behind the door. Some never leave the vault.", "AI tools are visitors.", V.COUNTER,
        n=N(do="Ask: what does a visitor see at the counter? Map counter, office and vault to green, amber and red.", expect="People connect red with customer data.", say="Every AI tool is a visitor. Decide which room it may enter.")))
    s.append(cards3("g6cards", "g6", "Block 6 · the safe-use card", f"Green, amber, red: {HL('sort before you type.')}",
        [(k, h.split(":")[0], h.split(": ", 1)[1][0].upper() + h.split(": ", 1)[1][1:], p, " · ".join(ex_)) for k, h, p, ex_ in CD.SAFE], "When you are not sure, treat it as red.",
        n=N(do="Read one example from each card.", expect="Questions about Copilot inside Microsoft 365: amber, if the bank approves it.", silent="Ask where a board paper marked confidential goes.")))
    s.append(sortslide("g6sort", "g6", "Demo 2.6 · the sort", f"Green, amber or red? {HL('Tap a card.')}", CD.SORT, CD.SORT_LABELS, did="e13",
        n=N(time="4 min")))
    s.append(task("g6task", "g6", "u13"))
    s.append(tslide("g6deb", "g6", "Task 2.6 · debrief", f"Seven items. {HL('All gone.')}", ["Item", "Replace with"],
        [[a, c] for a, _b, c in D.MEMO_ITEMS], "Remove the person. Keep the point.", cls="tight",
        n=N(do="Ask who found all seven. Then announce the Dhuhr break: load your deck on the presenting laptop before 12:00.", expect="Most miss the mobile number or the salary.", silent="Point at the civil ID line.", time="2 min")))
    # Pair rehearsal and the final showcase
    s.append(cards3("c5voice", "c5", "Pair rehearsal · your voice", f"Three tools {HL('you always carry.')}",
        [("Pace", "Slow down", "Nerves make you fast. Slow is confident.", "Julian Treasure"), ("Pause", "Stop before the number", "Silence makes the next line land.", "Two seconds"),
         ("Pitch", "Go down at the end", "A falling end sounds sure. A rising end sounds like a question.", "Say your ask")],
        "Your voice is part of the slide.", n=N(do="Say the Salmiya line fast, then slow with a pause. Ask which works.", expect="The slow one.", silent="Do it twice yourself.", time="12:00-12:10")))
    s.append(timer_slide("c5reh", "c5", "Pair rehearsal", f"Two minutes each. {HL('One piece of feedback.')}",
        "Present your opening, one slide and your close to a partner. They give one thing that worked or one thing to change. Then swap.", 10,
        n=N(do="Pairs stand up and rehearse their story. Call the swap at 5 minutes.", expect="People cut text and slow down after one run.", say="Stand up. It changes your voice.")))
    s.append(rule("c5rule", "c5", "Final showcase · 12:10", f"Your deck. {HL('Your room.')}",
        "One presenter per story, picked by the trainer. Two and a half minutes each. Open with the lesson. Close with what a bank should do.",
        n=N(do="Pick one presenter per story. The first three stand by the screen.", say="This is what the two days were for.", time="12:10-13:25")))
    s.append(tslide("c5rules", "c5", "Final showcase · how it runs", f"Sixteen stories. {HL('One presenter each.')}", ["Step", "Time"],
        [["Talk", "2.5 minutes on the screen timer. The timekeeper calls 30 seconds left"], ["Feedback", "1 minute: one thing that worked, one question"], ["Next presenter", "Ready at the side. Everyone else is ready in case they are picked"], ["Votes", "Raised hands at the end, three categories"]],
        "Stop at 2:30. Respect the next speaker.", cls="tight",
        n=N(do="Name the timekeeper. Show the timer slide.", expect="Nervous laughter.", silent="Go first as a model if nobody volunteers.")))
    s.append(listslide("c5ready", "c5", "Final showcase · before you stand up", f"Four checks {HL('in your seat.')}",
        ["<b>Your hook:</b> the first line, without notes.", "<b>Your ask:</b> the action, the amount, the date.", "<b>Your slides:</b> open and on slide 1.", "<b>Your breath:</b> slow down for the first sentence."],
        "Then stand up and make them act.", n=N(do="Give everyone 1 minute to run the four checks.", expect="Calm faces.", silent="Run the checks with the first presenter.")))
    s.append(timer_slide("c5talk", "c5", "Final showcase · the talk timer", f"Two and a half minutes. {HL('Make them act.')}",
        "Press R to reset the timer for each presenter. Stop at 2:30.", 3,
        n=N(do="Reset with R for each presenter. Call time at 2:30, when the timer shows 0:30 left.", more=["Sixteen talks: about 56 minutes, so there is time for questions."], fallback="If a deck will not open, the presenter talks from the storyline.")))
    s.append(cards3("c5vote", "c5", "Final showcase · the peer vote", f"Three awards. {HL('Your votes decide.')}",
        [("Clearest story", "The titles told the story", "You could retell it from memory.", "One vote"), ("Best visual", "One chart, one message", "You saw the point in seconds.", "One vote"),
         ("Strongest close", "The ask was clear", "You knew what to do, and by when.", "One vote")],
        "Vote for the talk, not the friend.", n=N(do="Read out the shortlist for each award. People raise one hand per award. Count before the post-MAP.", expect="Clear winners in at least two categories.")))
    # Post-MAP, survey and close
    s.append(mapslide("c6map", "c6", "after", n=N(time="13:25-13:50")))
    s.append(listslide("c6flow", "c6", "Close · your workflow", f"My AI deck workflow {HL('in 5 steps.')}",
        [f"<b>{a.split(' · ')[1]}:</b> {b}" for a, b, _c in C.WORKFLOW], "AI drafts the deck. You own the message.",
        n=N(do="Read each step. Ask everyone to pick the one they will use first.", expect="Storyline and Check.", silent="Pick yours aloud.", time="13:50-14:00")))
    s.append(rule("c6awards", "c6", "Close · the awards", f"Clearest story, best visual, {HL('strongest close.')}",
        "Three winners from your votes. Every person in this room built a story.",
        n=N(do="Announce the three winners. Applause for everyone who built a story.", say="Every one of you built a case. Some of you made it in front of the room.")))
    s.append(cards3("c6take", "c6", "Close · what you take home", f"Three pages {HL('to keep.')}",
        [("Cheat sheet", "The workflow and the rules", "Five steps, seven rules, five prompts, three tools.", "Bookmark it"), ("Safe-use card", "Green, amber, red", "What may go into which tool.", "Keep it near your screen"),
         ("Take-home guide", "First week, first month", "And the books and TED talks.", "Start this week")],
        "All three are on the workshop site.", n=N(do="Show each page on the site.", expect="People photograph the QR code.", silent="Open the guide's reading list.")))
    s.append(wrap("w2", "close", f"From a deck {HL('to a decision.')}",
        [("Built", "Your deck", "With Gamma, Claude and PowerPoint, checked against the source."), ("Practiced", "Hook and ask", "Tested by a CFO, a partner and a room."), ("The habit", "You own the message", "AI drafts, you decide.")],
        "This closes the Digital and Data Enablement Academy. Thank you.",
        n=N(do="Thank the group. Point to the cheat sheet and the take-home guide.", say="Use the workflow on one real deck this week.")))
    return s

TOPICS = {1: {"open": "Opening", "b1": "Block 1 · AI basics and the 15-minute deck", "b2": "Block 6 · Safe AI use in a bank", "b3": "Block 2 · What science says makes a good slide",
              "b4": "Block 3 · Story before slides", "b5": "Block 4 · Tool face-off", "b6": "Block 5 · Build sprint", "close": "Close"},
          2: {"open": "Opening", "g1": "Block 1 · Meet Gamma and Claude", "g2": "Block 2 · Story before slides", "g3": "Block 3 · Your final project",
              "c1": "Block 4 · Know your audience", "c2": "Block 5 · Openings and closes", "g6": "Block 6 · Safe AI use in a bank",
              "c5": "Pair rehearsal and final showcase", "c6": "Post-MAP, survey and close", "close": "Close"}}
DAYFN = {1: day1, 2: day2}
