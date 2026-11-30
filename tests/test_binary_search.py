"""二分查找专题测试：35 / 74 / 34 / 33 / 153 / 4。"""

from solutions.binary_search.p004_median_of_two_sorted_arrays import (
    Solution as MedianOfTwoSortedArrays,
)
from solutions.binary_search.p033_search_in_rotated_sorted_array import (
    Solution as SearchInRotatedSortedArray,
)
from solutions.binary_search.p034_find_first_and_last_position_of_element_in_sorted_array import (
    Solution as SearchRange,
)
from solutions.binary_search.p035_search_insert_position import (
    Solution as SearchInsert,
)
from solutions.binary_search.p074_search_a_2d_matrix import Solution as SearchMatrix
from solutions.binary_search.p153_find_minimum_in_rotated_sorted_array import (
    Solution as FindMin,
)


# ---------- 35. 搜索插入位置 ----------
def test_search_insert_target_found():
    assert SearchInsert().searchInsert([1, 3, 5, 6], 5) == 2


def test_search_insert_not_found_middle():
    assert SearchInsert().searchInsert([1, 3, 5, 6], 2) == 1


def test_search_insert_target_beyond_end():
    assert SearchInsert().searchInsert([1, 3, 5, 6], 7) == 4


def test_search_insert_target_before_start():
    assert SearchInsert().searchInsert([1, 3, 5, 6], 0) == 0


def test_search_insert_duplicates_returns_lower_bound():
    assert SearchInsert().searchInsert([1, 3, 3, 5], 3) == 1


def test_search_insert_empty_array():
    assert SearchInsert().searchInsert([], 5) == 0


# ---------- 74. 搜索二维矩阵 ----------
MATRIX = [[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]]


def test_search_matrix_present():
    assert SearchMatrix().searchMatrix(MATRIX, 3) is True


def test_search_matrix_absent():
    assert SearchMatrix().searchMatrix(MATRIX, 13) is False


def test_search_matrix_first_and_last():
    assert SearchMatrix().searchMatrix(MATRIX, 1) is True
    assert SearchMatrix().searchMatrix(MATRIX, 60) is True


def test_search_matrix_below_and_above_range():
    assert SearchMatrix().searchMatrix(MATRIX, 0) is False
    assert SearchMatrix().searchMatrix(MATRIX, 61) is False


def test_search_matrix_single_element():
    assert SearchMatrix().searchMatrix([[1]], 1) is True
    assert SearchMatrix().searchMatrix([[1]], 2) is False


def test_search_matrix_empty():
    assert SearchMatrix().searchMatrix([], 1) is False
    assert SearchMatrix().searchMatrix([[]], 1) is False


# ---------- 34. 在排序数组中查找元素的第一个和最后一个位置 ----------
def test_search_range_found():
    assert SearchRange().searchRange([5, 7, 7, 8, 8, 10], 8) == [3, 4]


def test_search_range_single_occurrence():
    assert SearchRange().searchRange([5, 7, 7, 8, 8, 10], 6) == [-1, -1]


def test_search_range_all_same():
    assert SearchRange().searchRange([2, 2, 2, 2], 2) == [0, 3]


def test_search_range_target_at_ends():
    assert SearchRange().searchRange([1, 2, 3], 1) == [0, 0]
    assert SearchRange().searchRange([1, 2, 3], 3) == [2, 2]


def test_search_range_not_found():
    assert SearchRange().searchRange([1, 2, 3], 4) == [-1, -1]


def test_search_range_empty_and_single():
    assert SearchRange().searchRange([], 1) == [-1, -1]
    assert SearchRange().searchRange([1], 1) == [0, 0]
    assert SearchRange().searchRange([1], 2) == [-1, -1]


# ---------- 33. 搜索旋转排序数组 ----------
def test_rotated_search_found_in_right_part():
    assert SearchInRotatedSortedArray().search([4, 5, 6, 7, 0, 1, 2], 0) == 4


def test_rotated_search_found_in_left_part():
    assert SearchInRotatedSortedArray().search([4, 5, 6, 7, 0, 1, 2], 5) == 1


def test_rotated_search_not_found():
    assert SearchInRotatedSortedArray().search([4, 5, 6, 7, 0, 1, 2], 3) == -1


def test_rotated_search_single_element():
    assert SearchInRotatedSortedArray().search([1], 1) == 0
    assert SearchInRotatedSortedArray().search([1], 0) == -1


def test_rotated_search_two_elements():
    assert SearchInRotatedSortedArray().search([1, 3], 3) == 1
    assert SearchInRotatedSortedArray().search([3, 1], 1) == 1


def test_rotated_search_no_rotation():
    assert SearchInRotatedSortedArray().search([1, 2, 3, 4, 5], 4) == 3


# ---------- 153. 寻找旋转排序数组中的最小值 ----------
def test_find_min_rotated():
    assert FindMin().findMin([3, 4, 5, 1, 2]) == 1


def test_find_min_rotated_more():
    assert FindMin().findMin([4, 5, 6, 7, 0, 1, 2]) == 0


def test_find_min_not_rotated():
    assert FindMin().findMin([11, 13, 15, 17]) == 11


def test_find_min_two_elements():
    assert FindMin().findMin([2, 1]) == 1


def test_find_min_single_element():
    assert FindMin().findMin([1]) == 1


# ---------- 4. 寻找两个正序数组的中位数 ----------
def test_median_odd_total():
    assert MedianOfTwoSortedArrays().findMedianSortedArrays([1, 3], [2]) == 2.0


def test_median_even_total():
    assert (
        MedianOfTwoSortedArrays().findMedianSortedArrays([1, 2], [3, 4]) == 2.5
    )


def test_median_first_array_empty():
    assert MedianOfTwoSortedArrays().findMedianSortedArrays([], [1]) == 1.0
    assert MedianOfTwoSortedArrays().findMedianSortedArrays([], [1, 2]) == 1.5


def test_median_second_array_empty():
    assert MedianOfTwoSortedArrays().findMedianSortedArrays([2], []) == 2.0


def test_median_one_contains_all():
    assert MedianOfTwoSortedArrays().findMedianSortedArrays([1, 2], [3]) == 2.0
    assert MedianOfTwoSortedArrays().findMedianSortedArrays([1], [2, 3, 4]) == 2.5


def test_median_negative_values():
    assert (
        MedianOfTwoSortedArrays().findMedianSortedArrays([-5, -3], [-4, -1])
        == -3.5
    )
