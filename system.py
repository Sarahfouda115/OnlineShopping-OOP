from cart import Cart
from orders import Order


class ShoppingSystem:
    """Central manager for customers, products, categories and orders."""

    def __init__(self):
        self.customers = []
        self.products = []
        self.categories = []
        self.orders = []
        self.next_order_id = 1001

    def add_customer(self, customer):
        if self.get_customer(customer.customer_id):
            return False
        self.customers.append(customer)
        customer.set_cart(Cart(f"C{customer.customer_id}"))
        return True

    def add_product(self, product):
        if self.get_product(product.product_id):
            return False
        self.products.append(product)
        return True

    def add_category(self, category):
        if self.get_category(category.category_id):
            return False
        self.categories.append(category)
        return True

    def get_customer(self, customer_id):
        for customer in self.customers:
            if customer.customer_id == customer_id:
                return customer
        return None

    def get_product(self, product_id):
        for product in self.products:
            if product.product_id == product_id:
                return product
        return None

    def get_category(self, category_id):
        for category in self.categories:
            if category.category_id == category_id:
                return category
        return None

    def search_product(self, keyword):
        keyword = str(keyword).lower()
        return [
            product for product in self.products
            if keyword in product.name.lower()
            or keyword in str(product.product_id).lower()
        ]

    def update_product_price(self, product_id, new_price):
        product = self.get_product(product_id)
        if product is None:
            return False
        return product.set_price(new_price)

    def remove_product(self, product_id):
        product = self.get_product(product_id)
        if product is None:
            return False

        # Do not remove a product already referenced by an active order.
        for order in self.orders:
            if order.status == "Confirmed":
                if any(
                    item.product.product_id == product_id
                    for item in order.order_items
                ):
                    return False

        self.products.remove(product)
        return True

    def add_to_cart(self, customer_id, product_id, quantity):
        customer = self.get_customer(customer_id)
        product = self.get_product(product_id)

        if customer is None:
            return "Customer not found."
        if product is None:
            return "Product not found."

        return customer.cart.add_product(product, quantity)

    def remove_from_cart(self, customer_id, product_id):
        customer = self.get_customer(customer_id)
        if customer is None:
            return False
        return customer.cart.remove_product(product_id)

    def update_cart_quantity(self, customer_id, product_id, quantity):
        customer = self.get_customer(customer_id)
        if customer is None:
            return False
        return customer.cart.update_quantity(product_id, quantity)

    def create_order(self, customer_id):
        customer = self.get_customer(customer_id)

        if customer is None:
            return None, "Customer not found."

        if customer.cart.is_empty():
            return None, "Cannot create an order from an empty cart."

        # Validate all stock before changing any product stock.
        for item in customer.cart.items:
            if item.quantity > item.product.get_stock():
                return None, f"Not enough stock for '{item.product.name}'."

        # Reduce stock only after all validation passes.
        for item in customer.cart.items:
            item.product.reduce_stock(item.quantity)

        order = Order(self.next_order_id, customer, customer.cart.items)
        self.orders.append(order)
        customer.add_order(order)
        self.next_order_id += 1
        customer.cart.clear()

        return order, "Order created successfully."

    def cancel_order(self, order_id):
        for order in self.orders:
            if order.order_id == order_id:
                if order.status == "Cancelled":
                    return False
                order.cancel_order()

                # Return stock to inventory.
                for item in order.order_items:
                    item.product.update_stock(item.quantity)
                return True
        return False

    def display_products(self):
        if not self.products:
            return "No products available."
        return "\n".join(product.display() for product in self.products)

    def display_categories(self):
        if not self.categories:
            return "No categories available."
        return "\n".join(category.display() for category in self.categories)
