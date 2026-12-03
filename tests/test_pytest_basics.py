import pytest


# First test and assertion
def test_addition():
    result = 2 + 3
    assert result == 5


# More assertions
def test_comparisons():
    assert 10 > 5
    assert "pytest" == "pytest"
    assert 5 != 3


# Testing exceptions
def test_division_by_zero():
    with pytest.raises(ZeroDivisionError):
        10 / 0


# Parameterized testing
@pytest.mark.parametrize(
    "number, expected",
    [
        (2, True),
        (3, False),
        (4, True),
        (5, False),
        (9, False),
    ]
)
def test_is_even(number, expected):
    assert (number % 2 == 0) == expected