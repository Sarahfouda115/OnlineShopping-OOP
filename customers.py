class Customer:
    """Represents a shopping customer."""

    def __init__(self, customer_id, name, email):
        self.customer_id = customer_id
        self.name = name
        self.email = email
        self.cart = None
        self.order_history = []

    def set_cart(self, cart):
        self.cart = cart

    def add_order(self, order):
        self.order_history.append(order)

    def display(self):
        return (
            f"Customer ID: {self.customer_id} | "
            f"Name: {self.name} | Email: {self.email}"
        )

    def display_order_history(self):
        if not self.order_history:
            return f"{self.name} has no orders."
        lines = [f"Order history for {self.name}:"]
        for order in self.order_history:
            lines.append(
                f"- Order #{order.order_id} | "
                f"Status: {order.status} | Total: ${order.total:.2f}"
            )
        return "\n".join(lines)
