"""
45. 跳跃游戏 II · Medium
https://leetcode.cn/problems/jump-game-ii/

思路：按「当前能跳到的范围」做贪心 BFS。end 表示当前这一步能到达的最远位置，
farthest 表示再跳一次能到达的最远位置。遍历到 end 时必须再跳一步，步数加一，
然后把 end 更新为 farthest。最后一个位置不需要再跳，因此只遍历到 n-2。

复杂度：时间 O(n)，空间 O(1)
易错点：循环只到 len(nums) - 1（即 n-2），否则会在终点多算一步。
"""


class Solution:
    def jump(self, nums: list[int]) -> int:
        jumps = 0
        end = 0
        farthest = 0
        for i in range(len(nums) - 1):
            farthest = max(farthest, i + nums[i])
            if i == end:
                jumps += 1
                end = farthest
        return jumps
