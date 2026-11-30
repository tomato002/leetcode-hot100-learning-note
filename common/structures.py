"""LeetCode 本地测试用的基础数据结构与构造/序列化工具。

题解文件从这里导入 ListNode / TreeNode / Node，方便在本地直接运行测试；
复制到 LeetCode 时删掉对应的 import 即可。
"""

from __future__ import annotations

from collections import deque
from typing import Iterable


class ListNode:
    def __init__(self, val: int = 0, next: "ListNode | None" = None):
        self.val = val
        self.next = next

    def __repr__(self) -> str:
        return f"ListNode({self.val})"


class TreeNode:
    def __init__(
        self,
        val: int = 0,
        left: "TreeNode | None" = None,
        right: "TreeNode | None" = None,
    ):
        self.val = val
        self.left = left
        self.right = right

    def __repr__(self) -> str:
        return f"TreeNode({self.val})"


class Node:
    """138. 随机链表的复制专用节点。"""

    def __init__(
        self,
        x: int = 0,
        next: "Node | None" = None,
        random: "Node | None" = None,
    ):
        self.val = x
        self.next = next
        self.random = random


def build_linked_list(values: Iterable[int]) -> ListNode | None:
    dummy = ListNode()
    tail = dummy
    for value in values:
        tail.next = ListNode(value)
        tail = tail.next
    return dummy.next


def linked_list_to_list(head: ListNode | None) -> list[int]:
    result: list[int] = []
    while head:
        result.append(head.val)
        head = head.next
    return result


def find_node(head: ListNode | None, val: int) -> ListNode | None:
    while head:
        if head.val == val:
            return head
        head = head.next
    return None


def build_tree(values: Iterable[int | None]) -> TreeNode | None:
    """按 LeetCode 层序数组构造二叉树，None 表示空节点。"""
    vals = list(values)
    if not vals or vals[0] is None:
        return None

    root = TreeNode(vals[0])
    queue: deque[TreeNode] = deque([root])
    i = 1
    while queue and i < len(vals):
        node = queue.popleft()
        if i < len(vals) and vals[i] is not None:
            node.left = TreeNode(vals[i])
            queue.append(node.left)
        i += 1
        if i < len(vals) and vals[i] is not None:
            node.right = TreeNode(vals[i])
            queue.append(node.right)
        i += 1
    return root


def tree_to_list(root: TreeNode | None) -> list[int | None]:
    """层序序列化并去掉末尾的 None，便于与 LeetCode 示例比较。"""
    if root is None:
        return []

    result: list[int | None] = []
    queue: deque[TreeNode | None] = deque([root])
    while queue:
        node = queue.popleft()
        if node is None:
            result.append(None)
            continue
        result.append(node.val)
        queue.append(node.left)
        queue.append(node.right)

    while result and result[-1] is None:
        result.pop()
    return result


def inorder(root: TreeNode | None) -> list[int]:
    if root is None:
        return []
    return inorder(root.left) + [root.val] + inorder(root.right)


def build_random_list(pairs: list[tuple[int, int | None]]) -> Node | None:
    """pairs: [(val, random_index), ...]，random_index 为 None 表示 random 为空。"""
    if not pairs:
        return None

    nodes = [Node(val) for val, _ in pairs]
    for i, node in enumerate(nodes):
        if i + 1 < len(nodes):
            node.next = nodes[i + 1]
        random_index = pairs[i][1]
        node.random = nodes[random_index] if random_index is not None else None
    return nodes[0]


def random_list_to_pairs(head: Node | None) -> list[tuple[int, int | None]]:
    nodes: list[Node] = []
    index: dict[int, int] = {}
    cur = head
    while cur:
        index[id(cur)] = len(nodes)
        nodes.append(cur)
        cur = cur.next

    result: list[tuple[int, int | None]] = []
    for node in nodes:
        random_node = node.random
        result.append(
            (node.val, index[id(random_node)] if random_node is not None else None)
        )
    return result
