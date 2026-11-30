"""
283. 移动零 · Easy
https://leetcode.cn/problems/move-zeroes/

思路：用写指针 left 指向下一个非零元素应该放的位置，遍历数组把非零元素依次前移；遍历结束后把 left 及其之后的位置全部填 0。
复杂度：时间 O(n)，空间 O(1)
易错点：题目要求原地修改，不要返回新数组（返回 None 即可）；补零的起点是 left，不是 0。
"""


class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        left = 0
        for x in nums:
            if x != 0:
                nums[left] = x
                left += 1
        for i in range(left, len(nums)):
            nums[i] = 0
