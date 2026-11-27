with open('/Users/chloe/.gemini/antigravity/scratch/econ_jobs_portal/build_clean_html.py', 'r', encoding='utf-8') as f:
    text = f.read()

# Replace the single link with multi links
old_block = """            <td class="text-center">
                <a href="${job.url}" target="_blank" class="btn-view" title="访问具体招聘公告">
                    <span>直达</span><i class="fa-solid fa-arrow-up-right-from-square"></i>
                </a>
            </td>"""

new_block = """            <td class="text-center">
                <div class="d-flex flex-wrap justify-content-center gap-1">
                    ${(job.links && job.links.length > 0) ? job.links.map(l => '<a href="' + l.url + '" target="_blank" class="btn-view" style="' + (l.label.includes('JOE') ? 'background-color:#4338ca;' : (l.label.includes('微信') ? 'background-color:#059669;' : 'background-color:#0284c7;')) + '"><span>' + l.label + '</span><i class="fa-solid fa-arrow-up-right-from-square ms-1"></i></a>').join('') : '<a href="' + (job.url || '#') + '" target="_blank" class="btn-view"><span>直达</span><i class="fa-solid fa-arrow-up-right-from-square ms-1"></i></a>'}
                </div>
            </td>"""

text = text.replace(old_block, new_block)

# Replace url check
text = text.replace("if (job.url.includes('.edu.cn') || job.url.includes('gaoxiaojob.com')) {",
                    "const checkUrl = (job.links && job.links.length > 0) ? job.links[0].url : (job.url || '');\n        if (checkUrl.includes('.edu.cn') || checkUrl.includes('gaoxiaojob.com')) {")

# Update isJobExpired
text = text.replace("if (ddl.includes('已截止')) return true;", "if (ddl.includes('已截止') || ddl.includes('上一届已截止')) return true;")

with open('/Users/chloe/.gemini/antigravity/scratch/econ_jobs_portal/build_clean_html.py', 'w', encoding='utf-8') as f:
    f.write(text)

print("build_clean_html.py patched successfully!")
