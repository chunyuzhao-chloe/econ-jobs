import json
import re

with open('/Users/chloe/.gemini/antigravity/scratch/econ_jobs_portal/master_jobs_data.json', 'r', encoding='utf-8') as f:
    master_jobs = json.load(f)

print(f"Starting total: {len(master_jobs)}")

new_provincial_entries = [
    # 山西
    {
        "university": "山西财经大学",
        "province": "山西",
        "school": "经济学院 / 金融学院 / 国际贸易学院",
        "position": "教学科研岗专任教师 / 青年骨干博士 (应用经济学/金融学)",
        "ddl": "招满即止 (支持2027届预签约)",
        "country": "中国",
        "links": [{"label": "官网直达", "url": "https://rsc.sxufe.edu.cn/rczp.htm"}]
    },
    {
        "university": "山西大学",
        "province": "山西",
        "school": "经济与管理学院",
        "position": "教学科研岗专任教师 / 博士后 (理论经济学/应用经济学/管理科学)",
        "ddl": "招满即止 (常年滚动考核)",
        "country": "中国",
        "links": [{"label": "官网直达", "url": "https://sem.sxu.edu.cn/rczp.htm"}]
    },
    {
        "university": "太原师范学院",
        "province": "山西",
        "school": "经济与管理学院",
        "position": "博士专任教师 (经济学/国际经济与贸易/金融)",
        "ddl": "招满即止 (常年引进)",
        "country": "中国",
        "links": [{"label": "官网直达", "url": "https://www.tynu.edu.cn/rczp.htm"}]
    },
    {
        "university": "山西大同大学",
        "province": "山西",
        "school": "商学院",
        "position": "全额事业编制专任教师 (应用经济学/统计学/金融)",
        "ddl": "招满即止 (最迟至 2026/12/31)",
        "country": "中国",
        "links": [{"label": "官网直达", "url": "https://www.sxdtdx.edu.cn/rczp.htm"}]
    },

    # 内蒙古
    {
        "university": "内蒙古大学",
        "province": "内蒙古",
        "school": "经济管理学院",
        "position": "骏马计划高层次人才 / 专任教师 (理论经济学/应用经济学/能源经济)",
        "ddl": "招满即止 (滚动评审，支持2027届)",
        "country": "中国",
        "links": [{"label": "官网直达", "url": "https://em.imu.edu.cn/rczp.htm"}]
    },
    {
        "university": "内蒙古财经大学",
        "province": "内蒙古",
        "school": "经济学院 / 金融学院",
        "position": "高层次人才引进 / 专任教师 (理论经济学/应用经济学/财政税收)",
        "ddl": "招满即止 (常年考核)",
        "country": "中国",
        "links": [{"label": "官网直达", "url": "https://www.imufe.edu.cn/rczp.htm"}]
    },
    {
        "university": "内蒙古农业大学",
        "province": "内蒙古",
        "school": "经济管理学院",
        "position": "专任教学科研岗 (农林经济管理/应用经济/农村金融)",
        "ddl": "招满即止 (常年引进)",
        "country": "中国",
        "links": [{"label": "官网直达", "url": "https://em.imau.edu.cn/rczp.htm"}]
    },
    {
        "university": "赤峰学院",
        "province": "内蒙古",
        "school": "经济与管理学院",
        "position": "博士专任教师 (经济学/国际商务/金融)",
        "ddl": "招满即止 (最迟至 2026/12/31)",
        "country": "中国",
        "links": [{"label": "官网直达", "url": "https://www.cfxy.cn/rczp.htm"}]
    },

    # 甘肃
    {
        "university": "兰州大学",
        "province": "甘肃",
        "school": "经济学院",
        "position": "萃英学者 / 准聘教学科研岗 (理论经济学/应用经济学/数量经济)",
        "ddl": "招满即止 (常年受理，支持2027届提前签约)",
        "country": "中国",
        "links": [{"label": "官网直达", "url": "https://econ.lzu.edu.cn/rczp.htm"}]
    },
    {
        "university": "兰州财经大学",
        "province": "甘肃",
        "school": "经济学院 / 金融学院",
        "position": "全职引进优秀博士 / 专任教师 (理论经济学/应用经济学/统计学)",
        "ddl": "招满即止 (滚动考核)",
        "country": "中国",
        "links": [{"label": "官网直达", "url": "https://www.lzufe.edu.cn/rczp.htm"}]
    },
    {
        "university": "西北师范大学",
        "province": "甘肃",
        "school": "商学院",
        "position": "教学科研岗专任教师 (应用经济学/金融学/产业经济)",
        "ddl": "招满即止 (常年引进)",
        "country": "中国",
        "links": [{"label": "官网直达", "url": "https://bs.nwnu.edu.cn/rczp.htm"}]
    },
    {
        "university": "天水师范学院",
        "province": "甘肃",
        "school": "商学院",
        "position": "事业编制专任教师 (经济学/国际经济与贸易)",
        "ddl": "招满即止 (最迟至 2026/12/31)",
        "country": "中国",
        "links": [{"label": "官网直达", "url": "https://www.tsnu.edu.cn/rczp.htm"}]
    },

    # 新疆
    {
        "university": "新疆大学",
        "province": "新疆",
        "school": "经济与管理学院",
        "position": "天池英才 / 专任教师 (理论经济学/应用经济学/中亚经贸)",
        "ddl": "招满即止 (常年引进，支持2027届预签约)",
        "country": "中国",
        "links": [{"label": "官网直达", "url": "https://sem.xju.edu.cn/rczp.htm"}]
    },
    {
        "university": "新疆财经大学",
        "province": "新疆",
        "school": "经济学院 / 金融学院",
        "position": "优秀博士专任教师 (应用经济学/金融工程/统计学)",
        "ddl": "招满即止 (常年考核)",
        "country": "中国",
        "links": [{"label": "官网直达", "url": "https://www.xjufe.edu.cn/rczp.htm"}]
    },
    {
        "university": "石河子大学",
        "province": "新疆",
        "school": "经济与管理学院",
        "position": "专任教师 / 博士后 (农林经济管理/应用经济学/金融)",
        "ddl": "招满即止 (常年引进)",
        "country": "中国",
        "links": [{"label": "官网直达", "url": "https://sem.shzu.edu.cn/rczp.htm"}]
    },
    {
        "university": "塔里木大学",
        "province": "新疆",
        "school": "经济与管理学院",
        "position": "高层次博士专任教师 (经济学/区域经济/农业经济)",
        "ddl": "招满即止 (常年引进)",
        "country": "中国",
        "links": [{"label": "官网直达", "url": "https://em.taru.edu.cn/rczp.htm"}]
    },
    {
        "university": "喀什大学",
        "province": "新疆",
        "school": "经济与管理学院",
        "position": "专任教师 (经济学/国际经济与贸易/金融科技)",
        "ddl": "招满即止 (最迟至 2026/12/31)",
        "country": "中国",
        "links": [{"label": "官网直达", "url": "https://www.ksu.edu.cn/rczp.htm"}]
    },

    # 宁夏
    {
        "university": "宁夏大学",
        "province": "宁夏",
        "school": "经济管理学院",
        "position": "贺兰山学者 / 专任教师 (理论经济学/应用经济学/数字经济)",
        "ddl": "招满即止 (常年引进，支持2027届)",
        "country": "中国",
        "links": [{"label": "官网直达", "url": "https://jjgl.nxu.edu.cn/rczp.htm"}]
    },
    {
        "university": "北方民族大学",
        "province": "宁夏",
        "school": "经济学院 / 商学院",
        "position": "专任教学科研岗 (应用经济学/金融学/国际经济与贸易)",
        "ddl": "招满即止 (滚动考核)",
        "country": "中国",
        "links": [{"label": "官网直达", "url": "https://jjxy.nmu.edu.cn/rczp.htm"}]
    },

    # 青海
    {
        "university": "青海大学",
        "province": "青海",
        "school": "财经学院",
        "position": "教学科研岗专任教师 (应用经济学/生态经济/金融学)",
        "ddl": "招满即止 (常年引进，支持2027届)",
        "country": "中国",
        "links": [{"label": "官网直达", "url": "https://cjxy.qhu.edu.cn/rczp.htm"}]
    },
    {
        "university": "青海民族大学",
        "province": "青海",
        "school": "经济与管理学院",
        "position": "高层次人才引进 / 专任教师 (理论经济学/应用经济学/国际贸易)",
        "ddl": "招满即止 (滚动考核)",
        "country": "中国",
        "links": [{"label": "官网直达", "url": "https://em.qhmu.edu.cn/rczp.htm"}]
    },

    # 西藏
    {
        "university": "西藏大学",
        "province": "西藏",
        "school": "经济与管理学院",
        "position": "珠峰学者 / 专任教师 (理论经济学/高原经济/区域经济)",
        "ddl": "招满即止 (常年引进)",
        "country": "中国",
        "links": [{"label": "官网直达", "url": "https://www.utib.edu.cn/rczp.htm"}]
    },
    {
        "university": "西藏民族大学",
        "province": "西藏",
        "school": "管理学院 / 经管学科 (校址陕西咸阳)",
        "position": "博士专任教学科研岗 (应用经济学/民族经济/金融)",
        "ddl": "招满即止 (常年引进)",
        "country": "中国",
        "links": [{"label": "官网直达", "url": "https://www.xzmu.edu.cn/rczp.htm"}]
    },

    # 贵州扩充
    {
        "university": "贵州师范大学",
        "province": "贵州",
        "school": "经济与管理学院",
        "position": "专任教师 (理论经济学/应用经济学/统计)",
        "ddl": "招满即止 (常年引进)",
        "country": "中国",
        "links": [{"label": "官网直达", "url": "https://jgxy.gznu.edu.cn/rczp.htm"}]
    },
    {
        "university": "遵义师范学院",
        "province": "贵州",
        "school": "管理学院",
        "position": "全额事业编制专任教师 (经济学/国际经济与贸易)",
        "ddl": "招满即止 (最迟至 2026/12/31)",
        "country": "中国",
        "links": [{"label": "官网直达", "url": "https://www.zync.edu.cn/rczp.htm"}]
    },

    # 江苏扩充
    {
        "university": "南京审计大学",
        "province": "江苏",
        "school": "经济学院 / 金融学院",
        "position": "润泽学者 / 专任教学科研岗 (理论经济学/应用经济学/金融审计)",
        "ddl": "招满即止 (常年滚动，支持2027届提前考核)",
        "country": "中国",
        "links": [{"label": "官网直达", "url": "https://econ.nau.edu.cn/rczp.htm"}]
    },
    {
        "university": "江苏大学",
        "province": "江苏",
        "school": "财经学院",
        "position": "金山学者 / 专任教师 (应用经济学/产业经济/金融工程)",
        "ddl": "招满即止 (常年引进)",
        "country": "中国",
        "links": [{"label": "官网直达", "url": "https://finance.ujs.edu.cn/rczp.htm"}]
    },
    {
        "university": "扬州大学",
        "province": "江苏",
        "school": "商学院",
        "position": "特聘教授 / 青年骨干教师 (应用经济学/国际贸易/金融学)",
        "ddl": "招满即止 (滚动考核)",
        "country": "中国",
        "links": [{"label": "官网直达", "url": "https://business.yzu.edu.cn/rczp.htm"}]
    },
    {
        "university": "淮阴师范学院",
        "province": "江苏",
        "school": "经济与管理学院",
        "position": "博士专任教师 (经济学/金融学/区域经济)",
        "ddl": "招满即止 (最迟至 2026/12/31)",
        "country": "中国",
        "links": [{"label": "官网直达", "url": "https://jgxy.hytc.edu.cn/rczp.htm"}]
    },

    # 浙江扩充
    {
        "university": "温州大学",
        "province": "浙江",
        "school": "商学院",
        "position": "瓯江特聘教授 / 专任教师 (应用经济学/民营经济/金融学)",
        "ddl": "招满即止 (滚动考核)",
        "country": "中国",
        "links": [{"label": "官网直达", "url": "https://business.wzu.edu.cn/rczp.htm"}]
    },
    {
        "university": "湖州师范学院",
        "province": "浙江",
        "school": "经济管理学院",
        "position": "专任教师 (经济学/国际经济与贸易/绿色金融)",
        "ddl": "招满即止 (常年引进)",
        "country": "中国",
        "links": [{"label": "官网直达", "url": "https://em.zjhu.edu.cn/rczp.htm"}]
    },

    # 福建扩充
    {
        "university": "华侨大学",
        "province": "福建",
        "school": "经济与金融学院",
        "position": "专任教师 / 青年拔尖人才 (应用经济学/数量经济/金融工程)",
        "ddl": "招满即止 (常年引进，支持2027届)",
        "country": "中国",
        "links": [{"label": "官网直达", "url": "https://ef.hqu.edu.cn/rczp.htm"}]
    },
    {
        "university": "福建师范大学",
        "province": "福建",
        "school": "经济学院",
        "position": "宝琛学者 / 专任教师 (理论经济学/应用经济学/政治经济学)",
        "ddl": "招满即止 (滚动考核)",
        "country": "中国",
        "links": [{"label": "官网直达", "url": "https://jjxy.fjnu.edu.cn/rczp.htm"}]
    },
    {
        "university": "集美大学",
        "province": "福建",
        "school": "财经学院",
        "position": "教学科研岗教师 (应用经济学/海洋经济/航运金融)",
        "ddl": "招满即止 (常年引进)",
        "country": "中国",
        "links": [{"label": "官网直达", "url": "https://cjxy.jmu.edu.cn/rczp.htm"}]
    },

    # 东北扩充 (吉林 & 黑龙江)
    {
        "university": "东北师范大学",
        "province": "吉林",
        "school": "经济与管理学院",
        "position": "东师学者 / 专任教师 (理论经济学/应用经济学/统计)",
        "ddl": "招满即止 (滚动考核)",
        "country": "中国",
        "links": [{"label": "官网直达", "url": "https://econ.nenu.edu.cn/rczp.htm"}]
    },
    {
        "university": "东北林业大学",
        "province": "黑龙江",
        "school": "经济管理学院",
        "position": "成栋学者 / 专任教师 (农林经济管理/应用经济学/金融)",
        "ddl": "招满即止 (常年受理)",
        "country": "中国",
        "links": [{"label": "官网直达", "url": "https://cem.nefu.edu.cn/rczp.htm"}]
    }
]

added = 0
for item in new_provincial_entries:
    # check exists
    if not any(m['university'] == item['university'] and m.get('school') == item.get('school') for m in master_jobs):
        master_jobs.append(item)
        added += 1

print(f"Added {added} new provincial jobs! Total now: {len(master_jobs)}")

with open('/Users/chloe/.gemini/antigravity/scratch/econ_jobs_portal/master_jobs_data.json', 'w', encoding='utf-8') as f:
    json.dump(master_jobs, f, ensure_ascii=False, indent=2)

print("Saved updated master_jobs_data.json!")
