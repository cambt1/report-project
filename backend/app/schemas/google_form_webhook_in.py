from datetime import datetime
from pydantic import BaseModel
from typing import Optional, Any

class AnswerItem(BaseModel):
    question_code: str
    question_title: str
    answer_label: str | None = None
    answer_score: int | None = None

class GoogleFormsWebhookIn(BaseModel):
    form_id: str
    form_title: str
    respondent_name: Optional[str] = None
    respondent_email: Optional[str] = None
    submitted_at: datetime
    department: Optional[str] = None
    position: Optional[str] = None
    employee_no: Optional[str] = None
    answers: list[AnswerItem]
    raw_payload: Optional[dict[str, Any]] = None