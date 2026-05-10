# from app.core.db import Base
# from sqlalchemy.orm import Mapped, mapped_column
# from sqlalchemy import String, Integer, ForeignKey
#
# class SurveyAnswer(Base):
#     __tablename__ = "survey_answer"
#     id: Mapped[int] = mapped_column(ForeignKey("survey_responses.id"),nullable=False)
#     question_code: Mapped[str] = mapped_column(String(20), nullable=False)
#     question_title: Mapped[str] = mapped_column(String(255), nullable=False)
#     answer_label: Mapped[str | None] = mapped_column(String(100), nullable=True)
#     answer_score: Mapped[int | None] = mapped_column(Integer, nullable=True)
