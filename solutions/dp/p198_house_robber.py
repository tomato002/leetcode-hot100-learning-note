"""
198. 打家劫舍 · Medium
https://leetcode.cn/problems/house-robber/

思路：dp[i] 表示前 i 间房能偷到的最大金额。对第 i 间房只有两种选择：
不偷，继承 dp[i-1]；偷，则获得 dp[i-2] + nums[i]。两者取较大值。
用 prev2 = dp[i-2], prev1 = dp[i-1] 两个滚动变量压缩空间。

复杂度：时间 O(n)，空间 O(1)
易错点：空数组返回 0；滚动更新时右侧的 prev1 必须是本轮旧值。
"""


class Solution:
    def rob(self, nums: list[int]) -> int:
        prev2 = 0
        prev1 = 0
        for x in nums:
            prev2, prev1 = prev1, max(prev1, prev2 + x)
        return prev1
