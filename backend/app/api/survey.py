from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.db import get_db
from app.services.report_service import ReportService

router = APIRouter(prefix="/api/surveys", tags=["surveys"])
# service = ReportService()

@router.get("/{survey_id}")
def get_survey(survey_id: int, db: Session = Depends(get_db)):
    # return service.get_response(db, survey_id)
    return {}
