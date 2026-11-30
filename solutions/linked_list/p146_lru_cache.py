"""
146. LRU 缓存 · Medium
https://leetcode.cn/problems/lru-cache/

思路：哈希表 + 双向链表。哈希表 key -> 节点实现 O(1) 查找；
双向链表按访问顺序排列，头部是最新使用、尾部是最久未使用。
get/put 命中时把节点移到头部；容量满时删除尾部节点。

复杂度：时间 O(1)，空间 O(capacity)

易错点：使用 dummy head/tail 统一边界；更新已有 key 也要移到头部；
淘汰时要同时从哈希表和链表中删除节点。
"""


class _DLinkedNode:
    __slots__ = ("key", "val", "prev", "next")

    def __init__(self, key: int = 0, val: int = 0):
        self.key = key
        self.val = val
        self.prev: "_DLinkedNode | None" = None
        self.next: "_DLinkedNode | None" = None


class LRUCache:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache: dict[int, _DLinkedNode] = {}
        self.head = _DLinkedNode()
        self.tail = _DLinkedNode()
        self.head.next = self.tail
        self.tail.prev = self.head

    def _remove(self, node: _DLinkedNode) -> None:
        node.prev.next = node.next
        node.next.prev = node.prev

    def _add_to_front(self, node: _DLinkedNode) -> None:
        node.prev = self.head
        node.next = self.head.next
        self.head.next.prev = node
        self.head.next = node

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        node = self.cache[key]
        self._remove(node)
        self._add_to_front(node)
        return node.val

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            node = self.cache[key]
            node.val = value
            self._remove(node)
            self._add_to_front(node)
            return

        if len(self.cache) >= self.capacity:
            lru = self.tail.prev
            self._remove(lru)
            del self.cache[lru.key]

        node = _DLinkedNode(key, value)
        self.cache[key] = node
        self._add_to_front(node)
