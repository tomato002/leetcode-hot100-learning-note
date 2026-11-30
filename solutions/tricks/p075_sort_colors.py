"""
75. 颜色分类 · Medium
https://leetcode.cn/problems/sort-colors/

思路：荷兰国旗问题，三指针一次遍历。low 左侧全是 0，high 右侧全是 2，
mid 指向当前考察位置。遇到 0 与 low 交换并同时后移 low、mid；
遇到 1 直接后移 mid；遇到 2 与 high 交换并前移 high（换来的元素还没看过，
mid 不能动）。

复杂度：时间 O(n)，空间 O(1)

易错点：与 high 交换后不能 mid += 1；循环条件是 mid <= high。
"""


class Solution:
    def sortColors(self, nums: list[int]) -> None:
        low, mid, high = 0, 0, len(nums) - 1
        while mid <= high:
            if nums[mid] == 0:
                nums[low], nums[mid] = nums[mid], nums[low]
                low += 1
                mid += 1
            elif nums[mid] == 1:
                mid += 1
            else:
                nums[mid], nums[high] = nums[high], nums[mid]
                high -= 1
