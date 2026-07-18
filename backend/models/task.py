from sqlalchemy import Column, Integer, String, DateTime, Text, Boolean, ForeignKey, func
from sqlalchemy.orm import relationship
from database import Base


class Task(Base):
    __tablename__ = "tasks"

    id = Column(Integer, primary_key=True, autoincrement=True)
    store_id = Column(Integer, ForeignKey("stores.id"), nullable=False)
    title = Column(String(200), nullable=False)
    description = Column(Text, default="")
    category = Column(String(10), nullable=False)  # 人, 货, 场
    period = Column(String(10), nullable=False)  # daily, weekly, monthly, quarterly
    deadline = Column(String(50), default="")
    status = Column(String(20), default="pending")  # pending, in_progress, completed, overdue
    requires_photo = Column(Boolean, default=False)
    assigned_to = Column(Integer, ForeignKey("users.id"), nullable=True)
    completed_at = Column(DateTime, nullable=True)
    photo_url = Column(String(500), nullable=True)
    ai_score = Column(Integer, nullable=True)
    category_icon = Column(String(10), default="📋")
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())

    store = relationship("Store", back_populates="tasks")
