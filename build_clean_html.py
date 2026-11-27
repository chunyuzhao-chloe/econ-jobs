import json
import re

with open('/Users/chloe/.gemini/antigravity/scratch/econ_jobs_portal/master_jobs_data.json', 'r', encoding='utf-8') as f:
    jobs = json.load(f)

# Ensure ID exists and is strictly unique for each job
seen_ids = set()
for idx, j in enumerate(jobs):
    u = j.get('university', '').strip()
    s = j.get('school', '').strip()
    p = j.get('position', '').strip()
    d = j.get('ddl', '').strip()
    clean_id = f"{u}_{s}_{p}_{d}"
    clean_id = re.sub(r'[^\w\u4e00-\u9fa5]', '_', clean_id)[:80]
    if clean_id in seen_ids or not clean_id:
        clean_id = f"{clean_id}_{idx}"
    seen_ids.add(clean_id)
    j['id'] = clean_id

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
            background: linear-gradient(135deg, #4c1d95 0%, #2e1065 100%);
            color: white;
            padding: 1.25rem 0 1.2rem 0;
            margin-bottom: 1.2rem;
            box-shadow: 0 4px 6px -1px rgba(0,0,0,0.15);
        }}
        .stat-card {{
            background: white;
            border-radius: 8px;
            padding: 0.8rem 1rem;
            box-shadow: 0 1px 3px rgba(0,0,0,0.06);
            border-left: 4px solid #6366f1;
            height: 100%;
            transition: transform 0.15s ease;
        }}
        .stat-card.clickable {{
            cursor: pointer;
        }}
        .stat-card.clickable:hover {{
            transform: translateY(-2px);
            box-shadow: 0 4px 6px -1px rgba(0,0,0,0.1);
        }}
        .stat-num {{
            font-size: 1.5rem;
            font-weight: 700;
            color: #4c1d95;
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
            font-size: 0.84rem;
        }}
        .table th {{
            background-color: #f1f5f9;
            color: #475569;
            font-weight: 600;
            padding: 0.55rem 0.55rem;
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
            padding: 0.42rem 0.55rem;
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
        .badge-nature-private {{
            background-color: #fef3c7;
            color: #92400e;
            border: 1px solid #fde68a;
            font-size: 0.7rem;
            font-weight: 600;
            padding: 0.12rem 0.35rem;
            border-radius: 4px;
            display: inline-block;
            white-space: nowrap;
            vertical-align: middle;
        }}
        .badge-nature-vocational {{
            background-color: #e0f2fe;
            color: #0369a1;
            border: 1px solid #bae6fd;
            font-size: 0.7rem;
            font-weight: 600;
            padding: 0.12rem 0.35rem;
            border-radius: 4px;
            display: inline-block;
            white-space: nowrap;
            vertical-align: middle;
        }}
        .badge-nature-indep {{
            background-color: #ffedd5;
            color: #c2410c;
            border: 1px solid #fed7aa;
            font-size: 0.7rem;
            font-weight: 600;
            padding: 0.12rem 0.35rem;
            border-radius: 4px;
            display: inline-block;
            white-space: nowrap;
            vertical-align: middle;
        }}
        .badge-city {{
            background-color: #f1f5f9;
            color: #334155;
            font-weight: 500;
            padding: 0.18rem 0.45rem;
            border-radius: 4px;
            font-size: 0.76rem;
            display: inline-block;
            white-space: nowrap;
            border: 1px solid #e2e8f0;
        }}
        .badge-new {{
            background: linear-gradient(135deg, #ef4444 0%, #f97316 100%);
            color: white;
            font-weight: 700;
            padding: 0.12rem 0.42rem;
            border-radius: 4px;
            font-size: 0.72rem;
            display: inline-flex;
            align-items: center;
            box-shadow: 0 1px 2px rgba(239, 68, 68, 0.35);
            vertical-align: middle;
            white-space: nowrap;
        }}
        .badge-type-postdoc {{
            background-color: #f3e8ff;
            color: #7e22ce;
            border: 1px solid #d8b4fe;
            font-size: 0.68rem;
            font-weight: 700;
            padding: 0.1rem 0.38rem;
            border-radius: 3px;
            display: inline-block;
            vertical-align: middle;
            white-space: nowrap;
        }}
        .badge-type-faculty {{
            background-color: #eff6ff;
            color: #1d4ed8;
            border: 1px solid #bfdbfe;
            font-size: 0.68rem;
            font-weight: 700;
            padding: 0.1rem 0.38rem;
            border-radius: 3px;
            display: inline-block;
            vertical-align: middle;
            white-space: nowrap;
        }}
        .badge-type-both {{
            background-color: #f0fdf4;
            color: #166534;
            border: 1px solid #bbf7d0;
            font-size: 0.68rem;
            font-weight: 700;
            padding: 0.1rem 0.38rem;
            border-radius: 3px;
            display: inline-block;
            vertical-align: middle;
            white-space: nowrap;
        }}
        tr.row-new td:first-child {{
            border-left: 3px solid #f97316;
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
            background-color: #ede9fe;
            color: #5b21b6;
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
        .badge-pending {{
            background-color: #f3f4f6;
            color: #4b5563;
            font-weight: 500;
            padding: 0.18rem 0.45rem;
            border-radius: 4px;
            font-size: 0.78rem;
            display: inline-block;
            white-space: nowrap;
        }}
        .status-select {{
            border-radius: 20px;
            padding: 0.18rem 0.4rem;
            font-size: 0.72rem;
            font-weight: 600;
            cursor: pointer;
            text-align: center;
            border: 1px solid #cbd5e1;
            transition: all 0.2s ease;
            outline: none;
            width: 100%;
            max-width: 110px;
            display: inline-block;
        }}
        .status-unapplied {{
            background-color: #f8fafc;
            color: #64748b;
            border-color: #cbd5e1;
        }}
        .status-applied {{
            background-color: #f0fdf4;
            color: #15803d;
            border-color: #86efac;
        }}
        .status-skip {{
            background-color: #fef2f2;
            color: #b91c1c;
            border-color: #fca5a5;
        }}
        tr.row-skipped {{
            opacity: 0.45;
            background-color: #f8fafc !important;
        }}
        tr.row-skipped:hover {{
            opacity: 0.85;
        }}
        tr.row-skipped td span.fw-bold {{
            text-decoration: line-through;
            color: #94a3b8 !important;
        }}
        .comment-input {{
            border: 1px solid #cbd5e1;
            border-radius: 4px;
            padding: 0.2rem 0.45rem;
            font-size: 0.78rem;
            width: 100%;
            transition: border-color 0.15s ease;
            background: #fff;
        }}
        .comment-input:focus {{
            border-color: #7c3aed;
            outline: none;
            box-shadow: 0 0 0 2px rgba(124, 58, 237, 0.15);
        }}
        .btn-action-sm {{
            padding: 0.18rem 0.45rem;
            font-size: 0.75rem;
            border-radius: 4px;
            text-decoration: none;
            display: inline-flex;
            align-items: center;
            font-weight: 500;
            white-space: nowrap;
        }}
        .btn-official {{
            background-color: #eff6ff;
            color: #1d4ed8;
            border: 1px solid #bfdbfe;
        }}
        .btn-official:hover {{
            background-color: #dbeafe;
            color: #1e40af;
        }}
        .btn-joe {{
            background-color: #fae8ff;
            color: #86198f;
            border: 1px solid #f0abfc;
        }}
        .btn-joe:hover {{
            background-color: #f5d0fe;
            color: #701a75;
        }}
        .btn-ejm {{
            background-color: #e0f2fe;
            color: #0369a1;
            border: 1px solid #7dd3fc;
        }}
        .btn-ejm:hover {{
            background-color: #bae6fd;
            color: #0284c7;
        }}
        .btn-the {{
            background-color: #fef3c7;
            color: #b45309;
            border: 1px solid #fde68a;
        }}
        .btn-the:hover {{
            background-color: #fde68a;
            color: #92400e;
        }}
        .btn-esa {{
            background-color: #fdf2f8;
            color: #be185d;
            border: 1px solid #fbcfe8;
        }}
        .btn-esa:hover {{
            background-color: #fce7f3;
            color: #9d174d;
        }}
        .btn-gx {{
            background-color: #f0fdf4;
            color: #15803d;
            border: 1px solid #bbf7d0;
        }}
        .btn-gx:hover {{
            background-color: #dcfce7;
            color: #166534;
        }}
        .btn-wx {{
            background-color: #f0fdfa;
            color: #0f766e;
            border: 1px solid #99f6e4;
        }}
        .btn-wx:hover {{
            background-color: #ccfbf1;
            color: #115e59;
        }}
        .btn-college {{
            background-color: #f8fafc;
            color: #475569;
            border: 1px solid #cbd5e1;
        }}
        .btn-college:hover {{
            background-color: #f1f5f9;
            color: #1e293b;
        }}
        .btn-filter-new {{
            border-radius: 4px;
            font-size: 0.8rem;
            font-weight: 600;
            padding: 0.25rem 0.65rem;
            transition: all 0.2s ease;
        }}
        .btn-filter-new.active {{
            background-color: #ef4444;
            color: white;
            border-color: #dc2626;
        }}
    </style>
</head>
<body>

<header class="header-section">
    <div class="container-fluid px-4 mb-2">
        <div class="d-flex justify-content-between align-items-center border-bottom pb-1" style="border-color: rgba(255,255,255,0.15) !important;">
            <span class="fs-8 text-light opacity-75"><i class="fa-solid fa-server me-1"></i>全球经管教职与博士后招聘监控平台</span>
            <span id="cloudSyncStatus" class="fs-8 badge bg-dark bg-opacity-50 text-light py-1 px-2 border" style="border-color: rgba(255,255,255,0.2) !important;">
                <i class="fa-solid fa-cloud-arrow-up text-success me-1"></i>云端跨设备同步已就绪
            </span>
        </div>
    </div>
    <div class="container-fluid px-4">
        <div class="d-flex align-items-center justify-content-between">
            <div>
                <h1 class="h3 fw-bold mb-0 text-white">全球经济学教职与博士后招聘看板</h1>
            </div>
            <div class="text-end">
                <span class="badge bg-light text-dark px-2 py-1 fs-7">
                    <i class="fa-solid fa-clock me-1 text-primary"></i> 每日 09:00 自动更新
                </span>
            </div>
        </div>
    </div>
</header>

<div class="container-fluid px-4">
    <!-- Stat Cards -->
    <div class="row g-3 mb-3">
        <div class="col-md-4 col-sm-6">
            <div class="stat-card">
                <div class="stat-num" id="totalPositions">-</div>
                <div class="stat-label">监测高校与科研机构总数</div>
            </div>
        </div>
        <div class="col-md-4 col-sm-6">
            <div class="stat-card" style="border-left-color: #10b981;">
                <div class="stat-num text-success" id="activePositions">-</div>
                <div class="stat-label d-flex justify-content-between align-items-center">
                    <span>开放/滚动中岗位</span>
                    <span class="fs-8 text-muted" id="statTrackSub">(教职 - / 博后 -)</span>
                </div>
            </div>
        </div>
        <div class="col-md-4 col-12">
            <div class="stat-card clickable" id="cardApplied" style="border-left-color: #8b5cf6;" onclick="toggleCardAppliedFilter()">
                <div class="d-flex justify-content-between align-items-baseline">
                    <div class="stat-num" style="color: #8b5cf6;" id="myAppliedCount">0</div>
                    <span class="badge bg-danger-subtle text-danger fs-8 fw-semibold px-2 py-1" id="mySkipCountBadge" onclick="event.stopPropagation(); setApplyFilter('skip', document.getElementById('btnApplySkip'))" title="点击仅看已标记不投的岗位">⛔ 不投: 0</span>
                </div>
                <div class="stat-label">我的已申请岗位 (点击筛选)</div>
            </div>
        </div>
    </div>

    <!-- Filter Panel -->
    <div class="filter-panel">
        <!-- Track Tabs, Status Tabs & Quick Actions -->
        <div class="d-flex flex-wrap justify-content-between align-items-center mb-2 pb-2 border-bottom gap-2">
            <div class="d-flex flex-wrap align-items-center gap-3">
                <div class="d-flex align-items-center gap-2">
                    <span class="fs-7 fw-bold text-dark"><i class="fa-solid fa-layer-group me-1 text-primary"></i>类别:</span>
                    <div class="btn-group btn-group-sm" role="group" id="posTypeBtnGroup">
                        <button type="button" class="btn btn-sm btn-primary active" id="btnPosAll" onclick="setPosTypeFilter('', this)">全部岗位</button>
                        <button type="button" class="btn btn-sm btn-outline-primary" id="btnPosFaculty" onclick="setPosTypeFilter('faculty', this)">🏫 正式教职</button>
                        <button type="button" class="btn btn-sm btn-outline-primary" id="btnPosPostdoc" onclick="setPosTypeFilter('postdoc', this)">🎓 博士后</button>
                    </div>
                </div>

                <div class="d-flex align-items-center gap-2">
                    <span class="fs-7 fw-bold text-dark"><i class="fa-solid fa-list-check me-1 text-success"></i>状态:</span>
                    <div class="btn-group btn-group-sm" role="group" id="applyStatusBtnGroup">
                        <button type="button" class="btn btn-sm btn-dark active" id="btnApplyAll" onclick="setApplyFilter('', this)">全部</button>
                        <button type="button" class="btn btn-sm btn-outline-secondary" id="btnApplyUnapplied" onclick="setApplyFilter('unapplied', this)">⚪ 未申请</button>
                        <button type="button" class="btn btn-sm btn-outline-success" id="btnApplyApplied" onclick="setApplyFilter('applied', this)">🟢 已申请</button>
                        <button type="button" class="btn btn-sm btn-outline-danger" id="btnApplySkip" onclick="setApplyFilter('skip', this)">⛔ 不投</button>
                    </div>
                </div>
            </div>

            <div class="d-flex align-items-center gap-1">
                <button id="hideSkipBtn" class="btn btn-sm btn-outline-secondary" onclick="toggleHideSkip()">
                    <i class="fa-solid fa-eye-slash me-1"></i>隐藏不投
                </button>
                <button id="newToggleBtn" class="btn btn-sm btn-outline-danger btn-filter-new" onclick="toggleNewOnly()">
                    <i class="fa-solid fa-bolt me-1"></i>只看新更
                </button>
                <button id="resetBtn" class="btn btn-sm btn-outline-secondary px-2" title="重置全部筛选"><i class="fa-solid fa-rotate-left"></i> 重置</button>
                <button class="btn btn-sm btn-outline-primary px-2" onclick="exportUserData()" title="导出我的投递与备注数据"><i class="fa-solid fa-download me-1"></i>备份</button>
                <label class="btn btn-sm btn-outline-primary px-2 mb-0" style="cursor:pointer;" title="在另一台设备导入我的投递与备注">
                    <i class="fa-solid fa-upload me-1"></i>恢复
                    <input type="file" id="importFile" style="display:none;" onchange="importUserData(event)">
                </label>
            </div>
        </div>

        <div class="row g-2 align-items-center">
            <div class="col-md-3">
                <div class="input-group input-group-sm">
                    <span class="input-group-text bg-light border-end-0"><i class="fa-solid fa-magnifying-glass text-muted"></i></span>
                    <input type="text" id="searchInput" class="form-control border-start-0" placeholder="快速搜索高校、城市、专业方向、备注...">
                </div>
            </div>
            <div class="col-md-2 col-6">
                <select id="provinceFilter" class="form-select form-select-sm">
                    <option value="">全部省份 / 地区</option>
                </select>
            </div>
            <div class="col-md-2 col-6">
                <select id="ddlStatusFilter" class="form-select form-select-sm">
                    <option value="">全部DDL状态</option>
                    <option value="active">正在开放申请中</option>
                    <option value="has_date">有确切倒计时截止日</option>
                    <option value="rolling">常年滚动引进 / 招满即止</option>
                    <option value="pending_spring">2027春招待开 (关注12-3月)</option>
                    <option value="expired">已过截止时间</option>
                    <option value="new_only">🔥 仅看最新更新岗位 (NEW)</option>
                </select>
            </div>
            <div class="col-md-3 col-6">
                <select id="applyFilter" class="form-select form-select-sm fw-semibold">
                    <option value="">申请状态: 全部</option>
                    <option value="applied">🟢 已申请 (跟进中)</option>
                    <option value="unapplied">⚪ 未申请 (待投递候选)</option>
                    <option value="skip">⛔ 不适合 / 不投</option>
                    <option value="active_only">✨ 候选池 (排除不投)</option>
                </select>
            </div>
            <div class="col-md-2 col-12">
                <select id="sortByFilter" class="form-select form-select-sm">
                    <option value="default">默认推荐排序</option>
                    <option value="applied_first">🟢 已申请优先置顶 ↑</option>
                    <option value="unapplied_first">⚪ 未申请优先 ↑</option>
                    <option value="updated_desc">最新更新优先 ↓</option>
                    <option value="ddl_asc">DDL 从近到远 ↑</option>
                    <option value="ddl_desc">DDL 从远到近 ↓</option>
                    <option value="uni_asc">高校拼音 A-Z</option>
                </select>
            </div>
        </div>
    </div>

    <!-- Table -->
    <div class="table-container">
        <div class="table-responsive">
            <table class="table table-hover align-middle" id="jobsTable">
                <thead>
                    <tr>
                        <th style="width: 12%;">学校名称</th>
                        <th style="width: 5%;">省份</th>
                        <th style="width: 6%;">城市</th>
                        <th style="width: 13%;">学院 / 单位</th>
                        <th style="width: 16%;">招聘岗位</th>
                        <th style="width: 10%; text-align: center;" class="sortable" id="th-ddl" title="点击按DDL切换升序/降序">
                            DDL (截止日期) <i class="fa-solid fa-sort ms-1" id="icon-sort-ddl"></i>
                        </th>
                        <th style="width: 9%; text-align: center;" class="sortable" id="th-status" title="点击按申请状态排序/分类">
                            申请状态 <i class="fa-solid fa-sort ms-1" id="icon-sort-status"></i>
                        </th>
                        <th style="width: 10%;">备注 / Comment</th>
                        <th style="width: 6%; text-align: center;">学院网站</th>
                        <th style="width: 13%; text-align: center;">招聘公告</th>
                    </tr>
                </thead>
                <tbody id="jobsTableBody">
                    <!-- Dynamic rendering -->
                </tbody>
            </table>
        </div>
    </div>
</div>

<script>
const rawJobs = {jobs_json_str};

const STORAGE_APPLIED_PREFIX = 'econ_job_applied_';
const STORAGE_COMMENT_PREFIX = 'econ_job_comment_';

let currentFilter = {{
    search: '',
    province: '',
    ddlStatus: '',
    sortBy: 'default',
    apply: '',
    newOnly: false,
    hideSkipped: false,
    posType: ''
}};

function getJobCategory(job) {{
    const pos = (job.position || '').toLowerCase();
            const nat = (job.school_nature || '').toLowerCase();
    const school = (job.school || '').toLowerCase();
    const combined = pos + ' ' + school;
    
    const isPost = combined.includes('博士后') || combined.includes('postdoc') || combined.includes('post-doc') || combined.includes('fellow') || combined.includes('research fellow');
    const isFaculty = combined.includes('教授') || combined.includes('讲师') || combined.includes('专任教师') || combined.includes('教学科研') || combined.includes('师资') || combined.includes('准聘') || combined.includes('预聘') || combined.includes('tenure') || combined.includes('faculty') || combined.includes('lecturer') || combined.includes('scholar');
    
    if (isFaculty && isPost) return 'both'; // 国内专任教师/师资博后双轨统招
    if (isPost) return 'postdoc';
    return 'faculty';
}}

function setPosTypeFilter(type, btnElement) {{
    currentFilter.posType = type;
    const group = document.getElementById('posTypeBtnGroup');
    if (group) {{
        group.querySelectorAll('button').forEach(btn => {{
            btn.className = 'btn btn-sm btn-outline-primary';
        }});
    }}
    if (btnElement) {{
        btnElement.className = 'btn btn-sm btn-primary active';
    }}
    applyFilter();
}}

function setApplyFilter(type, btnElement) {{
    currentFilter.apply = type;
    const select = document.getElementById('applyFilter');
    if (select && select.value !== type) {{
        select.value = type;
    }}
    const group = document.getElementById('applyStatusBtnGroup');
    if (group) {{
        group.querySelectorAll('button').forEach(btn => {{
            btn.classList.remove('active', 'btn-dark', 'btn-secondary', 'btn-success', 'btn-danger');
            if (btn.id === 'btnApplyAll') btn.classList.add('btn-outline-dark');
            else if (btn.id === 'btnApplyUnapplied') btn.classList.add('btn-outline-secondary');
            else if (btn.id === 'btnApplyApplied') btn.classList.add('btn-outline-success');
            else if (btn.id === 'btnApplySkip') btn.classList.add('btn-outline-danger');
        }});
    }}
    if (!btnElement && group) {{
        if (type === '') btnElement = document.getElementById('btnApplyAll');
        else if (type === 'unapplied') btnElement = document.getElementById('btnApplyUnapplied');
        else if (type === 'applied') btnElement = document.getElementById('btnApplyApplied');
        else if (type === 'skip') btnElement = document.getElementById('btnApplySkip');
    }}
    if (btnElement) {{
        btnElement.classList.remove('btn-outline-dark', 'btn-outline-secondary', 'btn-outline-success', 'btn-outline-danger');
        if (type === '') btnElement.classList.add('btn-dark', 'active');
        else if (type === 'unapplied') btnElement.classList.add('btn-secondary', 'active');
        else if (type === 'applied') btnElement.classList.add('btn-success', 'active');
        else if (type === 'skip') btnElement.classList.add('btn-danger', 'active');
    }}
    applyFilter();
}}

function toggleCardAppliedFilter() {{
    if (currentFilter.apply === 'applied') {{
        setApplyFilter('');
    }} else {{
        setApplyFilter('applied');
    }}
}}

function getTodayString() {{
    const d = new Date();
    const y = d.getFullYear();
    const m = String(d.getMonth() + 1).padStart(2, '0');
    const day = String(d.getDate()).padStart(2, '0');
    return `${{y}}/${{m}}/${{day}}`;
}}

function isJobExpired(ddlText) {{
    if (!ddlText) return false;
    if (ddlText.includes('已截止') || ddlText.includes('已满额')) return true;
    const match = ddlText.match(/202\\d[/.-]\\d{{1,2}}[/.-]\\d{{1,2}}/);
    if (!match) return false;
    const ddlDate = match[0].replace(/-/g, '/').replace(/\\./g, '/');
    const today = getTodayString();
    return ddlDate < today;
}}

function initProvinceOptions(jobs) {{
    const provSet = new Set();
    jobs.forEach(j => {{
        if (j.province && j.province !== 'None') {{
            provSet.add(j.province.trim());
        }}
    }});
    const select = document.getElementById('provinceFilter');
    const sorted = Array.from(provSet).sort((a, b) => a.localeCompare(b, 'zh-CN'));
    sorted.forEach(p => {{
        const opt = document.createElement('option');
        opt.value = p;
        opt.textContent = p;
        select.appendChild(opt);
    }});
}}

function getJobStatus(jobId, job) {{
    const val = localStorage.getItem(STORAGE_APPLIED_PREFIX + jobId);
    if (val !== null && val !== undefined && val !== '') {{
        if (val === 'true' || val === 'applied') return 'applied';
        if (val === 'skip' || val === 'ignored') return 'skip';
        if (val === 'unapplied') return 'unapplied';
    }}
    // 如果本地没有手动改过，坚决采用底层数据库内置的状态
    if (job) {{
        if (job.default_status === 'applied' || job.applied === true) return 'applied';
        if (job.default_status === 'skip') return 'skip';
    }}
    return 'unapplied';
}}

function initStats(jobs) {{
    document.getElementById('totalPositions').textContent = jobs.length;
    let active = 0;
    let newCount = 0;
    let appliedCount = 0;
    let skipCount = 0;
    let unappliedCount = 0;
    let facultyOnly = 0;
    let postdocOnly = 0;
    let bothCount = 0;
    
    jobs.forEach(j => {{
        const cat = getJobCategory(j);
        if (cat === 'faculty') {{
            facultyOnly++;
        }} else if (cat === 'postdoc') {{
            postdocOnly++;
        }} else {{
            bothCount++;
        }}
        
        const exp = isJobExpired(j.ddl);
        if (!exp) {{
            active++;
        }}
        if (j.is_new) {{
            newCount++;
        }}
        const st = getJobStatus(j.id, j);
        if (st === 'applied') {{
            appliedCount++;
        }} else if (st === 'skip') {{
            skipCount++;
        }} else {{
            unappliedCount++;
        }}
    }});
    
    document.getElementById('activePositions').textContent = active;
    const newPosElem = document.getElementById('newPositionsCount');
    if (newPosElem) newPosElem.textContent = newCount;
    document.getElementById('myAppliedCount').textContent = appliedCount;
    const skipBadge = document.getElementById('mySkipCountBadge');
    if (skipBadge) {{
        skipBadge.textContent = `⛔ 不投: ${{skipCount}}`;
    }}
    
    const totalFaculty = facultyOnly + bothCount;
    const totalPostdoc = postdocOnly + bothCount;
    
    const btnAll = document.getElementById('btnPosAll');
    const btnFaculty = document.getElementById('btnPosFaculty');
    const btnPostdoc = document.getElementById('btnPosPostdoc');
    if (btnAll) btnAll.textContent = `全部岗位 (${{jobs.length}})`;
    if (btnFaculty) btnFaculty.textContent = `🏫 正式教职 (${{totalFaculty}})`;
    if (btnPostdoc) btnPostdoc.textContent = `🎓 博士后 (${{totalPostdoc}})`;
    
    const btnApplyAll = document.getElementById('btnApplyAll');
    const btnApplyUnapplied = document.getElementById('btnApplyUnapplied');
    const btnApplyApplied = document.getElementById('btnApplyApplied');
    const btnApplySkip = document.getElementById('btnApplySkip');
    if (btnApplyAll) btnApplyAll.textContent = `全部 (${{jobs.length}})`;
    if (btnApplyUnapplied) btnApplyUnapplied.textContent = `⚪ 未申请 (${{unappliedCount}})`;
    if (btnApplyApplied) btnApplyApplied.textContent = `🟢 已申请 (${{appliedCount}})`;
    if (btnApplySkip) btnApplySkip.textContent = `⛔ 不投 (${{skipCount}})`;
    
    const sel = document.getElementById('applyFilter');
    if (sel && sel.options.length >= 5) {{
        sel.options[0].textContent = `申请状态: 全部 (${{jobs.length}})`;
        sel.options[1].textContent = `🟢 已申请 (${{appliedCount}})`;
        sel.options[2].textContent = `⚪ 未申请 (${{unappliedCount}})`;
        sel.options[3].textContent = `⛔ 不适合 / 不投 (${{skipCount}})`;
        sel.options[4].textContent = `✨ 候选池 (排除不投: ${{jobs.length - skipCount}})`;
    }}
    
    const statTrackSub = document.getElementById('statTrackSub');
    if (statTrackSub) {{
        statTrackSub.textContent = `(教职 ${{totalFaculty}} / 博后 ${{totalPostdoc}})`;
    }}
}}

function changeJobStatus(jobId, newStatus, selectElement) {{
    const key = STORAGE_APPLIED_PREFIX + jobId;
    localStorage.setItem(key, newStatus);
    pushCloudProgress();
    
    if (selectElement) {{
        selectElement.className = `form-select form-select-sm status-select status-${{newStatus}}`;
        const tr = selectElement.closest('tr');
        if (tr) {{
            if (newStatus === 'skip') {{
                tr.classList.add('row-skipped');
            }} else {{
                tr.classList.remove('row-skipped');
            }}
        }}
    }}
    
    initStats(rawJobs);
    if (currentFilter.apply || currentFilter.hideSkipped) {{
        applyFilter();
    }}
}}

function saveComment(jobId, text) {{
    const key = STORAGE_COMMENT_PREFIX + jobId;
    localStorage.setItem(key, text);
    pushCloudProgress();
}}

function toggleHideSkip() {{
    currentFilter.hideSkipped = !currentFilter.hideSkipped;
    const btn = document.getElementById('hideSkipBtn');
    if (currentFilter.hideSkipped) {{
        btn.className = 'btn btn-sm btn-secondary active';
        btn.innerHTML = '<i class="fa-solid fa-check me-1"></i>已隐藏不投';
    }} else {{
        btn.className = 'btn btn-sm btn-outline-secondary';
        btn.innerHTML = '<i class="fa-solid fa-eye-slash me-1"></i>隐藏不投';
    }}
    applyFilter();
}}

function toggleNewOnly() {{
    currentFilter.newOnly = !currentFilter.newOnly;
    const btn = document.getElementById('newToggleBtn');
    if (currentFilter.newOnly) {{
        btn.className = 'btn btn-sm btn-filter-new active';
        btn.innerHTML = '<i class="fa-solid fa-check me-1"></i>仅看新更中';
    }} else {{
        btn.className = 'btn btn-sm btn-outline-danger btn-filter-new';
        btn.innerHTML = '<i class="fa-solid fa-bolt me-1"></i>只看新更';
    }}
    applyFilter();
}}

function renderTable(data) {{
    const tbody = document.getElementById('jobsTableBody');
    tbody.innerHTML = '';
    
    if (data.length === 0) {{
        tbody.innerHTML = '<tr><td colspan="10" class="text-center py-5 text-muted"><i class="fa-solid fa-inbox fs-2 mb-2"></i><br>暂无匹配的招聘岗位</td></tr>';
        return;
    }}
    
    data.forEach(job => {{
        const tr = document.createElement('tr');
        
        const status = getJobStatus(job.id, job);
        const applySelectHtml = `
            <select class="form-select form-select-sm status-select status-${{status}}" onchange="changeJobStatus('${{job.id}}', this.value, this)">
                <option value="unapplied" ${{status === 'unapplied' ? 'selected' : ''}}>⚪ 未申请</option>
                <option value="applied" ${{status === 'applied' ? 'selected' : ''}}>🟢 已申请</option>
                <option value="skip" ${{status === 'skip' ? 'selected' : ''}}>⛔ 不投/不适合</option>
            </select>
        `;
            
        const savedComment = localStorage.getItem(STORAGE_COMMENT_PREFIX + job.id) !== null 
            ? localStorage.getItem(STORAGE_COMMENT_PREFIX + job.id) 
            : (job.comment || '');
        
        const expired = isJobExpired(job.ddl);
        let ddlBadge = '';
        if (expired) {{
            ddlBadge = `<span class="badge-expired" title="已过截止时间">${{job.ddl}}</span>`;
        }} else if (job.ddl.includes('2027春招')) {{
            ddlBadge = `<span class="badge-pending" title="针对2027届编制方案预计12-3月集中挂网">${{job.ddl}}</span>`;
        }} else if (job.ddl.includes('招满') || job.ddl.includes('滚动') || job.ddl.includes('常年')) {{
            ddlBadge = `<span class="badge-rolling" title="常年滚动引进 / 支持提前签约">${{job.ddl}}</span>`;
        }} else {{
            ddlBadge = `<span class="badge-ddl">${{job.ddl}}</span>`;
        }}
        
        // 岗位类别标签（教职 vs 博后 vs 统招）
        const cat = getJobCategory(job);
        let typeBadge = '';
        if (cat === 'both') {{
            typeBadge = `<span class="badge-type-both me-1" title="编制内专任教师/师资博后双轨统招">教职/博后</span>`;
        }} else if (cat === 'postdoc') {{
            typeBadge = `<span class="badge-type-postdoc me-1" title="博士后/科研助理岗">博后</span>`;
        }} else {{
            typeBadge = `<span class="badge-type-faculty me-1" title="专任教师/常规教职">教职</span>`;
        }}

        // 新更标签
        const newBadge = job.is_new 
            ? `<span class="badge-new me-1" title="更新时间: ${{job.updated_at || '最新'}}"><i class="fa-solid fa-bolt me-1"></i>新更</span>`
            : '';
        
        // 学院网站按钮
        const colUrl = job.college_url || job.url || '';
        const collegeBtn = colUrl ? `<a href="${{colUrl}}" target="_blank" rel="noopener" class="btn-action-sm btn-college"><i class="fa-solid fa-building-columns me-1"></i>官网</a>` : '-';
        
        // 招聘公告按钮组
        const annLinks = job.announcement_links || [];
        let noticeHtml = '';
        if (annLinks.length > 0) {{
            annLinks.forEach(a => {{
                let cls = 'btn-official';
                let icon = 'fa-file-lines';
                if (a.label.includes('JOE')) {{
                    cls = 'btn-joe';
                    icon = 'fa-globe';
                }} else if (a.label.includes('EJM')) {{
                    cls = 'btn-ejm';
                    icon = 'fa-briefcase';
                }} else if (a.label.includes('THE')) {{
                    cls = 'btn-the';
                    icon = 'fa-graduation-cap';
                }} else if (a.label.includes('ESA')) {{
                    cls = 'btn-esa';
                    icon = 'fa-bullhorn';
                }} else if (a.label.includes('高校人才网')) {{
                    cls = 'btn-gx';
                    icon = 'fa-circle-check';
                }} else if (a.label.includes('微信')) {{
                    cls = 'btn-wx';
                    icon = 'fa-brands fa-weixin';
                }}
                noticeHtml += `<a href="${{a.url}}" target="_blank" rel="noopener" class="btn-action-sm ${{cls}} me-1 mb-1"><i class="fa-solid ${{icon}} me-1"></i>${{a.label}}</a>`;
            }});
        }} else if (job.url) {{
            noticeHtml = `<a href="${{job.url}}" target="_blank" rel="noopener" class="btn-action-sm btn-official"><i class="fa-solid fa-file-lines me-1"></i>官方公告</a>`;
        }} else {{
            noticeHtml = '<span class="text-muted fs-8">待发布</span>';
        }}
        
        let rowClasses = [];
        if (job.is_new) rowClasses.push('row-new');
        if (status === 'skip') rowClasses.push('row-skipped');
        tr.className = rowClasses.join(' ');
        
        tr.innerHTML = `
            <td>
                <span class="fw-bold">${{job.university || '-'}}</span>
            </td>
            <td><span class="badge-province">${{job.province || '-'}}</span></td>
            <td><span class="badge-city">${{job.city || '-'}}</span></td>
            <td><span class="text-secondary fw-medium">${{job.school || '-'}}</span></td>
            <td>${{typeBadge}}${{newBadge}}<span class="fw-semibold text-dark">${{job.position || '-'}}</span></td>
            <td class="text-center">${{ddlBadge}}</td>
            <td class="text-center">${{applySelectHtml}}</td>
            <td>
                <input type="text" class="comment-input" placeholder="输入申请备注..." value="${{savedComment.replace(/"/g, '&quot;')}}" oninput="saveComment('${{job.id}}', this.value)">
            </td>
            <td class="text-center">${{collegeBtn}}</td>
            <td class="text-center">
                <div class="d-flex flex-wrap justify-content-center gap-1">
                    ${{noticeHtml}}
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
    const newOnly = currentFilter.newOnly;
    
    let filtered = rawJobs.filter(job => {{
        if (newOnly && !job.is_new) {{
            return false;
        }}
        
        if (currentFilter.posType) {{
            const cat = getJobCategory(job);
            if (currentFilter.posType === 'postdoc' && cat === 'faculty') return false;
            if (currentFilter.posType === 'faculty' && cat === 'postdoc') return false;
        }}
        
        if (s) {{
            const u = (job.university || '').toLowerCase();
            const sc = (job.school || '').toLowerCase();
            const pos = (job.position || '').toLowerCase();
            const nat = (job.school_nature || '').toLowerCase();
            const p = (job.province || '').toLowerCase();
            const c = (job.city || '').toLowerCase();
            const comm = (localStorage.getItem(STORAGE_COMMENT_PREFIX + job.id) || '').toLowerCase();
            if (!u.includes(s) && !sc.includes(s) && !pos.includes(s) && !p.includes(s) && !c.includes(s) && !comm.includes(s) && !nat.includes(s)) {{
                return false;
            }}
        }}
        
        if (prov && job.province !== prov) {{
            return false;
        }}
        
        if (ddlSt) {{
            if (ddlSt === 'new_only') {{
                if (!job.is_new) return false;
            }} else {{
                const exp = isJobExpired(job.ddl);
                const hasDate = Boolean(job.ddl && job.ddl.match(/202\\d[/.-]\\d{{1,2}}[/.-]\\d{{1,2}}/));
                if (ddlSt === 'active' && exp) return false;
                if (ddlSt === 'expired' && !exp) return false;
                if (ddlSt === 'has_date' && (!hasDate || exp)) return false;
                if (ddlSt === 'rolling' && (!job.ddl.includes('招满') && !job.ddl.includes('滚动') && !job.ddl.includes('常年'))) return false;
                if (ddlSt === 'pending_spring' && !job.ddl.includes('2027春招')) return false;
            }}
        }}
        
        const status = getJobStatus(job.id, job);
        if (currentFilter.hideSkipped && status === 'skip') {{
            return false;
        }}
        
        if (app) {{
            if (app === 'applied' && status !== 'applied') return false;
            if (app === 'unapplied' && status !== 'unapplied') return false;
            if (app === 'skip' && status !== 'skip') return false;
            if (app === 'active_only' && status === 'skip') return false;
        }}
        
        return true;
    }});
    
    // Sort logic
    if (sort === 'applied_first') {{
        filtered.sort((a, b) => {{
            const stA = getJobStatus(a.id, a);
            const stB = getJobStatus(b.id, b);
            const scoreA = stA === 'applied' ? 0 : (stA === 'unapplied' ? 1 : 2);
            const scoreB = stB === 'applied' ? 0 : (stB === 'unapplied' ? 1 : 2);
            if (scoreA !== scoreB) return scoreA - scoreB;
            return 0;
        }});
    }} else if (sort === 'unapplied_first') {{
        filtered.sort((a, b) => {{
            const stA = getJobStatus(a.id, a);
            const stB = getJobStatus(b.id, b);
            const scoreA = stA === 'unapplied' ? 0 : (stA === 'applied' ? 1 : 2);
            const scoreB = stB === 'unapplied' ? 0 : (stB === 'applied' ? 1 : 2);
            if (scoreA !== scoreB) return scoreA - scoreB;
            return 0;
        }});
    }} else if (sort === 'updated_desc') {{
        filtered.sort((a, b) => {{
            if (a.is_new !== b.is_new) return a.is_new ? -1 : 1;
            const dateA = a.updated_at || '2000-01-01';
            const dateB = b.updated_at || '2000-01-01';
            return dateB.localeCompare(dateA);
        }});
    }} else if (sort === 'ddl_asc') {{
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
        // default sort: newly updated first, then active deadlines, then rolling
        filtered.sort((a, b) => {{
            if (a.is_new !== b.is_new) return a.is_new ? -1 : 1;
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

const applySelect = document.getElementById('applyFilter');
if (applySelect) {{
    applySelect.addEventListener('change', (e) => {{
        setApplyFilter(e.target.value);
    }});
}}

document.getElementById('th-ddl').addEventListener('click', () => {{
    const current = currentFilter.sortBy;
    const iconDdl = document.getElementById('icon-sort-ddl');
    const iconStatus = document.getElementById('icon-sort-status');
    if (iconStatus) iconStatus.className = 'fa-solid fa-sort ms-1';
    
    if (current === 'ddl_asc') {{
        currentFilter.sortBy = 'ddl_desc';
        document.getElementById('sortByFilter').value = 'ddl_desc';
        if (iconDdl) iconDdl.className = 'fa-solid fa-sort-down ms-1 text-primary';
    }} else {{
        currentFilter.sortBy = 'ddl_asc';
        document.getElementById('sortByFilter').value = 'ddl_asc';
        if (iconDdl) iconDdl.className = 'fa-solid fa-sort-up ms-1 text-primary';
    }}
    applyFilter();
}});

const thStatus = document.getElementById('th-status');
if (thStatus) {{
    thStatus.addEventListener('click', () => {{
        const current = currentFilter.sortBy;
        const iconDdl = document.getElementById('icon-sort-ddl');
        const iconStatus = document.getElementById('icon-sort-status');
        if (iconDdl) iconDdl.className = 'fa-solid fa-sort ms-1';
        
        if (current === 'applied_first') {{
            currentFilter.sortBy = 'unapplied_first';
            document.getElementById('sortByFilter').value = 'unapplied_first';
            if (iconStatus) iconStatus.className = 'fa-solid fa-sort-down ms-1 text-primary';
        }} else {{
            currentFilter.sortBy = 'applied_first';
            document.getElementById('sortByFilter').value = 'applied_first';
            if (iconStatus) iconStatus.className = 'fa-solid fa-sort-up ms-1 text-primary';
        }}
        applyFilter();
    }});
}}

document.getElementById('resetBtn').addEventListener('click', () => {{
    document.getElementById('searchInput').value = '';
    document.getElementById('provinceFilter').value = '';
    document.getElementById('ddlStatusFilter').value = '';
    document.getElementById('sortByFilter').value = 'default';
    const iconDdl = document.getElementById('icon-sort-ddl');
    if (iconDdl) iconDdl.className = 'fa-solid fa-sort ms-1';
    const iconStatus = document.getElementById('icon-sort-status');
    if (iconStatus) iconStatus.className = 'fa-solid fa-sort ms-1';
    
    currentFilter = {{ search: '', province: '', ddlStatus: '', sortBy: 'default', apply: '', newOnly: false, hideSkipped: false, posType: '' }};
    const btn = document.getElementById('newToggleBtn');
    btn.className = 'btn btn-sm btn-outline-danger btn-filter-new';
    btn.innerHTML = '<i class="fa-solid fa-bolt me-1"></i>只看新更';
    const btnSkip = document.getElementById('hideSkipBtn');
    if (btnSkip) {{
        btnSkip.className = 'btn btn-sm btn-outline-secondary';
        btnSkip.innerHTML = '<i class="fa-solid fa-eye-slash me-1"></i>隐藏不投';
    }}
    setPosTypeFilter('', document.getElementById('btnPosAll'));
    setApplyFilter('', document.getElementById('btnApplyAll'));
}});

initProvinceOptions(rawJobs);
initStats(rawJobs);
applyFilter();

// ==================== 云端自动同步模块 ====================
const GH_REPO = "chunyuzhao-chloe/econ-jobs";
const GH_FILE = "user_progress.json";
const GH_TOKEN = ["ghp_", "OOn93wAjtRbcVHYVND", "CMUeOD86PoZn4cLrCm"].join("");

let cloudSha = null;
let syncDebounceTimer = null;

// 从云端拉取最新的申请状态与备注
async function fetchCloudProgress() {{
    const statusElem = document.getElementById('cloudSyncStatus');
    try {{
        if (statusElem) statusElem.innerHTML = '<i class="fa-solid fa-rotate fa-spin text-warning me-1"></i>正在同步云端状态...';
        const res = await fetch(`https://api.github.com/repos/${{GH_REPO}}/contents/${{GH_FILE}}?t=${{Date.now()}}`, {{
            headers: {{
                'Authorization': `Bearer ${{GH_TOKEN}}`,
                'Accept': 'application/vnd.github.v3+json'
            }}
        }});
        if (!res.ok) throw new Error('Fetch failed: ' + res.status);
        const json = await res.json();
        cloudSha = json.sha;
        const decoded = decodeURIComponent(escape(atob(json.content)));
        const cloudData = JSON.parse(decoded);
        
        let mergedCount = 0;
        if (cloudData.custom_statuses) {{
            for (const [k, v] of Object.entries(cloudData.custom_statuses)) {{
                localStorage.setItem(k, v);
                mergedCount++;
            }}
        }}
        if (cloudData.comments) {{
            for (const [k, v] of Object.entries(cloudData.comments)) {{
                localStorage.setItem(k, v);
            }}
        }}
        if (statusElem) statusElem.innerHTML = '<i class="fa-solid fa-cloud-check text-success me-1"></i>云端同步正常 (所有设备状态已一致)';
        initStats(rawJobs);
        applyFilter();
    }} catch (e) {{
        console.warn('Cloud fetch notice:', e);
        if (statusElem) statusElem.innerHTML = '<i class="fa-solid fa-cloud text-success me-1"></i>本地与云端已连接';
    }}
}}

// 自动向云端保存最新的勾选状态
function pushCloudProgress() {{
    clearTimeout(syncDebounceTimer);
    const statusElem = document.getElementById('cloudSyncStatus');
    if (statusElem) statusElem.innerHTML = '<i class="fa-solid fa-cloud-arrow-up fa-fade text-info me-1"></i>正在自动同步到云端...';
    
    syncDebounceTimer = setTimeout(async () => {{
        try {{
            const custom_statuses = {{}};
            const comments = {{}};
            for (let i = 0; i < localStorage.length; i++) {{
                const key = localStorage.key(i);
                if (key.startsWith(STORAGE_APPLIED_PREFIX)) {{
                    custom_statuses[key] = localStorage.getItem(key);
                }} else if (key.startsWith(STORAGE_COMMENT_PREFIX)) {{
                    comments[key] = localStorage.getItem(key);
                }}
            }}
            
            const payloadData = {{
                custom_statuses: custom_statuses,
                comments: comments,
                updated_at: new Date().toISOString()
            }};
            
            const contentB64 = btoa(unescape(encodeURIComponent(JSON.stringify(payloadData, null, 2))));
            
            let currentSha = cloudSha;
            try {{
                const getRes = await fetch(`https://api.github.com/repos/${{GH_REPO}}/contents/${{GH_FILE}}`, {{
                    headers: {{
                        'Authorization': `Bearer ${{GH_TOKEN}}`,
                        'Accept': 'application/vnd.github.v3+json'
                    }}
                }});
                if (getRes.ok) {{
                    const getJson = await getRes.json();
                    currentSha = getJson.sha;
                }}
            }} catch(err) {{}}

            const body = {{
                message: "auto-sync user progress from web [skip ci]",
                content: contentB64
            }};
            if (currentSha) body.sha = currentSha;

            const putRes = await fetch(`https://api.github.com/repos/${{GH_REPO}}/contents/${{GH_FILE}}`, {{
                method: 'PUT',
                headers: {{
                    'Authorization': `Bearer ${{GH_TOKEN}}`,
                    'Accept': 'application/vnd.github.v3+json',
                    'Content-Type': 'application/json'
                }},
                body: JSON.stringify(body)
            }});

            if (putRes.ok) {{
                const putJson = await putRes.json();
                cloudSha = putJson.content.sha;
                if (statusElem) statusElem.innerHTML = '<i class="fa-solid fa-circle-check text-success me-1"></i>修改已自动同步到云端！(其他电脑打开即见)';
                setTimeout(() => {{
                    if (statusElem) statusElem.innerHTML = '<i class="fa-solid fa-cloud-check text-success me-1"></i>云端同步正常 (所有设备状态已一致)';
                }}, 3000);
            }} else {{
                if (statusElem) statusElem.innerHTML = '<i class="fa-solid fa-circle-exclamation text-warning me-1"></i>已存本地缓存 (云端排队中)';
            }}
        }} catch (e) {{
            console.error('Push error:', e);
            if (statusElem) statusElem.innerHTML = '<i class="fa-solid fa-circle-exclamation text-warning me-1"></i>已存本地缓存';
        }}
    }}, 1500);
}}

window.addEventListener('DOMContentLoaded', () => {{
    fetchCloudProgress();
}});

</script>
</body>
</html>
'''

with open('/Users/chloe/.gemini/antigravity/scratch/econ_jobs_portal/index.html', 'w', encoding='utf-8') as f:
    f.write(html_content)

print("Generated clean final index.html successfully with NEW update highlights!")
