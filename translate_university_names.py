import json

with open('/Users/chloe/.gemini/antigravity/scratch/econ_jobs_portal/master_jobs_data.json', 'r', encoding='utf-8') as f:
    jobs = json.load(f)

# Comprehensive Name Translation Mapping
NAME_MAP = {
    # 中国机构
    "Capital University of Economics and Business": "首都经济贸易大学",
    "Central University of Finance and Economics": "中央财经大学",
    "Cheung Kong Graduate School of Business": "长江商学院 (CKGSB)",
    "China Europe International Business School": "中欧国际工商学院 (CEIBS)",
    "Chinese Academy of Sciences (CAS)": "中国科学院 (CAS)",
    "Dongbei University of Finance and Economics": "东北财经大学",
    "Dongbei University of Finance and Economics (DUFE)": "东北财经大学 (DUFE)",
    "Donghua University": "东华大学",
    "Duke Kunshan University": "昆山杜克大学",
    "East China University of Science and Technology": "华东理工大学",
    "East China Normal University": "华东师范大学",
    "School of Economics and Management, East China Normal University": "华东师范大学经管学院",
    "Fudan University": "复旦大学",
    "Hong Kong Monetary Authority": "香港金融管理局 (HKMA)",
    "Huazhong University of Science and Technology": "华中科技大学",
    "Hunan University": "湖南大学",
    "Jinan University": "暨南大学",
    "Liaoning University": "辽宁大学",
    "Nanjing University": "南京大学",
    "Nankai University": "南开大学",
    "New York University Shanghai": "纽约大学上海分校 (上纽大)",
    "Nottingham University Business School China (NUBS China)": "宁波诺丁汉大学商学院",
    "Peking University": "北京大学",
    "Peking University HSBC Business School": "北京大学汇丰商学院",
    "Renmin University of China": "中国人民大学",
    "Renmin University of China-Department of Public Finance": "中国人民大学财政金融学院",
    "School of International Trade and Economics, UIBE": "对外经济贸易大学 (国际经贸学院)",
    "Shanghai Jiao Tong University": "上海交通大学",
    "Shanghai University": "上海大学",
    "Shanghai University of Finance and Economics": "上海财经大学",
    "Shanghai University of Finance and Economics (SUFE)": "上海财经大学 (SUFE)",
    "Sichuan University": "四川大学",
    "Southwestern University of Finance and Economics": "西南财经大学",
    "Dalhousie University": "戴尔豪斯大学 (经济学教学岗)",
    
    # 加拿大机构
    "University of Toronto": "多伦多大学 (University of Toronto)",
    "McGill University": "麦吉尔大学 (McGill University)",
    "The University of British Columbia": "英属哥伦比亚大学 (UBC)",
    "Queen's University": "女王大学 (Queen's University)",
    "University of Alberta": "阿尔伯塔大学 (University of Alberta)",
    "University of Calgary": "卡尔加里大学 (University of Calgary)",
    "Simon Fraser University": "西蒙菲莎大学 (Simon Fraser University)",
    "HEC Montreal": "蒙特利尔高等商学院 (HEC Montreal)",
    "Bank of Canada": "加拿大央行 (Bank of Canada)",
    "Wilfrid Laurier University": "劳里埃大学 (Wilfrid Laurier University)",
    "Analysis Group": "阿瑟咨询 (Analysis Group 加拿大分支)",
    "Charles River Associates": "CRA 咨询公司 (加拿大分支)",
    "National Bureau of Economic Research": "美国国家经济研究局 (NBER 项目)",
    "Uber Technologies, Inc.": "Uber 优步科技 (经济学研究员)",
    
    # 澳大利亚机构
    "Australian National University": "澳大利亚国立大学 (ANU)",
    "University of Melbourne": "墨尔本大学 (University of Melbourne)",
    "UNSW Sydney": "新南威尔士大学 (UNSW Sydney)",
    "The University of Queensland": "昆士兰大学 (UQ)",
    "Deakin University": "迪肯大学 (Deakin University)",
    "Reserve Bank of Australia": "澳大利亚储备银行 (RBA 澳洲联储)"
}

changed = 0
for j in jobs:
    orig = j.get("university", "")
    for eng, chn in NAME_MAP.items():
        if orig == eng or orig.startswith(eng):
            j["university"] = chn
            changed += 1
            break

print(f"Successfully converted {changed} university names to clean Chinese names!")

with open('/Users/chloe/.gemini/antigravity/scratch/econ_jobs_portal/master_jobs_data.json', 'w', encoding='utf-8') as f:
    json.dump(jobs, f, ensure_ascii=False, indent=2)

