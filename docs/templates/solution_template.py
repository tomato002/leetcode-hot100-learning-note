"""
1. 两数之和 · Easy
https://leetcode.cn/problems/two-sum/

思路：遍历数组，用哈希表记录「值 -> 下标」。对当前 x，先查 target - x
是否出现过，再把它加入哈希表，这样不会重复使用同一个元素。

复杂度：时间 O(n)，空间 O(n)

易错点：必须先查后存；如果先存后查，target 是 2x 时会返回同一个下标。
"""


class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        seen: dict[int, int] = {}
        for i, x in enumerate(nums):
            if target - x in seen:
                return [seen[target - x], i]
            seen[x] = i
        return []
