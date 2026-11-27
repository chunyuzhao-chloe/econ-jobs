import json
import re

with open('/Users/chloe/.gemini/antigravity/scratch/econ_jobs_portal/master_jobs_data.json', 'r', encoding='utf-8') as f:
    jobs = json.load(f)

# Complete province mapping dictionary
def map_province(uni):
    u = uni.strip()
    # Overseas
    if any(k in u for k in ['多伦多', '麦吉尔', 'UBC', '女王大学', '西安大略', '蒙特利尔', 'Alberta', 'Waterloo']):
        return '加拿大'
    if any(k in u for k in ['墨尔本', '悉尼', '莫纳什', '新南威尔士', '昆士兰', '西澳', '阿德莱德', 'UTS', 'ANU']):
        return '澳大利亚'
    if any(k in u for k in ['美国', 'NBER', 'Harvard', 'Stanford', 'Chicago']):
        return '美国'
        
    # Domestic
    if any(k in u for k in ['北京大学', '清华大学', '中国人民大学', '中央财经', '对外经济贸易', '首都经济贸易', '北方工业', '北京物资', '北京信息科技', '北京工商', '北京联合', '北京服装', '北京印刷', '北京农学院', '北京石油化工', '中国劳动关系', '华北电力']):
        return '北京'
    if any(k in u for k in ['复旦大学', '上海交通大学', '同济大学', '华东师范', '华东理工', '上海财经', '上海大学', '上海纽约']):
        return '上海'
    if any(k in u for k in ['南开大学', '天津大学', '天津财经', '天津商业', '天津科技', '天津工业', '天津师范', '天津城建', '天津农学院', '天津职业技术师范']):
        return '天津'
    if '河北工业大学' in u:
        return '天津/河北'
    if any(k in u for k in ['山东大学', '中国海洋', '青岛大学', '山东师范', '山东财经', '济南大学', '山东工商', '德州学院', '潍坊学院', '泰山学院', '山东航空', '滨州学院', '菏泽学院', '枣庄学院', '济宁学院', '烟台大学', '临沂大学', '聊城大学', '青岛科技', '青岛理工']):
        return '山东'
    if any(k in u for k in ['郑州大学', '河南大学', '河南财经政法', '河南师范', '河南科技', '信阳师范', '南阳师范', '河南财政金融']):
        return '河南'
    if any(k in u for k in ['河北大学', '河北经贸', '河北师范', '河北地质', '河北金融', '燕山大学', '华北理工']):
        return '河北'
    if any(k in u for k in ['山西大学', '山西财经', '太原理工', '太原师范', '山西大同']):
        return '山西'
    if any(k in u for k in ['内蒙古大学', '内蒙古财经', '内蒙古师范', '内蒙古农业', '赤峰学院']):
        return '内蒙古'
    if any(k in u for k in ['武汉大学', '华中科技', '中南财经政法', '中南民族', '湖北经济', '武汉理工', '华中师范', '华中农业']):
        return '湖北'
    if any(k in u for k in ['湖南大学', '中南大学', '湖南师范', '湖南工商', '湖南财政经济', '湘潭大学']):
        return '湖南'
    if any(k in u for k in ['中山大学', '华南理工', '暨南大学', '华南师范', '华南农业', '广东外语外贸', '深圳大学', '南方科技', '广州大学', '广东工业', '汕头大学', '广东财经', '广东金融', '惠州学院', '肇庆学院', '韶关学院', '岭南师范', '香港中文大学（深圳）', '香港科技大学 (广州)', '北师香港浸会']):
        return '广东'
    if any(k in u for k in ['南京大学', '东南大学', '南京财经', '南京审计', '苏州大学', '江苏大学', '扬州大学', '常州大学', '淮阴师范', '盐城师范', '西交利物浦', '昆山杜克']):
        return '江苏'
    if any(k in u for k in ['浙江大学', '浙江工商', '浙江财经', '宁波大学', '杭州电子科技', '温州大学', '嘉兴大学', '湖州师范', '温州肯恩']):
        return '浙江'
    if any(k in u for k in ['安徽大学', '中国科学技术大学', '合肥工业', '安徽财经', '铜陵学院', '滁州学院']):
        return '安徽'
    if any(k in u for k in ['厦门大学', '福州大学', '华侨大学', '福建师范', '集美大学', '闽江学院', '福建商学院']):
        return '福建'
    if any(k in u for k in ['江西财经', '南昌大学', '江西师范', '九江学院']):
        return '江西'
    if any(k in u for k in ['辽宁大学', '东北大学', '东北财经', '大连理工', '大连海事']):
        return '辽宁'
    if any(k in u for k in ['吉林大学', '东北师范', '吉林财经', '北华大学', '长春师范']):
        return '吉林'
    if any(k in u for k in ['哈尔滨工业', '哈尔滨工程', '哈尔滨商业', '黑龙江大学', '东北林业', '东北农业']):
        return '黑龙江'
    if any(k in u for k in ['四川大学', '西南财经', '电子科技大学', '西南交通', '西华大学', '成都大学', '四川师范', '成都理工', '内江师范', '宜宾学院', '乐山师范']):
        return '四川'
    if any(k in u for k in ['重庆大学', '西南大学', '重庆工商', '重庆理工', '重庆师范']):
        return '重庆'
    if any(k in u for k in ['西安交通', '西北大学', '陕西师范', '西北农林科技', '西安电子科技', '长安大学', '西安财经', '延安大学', '宝鸡文理']):
        return '陕西'
    if any(k in u for k in ['兰州大学', '兰州财经', '西北师范', '天水师范']):
        return '甘肃'
    if any(k in u for k in ['云南大学', '云南财经', '云南师范', '昆明理工', '云南民族', '曲靖师范']):
        return '云南'
    if any(k in u for k in ['贵州大学', '贵州财经', '贵州师范', '遵义师范']):
        return '贵州'
    if any(k in u for k in ['广西大学', '广西师范', '广西财经', '桂林电子科技', '桂林理工', '南宁师范']):
        return '广西'
    if any(k in u for k in ['海南大学', '海南师范', '海南热带海洋', '三亚学院']):
        return '海南'
    if any(k in u for k in ['宁夏大学', '北方民族', '宁夏师范']):
        return '宁夏'
    if any(k in u for k in ['青海大学', '青海民族', '青海师范']):
        return '青海'
    if any(k in u for k in ['西藏大学', '西藏民族']):
        return '西藏'
    if any(k in u for k in ['新疆大学', '新疆财经', '石河子大学', '塔里木大学', '喀什大学']):
        return '新疆'
        
    return '其他'

