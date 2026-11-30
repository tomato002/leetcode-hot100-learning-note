"""
739. 每日温度 · Medium
https://leetcode.cn/problems/daily-temperatures/

思路：维护一个温度单调递减的栈，栈里存下标。当前温度高于栈顶温度时，
就找到了栈顶那天的答案，弹出并记录下标差，直到栈顶温度不再更低。

复杂度：时间 O(n)（每个下标最多入栈、出栈一次），空间 O(n)

易错点：栈中存的是下标而不是温度，才能计算天数差；没有更高温度的位置
保持初始值 0。
"""


class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        n = len(temperatures)
        answer = [0] * n
        stack: list[int] = []

        for i, temp in enumerate(temperatures):
            while stack and temperatures[stack[-1]] < temp:
                prev = stack.pop()
                answer[prev] = i - prev
            stack.append(i)

        return answer
