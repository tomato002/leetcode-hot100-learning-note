"""子串专题：560 和为 K 的子数组、239 滑动窗口最大值、76 最小覆盖子串。"""

from collections import Counter

from solutions.substring.p076_minimum_window_substring import Solution as MinWindow
from solutions.substring.p239_sliding_window_maximum import Solution as MaxSlidingWindow
from solutions.substring.p560_subarray_sum_equals_k import Solution as SubarraySum


def _covers(window: str, t: str) -> bool:
    """window 中每种字符的数量都不少于 t 中的需求量。"""
    window_count = Counter(window)
    need_count = Counter(t)
    return all(window_count[ch] >= count for ch, count in need_count.items())


# ---------- 560. 和为 K 的子数组 ----------


def test_subarray_sum_example():
    assert SubarraySum().subarraySum([1, 1, 1], 2) == 2


def test_subarray_sum_positive():
    assert SubarraySum().subarraySum([1, 2, 3], 3) == 2


def test_subarray_sum_with_negative_and_zero():
    # 前缀和相等的情况需要哈希表计数：和为 0 的子数组共有 3 个
    assert SubarraySum().subarraySum([1, -1, 0], 0) == 3


def test_subarray_sum_empty():
    assert SubarraySum().subarraySum([], 0) == 0


# ---------- 239. 滑动窗口最大值 ----------


def test_max_sliding_window_example():
    assert MaxSlidingWindow().maxSlidingWindow([1, 3, -1, -3, 5, 3, 6, 7], 3) == [
        3,
        3,
        5,
        5,
        6,
        7,
    ]


def test_max_sliding_window_single_element():
    assert MaxSlidingWindow().maxSlidingWindow([1], 1) == [1]


def test_max_sliding_window_k_equals_one():
    assert MaxSlidingWindow().maxSlidingWindow([1, -1], 1) == [1, -1]


def test_max_sliding_window_k_equals_len():
    assert MaxSlidingWindow().maxSlidingWindow([9, 11], 2) == [11]


# ---------- 76. 最小覆盖子串 ----------


def test_min_window_example():
    result = MinWindow().minWindow("ADOBECODEBANC", "ABC")
    assert len(result) == 4
    assert _covers(result, "ABC")
    assert result in "ADOBECODEBANC"


def test_min_window_exact_match():
    assert MinWindow().minWindow("a", "a") == "a"
    assert MinWindow().minWindow("aa", "aa") == "aa"


def test_min_window_impossible():
    assert MinWindow().minWindow("a", "aa") == ""
    assert MinWindow().minWindow("abc", "d") == ""


def test_min_window_duplicate_chars():
    result = MinWindow().minWindow("aabc", "abc")
    assert len(result) == 3
    assert _covers(result, "abc")
    assert result in "aabc"
