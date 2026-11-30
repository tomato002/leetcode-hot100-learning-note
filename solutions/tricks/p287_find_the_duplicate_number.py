"""
287. 寻找重复数 · Medium
https://leetcode.cn/problems/find-the-duplicate-number/

思路：把下标 i 指向 nums[i] 看作一条边，数组就构成一个有环链表，
重复的数正是环的入口。用 Floyd 快慢指针：先让快慢指针在环内相遇，
再把一个指针放回起点，两指针同速前进，相遇处即环入口（重复的数）。

复杂度：时间 O(n)，空间 O(1)

易错点：值域是 1..n，不会有指向 0 的边，因此以 nums[0] 为起点安全；
不能排序、不能计数，否则不满足 O(1) 空间。
"""


class Solution:
    def findDuplicate(self, nums: list[int]) -> int:
        slow = fast = nums[0]
        while True:
            slow = nums[slow]
            fast = nums[nums[fast]]
            if slow == fast:
                break

        slow = nums[0]
        while slow != fast:
            slow = nums[slow]
            fast = nums[fast]
        return slow
