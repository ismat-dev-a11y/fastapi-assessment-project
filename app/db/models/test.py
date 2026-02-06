from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey
from datetime import datetime
from app.db.database import Base

class Test(Base):
  __tablename__ = 'tests'
  id = Column(Integer, primary_key=True)
  title = Column(String, nullable=True)
  duration_minutes = Column(Integer, nullable=True)
  is_active = Column(Boolean, default=False)

  teacher_id = Column(Integer, ForeignKey('users.id'))
  created_at = Column(DateTime, default=datetime.utcnow)
