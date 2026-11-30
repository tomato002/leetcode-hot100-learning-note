"""
152. 乘积最大子数组 · Medium
https://leetcode.cn/problems/maximum-product-subarray/

思路：以 nums[i] 结尾的子数组最大乘积，只可能来自「前一个最大乘积 * x」
「前一个最小乘积 * x」或「x 本身」。因此同时维护 cur_max 与 cur_min，
每步用旧值计算新值，并用 ans 记录全局最大值。

复杂度：时间 O(n)，空间 O(1)
易错点：负数会让最大变最小、最小变最大；更新 cur_max 和 cur_min 必须
同时使用本轮旧值，不能顺序覆盖。
"""


class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        cur_max = cur_min = ans = nums[0]
        for x in nums[1:]:
            candidates = (x, cur_max * x, cur_min * x)
            cur_max, cur_min = max(candidates), min(candidates)
            ans = max(ans, cur_max)
        return ans
