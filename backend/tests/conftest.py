"""Pytest fixtures using an isolated PostgreSQL test database (recruitx_test_db)."""

from collections.abc import Generator

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine, text
from sqlalchemy.orm import Session, sessionmaker

from app.core.config import get_settings
from app.core.database import get_db
from app.main import app
from app.models import Base


def _resolve_test_db_url() -> str:
    settings = get_settings()
    if settings.TEST_DATABASE_URL:
        return settings.TEST_DATABASE_URL
    base, _, _ = settings.DATABASE_URL.rpartition("/")
    return f"{base}/recruitx_test_db"


TEST_DB_URL = _resolve_test_db_url()
test_engine = create_engine(TEST_DB_URL, pool_pre_ping=True)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=test_engine)


@pytest.fixture(scope="session", autouse=True)
def setup_test_schema() -> Generator[None, None, None]:
    """Create and tear down schema in the isolated test PostgreSQL database."""
    Base.metadata.drop_all(bind=test_engine)
    Base.metadata.create_all(bind=test_engine)
    yield
    Base.metadata.drop_all(bind=test_engine)


@pytest.fixture(autouse=True)
def clean_tables() -> Generator[None, None, None]:
    """Truncate tables between tests so each test starts cleanly."""
    yield
    with test_engine.begin() as conn:
        conn.execute(
            text(
                "TRUNCATE TABLE candidate_applications, job_requisitions, "
                "audit_logs, users, organizations RESTART IDENTITY CASCADE"
            )
        )


@pytest.fixture()
def db_session() -> Generator[Session, None, None]:
    session = TestingSessionLocal()
    try:
        yield session
    finally:
        session.close()


@pytest.fixture()
def client(db_session: Session) -> Generator[TestClient, None, None]:
    def override_get_db() -> Generator[Session, None, None]:
        yield db_session

    app.dependency_overrides[get_db] = override_get_db
    with TestClient(app) as test_client:
        yield test_client
    app.dependency_overrides.clear()
