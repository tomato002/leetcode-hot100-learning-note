"""
11. 盛最多水的容器 · Medium
https://leetcode.cn/problems/container-with-most-water/

思路：左右指针分别指向数组两端，面积由较短的一边决定。每次计算面积后移动较短的那一侧，因为移动较长的一侧不可能得到更大的面积。
复杂度：时间 O(n)，空间 O(1)
易错点：移动的是高度较小的一侧；宽度是 right - left，不是 right - left + 1。
"""


class Solution:
    def maxArea(self, height: list[int]) -> int:
        left, right = 0, len(height) - 1
        best = 0
        while left < right:
            area = min(height[left], height[right]) * (right - left)
            best = max(best, area)
            if height[left] < height[right]:
                left += 1
            else:
                right -= 1
        return best
