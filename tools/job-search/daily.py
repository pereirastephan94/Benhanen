"""Daily job refresh for the tracker sheet.
Pulls postings from the last N days (default 3) from freehire.me's public API (free for personal use),
scores them against the target profile, drops anything already tracked, and writes import CSVs
whose rows continue the sheet's Job IDs.

Usage: python3 daily.py WORKDIR [DAYS]
State: WORKDIR/state.json  {"next_id": int, "keys": [...], "urls": [...]}
Output: WORKDIR/new_jobs.csv, WORKDIR/new_links.csv, WORKDIR/summary.md
"""
import json, os, re, subprocess, sys, csv, datetime
HERE = os.path.dirname(os.path.abspath(__file__))
W = sys.argv[1]; DAYS = sys.argv[2] if len(sys.argv) > 2 else "3"
os.makedirs(W, exist_ok=True)
def run(*a): subprocess.run([sys.executable, "-I", *a], check=True, stdout=subprocess.DEVNULL)
run(f"{HERE}/fh.py", f"{W}/raw_india.json", DAYS, "india")
run(f"{HERE}/score.py", f"{W}/raw_india.json", f"{W}/india_scored.json")
run(f"{HERE}/fh.py", f"{W}/raw_remote.json", DAYS, "remote")
run(f"{HERE}/remote_score.py", f"{W}/raw_remote.json", f"{W}/remote_scored.json")
st = json.load(open(f"{W}/state.json"))
keys = set(tuple(k) for k in st["keys"]); urls = set(st["urls"])
sys.path.insert(0, HERE)
import importlib.util
spec = importlib.util.spec_from_file_location("m", f"{HERE}/merge_keys.py"); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
NEED = re.compile(r"copy|content|brand|creative|communicat|editorial|ghostwrit|thought leadership|storytell", re.I)
DROP = re.compile(r"moderation|media strategy|analytics|\bart\b|design|fraud|credit card|architecture lead|real estate strategy|adoption strategy|research &|influencer|meta ads|reddit|instagram reels", re.I)
new = []
for x in json.load(open(f"{W}/india_scored.json")):
    if x["fit"] != "High" or not NEED.search(x["title"]) or DROP.search(x["title"]): continue
    new.append(dict(company=x["company"], title=x["title"], city=x["city"], exp=(f"{x['exp']}+ years" if x["exp"] else ""),
                    jd=x["linkedin"] or x["fh"], found="LinkedIn" if x["source"] == "linkedin" else "Other", posted=x["posted"], fit="High",
                    note="Daily refresh: from the LinkedIn listing via freehire.me. Posting date from source.",
                    links=([("LinkedIn", x["linkedin"])] if x["linkedin"] else []) + [("Other", x["fh"])], ctype=m.ctype(x["company"])))
for x in json.load(open(f"{W}/remote_scored.json")):
    if x["fit"] != "High" or x["elig"] == "APAC (check India)": continue
    new.append(dict(company=x["company"], title=x["title"], city="Remote", exp=(f"{x['exp']}+ years" if x["exp"] else ""),
                    jd=x["linkedin"] or x["fh"], found="LinkedIn" if x["source"] == "linkedin" else "Other", posted=x["posted"], fit="Medium",
                    note=f"Daily refresh, remote. {x['elig']} per freehire.me; location text: {x['location'] or 'none'}. Check eligibility before applying.",
                    links=([("LinkedIn", x["linkedin"])] if x["linkedin"] else []) + [("Other", x["fh"])], ctype="Other"))
rows = []
for r in new:
    k = m.key(r["company"], r["title"])
    if k in keys or r["jd"] in urls or any(u in urls for _, u in r["links"]): continue
    keys.add(k); urls.update(u for _, u in r["links"]); urls.add(r["jd"])
    r["id"] = f"J{st['next_id']:03d}"; st["next_id"] += 1; rows.append(r)
today = datetime.date.today().isoformat()
with open(f"{W}/new_jobs.csv", "w", newline="") as f:
    w = csv.writer(f)
    for r in rows: w.writerow([r["id"], today, r["company"], r["title"], r["ctype"], r["city"], "", r["exp"], r["jd"], r["found"], r["posted"], r["fit"], "To review", "Not started", "FALSE", "", r["note"]])
nl = 0
with open(f"{W}/new_links.csv", "w", newline="") as f:
    w = csv.writer(f)
    for r in rows:
        for via, u in r["links"]: w.writerow([r["id"], "", "", via, u, "FALSE", "", "", ""]); nl += 1
st["keys"] = sorted(list(k) for k in keys); st["urls"] = sorted(urls)
st.setdefault("runs", []).append({"date": today, "new_jobs": len(rows), "new_links": nl})
json.dump(st, open(f"{W}/state.json", "w"))
with open(f"{W}/summary.md", "w") as f:
    f.write(f"{len(rows)} new jobs, {nl} apply links\n")
    for r in rows: f.write(f"- {r['id']} {r['company']}: {r['title']} ({r['city']}, posted {r['posted']})\n")
print(open(f"{W}/summary.md").read())
