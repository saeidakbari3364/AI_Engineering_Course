from functions import add, divide
import pytest


def test_add_positive_numbers():
    # a,b=2,3
    assert add(2, 3) == 5


def test_add_negative_numbers():
    assert add(-2, -3) == -5

# Parametrized testing


@pytest.mark.parametrize(
    "a,b,result",
    [(2, 3, 5),
     (-2, -2, -4),
     (100, -30, 70),
     (0, 0, 0)
     ]

)
def test_add_cases(a: int, b: int, result: int):
    assert add(a, b) == result


def test_divide_by_zero_rejection():
    with pytest.raises(ZeroDivisionError, match="second argument cannot be zero"):
        divide(8, 0)
