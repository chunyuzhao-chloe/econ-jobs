import json
import re

with open('/Users/chloe/.gemini/antigravity/scratch/econ_jobs_portal/master_jobs_data.json', 'r', encoding='utf-8') as f:
    jobs = json.load(f)

# Comprehensive root domain dictionary
OFFICIAL_HOME_DOMAINS = {
    "重庆工商大学": "https://www.ctbu.edu.cn/",
    "安徽财经大学": "https://www.aufe.edu.cn/",
    "山东航空学院 (原滨州学院)": "https://www.bzu.edu.cn/",
    "山东航空学院": "https://www.bzu.edu.cn/",
    "河南财政金融学院": "https://www.hafu.edu.cn/",
    "南阳师范学院": "https://www.nynu.edu.cn/",
    "河北金融学院": "https://www.hbfu.edu.cn/",
    "安徽大学": "https://www.ahu.edu.cn/",
    "铜陵学院": "https://www.tlu.edu.cn/",
    "对外经济贸易大学": "http://www.uibe.edu.cn/",
    "香港科技大学": "https://www.hkust.edu.hk/",
    "香港科技大学 (广州)": "https://www.hkust-gz.edu.cn/",
    "香港中文大学（深圳）": "https://www.cuhk.edu.cn/",
    "南方科技大学": "https://www.sustech.edu.cn/",
    "中央财经大学": "http://www.cufe.edu.cn/",
    "西南财经大学": "https://www.swufe.edu.cn/",
    "中南财经政法大学": "http://www.zuel.edu.cn/",
    "东北财经大学": "https://www.dufe.edu.cn/",
    "江西财经大学": "https://www.jxufe.edu.cn/",
    "首都经济贸易大学": "https://www.cueb.edu.cn/",
    "华东师范大学": "https://www.ecnu.edu.cn/",
    "华东理工大学": "https://www.ecust.edu.cn/",
    "上海大学": "https://www.shu.edu.cn/",
    "上海财经大学": "https://www.sufe.edu.cn/",
    "上海纽约大学": "https://shanghai.nyu.edu/",
    "宁波诺丁汉大学": "https://www.nottingham.edu.cn/",
    "西交利物浦大学": "https://www.xjtlu.edu.cn/",
    "昆山杜克大学": "https://dukekunshan.edu.cn/",
    "温州肯恩大学": "https://www.wku.edu.cn/",
    "北京师范大学-香港浸会大学联合国际学院": "https://www.uic.edu.cn/",
    "中国科学院": "https://www.cas.cn/",
    "中国社会科学院": "http://www.cass.cn/",
    "中欧国际工商学院": "https://www.ceibs.edu/",
    "长江商学院": "https://www.ckgsb.edu.cn/",
    "温州商学院": "https://www.wzbc.edu.cn/",
    "东华大学": "https://www.dhu.edu.cn/",
    "合肥工业大学": "http://www.hfut.edu.cn/",
    "中国科学技术大学": "https://www.ustc.edu.cn/",
    "南京大学": "https://www.nju.edu.cn/",
    "东南大学": "https://www.seu.edu.cn/",
    "浙江大学": "https://www.zju.edu.cn/",
    "武汉大学": "https://www.whu.edu.cn/",
    "华中科技大学": "https://www.hust.edu.cn/",
    "中南大学": "https://www.csu.edu.cn/",
    "湖南大学": "https://www.hnu.edu.cn/",
    "四川大学": "https://www.scu.edu.cn/",
    "电子科技大学": "https://www.uestc.edu.cn/",
    "西南交通大学": "https://www.swjtu.edu.cn/",
    "西北工业大学": "https://www.nwpu.edu.cn/",
    "西安电子科技大学": "https://www.xidian.edu.cn/",
    "长安大学": "https://www.chd.edu.cn/",
    "大连理工大学": "https://www.dlut.edu.cn/",
    "东北大学": "https://www.neu.edu.cn/",
    "辽宁大学": "https://www.lnu.edu.cn/",
    "哈尔滨工业大学": "http://www.hit.edu.cn/",
    "哈尔滨工程大学": "http://www.hrbeu.edu.cn/",
    "兰州大学": "https://www.lzu.edu.cn/",
    "郑州大学": "https://www.zzu.edu.cn/",
    "河南大学": "https://www.henu.edu.cn/",
    "河北大学": "https://www.hbu.edu.cn/",
    "南昌大学": "https://www.ncu.edu.cn/",
    "福州大学": "https://www.fzu.edu.cn/",
    "厦门大学": "https://www.xmu.edu.cn/",
    "贵州大学": "https://www.gzu.edu.cn/",
    "云南大学": "https://www.ynu.edu.cn/",
    "内蒙古大学": "https://www.imu.edu.cn/",
    "新疆大学": "https://www.xju.edu.cn/",
    "宁夏大学": "https://www.nxu.edu.cn/",
    "青海大学": "https://www.qhu.edu.cn/",
    "西藏大学": "https://www.utib.edu.cn/",
    "九江学院": "https://www.jju.edu.cn/",
    "常州大学": "https://www.cczu.edu.cn/",
    "嘉兴大学": "https://www.zjxu.edu.cn/",
    "中南民族大学": "https://www.scuec.edu.cn/",
    "杭州电子科技大学": "https://www.hdu.edu.cn/",
    "北京工商大学": "https://www.btbu.edu.cn/",
    "华北电力大学": "https://www.ncepu.edu.cn/",
    "闽江学院": "https://www.mju.edu.cn/",
    "福建商学院": "https://www.fjbu.edu.cn/"
}

