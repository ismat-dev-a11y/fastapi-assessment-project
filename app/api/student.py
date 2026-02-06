from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from datetime import datetime, timedelta

from app.core.dependencies import get_db, student_required
from app.db.models.test import Test
from app.db.models.question import Question
from app.db.models.submission import Submission
from app.db.models.answer import Answer
from app.schemas.answer import AnswerCreate

router = APIRouter(
    prefix="/student",
    tags=["Student"]
)

@router.get('/tests')
def active_tests(db: Session = Depends(get_db)):
  return db.query(Test).filter(Test.is_active == True).all()

@router.post('tests/{test_id}/start')
def start_test(
  test_id: int,
  db: Session = Depends(get_db),
  student = Depends(student_required)
):
  existing = db.query(Submission).filter(
    Submission.student_id == student.id,
    Submission.test_id == test_id
  ).first()
  if existing:
    raise HTTPException(400, 'You already started this test')

  submission = Submission(
    student_id = student.id,
    test_id = test_id
  )
  db.add(submission)
  db.commit()
  db.refresh(submission)
  return {'submission_id': submission.id}

@router.post('submissions/{submission_id}/answer')
def submit_answer(
  submission_id: int,
  data: AnswerCreate,
  db: Session = Depends(get_db),
  student = Depends(student_required)
):
  submission = db.query(Submission).filter(
    Submission.id == submission_id,
    Submission.student_id == student.id,
  ).first()

  if not submission or submission.status != 'in_progress':
    raise HTTPException(400, 'Submission not active')

  test = db.query(Test).filter(Test.id == submission.test_id).first()
  deadline = submission.started_at + timedelta(minutes=test.duration_minutes)

  if datetime.utcnow() > deadline:
    raise HTTPException(403, 'Time is over')

  answer = Answer(
    submission_id=submission_id,
    question_id = data.question_id,
    selected_option = data.selected_option
  )
  db.add(answer)
  db.commit()
  return {'message': 'Answer saved'}

@router.post('submission/{submission_id}/submit')
def finish_test(
  submission_id: int,
  db: Session = Depends(get_db),
  student=Depends(student_required)
):
  submission = db.query(Submission).filter(Submission.id == submission_id, Submission.student_id == student.id).first()
  if not submission:
    raise HTTPException(404)

  answers = db.query(Answer).filter(
    Answer.submission_id == submission_id
  ).all()

  score = 0
  for ans in answers:
    q = db.query(Question).filter(Question.id == ans.question_id).first()
    if ans.selected_option == q.correct_option:
      score += 1

  submission.score = score
  submission.status == 'submitted'
  submission.finished_at = datetime.utcnow()
  db.commit()

  return {'score': score}
