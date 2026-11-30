"""
139. 单词拆分 · Medium
https://leetcode.cn/problems/word-break/

思路：dp[i] 表示 s[0:i] 能否由字典单词拼出，dp[0] = True。枚举分割点 j，
若 dp[j] 为 True 且 s[j:i] 在字典中，则 dp[i] = True。

复杂度：时间 O(n² * 子串比较)，空间 O(n)
易错点：字典转成 set 加速查找；内层找到 True 后直接 break。
"""


class Solution:
    def wordBreak(self, s: str, wordDict: list[str]) -> bool:
        words = set(wordDict)
        n = len(s)
        dp = [False] * (n + 1)
        dp[0] = True
        for i in range(1, n + 1):
            for j in range(i):
                if dp[j] and s[j:i] in words:
                    dp[i] = True
                    break
        return dp[n]
