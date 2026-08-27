class Product:
    """Base class for all products."""

    def __init__(self, product_id, name, price, stock, category):
        self.product_id = product_id
        self.name = name
        self.__price = price
        self.__stock = stock
        self.category = category

    def get_price(self):
        return self.__price

    def set_price(self, price):
        if price < 0:
            return False
        self.__price = price
        return True

    def get_stock(self):
        return self.__stock

    def update_stock(self, quantity):
        if self.__stock + quantity < 0:
            return False
        self.__stock += quantity
        return True

    def reduce_stock(self, quantity):
        if quantity <= 0 or quantity > self.__stock:
            return False
        self.__stock -= quantity
        return True

    def get_final_price(self, quantity=1):
        return self.__price * quantity

    def display(self):
        return (
            f"ID: {self.product_id} | {self.name} | "
            f"Price: ${self.__price:.2f} | Stock: {self.__stock} | "
            f"Category: {self.category.name}"
        )


class PhysicalProduct(Product):
    """A physical product with weight and shipping cost."""

    def __init__(self, product_id, name, price, stock, category, weight, shipping_cost):
        super().__init__(product_id, name, price, stock, category)
        self.weight = weight
        self.shipping_cost = shipping_cost

    def get_final_price(self, quantity=1):
        return (self.get_price() * quantity) + self.shipping_cost

    def display(self):
        return (
            super().display()
            + f" | Type: Physical | Weight: {self.weight}kg "
            + f"| Shipping: ${self.shipping_cost:.2f}"
        )


class DigitalProduct(Product):
    """A digital product with a download link."""

    def __init__(self, product_id, name, price, stock, category, download_link):
        super().__init__(product_id, name, price, stock, category)
        self.download_link = download_link

    def get_final_price(self, quantity=1):
        return self.get_price() * quantity

    def display(self):
        return (
            super().display()
            + f" | Type: Digital | Download: {self.download_link}"
        )


class Category:
    """Groups products into a category."""

    def __init__(self, category_id, name):
        self.category_id = category_id
        self.name = name

    def display(self):
        return f"Category {self.category_id}: {self.name}"
