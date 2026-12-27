class ShoppingCart:
    def __init__(self):
        self.items = []

    def add_item(self, product):
        self.items.append(product)

    def calculate_total(self):
        total = 0
        for item in self.items:
            total += item["price"]
        return total


cart = ShoppingCart()

cart.add_item({"name": "Laptop", "price": 50000})
cart.add_item({"name": "Mouse", "price": 1500})
cart.add_item({"name": "Keyboard", "price": 3000})

print("Shopping Cart:", cart.items)
print("Total Price:", cart.calculate_total())