from typing import Generator
from sqlalchemy.orm import Session

from app.db.session import SessionLocal
from app.db.redis import redis_client


def get_db() -> Generator[Session, None, None]:
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()


def get_redis():
    return redis_client