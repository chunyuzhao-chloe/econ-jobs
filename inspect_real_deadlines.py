import urllib.request, ssl, re

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

def check_announcement(name, url):
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'})
        with urllib.request.urlopen(req, timeout=10, context=ctx) as r:
            html = r.read().decode('utf-8', errors='ignore')
        
        # strip tags
        text = re.sub(r'<[^>]+>', ' ', html)
        text = ' '.join(text.split())
        
        # look for date and deadline keywords
        print(f"=== {name} ===")
        # Check gaoxiaojob header info if present
        meta_ddl = re.findall(r'截止[日时]间[：:]\s*([^\s]{2,20})', text)
        pub_date = re.findall(r'发布时间[：:]\s*([^\s]{8,12})', text)
        print("Pub:", pub_date[:1], "Meta DDL:", meta_ddl[:1])
        
        # find sentences with 截止 or 报名
        sentences = [s.strip() for s in re.split(r'[。；;\n]', text) if any(k in s for k in ['截止', '有效', '报名时间', '招满'])]
        for s in sentences[:3]:
            print("  ->", s[:120])
    except Exception as e:
        print(f"=== {name} Error: {e} ===")

test_list = [
    ('南开大学', 'https://economics.nankai.edu.cn/2025/1211/c16001a586532/page.htm'),
    ('中南民族大学', 'https://www.scuec.edu.cn/economics/info/1045/3160.htm'),
    ('杭州电子科技大学', 'https://renshi.hdu.edu.cn/2026/1021/c13762a301810/page.htm'),
    ('山东工商学院_2026', 'https://www.gaoxiaojob.com/announcement/detail/399708.html'),
    ('德州学院', 'https://www.gaoxiaojob.com/announcement/detail/380065.html'),
    ('潍坊学院', 'https://www.gaoxiaojob.com/announcement/detail/379041.html'),
    ('泰山学院', 'https://www.gaoxiaojob.com/announcement/detail/403099.html'),
    ('山东航空学院', 'https://www.gaoxiaojob.com/announcement/detail/379335.html'),
    ('菏泽学院', 'https://www.gaoxiaojob.com/announcement/detail/441777.html'),
    ('枣庄学院', 'https://www.gaoxiaojob.com/announcement/detail/445359.html'),
    ('济宁学院', 'https://www.gaoxiaojob.com/announcement/detail/440252.html'),
    ('河北金融学院', 'https://www.gaoxiaojob.com/announcement/detail/383635.html'),
    ('河南财政金融学院', 'https://www.gaoxiaojob.com/announcement/detail/402610.html'),
    ('南阳师范学院', 'https://www.gaoxiaojob.com/announcement/detail/386682.html'),
    ('铜陵学院', 'https://www.gaoxiaojob.com/announcement/detail/403636.html'),
    ('滁州学院', 'https://www.gaoxiaojob.com/announcement/detail/387637.html')
]

for n, u in test_list:
    check_announcement(n, u)
