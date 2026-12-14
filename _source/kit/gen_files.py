# -*- coding: utf-8 -*-
"""The 10 fictional sample files for AI-Powered Presentations for Professionals (Liwan Bank).
    python3 gen_files.py OUTDIR        (the kit keeps them in ../files; the site copies them unchanged)
Names never change once built: participants download them."""
import sys, os, datetime as dt
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.chart import LineChart, Reference
from docx import Document
from docx.shared import Pt
from pptx import Presentation
from pptx.util import Inches, Pt as PPt
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_LEGEND_POSITION
from pptx.dml.color import RGBColor
import data as D
from content_demos import (FILE_REPORT, FILE_DRAFT, FILE_MEMO, FILE_BAD, FILE_BRIEF, FILE_KPI, FILE_STORY, FILE_DECK, FILE_CARD, FILE_WALLET)

OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "files")
os.makedirs(OUT, exist_ok=True)
FIXED = dt.datetime(2026, 12, 6, 9, 0, 0)
NAVY = RGBColor(0x14, 0x24, 0x3F)

def doc(name, title, blocks):
    d = Document()
    st = d.styles["Normal"]; st.font.name = "Calibri"; st.font.size = Pt(11)
    d.add_heading(title, 1)
    for kind, val in blocks:
        if kind == "p": d.add_paragraph(val)
        elif kind == "b": d.add_paragraph(val, style="List Bullet")
        elif kind == "n": d.add_paragraph(val, style="List Number")
        elif kind == "h": d.add_heading(val, 2)
        elif kind == "t":
            t = d.add_table(rows=len(val), cols=len(val[0])); t.style = "Light Grid Accent 1"
            for r, row in enumerate(val):
                for c, v in enumerate(row): t.cell(r, c).text = str(v)
        elif kind == "br": d.add_page_break()
    d.add_paragraph(D.FICTION).runs[0].italic = True
    cp = d.core_properties; cp.author = "CODED"; cp.title = title; cp.created = FIXED; cp.modified = FIXED; cp.last_modified_by = "CODED"
    d.save(os.path.join(OUT, name))

def deck():
    p = Presentation(); p.slide_width = Inches(13.333); p.slide_height = Inches(7.5)
    cp = p.core_properties; cp.author = "CODED"; cp.created = FIXED; cp.modified = FIXED; cp.last_modified_by = "CODED"
    return p
def title_body(p, title, bullets, size=20):
    s = p.slides.add_slide(p.slide_layouts[1]); s.shapes.title.text = title
    tf = s.placeholders[1].text_frame; tf.text = bullets[0] if bullets else ""
    for b in bullets[1:]: tf.add_paragraph().text = b
    for para in tf.paragraphs:
        for r in para.runs: r.font.size = PPt(size)
    return s
def footer(s, text=D.FICTION):
    tb = s.shapes.add_textbox(Inches(0.4), Inches(7.0), Inches(12.5), Inches(0.4)); tb.text_frame.text = text
    tb.text_frame.paragraphs[0].runs[0].font.size = PPt(10); tb.text_frame.paragraphs[0].runs[0].font.italic = True
def save(p, name): p.save(os.path.join(OUT, name))

kw = D.kwd
rows = [["Branch", "Deposits Q2 (KWD m)", "Deposits Q3 (KWD m)", "Change", "New accounts Q3", "Average wait Q3 (min)"]]
for b in D.BRANCHES:
    rows.append([b, f"{D.DEP_Q2[b]:.1f}", f"{D.DEP_Q3[b]:.1f}", f"{D.pct(b):+d}%", str(D.NEW_ACC_Q3[b]), str(D.WAIT_Q3[b])])
rows.append(["Total", f"{D.TOTAL_Q2:.1f}", f"{D.TOTAL_Q3:.1f}", f"{round((D.TOTAL_Q3 - D.TOTAL_Q2) / D.TOTAL_Q2 * 100, 1):+.1f}%", str(sum(D.NEW_ACC_Q3.values())), f"{sum(D.WAIT_Q3.values()) / 6:.1f}"])

