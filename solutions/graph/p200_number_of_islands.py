"""
200. 岛屿数量 · Medium
https://leetcode.cn/problems/number-of-islands/

思路：遍历网格，遇到 "1" 就用 DFS 把相连的陆地全部标记为 "0"（沉岛），
每触发一次 DFS 就说明发现了一个新岛屿，计数器加一。

复杂度：时间 O(m * n)，空间 O(m * n)（最坏递归栈）

易错点：标记要在进入 DFS 时立刻做，否则会重复访问甚至栈溢出；
          边界判断要写在递归入口。
"""


class Solution:
    def numIslands(self, grid: list[list[str]]) -> int:
        if not grid or not grid[0]:
            return 0

        rows, cols = len(grid), len(grid[0])

        def dfs(r: int, c: int) -> None:
            if r < 0 or r >= rows or c < 0 or c >= cols or grid[r][c] != "1":
                return
            grid[r][c] = "0"  # 沉岛，避免重复访问
            dfs(r + 1, c)
            dfs(r - 1, c)
            dfs(r, c + 1)
            dfs(r, c - 1)

        count = 0
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == "1":
                    count += 1
                    dfs(r, c)
        return count
