import json
import re

# Comprehensive province mapping
def get_province(uni, city, country):
    if country in ['加拿大', 'Canada']:
        if 'Toronto' in city or 'Ontario' in city or 'Ottawa' in city or 'Waterloo' in city or 'Western' in uni or "Queen's" in uni:
            return '加拿大 (安大略省)'
        if 'BC' in city or 'British Columbia' in city or 'Vancouver' in city or 'SFU' in uni:
            return '加拿大 (BC省)'
        if 'Montréal' in city or 'Quebec' in city or 'HEC' in uni or 'McGill' in uni:
            return '加拿大 (魁北克省)'
        if 'Alberta' in city or 'Calgary' in city:
            return '加拿大 (阿尔伯塔省)'
        return '加拿大'
    
    if country in ['澳大利亚', 'Australia']:
        if 'Sydney' in city or 'NSW' in city or 'New South Wales' in city:
            return '澳大利亚 (新南威尔士)'
        if 'Melbourne' in city or 'Victoria' in city or 'Monash' in uni or 'Deakin' in uni:
            return '澳大利亚 (维多利亚)'
        if 'Queensland' in city or 'Brisbane' in city:
            return '澳大利亚 (昆士兰)'
        if 'Canberra' in city or 'ACT' in city or 'ANU' in uni:
            return '澳大利亚 (首都领地)'
        if 'Western Australia' in city or 'Perth' in city:
            return '澳大利亚 (西澳)'
        if 'Adelaide' in city or 'South Australia' in city:
            return '澳大利亚 (南澳)'
        return '澳大利亚'
        
    if country in ['美国', 'USA']:
        return '美国'

    # China mapping by university or city
    u = uni
    c = city or ''
    
    if any(k in u for k in ['北京大学', '清华大学', '中国人民大学', '对外经济贸易大学', '首都经济贸易大学', '北京工商大学', '华北电力大学', '中国社会科学院']):
        return '北京'
    if any(k in u for k in ['复旦大学', '上海交通大学', '上海财经大学', '华东师范大学', '华东理工大学', '上海大学', '上海纽约大学']):
        return '上海'
    if any(k in u for k in ['南开大学', '天津财经大学']):
        return '天津'
    if '河北工业大学' in u:
        return '天津/河北'
    if any(k in u for k in ['重庆工商大学', '重庆大学', '西南大学']):
        return '重庆'
    if any(k in u for k in ['山东大学', '中国海洋大学', '青岛大学', '山东工商学院', '济南大学', '山东师范大学', '山东财经大学', '德州学院', '潍坊学院', '泰山学院', '山东航空学院', '菏泽学院', '枣庄学院', '济宁学院']):
        return '山东'
    if any(k in u for k in ['郑州大学', '河南大学', '河南财经政法大学', '河南财政金融学院', '南阳师范学院']):
        return '河南'
    if any(k in u for k in ['河北经贸大学', '河北金融学院']):
        return '河北'
    if any(k in u for k in ['安徽大学', '合肥工业大学', '安徽财经大学', '铜陵学院', '滁州学院', '中国科学技术大学']):
        return '安徽'
    if any(k in u for k in ['武汉大学', '华中科技大学', '中南财经政法大学', '中南民族大学', '湖北经济学院']):
        return '湖北'
    if any(k in u for k in ['湖南大学', '中南大学', '湖南工商大学', '湖南财政经济学院']):
        return '湖南'
    if any(k in u for k in ['中山大学', '华南理工大学', '暨南大学', '深圳大学', '南方科技大学', '香港中文大学（深圳）', '香港科技大学 (广州)', '广东财经大学', '广东金融学院', '北师香港浸会大学']):
        return '广东'
    if any(k in u for k in ['南京大学', '东南大学', '南京财经大学', '苏州大学', '常州大学', '西交利物浦大学', '昆山杜克大学']):
        return '江苏'
    if any(k in u for k in ['浙江大学', '浙江工商大学', '浙江财经大学', '杭州电子科技大学', '宁波大学', '嘉兴大学', '温州肯恩大学']):
        return '浙江'
    if any(k in u for k in ['厦门大学', '福州大学', '闽江学院', '福建商学院']):
        return '福建'
    if any(k in u for k in ['江西财经大学', '南昌大学', '九江学院']):
        return '江西'
    if any(k in u for k in ['东北财经大学', '大连理工大学', '辽宁大学']):
        return '辽宁'
    if any(k in u for k in ['吉林大学', '吉林财经大学']):
        return '吉林'
    if any(k in u for k in ['哈尔滨工业大学', '哈尔滨商业大学', '黑龙江大学']):
        return '黑龙江'
    if any(k in u for k in ['西南财经大学', '四川大学', '电子科技大学', '西华大学', '成都大学']):
        return '四川'
    if any(k in u for k in ['西安交通大学', '西北大学', '西安财经大学']):
        return '陕西'
    if any(k in u for k in ['兰州大学', '兰州财经大学']):
        return '甘肃'
    if any(k in u for k in ['云南大学', '云南财经大学']):
        return '云南'
    if any(k in u for k in ['贵州大学', '贵州财经大学']):
        return '贵州'
    if any(k in u for k in ['广西大学', '广西财经学院']):
        return '广西'
    if any(k in u for k in ['内蒙古大学', '内蒙古财经大学']):
        return '内蒙古'
    if any(k in u for k in ['新疆大学', '新疆财经大学']):
        return '新疆'
        
    return '其他'

