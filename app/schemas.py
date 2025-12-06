from pydantic import BaseModel
from datetime import date
from typing import List

class LogExerciseRequest(BaseModel):
    exercise_id: int
    exercise_date: date

class ExerciseStats(BaseModel):
    consecutive_days: int
    this_week_count: int
    today_completed: List[str]
    today_pending: List[str]

class LogExerciseResponse(BaseModel):
    success: bool
    message: str
    stats: ExerciseStats

class ExerciseBase(BaseModel):
    exercise_type: str
    exercise_name: str
    description: str | None = None

class Exercise(ExerciseBase):
    exercise_id: int

    class Config:
        from_attributes = True
