# Lakshya · Career & Campus Intelligence

AI-powered platform that guides a learner from the first admission question to the first job,
and gives colleges an early-warning view of students who need support.
Interface and generated feedback in **English, Telugu and Hindi**.

**Built by Harischandra Prasad Vissamsetti, M.C.A**

## Modules
| Module | What it does |
|---|---|
| Career Compass | Validated skills, interests and subjects matched to careers |
| Progress Predictor | Final score, risk level, best next actions (live sliders) |
| Resume ATS Check | ATS-style score, keyword match to a role or job description |
| Learning Path | Phased roadmap with weeks, resources and mini projects |
| Interview Practice | Up to 7 role-based questions, meaning-based scoring |
| Admission Desk | Routes and institutions from Class 10 to master's |
| Student Manager | Roster, risk flags, analytics, CSV export |

## Run locally
    pip install -r requirements.txt
    python app.py            # open http://127.0.0.1:5000
    python -m pytest tests   # 7 tests

## Tech stack
Python · Flask · scikit-learn · pandas · NumPy · SQLite · pypdf · python-docx · HTML/CSS/JavaScript

## Screenshots
![Home](docs/screens/01_home.png)
![Career Compass](docs/screens/02_careers.png)

## Documentation
See `docs/Lakshya_Documentation.pdf`.

## Honest notes
- The predictor is trained on synthetic data; retrain on real, anonymised records before real use.
- Salaries and admission rules are indicative; verify on official sources.
- Some content tables (career descriptions, interview questions) are English only.

## License
MIT (add a LICENSE file if you want to open-source it)
