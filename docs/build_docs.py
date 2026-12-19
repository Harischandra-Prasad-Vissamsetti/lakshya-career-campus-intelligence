import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import engine as E, data_more, data_adm
from data_kb import SKILLS, CAREERS
B = os.path.dirname(os.path.abspath(__file__)); SC = os.path.join(B, "screens")
M = E.bundle()["metrics"]; NQ = sum(len(v[1]) for v in data_more.IQ.values())
VIO, PINK = RGBColor(0x6d, 0x5e, 0xfc), RGBColor(0xd9, 0x3a, 0x8a)
d = Document(); s = d.sections[0]; s.left_margin = s.right_margin = Inches(0.9); s.top_margin = s.bottom_margin = Inches(0.85)
n = d.styles["Normal"]; n.font.name = "Calibri"; n.font.size = Pt(10.5); n.paragraph_format.space_after = Pt(5); n.paragraph_format.line_spacing = 1.12
for nm, sz, col in [("Heading 1", 18, VIO), ("Heading 2", 13, PINK), ("Heading 3", 11, VIO)]:
    h = d.styles[nm]; h.font.name = "Calibri"; h.font.size = Pt(sz); h.font.bold = True; h.font.color.rgb = col
def shade(c, hx):
    p = c._tc.get_or_add_tcPr(); sh = OxmlElement("w:shd"); sh.set(qn("w:val"), "clear"); sh.set(qn("w:fill"), hx); p.append(sh)
def para(t, b=False, i=False, sz=None, col=None, al=None):
    p = d.add_paragraph(); r = p.add_run(t); r.bold = b; r.italic = i
    if sz: r.font.size = Pt(sz)
    if col: r.font.color.rgb = col
    if al: p.alignment = al
    return p
def bl(items):
    for t in items: d.add_paragraph(t, style="List Bullet")
def table(head, rows, widths=None):
    t = d.add_table(rows=1, cols=len(head)); t.style = "Table Grid"
    for i, h in enumerate(head):
        c = t.rows[0].cells[i]; c.text = ""; r = c.paragraphs[0].add_run(h); r.bold = True; r.font.color.rgb = RGBColor(255, 255, 255); shade(c, "6D5EFC")
    for row in rows:
        cs = t.add_row().cells
        for i, v in enumerate(row): cs[i].text = str(v)
    for r in t.rows:
        for c in r.cells:
            for p in c.paragraphs:
                for x in p.runs: x.font.size = Pt(9.5)
    if widths:
        for r in t.rows:
            for i, w in enumerate(widths): r.cells[i].width = Inches(w)
    d.add_paragraph()
def pic(f, w=6.3, cap=None):
    p = os.path.join(B, f)
    if os.path.exists(p):
        d.add_picture(p, width=Inches(w)); d.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
        if cap: para(cap, i=True, sz=9, al=WD_ALIGN_PARAGRAPH.CENTER)
# footer credit on every page
f = s.footer.paragraphs[0]; f.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = f.add_run("Lakshya · Built by Harischandra Prasad Vissamsetti, M.C.A"); r.font.size = Pt(8.5); r.font.color.rgb = RGBColor(0x66, 0x66, 0x88)

# ---- cover ----
for _ in range(5): d.add_paragraph()
para("LAKSHYA", b=True, sz=46, col=VIO, al=WD_ALIGN_PARAGRAPH.CENTER)
para("Career & Campus Intelligence Platform", sz=18, col=PINK, al=WD_ALIGN_PARAGRAPH.CENTER)
para("Problem Statement 01: AI-Powered Education & Career Intelligence Platform", sz=12, al=WD_ALIGN_PARAGRAPH.CENTER)
d.add_paragraph()
para("Project Documentation", b=True, sz=16, al=WD_ALIGN_PARAGRAPH.CENTER)
for _ in range(7): d.add_paragraph()
para("Built by", sz=11, al=WD_ALIGN_PARAGRAPH.CENTER)
para("Harischandra Prasad Vissamsetti, M.C.A", b=True, sz=18, col=VIO, al=WD_ALIGN_PARAGRAPH.CENTER)
para("December 2026", sz=11, al=WD_ALIGN_PARAGRAPH.CENTER)
d.add_page_break()

# ---- contents ----
d.add_heading("Contents", 1)
for i, t in enumerate(["Project Overview", "Problem Statement", "Proposed Solution", "System Architecture", "Technologies and Tools Used", "Implementation Methodology",
    "AI/ML Model Details", "Dataset Information", "API Integrations", "Screenshots of the Application", "Challenges Faced", "Future Enhancements"], 1):
    para(f"{i:02d}   {t}")
