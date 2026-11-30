"""二叉树专题（15 题）测试。"""

from common.structures import build_tree, inorder, tree_to_list
from solutions.binary_tree.p094_binary_tree_inorder_traversal import (
    Solution as InorderSolution,
)
from solutions.binary_tree.p098_validate_binary_search_tree import (
    Solution as ValidateBSTSolution,
)
from solutions.binary_tree.p101_symmetric_tree import Solution as SymmetricSolution
from solutions.binary_tree.p102_binary_tree_level_order_traversal import (
    Solution as LevelOrderSolution,
)
from solutions.binary_tree.p104_maximum_depth_of_binary_tree import (
    Solution as MaxDepthSolution,
)
from solutions.binary_tree.p105_construct_binary_tree_from_preorder_and_inorder_traversal import (
    Solution as BuildTreeSolution,
)
from solutions.binary_tree.p108_convert_sorted_array_to_binary_search_tree import (
    Solution as SortedArrayToBSTSolution,
)
from solutions.binary_tree.p114_flatten_binary_tree_to_linked_list import (
    Solution as FlattenSolution,
)
from solutions.binary_tree.p124_binary_tree_maximum_path_sum import (
    Solution as MaxPathSumSolution,
)
from solutions.binary_tree.p199_binary_tree_right_side_view import (
    Solution as RightSideViewSolution,
)
from solutions.binary_tree.p226_invert_binary_tree import Solution as InvertSolution
from solutions.binary_tree.p230_kth_smallest_element_in_a_bst import (
    Solution as KthSmallestSolution,
)
from solutions.binary_tree.p236_lowest_common_ancestor_of_a_binary_tree import (
    Solution as LCASolution,
)
from solutions.binary_tree.p437_path_sum_iii import Solution as PathSumSolution
from solutions.binary_tree.p543_diameter_of_binary_tree import (
    Solution as DiameterSolution,
)


# ---------- 94. 二叉树的中序遍历 ----------


def test_inorder_traversal_example():
    root = build_tree([1, None, 2, 3])
    assert InorderSolution().inorderTraversal(root) == [1, 3, 2]


def test_inorder_traversal_empty_and_skewed():
    assert InorderSolution().inorderTraversal(None) == []
    root = build_tree([5, 3, None, 2, None, 1])
    assert InorderSolution().inorderTraversal(root) == [1, 2, 3, 5]


# ---------- 104. 二叉树的最大深度 ----------


def test_max_depth_example():
    root = build_tree([3, 9, 20, None, None, 15, 7])
    assert MaxDepthSolution().maxDepth(root) == 3


def test_max_depth_empty_single_and_skewed():
    solution = MaxDepthSolution()
    assert solution.maxDepth(None) == 0
    assert solution.maxDepth(build_tree([1])) == 1
    assert solution.maxDepth(build_tree([1, 2, None, 3])) == 3


# ---------- 226. 翻转二叉树 ----------


def test_invert_tree_example():
    root = build_tree([4, 2, 7, 1, 3, 6, 9])
    result = InvertSolution().invertTree(root)
    assert tree_to_list(result) == [4, 7, 2, 9, 6, 3, 1]


def test_invert_tree_empty_and_single():
    assert InvertSolution().invertTree(None) is None
    result = InvertSolution().invertTree(build_tree([1]))
    assert tree_to_list(result) == [1]


# ---------- 101. 对称二叉树 ----------


def test_symmetric_tree_example():
    assert SymmetricSolution().isSymmetric(build_tree([1, 2, 2, 3, 4, 4, 3])) is True


def test_symmetric_tree_asymmetric():
    assert (
        SymmetricSolution().isSymmetric(build_tree([1, 2, 2, None, 3, None, 3]))
        is False
    )


def test_symmetric_tree_empty_and_single():
    solution = SymmetricSolution()
    assert solution.isSymmetric(None) is True
    assert solution.isSymmetric(build_tree([1])) is True


# ---------- 543. 二叉树的直径 ----------


def test_diameter_example():
    root = build_tree([1, 2, 3, 4, 5])
    assert DiameterSolution().diameterOfBinaryTree(root) == 3


def test_diameter_single_and_two_nodes():
    solution = DiameterSolution()
    assert solution.diameterOfBinaryTree(build_tree([1])) == 0
    assert solution.diameterOfBinaryTree(build_tree([1, 2])) == 1


# ---------- 102. 二叉树的层序遍历 ----------


def test_level_order_example():
    root = build_tree([3, 9, 20, None, None, 15, 7])
    assert LevelOrderSolution().levelOrder(root) == [[3], [9, 20], [15, 7]]


def test_level_order_empty_and_single():
    solution = LevelOrderSolution()
    assert solution.levelOrder(None) == []
    assert solution.levelOrder(build_tree([1])) == [[1]]


# ---------- 108. 将有序数组转换为二叉搜索树 ----------


def _assert_height_balanced(node):
    def height(cur):
        if cur is None:
            return 0
        left = height(cur.left)
        right = height(cur.right)
        assert abs(left - right) <= 1
        return 1 + max(left, right)

    height(node)


def test_sorted_array_to_bst_example():
    nums = [-10, -3, 0, 5, 9]
    result = SortedArrayToBSTSolution().sortedArrayToBST(nums)
    assert inorder(result) == nums
    _assert_height_balanced(result)


