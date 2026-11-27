import urllib.request
import re
import json
import ssl

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE
USER_AGENT = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"

# Load user's hand-crafted entries to preserve user's custom DDL, refSeparate, contact
with open('/Users/chloe/.gemini/antigravity/scratch/econ_jobs_portal/user_job_market_db.json', 'r', encoding='utf-8') as f:
    user_jobs = json.load(f)

# Helper to parse AEA country page
def parse_aea_country(country_name):
    url = f"https://www.aeaweb.org/joe/listings?country={country_name}"
    headers = {"User-Agent": USER_AGENT}
    req = urllib.request.Request(url, headers=headers)
    
    with urllib.request.urlopen(req, timeout=20, context=ctx) as r:
        html = r.read().decode('utf-8')
        
    groups = html.split('<div class="listing-institution-group-item">')
    results = []
    
    for g in groups[1:]:
        inst_m = re.search(r'<h5 class="group-header-title">([^<]+)</h5>', g)
        inst = inst_m.group(1).strip() if inst_m else "University"
        inst = inst.replace("&amp;", "&").replace("&#039;", "'")
        
        # Split items under this institution
        items = g.split('<h6 class="listing-item-header-title">')
        for item in items[1:]:
            title_m = re.search(r'>([^<]+)</a>', item)
            title = title_m.group(1).strip() if title_m else "Economics Faculty Position"
            title = title.replace("&amp;", "&").replace("&#039;", "'")
            
            id_m = re.search(r'JOE_ID=([^&"\'\s]+)', item)
            if not id_m:
                continue
            job_id = id_m.group(1)
            
            link_m = re.search(r'<a href="(/joe/listing\.php\?JOE_ID=[^"]+)"', item)
            full_url = "https://www.aeaweb.org" + link_m.group(1) if link_m else f"https://www.aeaweb.org/joe/listing.php?JOE_ID={job_id}"
            
            date_m = re.search(r'Date Posted:\s*([^<]+)<', item)
            pub_date = date_m.group(1).strip() if date_m else ""
            
            loc_m = re.search(r'Location:</span>\s*([^<]+)<', item)
            loc = loc_m.group(1).strip() if loc_m else country_name
            loc = re.sub(r'\s+', ' ', loc).strip()
            
            results.append({
                "institution": inst,
                "title": title,
                "job_id": job_id,
                "url": full_url,
                "date_posted": pub_date,
                "location": loc,
                "country": country_name
            })
            
    return results

print("[*] 正在全量遍历抓取 AEA JOE: China, Canada, Australia...")
china_raw = parse_aea_country("China")
canada_raw = parse_aea_country("Canada")
aus_raw = parse_aea_country("Australia")

print(f"China Raw: {len(china_raw)} | Canada Raw: {len(canada_raw)} | Australia Raw: {len(aus_raw)}")

# Build final unified dataset
final_db = []
seen_job_ids = set()

# 1. First add user's customized 37 records with highest fidelity
for u in user_jobs:
    u_url = u.get("url", "")
    id_m = re.search(r'JOE_ID=([^&"\'\s]+)', u_url)
    if id_m:
        seen_job_ids.add(id_m.group(1))
    
    final_db.append({
        "university": u.get("university"),
        "tier": u.get("tier", "985 / 双一流"),
        "region": u.get("region", "中国"),
        "city": u.get("city", ""),
        "school": u.get("school", "经济学院 / 商学院"),
        "role": u.get("role", "助理教授"),
        "ddl": u.get("ddl", "见 JOE 详情"),
        "refSeparate": u.get("refSeparate", "否"),
        "source": u.get("source", "AEA JOE"),
        "url": u.get("url", ""),
        "applyMethod": u.get("applyMethod", "AEA-JOE 系统直投"),
        "contact": u.get("contact", "见公告内页"),
        "category": "user_tracked"
    })

# 2. Add remaining China listings from AEA JOE
for c in china_raw:
    jid = c["job_id"]
    if jid in seen_job_ids:
        continue
    seen_job_ids.add(jid)
    
    final_db.append({
        "university": c["institution"],
        "tier": "重点高校 / 科研院所",
        "region": "中国",
        "city": c["location"],
        "school": "经济/商学/经管学系",
        "role": c["title"],
        "ddl": "详见 JOE 官方公告",
        "refSeparate": "视系统要求",
        "source": "AEA JOE (官方全量)",
        "url": c["url"],
        "applyMethod": "AEA-JOE 系统直投",
        "contact": "见 JOE Listing 正文",
        "category": "china_all"
    })

# 3. Add Canada listings from AEA JOE
for can in canada_raw:
    jid = can["job_id"]
    if jid in seen_job_ids:
        continue
    seen_job_ids.add(jid)
    
    final_db.append({
        "university": can["institution"],
        "tier": "加拿大顶尖大学 / 机构",
        "region": "加拿大",
        "city": can["location"],
        "school": "Department of Economics / Business",
        "role": can["title"],
        "ddl": "详见 JOE 官方公告",
        "refSeparate": "视系统要求",
        "source": "AEA JOE (加拿大官方)",
        "url": can["url"],
        "applyMethod": "AEA-JOE 系统直投",
        "contact": "见 JOE Listing 正文",
        "category": "canada"
    })

# 4. Add Australia listings from AEA JOE
for a in aus_raw:
    jid = a["job_id"]
    if jid in seen_job_ids:
        continue
    seen_job_ids.add(jid)
    
    final_db.append({
        "university": a["institution"],
        "tier": "澳洲八大 (Go8) / 知名大学",
        "region": "澳大利亚",
        "city": a["location"],
        "school": "School of Economics / Business",
        "role": a["title"],
        "ddl": "详见 JOE 官方公告",
        "refSeparate": "视系统要求",
        "source": "AEA JOE (澳洲官方)",
        "url": a["url"],
        "applyMethod": "AEA-JOE 系统直投",
        "contact": "见 JOE Listing 正文",
        "category": "australia"
    })

# 5. Add GaoXiaoJob verified public detail links
from add_gaoxiaojob_verified import gaoxiaojob_entries
for g in gaoxiaojob_entries:
    final_db.append(g)

print(f"\n[+] 全景无死角数据合并完成！总计真实挂牌公告: {len(final_db)} 条")

with open('/Users/chloe/.gemini/antigravity/scratch/econ_jobs_portal/master_jobs_data.json', 'w', encoding='utf-8') as f:
    json.dump(final_db, f, ensure_ascii=False, indent=2)

