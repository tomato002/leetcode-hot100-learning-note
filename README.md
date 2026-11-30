# LeetCode Hot 100 · Python 二刷笔记

100 道热题，17 个专题，一套可以反复刷、自动验证、持续记录的 Python 题解库。

- **一题一文件**：每题只保留最优且最简单的参考解法，附思路、复杂度、易错点。
- **全套测试**：100 道题都有 pytest 用例，本地和 GitHub Actions 自动验证。
- **进度可追踪**：[PROGRESS.md](PROGRESS.md) 打卡表 + [notes/错题本.md](notes/%E9%94%99%E9%A2%98%E6%9C%AC.md) 记录错因。
- **4 周二刷计划**：[STUDY_PLAN.md](STUDY_PLAN.md) 给出 4 周、100 题的复习安排。

> 建议先独立完成，再对照题解。题解用来校准思路，不是用来背答案的。

## 目录结构

```text
.
├── solutions/              # 100 道题的参考题解，按 17 个专题分目录
│   ├── hash/               # 哈希
│   ├── two_pointers/       # 双指针
│   └── ...
├── tests/                  # 每个专题一个测试文件
├── common/structures.py    # ListNode / TreeNode / Node 及构造、序列化工具
├── data/problems.json      # 100 题的元数据（题号、难度、分类、文件路径）
├── docs/templates/         # 题解与测试的写法模板
├── notes/                  # 你的笔记、错题本、Python 数据结构速查
├── scripts/progress.py     # 统计 PROGRESS.md 的完成进度
├── PROGRESS.md             # 100 题打卡表
├── STUDY_PLAN.md           # 4 周二刷计划
└── pyproject.toml          # pytest 配置
```

## 快速开始

```bash
git clone git@github.com:tomato002/leetcode-hot100-learning-note.git
cd leetcode-hot100-learning-note

python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements-dev.txt

pytest                    # 跑全部 100 题
pytest tests/test_hash.py # 只跑某个专题
pytest -k two_sum         # 只跑某道题
```

要求 Python 3.10+。

## 日常二刷流程

1. 打开 [PROGRESS.md](PROGRESS.md)，挑今天要做的 3–5 题。
2. **先不看 `solutions/`**，自己在编辑器或纸上写出最优解。
3. 跑对应测试；过了再对照参考题解，重点看思路是否一致、复杂度是否最优。
4. 如果卡住或做错，在 [notes/错题本.md](notes/%E9%94%99%E9%A2%98%E6%9C%AC.md) 记一条：当时怎么想、关键突破口是什么。
5. 把 `PROGRESS.md` 里对应的 `[ ]` 改成 `[x]`，commit 一次。

```bash
python scripts/progress.py   # 查看当前完成度
git add -A && git commit -m "study: 完成哈希专题"
```

## 分类索引

| 专题 | 题数 | 目录 |
| --- | ---: | --- |
| 哈希 | 3 | [solutions/hash/](solutions/hash/) |
| 双指针 | 4 | [solutions/two_pointers/](solutions/two_pointers/) |
| 滑动窗口 | 2 | [solutions/sliding_window/](solutions/sliding_window/) |
| 子串 | 3 | [solutions/substring/](solutions/substring/) |
| 普通数组 | 5 | [solutions/array/](solutions/array/) |
| 矩阵 | 4 | [solutions/matrix/](solutions/matrix/) |
| 链表 | 14 | [solutions/linked_list/](solutions/linked_list/) |
| 二叉树 | 15 | [solutions/binary_tree/](solutions/binary_tree/) |
| 图论 | 4 | [solutions/graph/](solutions/graph/) |
| 回溯 | 8 | [solutions/backtracking/](solutions/backtracking/) |
| 二分查找 | 6 | [solutions/binary_search/](solutions/binary_search/) |
| 栈 | 5 | [solutions/stack/](solutions/stack/) |
| 堆 | 3 | [solutions/heap/](solutions/heap/) |
| 贪心算法 | 4 | [solutions/greedy/](solutions/greedy/) |
| 动态规划 | 10 | [solutions/dp/](solutions/dp/) |
| 多维动态规划 | 5 | [solutions/multidim_dp/](solutions/multidim_dp/) |
| 技巧 | 5 | [solutions/tricks/](solutions/tricks/) |

## 题解约定

每个题解文件的结构：

```python
"""
1. 两数之和 · Easy
https://leetcode.cn/problems/two-sum/

思路：...
复杂度：时间 O(n)，空间 O(n)
易错点：...
"""


class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        ...
```

- 方法名、参数、返回值与 LeetCode 保持一致，方便直接复制。
- 链表题从 `common.structures` 导入 `ListNode`；二叉树题导入 `TreeNode`；138 题导入 `Node`。
- 测试文件放在 `tests/test_<专题>.py`，使用 pytest；顺序无关的答案会先排序或转为集合再比较。

## 速查

刷题时忘了 list / dict / set / deque / heapq / 链表 / 二叉树怎么操作，见 [notes/Python数据结构速查.md](notes/Python数据结构速查.md)。

## 进度

完整打卡表见 [PROGRESS.md](PROGRESS.md)。运行：

```bash
python scripts/progress.py
```

会输出总进度、各专题完成数和待完成题目。

## 测试与 CI

- 本地：`pytest`（或 `make test`）。
- CI：[.github/workflows/tests.yml](.github/workflows/tests.yml) 在每次 push / PR 时用 Python 3.10 和 3.12 跑全量测试。

## 说明

- 题目版权归 LeetCode 所有，本仓库只记录题号、链接和个人题解，不转载完整题面。
- 同一道题可能有多种最优解；这里选择的是**最容易写对、最容易记住**的一种。
- 如果发现测试或题解有问题，直接修改并在 commit 里说明即可。
