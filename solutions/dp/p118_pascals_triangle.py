"""
118. 杨辉三角 · Easy
https://leetcode.cn/problems/pascals-triangle/

思路：逐行构造。每行首尾为 1，中间元素等于上一行相邻两元素之和。

复杂度：时间 O(numRows²)，空间 O(numRows²)（输出本身）
易错点：第 i 行（从 0 开始）有 i + 1 个元素；中间元素下标 j 取 1..i-1。
"""


class Solution:
    def generate(self, numRows: int) -> list[list[int]]:
        triangle: list[list[int]] = []
        for i in range(numRows):
            row = [1] * (i + 1)
            for j in range(1, i):
                row[j] = triangle[i - 1][j - 1] + triangle[i - 1][j]
            triangle.append(row)
        return triangle
