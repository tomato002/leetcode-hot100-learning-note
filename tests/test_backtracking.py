"""回溯专题测试：46 / 78 / 17 / 39 / 22 / 79 / 131 / 51。"""

from solutions.backtracking.p046_permutations import Solution as PermuteSolution
from solutions.backtracking.p078_subsets import Solution as SubsetsSolution
from solutions.backtracking.p017_letter_combinations_of_a_phone_number import (
    Solution as LetterCombinationsSolution,
)
from solutions.backtracking.p039_combination_sum import Solution as CombinationSumSolution
from solutions.backtracking.p022_generate_parentheses import Solution as ParenthesesSolution
from solutions.backtracking.p079_word_search import Solution as WordSearchSolution
from solutions.backtracking.p131_palindrome_partitioning import Solution as PartitionSolution
from solutions.backtracking.p051_n_queens import Solution as NQueensSolution


# ---------- 46. 全排列 ----------


def test_permute_three_elements():
    result = PermuteSolution().permute([1, 2, 3])
    expected = {
        (1, 2, 3),
        (1, 3, 2),
        (2, 1, 3),
        (2, 3, 1),
        (3, 1, 2),
        (3, 2, 1),
    }
    assert {tuple(p) for p in result} == expected
    assert len(result) == 6


def test_permute_single_element():
    assert PermuteSolution().permute([1]) == [[1]]


def test_permute_empty():
    assert PermuteSolution().permute([]) == [[]]


# ---------- 78. 子集 ----------


def test_subsets_three_elements():
    result = SubsetsSolution().subsets([1, 2, 3])
    expected = {
        (),
        (1,),
        (2,),
        (3,),
        (1, 2),
        (1, 3),
        (2, 3),
        (1, 2, 3),
    }
    assert {tuple(sorted(subset)) for subset in result} == expected
    assert len(result) == 8


def test_subsets_single_element():
    result = SubsetsSolution().subsets([0])
    assert {tuple(subset) for subset in result} == {(), (0,)}


# ---------- 17. 电话号码的字母组合 ----------


def test_letter_combinations_two_digits():
    result = LetterCombinationsSolution().letterCombinations("23")
    expected = sorted(
        ["ad", "ae", "af", "bd", "be", "bf", "cd", "ce", "cf"]
    )
    assert sorted(result) == expected


def test_letter_combinations_single_digit_with_four_letters():
    assert sorted(LetterCombinationsSolution().letterCombinations("7")) == [
        "p",
        "q",
        "r",
        "s",
    ]


def test_letter_combinations_empty():
    assert LetterCombinationsSolution().letterCombinations("") == []


# ---------- 39. 组合总和 ----------


def test_combination_sum_basic():
    result = CombinationSumSolution().combinationSum([2, 3, 6, 7], 7)
    expected = {(2, 2, 3), (7,)}
    assert {tuple(sorted(combo)) for combo in result} == expected


def test_combination_sum_reuse_single_candidate():
    result = CombinationSumSolution().combinationSum([1], 3)
    assert {tuple(sorted(combo)) for combo in result} == {(1, 1, 1)}


def test_combination_sum_no_solution():
    assert CombinationSumSolution().combinationSum([2], 1) == []


# ---------- 22. 括号生成 ----------


def test_generate_parentheses_three():
    result = ParenthesesSolution().generateParenthesis(3)
    expected = sorted(
        ["((()))", "(()())", "(())()", "()(())", "()()()"]
    )
    assert sorted(result) == expected


def test_generate_parentheses_one():
    assert ParenthesesSolution().generateParenthesis(1) == ["()"]


# ---------- 79. 单词搜索 ----------


def test_word_search_requires_backtracking():
    # "ABCB" 第一步向下走会撞墙，必须回溯换路才能判断为 False
    board = [
        ["A", "B", "C", "E"],
        ["S", "F", "C", "S"],
        ["A", "D", "E", "E"],
    ]
    assert WordSearchSolution().exist(board, "ABCB") is False


def test_word_search_found_around_corner():
    board = [
        ["A", "B", "C", "E"],
        ["S", "F", "C", "S"],
        ["A", "D", "E", "E"],
    ]
    assert WordSearchSolution().exist(board, "ABCCED") is True
    assert WordSearchSolution().exist(board, "SEE") is True


def test_word_search_single_cell():
    assert WordSearchSolution().exist([["A"]], "A") is True
    assert WordSearchSolution().exist([["A"]], "B") is False


# ---------- 131. 分割回文串 ----------


def test_partition_aab():
    result = PartitionSolution().partition("aab")
    expected = {("a", "a", "b"), ("aa", "b")}
    assert {tuple(parts) for parts in result} == expected


def test_partition_single_char():
    assert {tuple(parts) for parts in PartitionSolution().partition("a")} == {("a",)}


def test_partition_palindrome_whole_string():
    result = PartitionSolution().partition("aba")
    expected = {("a", "b", "a"), ("aba",)}
    assert {tuple(parts) for parts in result} == expected


# ---------- 51. N 皇后 ----------


def test_n_queens_four():
    result = NQueensSolution().solveNQueens(4)
    expected = [
        [".Q..", "...Q", "Q...", "..Q."],
        ["..Q.", "Q...", "...Q", ".Q.."],
    ]
    assert sorted(result) == sorted(expected)


def test_n_queens_one():
    assert NQueensSolution().solveNQueens(1) == [["Q"]]


def test_n_queens_no_solution():
    assert NQueensSolution().solveNQueens(2) == []
    assert NQueensSolution().solveNQueens(3) == []
