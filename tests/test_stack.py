"""栈专题测试：20 / 155 / 394 / 739 / 84。"""

from solutions.stack.p020_valid_parentheses import Solution as ValidParentheses
from solutions.stack.p084_largest_rectangle_in_histogram import (
    Solution as LargestRectangleArea,
)
from solutions.stack.p155_min_stack import MinStack
from solutions.stack.p394_decode_string import Solution as DecodeString
from solutions.stack.p739_daily_temperatures import Solution as DailyTemperatures


# ---------- 20. 有效的括号 ----------
def test_valid_parentheses_simple_pairs():
    assert ValidParentheses().isValid("()") is True
    assert ValidParentheses().isValid("()[]{}") is True


def test_valid_parentheses_nested():
    assert ValidParentheses().isValid("{[]}") is True
    assert ValidParentheses().isValid("([{}])") is True


def test_valid_parentheses_mismatched():
    assert ValidParentheses().isValid("(]") is False
    assert ValidParentheses().isValid("([)]") is False


def test_valid_parentheses_unclosed():
    assert ValidParentheses().isValid("(") is False
    assert ValidParentheses().isValid("((") is False


def test_valid_parentheses_extra_closing():
    assert ValidParentheses().isValid("]") is False
    assert ValidParentheses().isValid("())") is False


def test_valid_parentheses_empty_string():
    assert ValidParentheses().isValid("") is True


# ---------- 155. 最小栈 ----------
def test_min_stack_example_sequence():
    stack = MinStack()
    stack.push(-2)
    stack.push(0)
    stack.push(-3)
    assert stack.getMin() == -3
    stack.pop()
    assert stack.top() == 0
    assert stack.getMin() == -2


def test_min_stack_get_min_after_pop():
    stack = MinStack()
    stack.push(2)
    stack.push(1)
    assert stack.getMin() == 1
    stack.pop()
    assert stack.getMin() == 2
    assert stack.top() == 2


def test_min_stack_duplicates():
    stack = MinStack()
    stack.push(1)
    stack.push(1)
    stack.push(3)
    assert stack.getMin() == 1
    stack.pop()
    stack.pop()
    assert stack.getMin() == 1
    assert stack.top() == 1


def test_min_stack_single_element():
    stack = MinStack()
    stack.push(5)
    assert stack.top() == 5
    assert stack.getMin() == 5


# ---------- 394. 字符串解码 ----------
def test_decode_string_flat():
    assert DecodeString().decodeString("3[a]2[bc]") == "aaabcbc"


def test_decode_string_nested():
    assert DecodeString().decodeString("3[a2[c]]") == "accaccacc"


def test_decode_string_multiple_groups_with_suffix():
    assert DecodeString().decodeString("2[abc]3[cd]ef") == "abcabccdcdcdef"


def test_decode_string_no_brackets():
    assert DecodeString().decodeString("abc") == "abc"


def test_decode_string_multi_digit_count():
    assert DecodeString().decodeString("10[a]") == "a" * 10


def test_decode_string_empty():
    assert DecodeString().decodeString("") == ""


# ---------- 739. 每日温度 ----------
def test_daily_temperatures_example():
    assert DailyTemperatures().dailyTemperatures(
        [73, 74, 75, 71, 69, 72, 76, 73]
    ) == [1, 1, 4, 2, 1, 1, 0, 0]


def test_daily_temperatures_increasing():
    assert DailyTemperatures().dailyTemperatures([30, 40, 50, 60]) == [1, 1, 1, 0]


def test_daily_temperatures_decreasing():
    assert DailyTemperatures().dailyTemperatures([90, 80, 70]) == [0, 0, 0]


def test_daily_temperatures_single():
    assert DailyTemperatures().dailyTemperatures([90]) == [0]


def test_daily_temperatures_all_equal():
    assert DailyTemperatures().dailyTemperatures([30, 30, 30]) == [0, 0, 0]


# ---------- 84. 柱状图中最大的矩形 ----------
def test_largest_rectangle_example():
    assert LargestRectangleArea().largestRectangleArea([2, 1, 5, 6, 2, 3]) == 10


def test_largest_rectangle_two_bars():
    assert LargestRectangleArea().largestRectangleArea([2, 4]) == 4


def test_largest_rectangle_single_bar():
    assert LargestRectangleArea().largestRectangleArea([1]) == 1
    assert LargestRectangleArea().largestRectangleArea([0]) == 0


def test_largest_rectangle_flat():
    assert LargestRectangleArea().largestRectangleArea([5, 5, 5]) == 15


def test_largest_rectangle_increasing():
    assert LargestRectangleArea().largestRectangleArea([1, 2, 3, 4, 5]) == 9


def test_largest_rectangle_empty():
    assert LargestRectangleArea().largestRectangleArea([]) == 0
