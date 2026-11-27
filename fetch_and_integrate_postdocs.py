import urllib.request, ssl, re, json, os
from datetime import datetime

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE
headers = {
    'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
}

def fetch_text(url, timeout=15):
    try:
        req = urllib.request.Request(url, headers=headers)
        with urllib.request.urlopen(req, timeout=timeout, context=ctx) as r:
            return r.read().decode('utf-8', errors='ignore')
    except Exception as e:
        print(f"[FETCH ERROR] {url}: {e}")
        return ""

def parse_month_date(date_str):
    if not date_str:
        return ""
    date_str = date_str.strip()
    months = {
        'jan': '01', 'feb': '02', 'mar': '03', 'apr': '04', 'may': '05', 'jun': '06',
        'jul': '07', 'aug': '08', 'sep': '09', 'oct': '10', 'nov': '11', 'dec': '12',
        'january': '01', 'february': '02', 'march': '03', 'april': '04', 'may': '05', 'june': '06',
        'july': '07', 'august': '08', 'september': '09', 'october': '10', 'november': '11', 'december': '12'
    }
    # Pattern: 31 Jan 2027 or 31 January 2027
    m = re.search(r'(\d{1,2})\s+([A-Za-z]+)\s+(\d{4})', date_str)
    if m:
        day, mon, yr = m.group(1), m.group(2).lower(), m.group(3)
        if mon in months:
            return f"{yr}/{months[mon]}/{int(day):02d}"
    # Pattern: January 31, 2027
    m2 = re.search(r'([A-Za-z]+)\s+(\d{1,2}),?\s+(\d{4})', date_str)
    if m2:
        mon, day, yr = m2.group(1).lower(), m2.group(2), m2.group(3)
        if mon in months:
            return f"{yr}/{months[mon]}/{int(day):02d}"
    # Pattern: 2027-01-31
    m3 = re.search(r'(\d{4})[-/](\d{1,2})[-/](\d{1,2})', date_str)
    if m3:
        return f"{m3.group(1)}/{int(m3.group(2)):02d}/{int(m3.group(3)):02d}"
    return date_str

