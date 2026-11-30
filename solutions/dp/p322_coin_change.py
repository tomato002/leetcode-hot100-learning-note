"""
322. 零钱兑换 · Medium
https://leetcode.cn/problems/coin-change/

思路：完全背包。dp[a] 表示凑出金额 a 所需的最少硬币数，dp[0] = 0，
其余初始化为 inf。对每个金额 a 枚举每枚硬币 c，若 c <= a，
则 dp[a] = min(dp[a], dp[a-c] + 1)。

复杂度：时间 O(amount * len(coins))，空间 O(amount)
易错点：无法凑出时返回 -1；dp 初值用 inf，最后统一判断。
"""


class Solution:
    def coinChange(self, coins: list[int], amount: int) -> int:
        dp = [0] + [float("inf")] * amount
        for a in range(1, amount + 1):
            for c in coins:
                if c <= a:
                    dp[a] = min(dp[a], dp[a - c] + 1)
        return dp[amount] if dp[amount] != float("inf") else -1
