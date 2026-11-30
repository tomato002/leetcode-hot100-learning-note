"""
48. 旋转图像 · Medium
https://leetcode.cn/problems/rotate-image/

思路：先沿主对角线转置（matrix[i][j] 与 matrix[j][i] 交换），再反转每一行，
相当于顺时针旋转 90 度。

复杂度：时间 O(n²)，空间 O(1)
易错点：内层从 j = i + 1 开始，若从 0 开始会把元素换回去。
"""


class Solution:
    def rotate(self, matrix: list[list[int]]) -> None:
        n = len(matrix)
        for i in range(n):
            for j in range(i + 1, n):
                matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]
        for row in matrix:
            row.reverse()
