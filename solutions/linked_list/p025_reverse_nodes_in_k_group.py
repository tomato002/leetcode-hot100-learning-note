"""
25. K 个一组翻转链表 · Hard
https://leetcode.cn/problems/reverse-nodes-in-k-group/

思路：哑节点 group_prev 指向每组前驱。先向后探测 k 个节点，不足 k 个直接结束；
否则记下 group_next，把这一组就地反转，再把反转后的头接到 group_prev.next，
原组头（现已变成组尾）作为下一轮的 group_prev。

复杂度：时间 O(n)，空间 O(1)

易错点：探测时 node 从 group_prev 出发走 k 步；反转时 prev 初始化为 group_next，
这样组尾会自然接上后一段；group_prev 更新为反转前的组头。
"""

from common.structures import ListNode


class Solution:
    def reverseKGroup(self, head: ListNode | None, k: int) -> ListNode | None:
        dummy = ListNode(0, head)
        group_prev = dummy
        while True:
            node = group_prev
            for _ in range(k):
                node = node.next
                if node is None:
                    return dummy.next
            group_next = node.next

            prev, cur = group_next, group_prev.next
            for _ in range(k):
                nxt = cur.next
                cur.next = prev
                prev = cur
                cur = nxt

            old_head = group_prev.next
            group_prev.next = prev
            group_prev = old_head
