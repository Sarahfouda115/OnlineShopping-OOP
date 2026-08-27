from models import Category, PhysicalProduct, DigitalProduct
from customers import Customer
from system import ShoppingSystem


def section(title):
    print("\n" + "=" * 60)
    print(title)
    print("=" * 60)


def main():
    system = ShoppingSystem()

    # ---------------------------------------------------------
    # 1. Create categories
    # ---------------------------------------------------------
    section("1. CREATE CATEGORIES")

    electronics = Category(1, "Electronics")
    education = Category(2, "Education")
    accessories = Category(3, "Accessories")

    system.add_category(electronics)
    system.add_category(education)
    system.add_category(accessories)

    print(system.display_categories())

    # ---------------------------------------------------------
    # 2. Create products
    # ---------------------------------------------------------
    section("2. CREATE PRODUCTS")

    laptop = PhysicalProduct(
        101, "Laptop", 1200, 5, electronics, 2.1, 25
    )
    mouse = PhysicalProduct(
        102, "Wireless Mouse", 35, 10, accessories, 0.2, 5
    )
    python_course = DigitalProduct(
        103,
        "Python OOP Course",
        80,
        100,
        education,
        "https://example.com/python-course",
    )

    system.add_product(laptop)
    system.add_product(mouse)
    system.add_product(python_course)

    print(system.display_products())

    # ---------------------------------------------------------
    # 3. Create customers
    # ---------------------------------------------------------
    section("3. CREATE CUSTOMERS")

    customer1 = Customer(1, "Sarah", "sarah@example.com")
    customer2 = Customer(2, "Ahmed", "ahmed@example.com")

    print("Customer 1 added:", system.add_customer(customer1))
    print("Customer 2 added:", system.add_customer(customer2))

    print(customer1.display())
    print(customer2.display())

    # ---------------------------------------------------------
    # 4. Search
    # ---------------------------------------------------------
    section("4. SEARCH PRODUCTS")

    results = system.search_product("laptop")
    for product in results:
        print(product.display())

    missing = system.search_product("phone")
    print("Search for 'phone':", "Found" if missing else "No products found.")

    # ---------------------------------------------------------
    # 5. Add products to cart
    # ---------------------------------------------------------
    section("5. SHOPPING CART")

    print(system.add_to_cart(1, 101, 1))
    print(system.add_to_cart(1, 102, 2))
    print(system.add_to_cart(1, 103, 1))

    print(customer1.cart.display_cart())

    # ---------------------------------------------------------
    # 6. Update quantity
    # ---------------------------------------------------------
    section("6. UPDATE CART")

    print(
        "Update mouse quantity:",
        system.update_cart_quantity(1, 102, 3)
    )
    print(customer1.cart.display_cart())

    # ---------------------------------------------------------
    # 7. Remove from cart
    # ---------------------------------------------------------
    section("7. REMOVE PRODUCT FROM CART")

    print(
        "Remove Python course:",
        system.remove_from_cart(1, 103)
    )
    print(customer1.cart.display_cart())

    # ---------------------------------------------------------
    # 8. Create order
    # ---------------------------------------------------------
    section("8. CREATE ORDER")

    order, message = system.create_order(1)
    print(message)

    if order:
        print(order.display_order())

    # ---------------------------------------------------------
    # 9. Customer order history
    # ---------------------------------------------------------
    section("9. ORDER HISTORY")

    print(customer1.display_order_history())

    # ---------------------------------------------------------
    # 10. Stock after purchase
    # ---------------------------------------------------------
    section("10. STOCK AFTER ORDER")

    print(laptop.display())
    print(mouse.display())

    # ---------------------------------------------------------
    # 11. Validation: out of stock
    # ---------------------------------------------------------
    section("11. VALIDATION - OUT OF STOCK")

    print(
        system.add_to_cart(2, 101, 100),
        "(requested quantity exceeds available stock)"
    )

    # ---------------------------------------------------------
    # 12. Validation: invalid product
    # ---------------------------------------------------------
    section("12. VALIDATION - PRODUCT NOT FOUND")

    print(system.add_to_cart(2, 999, 1))

    # ---------------------------------------------------------
    # 13. Validation: empty cart
    # ---------------------------------------------------------
    section("13. VALIDATION - EMPTY CART")

    empty_order, empty_message = system.create_order(2)
    print(empty_message)

    # ---------------------------------------------------------
    # 14. Update product price
    # ---------------------------------------------------------
    section("14. UPDATE PRODUCT")

    print("Price update:", system.update_product_price(102, 40))
    print(system.get_product(102).display())

    # ---------------------------------------------------------
    # 15. Cancel order
    # ---------------------------------------------------------
    section("15. CANCEL ORDER")

    if order:
        print("Cancel order:", system.cancel_order(order.order_id))
        print(order.display_order())

    # ---------------------------------------------------------
    # 16. Final stock after cancellation
    # ---------------------------------------------------------
    section("16. STOCK AFTER CANCELLATION")

    print(laptop.display())
    print(mouse.display())

    # ---------------------------------------------------------
    # 17. Validation: cancel already cancelled order
    # ---------------------------------------------------------
    section("17. VALIDATION - CANCEL AGAIN")

    if order:
        print("Cancel again:", system.cancel_order(order.order_id))


if __name__ == "__main__":
    main()
