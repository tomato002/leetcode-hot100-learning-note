"""哈希专题：1 两数之和、49 字母异位词分组、128 最长连续序列。"""

from solutions.hash.p001_two_sum import Solution as TwoSum
from solutions.hash.p049_group_anagrams import Solution as GroupAnagrams
from solutions.hash.p128_longest_consecutive_sequence import (
    Solution as LongestConsecutive,
)


def _normalize_groups(groups: list[list[str]]) -> list[list[str]]:
    return sorted(sorted(group) for group in groups)


# ---------- 1. 两数之和 ----------


def test_two_sum_example():
    assert sorted(TwoSum().twoSum([2, 7, 11, 15], 9)) == [0, 1]


def test_two_sum_same_value_twice():
    # 3 + 3 = 6，必须返回两个不同的下标
    assert sorted(TwoSum().twoSum([3, 3], 6)) == [0, 1]


def test_two_sum_no_solution_and_single():
    assert TwoSum().twoSum([1], 2) == []
    assert TwoSum().twoSum([1, 2, 3], 100) == []


# ---------- 49. 字母异位词分组 ----------


def test_group_anagrams_example():
    result = GroupAnagrams().groupAnagrams(
        ["eat", "tea", "tan", "ate", "nat", "bat"]
    )
    expected = [["bat"], ["nat", "tan"], ["ate", "eat", "tea"]]
    assert _normalize_groups(result) == _normalize_groups(expected)


def test_group_anagrams_empty_and_single():
    assert GroupAnagrams().groupAnagrams([""]) == [[""]]
    assert GroupAnagrams().groupAnagrams(["a"]) == [["a"]]


def test_group_anagrams_duplicates():
    assert _normalize_groups(GroupAnagrams().groupAnagrams(["", ""])) == [["", ""]]


# ---------- 128. 最长连续序列 ----------


def test_longest_consecutive_example():
    assert LongestConsecutive().longestConsecutive([100, 4, 200, 1, 3, 2]) == 4


def test_longest_consecutive_with_duplicates():
    assert (
        LongestConsecutive().longestConsecutive([0, 3, 7, 2, 5, 8, 4, 6, 0, 1]) == 9
    )


def test_longest_consecutive_empty_and_single():
    assert LongestConsecutive().longestConsecutive([]) == 0
    assert LongestConsecutive().longestConsecutive([1]) == 1
    assert LongestConsecutive().longestConsecutive([2, 2, 2]) == 1
