import pytest
from calculator import Calculator


@pytest.fixture
def calc():
    return Calculator()


# ---------- add ----------
@pytest.mark.parametrize("a, b, expected", [
    (2, 3, 5),
    (-2, -3, -5),
    (-2, 3, 1),
    (0, 0, 0),
    (1.5, 2.5, 4.0),
    (10**12, 1, 10**12 + 1),
])
def test_add(calc, a, b, expected):
    assert calc.add(a, b) == expected


# ---------- subtract ----------
@pytest.mark.parametrize("a, b, expected", [
    (5, 3, 2),
    (3, 5, -2),
    (0, 0, 0),
    (-1, -1, 0),
    (2.5, 0.5, 2.0),
])
def test_subtract(calc, a, b, expected):
    assert calc.subtract(a, b) == expected


# ---------- multiply ----------
@pytest.mark.parametrize("a, b, expected", [
    (3, 4, 12),
    (-3, 4, -12),
    (-3, -4, 12),
    (0, 100, 0),
    (1.5, 2, 3.0),
])
def test_multiply(calc, a, b, expected):
    assert calc.multiply(a, b) == expected


# ---------- divide ----------
@pytest.mark.parametrize("a, b, expected", [
    (10, 2, 5),
    (-10, 2, -5),
    (7, 2, 3.5),
    (0, 5, 0),
])
def test_divide(calc, a, b, expected):
    assert calc.divide(a, b) == expected


def test_divide_by_zero_raises(calc):
    with pytest.raises(ZeroDivisionError):
        calc.divide(10, 0)


def test_divide_by_zero_message(calc):
    with pytest.raises(ZeroDivisionError, match="Деление на ноль"):
        calc.divide(1, 0)


# ---------- is_prime_number ----------
@pytest.mark.parametrize("n", [2, 3, 5, 7, 11, 13, 97, 7919])
def test_is_prime_true(calc, n):
    assert calc.is_prime_number(n) is True


@pytest.mark.parametrize("n", [-7, -1, 0, 1, 4, 6, 9, 15, 100, 7917])
def test_is_prime_false(calc, n):
    assert calc.is_prime_number(n) is False


@pytest.mark.parametrize("bad", ["7", 3.5, None, True])
def test_is_prime_invalid_type(calc, bad):
    with pytest.raises(TypeError):
        calc.is_prime_number(bad)
