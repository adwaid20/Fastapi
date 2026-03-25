from sqlalchemy import Column, Integer, String,CheckConstraint
from .database import Base

class TaskDB(Base):
    __tablename__ = "tasks"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(100), nullable=False)
    day = Column(String)
    duration = Column(Integer,nullable=False)
    __table_args__ = (
        CheckConstraint('duration > 0', name='check_duration_positive'),
    )