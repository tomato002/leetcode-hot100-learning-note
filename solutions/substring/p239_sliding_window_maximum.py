"""
239. 滑动窗口最大值 · Hard
https://leetcode.cn/problems/sliding-window-maximum/

思路：维护一个单调递减的双端队列，队列中存下标。新元素入队前从队尾弹出所有不大于它的元素，队首下标滑出窗口时从队首弹出，队首就是当前窗口最大值。
复杂度：时间 O(n)，空间 O(k)
易错点：队列存下标而不是值，才能判断是否滑出窗口；先移除过期队首再取最大值；前 k-1 个位置还不构成完整窗口。
"""

from collections import deque


class Solution:
    def maxSlidingWindow(self, nums: list[int], k: int) -> list[int]:
        dq: deque[int] = deque()
        res: list[int] = []
        for i, x in enumerate(nums):
            while dq and nums[dq[-1]] <= x:
                dq.pop()
            dq.append(i)
            if dq[0] <= i - k:
                dq.popleft()
            if i >= k - 1:
                res.append(nums[dq[0]])
        return res
