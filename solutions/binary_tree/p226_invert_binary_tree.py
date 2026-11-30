"""
226. 翻转二叉树 · Easy
https://leetcode.cn/problems/invert-binary-tree/

思路：递归翻转左右子树，再交换当前节点的左右指针。

复杂度：时间 O(n)，空间 O(h)

易错点：交换的是子树指针而不是值；先递归还是先交换都可以，但要保证两边都翻转。
"""

from common.structures import TreeNode


class Solution:
    def invertTree(self, root: TreeNode | None) -> TreeNode | None:
        if root is None:
            return None
        root.left, root.right = self.invertTree(root.right), self.invertTree(root.left)
        return root
