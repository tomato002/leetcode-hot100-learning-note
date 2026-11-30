"""
994. 腐烂的橘子 · Medium
https://leetcode.cn/problems/rotting-oranges/

思路：多源 BFS。把所有腐烂橘子作为第 0 层一起入队，同时统计新鲜橘子数。
每一层 BFS 代表一分钟，层数减一后把下一层入队；若结束后仍有新鲜橘子，
说明有橘子永远不会腐烂，返回 -1。

复杂度：时间 O(m * n)，空间 O(m * n)

易错点：多源要一次性全部入队；分钟数只在「这一层确实有传播」时增加，
          否则最后一层会把答案多算 1。
"""

from collections import deque


class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:
        if not grid or not grid[0]:
            return 0

        rows, cols = len(grid), len(grid[0])
        queue: deque[tuple[int, int]] = deque()
        fresh = 0
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 2:
                    queue.append((r, c))
                elif grid[r][c] == 1:
                    fresh += 1

        minutes = 0
        directions = ((1, 0), (-1, 0), (0, 1), (0, -1))
        while queue and fresh > 0:
            minutes += 1
            for _ in range(len(queue)):
                r, c = queue.popleft()
                for dr, dc in directions:
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1:
                        grid[nr][nc] = 2
                        fresh -= 1
                        queue.append((nr, nc))

        return minutes if fresh == 0 else -1
