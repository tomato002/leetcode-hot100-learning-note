"""
114. 二叉树展开为链表 · Medium
https://leetcode.cn/problems/flatten-binary-tree-to-linked-list/

思路：先用栈按「根、右、左」的顺序入栈，得到前序遍历顺序；
遍历时用 prev 指针把前一个节点的 right 指向当前节点，并将 left 置空。

复杂度：时间 O(n)，空间 O(h)

易错点：入栈时先右后左，才能保证左子树先被访问；
每个节点的 left 都必须置为 None，包括先前节点的 left。
"""

from common.structures import TreeNode


class Solution:
    def flatten(self, root: TreeNode | None) -> None:
        if root is None:
            return

        stack: list[TreeNode] = [root]
        prev: TreeNode | None = None
        while stack:
            node = stack.pop()
            if node.right:
                stack.append(node.right)
            if node.left:
                stack.append(node.left)
            if prev:
                prev.right = node
            prev = node
            node.left = None
