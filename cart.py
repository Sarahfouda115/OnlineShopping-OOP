class CartItem:
    """A product and quantity inside a cart."""

    def __init__(self, product, quantity):
        self.product = product
        self.quantity = quantity

    def get_subtotal(self):
        return self.product.get_final_price(self.quantity)

    def update_quantity(self, quantity):
        if quantity <= 0:
            return False
        self.quantity = quantity
        return True

    def display(self):
        return (
            f"{self.product.name} x {self.quantity} = "
            f"${self.get_subtotal():.2f}"
        )


class Cart:
    """Shopping cart containing CartItem objects."""

    def __init__(self, cart_id):
        self.cart_id = cart_id
        self.items = []

    def add_product(self, product, quantity):
        if quantity <= 0:
            return "Invalid quantity."

        if quantity > product.get_stock():
            return f"Not enough stock for '{product.name}'."

        for item in self.items:
            if item.product.product_id == product.product_id:
                if item.quantity + quantity > product.get_stock():
                    return f"Not enough stock for '{product.name}'."
                item.quantity += quantity
                return f"Updated '{product.name}' quantity in cart."

        self.items.append(CartItem(product, quantity))
        return f"Added '{product.name}' to cart."

    def remove_product(self, product_id):
        for item in self.items:
            if item.product.product_id == product_id:
                self.items.remove(item)
                return True
        return False

    def update_quantity(self, product_id, quantity):
        for item in self.items:
            if item.product.product_id == product_id:
                if quantity <= 0 or quantity > item.product.get_stock():
                    return False
                item.update_quantity(quantity)
                return True
        return False

    def calculate_total(self):
        return sum(item.get_subtotal() for item in self.items)

    def is_empty(self):
        return len(self.items) == 0

    def clear(self):
        self.items.clear()

    def display_cart(self):
        if self.is_empty():
            return f"Cart #{self.cart_id} is empty."

        lines = [f"Cart #{self.cart_id}"]
        for item in self.items:
            lines.append(f"- {item.display()}")
        lines.append(f"Total: ${self.calculate_total():.2f}")
        return "\n".join(lines)
