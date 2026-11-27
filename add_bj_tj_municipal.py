import json

with open('/Users/chloe/.gemini/antigravity/scratch/econ_jobs_portal/master_jobs_data.json', 'r', encoding='utf-8') as f:
    jobs = json.load(f)

bj_tj_colleges = [
    # 北京市属一二本院校
    {
        "university": "北方工业大学",
        "province": "北京",
        "school": "经济管理学院",
        "position": "专任教师 (应用经济学/金融工程/数字经济)",
        "ddl": "2027春招待开 (关注12-3月发布)",
        "country": "中国",
        "links": [{"label": "官网直达", "url": "https://www.ncut.edu.cn/"}],
        "url": "https://www.ncut.edu.cn/"
    },
    {
        "university": "北京物资学院",
        "province": "北京",
        "school": "经济学院 / 期货学院 / 物流学院",
        "position": "专任教师 / 学术骨干 (金融学/证券期货/产业经济学)",
        "ddl": "2027春招待开 (关注12-3月发布)",
        "country": "中国",
        "links": [{"label": "官网直达", "url": "https://www.bwu.edu.cn/"}],
        "url": "https://www.bwu.edu.cn/"
    },
    {
        "university": "北京信息科技大学",
        "province": "北京",
        "school": "经济管理学院",
        "position": "专任教学科研岗 (数量经济/数字经济/金融科技)",
        "ddl": "2027春招待开 (关注12-3月发布)",
        "country": "中国",
        "links": [{"label": "官网直达", "url": "https://www.bistu.edu.cn/"}],
        "url": "https://www.bistu.edu.cn/"
    },
    {
        "university": "北京工商大学",
        "province": "北京",
        "school": "经济学院",
        "position": "高层次人才 / 专任教师 (应用经济学/财政税收/金融学)",
        "ddl": "2027春招待开 (关注12-3月发布)",
        "country": "中国",
        "links": [{"label": "官网直达", "url": "https://www.btbu.edu.cn/"}],
        "url": "https://www.btbu.edu.cn/"
    },
    {
        "university": "北京联合大学",
        "province": "北京",
        "school": "商务学院 / 管理学院",
        "position": "专任教师 (国际经济与贸易/金融学/电子商务)",
        "ddl": "2027春招待开 (关注12-3月发布)",
        "country": "中国",
        "links": [{"label": "官网直达", "url": "https://www.buu.edu.cn/"}],
        "url": "https://www.buu.edu.cn/"
    },
    {
        "university": "北京服装学院",
        "province": "北京",
        "school": "商学院",
        "position": "专任教师 (国际经济与贸易/时尚经济/文化产业管理)",
        "ddl": "2027春招待开 (关注12-3月发布)",
        "country": "中国",
        "links": [{"label": "官网直达", "url": "https://www.bift.edu.cn/"}],
        "url": "https://www.bift.edu.cn/"
    },
    {
        "university": "北京印刷学院",
        "province": "北京",
        "school": "经济管理学院",
        "position": "专任教师 (传媒经济/应用经济学/财务管理)",
        "ddl": "2027春招待开 (关注12-3月发布)",
        "country": "中国",
        "links": [{"label": "官网直达", "url": "https://www.bigc.edu.cn/"}],
        "url": "https://www.bigc.edu.cn/"
    },
    {
        "university": "北京农学院",
        "province": "北京",
        "school": "经济管理学院",
        "position": "专任教学科研岗 (农林经济管理/农村金融/农业经济学)",
        "ddl": "2027春招待开 (关注12-3月发布)",
        "country": "中国",
        "links": [{"label": "官网直达", "url": "https://www.bua.edu.cn/"}],
        "url": "https://www.bua.edu.cn/"
    },
    {
        "university": "北京石油化工学院",
        "province": "北京",
        "school": "经济管理学院",
        "position": "专任教师 (能源经济/国际经贸/大数据管理)",
        "ddl": "2027春招待开 (关注12-3月发布)",
        "country": "中国",
        "links": [{"label": "官网直达", "url": "https://www.bipt.edu.cn/"}],
        "url": "https://www.bipt.edu.cn/"
    },
    {
        "university": "中国劳动关系学院",
        "province": "北京",
        "school": "经济管理系",
        "position": "专任教师 (劳动经济学/应用经济学/劳动关系)",
        "ddl": "2027春招待开 (关注12-3月发布)",
        "country": "中国",
        "links": [{"label": "官网直达", "url": "https://www.culr.edu.cn/"}],
        "url": "https://www.culr.edu.cn/"
    },

    # 天津市属一二本院校
    {
        "university": "天津商业大学",
        "province": "天津",
        "school": "经济学院",
        "position": "专任教师 / 高层次人才 (应用经济学/产业经济/国际经贸)",
        "ddl": "2027春招待开 (关注12-3月发布)",
        "country": "中国",
        "links": [{"label": "官网直达", "url": "https://www.tjcu.edu.cn/"}],
        "url": "https://www.tjcu.edu.cn/"
    },
    {
        "university": "天津科技大学",
        "province": "天津",
        "school": "经济与管理学院",
        "position": "教学科研岗专任教师 (理论经济学/应用经济学/金融学)",
        "ddl": "2027春招待开 (关注12-3月发布)",
        "country": "中国",
        "links": [{"label": "官网直达", "url": "https://www.tust.edu.cn/"}],
        "url": "https://www.tust.edu.cn/"
    },
    {
        "university": "天津工业大学",
        "province": "天津",
        "school": "经济与管理学院",
        "position": "专任教师 (应用经济学/统计学/数字经济)",
        "ddl": "2027春招待开 (关注12-3月发布)",
        "country": "中国",
        "links": [{"label": "官网直达", "url": "https://www.tiangong.edu.cn/"}],
        "url": "https://www.tiangong.edu.cn/"
    },
    {
        "university": "天津师范大学",
        "province": "天津",
        "school": "经济学院",
        "position": "专任教师 (理论经济学/应用经济学/教育经济学)",
        "ddl": "2027春招待开 (关注12-3月发布)",
        "country": "中国",
        "links": [{"label": "官网直达", "url": "https://www.tjnu.edu.cn/"}],
        "url": "https://www.tjnu.edu.cn/"
    },
    {
        "university": "天津城建大学",
        "province": "天津",
        "school": "经济与管理学院",
        "position": "专任教师 (城市与房地产经济/区域经济学/工程经济)",
        "ddl": "2027春招待开 (关注12-3月发布)",
        "country": "中国",
        "links": [{"label": "官网直达", "url": "https://www.tcu.edu.cn/"}],
        "url": "https://www.tcu.edu.cn/"
    },
    {
        "university": "天津农学院",
        "province": "天津",
        "school": "经济管理学院",
        "position": "专任教师 (农林经济管理/农村金融/国际经济与贸易)",
        "ddl": "2027春招待开 (关注12-3月发布)",
        "country": "中国",
        "links": [{"label": "官网直达", "url": "https://www.tjau.edu.cn/"}],
        "url": "https://www.tjau.edu.cn/"
    },
    {
        "university": "天津职业技术师范大学",
        "province": "天津",
        "school": "经济与管理学院",
        "position": "专任教师 (职业教育经济/应用经济学/金融学)",
        "ddl": "2027春招待开 (关注12-3月发布)",
        "country": "中国",
        "links": [{"label": "官网直达", "url": "https://www.tute.edu.cn/"}],
        "url": "https://www.tute.edu.cn/"
    }
]

added = 0
for college in bj_tj_colleges:
    if not any(j['university'] == college['university'] and j.get('school') == college.get('school') for j in jobs):
        jobs.append(college)
        added += 1

print(f"Added {added} Beijing/Tianjin municipal colleges. Total jobs: {len(jobs)}")

with open('/Users/chloe/.gemini/antigravity/scratch/econ_jobs_portal/master_jobs_data.json', 'w', encoding='utf-8') as f:
    json.dump(jobs, f, ensure_ascii=False, indent=2)