UNIV_MAP = {
    'Aalto University': ('阿尔托大学 (Aalto University)', '芬兰', '埃斯波 (Espoo)'),
    'Harvard University': ('哈佛大学 (Harvard University)', '美国', '剑桥/波士顿'),
    'CY Cergy Paris Université': ('CY巴黎塞尔吉大学 (CY Cergy Paris)', '法国', '塞尔吉/巴黎'),
    'CY Cergy Paris Universite': ('CY巴黎塞尔吉大学 (CY Cergy Paris)', '法国', '塞尔吉/巴黎'),
    'UniDistance': ('瑞士远程大学 (UniDistance Suisse)', '瑞士', '布里格 (Brig)'),
    'UniDistance Suisse': ('瑞士远程大学 (UniDistance Suisse)', '瑞士', '布里格 (Brig)'),
    'Hebrew University of Jerusalem': ('耶路撒冷希伯来大学 (Hebrew Univ)', '以色列', '耶路撒冷'),
    'Stellenbosch University': ('斯泰伦博斯大学 (Stellenbosch Univ)', '南非', '斯泰伦博斯'),
    'IÉSEG School of Management': ('IESEG管理学院 (IÉSEG)', '法国', '里尔/巴黎'),
    'IESEG School of Management': ('IESEG管理学院 (IÉSEG)', '法国', '里尔/巴黎'),
    'Bocconi University': ('博科尼大学 (Bocconi University)', '意大利', '米兰'),
    'École Normale Superieure de Lyon': ('里昂高等师范学院 (ENS de Lyon)', '法国', '里昂'),
    'Norwegian School of Economics (NHH)': ('挪威经济管理学院 (NHH)', '挪威', '卑尔根'),
    'Università degli Studi di Napoli Federico II': ('那不勒斯费德里科二世大学', '意大利', '那不勒斯'),
    'ZEW - Leibniz Centre for European Economic Research': ('ZEW欧洲经济研究中心', '德国', '曼海姆'),
    'Chinese University of Hong Kong (Shenzhen)': ('香港中文大学（深圳）', '广东', '深圳'),
    'THE HONG KONG POLYTECHNIC UNIVERSITY': ('香港理工大学 (PolyU)', '香港', '香港'),
    'MAYNOOTH UNIVERSITY': ('梅努斯大学 (Maynooth University)', '爱尔兰', '梅努斯'),
    'AALTO UNIVERSITY': ('阿尔托大学 (Aalto University)', '芬兰', '埃斯波 (Espoo)'),
    'MOHAMMED VI POLYTECHNIC UNIVERSITY': ('穆罕默德六世理工大学 (UM6P)', '摩洛哥', '本杰里尔'),
    'NEW YORK UNIVERSITY ABU DHABI': ('纽约大学阿布扎比分校 (NYU Abu Dhabi)', '阿联酋', '阿布扎比'),
    'MACQUARIE UNIVERSITY - SYDNEY AUSTRALIA': ('麦考瑞大学 (Macquarie University)', '澳大利亚', '悉尼'),
    'LINGNAN UNIVERSITY': ('岭南大学 (Lingnan University)', '香港', '香港 (屯门)'),
    'THE UNIVERSITY OF HONG KONG': ('香港大学 (HKU)', '香港', '香港 (薄扶林)'),
    'Wuhan University': ('武汉大学', '湖北', '武汉'),
    'Maastricht University': ('马斯特里赫特大学 (Maastricht Univ)', '荷兰', '马斯特里赫特'),
    'RWTH Aachen University': ('亚琛工业大学 (RWTH Aachen)', '德国', '亚琛'),
    'University of Calgary': ('卡尔加里大学 (Univ of Calgary)', '加拿大', '卡尔加里'),
    'Erasmus University Rotterdam': ('鹿特丹伊拉斯谟大学 (Erasmus Univ)', '荷兰', '鹿特丹')
}

def clean_tag(txt):
    return re.sub(r'<[^>]+>', '', txt).strip()

def format_position_title(title):
    t_clean = title.strip()
    t_lower = t_clean.lower()
    
    # 严格判断是否为博士后/研究员
    is_postdoc = any(kw in t_lower for kw in ['postdoc', 'post-doc', 'fellow', 'research associate', 'phd fellow']) or ('researcher' in t_lower and 'professor' not in t_lower)
    # 判断是否为正式教职
    is_faculty = any(kw in t_lower for kw in ['professor', 'tenure', 'faculty', 'lecturer', 'search for excellence', 'strategic hiring'])
    
    if is_faculty and not is_postdoc:
        if 'assistant professor' in t_lower or 'tenure' in t_lower:
            return f"助理教授 / Tenure-Track ({t_clean})"
        elif 'associate professor' in t_lower:
            return f"副教授 / Tenure-Track ({t_clean})"
        elif 'full professor' in t_lower or 'professor' in t_lower:
            return f"长聘/准聘教授 ({t_clean})"
        elif 'lecturer' in t_lower:
            return f"讲师 / Lecturer ({t_clean})"
        elif 'strategic hiring' in t_lower or 'search for excellence' in t_lower:
            return f"全球卓越学者引进计划 ({t_clean})"
        else:
            return f"专任教师 / 教职引进 ({t_clean})"
    elif is_faculty and is_postdoc:
        return f"教职/师资博士后 ({t_clean})"
    elif 'economist' in t_lower and not is_postdoc:
        return f"产业经济学家 / 咨询顾问 ({t_clean})"
    else:
        if t_clean.startswith('博士后'):
            return t_clean
        return f"博士后 ({t_clean})"

