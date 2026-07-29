def item_count(order):
    return sum(item["quantity"] for item in order["items"])
