"""
108. 将有序数组转换为二叉搜索树 · Easy
https://leetcode.cn/problems/convert-sorted-array-to-binary-search-tree/

思路：有序数组的中点是根，递归用左半段构造左子树、右半段构造右子树，
这样天然满足 BST 性质且左右高度差不超过 1。

复杂度：时间 O(n)，空间 O(log n)（递归栈）

易错点：区间用闭区间 [lo, hi]，lo > hi 时返回 None；
取中点用 (lo + hi) // 2 即可，无需纠结左右中点。
"""

from common.structures import TreeNode


class Solution:
    def sortedArrayToBST(self, nums: list[int]) -> TreeNode | None:
        def build(lo: int, hi: int) -> TreeNode | None:
            if lo > hi:
                return None
            mid = (lo + hi) // 2
            node = TreeNode(nums[mid])
            node.left = build(lo, mid - 1)
            node.right = build(mid + 1, hi)
            return node

        return build(0, len(nums) - 1)
