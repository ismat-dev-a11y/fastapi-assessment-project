from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.dependencies import get_db, teacher_required
from app.db.models.test import Test
from app.db.models.question import Question
from app.schemas.test import TestCreate, TestOut, TestUpdate
from app.schemas.question import QuestionCreate

router = APIRouter(
    prefix="/teacher",
    tags=["Teacher"]
)

@router.post("/tests", response_model=TestOut)
def create_test(
    data: TestCreate,
    db: Session = Depends(get_db),
    teacher = Depends(teacher_required)
):
    test = Test(
        title=data.title,
        duration_minutes=data.duration_minutes,
        teacher_id=teacher.id
    )
    db.add(test)
    db.commit()
    db.refresh(test)
    return test

@router.patch('/tests/{test_id}', response_model=TestOut)
def update_test(
    test_id: int,
    data: TestUpdate,
    db:  Session = Depends(get_db),
    teacher = Depends(teacher_required)
):
    test = db.query(Test).filter(
        Test.id == test_id,
        Test.teacher_id == teacher.id
    ).first()
    if not test:
        raise HTTPException(status_code=404, detail='test not found')
    if data.duration_minutes is not None:
        test.duration_minutes = data.duration_minutes
    db.commit()
    db.refresh(test)
    return test

@router.patch("/tests/{test_id}/publish")
def publish_test(
    test_id: int,
    db: Session = Depends(get_db),
    teacher = Depends(teacher_required)
):
    test = db.query(Test).filter(
        Test.id == test_id,
        Test.teacher_id == teacher.id
    ).first()

    if not test:
        raise HTTPException(status_code=404, detail="Test not found")

    questions_count = db.query(Question).filter(
        Question.test_id == test_id
    ).count()

    if questions_count == 0:
        raise HTTPException(
            status_code=400,
            detail="Add at least one question before publishing"
        )

    test.is_active = True
    db.commit()

    return {"message": "Test is now active"}

@router.post("/tests/{test_id}/questions")
def add_question(
    test_id: int,
    data: QuestionCreate,
    db: Session = Depends(get_db),
    teacher = Depends(teacher_required)
):
    # 1️⃣ test bormi va teacherga tegishlimi
    test = db.query(Test).filter(
        Test.id == test_id,
        Test.teacher_id == teacher.id
    ).first()

    if not test:
        raise HTTPException(
            status_code=404,
            detail="Test not found or not yours"
        )

    # 2️⃣ question yaratish
    question = Question(
        test_id=test_id,
        text=data.text,
        option_a=data.option_a,
        option_b=data.option_b,
        option_c=data.option_c,
        option_d=data.option_d,
        correct_option=data.correct_option
    )

    db.add(question)
    db.commit()

    return {"message": "Question added successfully"}

