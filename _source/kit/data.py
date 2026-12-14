# -*- coding: utf-8 -*-
"""Every number and name of the fictional Liwan Bank. Slides, files, prompts, answer keys and MAP read them from here.
Liwan Bank is a made-up Kuwaiti retail bank for training only. It is not Burgan Bank and not any real bank."""

BANK = "Liwan Bank"
FICTION = "Fictional training data. Liwan Bank is not a real bank. Made by CODED for training."
def kwd(x, d=1): return f"KWD {x:,.{d}f}"

# ------------------------------------------------------------------ people (all fictional)
AREA_MGR = "Noura Al-Rashidi"          # area manager who needs the Monday deck
AREA_MGR_SHORT = "Noura"
ANALYST = "Bader"                      # branch performance analyst (the story's presenter)
CFO = "Khaled Al-Mutairi"              # chief financial officer (the skeptic on Day 2)
COMPLIANCE = "Dana"                    # head of Compliance

# ------------------------------------------------------------------ the Q3 2026 branch report (Task 1.1, Demo 1.2, Task 1.4)
BRANCHES = ["Salmiya", "Hawalli", "Sharq", "Jabriya", "Jahra", "Fahaheel"]
# deposits in KWD million, Q2 and Q3 2026 (end of quarter)
DEP_Q2 = {"Salmiya": 33.5, "Hawalli": 28.0, "Sharq": 41.2, "Jabriya": 22.5, "Jahra": 19.8, "Fahaheel": 24.6}
DEP_Q3 = {"Salmiya": 29.5, "Hawalli": 28.8, "Sharq": 42.9, "Jabriya": 23.9, "Jahra": 20.8, "Fahaheel": 25.1}
def pct(b): return round((DEP_Q3[b] - DEP_Q2[b]) / DEP_Q2[b] * 100)
NEW_ACC_Q3 = {"Salmiya": 310, "Hawalli": 540, "Sharq": 620, "Jabriya": 470, "Jahra": 390, "Fahaheel": 420}
WAIT_Q3 = {"Salmiya": 14, "Hawalli": 9, "Sharq": 8, "Jabriya": 7, "Jahra": 11, "Fahaheel": 10}   # average minutes
SALMIYA_LOSS = round(DEP_Q2["Salmiya"] - DEP_Q3["Salmiya"], 1)        # 4.0
SALMIYA_PCT = -pct("Salmiya")                                          # 12
REFIT_WEEKS = 6
REFIT = "the branch was closed for a 6-week refit from 5 July to 16 August"
TOTAL_Q2 = round(sum(DEP_Q2.values()), 1)
TOTAL_Q3 = round(sum(DEP_Q3.values()), 1)
KEY_MESSAGE = f"Salmiya deposits fell {SALMIYA_PCT}% after the refit while every other branch grew"
KEY_HEADLINE = f"Salmiya deposits fell {SALMIYA_PCT}% after the refit"
ASK = "Approve a 90-day win-back campaign for Salmiya customers, starting 4 January 2027"
WINBACK_COST = 45_000           # KWD
WINBACK_TARGET = 2.5            # KWD million of deposits back by end of Q1 2027

# ------------------------------------------------------------------ the AI's first draft (Demo 1.2) and its 4 planted mistakes
AI_DRAFT_TITLES = ["Q3 Branch Performance", "Overview", "Deposits", "New Accounts", "Customer Experience", "Next Steps"]
AI_MISTAKES = [
    ("Invented number", "“Customer satisfaction rose to 92%”", "The report has no satisfaction score. The AI made it up."),
    ("Wrong main message", "“All six branches grew in Q3”", f"Salmiya fell {SALMIYA_PCT}% ({kwd(SALMIYA_LOSS)} million). That is the main message."),
    ("Topic titles", "“Overview”, “Deposits”, “New Accounts”", "Each title names a topic. None says what the reader should learn."),
    ("A chart with no point", "A pie chart of new accounts by branch", "Six slices of similar size. It does not show the Salmiya drop."),
]

# ------------------------------------------------------------------ the memo to anonymize (Task 1.7): 7 items, all fictional
MEMO_ITEMS = [
    ("Customer name", "Mr. Faisal Al-Enezi", "[Customer A]"),
    ("Customer name", "Mrs. Hessa Al-Kandari", "[Customer B]"),
    ("Account number", "0412-338871-001", "[account]"),
    ("Account number", "0412-559204-002", "[account]"),
    ("Civil ID", "289041501234", "[removed]"),
    ("Mobile number", "+965 9988 7766", "[removed]"),
    ("Salary", "KWD 2,350 a month", "[salary band]"),
]

# ------------------------------------------------------------------ the bad slides (Task 1.3)
BAD_SLIDES = [
    ("Wall of bullets", "Digital Banking Update", ["Mobile app downloads increased in Q3 compared with Q2 across all regions",
        "Online account opening was launched in August with a phased rollout", "Customer feedback has been mostly positive with some issues",
        "The IT team resolved 14 incidents during the quarter", "Training for branch staff on digital tools is ongoing",
        "Next quarter we plan to add new features to the app", "Marketing campaigns supported digital adoption"],
     "Online account opening launched in August and app downloads grew"),
    ("Cluttered chart", "Branch Wait Times", ["A bar chart with 17 bars in six colors, a legend, gridlines and data labels on every bar"],
     "Salmiya customers wait twice as long as Jabriya"),
    ("Topic title", "Q3 Results", ["Deposits: KWD 171.0 million", "New accounts: 2,750", "Average wait: 9.8 min"],
     f"Q3 deposits grew to {kwd(TOTAL_Q3)} million, but Salmiya fell"),
]

