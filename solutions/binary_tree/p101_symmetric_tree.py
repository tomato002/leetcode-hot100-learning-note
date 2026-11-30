"""
101. 对称二叉树 · Easy
https://leetcode.cn/problems/symmetric-tree/

思路：对称比较两棵子树：左子树的左孩子对应右子树的右孩子，
左子树的右孩子对应右子树的左孩子，逐层递归检查。

复杂度：时间 O(n)，空间 O(h)

易错点：比较的是镜像位置而不是同侧位置；两个节点都为空才算对称。
"""

from common.structures import TreeNode


class Solution:
    def isSymmetric(self, root: TreeNode | None) -> bool:
        def mirror(a: TreeNode | None, b: TreeNode | None) -> bool:
            if a is None and b is None:
                return True
            if a is None or b is None or a.val != b.val:
                return False
            return mirror(a.left, b.right) and mirror(a.right, b.left)

        if root is None:
            return True
        return mirror(root.left, root.right)
