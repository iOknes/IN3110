from _pytest.fixtures import resolve_fixture_function
import pytest
from array import Array

@pytest.mark.parametrize(
    "array, string", [[Array((4,), 5, 9, 13, 9), "[5, 9, 13, 9]"], [Array((5,), 8, 10, 7, 6, 11), "[8, 10, 6, 11]"]]
)
def test_array__str__(array, string):
    pass

@pytest.mark.parametrize(
    "x, y, result", [[Array((4,), 1, 3, 5, 7), Array((4,), 4, 6, 8, 2), Array((4,), 5, 9, 13, 9)], [Array((5,), 4, 6, 3, 2, 7), 4.0, Array((5,), 8, 10, 7, 6, 11)]]
)
def test_array_add(x, y, result):
    assert x + y == result

@pytest.mark.parametrize(
    "x, y, result", [[Array((4,), 4, 6, 7, 2), Array((4,), 1, 3, 5, 7), Array((4,), 3, 3, 2, -5)], [Array((5,), 7, 6, 3, 2, 7), 4, Array((5,), 3, 2, -1, -2, 3)], [6, Array((4,), 5, 9, 8, 1), Array((4,), 1, -3, -2, 5)]]
)
def test_array_sub(x, y, result):
    assert x - y == result

@pytest.mark.parametrize(
    "x, y, result", [[Array((4,), 1, 3, 5, 7), Array((4,), 4, 6, 8, 2), Array((4,), 4, 18, 40, 14)], [Array((5,), 4, 6, 3, 2, 7), 4, Array((5,), 16, 24, 12, 8, 28)]]
)
def test_array_mul(x, y, result):
    assert x * y == result

@pytest.mark.parametrize(
    "x, y, eq", [[Array((4,), 1, 3, 5, 7), Array((4,), 4, 6, 8, 2), False], [Array((5,), 8, 6, 7, 2, 11), Array((5,), 8, 6, 7, 2, 11), True]]
)
def test_array_eq(x, y, eq):
    assert (x == y) == eq

@pytest.mark.parametrize(
    "x, y, bool_array", [[Array((4,), 4, 6, 7, 2), Array((4,), 4, 18, 40, 14), Array((4,), True, False, False, False)]]
    
)
def test_array_elementwise_eq(x, y, bool_array):
    assert x.is_equal(y) == bool_array

@pytest.mark.parametrize(
    "array, min", [[Array((4,), 4, 6, 7, 2), 2], [Array((4,), 4, 18, 40, 14), 4], [Array((4,), 1, -3, -2, 5), -3]]
)
def test_array_min(array, min):
    assert array.min_element() == min

@pytest.mark.parametrize(
    "x, y, result", [[Array((3,2), 4, 6, 7, 2, 5, 1), Array((3,2), 4, 1, 9, 3, 5, 7), Array((3,2), 8, 7, 16, 5, 10, 8)]]
)
def test_array_add_2D(x, y, result):
    assert x + y == result

@pytest.mark.parametrize(
    "x, y, result", [[Array((3,2), 4, 6, 7, 2, 5, 1), Array((3,2), 4, 1, 9, 3, 5, 7), Array((3,2), 0, 5, -2, -1, 0, -6)]]
)
def test_array_sub_2D(x, y, result):
    assert x - y == result

@pytest.mark.parametrize(
    "x, y, result", [[Array((3,2), 4, 6, 7, 2, 5, 1), Array((3,2), 4, 1, 9, 3, 5, 7), False], [Array((3,2), 4, 6, 7, 2, 5, 1), Array((3,2), 4, 6, 7, 2, 5, 1), True], [Array((3,2), 4, 6, 7, 2, 5, 1), Array((2,3), 4, 6, 7, 2, 5, 1), False]]
)
def test_array_eq_2D(x, y, result):
    assert (x == y) == result

@pytest.mark.parametrize(
    "x, y, result", [[Array((2,2), 4, 6, 7, 2), Array((2,2), 4, 18, 7, 14), Array((2,2), True, False, True, False)]]
)
def test_array_is_equal_2D(x, y, result):
    assert x.is_equal(y) == result
