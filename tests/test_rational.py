"""Unit tests for rational.py.

Add your tests here: at least one for every public method of Rational.
"""
import pytest

from rational import IllegalRationalError, Rational


def test_add():
    x = Rational(1, 2)
    y = Rational(1, 4)

    result = x.add(y)

    assert result.numerator == 3
    assert result.denominator == 4


def test_default_rational_is_zero():
    r = Rational()
    assert r.numerator == 0
    assert r.denominator == 1


def test_one_argument_makes_a_whole_number():
    r = Rational(3)
    assert r.numerator == 3
    assert r.denominator == 1


def test_positive_fraction_is_stored_as_given():
    r = Rational(3, 4)
    assert r.numerator == 3
    assert r.denominator == 4


def test_fraction_is_reduced_to_simplest_form():
    r = Rational(2, 4)
    assert r.numerator == 1
    assert r.denominator == 2


def test_whole_number_written_as_fraction_is_reduced():
    r = Rational(6, 3)
    assert r.numerator == 2
    assert r.denominator == 1


def test_negative_numerator_keeps_sign_on_numerator():
    r = Rational(-3, 4)
    assert r.numerator == -3
    assert r.denominator == 4


def test_negative_denominator_moves_sign_to_numerator():
    r = Rational(1, -2)
    assert r.numerator == -1
    assert r.denominator == 2


def test_negative_fraction_is_reduced():
    r = Rational(-2, 4)
    assert r.numerator == -1
    assert r.denominator == 2


def test_negative_denominator_fraction_is_reduced():
    r = Rational(2, -4)
    assert r.numerator == -1
    assert r.denominator == 2


def test_both_parts_negative_makes_positive_fraction():
    r = Rational(-2, -4)
    assert r.numerator == 1
    assert r.denominator == 2


def test_zero_with_other_denominator_is_stored_as_zero_over_one():
    r = Rational(0, 5)
    assert r.numerator == 0
    assert r.denominator == 1


def test_zero_with_negative_denominator_is_stored_as_zero_over_one():
    r = Rational(0, -3)
    assert r.numerator == 0
    assert r.denominator == 1


def test_zero_denominator_is_rejected():
    with pytest.raises(IllegalRationalError):
        Rational(1, 0)


def test_zero_over_zero_is_rejected():
    with pytest.raises(IllegalRationalError):
        Rational(0, 0)


def test_illegal_rational_error_is_a_value_error():
    with pytest.raises(ValueError):
        Rational(1, 0)


def test_float_numerator_is_rejected():
    with pytest.raises(TypeError):
        Rational(0.5, 1)


def test_float_denominator_is_rejected():
    with pytest.raises(TypeError):
        Rational(1, 2.0)


def test_string_numerator_is_rejected():
    with pytest.raises(TypeError):
        Rational("1", 2)


def test_add_two_positive_fractions_with_different_denominators():
    result = Rational(1, 2).add(Rational(1, 3))
    assert result.numerator == 5
    assert result.denominator == 6


def test_add_result_is_reduced():
    result = Rational(1, 4).add(Rational(1, 4))
    assert result.numerator == 1
    assert result.denominator == 2


def test_add_negative_fraction():
    result = Rational(1, 2).add(Rational(-3, 4))
    assert result.numerator == -1
    assert result.denominator == 4


def test_add_zero_gives_same_number():
    result = Rational(2, 3).add(Rational())
    assert result.numerator == 2
    assert result.denominator == 3


def test_add_opposites_gives_zero():
    result = Rational(1, 2).add(Rational(-1, 2))
    assert result.numerator == 0
    assert result.denominator == 1


def test_add_whole_numbers():
    result = Rational(2).add(Rational(3))
    assert result.numerator == 5
    assert result.denominator == 1


def test_add_returns_new_rational_and_leaves_operands_unchanged():
    x = Rational(1, 2)
    y = Rational(1, 3)
    result = x.add(y)
    assert result is not x
    assert result is not y
    assert x.numerator == 1
    assert x.denominator == 2
    assert y.numerator == 1
    assert y.denominator == 3


def test_subtract_two_positive_fractions():
    result = Rational(3, 4).subtract(Rational(1, 4))
    assert result.numerator == 1
    assert result.denominator == 2


def test_subtract_gives_negative_result():
    result = Rational(1, 3).subtract(Rational(1, 2))
    assert result.numerator == -1
    assert result.denominator == 6


def test_subtract_order_of_operands_matters():
    x = Rational(1, 2)
    y = Rational(1, 3)
    assert x.subtract(y) == Rational(1, 6)
    assert y.subtract(x) == Rational(-1, 6)


def test_subtract_negative_fraction():
    result = Rational(1, 2).subtract(Rational(-1, 4))
    assert result.numerator == 3
    assert result.denominator == 4


def test_subtract_zero_gives_same_number():
    result = Rational(2, 5).subtract(Rational())
    assert result.numerator == 2
    assert result.denominator == 5


def test_subtract_from_itself_gives_zero():
    result = Rational(3, 7).subtract(Rational(3, 7))
    assert result.numerator == 0
    assert result.denominator == 1