para("A    Status of work and remaining steps (honest completion report)")
para("B    How to install, run and test")
d.add_page_break()

# 01
d.add_heading("01  Project Overview", 1)
para("Lakshya (Sanskrit/Telugu/Hindi for \"goal\" or \"aim\") is a web platform that accompanies a learner from the first admission question to the first job interview, and gives colleges a clean early-warning view of students who need support. It covers all seven areas of the official challenge in one application: admission assistant, smart student management, student performance prediction, resume analyzer, career recommendation engine, personalized learning path generator and interview preparation assistant.")
para("The platform runs fully offline on a normal laptop, needs no paid service or external API, and offers its interface and generated feedback in English, Telugu and Hindi.")
table(["Item", "Value"], [["Project name", "Lakshya"], ["Challenge", "Problem Statement 01 - AI-Powered Education & Career Intelligence Platform"], ["Builder", "Harischandra Prasad Vissamsetti, M.C.A"],
    ["Form factor", "Responsive web application (desktop and mobile), light and dark themes"], ["Skills recognised", len(SKILLS)], ["Careers mapped", len(CAREERS)],
    ["Interview questions", f"{NQ} across {len(data_more.IQ)} tracks"], ["Admission routes / institutions", f"{len(E.PATHS)} routes / {len(E.INSTS)} institutions and systems"], ["Languages", "English, Telugu, Hindi"]], [2.0, 4.6])

# 02
d.add_heading("02  Problem Statement", 1)
para("Official challenge: build an AI-Powered Education & Career Intelligence Platform. The listed areas are an AI admission assistant, smart student management, student performance prediction, an AI resume analyzer, a career recommendation engine, a personalized learning path generator and an AI interview preparation assistant.")
d.add_heading("Problems observed in the starting code and in real use", 2)
bl(["Career matching knew only a handful of skills (for example C and C++ were missing) and silently ignored anything typed that it did not know, so garbage input looked valid.",
    "The performance predictor asked for nine inputs, including low-value ones, and showed raw model metrics that confuse students.",
    "Resume scoring was a simple checklist, not an applicant-tracking-system (ATS) style review.",
    "Interview scoring depended on a fixed trained keyword list, so a correct answer worded differently scored badly and nonsense could score points.",
    "Admission help covered one sample college and could not guide a learner after Class 10, Intermediate or a degree, nor compare central, state and private routes.",
    "Language switching changed only the menu; results stayed English. A developer-oriented API page added clutter for students."])

# 03
d.add_heading("03  Proposed Solution", 1)
para("Lakshya replaces the earlier prototype with a redesigned product that fixes each problem above and keeps all seven challenge modules.")
table(["Module", "What it does", "How it addresses the gap"], [
 ["Career Compass", f"Matches skills, interests and favourite subjects to {len(CAREERS)} careers; explains each match and the missing skills.", f"{len(SKILLS)} skills with aliases; every typed entry is validated (recognised, did-you-mean, moved to the right box, or rejected)."],
 ["Progress Predictor", "Predicts the final score, a likely range and the risk level; shows what moves the score and the best next actions.", "Six meaningful inputs, live sliders, no raw model metrics."],
 ["Resume ATS Check", "Scores a resume out of 100 on keyword match, structure, impact, contact, length and red flags; shows what an ATS parses.", "Matches against a target role or a pasted job description; produces a fix list and a print report."],
 ["Learning Path", "Builds a phased roadmap with weeks, free resources, mini projects and tutorial links.", "Accepts any validated skills as well as a target career; prerequisites are added automatically."],
 ["Interview Practice", "A round of at most 7 role-related questions with feedback and a model answer after each.", "Meaning-based scoring; gibberish, off-topic and copied-question answers are detected."],
 ["Admission Desk", "Eligible routes, entrance exams and institutions for Class 10, Class 12, diploma, degree and master's learners, plus FAQ search.", "Central, state, deemed, private and system institutions (polytechnic, ITI, junior colleges)."],
 ["Student Manager", "Roster, risk flags, attention list, programme averages and CSV export.", "Only the data that matters; demo data can be cleared in one click."]], [1.3, 2.7, 2.6])

# 04
d.add_heading("04  System Architecture", 1)
para("Lakshya is a three-layer application. The browser UI talks to a Flask REST layer using JSON; the language is sent on every call (X-Lang header), so server-generated messages are returned in the chosen language. Engines share one knowledge base, so a skill means the same thing in career matching, resume scoring and learning paths.")
pic("architecture.png", 6.4, "Figure 1. Lakshya architecture")
d.add_heading("Design decisions", 2)
bl(["Shared vocabulary: one skill library with aliases feeds career matching, resume keyword detection and learning paths.",
    "Stateless engines: only students and the trained model are stored (SQLite and joblib).",
    "Offline first: no third-party API or network call is required at runtime.",
    "Language by header: engines return localized text; the browser only formats it."])

