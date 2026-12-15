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
# Aya, 2026-12-15: it must look like a real AI tool made it (Gamma style: dark gradient, glow shapes, cards, icons, big type).
# The 4 planted mistakes stay: the invented 92%, "All six branches grew", topic titles, a pie chart with no point.
from pptx.util import Emu
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.chart import XL_LABEL_POSITION
G_BG1, G_BG2 = RGBColor(0x1B, 0x10, 0x3F), RGBColor(0x0B, 0x2A, 0x5C)
G_CARD, G_LINE = RGBColor(0x26, 0x22, 0x5A), RGBColor(0x4A, 0x43, 0x8F)
G_PINK, G_VIO, G_CYAN, G_WHITE, G_MUTE = RGBColor(0xFF, 0x6F, 0xB5), RGBColor(0x9B, 0x7B, 0xFF), RGBColor(0x4F, 0xD8, 0xF0), RGBColor(0xFF, 0xFF, 0xFF), RGBColor(0xC9, 0xC3, 0xF0)
G_FONT = "Segoe UI"
def g_text(sl, x, y, w, h, text, size, color=G_WHITE, bold=False, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, font=G_FONT):
    tb = sl.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h)); tf = tb.text_frame; tf.word_wrap = True; tf.vertical_anchor = anchor
    for side in ("margin_left", "margin_right", "margin_top", "margin_bottom"): setattr(tf, side, Inches(0.02))
    lines = text if isinstance(text, list) else [text]
    for i, ln in enumerate(lines):
        para = tf.paragraphs[0] if i == 0 else tf.add_paragraph(); para.alignment = align
        r = para.add_run(); r.text = ln; r.font.size = PPt(size); r.font.bold = bold; r.font.color.rgb = color; r.font.name = font
    return tb
def g_shape(sl, kind, x, y, w, h, fill=None, line=None, grad=None, angle=0, rot=0):
    sh = sl.shapes.add_shape(kind, Inches(x), Inches(y), Inches(w), Inches(h))
    if grad:
        sh.fill.gradient(); sh.fill.gradient_angle = angle
        st = sh.fill.gradient_stops; st[0].color.rgb = grad[0]; st[0].position = 0; st[1].color.rgb = grad[1]; st[1].position = 1.0
    elif fill is not None: sh.fill.solid(); sh.fill.fore_color.rgb = fill
    else: sh.fill.background()
    if line is not None: sh.line.color.rgb = line; sh.line.width = PPt(1)
    else: sh.line.fill.background()
    sh.shadow.inherit = False; sh.rotation = rot
    if kind == MSO_SHAPE.ROUNDED_RECTANGLE: sh.adjustments[0] = 0.12
    return sh
