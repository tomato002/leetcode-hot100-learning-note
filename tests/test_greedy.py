"""贪心算法专题测试：121 / 55 / 45 / 763。"""

from solutions.greedy.p045_jump_game_ii import Solution as JumpSolution
from solutions.greedy.p055_jump_game import Solution as CanJumpSolution
from solutions.greedy.p121_best_time_to_buy_and_sell_stock import Solution as StockSolution
from solutions.greedy.p763_partition_labels import Solution as PartitionLabelsSolution


# 121. 买卖股票的最佳时机
def test_max_profit_example():
    assert StockSolution().maxProfit([7, 1, 5, 3, 6, 4]) == 5


def test_max_profit_all_decreasing():
    # 一直下跌，不交易，利润为 0
    assert StockSolution().maxProfit([7, 6, 4, 3, 1]) == 0


def test_max_profit_single_day():
    assert StockSolution().maxProfit([1]) == 0


# 55. 跳跃游戏
def test_can_jump_example_true():
    assert CanJumpSolution().canJump([2, 3, 1, 1, 4]) is True


def test_can_jump_example_false():
    assert CanJumpSolution().canJump([3, 2, 1, 0, 4]) is False


def test_can_jump_single_element():
    assert CanJumpSolution().canJump([0]) is True


def test_can_jump_zero_at_start_with_more():
    assert CanJumpSolution().canJump([0, 1]) is False


# 45. 跳跃游戏 II
def test_jump_example():
    assert JumpSolution().jump([2, 3, 1, 1, 4]) == 2


def test_jump_single_element():
    assert JumpSolution().jump([0]) == 0


def test_jump_all_ones():
    assert JumpSolution().jump([1, 1, 1, 1]) == 3


# 763. 划分字母区间
def test_partition_labels_example():
    assert PartitionLabelsSolution().partitionLabels("ababcbacadefegdehijhklij") == [
        9,
        7,
        8,
    ]


def test_partition_labels_all_same_char():
    assert PartitionLabelsSolution().partitionLabels("aaaa") == [4]


def test_partition_labels_single_char():
    assert PartitionLabelsSolution().partitionLabels("a") == [1]