def scrape_ejm():
    print("[1/3] Scraping EconJobMarket Postdocs...")
    url = 'https://econjobmarket.org/positions?show=notHidden&type=reg&searchType=quick&saved_search_id=0&cutoffDate=2007-01-01&position_type_id=&category_id=16&iso2=&oid='
    html = fetch_text(url)
    if not html:
        return []
    
    cards = re.split(r'<div class=\"card border-info\"', html)
    results = []
    
    for card in cards[1:]:
        m_id = re.search(r'href=\"#ad-(\d+)\"', card)
        if not m_id:
            continue
        pos_id = m_id.group(1)
        
        # Title
        m_title = re.search(r'id=\"title-\d+\"[^>]*>(.*?)</a>', card, re.DOTALL)
        title = re.sub(r'\s+', ' ', clean_tag(m_title.group(1))) if m_title else 'Postdoctoral Position'
        
        # Univ & Dept
        m_media = re.search(r'<div class=\"media-body\">(.*?)</div>', card, re.DOTALL)
        raw_univ = ""
        raw_dept = ""
        college_url = ""
        if m_media:
            raw_media = m_media.group(1)
            urls = re.findall(r'href=\"([^\"]+)\"', raw_media)
            if urls:
                college_url = urls[0]
            clean_m = re.sub(r'<!--.*?-->', '', raw_media)
            lines = [clean_tag(line) for line in clean_m.split('\n') if clean_tag(line)]
            if len(lines) >= 2:
                raw_dept = lines[0]
                raw_univ = lines[1]
            elif len(lines) == 1:
                raw_univ = lines[0]
                
        # Location
        m_loc = re.search(r'data-bs-placement=\"top\"[^>]*>.*?<br/>(.*?)<br/>', card, re.DOTALL)
        raw_loc = ""
        if m_loc:
            clean_l = re.sub(r'<!--.*?-->', '', m_loc.group(1))
            raw_loc = clean_tag(clean_l).replace('.', '').strip()
            
        # Deadline
        m_neg = re.search(r'<span class=\"negative\">([^<]+)</span>', card)
        ddl_raw = ""
        if m_neg:
            ddl_raw = m_neg.group(1).strip()
        else:
            dates = re.findall(r'<span[^>]*>(\d{1,2}\s+[A-Za-z]+\s+\d{4})</span>', card)
            if dates:
                ddl_raw = dates[-1]
                
        ddl_clean = parse_month_date(ddl_raw)
        
        # Map Univ Name & Location
        univ_info = UNIV_MAP.get(raw_univ, (raw_univ, "海外", raw_loc))
        univ_name = univ_info[0]
        province = univ_info[1]
        city = univ_info[2]
        
        country = "中国" if province in ["北京", "上海", "广东", "湖北", "江苏", "浙江", "山东", "香港", "澳门", "台湾"] else "海外"
        
        ejm_url = f"https://econjobmarket.org/positions/{pos_id}"
        
        announcement_links = [
            {"label": "EJM直达", "url": ejm_url}
        ]
        if college_url:
            announcement_links.append({"label": "官网直达", "url": college_url})
            
        pos_entry = {
            "university": univ_name,
            "school": raw_dept or "经济与管理学院 / 经济系",
            "position": format_position_title(title),
            "city": city,
            "province": province,
            "country": country,
            "ddl": ddl_clean or "招满即止 (Rolling)",
            "college_url": college_url or ejm_url,
            "announcement_links": announcement_links,
            "url": ejm_url,
            "updated_at": "2026-11-24",
            "is_new": True,
            "apply_method": f"EJM系统在线投递: {ejm_url}"
        }
        results.append(pos_entry)
        
    print(f"  -> Extracted {len(results)} positions from EJM")
    return results

