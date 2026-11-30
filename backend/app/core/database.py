"""SQLAlchemy engine, session factory, and PostgreSQL health helpers."""

from collections.abc import Generator

from sqlalchemy import create_engine, text
from sqlalchemy.orm import DeclarativeBase, Session, sessionmaker

from app.core.config import get_settings


class Base(DeclarativeBase):
    """Declarative base class for all RecruitX ORM models."""


settings = get_settings()

engine = create_engine(
    settings.DATABASE_URL,
    pool_pre_ping=True,
    pool_size=5,
    max_overflow=10,
)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine,
    class_=Session,
)


def get_db() -> Generator[Session, None, None]:
    """Yield a scoped SQLAlchemy session per request."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def check_database_connection(db: Session) -> dict[str, str | bool]:
    """Run a lightweight query to verify PostgreSQL connectivity."""
    row = db.execute(text("SELECT current_database(), current_user, version()")).fetchone()
    return {
        "connected": True,
        "database": row[0] if row else "",
        "user": row[1] if row else "",
        "version": row[2].split(",")[0] if row and row[2] else "",
    }
