from products import find_products


def search_available_products(products, query):
    matches = find_products(products, query)
    return [product for product in matches if product["available"]]
