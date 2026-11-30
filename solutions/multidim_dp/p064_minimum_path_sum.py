"""
64. 最小路径和 · Medium
https://leetcode.cn/problems/minimum-path-sum/

思路：直接在 grid 上原地累加。第一行、第一列只能沿一个方向到达，
先做前缀和；其余格子取上方和左方的较小值累加。

复杂度：时间 O(mn)，空间 O(1)（原地修改，不计输入）

易错点：必须先处理完第一行和第一列，再处理内部，否则边界会越界或漏加。
"""


class Solution:
    def minPathSum(self, grid: list[list[int]]) -> int:
        m, n = len(grid), len(grid[0])
        for i in range(1, m):
            grid[i][0] += grid[i - 1][0]
        for j in range(1, n):
            grid[0][j] += grid[0][j - 1]
        for i in range(1, m):
            for j in range(1, n):
                grid[i][j] += min(grid[i - 1][j], grid[i][j - 1])
        return grid[m - 1][n - 1]
