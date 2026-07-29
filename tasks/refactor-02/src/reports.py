from pricing import format_price


def format_order_total(order):
    return f"Order {order['id']}: {format_price(order['total'])}"
