"""
1143. 最长公共子序列 · Medium
https://leetcode.cn/problems/longest-common-subsequence/

思路：dp[i][j] 表示 text1 前 i 个字符与 text2 前 j 个字符的 LCS 长度。
若末尾字符相同，则 dp[i][j] = dp[i-1][j-1] + 1；否则取去掉某一侧末尾
的较大值 max(dp[i-1][j], dp[i][j-1])。

复杂度：时间 O(mn)，空间 O(mn)

易错点：子序列不要求连续，所以不相等时不是直接丢掉两个字符；
空串对应第 0 行/列全为 0。
"""


class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        m, n = len(text1), len(text2)
        dp = [[0] * (n + 1) for _ in range(m + 1)]
        for i in range(1, m + 1):
            for j in range(1, n + 1):
                if text1[i - 1] == text2[j - 1]:
                    dp[i][j] = dp[i - 1][j - 1] + 1
                else:
                    dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
        return dp[m][n]
