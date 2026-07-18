from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, func
from database import Base


class ScoreHistory(Base):
    __tablename__ = "score_history"

    id = Column(Integer, primary_key=True, autoincrement=True)
    store_id = Column(Integer, ForeignKey("stores.id"), nullable=False)
    month = Column(String(20), nullable=False)
    total_score = Column(Float, default=0.0)
    task_completion = Column(Float, default=0.0)
    people_score = Column(Float, default=0.0)
    goods_score = Column(Float, default=0.0)
    scene_score = Column(Float, default=0.0)
    customer_satisfaction = Column(Float, default=0.0)
    ai_adoption = Column(Float, default=0.0)
    training_completion = Column(Float, default=0.0)
    compliance = Column(Float, default=0.0)
    created_at = Column(DateTime, server_default=func.now())
