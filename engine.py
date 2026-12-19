"""Lakshya engines: vocab validation, careers, pathway, resume ATS, predictor, interview, admission."""
import difflib, io, math, os, random, re
import numpy as np, pandas as pd, joblib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.ensemble import GradientBoostingRegressor, GradientBoostingClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import r2_score, mean_absolute_error, roc_auc_score
from data_kb import SKILLS, ALIAS, CAREERS, CAREER_BY_ID
from lakshya_vocab import INTERESTS, SUBJECTS, INTEREST_ALIASES, SUBJECT_ALIASES, INTEREST_GROUPS, SUBJECT_GROUPS
import data_more, data_adm

BASE = os.path.dirname(os.path.abspath(__file__))
# ---------- server-side messages (en/te/hi) ----------
M = {
"ok": ("Recognised", "గుర్తించబడింది", "पहचाना गया"),
"suggest": ("Did you mean “{x}”?", "మీరు “{x}” అనుకున్నారా?", "क्या आपका मतलब “{x}” है?"),
"bad": ("“{x}” is not a recognised {k}. Check the spelling or pick from the suggestions.", "“{x}” గుర్తించదగిన {k} కాదు. అక్షరక్రమం చూడండి లేదా సూచనల నుండి ఎంచుకోండి.", "“{x}” मान्य {k} नहीं है। वर्तनी जाँचें या सुझावों में से चुनें."),
"moved": ("“{x}” is an {k2}, so it was added there.", "“{x}” ఒక {k2}, అక్కడ చేర్చబడింది.", "“{x}” एक {k2} है, इसलिए वहाँ जोड़ा गया।"),
"kind_skill": ("skill", "నైపుణ్యం", "कौशल"), "kind_interest": ("interest", "ఆసక్తి", "रुचि"), "kind_subject": ("subject", "సబ్జెక్టు", "विषय"),
"need_one": ("Enter at least one valid skill, interest or subject.", "కనీసం ఒక చెల్లుబాటు అయ్యే నైపుణ్యం, ఆసక్తి లేదా సబ్జెక్టు ఇవ్వండి.", "कम से कम एक मान्य कौशल, रुचि या विषय दें।"),
"why_have": ("You already have {n} of {m} core skills ({s}).", "మీకు {m} ప్రధాన నైపుణ్యాలలో {n} ఇప్పటికే ఉన్నాయి ({s}).", "आपके पास {m} में से {n} मुख्य कौशल पहले से हैं ({s})।"),
"why_int": ("Your interest in {s} fits this field.", "{s} పట్ల మీ ఆసక్తి ఈ రంగానికి సరిపోతుంది.", "{s} में आपकी रुचि इस क्षेत्र से मेल खाती है।"),
"why_sub": ("Your subjects ({s}) are relevant.", "మీ సబ్జెక్టులు ({s}) సంబంధితమైనవి.", "आपके विषय ({s}) प्रासंगिक हैं।"),
"why_none": ("Good long-term fit; start with the missing skills.", "దీర్ఘకాలంలో మంచి సరిపోలిక; లేని నైపుణ్యాలతో ప్రారంభించండి.", "लंबे समय के लिए अच्छा विकल्प; कमी वाले कौशल से शुरू करें।"),
"g_O": ("Outstanding", "అత్యుత్తమం", "उत्कृष्ट"), "g_A": ("Very good", "చాలా మంచి", "बहुत अच्छा"), "g_B": ("Good", "మంచి", "अच्छा"), "g_C": ("Average", "సగటు", "औसत"), "g_D": ("At risk", "ప్రమాదంలో", "जोखिम में"),
"r_High": ("High", "అధికం", "उच्च"), "r_Medium": ("Medium", "మధ్యస్థం", "मध्यम"), "r_Low": ("Low", "తక్కువ", "कम"),
"f_attendance": ("Attendance", "హాజరు", "उपस्थिति"), "f_prev_gpa": ("Previous CGPA", "మునుపటి CGPA", "पिछला CGPA"), "f_internal_avg": ("Internal marks", "అంతర్గత మార్కులు", "आंतरिक अंक"),
"f_assignment_pct": ("Assignments on time", "సమయానికి అసైన్‌మెంట్లు", "समय पर असाइनमेंट"), "f_study_hours": ("Study hours / week", "వారానికి చదువు గంటలు", "साप्ताहिक अध्ययन घंटे"), "f_backlogs": ("Backlogs", "బ్యాక్‌లాగ్‌లు", "बैकलॉग"),
"a_attendance": ("Raise attendance by 10 points", "హాజరును 10 పాయింట్లు పెంచండి", "उपस्थिति 10 अंक बढ़ाएँ"), "a_study_hours": ("Add 5 focused study hours a week", "వారానికి 5 గంటలు అదనంగా చదవండి", "हर हफ्ते 5 घंटे अधिक पढ़ें"),
"a_assignment_pct": ("Submit 15% more assignments on time", "15% ఎక్కువ అసైన్‌మెంట్లు సమయానికి ఇవ్వండి", "15% अधिक असाइनमेंट समय पर जमा करें"), "a_internal_avg": ("Improve internal marks by 8 points", "అంతర్గత మార్కులు 8 పెంచండి", "आंतरिक अंक 8 बढ़ाएँ"),
"a_backlogs": ("Clear one backlog", "ఒక బ్యాక్‌లాగ్ క్లియర్ చేయండి", "एक बैकलॉग क्लियर करें"),
"v_range": ("{f} must be between {lo} and {hi}", "{f} తప్పక {lo} నుండి {hi} మధ్య ఉండాలి", "{f} {lo} से {hi} के बीच होना चाहिए"), "v_missing": ("Enter a value for {f}", "{f} విలువ ఇవ్వండి", "{f} का मान दें"),
"rs_short": ("Resume text is too short or unreadable. Upload a text-based PDF/DOCX or paste the text.", "రెజ్యూమ్ టెక్స్ట్ చాలా తక్కువగా ఉంది. టెక్స్ట్ ఉన్న PDF/DOCX అప్‌లోడ్ చేయండి లేదా టెక్స్ట్ పేస్ట్ చేయండి.", "रिज़्यूमे का पाठ बहुत छोटा है। टेक्स्ट वाली PDF/DOCX अपलोड करें या पाठ पेस्ट करें।"),
"t_email": ("Add a professional email address.", "ప్రొఫెషనల్ ఇమెయిల్ చిరునామా జోడించండి.", "पेशेवर ईमेल पता जोड़ें।"), "t_phone": ("Add a reachable phone number.", "ఫోన్ నంబర్ జోడించండి.", "संपर्क योग्य फोन नंबर जोड़ें।"),
"t_links": ("Add LinkedIn / GitHub links.", "LinkedIn / GitHub లింకులు జోడించండి.", "LinkedIn / GitHub लिंक जोड़ें।"), "t_sec": ("Add clear headings: {s}.", "స్పష్టమైన శీర్షికలు జోడించండి: {s}.", "स्पष्ट शीर्षक जोड़ें: {s}।"),
"t_quant": ("Quantify results (e.g. “improved accuracy by 12%”, “trained 40 students”).", "ఫలితాలను సంఖ్యలతో చూపండి (ఉదా. “ఖచ్చితత్వం 12% పెంచాను”).", "परिणाम संख्याओं में लिखें (जैसे “सटीकता 12% बढ़ाई”)।"),
"t_verbs": ("Start bullets with strong action verbs (Built, Led, Automated, Analysed).", "బుల్లెట్లను బలమైన క్రియలతో ప్రారంభించండి (Built, Led, Automated).", "बुलेट की शुरुआत मजबूत क्रियाओं से करें (Built, Led, Automated)।"),
"t_weak": ("Replace weak phrases ({s}) with specific achievements.", "బలహీన పదబంధాలను ({s}) నిర్దిష్ట విజయాలతో మార్చండి.", "कमजोर वाक्यांश ({s}) को ठोस उपलब्धियों से बदलें।"),
"t_short": ("Resume is short. Add projects, internships and certifications.", "రెజ్యూమ్ చిన్నది. ప్రాజెక్టులు, ఇంటర్న్‌షిప్‌లు, సర్టిఫికేషన్లు జోడించండి.", "रिज़्यूमे छोटा है। प्रोजेक्ट, इंटर्नशिप और प्रमाणपत्र जोड़ें।"),
"t_long": ("Resume is long. Keep it to 1 page for freshers, 2 at most.", "రెజ్యూమ్ పొడవుగా ఉంది. ఫ్రెషర్లకు 1 పేజీ, గరిష్టంగా 2.", "रिज़्यूमे लंबा है। फ्रेशर के लिए 1 पेज, अधिकतम 2।"),
"t_kw": ("Add missing keywords where truthful: {s}.", "నిజమైతే లేని కీవర్డ్‌లు జోడించండి: {s}.", "सच हो तो गायब कीवर्ड जोड़ें: {s}।"),
"t_pron": ("Avoid personal pronouns (I, my) in bullets; write in implied first person.", "బుల్లెట్లలో I, my వాడకండి.", "बुलेट में I, my का प्रयोग न करें।"),
"t_ok": ("Strong ATS-friendly resume. Tailor keywords for each job.", "బలమైన ATS అనుకూల రెజ్యూమ్. ప్రతి ఉద్యోగానికి కీవర్డ్‌లు మార్చండి.", "मजबूत ATS-अनुकूल रिज़्यूमे। हर नौकरी के लिए कीवर्ड बदलें।"),
"rt_Excellent": ("Excellent", "అద్భుతం", "उत्कृष्ट"), "rt_Good": ("Good", "మంచి", "अच्छा"), "rt_Fair": ("Needs work", "మెరుగుపరచాలి", "सुधार चाहिए"), "rt_Weak": ("Weak", "బలహీనం", "कमजोर"),
"iv_short": ("Please write at least 8 words.", "కనీసం 8 పదాలు రాయండి.", "कम से कम 8 शब्द लिखें।"), "iv_gib": ("That does not look like a real answer. Write complete sentences in English.", "ఇది నిజమైన సమాధానంలా లేదు. ఇంగ్లీషులో పూర్తి వాక్యాలు రాయండి.", "यह वास्तविक उत्तर नहीं लगता। अंग्रेज़ी में पूरे वाक्य लिखें।"),
"iv_copy": ("You repeated the question. Explain it in your own words.", "మీరు ప్రశ్నను పునరావృతం చేశారు. మీ మాటల్లో వివరించండి.", "आपने प्रश्न दोहराया है। अपने शब्दों में समझाएँ।"), "iv_lang": ("Please answer in English; interviews are usually conducted in English and scoring uses English concepts.", "దయచేసి ఇంగ్లీషులో సమాధానం ఇవ్వండి; ఇంటర్వ్యూలు సాధారణంగా ఇంగ్లీషులో ఉంటాయి.", "कृपया अंग्रेज़ी में उत्तर दें; इंटरव्यू आमतौर पर अंग्रेज़ी में होते हैं।"),
"if_off": ("Your answer seems unrelated to the question. Re-read it and cover the key ideas.", "మీ సమాధానం ప్రశ్నకు సంబంధం లేనట్లుంది. కీలక అంశాలను కవర్ చేయండి.", "आपका उत्तर प्रश्न से संबंधित नहीं लगता। मुख्य बिंदु शामिल करें।"),
"if_miss": ("You did not cover {n} key idea(s). See the model answer below.", "మీరు {n} కీలక అంశం(లు) కవర్ చేయలేదు. క్రింది నమూనా సమాధానం చూడండి.", "आपने {n} मुख्य बिंदु शामिल नहीं किए। नीचे आदर्श उत्तर देखें।"),
"if_brief": ("Add detail and an example; aim for 40-120 words.", "వివరాలు, ఉదాహరణ జోడించండి; 40-120 పదాలు.", "विवरण और उदाहरण जोड़ें; 40-120 शब्द।"), "if_long": ("Trim to the most important points.", "ముఖ్యమైన అంశాలకు కుదించండి.", "मुख्य बिंदुओं तक सीमित करें।"),
"if_struct": ("Add structure: first, then, finally, or Situation-Task-Action-Result.", "నిర్మాణం జోడించండి: మొదట, తర్వాత, చివరగా.", "संरचना जोड़ें: पहले, फिर, अंत में।"), "if_good": ("Strong answer. Practise delivering it in about a minute.", "బలమైన సమాధానం. సుమారు ఒక నిమిషంలో చెప్పడం ప్రాక్టీస్ చేయండి.", "मजबूत उत्तर। इसे लगभग एक मिनट में बोलने का अभ्यास करें।"),
"iv_Excellent": ("Excellent", "అద్భుతం", "उत्कृष्ट"), "iv_Good": ("Good", "మంచి", "अच्छा"), "iv_Fair": ("Fair", "పర్వాలేదు", "ठीक"), "iv_Poor": ("Needs practice", "సాధన అవసరం", "अभ्यास चाहिए"), "iv_Off": ("Off topic", "అంశానికి సంబంధం లేదు", "विषय से बाहर"),
"e_elig": ("You meet the criteria", "మీరు అర్హతలు తీరుస్తారు", "आप मानदंड पूरे करते हैं"), "e_per": ("Typically needs {m}% (you entered {p}%)", "సాధారణంగా {m}% అవసరం (మీరు {p}% ఇచ్చారు)", "आमतौर पर {m}% चाहिए (आपने {p}% दिया)"),
"e_str": ("Needs stream: {s}", "స్ట్రీమ్ అవసరం: {s}", "स्ट्रीम चाहिए: {s}"), "e_state": ("Specific to: {s}", "ప్రత్యేకం: {s}", "विशेष: {s}"),
"no_ans": ("I could not find that. Try asking about documents, scholarships, reservation, counselling, gap year or streams.", "అది దొరకలేదు. డాక్యుమెంట్లు, స్కాలర్‌షిప్‌లు, రిజర్వేషన్, కౌన్సెలింగ్ గురించి అడగండి.", "यह नहीं मिला। दस्तावेज़, छात्रवृत्ति, आरक्षण, काउंसलिंग के बारे में पूछें।"),
"ph_found": ("Foundation", "పునాది", "आधार"), "ph_core": ("Core skills", "ప్రధాన నైపుణ్యాలు", "मुख्य कौशल"), "ph_adv": ("Advanced & portfolio", "అధునాతనం & పోర్ట్‌ఫోలియో", "उन्नत और पोर्टफोलियो"),
"ms1": ("Foundations done: publish your first mini project.", "పునాది పూర్తి: మొదటి మినీ ప్రాజెక్ట్ ప్రచురించండి.", "आधार पूरा: पहला मिनी प्रोजेक्ट प्रकाशित करें।"), "ms2": ("Core skills in use: finish a portfolio project.", "ప్రధాన నైపుణ్యాలు: పోర్ట్‌ఫోలియో ప్రాజెక్ట్ పూర్తి చేయండి.", "मुख्य कौशल: पोर्टफोलियो प्रोजेक्ट पूरा करें।"), "ms3": ("Job-ready: update your resume and start mock interviews.", "ఉద్యోగ సిద్ధం: రెజ్యూమ్ నవీకరించి మాక్ ఇంటర్వ్యూలు ప్రారంభించండి.", "नौकरी के लिए तैयार: रिज़्यूमे अपडेट करें और मॉक इंटरव्यू शुरू करें।"),
"bad_career": ("Choose a career or enter target skills.", "కెరీర్ ఎంచుకోండి లేదా లక్ష్య నైపుణ్యాలు ఇవ్వండి.", "करियर चुनें या लक्ष्य कौशल दें।"), "bad_hours": ("Hours per week must be 1-80", "వారానికి గంటలు 1-80 ఉండాలి", "साप्ताहिक घंटे 1-80 होने चाहिए"),
"no_student": ("Student not found", "విద్యార్థి కనపడలేదు", "छात्र नहीं मिला"), "dup": ("Roll number already exists", "రోల్ నంబర్ ఇప్పటికే ఉంది", "रोल नंबर पहले से मौजूद है"), "req": ("Name and roll number are required", "పేరు, రోల్ నంబర్ అవసరం", "नाम और रोल नंबर आवश्यक हैं"),
}
class Err(ValueError): pass
def T(lang, key, **kw):
    v = M[key]; s = v[{"en": 0, "te": 1, "hi": 2}.get(lang, 0)]
    return s.format(**kw) if kw else s

