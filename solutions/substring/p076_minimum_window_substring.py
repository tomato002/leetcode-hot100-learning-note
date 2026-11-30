"""
76. 最小覆盖子串 · Hard
https://leetcode.cn/problems/minimum-window-substring/

思路：滑动窗口不断扩张右边界，用 need 记录 t 中各字符的需求数，window 记录窗口内计数，valid 记录已满足需求的字符种类数。valid == len(need) 时收缩左边界并更新最小窗口。
复杂度：时间 O(n + m)，空间 O(σ)，σ 为字符集大小
易错点：valid 只在某字符计数恰好等于需求时加一、在移出后小于需求时减一；t 为空要提前返回；用 len(s) + 1 作为最小长度的哨兵。
"""


class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if not t:
            return ""

        need: dict[str, int] = {}
        for ch in t:
            need[ch] = need.get(ch, 0) + 1

        window: dict[str, int] = {}
        left = 0
        valid = 0
        start = 0
        min_len = len(s) + 1

        for right, ch in enumerate(s):
            if ch in need:
                window[ch] = window.get(ch, 0) + 1
                if window[ch] == need[ch]:
                    valid += 1

            while valid == len(need):
                if right - left + 1 < min_len:
                    start = left
                    min_len = right - left + 1
                out = s[left]
                left += 1
                if out in need:
                    if window[out] == need[out]:
                        valid -= 1
                    window[out] -= 1

        return "" if min_len > len(s) else s[start : start + min_len]
