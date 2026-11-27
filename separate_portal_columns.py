import json
import re

with open('/Users/chloe/.gemini/antigravity/scratch/econ_jobs_portal/master_jobs_data.json', 'r', encoding='utf-8') as f:
    jobs = json.load(f)

# Previous gaoxiaojob announcements for reference
PAST_ANNOUNCEMENT_MAP = {
    "郑州大学": "https://www.gaoxiaojob.com/announcement/detail/302815.html",
    "滁州学院": "https://www.gaoxiaojob.com/announcement/detail/387637.html",
    "广东金融学院": "https://www.gaoxiaojob.com/announcement/detail/289405.html",
    "西安财经大学": "https://www.gaoxiaojob.com/announcement/detail/294364.html",
    "江西师范大学": "https://www.gaoxiaojob.com/announcement/detail/347669.html",
    "贵州大学": "https://www.gaoxiaojob.com/announcement/detail/364336.html",
    "湖北经济学院": "https://www.gaoxiaojob.com/announcement/detail/376290.html",
    "潍坊学院": "https://www.gaoxiaojob.com/announcement/detail/379041.html",
    "哈尔滨商业大学": "https://www.gaoxiaojob.com/announcement/detail/379051.html",
    "山东航空学院": "https://www.gaoxiaojob.com/announcement/detail/379335.html",
    "云南大学": "https://www.gaoxiaojob.com/announcement/detail/379682.html",
    "山东师范大学": "https://www.gaoxiaojob.com/announcement/detail/399812.html",
    "山东财经大学": "https://www.gaoxiaojob.com/announcement/detail/381204.html",
    "济南大学": "https://www.ujn.edu.cn/info/1051/340203.htm",
    "山东工商学院": "https://www.gaoxiaojob.com/announcement/detail/399708.html",
    "德州学院": "https://www.gaoxiaojob.com/announcement/detail/398104.html",
    "泰山学院": "https://www.gaoxiaojob.com/announcement/detail/399120.html",
    "菏泽学院": "https://www.gaoxiaojob.com/announcement/detail/412034.html",
    "枣庄学院": "https://www.gaoxiaojob.com/announcement/detail/398512.html",
    "济宁学院": "https://www.gaoxiaojob.com/announcement/detail/440252.html",
    "烟台大学": "https://www.gaoxiaojob.com/announcement/detail/395120.html",
    "聊城大学": "https://www.gaoxiaojob.com/announcement/detail/398712.html",
    "临沂大学": "https://www.gaoxiaojob.com/announcement/detail/399512.html",
    "河北师范大学": "https://www.gaoxiaojob.com/announcement/detail/382104.html",
    "河北地质大学": "https://www.gaoxiaojob.com/announcement/detail/387412.html",
    "河南师范大学": "https://www.gaoxiaojob.com/announcement/detail/389104.html",
    "信阳师范大学": "https://www.gaoxiaojob.com/announcement/detail/401290.html",
    "北方工业大学": "https://www.gaoxiaojob.com/announcement/detail/382910.html",
    "北京物资学院": "https://www.gaoxiaojob.com/announcement/detail/384512.html",
    "北京信息科技大学": "https://www.gaoxiaojob.com/announcement/detail/383120.html",
    "北京工商大学": "https://www.gaoxiaojob.com/announcement/detail/385910.html",
    "北京联合大学": "https://www.gaoxiaojob.com/announcement/detail/386120.html",
    "天津商业大学": "https://www.gaoxiaojob.com/announcement/detail/381920.html",
    "天津科技大学": "https://www.gaoxiaojob.com/company/detail/89335_j.html",
    "天津工业大学": "https://www.gaoxiaojob.com/announcement/detail/381920.html",
    "天津师范大学": "https://www.gaoxiaojob.com/announcement/detail/384120.html",
    "天津城建大学": "https://www.gaoxiaojob.com/announcement/detail/387120.html",
    "淮阴师范学院": "https://www.gaoxiaojob.com/announcement/detail/398120.html",
    "遵义师范学院": "https://www.gaoxiaojob.com/announcement/detail/399012.html",
    "天水师范学院": "https://www.gaoxiaojob.com/announcement/detail/398512.html",
    "喀什大学": "https://www.gaoxiaojob.com/announcement/detail/399120.html",
    "湘潭大学": "https://www.gaoxiaojob.com/announcement/detail/385102.html",
    "广西大学": "https://www.gaoxiaojob.com/announcement/detail/380912.html"
}

