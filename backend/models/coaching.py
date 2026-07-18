from sqlalchemy import Column, Integer, String, DateTime, Text, ForeignKey, func
from sqlalchemy.orm import relationship
from database import Base


class Coaching(Base):
    __tablename__ = "coachings"

    id = Column(Integer, primary_key=True, autoincrement=True)
    employee_id = Column(Integer, ForeignKey("employees.id"), nullable=False)
    coach_id = Column(Integer, ForeignKey("users.id"), nullable=True)
    topic = Column(String(200), default="")
    date = Column(String(20), default="")
    notes = Column(Text, default="")
    actions_json = Column(Text, default="[]")  # JSON array of action items
    created_at = Column(DateTime, server_default=func.now())

    employee = relationship("Employee", back_populates="coachings")
