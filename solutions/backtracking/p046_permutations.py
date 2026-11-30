"""
46. 全排列 · Medium
https://leetcode.cn/problems/permutations/

思路：回溯。用 used 数组记录哪些元素已放入当前排列，每层尝试一个未使用
的数字，加入路径后递归，回溯时撤销选择；路径长度等于 n 时收集结果。

复杂度：时间 O(n * n!)，空间 O(n)

易错点：递归前标记 used、递归后必须撤销；收集结果时要复制 path，
          否则后续回溯会把它改掉。
"""


class Solution:
    def permute(self, nums: list[int]) -> list[list[int]]:
        n = len(nums)
        used = [False] * n
        path: list[int] = []
        result: list[list[int]] = []

        def backtrack() -> None:
            if len(path) == n:
                result.append(path[:])
                return
            for i in range(n):
                if used[i]:
                    continue
                used[i] = True
                path.append(nums[i])
                backtrack()
                path.pop()
                used[i] = False

        backtrack()
        return result
