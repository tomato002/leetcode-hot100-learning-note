"""
53. 最大子数组和 · Medium
https://leetcode.cn/problems/maximum-subarray/

思路：Kadane 算法。cur 表示以当前元素结尾的最大子数组和，转移为
cur = max(x, cur + x)；全局最大值 best 沿途更新。

复杂度：时间 O(n)，空间 O(1)
易错点：best 要初始化为 nums[0] 而不是 0，否则全负数时答案错误。
"""


class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        best = cur = nums[0]
        for x in nums[1:]:
            cur = max(x, cur + x)
            best = max(best, cur)
        return best