# Additional new national official jobs
additional_national_jobs = [
    {
        "university": "哈尔滨商业大学",
        "school": "经济学院 / 金融学院",
        "position": "博士专任教师岗 (理论经济/应用经济/金融学)",
        "city": "哈尔滨",
        "country": "中国",
        "ddl": "招满即止 (滚动考核)",
        "apply_method": "哈商大招聘系统及邮箱: hr@hrbcu.edu.cn",
        "contact": "人事处 0451-84892020",
        "url": "https://www.gaoxiaojob.com/announcement/detail/379051.html",
        "verified": True
    },
    {
        "university": "湖北经济学院",
        "school": "金融学院 / 经济与贸易学院",
        "position": "专任教师岗 / 高层次人才引进 (数字金融/宏观经济)",
        "city": "武汉",
        "country": "中国",
        "ddl": "招满即止 (常年招聘)",
        "apply_method": "湖北经院招聘网: rsc.hbue.edu.cn",
        "contact": "人事处 027-81977201",
        "url": "https://www.gaoxiaojob.com/announcement/detail/376290.html",
        "verified": True
    },
    {
        "university": "湖南工商大学",
        "school": "经济与贸易学院 / 金融学院",
        "position": "教学科研专任教师 / 优秀青年博士 (理论经济/应用经济)",
        "city": "长沙",
        "country": "中国",
        "ddl": "招满即止 (滚动考核)",
        "apply_method": "学校人才招聘系统: hutb.edu.cn",
        "contact": "人事处 0731-88689294",
        "url": "https://www.hutb.edu.cn/xygg/zpxx/content_97753",
        "verified": True
    },
    {
        "university": "湖南财政经济学院",
        "school": "财政金融学院 / 经济学院",
        "position": "专任教师岗 / 高层次人才 (财政学/税收学/金融学)",
        "city": "长沙",
        "country": "中国",
        "ddl": "招满即止 (滚动考核)",
        "apply_method": "湖南财政经济学院公开招聘系统",
        "contact": "人事处 0731-88811080",
        "url": "https://www.gaoxiaojob.com/announcement/detail/429661.html",
        "verified": True
    },
    {
        "university": "吉林财经大学",
        "school": "经济学院 / 金融学院",
        "position": "公开招聘博士专任教师 (经济学/金融工程/统计学)",
        "city": "长春",
        "country": "中国",
        "ddl": "招满即止 (常年招聘)",
        "apply_method": "吉林财经大学人事处招聘系统: jlufe.edu.cn",
        "contact": "人事处 0431-84539133",
        "url": "https://www.gaoxiaojob.com/announcement/detail/400309.html",
        "verified": True
    },
    {
        "university": "广东金融学院",
        "school": "金融与投资学院 / 经济贸易学院",
        "position": "专任教师岗 / 学术骨干 / 青年博士 (应用经济/金融学)",
        "city": "广州",
        "country": "中国",
        "ddl": "招满即止 (常年引进)",
        "apply_method": "广东金融学院人才招聘网: gduf.edu.cn",
        "contact": "人事处 020-37216160",
        "url": "https://www.gaoxiaojob.com/announcement/detail/289405.html",
        "verified": True
    },
    {
        "university": "西安财经大学",
        "school": "经济学院 / 金融学院",
        "position": "教学科研岗 / 青年学者 / 学科带头人",
        "city": "西安",
        "country": "中国",
        "ddl": "招满即止 (常年引进)",
        "apply_method": "西安财经大学人才招聘系统: xaufe.edu.cn",
        "contact": "人事处 029-81556138",
        "url": "https://www.gaoxiaojob.com/announcement/detail/294364.html",
        "verified": True
    },
    {
        "university": "云南财经大学",
        "school": "金融学院 / 经济学院",
        "position": "编制内专任教师 / 博士后 (理论经济/应用经济/巨灾金融)",
        "city": "昆明",
        "country": "中国",
        "ddl": "招满即止 (常年招聘)",
        "apply_method": "云南财经大学招聘系统: ynfe.edu.cn",
        "contact": "人事处 0871-65112829",
        "url": "https://www.gaoxiaojob.com/announcement/job-list?id=379682",
        "verified": True
    },
    {
        "university": "广西财经学院",
        "school": "经济与贸易学院 / 金融与保险学院",
        "position": "公开招聘专任教职人员 (应用经济学/金融学)",
        "city": "南宁",
        "country": "中国",
        "ddl": "招满即止 (滚动考核)",
        "apply_method": "广西财经学院招聘网: gxufe.edu.cn",
        "contact": "人事处 0771-3835165",
        "url": "https://www.gaoxiaojob.com/announcement/detail/440251.html",
        "verified": True
    },
    {
        "university": "嘉兴大学",
        "school": "经济学院 / 商学院",
        "position": "应用经济学 / 工商管理学科专任教师 (经济学/区域国别)",
        "city": "嘉兴",
        "country": "中国",
        "ddl": "招满即止 (滚动考核)",
        "apply_method": "嘉兴大学人才招聘系统: zjxu.edu.cn",
        "contact": "经济学院 0573-83642168",
        "url": "https://www.gaoxiaojob.com/announcement/detail/389303.html",
        "verified": True
    },
    {
        "university": "常州大学",
        "school": "商学院",
        "position": "海内外杰出人才 / 学术领军 / 优秀青年博士 (经管类)",
        "city": "常州",
        "country": "中国",
        "ddl": "招满即止 (常年招聘)",
        "apply_method": "常州大学人事处人才招聘系统: cczu.edu.cn",
        "contact": "商学院 0519-86330310",
        "url": "https://www.gaoxiaojob.com/announcement/detail/417121.html",
        "verified": True
    },
    {
        "university": "九江学院",
        "school": "经济学院 / 商学院",
        "position": "高层次人才引进 / 全额事业编制教师 (经济/管理)",
        "city": "九江",
        "country": "中国",
        "ddl": "招满即止 (常年引进)",
        "apply_method": "九江学院人事处网站: jju.edu.cn",
        "contact": "人事处 0792-8311060",
        "url": "https://www.gaoxiaojob.com/announcement/detail/383009.html",
        "verified": True
    }
]