# ------------------------------------------------------------------ 1 · the raw branch report (Task 1.1, Demo 1.2, Task 1.4)
doc(FILE_REPORT, f"{D.BANK}: Branch Performance Report, Q3 2026 (July to September)", [
    ("p", "Prepared by Branch Performance, Retail Banking. Internal draft for the area manager. Figures at the end of each quarter."),
    ("h", "1. Purpose"),
    ("p", "This report gives the Q3 2026 results for the six branches in the Central and South areas. It covers deposits, new accounts and customer wait times, and compares them with Q2 2026."),
    ("h", "2. Network results"),
    ("p", f"Total deposits in the six branches were {kw(D.TOTAL_Q3)} million at the end of September, up from {kw(D.TOTAL_Q2)} million at the end of June. "
          f"The branches opened {sum(D.NEW_ACC_Q3.values()):,} new accounts in the quarter. The average wait time across the network was {sum(D.WAIT_Q3.values()) / 6:.1f} minutes."),
    ("t", rows),
    ("h", "3. Notes by branch"),
    ("p", "Sharq remains the largest branch and grew 4%, helped by new corporate payroll accounts. Jabriya grew 6%, the fastest in the network, after the August savings campaign. "
          "Jahra grew 5%. Hawalli and Fahaheel grew 3% and 2%."),
    ("p", "Wait times improved in four branches. Jahra still has one teller post open. New account numbers were close to plan in every branch except one."),
    ("br", None),
    ("h", "4. Other items"),
    ("p", f"Salmiya: {D.REFIT}. Customers were sent to Sharq and Hawalli during the closure. Deposits at Salmiya were {kw(D.DEP_Q3['Salmiya'])} million at the end of September, "
          f"compared with {kw(D.DEP_Q2['Salmiya'])} million at the end of June, a fall of {kw(D.SALMIYA_LOSS)} million ({D.SALMIYA_PCT}%). "
          "Exit interviews suggest some customers moved their salary accounts to two other banks near Salmiya. New accounts at Salmiya were 310, the lowest in the network. "
          "The average wait at Salmiya after reopening was 14 minutes, the longest in the network, because two tellers are still in training."),
    ("p", "Facilities: the new counters and the self-service area at Salmiya are complete. Two more tellers join in January 2027."),
    ("p", "Marketing has proposed a 90-day win-back campaign for former Salmiya customers. The estimated cost is KWD 45,000. "
          f"The target is to bring back {kw(D.WINBACK_TARGET)} million of deposits by the end of March 2027. If approved, it can start on 4 January 2027. It has not been discussed with the area manager yet."),
    ("h", "5. Next steps"),
    ("b", "Branch managers to send Q4 targets by 15 December."),
    ("b", "Branch Performance to update the monthly KPI file."),
])

# ------------------------------------------------------------------ 2 · the AI's 90-second first draft with 4 planted mistakes (Demo 1.2)
p = deck()
s = p.slides.add_slide(p.slide_layouts[0]); s.shapes.title.text = D.AI_DRAFT_TITLES[0]; s.placeholders[1].text = f"{D.BANK} · Retail Banking · AI first draft"; footer(s, "AI first draft. Check it before you use it. " + D.FICTION)
footer(title_body(p, "Overview", ["All six branches grew in Q3", f"Total deposits reached {kw(D.TOTAL_Q3)} million", "Customer satisfaction rose to 92%", f"{sum(D.NEW_ACC_Q3.values()):,} new accounts opened in the quarter"]))
footer(title_body(p, "Deposits", [f"{b}: {kw(D.DEP_Q3[b])} million" for b in D.BRANCHES]))
s = p.slides.add_slide(p.slide_layouts[5]); s.shapes.title.text = "New Accounts"
cd = CategoryChartData(); cd.categories = D.BRANCHES; cd.add_series("New accounts Q3", [D.NEW_ACC_Q3[b] for b in D.BRANCHES])
ch = s.shapes.add_chart(XL_CHART_TYPE.PIE, Inches(3), Inches(1.6), Inches(7), Inches(5), cd).chart; ch.has_legend = True; ch.legend.position = XL_LEGEND_POSITION.RIGHT; footer(s)
footer(title_body(p, "Customer Experience", [f"Average wait time was {sum(D.WAIT_Q3.values()) / 6:.1f} minutes", "Customer satisfaction rose to 92%", "Jahra still has one teller post open"]))
footer(title_body(p, "Next Steps", ["Continue the current strategy", "Monitor performance", "Update the KPI file"]))
save(p, FILE_DRAFT)

# ------------------------------------------------------------------ 3 · the memo to anonymize (Task 1.7)
M = {k: v for k, v, _r in D.MEMO_ITEMS}
doc(FILE_MEMO, f"{D.BANK}: Internal memo, Salmiya customer complaints", [
    ("p", "To: Area Manager, Central. From: Salmiya Branch Manager. Date: 1 October 2026. Classification: Internal."),
    ("p", f"During the refit, two long-standing customers complained in writing. {D.MEMO_ITEMS[0][1]} (account {D.MEMO_ITEMS[2][1]}) said he waited 40 minutes at Sharq to deposit a check. "
          f"He has since moved his salary of {D.MEMO_ITEMS[6][1]} to another bank."),
    ("p", f"{D.MEMO_ITEMS[1][1]} (account {D.MEMO_ITEMS[3][1]}, civil ID {D.MEMO_ITEMS[4][1]}) asked us to call her on {D.MEMO_ITEMS[5][1]} when the branch reopens. We have not called her yet."),
    ("p", "Both cases show the same issue: customers were not told early enough, and Sharq could not absorb the extra visits. I suggest we include these two stories in the Q3 review deck."),
])

