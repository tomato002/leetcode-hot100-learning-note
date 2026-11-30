"""
105. 从前序与中序遍历序列构造二叉树 · Medium
https://leetcode.cn/problems/construct-binary-tree-from-preorder-and-inorder-traversal/

思路：前序首元素是根，在中序中找到根的位置即可划分左右子树；
预先建立「值 -> 中序下标」的哈希表，递归时用边界下标避免切片。

复杂度：时间 O(n)，空间 O(n)（哈希表 + 递归栈）

易错点：左子树大小为 mid - in_lo，前序右子树的起点是
pre_lo + left_size + 1；下标边界要仔细，空区间返回 None。
"""

from common.structures import TreeNode


class Solution:
    def buildTree(self, preorder: list[int], inorder: list[int]) -> TreeNode | None:
        index = {value: i for i, value in enumerate(inorder)}

        def build(pre_lo: int, pre_hi: int, in_lo: int, in_hi: int) -> TreeNode | None:
            if pre_lo > pre_hi:
                return None
            root_val = preorder[pre_lo]
            root = TreeNode(root_val)
            mid = index[root_val]
            left_size = mid - in_lo
            root.left = build(pre_lo + 1, pre_lo + left_size, in_lo, mid - 1)
            root.right = build(pre_lo + left_size + 1, pre_hi, mid + 1, in_hi)
            return root

        return build(0, len(preorder) - 1, 0, len(inorder) - 1)
