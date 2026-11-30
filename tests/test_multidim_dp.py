"""多维动态规划专题测试：62 / 64 / 5 / 1143 / 72。"""

from solutions.multidim_dp.p005_longest_palindromic_substring import (
    Solution as LongestPalindrome,
)
from solutions.multidim_dp.p062_unique_paths import Solution as UniquePaths
from solutions.multidim_dp.p064_minimum_path_sum import Solution as MinPathSum
from solutions.multidim_dp.p072_edit_distance import Solution as EditDistance
from solutions.multidim_dp.p1143_longest_common_subsequence import (
    Solution as LongestCommonSubsequence,
)


def test_unique_paths_example():
    assert UniquePaths().uniquePaths(3, 7) == 28


def test_unique_paths_small():
    assert UniquePaths().uniquePaths(3, 2) == 3


def test_unique_paths_one_by_one():
    assert UniquePaths().uniquePaths(1, 1) == 1


def test_unique_paths_single_row():
    assert UniquePaths().uniquePaths(1, 5) == 1


def test_min_path_sum_example():
    grid = [[1, 3, 1], [1, 5, 1], [4, 2, 1]]
    assert MinPathSum().minPathSum(grid) == 7


def test_min_path_sum_one_by_one():
    assert MinPathSum().minPathSum([[5]]) == 5


def test_min_path_sum_single_row_and_column():
    assert MinPathSum().minPathSum([[1, 2, 3]]) == 6
    assert MinPathSum().minPathSum([[1], [2], [3]]) == 6


def _assert_longest_palindrome(result: str, s: str, expected_len: int) -> None:
    assert len(result) == expected_len
    assert result == result[::-1]
    assert result in s


def test_longest_palindrome_odd_length():
    # "bab" 与 "aba" 都是正确答案，只校验长度/回文/子串性质
    _assert_longest_palindrome(
        LongestPalindrome().longestPalindrome("babad"), "babad", 3
    )


def test_longest_palindrome_even_length():
    _assert_longest_palindrome(
        LongestPalindrome().longestPalindrome("cbbd"), "cbbd", 2
    )


def test_longest_palindrome_single_char():
    _assert_longest_palindrome(LongestPalindrome().longestPalindrome("a"), "a", 1)


def test_longest_palindrome_no_repeat():
    _assert_longest_palindrome(LongestPalindrome().longestPalindrome("ac"), "ac", 1)


def test_lcs_example():
    assert LongestCommonSubsequence().longestCommonSubsequence("abcde", "ace") == 3


def test_lcs_identical():
    assert LongestCommonSubsequence().longestCommonSubsequence("abc", "abc") == 3


def test_lcs_no_common():
    assert LongestCommonSubsequence().longestCommonSubsequence("abc", "def") == 0


def test_lcs_single_chars():
    assert LongestCommonSubsequence().longestCommonSubsequence("a", "a") == 1


def test_edit_distance_horse_ros():
    assert EditDistance().minDistance("horse", "ros") == 3


def test_edit_distance_intention_execution():
    assert EditDistance().minDistance("intention", "execution") == 5


def test_edit_distance_to_empty():
    assert EditDistance().minDistance("a", "") == 1
    assert EditDistance().minDistance("", "abc") == 3


def test_edit_distance_both_empty():
    assert EditDistance().minDistance("", "") == 0
