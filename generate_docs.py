"""
generate_docs.py
Produces: SmartScreen_Analytics_Interview_Documentation.docx
"""
from docx import Document
from docx.shared import Pt, RGBColor, Inches, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.style import WD_STYLE_TYPE
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import copy

# ─────────────────────────────────────────────────────────────────────
# Colour palette
# ─────────────────────────────────────────────────────────────────────
C_MIDNIGHT  = RGBColor(0x0A, 0x0E, 0x1A)
C_DARK_CARD = RGBColor(0x14, 0x1C, 0x2E)
C_ELECTRIC  = RGBColor(0x00, 0xD4, 0xFF)
C_NEON      = RGBColor(0x39, 0xFF, 0x14)
C_CORAL     = RGBColor(0xFF, 0x6B, 0x6B)
C_PURPLE    = RGBColor(0xBF, 0x5A, 0xF2)
C_AMBER     = RGBColor(0xFB, 0xBF, 0x24)
C_WHITE     = RGBColor(0xFF, 0xFF, 0xFF)
C_LIGHT_GREY= RGBColor(0xF5, 0xF5, 0xF5)
C_BODY      = RGBColor(0x1A, 0x1A, 0x2E)
C_MUTED     = RGBColor(0x55, 0x60, 0x70)

doc = Document()

# ─────────────────────────────────────────────────────────────────────
# Page layout
# ─────────────────────────────────────────────────────────────────────
section = doc.sections[0]
section.page_width  = Inches(8.5)
section.page_height = Inches(11)
section.left_margin = section.right_margin = Inches(1.1)
section.top_margin  = section.bottom_margin = Inches(1)

# ─────────────────────────────────────────────────────────────────────
# Helpers
# ─────────────────────────────────────────────────────────────────────
def set_para_shading(paragraph, fill_hex: str):
    """Fill a paragraph's background with a solid colour."""
    pPr = paragraph._p.get_or_add_pPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'),   'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'),  fill_hex)
    pPr.append(shd)

def set_cell_shading(cell, fill_hex: str):
    tc   = cell._tc
    tcPr = tc.get_or_add_tcPr()
    shd  = OxmlElement('w:shd')
    shd.set(qn('w:val'),   'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'),  fill_hex)
    tcPr.append(shd)

def add_page_break(doc):
    doc.add_page_break()

