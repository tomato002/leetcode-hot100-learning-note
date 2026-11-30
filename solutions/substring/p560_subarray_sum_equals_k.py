"""
560. 和为 K 的子数组 · Medium
https://leetcode.cn/problems/subarray-sum-equals-k/

思路：用 pre 表示 nums[0..i] 的前缀和。若之前某个前缀和等于 pre - k，则以 i 结尾、和为 k 的子数组就存在。哈希表记录每个前缀和出现的次数。
复杂度：时间 O(n)，空间 O(n)
易错点：初始化 prefix_count = {0: 1} 表示空前缀，否则会漏掉从下标 0 开始的子数组；先累加答案再更新当前前缀和的计数。
"""


class Solution:
    def subarraySum(self, nums: list[int], k: int) -> int:
        prefix_count: dict[int, int] = {0: 1}
        pre = 0
        res = 0
        for x in nums:
            pre += x
            res += prefix_count.get(pre - k, 0)
            prefix_count[pre] = prefix_count.get(pre, 0) + 1
        return res
