"""
240. 搜索二维矩阵 II · Medium
https://leetcode.cn/problems/search-a-2d-matrix-ii/

思路：从右上角出发。当前值大于 target 就左移（该列下方都更大），小于 target 就
下移（该行左侧都更小），相等返回 True；越界则不存在。

复杂度：时间 O(m + n)，空间 O(1)
易错点：起点必须是右上角或左下角；左上/右下无法同时排除一整行或一整列。
"""


class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        if not matrix or not matrix[0]:
            return False

        m, n = len(matrix), len(matrix[0])
        i, j = 0, n - 1
        while i < m and j >= 0:
            if matrix[i][j] == target:
                return True
            if matrix[i][j] > target:
                j -= 1
            else:
                i += 1
        return False
