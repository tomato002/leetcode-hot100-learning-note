"""
21. 合并两个有序链表 · Easy
https://leetcode.cn/problems/merge-two-sorted-lists/

思路：哑节点 dummy + tail 指针。每次取两个链表头中较小的接到 tail 后面，
最后把未走完的一条整段接上。

复杂度：时间 O(m+n)，空间 O(1)

易错点：比较用 <= 保证稳定；循环结束后用 tail.next = list1 or list2 收尾。
"""

from common.structures import ListNode


class Solution:
    def mergeTwoLists(
        self, list1: ListNode | None, list2: ListNode | None
    ) -> ListNode | None:
        dummy = ListNode()
        tail = dummy
        while list1 and list2:
            if list1.val <= list2.val:
                tail.next = list1
                list1 = list1.next
            else:
                tail.next = list2
                list2 = list2.next
            tail = tail.next
        tail.next = list1 or list2
        return dummy.next
