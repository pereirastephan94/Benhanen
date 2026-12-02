"""Check tracked jobs against public job-board feeds and list the ones that have closed.
Usage: python3 check_closed.py LINKS.tsv
LINKS.tsv: one line per apply link, "JobID<TAB>URL" (export of 'Apply links'!A2:A and E2:E).
Prints the Job IDs whose Greenhouse, Lever or freehire listing is closed.
"""
import json, re, subprocess, sys, time
UA = "personal/caleb-job-tracker/0.1"
def code(url):
    return subprocess.run(["curl", "-sS", "-o", "/dev/null", "-w", "%{http_code}", "--max-time", "25", "-A", UA, url], capture_output=True, text=True).stdout.strip()
def js(url):
    try: return json.loads(subprocess.run(["curl", "-sS", "--max-time", "25", "-A", UA, url], capture_output=True, text=True).stdout)
    except Exception: return None
status = {}
for line in open(sys.argv[1]):
    if "\t" not in line: continue
    jid, u = line.rstrip("\n").split("\t", 1)
    if jid in status: continue
    st = None
    m = re.match(r"https://(?:job-boards|boards)\.greenhouse\.io/([^/]+)/jobs/(\d+)", u)
    if m: c = code(f"https://boards-api.greenhouse.io/v1/boards/{m.group(1)}/jobs/{m.group(2)}"); st = "open" if c == "200" else "closed" if c == "404" else None
    m = m or re.match(r"https://jobs\.lever\.co/([^/]+)/([0-9a-f-]{36})", u)
    if st is None and m and "lever" in u: c = code(f"https://api.lever.co/v0/postings/{m.group(1)}/{m.group(2)}"); st = "open" if c == "200" else "closed" if c == "404" else None
    m2 = re.match(r"https://freehire\.me/jobs/([^/?#]+)", u)
    if st is None and m2:
        d = js(f"https://freehire.me/api/v1/jobs/{m2.group(1)}")
        if d is not None: d = d.get("data", d); st = "closed" if d.get("closed_at") else "open"
    if st: status[jid] = st
    time.sleep(0.2)
print(" ".join(sorted(k for k, v in status.items() if v == "closed")))
