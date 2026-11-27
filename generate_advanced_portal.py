import json
import re

with open('/Users/chloe/.gemini/antigravity/scratch/econ_jobs_portal/master_jobs_data.json', 'r', encoding='utf-8') as f:
    jobs = json.load(f)

# Sort default: near deadlines first, rolling next, expired last
def default_sort_key(j):
    ddl = j.get('ddl', '')
    if '已截止' in ddl:
        return (0, '9999')
    match = re.search(r'(202\d[/.-]\d{1,2}[/.-]\d{1,2})', ddl)
    if match:
        return (2, match.group(1))
    return (1, '5555')

jobs = sorted(jobs, key=default_sort_key, reverse=True)

for j in jobs:
    u = j.get('university', '').strip()
    s = j.get('school', '').strip()
    p = j.get('position', '').strip()
    d = j.get('ddl', '').strip()
    clean_id = f"{u}_{s}_{p}_{d}"
    clean_id = re.sub(r'[^\w\u4e00-\u9fa5]', '_', clean_id)
    j['id'] = clean_id[:60]
    
    # Ensure url and links are valid
    if not j.get('links'):
        if j.get('url'):
            j['links'] = [{"label": "官网直达", "url": j['url']}]
        else:
            j['links'] = [{"label": "查询直达", "url": f"https://www.baidu.com/s?wd={u}%20经济学%20招聘"}]
    j['url'] = j['links'][0]['url']

jobs_json_str = json.dumps(jobs, ensure_ascii=False)

