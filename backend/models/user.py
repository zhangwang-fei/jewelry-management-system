from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, func
from sqlalchemy.orm import relationship
from database import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, autoincrement=True)
    username = Column(String(50), unique=True, nullable=False, index=True)
    password_hash = Column(String(128), nullable=False)
    name = Column(String(50), nullable=False)
    avatar = Column(String(10), default="👤")
    role = Column(String(20), nullable=False, default="sales")  # admin, area_mgr, store_mgr, sales
    store_id = Column(Integer, ForeignKey("stores.id"), nullable=True)
    phone = Column(String(20), default="")
    status = Column(String(10), default="active")
    created_at = Column(DateTime, server_default=func.now())

    store = relationship("Store", back_populates="users", foreign_keys=[store_id])
