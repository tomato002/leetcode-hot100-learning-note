"""
169. 多数元素 · Easy
https://leetcode.cn/problems/majority-element/

思路：Boyer-Moore 投票法。维护候选人和它的票数：票数为 0 时换当前元素
为候选人；相同则票数 +1，不同则 -1。多数元素出现次数超过一半，两两抵消
后一定能留下。

复杂度：时间 O(n)，空间 O(1)

易错点：题目保证多数元素一定存在；票数为 0 时要先换人再计数。
"""


class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        candidate = 0
        count = 0
        for x in nums:
            if count == 0:
                candidate = x
            count += 1 if x == candidate else -1
        return candidate
