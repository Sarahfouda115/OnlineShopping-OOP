from cart import CartItem


class OrderItem:
    """A product snapshot inside an order."""

    def __init__(self, product, quantity, price):
        self.product = product
        self.quantity = quantity
        self.price = price

    def get_subtotal(self):
        return self.price * self.quantity

    def display(self):
        return (
            f"{self.product.name} x {self.quantity} = "
            f"${self.get_subtotal():.2f}"
        )


class Order:
    """Completed purchase created from a customer's cart."""

    VALID_STATUSES = {"Confirmed", "Cancelled"}

    def __init__(self, order_id, customer, cart_items):
        self.order_id = order_id
        self.customer = customer
        self.order_items = [
            OrderItem(item.product, item.quantity, item.product.get_price())
            for item in cart_items
        ]
        self.total = self.calculate_total()
        self.status = "Confirmed"

    def calculate_total(self):
        return sum(item.get_subtotal() for item in self.order_items)

    def cancel_order(self):
        if self.status == "Cancelled":
            return False
        self.status = "Cancelled"
        return True

    def display_order(self):
        lines = [
            f"Order #{self.order_id}",
            f"Customer: {self.customer.name}",
            f"Status: {self.status}",
        ]
        for item in self.order_items:
            lines.append(f"- {item.display()}")
        lines.append(f"Total: ${self.total:.2f}")
        return "\n".join(lines)
