"""
42. 接雨水 · Hard
https://leetcode.cn/problems/trapping-rain-water/

思路：左右指针从两端向中间收缩，同时维护 left_max 和 right_max。哪一侧的最大值更小，就结算那一侧的积水，因为该位置能接的水由较矮的一侧决定。
复杂度：时间 O(n)，空间 O(1)
易错点：先更新 left_max / right_max，再累加差值；比较的是 height[left] 与 height[right]。
"""


class Solution:
    def trap(self, height: list[int]) -> int:
        left, right = 0, len(height) - 1
        left_max = right_max = 0
        water = 0
        while left < right:
            if height[left] < height[right]:
                left_max = max(left_max, height[left])
                water += left_max - height[left]
                left += 1
            else:
                right_max = max(right_max, height[right])
                water += right_max - height[right]
                right -= 1
        return water
