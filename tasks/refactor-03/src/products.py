def find_products(products, query):
    query = query.lower()
    return [
        product
        for product in products
        if query in product["name"].lower()
    ]
