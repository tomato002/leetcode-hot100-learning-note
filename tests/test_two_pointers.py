"""双指针专题：283 移动零、11 盛最多水的容器、15 三数之和、42 接雨水。"""

from solutions.two_pointers.p011_container_with_most_water import (
    Solution as ContainerWithMostWater,
)
from solutions.two_pointers.p015_3sum import Solution as ThreeSum
from solutions.two_pointers.p042_trapping_rain_water import Solution as TrappingRainWater
from solutions.two_pointers.p283_move_zeroes import Solution as MoveZeroes


def _normalize_triplets(triplets: list[list[int]]) -> list[tuple[int, ...]]:
    return sorted(tuple(sorted(triplet)) for triplet in triplets)


# ---------- 283. 移动零 ----------


def test_move_zeroes_example():
    nums = [0, 1, 0, 3, 12]
    MoveZeroes().moveZeroes(nums)
    assert nums == [1, 3, 12, 0, 0]


def test_move_zeroes_no_zero_and_single_zero():
    nums = [1, 2, 3]
    MoveZeroes().moveZeroes(nums)
    assert nums == [1, 2, 3]

    nums = [0]
    MoveZeroes().moveZeroes(nums)
    assert nums == [0]


def test_move_zeroes_empty():
    nums: list[int] = []
    MoveZeroes().moveZeroes(nums)
    assert nums == []


# ---------- 11. 盛最多水的容器 ----------


def test_container_example():
    assert ContainerWithMostWater().maxArea([1, 8, 6, 2, 5, 4, 8, 3, 7]) == 49


def test_container_two_lines():
    assert ContainerWithMostWater().maxArea([1, 1]) == 1
    assert ContainerWithMostWater().maxArea([0, 0]) == 0


def test_container_increasing():
    assert ContainerWithMostWater().maxArea([1, 2, 3, 4, 5]) == 6


# ---------- 15. 三数之和 ----------


def test_three_sum_example():
    result = ThreeSum().threeSum([-1, 0, 1, 2, -1, -4])
    assert _normalize_triplets(result) == _normalize_triplets(
        [[-1, -1, 2], [-1, 0, 1]]
    )


def test_three_sum_all_zero():
    assert _normalize_triplets(ThreeSum().threeSum([0, 0, 0])) == [(0, 0, 0)]


def test_three_sum_no_solution_and_empty():
    assert ThreeSum().threeSum([]) == []
    assert ThreeSum().threeSum([0, 1, 1]) == []


# ---------- 42. 接雨水 ----------


def test_trap_example():
    assert TrappingRainWater().trap([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]) == 6


def test_trap_second_example():
    assert TrappingRainWater().trap([4, 2, 0, 3, 2, 5]) == 9


def test_trap_no_water():
    assert TrappingRainWater().trap([]) == 0
    assert TrappingRainWater().trap([1, 2]) == 0
    assert TrappingRainWater().trap([5, 4, 3, 2, 1]) == 0
