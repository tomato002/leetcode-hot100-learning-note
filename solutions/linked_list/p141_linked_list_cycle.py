"""
141. 环形链表 · Easy
https://leetcode.cn/problems/linked-list-cycle/

思路：Floyd 判圈。slow 每次走一步，fast 每次走两步；若存在环，
fast 一定会追上 slow，否则 fast 先到达 None。

复杂度：时间 O(n)，空间 O(1)

易错点：循环条件必须是 while fast and fast.next，否则 fast.next.next 会空指针；
判断相遇用 is 比较节点身份。
"""

from common.structures import ListNode


class Solution:
    def hasCycle(self, head: ListNode | None) -> bool:
        slow = fast = head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
            if slow is fast:
                return True
        return False
