"""
142. 环形链表 II · Medium
https://leetcode.cn/problems/linked-list-cycle-ii/

思路：先用快慢指针判断是否有环并找到相遇点；相遇后让一个指针回到 head，
另一个留在相遇点，两者每次都走一步，再次相遇处就是环的入口。

复杂度：时间 O(n)，空间 O(1)

易错点：没有环时返回 None；相遇后的第二阶段两个指针速度相同，都是每次一步。
"""

from common.structures import ListNode


class Solution:
    def detectCycle(self, head: ListNode | None) -> ListNode | None:
        slow = fast = head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
            if slow is fast:
                ptr = head
                while ptr is not slow:
                    ptr = ptr.next
                    slow = slow.next
                return ptr
        return None
