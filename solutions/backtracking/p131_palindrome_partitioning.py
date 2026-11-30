"""
131. 分割回文串 · Medium
https://leetcode.cn/problems/palindrome-partitioning/

思路：回溯 + 回文判断。从 start 开始枚举子串结束位置 end，若 s[start:end+1]
是回文就加入路径并递归 end + 1，否则跳过；start 到达末尾时收集一种分割。

复杂度：时间 O(n * 2^n)，空间 O(n)

易错点：切分位置要连续覆盖整个字符串；回文判断用双指针即可，注意区间
          是闭区间 [start, end]。
"""


class Solution:
    def partition(self, s: str) -> list[list[str]]:
        path: list[str] = []
        result: list[list[str]] = []

        def is_palindrome(left: int, right: int) -> bool:
            while left < right:
                if s[left] != s[right]:
                    return False
                left += 1
                right -= 1
            return True

        def backtrack(start: int) -> None:
            if start == len(s):
                result.append(path[:])
                return
            for end in range(start, len(s)):
                if is_palindrome(start, end):
                    path.append(s[start : end + 1])
                    backtrack(end + 1)
                    path.pop()

        backtrack(0)
        return result
