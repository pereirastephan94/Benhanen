import re
def norm(s): return re.sub(r'[^a-z]', '', (s or '').lower())
STOP = {'the','pvt','private','ltd','limited','india','group','llp','inc','co','company'}
def ckey(c):
    w = [x for x in re.findall(r'[a-z0-9]+', (c or '').lower()) if x not in STOP]
    return w[0][:7] if w else ''
def tkey(t):
    t = re.sub(r'\(.*?\)|\|.*$', '', t.lower())
    t = re.sub(r'\bsr\.?\b', 'senior', t); t = re.sub(r'\s*-\s*copywriter$', '', t)
    t = re.sub(r'early stage startup|immediate.*$|\bmumbai\b|\bbangalore\b|\bpune\b', '', t)
    return norm(t)[:16]
def key(c, t): return (ckey(c), tkey(t))
VIA = {"Company careers page","LinkedIn","Naukri","Indeed","Foundit","IIMJobs","Cutshort","Wellfound","Glassdoor","LinkedIn post","Email to recruiter","Referral","Other"}
AGENCIES = re.compile(r"publicis|dentsu|ogilvy|leo\b|lowe|mccann|ddb|fcb|kinnect|havas|tbwa|oliver|schbang|socheers|sparkt|tempest|point of view|lyxel|chtrbox|wpp|vml|monks|landor|interbrand|talented|tilt|moonshot|white rivers|social beat|gozoop|pollen|zoo media|only much louder|ls digital|3 dots|represent|kulfi|enormous|de works|dwc|mad about digital|tidal7|puretech|orange elephant|koda|tricycle|creative code|katapult|ting\b|lwyd|286c|clickkerspot|odigma|new religion|rare ideas|starter labs|stuvio|diagonal|studio sorted|dvio", re.I)
RECRUITER = re.compile(r"whizz hr|job shop|hr lobby|ciel hr|hrforu|hiringblaze|bridge associates|langford|people first|kensho|grassik|metamorph|executive hiring|f\. gheewala|meeravi|hr placement|unison|lagrange|hirepedia|light ray|smart moves|universal services", re.I)

def ctype(c):
    if AGENCIES.search(c): return "Ad agency"
    if RECRUITER.search(c): return "Other"
    return ""
