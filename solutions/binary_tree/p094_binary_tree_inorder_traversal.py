"""
94. 二叉树的中序遍历 · Easy
https://leetcode.cn/problems/binary-tree-inorder-traversal/

思路：用显式栈模拟递归。沿左链一路入栈，弹栈时访问节点，再转向右子树。

复杂度：时间 O(n)，空间 O(h)，h 为树高

易错点：循环条件是 cur 或 stack 非空，两者缺一不可；访问完节点后要转向右子树。
"""

from common.structures import TreeNode


class Solution:
    def inorderTraversal(self, root: TreeNode | None) -> list[int]:
        result: list[int] = []
        stack: list[TreeNode] = []
        cur = root
        while cur or stack:
            while cur:
                stack.append(cur)
                cur = cur.left
            cur = stack.pop()
            result.append(cur.val)
            cur = cur.right
        return result
