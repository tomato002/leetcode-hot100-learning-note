"""
72. 编辑距离 · Medium
https://leetcode.cn/problems/edit-distance/

思路：dp[i][j] 表示 word1 前 i 个字符变成 word2 前 j 个字符的最少操作数。
末尾字符相同则无需操作；否则在删除（dp[i-1][j]）、插入（dp[i][j-1]）、
替换（dp[i-1][j-1]）三种操作中取最小值再加 1。
第 0 行/列表示与空串互相转换，需要 i 或 j 次操作。

复杂度：时间 O(mn)，空间 O(mn)

易错点：三种来源不要漏；相同字符时是 dp[i-1][j-1] 而不是加 1。
"""


class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        m, n = len(word1), len(word2)
        dp = [[0] * (n + 1) for _ in range(m + 1)]
        for i in range(m + 1):
            dp[i][0] = i
        for j in range(n + 1):
            dp[0][j] = j
        for i in range(1, m + 1):
            for j in range(1, n + 1):
                if word1[i - 1] == word2[j - 1]:
                    dp[i][j] = dp[i - 1][j - 1]
                else:
                    dp[i][j] = 1 + min(
                        dp[i - 1][j], dp[i][j - 1], dp[i - 1][j - 1]
                    )
        return dp[m][n]
