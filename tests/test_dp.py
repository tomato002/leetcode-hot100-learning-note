"""动态规划专题测试：70 / 118 / 198 / 279 / 322 / 139 / 300 / 152 / 416 / 32。"""

from solutions.dp.p032_longest_valid_parentheses import Solution as LongestValidSolution
from solutions.dp.p070_climbing_stairs import Solution as ClimbSolution
from solutions.dp.p118_pascals_triangle import Solution as PascalSolution
from solutions.dp.p139_word_break import Solution as WordBreakSolution
from solutions.dp.p152_maximum_product_subarray import Solution as MaxProductSolution
from solutions.dp.p198_house_robber import Solution as RobSolution
from solutions.dp.p279_perfect_squares import Solution as NumSquaresSolution
from solutions.dp.p300_longest_increasing_subsequence import Solution as LISSolution
from solutions.dp.p322_coin_change import Solution as CoinChangeSolution
from solutions.dp.p416_partition_equal_subset_sum import Solution as CanPartitionSolution


# 70. 爬楼梯
def test_climb_stairs_example():
    assert ClimbSolution().climbStairs(2) == 2


def test_climb_stairs_three():
    assert ClimbSolution().climbStairs(3) == 3


def test_climb_stairs_single():
    assert ClimbSolution().climbStairs(1) == 1


def test_climb_stairs_ten():
    assert ClimbSolution().climbStairs(10) == 89


# 118. 杨辉三角
def test_pascals_triangle_exact():
    assert PascalSolution().generate(5) == [
        [1],
        [1, 1],
        [1, 2, 1],
        [1, 3, 3, 1],
        [1, 4, 6, 4, 1],
    ]


def test_pascals_triangle_single_row():
    assert PascalSolution().generate(1) == [[1]]


# 198. 打家劫舍
def test_house_robber_example():
    assert RobSolution().rob([1, 2, 3, 1]) == 4


def test_house_robber_example_two():
    assert RobSolution().rob([2, 7, 9, 3, 1]) == 12


def test_house_robber_single_house():
    assert RobSolution().rob([5]) == 5


def test_house_robber_empty():
    assert RobSolution().rob([]) == 0


# 279. 完全平方数
def test_num_squares_example():
    assert NumSquaresSolution().numSquares(12) == 3


def test_num_squares_example_two():
    assert NumSquaresSolution().numSquares(13) == 2


def test_num_squares_one():
    assert NumSquaresSolution().numSquares(1) == 1


def test_num_squares_perfect_square():
    assert NumSquaresSolution().numSquares(100) == 1


# 322. 零钱兑换
def test_coin_change_example():
    assert CoinChangeSolution().coinChange([1, 2, 5], 11) == 3


def test_coin_change_impossible():
    assert CoinChangeSolution().coinChange([2], 3) == -1


def test_coin_change_zero_amount():
    assert CoinChangeSolution().coinChange([1], 0) == 0


def test_coin_change_single_coin():
    assert CoinChangeSolution().coinChange([1], 2) == 2


# 139. 单词拆分
def test_word_break_example_true():
    assert WordBreakSolution().wordBreak("leetcode", ["leet", "code"]) is True


def test_word_break_example_false():
    assert (
        WordBreakSolution().wordBreak(
            "catsandog", ["cats", "dog", "sand", "and", "cat"]
        )
        is False
    )


def test_word_break_reuse_words():
    assert WordBreakSolution().wordBreak("applepenapple", ["apple", "pen"]) is True


def test_word_break_empty_dict():
    assert WordBreakSolution().wordBreak("a", []) is False


# 300. 最长递增子序列
def test_lis_example():
    assert LISSolution().lengthOfLIS([10, 9, 2, 5, 3, 7, 101, 18]) == 4


def test_lis_single_element():
    assert LISSolution().lengthOfLIS([7]) == 1


def test_lis_all_duplicates():
    # 严格递增，相同元素不能相邻
    assert LISSolution().lengthOfLIS([2, 2, 2]) == 1


def test_lis_duplicates_mixed():
    # 严格递增子序列 1, 3, 4, 5, 7，重复的 3 不计入
    assert LISSolution().lengthOfLIS([1, 3, 3, 4, 5, 3, 7]) == 5


# 152. 乘积最大子数组
def test_max_product_example():
    assert MaxProductSolution().maxProduct([2, 3, -2, 4]) == 6


def test_max_product_negatives_and_zero():
    assert MaxProductSolution().maxProduct([-2, 0, -1]) == 0


def test_max_product_all_negative():
    assert MaxProductSolution().maxProduct([-2, -3, -4]) == 12


def test_max_product_all_zeros():
    assert MaxProductSolution().maxProduct([0, 0, 0]) == 0


# 416. 分割等和子集
def test_can_partition_example_true():
    assert CanPartitionSolution().canPartition([1, 5, 11, 5]) is True


def test_can_partition_example_false():
    assert CanPartitionSolution().canPartition([1, 2, 3, 5]) is False


def test_can_partition_two_equal():
    assert CanPartitionSolution().canPartition([1, 1]) is True


def test_can_partition_odd_sum():
    assert CanPartitionSolution().canPartition([1, 2, 5]) is False


def test_can_partition_single_element():
    assert CanPartitionSolution().canPartition([1]) is False


# 32. 最长有效括号
def test_longest_valid_parentheses_example():
    assert LongestValidSolution().longestValidParentheses("(()") == 2


def test_longest_valid_parentheses_example_two():
    assert LongestValidSolution().longestValidParentheses(")()())") == 4


def test_longest_valid_parentheses_empty():
    assert LongestValidSolution().longestValidParentheses("") == 0


def test_longest_valid_parentheses_single_open():
    assert LongestValidSolution().longestValidParentheses("(") == 0


def test_longest_valid_parentheses_single_close():
    assert LongestValidSolution().longestValidParentheses(")") == 0


def test_longest_valid_parentheses_partial():
    assert LongestValidSolution().longestValidParentheses("()(()") == 2


def test_longest_valid_parentheses_nested():
    assert LongestValidSolution().longestValidParentheses("()(())") == 6
