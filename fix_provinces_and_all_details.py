import json
import re

with open('/Users/chloe/.gemini/antigravity/scratch/econ_jobs_portal/master_jobs_data.json', 'r', encoding='utf-8') as f:
    jobs = json.load(f)

# Fix specific jobs
for j in jobs:
    uni = j.get('university', '').strip()
    school = j.get('school', '').strip()
    
    # 1. HKUST Guangzhou
    if '香港科技大学' in uni and '社会枢纽' in school:
        j['university'] = '香港科技大学 (广州)'
        j['province'] = '广东'
        j['school'] = '社会枢纽金融科技学域 (Society Hub / FinTech)'
    elif '香港科技大学' in uni:
        j['province'] = '香港'
        j['school'] = '经济学系 (Department of Economics)'
        
    # 2. Hong Kong entities
    if '香港金融管理局' in uni:
        j['province'] = '香港'
        
    # 3. Shanghai entities
    if any(k in uni for k in ['纽约大学上海分校', '上海纽约大学']):
        j['university'] = '上海纽约大学'
        j['province'] = '上海'
    if '东华大学' in uni:
        j['province'] = '上海'
    if '中欧国际工商' in uni:
        j['province'] = '上海'
    if '复旦大学' in uni:
        j['province'] = '上海'
        
    # 4. Beijing entities
    if '首都经济贸易大学' in uni:
        j['province'] = '北京'
    if '中国科学院' in uni:
        j['province'] = '北京'
    if '长江商学院' in uni:
        j['province'] = '北京'
        
    # 5. Zhejiang entities
    if '宁波诺丁汉' in uni:
        j['province'] = '浙江'
    if '温州商学院' in uni:
        j['province'] = '浙江'
        
    # 6. Overseas
    if any(k in uni for k in ['戴尔豪斯', '英属哥伦比亚', '西蒙菲莎', '卡尔加里', '阿尔伯塔', '劳里埃', '加拿大央行', '多伦多', '麦吉尔']):
        j['province'] = '加拿大'
    if any(k in uni for k in ['迪肯大学', '澳大利亚储备银行', '澳大利亚国立大学', '悉尼大学', '墨尔本大学', '莫纳什', '昆士兰', '新南威尔士', '阿德莱德', '西澳']):
        j['province'] = '澳大利亚'
    if any(k in uni for k in ['Uber', 'CRA', '阿瑟咨询', '美国国家经济研究局']):
        j['province'] = '海外业界 (智库/咨询)'

# Deduplicate Fudan University
fudan_econ = None
fudan_mgmt = None
cueb_isem = None
cueb_stat = None

final_jobs = []
for j in jobs:
    uni = j.get('university', '').strip()
    school = j.get('school', '').strip()
    
    if uni == '复旦大学':
        if 'Management' in school or '管理学院' in school:
            if not fudan_mgmt:
                j['school'] = '管理学院 (School of Management)'
                fudan_mgmt = j
                final_jobs.append(j)
        else:
            if not fudan_econ:
                j['school'] = '经济学院 (School of Economics)'
                fudan_econ = j
                final_jobs.append(j)
            else:
                # merge links
                for l in j.get('announcement_links', []):
                    if not any(x['url'] == l['url'] for x in fudan_econ['announcement_links']):
                        fudan_econ['announcement_links'].append(l)
    elif uni == '首都经济贸易大学':
        if 'ISEM' in school or '国际经济管理' in school:
            if not cueb_isem:
                j['school'] = '国际经济管理研究院 (ISEM)'
                cueb_isem = j
                final_jobs.append(j)
            else:
                for l in j.get('announcement_links', []):
                    if not any(x['url'] == l['url'] for x in cueb_isem['announcement_links']):
                        cueb_isem['announcement_links'].append(l)
        else:
            if not cueb_stat:
                j['school'] = '统计与数据科学学院 / 经济学院'
                cueb_stat = j
                final_jobs.append(j)
    else:
        final_jobs.append(j)

with open('/Users/chloe/.gemini/antigravity/scratch/econ_jobs_portal/master_jobs_data.json', 'w', encoding='utf-8') as f:
    json.dump(final_jobs, f, ensure_ascii=False, indent=2)

print(f"Repaired and deduplicated! Total jobs now: {len(final_jobs)}")