# ---------- vocabulary validation ----------
def _n(t): return re.sub(r"\s+", " ", t.strip().lower().strip(".,;:!?'\"“”"))
IMAP = {i: i for i in INTERESTS}; IMAP.update(INTEREST_ALIASES)
SMAP = {s: s for s in SUBJECTS}; SMAP.update(SUBJECT_ALIASES)
MAPS = {"skill": ALIAS, "interest": IMAP, "subject": SMAP}
def split_tokens(v):
    if isinstance(v, str): v = re.split(r"[,;\n]", v)
    return [_n(x) for x in (v or []) if _n(str(x))]
def resolve(tok, kind):
    t = _n(tok)
    if t in MAPS[kind]: return dict(input=tok, status="ok", value=MAPS[kind][t], kind=kind)
    for k, m in MAPS.items():
        if k != kind and t in m: return dict(input=tok, status="moved", value=m[t], kind=kind, moved_to=k)
    if len(t) >= 3:
        pool = {}
        for k, m in MAPS.items():
            for a in m: pool.setdefault(a, (k, m[a]))
        cm = difflib.get_close_matches(t, list(pool), n=1, cutoff=0.8)
        if cm: k, v = pool[cm[0]]; return dict(input=tok, status="suggest", value=v, kind=k, suggestion=v)
    return dict(input=tok, status="bad", kind=kind)
