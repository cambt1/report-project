from fastapi.testclient import TestClient
from app.main import app
from app.core.config import settings

client = TestClient(app)

def test_google_forms_webhook_success():
    payload = {
        "form_id": "google_form_stress_2026_q1",
        "form_title": "2026 1분기 직무스트레스 평가 설문 (43문항)",
        "respondent_name": "홍길동",
        "respondent_email": "hong@test.com",
        "submitted_at": "2026-03-29T12:00:00Z",
        "department": "개발팀",
        "position": "사원",
        "employee_no": "2026001",
        "answers": [
            {
                "question_code": "q01",
                "question_title": "1. 근무 장소가 깨끗하고 쾌적하다",
                "answer_label": "그렇다",
                "answer_score": 3,
            }
        ],
        "raw_payload": {
            "이름": "홍길동",
            "이메일": "hong@test.com",
            "1. 근무 장소가 깨끗하고 쾌적하다": "그렇다",
        },
    }

    response = client.post(
        "/api/google-forms/webhook",
        json=payload,
        headers={"X-Webhook-Secret": settings.WEBHOOK_SECRET},
    )

    assert response.status_code == 200
    data = response.json()
    assert data["ok"] is True
    assert data["message"] == "saved"
    assert isinstance(data["id"], int)