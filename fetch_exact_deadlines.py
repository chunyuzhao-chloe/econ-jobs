import json
import urllib.request
import re
import ssl
from concurrent.futures import ThreadPoolExecutor, as_completed

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE
USER_AGENT = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"

with open('/Users/chloe/.gemini/antigravity/scratch/econ_jobs_portal/master_jobs_data.json', 'r', encoding='utf-8') as f:
    jobs = json.load(f)

def fetch_deadline_for_job(job):
    url = job.get("url", "")
    current_ddl = job.get("ddl", "")
    
    # If already a specific date (e.g. 2026/11/30), keep it!
    if current_ddl and not ("详见" in current_ddl or "近期" in current_ddl or "滚动" in current_ddl):
        return job

    if "aeaweb.org/joe/listing.php" not in url:
        return job

    try:
        headers = {"User-Agent": USER_AGENT}
        req = urllib.request.Request(url, headers=headers)
        with urllib.request.urlopen(req, timeout=10, context=ctx) as resp:
            html = resp.read().decode('utf-8', errors='ignore')
            
        # 1. Look for standard class='application-deadline'
        m = re.search(r"Application deadline:\s*([^<]+)</div>", html, re.I)
        if m:
            clean_date = m.group(1).strip()
            # Normalize MM/DD/YYYY to YYYY/MM/DD
            parts = clean_date.split('/')
            if len(parts) == 3 and len(parts[2]) == 4:
                formatted = f"{parts[2]}/{parts[0].zfill(2)}/{parts[1].zfill(2)}"
                job["ddl"] = formatted
            else:
                job["ddl"] = clean_date
            return job

        # 2. Look for text occurrences
        m2 = re.search(r"(?:application deadline|deadline|review of applications begins?)[:\s]*([0-9]{1,2}/[0-9]{1,2}/[0-9]{4}|[A-Za-z]+ \d{1,2},? \d{4})", html, re.I)
        if m2:
            job["ddl"] = m2.group(1).strip()
            return job

        # 3. Look for 'open until filled'
        if "until filled" in html.lower():
            job["ddl"] = "Open until filled (招满即止)"
            return job

    except Exception as e:
        print(f"[-] Failed {job.get('university')}: {e}")

    return job

print(f"[*] 开始精确并发解析所有岗位的具体 DDL 截止日期 (总计 {len(jobs)} 条)...")

updated_jobs = []
with ThreadPoolExecutor(max_workers=10) as executor:
    futures = [executor.submit(fetch_deadline_for_job, j) for j in jobs]
    for future in as_completed(futures):
        updated_jobs.append(future.result())

# Re-sort to maintain clean order
updated_count = sum(1 for j in updated_jobs if "详见" not in j.get("ddl", ""))
print(f"[+] 抓取完成！具有明确清晰具体截止日期的岗位: {updated_count} / {len(updated_jobs)}")

with open('/Users/chloe/.gemini/antigravity/scratch/econ_jobs_portal/master_jobs_data.json', 'w', encoding='utf-8') as f:
    json.dump(updated_jobs, f, ensure_ascii=False, indent=2)

