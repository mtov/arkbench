from pricing import calculate_total


def order_total(items):
    subtotal = sum(
        (item["unit_price"] * item["quantity"] for item in items),
        start=0,
    )
    return calculate_total(subtotal)
