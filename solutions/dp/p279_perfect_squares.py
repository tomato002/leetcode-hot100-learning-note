"""
279. 完全平方数 · Medium
https://leetcode.cn/problems/perfect-squares/

思路：完全背包。dp[i] 表示和为 i 的最少完全平方数个数，dp[0] = 0，
其余初始化为 inf。对每个 i，枚举不超过 i 的平方数 j*j，
有 dp[i] = min(dp[i], dp[i - j*j] + 1)。

复杂度：时间 O(n√n)，空间 O(n)
易错点：dp 除 dp[0] 外必须初始化为 inf；dp[0] = 0 是递推基础。
"""


class Solution:
    def numSquares(self, n: int) -> int:
        dp = [0] + [float("inf")] * n
        for i in range(1, n + 1):
            j = 1
            while j * j <= i:
                dp[i] = min(dp[i], dp[i - j * j] + 1)
                j += 1
        return dp[n]
