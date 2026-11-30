"""
234. 回文链表 · Easy
https://leetcode.cn/problems/palindrome-linked-list/

思路：快慢指针找到中点（偶数时 slow 指向后半段第一个节点），反转后半段，
再与前半段逐节点比较。比较结束后可选地把后半段反转回来恢复原链表。

复杂度：时间 O(n)，空间 O(1)

易错点：快慢指针用 while fast and fast.next；比较时以反转后的右半段为准，
奇数长度时左半段会多出一个中间节点，正好被忽略。
"""

from common.structures import ListNode


class Solution:
    def isPalindrome(self, head: ListNode | None) -> bool:
        if head is None or head.next is None:
            return True

        slow = fast = head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        # 反转后半段
        prev = None
        cur = slow
        while cur:
            nxt = cur.next
            cur.next = prev
            prev = cur
            cur = nxt

        # 比较前后两半
        left, right = head, prev
        result = True
        while right:
            if left.val != right.val:
                result = False
                break
            left = left.next
            right = right.next

        # 恢复后半段（可选）
        cur, prev = prev, None
        while cur:
            nxt = cur.next
            cur.next = prev
            prev = cur
            cur = nxt

        return result
