"""Parse per-image observation counts from Meshroom's sfm_report.html.
Table columns: [viewId, basename, #observations, ...]. Prints median/mean.
Usage: python sfm_report_observations.py data/meshroom/sfm_report.html
"""
import re, sys, statistics
html = open(sys.argv[1], encoding="utf-8", errors="ignore").read()
obs = []
for row in re.findall(r"<tr[^>]*>(.*?)</tr>", html, re.S):
    cells = [re.sub(r"<[^>]+>", "", c).strip() for c in re.findall(r"<t[dh][^>]*>(.*?)</t[dh]>", row, re.S)]
    if len(cells) > 2 and cells[2].isdigit():
        obs.append(int(cells[2]))
print(f"images: {len(obs)}  median obs: {statistics.median(obs):,.0f}  mean: {statistics.mean(obs):,.0f}  total: {sum(obs):,}")
