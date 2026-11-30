"""
23. 合并 K 个升序链表 · Hard
https://leetcode.cn/problems/merge-k-sorted-lists/

思路：最小堆。把每个非空链表的头节点以 (val, 链表下标, 节点) 入堆，
每次弹出最小值接到结果尾部，再把该节点的后继入堆，直到堆空。

复杂度：时间 O(N log k)，空间 O(k)（N 为节点总数，k 为链表个数）

易错点：元组里必须带链表下标，节点本身不可比较，避免相同 val 时比较 ListNode；
空链表要跳过，最后 tail.next 置 None。
"""

import heapq

from common.structures import ListNode


class Solution:
    def mergeKLists(self, lists: list[ListNode | None]) -> ListNode | None:
        heap: list[tuple[int, int, ListNode]] = []
        for i, node in enumerate(lists):
            if node:
                heapq.heappush(heap, (node.val, i, node))

        dummy = ListNode()
        tail = dummy
        while heap:
            _, i, node = heapq.heappop(heap)
            tail.next = node
            tail = node
            if node.next:
                heapq.heappush(heap, (node.next.val, i, node.next))
        tail.next = None
        return dummy.next