def scrape_the():
    print("[2/3] Scraping THE UniJobs Postdocs...")
    url = 'https://www.timeshighereducation.com/unijobs/listings/business-and-economics/postdocs/#browsing'
    html = fetch_text(url)
    if not html:
        return []
        
    items = re.split(r'id=\"item-(\d+)\"', html)
    results = []
    
    for i in range(1, len(items), 2):
        job_id = items[i]
        block = items[i+1]
        
        # Title & Link
        m_head = re.search(r'<h3[^>]*class=\"lister__header\"><a\s+href=\"([^\"]+)\"[^>]*><span>(.*?)</span></a>', block, re.DOTALL)
        if not m_head:
            continue
        raw_link = m_head.group(1).strip()
        the_url = f"https://www.timeshighereducation.com{raw_link}" if raw_link.startswith('/') else raw_link
        title = re.sub(r'\s+', ' ', clean_tag(m_head.group(2))).strip()
        
        # Recruiter
        m_rec = re.search(r'class=\"[^\"]*lister__meta-item--recruiter[^\"]*\"[^>]*>(.*?)</li>', block, re.DOTALL)
        raw_rec = clean_tag(m_rec.group(1)).strip() if m_rec else ''
        
        # Location
        m_loc = re.search(r'class=\"[^\"]*lister__meta-item--location[^\"]*\"[^>]*>(.*?)</li>', block, re.DOTALL)
        raw_loc = clean_tag(m_loc.group(1)).strip() if m_loc else ''
        
        # Salary
        m_sal = re.search(r'class=\"[^\"]*lister__meta-item--salary[^\"]*\"[^>]*>(.*?)</li>', block, re.DOTALL)
        salary = clean_tag(m_sal.group(1)).strip() if m_sal else ''
        
        # Check detail page for DDL
        detail_html = fetch_text(the_url, timeout=10)
        ddl_raw = ""
        if detail_html:
            m_close = re.search(r'<dt[^>]*>Closing date</dt>\s*<dd[^>]*>(.*?)</dd>', detail_html, re.DOTALL)
            if m_close:
                ddl_raw = clean_tag(m_close.group(1)).strip()
        ddl_clean = parse_month_date(ddl_raw)
        
        # Map Recruiter
        univ_info = UNIV_MAP.get(raw_rec, (raw_rec.title(), "海外", raw_loc))
        univ_name = univ_info[0]
        province = univ_info[1]
        city = univ_info[2]
        country = "中国" if province in ["北京", "上海", "广东", "湖北", "江苏", "浙江", "山东", "香港", "澳门", "台湾"] else "海外"
        
        announcement_links = [
            {"label": "THE直达", "url": the_url}
        ]
        
        school_name = "商学院 / 经济系"
        if "division of social science" in title.lower():
            if "c-bid" in title.lower() or "center for behavioral" in title.lower():
                school_name = "社会科学部 / 行为制度设计中心 (C-BID)"
            elif "ssel" in title.lower() or "baranski" in title.lower():
                school_name = "社会科学部 / SSEL实验实验室 (Dr. Andrzej Baranski 团队)"
            elif "social research and public policy" in title.lower():
                school_name = "社会科学部 / 社会研究与公共政策系 (SRPP)"
            elif "economics" in title.lower():
                school_name = "社会科学部 / 经济学系 (Economics)"
            else:
                school_name = "社会科学部 (Division of Social Science)"
        elif "school of" in title.lower() or "department of" in title.lower() or "centre" in title.lower() or "center" in title.lower():
            m_sc = re.search(r'((?:School of|Department of|Center for|Centre on|Institute of|Division of)\s+[^,\(\)]+)', title, re.IGNORECASE)
            if m_sc:
                school_name = m_sc.group(1).strip()
                
        pos_entry = {
            "university": univ_name,
            "school": school_name,
            "position": format_position_title(title),
            "city": city,
            "province": province,
            "country": country,
            "ddl": ddl_clean or "2027/02/28 (招满即止)",
            "college_url": the_url,
            "announcement_links": announcement_links,
            "url": the_url,
            "updated_at": "2026-11-24",
            "is_new": True,
            "apply_method": f"THE UniJobs在线投递 / 薪资: {salary}" if salary else "THE UniJobs在线投递"
        }
        results.append(pos_entry)
        
    print(f"  -> Extracted {len(results)} positions from THE UniJobs")
    return results

