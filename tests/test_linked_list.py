"""链表专题测试：160 / 206 / 234 / 141 / 142 / 21 / 2 / 19 / 24 / 25 / 138 / 148 / 23 / 146。"""

from common.structures import (
    ListNode,
    build_linked_list,
    build_random_list,
    linked_list_to_list,
    random_list_to_pairs,
)
from solutions.linked_list.p002_add_two_numbers import Solution as AddTwoNumbers
from solutions.linked_list.p019_remove_nth_node_from_end_of_list import (
    Solution as RemoveNthFromEnd,
)
from solutions.linked_list.p021_merge_two_sorted_lists import (
    Solution as MergeTwoLists,
)
from solutions.linked_list.p023_merge_k_sorted_lists import Solution as MergeKLists
from solutions.linked_list.p024_swap_nodes_in_pairs import Solution as SwapPairs
from solutions.linked_list.p025_reverse_nodes_in_k_group import (
    Solution as ReverseKGroup,
)
from solutions.linked_list.p138_copy_list_with_random_pointer import (
    Solution as CopyRandomList,
)
from solutions.linked_list.p141_linked_list_cycle import Solution as HasCycle
from solutions.linked_list.p142_linked_list_cycle_ii import Solution as DetectCycle
from solutions.linked_list.p146_lru_cache import LRUCache
from solutions.linked_list.p148_sort_list import Solution as SortList
from solutions.linked_list.p160_intersection_of_two_linked_lists import (
    Solution as GetIntersectionNode,
)
from solutions.linked_list.p206_reverse_linked_list import Solution as ReverseList
from solutions.linked_list.p234_palindrome_linked_list import Solution as IsPalindrome


# ---------------------------------------------------------------- helpers
def _attach(prefix_values, tail):
    """在 prefix_values 构造的链表尾部接上 tail，返回新链表头。"""
    head = build_linked_list(prefix_values)
    if head is None:
        return tail
    cur = head
    while cur.next:
        cur = cur.next
    cur.next = tail
    return head


def _cycle_with_nodes(values, entry_index):
    """按 values 构造链表，并把尾节点指向 entry_index；entry_index=None 表示无环。"""
    if not values:
        return None, []
    nodes = [ListNode(v) for v in values]
    for i in range(len(nodes) - 1):
        nodes[i].next = nodes[i + 1]
    if entry_index is not None:
        nodes[-1].next = nodes[entry_index]
    return nodes[0], nodes


# ---------------------------------------------------------------- 160 相交链表
def test_intersection_example_identity():
    common = build_linked_list([8, 4, 5])
    head_a = _attach([4, 1], common)
    head_b = _attach([5, 6, 1], common)

    result = GetIntersectionNode().getIntersectionNode(head_a, head_b)

    assert result is common
    assert result.val == 8


def test_intersection_none():
    head_a = build_linked_list([2, 6, 4])
    head_b = build_linked_list([1, 5])
    assert GetIntersectionNode().getIntersectionNode(head_a, head_b) is None


def test_intersection_shared_head_single_node():
    common = build_linked_list([1])
    head_a = _attach([], common)  # A 只有一个节点，就是交点
    head_b = _attach([9, 9], common)
    assert GetIntersectionNode().getIntersectionNode(head_a, head_b) is common


# ---------------------------------------------------------------- 206 反转链表
def test_reverse_list_example():
    head = build_linked_list([1, 2, 3, 4, 5])
    assert linked_list_to_list(ReverseList().reverseList(head)) == [5, 4, 3, 2, 1]


def test_reverse_list_empty_and_single():
    assert ReverseList().reverseList(None) is None
    single = ReverseList().reverseList(build_linked_list([7]))
    assert linked_list_to_list(single) == [7]


# ---------------------------------------------------------------- 234 回文链表
def test_palindrome_odd_length():
    head = build_linked_list([1, 2, 3, 2, 1])
    assert IsPalindrome().isPalindrome(head) is True
    # 可选恢复：判断后链表应保持原样
    assert linked_list_to_list(head) == [1, 2, 3, 2, 1]


def test_palindrome_even_length():
    head = build_linked_list([1, 2, 2, 1])
    assert IsPalindrome().isPalindrome(head) is True
    assert linked_list_to_list(head) == [1, 2, 2, 1]


def test_palindrome_single_and_empty():
    assert IsPalindrome().isPalindrome(build_linked_list([1])) is True
    assert IsPalindrome().isPalindrome(None) is True


def test_palindrome_false_cases():
    assert IsPalindrome().isPalindrome(build_linked_list([1, 2])) is False
    assert IsPalindrome().isPalindrome(build_linked_list([1, 2, 3, 2, 2])) is False


# ---------------------------------------------------------------- 141 环形链表
def test_has_cycle_example():
    head, _ = _cycle_with_nodes([3, 2, 0, -4], 1)
    assert HasCycle().hasCycle(head) is True


