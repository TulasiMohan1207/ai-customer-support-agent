from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import Float
from sqlalchemy import Boolean
from sqlalchemy import DateTime
from db import Base

class Customer(Base):
    __tablename__ = "customers"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    email = Column(String, unique=True)
    phone = Column(String)
    membership = Column(String)

class Order(Base):
    __tablename__ = "orders"
    id = Column(Integer, primary_key=True, index=True)
    customer_id = Column(Integer)
    product_name = Column(String)
    product_type = Column(String)
    amount = Column(Float)
    purchase_days_ago = Column(Integer)
    is_damaged = Column(Boolean)
    is_refunded = Column(Boolean)
    status = Column(String)


class AgentLog(Base):
    __tablename__ = "agent_logs"
    id = Column(Integer, primary_key=True)
    timestamp = Column(DateTime)
    order_id = Column(Integer)
    step = Column(String)
    message = Column(String)