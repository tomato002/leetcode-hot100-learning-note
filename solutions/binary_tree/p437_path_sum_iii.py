"""
437. 路径总和 III · Medium
https://leetcode.cn/problems/path-sum-iii/

思路：前缀和 + 回溯。从根到当前节点的路径和为 cur，若之前某处前缀和
等于 cur - targetSum，则那段路径之和就是 targetSum。
用哈希表记录前缀和出现次数，进入节点时加一，离开时减一。

复杂度：时间 O(n)，空间 O(h)

易错点：必须回溯删掉当前前缀和，否则会统计到其他分支；
初始化 prefix = {0: 1}，表示从根节点开始的路径。
"""

from common.structures import TreeNode


class Solution:
    def pathSum(self, root: TreeNode | None, targetSum: int) -> int:
        prefix: dict[int, int] = {0: 1}

        def dfs(node: TreeNode | None, cur: int) -> int:
            if node is None:
                return 0
            cur += node.val
            count = prefix.get(cur - targetSum, 0)
            prefix[cur] = prefix.get(cur, 0) + 1
            count += dfs(node.left, cur) + dfs(node.right, cur)
            prefix[cur] -= 1
            return count

        return dfs(root, 0)
