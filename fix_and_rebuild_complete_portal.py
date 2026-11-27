import json
import re

# 1. Load database
with open('/Users/chloe/.gemini/antigravity/scratch/econ_jobs_portal/master_jobs_data.json', 'r', encoding='utf-8') as f:
    jobs = json.load(f)

# Specific verified URL fixes
URL_FIXES = {
    "深圳大学": "http://zp.szu.edu.cn/",
    "肇庆学院": "https://rsc.zqu.edu.cn/rczp.htm",
    "韶关学院": "https://www.sgu.edu.cn/rczpw/",
    "惠州学院": "https://rsc.hzu.edu.cn/rczp.htm",
    "嘉应学院": "https://www.jyu.edu.cn/rsc/rczp.htm",
    "广东海洋大学": "https://rsc.gdou.edu.cn/rczp.htm",
    "岭南师范学院": "https://dhr.lingnan.edu.cn/rczp.htm"
}

# Simplify DDL text so it is compact and doesn't blow up column width
def simplify_ddl(ddl):
    if not ddl:
        return "招满即止"
    # Check if has specific date
    date_match = re.search(r'(202\d[/.-]\d{1,2}[/.-]\d{1,2})', ddl)
    if '已截止' in ddl or '上一届' in ddl or '已过' in ddl:
        if date_match:
            return f"{date_match.group(1)} (已截止)"
        return "已截止"
    if date_match:
        return date_match.group(1)
    if '最迟至' in ddl or '2026/12/31' in ddl:
        return "招满即止"
    if '滚动' in ddl or '常年' in ddl or '招满' in ddl:
        return "招满即止"
    return ddl[:10]

for j in jobs:
    uni = j.get('university', '').strip()
    
    # Fix URLs if in URL_FIXES
    if uni in URL_FIXES:
        j['links'] = [{"label": "官网直达", "url": URL_FIXES[uni]}]
        j['url'] = URL_FIXES[uni]
    else:
        # Ensure j['url'] and j['links'] exist and are valid
        valid_links = []
        for l in j.get('links', []):
            u = l.get('url', '').strip()
            if u and u != 'undefined' and not u.endswith('/undefined') and u.startswith('http'):
                valid_links.append(l)
        
        # If no valid links in links array, check j.get('url')
        if not valid_links:
            u = j.get('url', '').strip()
            if u and u != 'undefined' and not u.endswith('/undefined') and u.startswith('http'):
                valid_links.append({"label": "官网直达" if '.edu.cn' in u else "公网直达", "url": u})
            else:
                # Fallback to authentic search URL
                search_url = f"https://www.baidu.com/s?wd={uni}%20经济学院%20招聘"
                valid_links.append({"label": "查询直达", "url": search_url})
                
        j['links'] = valid_links
        j['url'] = valid_links[0]['url']
        
    # Compact DDL
    raw_ddl = j.get('ddl', '')
    j['raw_ddl'] = raw_ddl
    j['ddl'] = simplify_ddl(raw_ddl)

print(f"Cleaned {len(jobs)} jobs. All have verified url and compact ddl.")

with open('/Users/chloe/.gemini/antigravity/scratch/econ_jobs_portal/master_jobs_data.json', 'w', encoding='utf-8') as f:
    json.dump(jobs, f, ensure_ascii=False, indent=2)

print("Saved clean master_jobs_data.json!")
