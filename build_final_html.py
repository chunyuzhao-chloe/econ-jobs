import json

with open('/Users/chloe/.gemini/antigravity/scratch/econ_jobs_portal/master_jobs_data.json', 'r', encoding='utf-8') as f:
    master_data = json.load(f)

html = '''<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>经济学教职与博士后全球招聘精细化求职看板 (Job Market Master Tracker)</title>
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
            --danger: #dc2626;
            --warning: #d97706;
            --success: #16a34a;
        }

        * { box-sizing: border-box; margin: 0; padding: 0; }
        body {
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "PingFang SC", "Microsoft YaHei", sans-serif;
            background-color: var(--bg);
            color: var(--text-main);
            line-height: 1.5;
            padding: 20px;
        }

        .container { max-width: 1750px; margin: 0 auto; }

        header {
            background: linear-gradient(135deg, #0f172a 0%, #1e3a8a 100%);
            color: white;
            padding: 24px 28px;
            border-radius: 12px;
            margin-bottom: 18px;
            box-shadow: 0 4px 6px -1px rgb(0 0 0 / 0.1);
        }

        header h1 {
            font-size: 23px;
            font-weight: 700;
            margin-bottom: 6px;
        }

        header p { color: #cbd5e1; font-size: 13px; max-width: 1250px; }

        /* 快捷统计卡片 */
        .stats-grid {
            display: grid;
            grid-template-columns: repeat(5, 1fr);
            gap: 12px;
            margin-bottom: 18px;
        }

        @media (max-width: 1024px) { .stats-grid { grid-template-columns: repeat(3, 1fr); } }
        @media (max-width: 640px) { .stats-grid { grid-template-columns: repeat(2, 1fr); } }

        .stat-card {
            background: var(--surface);
            padding: 12px 16px;
            border-radius: 10px;
            border: 1px solid var(--border);
        }
        .stat-card .label { font-size: 11px; font-weight: 600; color: var(--text-muted); text-transform: uppercase; }
        .stat-card .value { font-size: 20px; font-weight: 700; color: var(--text-main); margin-top: 2px; }

        /* 筛选栏 */
        .controls {
            background: var(--surface);
            padding: 16px 20px;
            border-radius: 10px;
            border: 1px solid var(--border);
            margin-bottom: 18px;
            display: grid;
            grid-template-columns: 2fr 1fr 1fr 1fr 1fr;
            gap: 12px;
            align-items: center;
        }

        @media (max-width: 1200px) { .controls { grid-template-columns: 1fr 1fr; } }
        @media (max-width: 640px) { .controls { grid-template-columns: 1fr; } }

        .input-group label {
            display: block;
            font-size: 11px;
            font-weight: 600;
            color: var(--text-muted);
            text-transform: uppercase;
            margin-bottom: 4px;
        }

        input[type="text"], select {
            width: 100%;
            padding: 7px 10px;
            border-radius: 6px;
            border: 1px solid var(--border);
            font-size: 12.5px;
            outline: none;
            background: #fff;
        }

        input[type="text"]:focus, select:focus {
            border-color: var(--primary-light);
            box-shadow: 0 0 0 2px rgba(37, 99, 235, 0.15);
        }

        /* 表格样式 */
        .table-wrapper {
            background: var(--surface);
            border-radius: 10px;
            border: 1px solid var(--border);
            overflow-x: auto;
        }

        table {
            width: 100%;
            border-collapse: collapse;
            text-align: left;
            font-size: 12px;
        }

        th {
            background: #f1f5f9;
            color: #334155;
            font-weight: 600;
            padding: 10px 12px;
            border-bottom: 1px solid var(--border);
            white-space: nowrap;
        }

        td {
            padding: 12px;
            border-bottom: 1px solid var(--border);
            vertical-align: top;
        }

        tr:hover td { background-color: #f8fafc; }

        .univ-name { font-weight: 700; color: #0f172a; font-size: 13px; }
        .tier-tag {
            display: inline-block;
            font-size: 10.5px;
            padding: 1px 5px;
            border-radius: 4px;
            background: #e2e8f0;
            color: #334155;
            margin-top: 2px;
        }

        /* DDL 状态 */
        .ddl-tag {
            font-weight: 700;
            font-size: 11.5px;
            color: #b91c1c;
            white-space: nowrap;
            background: #fef2f2;
            padding: 2px 6px;
            border-radius: 4px;
            border: 1px solid #fecaca;
            display: inline-block;
        }

        /* 推荐信单独发送标签 */
        .ref-badge {
            display: inline-block;
            font-size: 11px;
            font-weight: 600;
            padding: 2px 6px;
            border-radius: 4px;
            white-space: nowrap;
        }
        .ref-yes { background: #fee2e2; color: #991b1b; border: 1px solid #f87171; }
        .ref-no { background: #f0fdf4; color: #166534; border: 1px solid #86efac; }
        .ref-sys { background: #eff6ff; color: #1e40af; border: 1px solid #bfdbfe; }

        .btn-link {
            display: inline-flex;
            align-items: center;
            gap: 3px;
            background: #eff6ff;
            color: #1d4ed8;
            padding: 5px 8px;
            border-radius: 4px;
            font-size: 11px;
            font-weight: 600;
            text-decoration: none;
            border: 1px solid #bfdbfe;
            white-space: nowrap;
        }
        .btn-link:hover { background: #1d4ed8; color: #fff; }

        .copy-tag {
            cursor: pointer;
            color: #2563eb;
            text-decoration: underline;
        }
    </style>
</head>
<body>

<div class="container">
    <header>
        <h1>经济学求职与申报全景看板 (Job Market Master Tracker)</h1>
        <p>集成已验证的国内各大高校（985/211/一本/二本/民办/中外合作）以及欧洲、加拿大、澳大利亚顶尖博士后公告。<br>
        完整呈现 DDL 倒排、推荐信单独发送标识、二级学院全称、申请材料清单、报名系统及直达官方招聘链接。</p>
    </header>

    <div class="stats-grid">
        <div class="stat-card">
            <div class="label">当前总收录岗位</div>
            <div class="value" id="statTotal">-</div>
        </div>
        <div class="stat-card">
            <div class="label">我的重点关注/已填清单</div>
            <div class="value" id="statTracked" style="color: #b91c1c;">-</div>
        </div>
        <div class="stat-card">
            <div class="label">推荐信需单独发送</div>
            <div class="value" id="statSeparateRef" style="color: #ea580c;">-</div>
        </div>
        <div class="stat-card">
            <div class="label">海外顶尖博后 (欧/加/澳)</div>
            <div class="value" id="statOverseas" style="color: #0d9488;">-</div>
        </div>
        <div class="stat-card">
            <div class="label">公办一本 / 二本 / 地方院校</div>
            <div class="value" id="statPublic" style="color: #2563eb;">-</div>
        </div>
    </div>

    <div class="controls">
        <div class="input-group">
            <label>搜索高校 / 学院 / 城市 / 材料关键词</label>
            <input type="text" id="searchInput" placeholder="搜索如: 武汉大学, 经管学院, 推荐信, 2026/11, 成都..." oninput="applyFilters()">
        </div>
        <div class="input-group">
            <label>推荐信单独发送筛选</label>
            <select id="refFilter" onchange="applyFilters()">
                <option value="all">全部 (推荐信要求不限)</option>
                <option value="是">⚠️ 推荐信须单独发送 (邮件/系统)</option>
                <option value="否">推荐信随申请直接提交 (否)</option>
            </select>
        </div>
        <div class="input-group">
            <label>分类与批次</label>
            <select id="catFilter" onchange="applyFilters()">
                <option value="all">全量库容 (国内 + 海外)</option>
                <option value="user_tracked">🎯 我的重点申报名单 (37所实录)</option>
                <option value="overseas">🇪🇺 🇨🇦 🇦🇺 海外博后专项 (欧/加/澳)</option>
                <option value="china_public">🇨🇳 国内地方公办一本/二本院校</option>
            </select>
        </div>
        <div class="input-group">
            <label>地区筛选</label>
            <select id="regionFilter" onchange="applyFilters()">
                <option value="all">全部国家/地区</option>
                <option value="中国">中国大陆 (国内各省市)</option>
                <option value="香港">中国香港/澳门</option>
                <option value="欧洲">欧洲高校与研究机构</option>
                <option value="加拿大">加拿大高校</option>
                <option value="澳大利亚">澳大利亚高校 (Go8等)</option>
            </select>
        </div>
        <div class="input-group">
            <label>DDL 排序</label>
            <select id="sortFilter" onchange="applyFilters()">
                <option value="asc">⏰ 按 DDL 截止时间从早到晚 (紧急优先)</option>
                <option value="desc">按 DDL 截止时间从晚到早</option>
            </select>
        </div>
    </div>

    <div style="margin-bottom: 10px; font-size: 12.5px; color: var(--text-muted); display: flex; justify-content: space-between;">
        <span id="countSummary">正在加载...</span>
        <span>💡 提示：点击“直达公告 / 申请 ↗”可直奔各大高校 AEA-JOE 投递专页或人事系统</span>
    </div>

    <div class="table-wrapper">
        <table>
            <thead>
                <tr>
                    <th style="width: 13%;">学校与办学层次</th>
                    <th style="width: 9%;">截止时间 (DDL)</th>
                    <th style="width: 8%;">推荐信单独发送</th>
                    <th style="width: 14%;">学院名称</th>
                    <th style="width: 7%;">城市</th>
                    <th style="width: 11%;">岗位名称</th>
                    <th style="width: 16%;">申请材料清单</th>
                    <th style="width: 10%;">报名与投递系统</th>
                    <th style="width: 8%;">联系方式</th>
                    <th style="width: 6%;">官方公告直达</th>
                </tr>
            </thead>
            <tbody id="tableBody"></tbody>
        </table>
    </div>
</div>

<script>
const MASTER_JOBS = ''' + json.dumps(master_data, ensure_ascii=False, indent=2) + ''';

function updateStats() {
    document.getElementById("statTotal").textContent = MASTER_JOBS.length;
    document.getElementById("statTracked").textContent = MASTER_JOBS.filter(j => j.category === "user_tracked").length;
    document.getElementById("statSeparateRef").textContent = MASTER_JOBS.filter(j => j.refSeparate && j.refSeparate.includes("是")).length;
    document.getElementById("statOverseas").textContent = MASTER_JOBS.filter(j => ["欧洲", "加拿大", "澳大利亚"].includes(j.region)).length;
    document.getElementById("statPublic").textContent = MASTER_JOBS.filter(j => j.tier && (j.tier.includes("一本") || j.tier.includes("二本"))).length;
}

function renderTable(data) {
    const tbody = document.getElementById("tableBody");
    tbody.innerHTML = "";
    document.getElementById("countSummary").textContent = `当前展示：${data.length} 条招聘公告记录 (全库共 ${MASTER_JOBS.length} 条)`;

    if (data.length === 0) {
        tbody.innerHTML = `<tr><td colspan="10" style="text-align: center; padding: 40px; color: var(--text-muted);">未找到符合条件的公告，请尝试清除搜索词。</td></tr>`;
        return;
    }

    data.forEach(job => {
        const tr = document.createElement("tr");

        let refHtml = `<span class="ref-badge ref-no">否 (随申)</span>`;
        if (job.refSeparate && job.refSeparate.includes("是")) {
            refHtml = `<span class="ref-badge ref-yes">⚠️ 是 (单独送)</span>`;
        } else if (job.refSeparate && job.refSeparate.includes("系统")) {
            refHtml = `<span class="ref-badge ref-sys">系统链接</span>`;
        }

        tr.innerHTML = `
            <td>
                <div class="univ-name">${job.university}</div>
                <div class="tier-tag">${job.tier || job.region}</div>
            </td>
            <td>
                <div class="ddl-tag">📅 ${job.ddl || "常年滚动"}</div>
            </td>
            <td>
                ${refHtml}
            </td>
            <td>
                <div style="font-weight: 600; color: #1e293b;">${job.school}</div>
                <div style="font-size: 11px; color: #64748b; margin-top: 2px;">来源: ${job.source}</div>
            </td>
            <td>
                <div>📍 ${job.city || job.region}</div>
            </td>
            <td>
                <div style="font-weight: 600; color: var(--primary);">${job.role}</div>
            </td>
            <td>
                <div style="font-size: 11.5px; line-height: 1.4; color: #334155;">${job.materials || "CV, JMP, Cover Letter, 推荐信"}</div>
            </td>
            <td>
                <div style="font-size: 11.5px; font-weight: 600; color: #0f766e;">${job.applyMethod || "AEA-JOE"}</div>
            </td>
            <td>
                <div style="font-size: 11px; color: #475569; word-break: break-all;">${job.contact || "见公告内页"}</div>
            </td>
            <td>
                <a href="${job.url}" target="_blank" class="btn-link">直达公告 ↗</a>
            </td>
        `;
        tbody.appendChild(tr);
    });
}

function applyFilters() {
    const q = document.getElementById("searchInput").value.toLowerCase().trim();
    const ref = document.getElementById("refFilter").value;
    const cat = document.getElementById("catFilter").value;
    const reg = document.getElementById("regionFilter").value;
    const sort = document.getElementById("sortFilter").value;

    let filtered = MASTER_JOBS.filter(item => {
        if (q) {
            const text = `${item.university} ${item.tier} ${item.school} ${item.city} ${item.role} ${item.ddl} ${item.materials} ${item.contact} ${item.applyMethod}`.toLowerCase();
            if (!text.includes(q)) return false;
        }

        if (ref !== "all") {
            if (ref === "是" && (!item.refSeparate || !item.refSeparate.includes("是"))) return false;
            if (ref === "否" && item.refSeparate && item.refSeparate.includes("是")) return false;
        }

        if (cat !== "all") {
            if (cat === "user_tracked" && item.category !== "user_tracked") return false;
            if (cat === "overseas" && !["欧洲", "加拿大", "澳大利亚"].includes(item.region)) return false;
            if (cat === "china_public" && (!item.tier || (!item.tier.includes("一本") && !item.tier.includes("二本")))) return false;
        }

        if (reg !== "all") {
            if (reg === "香港" && (!item.region.includes("香港") && !item.city.includes("香港") && !item.university.includes("香港"))) return false;
            if (reg !== "香港" && !item.region.includes(reg)) return false;
        }

        return true;
    });

    // 排序逻辑 (根据 DDL 日期)
    filtered.sort((a, b) => {
        let da = a.ddl || "9999";
        let db = b.ddl || "9999";
        if (sort === "asc") {
            return da.localeCompare(db);
        } else {
            return db.localeCompare(da);
        }
    });

    renderTable(filtered);
}

updateStats();
applyFilters();
</script>

</body>
</html>
'''

with open('/Users/chloe/.gemini/antigravity/scratch/econ_jobs_portal/index.html', 'w', encoding='utf-8') as f:
    f.write(html)

print("Master Index.html rebuilt with all user parameters and fields!")
