"""
19. 删除链表的倒数第 N 个结点 · Medium
https://leetcode.cn/problems/remove-nth-node-from-end-of-list/

思路：哑节点 dummy 处理删除头节点的情况。fast 先走 n+1 步，
然后 fast、slow 同步前进，直到 fast 为 None，此时 slow 指向待删除节点的前驱。

复杂度：时间 O(L)，空间 O(1)

易错点：fast 必须走 n+1 步而不是 n 步，才能让 slow 停在待删节点的前一个；
dummy 保证删除头节点时逻辑统一。
"""

from common.structures import ListNode


class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        dummy = ListNode(0, head)
        fast = slow = dummy
        for _ in range(n + 1):
            fast = fast.next
        while fast:
            fast = fast.next
            slow = slow.next
        slow.next = slow.next.next
        return dummy.next
