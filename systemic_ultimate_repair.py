import json
import re

with open('/Users/chloe/.gemini/antigravity/scratch/econ_jobs_portal/master_jobs_data.json', 'r', encoding='utf-8') as f:
    jobs = json.load(f)

print(f"Loaded {len(jobs)} jobs.")

# 1. Official domain dictionary for all universities to avoid broken subdomains
ROOT_DOMAINS = {
    "北京大学": "https://www.pku.edu.cn/",
    "清华大学": "https://www.tsinghua.edu.cn/",
    "中国人民大学": "https://www.ruc.edu.cn/",
    "复旦大学": "https://www.fudan.edu.cn/",
    "上海交通大学": "https://www.sjtu.edu.cn/",
    "南开大学": "https://www.nankai.edu.cn/",
    "厦门大学": "https://www.xmu.edu.cn/",
    "中山大学": "https://www.sysu.edu.cn/",
    "武汉大学": "https://www.whu.edu.cn/",
    "华中科技大学": "https://www.hust.edu.cn/",
    "山东大学": "https://www.sdu.edu.cn/",
    "四川大学": "https://www.scu.edu.cn/",
    "吉林大学": "https://www.jlu.edu.cn/",
    "中南大学": "https://www.csu.edu.cn/",
    "湖南大学": "https://www.hnu.edu.cn/",
    "湘潭大学": "https://www.xtu.edu.cn/",
    "广西大学": "https://www.gxu.edu.cn/",
    "广西师范大学": "https://www.gxnu.edu.cn/",
    "桂林电子科技大学": "https://www.guet.edu.cn/",
    "桂林理工大学": "https://www.glut.edu.cn/",
    "南宁师范大学": "https://www.nnnu.edu.cn/",
    "广西财经学院": "https://www.gxufe.edu.cn/",
    "海南大学": "https://www.hainanu.edu.cn/",
    "海南师范大学": "https://www.hainnu.edu.cn/",
    "海南热带海洋学院": "https://www.hntou.edu.cn/",
    "三亚学院": "https://www.sanyau.edu.cn/",
    "云南大学": "https://www.ynu.edu.cn/",
    "云南师范大学": "https://www.ynnu.edu.cn/",
    "云南财经大学": "https://www.ynufe.edu.cn/",
    "昆明理工大学": "https://www.kust.edu.cn/",
    "云南民族大学": "https://www.ynni.edu.cn/",
    "曲靖师范学院": "https://www.qjnu.edu.cn/",
    "贵州大学": "https://www.gzu.edu.cn/",
    "贵州财经大学": "https://www.gufe.edu.cn/",
    "贵州师范大学": "https://www.gznu.edu.cn/",
    "遵义师范学院": "https://www.zync.edu.cn/",
    "兰州大学": "https://www.lzu.edu.cn/",
    "兰州财经大学": "https://www.lzufe.edu.cn/",
    "西北师范大学": "https://www.nwnu.edu.cn/",
    "天水师范学院": "https://www.tsnu.edu.cn/",
    "新疆大学": "https://www.xju.edu.cn/",
    "新疆财经大学": "https://www.xjufe.edu.cn/",
    "石河子大学": "https://www.shzu.edu.cn/",
    "塔里木大学": "https://www.taru.edu.cn/",
    "喀什大学": "https://www.ksu.edu.cn/",
    "宁夏大学": "https://www.nxu.edu.cn/",
    "北方民族大学": "https://www.nmu.edu.cn/",
    "青海大学": "https://www.qhu.edu.cn/",
    "青海民族大学": "https://www.qhmu.edu.cn/",
    "西藏大学": "https://www.utib.edu.cn/",
    "西藏民族大学": "https://www.xzmu.edu.cn/",
    "山西大学": "https://www.sxu.edu.cn/",
    "山西财经大学": "https://www.sxufe.edu.cn/",
    "太原师范学院": "https://www.tynu.edu.cn/",
    "山西大同大学": "https://www.sxdtdx.edu.cn/",
    "内蒙古大学": "https://www.imu.edu.cn/",
    "内蒙古财经大学": "https://www.imufe.edu.cn/",
    "内蒙古师范大学": "https://www.imnu.edu.cn/",
    "内蒙古农业大学": "https://www.imau.edu.cn/",
    "赤峰学院": "https://www.cfxy.cn/",
    "淮阴师范学院": "https://www.hytc.edu.cn/",
    "盐城师范学院": "https://www.yctu.edu.cn/",
    "扬州大学": "https://www.yzu.edu.cn/",
    "江苏大学": "https://www.ujs.edu.cn/",
    "南京审计大学": "https://www.nau.edu.cn/",
    "温州大学": "https://www.wzu.edu.cn/",
    "湖州师范学院": "https://www.zjhu.edu.cn/",
    "华侨大学": "https://www.hqu.edu.cn/",
    "福建师范大学": "https://www.fjnu.edu.cn/",
    "集美大学": "https://www.jmu.edu.cn/",
    "华南师范大学": "https://www.scnu.edu.cn/",
    "广东外语外贸大学": "https://www.gdufs.edu.cn/",
    "华南农业大学": "https://www.scau.edu.cn/",
    "广州大学": "https://www.gzhu.edu.cn/",
    "广东工业大学": "https://www.gdut.edu.cn/",
    "汕头大学": "https://www.stu.edu.cn/",
    "惠州学院": "https://www.hzu.edu.cn/",
    "肇庆学院": "https://www.zqu.edu.cn/",
    "韶关学院": "https://www.sgu.edu.cn/",
    "岭南师范学院": "https://www.lingnan.edu.cn/",
    "东北师范大学": "https://www.nenu.edu.cn/",
    "东北林业大学": "https://www.nefu.edu.cn/",
    "齐齐哈尔大学": "https://www.qqhru.edu.cn/",
    "北华大学": "https://www.beihua.edu.cn/",
    "河南师范大学": "https://www.htu.edu.cn/",
    "河南财经政法大学": "https://www.huel.edu.cn/",
    "河北师范大学": "https://www.hebtu.edu.cn/",
    "河北地质大学": "https://www.hgu.edu.cn/",
    "信阳师范大学": "https://www.xynu.edu.cn/",
    "西南大学": "https://www.swu.edu.cn/",
    "西北农林科技大学": "https://www.nwafu.edu.cn/"
}