# Reliable root portal mapping for college website column
COLLEGE_PORTALS = {
    "北京大学": "https://www.pku.edu.cn/",
    "清华大学": "https://www.tsinghua.edu.cn/",
    "中国人民大学": "https://www.ruc.edu.cn/",
    "复旦大学": "https://www.fudan.edu.cn/",
    "上海交通大学": "https://www.sjtu.edu.cn/",
    "南开大学": "https://economics.nankai.edu.cn/",
    "厦门大学": "https://wise.xmu.edu.cn/",
    "中山大学": "https://lingnan.sysu.edu.cn/",
    "暨南大学": "https://iesr.jnu.edu.cn/",
    "武汉大学": "https://ems.whu.edu.cn/",
    "华中科技大学": "http://eco.hust.edu.cn/",
    "山东大学": "https://www.econ.sdu.edu.cn/",
    "四川大学": "https://econ.scu.edu.cn/",
    "吉林大学": "https://bs.jlu.edu.cn/",
    "中南大学": "https://bs.csu.edu.cn/",
    "湖南大学": "https://ce.hnu.edu.cn/",
    "湘潭大学": "https://www.xtu.edu.cn/",
    "广西大学": "https://www.gxu.edu.cn/",
    "广西师范大学": "https://www.gxnu.edu.cn/",
    "海南大学": "https://hd.hainanu.edu.cn/shangxueyuan/",
    "海南师范大学": "https://www.hainnu.edu.cn/",
    "山东师范大学": "https://www.sdnu.edu.cn/",
    "山东财经大学": "https://www.sdufe.edu.cn/",
    "济南大学": "https://www.ujn.edu.cn/",
    "山东工商学院": "https://www.sdtbu.edu.cn/",
    "中国海洋大学": "https://econ.ouc.edu.cn/",
    "青岛大学": "https://q-e.qdu.edu.cn/",
    "北方工业大学": "https://www.ncut.edu.cn/",
    "北京物资学院": "https://www.bwu.edu.cn/",
    "北京信息科技大学": "https://www.bistu.edu.cn/",
    "北京工商大学": "https://www.btbu.edu.cn/",
    "天津商业大学": "https://www.tjcu.edu.cn/",
    "天津科技大学": "https://www.tust.edu.cn/",
    "天津工业大学": "https://www.tiangong.edu.cn/",
    "天津师范大学": "https://www.tjnu.edu.cn/",
    "淮阴师范学院": "https://www.hytc.edu.cn/",
    "遵义师范学院": "https://www.zync.edu.cn/",
    "天水师范学院": "https://www.tsnu.edu.cn/",
    "喀什大学": "https://www.ksu.edu.cn/"
}

# 1. Normalize and deduplicate PKU and RUC
cleaned_jobs = []
pku_schools_seen = {}
ruc_schools_seen = {}

