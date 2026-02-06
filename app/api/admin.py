from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.dependencies import get_db, admin_required
from app.db.models.user import User

router = APIRouter(
    prefix="/admin",
    tags=["Admin"],
    dependencies=[Depends(admin_required)]
)

@router.get("/users")
def list_users(db: Session = Depends(get_db)):
    return db.query(User).all()


@router.patch("/users/{user_id}/make-teacher")
def make_teacher(user_id: int, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    if user.role == "teacher":
        raise HTTPException(status_code=400, detail="User already teacher")

    user.role = "teacher"
    db.commit()
    return {"message": "User promoted to teacher"}


@router.patch("/users/{user_id}/remove-teacher")
def remove_teacher(user_id: int, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    if user.role != "teacher":
        raise HTTPException(status_code=400, detail="User is not teacher")

    user.role = "student"
    db.commit()
    return {"message": "Teacher role removed"}
