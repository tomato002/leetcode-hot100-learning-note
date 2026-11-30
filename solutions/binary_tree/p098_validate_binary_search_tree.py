"""
98. 验证二叉搜索树 · Medium
https://leetcode.cn/problems/validate-binary-search-tree/

思路：递归时携带每个节点允许的取值区间 (low, high)。左子树的上界收紧为
当前值，右子树的下界收紧为当前值；节点值必须严格位于区间内。

复杂度：时间 O(n)，空间 O(h)

易错点：只比较父子节点是不够的，必须用祖先传下来的区间；
边界用浮点无穷，且判断要严格（不能取等号）。
"""

from common.structures import TreeNode


class Solution:
    def isValidBST(self, root: TreeNode | None) -> bool:
        def valid(node: TreeNode | None, low: float, high: float) -> bool:
            if node is None:
                return True
            if not (low < node.val < high):
                return False
            return valid(node.left, low, node.val) and valid(node.right, node.val, high)

        return valid(root, float("-inf"), float("inf"))
