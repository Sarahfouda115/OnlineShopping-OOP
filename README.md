# Online Shopping Management System

## DEPI — Python OOP & Modules Group Project

A pure Python Object-Oriented Programming project that simulates the core operations of an online shopping system without a database, GUI, web framework, API, or `input()`.

## Objective

The project demonstrates:

- Classes and Objects
- Constructors
- Encapsulation
- Inheritance
- Object relationships
- Modules and Imports
- Business logic
- Search, update, remove and validation operations
- Calculations
- Multi-file Python organization

## Restrictions

This project intentionally uses only Python standard language features.

Not used:

- `input()`
- SQL / Database
- Flask / Django / FastAPI
- APIs
- GUI
- Web application
- Authentication
- External libraries

## Project Structure

```text
OnlineShopping_OOP/
├── main.py
├── models.py
├── customers.py
├── cart.py
├── orders.py
├── system.py
└── README.md
```

## Classes

### models.py

- `Product`
- `PhysicalProduct`
- `DigitalProduct`
- `Category`

### customers.py

- `Customer`

### cart.py

- `Cart`
- `CartItem`

### orders.py

- `Order`
- `OrderItem`

### system.py

- `ShoppingSystem`

Total: 10 meaningful classes.

## Inheritance

```text
Product
├── PhysicalProduct
└── DigitalProduct
```

`PhysicalProduct` adds weight and shipping cost.

`DigitalProduct` adds a download link.

Both subclasses override `get_final_price()` to provide type-specific behavior.

## Encapsulation

`Product` protects:

- `price`
- `stock`

using private attributes:

```python
self.__price
self.__stock
```

They are accessed and modified through methods such as:

- `get_price()`
- `set_price()`
- `get_stock()`
- `update_stock()`
- `reduce_stock()`

## Main Relationships

```text
ShoppingSystem
├── Customers
├── Products
├── Categories
└── Orders

Customer
├── Cart
└── Order History

Cart
└── CartItems
    └── Product

Order
└── OrderItems
    └── Product

Product
└── Category
```

## Main Features

1. Add customers
2. Add categories
3. Add physical and digital products
4. Search products
5. Update product price
6. Remove products
7. Add products to cart
8. Remove products from cart
9. Update cart quantities
10. Calculate cart total
11. Create orders
12. Display order details
13. Display customer order history
14. Cancel orders
15. Validate stock
16. Validate missing customers/products
17. Validate empty carts

## Calculations

### Cart Total

Each `CartItem` calculates a subtotal and the `Cart` sums all subtotals.

### Order Total

The order contains `OrderItem` objects and calculates the sum of their stored prices.

### Product Price

Physical products include shipping cost.

Digital products have no shipping cost.

## Validation

The demonstration includes:

- Product not found
- Customer not found
- Quantity greater than available stock
- Invalid quantity
- Empty cart
- Cancelling an already cancelled order

## How to Run

Make sure Python 3 is installed.

Open a terminal in the project directory and run:

```bash
python main.py
```

No user input is required.

## Demonstration

`main.py` creates predefined objects and executes the complete workflow:

```text
Create categories
      ↓
Create products
      ↓
Create customers
      ↓
Search products
      ↓
Add products to cart
      ↓
Update cart
      ↓
Remove product
      ↓
Create order
      ↓
Display order
      ↓
Order history
      ↓
Validation tests
      ↓
Cancel order
```

## Team Responsibilities

### Member 1
`Category` and `Product`

### Member 2
`PhysicalProduct` and `DigitalProduct`

### Member 3
`Customer`, `Cart`, and `CartItem`

### Member 4
`Order` and `OrderItem`

### Member 5
`ShoppingSystem`

### Member 6
`main.py`, README, integration and testing

## Important Integration Rule

Before coding, the team should agree on:

- Class names
- Attribute names
- Method names
- Method return values
- Object relationships
- File/module responsibilities

Each member should understand the complete system because the project is evaluated individually as well as as a group.
