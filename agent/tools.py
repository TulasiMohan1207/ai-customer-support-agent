from datetime import datetime
from db import SessionLocal
from models import Customer
from models import Order
from models import AgentLog

# Fetch Order

def get_order(order_id: int):
    db = SessionLocal()
    order = db.query(Order).filter(
        Order.id == order_id
    ).first()
    if not order:
        return None
    return {
        "id": order.id,
        "customer_id": order.customer_id,
        "product_name": order.product_name,
        "product_type": order.product_type,
        "amount": order.amount,
        "purchase_days_ago": order.purchase_days_ago,
        "is_damaged": order.is_damaged,
        "is_refunded": order.is_refunded,
        "status": order.status
    }

# Fetch Customer

def get_customer(customer_id: int):
    db = SessionLocal()
    customer = db.query(Customer).filter(
        Customer.id == customer_id
    ).first()
    if not customer:
        return Non
    return {
        "id": customer.id,
        "name": customer.name,
        "email": customer.email,
        "membership": customer.membership
    }

# Save Log

def save_log(
    order_id: int,
    step: str,
    message: str
):
    db = SessionLocal()
    log = AgentLog(
        timestamp=datetime.now(),
        order_id=order_id,
        step=step,
        message=message
    )
    db.add(log)
    db.commit()

# Policy Check

def check_refund_policy(order_data):
    if order_data["is_refunded"]:
        return {
            "decision": "REJECTED",
            "reason": "Order already refunded."
        }
    if order_data["product_type"] == "Digital":
        return {
            "decision": "REJECTED",
            "reason": "Digital products are non-refundable."
        }
    if order_data["purchase_days_ago"] > 30:
        return {
            "decision": "REJECTED",
            "reason": "Purchase exceeds 30-day refund window."
        }
    if order_data["amount"] > 500:
        return {
            "decision": "MANUAL_REVIEW",
            "reason": "High-value order requires manual review."
        }
    return {
        "decision": "APPROVED",
        "reason": "Refund policy requirements satisfied."
    }