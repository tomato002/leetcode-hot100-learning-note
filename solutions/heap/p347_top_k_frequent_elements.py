"""
347. 前 K 个高频元素 · Medium
https://leetcode.cn/problems/top-k-frequent-elements/

思路：先用 Counter 统计频率，再维护一个大小为 k 的小顶堆（按频率比较），
堆内始终保留频率最高的 k 个元素，最后取出堆中元素的值。

复杂度：时间 O(n log k)，空间 O(n)

易错点：堆按频率排序但结果要返回元素值；堆大小超过 k 时要弹出频率最小的，
即 heappop；返回值顺序无关。
"""

import heapq
from collections import Counter


class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        counts = Counter(nums)
        heap: list[tuple[int, int]] = []

        for num, freq in counts.items():
            heapq.heappush(heap, (freq, num))
            if len(heap) > k:
                heapq.heappop(heap)

        return [num for _, num in heap]
