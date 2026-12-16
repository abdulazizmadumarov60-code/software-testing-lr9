
import pytest
from calculator import Calculator


@pytest.fixture
def calc():
    return Calculator()


@pytest.mark.parametrize("a, b, expected", [
    (10, 5, 15),
    (-5, 3, -2),
    (0, 0, 0),
    (2.5, 1.5, 4)
])
def test_add(calc, a, b, expected):
    assert calc.add(a, b) == expected


@pytest.mark.parametrize("a, b, expected", [
    (10, 5, 5),
    (5, 10, -5),
    (0, 0, 0),
    (-5, -3, -2)
])
def test_subtract(calc, a, b, expected):
    assert calc.subtract(a, b) == expected


@pytest.mark.parametrize("a, b, expected", [
    (6, 4, 24),
    (-3, 5, -15),
    (7, 0, 0),
    (2.5, 2, 5)
])
def test_multiply(calc, a, b, expected):
    assert calc.multiply(a, b) == expected


@pytest.mark.parametrize("a, b, expected", [
    (20, 4, 5),
    (-10, 2, -5),
    (0, 5, 0),
    (7, 2, 3.5)
])
def test_divide(calc, a, b, expected):
    assert calc.divide(a, b) == expected


def test_divide_by_zero(calc):
    with pytest.raises(
        ZeroDivisionError,
        match="Деление на ноль невозможно"
    ):
        calc.divide(10, 0)


@pytest.mark.parametrize("n, expected", [
    (2, True),
    (7, True),
    (17, True),
    (4, False),
    (9, False),
    (1, False),
    (0, False),
    (-5, False)
])
def test_is_prime_number(calc, n, expected):
    assert calc.is_prime_number(n) == expected
