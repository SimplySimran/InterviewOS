from fastapi import APIRouter, Depends
from sqlalchemy import text
from sqlalchemy.orm import Session
from redis import Redis

from app.db.dependencies import get_db, get_redis

router = APIRouter()


@router.get("/health")
def health_check(
    db: Session = Depends(get_db),
    redis_client: Redis = Depends(get_redis)
):
    # Check PostgreSQL
    db.execute(text("SELECT 1"))

    # Check Redis
    redis_status = redis_client.ping()

    return {
        "status": "healthy",
        "services": {
            "database": "connected",
            "redis": "connected" if redis_status else "disconnected"
        }
    }