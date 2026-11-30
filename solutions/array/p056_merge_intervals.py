"""
56. 合并区间 · Medium
https://leetcode.cn/problems/merge-intervals/

思路：按区间左端点排序，顺序扫描并合并：若当前区间左端点 <= 结果最后一个区间的
右端点，说明重叠（含端点相接），更新右端点为两者最大值；否则追加新区间。

复杂度：时间 O(n log n)，空间 O(n)
易错点：排序不能省；合并右端点要取 max，否则被小区间覆盖会丢掉更长的区间。
"""


class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        if not intervals:
            return []
        intervals.sort(key=lambda interval: interval[0])
        merged = [intervals[0]]
        for left, right in intervals[1:]:
            if left <= merged[-1][1]:
                merged[-1][1] = max(merged[-1][1], right)
            else:
                merged.append([left, right])
        return merged