def test_subtract_whole_numbers():
    result = Rational(5).subtract(Rational(2))
    assert result.numerator == 3
    assert result.denominator == 1


def test_subtract_returns_new_rational_and_leaves_operands_unchanged():
    x = Rational(3, 4)
    y = Rational(1, 3)
    result = x.subtract(y)
    assert result is not x
    assert result is not y
    assert x.numerator == 3
    assert x.denominator == 4
    assert y.numerator == 1
    assert y.denominator == 3


def test_multiply_two_ordinary_fractions():
    result = Rational(2, 3).multiply(Rational(3, 5))
    assert result.numerator == 2
    assert result.denominator == 5


def test_multiply_fractions_without_common_factor():
    result = Rational(2, 3).multiply(Rational(5, 7))
    assert result.numerator == 10
    assert result.denominator == 21


def test_multiply_by_negative_fraction():
    result = Rational(1, 2).multiply(Rational(-3, 4))
    assert result.numerator == -3
    assert result.denominator == 8


def test_multiply_two_negative_fractions_gives_positive():
    result = Rational(-1, 2).multiply(Rational(-2, 3))
    assert result.numerator == 1
    assert result.denominator == 3


def test_multiply_by_zero_gives_zero():
    result = Rational(5, 7).multiply(Rational())
    assert result.numerator == 0
    assert result.denominator == 1


def test_multiply_whole_numbers():
    result = Rational(3).multiply(Rational(4))
    assert result.numerator == 12
    assert result.denominator == 1


def test_multiply_returns_new_rational_and_leaves_operands_unchanged():
    x = Rational(2, 3)
    y = Rational(5, 7)
    result = x.multiply(y)
    assert result is not x
    assert result is not y
    assert x.numerator == 2
    assert x.denominator == 3
    assert y.numerator == 5
    assert y.denominator == 7


def test_divide_two_positive_fractions():
    result = Rational(1, 2).divide(Rational(3, 4))
    assert result.numerator == 2
    assert result.denominator == 3


def test_divide_by_negative_fraction_keeps_denominator_positive():
    result = Rational(1, 2).divide(Rational(-3, 4))
    assert result.numerator == -2
    assert result.denominator == 3


def test_divide_two_negative_fractions_gives_positive():
    result = Rational(-1, 2).divide(Rational(-1, 4))
    assert result.numerator == 2
    assert result.denominator == 1


def test_divide_zero_by_fraction_gives_zero():
    result = Rational().divide(Rational(2, 3))
    assert result.numerator == 0
    assert result.denominator == 1


def test_divide_whole_numbers():
    result = Rational(6).divide(Rational(4))
    assert result.numerator == 3
    assert result.denominator == 2


def test_divide_by_zero_is_rejected():
    with pytest.raises(ZeroDivisionError):
        Rational(1, 2).divide(Rational(0))


def test_divide_by_default_rational_is_rejected():
    with pytest.raises(ZeroDivisionError):
        Rational(3, 4).divide(Rational())


def test_divide_returns_new_rational_and_leaves_operands_unchanged():
    x = Rational(1, 2)
    y = Rational(3, 4)
    result = x.divide(y)
    assert result is not x
    assert result is not y
    assert x.numerator == 1
    assert x.denominator == 2
    assert y.numerator == 3
    assert y.denominator == 4


def test_equal_fractions_are_equal():
    assert Rational(1, 2) == Rational(1, 2)


def test_unreduced_fraction_equals_reduced_fraction():
    assert Rational(1, 2) == Rational(2, 4)


def test_negative_denominator_equals_negative_numerator():
    assert Rational(1, -2) == Rational(-1, 2)


def test_zero_forms_are_equal():
    assert Rational(0, 5) == Rational()


def test_same_numerator_different_denominator_is_not_equal():
    assert not (Rational(1, 2) == Rational(1, 3))


def test_same_denominator_different_numerator_is_not_equal():
    assert not (Rational(1, 3) == Rational(2, 3))


def test_opposite_signs_are_not_equal():
    assert not (Rational(1, 2) == Rational(-1, 2))


def test_rational_is_not_equal_to_float():
    assert not (Rational(1, 2) == 0.5)


def test_whole_rational_is_not_equal_to_int():
    assert not (Rational(2) == 2)


def test_str_positive_fraction():
    assert str(Rational(1, 2)) == "1/2"


def test_str_negative_fraction():
    assert str(Rational(-3, 4)) == "-3/4"


def test_str_negative_denominator_shows_sign_on_numerator():
    assert str(Rational(3, -4)) == "-3/4"


def test_str_reduces_fraction():
    assert str(Rational(2, 4)) == "1/2"


def test_str_whole_number_has_no_denominator():
    assert str(Rational(5)) == "5"


def test_str_reduced_whole_number_has_no_denominator():
    assert str(Rational(10, 2)) == "5"


def test_str_negative_whole_number_has_no_denominator():
    assert str(Rational(-2)) == "-2"


def test_str_zero():
    assert str(Rational()) == "0"
