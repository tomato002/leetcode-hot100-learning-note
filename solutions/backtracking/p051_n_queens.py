"""
51. N 皇后 · Hard
https://leetcode.cn/problems/n-queens/

思路：逐行回溯。用三个集合分别记录已被占用的列 col、主对角线 diag1
（row - col）和副对角线 diag2（row + col）。每行尝试放一个皇后，位置
合法就标记并进入下一行，回溯时撤销；放满 n 行后由 queen 列号构造棋盘。

复杂度：时间 O(n!)，空间 O(n)

易错点：两条对角线分别用 row - col 和 row + col 唯一标识；构造棋盘时
          每行只有 queen[row] 位置是 "Q"，其余是 "."。
"""


class Solution:
    def solveNQueens(self, n: int) -> list[list[str]]:
        col: set[int] = set()
        diag1: set[int] = set()  # row - col
        diag2: set[int] = set()  # row + col
        queens = [-1] * n
        result: list[list[str]] = []

        def backtrack(row: int) -> None:
            if row == n:
                result.append(["." * c + "Q" + "." * (n - c - 1) for c in queens])
                return
            for c in range(n):
                if c in col or row - c in diag1 or row + c in diag2:
                    continue
                col.add(c)
                diag1.add(row - c)
                diag2.add(row + c)
                queens[row] = c
                backtrack(row + 1)
                queens[row] = -1
                col.remove(c)
                diag1.remove(row - c)
                diag2.remove(row + c)

        backtrack(0)
        return result
