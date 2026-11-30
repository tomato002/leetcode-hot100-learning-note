"""
2. 两数相加 · Medium
https://leetcode.cn/problems/add-two-numbers/

思路：哑节点 + 进位 carry 逐位相加。两个链表都走完后如果 carry 仍为 1，
再补一个值为 1 的节点。

复杂度：时间 O(max(m,n))，空间 O(max(m,n))（结果链表）

易错点：循环条件要包含 carry；某条链表走完时用 0 补位；carry 用整除 10 更新。
"""

from common.structures import ListNode


class Solution:
    def addTwoNumbers(
        self, l1: ListNode | None, l2: ListNode | None
    ) -> ListNode | None:
        dummy = ListNode()
        tail = dummy
        carry = 0
        while l1 or l2 or carry:
            x = l1.val if l1 else 0
            y = l2.val if l2 else 0
            total = x + y + carry
            carry = total // 10
            tail.next = ListNode(total % 10)
            tail = tail.next
            l1 = l1.next if l1 else None
            l2 = l2.next if l2 else None
        return dummy.next
