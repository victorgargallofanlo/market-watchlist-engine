from app.core.metrics import calculate_pct_change


def test_percentage_up():
    assert calculate_pct_change(100, 105) == 5.0


def test_percentage_down():
    assert calculate_pct_change(100, 95) == -5.0
