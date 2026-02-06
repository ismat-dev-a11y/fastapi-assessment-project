from sqlalchemy import Column, Integer, ForeignKey, DateTime, String
from datetime import datetime
from app.db.database import Base

class Submission(Base):
  __tablename__ = 'submissions'
  id = Column(Integer, primary_key=True)
  student_id = Column(Integer, ForeignKey("users.id"))
  test_id = Column(Integer, ForeignKey("tests.id"))

  status = Column(String, default="in_progress")  # in_progress / submitted
  score = Column(Integer, default=0)

  started_at = Column(DateTime, default=datetime.utcnow)
  finished_at = Column(DateTime, nullable=True)