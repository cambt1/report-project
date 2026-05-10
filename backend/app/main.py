from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api import survey, auth, google_forms, dashboard, report
from app.models.user import User
from app.models.survey_response import SurveyResponse
from app.models.incoming_form_response import IncomingFormResponse
# from app.models.survey_answer import SurveyAnswer
from app.core.db import engine

app = FastAPI(title="Report Project")
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],

)
# 개발 단계에서만: 자동 테이블 생성
# User.metadata.create_all(bind=engine)
# SurveyResponse.metadata.create_all(bind=engine)
# IncomingFormResponse.metadata.create_all(bind=engine)
## SurveyAnswer.metadata.create_all(bind=engine)

app.include_router(auth.router)
app.include_router(google_forms.router)
app.include_router(survey.router)
app.include_router(dashboard.router)
app.include_router(report.router)

@app.get("/health")
def health_check():
    return {'status':'Healthy'}