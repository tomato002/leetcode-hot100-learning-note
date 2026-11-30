"""普通数组专题测试。"""

from solutions.array.p041_first_missing_positive import Solution as FirstMissingPositive
from solutions.array.p053_maximum_subarray import Solution as MaxSubArray
from solutions.array.p056_merge_intervals import Solution as MergeIntervals
from solutions.array.p189_rotate_array import Solution as RotateArray
from solutions.array.p238_product_of_array_except_self import Solution as ProductExceptSelf


# 53. 最大子数组和
def test_max_sub_array_example():
    assert MaxSubArray().maxSubArray([-2, 1, -3, 4, -1, 2, 1, -5, 4]) == 6


def test_max_sub_array_all_negative():
    assert MaxSubArray().maxSubArray([-3, -1, -2]) == -1


def test_max_sub_array_single_element():
    assert MaxSubArray().maxSubArray([5]) == 5


# 56. 合并区间
def test_merge_intervals_example():
    assert MergeIntervals().merge([[1, 3], [2, 6], [8, 10], [15, 18]]) == [
        [1, 6],
        [8, 10],
        [15, 18],
    ]


def test_merge_intervals_touching_endpoints():
    assert MergeIntervals().merge([[1, 4], [4, 5]]) == [[1, 5]]


def test_merge_intervals_single_interval():
    assert MergeIntervals().merge([[1, 4]]) == [[1, 4]]


def test_merge_intervals_unsorted_and_nested():
    # 输入无序，且小区间被大区间完全包含
    assert MergeIntervals().merge([[8, 10], [1, 10], [2, 3], [15, 18]]) == [
        [1, 10],
        [15, 18],
    ]


# 189. 轮转数组（原地修改）
def test_rotate_array_example():
    nums = [1, 2, 3, 4, 5, 6, 7]
    RotateArray().rotate(nums, 3)
    assert nums == [5, 6, 7, 1, 2, 3, 4]


def test_rotate_array_example_2():
    nums = [-1, -100, 3, 99]
    RotateArray().rotate(nums, 2)
    assert nums == [3, 99, -1, -100]


def test_rotate_array_k_greater_than_length():
    nums = [1, 2]
    RotateArray().rotate(nums, 3)
    assert nums == [2, 1]


def test_rotate_array_k_zero():
    nums = [1, 2, 3]
    RotateArray().rotate(nums, 0)
    assert nums == [1, 2, 3]


# 238. 除了自身以外数组的乘积
def test_product_except_self_example():
    assert ProductExceptSelf().productExceptSelf([1, 2, 3, 4]) == [24, 12, 8, 6]


def test_product_except_self_with_zero():
    assert ProductExceptSelf().productExceptSelf([-1, 1, 0, -3, 3]) == [0, 0, 9, 0, 0]


def test_product_except_self_two_elements():
    assert ProductExceptSelf().productExceptSelf([2, 3]) == [3, 2]


# 41. 缺失的第一个正数（原地哈希）
def test_first_missing_positive_example():
    nums = [1, 2, 0]
    assert FirstMissingPositive().firstMissingPositive(nums) == 3
    # 有效正数都应落在 x-1 的位置上
    for i, x in enumerate(nums):
        if 1 <= x <= len(nums):
            assert x == i + 1


def test_first_missing_positive_example_2():
    nums = [3, 4, -1, 1]
    assert FirstMissingPositive().firstMissingPositive(nums) == 2
    for i, x in enumerate(nums):
        if 1 <= x <= len(nums):
            assert x == i + 1


def test_first_missing_positive_all_out_of_range():
    nums = [7, 8, 9, 11, 12]
    assert FirstMissingPositive().firstMissingPositive(nums) == 1


def test_first_missing_positive_single_element():
    assert FirstMissingPositive().firstMissingPositive([1]) == 2


def test_first_missing_positive_duplicates():
    # 重复值不应导致死循环
    nums = [1, 1]
    assert FirstMissingPositive().firstMissingPositive(nums) == 2
