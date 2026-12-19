import os, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ["LAKSHYA_DB"] = os.path.join(tempfile.mkdtemp(), "t.db")
import app as A
c = A.app.test_client()
def j(r): return r.get_json()
def test_validation():
    v = j(c.post("/api/validate", json={"skills": "c++, pyton, asdfgh, coding"}))["data"]["skill"]
    assert [x["status"] for x in v] == ["ok", "suggest", "bad", "moved"]
def test_careers_reject_garbage():
    assert c.post("/api/careers", json={"skills": "asdfgh"}).status_code == 400
    assert j(c.post("/api/careers", json={"skills": "python, sql, statistics, machine learning"}))["data"]["results"]
def test_predict_order():
    g = j(c.post("/api/predict", json=dict(attendance=95, prev_gpa=8.8, internal_avg=88, assignment_pct=95, study_hours=20, backlogs=0)))["data"]["score"]
    w = j(c.post("/api/predict", json=dict(attendance=45, prev_gpa=4.5, internal_avg=35, assignment_pct=30, study_hours=2, backlogs=7)))["data"]["score"]
    assert g > w + 25
def test_interview_bad_answers():
    assert c.post("/api/interview/evaluate", json={"id": "python:0", "answer": "asdf qwer zxcv poiu lkjh mnbv asdf qwer zxcv"}).status_code == 400
    r = j(c.post("/api/interview/evaluate", json={"id": "python:0", "answer": "A list is mutable and can be changed while a tuple is immutable and fixed, and tuples are hashable so they work as dictionary keys."}))["data"]
    assert r["score"] >= 60
def test_admission_all_levels():
    for lv in ("class10", "class12", "diploma", "ug", "pg"):
        assert j(c.post("/api/admission/eligibility", json={"level": lv, "stream": "", "percent": 70}))["data"]
def test_language_te():
    r = c.post("/api/predict", json=dict(attendance=70, prev_gpa=6, internal_avg=50, assignment_pct=60, study_hours=5, backlogs=2), headers={"X-Lang": "te"})
    assert any("\u0c00" <= ch <= "\u0c7f" for ch in j(r)["data"]["advice"][0]["action"])
def test_students():
    assert j(c.get("/api/students/stats"))["data"]["total"] > 0
