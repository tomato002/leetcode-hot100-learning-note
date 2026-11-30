"""
153. 寻找旋转排序数组中的最小值 · Medium
https://leetcode.cn/problems/find-minimum-in-rotated-sorted-array/

思路：用 mid 与右端点比较。若 nums[mid] > nums[hi]，最小值一定在
(mid, hi] 内，令 lo = mid + 1；否则最小值在 [lo, mid] 内，令 hi = mid。

复杂度：时间 O(log n)，空间 O(1)

易错点：循环条件用 lo < hi，结束时 lo == hi 即最小值下标；
不要把 nums[mid] 和 nums[lo] 比较，否则无法区分是否旋转。
"""


class Solution:
    def findMin(self, nums: list[int]) -> int:
        lo, hi = 0, len(nums) - 1
        while lo < hi:
            mid = (lo + hi) // 2
            if nums[mid] > nums[hi]:
                lo = mid + 1
            else:
                hi = mid
        return nums[lo]
