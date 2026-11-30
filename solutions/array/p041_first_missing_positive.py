"""
41. 缺失的第一个正数 · Hard
https://leetcode.cn/problems/first-missing-positive/

思路：把 1..n 范围内的数字 x 放到下标 x-1 上（原地哈希）。遍历 i，只要
1 <= nums[i] <= n 且 nums[nums[i]-1] != nums[i]，就交换到正确位置；交换后
新落位的值仍需检查，所以用 while。最后第一个 nums[i] != i+1 的位置就是答案。

复杂度：时间 O(n)，空间 O(1)
易错点：while 条件要同时包含范围检查和「目标位置不重复」检查，否则重复值会导致死循环。
"""


class Solution:
    def firstMissingPositive(self, nums: list[int]) -> int:
        n = len(nums)
        for i in range(n):
            while 1 <= nums[i] <= n and nums[nums[i] - 1] != nums[i]:
                j = nums[i] - 1
                nums[i], nums[j] = nums[j], nums[i]

        for i in range(n):
            if nums[i] != i + 1:
                return i + 1
        return n + 1
