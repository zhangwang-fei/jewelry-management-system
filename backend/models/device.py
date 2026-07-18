from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, func
from database import Base


class Device(Base):
    __tablename__ = "devices"

    id = Column(Integer, primary_key=True, autoincrement=True)
    store_id = Column(Integer, ForeignKey("stores.id"), nullable=False)
    name = Column(String(50), nullable=False)
    icon = Column(String(10), default="🔌")
    status = Column(String(10), default="normal")  # normal, warning, fault
    status_text = Column(String(50), default="正常")
    created_at = Column(DateTime, server_default=func.now())
