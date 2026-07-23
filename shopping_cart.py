
class ShoppingCart:

    def __init__(self):
        self.items = {}

    def add_item(self, product, quantity):
        if quantity <= 0:
            raise ValueError("Quantity must be positive")

        if product in self.items:
            self.items[product] += quantity
        else:
            self.items[product] = quantity

    def remove_item(self, product):
        if product not in self.items:
            raise ValueError("Product not found")

        del self.items[product]

    def get_quantity(self, product):
        return self.items.get(product, 0)

    def total_items(self):
        return sum(self.items.values())