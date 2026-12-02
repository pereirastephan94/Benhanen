import json, re, sys
J = json.load(open(sys.argv[1])); OUT = sys.argv[2]
STRONG = re.compile(r"(senior|sr\.?|lead|principal|group head|head|supervisor|associate creative director|\bacd\b|creative director|manager)\W.*?(copy|content|brand|strateg|creative|communication|editorial)|"
                    r"(copy|content|brand|creative|editorial)\W*(lead|head|supervisor|strategist|strategy|director|manager|planner)|brand strategist|strategy manager|brand planning|creative strategist|content strategist|copywriter|copy writer|ghostwrit|thought leadership", re.I)
EXCL = re.compile(r"intern|trainee|fresher|junior|jr\.?\b|associate\b(?!.*creative director)|executive|assistant(?! manager)|coordinator|"
                  r"performance|paid|seo|sem\b|growth hack|sales|business development|account (manager|executive)|key account|"
                  r"social media (executive|intern)|video edit|graphic|designer|motion|developer|engineer|technical writer|medical writ|"
                  r"tele|hr\b|recruit|hindi|marathi|tamil|telugu|kannada|bengali|gujarati|regional|product marketing|trade marketing|"
                  r"category|brand manager.*(pharma|fmcg sales)|territory|merchandis|ecommerce|e-commerce|marketplace|crm|lifecycle|email market", re.I)
TOP = re.compile(r"copy supervisor|copy lead|group head.{0,6}copy|associate creative director|\bacd\b|creative director.{0,8}copy|senior copywriter|sr\.? copywriter|"
                 r"brand strateg|strategy manager|brand planning|creative strateg|content strateg|head of content|content lead|lead.{0,10}content|brand communication|ghostwrit|thought leadership", re.I)
AGENCY = re.compile(r"agency|advertising|creative agency|brand consultancy|communications agency|integrated|campaign", re.I)
def city(j):
    c = " ".join(j.get("cities") or []) + " " + (j.get("location") or "")
    for k, v in (("Mumbai","Mumbai"),("Thane","Mumbai"),("Bengaluru","Bangalore"),("Bangalore","Bangalore"),("Pune","Pune")):
        if k in c: return v
    return "Other"
out = []
for j in J:
    t = j["title"].strip()
    if j.get("closed_at"): continue
    if not STRONG.search(t) or EXCL.search(t): continue
    e = (j.get("enrichment") or {}).get("experience_years_min")
    if e is not None and (e < 3 or e > 10): continue
    rc = (j.get("reality") or {}).get("class", "")
    if rc in ("stale","ghost"): continue
    desc = re.sub(r"<[^>]+>", " ", j.get("description") or "")
    top = bool(TOP.search(t)); ag = bool(AGENCY.search(desc + " " + (j.get("company") or "")))
    fit = "High" if top and (e is None or 4 <= e <= 9) else ("Medium" if top or (e and 4 <= e <= 9) else "Low")
    li = f"https://www.linkedin.com/jobs/view/{j['external_id']}" if j.get("source") == "linkedin" and j.get("external_id") else ""
    out.append(dict(slug=j["public_slug"], title=t, company=(j.get("company") or "").strip(), city=city(j), location=j.get("location",""),
                    exp=e, posted=(j.get("posted_at") or "")[:10], source=j.get("source"), linkedin=li,
                    fh=f"https://freehire.me/jobs/{j['public_slug']}", reality=rc, agency_hint=ag, fit=fit, category=j.get("category")))
order = {"High":0,"Medium":1,"Low":2}
out.sort(key=lambda x: (order[x["fit"]], x["posted"]), reverse=False)
out.sort(key=lambda x: order[x["fit"]])
json.dump(out, open(OUT,"w"), indent=0)
from collections import Counter
print(len(out), Counter(x["fit"] for x in out), Counter(x["city"] for x in out))
for x in out:
    if x["fit"]=="High": print(f"{x['posted']} | {x['title'][:46]:46} | {x['company'][:28]:28} | {x['city'][:9]:9} | {x['exp']} | {x['reality']} | {'AG' if x['agency_hint'] else ''}")
