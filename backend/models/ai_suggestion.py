from sqlalchemy import Column, Integer, String, DateTime, Text, Float, ForeignKey, func
from database import Base


class AISuggestion(Base):
    __tablename__ = "ai_suggestions"

    id = Column(Integer, primary_key=True, autoincrement=True)
    store_id = Column(Integer, ForeignKey("stores.id"), nullable=False)
    category = Column(String(20), nullable=False)  # 员工管理, 货品运营, 门店场景
    title = Column(String(200), default="")
    evidence = Column(Text, default="")
    recommendation = Column(Text, default="")
    impact = Column(Text, default="")
    confidence = Column(Float, default=85.0)
    status = Column(String(10), default="待审核")  # 待审核, 已采纳, 已忽略
    adopted_by = Column(Integer, default=0)
    created_at = Column(DateTime, server_default=func.now())
