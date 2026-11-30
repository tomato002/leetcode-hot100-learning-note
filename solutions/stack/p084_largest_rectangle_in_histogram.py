"""
84. 柱状图中最大的矩形 · Hard
https://leetcode.cn/problems/largest-rectangle-in-histogram/

思路：单调递增栈存下标。左右各加一个高度 0 的哨兵：左边哨兵保证栈不空，
右边哨兵保证遍历结束时所有柱子都被弹出计算。弹出下标 j 时，高度为
heights[j]，宽度为 i - 栈顶 - 1（栈顶是左边第一个更矮的柱子）。

复杂度：时间 O(n)，空间 O(n)

易错点：宽度是 i - stack[-1] - 1，不是 i - j；没有右哨兵会漏掉栈中
剩余柱子组成的大矩形。
"""


class Solution:
    def largestRectangleArea(self, heights: list[int]) -> int:
        heights = [0] + heights + [0]
        stack = [0]
        best = 0

        for i in range(1, len(heights)):
            while heights[stack[-1]] > heights[i]:
                height = heights[stack.pop()]
                width = i - stack[-1] - 1
                best = max(best, height * width)
            stack.append(i)

        return best