def test_sorted_array_to_bst_empty_and_single():
    solution = SortedArrayToBSTSolution()
    assert solution.sortedArrayToBST([]) is None
    result = solution.sortedArrayToBST([42])
    assert inorder(result) == [42]
    _assert_height_balanced(result)


# ---------- 98. 验证二叉搜索树 ----------


def test_validate_bst_example():
    assert ValidateBSTSolution().isValidBST(build_tree([2, 1, 3])) is True


def test_validate_bst_invalid_example():
    root = build_tree([5, 1, 4, None, None, 3, 6])
    assert ValidateBSTSolution().isValidBST(root) is False


def test_validate_bst_ancestor_bound_trap():
    # 3 在 5 的右子树中，虽然小于父节点 6，但违反 BST 全局约束
    root = build_tree([5, 4, 6, None, None, 3, 7])
    assert ValidateBSTSolution().isValidBST(root) is False


def test_validate_bst_single_node():
    assert ValidateBSTSolution().isValidBST(build_tree([1])) is True


# ---------- 230. 二叉搜索树中第 K 小的元素 ----------


def test_kth_smallest_example():
    root = build_tree([3, 1, 4, None, 2])
    solution = KthSmallestSolution()
    assert solution.kthSmallest(root, 1) == 1
    assert solution.kthSmallest(root, 3) == 3


def test_kth_smallest_larger_tree_and_single():
    root = build_tree([5, 3, 6, 2, 4, None, None, 1])
    assert KthSmallestSolution().kthSmallest(root, 3) == 3
    assert KthSmallestSolution().kthSmallest(build_tree([1]), 1) == 1


# ---------- 199. 二叉树的右视图 ----------


def test_right_side_view_example():
    root = build_tree([1, 2, 3, None, 5, None, 4])
    assert RightSideViewSolution().rightSideView(root) == [1, 3, 4]


def test_right_side_view_empty_single_and_left_chain():
    solution = RightSideViewSolution()
    assert solution.rightSideView(None) == []
    assert solution.rightSideView(build_tree([1])) == [1]
    assert solution.rightSideView(build_tree([1, 2, None, 3])) == [1, 2, 3]


# ---------- 114. 二叉树展开为链表 ----------


def _flattened_values(root):
    values = []
    node = root
    while node is not None:
        assert node.left is None
        values.append(node.val)
        node = node.right
    return values


def test_flatten_example():
    root = build_tree([1, 2, 5, 3, 4, None, 6])
    FlattenSolution().flatten(root)
    assert _flattened_values(root) == [1, 2, 3, 4, 5, 6]


def test_flatten_empty_and_single():
    assert FlattenSolution().flatten(None) is None
    root = build_tree([1])
    FlattenSolution().flatten(root)
    assert _flattened_values(root) == [1]


# ---------- 105. 从前序与中序遍历序列构造二叉树 ----------


def test_build_tree_example():
    root = BuildTreeSolution().buildTree(
        [3, 9, 20, 15, 7], [9, 3, 15, 20, 7]
    )
    assert tree_to_list(root) == [3, 9, 20, None, None, 15, 7]
    assert inorder(root) == [9, 3, 15, 20, 7]


def test_build_tree_single_and_empty():
    solution = BuildTreeSolution()
    root = solution.buildTree([-1], [-1])
    assert tree_to_list(root) == [-1]
    assert solution.buildTree([], []) is None


# ---------- 437. 路径总和 III ----------


def test_path_sum_example():
    root = build_tree([10, 5, -3, 3, 2, None, 11, 3, -2, None, 1])
    assert PathSumSolution().pathSum(root, 8) == 3


def test_path_sum_zero_count():
    assert PathSumSolution().pathSum(build_tree([1]), 0) == 0


def test_path_sum_negative_values():
    root = build_tree([1, -2, -3])
    assert PathSumSolution().pathSum(root, -1) == 1


# ---------- 236. 二叉树的最近公共祖先 ----------


def _find_node(node, value):
    if node is None:
        return None
    if node.val == value:
        return node
    return _find_node(node.left, value) or _find_node(node.right, value)


def test_lca_example():
    root = build_tree([3, 5, 1, 6, 2, 0, 8, None, None, 7, 4])
    p = _find_node(root, 5)
    q = _find_node(root, 1)
    assert LCASolution().lowestCommonAncestor(root, p, q) is root


def test_lca_node_is_ancestor():
    root = build_tree([3, 5, 1, 6, 2, 0, 8, None, None, 7, 4])
    p = _find_node(root, 5)
    q = _find_node(root, 4)
    assert LCASolution().lowestCommonAncestor(root, p, q) is p


# ---------- 124. 二叉树中的最大路径和 ----------


def test_max_path_sum_example():
    assert MaxPathSumSolution().maxPathSum(build_tree([1, 2, 3])) == 6


def test_max_path_sum_classic():
    root = build_tree([-10, 9, 20, None, None, 15, 7])
    assert MaxPathSumSolution().maxPathSum(root) == 42


def test_max_path_sum_all_negative():
    assert MaxPathSumSolution().maxPathSum(build_tree([-3, -2, -1])) == -1
    assert MaxPathSumSolution().maxPathSum(build_tree([-3])) == -3