# 05
d.add_heading("05  Technologies and Tools Used", 1)
table(["Layer", "Technology", "Purpose"], [["Backend", "Python 3, Flask", "REST endpoints and page serving"], ["Machine learning", "scikit-learn (Gradient Boosting, TF-IDF), NumPy, pandas, joblib", "Score/risk prediction, career matching, answer and FAQ similarity"],
 ["Documents", "pypdf, python-docx", "Resume text extraction from PDF/DOCX"], ["Storage", "SQLite", "Student records"], ["Frontend", "HTML5, CSS3 (variables, glass and gradient design), vanilla JavaScript", "Single-page interface with live validation, SVG charts and theme toggle"],
 ["Quality", "pytest, Playwright (browser checks)", "Automated tests and screenshots"], ["Documentation", "python-docx, LibreOffice, Mermaid", "This document, PDF export and the architecture diagram"]], [1.3, 2.9, 2.4])

# 06
d.add_heading("06  Implementation Methodology", 1)
for t, x in [("Step 1 - Audit the prototype", "Read all modules, listed weaknesses against the challenge and the owner's requirements."),
 ("Step 2 - Knowledge base", f"Wrote a compact data format for {len(SKILLS)} skills, {len(CAREERS)} careers, interests and subjects (96 interests, 48 subjects), interview questions with model answers, and admission routes, exams, institutions and FAQs."),
 ("Step 3 - Engines", "Implemented validation, recommendation, learning path, predictor, ATS scoring, interview scoring and admission logic as separate testable functions."),
 ("Step 4 - API and storage", "Exposed the engines through a small JSON API and stored student records in SQLite. The developer API page and outbound alert integrations were removed because users do not need them."),
 ("Step 5 - Interface", "Designed a new colourful sidebar interface (a distinct colour per module), live tag validation, SVG gauges, a tile-based home page and a three-language layer."),
 ("Step 6 - Verification", "Seven automated tests cover validation, garbage rejection, predictor ordering, interview edge cases, all admission levels, Telugu output and student statistics. Every page was opened in a real browser and checked for script errors.")]:
    d.add_heading(t, 3); para(x)
d.add_heading("How the main logic works", 2)
bl(["Validation: normalise text, look up name or alias; otherwise look in the other two vocabularies (move it); otherwise fuzzy match (cut-off 0.8) to suggest a fix; otherwise reject.",
    "Career score = 0.45 x TF-IDF cosine + 0.30 x required-skill coverage + 0.15 x interest overlap + 0.10 x subject hit.",
    "Learning path: collect missing skills, add unmet prerequisites recursively, order by dependency then effort, split into Foundation / Core / Advanced and convert hours to weeks using the learner's weekly hours and level.",
    "Resume score (100): keyword match 35, structure 20, impact 20, contact 10, length 10, red flags 5. Short resumes are capped.",
    "Interview score (100): key-idea coverage 50, relevance to the model answer 15, depth 10, structure 15, clarity 10. Nonsense is rejected; off-topic answers are capped at 10.",
    "Admission: a route is Eligible if stream and marks meet the typical criteria, Borderline if marks are within 5 points, otherwise Not yet eligible, with the reason stated."])

# 07
d.add_heading("07  AI/ML Model Details", 1)
d.add_heading("Performance prediction", 2)
para(f"A Gradient Boosting Regressor predicts the final score (0-100) and a Gradient Boosting Classifier estimates the probability of scoring below 55 (risk). Inputs: attendance, previous CGPA, internal marks, assignments submitted on time, weekly study hours and number of backlogs. Held-out test results (20 percent split) on the synthetic dataset: R-squared {M['r2']}, mean absolute error {M['mae']} marks, ROC-AUC {M['auc']} for risk. The likely range shown to users is the prediction plus or minus the test error.")
bl(["Explanation: for each input the model is re-run with a typical (median) value; the difference is the effect shown as \"what is moving your score\".",
    "Advice: the model is re-run with realistic improvements (for example +10 attendance points) and the actions are ranked by predicted gain.",
    "Risk levels: High at 55 percent probability or more, Medium from 25 percent, otherwise Low."])
