from sqlalchemy import Column, Integer, String, DateTime, Text, ForeignKey, func
from sqlalchemy.orm import relationship
from database import Base


class Inspection(Base):
    __tablename__ = "inspections"

    id = Column(Integer, primary_key=True, autoincrement=True)
    store_id = Column(Integer, ForeignKey("stores.id"), nullable=False)
    type = Column(String(10), nullable=False)  # 早, 中, 晚
    score = Column(Integer, default=0)
    photo_url = Column(String(500), nullable=True)
    issues_json = Column(Text, default="[]")  # JSON array of issues
    inspected_by = Column(Integer, ForeignKey("users.id"), nullable=True)
    created_at = Column(DateTime, server_default=func.now())

    store = relationship("Store", back_populates="inspections")
