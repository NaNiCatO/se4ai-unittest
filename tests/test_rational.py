"""Unit tests for rational.py.

Add your tests here: at least one for every public method of Rational.
"""
import pytest

from rational import IllegalRationalError, Rational


def assert_fraction(r, numerator, denominator):
    assert r.numerator == numerator
    assert r.denominator == denominator


# ---------- constructor ----------

def test_default_is_zero():
    assert_fraction(Rational(), 0, 1)


def test_single_argument_is_whole_number():
    assert_fraction(Rational(3), 3, 1)


def test_reduces_to_simplest_form():
    assert_fraction(Rational(2, 4), 1, 2)


def test_negative_denominator_moves_sign_to_numerator():
    assert_fraction(Rational(1, -2), -1, 2)


def test_negative_over_negative_is_positive():
    assert_fraction(Rational(-3, -6), 1, 2)


@pytest.mark.parametrize("numerator, denominator, expected", [
    (-2, 4, (-1, 2)),
    (2, -4, (-1, 2)),
    (-6, 9, (-2, 3)),
])
def test_negative_fraction_is_reduced(numerator, denominator, expected):
    assert_fraction(Rational(numerator, denominator), *expected)


@pytest.mark.parametrize("denominator", [1, 5, -7])
def test_zero_is_stored_as_zero_over_one(denominator):
    assert_fraction(Rational(0, denominator), 0, 1)


def test_zero_denominator_is_rejected():
    with pytest.raises(IllegalRationalError):
        Rational(1, 0)


def test_zero_over_zero_is_rejected():
    with pytest.raises(IllegalRationalError):
        Rational(0, 0)


@pytest.mark.parametrize("numerator, denominator", [
    (1.5, 2),
    (1, 2.0),
    ("1", 2),
    (1, None),
])
def test_non_int_is_rejected(numerator, denominator):
    with pytest.raises(TypeError):
        Rational(numerator, denominator)


# ---------- add ----------

def test_add():
    x = Rational(1, 2)
    y = Rational(1, 4)

    result = x.add(y)

    assert result.numerator == 3
    assert result.denominator == 4


@pytest.mark.parametrize("x, y, expected", [
    ((1, 3), (1, 6), (1, 2)),      # result is reduced
    ((-1, 2), (1, 3), (-1, 6)),    # negative operand
    ((1, 2), (-1, 2), (0, 1)),     # sums to zero
    ((2, 1), (3, 1), (5, 1)),      # whole numbers
    ((3, 4), (0, 1), (3, 4)),      # adding zero
])
def test_add_cases(x, y, expected):
    assert_fraction(Rational(*x).add(Rational(*y)), *expected)


def test_add_leaves_operands_unchanged():
    x, y = Rational(1, 2), Rational(1, 3)
    x.add(y)
    assert_fraction(x, 1, 2)
    assert_fraction(y, 1, 3)


# ---------- subtract ----------

@pytest.mark.parametrize("x, y, expected", [
    ((3, 4), (1, 4), (1, 2)),
    ((1, 4), (3, 4), (-1, 2)),     # order matters
    ((1, 2), (1, 3), (1, 6)),
    ((1, 3), (1, 2), (-1, 6)),     # order matters
    ((-1, 2), (-1, 2), (0, 1)),
    ((1, 2), (-1, 2), (1, 1)),
])
def test_subtract_cases(x, y, expected):
    assert_fraction(Rational(*x).subtract(Rational(*y)), *expected)


def test_subtract_is_not_commutative():
    x, y = Rational(5, 6), Rational(1, 3)
    assert x.subtract(y) != y.subtract(x)


def test_subtract_leaves_operands_unchanged():
    x, y = Rational(3, 4), Rational(1, 4)
    x.subtract(y)
    assert_fraction(x, 3, 4)
    assert_fraction(y, 1, 4)


# ---------- multiply ----------

@pytest.mark.parametrize("x, y, expected", [
    ((2, 3), (3, 5), (2, 5)),      # two ordinary fractions, reduced
    ((1, 2), (1, 3), (1, 6)),
    ((-2, 3), (3, 4), (-1, 2)),
    ((-2, 3), (-3, 4), (1, 2)),
    ((5, 7), (0, 1), (0, 1)),
    ((3, 1), (4, 1), (12, 1)),
])
def test_multiply_cases(x, y, expected):
    assert_fraction(Rational(*x).multiply(Rational(*y)), *expected)


def test_multiply_leaves_operands_unchanged():
    x, y = Rational(2, 3), Rational(3, 5)
    x.multiply(y)
    assert_fraction(x, 2, 3)
    assert_fraction(y, 3, 5)


# ---------- divide ----------

@pytest.mark.parametrize("x, y, expected", [
    ((1, 2), (1, 4), (2, 1)),
    ((2, 3), (4, 5), (5, 6)),
    ((1, 4), (1, 2), (1, 2)),      # order matters
    ((-1, 2), (1, 4), (-2, 1)),
    ((1, 2), (-1, 4), (-2, 1)),    # negative divisor: sign goes to numerator
    ((0, 1), (3, 4), (0, 1)),
])
def test_divide_cases(x, y, expected):
    assert_fraction(Rational(*x).divide(Rational(*y)), *expected)


@pytest.mark.parametrize("zero", [Rational(), Rational(0, 5)])
def test_divide_by_zero_raises(zero):
    with pytest.raises(ZeroDivisionError):
        Rational(1, 2).divide(zero)


def test_divide_leaves_operands_unchanged():
    x, y = Rational(2, 3), Rational(4, 5)
    x.divide(y)
    assert_fraction(x, 2, 3)
    assert_fraction(y, 4, 5)


def test_failed_divide_leaves_operand_unchanged():
    x = Rational(2, 3)
    with pytest.raises(ZeroDivisionError):
        x.divide(Rational(0))
    assert_fraction(x, 2, 3)


# ---------- == ----------

def test_equal_fractions_in_different_forms():
    assert Rational(1, 2) == Rational(2, 4)
    assert Rational(-1, 2) == Rational(1, -2)


def test_same_numerator_different_denominator_not_equal():
    assert not (Rational(1, 2) == Rational(1, 3))
    assert Rational(1, 2) != Rational(1, 3)


def test_same_denominator_different_numerator_not_equal():
    assert not (Rational(1, 3) == Rational(2, 3))


def test_sign_matters_for_equality():
    assert not (Rational(1, 2) == Rational(-1, 2))


@pytest.mark.parametrize("other", [0.5, "1/2", (1, 2), None, 1])
def test_not_equal_to_non_rational(other):
    assert not (Rational(1, 2) == other)


def test_whole_rational_not_equal_to_int():
    assert not (Rational(1) == 1)


# ---------- str ----------

@pytest.mark.parametrize("numerator, denominator, expected", [
    (1, 2, "1/2"),
    (-3, 4, "-3/4"),
    (3, -4, "-3/4"),
    (2, 4, "1/2"),
    (5, 1, "5"),
    (0, 1, "0"),
    (0, 7, "0"),
    (-2, 1, "-2"),
    (6, 3, "2"),
    (6, -3, "-2"),
])
def test_str(numerator, denominator, expected):
    assert str(Rational(numerator, denominator)) == expected