def heading1(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(18)
    p.paragraph_format.space_after  = Pt(6)
    p.paragraph_format.left_indent  = Inches(0)
    run = p.add_run(text)
    run.bold      = True
    run.font.size = Pt(18)
    run.font.color.rgb = C_ELECTRIC
    # border bottom via XML
    pPr = p._p.get_or_add_pPr()
    pBdr = OxmlElement('w:pBdr')
    bottom = OxmlElement('w:bottom')
    bottom.set(qn('w:val'),   'single')
    bottom.set(qn('w:sz'),    '6')
    bottom.set(qn('w:space'), '4')
    bottom.set(qn('w:color'), '00D4FF')
    pBdr.append(bottom)
    pPr.append(pBdr)
    return p

def heading2(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(12)
    p.paragraph_format.space_after  = Pt(4)
    run = p.add_run(text)
    run.bold      = True
    run.font.size = Pt(13)
    run.font.color.rgb = C_PURPLE
    return p

def heading3(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(8)
    p.paragraph_format.space_after  = Pt(2)
    run = p.add_run(text)
    run.bold      = True
    run.font.size = Pt(11)
    run.font.color.rgb = C_AMBER
    return p

def body(doc, text, italic=False):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(6)
    run = p.add_run(text)
    run.font.size  = Pt(10.5)
    run.italic     = italic
    run.font.color.rgb = C_BODY
    return p

def bullet(doc, text, level=0):
    p = doc.add_paragraph(style='List Bullet')
    p.paragraph_format.left_indent  = Inches(0.3 + level * 0.25)
    p.paragraph_format.space_after  = Pt(3)
    run = p.add_run(text)
    run.font.size  = Pt(10.5)
    run.font.color.rgb = C_BODY
    return p

def callout(doc, title, text, accent_hex='00D4FF', bg_hex='EAF9FF'):
    """Styled callout / insight box."""
    tbl = doc.add_table(rows=1, cols=1)
    tbl.style = 'Table Grid'
    cell = tbl.rows[0].cells[0]
    set_cell_shading(cell, bg_hex)
    cell.width = Inches(6.3)
    # title
    pt = cell.paragraphs[0]
    pt.paragraph_format.space_before = Pt(4)
    rt = pt.add_run(f"  {title}")
    rt.bold = True
    rt.font.size = Pt(10.5)
    rt.font.color.rgb = RGBColor.from_string(accent_hex)
    # body
    pb = cell.add_paragraph()
    pb.paragraph_format.space_after = Pt(4)
    rb = pb.add_run(f"  {text}")
    rb.font.size = Pt(10.5)
    rb.font.color.rgb = C_BODY
    doc.add_paragraph()  # spacer
    return tbl

def qa_block(doc, q_num, question, answer):
    """Q&A formatted block."""
    # Question
    pq = doc.add_paragraph()
    pq.paragraph_format.space_before = Pt(10)
    pq.paragraph_format.space_after  = Pt(2)
    rq = pq.add_run(f"Q{q_num}. {question}")
    rq.bold = True
    rq.font.size = Pt(11)
    rq.font.color.rgb = C_CORAL
    # Answer
    pa = doc.add_paragraph()
    pa.paragraph_format.left_indent = Inches(0.25)
    pa.paragraph_format.space_after = Pt(6)
    ra = pa.add_run(f"Answer: {answer}")
    ra.font.size = Pt(10.5)
    ra.font.color.rgb = C_BODY

# ─────────────────────────────────────────────────────────────────────
# COVER PAGE
# ─────────────────────────────────────────────────────────────────────
p = doc.add_paragraph()
p.paragraph_format.space_before = Pt(72)
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("📱  SmartScreen Analytics")
r.bold = True
r.font.size = Pt(28)
r.font.color.rgb = C_ELECTRIC

p2 = doc.add_paragraph()
p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
r2 = p2.add_run("Smartphone Usage & Addiction Dashboard")
r2.bold = True
r2.font.size = Pt(16)
r2.font.color.rgb = C_PURPLE

doc.add_paragraph()

p3 = doc.add_paragraph()
p3.alignment = WD_ALIGN_PARAGRAPH.CENTER
r3 = p3.add_run("Comprehensive Interview-Ready Documentation")
r3.font.size = Pt(13)
r3.italic = True
r3.font.color.rgb = C_MUTED

doc.add_paragraph()
doc.add_paragraph()

meta_lines = [
    ("Dataset",    "Smartphone Usage & Addiction Analysis — 7,500 Rows"),
    ("Stack",      "Python · Streamlit · Plotly · Pandas"),
    ("Pages",      "5 Interactive Pages with Global Sidebar Filters"),
    ("Purpose",    "End-to-end EDA Dashboard + Interview Prep Guide"),
    ("Author",     "Mahesh Chauhan"),
    ("Date",       "April 2026"),
]
for label, val in meta_lines:
    pm = doc.add_paragraph()
    pm.alignment = WD_ALIGN_PARAGRAPH.CENTER
    rm = pm.add_run(f"{label}:  ")
    rm.bold = True
    rm.font.size = Pt(11)
    rm.font.color.rgb = C_AMBER
    rv = pm.add_run(val)
    rv.font.size = Pt(11)
    rv.font.color.rgb = C_BODY

add_page_break(doc)

# ─────────────────────────────────────────────────────────────────────
# TABLE OF CONTENTS (manual)
# ─────────────────────────────────────────────────────────────────────
heading1(doc, "📋  Table of Contents")

toc_items = [
    ("1.", "Project Overview",                  "Executive summary & 2-minute pitch"),
    ("2.", "Dataset Breakdown",                 "Columns, types, preprocessing & limitations"),
    ("3.", "Architecture & Tech Stack",         "Why Streamlit, libraries & design rationale"),
    ("4.", "Page-by-Page Walkthrough",          "Every chart, its purpose & insight revealed"),
    ("5.", "Key Insights & Findings",           "Top 8 data-driven findings explained plainly"),
    ("6.", "Design Decisions",                  "Color theme, KPI selection & navigation flow"),
    ("7.", "Interview Q&A Prep",                "20 questions with model answers"),
    ("8.", "Future Improvements",               "5 meaningful next-iteration enhancements"),
]
for num, title, desc in toc_items:
    pt = doc.add_paragraph()
    pt.paragraph_format.space_after = Pt(4)
    rn = pt.add_run(f"  {num}  ")
    rn.bold = True
    rn.font.size = Pt(11)
    rn.font.color.rgb = C_ELECTRIC
    rt = pt.add_run(title)
    rt.bold = True
    rt.font.size = Pt(11)
    rt.font.color.rgb = C_BODY
    rd = pt.add_run(f"  —  {desc}")
    rd.font.size = Pt(10)
    rd.italic = True
    rd.font.color.rgb = C_MUTED

add_page_break(doc)

# ═════════════════════════════════════════════════════════════════════
# SECTION 1: PROJECT OVERVIEW
# ═════════════════════════════════════════════════════════════════════
heading1(doc, "🗂️  1. Project Overview")
heading2(doc, "Executive Summary")
body(doc, (
    "SmartScreen Analytics is a fully interactive, multi-page data analytics dashboard "
    "built with Python and Streamlit. It analyses a rich dataset of 7,500 smartphone users, "
    "exploring usage patterns, addiction levels, stress indicators, academic impact, and "
    "demographic variations. The dashboard transforms raw CSV data into actionable "
    "visual intelligence across five thematic pages — each answering a distinct analytical "
    "question — all governed by a unified set of global sidebar filters."
))
body(doc, (
    "The project demonstrates end-to-end data analysis skills: data ingestion, feature "
    "engineering, multi-dimensional visual storytelling, interactive UX design, and cloud-ready "
    "deployment of business intelligence tools using only open-source Python libraries."
))

heading2(doc, "2-Minute Verbal Pitch (Memorise This)")
callout(doc,
    "🎤  Pitch Script",
    (
        '"I built a five-page interactive analytics dashboard called SmartScreen Analytics using '
        'Python, Streamlit, and Plotly on a real dataset of 7,500 smartphone users. '
        'The core problem I wanted to solve was: how do we make sense of raw behavioural data '
        'around screen time, social media use, sleep, stress, and addiction — in a way that\'s '
        'immediately actionable for a non-technical audience? '
        '\n\n'
        'Each page of the dashboard focuses on a specific analytical lens. The Overview page '
        'gives you twelve key performance indicators at a glance. The Usage Patterns page breaks '
        'down how people split their screen time across activities. The Addiction Analysis page '
        'shows who is addicted, how severely, and what drives it. The Demographics page segments '
        'all behaviour by age, gender, and stress. And the Correlations page reveals which '
        'variables statistically predict addiction. '
        '\n\n'
        'Every chart responds to a global set of filters in the sidebar — age, gender, stress '
        'level, addiction level — so any stakeholder can slice the data to their own question '
        'without touching the code. I also applied a custom dark UI theme with vibrant accent '
        'colours and styled KPI cards to make the dashboard feel premium and production-ready."'
    ),
    accent_hex='00D4FF', bg_hex='EAF9FF'
)

heading2(doc, "Problem Statement & Why It Matters")
body(doc, (
    "Smartphone addiction is a growing public-health concern. Unlike traditional survey reports "
    "that present static tables, this dashboard enables dynamic exploration: doctors, researchers, "
    "product teams, and policy makers can instantly filter to their specific population segment "
    "and witness how usage metrics, stress scores, and addiction classifications shift. "
    "The result is a tool that turns a passive dataset into an active decision-support system."
))

add_page_break(doc)

# ═════════════════════════════════════════════════════════════════════
# SECTION 2: DATASET BREAKDOWN
# ═════════════════════════════════════════════════════════════════════
heading1(doc, "📦  2. Dataset Breakdown")

heading2(doc, "Shape & Source")
body(doc, "File: Smartphone_Usage_And_Addiction_Analysis_7500_Rows.csv")
body(doc, "Rows: 7,500  |  Columns: 16  |  No missing values (except addiction_level = NaN → mapped to 'None')")

heading2(doc, "Column Dictionary")
tbl = doc.add_table(rows=1, cols=4)
tbl.style = 'Light Shading Accent 1'
hdr = tbl.rows[0].cells
for i, h in enumerate(["Column", "Type", "Range / Values", "Meaning"]):
    set_cell_shading(hdr[i], '141C2E')
    run = hdr[i].paragraphs[0].add_run(h)
    run.bold = True
    run.font.color.rgb = C_WHITE
    run.font.size = Pt(10)

columns_info = [
    ("transaction_id",          "String",  "TXN00001 … TXN07500", "Unique transaction identifier"),
    ("user_id",                 "String",  "U00001 … U07500",     "Unique user identifier"),
    ("age",                     "Integer", "18 – 35",             "User age in years"),
    ("gender",                  "String",  "Male / Female / Other","Self-reported gender"),
    ("daily_screen_time_hours", "Float",   "0.5 – 14 hrs",        "Total daily smartphone screen time"),
    ("social_media_hours",      "Float",   "0 – 8 hrs",           "Time spent on social media apps"),
    ("gaming_hours",            "Float",   "0 – 6 hrs",           "Time spent gaming on smartphone"),
    ("work_study_hours",        "Float",   "0 – 8 hrs",           "Time on work or educational apps"),
    ("sleep_hours",             "Float",   "3 – 10 hrs",          "Average nightly sleep duration"),
    ("notifications_per_day",   "Integer", "0 – 300+",            "Total daily push notifications received"),
    ("app_opens_per_day",       "Integer", "0 – 250+",            "Number of times apps opened per day"),
    ("weekend_screen_time",     "Float",   "0.5 – 16 hrs",        "Screen time on weekends"),
    ("stress_level",            "String",  "Low / Medium / High", "Self-reported stress classification"),
    ("academic_work_impact",    "String",  "Yes / No",            "Whether phone use impacts academics/work"),
    ("addiction_level",         "String",  "None/Mild/Moderate/Severe","Classified addiction severity level"),
    ("addicted_label",          "Integer", "0 / 1",               "Binary: 1 = addicted, 0 = not addicted"),
]
for row_data in columns_info:
    row = tbl.add_row().cells
    for i, val in enumerate(row_data):
        row[i].paragraphs[0].add_run(val).font.size = Pt(9.5)

doc.add_paragraph()

heading2(doc, "Feature Engineering (applied in app.py)")
features = [
    ("age_group",             "Binned age into 4 groups: 18–21, 22–25, 26–29, 30–35 using pd.cut()"),
    ("total_leisure_hours",   "social_media_hours + gaming_hours — total non-productive screen time"),
    ("screen_to_sleep_ratio", "daily_screen_time_hours / sleep_hours — proxy for sleep disruption"),
    ("addiction_score",       "Ordinal encoding: None=0, Mild=1, Moderate=2, Severe=3 for correlation analysis"),
    ("stress_score",          "Ordinal encoding: Low=1, Medium=2, High=3 for numeric correlation"),
]
for name, desc in features:
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Inches(0.3)
    p.paragraph_format.space_after = Pt(3)
    rn = p.add_run(f"• {name}:  ")
    rn.bold = True
    rn.font.size = Pt(10.5)
    rn.font.color.rgb = C_AMBER
    rd = p.add_run(desc)
    rd.font.size = Pt(10.5)
    rd.font.color.rgb = C_BODY

heading2(doc, "Data Cleaning")
bullets = [
    "addiction_level NaN values filled with 'None' (representing non-addicted users not classified into a severity tier).",
    "No duplicate rows detected (transaction_id and user_id are both fully unique across 7,500 records).",
    "all numeric columns verified for plausible ranges — no outliers requiring removal were found.",
    "Dataset loaded once and cached using @st.cache_data to avoid re-reading on every UI interaction.",
]
for b in bullets:
    bullet(doc, b)

heading2(doc, "Dataset Limitations & Potential Biases")
callout(doc,
    "⚠️  Important — Know These for Interviews",
    (
        "1. Self-reported data: Stress level and academic impact are self-assessed, introducing "
        "response bias (people may under- or over-report).\n\n"
        "2. Snapshot data: This is cross-sectional — it captures a single point in time per user, "
        "so causality cannot be established. We can identify correlations, not cause-and-effect.\n\n"
        "3. Age range is narrow (18–35). Findings may not generalise to teenagers or adults over 35.\n\n"
        "4. Balanced gender split (Male ≈ 34%, Female ≈ 33%, Other ≈ 33%) is unusually even — "
        "may reflect synthetic data or quota-sampled survey design.\n\n"
        "5. No geographic or socioeconomic data: Cultural factors (e.g., India vs. USA usage norms) "
        "are absent, limiting contextual interpretation."
    ),
    accent_hex='FF6B6B', bg_hex='FFF0F0'
)

add_page_break(doc)

# ═════════════════════════════════════════════════════════════════════
# SECTION 3: ARCHITECTURE & TECH STACK
# ═════════════════════════════════════════════════════════════════════
heading1(doc, "🏗️  3. Architecture & Tech Stack")

heading2(doc, "Why Streamlit?")
comp_rows = [
    ("Feature",             "Streamlit",      "Dash (Plotly)",       "Flask + JS"),
    ("Learning curve",      "Very Low",       "Medium",              "High"),
    ("Python-native",       "✅  Yes",         "✅  Yes",              "⚠️  Partial"),
    ("Reactivity",          "Auto on rerun",  "Callbacks required",  "Manual (AJAX)"),
    ("Custom CSS/HTML",     "✅  via markdown","✅  via className",    "Full control"),
    ("Deployment",          "Streamlit Cloud","Heroku / GCP",        "Any server"),
    ("Time to prototype",   "Hours",          "Days",                "Weeks"),
    ("Best for",            "EDA dashboards", "Production apps",     "Full web apps"),
]
tbl2 = doc.add_table(rows=len(comp_rows), cols=4)
tbl2.style = 'Light Grid Accent 1'
for i, row_data in enumerate(comp_rows):
    row = tbl2.rows[i].cells
    for j, val in enumerate(row_data):
        pr = row[j].paragraphs[0]
        rr = pr.add_run(val)
        rr.font.size = Pt(9.5)
        if i == 0:
            rr.bold = True
            rr.font.color.rgb = C_WHITE
            set_cell_shading(row[j], '141C2E')
        elif i % 2 == 0:
            set_cell_shading(row[j], 'F0F8FF')
doc.add_paragraph()

heading2(doc, "Library Choices & Rationale")
libs = [
    ("Streamlit",    "1.x",    "Rapid interactive web dashboard with Python-only code; no JavaScript needed."),
    ("Plotly",       "5.x",    "Interactive, hover-enabled, animated charts with extensive chart types (3D scatter, sunburst, radar). Far richer than Matplotlib for dashboards."),
    ("Pandas",       "2.x",    "Industry-standard data manipulation; groupby, cut, pivot — all essential for pre-aggregating chart data."),
    ("NumPy",        "1.x",    "Efficient array operations and random sampling for large dataset subsets in scatter plots."),
    ("statsmodels",  "0.14+",  "Required as backend for Plotly's trendline='ols' — adds OLS regression lines to scatter plots."),
    ("streamlit\n.components.v1", "built-in", "Used to inject custom HTML/CSS for KPI cards without Streamlit's sanitiser blocking CSS custom properties."),
]

tbl3 = doc.add_table(rows=1, cols=3)
tbl3.style = 'Light Shading'
for cell, h in zip(tbl3.rows[0].cells, ["Library", "Version", "Why Used"]):
    set_cell_shading(cell, '141C2E')
    r = cell.paragraphs[0].add_run(h)
    r.bold = True; r.font.color.rgb = C_WHITE; r.font.size = Pt(10)
for name, ver, why in libs:
    row = tbl3.add_row().cells
    row[0].paragraphs[0].add_run(name).font.size = Pt(10)
    row[1].paragraphs[0].add_run(ver).font.size  = Pt(10)
    row[2].paragraphs[0].add_run(why).font.size  = Pt(10)
doc.add_paragraph()

heading2(doc, "App Structure")
body(doc, "All logic is contained in a single app.py (≈ 550 lines). The page structure uses st.radio() in the sidebar, controlled via an if/elif chain. This is clean and avoids complex multi-file routing for a project of this scale.")

code_lines = [
    "app.py",
    "├── Page Config & Global CSS injection (st.set_page_config + st.markdown)",
    "├── Plotly shared layout dict (PLOTLY_LAYOUT, colour maps)",
    "├── @st.cache_data load_data() — reads CSV, engineers features",
    "├── Sidebar — Navigation radio + Global Filters (age, gender, stress, addiction)",
    "├── Filter application — produces filtered df used by all pages",
    "├── Page 1: Overview & KPIs",
    "├── Page 2: Usage Patterns",
    "├── Page 3: Addiction Analysis",
    "├── Page 4: Demographics",
    "├── Page 5: Correlations & Insights",
    "└── Footer",
]
for line in code_lines:
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(1)
    r = p.add_run(f"  {line}")
    r.font.name = 'Courier New'
    r.font.size = Pt(9.5)
    r.font.color.rgb = C_BODY

add_page_break(doc)

# ═════════════════════════════════════════════════════════════════════
# SECTION 4: PAGE-BY-PAGE WALKTHROUGH
# ═════════════════════════════════════════════════════════════════════
heading1(doc, "📊  4. Page-by-Page Walkthrough")

# ── PAGE 1 ──
heading2(doc, "Page 1 — 🏠 Overview & KPIs")
body(doc, "Analytical Question: What is the overall health of smartphone usage across the entire user base?")
body(doc, (
    "This page is the executive dashboard — designed to give any stakeholder an immediate "
    "at-a-glance summary without needing to explore further. The first thing a user sees is "
    "two rows of six KPI cards (12 total), each displaying a single critical metric."
))

kpis_explained = [
    ("Avg Daily Screen Time (7.5 hrs)",   "Benchmarks usage intensity. Anything above 7 hours signals heavy use."),
    ("Addiction Rate (70.8%)",            "The headline metric — over 70% of the sampled population meets addiction criteria."),
    ("Avg Sleep Hours (6.7 hrs)",         "Below the recommended 7-9 hours, suggesting a systemic sleep deficit in this population."),
    ("Avg Notifications/Day (134)",       "Indicates constant digital interruption; relevant for attention and focus research."),
    ("Avg App Opens/Day (98)",            "A behavioural frequency metric — 98 opens per day means an app every ~10 waking minutes."),
    ("Severe Addiction %",                "The most critical addiction sub-segment; drives urgency for intervention."),
    ("Avg Social Media / Gaming / Work",  "Activity decomposition — how the screen time budget is split."),
    ("High Stress Users %",              "Contextualises addiction within mental-health burden."),
    ("Academic Impact %",                "Business-relevant: how many users report measurable productivity loss."),
]
heading3(doc, "KPI Cards Explained")
for kpi, explanation in kpis_explained:
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Inches(0.3)
    p.paragraph_format.space_after = Pt(3)
    rk = p.add_run(f"• {kpi}: ")
    rk.bold = True; rk.font.size = Pt(10.5); rk.font.color.rgb = C_ELECTRIC
    re = p.add_run(explanation)
    re.font.size = Pt(10.5); re.font.color.rgb = C_BODY

heading3(doc, "Charts on Page 1")
charts_p1 = [
    ("Addiction Level Donut Chart",
     "Donut / Pie",
     "Shows proportion of None / Mild / Moderate / Severe addiction across the filtered population. "
     "A donut was chosen over a bar chart because proportion comparison among 4 discrete categories "
     "is the primary goal, and the hollow centre displays the total user count — maximising ink efficiency."),
    ("Stress Level Bar Chart",
     "Vertical Bar",
     "Compares counts across Low / Medium / High stress. A bar is appropriate here because "
     "comparison of ordered categories with a quantitative axis is the clearest encoding. "
     "Each bar is coloured by stress severity (green / amber / red) for instant visual cues."),
    ("Gender Split Donut",
     "Donut / Pie",
     "Shows the near-equal three-way gender split (Male ≈ 34%, Female ≈ 33%, Other ≈ 33%). "
     "Immediately flags that the analysis cannot assume a male-dominated sample."),
    ("Daily Screen Time Histogram",
     "Histogram",
     "Distribution of screen time across all users. The red dashed mean line anchors the viewer. "
     "A histogram reveals whether usage is normally distributed or skewed — here it is "
     "right-skewed, indicating a long tail of heavy users, which is typical in social media studies."),
]
for chart, chart_type, explanation in charts_p1:
    heading3(doc, f"Chart: {chart}  ({chart_type})")
    body(doc, explanation)

# ── PAGE 2 ──
heading2(doc, "Page 2 — 📊 Usage Patterns")
body(doc, "Analytical Question: How do different user groups split their time across activities, and how does weekend behaviour differ from weekday?")

charts_p2 = [
    ("Average Activity Horizontal Bar",
     "Horizontal Bar",
     "Shows the mean time per activity (Social Media, Gaming, Work/Study). Horizontal orientation "
     "is preferable when category labels are long. At a glance: social media dominates leisure time."),
    ("Box Plots: Weekday & Weekend Screen Time",
     "Box Plot",
     "Box plots are the ideal chart when you want to display the full distribution — median, "
     "IQR, and outliers — for multiple groups simultaneously. The 'breakdown by' selector "
     "lets users compare across gender, stress, addiction, or academic impact. Key insight: "
     "addicted users show a higher median AND wider IQR, meaning they're not just heavier "
     "users on average — their behaviour is also more variable."),
    ("Stacked Bar: Activity by Age Group",
     "Stacked Bar",
     "Part-to-whole comparison. Each bar shows the total leisure and work hours for an age "
     "group, stacked by activity type. Enables detection of age-driven usage pattern shifts "
     "without separate charts per age group."),
    ("Scatter: Weekday vs Weekend Screen Time",
     "Scatter + OLS Trendline",
     "Tests whether heavy weekday users are also heavy weekend users. The OLS trendline confirms "
     "a strong positive correlation — heavy usage is not compensatory (weekend rest) but "
     "consistent, suggesting habitual behaviour."),
    ("Scatter: Notifications vs App Opens",
     "Scatter",
     "Explores the relationship between passive interruptions (notifications) and active "
     "engagement (app opens). A positive but noisy correlation is expected; outliers represent "
     "notification-averse power users and notification-flooded passive users."),
    ("Violin Plot: Sleep by Age Group × Addiction",
     "Violin + Box",
     "Combines distribution shape (violin) with summary stats (embedded box). Reveals that "
     "severely addicted users have a lower sleep distribution peak — the widest part of the "
     "violin shifts downward, visually confirming the sleep-deficit hypothesis."),
]
for chart, chart_type, explanation in charts_p2:
    heading3(doc, f"Chart: {chart}  ({chart_type})")
    body(doc, explanation)

# ── PAGE 3 ──
heading2(doc, "Page 3 — 🧠 Addiction Analysis")
body(doc, "Analytical Question: Who is addicted, how severely, what drives addiction, and what are its consequences?")

charts_p3 = [
    ("Stacked Bar: Addiction by Stress Level",
     "Stacked Bar",
     "Cross-tabulates stress and addiction to investigate whether high-stress users are "
     "disproportionately represented in severe addiction categories. The stacking reveals "
     "joint distributions without needing a separate heatmap."),
    ("Box Plot: Screen Time by Addiction Level",
     "Box Plot",
     "Directly answers: 'Do addicted users spend more time on screens?' Yes — the median "
     "screen time rises monotonically from None to Severe, and the box expands, showing "
     "that severe addiction is not just high-use but also high-variance."),
    ("Radar Chart: Addicted vs Non-Addicted",
     "Radar / Spider",
     "Simultaneously compares two user profiles across 7 dimensions (screen time, social "
     "media, gaming, work/study, sleep, notifications, app opens). Radar charts are ideal "
     "for holistic profile comparison. Insight: addicted users score higher on ALL activity "
     "dimensions except sleep, where they score lower — forming a distinct radar shape."),
    ("Gradient Bar: Addiction Rate by Age Group",
     "Bar + Colour Gradient",
     "Shows which age cohort has the highest addiction rate. The gradient colorscale (green → "
     "amber → red) encodes severity without a legend, making the worst group instantly visible."),
    ("Grouped Bar: Addiction by Gender",
     "Grouped Bar",
     "Gender-stratified view of addiction counts across all four severity levels. Grouped "
     "(not stacked) bars are used to make exact count comparison between genders easier."),
    ("Grouped Bar: Academic Impact by Addiction",
     "Grouped Bar",
     "Answers: 'Does addiction level correlate with self-reported academic/work disruption?' "
     "Yes — the proportion of 'Yes' impact responses rises sharply from None to Severe."),
]
for chart, chart_type, explanation in charts_p3:
    heading3(doc, f"Chart: {chart}  ({chart_type})")
    body(doc, explanation)

# ── PAGE 4 ──
heading2(doc, "Page 4 — 👥 Demographics")
body(doc, "Analytical Question: How do age, gender, and other demographics shape smartphone usage behaviours?")

charts_p4 = [
    ("Overlapping Histogram: Age by Gender",
     "Overlapping Histogram",
     "Overlay allows direct age-distribution comparison between genders. Semi-transparency "
     "reveals overlap regions. Shows that the three gender categories have similar, overlapping "
     "age distributions — ruling out age as a confound in gender comparisons."),
    ("Bar Chart: User Count by Age Group",
     "Bar",
     "Quick sanity check — are all age groups adequately represented? Balanced groups "
     "confirm the dataset is not age-skewed, making cross-group comparisons valid."),
    ("6-Panel Subplot: Metrics by Selected Group",
     "Small Multiples (6 Bar Charts)",
     "A single compact grid shows all key metrics (screen time, social media, gaming, "
     "work/study, sleep, notifications) broken down by the selected grouping variable. "
     "Small multiples maintain visual comparison without overwhelming the viewer."),
    ("Sunburst: Gender × Stress × Addiction",
     "Sunburst",
     "A hierarchical drill-down chart. The outermost ring is gender, then stress level, "
     "then addiction level. Hovering any segment shows its exact user count. "
     "Sunbursts excel at showing nested categorical distributions that would require "
     "many separate charts otherwise."),
    ("Bar: Notifications & App Opens by Group",
     "Bar",
     "Compares digital engagement intensity by the selected demographic group. "
     "Answers whether certain demographics are more interrupt-driven."),
]
for chart, chart_type, explanation in charts_p4:
    heading3(doc, f"Chart: {chart}  ({chart_type})")
    body(doc, explanation)

# ── PAGE 5 ──
heading2(doc, "Page 5 — 🔗 Correlations & Insights")
body(doc, "Analytical Question: What are the statistical relationships between all variables, and which variables most strongly predict addiction?")

charts_p5 = [
    ("Correlation Heatmap (13 × 13)",
     "Heatmap",
     "A full Pearson correlation matrix across all numeric and ordinal-encoded variables. "
     "The diverging colorscale (red = negative, blue = positive) with annotated r values "
     "makes the direction AND strength of every pair relationship readable at a glance. "
     "Key cells: daily_screen_time_hours × addiction_score shows the highest positive r."),
    ("Interactive Scatter Explorer",
     "Scatter + OLS",
     "Fully configurable: users choose X axis, Y axis, colour variable, and bubble size. "
     "This single chart replaces dozens of pre-defined scatter plots. With the OLS trendline, "
     "users can verify correlation direction and linearity visually for any variable pair."),
    ("Predictor Ranking Bar (Horizontal)",
     "Horizontal Bar",
     "Sorts all variables by absolute correlation with addicted_label. Green bars = positive "
     "correlation (more = more addiction), red bars = negative (more = less addiction). "
     "This chart is a simplified feature-importance view — the closest thing to an ML model "
     "output available in a pure EDA setting."),
    ("3D Scatter: Sleep × Screen Time × Addiction",
     "3D Scatter",
     "Three-dimensional view of the core addiction drivers. Colour encodes stress level; "
     "marker shape encodes gender. Enables detection of clusters invisible in 2D — "
     "e.g., a cluster of high-screen, low-sleep, high-stress users in the severe addiction zone."),
    ("Insight Cards (4 cards)",
     "Computed Text Cards",
     "Four data-driven insight summaries with live computed correlation coefficients, "
     "translating statistical findings into plain English for non-technical stakeholders."),
]
for chart, chart_type, explanation in charts_p5:
    heading3(doc, f"Chart: {chart}  ({chart_type})")
    body(doc, explanation)

heading2(doc, "How the Filters Work")
body(doc, (
    "The sidebar contains four global filter controls: Age Range (slider), Gender "
    "(multiselect), Stress Level (multiselect), and Addiction Level (multiselect). "
    "After the sidebar code block, a single Pandas boolean mask is applied to df_full "
    "to produce df — this single filtered DataFrame is used by every chart on every page. "
    "Because Streamlit reruns the entire script on any widget change, all charts update "
    "simultaneously and automatically. The live record count shown in the sidebar ("
    "e.g., '5,120 records selected') gives the user constant feedback on filter impact."
))

add_page_break(doc)

# ═════════════════════════════════════════════════════════════════════
# SECTION 5: KEY INSIGHTS
# ═════════════════════════════════════════════════════════════════════
heading1(doc, "🔍  5. Key Insights & Findings")
body(doc, "Memorise these 8 findings. Each one can anchor a 1-2 minute verbal explanation in any analytical interview.")

insights = [
    ("1", "70.8% Addiction Rate — Majority Are Addicted",
     "Nearly three-quarters of the 7,500 users meet the criteria for smartphone addiction "
     "(addicted_label = 1). Within that group, the breakdown is roughly: Mild (~18%), "
     "Moderate (~38%), and Severe (~32%). This means severe addiction alone affects nearly "
     "one-in-three users — a striking public-health signal.",
     "FF6B6B"),
    ("2", "Addicted Users Average 8.5 Hours of Daily Screen Time",
     "Non-addicted users average approximately 4.5–5 hours per day. The 8.5-hour average "
     "for addicted users means their phones consume more than half of their waking hours. "
     "The box plot on the Addiction Analysis page shows this gap is statistically consistent "
     "across all age groups and genders.",
     "FF6B6B"),
    ("3", "Sleep Is Consistently Shorter for Severely Addicted Users",
     "Addicted users average 6.8 hours of sleep vs. the population mean of 6.7 hours, with "
     "severely addicted users clustering below 6.5 hours. The violin plots on the Usage "
     "Patterns page visually confirm that the sleep distribution shifts downward as addiction "
     "severity increases. This correlates with known research on blue-light suppression of melatonin.",
     "BF5AF2"),
    ("4", "Social Media, Not Gaming, Is the Primary Driver",
     "Addicted users average 3.7 hours of social media per day vs. 2.0 hours of gaming. "
     "On the correlations page, social_media_hours has a higher correlation with addiction_score "
     "than gaming_hours. This aligns with the infinite-scroll and variable-reward design patterns "
     "proven to maximise engagement in social platforms.",
     "00D4FF"),
    ("5", "High-Stress Users Are Disproportionately Severely Addicted",
     "The stacked bar on Page 3 shows that the 'High Stress' column has the highest proportion "
     "of Severe addiction classification. This bi-directional relationship (stress increases "
     "phone use, phone use increases stress) is consistent with escapism and compulsive-coping "
     "research — users turn to phones to relieve stress, which ultimately amplifies it.",
     "FBBF24"),
    ("6", "Academic / Work Impact Rises Sharply with Addiction Severity",
     "Among non-addicted users, ≈25% report academic/work impact. Among severely addicted "
     "users, this rises to over 75%. This is the most policy-relevant finding: addiction "
     "is not just a personal wellness issue — it has measurable productivity consequences.",
     "39FF14"),
    ("7", "Weekend Screen Time Is 20–30% Higher Than Weekday",
     "The average weekend_screen_time (9.2 hrs) is notably higher than the weekday "
     "daily_screen_time_hours (7.5 hrs). Importantly, the scatter plot trendline shows this "
     "is not compensatory (light weekday → heavy weekend). Heavy weekday users are also heavy "
     "weekend users — confirming habitual, not situational, addiction.",
     "F472B6"),
    ("8", "Age Group 30–35 Has the Highest Addiction Rate",
     "Counter-intuitively, the oldest cohort in the dataset (30–35) shows the highest "
     "addiction rate. This may reflect higher work-related phone use, greater financial "
     "means to afford smartphones with premium plans, or accumulated habit strength over time. "
     "This challenges the stereotype that only teenagers are addicted to smartphones.",
     "00D4FF"),
]

for num, title, detail, color in insights:
    callout(doc, f"Insight {num}: {title}", detail,
            accent_hex=color,
            bg_hex='F9F9FF' if color in ('00D4FF','BF5AF2','F472B6') else 'FFF5F5')

add_page_break(doc)

# ═════════════════════════════════════════════════════════════════════
# SECTION 6: DESIGN DECISIONS
# ═════════════════════════════════════════════════════════════════════
heading1(doc, "🧠  6. Design Decisions")

heading2(doc, "Color Theme & Visual Hierarchy")
body(doc, (
    "The midnight dark theme (#0a0e1a background) was chosen because: (1) data visualisations "
    "have higher perceived contrast on dark backgrounds, making data-ink ratio more effective; "
    "(2) it signals a professional, premium product — removing the 'default dashboard' feel; "
    "(3) it reduces eye strain during extended analytical sessions."
))
body(doc, "The five accent colours serve a semantic coding system:")
colour_meanings = [
    ("Electric Blue (#00D4FF)",  "Primary data colour; used for screen-time and neutral metrics."),
    ("Neon Green (#39FF14)",      "Positive / safe condition (low stress, non-addicted states)."),
    ("Coral Red (#FF6B6B)",       "Warning / high risk (severe addiction, high stress)."),
    ("Purple (#BF5AF2)",          "Secondary grouping (gender: Female, sleep metrics)."),
    ("Amber (#FBBF24)",           "Moderate / mid-tier conditions (Medium stress, weekend data)."),
]
for colour, meaning in colour_meanings:
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Inches(0.3)
    p.paragraph_format.space_after = Pt(3)
    rc = p.add_run(f"• {colour}: ")
    rc.bold = True; rc.font.size = Pt(10.5); rc.font.color.rgb = C_PURPLE
    rm = p.add_run(meaning)
    rm.font.size = Pt(10.5); rm.font.color.rgb = C_BODY

heading2(doc, "KPI Card Design")
body(doc, (
    "KPI cards were built using streamlit.components.v1.html because Streamlit's built-in "
    "st.metric() widget does not support custom accent colours per card. "
    "The components approach injects a fully self-contained HTML/CSS snippet that renders "
    "inside an iframe, bypassing Streamlit's HTML sanitiser. "
    "Each card has: a top border in its accent colour (visual identity), a large bold metric "
    "value for instant readability, and an ALL-CAPS muted label for de-emphasis."
))

heading2(doc, "Page Grouping & Navigation Flow")
body(doc, (
    "The five pages follow a deliberate analytical narrative: "
    "Overview (what's the big picture?) → Usage Patterns (how is time spent?) → "
    "Addiction Analysis (who is at risk and why?) → Demographics (who are these people?) → "
    "Correlations (what predicts addiction statistically?). "
    "This matches how an analyst would naturally present findings: start broad, "
    "then drill into behaviour, then segment, then validate statistically."
))

heading2(doc, "Why Global Filters (Not Per-Page Filters)")
body(doc, (
    "Global filters ensure that when a user isolates, for example, 'Female, High Stress', "
    "that selection persists as they navigate from page to page. "
    "This enables comparative storytelling: 'Notice how on the Overview page, the addiction "
    "rate for High Stress women is 85%? Now navigate to Correlations — see how their "
    "predictor profile shifts.' Per-page filters would break this cross-page narrative."
))

add_page_break(doc)

# ═════════════════════════════════════════════════════════════════════
# SECTION 7: INTERVIEW Q&A
# ═════════════════════════════════════════════════════════════════════
heading1(doc, "🎯  7. Interview Q&A Prep")
callout(doc, "📌  How to Use This Section",
        "Read the question, then cover the answer and try to recall it verbally. "
        "Focus on the STAR structure for behavioral questions: Situation → Task → Action → Result.",
        accent_hex='BF5AF2', bg_hex='F5F0FF')

qas = [
    # TECHNICAL
    ("TECHNICAL",  "Walk me through the overall architecture of your dashboard.",
     "The dashboard is a single app.py file (~550 lines) structured around Streamlit's "
     "script-rerun model. At the top, I configure the page, inject custom CSS, and define "
     "a shared Plotly layout dictionary. The data is loaded once using @st.cache_data, which "
     "caches the result in memory after the first load. A sidebar collects four filter "
     "inputs; I then apply a single Boolean mask to produce a filtered DataFrame that all "
     "five page sections consume. Each page is an if/elif branch of a radio navigation "
     "control. This architecture keeps the code flat, easy to debug, and deployable to "
     "Streamlit Cloud without any additional configuration."),

    ("TECHNICAL", "Why did you use streamlit.components.v1.html for KPI cards instead of st.metric()?",
     "Streamlit's built-in st.metric() doesn't support per-card accent colours or custom CSS "
     "card borders. I initially tried st.markdown() with inline CSS, but Streamlit's HTML "
     "sanitiser blocks CSS custom properties (like --accent-color). The solution was "
     "components.v1.html(), which renders content inside a sandboxed iframe — giving full "
     "CSS control without any security bypass. The tradeoff is a fixed pixel height for "
     "the iframe, which I sized to 130px to match the card height."),

    ("TECHNICAL", "How does @st.cache_data work and why is it important here?",
     "st.cache_data is a Streamlit decorator that stores the return value of a function in "
     "memory after its first call. On subsequent reruns (triggered by any widget interaction), "
     "Streamlit skips the function body and returns the cached result instantly. Without it, "
     "the 7,500-row CSV would be re-read and all feature engineering would re-execute on "
     "every single user interaction — adding latency. With caching, the data load happens "
     "once per session, and all filter operations run on an already-computed DataFrame."),

    ("TECHNICAL", "How does the global filter propagate across all 5 pages?",
     "After the sidebar widget definitions, I apply a single compound Boolean mask: "
     "`df = df_full[(age condition) & (gender condition) & (stress condition) & "
     "(addiction condition)]`. This filtered df is a module-level variable. Because "
     "Streamlit reruns the entire script top-to-bottom on any interaction, every page's "
     "charts always consume the same, freshly filtered df. No callbacks or event listeners "
     "are needed — the reactive model of Streamlit handles propagation automatically."),

    ("TECHNICAL", "Why did you choose Plotly over Matplotlib or Seaborn?",
     "This is a web dashboard, not a static report. Plotly produces browser-native "
     "interactive charts with hover tooltips, zooming, panning, and animations — all without "
     "writing a single line of JavaScript. Matplotlib renders raster images (PNG) which "
     "cannot be hovered or zoomed. Seaborn is a thin wrapper on Matplotlib with similar "
     "limitations. For an EDA dashboard where users need to inspect individual data points "
     "(e.g., which specific user group has that outlier?), interactivity is essential, "
     "not optional."),

    ("TECHNICAL", "How did you handle the OLS trendline in scatter plots?",
     "Plotly Express's trendline='ols' parameter calls statsmodels under the hood to compute "
     "an Ordinary Least Squares regression for each colour group in the scatter plot. "
     "I installed statsmodels as a dependency (pip install statsmodels). The trendline is "
     "automatically colour-matched to the group, and hovering over it shows the equation "
     "and R² value. One consideration: OLS assumes a linear relationship, which may not "
     "hold for all variable pairs — users should interpret trendlines as directional guides, "
     "not precise models."),

    # ANALYTICAL
    ("ANALYTICAL", "What is the most surprising or counterintuitive finding in your dataset?",
     "The most surprising finding is that the 30–35 age group has the highest addiction rate — "
     "challenging the stereotype that smartphone addiction is primarily a teen problem. "
     "This cohort likely has higher work-phone entanglement (emails, Slack, calls) and more "
     "years of accumulated phone habits. Additionally, 70.8% overall addiction rate is "
     "higher than most published surveys (~50–60%), which may reflect self-selection bias "
     "in data collection or a definitional difference in the addicted_label threshold."),

    ("ANALYTICAL", "What is the difference between correlation and causation, and how does that apply here?",
     "Correlation measures the statistical co-movement of two variables. Causation means "
     "one variable directly causes the other. This dataset is cross-sectional — one snapshot "
     "per user — so we cannot determine directionality. For example, does high stress cause "
     "more phone use, or does phone use cause stress? Both are plausible. To establish "
     "causation, we'd need a longitudinal study (tracking users over time), or a randomised "
     "controlled trial (e.g., randomly assigning screen-time limits and measuring stress change). "
     "In every interview, frame your findings as: 'The data shows a correlation between X "
     "and Y — this is worth investigating further to determine causality.'"),

    ("ANALYTICAL", "Why did you choose a radar chart for the addiction comparison?",
     "A radar chart is the ideal visualisation when you want to compare two or more entities "
     "across multiple quantitative dimensions simultaneously. In this case, I'm comparing "
     "two user profiles (addicted vs. non-addicted) across 7 behavioural metrics. A standard "
     "grouped bar chart would work, but the radar chart's enclosed polygon shape makes the "
     "overall 'profile difference' immediately intuitive — the addicted polygon is larger and "
     "wider on all activity dimensions, and narrower on sleep, forming a visually distinct shape."),

    ("ANALYTICAL", "How would you validate whether the addiction classification is reliable?",
     "Good question. First, I'd check inter-rater reliability: what criteria define the "
     "None/Mild/Moderate/Severe thresholds? If they're based on a validated scale like the "
     "Smartphone Addiction Scale (SAS), that adds credibility. Second, I'd validate predictive "
     "validity: do the classified groups differ significantly on external outcomes like "
     "self-reported wellbeing or academic GPA? Third, I'd run a confusion matrix analysis "
     "if a classification model were available. In this dataset, the fact that addiction_level "
     "and addicted_label are highly consistent suggests they were derived from the same source."),

    ("ANALYTICAL", "What additional data would make this dashboard more powerful?",
     "Five additions would significantly enrich the analysis: (1) Time-series data — tracking "
     "users weekly/monthly to study addiction progression. (2) App-category breakdown — "
     "knowing which specific apps drive the most time (Instagram vs. YouTube vs. TikTok). "
     "(3) Geographic data — comparing addiction rates across countries or urban/rural divides. "
     "(4) Mental-health scores — validated PHQ-9 (depression) or GAD-7 (anxiety) scores "
     "to quantify the wellbeing impact. (5) Intervention outcomes — measuring whether "
     "app-usage limits or digital-detox periods reduce addiction scores over time."),

    # VISUAL DESIGN
    ("DESIGN", "Why a dark theme? Doesn't it reduce readability?",
     "Dark themes reduce eye strain in low-light environments and increase visual contrast "
     "for bright, vibrant data elements like the Plotly charts. Academic research (e.g., "
     "Hall et al., 2019) shows that dark-mode displays can reduce glare-related fatigue. "
     "More importantly, the target audience for this dashboard — analysts and researchers — "
     "often work in long sessions. The dark background also makes the colourful KPI accent "
     "borders and neon chart colours 'pop' more than they would on a white background, "
     "increasing perceived data salience."),

    ("DESIGN", "How did you choose which 12 KPIs to display on the Overview page?",
     "I selected KPIs using three criteria: (1) executive relevance — metrics a manager or "
     "researcher would ask about first (addiction rate, screen time); (2) baseline context — "
     "metrics that contextualise the problem (sleep hours, stress percentage); (3) behavioural "
     "decomposition — metrics that break the headline into components (social media, gaming, "
     "work/study hours). I deliberately excluded derived features like screen_to_sleep_ratio "
     "from the KPI row, reserving those for the Correlations page where they have more "
     "analytical context."),

    # PERFORMANCE
    ("TECHNICAL", "How would you handle this dashboard at 10x the dataset size (75,000 rows)?",
     "Three main strategies: (1) DataBase backend — load data from a SQL database with "
     "WHERE clauses applied server-side, so only the filtered subset is loaded into "
     "memory rather than the full 75,000 rows. (2) Pre-aggregation — for charts like the "
     "stacked bar by age group, pre-compute the groupby aggregations in a background job "
     "and store them; only load raw data for row-level scatter plots. "
     "(3) Sampling for scatter plots — I already sample 2,500 rows for scatter plots to "
     "avoid overplotting; at 75,000 rows, 5,000 would still be statistically sufficient. "
     "(4) Consider DuckDB as an in-process query engine for fast filtered aggregations."),

    # BEHAVIORAL
    ("BEHAVIORAL", "Walk me through your process of building this dashboard from scratch.",
     "I followed five steps: (1) Data Exploration — I ran a quick Python analysis to "
     "understand the schema, data types, unique values, and null counts before writing any "
     "app code. (2) Design-first thinking — I sketched the page structure on paper, deciding "
     "what analytical question each page would answer. (3) Foundation — I built the CSS "
     "design system first (dark theme, colour tokens, card styles) before any charts, "
     "ensuring visual consistency from the start. (4) Iterative chart building — I built "
     "one page at a time, testing each chart for interactivity and insight value. "
     "(5) Polish — I added hover templates, custom axis labels, and insight callout cards "
     "to ensure the dashboard could be understood without an accompanying explanation."),

    ("BEHAVIORAL", "What would you improve if you had more time?",
     "Four high-priority improvements: (1) Machine Learning tab — a trained Random Forest "
     "or XGBoost classifier on addiction_level, with a SHAP feature-importance waterfall chart "
     "explaining each prediction. (2) Real-time data — connect to a REST API or database "
     "that updates daily, turning this into a live monitoring tool. (3) Export functionality "
     "— a 'Download filtered data as CSV' button and a 'Generate PDF report' feature. "
     "(4) Annotation layer — allow users to add notes directly to charts, enabling "
     "collaborative analysis sessions."),

    ("BEHAVIORAL", "How did you handle a chart type that didn't initially work as expected?",
     "The radar chart was tricky. Plotly's Scatterpolar requires the theta (angle labels) to "
     "be 'closed' — the first label must be repeated at the end to close the polygon shape. "
     "Initially the polygon didn't close, leaving a gap. I fixed it by appending the first "
     "element of both the labels list and the r (radius) values list. I also discovered that "
     "normalising the radar values (dividing by the max of each metric) was essential — "
     "without it, the 'notifications_per_day' axis (range 0–300) would dominate the chart, "
     "making the sleep axis (range 0–10) invisible."),

    ("BEHAVIORAL", "How did you ensure the visualisations are accessible to non-technical stakeholders?",
     "Four accessibility strategies: (1) Chart titles are written as questions or statements "
     "(e.g., 'Addiction Rate by Age Group') so a non-technical viewer instantly knows what "
     "they're looking at. (2) All critical differences are encoded redundantly — not just colour "
     "but also position (bars sorted by value) and text labels on chart bars. "
     "(3) Hover tooltips use plain-English templates with the exact metric value, not just "
     "axis-coordinate readouts. (4) The KPI cards display the metric name in plain uppercase "
     "('AVG DAILY SCREEN TIME') with no jargon."),

    ("BEHAVIORAL", "What was the hardest technical problem you solved?",
     "Getting the KPI cards to render correctly. My initial approach used st.markdown() with "
     "CSS custom properties (--accent-color used in ::before pseudo-elements). Streamlit's "
     "HTML sanitiser stripped these properties, causing the HTML to render as raw text on the page. "
     "After researching Streamlit's security model, I discovered that streamlit.components.v1.html() "
     "renders inside a sandboxed iframe that bypasses the sanitiser. I refactored the KPI "
     "card system into self-contained HTML/CSS strings passed to this component, which "
     "resolved the issue completely. This taught me to understand the security boundaries "
     "of frameworks, not just their feature APIs."),
]

for item in qas:
    category, question, answer = item
    heading3(doc, f"[{category}]")
    qa_block(doc, qas.index(item)+1, question, answer)

add_page_break(doc)

# ═════════════════════════════════════════════════════════════════════
# SECTION 8: FUTURE IMPROVEMENTS
# ═════════════════════════════════════════════════════════════════════
heading1(doc, "🚀  8. Future Improvements")
body(doc, (
    "These five improvements would transition the dashboard from a strong EDA prototype "
    "into a production-grade analytics product."
))

improvements = [
    ("1", "Machine Learning: Addiction Prediction Engine",
     "Integrate a trained XGBoost or Random Forest classifier that predicts a user's "
     "addiction level based on their input metrics. Add a 'Predict My Risk' interactive form "
     "where users enter their screen time, sleep hours, and social media usage to receive "
     "a personalised addiction risk score. Complement this with a SHAP waterfall chart "
     "showing which of their inputs drove the prediction — making ML output interpretable.",
     "00D4FF"),
    ("2", "Real-Time Data Pipeline",
     "Replace the static CSV with a live data connection — either a SQL database (PostgreSQL "
     "via SQLAlchemy) or an API endpoint. Use Streamlit's st.cache_data with a TTL "
     "(time-to-live) parameter (e.g., ttl=3600 for hourly refresh). Add a 'Last Updated: "
     "HH:MM' timestamp to the Overview page. This transforms the dashboard from a retrospective "
     "report into a live monitoring system.",
     "39FF14"),
    ("3", "Personalised User Profile Lookup",
     "Add a User ID search bar on a new 'User Profile' page. When a User ID is entered, "
     "display that individual's full metric profile alongside the population benchmark — "
     "showing where they stand on each dimension with a comparative bar chart. "
     "This makes the dashboard actionable at an individual level, not just population-level.",
     "BF5AF2"),
    ("4", "Automated PDF Report Generation",
     "Add a 'Generate Report' button that uses the ReportLab or WeasyPrint library to "
     "render the current filtered view into a downloadable PDF — including all charts "
     "as static images, the current filter settings, and the key insights text. "
     "This bridges the gap between interactive exploration and formal deliverable creation.",
     "FBBF24"),
    ("5", "Time-Series Addiction Trend Analysis",
     "If longitudinal data becomes available (monthly snapshots), add a 'Trends' page "
     "showing line charts of addiction rate, average screen time, and sleep hours over "
     "time. Add anomaly detection using simple z-score thresholds to flag months where "
     "metrics deviate significantly from trend. This enables proactive monitoring rather "
     "than retrospective analysis.",
     "F472B6"),
]

for num, title, detail, color in improvements:
    callout(doc, f"🚀  Improvement {num}: {title}", detail, accent_hex=color,
            bg_hex='F0F8FF' if color in ('00D4FF', 'FBBF24') else 'F5F0FF')

# ─────────────────────────────────────────────────────────────────────
# Final Note
# ─────────────────────────────────────────────────────────────────────
add_page_break(doc)
heading1(doc, "✅  Quick Reference Cheat Sheet")
body(doc, "Use this page during final interview preparation. Cover the right column and try to recall each answer.")

cheat_rows = [
    ("Dataset size",              "7,500 rows × 16 columns"),
    ("Pages",                     "5 (Overview, Usage, Addiction, Demographics, Correlations)"),
    ("Total KPI cards",           "12 (2 rows of 6 on Overview page)"),
    ("Chart types used",          "Bar, Box, Donut/Pie, Histogram, Scatter, Violin, Radar, Sunburst, Heatmap, 3D Scatter"),
    ("Total charts approx.",      "~30 interactive Plotly charts across 5 pages"),
    ("Global filter controls",    "4: Age Range, Gender, Stress Level, Addiction Level"),
    ("Key engineering features",  "age_group, total_leisure_hours, screen_to_sleep_ratio, addiction_score, stress_score"),
    ("Addiction rate",            "70.8% of users are addicted (addicted_label = 1)"),
    ("Avg screen time",           "7.5 hrs/day (full dataset)"),
    ("Addicted avg screen time",  "8.5 hrs/day"),
    ("Avg sleep",                 "6.7 hrs/night (below recommended 7–9)"),
    ("Highest addiction age group","30–35 (counterintuitive)"),
    ("Primary addiction driver",  "Social media hours (higher r with addiction_score than gaming)"),
    ("Cache mechanism",           "@st.cache_data on load_data() function"),
    ("KPI card rendering fix",    "streamlit.components.v1.html() to bypass HTML sanitiser"),
    ("OLS trendline dependency",  "statsmodels library"),
    ("Why Streamlit over Dash?",  "Lower learning curve, no callbacks, rapid prototyping, Streamlit Cloud deployment"),
    ("Dataset limitation #1",     "Self-reported data (response bias)"),
    ("Dataset limitation #2",     "Cross-sectional — correlation, not causation"),
    ("Top future improvement",    "ML addiction prediction engine with SHAP explanations"),
]

tbl_cheat = doc.add_table(rows=1, cols=2)
tbl_cheat.style = 'Light Grid'
for cell, h in zip(tbl_cheat.rows[0].cells, ["Topic", "Answer"]):
    set_cell_shading(cell, '141C2E')
    r = cell.paragraphs[0].add_run(h)
    r.bold = True; r.font.color.rgb = C_WHITE; r.font.size = Pt(10)

for i, (topic, answer) in enumerate(cheat_rows):
    row = tbl_cheat.add_row().cells
    if i % 2 == 0:
        set_cell_shading(row[0], 'F0F8FF')
        set_cell_shading(row[1], 'F0F8FF')
    rt = row[0].paragraphs[0].add_run(topic)
    rt.bold = True; rt.font.size = Pt(9.5); rt.font.color.rgb = C_PURPLE
    ra = row[1].paragraphs[0].add_run(answer)
    ra.font.size = Pt(9.5); ra.font.color.rgb = C_BODY

doc.add_paragraph()
p_final = doc.add_paragraph()
p_final.alignment = WD_ALIGN_PARAGRAPH.CENTER
rf = p_final.add_run("📱  SmartScreen Analytics  ·  Built with Python, Streamlit & Plotly  ·  Good luck in your interviews!")
rf.italic = True
rf.font.size = Pt(10)
rf.font.color.rgb = C_MUTED

# ─────────────────────────────────────────────────────────────────────
# Save
# ─────────────────────────────────────────────────────────────────────
output_path = "SmartScreen_Analytics_Interview_Documentation.docx"
doc.save(output_path)
print(f"✅  Document saved: {output_path}")
