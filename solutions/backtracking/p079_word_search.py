"""
79. 单词搜索 · Medium
https://leetcode.cn/problems/word-search/

思路：对网格每个格子尝试作为起点做 DFS。匹配到第 k 个字符后向四个方向
递归找下一个字符；为防走回头路，进入时把当前格临时标记为 "#"，回溯时
恢复原字符。

复杂度：时间 O(m * n * 4^L)（L 为单词长度），空间 O(L)

易错点：四个方向都要尝试且必须回溯恢复棋盘；先判断下标越界和字符是否
          匹配，匹配完最后一个字符即可直接返回 True。
"""


class Solution:
    def exist(self, board: list[list[str]], word: str) -> bool:
        if not board or not board[0]:
            return False

        rows, cols = len(board), len(board[0])

        def dfs(r: int, c: int, index: int) -> bool:
            if index == len(word):
                return True
            if (
                r < 0
                or r >= rows
                or c < 0
                or c >= cols
                or board[r][c] != word[index]
            ):
                return False

            temp = board[r][c]
            board[r][c] = "#"  # 标记已访问，避免重复使用同一格
            found = (
                dfs(r + 1, c, index + 1)
                or dfs(r - 1, c, index + 1)
                or dfs(r, c + 1, index + 1)
                or dfs(r, c - 1, index + 1)
            )
            board[r][c] = temp  # 回溯恢复
            return found

        for r in range(rows):
            for c in range(cols):
                if dfs(r, c, 0):
                    return True
        return False
