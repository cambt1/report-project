from logging import Logger
from fastapi import APIRouter, Depends, Header, HTTPException
from sqlalchemy.orm import Session
from app.core.db import get_db
from app.models.incoming_form_response import IncomingFormResponse
from app.schemas.google_form_webhook_in import GoogleFormsWebhookIn
from app.core.config import settings

router = APIRouter(prefix="/api/google-forms", tags=["google-forms"])
WebhookSecret = settings.WEBHOOK_SECRET

@router.post("/webhook")
async def receive_google_form(
    payload: GoogleFormsWebhookIn,
    db: Session = Depends(get_db),
    x_webhook_secret: str | None = Header(default=None),
):
    if x_webhook_secret != WebhookSecret:
        raise HTTPException(status_code=401, detail="Invalid webhook secret")
    print(payload)
    row = IncomingFormResponse(
        form_id=payload.form_id,
        form_title=payload.form_title,
        respondent_name=payload.respondent_name,
        respondent_email=payload.respondent_email,
        department=payload.department,
        position=payload.position,
        employee_no=payload.employee_no,
        submitted_at=payload.submitted_at,
        answers=[item.model_dump() for item in payload.answers] if payload.answers else None,
        raw_payload=payload.raw_payload,
    )
    db.add(row)
    db.commit()
    db.refresh(row)

    return {
        "ok": True,
        "message": "saved",
        "id": row.id,
    }


@router.get("/responses")
def list_responses(db: Session = Depends(get_db)):
    rows = db.query(IncomingFormResponse).order_by(IncomingFormResponse.id.desc()).all()
    return [
        {
            "id": r.id,
            "form_id": r.form_id,
            "form_title": r.form_title,
            "respondent_name": r.respondent_name,
            "respondent_email": r.respondent_email,
            "submitted_at": r.submitted_at,
            "note": r.note,
        }
        for r in rows
    ]