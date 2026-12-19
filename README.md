# Lakshya - Career & Campus Intelligence
Built by **Harischandra Prasad Vissamsetti, M.C.A**

Challenge: Problem Statement 01, AI-Powered Education & Career Intelligence Platform (admission assistant, student management,
performance prediction, resume analyzer, career recommendation, learning path, interview assistant).

## Run
    pip install -r requirements.txt
    python app.py        # http://127.0.0.1:5000
    python -m pytest tests

## Modules
Career Compass (validated skills/interests/subjects, 155 skills, 59 careers) · Progress Predictor (6 inputs, live sliders, GBM model) ·
Resume ATS Check (keyword match vs role/job description, structure, impact, parse preview) · Learning Path (prerequisite-ordered phases) ·
Interview Practice (max 7 questions, meaning-based scoring, gibberish/off-topic detection, model answers) ·
Admission Desk (Class 10 to master's, central/state/deemed/private, FAQ) · Student Manager (roster, early-warning risk, CSV).
Languages: English, Telugu, Hindi (interface + all generated feedback). No external API is used, so no API page is shown.

## Honest notes
Predictor trains on synthetic data (retrain on real anonymised records). Salaries and admission rules are indicative; verify on official sources.
Career descriptions, interest/subject names and interview question text are English in all languages.
