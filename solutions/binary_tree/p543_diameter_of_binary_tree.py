"""
543. 二叉树的直径 · Easy
https://leetcode.cn/problems/diameter-of-binary-tree/

思路：后序遍历求每个节点的深度，经过该节点的最长路径为
左深度 + 右深度，用全局变量记录最大值。

复杂度：时间 O(n)，空间 O(h)

易错点：直径按边数计算，是左右深度之和而不是再加 1；
最长路径不一定经过根节点，必须在每个节点处更新答案。
"""

from common.structures import TreeNode


class Solution:
    def diameterOfBinaryTree(self, root: TreeNode | None) -> int:
        best = 0

        def depth(node: TreeNode | None) -> int:
            nonlocal best
            if node is None:
                return 0
            left = depth(node.left)
            right = depth(node.right)
            best = max(best, left + right)
            return 1 + max(left, right)

        depth(root)
        return best