# Overseas institutional websites
OVERSEAS_DOMAINS = {
    "多伦多大学": "https://www.utoronto.ca/",
    "多伦多大学 (University of Toronto)": "https://www.utoronto.ca/",
    "麦吉尔大学": "https://www.mcgill.ca/",
    "麦吉尔大学 (McGill University)": "https://www.mcgill.ca/",
    "英属哥伦比亚大学": "https://www.ubc.ca/",
    "英属哥伦比亚大学 (UBC)": "https://www.ubc.ca/",
    "西安大略大学": "https://www.uwo.ca/",
    "西安大略大学 (Western University)": "https://www.uwo.ca/",
    "女王大学": "https://www.queensu.ca/",
    "女王大学 (Queen's University)": "https://www.queensu.ca/",
    "蒙特利尔高等商学院": "https://www.hec.ca/",
    "蒙特利尔高等商学院 (HEC Montreal)": "https://www.hec.ca/",
    "阿尔伯塔大学": "https://www.ualberta.ca/",
    "卡尔加里大学": "https://www.ucalgary.ca/",
    "西蒙菲莎大学": "https://www.sfu.ca/",
    "戴尔豪斯大学": "https://www.dal.ca/",
    "劳里埃大学": "https://www.wlu.ca/",
    "加拿大央行": "https://www.bankofcanada.ca/",
    "墨尔本大学": "https://www.unimelb.edu.au/",
    "墨尔本大学 (University of Melbourne)": "https://www.unimelb.edu.au/",
    "悉尼大学": "https://www.sydney.edu.au/",
    "悉尼大学 (University of Sydney)": "https://www.sydney.edu.au/",
    "澳大利亚国立大学": "https://www.anu.edu.au/",
    "澳大利亚国立大学 (ANU)": "https://www.anu.edu.au/",
    "新南威尔士大学": "https://www.unsw.edu.au/",
    "新南威尔士大学 (UNSW)": "https://www.unsw.edu.au/",
    "莫纳什大学": "https://www.monash.edu/",
    "莫纳什大学 (Monash University)": "https://www.monash.edu/",
    "昆士兰大学": "https://www.uq.edu.au/",
    "昆士兰大学 (University of Queensland)": "https://www.uq.edu.au/",
    "西澳大学": "https://www.uwa.edu.au/",
    "西澳大学 (University of Western Australia)": "https://www.uwa.edu.au/",
    "阿德莱德大学": "https://www.adelaide.edu.au/",
    "阿德莱德大学 (University of Adelaide)": "https://www.adelaide.edu.au/",
    "悉尼科技大学": "https://www.uts.edu.au/",
    "悉尼科技大学 (UTS)": "https://www.uts.edu.au/",
    "迪肯大学": "https://www.deakin.edu.au/",
    "澳大利亚储备银行": "https://www.rba.gov.au/",
    "美国国家经济研究局": "https://www.nber.org/",
    "美国国家经济研究局 (NBER 项目)": "https://www.nber.org/",
    "香港金融管理局": "https://www.hkma.gov.hk/",
    "Uber 优步科技": "https://www.uber.com/",
    "CRA 咨询公司": "https://www.crai.com/",
    "阿瑟咨询": "https://www.adlittle.com/"
}

ALL_DOMAINS = {**OFFICIAL_HOME_DOMAINS, **OVERSEAS_DOMAINS}

cleaned = 0
for j in jobs:
    uni = j.get('university', '').strip()
    clean_uni = re.sub(r'\(.*?\)|（.*?）', '', uni).strip()
    
    # Check if college_url is bad or baidu
    cu = j.get('college_url', '')
    if 'baidu.com' in cu or not cu or 'gaoxiaojob' in cu:
        # Match from ALL_DOMAINS
        target_domain = None
        if uni in ALL_DOMAINS:
            target_domain = ALL_DOMAINS[uni]
        elif clean_uni in ALL_DOMAINS:
            target_domain = ALL_DOMAINS[clean_uni]
        else:
            for k, v in ALL_DOMAINS.items():
                if clean_uni in k or k in clean_uni:
                    target_domain = v
                    break
                    
        if target_domain:
            j['college_url'] = target_domain
            cleaned += 1
            
    # Clean announcement_links
    new_ann = []
    for l in j.get('announcement_links', []):
        u = l.get('url', '')
        if 'baidu.com' not in u and 'gaoxiaojob' not in u:
            new_ann.append(l)
    if not new_ann:
        new_ann.append({"label": "人事处/招聘主页", "url": j.get('college_url', 'https://www.moe.gov.cn/')})
    j['announcement_links'] = new_ann

print(f"Replaced {cleaned} bad baidu links with official root domains!")

with open('/Users/chloe/.gemini/antigravity/scratch/econ_jobs_portal/master_jobs_data.json', 'w', encoding='utf-8') as f:
    json.dump(jobs, f, ensure_ascii=False, indent=2)

print("Saved clean master_jobs_data.json!")
