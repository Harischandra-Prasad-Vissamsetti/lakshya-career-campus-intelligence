"""Lakshya - career & campus intelligence. Built by Harischandra Prasad Vissamsetti, M.C.A.   Run: python app.py"""
import os, sqlite3, random, csv, io
from flask import Flask, render_template, request, jsonify, Response
import engine as E

BASE = os.path.dirname(os.path.abspath(__file__))
DB = os.environ.get("LAKSHYA_DB", os.path.join(BASE, "data", "lakshya.db"))
def conn():
    c = sqlite3.connect(DB); c.row_factory = sqlite3.Row; return c
def init_db():
    os.makedirs(os.path.dirname(DB), exist_ok=True)
    with conn() as c:
        c.execute("""CREATE TABLE IF NOT EXISTS students(id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT NOT NULL, roll_no TEXT UNIQUE NOT NULL, program TEXT, semester INTEGER DEFAULT 1,
          attendance REAL, prev_gpa REAL, internal_avg REAL, assignment_pct REAL, study_hours REAL, backlogs REAL, demo INTEGER DEFAULT 0)""")
        if c.execute("SELECT COUNT(*) FROM students").fetchone()[0] == 0:
            r = random.Random(11); fn = "Ravi Lakshmi Suresh Anitha Kiran Priya Venkat Sneha Arjun Divya Manoj Harika Teja Bhavana Charan Meghana".split(); ln = "Reddy Naidu Kumar Sharma Rao Khan Patel Varma".split()
            for i in range(24):
                q = r.betavariate(4, 2)
                c.execute("INSERT INTO students(name,roll_no,program,semester,attendance,prev_gpa,internal_avg,assignment_pct,study_hours,backlogs,demo) VALUES(?,?,?,?,?,?,?,?,?,?,1)",
                    (f"{r.choice(fn)} {r.choice(ln)}", f"DEMO{2601+i}", r.choice(["BCA", "B.Tech CSE", "B.Com", "MBA", "MCA"]), r.randint(1, 6), round(40 + 58 * q, 1), round(4 + 5.5 * q, 1),
                     round(30 + 65 * q, 1), round(25 + 72 * q, 1), round(2 + 20 * q, 1), max(0, round(5 * (1 - q) + r.uniform(-1, 1)))))
def deco(r):
    d = dict(r)
    s, p, lv = E.risk_only({f: d[f] for f in E.FEATS}); d.update(score=s, risk_p=p, risk=lv); return d
def vstud(d, lang, partial=False):
    out = {}
    for k in ("name", "roll_no", "program"):
        if k in d: out[k] = str(d[k]).strip()
    if not partial and not (out.get("name") and out.get("roll_no")): raise E.Err(E.T(lang, "req"))
    if d.get("semester") not in (None, ""): out["semester"] = int(d["semester"])
    row = E._clean(d, lang) if not partial else {f: float(d[f]) for f in E.FEATS if f in d}
    out.update(row); return out