def g_icon(sl, x, y, glyph, grad=(G_PINK, G_VIO), d=0.62):
    g_shape(sl, MSO_SHAPE.OVAL, x, y, d, d, grad=grad, angle=45)
    g_text(sl, x, y, d, d, glyph, int(d * 30), bold=True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
def g_slide(p, title, kicker, n):
    sl = p.slides.add_slide(p.slide_layouts[6])
    g_shape(sl, MSO_SHAPE.RECTANGLE, 0, 0, 13.333, 7.5, grad=(G_BG1, G_BG2), angle=35)
    g_shape(sl, MSO_SHAPE.OVAL, 9.9, -1.6, 5.2, 5.2, grad=(RGBColor(0x5B, 0x2C, 0x9E), G_BG2), angle=60)
    g_shape(sl, MSO_SHAPE.OVAL, -1.4, 5.6, 3.4, 3.4, grad=(RGBColor(0x1E, 0x5A, 0x9C), G_BG1), angle=0)
    if title:
        g_text(sl, 0.7, 0.45, 9, 0.35, kicker.upper(), 12, G_CYAN, bold=True)
        g_text(sl, 0.7, 0.8, 11.5, 1.0, title, 40, bold=True)
        g_shape(sl, MSO_SHAPE.ROUNDED_RECTANGLE, 0.72, 1.82, 1.1, 0.07, grad=(G_PINK, G_VIO))
    g_text(sl, 0.7, 7.02, 10.5, 0.3, "AI first draft. Check it before you use it. " + D.FICTION, 9, G_MUTE)
    g_text(sl, 12.1, 7.02, 0.6, 0.3, str(n), 9, G_MUTE, align=PP_ALIGN.RIGHT)
    return sl
def g_card(sl, x, y, w, h, glyph, big, small, grad=(G_PINK, G_VIO), big_size=34):
    g_shape(sl, MSO_SHAPE.ROUNDED_RECTANGLE, x, y, w, h, fill=G_CARD, line=G_LINE)
    g_icon(sl, x + 0.3, y + 0.3, glyph, grad)
    g_text(sl, x + 0.3, y + 1.05, w - 0.6, 0.75, big, big_size, bold=True)
    g_text(sl, x + 0.3, y + 1.05 + big_size / 50, w - 0.6, h - 1.3 - big_size / 50, small, 15, G_MUTE)

p = deck()
# 1 · cover
sl = g_slide(p, None, None, 1)
g_shape(sl, MSO_SHAPE.ROUNDED_RECTANGLE, 0.9, 1.55, 2.6, 0.45, grad=(G_PINK, G_VIO), angle=0)
g_text(sl, 0.9, 1.55, 2.6, 0.45, "✦  Generated with AI", 14, bold=True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
g_text(sl, 0.9, 2.35, 9.5, 2.4, D.AI_DRAFT_TITLES[0], 66, bold=True)
g_text(sl, 0.9, 4.75, 9, 0.5, f"{D.BANK} · Retail Banking · AI first draft", 22, G_MUTE)
for i, (c1, c2) in enumerate(((G_PINK, G_VIO), (G_VIO, G_CYAN), (G_CYAN, G_PINK))):
    g_shape(sl, MSO_SHAPE.ROUNDED_RECTANGLE, 10.2 + i * 0.25, 2.3 + i * 0.9, 2.1, 1.3, grad=(c1, c2), angle=30 + i * 40, rot=-8 + i * 8)
# 2 · Overview: four stat cards (two are planted mistakes)
sl = g_slide(p, "Overview", "Q3 at a glance", 2)
tot_acc = sum(D.NEW_ACC_Q3.values())
cards = [("↗", "6 / 6", "All six branches grew in Q3", (G_PINK, G_VIO)),
         ("◆", f"{kw(D.TOTAL_Q3)} m", f"Total deposits reached {kw(D.TOTAL_Q3)} million", (G_VIO, G_CYAN)),
         ("★", "92%", "Customer satisfaction rose to 92%", (G_CYAN, G_VIO)),
         ("+", f"{tot_acc:,}", f"{tot_acc:,} new accounts opened in the quarter", (G_PINK, G_CYAN))]
for i, (gl, big, small, gr) in enumerate(cards):
    g_card(sl, 0.7 + i * 3.05, 2.5, 2.85, 3.2, gl, big, small, gr, big_size=36 if len(big) < 8 else 22)
# 3 · Deposits: six branch tiles
sl = g_slide(p, "Deposits", "By branch", 3)
for i, b in enumerate(D.BRANCHES):
    x, y = 0.7 + (i % 3) * 4.05, 2.3 + (i // 3) * 2.2
    g_shape(sl, MSO_SHAPE.ROUNDED_RECTANGLE, x, y, 3.85, 1.95, fill=G_CARD, line=G_LINE)
    g_shape(sl, MSO_SHAPE.ROUNDED_RECTANGLE, x, y, 0.12, 1.95, grad=((G_PINK, G_VIO, G_CYAN)[i % 3], G_VIO), angle=90)
    g_text(sl, x + 0.4, y + 0.25, 3.3, 0.4, "🏦  " + b.upper(), 13, G_CYAN, bold=True)
    g_text(sl, x + 0.4, y + 0.7, 3.3, 0.7, f"{kw(D.DEP_Q3[b])} m", 30, bold=True)
    g_text(sl, x + 0.4, y + 1.4, 3.3, 0.4, f"{b}: {kw(D.DEP_Q3[b])} million", 12, G_MUTE)
# 4 · New Accounts: a styled pie with no point
sl = g_slide(p, "New Accounts", "Mix by branch", 4)
g_shape(sl, MSO_SHAPE.ROUNDED_RECTANGLE, 0.7, 2.2, 11.9, 4.6, fill=G_CARD, line=G_LINE)
cd = CategoryChartData(); cd.categories = D.BRANCHES; cd.add_series("New accounts Q3", [D.NEW_ACC_Q3[b] for b in D.BRANCHES])
ch = sl.shapes.add_chart(XL_CHART_TYPE.PIE, Inches(1.2), Inches(2.4), Inches(6.2), Inches(4.2), cd).chart
ch.has_title = False; ch.has_legend = True; ch.legend.position = XL_LEGEND_POSITION.RIGHT; ch.legend.include_in_layout = False
ch.legend.font.size = PPt(14); ch.legend.font.color.rgb = G_WHITE; ch.legend.font.name = G_FONT
pal = [G_PINK, G_VIO, G_CYAN, RGBColor(0x7A, 0x9C, 0xFF), RGBColor(0xC5, 0x8B, 0xFF), RGBColor(0x5E, 0xE0, 0xC0)]
plot = ch.plots[0]; plot.has_data_labels = True
dl = plot.data_labels; dl.show_percentage = True; dl.show_value = False; dl.number_format = "0%"; dl.number_format_is_linked = False
dl.font.size = PPt(13); dl.font.bold = True; dl.font.color.rgb = G_WHITE; dl.position = XL_LABEL_POSITION.INSIDE_END
for i, pt in enumerate(plot.series[0].points):
    pt.format.fill.solid(); pt.format.fill.fore_color.rgb = pal[i]; pt.format.line.color.rgb = G_CARD; pt.format.line.width = PPt(2)
g_icon(sl, 8.4, 2.75, "◔", (G_VIO, G_CYAN))
g_text(sl, 8.4, 3.55, 3.9, 0.8, f"{tot_acc:,}", 44, bold=True)
g_text(sl, 8.4, 4.4, 3.9, 1.2, "New accounts in Q3, shared across six branches.", 16, G_MUTE)
# 5 · Customer Experience: two stats and a note
sl = g_slide(p, "Customer Experience", "Service", 5)
avg = f"{sum(D.WAIT_Q3.values()) / 6:.1f}"
g_card(sl, 0.7, 2.35, 3.9, 3.3, "⏱", f"{avg} min", f"Average wait time was {avg} minutes", (G_CYAN, G_VIO), 40)
g_card(sl, 4.8, 2.35, 3.9, 3.3, "♥", "92%", "Customer satisfaction rose to 92%", (G_PINK, G_VIO), 40)
g_card(sl, 8.9, 2.35, 3.7, 3.3, "i", "Staffing", "Jahra still has one teller post open", (G_VIO, G_CYAN), 30)
# 6 · Next Steps: three numbered cards
sl = g_slide(p, "Next Steps", "Looking ahead", 6)
for i, t in enumerate(["Continue the current strategy", "Monitor performance", "Update the KPI file"]):
    x = 0.7 + i * 4.05
    g_shape(sl, MSO_SHAPE.ROUNDED_RECTANGLE, x, 2.35, 3.85, 3.6, fill=G_CARD, line=G_LINE)
    g_text(sl, x + 0.35, 2.55, 2, 1.2, f"0{i + 1}", 54, (G_PINK, G_VIO, G_CYAN)[i], bold=True)
    g_shape(sl, MSO_SHAPE.ROUNDED_RECTANGLE, x + 0.38, 3.85, 0.8, 0.06, grad=((G_PINK, G_VIO, G_CYAN)[i], G_VIO))
    g_text(sl, x + 0.35, 4.1, 3.2, 1.5, t, 24, bold=True)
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
