"""
34. 在排序数组中查找元素的第一个和最后一个位置 · Medium
https://leetcode.cn/problems/find-first-and-last-position-of-element-in-sorted-array/

思路：两次 lower_bound。第一次找 target 的左边界；若该位置越界或值不等于
target 说明不存在，返回 [-1, -1]。否则右边界等于 lower_bound(target + 1) - 1。

复杂度：时间 O(log n)，空间 O(1)

易错点：find(target + 1) 可能返回 n，减一后正好是最后一个 target 的下标；
不要写成两次独立的「找到就停了」二分。
"""


class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        def lower_bound(value: int) -> int:
            lo, hi = 0, len(nums)
            while lo < hi:
                mid = (lo + hi) // 2
                if nums[mid] < value:
                    lo = mid + 1
                else:
                    hi = mid
            return lo

        left = lower_bound(target)
        if left == len(nums) or nums[left] != target:
            return [-1, -1]
        return [left, lower_bound(target + 1) - 1]
