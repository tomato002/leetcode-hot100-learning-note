"""
763. 划分字母区间 · Medium
https://leetcode.cn/problems/partition-labels/

思路：先记录每个字符最后出现的位置。从左到右遍历，维护当前片段的右边界 end，
遇到字符时用它的最后出现位置扩展 end；当遍历到 end 时，说明当前片段内的所有
字符都不会出现在后面，可以切分出一个片段。

复杂度：时间 O(n)，空间 O(1)（字符集大小固定为 26）
易错点：切分后 start 更新为 i + 1；片段长度是 end - start + 1。
"""


class Solution:
    def partitionLabels(self, s: str) -> list[int]:
        last = {ch: i for i, ch in enumerate(s)}
        result: list[int] = []
        start = 0
        end = 0
        for i, ch in enumerate(s):
            end = max(end, last[ch])
            if i == end:
                result.append(end - start + 1)
                start = i + 1
        return result