# ------------------------------------------------------------------ 4 · three bad slides (Task 1.3)
p = deck()
footer(title_body(p, D.BAD_SLIDES[0][1], D.BAD_SLIDES[0][2], size=16))
s = p.slides.add_slide(p.slide_layouts[5]); s.shapes.title.text = D.BAD_SLIDES[1][1]
cd = CategoryChartData(); cd.categories = ["Jul", "Aug", "Sep"]
for b in D.BRANCHES: cd.add_series(b, [None, D.WAIT_Q3[b] + 1, D.WAIT_Q3[b] - 1] if b == "Salmiya" else [D.WAIT_Q3[b] + d for d in (1, 0, -1)])   # Salmiya closed 5 Jul to 16 Aug
ch = s.shapes.add_chart(XL_CHART_TYPE.COLUMN_CLUSTERED, Inches(1), Inches(1.5), Inches(11), Inches(5.3), cd).chart
ch.has_legend = True; ch.legend.position = XL_LEGEND_POSITION.BOTTOM; ch.plots[0].has_data_labels = True; footer(s)
footer(title_body(p, D.BAD_SLIDES[2][1], D.BAD_SLIDES[2][2]))
save(p, FILE_BAD)

# ------------------------------------------------------------------ 5 · the digital branch brief (Task 1.5)
G = D.DIGI
doc(FILE_BRIEF, f"{D.BANK}: Brief for a 5-slide deck, {G['name']} self-service branch", [
    ("p", "Audience: the Retail Banking committee (5 senior managers). Time: 5 minutes. Decision needed: approve the pilot."),
    ("h", "The facts"),
    ("b", f"What: {G['name']}, a self-service digital branch in {G['where']}."),
    ("b", f"When: opens in {G['open']}."),
    ("b", f"Cost: {kw(G['cost'], 0)} for machines, fit-out and the first year of support."),
    ("b", f"Expected result: {G['accounts_6m']:,} new accounts in the first 6 months; average wait under {G['wait_target']} minutes."),
    ("b", f"Staff: {G['staff']} digital ambassadors, moved from existing branches."),
    ("b", f"Payback: about {G['payback_months']} months."),
    ("h", "Risks"),
] + [("b", r) for r in G["risks"]] + [
    ("h", "What the deck must do"),
    ("p", "Five slides: the problem, the idea, the numbers, the risks and how we manage them, and the decision we ask for. Use the bank's template if your tool can."),
])

# ------------------------------------------------------------------ 6 · the KPI workbook (Task 1.6)
wb = openpyxl.Workbook(); ws = wb.active; ws.title = "Deposits KWD m"
hdr = Font(bold=True, color="FFFFFF"); fill = PatternFill("solid", fgColor="14243F")
ws.append(["Branch"] + D.MONTHS)
for b in D.BRANCHES: ws.append([b] + D.KPI_DEP[b])
for c in ws[1]: c.font = hdr; c.fill = fill; c.alignment = Alignment(horizontal="center")
ws.column_dimensions["A"].width = 14
ws2 = wb.create_sheet("New accounts")
ws2.append(["Branch"] + D.MONTHS)
for b in D.BRANCHES: ws2.append([b] + D.KPI_ACC[b])
for c in ws2[1]: c.font = hdr; c.fill = fill
ws3 = wb.create_sheet("Notes")
for line in ["Monthly KPIs by branch, January to November 2026. Deposits are month-end balances in KWD million.", "December is not included: the month is not closed yet.",
             "Salmiya was closed for a refit from 5 July to 16 August 2026.", D.FICTION]:
    ws3.append([line])
ws3.column_dimensions["A"].width = 110
wb.properties.creator = "CODED"; wb.properties.created = FIXED; wb.properties.modified = FIXED; wb.properties.lastModifiedBy = "CODED"
wb.save(os.path.join(OUT, FILE_KPI))

# ------------------------------------------------------------------ 7 · the model storyline (catch-up)
doc(FILE_STORY, f"{D.BANK}: Model storyline for the Q3 branch review (catch-up)", [
    ("p", f"Audience: {D.AREA_MGR}, area manager. Time: 10 minutes. The ask: {D.ASK}."),
    ("h", "Headline titles, one per slide"),
] + [("n", t) for t in D.STORYLINE] + [
    ("p", "Read only the titles from top to bottom. They should tell the whole story without the slides."),
])

