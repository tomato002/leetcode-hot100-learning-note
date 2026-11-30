"""测试文件的写法示例。"""

from solutions.hash.p001_two_sum import Solution


def test_two_sum_example():
    assert Solution().twoSum([2, 7, 11, 15], 9) == [0, 1]


def test_two_sum_same_value_twice():
    # 3 + 3 = 6，必须返回两个不同的下标
    assert Solution().twoSum([3, 3], 6) == [0, 1]
