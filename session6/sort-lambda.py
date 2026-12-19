products = [
    {"name": "Laptop", "price": 50000},
    {"name": "Mouse", "price": 500},
    {"name": "Keyboard", "price": 2000},
    {"name": "Monitor", "price": 15000}
]

sorted_products = sorted(products, key=lambda product: product["price"])

for product in sorted_products:
    print(product)