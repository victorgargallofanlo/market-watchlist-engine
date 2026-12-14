def calculate_pct_change(previous_close: float, current_price: float) -> float:
    return ((current_price-previous_close)/previous_close) *100
