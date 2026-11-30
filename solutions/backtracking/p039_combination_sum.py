"""
39. 组合总和 · Medium
https://leetcode.cn/problems/combination-sum/

思路：回溯。用 start 控制可选范围，保证组合内下标不倒退从而去重；
因为同一个数字可以重复使用，递归时传入 i 而不是 i + 1。
当剩余目标 remaining 为 0 时收集结果，小于 0 时剪枝。

复杂度：时间 O(n^(t/min))（指数级），空间 O(t/min)

易错点：可重复选同一个数，递归下标传 i；为避免不同顺序重复，
          不能传 0 或 i - 1。remaining < 0 要及时返回。
"""


class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        path: list[int] = []
        result: list[list[int]] = []

        def backtrack(start: int, remaining: int) -> None:
            if remaining == 0:
                result.append(path[:])
                return
            if remaining < 0:
                return
            for i in range(start, len(candidates)):
                path.append(candidates[i])
                backtrack(i, remaining - candidates[i])  # i 允许重复使用
                path.pop()

        backtrack(0, target)
        return result
