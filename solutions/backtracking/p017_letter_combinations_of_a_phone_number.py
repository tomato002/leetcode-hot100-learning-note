"""
17. 电话号码的字母组合 · Medium
https://leetcode.cn/problems/letter-combinations-of-a-phone-number/

思路：先建立数字到字母的映射，然后按 digits 的每一位回溯：每层取一个
数字对应的字母追加到路径，处理完所有数字后收集结果。

复杂度：时间 O(4^n * n)，空间 O(n)

易错点：digits 为空时要直接返回 []，而不是 [""]；映射里 7 和 9 有 4 个
          字母，其余是 3 个。
"""


class Solution:
    def letterCombinations(self, digits: str) -> list[str]:
        if not digits:
            return []

        mapping = {
            "2": "abc",
            "3": "def",
            "4": "ghi",
            "5": "jkl",
            "6": "mno",
            "7": "pqrs",
            "8": "tuv",
            "9": "wxyz",
        }

        path: list[str] = []
        result: list[str] = []

        def backtrack(index: int) -> None:
            if index == len(digits):
                result.append("".join(path))
                return
            for ch in mapping[digits[index]]:
                path.append(ch)
                backtrack(index + 1)
                path.pop()

        backtrack(0)
        return result
