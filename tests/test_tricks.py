"""技巧专题测试：136 / 169 / 75 / 31 / 287。"""

from solutions.tricks.p031_next_permutation import Solution as NextPermutation
from solutions.tricks.p075_sort_colors import Solution as SortColors
from solutions.tricks.p136_single_number import Solution as SingleNumber
from solutions.tricks.p169_majority_element import Solution as MajorityElement
from solutions.tricks.p287_find_the_duplicate_number import Solution as FindDuplicate


def test_single_number_basic():
    assert SingleNumber().singleNumber([2, 2, 1]) == 1


def test_single_number_mixed_pairs():
    assert SingleNumber().singleNumber([4, 1, 2, 1, 2]) == 4


def test_single_number_only_one_element():
    assert SingleNumber().singleNumber([1]) == 1


def test_majority_element_example():
    assert MajorityElement().majorityElement([3, 2, 3]) == 3


def test_majority_element_longer():
    assert MajorityElement().majorityElement([2, 2, 1, 1, 1, 2, 2]) == 2


def test_majority_element_single_element():
    assert MajorityElement().majorityElement([1]) == 1


def test_sort_colors_example():
    nums = [2, 0, 2, 1, 1, 0]
    SortColors().sortColors(nums)
    assert nums == [0, 0, 1, 1, 2, 2]


def test_sort_colors_all_zeros():
    nums = [0, 0, 0]
    SortColors().sortColors(nums)
    assert nums == [0, 0, 0]


def test_sort_colors_single_element():
    nums = [2]
    SortColors().sortColors(nums)
    assert nums == [2]


def test_sort_colors_mixed():
    nums = [1, 1, 2, 0, 0]
    SortColors().sortColors(nums)
    assert nums == [0, 0, 1, 1, 2]


def test_next_permutation_ascending():
    nums = [1, 2, 3]
    NextPermutation().nextPermutation(nums)
    assert nums == [1, 3, 2]


def test_next_permutation_descending_wraps_to_smallest():
    nums = [3, 2, 1]
    NextPermutation().nextPermutation(nums)
    assert nums == [1, 2, 3]


def test_next_permutation_with_duplicates():
    nums = [1, 1, 5]
    NextPermutation().nextPermutation(nums)
    assert nums == [1, 5, 1]


def test_next_permutation_single_element():
    nums = [1]
    NextPermutation().nextPermutation(nums)
    assert nums == [1]


def test_next_permutation_non_tail_ascent():
    nums = [1, 3, 2]
    NextPermutation().nextPermutation(nums)
    assert nums == [2, 1, 3]


def test_find_duplicate_example():
    assert FindDuplicate().findDuplicate([1, 3, 4, 2, 2]) == 2


def test_find_duplicate_at_beginning():
    assert FindDuplicate().findDuplicate([3, 1, 3, 4, 2]) == 3


def test_find_duplicate_at_end():
    assert FindDuplicate().findDuplicate([1, 2, 3, 3]) == 3


def test_find_duplicate_multiple_occurrences():
    assert FindDuplicate().findDuplicate([1, 4, 4, 2, 4]) == 4


def test_find_duplicate_larger_case():
    nums = [2, 5, 9, 6, 9, 3, 8, 9, 7, 1]
    assert FindDuplicate().findDuplicate(nums) == 9
