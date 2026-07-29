def filter_available_products(products):
    return [product for product in products if product["available"]]


def filter_products_by_price(products, minimum=None, maximum=None):
    raise NotImplementedError
