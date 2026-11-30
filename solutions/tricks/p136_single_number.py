"""
136. 只出现一次的数字 · Easy
https://leetcode.cn/problems/single-number/

思路：异或运算满足 a ^ a = 0、a ^ 0 = a，且交换律/结合律成立。
把所有数异或起来，成对出现的数互相抵消，剩下的就是只出现一次的数。

复杂度：时间 O(n)，空间 O(1)

易错点：初始值取 0；不要用哈希计数，会多花 O(n) 空间。
"""


class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        result = 0
        for x in nums:
            result ^= x
        return result
