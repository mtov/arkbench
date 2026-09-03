from decimal import Decimal


def calculate_subtotal(items):
    subtotal = Decimal("0.00")
    for item in items:
        price = item["price"]
        if not isinstance(price, Decimal):
            raise TypeError("item prices must be Decimal values")
        subtotal += price * item["quantity"]
    return subtotal
