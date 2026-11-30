"""
128. 最长连续序列 · Medium
https://leetcode.cn/problems/longest-consecutive-sequence/

思路：把所有数字放进集合。只有当 x - 1 不在集合中时，才以 x 为起点不断向上枚举 x+1、x+2……统计连续长度。
复杂度：时间 O(n)，空间 O(n)
易错点：必须加「x - 1 不在集合中」的判断，否则每个元素都向后数会退化成 O(n^2)；空数组返回 0。
"""


class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        num_set = set(nums)
        best = 0
        for x in num_set:
            if x - 1 in num_set:
                continue
            cur = x
            while cur + 1 in num_set:
                cur += 1
            best = max(best, cur - x + 1)
        return best