# Accurate authentic DDL rules for domestic jobs
AUTHENTIC_DDLS = {
    "山东工商学院": "招满即止 (最迟至 2026/12/31)",
    "济南大学": "招满即止 (最迟至 2026/12/31)",
    "山东师范大学": "招满即止 (最迟至 2026/12/31)",
    "德州学院": "招满即止 (常年引进)",
    "潍坊学院": "招满即止 (常年引进)",
    "泰山学院": "招满即止 (常年引进)",
    "山东航空学院 (原滨州学院)": "招满即止 (常年引进)",
    "菏泽学院": "2026/11/06 (已截止)",
    "枣庄学院": "招满即止 (最迟至 2026/12/31)",
    "济宁学院": "招满即止 (最迟至 2026/12/31)",
    "合肥工业大学": "2026/07/16 (已截止)",
    "铜陵学院": "招满即止 (首批至 2026/07/31)",
    "滁州学院": "招满即止 (常年引进)",
    "南开大学": "2026/03/09 (中级至2025/12/18)",
    "中南民族大学": "招满即止",
    "青岛大学": "招满即止 (滚动考核)",
    "郑州大学": "招满即止 (滚动考核)",
    "河南财政金融学院": "招满即止 (最迟至 2026/12/31)",
    "南阳师范学院": "招满即止 (常年引进)",
    "河北经贸大学": "招满即止 (首批至 2026/04/28)",
    "河北金融学院": "招满即止 (滚动考核)",
    "河北工业大学": "招满即止 (常年引进)",
    "安徽大学": "招满即止 (常年招聘)",
    "复旦大学": "2026/12/16 (金融) / 2026/11/15 (应用经济)",
    "清华大学": "2026/12/31 (常年滚动)",
    "北京大学": "2026/12/31 (常年滚动)",
    "中国人民大学": "2026/12/31 (滚动考核)",
    "厦门大学": "2026/12/31 (滚动招聘)",
    "华中科技大学": "2026/12/31 (常年招聘)",
    "对外经济贸易大学": "2026/12/31 (常年招聘)",
    "山东大学": "2026/12/31 (常年招聘)",
    "东北财经大学": "2026/12/31 (常年招聘)",
    "江西财经大学": "2026/12/31 (招满为止)",
    "首都经济贸易大学": "2026/11/30",
    "杭州电子科技大学": "招满即止 (常年引进)",
    "深圳大学": "招满即止 (定期审议)",
    "重庆工商大学": "招满即止 (常年引进)",
    "安徽财经大学": "招满即止 (常年引进)",
    "北京工商大学": "2026/12/31 (招满即止)"
}

