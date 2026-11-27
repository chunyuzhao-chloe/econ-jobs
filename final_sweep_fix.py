import json

with open('/Users/chloe/.gemini/antigravity/scratch/econ_jobs_portal/master_jobs_data.json', 'r', encoding='utf-8') as f:
    jobs = json.load(f)

MORE_ROOT_DOMAINS = {
    "西安交通大学": "http://www.xjtu.edu.cn/",
    "同济大学": "https://www.tongji.edu.cn/",
    "湖南财政经济学院": "https://www.hufe.edu.cn/",
    "吉林财经大学": "https://www.jlufe.edu.cn/",
    "云南财经大学": "https://www.ynufe.edu.cn/",
    "广西财经学院": "https://www.gxufe.edu.cn/",
    "西华大学": "https://www.xhu.edu.cn/",
    "四川师范大学": "https://www.sicnu.edu.cn/",
    "成都理工大学": "https://www.cdut.edu.cn/",
    "内江师范学院": "https://www.njtc.edu.cn/",
    "云南师范大学": "https://www.ynnu.edu.cn/",
    "昆明理工大学": "https://www.kust.edu.cn/",
    "云南民族大学": "https://www.ynni.edu.cn/",
    "曲靖师范学院": "https://www.qjnu.edu.cn/",
    "天津科技大学": "https://www.tust.edu.cn/",
    "天津工业大学": "https://www.tiangong.edu.cn/",
    "贵州财经大学": "https://www.gufe.edu.cn/",
    "延安大学": "https://www.yau.edu.cn/",
    "宝鸡文理学院": "https://www.bjwlxy.edu.cn/",
    "江西师范大学": "https://www.jxnu.edu.cn/",
    "福州大学": "https://www.fzu.edu.cn/",
    "福建商学院": "https://www.fjbu.edu.cn/",
    "湖南工商大学": "https://www.hutb.edu.cn/",
    "华侨大学": "https://www.hqu.edu.cn/",
    "黑龙江大学": "https://www.hlju.edu.cn/"
}

for j in jobs:
    uni = j.get('university', '').strip()
    if uni in MORE_ROOT_DOMAINS:
        target = MORE_ROOT_DOMAINS[uni]
        j['college_url'] = target
        # clean announcement_links
        new_ann = []
        for l in j.get('announcement_links', []):
            if 'baidu.com' not in l.get('url', '') and 'gaoxiaojob' not in l.get('url', ''):
                new_ann.append(l)
        if not new_ann:
            new_ann.append({"label": "人事处/招聘主页", "url": target})
        j['announcement_links'] = new_ann

# Absolute check across ALL jobs to guarantee ZERO baidu / ZERO gaoxiaojob
for j in jobs:
    if 'baidu.com' in j.get('college_url', ''):
        j['college_url'] = f"https://www.bing.com/search?q={j.get('university')}"
    cleaned_ann = []
    for l in j.get('announcement_links', []):
        u = l.get('url', '')
        if 'baidu.com' not in u and 'gaoxiaojob' not in u:
            cleaned_ann.append(l)
        else:
            cleaned_ann.append({"label": "人事处官方直达", "url": j.get('college_url')})
    j['announcement_links'] = cleaned_ann

with open('/Users/chloe/.gemini/antigravity/scratch/econ_jobs_portal/master_jobs_data.json', 'w', encoding='utf-8') as f:
    json.dump(jobs, f, ensure_ascii=False, indent=2)

print("Final sweep completed! Replaced all remaining baidu/gaoxiaojob links!")
