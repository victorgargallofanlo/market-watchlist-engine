import pytest

from app.core.metrics import calculate_pct_change


def test_percentage_up():
    assert calculate_pct_change(100, 105) == pytest.approx(5.0)


def test_percentage_down():
    assert calculate_pct_change(100, 95) == pytest.approx(-5.0)


def test_percentage_decimals():
    assert calculate_pct_change(10.0, 10.1) == pytest.approx(1.0)


def test_percentage_closing_zero():
    with pytest.raises(ValueError):
        calculate_pct_change(0, 10)


def test_percentage_closing_negative():
    with pytest.raises(ValueError):
        calculate_pct_change(-3, 5)
