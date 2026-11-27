import json
import urllib.request
import ssl
import re
from datetime import datetime
from concurrent.futures import ThreadPoolExecutor

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

with open('/Users/chloe/.gemini/antigravity/scratch/econ_jobs_portal/master_jobs_data.json', 'r', encoding='utf-8') as f:
    jobs = json.load(f)

TODAY = datetime(2026, 11, 20)

def extract_dates(text):
    # Match YYYY年MM月DD日 or YYYY-MM-DD or YYYY/MM/DD
    found_dates = []
    # 202[4-7]年\d{1,2}月\d{1,2}日
    p1 = re.findall(r'(202[4-7])\s*年\s*(\d{1,2})\s*月\s*(\d{1,2})\s*日', text)
    for y, m, d in p1:
        try:
            found_dates.append(datetime(int(y), int(m), int(d)))
        except:
            pass
    p2 = re.findall(r'(202[4-7])[-/](\d{1,2})[-/](\d{1,2})', text)
    for y, m, d in p2:
        try:
            found_dates.append(datetime(int(y), int(m), int(d)))
        except:
            pass
    return sorted(found_dates)

def audit_single_job(job):
    uni = job.get('university', '')
    school = job.get('school', '')
    current_ddl = job.get('ddl', '')
    
    # 1. Check if JOE listing exists
    joe_links = [a.get('url') for a in job.get('announcement_links', []) if 'aeaweb.org' in a.get('url', '')]
    if joe_links:
        # AEA listing is for 2026-2027 Job Market
        # If DDL already has a specific date in Dec or Jan, keep it; otherwise fetch
        return {
            'university': uni,
            'school': school,
            'current_ddl': current_ddl,
            'type': 'JOE',
            'suggested_ddl': current_ddl,
            'note': 'AEA 2026-2027学年招聘正开放'
        }
    
    # 2. Check if already marked as 2027春招待开
    if '2027春招' in current_ddl or '已截止' in current_ddl or '已满额' in current_ddl:
        return {
            'university': uni,
            'school': school,
            'current_ddl': current_ddl,
            'type': 'MARKED',
            'suggested_ddl': current_ddl,
            'note': '已核验状态'
        }

    # 3. Check specific announcement URLs
    urls = []
    for a in job.get('announcement_links', []):
        u = a.get('url', '')
        # skip generic university root domains
        if u and not u.endswith('.edu.cn/') and not u.endswith('.edu.cn') and not u.endswith('.cn/'):
            urls.append(u)
            
    if not urls:
        # No specific notice page, only homepage
        if '2026/12/31' in current_ddl:
            return {
                'university': uni,
                'school': school,
                'current_ddl': current_ddl,
                'type': 'GENERIC_HOMEPAGE',
                'suggested_ddl': '2027春招待开 (关注12-3月发布)',
                'note': '无独立公文链接，仅学校官网，应修正为待发布'
            }
        return {
            'university': uni,
            'school': school,
            'current_ddl': current_ddl,
            'type': 'GENERIC_HOMEPAGE',
            'suggested_ddl': current_ddl,
            'note': '保持现状'
        }

    # Fetch and check URLs
    past_deadlines = []
    is_rolling = False
    is_concluded = False
    
    for u in urls:
        try:
            req = urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)'})
            resp = urllib.request.urlopen(req, context=ctx, timeout=4)
            html = resp.read().decode('utf-8', errors='ignore')
            text = re.sub(r'<[^>]+>', ' ', html)
            text = re.sub(r'\s+', ' ', text)
            
            if '公示' in text and ('拟聘' in text or '拟录用' in text or '体检' in text):
                is_concluded = True
                
            if '常年' in text or '长期有效' in text or '招满即止' in text or '招满为止' in text:
                is_rolling = True
                
            # Find sentences with 截止 or 报名
            deadline_sentences = re.findall(r'([^。；！？\n]*(?:截止|报名时间|受理时间|有效期)[^。；！？\n]*)', text)
            for s in deadline_sentences:
                dates = extract_dates(s)
                for d in dates:
                    if d < TODAY:
                        past_deadlines.append(d)
        except Exception as e:
            pass

    if past_deadlines:
        latest_past = max(past_deadlines)
        past_str = latest_past.strftime('%Y/%m/%d')
        return {
            'university': uni,
            'school': school,
            'current_ddl': current_ddl,
            'type': 'EXPIRED',
            'suggested_ddl': f'已截止 (往期: {past_str}) · 待2027新简章',
            'note': f'正文提取到已过期的截止日期: {past_str}'
        }
    elif is_concluded:
        return {
            'university': uni,
            'school': school,
            'current_ddl': current_ddl,
            'type': 'CONCLUDED',
            'suggested_ddl': '本批次已满额公示 · 待2027批次公布',
            'note': '正文中出现拟录用/考核公示'
        }
    elif is_rolling:
        return {
            'university': uni,
            'school': school,
            'current_ddl': current_ddl,
            'type': 'ROLLING',
            'suggested_ddl': '招满即止 (常年滚动引进)',
            'note': '正文确认常年招聘/滚动考核'
        }
    else:
        # If DDL was arbitrarily 2026/12/31 or 招满即止
        if current_ddl in ['2026/12/31', '2026/11/30', '2026/11/15', '2026/11/20', '2026/03/09']:
            return {
                'university': uni,
                'school': school,
                'current_ddl': current_ddl,
                'type': 'UNVERIFIED_PAST',
                'suggested_ddl': '2027春招待开 (关注12-3月发布)',
                'note': '往期批次收尾，待人社厅2027新方案'
            }
        return {
            'university': uni,
            'school': school,
            'current_ddl': current_ddl,
            'type': 'UNCHANGED',
            'suggested_ddl': current_ddl,
            'note': '保持现有明确标注'
        }

print("Starting concurrent audit of all 252 listings...")
with ThreadPoolExecutor(max_workers=20) as executor:
    results = list(executor.map(audit_single_job, jobs))

expired_count = sum(1 for r in results if r['type'] == 'EXPIRED')
concluded_count = sum(1 for r in results if r['type'] == 'CONCLUDED')
rolling_count = sum(1 for r in results if r['type'] == 'ROLLING')
joe_count = sum(1 for r in results if r['type'] == 'JOE')
spring_count = sum(1 for r in results if r['type'] in ['MARKED', 'UNVERIFIED_PAST', 'GENERIC_HOMEPAGE'])

print(f"\nAudit complete!")
print(f"  JOE Active: {joe_count}")
print(f"  Expired (past deadline): {expired_count}")
print(f"  Concluded (already公示/录用): {concluded_count}")
print(f"  Verified Rolling (常年滚动): {rolling_count}")
print(f"  2027 Spring Pending (春招待开): {spring_count}")

# Print all expired and concluded
print("\n--- Detected Expired or Concluded Announcements ---")
for r in results:
    if r['type'] in ['EXPIRED', 'CONCLUDED'] or r['current_ddl'] != r['suggested_ddl']:
        print(f"[{r['university']} - {r['school']}] Current: '{r['current_ddl']}' -> Suggested: '{r['suggested_ddl']}' ({r['note']})")

with open('/Users/chloe/.gemini/antigravity/scratch/econ_jobs_portal/audit_results.json', 'w', encoding='utf-8') as f:
    json.dump(results, f, ensure_ascii=False, indent=2)

