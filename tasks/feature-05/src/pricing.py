from decimal import Decimal


def format_price(price: Decimal) -> str:
    return f"${price:.2f}"
