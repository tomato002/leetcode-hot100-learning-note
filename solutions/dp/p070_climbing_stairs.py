"""
70. 爬楼梯 · Easy
https://leetcode.cn/problems/climbing-stairs/

思路：到达第 n 级的方法数等于到达第 n-1 级与第 n-2 级的方法数之和
（最后一步走 1 级或 2 级）。用滚动变量 a, b 分别表示 dp[i-2], dp[i-1]。

复杂度：时间 O(n)，空间 O(1)
易错点：n = 1 时返回 1；循环从 2 开始，最后返回 b。
"""


class Solution:
    def climbStairs(self, n: int) -> int:
        a, b = 1, 1
        for _ in range(2, n + 1):
            a, b = b, a + b
        return b
