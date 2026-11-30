"""
236. 二叉树的最近公共祖先 · Medium
https://leetcode.cn/problems/lowest-common-ancestor-of-a-binary-tree/

思路：后序遍历。若当前节点为空或是 p、q 之一，直接返回当前节点；
递归左右子树，若两边都找到，说明当前节点就是 LCA；
否则返回非空的那一边。

复杂度：时间 O(n)，空间 O(h)

易错点：递归返回值表示「该子树中是否找到 p 或 q」；
两边都非空时当前节点才是答案，不能提前返回。
"""

from common.structures import TreeNode


class Solution:
    def lowestCommonAncestor(
        self, root: TreeNode, p: TreeNode, q: TreeNode
    ) -> TreeNode:
        if root is None or root is p or root is q:
            return root
        left = self.lowestCommonAncestor(root.left, p, q)
        right = self.lowestCommonAncestor(root.right, p, q)
        if left and right:
            return root
        return left or right
