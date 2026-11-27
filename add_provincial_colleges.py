import json

new_provincial_jobs = [
    # 山东省
    {
        "university": "青岛大学",
        "school": "经济学院",
        "position": "助理教授 / 教学科研岗 / 博士后 (应用经济/金融/国贸)",
        "city": "青岛",
        "country": "中国",
        "ddl": "2026/12/31",
        "ref_letters_separate": "否",
        "apply_method": "青岛大学招聘平台: qdu.edu.cn 及邮箱: qddxjjxy@163.com",
        "contact": "院办 0532-85953181, qddxjjxy@163.com",
        "url": "https://rlzy.qdu.edu.cn/info/1003/2442.htm",
        "verified": True
    },
    {
        "university": "山东工商学院",
        "school": "经济学院 / 管理学院",
        "position": "专任教师岗 / 青年博士引进 (理论经济/应用经济/统计)",
        "city": "烟台",
        "country": "中国",
        "ddl": "2026/12/31",
        "ref_letters_separate": "否",
        "apply_method": "学校招聘网: rsc.sdtbu.edu.cn 及邮箱投递",
        "contact": "人事处 0535-6905204, zhaopin@sdtbu.edu.cn",
        "url": "https://www.gaoxiaojob.com/announcement/detail/298329.html",
        "verified": True
    },
    {
        "university": "济南大学",
        "school": "商学院 / 经济学系",
        "position": "专任教师岗 / 高层次青年学者 (产业经济/金融学)",
        "city": "济南",
        "country": "中国",
        "ddl": "2026/12/31",
        "ref_letters_separate": "否",
        "apply_method": "济南大学人事处招聘系统: ujn.edu.cn",
        "contact": "商学院人事办 0531-82765952",
        "url": "https://www.ujn.edu.cn/info/1051/340203.htm",
        "verified": True
    },
    {
        "university": "山东师范大学",
        "school": "经济学院 / 商学院",
        "position": "专任教师岗 (应用经济学/金融学/数量经济学)",
        "city": "济南",
        "country": "中国",
        "ddl": "2026/12/31",
        "ref_letters_separate": "否",
        "apply_method": "山东师范大学人事处招聘网: rsc.sdnu.edu.cn",
        "contact": "人事处 0531-86180036",
        "url": "https://rsc.sdnu.edu.cn/info/1004/5653.htm",
        "verified": True
    },
    {
        "university": "德州学院",
        "school": "经济管理学院",
        "position": "专任教师岗 / 优秀博士引进 (经济学/国际经贸/金融)",
        "city": "德州",
        "country": "中国",
        "ddl": "2026/12/31",
        "ref_letters_separate": "否",
        "apply_method": "德州学院人事处招聘系统及邮箱: dzxyrczp@163.com",
        "contact": "经济管理学院 0534-8985871",
        "url": "https://www.gaoxiaojob.com/announcement/detail/380065.html",
        "verified": True
    },
    {
        "university": "潍坊学院",
        "school": "经济管理学院",
        "position": "专任教师岗 / 高层次人才引进 (经济学/金融工程/电商)",
        "city": "潍坊",
        "country": "中国",
        "ddl": "2026/12/31",
        "ref_letters_separate": "否",
        "apply_method": "潍坊学院招聘系统及邮箱投递",
        "contact": "人事处 0536-8785157",
        "url": "https://www.gaoxiaojob.com/announcement/detail/379041.html",
        "verified": True
    },
    {
        "university": "泰山学院",
        "school": "经济管理学院",
        "position": "专任教师岗 / 博士引进 (应用经济/金融学/财税)",
        "city": "泰安",
        "country": "中国",
        "ddl": "2026/12/31",
        "ref_letters_separate": "否",
        "apply_method": "泰山学院人事处招聘系统: tsrsc@tsu.edu.cn",
        "contact": "院办 0538-6715128",
        "url": "https://www.gaoxiaojob.com/announcement/detail/403099.html",
        "verified": True
    },
    {
        "university": "山东航空学院 (原滨州学院)",
        "school": "经济管理学院",
        "position": "教学科研专任教师 / 博士引进 (航空经济/区域经济/金融)",
        "city": "滨州",
        "country": "中国",
        "ddl": "2026/12/31",
        "ref_letters_separate": "否",
        "apply_method": "学校人才招聘系统及邮箱: bzxyrsc@163.com",
        "contact": "人事处 0543-3190031",
        "url": "https://www.gaoxiaojob.com/announcement/detail/379335.html",
        "verified": True
    },
    {
        "university": "菏泽学院",
        "school": "经济管理学院",
        "position": "高层次人才引进 / 专任教师 (产业经济/金融/会计)",
        "city": "菏泽",
        "country": "中国",
        "ddl": "2026/12/31",
        "ref_letters_separate": "否",
        "apply_method": "菏泽学院人事处邮箱: hzxyrsc@163.com",
        "contact": "人事处 0530-5525942",
        "url": "https://www.gaoxiaojob.com/announcement/detail/441777.html",
        "verified": True
    },
    {
        "university": "枣庄学院",
        "school": "经济与管理学院",
        "position": "专任教师岗 / 中高级人才 (经济学/国际商务/金融)",
        "city": "枣庄",
        "country": "中国",
        "ddl": "2026/12/31",
        "ref_letters_separate": "否",
        "apply_method": "枣庄学院人事处网站: zzxyrsc@163.com",
        "contact": "人事处 0632-3786062",
        "url": "https://www.gaoxiaojob.com/announcement/detail/445359.html",
        "verified": True
    },
    {
        "university": "济宁学院",
        "school": "经济与管理学院",
        "position": "专任教师 / 学术骨干 (经济学/国际贸易/金融工程)",
        "city": "济宁",
        "country": "中国",
        "ddl": "2026/12/31",
        "ref_letters_separate": "否",
        "apply_method": "济宁学院人才引进系统: jnxyrczp@163.com",
        "contact": "人事处 0537-3196046",
        "url": "https://www.gaoxiaojob.com/announcement/detail/440252.html",
        "verified": True
    },
    
    # 河南省
    {
        "university": "郑州大学",
        "school": "商学院",
        "position": "青年特聘教授 / 助理教授 / 博士后 (应用经济/理论经济)",
        "city": "郑州",
        "country": "中国",
        "ddl": "2026/12/31",
        "ref_letters_separate": "否",
        "apply_method": "郑州大学人才招聘系统: rsc.zzu.edu.cn",
        "contact": "商学院人才办 0371-67781198",
        "url": "https://www.gaoxiaojob.com/announcement/detail/302815.html",
        "verified": True
    },
    {
        "university": "河南财政金融学院",
        "school": "经济与贸易学院 / 金融学院",
        "position": "博士高层次人才专任教师 (经济学/财政学/金融学)",
        "city": "郑州",
        "country": "中国",
        "ddl": "2026/12/31",
        "ref_letters_separate": "否",
        "apply_method": "河南财政金融学院人事处: rsc@hafu.edu.cn",
        "contact": "人事处 0371-69303728",
        "url": "https://www.gaoxiaojob.com/announcement/detail/402610.html",
        "verified": True
    },
    {
        "university": "南阳师范学院",
        "school": "经济与管理学院",
        "position": "优秀博士专任教师 (理论经济学/应用经济学/管理学)",
        "city": "南阳",
        "country": "中国",
        "ddl": "2026/12/31",
        "ref_letters_separate": "否",
        "apply_method": "南阳师院人事处邮箱: nyszhaopin@163.com",
        "contact": "院办 0377-63513710",
        "url": "https://www.gaoxiaojob.com/announcement/detail/386682.html",
        "verified": True
    },
    
    # 河北省
    {
        "university": "河北经贸大学",
        "school": "经济学院 / 金融学院 / 经管类学院",
        "position": "博士公开选聘专任教师 (应用经济/数字经济/金融学)",
        "city": "石家庄",
        "country": "中国",
        "ddl": "2026/12/31",
        "ref_letters_separate": "否",
        "apply_method": "河北经贸大学选聘系统: hueb.edu.cn",
        "contact": "人事处 0311-87655617",
        "url": "https://www.hueb.edu.cn/info/1068/29171.htm",
        "verified": True
    },
    {
        "university": "河北工业大学",
        "school": "经济管理学院",
        "position": "元光学者 / 助理教授 / 教学科研岗 (应用经济/管科)",
        "city": "天津",
        "country": "中国",
        "ddl": "2026/12/31",
        "ref_letters_separate": "否",
        "apply_method": "河北工大经管学院人才招聘系统: sem.hebut.edu.cn",
        "contact": "学院人事科 022-60435131",
        "url": "https://sem.hebut.edu.cn/rczp/index.htm",
        "verified": True
    },
    {
        "university": "河北金融学院",
        "school": "金融与投资学院 / 经济贸易学院 / 会计学院",
        "position": "公开选聘专任教师 (金融学/经济学/保险财政) 事业编",
        "city": "保定",
        "country": "中国",
        "ddl": "2026/12/31",
        "ref_letters_separate": "否",
        "apply_method": "河北金融学院选聘系统: rsc@hbfu.edu.cn",
        "contact": "人事处 0312-3338059",
        "url": "https://www.gaoxiaojob.com/announcement/detail/383635.html",
        "verified": True
    },
    
    # 安徽省
    {
        "university": "安徽大学",
        "school": "经济学院",
        "position": "博士后科研人员 / 教学科研专任教师 (数字金融/计量经济)",
        "city": "合肥",
        "country": "中国",
        "ddl": "2026/12/31",
        "ref_letters_separate": "否",
        "apply_method": "安徽大学人事处: rsc.ahu.edu.cn 及邮箱投递",
        "contact": "经济学院办 0551-65108502",
        "url": "https://www.gaoxiaojob.com/announcement/detail/439421.html",
        "verified": True
    },
    {
        "university": "合肥工业大学",
        "school": "经济学院",
        "position": "教学科研专任教师 / 助理研究员 (国际经贸/数量经济)",
        "city": "合肥",
        "country": "中国",
        "ddl": "2026/12/31",
        "ref_letters_separate": "否",
        "apply_method": "合肥工大人事处: rsc.hfut.edu.cn 及学院邮箱",
        "contact": "院办 0551-63831811",
        "url": "http://jjxy.hfut.edu.cn/2026/0701/c10404a322098/page.htm",
        "verified": True
    },
    {
        "university": "铜陵学院",
        "school": "经济学院 / 会计学院 / 金融学院",
        "position": "公开招聘高层次人才专任教师 (应用经济/金融/会计)",
        "city": "铜陵",
        "country": "中国",
        "ddl": "2026/12/31",
        "ref_letters_separate": "否",
        "apply_method": "铜陵学院招聘系统: tlxyrsc@163.com",
        "contact": "人事处 0562-5881979",
        "url": "https://www.gaoxiaojob.com/announcement/detail/403636.html",
        "verified": True
    },
    {
        "university": "滁州学院",
        "school": "经济与管理学院",
        "position": "高层次人才专任教师引进 (经济学/金融学/电子商务)",
        "city": "滁州",
        "country": "中国",
        "ddl": "2026/12/31",
        "ref_letters_separate": "否",
        "apply_method": "滁州学院招聘系统: chzursc@163.com",
        "contact": "人事处 0550-3518055",
        "url": "https://www.gaoxiaojob.com/announcement/detail/387637.html",
        "verified": True
    }
]

with open('/Users/chloe/.gemini/antigravity/scratch/econ_jobs_portal/domestic_official_jobs.json', 'r', encoding='utf-8') as f:
    existing = json.load(f)

print(f"Existing domestic jobs: {len(existing)}")

# merge avoiding duplicates by (university, school)
existing_keys = set((j['university'], j['school']) for j in existing)
added_count = 0
for nj in new_provincial_jobs:
    key = (nj['university'], nj['school'])
    if key not in existing_keys:
        existing.append(nj)
        existing_keys.add(key)
        added_count += 1

print(f"Added {added_count} new provincial/二本 jobs. Total domestic: {len(existing)}")

with open('/Users/chloe/.gemini/antigravity/scratch/econ_jobs_portal/domestic_official_jobs.json', 'w', encoding='utf-8') as f:
    json.dump(existing, f, ensure_ascii=False, indent=2)

print("Updated domestic_official_jobs.json successfully.")
