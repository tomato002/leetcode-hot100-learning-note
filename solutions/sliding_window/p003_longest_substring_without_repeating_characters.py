"""
3. 无重复字符的最长子串 · Medium
https://leetcode.cn/problems/longest-substring-without-repeating-characters/

思路：滑动窗口 [left, right]，用哈希表记录每个字符最后一次出现的下标。遇到重复字符时，把 left 跳到该字符上次出现位置的下一位。
复杂度：时间 O(n)，空间 O(σ)，σ 为字符集大小
易错点：更新 left 时要取 max(left, last[ch] + 1)，否则 "abba" 这类会把 left 往回移。
"""


class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        last: dict[str, int] = {}
        left = 0
        best = 0
        for right, ch in enumerate(s):
            if ch in last:
                left = max(left, last[ch] + 1)
            last[ch] = right
            best = max(best, right - left + 1)
        return best