def validate(skills, interests, subjects, lang="en"):
    out = {"skill": [], "interest": [], "subject": []}
    for kind, raw in (("skill", skills), ("interest", interests), ("subject", subjects)):
        for tok in split_tokens(raw):
            r = resolve(tok, kind)
            r["message"] = (T(lang, "ok") if r["status"] == "ok" else T(lang, "suggest", x=r.get("suggestion")) if r["status"] == "suggest"
                            else T(lang, "moved", x=tok, k2=T(lang, "kind_" + r["moved_to"])) if r["status"] == "moved"
                            else T(lang, "bad", x=tok, k=T(lang, "kind_" + kind)))
            out[kind].append(r)
    return out
def accepted(items, kind):
    """canonical set from validation rows (ok + moved-to-this-kind + high-confidence suggestion >= 0.9)"""
    s = set()
    for k in ("skill", "interest", "subject"):
        for r in items[k]:
            tgt = r.get("moved_to") or (r["kind"] if r["status"] == "suggest" else r["kind"])
            if r["status"] in ("ok", "moved", "suggest") and tgt == kind and "value" in r: s.add(r["value"])
    return s
def meta():
    return dict(skills=sorted(SKILLS), skill_cats=sorted({s["category"] for s in SKILLS.values()}),
        skill_by_cat={c: sorted(n for n, s in SKILLS.items() if s["category"] == c) for c in sorted({s["category"] for s in SKILLS.values()})},
        interests=INTEREST_GROUPS, subjects=SUBJECT_GROUPS, careers=[dict(id=c["id"], title=c["title"], domain=c["domain"]) for c in CAREERS],
        tracks={k: v[0] for k, v in data_more.IQ.items()}, levels=data_adm.LEVELS, streams=data_adm.STREAMS)

