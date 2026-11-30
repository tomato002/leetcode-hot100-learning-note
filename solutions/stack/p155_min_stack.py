"""
155. 最小栈 · Medium
https://leetcode.cn/problems/min-stack/

思路：主栈存所有元素，辅助栈同步存「当前最小值」。push 时辅助栈压入
min(val, 辅助栈顶)；pop 时两个栈一起弹出，getMin 直接取辅助栈顶。

复杂度：时间 各操作 O(1)，空间 O(n)

易错点：辅助栈必须与主栈等长、同步弹栈；不能只在一个栈里存过的最小值，
否则最小值被弹出后无法恢复。
"""


class MinStack:
    def __init__(self):
        self.stack: list[int] = []
        self.min_stack: list[int] = []

    def push(self, val: int) -> None:
        self.stack.append(val)
        current_min = val if not self.min_stack else min(val, self.min_stack[-1])
        self.min_stack.append(current_min)

    def pop(self) -> None:
        self.stack.pop()
        self.min_stack.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.min_stack[-1]