def create_app():
    app = Flask(__name__); app.config["MAX_CONTENT_LENGTH"] = 6 * 1024 * 1024
    init_db(); E.bundle()
    L = lambda: request.headers.get("X-Lang") or request.args.get("lang") or "en"
    ok = lambda d=None, c=200: (jsonify(ok=True, data=d), c)
    @app.errorhandler(E.Err)
    def _e(e): return jsonify(ok=False, error=str(e)), 400
    @app.errorhandler(413)
    def _b(e): return jsonify(ok=False, error="File too large (max 5 MB)"), 413
    @app.route("/")
    def home(): return render_template("index.html")
    @app.get("/api/meta")
    def meta(): return ok(dict(E.meta(), **E.admission_meta()))
    @app.post("/api/validate")
    def validate():
        d = request.get_json(silent=True) or {}
        return ok(E.validate(d.get("skills"), d.get("interests"), d.get("subjects"), L()))
    @app.post("/api/careers")
    def careers():
        d = request.get_json(silent=True) or {}; return ok(E.recommend(d.get("skills"), d.get("interests"), d.get("subjects"), L()))
    @app.post("/api/pathway")
    def pathway():
        d = request.get_json(silent=True) or {}; return ok(E.pathway(d.get("career"), d.get("current"), d.get("target"), d.get("hpw", 10), d.get("level", "beginner"), L()))
    @app.post("/api/predict")
    def predict(): return ok(E.predict(request.get_json(silent=True) or {}, L()))
    @app.post("/api/resume")
    def resume():
        role = request.form.get("role") or None; jd = request.form.get("jd") or ""
        f = request.files.get("file")
        if f and f.filename:
            if not f.filename.lower().endswith((".pdf", ".docx", ".txt")): raise E.Err("PDF / DOCX / TXT only")
            text = E.extract_text(f.filename, f.read())
        else: text = request.form.get("text", "")
        return ok(E.resume(text, role, jd, L()))
    @app.get("/api/interview/questions")
    def iq(): return ok(E.questions(request.args.get("track", "hr"), request.args.get("n", 7), request.args.get("ids"), request.args.get("seed")))
    @app.post("/api/interview/evaluate")
    def iev():
        d = request.get_json(silent=True) or {}; return ok(E.evaluate(d.get("id", ""), d.get("answer", ""), L()))
    @app.post("/api/admission/eligibility")
    def adm():
        d = request.get_json(silent=True) or {}; res = E.eligibility(d.get("level"), d.get("stream"), d.get("percent"), d.get("state"), d.get("category"), L())
        return ok(res)
    @app.get("/api/admission/institutions")
    def insts():
        a = request.args; return ok(E.institutions(a.get("field"), a.get("level"), a.get("state"), a.get("category"), a.get("q")))
    @app.post("/api/admission/ask")
    def ask(): return ok(E.ask((request.get_json(silent=True) or {}).get("q"), L()))
    @app.get("/api/students")
    def sl():
        q = request.args.get("q", "").lower()
        with conn() as c: rows = [deco(r) for r in c.execute("SELECT * FROM students ORDER BY id DESC")]
        if q: rows = [r for r in rows if q in r["name"].lower() or q in r["roll_no"].lower()]
        if request.args.get("risk"): rows = [r for r in rows if r["risk"] == request.args["risk"]]
        return ok(rows)
    @app.get("/api/students/stats")
    def st():
        with conn() as c: rows = [deco(r) for r in c.execute("SELECT * FROM students")]
        n = len(rows) or 1; rk = {"High": 0, "Medium": 0, "Low": 0}; prog = {}
        for r in rows: rk[r["risk"]] += 1; prog.setdefault(r["program"] or "-", []).append(r["score"])
        return ok(dict(total=len(rows), risk=rk, att=round(sum(r["attendance"] for r in rows) / n, 1), score=round(sum(r["score"] for r in rows) / n, 1),
            programs={k: round(sum(v) / len(v), 1) for k, v in prog.items()}, attention=sorted([r for r in rows if r["risk"] == "High"], key=lambda r: -r["risk_p"])[:5]))
    @app.post("/api/students")
    def sc():
        d = vstud(request.get_json(silent=True) or {}, L())
        try:
            with conn() as c: cur = c.execute(f"INSERT INTO students({','.join(d)}) VALUES({','.join('?'*len(d))})", list(d.values()))
        except sqlite3.IntegrityError: raise E.Err(E.T(L(), "dup"))
        return ok(dict(id=cur.lastrowid), 201)
    @app.delete("/api/students/<int:i>")
    def sd(i):
        with conn() as c: c.execute("DELETE FROM students WHERE id=?", (i,))
        return ok(dict(deleted=True))
    @app.delete("/api/students")
    def sdemo():
        with conn() as c: c.execute("DELETE FROM students WHERE demo=1")
        return ok(dict(cleared=True))
    @app.get("/api/students/export.csv")
    def sx():
        with conn() as c: rows = [deco(r) for r in c.execute("SELECT * FROM students")]
        o = io.StringIO(); w = csv.writer(o); cols = ["name", "roll_no", "program", "semester"] + E.FEATS + ["score", "risk"]; w.writerow(cols)
        for r in rows: w.writerow([r[k] for k in cols])
        o.write("\nBuilt by Harischandra Prasad Vissamsetti, M.C.A\n")
        return Response(o.getvalue(), mimetype="text/csv", headers={"Content-Disposition": "attachment; filename=lakshya_students.csv"})
    return app

app = create_app()
if __name__ == "__main__":
    app.run(host=os.environ.get("HOST", "127.0.0.1"), port=int(os.environ.get("PORT", 5000)))