def test_has_cycle_false_and_empty():
    head, _ = _cycle_with_nodes([1, 2], None)
    assert HasCycle().hasCycle(head) is False
    assert HasCycle().hasCycle(None) is False


def test_has_cycle_single_node_self_loop():
    head, _ = _cycle_with_nodes([1], 0)
    assert HasCycle().hasCycle(head) is True


# ---------------------------------------------------------------- 142 环形链表 II
def test_detect_cycle_example_identity():
    head, nodes = _cycle_with_nodes([3, 2, 0, -4], 1)
    assert DetectCycle().detectCycle(head) is nodes[1]


def test_detect_cycle_at_head():
    head, nodes = _cycle_with_nodes([1, 2, 3], 0)
    assert DetectCycle().detectCycle(head) is nodes[0]


def test_detect_cycle_none_and_single_self_loop():
    head, _ = _cycle_with_nodes([1, 2], None)
    assert DetectCycle().detectCycle(head) is None

    head, nodes = _cycle_with_nodes([1], 0)
    assert DetectCycle().detectCycle(head) is nodes[0]


# ---------------------------------------------------------------- 21 合并两个有序链表
def test_merge_two_lists_example():
    l1 = build_linked_list([1, 2, 4])
    l2 = build_linked_list([1, 3, 4])
    merged = MergeTwoLists().mergeTwoLists(l1, l2)
    assert linked_list_to_list(merged) == [1, 1, 2, 3, 4, 4]


def test_merge_two_lists_empty_sides():
    assert MergeTwoLists().mergeTwoLists(None, None) is None
    only = MergeTwoLists().mergeTwoLists(None, build_linked_list([1, 3]))
    assert linked_list_to_list(only) == [1, 3]
    other = MergeTwoLists().mergeTwoLists(build_linked_list([2, 4]), None)
    assert linked_list_to_list(other) == [2, 4]


def test_merge_two_lists_duplicates():
    l1 = build_linked_list([1, 1, 2])
    l2 = build_linked_list([1, 2, 2])
    merged = MergeTwoLists().mergeTwoLists(l1, l2)
    assert linked_list_to_list(merged) == [1, 1, 1, 2, 2, 2]


# ---------------------------------------------------------------- 2 两数相加
def test_add_two_numbers_example():
    l1 = build_linked_list([2, 4, 3])
    l2 = build_linked_list([5, 6, 4])
    assert linked_list_to_list(AddTwoNumbers().addTwoNumbers(l1, l2)) == [7, 0, 8]


def test_add_two_numbers_zeros_and_carry():
    assert linked_list_to_list(
        AddTwoNumbers().addTwoNumbers(
            build_linked_list([0]), build_linked_list([0])
        )
    ) == [0]

    l1 = build_linked_list([9, 9, 9, 9, 9, 9, 9])
    l2 = build_linked_list([9, 9, 9, 9])
    assert linked_list_to_list(AddTwoNumbers().addTwoNumbers(l1, l2)) == [
        8,
        9,
        9,
        9,
        0,
        0,
        0,
        1,
    ]


def test_add_two_numbers_different_lengths():
    result = AddTwoNumbers().addTwoNumbers(
        build_linked_list([1]), build_linked_list([9, 9])
    )
    assert linked_list_to_list(result) == [0, 0, 1]


# ---------------------------------------------------------------- 19 删除倒数第 N 个
def test_remove_nth_example():
    head = build_linked_list([1, 2, 3, 4, 5])
    assert linked_list_to_list(RemoveNthFromEnd().removeNthFromEnd(head, 2)) == [
        1,
        2,
        3,
        5,
    ]


def test_remove_nth_last_node():
    head = build_linked_list([1, 2, 3, 4, 5])
    assert linked_list_to_list(RemoveNthFromEnd().removeNthFromEnd(head, 1)) == [
        1,
        2,
        3,
        4,
    ]


def test_remove_nth_head_node():
    head = build_linked_list([1, 2, 3, 4, 5])
    assert linked_list_to_list(RemoveNthFromEnd().removeNthFromEnd(head, 5)) == [
        2,
        3,
        4,
        5,
    ]


def test_remove_nth_single_node():
    assert RemoveNthFromEnd().removeNthFromEnd(build_linked_list([1]), 1) is None


# ---------------------------------------------------------------- 24 两两交换
def test_swap_pairs_example():
    head = build_linked_list([1, 2, 3, 4])
    assert linked_list_to_list(SwapPairs().swapPairs(head)) == [2, 1, 4, 3]


def test_swap_pairs_odd_length():
    head = build_linked_list([1, 2, 3])
    assert linked_list_to_list(SwapPairs().swapPairs(head)) == [2, 1, 3]


def test_swap_pairs_empty_and_single():
    assert SwapPairs().swapPairs(None) is None
    assert linked_list_to_list(SwapPairs().swapPairs(build_linked_list([1]))) == [1]


# ---------------------------------------------------------------- 25 K 个一组翻转
def test_reverse_k_group_example():
    head = build_linked_list([1, 2, 3, 4, 5])
    assert linked_list_to_list(ReverseKGroup().reverseKGroup(head, 2)) == [
        2,
        1,
        4,
        3,
        5,
    ]


