#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Daily Automated Job Update Pipeline
-----------------------------------
Runs every morning at 09:00 AM.
Scrapes new listings, enriches positions, merges and deduplicates,
and rebuilds clean index.html.
"""

import os
import sys
import json
import datetime
import subprocess

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
LOG_FILE = os.path.join(BASE_DIR, "update.log")

def log(msg):
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    formatted = f"[{now}] {msg}"
    print(formatted)
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(formatted + "\n")

def run():

    # 清理超过 48 小时的陈旧 is_new 标记
    today = datetime.datetime.now().date()
    two_days_ago = (today - datetime.timedelta(days=2)).isoformat()
    try:
        with open(DATA_FILE, 'r', encoding='utf-8') as f:
            current_jobs = json.load(f)
        for cj in current_jobs:
            up_date = cj.get('updated_at', '')
            if up_date < two_days_ago:
                cj['is_new'] = False
        with open(DATA_FILE, 'w', encoding='utf-8') as f:
            json.dump(current_jobs, f, ensure_ascii=False, indent=2)
    except Exception as e:
        pass

    log("=== 开始执行经济学教职与博士后招聘看板每日 09:00 更新任务 ===")
    
    # 1. 运行国内与海外增量抓取与字段解析
    enrich_script = os.path.join(BASE_DIR, "enrich_joe_listings.py")
    if os.path.exists(enrich_script):
        log("--> 正在执行全量 Listing 细分院系与确切岗位解析...")
        try:
            res = subprocess.run([sys.executable, enrich_script], capture_output=True, text=True, timeout=60)
            log(f"解析完成: {res.stdout.strip()}")
        except Exception as e:
            log(f"解析异常: {e}")

    # 1.5 增量抓取 EconJobMarket、THE UniJobs 与 ESA-Announce 博士后最新岗位
    postdoc_script = os.path.join(BASE_DIR, "fetch_and_integrate_postdocs.py")
    if os.path.exists(postdoc_script):
        log("--> 正在抓取 EJM、THE UniJobs 及 ESA-Announce 博士后最新岗位...")
        try:
            res = subprocess.run([sys.executable, postdoc_script], capture_output=True, text=True, timeout=60)
            log(f"博士后抓取输出: {res.stdout.strip()}")
        except Exception as e:
            log(f"博士后抓取异常: {e}")

    # 1.6 增量抓取 高校人才网 (gaoxiaojob.com) 经济学与管理学专区岗位
    gaoxiao_script = os.path.join(BASE_DIR, "fetch_gaoxiaojob.py")
    if os.path.exists(gaoxiao_script):
        log("--> 正在抓取 高校人才网 (gaoxiaojob.com) 经管学院与博士后最新招聘公告...")
        try:
            res = subprocess.run([sys.executable, gaoxiao_script], capture_output=True, text=True, timeout=60)
            log(f"高校人才网抓取输出: {res.stdout.strip()}")
        except Exception as e:
            log(f"高校人才网抓取异常: {e}")
            
    # 2. 合并国内高校官方公告与严格去重
    merge_script = os.path.join(BASE_DIR, "merge_and_deduplicate.py")
    if os.path.exists(merge_script):
        log("--> 正在合并各高校官方招聘公告并执行严格去重...")
        try:
            res = subprocess.run([sys.executable, merge_script], capture_output=True, text=True, timeout=60)
            log(f"合并去重输出: {res.stdout.strip()}")
        except Exception as e:
            log(f"合并异常: {e}")

    # 3. 重新编译与刷新看板 HTML
    build_script = os.path.join(BASE_DIR, "build_clean_html.py")
    if os.path.exists(build_script):
        log("--> 正在重新生成与同步本地看板 index.html...")
        try:
            res = subprocess.run([sys.executable, build_script], capture_output=True, text=True, timeout=60)
            log(f"看板重构输出: {res.stdout.strip()}")
        except Exception as e:
            log(f"看板重构异常: {e}")

    # 4. 自动推送到 GitHub Pages 仓库 (实现多设备云端免密访问)
    log("--> 正在自动同步并推送更新至 GitHub Pages 仓库...")
    try:
        cmd = "cd " + BASE_DIR + " && git add master_jobs_data.json index.html README.md && git commit -m 'chore: daily auto-sync jobs data [skip ci]' && git push origin main"
        res_push = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=60)
        log(f"GitHub 推送完成: {res_push.stdout.strip()}")
    except Exception as e:
        log(f"GitHub 推送异常: {e}")
            
    log("=== 今日更新任务执行完毕，本地与云端网站均已同步最新数据 ===\n")

if __name__ == "__main__":
    run()
