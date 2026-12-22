#!/usr/bin/env python3
"""Sync the open-source log table in README.md.

Queries the GitHub Search API for pull requests authored by Feng-chengyi in
external repositories, merges them with manually kept entries (issues Feng
reported and comment participation on other people's PRs), and rewrites the
table between the OSS-LOG markers in README.md.
"""

import json
import os
import re
import sys
import urllib.parse
import urllib.request
from pathlib import Path

USERNAME = "Feng-chengyi"
README = Path(__file__).resolve().parent.parent / "README.md"
START = "<!-- OSS-LOG:START -->"
END = "<!-- OSS-LOG:END -->"

# Entries that are not PRs authored by Feng, kept manually and merged in.
STATIC_ENTRIES = [
    {
        "date": "2026-12-16",
        "_sort": "2026-12-16T01:47:54Z",
        "repo": "vercel-labs/ui",
        "label": "issue #2291",
        "url": "https://github.com/vercel-labs/ui/issues/2291",
        "status": "✅ 已采纳修复",
        "contribution": "报告自发现的 emoji 模糊匹配高亮拆半 bug，维护者 shadcn 当日修复关闭",
    },
    {
        "date": "2026-12-13",
        "_sort": "2026-12-13T11:06:55Z",
        "repo": "vibrantlabsai/ragas",
        "label": "issue #3242",
        "url": "https://github.com/vibrantlabsai/ragas/issues/3242",
        "status": "已报告",
        "contribution": "自行审计发现并报告 RankingMetric.get_correlation 静默截断、可能报出假满分",
    },
    {
        "date": "2026-12-13",
        "_sort": "2026-12-13T10:30:00Z",
        "repo": "vibrantlabsai/ragas",
        "label": "PR #3226",
        "url": "https://github.com/vibrantlabsai/ragas/pull/3226",
        "status": "评论参与",
        "contribution": "补充 MSELoss 双空列表边界（除零 / 静默返回 0.0），获 PR 作者认可",
    },
]

# Friendlier contribution descriptions for known PRs; falls back to PR title.
DESCRIPTIONS = {
    ("wasp-lang/open-saas", 792): "新增 Styling & Theming 文档（Tailwind、cn()、暗色模式、字体）",
    ("vibrantlabsai/ragas", 3243): "修复 RankingMetric.get_correlation 长度不等静默截断，补长度/非空校验与测试",
}


def fetch_authored_prs():
    query = f"author:{USERNAME} type:pr -user:{USERNAME}"
    url = "https://api.github.com/search/issues?" + urllib.parse.urlencode(
        {"q": query, "per_page": 100, "sort": "created", "order": "desc"}
    )
    request = urllib.request.Request(
        url,
        headers={
            "Accept": "application/vnd.github+json",
            "User-Agent": f"{USERNAME}-profile-readme-sync",
        },
    )
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        request.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(request, timeout=30) as response:
        payload = json.load(response)

    entries = []
    for item in payload.get("items", []):
        repo = item["repository_url"].split("/repos/")[-1]
        if repo.split("/")[0].lower() == USERNAME.lower():
            continue
        if item.get("pull_request", {}).get("merged_at"):
            status = "✅ 已合并"
        elif item["state"] == "open":
            status = "🔍 Review 中"
        else:
            status = "已关闭"
        entries.append(
            {
                "date": item["created_at"][:10],
                "_sort": item["created_at"],
                "repo": repo,
                "label": f"PR #{item['number']}",
                "url": item["html_url"],
                "status": status,
                "contribution": DESCRIPTIONS.get(
                    (repo, item["number"]), item["title"].replace("|", "\\|")
                ),
            }
        )
    return entries


def render_table(entries):
    lines = [
        "| 日期 | 仓库 & PR/Issue | 状态 | 贡献 |",
        "| --- | --- | --- | --- |",
    ]
    for entry in entries:
        lines.append(
            f"| {entry['date']} | [{entry['repo']} {entry['label']}]"
            f"({entry['url']}) | {entry['status']} | {entry['contribution']} |"
        )
    return "\n".join(lines)


def main():
    entries = fetch_authored_prs() + STATIC_ENTRIES
    entries.sort(key=lambda e: e["_sort"], reverse=True)

    text = README.read_text(encoding="utf-8")
    pattern = re.compile(re.escape(START) + r".*?" + re.escape(END), re.DOTALL)
    if not pattern.search(text):
        print("OSS-LOG markers not found in README.md", file=sys.stderr)
        return 1
    new_text = pattern.sub(f"{START}\n{render_table(entries)}\n{END}", text)
    if new_text == text:
        print("Open-source log already up to date; nothing to change.")
        return 0
    README.write_text(new_text, encoding="utf-8")
    print(f"Updated open-source log with {len(entries)} entries.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
