from datetime import datetime
from db import engine 
from db import SessionLocal 
from models import Base 
from models import Customer 
from models import Order

Base.metadata.create_all(bind=engine) 
db = SessionLocal()

# Customers
customers = [
    Customer(
        name=f"Customer {i}",
        email=f"customer{i}@mail.com",
        phone=f"90000000{i:02d}",
        membership="Gold" if i % 2 == 0 else "Silver"
    )
    for i in range(1, 16)
]
db.add_all(customers)
db.commit()

# Orders

orders = [
    # Valid Refunds
    Order(
        customer_id=1,
        product_name="Laptop Bag",
        product_type="Physical",
        amount=120,
        purchase_days_ago=10,
        is_damaged=False,
        is_refunded=False,
        status="Delivered"
    ),
    Order(
        customer_id=2,
        product_name="Mouse",
        product_type="Physical",
        amount=35,
        purchase_days_ago=5,
        is_damaged=False,
        is_refunded=False,
        status="Delivered"
    ),
    Order(
        customer_id=3,
        product_name="Keyboard",
        product_type="Physical",
        amount=80,
        purchase_days_ago=15,
        is_damaged=False,
        is_refunded=False,
        status="Delivered"
    ),
    # Expired Refunds
    Order(
        customer_id=4,
        product_name="Monitor",
        product_type="Physical",
        amount=250,
        purchase_days_ago=45,
        is_damaged=False,
        is_refunded=False,
        status="Delivered"
    ),
    Order(
        customer_id=5,
        product_name="Desk Lamp",
        product_type="Physical",
        amount=40,
        purchase_days_ago=60,
        is_damaged=False,
        is_refunded=False,
        status="Delivered"
    ),
    # Already Refunded
    Order(
        customer_id=6,
        product_name="Headphones",
        product_type="Physical",
        amount=150,
        purchase_days_ago=8,
        is_damaged=False,
        is_refunded=True,
        status="Refunded"
    ),
    Order(
        customer_id=7,
        product_name="Smart Watch",
        product_type="Physical",
        amount=220,
        purchase_days_ago=12,
        is_damaged=False,
        is_refunded=True,
        status="Refunded"
    ),
    # Digital Products
    Order(
        customer_id=8,
        product_name="Python Course",
        product_type="Digital",
        amount=50,
        purchase_days_ago=4,
        is_damaged=False,
        is_refunded=False,
        status="Delivered"
    ),
    Order(
        customer_id=9,
        product_name="Ebook",
        product_type="Digital",
        amount=20,
        purchase_days_ago=2,
        is_damaged=False,
        is_refunded=False,
        status="Delivered"
    ),
    # Manual Review
    Order(
        customer_id=10,
        product_name="Gaming Laptop",
        product_type="Physical",
        amount=1200,
        purchase_days_ago=7,
        is_damaged=False,
        is_refunded=False,
        status="Delivered"
    ),
    Order(
        customer_id=11,
        product_name="iPhone",
        product_type="Physical",
        amount=900,
        purchase_days_ago=20,
        is_damaged=False,
        is_refunded=False,
        status="Delivered"
    ),
]
# extra orders
order_id = len(orders) + 1
for customer_id in range(12, 16):
    for i in range(5):
        orders.append(
            Order(
                customer_id=customer_id,
                product_name=f"Product {order_id}",
                product_type="Physical",
                amount=50 + order_id,
                purchase_days_ago=(order_id % 25),
                is_damaged=False,
                is_refunded=False,
                status="Delivered"
            )
        )
        order_id += 1
db.add_all(orders)
db.commit()

print("Database seeded successfully")