# ---------- careers ----------
def _tok(a): return [re.sub(r"\s+", "_", x) for x in a]
def _doc(sk, it, su): return " ".join(_tok(sk) * 2 + ["i_" + x for x in _tok(it)] + ["s_" + x for x in _tok(su)])
_vec = TfidfVectorizer(token_pattern=r"\S+"); _mat = _vec.fit_transform([_doc(c["skills"], c["interests"], c["subjects"]) for c in CAREERS])
def recommend(skills, interests, subjects, lang="en", top_n=8):
    v = validate(skills, interests, subjects, lang)
    sk, it, su = accepted(v, "skill"), accepted(v, "interest"), accepted(v, "subject")
    if not (sk or it or su): raise Err(T(lang, "need_one"))
    sim = cosine_similarity(_vec.transform([_doc(sorted(sk), sorted(it), sorted(su))]), _mat)[0]
    rows = []
    for c, s in zip(CAREERS, sim):
        need = set(c["skills"]); have = need & sk
        sc = 0.45 * s + 0.30 * len(have) / len(need) + 0.15 * min(1, len(it & set(c["interests"])) / max(1, len(c["interests"])) * 2.5) + 0.10 * (1 if su & set(c["subjects"]) else 0)
        rows.append((sc, c, sorted(have), sorted(need - sk)))
    rows.sort(key=lambda r: -r[0]); top = rows[:top_n]; best = max(top[0][0], 0.45)
    out = []
    for sc, c, have, miss in top:
        why = []
        if have: why.append(T(lang, "why_have", n=len(have), m=len(c["skills"]), s=", ".join(have[:3])))
        ci = sorted(it & set(c["interests"]))
        if ci: why.append(T(lang, "why_int", s=", ".join(ci[:3])))
        cs = sorted(su & set(c["subjects"]))
        if cs: why.append(T(lang, "why_sub", s=", ".join(cs[:2])))
        out.append(dict(id=c["id"], title=c["title"], domain=c["domain"], match=round(min(98, 100 * sc / best * 0.97), 1), about=c["about"], path=c["path"], demand=c["demand"],
            salary=list(c["salary"]), have=have, missing=miss, hours=sum(SKILLS[m]["hours"] for m in miss), why=" ".join(why) or T(lang, "why_none")))
    return dict(results=out, validation=v)

