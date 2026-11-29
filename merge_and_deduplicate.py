import json
import re

DATA_FILE = '/Users/chloe/.gemini/antigravity/scratch/econ_jobs_portal/master_jobs_data.json'

with open(DATA_FILE, 'r', encoding='utf-8') as f:
    jobs = json.load(f)

# Non-academic / non-econ / private / excluded institutions filter
BLACKLIST = [
    '跨域无人系', '智能无人系统', '调剂药师', '急诊科', '仪器深圳分中心',
    # 专科高职院校过滤（非本科）
    '武汉商贸职业学院', '苏州高博职业学院',
    # 明确无经济学学科高校
    '大湾区大学', '香港城市大学(东莞)', '香港城市大学（东莞）',
    '论坛', '青年学者论坛', '研讨会'
]
jobs = [j for j in jobs if not any(b in (j.get('university', '') + ' ' + j.get('school', '') + ' ' + j.get('position', '')) for b in BLACKLIST)]

def normalize_key(job):
    u = job.get('university', '').strip()
    s = job.get('school', '').strip()
    p = job.get('position', '').strip()
    
    # Strip (School of Economics), (ISEM) etc from school
    s_clean = re.sub(r'\(.*?\)', '', s).strip()
    if s_clean in ['商学院 / 经济系', 'Department of Economics', '经济系', '经济与管理学院 / 经济系', 'School of Economics', 'School of Business', '商学院']:
        s_norm = 'business_or_econ_dept'
    elif '国际经济管理' in s_clean:
        s_norm = 'isem'
    else:
        s_norm = s_clean
        
    # Position norm
    p_norm = p.lower()
    for w in ['博士后', 'postdoctoral', 'postdoc', 'position', 'positions', 'researcher', 'fellow', '(', ')', '（', '）', ':', '：', '[教职]', '[博后]', '[教职/博后]']:
        p_norm = p_norm.replace(w, '')
    p_norm = ' '.join(p_norm.split())
    
    # Specific school normalizations
    if '华东理工' in u:
        s_norm = 'ecust_biz_econ'
        p_norm = 'ecust_assistant_prof_econ'
    elif 'Aalto' in u and 'economics of information' in p_norm:
        p_norm = 'economics of information'
        s_norm = 'econ_dept'
    elif 'NYU Abu Dhabi' in u and ('Economics' in s or '经济学系' in s) and ('economics' in p_norm or '经济学' in p):
        s_norm = 'nyuad_econ_dept'
        p_norm = 'postdoc_economics'
    elif '东北林业' in u and '经济管理' in s:
        s_norm = 'nefu_sem'
        p_norm = 'nefu_faculty'
        
    return u, s_norm, p_norm

merged_map = {}
order = []

for j in jobs:
    key = normalize_key(j)
    
    if key not in merged_map:
        merged_map[key] = j
        order.append(key)
    else:
        existing = merged_map[key]
        print(f"Merging duplicate in {key[0]}:")
        print(f"  Existing: {existing.get('school')} | {existing.get('position')}")
        print(f"  Incoming: {j.get('school')} | {j.get('position')}")
        
        # Merge announcement_links
        existing_urls = {l['url'] for l in existing.get('announcement_links', [])}
        for link in j.get('announcement_links', []):
            if link['url'] not in existing_urls:
                existing.setdefault('announcement_links', []).append(link)
                existing_urls.add(link['url'])
                
        # Merge links if present
        existing_main_urls = {l['url'] for l in existing.get('links', [])}
        for link in j.get('links', []):
            if link['url'] not in existing_main_urls:
                existing.setdefault('links', []).append(link)
                existing_main_urls.add(link['url'])

        # Keep applied status if either was applied
        if j.get('default_status') == 'applied' or existing.get('default_status') == 'applied':
            existing['default_status'] = 'applied'
            
        # Refine specific merged names
        if '华东理工' in key[0]:
            existing['school'] = '商学院 (School of Business) / 经济学系'
            existing['position'] = '助理教授 (Assistant Professor / Tenure-Track)'
            if not existing.get('college_url'):
                existing['college_url'] = 'https://bs.ecust.edu.cn/'
        elif 'Aalto' in key[0] and 'economics of information' in key[2]:
            existing['school'] = '经济学系 (Department of Economics)'
            existing['position'] = '博士后 (Postdoctoral Researcher in the Economics of Information)'
        elif 'NYU Abu Dhabi' in key[0] and key[1] == 'nyuad_econ_dept':
            existing['school'] = '社会科学部 / 经济学系 (Economics)'
            existing['position'] = '博士后 (经济学系专任博士后: 微观/宏观/计量经济学)'
        elif '东北林业' in key[0]:
            existing['school'] = '经济管理学院'
            existing['position'] = '专任教师 / 成栋学者 (应用经济/金融/农林经济管理)'

deduped_jobs = [merged_map[k] for k in order]

# 办学性质标注逻辑 (民办本科 / 独立学院 / 职业本科)
PRIVATE_BACHELORS = [
    '三亚学院', '宁波财经学院', '山西工商学院', '广州商学院',
    '温州商学院', '湖北商贸学院', '烟台理工学院', '福州外语外贸学院',
    '郑州升达经贸管理学院', '郑州商学院'
]
INDEPENDENT_COLLEGES = ['珠江学院']
VOCATIONAL_BACHELORS = ['山东工程职业技术大学']

for j in deduped_jobs:
    u = j.get('university', '')
    s = j.get('school', '')
    full_str = f"{u} {s}"
    if any(p in full_str for p in PRIVATE_BACHELORS):
        j['school_nature'] = '民办本科'
    elif any(inc in full_str for inc in INDEPENDENT_COLLEGES):
        j['school_nature'] = '民办独立学院'
    elif any(v in full_str for v in VOCATIONAL_BACHELORS) or ('职业技术大学' in u or '职业大学' in u):
        j['school_nature'] = '职业本科'


with open(DATA_FILE, 'w', encoding='utf-8') as f:
    json.dump(deduped_jobs, f, ensure_ascii=False, indent=2)

print(f"\nSuccessfully deduplicated! Total clean records: {len(deduped_jobs)}")