d.add_heading("Other intelligent components", 2)
table(["Component", "Technique", "Notes"], [["Career recommendation", "TF-IDF vectors with cosine similarity blended with explicit overlap", "Explainable: shows matched and missing skills"],
 ["Skill validation", "Alias dictionary plus difflib fuzzy matching", "Rejects unknown words instead of ignoring them"],
 ["Interview scoring", "Concept groups with synonyms and stemming, TF-IDF similarity to a model answer, gibberish and off-topic detection", "Works for answers the system has never seen"],
 ["Admission FAQ", "TF-IDF retrieval over curated answers", "Returns related questions"],
 ["Resume ATS", "Pattern extraction, section detection, skill matching against role or job description", "Deterministic and offline"]], [1.6, 2.9, 2.1])
para("Limitation: the predictor is trained on synthetic data. It supports mentors and students and is not a verdict. Retrain on real, anonymised college records before relying on it.", i=True)

# 08
d.add_heading("08  Dataset Information", 1)
table(["Dataset", "Content", "Source / note"], [
 ["Student performance (training)", "3,500 synthetic students, six features and a final score; fixed random seed 42", "Generated by relationships documented in the code (attendance, prior CGPA, internal marks and study time dominate, backlogs reduce the score) with random noise. Real student records are private."],
 ["Skill library", f"{len(SKILLS)} skills in 19 categories with aliases, effort hours, prerequisites, resource and mini project", "Compiled from public curricula and learning platforms; verify resources before publishing."],
 ["Career library", f"{len(CAREERS)} careers with skills, interests, subjects, indicative fresher salary range (lakh per annum), demand and entry route", "Indicative guidance only, not guaranteed figures."],
 ["Interests and subjects", "96 interests in 6 groups and 48 subjects in 5 groups with aliases", "Shared vocabulary for matching."],
 ["Interview bank", f"{NQ} questions in {len(data_more.IQ)} tracks, each with a model answer and concept groups", "Common public interview topics, original wording."],
 ["Admission knowledge", f"{len(E.PATHS)} routes, {len(data_adm.EXAMS)} entrance/selection entries, {len(E.INSTS)} institutions and systems, {len(data_adm.FAQS)} FAQs", "General public information; always verify on the official notification."],
 ["Demo students", "24 generated demo records (clearable)", "For demonstration only."]], [1.5, 2.6, 2.5])

# 09
d.add_heading("09  API Integrations", 1)
para("Lakshya needs no external or paid API. Its own JSON endpoints connect the interface to the engines; a developer-facing API page and outbound webhook/e-mail integrations were deliberately removed because ordinary users do not need them. The endpoints are internal to the application.")
table(["Endpoint", "Method", "Purpose"], [["/api/meta", "GET", "Vocabulary, careers, tracks, levels and states for the interface"], ["/api/validate", "POST", "Live validation of skills, interests and subjects"],
 ["/api/careers", "POST", "Career recommendations"], ["/api/pathway", "POST", "Learning path"], ["/api/predict", "POST", "Score and risk prediction"], ["/api/resume", "POST", "ATS resume analysis (file or text)"],
 ["/api/interview/questions, /evaluate", "GET, POST", "Question set (max 7) and answer scoring"], ["/api/admission/eligibility, /institutions, /ask", "POST, GET, POST", "Routes, institutions, FAQ answers"],
 ["/api/students, /stats, /export.csv", "GET, POST, DELETE", "Student manager"]], [2.6, 1.2, 2.8])
para("All endpoints accept an X-Lang header (en, te, hi). Errors return {ok:false, error:message} with a localized message. Optional third-party integrations (e-mail or messaging alerts for at-risk students) are listed under Future Enhancements.")

# 10
d.add_heading("10  Screenshots of the Application", 1)
for f, c in [("01_home.png", "Home: brand, tiles for every module, builder credit"), ("02_careers.png", "Career Compass with live validation (green recognised, amber did-you-mean, red rejected)"),
 ("03_predict.png", "Progress Predictor with live sliders, gauge, drivers and best actions"), ("04_resume.png", "Resume ATS Check report"), ("05_path.png", "Learning Path with phases, weeks and resources"),
 ("06_interview.png", "Interview Practice question screen"), ("07_admission.png", "Admission Desk: Class 12 MPC learner in Andhra Pradesh"), ("08_students.png", "Student Manager"),
 ("09_telugu.png", "Telugu interface (Progress Predictor)"), ("10_hindi.png", "Hindi interface (Career Compass)")]:
    pic("screens/" + f, 6.4, "Figure: " + c)
pic("screens/11_mobile.png", 2.4, "Figure: Mobile layout")

