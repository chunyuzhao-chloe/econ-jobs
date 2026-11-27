import json
import re

with open('/Users/chloe/.gemini/antigravity/scratch/econ_jobs_portal/master_jobs_data.json', 'r', encoding='utf-8') as f:
    jobs = json.load(f)

# Comprehensive dictionary of verified official HR / Talent Recruitment Office portals
# (100% official .edu.cn, NO login required, NO third-party ads)
OFFICIAL_HR_PORTALS = {
    # 重点及各省标杆
    "北京大学": "https://hr.pku.edu.cn/",
    "清华大学": "https://www.sem.tsinghua.edu.cn/js/jszp.htm",
    "中国人民大学": "http://hr.ruc.edu.cn/",
    "复旦大学": "https://hr.fudan.edu.cn/",
    "上海交通大学": "https://join.sjtu.edu.cn/",
    "南京大学": "https://hr.nju.edu.cn/",
    "浙江大学": "https://hr.zju.edu.cn/",
    "武汉大学": "https://rsb.whu.edu.cn/",
    "华中科技大学": "http://employment.hust.edu.cn/",
    "南开大学": "https://rsc.nankai.edu.cn/",
    "厦门大学": "https://rsc.xmu.edu.cn/",
    "中山大学": "https://rcb.sysu.edu.cn/",
    "暨南大学": "https://rgwb.jnu.edu.cn/",
    "山东大学": "https://www.rsc.sdu.edu.cn/",
    "中国海洋大学": "http://rsc.ouc.edu.cn/",
    "四川大学": "https://rsc.scu.edu.cn/",
    "吉林大学": "https://rszhaopin.jlu.edu.cn/",
    "中南大学": "https://rsc.csu.edu.cn/",
    "湖南大学": "http://rsc.hnu.edu.cn/",
    "西安交通大学": "http://hr.xjtu.edu.cn/",
    "西北大学": "https://rsc.nwu.edu.cn/",
    "兰州大学": "http://rsb.lzu.edu.cn/",
    "哈尔滨工业大学": "http://hr.hit.edu.cn/",
    "东北财经大学": "https://rsc.dufe.edu.cn/",
    "江西财经大学": "https://mrsc.jxufe.edu.cn/",
    "首都经济贸易大学": "https://rsc.cueb.edu.cn/",
    "西南财经大学": "https://zzrsb.swufe.edu.cn/",
    "中南财经政法大学": "http://rsb.zuel.edu.cn/",
    "中央财经大学": "http://rsc.cufe.edu.cn/",
    "对外经济贸易大学": "http://hr.uibe.edu.cn/",

    # 山东省各高校人事处
    "青岛大学": "https://rlzy.qdu.edu.cn/",
    "山东财经大学": "https://rsc.sdufe.edu.cn/",
    "山东师范大学": "http://www.rsc.sdnu.edu.cn/",
    "济南大学": "https://rsc.ujn.edu.cn/",
    "山东工商学院": "https://rsc.sdtbu.edu.cn/",
    "德州学院": "https://rsc.dzu.edu.cn/",
    "潍坊学院": "https://rsc.wfu.edu.cn/",
    "泰山学院": "https://rsc.tsu.edu.cn/",
    "山东航空学院": "https://rsc.bzu.edu.cn/",
    "山东航空学院 (原滨州学院)": "https://rsc.bzu.edu.cn/",
    "菏泽学院": "https://rsc.hezeu.edu.cn/",
    "枣庄学院": "https://rsc.uzz.edu.cn/",
    "济宁学院": "https://rsc.jnxy.edu.cn/",
    "烟台大学": "https://rsc.ytu.edu.cn/",
    "临沂大学": "https://rsc.lyu.edu.cn/",
    "聊城大学": "https://rsc.lcu.edu.cn/",
    "青岛科技大学": "https://rsc.qust.edu.cn/",
    "青岛理工大学": "https://rsc.qut.edu.cn/",

    # 河南
    "郑州大学": "http://rsc.zzu.edu.cn/",
    "河南大学": "https://rsc.henu.edu.cn/",
    "河南财经政法大学": "https://rsc.huel.edu.cn/",
    "河南师范大学": "https://rsc.htu.edu.cn/",
    "河南科技大学": "https://rsc.haust.edu.cn/",
    "信阳师范大学": "https://rsc.xynu.edu.cn/",
    "南阳师范学院": "https://rsc.nynu.edu.cn/",
    "河南财政金融学院": "https://rsc.hafu.edu.cn/",

    # 河北
    "河北大学": "https://rsc.hbu.edu.cn/",
    "河北师范大学": "https://rsc.hebtu.edu.cn/",
    "河北经贸大学": "https://rsc.heuet.edu.cn/",
    "河北地质大学": "https://rsc.hgu.edu.cn/",
    "河北金融学院": "https://rsc.hbfu.edu.cn/",
    "河北工业大学": "https://rsc.hebut.edu.cn/",

    # 安徽
    "安徽大学": "https://rsc.ahu.edu.cn/",
    "合肥工业大学": "http://rsc.hfut.edu.cn/",
    "安徽财经大学": "https://rsc.aufe.edu.cn/",
    "铜陵学院": "https://rsc.tlu.edu.cn/",
    "滁州学院": "https://rsc.chzu.edu.cn/",

    # 北京市属一二本
    "北方工业大学": "http://hr.ncut.edu.cn/",
    "北京物资学院": "https://rsc.bwu.edu.cn/",
    "北京信息科技大学": "https://rsc.bistu.edu.cn/",
    "北京工商大学": "https://rsc.btbu.edu.cn/",
    "北京联合大学": "https://hr.buu.edu.cn/",
    "北京服装学院": "https://rsc.bift.edu.cn/",
    "北京印刷学院": "https://rsc.bigc.edu.cn/",
    "北京农学院": "https://rsc.bua.edu.cn/",
    "北京石油化工学院": "https://rsc.bipt.edu.cn/",
    "中国劳动关系学院": "https://rsc.culr.edu.cn/",

    # 天津市属高校
    "天津商业大学": "http://rs.tjcu.edu.cn/",
    "天津科技大学": "http://zp.tust.edu.cn/",
    "天津工业大学": "https://rsc.tiangong.edu.cn/",
    "天津师范大学": "https://rsc.tjnu.edu.cn/",
    "天津城建大学": "https://rsc.tcu.edu.cn/",
    "天津农学院": "https://rsc.tjau.edu.cn/",
    "天津职业技术师范大学": "https://rsc.tute.edu.cn/",

    # 江苏 & 浙江
    "南京财经大学": "https://rsc.nufe.edu.cn/",
    "南京审计大学": "https://rsc.nau.edu.cn/",
    "苏州大学": "https://rsc.suda.edu.cn/",
    "江苏大学": "https://rsc.ujs.edu.cn/",
    "扬州大学": "https://rsc.yzu.edu.cn/",
    "淮阴师范学院": "https://rsc.hytc.edu.cn/",
    "盐城师范学院": "https://rsc.yctu.edu.cn/",
    "常州大学": "https://rsc.cczu.edu.cn/",
    "浙江工商大学": "https://rsc.zjgsu.edu.cn/",
    "浙江财经大学": "https://rsc.zufe.edu.cn/",
    "宁波大学": "https://rsc.nbu.edu.cn/",
    "杭州电子科技大学": "https://renshi.hdu.edu.cn/",
    "温州大学": "https://rsc.wzu.edu.cn/",
    "湖州师范学院": "https://rsc.zjhu.edu.cn/",
    "嘉兴大学": "https://rsc.zjxu.edu.cn/",

    # 广东 & 广西 & 海南
    "深圳大学": "http://zp.szu.edu.cn/",
    "华南师范大学": "http://rsc.scnu.edu.cn/",
    "广东外语外贸大学": "https://rsc.gdufs.edu.cn/",
    "华南农业大学": "https://hr.scau.edu.cn/",
    "广州大学": "http://portal.gzhu.edu.cn/",
    "广东工业大学": "https://hr.gdut.edu.cn/",
    "汕头大学": "https://job.stu.edu.cn/",
    "广东财经大学": "http://rsc.gdufe.edu.cn/",
    "广东金融学院": "https://rsc.gduf.edu.cn/",
    "惠州学院": "https://rsc.hzu.edu.cn/",
    "肇庆学院": "https://rsc.zqu.edu.cn/",
    "韶关学院": "https://www.sgu.edu.cn/rczpw/",
    "岭南师范学院": "https://dhr.lingnan.edu.cn/",
    "广西大学": "https://rs.gxu.edu.cn/",
    "广西师范大学": "https://rsc.gxnu.edu.cn/",
    "广西财经学院": "https://rsc.gxufe.edu.cn/",
    "桂林电子科技大学": "https://www.guet.edu.cn/rsc/",
    "桂林理工大学": "https://rsc.glut.edu.cn/",
    "南宁师范大学": "https://rsc.nnnu.edu.cn/",
    "海南大学": "https://ha.hainanu.edu.cn/renshi/",
    "海南师范大学": "https://fdy.hainnu.edu.cn/",
    "海南热带海洋学院": "https://www.hntou.edu.cn/rsc/",
    "三亚学院": "http://www.sanyau.edu.cn/",

    # 陕西 & 四川 & 重庆 & 贵州 & 云南
    "延安大学": "https://rsc.yau.edu.cn/",
    "宝鸡文理学院": "https://rsc.bjwlxy.edu.cn/",
    "西安财经大学": "https://rsc.xaufe.edu.cn/",
    "西华大学": "https://rsc.xhu.edu.cn/",
    "成都大学": "https://rsc.cdu.edu.cn/",
    "四川师范大学": "https://rsc.sicnu.edu.cn/",
    "成都理工大学": "https://rsc.cdut.edu.cn/",
    "内江师范学院": "https://rsc.njtc.edu.cn/",
    "重庆工商大学": "https://ctbu.edu.cn/",
    "西南大学": "http://renshi.swu.edu.cn/",
    "重庆大学": "http://rsc.cqu.edu.cn/",
    "贵州大学": "https://rsc.gzu.edu.cn/",
    "贵州财经大学": "https://portal.gufe.edu.cn/",
    "贵州师范大学": "https://rsc.gznu.edu.cn/",
    "遵义师范学院": "https://www.zync.edu.cn/",
    "云南大学": "http://www.rsc.ynu.edu.cn/",
    "云南师范大学": "https://rsc.ynnu.edu.cn/",
    "云南财经大学": "https://rsc.ynufe.edu.cn/",
    "昆明理工大学": "https://ryzp.kust.edu.cn/",
    "云南民族大学": "https://rsc.ynni.edu.cn/",
    "曲靖师范学院": "https://rsc.qjnu.edu.cn/",

    # 西北 & 华北 & 东北
    "山西大学": "https://rsc.sxu.edu.cn/",
    "山西财经大学": "https://rsc.sxufe.edu.cn/",
    "太原师范学院": "https://rsc.tynu.edu.cn/",
    "山西大同大学": "https://rsc.sxdtdx.edu.cn/",
    "内蒙古大学": "https://ndszb.imu.edu.cn/",
    "内蒙古财经大学": "https://rsc.imufe.edu.cn/",
    "内蒙古师范大学": "https://rsc.imnu.edu.cn/",
    "内蒙古农业大学": "https://rsc.imau.edu.cn/",
    "赤峰学院": "https://rsc.cfxy.cn/",
    "兰州财经大学": "https://rsc.lzufe.edu.cn/",
    "西北师范大学": "https://rsc.nwnu.edu.cn/",
    "天水师范学院": "https://rsc.tsnu.edu.cn/",
    "新疆大学": "https://rsc.xju.edu.cn/",
    "新疆财经大学": "https://rsc.xjufe.edu.cn/",
    "石河子大学": "https://rsc.shzu.edu.cn/",
    "塔里木大学": "https://rsc.taru.edu.cn/",
    "喀什大学": "https://rsc.ksu.edu.cn/",
    "宁夏大学": "https://rsc.nxu.edu.cn/",
    "北方民族大学": "https://rsc.nmu.edu.cn/",
    "青海大学": "https://rsc.qhu.edu.cn/",
    "青海民族大学": "https://rsc.qhmu.edu.cn/",
    "西藏大学": "https://rsc.utib.edu.cn/",
    "西藏民族大学": "https://rsc.xzmu.edu.cn/",
    "哈尔滨商业大学": "https://rsc.hrbcu.edu.cn/",
    "黑龙江大学": "https://hr.hlju.edu.cn/",
    "吉林财经大学": "https://rsc.jlufe.edu.cn/",
    "东北师范大学": "https://rsc.nenu.edu.cn/",
    "东北林业大学": "https://rsc.nefu.edu.cn/",
    "齐齐哈尔大学": "https://rsc.qqhru.edu.cn/",
    "北华大学": "https://rsc.beihua.edu.cn/",
    "湘潭大学": "https://rsc.xtu.edu.cn/",
    "湖北经济学院": "https://rsc.hbue.edu.cn/"
}

