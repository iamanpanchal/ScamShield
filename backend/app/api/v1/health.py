"""Health and PostgreSQL readiness endpoints."""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from app.core.config import get_settings
from app.core.database import check_database_connection, get_db

router = APIRouter(tags=["Health"])


@router.get("/health", summary="Check API and PostgreSQL database health")
def health_check(db: Session = Depends(get_db)) -> dict:
    settings = get_settings()
    try:
        db_info = check_database_connection(db)
    except SQLAlchemyError as exc:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="PostgreSQL database connection unavailable.",
        ) from exc

    return {
        "status": "ok",
        "service": settings.APP_NAME,
        "environment": settings.APP_ENV,
        "database": db_info,
    }
