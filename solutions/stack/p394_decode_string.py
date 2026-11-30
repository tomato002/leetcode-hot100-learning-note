"""
394. 字符串解码 · Medium
https://leetcode.cn/problems/decode-string/

思路：栈里保存 (进入括号前的字符串, 重复次数)。遇到数字累积 num；
遇到 '[' 把当前字符串和 num 入栈并清空；遇到 ']' 弹栈，把当前字符串重复
repeat 次后接到之前保存的字符串后面。

复杂度：时间 O(输出长度)，空间 O(输出长度)

易错点：数字可能是多位数，要用 num = num * 10 + int(ch) 累积；
'[' 入栈后当前字符串和 num 都要清零。
"""


class Solution:
    def decodeString(self, s: str) -> str:
        stack: list[tuple[str, int]] = []
        current: list[str] = []
        num = 0

        for ch in s:
            if ch.isdigit():
                num = num * 10 + int(ch)
            elif ch == "[":
                stack.append(("".join(current), num))
                current = []
                num = 0
            elif ch == "]":
                prev, repeat = stack.pop()
                current = [prev + "".join(current) * repeat]
            else:
                current.append(ch)

        return "".join(current)
