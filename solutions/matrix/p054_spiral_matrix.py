"""
54. 螺旋矩阵 · Medium
https://leetcode.cn/problems/spiral-matrix/

思路：维护上、下、左、右四个边界，按右、下、左、上的顺序遍历，每走完一个方向
就收缩对应边界；当 top > bottom 或 left > right 时停止。遍历下和左之前要检查
边界是否仍然有效，避免单行/单列被重复访问。

复杂度：时间 O(mn)，空间 O(1)（不计输出）
易错点：单行或单列时若不检查 top <= bottom / left <= right，会重复输出。
"""


class Solution:
    def spiralOrder(self, matrix: list[list[int]]) -> list[int]:
        if not matrix or not matrix[0]:
            return []

        top, bottom = 0, len(matrix) - 1
        left, right = 0, len(matrix[0]) - 1
        result: list[int] = []

        while top <= bottom and left <= right:
            for j in range(left, right + 1):
                result.append(matrix[top][j])
            top += 1

            for i in range(top, bottom + 1):
                result.append(matrix[i][right])
            right -= 1

            if top <= bottom:
                for j in range(right, left - 1, -1):
                    result.append(matrix[bottom][j])
                bottom -= 1

            if left <= right:
                for i in range(bottom, top - 1, -1):
                    result.append(matrix[i][left])
                left += 1

        return result
