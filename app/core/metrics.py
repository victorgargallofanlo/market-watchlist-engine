def calculate_pct_change(previous_close: float, current_price: float) -> float:
    if previous_close <= 0:
        raise ValueError(f"Previous close must be greater than 0, got {previous_close}")
    return ((current_price - previous_close) / previous_close) * 100