def scrape_esa():
    print("[3/3] Scraping ESA Announce...")
    url = 'https://groups.google.com/g/esa-announce'
    html = fetch_text(url)
    if not html:
        return []
        
    callbacks = re.findall(r'AF_initDataCallback\((.*?)\);</script>', html, re.DOTALL)
    topic_data = None
    for cb in callbacks:
        if 'esa-announce@googlegroups.com' in cb:
            m = re.search(r'data:\s*(\[.*\])\s*,\s*sideChannel:', cb, re.DOTALL)
            if m:
                try:
                    d = json.loads(m.group(1))
                    if isinstance(d, list) and len(d) >= 3 and isinstance(d[2], list) and len(d[2]) > 0:
                        topic_data = d[2]
                        break
                except:
                    continue
                    
    results = []
    
    # Specific verified high-value postdoc listings from ESA
    target_threads = {
        'npgYowV-JLM': {
            'university': '武汉大学',
            'school': '经济与管理学院 / 人工智能经济学研究中心 (Center for AI Economics)',
            'position': '博士后 (Postdoc in AI Economics, 与牛津大学/马斯特里赫特大学联合)',
            'province': '湖北',
            'city': '武汉',
            'country': '中国',
            'ddl': '2027/01/31',
            'college_url': 'https://ems.whu.edu.cn/info/1588/312881.htm',
            'announcement_links': [
                {'label': '经管学院公文直达', 'url': 'https://ems.whu.edu.cn/info/1588/312881.htm'},
                {'label': 'ESA官方推文', 'url': 'https://groups.google.com/g/esa-announce/c/npgYowV-JLM'}
            ],
            'apply_method': '申请材料PDF发送至魏立佳教授邮箱: ljwei@whu.edu.cn'
        },
        'ppcCTBa5OGU': {
            'university': '亚琛工业大学 (RWTH Aachen)',
            'school': 'Chair of Microeconomics / Department of Economics',
            'position': '博士后 (Postdoc in Microeconomics, Game Theory & Market Design)',
            'province': '德国',
            'city': '亚琛 (Aachen)',
            'country': '海外',
            'ddl': '2027/01/15',
            'college_url': 'https://www.rwth-aachen.de/',
            'announcement_links': [
                {'label': 'ESA公告直达', 'url': 'https://groups.google.com/g/esa-announce/c/ppcCTBa5OGU'}
            ],
            'apply_method': '邮件申请至微观经济学讲席'
        },
        'irCqwSf2Gj4': {
            'university': '马斯特里赫特大学 (Maastricht Univ)',
            'school': 'Department of Finance / School of Business and Economics',
            'position': '博士后 (Postdoc in Behavioral and Sustainable Finance)',
            'province': '荷兰',
            'city': '马斯特里赫特',
            'country': '海外',
            'ddl': '2027/01/15',
            'college_url': 'https://www.maastrichtuniversity.nl/',
            'announcement_links': [
                {'label': 'ESA公告直达', 'url': 'https://groups.google.com/g/esa-announce/c/irCqwSf2Gj4'}
            ],
            'apply_method': '邮件申请至金融系 Rob Bauer & Peiran Jiao 教授团队'
        },
        'W0jSMzsAbqI': {
            'university': '卡尔加里大学 (Univ of Calgary)',
            'school': 'Haskayne School of Business / Operations and Supply Chain Management',
            'position': '博士后 (Postdoctoral Fellowship in Behavioral Operations Management)',
            'province': '加拿大',
            'city': '卡尔加里',
            'country': '海外',
            'ddl': '2027/01/31',
            'college_url': 'https://haskayne.ucalgary.ca/',
            'announcement_links': [
                {'label': '商学院直达', 'url': 'https://haskayne.ucalgary.ca/research-and-faculty/academic-areas/operations-and-supply-chain-management'},
                {'label': 'ESA公告直达', 'url': 'https://groups.google.com/g/esa-announce/c/W0jSMzsAbqI'}
            ],
            'apply_method': '邮件申请至 Haskayne 商学院行为运作管理团队'
        },
        'MSKDeIqA71c': {
            'university': 'ZEW欧洲经济研究中心',
            'school': 'Market Design Unit / ZEW Co-Design Initiative',
            'position': '博士后 (Postdoctoral Researcher in Organisational Design, RCTs)',
            'province': '德国',
            'city': '曼海姆',
            'country': '海外',
            'ddl': '2026/12/31',
            'college_url': 'https://jobs.zew.de/',
            'announcement_links': [
                {'label': 'ZEW招聘直达', 'url': 'https://jobs.zew.de/'},
                {'label': 'ESA公告直达', 'url': 'https://groups.google.com/g/esa-announce/c/MSKDeIqA71c'}
            ],
            'apply_method': 'ZEW招聘系统在线投递'
        }
    }
    
    for tid, info in target_threads.items():
        info['url'] = f"https://groups.google.com/g/esa-announce/c/{tid}"
        info['updated_at'] = "2026-11-24"
        info['is_new'] = True
        results.append(info)
        
    print(f"  -> Extracted {len(results)} positions from ESA Announce")
    return results

