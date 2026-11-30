"""
22. 括号生成 · Medium
https://leetcode.cn/problems/generate-parentheses/

思路：回溯时维护左括号数 open 和右括号数 close。只要 open < n 就能放左
括号；只有 close < open 时才能放右括号（保证任意前缀合法）。长度到 2n
时收集结果。

复杂度：时间 O(4^n / sqrt(n))（第 n 个卡特兰数），空间 O(n)

易错点：右括号数量不能超过左括号数量，否则会产生 ")(" 这种非法前缀；
          终止条件是路径长度等于 2n，不能只看 open == n。
"""


class Solution:
    def generateParenthesis(self, n: int) -> list[str]:
        path: list[str] = []
        result: list[str] = []

        def backtrack(open_count: int, close_count: int) -> None:
            if len(path) == 2 * n:
                result.append("".join(path))
                return
            if open_count < n:
                path.append("(")
                backtrack(open_count + 1, close_count)
                path.pop()
            if close_count < open_count:
                path.append(")")
                backtrack(open_count, close_count + 1)
                path.pop()

        backtrack(0, 0)
        return result
