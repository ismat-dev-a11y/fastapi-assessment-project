from pydantic import BaseModel, Field

class AnswerCreate(BaseModel):
  question_id: int
  selected_option: str = Field(pattern='^[ABCD]$')
  