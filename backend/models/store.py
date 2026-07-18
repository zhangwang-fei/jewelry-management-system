from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, func
from sqlalchemy.orm import relationship
from database import Base


class Store(Base):
    __tablename__ = "stores"

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(100), nullable=False)
    city = Column(String(50), nullable=False)
    address = Column(String(200), default="")
    area = Column(String(50), default="")
    manager_id = Column(Integer, ForeignKey("users.id"), nullable=True)
    score = Column(Float, default=0.0)
    rank = Column(Integer, default=0)
    created_at = Column(DateTime, server_default=func.now())

    manager = relationship("User", foreign_keys=[manager_id])
    users = relationship("User", back_populates="store", foreign_keys="User.store_id")
    employees = relationship("Employee", back_populates="store")
    tasks = relationship("Task", back_populates="store")
    products = relationship("Product", back_populates="store")
    inspections = relationship("Inspection", back_populates="store")