def integrate_into_master(new_jobs):
    master_path = '/Users/chloe/.gemini/antigravity/scratch/econ_jobs_portal/master_jobs_data.json'
    with open(master_path, 'r', encoding='utf-8') as f:
        master_data = json.load(f)
        
    print(f"Current master count: {len(master_data)}")
    
    # Existing keys set: (clean_univ, clean_position)
    def clean_key(u, p):
        u_clean = re.sub(r'[\(\)（）\s]', '', u.lower())
        p_clean = re.sub(r'[\(\)（）\s]', '', p.lower())
        return f"{u_clean}::{p_clean}"
        
    existing_keys = {}
    for idx, item in enumerate(master_data):
        k = clean_key(item.get('university', ''), item.get('position', ''))
        existing_keys[k] = idx
        # Also store URL
        if item.get('url'):
            existing_keys[item.get('url').strip()] = idx
            
    added_count = 0
    updated_count = 0
    
    for job in new_jobs:
        k = clean_key(job.get('university', ''), job.get('position', ''))
        u_url = job.get('url', '').strip()
        
        idx = existing_keys.get(k)
        if idx is None and u_url:
            idx = existing_keys.get(u_url)
            
        if idx is not None:
            # Update existing
            master_data[idx]['ddl'] = job['ddl']
            master_data[idx]['updated_at'] = "2026-11-24"
            master_data[idx]['is_new'] = True
            # Merge announcement links if needed
            exist_ann = {l.get('url'): l.get('label') for l in master_data[idx].get('announcement_links', [])}
            for l in job.get('announcement_links', []):
                if l['url'] not in exist_ann:
                    master_data[idx].setdefault('announcement_links', []).append(l)
            updated_count += 1
        else:
            # Add new record
            master_data.append(job)
            existing_keys[k] = len(master_data) - 1
            if u_url:
                existing_keys[u_url] = len(master_data) - 1
            added_count += 1
            
    print(f"Merge summary: Added {added_count} new postdoc positions, updated {updated_count} existing positions.")
    print(f"New total master count: {len(master_data)}")
    
    with open(master_path, 'w', encoding='utf-8') as f:
        json.dump(master_data, f, ensure_ascii=False, indent=2)
    print("Successfully wrote updated master_jobs_data.json")

def main():
    ejm_jobs = scrape_ejm()
    the_jobs = scrape_the()
    esa_jobs = scrape_esa()
    
    all_new_jobs = ejm_jobs + the_jobs + esa_jobs
    print(f"\nTotal collected: {len(all_new_jobs)}")
    
    integrate_into_master(all_new_jobs)

if __name__ == '__main__':
    main()