# ---------- learning path ----------
LF = {"beginner": 1.25, "intermediate": 1.0, "advanced": 0.8}
def pathway(career_id, current, target, hpw, level, lang="en"):
    try: hpw = float(hpw)
    except (TypeError, ValueError): raise Err(T(lang, "bad_hours"))
    if not 1 <= hpw <= 80: raise Err(T(lang, "bad_hours"))
    v = validate(current, "", "", lang); known = accepted(v, "skill")
    tv = validate(target, "", "", lang); tgt = accepted(tv, "skill")
    title = None
    if career_id:
        c = CAREER_BY_ID.get(career_id)
        if not c: raise Err(T(lang, "bad_career"))
        tgt |= set(c["skills"]); title = c["title"]
    if not tgt: raise Err(T(lang, "bad_career"))
    need, st = set(), list(tgt - known)
    while st:
        s = st.pop()
        if s in need or s in known: continue
        need.add(s); st.extend(SKILLS[s]["prereqs"])
    order, seen = [], set()
    def visit(s):
        if s in seen: return
        seen.add(s)
        for p in sorted(SKILLS[s]["prereqs"]):
            if p in need: visit(p)
        order.append(s)
    for s in sorted(need, key=lambda x: SKILLS[x]["hours"]): visit(s)
    f, wk, steps = LF.get(level, 1.25), 0, []
    for i, s in enumerate(order, 1):
        k = SKILLS[s]; h = round(k["hours"] * f); w = max(1, math.ceil(h / hpw))
        steps.append(dict(step=i, skill=s, category=k["category"], core=s in tgt, hours=h, weeks=w, start=wk + 1, end=wk + w, prereqs=k["prereqs"], resource=k["resource"], project=k["project"],
                          links=dict(youtube="https://www.youtube.com/results?search_query=" + re.sub(r"\s+", "+", s + " tutorial for beginners"), coursera="https://www.coursera.org/search?query=" + re.sub(r"\s+", "%20", s))))
        wk += w
    n = len(steps); third = max(1, math.ceil(n / 3))
    for i, s in enumerate(steps): s["phase"] = "ph_found" if i < third else "ph_core" if i < 2 * third else "ph_adv"
    for s in steps: s["phase_name"] = T(lang, s["phase"])
    return dict(career=title, known=sorted(known), total_hours=sum(s["hours"] for s in steps), weeks=wk, steps=steps, validation=dict(current=v["skill"], target=tv["skill"]),
                milestones=[dict(week=max(1, wk // 3), goal=T(lang, "ms1")), dict(week=max(1, 2 * wk // 3), goal=T(lang, "ms2")), dict(week=max(1, wk), goal=T(lang, "ms3"))])

# ---------- predictor ----------
FEATS = ["attendance", "prev_gpa", "internal_avg", "assignment_pct", "study_hours", "backlogs"]
RNG = dict(attendance=(0, 100), prev_gpa=(0, 10), internal_avg=(0, 100), assignment_pct=(0, 100), study_hours=(0, 60), backlogs=(0, 15))
RISK_LINE = 55.0
_B = None
def _train():
    rng = np.random.default_rng(42); n = 3500
    d = pd.DataFrame(dict(attendance=np.clip(rng.normal(76, 14, n), 30, 100), prev_gpa=np.clip(rng.normal(6.9, 1.3, n), 3, 10), assignment_pct=np.clip(rng.normal(78, 18, n), 10, 100),
        study_hours=np.clip(rng.gamma(4, 3, n), 0, 50), backlogs=np.clip(rng.poisson(1.0, n), 0, 12)))
    d["internal_avg"] = np.clip(5.5 * d.prev_gpa + 0.25 * d.attendance + rng.normal(0, 7, n) + 6, 10, 100)
    y = (0.33 * d.internal_avg + 2.0 * d.prev_gpa + 0.14 * d.attendance + 0.09 * d.assignment_pct + 0.55 * np.minimum(d.study_hours, 25) - 2.2 * d.backlogs + rng.normal(0, 3.5, n) - 4)
    y = np.clip(y, 0, 100)
    X = d[FEATS]; Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.2, random_state=7)
    reg = GradientBoostingRegressor(n_estimators=160, max_depth=3, learning_rate=0.07, random_state=7).fit(Xtr, ytr)
    clf = GradientBoostingClassifier(n_estimators=100, max_depth=3, random_state=7).fit(Xtr, (ytr < RISK_LINE).astype(int))
    mt = dict(r2=round(r2_score(yte, reg.predict(Xte)), 3), mae=round(mean_absolute_error(yte, reg.predict(Xte)), 2), auc=round(roc_auc_score((yte < RISK_LINE).astype(int), clf.predict_proba(Xte)[:, 1]), 3))
    return dict(reg=reg, clf=clf, metrics=mt, median=X.median().to_dict())
def bundle():
    global _B
    if _B is None:
        p = os.path.join(BASE, "data", "model.joblib")
        if os.path.exists(p): _B = joblib.load(p)
        else: _B = _train(); os.makedirs(os.path.dirname(p), exist_ok=True); joblib.dump(_B, p)
    return _B
def _clean(raw, lang):
    row = {}
    for f in FEATS:
        v = raw.get(f)
        if v in (None, ""): raise Err(T(lang, "v_missing", f=T(lang, "f_" + f)))
        try: v = float(v)
        except (TypeError, ValueError): raise Err(T(lang, "v_missing", f=T(lang, "f_" + f)))
        lo, hi = RNG[f]
        if not lo <= v <= hi: raise Err(T(lang, "v_range", f=T(lang, "f_" + f), lo=lo, hi=hi))
        row[f] = v
    return row
def _pred(b, row):
    X = pd.DataFrame([row])[FEATS]
    return float(np.clip(b["reg"].predict(X)[0], 0, 100)), float(b["clf"].predict_proba(X)[0, 1])
def risk_level(p): return "High" if p >= 0.55 else "Medium" if p >= 0.25 else "Low"
def grade(s): return "g_O" if s >= 85 else "g_A" if s >= 72 else "g_B" if s >= 60 else "g_C" if s >= 50 else "g_D"
ACT = [("attendance", 10), ("study_hours", 5), ("assignment_pct", 15), ("internal_avg", 8), ("backlogs", -1)]
def predict(raw, lang="en"):
    b = bundle(); row = _clean(raw, lang); s, p = _pred(b, row)
    adv = []
    for f, d in ACT:
        alt = dict(row); lo, hi = RNG[f]; alt[f] = float(np.clip(row[f] + d, lo, hi))
        if alt[f] == row[f]: continue
        g = _pred(b, alt)[0] - s
        if g > 0.3: adv.append(dict(feature=f, action=T(lang, "a_" + f), gain=round(g, 1)))
    adv.sort(key=lambda a: -a["gain"])
    drv = []
    for f in FEATS:   # effect vs. a typical student (local what-if)
        alt = dict(row); alt[f] = b["median"][f]; drv.append(dict(feature=f, label=T(lang, "f_" + f), effect=round(s - _pred(b, alt)[0], 1)))
    drv.sort(key=lambda d: -abs(d["effect"]))
    mae = b["metrics"]["mae"]
    return dict(score=round(s, 1), low=round(max(0, s - mae), 1), high=round(min(100, s + mae), 1), grade=T(lang, grade(s)), risk=risk_level(p), risk_label=T(lang, "r_" + risk_level(p)),
                risk_p=round(p, 3), advice=adv[:4], drivers=drv[:5])
def risk_only(row):
    s, p = _pred(bundle(), row); return round(s, 1), round(p, 3), risk_level(p)

# ---------- resume (ATS) ----------
SEC = {"summary": ["summary", "objective", "profile", "about me"], "education": ["education", "academic", "qualification"], "experience": ["experience", "internship", "employment", "work history"],
       "projects": ["projects", "project work"], "skills": ["skills", "technical skills", "key skills"], "certifications": ["certification", "certifications", "courses"], "achievements": ["achievements", "awards", "extracurricular"]}
VERBS = set("built developed designed created led managed analysed analyzed implemented improved increased reduced automated launched delivered organised organized trained mentored optimised optimized deployed researched presented coordinated achieved established wrote tested collaborated streamlined".split())
WEAK = ["responsible for", "worked on", "hardworking", "team player", "references available", "duties included", "good communication skills"]
def extract_text(name, data):
    n = (name or "").lower()
    if n.endswith(".pdf"):
        from pypdf import PdfReader
        return "\n".join((p.extract_text() or "") for p in PdfReader(io.BytesIO(data)).pages)
    if n.endswith(".docx"):
        import docx
        d = docx.Document(io.BytesIO(data)); parts = [p.text for p in d.paragraphs]
        for t in d.tables:
            for r in t.rows: parts.append(" | ".join(c.text for c in r.cells))
        return "\n".join(parts)
    return data.decode("utf-8", errors="ignore")
_PAT = sorted(ALIAS.items(), key=lambda kv: -len(kv[0]))
def find_skills(text):
    low = " " + text.lower() + " "; out = set()
    for a, c in _PAT:
        if re.search(r"(?<![a-z0-9+#.])" + re.escape(a) + r"(?![a-z0-9+#])", low): out.add(c)
    return out
def resume(text, role, jd, lang="en"):
    text = (text or "").strip()
    if len(text) < 80: raise Err(T(lang, "rs_short"))
    low = text.lower(); words = re.findall(r"[A-Za-z][A-Za-z+#.\-]*", text); nw = len(words)
    email = re.search(r"[\w.+-]+@[\w-]+\.[\w.-]+", text); phone = re.search(r"(?:\+?91[\s-]?)?[6-9]\d{9}\b", text)
    li, gh = "linkedin.com" in low, "github.com" in low
    found = []
    for sec, keys in SEC.items():
        for line in text.splitlines():
            l = line.strip().lower().rstrip(":")
            if 0 < len(l) <= 40 and any(l == k or l.startswith(k) for k in keys): found.append(sec); break
    core = ["summary", "education", "experience", "projects", "skills"]; miss = [s for s in core if s not in found]
    skills = sorted(find_skills(text)); verbs = sorted({w.lower() for w in words if w.lower() in VERBS})
    nums = re.findall(r"\b\d+(?:\.\d+)?\s?(?:%|percent|x|k|lakh|users|students|projects|hours|\+)", low); weak = [p for p in WEAK if p in low]
    bullets = [l.strip(" •-*\t") for l in text.splitlines() if re.match(r"^\s*[•\-*▪●]", l)]
    pron = sum(1 for b in bullets if re.match(r"^(i|my)\b", b.lower()))
    want, kw_src = set(), None
    if jd and len(jd.strip()) > 20: want |= find_skills(jd); kw_src = "jd"
    if role and role in CAREER_BY_ID: want |= set(CAREER_BY_ID[role]["skills"]); kw_src = kw_src or "role"
    matched, missing = sorted(want & set(skills)), sorted(want - set(skills))
    kw = round(35 * len(matched) / len(want)) if want else min(35, round(len(skills) * 3))
    contact = (4 if email else 0) + (3 if phone else 0) + (2 if li else 0) + (1 if gh else 0)
    structure = round(20 * len(set(found)) / 7)
    impact = min(20, len(verbs) * 2 + len(nums) * 3)
    length = 10 if 250 <= nw <= 800 else 6 if 150 <= nw < 250 or 800 < nw <= 1000 else 2
    flags = max(0, 5 - 2 * len(weak) - (2 if pron else 0))
    score = contact + structure + kw + impact + length + flags
    if nw < 150: score = min(score, 65)
    tips = []
    if not email: tips.append(T(lang, "t_email"))
    if not phone: tips.append(T(lang, "t_phone"))
    if not (li and gh): tips.append(T(lang, "t_links"))
    if miss: tips.append(T(lang, "t_sec", s=", ".join(m.title() for m in miss)))
    if want and missing: tips.append(T(lang, "t_kw", s=", ".join(missing[:8])))
    if len(nums) < 3: tips.append(T(lang, "t_quant"))
    if len(verbs) < 5: tips.append(T(lang, "t_verbs"))
    if weak: tips.append(T(lang, "t_weak", s=", ".join(weak)))
    if pron: tips.append(T(lang, "t_pron"))
    if nw < 250: tips.append(T(lang, "t_short"))
    if nw > 900: tips.append(T(lang, "t_long"))
    if not tips: tips.append(T(lang, "t_ok"))
    rating = "Excellent" if score >= 80 else "Good" if score >= 65 else "Fair" if score >= 45 else "Weak"
    fits = sorted([(len(set(c["skills"]) & set(skills)) / len(c["skills"]), c) for c in CAREERS], key=lambda x: -x[0])[:3]
    first = next((l.strip() for l in text.splitlines() if l.strip()), "")
    return dict(score=score, rating=T(lang, "rt_" + rating), rating_key=rating, words=nw, tips=tips[:9],
        breakdown=[dict(k="keywords", v=kw, max=35), dict(k="structure", v=structure, max=20), dict(k="impact", v=impact, max=20), dict(k="contact", v=contact, max=10), dict(k="length", v=length, max=10), dict(k="flags", v=flags, max=5)],
        keywords=dict(source=kw_src, matched=matched, missing=missing), skills=skills, sections=found, sections_missing=miss, verbs=verbs, quantified=len(nums),
        parse=dict(name=first[:60], email=email.group(0) if email else None, phone=phone.group(0) if phone else None, linkedin=li, github=gh),
        best_fit=[dict(id=c["id"], title=c["title"], pct=round(100 * f)) for f, c in fits])

# ---------- interview ----------
STOP = set("a an the is are was were of to in and or for on with as by at it this that be can will from i my we you they what how why when which do does".split())
def stem(w):
    for suf in ("ing", "ed", "es", "s", "ly"):
        if len(w) > len(suf) + 3 and w.endswith(suf): return w[:-len(suf)]
    return w
def _bank():
    out = {}
    for tr, (title, qs) in data_more.IQ.items():
        out[tr] = [dict(q=q[0], level=q[1], ideal=q[2], concepts=[[x for x in g.split("/")] for g in q[3].split(";")], tip=q[4]) for q in qs]
    return out
BANK = _bank()
TRACK_MAP = {"web-development": "web-development", "machine-learning": "machine-learning", "data-analytics": "data-analytics", "sql-databases": "sql-databases", "cloud-devops": "networking", "cybersecurity": "networking",
    "networking": "networking", "software-testing": "python", "c-cpp-dsa": "python", "ui-ux-design": "web-development", "finance-accounting": "business-finance", "business-product": "business-finance",
    "digital-marketing": "business-finance", "banking-govt": "business-finance", "teaching": "business-finance"}
def questions(track, n, ids=None, seed=None):
    track = TRACK_MAP.get(track, track)
    if track not in BANK: raise Err("Unknown track")
    n = max(1, min(7, int(n or 7)))
    if ids: sel = [i for i in ids.split(",")][:7]
    else:
        idx = list(range(len(BANK[track]))); random.Random(seed).shuffle(idx); sel = [f"{track}:{i}" for i in idx[:n]]
    out = []
    for q in sel:
        t, i = q.split(":"); item = BANK[t][int(i)]
        out.append(dict(id=q, question=item["q"], level=item["level"], tip=item["tip"]))
    return dict(track=track, title=data_more.IQ[track][0], questions=out)
def _gib(text):
    ws = re.findall(r"[a-zA-Z]+", text)
    if len(ws) < 3: return True
    voweless = sum(1 for w in ws if len(w) > 3 and not re.search(r"[aeiouy]", w.lower())) / len(ws)
    uniq = len(set(w.lower() for w in ws)) / len(ws)
    longrep = bool(re.search(r"(.)\1{4,}", text))
    common = sum(1 for w in ws if w.lower() in STOP or len(w) <= 2) / len(ws)
    return voweless > 0.3 or uniq < 0.3 or longrep or (common < 0.05 and len(ws) > 12)
def evaluate(qid, answer, lang="en"):
    try: t, i = qid.split(":"); item = BANK[t][int(i)]
    except Exception: raise Err("Unknown question")
    ans = (answer or "").strip(); wc = len(ans.split())
    if wc < 8: raise Err(T(lang, "iv_short"))
    letters = len(re.findall(r"[A-Za-z]", ans)); allch = len(re.findall(r"\w", ans)) or 1
    if letters / allch < 0.6: raise Err(T(lang, "iv_lang"))
    if _gib(ans): raise Err(T(lang, "iv_gib"))
    qn = set(stem(w) for w in re.findall(r"[a-z]+", item["q"].lower()) if w not in STOP); an = [stem(w) for w in re.findall(r"[a-z]+", ans.lower()) if w not in STOP]
    if an and len(qn & set(an)) / max(1, len(set(an))) > 0.8 and wc < 25: raise Err(T(lang, "iv_copy"))
    low = " " + re.sub(r"[^a-z0-9+#/.\- ]", " ", ans.lower()) + " "; stems = " ".join(stem(w) for w in low.split())
    hit, miss = [], []
    for g in item["concepts"]:
        ok = any((" " + s + " ") in low or stem(s) in stems or s in low for s in g)
        (hit if ok else miss).append(g[0])
    cov = len(hit) / len(item["concepts"])
    v = TfidfVectorizer(stop_words="english", ngram_range=(1, 2)); 
    try: m = v.fit_transform([item["ideal"] + " " + item["q"], ans]); rel = float(cosine_similarity(m[0], m[1])[0, 0])
    except ValueError: rel = 0.0
    off = cov < 0.15 and rel < 0.08
    content = 50 * min(1, cov / 0.85); relevance = 15 * min(1, rel / 0.35)
    depth = 10 if 40 <= wc <= 130 else 6 if 25 <= wc < 40 or 130 < wc <= 200 else 3
    sh = sum(1 for c in ["first", "second", "then", "finally", "for example", "for instance", "because", "therefore", "situation", "action", "result", "however"] if c in low)
    structure = min(15, sh * 4); fill = sum(len(re.findall(r"\b" + f + r"\b", low)) for f in ["um", "uh", "like", "basically", "actually", "you know"])
    clarity = max(0, 10 - 2 * fill)
    total = 0 if off else round(min(100, content + relevance + depth + structure + clarity))
    if off: total = min(total, 10)
    fb = []
    if off: fb.append(T(lang, "if_off"))
    elif miss: fb.append(T(lang, "if_miss", n=len(miss)))
    if wc < 35: fb.append(T(lang, "if_brief"))
    if wc > 200: fb.append(T(lang, "if_long"))
    if sh < 2 and not off: fb.append(T(lang, "if_struct"))
    if not fb: fb.append(T(lang, "if_good"))
    ver = "Off" if off else "Excellent" if total >= 80 else "Good" if total >= 62 else "Fair" if total >= 42 else "Poor"
    return dict(score=total, verdict=T(lang, "iv_" + ver), covered=hit, missed=miss, feedback=fb, model_answer=item["ideal"], words=wc)

# ---------- admission ----------
def _paths():
    out = []
    for ln in data_adm.PATHWAYS.strip().splitlines():
        i, fr, st, mn, title, ex, summ, field = ln.split("|")
        out.append(dict(id=i, frm=fr.split(";"), streams=["any"] if st == "any" else st.split(";"), min=float(mn), title=title, exams=[dict(id=e, name=data_adm.EXAMS.get(e, e)) for e in ex.split(";")], summary=summ, field=field))
    return out
PATHS = _paths()
def _insts():
    out = []
    for ln in data_adm.INSTITUTIONS.strip().splitlines():
        n, sh, ty, cat, stt, city, lv, fl, adm = ln.split("|")
        out.append(dict(name=n, short=sh, type=ty, category=cat, state=stt, city=city, levels=lv.split(";"), fields=fl.split(";"), admission=adm))
    return out
INSTS = _insts()
NEXT = {"class10": ("diploma", "ug"), "class12": ("ug",), "diploma": ("ug",), "ug": ("pg",), "pg": ("phd",)}
def eligibility(level, stream, percent, state, cat, lang="en"):
    try: percent = float(percent)
    except (TypeError, ValueError): raise Err(T(lang, "v_range", f="%", lo=0, hi=100))
    if not 0 <= percent <= 100: raise Err(T(lang, "v_range", f="%", lo=0, hi=100))
    res = []
    for p in PATHS:
        if level not in p["frm"]: continue
        reasons, status = [], "eligible"
        if "any" not in p["streams"] and stream and stream not in p["streams"] and not (level == "class10"):
            status = "no"; reasons.append(T(lang, "e_str", s=" / ".join(p["streams"])))
        if percent < p["min"]:
            status = "no" if p["min"] - percent > 5 else ("borderline" if status != "no" else "no"); reasons.append(T(lang, "e_per", m=int(p["min"]), p=percent))
        res.append(dict(id=p["id"], title=p["title"], summary=p["summary"], exams=p["exams"], status=status, reasons=reasons or [T(lang, "e_elig")], field=p["field"]))
    order = {"eligible": 0, "borderline": 1, "no": 2}
    res.sort(key=lambda r: order[r["status"]])
    return res
def institutions(field, level, state, cat, q):
    out = []
    for i in INSTS:
        if field and field not in i["fields"] and i["category"] != "system": continue
        if level and level not in i["levels"] and not (level == "ug" and "ug" in i["levels"]): continue
        if state and state not in (i["state"], "All states"): continue
        if cat and i["category"] != cat: continue
        if q and q.lower() not in (i["name"] + i["short"] + i["city"]).lower(): continue
        out.append(i)
    return out[:60]
_fv = TfidfVectorizer(stop_words="english"); _fm = _fv.fit_transform([f[0] + " " + f[0] + " " + f[1] for f in data_adm.FAQS])
def ask(question, lang="en"):
    q = (question or "").strip()
    if len(q) < 3: raise Err(T(lang, "no_ans"))
    sims = cosine_similarity(_fv.transform([q]), _fm)[0]; order = sims.argsort()[::-1]
    if sims[order[0]] < 0.08: return dict(answer=T(lang, "no_ans"), related=[data_adm.FAQS[i][0] for i in range(3)])
    return dict(question=data_adm.FAQS[order[0]][0], answer=data_adm.FAQS[order[0]][1], related=[data_adm.FAQS[i][0] for i in order[1:4] if sims[i] > 0.05])
def admission_meta():
    return dict(states=sorted({i["state"] for i in INSTS if i["state"] != "All states"}), faqs=[f[0] for f in data_adm.FAQS])
