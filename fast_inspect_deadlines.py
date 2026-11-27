import urllib.request, ssl, re
from concurrent.futures import ThreadPoolExecutor

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

def check_one(item):
    name, url = item
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'})
        with urllib.request.urlopen(req, timeout=5, context=ctx) as r:
            html = r.read().decode('utf-8', errors='ignore')
        text = re.sub(r'<[^>]+>', ' ', html)
        text = ' '.join(text.split())
        
        # Look for dates near 截止 or 报名
        ddl_matches = re.findall(r'(?:报名时间|截止[日时]间|有效期至|招满即止)[^。；;\n]{0,50}', text)
        dates = re.findall(r'202\d[年/-]\d{1,2}[月/-]\d{1,2}日?', text)
        return (name, ddl_matches[:2], dates[:3])
    except Exception as e:
        return (name, [str(e)], [])

test_list = [
    ('青岛大学', 'https://rlzy.qdu.edu.cn/info/1003/2442.htm'),
    ('山东工商学院', 'https://www.gaoxiaojob.com/announcement/detail/399708.html'),
    ('济南大学', 'https://www.ujn.edu.cn/info/1051/340203.htm'),
    ('山东师范大学', 'https://rsc.sdnu.edu.cn/info/1004/5653.htm'),
    ('德州学院', 'https://www.gaoxiaojob.com/announcement/detail/380065.html'),
    ('潍坊学院', 'https://www.gaoxiaojob.com/announcement/detail/379041.html'),
    ('泰山学院', 'https://www.gaoxiaojob.com/announcement/detail/403099.html'),
    ('山东航空学院', 'https://www.gaoxiaojob.com/announcement/detail/379335.html'),
    ('菏泽学院', 'https://www.gaoxiaojob.com/announcement/detail/441777.html'),
    ('枣庄学院', 'https://www.gaoxiaojob.com/announcement/detail/445359.html'),
    ('济宁学院', 'https://www.gaoxiaojob.com/announcement/detail/440252.html'),
    ('郑州大学', 'https://www.gaoxiaojob.com/announcement/detail/302815.html'),
    ('河南财政金融学院', 'https://www.gaoxiaojob.com/announcement/detail/402610.html'),
    ('南阳师范学院', 'https://www.gaoxiaojob.com/announcement/detail/386682.html'),
    ('河北经贸大学', 'https://www.hueb.edu.cn/info/1068/29171.htm'),
    ('河北工业大学', 'https://sem.hebut.edu.cn/rczp/index.htm'),
    ('河北金融学院', 'https://www.gaoxiaojob.com/announcement/detail/383635.html'),
    ('安徽大学', 'https://www.gaoxiaojob.com/announcement/detail/439421.html'),
    ('合肥工业大学', 'http://jjxy.hfut.edu.cn/2026/0701/c10404a322098/page.htm'),
    ('铜陵学院', 'https://www.gaoxiaojob.com/announcement/detail/403636.html'),
    ('滁州学院', 'https://www.gaoxiaojob.com/announcement/detail/387637.html'),
    ('湖北经济学院', 'https://www.gaoxiaojob.com/announcement/detail/376290.html'),
    ('湖南工商大学', 'https://www.hutb.edu.cn/xygg/zpxx/content_97753'),
    ('吉林财经大学', 'https://www.gaoxiaojob.com/announcement/detail/400309.html'),
    ('云南财经大学', 'https://www.gaoxiaojob.com/announcement/job-list?id=379682'),
    ('广西财经学院', 'https://www.gaoxiaojob.com/announcement/detail/440251.html'),
    ('嘉兴大学', 'https://www.gaoxiaojob.com/announcement/detail/389303.html'),
    ('常州大学', 'https://www.gaoxiaojob.com/announcement/detail/417121.html'),
    ('九江学院', 'https://www.gaoxiaojob.com/announcement/detail/383009.html')
]

with ThreadPoolExecutor(max_workers=10) as ex:
    results = list(ex.map(check_one, test_list))

for name, ddl_m, dates in results:
    print(f"[{name}]")
    print(f"   DDL matches: {ddl_m}")
    print(f"   Dates found: {dates}")
