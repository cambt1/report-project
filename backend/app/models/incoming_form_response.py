from datetime import datetime
from sqlalchemy import String, DateTime, Text
from sqlalchemy.dialects.mysql import JSON
from sqlalchemy.orm import Mapped, mapped_column
from app.core.db import Base


class IncomingFormResponse(Base):
    __tablename__ = "incoming_form_responses"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    form_id: Mapped[str] = mapped_column(String(100), nullable=False)
    form_title: Mapped[str] = mapped_column(String(255), nullable=False)

    respondent_name: Mapped[str | None] = mapped_column(String(100), nullable=True)
    respondent_email: Mapped[str | None] = mapped_column(String(255), nullable=True)
    department: Mapped[str | None] = mapped_column(String(100), nullable=True)
    position: Mapped[str | None] = mapped_column(String(100), nullable=True)
    employee_no: Mapped[str | None] = mapped_column(String(100), nullable=True)
    
    submitted_at: Mapped[datetime] = mapped_column(DateTime, nullable=False)
    answers: Mapped[list | None] = mapped_column(JSON, nullable=True)
    raw_payload: Mapped[dict | None] = mapped_column(JSON, nullable=True)