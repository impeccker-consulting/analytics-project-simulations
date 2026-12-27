#!/usr/bin/env python3
"""Builds index.html from index.template.html by scanning the week folders.
Runs automatically on GitHub after every upload. No installs needed."""
import json, re, html, pathlib, sys

ROOT = pathlib.Path(__file__).parent

COURSE = {
    "title": "Analytics Project",
    "subtitle": "MBA (Business Analytics), SBM-NMIMS. Simulations and demos used in class.",
}

# (folder, label, sessions, title, tags)
# Edit titles and tags here whenever you like; the folder names must match the repository.
WEEKS = [
    ("workshop", "Workshop", "Before Session 1", "Analytics workshop", ["Hands-on"]),
    ("week-01-introduction-and-domains", "Week 1", "Sessions 1-2", "Introduction, Gen AI in analytics projects and domain immersion", ["Project lifecycle", "CRISP-ML(Q)", "Gen AI"]),
    ("week-02-problem-framing-and-genai-tools", "Week 2", "Sessions 3-4", "Problem framing and Gen AI as research and coding partner", ["Issue trees", "KPIs", "Prompting"]),
    ("week-03-data-requirements-and-proposal", "Week 3", "Sessions 5-6", "Data requirements, privacy and proposal review", ["Data audit", "DPDP Act", "Proposal"]),
    ("week-04-data-engineering-and-eda", "Week 4", "Sessions 7-8", "Data engineering, exploratory analysis and feature engineering", ["SQL and Python pipelines", "EDA", "Feature engineering"]),
    ("week-05-modelling-approach-and-sprint-1", "Week 5", "Sessions 9-10", "Choosing the analytical approach and modelling sprint 1", ["Model selection", "Cross-validation", "Baselines"]),
    ("week-06-unstructured-data-llms-and-sprint-2", "Week 6", "Sessions 11-12", "Unstructured data, LLMs and modelling sprint 2", ["Text analytics", "RAG", "Hyperparameter tuning"]),
    ("week-07-validation-explainability-and-interim", "Week 7", "Sessions 13-14", "Validation, explainability and interim review", ["SHAP and LIME", "Fairness", "Model card"]),
    ("week-08-deployment-and-prototype", "Week 8", "Sessions 15-16", "From notebook to product and prototype build", ["APIs", "Streamlit", "MLOps"]),
    ("week-09-responsible-ai-and-storytelling", "Week 9", "Sessions 17-18", "Responsible AI, red teaming and business storytelling", ["Red teaming", "ROI", "Data storytelling"]),
    ("week-10-final-presentations", "Week 10", "Sessions 19-20", "Final presentations", ["Demo", "Viva"]),
]
EXTRAS = "extras"

def read_meta(path):
    text = path.read_text(encoding="utf-8", errors="ignore")[:20000]
    t = re.search(r"<title[^>]*>(.*?)</title>", text, re.I | re.S)
    d = re.search(r'<meta[^>]+name=["\']description["\'][^>]*>', text, re.I)
    desc = ""
    if d:
        c = re.search(r'content=["\'](.*?)["\']', d.group(0), re.I | re.S)
        desc = c.group(1) if c else ""
    title = html.unescape(t.group(1)).strip() if t else ""
    if not title:
        title = path.stem.replace("-", " ").replace("_", " ").strip().title()
    return title, html.unescape(desc).strip()

def scan(folder):
    base = ROOT / folder
    if not base.is_dir():
        return []
    files = sorted(p for p in base.glob("*.html"))
    files += sorted(p for p in base.glob("*/index.html"))
    sims = []
    for p in files:
        title, desc = read_meta(p)
        sims.append({"path": p.relative_to(ROOT).as_posix(), "title": title, "desc": desc})
    return sims

if "--init" in sys.argv:
    # Creates any missing week folders (each with a small README so Git keeps them).
    for folder in [w[0] for w in WEEKS] + [EXTRAS]:
        d = ROOT / folder
        d.mkdir(exist_ok=True)
        if not (d / "README.md").exists():
            (d / "README.md").write_text("Upload simulations for this week here (.html files).\n", encoding="utf-8")
    print("Week folders ready")
    sys.exit(0)

data = {
    "course": COURSE,
    "weeks": [
        {"n": i, "folder": f, "label": label, "sessions": s, "title": t, "tags": tags, "sims": scan(f)}
        for i, (f, label, s, t, tags) in enumerate(WEEKS)
    ],
    "extras": scan(EXTRAS),
}
tpl = (ROOT / "index.template.html").read_text(encoding="utf-8")
payload = json.dumps(data, ensure_ascii=False).replace("</", "<\\/").replace("<!--", "<\\!--")
(ROOT / "index.html").write_text(tpl.replace("/*__DATA__*/null", payload), encoding="utf-8")
live = sum(1 for w in data["weeks"] if w["sims"])
print(f"index.html built: {live} of {len(WEEKS)} sections live, {len(data['extras'])} extras")
