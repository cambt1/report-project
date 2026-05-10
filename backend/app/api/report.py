from fastapi import APIRouter, Depends

from app.schemas.report import ReportGenerateRequest, ReportResponse
from app.services.report_service import ReportService

router = APIRouter(prefix="/api/reports", tags=["reports"])


def get_report_service() -> ReportService:
    return ReportService()


@router.post("/generate", response_model=ReportResponse)
def generate_report(
    request: ReportGenerateRequest,
    service: ReportService = Depends(get_report_service),
) -> ReportResponse:
    return service.generate_report(request)