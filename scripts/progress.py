#!/usr/bin/env python3
"""统计 PROGRESS.md 中的完成情况。

用法：
    python scripts/progress.py
"""

from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PATTERN = re.compile(r"- \[( |x|X)\] \[(\d+)\. ([^\]]+)\]")


def main() -> None:
    text = (ROOT / "PROGRESS.md").read_text(encoding="utf-8")
    category = "未分类"
    stats: dict[str, list[int]] = {}
    todo: list[str] = []

    for line in text.splitlines():
        if line.startswith("## "):
            category = line[3:].strip()
            stats.setdefault(category, [0, 0])
            continue

        match = PATTERN.match(line)
        if not match:
            continue

        done = match.group(1).lower() == "x"
        stats.setdefault(category, [0, 0])
        stats[category][1] += 1
        if done:
            stats[category][0] += 1
        else:
            todo.append(f"{match.group(2)}. {match.group(3)}")

    total_done = sum(done for done, _ in stats.values())
    total = sum(count for _, count in stats.values())
    percent = total_done / total if total else 0
    print(f"总进度: {total_done}/{total} ({percent:.0%})")

    for name, (done, count) in stats.items():
        print(f"  {name}: {done}/{count}")

    if todo:
        print(f"\n待完成 {len(todo)} 题：")
        for item in todo:
            print(f"  {item}")


if __name__ == "__main__":
    main()
