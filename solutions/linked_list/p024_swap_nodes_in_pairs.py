"""
24. 两两交换链表中的节点 · Medium
https://leetcode.cn/problems/swap-nodes-in-pairs/

思路：哑节点 + 迭代。prev 指向已处理部分的尾部，每轮取 first = prev.next、
second = first.next，交换两者并接回 prev，然后把 prev 前移到 first。

复杂度：时间 O(n)，空间 O(1)

易错点：循环条件要同时检查 prev.next 和 prev.next.next（剩余不足两个就结束）；
交换顺序：先 first.next = second.next，再 second.next = first，最后 prev.next = second。
"""

from common.structures import ListNode


class Solution:
    def swapPairs(self, head: ListNode | None) -> ListNode | None:
        dummy = ListNode(0, head)
        prev = dummy
        while prev.next and prev.next.next:
            first = prev.next
            second = first.next
            first.next = second.next
            second.next = first
            prev.next = second
            prev = first
        return dummy.next
