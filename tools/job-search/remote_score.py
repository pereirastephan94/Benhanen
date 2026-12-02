import json,re,sys
J=json.load(open(sys.argv[1])); OUT=sys.argv[2]
NEED=re.compile(r"copywrit|copy (lead|chief|director|editor)|content (strateg|lead|marketing manager|manager|director|editor|designer\b)|head of content|brand (strateg|writer|copywriter|voice|storyteller|marketing manager|content|journalist)|creative strateg|ghostwrit|thought leadership|editorial (lead|director|manager)|senior writer|lead writer|conversion copy|messaging|narrative",re.I)
EXCL=re.compile(r"intern|junior|entry|associate(?! creative director)|assistant|coordinator|into english|english into|translator|translation|spanish|french|german|japanese|korean|chinese|arabic|portuguese|italian|dutch|turkish|polish|bilingual|medical|clinical|technical writer|api|developer|engineer|grant|sales|seo specialist|performance|paid|ugc|influencer|freelance writer for ai|ai trainer|ai training|data annotation|rater|evaluator",re.I)
out=[]
for j in J:
    t=j['title'].strip()
    if j.get('closed_at') or not NEED.search(t) or EXCL.search(t): continue
    regs=set(j.get('regions') or []); cs=set(j.get('countries') or [])
    if 'global' in regs: elig='Stated worldwide'
    elif 'in' in cs: elig='Region includes India'
    elif 'apac' in regs: elig='APAC (check India)'
    else: continue
    rc=(j.get('reality') or {}).get('class','')
    if rc in ('stale','ghost'): continue
    e=(j.get('enrichment') or {}).get('experience_years_min')
    if e is not None and e>10: continue
    li=f"https://www.linkedin.com/jobs/view/{j['external_id']}" if j.get('source')=='linkedin' and j.get('external_id') else ''
    top=re.search(r"senior|lead|head|principal|manager|director|strateg",t,re.I)
    fit='High' if top and elig!='APAC (check India)' else 'Medium'
    out.append(dict(slug=j['public_slug'],title=t,company=(j.get('company') or '').strip(),location=j.get('location',''),elig=elig,exp=e,
                    posted=(j.get('posted_at') or '')[:10],source=j.get('source'),linkedin=li,fh=f"https://freehire.me/jobs/{j['public_slug']}",
                    emp=j.get('employment_type'),fit=fit))
out.sort(key=lambda x:(x['fit'],x['posted']),reverse=False)
json.dump(out,open(OUT,'w'),indent=0)
from collections import Counter
print(len(out),Counter(x['elig'] for x in out),Counter(x['fit'] for x in out))
for x in sorted(out,key=lambda x:(x['fit'],x['elig'])):
    print(f"{x['fit'][0]} {x['posted']} | {x['title'][:46]:46} | {x['company'][:24]:24} | {x['location'][:22]:22} | {x['elig'][:12]} | {x['source']}")
