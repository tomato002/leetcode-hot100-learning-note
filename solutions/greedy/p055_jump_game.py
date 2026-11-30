"""
55. 跳跃游戏 · Medium
https://leetcode.cn/problems/jump-game/

思路：贪心维护当前能到达的最远下标 farthest。从左到右遍历，若当前下标 i
大于 farthest，说明 i 不可达，返回 False；否则用 i + nums[i] 更新 farthest。
能完整遍历说明终点可达。

复杂度：时间 O(n)，空间 O(1)
易错点：必须先判断 i > farthest 再更新，否则会把不可达的位置当成起跳点。
"""


class Solution:
    def canJump(self, nums: list[int]) -> bool:
        farthest = 0
        for i, step in enumerate(nums):
            if i > farthest:
                return False
            farthest = max(farthest, i + step)
        return True
