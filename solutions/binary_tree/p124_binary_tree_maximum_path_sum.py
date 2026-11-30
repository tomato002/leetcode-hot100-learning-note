"""
124. 二叉树中的最大路径和 · Hard
https://leetcode.cn/problems/binary-tree-maximum-path-sum/

思路：后序遍历计算每个节点能向上贡献的最大增益：节点值加上左右子树中
较大的正增益。经过当前节点的路径和为「左增益 + 节点值 + 右增益」，
用它更新全局最大值。

复杂度：时间 O(n)，空间 O(h)

易错点：负增益要截断为 0；答案可能在任意子树中，必须用全局变量记录；
全负数时答案是最大单节点值，不能初始化为 0。
"""

from common.structures import TreeNode


class Solution:
    def maxPathSum(self, root: TreeNode | None) -> int:
        best = float("-inf")

        def gain(node: TreeNode | None) -> int:
            nonlocal best
            if node is None:
                return 0
            left = max(gain(node.left), 0)
            right = max(gain(node.right), 0)
            best = max(best, node.val + left + right)
            return node.val + max(left, right)

        gain(root)
        return int(best)
