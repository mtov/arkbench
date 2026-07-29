def format_price(value):
    return f"${value:.2f}"


def calculate_total(subtotal, discount):
    return subtotal - discount
