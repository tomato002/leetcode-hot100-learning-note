"""
208. 实现 Trie (前缀树) · Medium
https://leetcode.cn/problems/implement-trie-prefix-tree/

思路：每个节点用一个字典保存「字符 -> 子节点」，再用 is_end 标记该节点
是否是一个完整单词的结尾。insert 逐字符向下建节点；search 走完后必须
is_end 为真；startsWith 只要求能走完前缀。

复杂度：时间 O(L)（L 为单词/前缀长度），空间 O(总字符数)

易错点：单词结尾的 is_end 只能由 insert 设置；search 与 startsWith 的
          唯一区别就是最后是否检查 is_end。
"""


class Trie:
    def __init__(self):
        self.children: dict[str, "Trie"] = {}
        self.is_end = False

    def insert(self, word: str) -> None:
        node = self
        for ch in word:
            if ch not in node.children:
                node.children[ch] = Trie()
            node = node.children[ch]
        node.is_end = True

    def search(self, word: str) -> bool:
        node = self._find(word)
        return node is not None and node.is_end

    def startsWith(self, prefix: str) -> bool:
        return self._find(prefix) is not None

    def _find(self, prefix: str) -> "Trie | None":
        node = self
        for ch in prefix:
            if ch not in node.children:
                return None
            node = node.children[ch]
        return node
