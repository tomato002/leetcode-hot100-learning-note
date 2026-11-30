"""
160. 相交链表 · Easy
https://leetcode.cn/problems/intersection-of-two-linked-lists/

思路：指针 a、b 分别从两条链表头出发，走到末尾后切换到另一条链表的头继续走。
两条路线的总长度相同，若相交最终会在交点相遇；若不相交，会同时走到 None。

复杂度：时间 O(m+n)，空间 O(1)

易错点：切换目标是「另一条链表的头」而不是自己的头；循环用 while a is not b，
相遇返回 a，不相交时两者同时为 None 也会退出。
"""

from common.structures import ListNode


class Solution:
    def getIntersectionNode(self, headA: ListNode, headB: ListNode) -> ListNode | None:
        a, b = headA, headB
        while a is not b:
            a = a.next if a else headB
            b = b.next if b else headA
        return a
