#!/usr/bin/env python3
"""Sync open pull requests by Istiak-ahamed on fursonek/smooth into README.md."""

from __future__ import annotations

import json
import os
import pathlib
import re
import urllib.parse
import urllib.request

REPO = "fursonek/smooth"
AUTHOR = "Istiak-ahamed"
README = pathlib.Path(__file__).resolve().parent.parent / "README.md"
START = "<!-- PR_START -->"
END = "<!-- PR_END -->"


def fetch_open_prs() -> list[dict]:
    query = urllib.parse.quote(f"repo:{REPO} is:pr is:open author:{AUTHOR}")
    url = f"https://api.github.com/search/issues?q={query}&sort=created&order=desc&per_page=50"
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
    return data.get("items", [])


def render_list(items: list[dict]) -> str:
    if not items:
        return "_No active open pull requests right now._"
    lines = []
    for pr in items:
        num = pr["number"]
        title = pr["title"].strip().replace("\n", " ")
        url = pr["html_url"]
        lines.append(f"- **[#{num}]({url})** — {title}")
    return "\n".join(lines)


def main() -> None:
    text = README.read_text(encoding="utf-8")
    pattern = re.compile(
        rf"({re.escape(START)})(.*?)({re.escape(END)})",
        re.DOTALL,
    )
    if not pattern.search(text):
        raise SystemExit(f"Markers {START} / {END} not found in {README}")

    items = fetch_open_prs()
    block = f"{START}\n{render_list(items)}\n{END}"
    updated = pattern.sub(lambda _: block, text, count=1)

    if updated != text:
        README.write_text(updated, encoding="utf-8")
        print(f"Updated README.md with {len(items)} open PR(s).")
    else:
        print(f"No changes needed ({len(items)} open PR(s)).")


if __name__ == "__main__":
    main()
