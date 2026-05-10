from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    MYSQL_DATABASE_URL: str
    TEMPLATES_DIR: str
    OUTPUTS_DIR: str
    WEBHOOK_SECRET: str

    model_config = SettingsConfigDict(
        # 자동 매핑
        env_file=".env"
        ,env_file_encoding="utf-8"
        # ,extra="ignore"
    )
# .env 읽는 타이밍이 인스턴스 생성 시점
settings = Settings()