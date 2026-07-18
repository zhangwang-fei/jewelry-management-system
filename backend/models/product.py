from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, func
from sqlalchemy.orm import relationship
from database import Base


class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, autoincrement=True)
    store_id = Column(Integer, ForeignKey("stores.id"), nullable=False)
    sku = Column(String(50), nullable=False)
    name = Column(String(100), nullable=False)
    category = Column(String(20), nullable=False)  # 黄金, 钻石, K金, 古法金, 银饰
    brand = Column(String(50), default="")
    price = Column(Float, default=0.0)
    stock = Column(Integer, default=0)
    monthly_sales = Column(Integer, default=0)
    status = Column(String(10), default="平销")  # 爆款, 平销, 滞销
    days_without_sale = Column(Integer, default=0)
    created_at = Column(DateTime, server_default=func.now())

    store = relationship("Store", back_populates="products")
