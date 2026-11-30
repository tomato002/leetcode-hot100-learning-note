"""保证仓库始终覆盖完整的 100 题，且题解文件符合约定。"""

from __future__ import annotations

import ast
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PROBLEMS = json.loads((ROOT / "data" / "problems.json").read_text(encoding="utf-8"))

DESIGN_CLASSES = {
    146: "LRUCache",
    155: "MinStack",
    208: "Trie",
    295: "MedianFinder",
}


def test_metadata_has_100_unique_problems():
    assert len(PROBLEMS) == 100
    assert len({p["id"] for p in PROBLEMS}) == 100
    assert len({p["file"] for p in PROBLEMS}) == 100


def test_all_solution_files_exist():
    missing = [p["file"] for p in PROBLEMS if not (ROOT / p["file"]).is_file()]
    assert not missing, f"缺少题解文件: {missing}"


def test_all_solution_docstrings_have_required_sections():
    bad = []
    for problem in PROBLEMS:
        text = (ROOT / problem["file"]).read_text(encoding="utf-8")
        docstring = ast.get_docstring(ast.parse(text)) or ""
        if not all(section in docstring for section in ("思路：", "复杂度：", "易错点：")):
            bad.append(problem["file"])
    assert not bad, f"以下文件缺少思路/复杂度/易错点: {bad}"


def test_each_solution_defines_expected_class():
    bad = []
    for problem in PROBLEMS:
        tree = ast.parse((ROOT / problem["file"]).read_text(encoding="utf-8"))
        classes = {node.name for node in tree.body if isinstance(node, ast.ClassDef)}
        expected = DESIGN_CLASSES.get(problem["id"], "Solution")
        if expected not in classes:
            bad.append(f"{problem['file']} 缺少 class {expected}")
    assert not bad, bad


def test_all_test_files_exist():
    missing = sorted(
        {p["test"] for p in PROBLEMS if not (ROOT / p["test"]).is_file()}
    )
    assert not missing, f"缺少测试文件: {missing}"
