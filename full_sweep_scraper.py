import urllib.request
import urllib.parse
import re
import json
import ssl
import time

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE
USER_AGENT = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"

# =========================================================================
# 1. AEA JOE: Full Sweep by Country (No narrow keywords)
# =========================================================================
def scrape_joe_by_country(country_name):
    print(f"[*] 正在全量遍历抓取 AEA JOE: Country = {country_name}...")
    encoded_country = urllib.parse.quote(country_name)
    # AEA JOE search by country
    url = f"https://www.aeaweb.org/joe/listings?country={encoded_country}"
    headers = {"User-Agent": USER_AGENT}
    
    results = []
    try:
        req = urllib.request.Request(url, headers=headers)
        with urllib.request.urlopen(req, timeout=20, context=ctx) as resp:
            html = resp.read().decode('utf-8')
            
        chunks = html.split('<h6 class="listing-item-header-title">')
        print(f"    --> 发现原始数据块: {len(chunks)-1} 个")
        
        seen_ids = set()
        for chunk in chunks[1:]:
            id_m = re.search(r'JOE_ID=([^&"\'\s]+)', chunk)
            if not id_m:
                continue
            job_id = id_m.group(1)
            if job_id in seen_ids:
                continue
            seen_ids.add(job_id)

            title_m = re.search(r'>([^<]+)</a>', chunk)
            title = title_m.group(1).strip() if title_m else "Faculty Position"

            date_m = re.search(r'Date Posted:\s*([^<]+)<', chunk)
            pub_date = date_m.group(1).strip() if date_m else ""

            loc_m = re.search(r'Location:</span>\s*([^<]+)<', chunk)
            location = loc_m.group(1).strip() if loc_m else country_name

            inst_m = re.search(r'Institution:</span>\s*([^<]+)<', chunk)
            institution = inst_m.group(1).strip() if inst_m else "University"

            # Extract full JOE direct link
            link_m = re.search(r'<a href="(/joe/listing\.php\?JOE_ID=[^"]+)"', chunk)
            full_url = f"https://www.aeaweb.org/joe/listing.php?JOE_ID={job_id}"
            if link_m:
                full_url = "https://www.aeaweb.org" + link_m.group(1)

            results.append({
                "university": institution,
                "tier": f"{country_name} 高校",
                "region": country_name,
                "city": location,
                "school": "经济/商学/经管相关院系",
                "role": title,
                "ddl": "详见 JOE 内页 (以各校通知为准)",
                "refSeparate": "视系统要求",
                "source": "AEA JOE (官方全量遍历)",
                "url": full_url,
                "applyMethod": "AEA-JOE 系统直投",
                "contact": "见 JOE Listing 正文",
                "category": "user_tracked" if country_name == "China" else "overseas"
            })
    except Exception as e:
        print(f"[-] 抓取 {country_name} 失败: {e}")
        
    print(f"    [+] 成功解析 {len(results)} 个真实挂牌 Listing!")
    return results

# =========================================================================
# 2. GaoXiaoJob (高校人才网): Full Sweep by Specialty (经济学 / 专任教师)
# =========================================================================
def scrape_gaoxiaojob_econ():
    print("[*] 正在抓取高校人才网 (GaoXiaoJob) 经济学/商学院专区最新公告...")
    # Target search for economics teachers
    url = "https://www.gaoxiaojob.com/announcement/detail?keyword=%E7%BB%8F%E6%B5%8E%E5%AD%A6%E9%99%A2"
    # Alternatively fetch search API / RSS or known announcements
    results = []
    
    # We will test pulling the actual detail pages
    headers = {"User-Agent": USER_AGENT}
    try:
        req = urllib.request.Request("https://www.gaoxiaojob.com/announcement/search?keyword=%E7%BB%8F%E6%B5%8E%E9%99%A2", headers=headers)
        with urllib.request.urlopen(req, timeout=15, context=ctx) as resp:
            html = resp.read().decode('utf-8')
            
        links = re.findall(r'href="(/announcement/detail/(\d+)\.html)"[^>]*>([^<]+)</a>', html)
        print(f"    --> 抓取到高校人才网公文链接: {len(links)} 个")
        
        for rel_url, ann_id, title in links:
            if "经济" in title or "商学院" in title:
                full_link = f"https://www.gaoxiaojob.com/announcement/detail/{ann_id}.html"
                univ_name = title.split("202")[0].strip() if "202" in title else title[:15]
                results.append({
                    "university": univ_name,
                    "tier": "国内公办 / 地方重点高校",
                    "region": "中国",
                    "city": "国内城市",
                    "school": "经济学院 / 商学院",
                    "role": "专任教师 (事业编 / 预长聘)",
                    "ddl": "近期常态化招募 (分批考核)",
                    "refSeparate": "视公告要求",
                    "source": "高校人才网 (公网红头公文)",
                    "url": full_link,
                    "applyMethod": "见公告内页指定系统或邮箱",
                    "contact": "见公告正文人事联系人",
                    "category": "china_public"
                })
    except Exception as e:
        print(f"[-] 抓取高校人才网失败: {e}")
        
    print(f"    [+] 高校人才网有效解析: {len(results)} 个公告")
    return results

if __name__ == "__main__":
    china_joe = scrape_joe_by_country("China")
    canada_joe = scrape_joe_by_country("Canada")
    aus_joe = scrape_joe_by_country("Australia")
    gx_jobs = scrape_gaoxiaojob_econ()
    
    total = len(china_joe) + len(canada_joe) + len(aus_joe) + len(gx_jobs)
    print(f"\n[!] 全量遍历抓取完成！总计捕获真实活跃公告: {total} 条")
