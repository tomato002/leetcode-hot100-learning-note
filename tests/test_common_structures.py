"""基础构造/序列化工具自身的测试。"""

from common.structures import (
    build_linked_list,
    build_random_list,
    build_tree,
    inorder,
    linked_list_to_list,
    random_list_to_pairs,
    tree_to_list,
)


def test_linked_list_roundtrip():
    head = build_linked_list([1, 2, 3])
    assert linked_list_to_list(head) == [1, 2, 3]
    assert linked_list_to_list(build_linked_list([])) == []


def test_tree_roundtrip():
    root = build_tree([3, 9, 20, None, None, 15, 7])
    assert tree_to_list(root) == [3, 9, 20, None, None, 15, 7]
    assert inorder(root) == [9, 3, 15, 20, 7]
    assert build_tree([]) is None


def test_tree_roundtrip_skewed():
    root = build_tree([1, None, 2, None, 3])
    assert tree_to_list(root) == [1, None, 2, None, 3]


def test_random_list_roundtrip():
    head = build_random_list([(7, None), (13, 0), (11, 4), (10, 2), (1, 0)])
    assert random_list_to_pairs(head) == [
        (7, None),
        (13, 0),
        (11, 4),
        (10, 2),
        (1, 0),
    ]
