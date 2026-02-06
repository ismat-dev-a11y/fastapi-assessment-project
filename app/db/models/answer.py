from sqlalchemy import Column, Integer, ForeignKey, String, DateTime, UniqueConstraint
from datetime import datetime
from app.db.database import Base

class Answer(Base):
  __tablename__ = 'answers'

  id = Column(Integer, primary_key=True)
  submission_id = Column(Integer, ForeignKey("submissions.id"))
  question_id = Column(Integer, ForeignKey("questions.id"))

  selected_option = Column(String)
  answered_at = Column(DateTime, default=datetime.utcnow)

  __table_args__ = (
    UniqueConstraint("submission_id", "question_id"),
  )