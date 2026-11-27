import json
import re

# 1. Load user's hand-crafted records
with open('/Users/chloe/.gemini/antigravity/scratch/econ_jobs_portal/user_job_market_db.json', 'r', encoding='utf-8') as f:
    user_jobs = json.load(f)

# 2. Run scraper to get ALL unfiltered jobs from AEA JOE for China, Canada, Australia
from full_sweep_scraper import scrape_joe_by_country

china_all = scrape_joe_by_country("China")
canada_all = scrape_joe_by_country("Canada")
aus_all = scrape_joe_by_country("Australia")

# 3. Merge: If a university already exists in user's list, keep user's ultra-detailed fields (DDL, refSeparate, contact, etc.)
# If it's a new university from AEA JOE, add it!

final_list = []
seen_urls = set()

# First add user's verified jobs
for u in user_jobs:
    url = u.get("url", "")
    seen_urls.add(url)
    # extract JOE ID if any
    joe_m = re.search(r'JOE_ID=([^&"\'\s]+)', url)
    joe_id = joe_m.group(1) if joe_m else ""
    if joe_id:
        seen_urls.add(joe_id)

    final_list.append({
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
        "applyMethod": u.get("applyMethod", "AEA-JOE 系统"),
        "contact": u.get("contact", ""),
        "category": "user_tracked"
    })

# Now add newly scraped China listings that were NOT in user's list
added_china = 0
for c in china_all:
    c_url = c.get("url", "")
    joe_m = re.search(r'JOE_ID=([^&"\'\s]+)', c_url)
    joe_id = joe_m.group(1) if joe_m else ""
    
    if c_url in seen_urls or (joe_id and joe_id in seen_urls):
        continue
    # check if university already in final_list
    u_name = c.get("university", "")
    if any(u_name[:4] in f["university"] for f in final_list if len(u_name)>=4):
        continue
        
    seen_urls.add(c_url)
    if joe_id:
        seen_urls.add(joe_id)
        
    c["category"] = "user_tracked"
    final_list.append(c)
    added_china += 1

print(f"Added {added_china} new China institutions from full AEA JOE scrape!")

# Add Canada listings
for can in canada_all:
    final_list.append(can)

# Add Australia listings
for aus in aus_all:
    final_list.append(aus)

print(f"Total merged master database records: {len(final_list)}")

with open('/Users/chloe/.gemini/antigravity/scratch/econ_jobs_portal/master_jobs_data.json', 'w', encoding='utf-8') as f:
    json.dump(final_list, f, ensure_ascii=False, indent=2)

