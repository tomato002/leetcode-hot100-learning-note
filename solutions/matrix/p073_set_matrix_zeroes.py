"""
73. 矩阵置零 · Medium
https://leetcode.cn/problems/set-matrix-zeroes/

思路：把第一行和第一列当作标记位：遍历除第一行/列外的元素，遇到 0 就标记
matrix[i][0] 和 matrix[0][j]。然后再遍历一次置零，最后根据提前记录的两个布尔值
单独处理第一行和第一列。

复杂度：时间 O(mn)，空间 O(1)
易错点：必须先用布尔变量记录第一行/列原本是否有 0，否则标记过程会污染它们。
"""


class Solution:
    def setZeroes(self, matrix: list[list[int]]) -> None:
        m, n = len(matrix), len(matrix[0])
        first_row_zero = any(matrix[0][j] == 0 for j in range(n))
        first_col_zero = any(matrix[i][0] == 0 for i in range(m))

        for i in range(1, m):
            for j in range(1, n):
                if matrix[i][j] == 0:
                    matrix[i][0] = 0
                    matrix[0][j] = 0

        for i in range(1, m):
            for j in range(1, n):
                if matrix[i][0] == 0 or matrix[0][j] == 0:
                    matrix[i][j] = 0

        if first_row_zero:
            for j in range(n):
                matrix[0][j] = 0
        if first_col_zero:
            for i in range(m):
                matrix[i][0] = 0
