"""
5. 最长回文子串 · Medium
https://leetcode.cn/problems/longest-palindromic-substring/

思路：中心扩展。回文串的中心可能是单个字符（奇数长度），也可能是
两个相同字符之间（偶数长度）。以每个位置为中心向两边扩展，记录最长区间。

复杂度：时间 O(n^2)，空间 O(1)

易错点：每个中心要分别尝试奇、偶两种情况；扩展结束后左右各多走了一步，
取子串时要用 l+1 和 r-1。题目只要求返回一个最长解。
"""


class Solution:
    def longestPalindrome(self, s: str) -> str:
        if not s:
            return ""

        def expand(left: int, right: int) -> tuple[int, int]:
            while left >= 0 and right < len(s) and s[left] == s[right]:
                left -= 1
                right += 1
            return left + 1, right - 1

        start, end = 0, 0
        for i in range(len(s)):
            for left, right in (expand(i, i), expand(i, i + 1)):
                if right - left > end - start:
                    start, end = left, right
        return s[start : end + 1]