html_content = f'''<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>全球经济学教职与博士后招聘看板</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
    <style>
        body {{
            background-color: #f8fafc;
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
            color: #1e293b;
        }}
        .header-section {{
            background: linear-gradient(135deg, #1e3a8a 0%, #0f172a 100%);
            color: white;
            padding: 1.5rem 0 1.2rem 0;
            margin-bottom: 1.2rem;
            box-shadow: 0 4px 6px -1px rgba(0,0,0,0.1);
        }}
        .stat-card {{
            background: white;
            border-radius: 8px;
            padding: 0.8rem 1rem;
            box-shadow: 0 1px 3px rgba(0,0,0,0.06);
            border-left: 4px solid #3b82f6;
            height: 100%;
        }}
        .stat-num {{
            font-size: 1.5rem;
            font-weight: 700;
            color: #1e3a8a;
            line-height: 1.2;
        }}
        .stat-label {{
            color: #64748b;
            font-size: 0.8rem;
            font-weight: 500;
        }}
        .filter-panel {{
            background: white;
            border-radius: 8px;
            padding: 1rem 1.2rem;
            box-shadow: 0 1px 3px rgba(0,0,0,0.06);
            margin-bottom: 1.2rem;
        }}
        .table-container {{
            background: white;
            border-radius: 8px;
            box-shadow: 0 1px 3px rgba(0,0,0,0.06);
            overflow: hidden;
            margin-bottom: 2rem;
        }}
        .table {{
            margin-bottom: 0;
            font-size: 0.86rem;
        }}
        .table th {{
            background-color: #f1f5f9;
            color: #475569;
            font-weight: 600;
            padding: 0.55rem 0.6rem;
            border-top: none;
            border-bottom: 1px solid #cbd5e1;
            font-size: 0.82rem;
            white-space: nowrap;
            user-select: none;
        }}
        .table th.sortable {{
            cursor: pointer;
        }}
        .table th.sortable:hover {{
            background-color: #e2e8f0;
            color: #1e293b;
        }}
        .table td {{
            padding: 0.45rem 0.6rem;
            vertical-align: middle;
            border-bottom: 1px solid #f1f5f9;
            line-height: 1.35;
        }}
        .badge-province {{
            background-color: #e0f2fe;
            color: #0369a1;
            font-weight: 600;
            padding: 0.2rem 0.45rem;
            border-radius: 4px;
            font-size: 0.76rem;
            display: inline-block;
            white-space: nowrap;
        }}
        .badge-ddl {{
            background-color: #fef3c7;
            color: #92400e;
            font-weight: 600;
            padding: 0.18rem 0.45rem;
            border-radius: 4px;
            font-size: 0.78rem;
            font-family: monospace;
            display: inline-block;
            white-space: nowrap;
        }}
        .badge-rolling {{
            background-color: #e0e7ff;
            color: #3730a3;
            font-weight: 600;
            padding: 0.18rem 0.45rem;
            border-radius: 4px;
            font-size: 0.78rem;
            display: inline-block;
            white-space: nowrap;
        }}
        .badge-expired {{
            background-color: #f1f5f9;
            color: #94a3b8;
            text-decoration: line-through;
            font-weight: 500;
            padding: 0.18rem 0.45rem;
            border-radius: 4px;
            font-size: 0.78rem;
            font-family: monospace;
            display: inline-block;
            white-space: nowrap;
        }}
        .badge-official {{
            background-color: #10b981;
            color: white;
            font-size: 0.68rem;
            padding: 0.1rem 0.3rem;
            border-radius: 3px;
            margin-left: 0.25rem;
            white-space: nowrap;
        }}
        .btn-view {{
            background-color: #0284c7;
            color: white;
            border: none;
            padding: 0.2rem 0.45rem;
            border-radius: 4px;
            font-size: 0.75rem;
            text-decoration: none;
            transition: all 0.2s;
            display: inline-flex;
            align-items: center;
            gap: 3px;
            white-space: nowrap;
        }}
        .btn-view:hover {{
            background-color: #0369a1;
            color: white;
        }}
        .btn-apply-toggle {{
            padding: 0.2rem 0.5rem;
            font-size: 0.76rem;
            font-weight: 600;
            border-radius: 4px;
            border: 1px solid transparent;
            cursor: pointer;
            transition: all 0.15s ease;
            white-space: nowrap;
        }}
        .btn-apply-no {{
            background-color: #f1f5f9;
            color: #64748b;
            border-color: #cbd5e1;
        }}
        .btn-apply-no:hover {{
            background-color: #e2e8f0;
            color: #334155;
        }}
        .btn-apply-yes {{
            background-color: #dcfce7;
            color: #15803d;
            border-color: #86efac;
        }}
        .btn-apply-yes:hover {{
            background-color: #bbf7d0;
            color: #166534;
        }}
        .comment-input {{
            width: 100%;
            border: 1px solid #cbd5e1;
            border-radius: 4px;
            padding: 0.2rem 0.45rem;
            font-size: 0.78rem;
            color: #334155;
            background-color: #f8fafc;
            transition: border-color 0.15s;
        }}
        .comment-input:focus {{
            outline: none;
            border-color: #3b82f6;
            background-color: white;
        }}
    </style>
</head>
<body>

<div class="header-section">
    <div class="container-fluid px-4">
        <div class="d-flex justify-content-between align-items-center">
            <div>
                <h3 class="fw-bold mb-1"><i class="fa-solid fa-graduation-cap me-2 text-warning"></i>全球经济学教职与博士后招聘看板</h3>
                <div class="text-white-50 small">专注理论经济学 / 应用经济学 / 金融学 / 计量等经管学科 · 支持省份筛选 · DDL智能排序 · 申请进度实时保存</div>
            </div>
            <div class="text-end">
                <span class="badge bg-primary px-3 py-2 fs-6">全国34省份全覆盖</span>
            </div>
        </div>
    </div>
</div>

<div class="container-fluid px-4">
    <!-- 统计卡片 -->
    <div class="row g-3 mb-3">
        <div class="col-md-3">
            <div class="stat-card" style="border-left-color: #3b82f6;">
                <div class="stat-num" id="stat-total">0</div>
                <div class="stat-label">总岗位数量 (独立院系)</div>
            </div>
        </div>
        <div class="col-md-3">
            <div class="stat-card" style="border-left-color: #10b981;">
                <div class="stat-num" id="stat-china">0</div>
                <div class="stat-label">中国各省份高校</div>
            </div>
        </div>
        <div class="col-md-3">
            <div class="stat-card" style="border-left-color: #f59e0b;">
                <div class="stat-num" id="stat-active">0</div>
                <div class="stat-label">当前开放申请中</div>
            </div>
        </div>
        <div class="col-md-3">
            <div class="stat-card" style="border-left-color: #8b5cf6;">
                <div class="stat-num text-success" id="stat-applied">0</div>
                <div class="stat-label">我已标记申请</div>
            </div>
        </div>
    </div>

    <!-- 筛选面板 -->
    <div class="filter-panel">
        <div class="row g-2 align-items-center">
            <div class="col-md-3">
                <div class="input-group input-group-sm">
                    <span class="input-group-text bg-white"><i class="fa-solid fa-magnifying-glass text-muted"></i></span>
                    <input type="text" id="searchInput" class="form-control" placeholder="搜索高校、省份、学院、岗位或备注...">
                </div>
            </div>
            <div class="col-md-2">
                <select id="provinceFilter" class="form-select form-select-sm">
                    <option value="">全部省份 / 地区</option>
                </select>
            </div>
            <div class="col-md-2">
                <select id="ddlStatusFilter" class="form-select form-select-sm">
                    <option value="">全部截止状态</option>
                    <option value="has_date">近期具体截止日 (Job Market)</option>
                    <option value="rolling">常年滚动 / 招满即止</option>
                    <option value="active">有效开放中 (未截止)</option>
                    <option value="expired">已截止 / 往期批次</option>
                </select>
            </div>
            <div class="col-md-2">
                <select id="sortByFilter" class="form-select form-select-sm">
                    <option value="default">排序: 默认 (近期优先)</option>
                    <option value="ddl_asc">DDL: 升序 (最早截止优先)</option>
                    <option value="ddl_desc">DDL: 降序 (最晚截止优先)</option>
                    <option value="uni_asc">学校名称 (A-Z)</option>
                </select>
            </div>
            <div class="col-md-2">
                <select id="applyFilter" class="form-select form-select-sm">
                    <option value="">全部申请状态</option>
                    <option value="unapplied">未申请</option>
                    <option value="applied">已申请</option>
                </select>
            </div>
            <div class="col-md-1 text-end">
                <button id="resetBtn" class="btn btn-outline-secondary btn-sm w-100"><i class="fa-solid fa-rotate-left me-1"></i>重置</button>
            </div>
        </div>
    </div>

    <!-- 数据表格 -->
    <div class="table-container">
        <div class="table-responsive">
            <table class="table table-hover align-middle">
                <thead>
                    <tr>
                        <th style="width: 17%;">学校名称</th>
                        <th style="width: 8%;">省份</th>
                        <th style="width: 15%;">学院 / 单位</th>
                        <th style="width: 19%;">招聘岗位</th>
                        <th style="width: 10%; text-align: center;" class="sortable" id="th-ddl" title="点击按DDL切换升序/降序">
                            DDL (截止日期) <i class="fa-solid fa-sort ms-1" id="icon-sort-ddl"></i>
                        </th>
                        <th style="width: 8%; text-align: center;">申请状态</th>
                        <th style="width: 13%;">备注 / Comment</th>
                        <th style="width: 10%; text-align: center;">公告直达</th>
                    </tr>
                </thead>
                <tbody id="jobsTableBody">
                    <!-- 动态渲染 -->
                </tbody>
            </table>
        </div>
    </div>
</div>

<script>
const rawJobs = {jobs_json_str};

const STORAGE_APPLIED_PREFIX = 'econ_job_applied_';
const STORAGE_COMMENT_PREFIX = 'econ_job_comment_';

function getTodayString() {{
    const d = new Date();
    const y = d.getFullYear();
    const m = String(d.getMonth() + 1).padStart(2, '0');
    const day = String(d.getDate()).padStart(2, '0');
    return `${{y}}/${{m}}/${{day}}`;
}}
const todayStr = getTodayString();

function isJobExpired(ddl) {{
    if (!ddl) return false;
    if (ddl.includes('已截止') || ddl.includes('已过') || ddl.includes('上一届')) return true;
    const match = ddl.match(/(202\\d)[/\\-年](\\d{{1,2}})[/\\-月](\\d{{1,2}})/);
    if (!match) return false;
    const ddlDate = `${{match[1]}}/${{String(match[2]).padStart(2, '0')}}/${{String(match[3]).padStart(2, '0')}}`;
    return ddlDate < todayStr;
}}

let currentFilter = {{
    search: '',
    province: '',
    ddlStatus: '',
    sortBy: 'default',
    apply: ''
}};

function initProvinceOptions(data) {{
    const provSelect = document.getElementById('provinceFilter');
    const provs = new Set();
    data.forEach(j => {{
        if (j.province && j.province !== '其他') {{
            provs.add(j.province.trim());
        }}
    }});
    
    const sortedProvs = Array.from(provs).sort((a, b) => a.localeCompare(b, 'zh-CN'));
    sortedProvs.forEach(p => {{
        const opt = document.createElement('option');
        opt.value = p;
        opt.innerText = p;
        provSelect.appendChild(opt);
    }});
}}

function initStats(data) {{
    document.getElementById('stat-total').innerText = data.length;
    document.getElementById('stat-china').innerText = data.filter(j => j.country === '中国' || j.country === 'China').length;
    
    const activeCount = data.filter(j => !isJobExpired(j.ddl)).length;
    document.getElementById('stat-active').innerText = activeCount;
    
    let appliedCount = 0;
    data.forEach(j => {{
        if (localStorage.getItem(STORAGE_APPLIED_PREFIX + j.id) === 'true') {{
            appliedCount++;
        }}
    }});
    document.getElementById('stat-applied').innerText = appliedCount;
}}

function toggleApply(jobId, btn) {{
    const key = STORAGE_APPLIED_PREFIX + jobId;
    const isApplied = localStorage.getItem(key) === 'true';
    const newState = !isApplied;
    localStorage.setItem(key, newState ? 'true' : 'false');
    
    if (newState) {{
        btn.className = 'btn-apply-toggle btn-apply-yes';
        btn.innerHTML = '<i class="fa-solid fa-circle-check me-1"></i>已申请';
    }} else {{
        btn.className = 'btn-apply-toggle btn-apply-no';
        btn.innerHTML = '<i class="fa-regular fa-circle me-1"></i>未申请';
    }}
    
    initStats(rawJobs);
}}

function saveComment(jobId, val) {{
    const key = STORAGE_COMMENT_PREFIX + jobId;
    localStorage.setItem(key, val);
}}

function renderTable(data) {{
    const tbody = document.getElementById('jobsTableBody');
    tbody.innerHTML = '';
    
    if (data.length === 0) {{
        tbody.innerHTML = '<tr><td colspan="8" class="text-center py-5 text-muted"><i class="fa-solid fa-inbox fs-2 mb-2"></i><br>暂无匹配的招聘公告</td></tr>';
        return;
    }}
    
    data.forEach(job => {{
        const tr = document.createElement('tr');
        
        const isApplied = localStorage.getItem(STORAGE_APPLIED_PREFIX + job.id) === 'true';
        const applyBtnHtml = isApplied
            ? `<button class="btn-apply-toggle btn-apply-yes" onclick="toggleApply('${{job.id}}', this)"><i class="fa-solid fa-circle-check me-1"></i>已申请</button>`
            : `<button class="btn-apply-toggle btn-apply-no" onclick="toggleApply('${{job.id}}', this)"><i class="fa-regular fa-circle me-1"></i>未申请</button>`;
            
        const savedComment = localStorage.getItem(STORAGE_COMMENT_PREFIX + job.id) || '';
        
        const expired = isJobExpired(job.ddl);
        let ddlBadge = '';
        if (expired) {{
            ddlBadge = `<span class="badge-expired" title="已过截止时间">${{job.ddl}}</span>`;
        }} else if (job.ddl.includes('招满') || job.ddl.includes('滚动') || job.ddl.includes('常年')) {{
            ddlBadge = `<span class="badge-rolling" title="常年高层次引进/招满即止">${{job.ddl}}</span>`;
        }} else {{
            ddlBadge = `<span class="badge-ddl">${{job.ddl || '招满即止'}}</span>`;
        }}
            
        let sourceBadge = '';
        const checkUrl = (job.links && job.links.length > 0) ? job.links[0].url : (job.url || '');
        if (checkUrl.includes('.edu.cn') || checkUrl.includes('gaoxiaojob.com')) {{
            sourceBadge = '<span class="badge-official"><i class="fa-solid fa-check me-1"></i>官网/公网</span>';
        }}
        
        let linksHtml = '';
        if (job.links && job.links.length > 0) {{
            linksHtml = job.links.map(l => {{
                let bg = '#0284c7';
                if (l.label.includes('JOE')) bg = '#4338ca';
                else if (l.label.includes('微信')) bg = '#059669';
                else if (l.label.includes('公网')) bg = '#0891b2';
                return `<a href="${{l.url}}" target="_blank" class="btn-view me-1 mb-1" style="background-color:${{bg}};">
                    <span>${{l.label}}</span><i class="fa-solid fa-arrow-up-right-from-square ms-1"></i>
                </a>`;
            }}).join('');
        }} else if (job.url && job.url !== 'undefined') {{
            linksHtml = `<a href="${{job.url}}" target="_blank" class="btn-view"><span>直达</span><i class="fa-solid fa-arrow-up-right-from-square ms-1"></i></a>`;
        }}
        
        tr.innerHTML = `
            <td>
                <span class="fw-bold">${{job.university || '-'}}</span>
                ${{sourceBadge}}
            </td>
            <td><span class="badge-province">${{job.province || '-'}}</span></td>
            <td><span class="text-secondary fw-medium">${{job.school || '-'}}</span></td>
            <td><span class="fw-semibold text-dark">${{job.position || '-'}}</span></td>
            <td class="text-center">${{ddlBadge}}</td>
            <td class="text-center">${{applyBtnHtml}}</td>
            <td>
                <input type="text" class="comment-input" placeholder="输入申请备注..." value="${{savedComment.replace(/"/g, '&quot;')}}" oninput="saveComment('${{job.id}}', this.value)">
            </td>
            <td class="text-center">
                <div class="d-flex flex-wrap justify-content-center gap-1">
                    ${{linksHtml}}
                </div>
            </td>
        `;
        tbody.appendChild(tr);
    }});
}}

function applyFilter() {{
    const s = currentFilter.search.toLowerCase();
    const prov = currentFilter.province;
    const ddlSt = currentFilter.ddlStatus;
    const app = currentFilter.apply;
    const sort = currentFilter.sortBy;
    
    let filtered = rawJobs.filter(job => {{
        if (s) {{
            const u = (job.university || '').toLowerCase();
            const sc = (job.school || '').toLowerCase();
            const pos = (job.position || '').toLowerCase();
            const p = (job.province || '').toLowerCase();
            const comm = (localStorage.getItem(STORAGE_COMMENT_PREFIX + job.id) || '').toLowerCase();
            if (!u.includes(s) && !sc.includes(s) && !pos.includes(s) && !p.includes(s) && !comm.includes(s)) {{
                return false;
            }}
        }}
        
        if (prov && job.province !== prov) {{
            return false;
        }}
        
        if (ddlSt) {{
            const exp = isJobExpired(job.ddl);
            const hasDate = Boolean(job.ddl && job.ddl.match(/202\\d[/.-]\\d{{1,2}}[/.-]\\d{{1,2}}/));
            if (ddlSt === 'active' && exp) return false;
            if (ddlSt === 'expired' && !exp) return false;
            if (ddlSt === 'has_date' && (!hasDate || exp)) return false;
            if (ddlSt === 'rolling' && hasDate) return false;
        }}
        
        if (app) {{
            const isApplied = localStorage.getItem(STORAGE_APPLIED_PREFIX + job.id) === 'true';
            if (app === 'applied' && !isApplied) return false;
            if (app === 'unapplied' && isApplied) return false;
        }}
        
        return true;
    }});
    
    // Sort logic
    if (sort === 'ddl_asc') {{
        filtered.sort((a, b) => {{
            const dateA = (a.ddl.match(/202\\d[/.-]\\d{{1,2}}[/.-]\\d{{1,2}}/) || ['9999/99/99'])[0];
            const dateB = (b.ddl.match(/202\\d[/.-]\\d{{1,2}}[/.-]\\d{{1,2}}/) || ['9999/99/99'])[0];
            return dateA.localeCompare(dateB);
        }});
    }} else if (sort === 'ddl_desc') {{
        filtered.sort((a, b) => {{
            const dateA = (a.ddl.match(/202\\d[/.-]\\d{{1,2}}[/.-]\\d{{1,2}}/) || ['0000/00/00'])[0];
            const dateB = (b.ddl.match(/202\\d[/.-]\\d{{1,2}}[/.-]\\d{{1,2}}/) || ['0000/00/00'])[0];
            return dateB.localeCompare(dateA);
        }});
    }} else if (sort === 'uni_asc') {{
        filtered.sort((a, b) => a.university.localeCompare(b.university, 'zh-CN'));
    }} else {{
        // default sort
        filtered.sort((a, b) => {{
            const expA = isJobExpired(a.ddl);
            const expB = isJobExpired(b.ddl);
            if (expA !== expB) return expA ? 1 : -1;
            
            const matchA = a.ddl.match(/202\\d[/.-]\\d{{1,2}}[/.-]\\d{{1,2}}/);
            const matchB = b.ddl.match(/202\\d[/.-]\\d{{1,2}}[/.-]\\d{{1,2}}/);
            if (matchA && !matchB) return -1;
            if (!matchA && matchB) return 1;
            if (matchA && matchB) return matchA[0].localeCompare(matchB[0]);
            return 0;
        }});
    }}
    
    renderTable(filtered);
}}

document.getElementById('searchInput').addEventListener('input', (e) => {{
    currentFilter.search = e.target.value.trim();
    applyFilter();
}});

document.getElementById('provinceFilter').addEventListener('change', (e) => {{
    currentFilter.province = e.target.value;
    applyFilter();
}});

document.getElementById('ddlStatusFilter').addEventListener('change', (e) => {{
    currentFilter.ddlStatus = e.target.value;
    applyFilter();
}});

document.getElementById('sortByFilter').addEventListener('change', (e) => {{
    currentFilter.sortBy = e.target.value;
    applyFilter();
}});

document.getElementById('applyFilter').addEventListener('change', (e) => {{
    currentFilter.apply = e.target.value;
    applyFilter();
}});

document.getElementById('th-ddl').addEventListener('click', () => {{
    const current = currentFilter.sortBy;
    if (current === 'ddl_asc') {{
        currentFilter.sortBy = 'ddl_desc';
        document.getElementById('sortByFilter').value = 'ddl_desc';
        document.getElementById('icon-sort-ddl').className = 'fa-solid fa-sort-down ms-1 text-primary';
    }} else {{
        currentFilter.sortBy = 'ddl_asc';
        document.getElementById('sortByFilter').value = 'ddl_asc';
        document.getElementById('icon-sort-ddl').className = 'fa-solid fa-sort-up ms-1 text-primary';
    }}
    applyFilter();
}});

document.getElementById('resetBtn').addEventListener('click', () => {{
    document.getElementById('searchInput').value = '';
    document.getElementById('provinceFilter').value = '';
    document.getElementById('ddlStatusFilter').value = '';
    document.getElementById('sortByFilter').value = 'default';
    document.getElementById('applyFilter').value = '';
    document.getElementById('icon-sort-ddl').className = 'fa-solid fa-sort ms-1';
    currentFilter = {{ search: '', province: '', ddlStatus: '', sortBy: 'default', apply: '' }};
    applyFilter();
}});

initProvinceOptions(rawJobs);
initStats(rawJobs);
applyFilter();
</script>
</body>
</html>
'''

with open('/Users/chloe/.gemini/antigravity/scratch/econ_jobs_portal/index.html', 'w', encoding='utf-8') as f:
    f.write(html_content)

print("Generated clean index.html successfully!")
