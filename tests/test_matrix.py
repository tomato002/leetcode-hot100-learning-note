"""矩阵专题测试。"""

from solutions.matrix.p048_rotate_image import Solution as RotateImage
from solutions.matrix.p054_spiral_matrix import Solution as SpiralMatrix
from solutions.matrix.p073_set_matrix_zeroes import Solution as SetMatrixZeroes
from solutions.matrix.p240_search_a_2d_matrix_ii import Solution as SearchMatrixII


# 73. 矩阵置零（原地修改）
def test_set_matrix_zeroes_example():
    matrix = [[1, 1, 1], [1, 0, 1], [1, 1, 1]]
    SetMatrixZeroes().setZeroes(matrix)
    assert matrix == [[1, 0, 1], [0, 0, 0], [1, 0, 1]]


def test_set_matrix_zeroes_example_2():
    matrix = [[0, 1, 2, 0], [3, 4, 5, 2], [1, 3, 1, 5]]
    SetMatrixZeroes().setZeroes(matrix)
    assert matrix == [[0, 0, 0, 0], [0, 4, 5, 0], [0, 3, 1, 0]]


def test_set_matrix_zeroes_single_cell():
    zero = [[0]]
    SetMatrixZeroes().setZeroes(zero)
    assert zero == [[0]]

    one = [[1]]
    SetMatrixZeroes().setZeroes(one)
    assert one == [[1]]


def test_set_matrix_zeroes_no_duplicate_marking():
    # 第一行/列本身非零，但被内部 0 标记后只应影响对应行列
    matrix = [[1, 2, 3], [4, 0, 6], [7, 8, 9]]
    SetMatrixZeroes().setZeroes(matrix)
    assert matrix == [[1, 0, 3], [0, 0, 0], [7, 0, 9]]


# 54. 螺旋矩阵
def test_spiral_matrix_example():
    assert SpiralMatrix().spiralOrder([[1, 2, 3], [4, 5, 6], [7, 8, 9]]) == [
        1,
        2,
        3,
        6,
        9,
        8,
        7,
        4,
        5,
    ]


def test_spiral_matrix_rectangle():
    assert SpiralMatrix().spiralOrder(
        [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]]
    ) == [1, 2, 3, 4, 8, 12, 11, 10, 9, 5, 6, 7]


def test_spiral_matrix_single_row():
    assert SpiralMatrix().spiralOrder([[1, 2, 3]]) == [1, 2, 3]


def test_spiral_matrix_single_column():
    assert SpiralMatrix().spiralOrder([[1], [2], [3]]) == [1, 2, 3]


def test_spiral_matrix_single_cell():
    assert SpiralMatrix().spiralOrder([[1]]) == [1]


# 48. 旋转图像（原地修改）
def test_rotate_image_example():
    matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    RotateImage().rotate(matrix)
    assert matrix == [[7, 4, 1], [8, 5, 2], [9, 6, 3]]


def test_rotate_image_example_2():
    matrix = [
        [5, 1, 9, 11],
        [2, 4, 8, 10],
        [13, 3, 6, 7],
        [15, 14, 12, 16],
    ]
    RotateImage().rotate(matrix)
    assert matrix == [
        [15, 13, 2, 5],
        [14, 3, 4, 1],
        [12, 6, 8, 9],
        [16, 7, 10, 11],
    ]


def test_rotate_image_two_by_two():
    matrix = [[1, 2], [3, 4]]
    RotateImage().rotate(matrix)
    assert matrix == [[3, 1], [4, 2]]


def test_rotate_image_single_cell():
    matrix = [[1]]
    RotateImage().rotate(matrix)
    assert matrix == [[1]]


# 240. 搜索二维矩阵 II
def _search_matrix() -> list[list[int]]:
    return [
        [1, 4, 7, 11, 15],
        [2, 5, 8, 12, 19],
        [3, 6, 9, 16, 22],
        [10, 13, 14, 17, 24],
        [18, 21, 23, 26, 30],
    ]


def test_search_matrix_ii_found():
    assert SearchMatrixII().searchMatrix(_search_matrix(), 5) is True


def test_search_matrix_ii_not_found():
    assert SearchMatrixII().searchMatrix(_search_matrix(), 20) is False


def test_search_matrix_ii_single_cell():
    assert SearchMatrixII().searchMatrix([[1]], 1) is True
    assert SearchMatrixII().searchMatrix([[1]], 2) is False
