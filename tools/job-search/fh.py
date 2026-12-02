"""Harvest relevant postings from freehire's public API (free for personal use).
Usage: python3 fh.py OUT.json DAYS [india|remote]"""
import json, sys, time, urllib.parse, subprocess
OUT, DAYS, MODE = sys.argv[1], int(sys.argv[2]), sys.argv[3]
UA = "personal/caleb-job-tracker/0.1"
Q = ["copywriter","senior copywriter","copy supervisor","copy lead","group head copy","associate creative director",
     "creative director copy","brand strategist","brand strategy","strategy manager","brand planning","planner",
     "creative strategist","content strategist","content strategy","content lead","head of content","content manager",
     "content marketing manager","brand manager","brand communication","communications manager","editorial lead",
     "ghostwriter","thought leadership","storyteller","scriptwriter","creative lead","brand marketing manager","copy"]
def get(params):
    url = "https://freehire.me/api/v1/jobs/search?" + urllib.parse.urlencode(params, doseq=True)
    for i in range(4):
        r = subprocess.run(["curl","-sS","--max-time","40","-A",UA,url],capture_output=True,text=True)
        try:
            d = json.loads(r.stdout); return d
        except Exception:
            time.sleep(3*(i+1))
    return {"data":[], "meta":{}}
seen = {}
for q in Q:
    base = {"q": q, "q_fields": "title", "posted_within_days": DAYS, "limit": 100, "sort": "posted_at"}
    if MODE == "india":
        base["cities"] = ["Mumbai","Bengaluru","Pune","Navi Mumbai","Thane"]
    else:
        base["work_mode"] = ["remote"]; base["countries_only"] = "false"
    for off in range(0, 400, 100):
        base["offset"] = off
        d = get(base); data = d.get("data", [])
        if d.get("meta",{}).get("ignored_params") or d.get("meta",{}).get("ignored_values"):
            print("WARN", q, d["meta"].get("ignored_params"), d["meta"].get("ignored_values"))
        for j in data:
            j["_q"] = q; seen.setdefault(j["public_slug"], j)
        print(q, off, len(data), d.get("meta",{}).get("total"), flush=True)
        time.sleep(0.4)
        if len(data) < 100: break
json.dump(list(seen.values()), open(OUT, "w"))
print("unique", len(seen))
