"""
78. 子集 · Medium
https://leetcode.cn/problems/subsets/

思路：回溯。用 start 保证每层只从当前下标之后选元素，避免产生重复子集。
进入递归时当前 path 就是一个合法子集，先收集再继续向下扩展。

复杂度：时间 O(n * 2^n)，空间 O(n)

易错点：结果要在递归一开始就收集（空集也在其中）；循环从 start 开始，
          而不是从 0 开始，否则会出现 [1,2] 与 [2,1] 这类重复。
"""


class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        path: list[int] = []
        result: list[list[int]] = []

        def backtrack(start: int) -> None:
            result.append(path[:])
            for i in range(start, len(nums)):
                path.append(nums[i])
                backtrack(i + 1)
                path.pop()

        backtrack(0)
        return result
