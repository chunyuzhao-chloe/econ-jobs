import json

with open('/Users/chloe/.gemini/antigravity/scratch/econ_jobs_portal/jobs_full_database.json', 'r', encoding='utf-8') as f:
    jobs_data = json.load(f)

html_template = '''<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>全球经济学教职与博士后招聘公告全景看板 (中国/欧洲/加拿大/澳洲)</title>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
    <style>
        :root {
            --primary: #1e3a8a;
            --primary-light: #2563eb;
            --secondary: #0f766e;
            --bg: #f8fafc;
            --surface: #ffffff;
            --text-main: #0f172a;
            --text-muted: #64748b;
            --border: #e2e8f0;
            --shadow-sm: 0 1px 2px 0 rgb(0 0 0 / 0.05);
            --shadow-md: 0 4px 6px -1px rgb(0 0 0 / 0.1), 0 2px 4px -2px rgb(0 0 0 / 0.1);
        }

        * { box-sizing: border-box; margin: 0; padding: 0; }
        body {
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "PingFang SC", "Microsoft YaHei", sans-serif;
            background-color: var(--bg);
            color: var(--text-main);
            line-height: 1.5;
            padding: 24px;
        }

        .container { max-width: 1650px; margin: 0 auto; }

        header {
            background: linear-gradient(135deg, #0f172a 0%, #1e3a8a 100%);
            color: white;
            padding: 28px 32px;
            border-radius: 14px;
            margin-bottom: 20px;
            box-shadow: var(--shadow-md);
        }

        header h1 {
            font-size: 24px;
            font-weight: 700;
            margin-bottom: 8px;
            letter-spacing: -0.02em;
        }

        header p { color: #cbd5e1; font-size: 13.5px; max-width: 1200px; line-height: 1.6; }

        .status-bar {
            display: flex;
            gap: 12px;
            margin-top: 16px;
            flex-wrap: wrap;
        }

        .badge {
            background: rgba(255, 255, 255, 0.15);
            padding: 4px 12px;
            border-radius: 9999px;
            font-size: 12.5px;
            font-weight: 500;
            backdrop-filter: blur(4px);
        }

        /* 统计卡片 */
        .stats-grid {
            display: grid;
            grid-template-columns: repeat(6, 1fr);
            gap: 14px;
            margin-bottom: 20px;
        }

        @media (max-width: 1200px) {
            .stats-grid { grid-template-columns: repeat(3, 1fr); }
        }
        @media (max-width: 700px) {
            .stats-grid { grid-template-columns: repeat(2, 1fr); }
        }

        .stat-card {
            background: var(--surface);
            padding: 14px 18px;
            border-radius: 12px;
            border: 1px solid var(--border);
            box-shadow: var(--shadow-sm);
        }

        .stat-card .label { font-size: 11.5px; font-weight: 600; color: var(--text-muted); text-transform: uppercase; }
        .stat-card .value { font-size: 22px; font-weight: 700; color: var(--text-main); margin-top: 2px; }
        .stat-card .sub { font-size: 11px; color: var(--text-muted); margin-top: 2px; }

        /* Filter Panel */
        .controls {
            background: var(--surface);
            padding: 18px 20px;
            border-radius: 12px;
            border: 1px solid var(--border);
            margin-bottom: 20px;
            box-shadow: var(--shadow-sm);
            display: grid;
            grid-template-columns: 2fr 1fr 1fr 1fr 1fr;
            gap: 14px;
            align-items: center;
        }

        @media (max-width: 1200px) {
            .controls { grid-template-columns: 1fr 1fr; }
        }
        @media (max-width: 700px) {
            .controls { grid-template-columns: 1fr; }
        }

        .input-group label {
            display: block;
            font-size: 11.5px;
            font-weight: 600;
            color: var(--text-muted);
            text-transform: uppercase;
            letter-spacing: 0.05em;
            margin-bottom: 5px;
        }

        input[type="text"], select {
            width: 100%;
            padding: 8px 12px;
            border-radius: 8px;
            border: 1px solid var(--border);
            background: #fff;
            color: var(--text-main);
            font-size: 13px;
            outline: none;
            transition: border-color 0.15s ease;
        }

        input[type="text"]:focus, select:focus {
            border-color: var(--primary-light);
            box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.15);
        }

        .count-summary {
            font-size: 13px;
            color: var(--text-muted);
            margin-bottom: 12px;
            font-weight: 500;
            display: flex;
            justify-content: space-between;
            align-items: center;
        }

        /* Table Design */
        .table-wrapper {
            background: var(--surface);
            border-radius: 12px;
            border: 1px solid var(--border);
            overflow-x: auto;
            box-shadow: var(--shadow-sm);
        }

        table {
            width: 100%;
            border-collapse: collapse;
            text-align: left;
            font-size: 12.5px;
        }

        th {
            background: #f1f5f9;
            color: #475569;
            font-weight: 600;
            padding: 12px 14px;
            border-bottom: 1px solid var(--border);
            white-space: nowrap;
        }

        td {
            padding: 14px;
            border-bottom: 1px solid var(--border);
            vertical-align: top;
        }

        tr:last-child td { border-bottom: none; }
        tr:hover td { background-color: #f8fafc; }

        .inst-title {
            font-weight: 700;
            color: var(--text-main);
            font-size: 13.5px;
        }

        .inst-tier {
            display: inline-block;
            font-size: 11px;
            padding: 1px 6px;
            border-radius: 4px;
            font-weight: 600;
            margin-top: 3px;
        }
        .tier-985 { background: #fee2e2; color: #991b1b; }
        .tier-211 { background: #fef3c7; color: #92400e; }
        .tier-one { background: #e0f2fe; color: #0369a1; }
        .tier-two { background: #f1f5f9; color: #475569; }
        .tier-private { background: #f3e8ff; color: #6b21a8; }
        .tier-oversea { background: #dcfce7; color: #166534; }
        .tier-aus { background: #ffedd5; color: #c2410c; }

        .inst-sub { font-size: 11.5px; color: var(--text-muted); margin-top: 3px; }

        .tag-school {
            display: inline-block;
            background: #e2e8f0;
            color: #1e293b;
            padding: 1px 6px;
            border-radius: 4px;
            font-size: 11px;
            font-weight: 600;
            margin-bottom: 4px;
        }

        .tag-field {
            display: inline-block;
            background: #f1f5f9;
            color: #334155;
            padding: 2px 7px;
            border-radius: 4px;
            font-size: 11px;
            margin: 2px 2px 2px 0;
            font-weight: 500;
        }

        .deadline-box {
            font-size: 12px;
            font-weight: 600;
            color: #b91c1c;
            line-height: 1.4;
        }

        .deadline-rolling { color: #0d9488; }

        .btn-link {
            display: inline-flex;
            align-items: center;
            gap: 4px;
            background: #eff6ff;
            color: #1d4ed8;
            padding: 6px 10px;
            border-radius: 6px;
            font-size: 11.5px;
            font-weight: 600;
            text-decoration: none;
            transition: all 0.15s ease;
            white-space: nowrap;
            border: 1px solid #bfdbfe;
        }

        .btn-link:hover {
            background: #1d4ed8;
            color: #fff;
            border-color: #1d4ed8;
        }
    </style>
</head>
<body>

<div class="container">
    <header>
        <h1>全球经济学招聘已发布公告全景看板 (China / Europe / Canada / Australia)</h1>
        <p>全景收录微观理论、市场设计、匹配理论、博弈机制与实验经济学方向的正式在招公告。<br>
        国内覆盖全办学层次（985/双一流、地方公办一本、公办二本、民办本科、中外合作）及全部二级学院（经济学院、管理学院、经管学院、金融学院）；海外全面覆盖欧洲、加拿大及澳大利亚顶尖博士后。</p>
        <div class="status-bar">
            <span class="badge">🏛️ 学校全覆盖: 985/211 / 省属公办一本 / 公办二本 / 民办 / 欧洲 / 加拿大 / 澳洲</span>
            <span class="badge">🏫 二级学院: 经济学院 / 商学院 / 经管学院 / 金融学院 / 市场设计中心</span>
            <span class="badge">🎯 方向: 微观理论 / 实验经济学 / 市场设计 (CMD) / 匹配理论 / 博弈机制</span>
        </div>
    </header>

    <div class="stats-grid">
        <div class="stat-card">
            <div class="label">全部在招公告</div>
            <div class="value" id="statTotal">-</div>
            <div class="sub">已发布且核验入口</div>
        </div>
        <div class="stat-card">
            <div class="label">985 / 211 / 双一流</div>
            <div class="value" id="statElite" style="color: #b91c1c;">-</div>
            <div class="sub">国际轨 + 事业编制常规轨</div>
        </div>
        <div class="stat-card">
            <div class="label">公办一本 / 二本院校</div>
            <div class="value" id="statPublic" style="color: #0369a1;">-</div>
            <div class="sub">直聘全额省属事业编制</div>
        </div>
        <div class="stat-card">
            <div class="label">民办本科 / 中外合作</div>
            <div class="value" id="statPrivate" style="color: #7c3aed;">-</div>
            <div class="sub">高额年薪 / 丰厚安家费</div>
        </div>
        <div class="stat-card">
            <div class="label">欧洲 / 加拿大博后</div>
            <div class="value" id="statOverseas" style="color: #059669;">-</div>
            <div class="sub">波恩/苏黎世/多大/UBC等</div>
        </div>
        <div class="stat-card">
            <div class="label">澳洲博后 (Go8)</div>
            <div class="value" id="statAus" style="color: #ea580c;">-</div>
            <div class="sub">墨尔本CMD/UNSW/ANU等</div>
        </div>
    </div>

    <div class="controls">
        <div class="input-group">
            <label>搜索高校 / 学院 / 城市 / 关键词</label>
            <input type="text" id="searchInput" placeholder="搜索如: 墨尔本, 浙江工商, 武汉学院, 匹配, 实验, 编制..." oninput="applyFilters()">
        </div>
        <div class="input-group">
            <label>办学层次 / 院校属性</label>
            <select id="tierFilter" onchange="applyFilters()">
                <option value="all">全部层次 (双一流/一本/二本/民办/澳洲等)</option>
                <option value="985 / 双一流">985 / 双一流高校</option>
                <option value="211">211 / 双一流财经名校</option>
                <option value="省属公办一本">省属公办一本高校</option>
                <option value="省属公办二本">省属公办二本 / 应用型本科</option>
                <option value="民办">民办高校 / 独立学院</option>
                <option value="中外合作">中外合作大学</option>
                <option value="澳洲">澳大利亚高校 (Go8等)</option>
                <option value="欧洲">欧洲科研机构</option>
                <option value="加拿大">加拿大医博类高校</option>
            </select>
        </div>
        <div class="input-group">
            <label>二级学院类型</label>
            <select id="schoolTypeFilter" onchange="applyFilters()">
                <option value="all">全部二级学院</option>
                <option value="经济学院">经济学院 / 经济研究院</option>
                <option value="商学院/管理学院">商学院 / 管理学院</option>
                <option value="经管学院">经管学院 (经济与管理学院)</option>
                <option value="金融学院">金融学院 / 财税学院</option>
            </select>
        </div>
        <div class="input-group">
            <label>地区划分</label>
            <select id="regionFilter" onchange="applyFilters()">
                <option value="all">全部地区 (中国 / 欧洲 / 加拿大 / 澳洲)</option>
                <option value="中国">🇨🇳 中国高校 (全省市)</option>
                <option value="澳大利亚">🇦🇺 澳大利亚高校 (博士后)</option>
                <option value="欧洲">🇪🇺 欧洲高校与研究机构</option>
                <option value="加拿大">🇨🇦 加拿大研究型大学</option>
            </select>
        </div>
        <div class="input-group">
            <label>细分研究方向</label>
            <select id="fieldFilter" onchange="applyFilters()">
                <option value="all">全部核心研究方向</option>
                <option value="微观">微观经济学 / 微观理论</option>
                <option value="市场设计">市场设计 (Market Design)</option>
                <option value="匹配">匹配理论 (Matching Theory)</option>
                <option value="实验">实验经济学 / 行为经济学</option>
                <option value="博弈">博弈论与机制设计</option>
            </select>
        </div>
    </div>

    <div class="count-summary">
        <span id="countSummary">正在加载岗位数据...</span>
        <span style="font-size: 11.5px; color: #94a3b8;">* 点击右侧“查看官方公告 ↗”可直达各校人事处、学院招聘专栏或直申系统</span>
    </div>

    <div class="table-wrapper">
        <table id="jobsTable">
            <thead>
                <tr>
                    <th style="width: 17%;">高校名称 / 层次</th>
                    <th style="width: 8%;">省市地区</th>
                    <th style="width: 20%;">二级学院 / 课题平台</th>
                    <th style="width: 15%;">招聘岗位与编制轨制</th>
                    <th style="width: 17%;">契合细分方向</th>
                    <th style="width: 13%;">截止 / 评审时间点</th>
                    <th style="width: 10%;">官方公告与申请</th>
                </tr>
            </thead>
            <tbody id="tableBody">
                <!-- JS 动态注入 -->
            </tbody>
        </table>
    </div>
</div>

<script>
const ALL_JOBS = ''' + json.dumps(jobs_data, ensure_ascii=False, indent=2) + ''';

function getTierBadgeClass(tier) {
    if (tier.includes("985")) return "tier-985";
    if (tier.includes("211")) return "tier-211";
    if (tier.includes("一本")) return "tier-one";
    if (tier.includes("二本") || tier.includes("应用型")) return "tier-two";
    if (tier.includes("民办")) return "tier-private";
    if (tier.includes("澳洲")) return "tier-aus";
    return "tier-oversea";
}

function updateStats() {
    document.getElementById("statTotal").textContent = ALL_JOBS.length;
    document.getElementById("statElite").textContent = ALL_JOBS.filter(j => j.tier.includes("985") || j.tier.includes("211")).length;
    document.getElementById("statPublic").textContent = ALL_JOBS.filter(j => j.tier.includes("一本") || j.tier.includes("二本")).length;
    document.getElementById("statPrivate").textContent = ALL_JOBS.filter(j => j.tier.includes("民办") || j.tier.includes("中外合作")).length;
    document.getElementById("statOverseas").textContent = ALL_JOBS.filter(j => j.region === "欧洲" || j.region === "加拿大").length;
    document.getElementById("statAus").textContent = ALL_JOBS.filter(j => j.region === "澳大利亚").length;
}

function renderTable(data) {
    const tbody = document.getElementById("tableBody");
    tbody.innerHTML = "";
    document.getElementById("countSummary").textContent = `当前展示：${data.length} 条契合公告 (全量库容 ${ALL_JOBS.length} 条)`;

    if (data.length === 0) {
        tbody.innerHTML = `<tr><td colspan="7" style="text-align: center; padding: 40px; color: var(--text-muted);">未找到符合条件的公告，请尝试清除搜索词或重置筛选器。</td></tr>`;
        return;
    }

    data.forEach(job => {
        const tr = document.createElement("tr");
        const tierClass = getTierBadgeClass(job.tier);
        const fieldsHtml = job.fields.map(f => `<span class="tag-field">${f}</span>`).join(" ");

        tr.innerHTML = `
            <td>
                <div class="inst-title">${job.university}</div>
                <div><span class="inst-tier ${tierClass}">${job.tier}</span></div>
            </td>
            <td>
                <div style="font-weight: 600;">${job.city}</div>
                <div class="inst-sub">${job.province} · ${job.region}</div>
            </td>
            <td>
                <div><span class="tag-school">${job.schoolType}</span></div>
                <div style="font-weight: 600; color: #1e293b;">${job.school}</div>
                <div style="font-size: 11.5px; color: var(--text-muted); margin-top: 3px; line-height: 1.4;">${job.note}</div>
            </td>
            <td>
                <strong style="color: var(--primary); font-size: 13px;">${job.roleDetail}</strong>
                <div style="font-size: 11px; color: #0f766e; margin-top: 2px; font-weight: 600;">${job.tenureType}</div>
            </td>
            <td>
                <div>${fieldsHtml}</div>
            </td>
            <td>
                <div class="deadline-box ${job.deadlineType === 'rolling' ? 'deadline-rolling' : ''}">
                    📅 ${job.deadline}
                </div>
            </td>
            <td>
                <a href="${job.url}" target="_blank" class="btn-link">查看官方公告 ↗</a>
            </td>
        `;
        tbody.appendChild(tr);
    });
}

function applyFilters() {
    const q = document.getElementById("searchInput").value.toLowerCase().trim();
    const tier = document.getElementById("tierFilter").value;
    const schoolType = document.getElementById("schoolTypeFilter").value;
    const region = document.getElementById("regionFilter").value;
    const field = document.getElementById("fieldFilter").value;

    const filtered = ALL_JOBS.filter(item => {
        if (q) {
            const haystack = `${item.university} ${item.tier} ${item.school} ${item.schoolType} ${item.city} ${item.province} ${item.roleDetail} ${item.fields.join(' ')} ${item.note}`.toLowerCase();
            if (!haystack.includes(q)) return false;
        }

        if (region !== "all" && item.region !== region) return false;
        
        if (tier !== "all") {
            if (tier === "澳洲" && item.region !== "澳大利亚") return false;
            if (tier === "欧洲" && item.region !== "欧洲") return false;
            if (tier === "加拿大" && item.region !== "加拿大") return false;
            if (!["澳洲", "欧洲", "加拿大"].includes(tier) && !item.tier.includes(tier)) return false;
        }

        if (schoolType !== "all" && !item.schoolType.includes(schoolType)) return false;

        if (field !== "all") {
            const hasField = item.fields.some(f => f.includes(field));
            if (!hasField) return false;
        }

        return true;
    });

    renderTable(filtered);
}

// 启动执行
updateStats();
renderTable(ALL_JOBS);
</script>

</body>
</html>
'''

with open('/Users/chloe/.gemini/antigravity/scratch/econ_jobs_portal/index.html', 'w', encoding='utf-8') as f:
    f.write(html_template)

print("Updated index.html with Australia positions and multi-region stats!")
