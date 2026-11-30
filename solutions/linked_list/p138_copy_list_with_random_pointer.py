"""
138. 随机链表的复制 · Medium
https://leetcode.cn/problems/copy-list-with-random-pointer/

思路：哈希表 old -> new。第一遍遍历原链表，为每个节点创建对应的新节点；
第二遍再根据哈希表设置新节点的 next 和 random。

复杂度：时间 O(n)，空间 O(n)

易错点：random 可能为 None，用 mapping.get(cur.random) 统一处理；
必须返回 mapping[head] 而不是原 head；空链表直接返回 None。
"""

from common.structures import Node


class Solution:
    def copyRandomList(self, head: Node | None) -> Node | None:
        if head is None:
            return None

        mapping: dict[Node, Node] = {}
        cur = head
        while cur:
            mapping[cur] = Node(cur.val)
            cur = cur.next

        cur = head
        while cur:
            copied = mapping[cur]
            copied.next = mapping.get(cur.next)
            copied.random = mapping.get(cur.random)
            cur = cur.next
        return mapping[head]
