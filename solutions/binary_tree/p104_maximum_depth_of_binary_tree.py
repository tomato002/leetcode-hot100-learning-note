"""
104. 二叉树的最大深度 · Easy
https://leetcode.cn/problems/maximum-depth-of-binary-tree/

思路：空树深度为 0，否则深度为 1 + 左右子树深度的较大值。

复杂度：时间 O(n)，空间 O(h)，h 为树高（递归栈）

易错点：空节点返回 0；不要忘记加 1 表示当前层。
"""

from common.structures import TreeNode


class Solution:
    def maxDepth(self, root: TreeNode | None) -> int:
        if root is None:
            return 0
        return 1 + max(self.maxDepth(root.left), self.maxDepth(root.right))
