from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict


BASE_DIR = Path(__file__).resolve().parents[2]


class Settings(BaseSettings):

    APP_NAME: str = "InterviewOS"
    APP_VERSION: str = "1.0.0"
    ENVIRONMENT: str = "development"

    DATABASE_URL: str = "postgresql+psycopg://interviewos:interviewos_password@localhost:5432/interviewos"

    REDIS_URL: str = "redis://localhost:6379/0"

    OPENAI_API_KEY: str = ""

    SECRET_KEY: str = "development-secret-change-before-deployment"

    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30

    model_config = SettingsConfigDict(
        env_file=BASE_DIR / ".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )


settings = Settings()