from app.core.metrics import calculate_pct_change

def test_percentage_change():
    assert calculate_pct_change(100, 105) == 5.0
