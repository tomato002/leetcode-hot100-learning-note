"""
416. 分割等和子集 · Medium
https://leetcode.cn/problems/partition-equal-subset-sum/

思路：转化为 0/1 背包。总和为奇数直接返回 False；目标 target = sum // 2。
dp[j] 表示能否从数组中选出若干数使其和为 j，dp[0] = True。每个数只能用
一次，因此内层倒序遍历 j。

复杂度：时间 O(n * target)，空间 O(target)
易错点：内层必须倒序，否则同一个数会被重复使用。
"""


class Solution:
    def canPartition(self, nums: list[int]) -> bool:
        total = sum(nums)
        if total % 2:
            return False
        target = total // 2
        dp = [False] * (target + 1)
        dp[0] = True
        for x in nums:
            for j in range(target, x - 1, -1):
                dp[j] = dp[j] or dp[j - x]
        return dp[target]
