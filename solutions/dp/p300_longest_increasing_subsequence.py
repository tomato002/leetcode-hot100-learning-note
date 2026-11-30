"""
300. 最长递增子序列 · Medium
https://leetcode.cn/problems/longest-increasing-subsequence/

思路：耐心排序（patience sorting）。维护 tails 数组，tails[k] 表示长度为 k+1
的递增子序列的最小结尾值。对每个 x，用 bisect_left 找到第一个 >= x 的位置并
替换；若 x 比所有元素都大，则追加到末尾。tails 的长度即为答案。

复杂度：时间 O(n log n)，空间 O(n)
易错点：必须用 bisect_left 而非 bisect_right，才能保证严格递增；
       tails 本身不一定是合法的子序列，只用来统计长度。
"""

from bisect import bisect_left


class Solution:
    def lengthOfLIS(self, nums: list[int]) -> int:
        tails: list[int] = []
        for x in nums:
            i = bisect_left(tails, x)
            if i == len(tails):
                tails.append(x)
            else:
                tails[i] = x
        return len(tails)
