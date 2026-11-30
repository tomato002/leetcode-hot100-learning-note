"""
238. 除了自身以外数组的乘积 · Medium
https://leetcode.cn/problems/product-of-array-except-self/

思路：答案数组先存前缀积：ans[i] = nums[0..i-1] 的乘积；再从右往左用一个
变量维护后缀积，乘到 ans[i] 上。原地复用输出数组，额外空间 O(1)。

复杂度：时间 O(n)，空间 O(1)
易错点：前缀积写入后再更新，顺序反了会把 nums[i] 算进去。
"""


class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        n = len(nums)
        ans = [1] * n
        prefix = 1
        for i in range(n):
            ans[i] = prefix
            prefix *= nums[i]

        suffix = 1
        for i in range(n - 1, -1, -1):
            ans[i] *= suffix
            suffix *= nums[i]
        return ans
