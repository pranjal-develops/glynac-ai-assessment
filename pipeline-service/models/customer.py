from sqlalchemy import Column, String, Text, Numeric, Date, TIMESTAMP, func
from database import Base

class Customer(Base):
    __tablename__ = "customers"
    __table_args__ = {"schema": "customer_data"}

    customer_id = Column(String(50), primary_key=True)
    first_name = Column(String(100), nullable=False)
    last_name = Column(String(100), nullable=False)
    email = Column(String(255), nullable=False)
    phone = Column(String(20))
    address = Column(Text)
    date_of_birth = Column(Date)
    account_balance = Column(Numeric(15, 2))
    created_at = Column(TIMESTAMP(timezone=True), server_default=func.now())
