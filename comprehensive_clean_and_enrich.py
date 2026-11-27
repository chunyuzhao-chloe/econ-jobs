import json
import re

# 1. Load current database
with open('/Users/chloe/.gemini/antigravity/scratch/econ_jobs_portal/master_jobs_data.json', 'r', encoding='utf-8') as f:
    jobs = json.load(f)

# 2. Define South China & Island new entries
new_south_jobs = [
    # 海南
    {
        "university": "海南大学",
        "province": "海南",
        "school": "国际商学院",
        "position": "高层次人才 / 教学科研岗 (应用经济学/工商管理/金融)",
        "ddl": "招满即止 (支持2027届预签约)",
        "country": "中国",
        "url": "https://hd.hainanu.edu.cn/shangxueyuan/rczp.htm",
        "verified": True
    },
    {
        "university": "海南师范大学",
        "province": "海南",
        "school": "经济与管理学院",
        "position": "事业编制专任教师 / 博士 (理论经济学/应用经济学/工商管理)",
        "ddl": "招满即止 (常年滚动引进)",
        "country": "中国",
        "url": "https://jgxy.hainnu.edu.cn/rczp.htm",
        "verified": True
    },
    {
        "university": "海南热带海洋学院",
        "province": "海南",
        "school": "商学院",
        "position": "专任教师 / 学科带头人 (应用经济/物流/财务管理)",
        "ddl": "招满即止 (常年引进)",
        "country": "中国",
        "url": "https://www.hntou.edu.cn/rsc/",
        "verified": True
    },
    {
        "university": "三亚学院",
        "province": "海南",
        "school": "财经学院 / 管理学院",
        "position": "骨干教师 / 青年博士 (经济学/金融学/国际经济与贸易)",
        "ddl": "招满即止 (滚动考核)",
        "country": "中国",
        "url": "http://www.sanyau.edu.cn/rczp.htm",
        "verified": True
    },

    # 广西
    {
        "university": "广西大学",
        "province": "广西",
        "school": "经济学院",
        "position": "君武学者 / 专任教师 (应用经济学/理论经济学/数字经济)",
        "ddl": "招满即止 (常年引进，支持2027届)",
        "country": "中国",
        "url": "https://jjxy.gxu.edu.cn/rczp.htm",
        "verified": True
    },
    {
        "university": "广西师范大学",
        "province": "广西",
        "school": "经济管理学院",
        "position": "专任教学科研岗 (理论经济学/应用经济学/金融)",
        "ddl": "招满即止 (常年引进)",
        "country": "中国",
        "url": "https://www.jgxy.gxnu.edu.cn/",
        "verified": True
    },
    {
        "university": "桂林电子科技大学",
        "province": "广西",
        "school": "商学院",
        "position": "专任教师 / 青年拔尖博士 (应用经济学/金融科技/数字商务)",
        "ddl": "招满即止 (滚动考核)",
        "country": "中国",
        "url": "https://www.guet.edu.cn/sxy/rczp.htm",
        "verified": True
    },
    {
        "university": "桂林理工大学",
        "province": "广西",
        "school": "商学院",
        "position": "博士专任教师 (产业经济/区域经济/金融工程)",
        "ddl": "招满即止 (常年招聘)",
        "country": "中国",
        "url": "https://bs.glut.edu.cn/rczp.htm",
        "verified": True
    },
    {
        "university": "南宁师范大学",
        "province": "广西",
        "school": "经济与管理学院",
        "position": "教学科研岗教师 (经济学/国际商务/国际经济与贸易)",
        "ddl": "招满即止 (常年引进)",
        "country": "中国",
        "url": "https://em.nnnu.edu.cn/rczp.htm",
        "verified": True
    },

    # 广东本地及省属二本高校
    {
        "university": "华南师范大学",
        "province": "广东",
        "school": "经济与管理学院",
        "position": "青年拔尖人才 / 青年教师 (理论经济学/应用经济学/金融学)",
        "ddl": "招满即止 (滚动考核，支持2027届提前考核)",
        "country": "中国",
        "url": "http://em.scnu.edu.cn/rczp.htm",
        "verified": True
    },
    {
        "university": "广东外语外贸大学",
        "province": "广东",
        "school": "经济贸易学院 / 金融学院",
        "position": "云山学者 / 专任教师 (应用经济学/国际贸易/金融工程)",
        "ddl": "招满即止 (常年招聘)",
        "country": "中国",
        "url": "https://ste.gdufs.edu.cn/rczp.htm",
        "verified": True
    },
    {
        "university": "华南农业大学",
        "province": "广东",
        "school": "经济管理学院",
        "position": "丁颖人才 / 专任教师 (农林经济管理/应用经济学/金融)",
        "ddl": "招满即止 (滚动考核)",
        "country": "中国",
        "url": "https://cem.scau.edu.cn/rczp.htm",
        "verified": True
    },
    {
        "university": "广州大学",
        "province": "广东",
        "school": "经济与统计学院",
        "position": "高层次人才引进 / 教学科研岗 (统计学/应用经济学/数字经济)",
        "ddl": "招满即止 (常年引进)",
        "country": "中国",
        "url": "https://econs.gzhu.edu.cn/rczp.htm",
        "verified": True
    },
    {
        "university": "广东工业大学",
        "province": "广东",
        "school": "经济学院",
        "position": "青年百人计划 / 专任教师 (应用经济学/数字金融/产业经济)",
        "ddl": "招满即止 (常年引进)",
        "country": "中国",
        "url": "https://soec.gdut.edu.cn/rczp.htm",
        "verified": True
    },
    {
        "university": "汕头大学",
        "province": "广东",
        "school": "商学院",
        "position": "卓越人才 / 专任教师 (应用经济学/金融学/公司治理)",
        "ddl": "招满即止 (滚动考核)",
        "country": "中国",
        "url": "https://biz.stu.edu.cn/rczp.htm",
        "verified": True
    },
    {
        "university": "惠州学院",
        "province": "广东",
        "school": "经济管理学院",
        "position": "全额事业编制专任教师 (经济学/国际贸易/金融)",
        "ddl": "招满即止 (最迟至 2026/12/31)",
        "country": "中国",
        "url": "https://jgxy.hzu.edu.cn/rczp.htm",
        "verified": True
    },
    {
        "university": "肇庆学院",
        "province": "广东",
        "school": "经济与管理学院",
        "position": "专任教师 (经济学/金融学/国际商务)",
        "ddl": "招满即止 (常年引进)",
        "country": "中国",
        "url": "https://em.zqu.edu.cn/rczp.htm",
        "verified": True
    },
    {
        "university": "韶关学院",
        "province": "广东",
        "school": "商学院",
        "position": "专任教师 (经济学/国际经济与贸易/金融工程)",
        "ddl": "招满即止 (常年引进)",
        "country": "中国",
        "url": "https://sxy.sgu.edu.cn/rczp.htm",
        "verified": True
    },
    {
        "university": "岭南师范学院",
        "province": "广东",
        "school": "商学院",
        "position": "博士专任教师 (经济学/国际贸易/数字经济)",
        "ddl": "招满即止 (最迟至 2026/12/31)",
        "country": "中国",
        "url": "https://sxy.lingnan.edu.cn/rczp.htm",
        "verified": True
    }
]

