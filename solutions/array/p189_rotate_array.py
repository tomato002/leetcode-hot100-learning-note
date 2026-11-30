"""
189. 轮转数组 · Medium
https://leetcode.cn/problems/rotate-array/

思路：三次反转：整体反转，再反转前 k 个，最后反转剩余部分，即可得到右旋 k 位。
先对 k 取模，避免 k > n。

复杂度：时间 O(n)，空间 O(1)
易错点：k %= n 不能漏；k 为 0 时三次反转恰好互相抵消。
"""


class Solution:
    def rotate(self, nums: list[int], k: int) -> None:
        n = len(nums)
        k %= n

        def reverse(start: int, end: int) -> None:
            while start < end:
                nums[start], nums[end] = nums[end], nums[start]
                start += 1
                end -= 1

        reverse(0, n - 1)
        reverse(0, k - 1)
        reverse(k, n - 1)
