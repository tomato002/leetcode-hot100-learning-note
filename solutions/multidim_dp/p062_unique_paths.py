"""
62. 不同路径 · Medium
https://leetcode.cn/problems/unique-paths/

思路：到达 (i, j) 的路径数只来自上方和左方。用一维数组滚动：
dp[j] 在本行更新前是上一行的值，更新后是当前行的值。
dp[j] = dp[j]（上）+ dp[j-1]（左），即 dp[j] += dp[j-1]。
第一行只有一条路径，初始化为全 1。

复杂度：时间 O(mn)，空间 O(n)

易错点：内层从 j=1 开始，dp[0] 始终保持 1；不要写成二维数组多耗空间。
"""


class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        dp = [1] * n
        for _ in range(1, m):
            for j in range(1, n):
                dp[j] += dp[j - 1]
        return dp[-1]
