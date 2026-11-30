"""堆专题测试：215 / 347 / 295。"""

from solutions.heap.p215_kth_largest_element_in_an_array import (
    Solution as KthLargest,
)
from solutions.heap.p295_find_median_from_data_stream import MedianFinder
from solutions.heap.p347_top_k_frequent_elements import Solution as TopKFrequent


# ---------- 215. 数组中的第K个最大元素 ----------
def test_kth_largest_example():
    assert KthLargest().findKthLargest([3, 2, 1, 5, 6, 4], 2) == 5


def test_kth_largest_with_duplicates():
    assert KthLargest().findKthLargest([3, 2, 3, 1, 2, 4, 5, 5, 6], 4) == 4


def test_kth_largest_all_duplicates():
    assert KthLargest().findKthLargest([2, 2, 2, 2], 3) == 2


def test_kth_largest_single_element():
    assert KthLargest().findKthLargest([1], 1) == 1


def test_kth_largest_k_equals_length():
    assert KthLargest().findKthLargest([1, 2], 2) == 1


def test_kth_largest_k_equals_one():
    assert KthLargest().findKthLargest([1, 2], 1) == 2


def test_kth_largest_negative_values():
    assert KthLargest().findKthLargest([-1, -2, -3], 2) == -2


# ---------- 347. 前 K 个高频元素 ----------
def test_top_k_frequent_example():
    assert set(TopKFrequent().topKFrequent([1, 1, 1, 2, 2, 3], 2)) == {1, 2}


def test_top_k_frequent_single_element():
    assert set(TopKFrequent().topKFrequent([1], 1)) == {1}


def test_top_k_frequent_all_elements():
    assert set(TopKFrequent().topKFrequent([1, 2], 2)) == {1, 2}


def test_top_k_frequent_k_one():
    assert set(TopKFrequent().topKFrequent([4, 4, 4, 5, 5, 6], 1)) == {4}


def test_top_k_frequent_negative_values():
    assert set(TopKFrequent().topKFrequent([-1, -1, 2, 2, 3], 2)) == {-1, 2}


# ---------- 295. 数据流的中位数 ----------
def test_median_finder_alternating_parity():
    finder = MedianFinder()
    finder.addNum(1)
    assert finder.findMedian() == 1.0
    finder.addNum(2)
    assert finder.findMedian() == 1.5
    finder.addNum(3)
    assert finder.findMedian() == 2.0
    finder.addNum(4)
    assert finder.findMedian() == 2.5
    finder.addNum(5)
    assert finder.findMedian() == 3.0


def test_median_finder_out_of_order():
    finder = MedianFinder()
    for num in (6, 10, 2, 6):
        finder.addNum(num)
    assert finder.findMedian() == 6.0
    finder.addNum(0)
    assert finder.findMedian() == 6.0
    finder.addNum(5)
    assert finder.findMedian() == 5.5


def test_median_finder_duplicates():
    finder = MedianFinder()
    for num in (2, 2, 2):
        finder.addNum(num)
    assert finder.findMedian() == 2.0


def test_median_finder_negative_values():
    finder = MedianFinder()
    finder.addNum(-1)
    finder.addNum(-2)
    assert finder.findMedian() == -1.5
    finder.addNum(-3)
    assert finder.findMedian() == -2.0
