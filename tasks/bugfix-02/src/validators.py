def validate_order(customer, items):
    if customer is None:
        return
    if items is None:
        return
    if "id" not in customer:
        raise KeyError("id")