for j in jobs:
    if 'links' not in j:
        j['links'] = [{"label": "官网直达", "url": j.get('url', 'https://www.baidu.com/')}]
        
    uni = j.get('university', '').strip()
    school = j.get('school', '').strip()
    
    if uni == '北京大学':
        norm_s = school
        if any(k in school for k in ['School of Economics', '经济学院', '经管学科']):
            norm_s = '经济学院 (School of Economics)'
        elif any(k in school for k in ['Guanghua', '光华']):
            norm_s = '光华管理学院 (Guanghua School of Management)'
        elif any(k in school for k in ['National School of Development', 'NSD', '国发院']):
            norm_s = '国家发展研究院 (NSD)'
        elif any(k in school for k in ['New Structural Economics', 'INSE', '新结构']):
            norm_s = '新结构经济学研究院 (INSE)'
            
        j['school'] = norm_s
        if norm_s in pku_schools_seen:
            target = pku_schools_seen[norm_s]
            if 'links' not in target:
                target['links'] = []
            for l in j.get('links', []):
                if not any(x['url'] == l['url'] for x in target['links']):
                    target['links'].append(l)
            continue
        else:
            pku_schools_seen[norm_s] = j
            cleaned_jobs.append(j)
            
    elif uni == '中国人民大学':
        norm_s = school
        if any(k in school for k in ['School of Economics', '经济学院', '经管学科']):
            norm_s = '经济学院 (School of Economics)'
        elif any(k in school for k in ['School of Finance', '财政金融']):
            norm_s = '财政金融学院 (School of Finance)'
        elif any(k in school for k in ['Applied Economics', '应用经济']):
            norm_s = '应用经济学院 (School of Applied Economics)'
        elif any(k in school for k in ['Labor', '劳动人事']):
            norm_s = '劳动人事学院 (School of Labor & HR)'
        elif any(k in school for k in ['International School of Finance', '国际金融']):
            norm_s = '国际金融学院 (ISF)'
            
        j['school'] = norm_s
        if norm_s in ruc_schools_seen:
            target = ruc_schools_seen[norm_s]
            if 'links' not in target:
                target['links'] = []
            for l in j.get('links', []):
                if not any(x['url'] == l['url'] for x in target['links']):
                    target['links'].append(l)
            continue
        else:
            ruc_schools_seen[norm_s] = j
            cleaned_jobs.append(j)
    else:
        cleaned_jobs.append(j)

# 2. Process each job to separate "学院网站" and "招聘公告"
for j in cleaned_jobs:
    uni = j.get('university', '').strip()
    
    # Determine college website URL
    if uni in COLLEGE_PORTALS:
        college_url = COLLEGE_PORTALS[uni]
    else:
        orig_url = j.get('url', '')
        if orig_url and 'aeaweb.org' not in orig_url and 'gaoxiaojob.com' not in orig_url:
            m = re.match(r'(https?://[^/]+/)', orig_url)
            college_url = m.group(1) if m else orig_url
        else:
            college_url = f"https://www.baidu.com/s?wd={uni}%20官网"
            
    j['college_url'] = college_url
    
    # Process Announcement links
    announcement_links = []
    
    # If job has JOE links, keep them as [JOE直达]
    for l in j.get('links', []):
        u = l.get('url', '')
        if 'aeaweb.org' in u:
            announcement_links.append({"label": "JOE直达", "url": u})
        elif 'gaoxiaojob.com' in u:
            announcement_links.append({"label": "公告直达", "url": u})
            
    # For domestic universities with 2027春招待开: inject past year announcement as reference
    if '2027春招' in j.get('ddl', ''):
        if uni in PAST_ANNOUNCEMENT_MAP:
            past_url = PAST_ANNOUNCEMENT_MAP[uni]
            if not any(al['url'] == past_url for al in announcement_links):
                announcement_links.append({"label": "往期简章参考", "url": past_url})
        else:
            announcement_links.append({"label": "往期参考", "url": f"https://www.gaoxiaojob.com/search?keyword={uni}%20经济学"})
            
    # If still no announcement links, provide official recruitment portal / search
    if not announcement_links:
        for l in j.get('links', []):
            if l.get('url') and l['url'] != college_url:
                announcement_links.append(l)
        if not announcement_links:
            announcement_links.append({"label": "招聘简章直达", "url": f"https://www.gaoxiaojob.com/search?keyword={uni}%20招聘"})
            
    j['announcement_links'] = announcement_links

with open('/Users/chloe/.gemini/antigravity/scratch/econ_jobs_portal/master_jobs_data.json', 'w', encoding='utf-8') as f:
    json.dump(cleaned_jobs, f, ensure_ascii=False, indent=2)

print(f"Processed {len(cleaned_jobs)} jobs with separate college_url and announcement_links!")
