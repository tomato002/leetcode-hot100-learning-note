"""
148. 排序链表 · Medium
https://leetcode.cn/problems/sort-list/

思路：归并排序。快慢指针找中点并断开，递归排序左右两半，再用 dummy+tail
合并两个有序链表。

复杂度：时间 O(n log n)，空间 O(log n)（递归栈）

易错点：找中点时 fast 从 head.next 出发，slow 才会停在前半段末尾；
要在 slow 处断开（slow.next = None），否则递归无法收敛。
"""

from common.structures import ListNode


class Solution:
    def sortList(self, head: ListNode | None) -> ListNode | None:
        if head is None or head.next is None:
            return head

        slow, fast = head, head.next
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        mid = slow.next
        slow.next = None

        left = self.sortList(head)
        right = self.sortList(mid)

        dummy = ListNode()
        tail = dummy
        while left and right:
            if left.val <= right.val:
                tail.next = left
                left = left.next
            else:
                tail.next = right
                right = right.next
            tail = tail.next
        tail.next = left or right
        return dummy.next