# 11
d.add_heading("11  Challenges Faced", 1)
table(["Challenge", "How it was handled"], [
 ["Unbounded skill space (every language, tool and profession)", "Compact data format, alias dictionary, categories, and validation that rejects what is not recognised."],
 ["Judging free-text interview answers fairly", "Concept groups with synonyms, stemming, similarity to a model answer, and explicit checks for nonsense, copying and off-topic text."],
 ["No real student data", "Synthetic dataset with documented relationships and honest labelling; retraining path described."],
 ["Accuracy of admission and salary facts", "Kept to stable, general facts; added a disclaimer and links to official bodies; marked all figures indicative."],
 ["Three-language output", "Server returns localized messages by header; the UI dictionary covers all labels. Large content tables remain English (see Section A)."],
 ["Tooling limits during the build", "A parallel data-writing approach was stopped by a usage limit, so a smaller, compact knowledge base was written directly and verified."]], [2.6, 4.0])

# 12
d.add_heading("12  Future Enhancements", 1)
bl(["Translate career descriptions, interest and subject names, interview question text and institution details into Telugu and Hindi; accept Telugu/Hindi typing in search and tag boxes; add more Indian languages.",
    "Expand the knowledge base to several hundred careers, 20+ interview tracks (cloud, testing, design, civil, mechanical, electrical, healthcare, banking and government exams) and all central/state universities, verified against official lists.",
    "Train the predictor on real, anonymised college data and add fairness checks and per-course models.",
    "Add accounts, mentor notes and optional e-mail or messaging alerts for at-risk students.",
    "Voice-based mock interviews with speech scoring and answers in Indian languages.",
    "Resume builder with ATS-safe templates and one-click keyword suggestions; export reports as PDF.",
    "Live exam calendar and counselling reminders fed from official notifications.",
    "Progressive web app for offline use on low-end phones."])
d.add_page_break()

# A
d.add_heading("A  Status of work and remaining steps", 1)
para("This section records exactly what is complete and what is still to do, so nothing is overstated.")
table(["Requested item", "Status", "Remaining step"], [
 ["Career Compass covers all skills, interests and subjects; unrecognised input is validated", "Done for the current library (155 skills, 96 interests, 48 subjects, 59 careers)", "Grow the library to every niche skill and career; add Telugu/Hindi aliases."],
 ["Progress Predictor professional, stylish, no unnecessary data", "Done (6 inputs, live gauge, drivers, actions)", "Retrain on real data."],
 ["Resume check advanced ATS style", "Done (keyword match to role or job description, structure, impact, parse preview, print report)", "Add ATS-safe template builder and PDF export."],
 ["Learning path with better skill recognition", "Done (validated skills, career or custom targets)", "Verify resource links per skill."],
 ["Interview: max 7 questions, public and correct data, handles any answer", "Done for 8 tracks and 62 questions", "Add the remaining tracks; native-language answers."],
 ["Admission for every class, state and central institutions", "Done for all five stages with 46 routes and 77 institutions", "Expand and verify institution list; add dates from official notifications."],
 ["Student Manager professional and meaningful", "Done", "Accounts and mentor notes."],
 ["API section only if necessary", "Removed from the interface", "None."],
 ["Language change affects everything", "Partly done: menus, labels, validation messages, predictor, resume, interview feedback and admission reasons change language", "Translate content tables (career descriptions, interests, subjects, questions, institutions) and support Telugu/Hindi typing."],
 ["Builder credit", "Done (sidebar, footer, print report, CSV export, this document)", "None."],
 ["New name, logo, colourful modern design", "Done (Lakshya)", "Native-speaker review of Telugu and Hindi wording."],
 ["Project documentation with the 12 required sections", "Done (this document)", "Re-capture screenshots after any UI change."]], [2.3, 2.3, 2.0])
d.add_heading("B  How to install, run and test", 1)
bl(["Install Python 3.10 or later.", "Unzip the project, open a terminal in the folder and run: pip install -r requirements.txt", "Start: python app.py  (opens at http://127.0.0.1:5000). The first start trains the model in a few seconds.",
    "Test: python -m pytest tests  (7 tests).", "To retrain on your own data, replace the training function in engine.py with your CSV loader (columns: attendance, prev_gpa, internal_avg, assignment_pct, study_hours, backlogs, final score) and delete data/model.joblib.",
    "Upload this document (PDF or DOCX, under 10 MB) to the challenge portal."])
para("Built by Harischandra Prasad Vissamsetti, M.C.A", b=True, col=VIO, al=WD_ALIGN_PARAGRAPH.CENTER)
d.save(os.path.join(B, "Lakshya_Documentation.docx"))
