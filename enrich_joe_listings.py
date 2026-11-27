import json
import urllib.request
import ssl
import re
from concurrent.futures import ThreadPoolExecutor

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

with open('/Users/chloe/.gemini/antigravity/scratch/econ_jobs_portal/master_jobs_data.json', 'r', encoding='utf-8') as f:
    jobs = json.load(f)

def clean_html(raw_html):
    clean = re.sub(r'<.*?>', '', raw_html)
    return ' '.join(clean.split())

def fetch_details(job):
    url = job.get('url', '')
    if 'JOE_ID=' not in url:
        return job
    
    # extract clean JOE_ID
    m = re.search(r'JOE_ID=([^&]+)', url)
    if not m:
        return job
    jid = m.group(1)
    clean_url = f'https://www.aeaweb.org/joe/listing.php?JOE_ID={jid}'
    job['url'] = clean_url
    
    try:
        req = urllib.request.Request(clean_url, headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'})
        with urllib.request.urlopen(req, timeout=8, context=ctx) as r:
            html = r.read().decode('utf-8', errors='ignore')
        
        # Match bold tags inside listing_section
        bolds = re.findall(r'<div style=[\'\"].*?font-weight:\s*bold.*?[\'\"]>(.*?)</div>', html, re.I)
        bolds = [clean_html(b).strip() for b in bolds if clean_html(b).strip()]
        
        # If conference or workshop, tag it
        is_conference = False
        full_text = clean_html(html)
        if 'Academic Presentation Session' in html or 'Call for Papers' in full_text and 'Conference' in full_text and 'tenure' not in full_text.lower():
            if 'Assistant Professor' not in full_text and 'Faculty Position' not in full_text:
                is_conference = True
        
        job['is_conference'] = is_conference
        
        # School & position extraction
        if len(bolds) >= 2:
            job['school'] = bolds[0]
            job['position'] = bolds[1]
        elif len(bolds) == 1:
            if 'Professor' in bolds[0] or 'Postdoc' in bolds[0] or 'Fellow' in bolds[0] or 'Lecturer' in bolds[0] or 'Faculty' in bolds[0]:
                job['position'] = bolds[0]
            else:
                job['school'] = bolds[0]
                job['position'] = '助理教授 (Assistant Professor / Tenure-Track)'
        
        # If position is still None or empty
        if not job.get('position'):
            job['position'] = '助理教授 (Assistant Professor / Tenure-Track)'
            
    except Exception as e:
        print(f"Error fetching {jid}: {e}")
        
    return job

print("Enriching 82 JOE listings with exact School & Position...")
with ThreadPoolExecutor(max_workers=10) as executor:
    enriched_jobs = list(executor.map(fetch_details, jobs))

# Filter out non-job entries
valid_jobs = [j for j in enriched_jobs if not j.get('is_conference', False)]
print(f"Enriched total: {len(valid_jobs)} (Filtered out {len(enriched_jobs) - len(valid_jobs)} conference/non-job entries)")

with open('/Users/chloe/.gemini/antigravity/scratch/econ_jobs_portal/master_jobs_data.json', 'w', encoding='utf-8') as f:
    json.dump(valid_jobs, f, ensure_ascii=False, indent=2)

print("Saved enriched master_jobs_data.json!")
