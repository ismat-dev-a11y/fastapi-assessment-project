from fastapi import Depends, HTTPException, status
from jose import jwt, JWTError
from sqlalchemy.orm import Session

from app.core.config import SECRET_KEY, ALGORITHM
from app.db.session import SessionLocal
from app.db.models.user import User

def get_db():
  db = SessionLocal()
  try:
    yield db
  finally:
    db.close()

def get_current_user(token, str = Depends(lambda: None), db: Session = Depends(get_db)):
  if not token:
    raise HTTPException(status_code=401, detail='Not Authenticated')
  try:
    payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
    user_id = payload.get('user_id')
  except JWTError:
    raise HTTPException(status_code=401, detail='Invalid token')
  user = db.query(User).filter(User.id == user_id).first()
  if not user:
    raise HTTPException(status_code=401, detail='User not found')

  return user

def admin_required(user: User = Depends(get_current_user)):
  if user.role != 'admin':
    raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail='Admin only')
  return user

def teacher_required(user=Depends(get_current_user)):
    if user.role != "teacher":
        raise HTTPException(status_code=403, detail="Teacher only")
    return user

def student_required(user=Depends(get_current_user)):
  if user.role != 'student':
    raise HTTPException(status_code=403, detail='Student only')
  return user