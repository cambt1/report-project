from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase
from app.core.config import settings

class Base(DeclarativeBase):
    pass

engine = create_engine(
    settings.MYSQL_DATABASE_URL
    ,echo=True # SQL 로그 확인용(개발용on, 운영용off)
    ,pool_pre_ping=True # MySQL 연결 끊기면 자동 재연결
    ,future=True # SQLAlchemy 2.0 스타일 활성화
)

SessionLocal = sessionmaker(
    bind=engine
    ,autocommit=False
    ,autoflush=False
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()



