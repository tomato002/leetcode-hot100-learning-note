"""
15. 三数之和 · Medium
https://leetcode.cn/problems/3sum/

思路：先排序，固定第一个数 nums[i]，用左右指针在 i 右侧寻找两数之和为 -nums[i] 的组合。找到后左右指针同时跳过重复值，避免重复三元组。
复杂度：时间 O(n^2)，空间 O(1)（不计排序和结果数组）
易错点：i、左指针、右指针都要跳过重复值；nums[i] > 0 时可以直接结束循环。
"""


class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        nums.sort()
        res: list[list[int]] = []
        n = len(nums)
        for i in range(n - 2):
            if nums[i] > 0:
                break
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            lo, hi = i + 1, n - 1
            target = -nums[i]
            while lo < hi:
                total = nums[lo] + nums[hi]
                if total < target:
                    lo += 1
                elif total > target:
                    hi -= 1
                else:
                    res.append([nums[i], nums[lo], nums[hi]])
                    lo += 1
                    hi -= 1
                    while lo < hi and nums[lo] == nums[lo - 1]:
                        lo += 1
                    while lo < hi and nums[hi] == nums[hi + 1]:
                        hi -= 1
        return res
