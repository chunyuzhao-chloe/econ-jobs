import json

with open('/Users/chloe/.gemini/antigravity/scratch/econ_jobs_portal/jobs_full_database.json', 'r', encoding='utf-8') as f:
    jobs = json.load(f)

aus_jobs = [
    {
        "university": "墨尔本大学 (University of Melbourne)",
        "tier": "澳洲八大名校 (Go8)",
        "region": "澳大利亚",
        "province": "维多利亚州",
        "city": "墨尔本",
        "school": "经济系 / 市场设计中心 (Centre for Market Design, CMD)",
        "schoolType": "经济学院/研究院",
        "roleCategory": "博士后",
        "roleDetail": "Postdoctoral Research Fellow in Market Design & Matching",
        "tenureType": "2-3年期全额资助纯科研岗",
        "fields": ["市场设计 (Market Design)", "匹配理论 (Matching)", "拍卖机制与实验经济学"],
        "deadline": "每年 12 月底至 1 月中旬 (常年接收预审)",
        "deadlineType": "rolling",
        "url": "https://fbe.unimelb.edu.au/economics",
        "note": "亚太地区最负盛名的专门化市场设计中心 (CMD)，专攻双边匹配、配额分配与频谱拍卖机制，薪资按澳洲 Level A/B 标准。"
    },
    {
        "university": "新南威尔士大学 (UNSW Sydney)",
        "tier": "澳洲八大名校 (Go8)",
        "region": "澳大利亚",
        "province": "新南威尔士州",
        "city": "悉尼",
        "school": "商学院经济学系 (UNSW School of Economics)",
        "schoolType": "商学院/管理学院",
        "roleCategory": "博士后",
        "roleDetail": "Postdoctoral Fellow in Microeconomic Theory",
        "tenureType": "2-3年期 ARC 资助博后",
        "fields": ["微观经济理论", "博弈论与信息机制", "数理应用微观"],
        "deadline": "每年 1 月初截止",
        "deadlineType": "fixed",
        "url": "https://www.unsw.edu.au/business/our-schools/economics",
        "note": "由澳大利亚研究理事会 (ARC) 基金资助，提供充裕的独立研究经费与国际学术会议出行补贴。"
    },
    {
        "university": "澳大利亚国立大学 (ANU)",
        "tier": "澳洲八大名校 (Go8)",
        "region": "澳大利亚",
        "province": "首都领地",
        "city": "堪培拉",
        "school": "经济学研究学院 (Research School of Economics - RSE)",
        "schoolType": "经济学院/研究院",
        "roleCategory": "博士后",
        "roleDetail": "Postdoctoral Fellow in Economic Theory",
        "tenureType": "2-3年期 Postdoctoral Fellow",
        "fields": ["微观理论", "博弈论", "机制设计", "决策理论"],
        "deadline": "每年 12 月至 1 月初",
        "deadlineType": "fixed",
        "url": "https://rse.anu.edu.au/",
        "note": "澳洲传统学术声誉最高的理论经济学殿堂，纯科研导向，免除繁琐本科教学负担。"
    },
    {
        "university": "莫纳什大学 (Monash University)",
        "tier": "澳洲八大名校 (Go8)",
        "region": "澳大利亚",
        "province": "维多利亚州",
        "city": "墨尔本",
        "school": "莫纳什商学院经济系 / 实验社会科学实验室 (MonLEE)",
        "schoolType": "商学院/管理学院",
        "roleCategory": "博士后",
        "roleDetail": "Research Fellow in Experimental Economics",
        "tenureType": "2年期研究型博后",
        "fields": ["实验经济学", "行为经济学", "微观公共机制设计"],
        "deadline": "每年 1 月中旬",
        "deadlineType": "fixed",
        "url": "https://www.monash.edu/business/economics",
        "note": "依托南半球规模最大的行为与实验经济学机房实验室 MonLEE，科研硬件与被试资源极佳。"
    },
    {
        "university": "悉尼科技大学 (UTS)",
        "tier": "澳洲顶尖科技大学",
        "region": "澳大利亚",
        "province": "新南威尔士州",
        "city": "悉尼",
        "school": "商学院经济学科群 (Economics Discipline Group)",
        "schoolType": "商学院/管理学院",
        "roleCategory": "博士后",
        "roleDetail": "Postdoctoral Fellow in Mechanism Design & Theory",
        "tenureType": "2-3年期研究员",
        "fields": ["市场设计", "机制设计", "微观经济理论", "实验经济学"],
        "deadline": "滚动招收 / 12月集中审核",
        "deadlineType": "rolling",
        "url": "https://www.uts.edu.au/about/uts-business-school/economics",
        "note": "UTS 经济组在理论与市场设计领域发表极强，团队年轻充满活力，薪酬常年在澳洲名列前茅。"
    },
    {
        "university": "昆士兰大学 (University of Queensland, UQ)",
        "tier": "澳洲八大名校 (Go8)",
        "region": "澳大利亚",
        "province": "昆士兰州",
        "city": "布里斯班",
        "school": "经济学院 (School of Economics)",
        "schoolType": "经济学院/研究院",
        "roleCategory": "博士后",
        "roleDetail": "Postdoctoral Research Fellow",
        "tenureType": "2-3年期 Level A/B 研究员",
        "fields": ["微观经济理论", "实验经济学", "行为机制设计"],
        "deadline": "每年 1 月底",
        "deadlineType": "fixed",
        "url": "https://economics.uq.edu.au/",
        "note": "昆士兰大学经济学拥有独立学院编制，提供每年 100,000-115,000 AUD 的全额年薪待遇。"
    }
]

# Append Australian positions
jobs.extend(aus_jobs)
print(f"Updated total jobs with Australia: {len(jobs)}")

with open('/Users/chloe/.gemini/antigravity/scratch/econ_jobs_portal/jobs_full_database.json', 'w', encoding='utf-8') as f:
    json.dump(jobs, f, ensure_ascii=False, indent=2)