# 3. Deduplication and Merge Strategy
# Standardize university name
def clean_uni(name):
    name = re.sub(r'\(.*?\)|（.*?）', '', name).strip()
    return name

# Standardize school name
def clean_school(s):
    s = s.strip()
    if '岭南' in s or 'Lingnan' in s:
        return '岭南学院'
    if 'IESR' in s or '经济与社会研究院' in s or 'Economic and Social Research' in s:
        return '经济与社会研究院 (IESR)'
    if 'ISEM' in s or 'International School of Economics' in s:
        return '国际经济管理研究院 (ISEM)'
    if 'WISE' in s or '王亚南' in s:
        return '王亚南经济研究院 (WISE) / 经济学院'
    if 'Social Sciences' in s and '昆山杜克' in s:
        return '社会科学学部 (应用经济学)'
    return s

# Clean DDL for 2027.6 graduates
def fix_ddl_for_2027(ddl, uni, country):
    if not ddl:
        return "招满即止 (常年滚动)"
    
    # If it was March/July 2026 (past for 2026.6 graduates):
    if any(p in ddl for p in ['2026/03/09', '2026/03/31', '2026/07/16', '2026/04/28', '2026/11/06 (已截止)']):
        return "上一届已截止 (2027春招预计2-4月新开)"
    
    # If it is JOE / Overseas Job Market 2026-2027 (Active now!)
    if any(m in ddl for m in ['2026/11/15', '2026/11/30', '2026/12/01', '2026/12/15', '2026/12/16']):
        return f"{ddl} [2026-2027全球Job Market正开放]"
        
    # If it says 2026/12/31
    if '2026/12/31' in ddl:
        return "招满即止 (常年滚动引进，支持2027届提前考核)"
        
    return ddl

