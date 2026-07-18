from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, func
from sqlalchemy.orm import relationship
from database import Base


class Employee(Base):
    __tablename__ = "employees"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=True)
    store_id = Column(Integer, ForeignKey("stores.id"), nullable=False)
    name = Column(String(50), nullable=False)
    position = Column(String(50), default="导购")
    grade = Column(String(10), default="达标")  # 标杆, 达标, 待提升
    avatar = Column(String(10), default="👤")
    color = Column(String(20), default="#3b82f6")
    monthly_sales = Column(Float, default=0.0)
    conversion_rate = Column(Float, default=0.0)
    attach_rate = Column(Float, default=0.0)
    service_score = Column(Integer, default=0)
    product_knowledge = Column(Integer, default=80)
    sales_script = Column(Integer, default=80)
    customer_maint = Column(Integer, default=80)
    cross_sell = Column(Integer, default=80)
    avg_ticket = Column(Integer, default=80)
    created_at = Column(DateTime, server_default=func.now())

    store = relationship("Store", back_populates="employees")
    coachings = relationship("Coaching", back_populates="employee")
