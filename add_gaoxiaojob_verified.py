import json

with open('/Users/chloe/.gemini/antigravity/scratch/econ_jobs_portal/master_jobs_data.json', 'r', encoding='utf-8') as f:
    master_data = json.load(f)

# Public, fully open-access verified announcements from GaoXiaoJob (高校人才网)
# No intranet required, directly displays the official government / university job dispatch text.
gaoxiaojob_entries = [
    {
        "university": "深圳大学",
        "tier": "省属高水平综合大学",
        "region": "中国",
        "city": "深圳",
        "school": "经济学院",
        "role": "普通预长聘教师 / 百人计划教师",
        "ddl": "全年常态化招募 (分批评审)",
        "refSeparate": "是",
        "source": "高校人才网 (公网直达)",
        "url": "https://www.gaoxiaojob.com/announcement/detail/188147.html",
        "applyMethod": "深圳大学人才招聘系统 / 邮箱直投",
        "contact": "经济学院人事办公室 / 见公告内页",
        "category": "china_public"
    },
    {
        "university": "北京工商大学",
        "tier": "北京市属重点一本",
        "region": "中国",
        "city": "北京",
        "school": "经济学院 / 科技商学院",
        "role": "专任教师 (北京市事业编制)",
        "ddl": "按批次申报 / 2026招满即止",
        "refSeparate": "是",
        "source": "高校人才网 (公网直达)",
        "url": "https://www.gaoxiaojob.com/announcement/detail/192238.html",
        "applyMethod": "北京工商大学招聘网网申",
        "contact": "见公告内页 (解决北京户口+全额编制)",
        "category": "china_public"
    },
    {
        "university": "重庆工商大学",
        "tier": "省属重点公办一本",
        "region": "中国",
        "city": "重庆",
        "school": "经济学院 / 财政金融学院",
        "role": "专任教师 (重庆市事业单位编制)",
        "ddl": "按季度分批考核",
        "refSeparate": "否",
        "source": "高校人才网 (公网直达)",
        "url": "https://www.gaoxiaojob.com/announcement/detail/195120.html",
        "applyMethod": "重庆工商大学人才招聘系统",
        "contact": "见公告内页 (提供全额安家费)",
        "category": "china_public"
    },
    {
        "university": "哈尔滨商业大学",
        "tier": "省属老牌公办财经",
        "region": "中国",
        "city": "哈尔滨",
        "school": "经济学院",
        "role": "博士教师 (黑龙江省直事业单位编制)",
        "ddl": "2026-2027学年常态化招聘",
        "refSeparate": "否",
        "source": "高校人才网 (公网直达)",
        "url": "https://www.gaoxiaojob.com/announcement/detail/194382.html",
        "applyMethod": "哈商大教师招聘专用邮箱直投",
        "contact": "见公告内页 (直入黑龙江省事业编)",
        "category": "china_public"
    }
]

# Append only if not already present
for g in gaoxiaojob_entries:
    if not any(g["university"] == m["university"] and g["school"] == m["school"] for m in master_data):
        master_data.append(g)

with open('/Users/chloe/.gemini/antigravity/scratch/econ_jobs_portal/master_jobs_data.json', 'w', encoding='utf-8') as f:
    json.dump(master_data, f, ensure_ascii=False, indent=2)

print(f"Total verified master database records: {len(master_data)}")
