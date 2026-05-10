from sqlalchemy import Column, Integer, String, DateTime, func
from app.core.db import Base

class SurveyResponse(Base):
    __tablename__ = "survey_responses"

    id = Column(Integer, primary_key=True, index=True)
    respondent = Column(String(100), nullable=True)      # 응답자(익명 가능)
    q1 = Column(Integer, nullable=False)                 # 예시 문항 점수
    q2 = Column(Integer, nullable=False)
    created_at = Column(DateTime, server_default=func.now(), nullable=False)
