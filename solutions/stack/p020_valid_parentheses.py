"""
20. 有效的括号 · Easy
https://leetcode.cn/problems/valid-parentheses/

思路：左括号入栈；右括号与栈顶匹配则弹出，否则（栈空或不匹配）返回 False。
遍历结束后栈必须为空。

复杂度：时间 O(n)，空间 O(n)

易错点：右括号到来时先判栈空；最后要检查栈为空，否则 "(" 会被误判为有效。
"""


class Solution:
    def isValid(self, s: str) -> bool:
        matching = {")": "(", "]": "[", "}": "{"}
        stack: list[str] = []
        for ch in s:
            if ch in matching:
                if not stack or stack.pop() != matching[ch]:
                    return False
            else:
                stack.append(ch)
        return not stack
