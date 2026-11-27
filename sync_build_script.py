# Copies generate_advanced_portal.py code to build_clean_html.py so update_jobs.py stays consistent
with open('/Users/chloe/.gemini/antigravity/scratch/econ_jobs_portal/generate_advanced_portal.py', 'r', encoding='utf-8') as f:
    code = f.read()

with open('/Users/chloe/.gemini/antigravity/scratch/econ_jobs_portal/build_clean_html.py', 'w', encoding='utf-8') as f:
    f.write(code)

print("Synchronized build_clean_html.py with generate_advanced_portal.py!")
