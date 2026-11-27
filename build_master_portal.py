import json

with open('/Users/chloe/.gemini/antigravity/scratch/econ_jobs_portal/user_job_market_db.json', 'r', encoding='utf-8') as f:
    user_jobs = json.load(f)

with open('/Users/chloe/.gemini/antigravity/scratch/econ_jobs_portal/jobs_full_database.json', 'r', encoding='utf-8') as f:
    other_jobs = json.load(f)

# Combine and normalize
master_database = []

# 1. Add user jobs first
for j in user_jobs:
    master_database.append({
        "university": j.get("university"),
        "tier": j.get("tier", "985 / 双一流"),
        "region": j.get("region", "中国"),
        "city": j.get("city", ""),
        "school": j.get("school", ""),
        "role": j.get("role", "助理教授"),
        "ddl": j.get("ddl", ""),
        "refSeparate": j.get("refSeparate", "否"),
        "source": j.get("source", "AEA JOE"),
        "url": j.get("url", "#"),
        "materials": j.get("materials", "CV, Cover Letter, JMP, Reference Letters"),
        "applyMethod": j.get("applyMethod", "AEA-JOE 系统"),
        "contact": j.get("contact", ""),
        "category": "user_tracked"
    })

# 2. Add overseas (Europe, Canada, Australia) & public/local
for o in other_jobs:
    # avoid simple duplicates
    univ = o.get("university", "")
    if any(univ.split(" ")[0] in u["university"] for u in master_database):
        continue
    
    master_database.append({
        "university": univ,
        "tier": o.get("tier", ""),
        "region": o.get("region", ""),
        "city": o.get("city", ""),
        "school": o.get("school", ""),
        "role": o.get("roleDetail", ""),
        "ddl": o.get("deadline", ""),
        "refSeparate": "是" if "博后" in o.get("roleDetail", "") else "视系统而定",
        "source": "EJM / 官网",
        "url": o.get("url", "#"),
        "materials": "CV, Job Market Paper, Research Statement, 3 Letters of Reference",
        "applyMethod": "网申系统 / EJM / 邮箱",
        "contact": o.get("note", ""),
        "category": "extended"
    })

print(f"Total master database records: {len(master_database)}")

with open('/Users/chloe/.gemini/antigravity/scratch/econ_jobs_portal/master_jobs_data.json', 'w', encoding='utf-8') as f:
    json.dump(master_database, f, ensure_ascii=False, indent=2)