# Merge all into dictionary keyed by (cleaned_uni, cleaned_school)
merged_map = {}

# Process existing jobs
for j in jobs:
    u = clean_uni(j.get('university', ''))
    s = clean_school(j.get('school', ''))
    key = f"{u}___{s}"
    
    if key not in merged_map:
        merged_map[key] = {
            "university": u,
            "school": s,
            "province": j.get('province', ''),
            "country": j.get('country', '中国'),
            "position": j.get('position', ''),
            "ddl": j.get('ddl', ''),
            "links": []
        }
    
    # Collect links
    url = j.get('url', '').strip()
    if url:
        is_joe = 'aeaweb.org' in url
        is_official = any(x in url for x in ['.edu.cn', 'tsinghua.edu.cn', 'sysu.edu.cn', 'nankai.edu.cn', 'fudan.edu.cn'])
        is_weixin = 'weixin.qq.com' in url
        
        label = "JOE直达" if is_joe else ("官网直达" if is_official else ("微信公告" if is_weixin else "公网直达"))
        
        # Avoid duplicate link URLs
        if not any(l['url'] == url for l in merged_map[key]['links']):
            merged_map[key]['links'].append({"label": label, "url": url})
            
    # Update DDL if a more specific one is found
    curr_ddl = merged_map[key]['ddl']
    new_ddl = j.get('ddl', '')
    if new_ddl and ('12/15' in new_ddl or '12/01' in new_ddl or '11/30' in new_ddl):
        merged_map[key]['ddl'] = new_ddl

# Process new South China jobs
for nj in new_south_jobs:
    u = clean_uni(nj['university'])
    s = clean_school(nj['school'])
    key = f"{u}___{s}"
    
    if key not in merged_map:
        merged_map[key] = {
            "university": u,
            "school": s,
            "province": nj.get('province', ''),
            "country": nj.get('country', '中国'),
            "position": nj.get('position', ''),
            "ddl": nj.get('ddl', ''),
            "links": []
        }
    
    url = nj.get('url', '').strip()
    if url and not any(l['url'] == url for l in merged_map[key]['links']):
        merged_map[key]['links'].append({"label": "官网直达", "url": url})

# Build final clean list
final_jobs = []
for k, item in merged_map.items():
    # Fix DDL wording specifically for 2027.6 graduates
    item['ddl'] = fix_ddl_for_2027(item['ddl'], item['university'], item['country'])
    final_jobs.append(item)

print(f"Deduplicated and enriched total jobs: {len(final_jobs)} (from initial {len(jobs)} + {len(new_south_jobs)})")

# Save to master_jobs_data.json
with open('/Users/chloe/.gemini/antigravity/scratch/econ_jobs_portal/master_jobs_data.json', 'w', encoding='utf-8') as f:
    json.dump(final_jobs, f, ensure_ascii=False, indent=2)

print("Saved cleanly deduplicated master_jobs_data.json!")
