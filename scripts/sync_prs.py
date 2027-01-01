#!/usr/bin/env python3
"""Sync open and merged external pull requests by Istiak-ahamed into README.md."""

from __future__ import annotations

import json
import os
import pathlib
import re
import urllib.parse
import urllib.request
from collections import defaultdict

AUTHOR = "Istiak-ahamed"
EXCLUDED_OWNERS = {"istiak-ahamed", "kinetix-hq"}
README = pathlib.Path(__file__).resolve().parent.parent / "README.md"
MERGED_START = "<!-- MERGED_START -->"
MERGED_END = "<!-- MERGED_END -->"
PR_START = "<!-- PR_START -->"
PR_END = "<!-- PR_END -->"

# PRs that were closed on GitHub but cherry-picked / accepted directly into main.
EXTRA_ACCEPTED = [
    {
        "repo": "fursonek/smooth",
        "number": 876,
        "url": "https://github.com/fursonek/smooth/pull/876",
        "note": "accepted into `main` for 0.7.0",
        "title": "`fix(take)`: free `HGLOBAL` on `SetData` failure and reset drag state on unwind.",
    },
    {
        "repo": "fursonek/smooth",
        "number": 878,
        "url": "https://github.com/fursonek/smooth/pull/878",
        "note": "accepted into `main` for 0.7.0",
        "title": "`fix(guard)`: recover taskbar on early main exit and avoid settling over a new instance.",
    },
]


def repo_from_url(url: str) -> str:
    # https://api.github.com/repos/owner/repo -> owner/repo
    parts = url.rstrip("/").split("/")
    return f"{parts[-2]}/{parts[-1]}" if len(parts) >= 2 else url


def fetch_prs(qualifier: str) -> list[dict]:
    query = urllib.parse.quote(f"is:pr author:{AUTHOR} {qualifier}")
    url = f"https://api.github.com/search/issues?q={query}&sort=created&order=desc&per_page=100"
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "Istiak-ahamed-profile-pr-sync",
        "X-GitHub-Api-Version": "2022-11-28",
    }
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"

    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=20) as resp:
        data = json.loads(resp.read().decode("utf-8"))

    items = []
    for item in data.get("items", []):
        repo = repo_from_url(item.get("repository_url", ""))
        owner = repo.split("/")[0].lower()
        if owner in EXCLUDED_OWNERS:
            continue
        item["_repo"] = repo
        items.append(item)
    return items


def render_merged(items: list[dict]) -> str:
    lines: list[str] = []
    seen: set[tuple[str, int]] = set()
    for pr in items:
        repo = pr["_repo"]
        num = pr["number"]
        seen.add((repo, num))
        title = pr["title"].strip().replace("\n", " ")
        url = pr["html_url"]
        lines.append(f"- **[{repo}#{num}]({url})** *(merged)* — {title}")
    for extra in EXTRA_ACCEPTED:
        key = (extra["repo"], extra["number"])
        if key in seen:
            continue
        lines.append(
            f"- **[{extra['repo']}#{extra['number']}]({extra['url']})** *({extra['note']})* — {extra['title']}"
        )
    if not lines:
        return "_No merged external pull requests yet._"
    return "\n".join(lines)


def render_open(items: list[dict]) -> str:
    if not items:
        return "_No active open pull requests right now._"
    grouped: dict[str, list[dict]] = defaultdict(list)
    for pr in items:
        grouped[pr["_repo"]].append(pr)

    # Order repos by most recently created PR first.
    ordered_repos = sorted(
        grouped.keys(),
        key=lambda r: max(p.get("created_at", "") for p in grouped[r]),
        reverse=True,
    )
    lines: list[str] = []
    for repo in ordered_repos:
        prs = grouped[repo]
        for pr in prs:
            num = pr["number"]
            title = pr["title"].strip().replace("\n", " ")
            url = pr["html_url"]
            lines.append(f"- **[{repo}#{num}]({url})** — {title}")
    return "\n".join(lines)


def replace_block(text: str, start: str, end: str, content: str) -> str:
    pattern = re.compile(rf"({re.escape(start)})(.*?)({re.escape(end)})", re.DOTALL)
    if not pattern.search(text):
        raise SystemExit(f"Markers {start} / {end} not found in {README}")
    block = f"{start}\n{content}\n{end}"
    return pattern.sub(lambda _: block, text, count=1)


def main() -> None:
    text = README.read_text(encoding="utf-8")
    merged = fetch_prs("is:merged")
    opened = fetch_prs("is:open")

    updated = replace_block(text, MERGED_START, MERGED_END, render_merged(merged))
    updated = replace_block(updated, PR_START, PR_END, render_open(opened))

    if updated != text:
        README.write_text(updated, encoding="utf-8")
        print(f"Updated README.md ({len(merged)} merged, {len(opened)} open external PRs).")
    else:
        print(f"No changes needed ({len(merged)} merged, {len(opened)} open external PRs).")


if __name__ == "__main__":
    main()
