"""滑动窗口专题：3 无重复字符的最长子串、438 找到字符串中所有字母异位词。"""

from solutions.sliding_window.p003_longest_substring_without_repeating_characters import (
    Solution as LongestSubstring,
)
from solutions.sliding_window.p438_find_all_anagrams_in_a_string import (
    Solution as FindAnagrams,
)


# ---------- 3. 无重复字符的最长子串 ----------


def test_longest_substring_example():
    assert LongestSubstring().lengthOfLongestSubstring("abcabcbb") == 3


def test_longest_substring_all_same_char():
    assert LongestSubstring().lengthOfLongestSubstring("bbbbb") == 1


def test_longest_substring_pwwkew():
    assert LongestSubstring().lengthOfLongestSubstring("pwwkew") == 3


def test_longest_substring_left_does_not_move_back():
    # "abba"：处理第二个 a 时 left 不能回退，答案为 2
    assert LongestSubstring().lengthOfLongestSubstring("abba") == 2


def test_longest_substring_empty():
    assert LongestSubstring().lengthOfLongestSubstring("") == 0


# ---------- 438. 找到字符串中所有字母异位词 ----------


def test_find_anagrams_example():
    assert FindAnagrams().findAnagrams("cbaebabacd", "abc") == [0, 6]


def test_find_anagrams_overlapping():
    assert FindAnagrams().findAnagrams("abab", "ab") == [0, 1, 2]


def test_find_anagrams_p_longer_than_s():
    assert FindAnagrams().findAnagrams("a", "ab") == []


def test_find_anagrams_single_char():
    assert FindAnagrams().findAnagrams("a", "a") == [0]
    assert FindAnagrams().findAnagrams("aaa", "a") == [0, 1, 2]