# ------------------------------------------------------------------ 8 · the model deck v1 (catch-up for Day 2)
p = deck()
s = p.slides.add_slide(p.slide_layouts[0]); s.shapes.title.text = "Salmiya: win back what the refit cost us"; s.placeholders[1].text = f"Q3 2026 branch review · for {D.AREA_MGR}"; footer(s)
EVID = {1: ["Closed 5 July to 16 August 2026 for new counters and a self-service area", "Customers were sent to Sharq and Hawalli"],
        2: [f"End of June: {kw(D.DEP_Q2['Salmiya'])} million. End of September: {kw(D.DEP_Q3['Salmiya'])} million", "Exit interviews: some salary accounts moved to two other banks near Salmiya"],
        3: [f"Average wait: Salmiya {D.WAIT_Q3['Salmiya']} min, network {sum(D.WAIT_Q3.values()) / 6:.1f} min", "Two tellers are still in training"],
        4: ["New counters and self-service area complete", "Two more tellers join in January 2027"],
        5: [f"Target: {kw(D.WINBACK_TARGET)} million of deposits back by the end of March 2027", "Proposed by Marketing for former Salmiya customers"],
        6: [f"Cost: {kw(D.WINBACK_COST, 0)}", f"That is under 2% of the {kw(D.WINBACK_TARGET)} million target"],
        7: [D.CLOSE_ASK, "Next step: approval today"]}
for i, t in enumerate(D.STORYLINE):
    if i == 0:
        s = p.slides.add_slide(p.slide_layouts[5]); s.shapes.title.text = t
        cd = CategoryChartData(); cd.categories = D.BRANCHES; cd.add_series("Change in deposits, Q3 vs Q2 (%)", [D.pct(b) for b in D.BRANCHES])
        ch = s.shapes.add_chart(XL_CHART_TYPE.BAR_CLUSTERED, Inches(1.5), Inches(1.6), Inches(10), Inches(5), cd).chart; ch.has_legend = False
        ch.plots[0].has_data_labels = True
        for j in range(len(D.BRANCHES)):
            pt = ch.plots[0].series[0].points[j]; pt.format.fill.solid(); pt.format.fill.fore_color.rgb = RGBColor(0xC0, 0x39, 0x2B) if j == 0 else RGBColor(0xA6, 0xA6, 0xA6)
        footer(s)
    else:
        footer(title_body(p, t, EVID[i], size=18))
save(p, FILE_DECK)

# ------------------------------------------------------------------ 9 · the feedback card (Task 2.3, showcase)
doc(FILE_CARD, "Presentation feedback card", [
    ("p", "Presenter: ______________    Reviewer: ______________"),
    ("p", "For each area, write a short note. There is no score. Then write one thing that worked and one thing to change."),
    ("t", [["Area", "Ask yourself", "Note"],
           ["Message", "Can I say the main message in one line?", ""],
           ["Story", "Did I know where we were going? Where did I get lost?", ""],
           ["Visuals", "Could I read each slide in a few seconds?", ""],
           ["Delivery", "Pace, pauses, eye contact. Was the opening strong and the ask clear?", ""]]),
    ("p", "One thing that worked: ______________________________"),
    ("p", "One thing to change: ______________________________"),
    ("p", "Where did you get lost? ______________________________"),
])

# ------------------------------------------------------------------ 10 · the wallet memo (Task 2.4, cold brief)
W = D.WALLET
doc(FILE_WALLET, f"{D.BANK}: Memo, launch of {W['name']} digital wallet", [
    ("p", "To: Executive Committee. From: Digital Banking. Classification: Internal (fictional training memo)."),
    ("p", f"We propose to launch {W['name']}, a digital wallet inside the {D.BANK} app, on {W['launch']}. Customers can pay in shops, send money to friends and top up from any Liwan account."),
    ("b", f"Target: {W['users_y1']:,} active users in the first year."),
    ("b", f"Price to customers: no fee. Cashback {W['cashback']}."),
    ("b", f"Budget: {kw(W['budget'], 0)} for the first year. Break-even expected in {W['break_even']}."),
    ("b", f"Pilot: {W['pilot']}."),
    ("b", W["survey"] + "."),
    ("h", "Risks"),
] + [("b", r) for r in W["risks"]] + [
    ("p", "Decision requested: approve the pilot and the first-year budget."),
])
for f in sorted(os.listdir(OUT)): print(f"{os.path.getsize(os.path.join(OUT, f)):>8}  {f}")