# Update Shandong Technology and Business University URL to 2026
URL_UPDATES = {
    "山东工商学院": "https://www.gaoxiaojob.com/announcement/detail/399708.html"
}

with open('/Users/chloe/.gemini/antigravity/scratch/econ_jobs_portal/master_jobs_data.json', 'r', encoding='utf-8') as f:
    master_jobs = json.load(f)

# Add additional national jobs
for nj in additional_national_jobs:
    # check dup
    if not any(j['university'] == nj['university'] and j.get('school') == nj.get('school') for j in master_jobs):
        master_jobs.append(nj)

# Process all jobs
for j in master_jobs:
    uni = j.get('university', '').strip()
    
    # Update URL if in URL_UPDATES
    if uni in URL_UPDATES:
        j['url'] = URL_UPDATES[uni]
        
    # Update DDL if in AUTHENTIC_DDLS
    for k, real_ddl in AUTHENTIC_DDLS.items():
        if uni == k:
            j['ddl'] = real_ddl
            break
            
    # Assign Province
    country = j.get('country') or ('中国' if any(c in j.get('url', '') for c in ['.edu.cn', 'gaoxiaojob.com']) else '海外')
    j['country'] = country
    j['province'] = get_province(uni, j.get('city', ''), country)

print(f"Total jobs with authentic provinces & DDLs: {len(master_jobs)}")

with open('/Users/chloe/.gemini/antigravity/scratch/econ_jobs_portal/master_jobs_data.json', 'w', encoding='utf-8') as f:
    json.dump(master_jobs, f, ensure_ascii=False, indent=2)

print("Saved updated master_jobs_data.json!")
