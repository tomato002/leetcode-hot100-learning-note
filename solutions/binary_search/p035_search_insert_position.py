"""
35. 搜索插入位置 · Easy
https://leetcode.cn/problems/search-insert-position/

思路：在 [0, n] 上做 lower_bound 二分，找第一个 >= target 的位置；
如果所有元素都小于 target，答案就是 n。

复杂度：时间 O(log n)，空间 O(1)

易错点：hi 要设成 n 而不是 n - 1，这样 target 比所有元素都大时能返回 n；
循环条件是 lo < hi，返回 lo。
"""


class Solution:
    def searchInsert(self, nums: list[int], target: int) -> int:
        lo, hi = 0, len(nums)
        while lo < hi:
            mid = (lo + hi) // 2
            if nums[mid] < target:
                lo = mid + 1
            else:
                hi = mid
        return lo
