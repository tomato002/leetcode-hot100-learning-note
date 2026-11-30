"""
49. 字母异位词分组 · Medium
https://leetcode.cn/problems/group-anagrams/

思路：互为字母异位词的字符串排序后必然相同，因此把排序后的字符串作为哈希表的键，把原字符串追加到对应分组。
复杂度：时间 O(n * k log k)，空间 O(n * k)，其中 k 为字符串的最大长度
易错点：键要用排序后的字符串（或 26 长度计数元组）这类不可变对象，不能直接用原串；返回的是字典的值集合，顺序无关。
"""


class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        groups: dict[str, list[str]] = {}
        for s in strs:
            key = "".join(sorted(s))
            groups.setdefault(key, []).append(s)
        return list(groups.values())