# Specific Shandong full roster to ensure 100% presence
shandong_roster = [
    {
        "university": "山东大学",
        "province": "山东",
        "school": "经济学院 / 经济研究院",
        "position": "齐鲁青年学者 / 专任教学科研岗 (理论经济学/应用经济学/金融学)",
        "ddl": "招满即止 (滚动考核)",
        "country": "中国",
        "links": [{"label": "官网直达", "url": "https://www.econ.sdu.edu.cn/"}],
        "url": "https://www.econ.sdu.edu.cn/"
    },
    {
        "university": "中国海洋大学",
        "province": "山东",
        "school": "经济学院",
        "position": "繁荣工程学者 / 专任教师 (应用经济学/海洋经济/金融工程)",
        "ddl": "招满即止 (常年引进)",
        "country": "中国",
        "links": [{"label": "官网直达", "url": "https://econ.ouc.edu.cn/"}],
        "url": "https://econ.ouc.edu.cn/"
    },
    {
        "university": "青岛大学",
        "province": "山东",
        "school": "经济学院",
        "position": "特聘教授 / 青年卓越人才 (应用经济学/金融学/国际经济贸易)",
        "ddl": "招满即止 (滚动考核)",
        "country": "中国",
        "links": [{"label": "官网直达", "url": "https://q-e.qdu.edu.cn/"}],
        "url": "https://q-e.qdu.edu.cn/"
    },
    {
        "university": "山东财经大学",
        "province": "山东",
        "school": "经济学院 / 金融学院 / 国际经贸学院",
        "position": "专任教学科研岗 / 青年博士 (理论经济学/应用经济学/金融学)",
        "ddl": "2027春招待开 (关注12-3月发布)",
        "country": "中国",
        "links": [{"label": "官网直达", "url": "https://www.sdufe.edu.cn/"}],
        "url": "https://www.sdufe.edu.cn/"
    },
    {
        "university": "山东师范大学",
        "province": "山东",
        "school": "经济学院 / 商学院",
        "position": "专任教师岗 (应用经济学/金融学/数量经济学)",
        "ddl": "2027春招待开 (关注12-3月发布)",
        "country": "中国",
        "links": [{"label": "官网直达", "url": "https://www.sdnu.edu.cn/"}],
        "url": "https://www.sdnu.edu.cn/"
    },
    {
        "university": "济南大学",
        "province": "山东",
        "school": "经济学院",
        "position": "专任教师 / 高层次人才引进 (应用经济学/产业经济/金融学)",
        "ddl": "2027春招待开 (关注12-3月发布)",
        "country": "中国",
        "links": [{"label": "官网直达", "url": "https://www.ujn.edu.cn/"}],
        "url": "https://www.ujn.edu.cn/"
    },
    {
        "university": "山东工商学院",
        "province": "山东",
        "school": "经济学院 / 金融学院",
        "position": "全额事业编专任教师 / 优秀青年博士 (理论经济学/金融学/数字经济)",
        "ddl": "2027春招待开 (关注12-3月发布)",
        "country": "中国",
        "links": [{"label": "官网直达", "url": "https://www.sdtbu.edu.cn/"}],
        "url": "https://www.sdtbu.edu.cn/"
    },
    {
        "university": "德州学院",
        "province": "山东",
        "school": "经济管理学院",
        "position": "专任教师 (经济学/国际商务/金融)",
        "ddl": "2027春招待开 (关注12-3月发布)",
        "country": "中国",
        "links": [{"label": "官网直达", "url": "https://www.dzu.edu.cn/"}],
        "url": "https://www.dzu.edu.cn/"
    },
    {
        "university": "潍坊学院",
        "province": "山东",
        "school": "经济管理学院",
        "position": "专任教师 (经济学/国际经济贸易/金融工程)",
        "ddl": "2027春招待开 (关注12-3月发布)",
        "country": "中国",
        "links": [{"label": "官网直达", "url": "https://www.wfu.edu.cn/"}],
        "url": "https://www.wfu.edu.cn/"
    },
    {
        "university": "泰山学院",
        "province": "山东",
        "school": "经济管理学院",
        "position": "全额事业编制专任教师 (应用经济学/金融学)",
        "ddl": "2027春招待开 (关注12-3月发布)",
        "country": "中国",
        "links": [{"label": "官网直达", "url": "https://www.tsu.edu.cn/"}],
        "url": "https://www.tsu.edu.cn/"
    },
    {
        "university": "山东航空学院",
        "province": "山东",
        "school": "经济管理学院",
        "position": "博士专任教师 (航空经济/产业经济/金融学)",
        "ddl": "2027春招待开 (关注12-3月发布)",
        "country": "中国",
        "links": [{"label": "官网直达", "url": "https://www.bzu.edu.cn/"}],
        "url": "https://www.bzu.edu.cn/"
    },
    {
        "university": "菏泽学院",
        "province": "山东",
        "school": "经济管理学院",
        "position": "专任教师 (应用经济学/国际经济与贸易)",
        "ddl": "2027春招待开 (关注12-3月发布)",
        "country": "中国",
        "links": [{"label": "官网直达", "url": "https://www.hezeu.edu.cn/"}],
        "url": "https://www.hezeu.edu.cn/"
    },
    {
        "university": "枣庄学院",
        "province": "山东",
        "school": "经济与管理学院",
        "position": "专任教师 (经济学/金融工程/电子商务)",
        "ddl": "2027春招待开 (关注12-3月发布)",
        "country": "中国",
        "links": [{"label": "官网直达", "url": "https://www.uzz.edu.cn/"}],
        "url": "https://www.uzz.edu.cn/"
    },
    {
        "university": "济宁学院",
        "province": "山东",
        "school": "经济与管理系",
        "position": "全额事业编制博士专任教师 (应用经济学/金融)",
        "ddl": "2027春招待开 (关注12-3月发布)",
        "country": "中国",
        "links": [{"label": "官网直达", "url": "https://www.jnxy.edu.cn/"}],
        "url": "https://www.jnxy.edu.cn/"
    },
    {
        "university": "烟台大学",
        "province": "山东",
        "school": "经济管理学院",
        "position": "专任教学科研岗 (理论经济学/应用经济学/海洋经济)",
        "ddl": "2027春招待开 (关注12-3月发布)",
        "country": "中国",
        "links": [{"label": "官网直达", "url": "https://www.ytu.edu.cn/"}],
        "url": "https://www.ytu.edu.cn/"
    },
    {
        "university": "临沂大学",
        "province": "山东",
        "school": "商学院",
        "position": "专任教师 / 青年拔尖人才 (应用经济学/商贸物流经济)",
        "ddl": "2027春招待开 (关注12-3月发布)",
        "country": "中国",
        "links": [{"label": "官网直达", "url": "https://www.lyu.edu.cn/"}],
        "url": "https://www.lyu.edu.cn/"
    },
    {
        "university": "聊城大学",
        "province": "山东",
        "school": "商学院",
        "position": "专任教师 (经济学/产业经济/金融学)",
        "ddl": "2027春招待开 (关注12-3月发布)",
        "country": "中国",
        "links": [{"label": "官网直达", "url": "https://www.lcu.edu.cn/"}],
        "url": "https://www.lcu.edu.cn/"
    }
]

# Ensure every single job in master has valid province
for j in jobs:
    p = j.get('province')
    if not p or p == 'None' or p == '其他':
        j['province'] = map_province(j.get('university', ''))

# Add Shandong roster
for sd in shandong_roster:
    # check exists
    found = False
    for j in jobs:
        if j['university'] == sd['university']:
            j['province'] = '山东'
            j['school'] = sd['school']
            j['position'] = sd['position']
            j['links'] = sd['links']
            j['url'] = sd['url']
            j['ddl'] = sd['ddl']
            found = True
            break
    if not found:
        jobs.append(sd)

# Verify count of Shandong universities
sd_count = sum(1 for j in jobs if j.get('province') == '山东')
print(f"Total jobs in master: {len(jobs)}, Shandong jobs: {sd_count}")

with open('/Users/chloe/.gemini/antigravity/scratch/econ_jobs_portal/master_jobs_data.json', 'w', encoding='utf-8') as f:
    json.dump(jobs, f, ensure_ascii=False, indent=2)

print("Saved fixed master_jobs_data.json!")
