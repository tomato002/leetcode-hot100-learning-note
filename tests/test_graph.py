"""图论专题测试：200 / 994 / 207 / 208。"""

from solutions.graph.p200_number_of_islands import Solution as IslandsSolution
from solutions.graph.p994_rotting_oranges import Solution as OrangesSolution
from solutions.graph.p207_course_schedule import Solution as CourseSolution
from solutions.graph.p208_implement_trie_prefix_tree import Trie as TrieSolution


# ---------- 200. 岛屿数量 ----------


def test_num_islands_multiple_components():
    grid = [
        ["1", "1", "0", "0", "0"],
        ["1", "1", "0", "0", "0"],
        ["0", "0", "1", "0", "0"],
        ["0", "0", "0", "1", "1"],
    ]
    assert IslandsSolution().numIslands(grid) == 3


def test_num_islands_empty_and_all_water():
    assert IslandsSolution().numIslands([]) == 0
    assert IslandsSolution().numIslands([["0"]]) == 0


def test_num_islands_single_land():
    assert IslandsSolution().numIslands([["1"]]) == 1


# ---------- 994. 腐烂的橘子 ----------


def test_oranges_rotting_layers():
    grid = [
        [2, 1, 1],
        [1, 1, 0],
        [0, 1, 1],
    ]
    assert OrangesSolution().orangesRotting(grid) == 4


def test_oranges_rotting_impossible():
    # 左下角的橘子被空格隔开，永远无法腐烂
    grid = [
        [2, 1, 1],
        [0, 1, 1],
        [1, 0, 1],
    ]
    assert OrangesSolution().orangesRotting(grid) == -1


def test_oranges_rotting_no_fresh():
    assert OrangesSolution().orangesRotting([[0, 2]]) == 0
    assert OrangesSolution().orangesRotting([[0]]) == 0


def test_oranges_rotting_only_fresh_no_rotten():
    assert OrangesSolution().orangesRotting([[1, 1], [1, 1]]) == -1


# ---------- 207. 课程表 ----------


def test_can_finish_valid_order():
    assert CourseSolution().canFinish(2, [[1, 0]]) is True


def test_can_finish_detects_cycle():
    assert CourseSolution().canFinish(2, [[1, 0], [0, 1]]) is False


def test_can_finish_without_prerequisites():
    assert CourseSolution().canFinish(3, []) is True


def test_can_finish_long_chain():
    prerequisites = [[1, 0], [2, 1], [3, 2]]
    assert CourseSolution().canFinish(4, prerequisites) is True


# ---------- 208. 实现 Trie ----------


def test_trie_prefix_vs_word():
    trie = TrieSolution()
    trie.insert("apple")
    assert trie.search("apple") is True
    # "app" 只是前缀，不是完整单词
    assert trie.search("app") is False
    assert trie.startsWith("app") is True


def test_trie_missing_prefix():
    trie = TrieSolution()
    trie.insert("apple")
    assert trie.search("apples") is False
    assert trie.startsWith("b") is False


def test_trie_insert_updates_end_flag():
    trie = TrieSolution()
    trie.insert("app")
    assert trie.search("app") is True
    trie.insert("apple")
    assert trie.search("app") is True
    assert trie.search("apple") is True


def test_trie_empty_string():
    trie = TrieSolution()
    assert trie.search("") is False
    assert trie.startsWith("") is True
