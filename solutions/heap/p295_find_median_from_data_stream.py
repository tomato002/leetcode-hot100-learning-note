"""
295. 数据流的中位数 · Hard
https://leetcode.cn/problems/find-median-from-data-stream/

思路：大顶堆 left 存较小的一半（用负数实现），小顶堆 right 存较大的一半。
每次先压入 left，再把 left 最大值挪到 right；若 right 比 left 多，
就把 right 最小值挪回 left。始终保证 len(left) == len(right) 或
len(left) == len(right) + 1。

复杂度：时间 addNum O(log n)，findMedian O(1)，空间 O(n)

易错点：两个堆的大小差不能超过 1，且 left 不小于 right；偶数个元素时
中位数是两个堆顶的平均值。
"""

import heapq


class MedianFinder:
    def __init__(self):
        self.left: list[int] = []   # 大顶堆（存相反数）
        self.right: list[int] = []  # 小顶堆

    def addNum(self, num: int) -> None:
        heapq.heappush(self.left, -num)
        heapq.heappush(self.right, -heapq.heappop(self.left))
        if len(self.right) > len(self.left):
            heapq.heappush(self.left, -heapq.heappop(self.right))

    def findMedian(self) -> float:
        if len(self.left) > len(self.right):
            return float(-self.left[0])
        return (-self.left[0] + self.right[0]) / 2
