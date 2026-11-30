"""
206. 反转链表 · Easy
https://leetcode.cn/problems/reverse-linked-list/

思路：迭代三个指针 prev / cur / next。每步先用 next 暂存后继，
再把 cur.next 指向 prev，然后 prev、cur 同步后移，最后 prev 就是新头。

复杂度：时间 O(n)，空间 O(1)

易错点：必须先保存 cur.next 再改指向，否则链表断裂；返回 prev 而不是 cur。
"""

from common.structures import ListNode


class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:
        prev = None
        cur = head
        while cur:
            nxt = cur.next
            cur.next = prev
            prev = cur
            cur = nxt
        return prev
