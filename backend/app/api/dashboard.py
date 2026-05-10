from fastapi import APIRouter

router = APIRouter(prefix="/api/dashboard", tags=["dashboard"])

@router.get("/summary")
def get_dashboard_summary():
    return {
        "totalResponses": 12,
        "avgStressScore": 2.8,
        "riskGroupRate": 16.7,
        "latestRoundName": "2026 1분기",
    }