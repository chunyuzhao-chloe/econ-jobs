#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Fetch Economics & Management academic positions from gaoxiaojob.com (高校人才网)
Tracks faculty and postdoctoral listings matching economics, finance, management, and statistics.
Strictly excludes medical, engineering, corporate, and non-academic clerical jobs.
"""

import os
import re
import json
import datetime
import urllib.request
import http.cookiejar

cookie_jar = http.cookiejar.CookieJar()
opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(cookie_jar))
urllib.request.install_opener(opener)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(BASE_DIR, "master_jobs_data.json")

# Core Economics & Management Discipline Columns on gaoxiaojob.com
COLUMNS = [
    (120, '理论经济学'),
    (121, '应用经济学'),
    (545, '金融学'),
    (533, '数字经济'),
    (150, '统计学'),
    (221, '管理科学与工程'),
    (222, '工商管理'),
    (223, '农林经济管理'),
    (224, '公共管理学'),
]

HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36',
    'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,*/*;q=0.8',
    'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8',
    'Sec-Ch-Ua': '"Chromium";v="124", "Google Chrome";v="124"',
    'Sec-Ch-Ua-Mobile': '?0',
    'Sec-Ch-Ua-Platform': '"macOS"',
    'Sec-Fetch-Dest': 'document',
    'Sec-Fetch-Mode': 'navigate',
    'Sec-Fetch-Site': 'same-origin',
    'Referer': 'https://www.gaoxiaojob.com/',
    'Upgrade-Insecure-Requests': '1'
}

NON_ACADEMIC_KEYWORDS = [
    # 增加非高校/非教职过滤
    '良渚', '国有企业', '国企', '有限公司', '安全生产科学', '事业单位集中', '事业单位联考', 
    '县事业单位', '区县事业', '品牌传播', '宣传专员', '设备管理处', '质量工程',
    '论坛', '青年学者论坛', '研讨会', '学术研讨', '交流会',

    '辅导员', '校医', '护士', '幼师', '幼儿', '宿管', '保安', '后勤', 
    '司机', '飞盘', '体育部', '体育教师', '行政管理人员', '教辅人员',
    '科研财务助理', '财务助理', '主办会计', '主管会计', '科员', '药师',
    '急诊', '临床', '医学部', '医学院', '医院', '口腔', '护理', '芯片',
    '集成电路', '仪器', '化学', '生物工程', '建设工程', '土木', '机械',
    '汽车', '物业', '集团有限公司', '有限责任公司', '置业有限公司',
    # 专科高职及无经济学高校黑名单
    '武汉商贸职业学院', '苏州高博职业学院',
    '大湾区大学', '香港城市大学(东莞)', '香港城市大学（东莞）'
]

ECON_CORE_KEYWORDS = [
    '经济', '金融', '管理', '商学', '经管', '财会', '会计', '统计', 
    '商务', '贸易', '公共政策', '公共管理', '理论经济', '应用经济', 
    '数量经济', '产业经济', '国际贸易', '财政', '数字经济'
]

def clean_org_names(raw_title):
    # Strip leading year / recruitment slogans
    t = re.sub(r'^[0-9]{4}年?', '', raw_title).strip()
    t = re.sub(r'^[^\w\u4e00-\u9fa5]*[实名事业在编]*编制[！!]?', '', t).strip()
    t = re.sub(r'^[^\w\u4e00-\u9fa5]*[高年薪可达0-9万以上]+[，！!]?', '', t).strip()
    
    school = ''
    college = ''
    
    # Specific known institutions
    if '中国人民银行' in t:
        school = '中国人民银行直属事业单位'
        college = '金融与经济研究部门'
    elif '香港城市大学' in t:
        school = '香港城市大学(东莞)' if '东莞' in t else '香港城市大学'
        college = '商学院 / 经济与金融系'
    elif '澳门科技大学' in t:
        school = '澳门科技大学'
        college = '商学院'
    elif '北京理工大学' in t:
        school = '北京理工大学(珠海)' if '珠海' in t else '北京理工大学'
        college = '商学院 / 经济与管理学院'
    elif '南京大学' in t:
        school = '南京大学'
        college = '数字经济与管理学院' if '数字经济' in t else '商学院'
    elif '中国矿业大学' in t:
        school = '中国矿业大学'
        college = '经济管理学院 / 博士后流动站'
    elif '天津财经大学' in t:
        school = '天津财经大学'
        college = '珠江学院' if '珠江学院' in t else '经济学院/商学院'
    elif '福建商学院' in t:
        school = '福建商学院'
        college = '经济与金融相关院系'
    elif '山西工商学院' in t:
        school = '山西工商学院'
        college = '商学院 / 经管学院'
    elif '浙江红船干部学院' in t or '嘉兴市委党校' in t:
        school = '浙江红船干部学院 / 中共嘉兴市委党校'
        college = '经济学教研部'
    elif '东北林业大学' in t:
        school = '东北林业大学'
        college = '经济管理学院'
    elif '海南比勒费尔德' in t:
        school = '海南比勒费尔德应用科学大学'
        college = '经济与管理学院'
    elif '福州外语外贸学院' in t:
        school = '福州外语外贸学院'
        college = '经管学院 / 国际商学院'
    elif '大连外国语大学' in t:
        school = '大连外国语大学'
        college = '国际商学院 / 经济学教学部'
    elif '广西民族师范学院' in t:
        school = '广西民族师范学院'
        college = '经济与管理学院'
    elif '兵团党委党校' in t:
        school = '新疆生产建设兵团党委党校'
        college = '经济学教研部'
    elif '大湾区大学' in t:
        school = '大湾区大学'
        college = '先进工程与管理学院'
    else:
        # Generic match
        sch_match = re.search(r'([\u4e00-\u9fa5]{2,14}(?:大学|学院|研究院|党校|科研院|社会科学院|干部学院))', t)
        if sch_match:
            full_org = sch_match.group(1)
            if '大学' in full_org and (full_org.endswith('学院') or full_org.endswith('研究院')):
                parts = full_org.split('大学', 1)
                school = parts[0] + '大学'
                college = parts[1]
            else:
                school = full_org
                
        if not college:
            col_match = re.search(r'([\u4e00-\u9fa5]{2,10}(?:学院|系|研究所|中心|实验室))', t.replace(school, ''))
            if col_match:
                college = col_match.group(1)
            else:
                college = '经济与管理相关院系'
                
    return school or t[:8], college, t

def parse_detail_page(aid, url, title_fallback=''):
    try:
        req = urllib.request.Request(url, headers=HEADERS)
        html = urllib.request.urlopen(req, timeout=12).read().decode('utf-8', errors='ignore')
    except Exception as e:
        print(f"Error loading {url}: {e}")
        return None

    # Title
    t_match = re.search(r'<title>(.*?)</title>', html)
    raw_title = t_match.group(1).split('-')[0].strip() if t_match else title_fallback

    # Filter out non-academic
    if any(nak in raw_title for nak in NON_ACADEMIC_KEYWORDS):
        return None

    # Disciplines
    major_match = re.search(r'id=\"major-content\">(.*?)</div>', html, re.DOTALL)
    disciplines = []
    if major_match:
        disciplines = re.findall(r'<a[^>]*>(.*?)</a>', major_match.group(1))

    # Disciplines or title MUST have economic/management keywords
    combined_check_text = raw_title + ' ' + ' '.join(disciplines)
    if not any(ek in combined_check_text for ek in ECON_CORE_KEYWORDS):
        return None

    # DDL
    ddl_match = re.search(r'截止日期：([0-9]{4}[-/][0-9]{1,2}[-/][0-9]{1,2})', html)
    if ddl_match:
        ddl = ddl_match.group(1).replace('-', '/')
    else:
        text = re.sub(r'<[^>]+>', ' ', html)
        ddl_text = re.findall(r'(?:截止|报名时间|申报时间|申请时间)[^。\n]*?([0-9]{4}年[0-9]{1,2}月[0-9]{1,2}日|[0-9]{4}[-/][0-9]{1,2}[-/][0-9]{1,2})', text)
        if ddl_text:
            ddl = ddl_text[0].replace('年', '/').replace('月', '/').replace('日', '').replace('-', '/')
        else:
            ddl = '详见正文'

    # Province & City
    prov_match = re.search(r'所属省份：.*?<div class=\"value\"><a[^>]*>(.*?)</a>', html, re.DOTALL)
    province = prov_match.group(1).strip() if prov_match else ''

    city_match = re.search(r'工作地点：.*?<div class=\"value\"><a[^>]*>(.*?)</a>', html, re.DOTALL)
    city = city_match.group(1).strip() if city_match else ''
    
    # Fallback province/city
    if not city:
        city_m = re.search(r'工作地点：([^\s|<]+)', html)
        if city_m:
            city = city_m.group(1).strip()

    school, college, clean_title = clean_org_names(raw_title)

    # Filter out companies or non-academic institutions
    if any(w in school for w in ['公司', '集团', '仪器', '医院', '门诊', '学会秘书处', '人力资源和社会保障局']):
        return None

    # Postdoc vs Faculty
    is_postdoc = '博士后' in clean_title
    is_faculty = any(x in clean_title for x in ['教师', '教授', '教学科研', '准聘', '长聘', '优秀博士', '高层次人才', '学科人才', '讲师', '教研职位'])
    
    if is_postdoc and is_faculty:
        category_prefix = '[教职/博后] '
    elif is_postdoc:
        category_prefix = '[博后] '
    else:
        category_prefix = '[教职] '

    # Simplify position text
    pos_text = clean_title
    for rem in [school, college, '2026年', '2027年', '2026/2027年', '公开招聘', '诚聘', '招聘公告', '招聘启事', '招聘方案', '招聘简章', '度工作人员公告', '工作人员公告']:
        pos_text = pos_text.replace(rem, '')
    pos_text = re.sub(r'^[（(][^）)]*[）)]', '', pos_text)
    pos_text = pos_text.strip(' -（）()、|')
    if not pos_text or len(pos_text) < 2:
        pos_text = '经济与管理教研人员'
        
    formatted_position = f"{category_prefix}{pos_text}"

    notes = f"高校人才网: {', '.join(disciplines[:4])}" if disciplines else "高校人才网: 经济学/管理学相关"

    return {
        'id': f'gxrc_{aid}',
        'university': school,
        'school': college,
        'position': formatted_position,
        'city': city or '详见公告',
        'province': province or '全国',
        'country': '中国',
        'ddl': ddl,
        'default_status': 'unapplied',
        'comment': notes,
        'announcement_links': [
            {'label': '高校人才网', 'url': url}
        ],
        'url': url,
        'college_url': '',
        'verified': True,
        'is_new': True,
        'updated_at': datetime.date.today().strftime('%Y-%m-%d')
    }

def fetch_and_integrate():
    print("--> [高校人才网] 初始化网络会话 (获取安全 Cookie)...")
    try:
        req0 = urllib.request.Request('https://www.gaoxiaojob.com/', headers=HEADERS)
        opener.open(req0, timeout=10)
    except Exception as e:
        pass
    print("--> [高校人才网] 开始扫描经济学与管理学专区招聘公告...")
    
    announcements = {}
    for cid, cname in COLUMNS:
        url = f'https://www.gaoxiaojob.com/column/{cid}.html'
        try:
            req = urllib.request.Request(url, headers=HEADERS)
            html = urllib.request.urlopen(req, timeout=10).read().decode('utf-8', errors='ignore')
            matches = re.findall(r'<a\s+[^>]*href=[\"\'](/announcement/detail/(\d+)\.html)[\"\'][^>]*>(.*?)</a>', html)
            for link, aid, text in matches:
                clean = re.sub(r'<[^>]+>', '', text).strip()
                if clean and len(clean) > 4:
                    if aid not in announcements:
                        announcements[aid] = {'url': 'https://www.gaoxiaojob.com' + link, 'title': clean, 'source': cname}
        except Exception as e:
            print(f"扫描专区 {cname} 失败: {e}")

    print(f"--> [高校人才网] 共采集到 {len(announcements)} 条经管专栏公告，开始严格过滤与解析...")

    with open(DATA_FILE, 'r', encoding='utf-8') as f:
        existing_jobs = json.load(f)

    # First clean out any invalid non-econ items that might have entered previously
    clean_jobs = []
    for j in existing_jobs:
        u = j.get('university', '')
        s = j.get('school', '')
        p = j.get('position', '')
        # Remove non-econ items if any
        if any(w in u for w in ['蜀道资本', '吉利人才', '仪器', '急诊', '调剂药师', '创芯学院', '绵阳市', '阿坝州', '终身教育']):
            continue
        if any(w in s for w in ['医学院', '瑞金医院', '集成电路', '建设工程', '生物医学', '生命科学']):
            continue
        clean_jobs.append(j)

    existing_jobs = clean_jobs

    existing_urls = set()
    for j in existing_jobs:
        if j.get('url'):
            existing_urls.add(j['url'])
        for a in j.get('announcement_links', []):
            if a.get('url'):
                existing_urls.add(a['url'])

    new_jobs_added = 0
    updated_jobs = 0

    for aid, item in announcements.items():
        parsed = parse_detail_page(aid, item['url'], item['title'])
        if not parsed:
            continue

        # Check if same university & school exists in database
        matched = False
        for ex in existing_jobs:
            if ex.get('university') == parsed['university'] and (ex.get('school') == parsed['school'] or '商' in ex.get('school', '') or '经' in ex.get('school', '')):
                # Merge announcement link
                ex_urls = {l['url'] for l in ex.get('announcement_links', [])}
                if item['url'] not in ex_urls:
                    ex.setdefault('announcement_links', []).append({'label': '高校人才网', 'url': item['url']})
                    updated_jobs += 1
                matched = True
                break

        if not matched and item['url'] not in existing_urls:
            existing_jobs.append(parsed)
            existing_urls.add(item['url'])
            new_jobs_added += 1
            print(f"  + 新增经管岗位: [{parsed['university']}] {parsed['school']} - {parsed['position']}")

    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump(existing_jobs, f, ensure_ascii=False, indent=2)

    print(f"--> [高校人才网] 完成: 新增 {new_jobs_added} 条经管岗位，更新合并 {updated_jobs} 条高校直链。当前全库总岗位数: {len(existing_jobs)}")

if __name__ == "__main__":
    fetch_and_integrate()
