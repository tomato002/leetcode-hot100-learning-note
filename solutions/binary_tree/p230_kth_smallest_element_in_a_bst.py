"""
230. 二叉搜索树中第 K 小的元素 · Medium
https://leetcode.cn/problems/kth-smallest-element-in-a-bst/

思路：BST 的中序遍历是严格递增序列，用迭代方式做中序遍历，
每弹出一个节点就把 k 减 1，减到 0 时该节点即为答案，可提前返回。

复杂度：时间 O(h + k)，空间 O(h)

易错点：找到答案要立即返回，不要继续遍历；k 从 1 开始计数。
"""

from common.structures import TreeNode


class Solution:
    def kthSmallest(self, root: TreeNode | None, k: int) -> int:
        stack: list[TreeNode] = []
        cur = root
        while cur or stack:
            while cur:
                stack.append(cur)
                cur = cur.left
            cur = stack.pop()
            k -= 1
            if k == 0:
                return cur.val
            cur = cur.right
        return -1