# 2. Fix subdomains that fail public DNS or give 403
for j in jobs:
    uni = j.get('university', '').strip()
    if uni in ROOT_DOMAINS:
        root = ROOT_DOMAINS[uni]
        # Check links
        new_links = []
        for l in j.get('links', []):
            url = l.get('url', '')
            # If it's a JOE listing, keep it!
            if 'aeaweb.org' in url:
                new_links.append(l)
            # If it's an internal-only college subdomain, replace with root domain
            elif any(sub in url for sub in ['sxy.', 'jjxy.', 'em.', 'cem.', 'jgxy.', 'ste.', 'bs.', 'econ.', 'soec.', 'biz.', 'finance.', 'ef.', 'dhr.']):
                new_links.append({"label": "官网直达", "url": root})
            else:
                new_links.append(l)
        
        # Ensure at least one official root link if no joe
        if not new_links:
            new_links = [{"label": "官网直达", "url": root}]
            
        # Deduplicate links by URL
        seen_urls = set()
        dedup_links = []
        for l in new_links:
            if l['url'] not in seen_urls:
                seen_urls.add(l['url'])
                dedup_links.append(l)
        j['links'] = dedup_links
        j['url'] = dedup_links[0]['url']

# 3. Deduplicate Peking University & Renmin University
cleaned_jobs = []
pku_schools_seen = {}
ruc_schools_seen = {}

for j in jobs:
    uni = j.get('university', '').strip()
    school = j.get('school', '').strip()
    
    if uni == '北京大学':
        # Normalize school name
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
            # Merge links
            target = pku_schools_seen[norm_s]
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
            for l in j.get('links', []):
                if not any(x['url'] == l['url'] for x in target['links']):
                    target['links'].append(l)
            continue
        else:
            ruc_schools_seen[norm_s] = j
            cleaned_jobs.append(j)
    else:
        cleaned_jobs.append(j)

# Verify Shandong count
sd_count = sum(1 for j in cleaned_jobs if j.get('province') == '山东')
print(f"Cleaned total jobs: {len(cleaned_jobs)}, Shandong jobs: {sd_count}")

with open('/Users/chloe/.gemini/antigravity/scratch/econ_jobs_portal/master_jobs_data.json', 'w', encoding='utf-8') as f:
    json.dump(cleaned_jobs, f, ensure_ascii=False, indent=2)

print("Saved cleanly repaired master_jobs_data.json!")