def test_reverse_k_group_k_equals_one():
    head = build_linked_list([1, 2, 3])
    assert linked_list_to_list(ReverseKGroup().reverseKGroup(head, 1)) == [1, 2, 3]


def test_reverse_k_group_k_len_and_remainder():
    head = build_linked_list([1, 2, 3, 4, 5])
    assert linked_list_to_list(ReverseKGroup().reverseKGroup(head, 5)) == [
        5,
        4,
        3,
        2,
        1,
    ]

    head = build_linked_list([1, 2, 3, 4, 5])
    assert linked_list_to_list(ReverseKGroup().reverseKGroup(head, 3)) == [
        3,
        2,
        1,
        4,
        5,
    ]


def test_reverse_k_group_k_larger_than_len():
    head = build_linked_list([1, 2])
    assert linked_list_to_list(ReverseKGroup().reverseKGroup(head, 3)) == [1, 2]


# ---------------------------------------------------------------- 138 随机链表复制
def test_copy_random_list_example_and_deep_copy():
    pairs = [(7, None), (13, 0), (11, 4), (10, 2), (1, 0)]
    head = build_random_list(pairs)

    copied = CopyRandomList().copyRandomList(head)

    assert random_list_to_pairs(copied) == pairs

    originals = []
    cur = head
    while cur:
        originals.append(id(cur))
        cur = cur.next

    cur = copied
    while cur:
        assert id(cur) not in originals
        cur = cur.next


def test_copy_random_list_single_self_random():
    head = build_random_list([(5, 0)])
    copied = CopyRandomList().copyRandomList(head)
    assert random_list_to_pairs(copied) == [(5, 0)]
    assert copied is not head
    assert copied.random is copied


def test_copy_random_list_empty():
    assert CopyRandomList().copyRandomList(None) is None


# ---------------------------------------------------------------- 148 排序链表
def test_sort_list_example():
    head = build_linked_list([4, 2, 1, 3])
    assert linked_list_to_list(SortList().sortList(head)) == [1, 2, 3, 4]


def test_sort_list_empty_single_and_duplicates():
    assert SortList().sortList(None) is None
    assert linked_list_to_list(SortList().sortList(build_linked_list([1]))) == [1]
    head = build_linked_list([1, 1, 2, 0, 2])
    assert linked_list_to_list(SortList().sortList(head)) == [0, 1, 1, 2, 2]


def test_sort_list_negative_values():
    head = build_linked_list([-1, 5, 3, 4, 0])
    assert linked_list_to_list(SortList().sortList(head)) == [-1, 0, 3, 4, 5]


# ---------------------------------------------------------------- 23 合并 K 个升序链表
def test_merge_k_lists_example():
    lists = [
        build_linked_list([1, 4, 5]),
        build_linked_list([1, 3, 4]),
        build_linked_list([2, 6]),
    ]
    assert linked_list_to_list(MergeKLists().mergeKLists(lists)) == [
        1,
        1,
        2,
        3,
        4,
        4,
        5,
        6,
    ]


def test_merge_k_lists_all_empty():
    assert MergeKLists().mergeKLists([]) is None
    assert MergeKLists().mergeKLists([None, None]) is None


def test_merge_k_lists_single_and_mixed_empty():
    lists = [build_linked_list([1, 2, 3])]
    assert linked_list_to_list(MergeKLists().mergeKLists(lists)) == [1, 2, 3]

    lists = [None, build_linked_list([1]), None, build_linked_list([0, 2])]
    assert linked_list_to_list(MergeKLists().mergeKLists(lists)) == [0, 1, 2]


# ---------------------------------------------------------------- 146 LRU 缓存
def test_lru_example_sequence():
    cache = LRUCache(2)
    cache.put(1, 1)
    cache.put(2, 2)
    assert cache.get(1) == 1
    cache.put(3, 3)  # 淘汰最久未使用的 key=2
    assert cache.get(2) == -1
    assert cache.get(3) == 3
    cache.put(4, 4)  # 淘汰最久未使用的 key=1
    assert cache.get(1) == -1
    assert cache.get(3) == 3
    assert cache.get(4) == 4


def test_lru_capacity_one():
    cache = LRUCache(1)
    cache.put(1, 1)
    cache.put(1, 2)  # 更新已有 key，不应淘汰
    assert cache.get(1) == 2
    cache.put(2, 3)  # 淘汰 key=1
    assert cache.get(1) == -1
    assert cache.get(2) == 3


def test_lru_update_existing_key_refreshes_recency():
    cache = LRUCache(2)
    cache.put(1, 1)
    cache.put(2, 2)
    cache.put(1, 10)  # 更新 key=1 并刷新为最近使用
    cache.put(3, 3)  # 应淘汰 key=2
    assert cache.get(2) == -1
    assert cache.get(1) == 10
    assert cache.get(3) == 3
    assert cache.get(99) == -1
