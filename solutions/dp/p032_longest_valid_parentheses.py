"""
32. 最长有效括号 · Hard
https://leetcode.cn/problems/longest-valid-parentheses/

思路：用栈存下标，栈底放一个「最后一个未匹配位置」作为基准，初始为 -1。
遇到 '(' 入栈；遇到 ')' 先弹出（与栈顶左括号匹配），若弹出后栈非空，
则当前下标 i 与栈顶之差就是以 i 结尾的有效括号长度；若栈为空，
说明当前右括号多余，把它的下标入栈作为新的基准。

复杂度：时间 O(n)，空间 O(n)
易错点：栈底哨兵初始为 -1；弹出后栈为空时不能计算长度，而应把当前下标入栈。
"""


class Solution:
    def longestValidParentheses(self, s: str) -> int:
        stack = [-1]
        best = 0
        for i, ch in enumerate(s):
            if ch == "(":
                stack.append(i)
            else:
                stack.pop()
                if stack:
                    best = max(best, i - stack[-1])
                else:
                    stack.append(i)
        return best
