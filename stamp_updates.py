import json

with open('/Users/chloe/.gemini/antigravity/scratch/econ_jobs_portal/master_jobs_data.json', 'r', encoding='utf-8') as f:
    jobs = json.load(f)

recent_updates = [
    '郑州商学院', '郑州升达经贸管理学院', '湖北商贸学院', '广州商学院', '宁波财经学院', 
    '山东女子学院', '天津科技大学', '天津财经大学', '河北经贸大学', '东北财经大学', 
    '西南财经大学', '暨南大学', '北京工商大学', '河南财经政法大学', '南开大学', 
    '深圳大学', '重庆工商大学', '安徽财经大学', '广西财经学院', '嘉兴大学', 
    '常州大学', '九江学院', '四川大学', '贵州财经大学', '合肥工业大学', 
    '武汉大学', '南京大学', '上海交通大学', '昆山杜克大学', '香港金融管理局',
    '江西财经大学', '中南民族大学', '韶关学院', '北京大学', '清华大学', 
    '复旦大学', '中国人民大学', '首都经济贸易大学', '中欧国际工商学院', '宁波诺丁汉大学'
]

for j in jobs:
    u = j.get('university', '')
    if any(ru == u for ru in recent_updates):
        j['updated_at'] = '2026-11-24'
        j['is_new'] = True
    else:
        if 'updated_at' not in j:
            j['updated_at'] = '2026-11-20'
        if 'is_new' not in j:
            j['is_new'] = False

with open('/Users/chloe/.gemini/antigravity/scratch/econ_jobs_portal/master_jobs_data.json', 'w', encoding='utf-8') as f:
    json.dump(jobs, f, ensure_ascii=False, indent=2)

print("Updated master_jobs_data.json with updated_at and is_new flags!")
