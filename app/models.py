# app/models.py
from sqlalchemy import Column, Integer, String, Text, DateTime, Date, ForeignKey, UniqueConstraint
from sqlalchemy.sql import func
from app.database import Base

class Exercise(Base):
    __tablename__ = "Exercise"
    
    exercise_id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    exercise_type = Column(String(50), nullable=False)
    exercise_name = Column(String(100), nullable=False)
    description = Column(Text)
    created_at = Column(DateTime, server_default=func.now())

class ExerciseLog(Base):
    __tablename__ = "ExerciseLog"
    
    log_id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    child_id = Column(Integer, index=True, nullable=False) # Simplified for now, assuming external Child table or just ID
    exercise_id = Column(Integer, ForeignKey("Exercise.exercise_id"), nullable=False)
    exercise_date = Column(Date, nullable=False)
    created_at = Column(DateTime, server_default=func.now())
    
    __table_args__ = (
        UniqueConstraint('child_id', 'exercise_id', 'exercise_date', 
                        name='unique_child_exercise_date'),
    )