# ------------------------------------------------------------------ the digital branch brief (Task 1.5, the tool face-off)
DIGI = {"name": "Liwan Express", "where": "Salmiya, next to the refitted branch", "open": "Q1 2027",
        "cost": 180_000, "accounts_6m": 1_200, "wait_target": 4, "staff": 3, "payback_months": 30,
        "risks": ["Older customers may still prefer a teller", "Self-service machines need daily cash checks", "Data privacy signs and consent screens are required"]}

# ------------------------------------------------------------------ the KPI file (Task 1.6): Jan to Nov 2026, deposits in KWD million
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov"]
KPI_DEP = {
    "Salmiya": [32.4, 32.6, 32.9, 33.1, 33.3, 33.5, 31.6, 29.8, 29.5, 29.7, 30.0],
    "Hawalli": [27.2, 27.3, 27.5, 27.6, 27.8, 28.0, 28.2, 28.5, 28.8, 28.9, 29.1],
    "Sharq":   [39.8, 40.0, 40.3, 40.6, 40.9, 41.2, 41.7, 42.3, 42.9, 43.1, 43.4],
    "Jabriya": [21.6, 21.8, 21.9, 22.1, 22.3, 22.5, 23.0, 23.4, 23.9, 24.0, 24.2],
    "Jahra":   [19.0, 19.1, 19.3, 19.5, 19.6, 19.8, 20.1, 20.5, 20.8, 20.9, 21.0],
    "Fahaheel":[24.0, 24.1, 24.2, 24.4, 24.5, 24.6, 24.8, 24.9, 25.1, 25.2, 25.3],
}
assert all(KPI_DEP[b][5] == DEP_Q2[b] and KPI_DEP[b][8] == DEP_Q3[b] for b in BRANCHES)
def _acc(b):
    base = [round(NEW_ACC_Q3[b] / 3) + (i % 3) * 4 - 4 for i in range(11)]
    if b == "Salmiya": base[6], base[7] = 25, 90          # closed 5 July to 16 August
    base[8] = NEW_ACC_Q3[b] - base[6] - base[7]           # Jul to Sep add up to the report
    return base
KPI_ACC = {b: _acc(b) for b in BRANCHES}
assert all(sum(KPI_ACC[b][6:9]) == NEW_ACC_Q3[b] for b in BRANCHES)

# ------------------------------------------------------------------ the model storyline (catch-up, Task 1.4 answer)
STORYLINE = [
    f"Salmiya deposits fell {SALMIYA_PCT}% in Q3 while the other five branches grew",
    f"The {REFIT_WEEKS}-week refit closed the branch from 5 July to 16 August",
    f"{kwd(SALMIYA_LOSS)} million left: customers were sent to Sharq and Hawalli, some went to two other banks",
    "Wait times at Salmiya are now 14 minutes, the longest in the network",
    "The refitted branch is ready: new counters, two more tellers from January",
    f"A 90-day win-back campaign aims to bring back {kwd(WINBACK_TARGET)} million",
    f"The campaign costs {kwd(WINBACK_COST, 0)}, under 2% of the deposits it targets",
    "We ask for approval today to start on 4 January 2027",
]

# ------------------------------------------------------------------ the wallet memo (Task 2.4, cold brief, unseen until Day 2)
WALLET = {"name": "Liwan Pay", "launch": "1 March 2027", "users_y1": 25_000, "fee": 0, "cashback": "1% up to KWD 5 a month",
          "budget": 350_000, "break_even": "month 20", "pilot": "400 staff from 1 February 2027",
          "risks": ["Fraud controls must pass internal audit before launch", "The regulator's approval is still pending (fictional)", "Two competitors launched wallets in 2026"],
          "survey": "In a survey of 1,100 Liwan customers, 64% under 35 said they would use a wallet each week"}

# ------------------------------------------------------------------ Day 2: CFO questions (Demo 2.1) and hooks (Demo 2.2)
CFO_QUESTIONS = [
    "How do you know the deposits went to other banks, and not to other Liwan branches?",
    f"Why {kwd(WINBACK_COST, 0)}? What does each dinar buy?",
    f"What happens if we win back only half of the {kwd(WINBACK_TARGET)} million?",
    "Why 90 days? Why not wait until the new tellers start?",
    "Who owns the result, and how will we measure it each month?",
]
HOOKS = [
    ("A number", f"“Salmiya lost {kwd(SALMIYA_LOSS)} million in deposits in one quarter.”"),
    ("A question", "“What would you do if one of your largest branches lost one dinar in eight in one quarter?”"),
    ("A customer story", "“For six weeks this summer, our Salmiya customers were sent to Sharq. Some moved their salary to another bank.”"),
]
CLOSE_ASK = f"Approve the {kwd(WINBACK_COST, 0)} win-back campaign today, so it starts on 4 January 2027."
