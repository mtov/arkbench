from decimal import Decimal


DISCOUNT_THRESHOLD = Decimal("100.00")
DISCOUNT_RATE = Decimal("0.10")


def calculate_discount(subtotal):
    if subtotal > DISCOUNT_THRESHOLD:
        return subtotal * DISCOUNT_RATE
    return Decimal("0.00")


def calculate_total(subtotal):
    return subtotal - calculate_discount(subtotal)
