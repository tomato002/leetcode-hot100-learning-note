"""
438. 找到字符串中所有字母异位词 · Medium
https://leetcode.cn/problems/find-all-anagrams-in-a-string/

思路：用长度为 len(p) 的固定窗口在 s 上滑动，维护窗口内 26 个字母的计数数组，与 p 的计数数组相等时记录窗口起点。
复杂度：时间 O(n * 26)，空间 O(1)（字母表大小固定）
易错点：p 比 s 长时直接返回空列表；窗口滑动时先加入新字符，再移除出界字符。
"""


class Solution:
    def findAnagrams(self, s: str, p: str) -> list[int]:
        n, m = len(s), len(p)
        if m > n:
            return []
        need = [0] * 26
        window = [0] * 26
        for ch in p:
            need[ord(ch) - ord("a")] += 1
        for i in range(m):
            window[ord(s[i]) - ord("a")] += 1

        res: list[int] = []
        if window == need:
            res.append(0)
        for right in range(m, n):
            window[ord(s[right]) - ord("a")] += 1
            window[ord(s[right - m]) - ord("a")] -= 1
            if window == need:
                res.append(right - m + 1)
        return res
