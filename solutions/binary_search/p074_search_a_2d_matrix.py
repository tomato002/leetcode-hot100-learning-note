"""
74. 搜索二维矩阵 · Medium
https://leetcode.cn/problems/search-a-2d-matrix/

思路：矩阵每行有序且下一行首元素大于上一行末元素，整体等价于一个
升序一维数组。用下标 mid 在 [0, m*n) 上二分，行列为 mid // n、mid % n。

复杂度：时间 O(log(mn))，空间 O(1)

易错点：行列换算别写反；空矩阵要提前返回 False。
"""


class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        if not matrix or not matrix[0]:
            return False

        m, n = len(matrix), len(matrix[0])
        lo, hi = 0, m * n
        while lo < hi:
            mid = (lo + hi) // 2
            value = matrix[mid // n][mid % n]
            if value < target:
                lo = mid + 1
            elif value > target:
                hi = mid
            else:
                return True
        return False
