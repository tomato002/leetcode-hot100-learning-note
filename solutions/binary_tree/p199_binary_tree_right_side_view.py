"""
199. 二叉树的右视图 · Medium
https://leetcode.cn/problems/binary-tree-right-side-view/

思路：BFS 逐层遍历，每层最后一个节点就是从右侧能看到的节点。

复杂度：时间 O(n)，空间 O(w)

易错点：是每层的最后一个节点，不是最右侧路径；
空树返回空列表。
"""

from collections import deque

from common.structures import TreeNode


class Solution:
    def rightSideView(self, root: TreeNode | None) -> list[int]:
        if root is None:
            return []

        result: list[int] = []
        queue: deque[TreeNode] = deque([root])
        while queue:
            size = len(queue)
            for i in range(size):
                node = queue.popleft()
                if i == size - 1:
                    result.append(node.val)
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
        return result
