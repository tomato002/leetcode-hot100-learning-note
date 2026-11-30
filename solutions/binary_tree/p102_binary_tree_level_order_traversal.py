"""
102. 二叉树的层序遍历 · Medium
https://leetcode.cn/problems/binary-tree-level-order-traversal/

思路：BFS 队列，每轮先记录当前队列长度，只弹出这一层的节点，
把它们的值收集成一层，同时把非空孩子加入队列。

复杂度：时间 O(n)，空间 O(w)，w 为树的最大宽度

易错点：必须用 for 循环固定当前层的 size，不能边遍历边用 len(queue)，
否则会把下一层节点混进当前层。
"""

from collections import deque

from common.structures import TreeNode


class Solution:
    def levelOrder(self, root: TreeNode | None) -> list[list[int]]:
        if root is None:
            return []

        result: list[list[int]] = []
        queue: deque[TreeNode] = deque([root])
        while queue:
            level: list[int] = []
            for _ in range(len(queue)):
                node = queue.popleft()
                level.append(node.val)
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
            result.append(level)
        return result