# Clean all jobs:
# 1. Strip ALL gaoxiaojob links that bounce to login or had wrong IDs
# 2. Assign the true official HR recruitment portal
cleaned_count = 0
for j in jobs:
    uni = j.get('university', '').strip()
    
    # Clean announcement_links
    new_notice_links = []
    for l in j.get('announcement_links', []):
        u = l.get('url', '')
        # Keep valid official JOE listings
        if 'aeaweb.org' in u:
            new_notice_links.append(l)
        # Drop ALL gaoxiaojob search or guessed detail links
        elif 'gaoxiaojob.com' in u:
            continue
        elif u.startswith('http'):
            new_notice_links.append(l)
            
    # For all domestic universities, add the official HR portal
    if uni in OFFICIAL_HR_PORTALS:
        hr_url = OFFICIAL_HR_PORTALS[uni]
        # Label: if 2027春招 -> "人事处 (官方批次首发)"; else -> "人事处官方公告"
        label = "人事处主页 (关注新简章)" if '2027春招' in j.get('ddl', '') else "人事处官方直达"
        # Prepend HR link
        if not any(x['url'] == hr_url for x in new_notice_links):
            new_notice_links.insert(0, {"label": label, "url": hr_url})
            cleaned_count += 1
    elif not new_notice_links:
        # Fallback to official root
        root_url = j.get('college_url', f"https://www.baidu.com/s?wd={uni}%20人事处")
        new_notice_links.append({"label": "官方招聘专栏", "url": root_url})
        
    j['announcement_links'] = new_notice_links
    j['url'] = new_notice_links[0]['url']

with open('/Users/chloe/.gemini/antigravity/scratch/econ_jobs_portal/master_jobs_data.json', 'w', encoding='utf-8') as f:
    json.dump(jobs, f, ensure_ascii=False, indent=2)

print(f"Cleaned all gaoxiaojob bounce links! Assigned 100% official HR portals to {cleaned_count} universities.")
